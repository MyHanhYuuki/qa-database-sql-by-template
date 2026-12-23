#!/usr/bin/env python3
"""Load the pinned sample data into template databases: python db/load_snapshot.py [dataset ...]

First, the database container (Docker context QA_DOCKER_CONTEXT, default "default"; lib/dockerutil.py) must run the
image digest pinned in docker-compose.yml and publish 5432 on QA_DB_HOST:QA_DB_PORT, the target of qa-targets.json:
docker exec then reaches the same server as the guarded connections (DB-14). Otherwise stop with exit 1.
For each dataset of db/snapshots.json (default: all), in this order; any failure stops with exit 1:
  1. download every file to db/downloads/<dataset>/ (reused when present) and check its SHA-256 against the pin
  2. remove the exact lines listed in strip_lines (each must occur once)
  3. create or update the test role qa_test (LOGIN CREATEDB, no superuser; password from QA_DB_TEST_PASSWORD)
  4. drop the old database (template flag off first), create it again, owned by postgres
  5. feed each file to psql inside the database container (docker --context <context> exec) as postgres with ON_ERROR_STOP=1 and check the exit code
     (without ON_ERROR_STOP psql goes on after an error and a half-loaded database looks done)
  6. run db/prep_<dataset>.sql (privileges of qa_test, REVOKE CREATE on public, materialized view refresh)
  7. compare the row count of every table with row_counts of the pin
  8. ALTER DATABASE … IS_TEMPLATE true, ALLOW_CONNECTIONS false: nobody can connect to the template (an open
     connection makes CREATE DATABASE … TEMPLATE fail with 55006), qa_test can copy it
  9. write test-results/snapshots/<dataset>.json (checksums, counts, content hash of every table, seconds): run_tests.py
     compares every fresh copy with it, so a template changed in place (same row counts) is caught too
Environment: QA_DB_ADMIN_PASSWORD, QA_DB_TEST_PASSWORD, QA_DB_HOST, QA_DB_PORT, QA_DB_CONTAINER, QA_DOCKER_CONTEXT
(tooling section 3)."""
import hashlib
import json
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from psycopg import sql  # noqa: E402

from lib import dbutil, dockerutil, env  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOTS = ROOT / "db" / "snapshots.json"
DOWNLOADS = ROOT / "db" / "downloads"
RECORDS = ROOT / "test-results" / "snapshots"


class SnapshotError(Exception):
    """The data cannot be trusted: wrong checksum, unexpected file content, failed load, other row counts."""


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_sha256(path, want):
    got = sha256(path)
    if got != want:
        raise SnapshotError(f"{Path(path).name}: SHA-256 {got} khác bản ghim {want}")


def download(url, dest, want):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_file():
        try:
            verify_sha256(dest, want)
            return "có sẵn"
        except SnapshotError:
            dest.unlink()
    tmp = dest.with_suffix(dest.suffix + ".part")
    with urllib.request.urlopen(url, timeout=120) as r, open(tmp, "wb") as f:
        while chunk := r.read(1 << 20):
            f.write(chunk)
    try:
        verify_sha256(tmp, want)
    except SnapshotError:
        tmp.unlink()
        raise
    tmp.replace(dest)
    return "đã tải"


def strip_lines(text, drop):
    lines = text.split("\n")
    for d in drop:
        n = sum(1 for x in lines if x.rstrip("\r") == d)
        if n != 1:
            raise SnapshotError(f"dòng cần bỏ {d!r} có {n} lần trong file (cần đúng 1)")
    return "\n".join(x for x in lines if x.rstrip("\r") not in set(drop))


def psql_command(container, dbname):
    return [*dockerutil.cmd("exec", "-i", container), "psql", "-X", "-q", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", dbname]


def psql(container, dbname, data, what):
    r = subprocess.run(psql_command(container, dbname), input=data, capture_output=True)
    if r.returncode != 0:
        err = r.stderr.decode("utf-8", "replace").strip().splitlines()
        raise SnapshotError(f"psql dừng ở {what} (mã thoát {r.returncode}): {' | '.join(err[-3:])}")


def compare_counts(want, got):
    bad = {k: (want.get(k), got.get(k)) for k in sorted(set(want) | set(got)) if want.get(k) != got.get(k)}
    if bad:
        raise SnapshotError("số dòng khác bản ghim: " + ", ".join(f"{k} ghim {a}, nạp {b}" for k, (a, b) in bad.items()))


def ensure_role(admin):
    pw = env.conn_params("test", "postgres")["password"]
    exists = admin.execute("select 1 from pg_roles where rolname = %s", (env.TEST_ROLE,)).fetchone()
    q = sql.SQL("alter role {} login createdb nosuperuser nocreaterole noinherit password {}") if exists else \
        sql.SQL("create role {} login createdb nosuperuser nocreaterole noinherit password {}")
    admin.execute(q.format(sql.Identifier(env.TEST_ROLE), sql.Literal(pw)))


def recreate_db(admin, name):
    ident = sql.Identifier(name)
    if admin.execute("select 1 from pg_database where datname = %s", (name,)).fetchone():
        admin.execute(sql.SQL("alter database {} is_template false").format(ident))
        admin.execute(sql.SQL("drop database {} with (force)").format(ident))
    admin.execute(sql.SQL("create database {} owner postgres").format(ident))


def load(name, ds, container):
    t0 = time.perf_counter()
    files = []
    for f in ds["files"]:
        dest = DOWNLOADS / name / f["name"]
        how = download(f["url"], dest, f["sha256"])
        files.append({"name": f["name"], "sha256": f["sha256"], "bytes": dest.stat().st_size, "download": how})
    with dbutil.connect_admin("postgres", autocommit=True) as admin:
        ensure_role(admin)
        recreate_db(admin, name)
    for f in ds["files"]:
        text = (DOWNLOADS / name / f["name"]).read_bytes().decode("utf-8")
        psql(container, name, strip_lines(text, ds.get("strip_lines", [])).encode("utf-8"), f["name"])
    psql(container, name, (ROOT / ds["prep"]).read_bytes(), ds["prep"])
    with dbutil.connect_admin(name) as c:
        counts = dbutil.rowcounts(c)
        baseline = dbutil.snapshot(c)
        version = dbutil.server_info(c)["server_version"]
        c.rollback()
    compare_counts(ds["row_counts"], counts)
    with dbutil.connect_admin("postgres", autocommit=True) as admin:
        ident = sql.Identifier(name)
        admin.execute(sql.SQL("alter database {} is_template true").format(ident))
        admin.execute(sql.SQL("alter database {} allow_connections false").format(ident))
    rec = {"dataset": name, "id": ds["id"], "files": files, "row_counts": counts, "tables": len(counts),
           "rows": sum(counts.values()), "baseline": baseline, "server_version": version, "seconds": round(time.perf_counter() - t0, 2),
           "loaded_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    RECORDS.mkdir(parents=True, exist_ok=True)
    (RECORDS / f"{name}.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return rec


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    data = json.loads(SNAPSHOTS.read_text(encoding="utf-8"))["datasets"]
    names = argv or list(data)
    unknown = [n for n in names if n not in data]
    if unknown:
        print(f"Không có dataset {', '.join(unknown)} trong db/snapshots.json")
        return 2
    container = env.get(env.CONTAINER)
    issues = dockerutil.verify(dockerutil.container_info(container), dockerutil.pinned_image(ROOT),
                               env.get(env.HOST), env.get(env.PORT))
    if issues:
        for i in issues:
            print(f"Dừng: {i}")
        return 1
    try:
        for n in names:
            r = load(n, data[n], container)
            print(f"{n} ({r['id']}): {r['tables']} bảng, {r['rows']} dòng, khớp bản ghim; template, không nhận kết nối; "
                  f"PostgreSQL {r['server_version']}; {r['seconds']} s")
    except (SnapshotError, env.EnvError, env.TargetError) as e:
        print(f"Dừng: {e}")
        return 1
    return 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
