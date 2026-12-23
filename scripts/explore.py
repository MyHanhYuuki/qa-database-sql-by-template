#!/usr/bin/env python3
"""Read-only exploration of step 1: python scripts/explore.py <dataset> <file.sql> [--max-rows=50]

  1. copies the template <dataset> of db/snapshots.json to a new disposable database (qa_tmp_explore_<random>) as the
     test role qa_test; the template itself accepts no connection
  2. connects as qa_test (target checked against qa-targets.json), sets default_transaction_read_only = on and
     statement_timeout 60s, runs each statement of the file (split on ";" at line end) in one transaction
  3. rolls back, drops the copy (also after an error) and writes every result to test-results/explore/<UTC>-<file>.md
A statement that writes fails (25006 read-only transaction): exploration never changes data. The file holds plain SQL
without parameters; results go to test-results/ (ignored by git), never into qa-runs/.
Exit 0 done, 1 an SQL error, 2 wrong input or no connection. Environment: QA_DB_TEST_PASSWORD, QA_DB_HOST, QA_DB_PORT."""
import argparse
import json
import re
import sys
import uuid
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import psycopg  # noqa: E402

from lib import dbutil, env, sqlguard  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]


def statements(text):
    """Statements of a plain SQL file: split on ";" at the end of a line, comments-only parts dropped."""
    parts = re.split(r";[ \t]*(?:--[^\n]*)?\n", text.replace("\r", "") + "\n")
    out = []
    for part in parts:
        body = "\n".join(x for x in part.split("\n") if not x.strip().startswith("--")).strip().rstrip(";").strip()
        if body:
            out.append(body)
    return out


def cell(v):
    return str(v).replace("|", "\\|").replace("\n", " ")[:120]


def explore(dataset, sql_text, max_rows=50):
    name = f"{dbutil.DISPOSABLE_PREFIX}explore_{uuid.uuid4().hex[:8]}"
    out, failed = [], False
    dbutil.create_db(name, dataset)
    try:
        with dbutil.connect(name) as c:
            sqlguard.check_role(c)
            c.execute("set default_transaction_read_only = on")
            c.execute("set statement_timeout = '60s'")
            c.commit()
            for i, st in enumerate(statements(sql_text), 1):
                out += [f"## Câu {i}", "", "```sql", st, "```", ""]
                try:
                    cur = c.execute(st)
                    if cur.description is None:
                        out += [f"- **Kết quả**: {cur.statusmessage}", ""]
                        continue
                    cols = [d.name for d in cur.description]
                    rows = cur.fetchmany(max_rows + 1)
                    out += [f"- **Số dòng hiện**: {min(len(rows), max_rows)}{' (còn nữa)' if len(rows) > max_rows else ''}", "",
                            "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
                    out += ["| " + " | ".join(cell(v) for v in r) + " |" for r in rows[:max_rows]] + [""]
                except psycopg.Error as e:
                    failed = True
                    out += [f"- **Lỗi**: {e.sqlstate} {str(e).splitlines()[0]}", ""]
                    break
            c.rollback()
    finally:
        dbutil.drop_db(name)
    return out, failed


def main(argv=None):
    ap = argparse.ArgumentParser(prog="explore.py", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("dataset")
    ap.add_argument("file")
    ap.add_argument("--max-rows", type=int, default=50)
    a = ap.parse_args(argv)
    datasets = json.loads((ROOT / "db" / "snapshots.json").read_text(encoding="utf-8"))["datasets"]
    if a.dataset not in datasets or not Path(a.file).is_file():
        print(f"Cần dataset trong db/snapshots.json ({', '.join(datasets)}) và file SQL có thật")
        return 2
    try:
        lines, failed = explore(a.dataset, Path(a.file).read_text(encoding="utf-8"), a.max_rows)
    except (env.EnvError, env.TargetError, psycopg.OperationalError, sqlguard.GuardError) as e:
        print(f"Dừng: {str(e).splitlines()[0]}")
        return 2
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest = ROOT / "test-results" / "explore" / f"{stamp}-{Path(a.file).stem}.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    head = [f"# Khám phá {a.dataset}: {Path(a.file).name}", "",
            "Kết quả chỉ đọc trên bản sao dùng một lần, vai qa_test, đã rollback và xoá bản sao.", ""]
    dest.write_text("\n".join(head + lines) + "\n", encoding="utf-8", newline="\n")
    print(f"explore {a.dataset}: {'lỗi SQL' if failed else 'xong'}; {dest.relative_to(ROOT).as_posix()}")
    return 1 if failed else 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
