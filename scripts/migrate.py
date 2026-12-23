#!/usr/bin/env python3
"""Schema migrations: python scripts/migrate.py up|down --db=<database> [--to=<version>] [--dir=db/migrations]

- Files: db/migrations/NNN_<name>.up.sql and NNN_<name>.down.sql (both required for every version).
- Runs as postgres (owner of the sample objects: the test role cannot ALTER them), on a copy of a template, never on
  the template itself. Version table public.qa_schema_version (version, name, applied_at).
- up: applies every pending version in order (or up to --to); down: reverts the latest version (or down to --to,
  exclusive). Each version runs in its own transaction with lock_timeout 5s; a failure rolls that version back.
- Exit 0 done, 1 a migration failed, 2 wrong input."""
import argparse
import re
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from psycopg import sql  # noqa: E402

from lib import dbutil, env  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^(\d{3})_([a-z0-9_]+)\.(up|down)\.sql$")
TEMPLATES = ("pagila", "chinook")
VERSION_TABLE = ("create table if not exists public.qa_schema_version ("
                 "version int primary key, name text not null, applied_at timestamptz not null default now())")


class MigrationError(Exception):
    pass


def discover(folder):
    found = {}
    for p in sorted(Path(folder).glob("*.sql")):
        m = NAME.match(p.name)
        if not m:
            raise MigrationError(f"{p.name}: tên phải là NNN_<tên>.up.sql / .down.sql")
        v = found.setdefault(int(m.group(1)), {"name": m.group(2)})
        if v["name"] != m.group(2):
            raise MigrationError(f"phiên bản {m.group(1)} có hai tên: {v['name']}, {m.group(2)}")
        v[m.group(3)] = p
    for v, d in found.items():
        if "up" not in d or "down" not in d:
            raise MigrationError(f"phiên bản {v:03d} thiếu file {'down' if 'up' in d else 'up'}")
    return dict(sorted(found.items()))


def plan(direction, available, applied, to=None):
    if direction == "up":
        return [v for v in available if v not in applied and (to is None or v <= to)]
    done = sorted(applied, reverse=True)
    if to is None:
        return done[:1]
    return [v for v in done if v > to]


def migrate(direction, db, folder, to=None):
    available = discover(folder)
    with dbutil.connect_admin(db) as c:
        c.execute(VERSION_TABLE)
        # the test role reads the version table (checks, baseline of the copy) but never writes it
        c.execute(sql.SQL("grant select on public.qa_schema_version to {}").format(sql.Identifier(env.TEST_ROLE)))
        c.commit()
        applied = [r[0] for r in c.execute("select version from public.qa_schema_version order by 1").fetchall()]
        c.commit()
        steps = plan(direction, available, applied, to)
        unknown = [v for v in steps if v not in available]
        if unknown:
            raise MigrationError(f"phiên bản đã áp dụng không có file: {unknown}")
        for v in steps:
            d = available[v]
            t0 = time.perf_counter()
            try:
                with c.transaction():
                    c.execute("set local lock_timeout = '5s'")
                    c.execute(d[direction].read_text(encoding="utf-8"))
                    if direction == "up":
                        c.execute("insert into public.qa_schema_version(version, name) values (%s, %s)", (v, d["name"]))
                    else:
                        c.execute("delete from public.qa_schema_version where version = %s", (v,))
            except Exception as e:
                raise MigrationError(f"{direction} {v:03d}_{d['name']} lỗi, đã rollback: {str(e).splitlines()[0]}") from e
            print(f"{direction} {v:03d}_{d['name']}: {time.perf_counter() - t0:.2f} s")
        return steps


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("direction", choices=["up", "down"])
    ap.add_argument("--db", required=True, help="bản sao từ template (vd CSDL dùng một lần của test)")
    ap.add_argument("--to", type=int)
    ap.add_argument("--dir", default=str(ROOT / "db" / "migrations"))
    a = ap.parse_args(argv)
    if a.db in TEMPLATES or a.db == "postgres":
        print(f"Không chạy migration trên {a.db}: dùng bản sao (template giữ nguyên bản chụp)")
        return 2
    try:
        steps = migrate(a.direction, a.db, a.dir, a.to)
    except (env.EnvError, env.TargetError) as e:
        print(f"Dừng: {e}")
        return 2
    except MigrationError as e:
        print(f"Dừng: {e}")
        return 1
    print(f"migrate {a.direction} trên {a.db}: {len(steps)} phiên bản")
    return 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
