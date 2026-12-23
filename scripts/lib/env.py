"""Connection settings from environment variables and the target guard (C-47).

Passwords come only from environment variables typed on the command line or set by CI; no file of the project holds
one. Every connection of the scripts and fixtures checks host and port against qa-targets.json first."""
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Environment variables (tooling-database-sql.md section 3).
HOST, PORT = "QA_DB_HOST", "QA_DB_PORT"
CONTAINER = "QA_DB_CONTAINER"
ADMIN_PASSWORD, TEST_PASSWORD = "QA_DB_ADMIN_PASSWORD", "QA_DB_TEST_PASSWORD"
DEFAULTS = {HOST: "127.0.0.1", PORT: "55432", CONTAINER: "qa-db"}

# Roles: postgres loads snapshots and runs migrations (owner of the sample objects); qa_test runs the tests.
ROLES = {"admin": ("postgres", ADMIN_PASSWORD), "test": ("qa_test", TEST_PASSWORD)}
TEST_ROLE = ROLES["test"][0]
LOOPBACK = {"127.0.0.1", "localhost", "::1", "[::1]"}


class TargetError(Exception):
    """Host or port outside qa-targets.json, or a malformed list."""


class EnvError(Exception):
    """A required environment variable is missing."""


def get(name):
    return os.environ.get(name) or DEFAULTS.get(name)


def load_targets(root=ROOT):
    p = Path(root) / "qa-targets.json"
    if not p.is_file():
        raise TargetError(f"không có {p.name}: danh sách đích được phép (C-47)")
    data = json.loads(p.read_text(encoding="utf-8"))
    targets = data.get("targets")
    if not isinstance(targets, list) or not targets:
        raise TargetError(f"{p.name}: khoá targets phải là danh sách không rỗng")
    origins = []
    for i, t in enumerate(targets):
        if not isinstance(t, dict) or not isinstance(t.get("origin"), str):
            raise TargetError(f'{p.name}: targets[{i}] phải có dạng {{"origin": "postgresql://host:cổng", "role": "…"}}')
        origins.append(t["origin"].rstrip("/").lower())
    return origins, bool(data.get("loopbackAliases"))


def origin(host, port):
    h = f"[{host}]" if ":" in host and not host.startswith("[") else host
    return f"postgresql://{h}:{int(port)}".lower()


def assert_target(host, port, root=ROOT):
    origins, alias = load_targets(root)
    want = origin(host, port)
    if want in origins:
        return want
    if alias and host.strip("[]") in {x.strip("[]") for x in LOOPBACK}:
        for h in LOOPBACK:
            if origin(h.strip("[]"), port) in origins:
                return want
    raise TargetError(f"{want} không có trong qa-targets.json (C-47)")


def conn_params(role, dbname):
    user, pw_var = ROLES[role]
    pw = os.environ.get(pw_var)
    if not pw:
        raise EnvError(f"thiếu biến môi trường {pw_var} (mật khẩu vai {user}; gõ ở dòng lệnh, không ghi vào file)")
    return {"host": get(HOST), "port": int(get(PORT)), "user": user, "password": pw, "dbname": dbname,
            "application_name": f"qa-{role}"}


def describe(params):
    """Printable form of connection parameters: never the password."""
    return f"{params['user']}@{params['host']}:{params['port']}/{params['dbname']}"
