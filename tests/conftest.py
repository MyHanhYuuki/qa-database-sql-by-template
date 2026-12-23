"""Fixtures of the database tests (tooling-database-sql.md section 4). Tests run as the test role, never as superuser.

- pagila, chinook: connection to the copy made for this run (scripts/run_tests.py), inside an OUTER transaction opened
  here and rolled back after the test; the fixture checks the status, the role and search_path first and checks at
  teardown that the outer transaction is still the same (a commit inside the test fails the test).
- q: q.sut() runs the SQL under test, q.oracle() the independent expected value (lib/sqlguard.py refuses reuse); a
  test marked sut must use both, checked at teardown.
- neg: neg(conn, "INV-nn", mutate, mutate_params): runs the violation query of INV-nn read from the casebook.md of the
  feature (never a query passed by the test): 0 rows on the data, rows on data broken inside a savepoint, 0 rows after
  the rollback. The record (invariant, query hash, row counts) goes to the run record through lib/pytest_record.py.
- disposable: database copied from a template for tests that must commit (concurrency, migration); dropped at the end.
- repeat: records x/N of a test repeated N times (concurrency) in the run record.
- migrate: migrate(direction, db) asks run_tests.py to run scripts/migrate.py on a disposable database; the pytest
  process never holds the password of the migration role.
Only this file defines these fixtures (check_sql.py rule SQL-7; lib/pytest_record.py checks it again at collection).
"""
import json
import os
import socket
import uuid
from pathlib import Path

import pytest

from lib import casebook, dbutil, pytest_record, sqlguard

ROOT = Path(__file__).resolve().parents[1]

FEATURE_OPTION = "--feature"


def pytest_addoption(parser):
    parser.addoption(FEATURE_OPTION, default=None, help="run only the tests marked @pytest.mark.feature(<name>)")


def pytest_collection_modifyitems(config, items):
    feature = config.getoption(FEATURE_OPTION)
    if not feature:
        return
    keep, drop = [], []
    for it in items:
        names = [a for m in it.iter_markers("feature") for a in m.args]
        (keep if feature in names else drop).append(it)
    if drop:
        config.hook.pytest_deselected(items=drop)
    items[:] = keep


def run_db(dataset):
    """Name of the copy of <dataset> made for this run; set by run_tests.py (never the template itself)."""
    name = os.environ.get(f"QA_RUN_DB_{dataset.upper()}")
    if not name:
        pytest.fail(f"QA_RUN_DB_{dataset.upper()} not set: run the tests with python scripts/run_tests.py <feature> --draft")
    return name


def _rollback_conn(dataset):
    conn = dbutil.connect(run_db(dataset))
    try:
        sqlguard.check_role(conn)
        sqlguard.check_search_path(conn.execute("show search_path").fetchone()[0])
        xid = sqlguard.begin_outer_tx(conn)
    except BaseException:
        conn.close()
        raise
    try:
        yield conn
        sqlguard.check_outer_tx(conn, xid)
    finally:
        conn.rollback()
        conn.close()


@pytest.fixture
def pagila():
    yield from _rollback_conn("pagila")


@pytest.fixture
def chinook():
    yield from _rollback_conn("chinook")


@pytest.fixture
def q(request):
    suts = [a for m in request.node.iter_markers("sut") for a in m.args]
    queries = sqlguard.Queries(suts)
    yield queries
    if suts:
        queries.check_used()


def _marker_args(node, name):
    return [str(a) for m in node.iter_markers(name) for a in m.args]


@pytest.fixture
def neg(request):
    features = _marker_args(request.node, "feature")
    invariants = _marker_args(request.node, "invariant")

    def run(conn, inv, mutate, mutate_params=None, min_rows=1, expect=None):
        if inv not in invariants:
            pytest.fail(f"neg({inv!r}): the test is not marked @pytest.mark.invariant({inv!r})")
        if len(features) != 1:
            pytest.fail("neg: the test needs exactly one @pytest.mark.feature to find casebook.md")
        query = casebook.queries(ROOT / "qa-runs" / features[0] / "casebook.md").get(inv)
        if not query:
            pytest.fail(f"neg: {inv} has no ```sql block in qa-runs/{features[0]}/casebook.md")
        rows = sqlguard.negative_control(conn, query, mutate, mutate_params, min_rows=min_rows, expect=expect)
        pytest_record.add(request.node.nodeid, "negative_control",
                          {"invariant": inv, "query_sha256": casebook.query_hash(query), "before": 0,
                           "broken": len(rows), "after": 0})
        return rows
    return run


@pytest.fixture
def disposable():
    """disposable(template) -> name of a new database copied from the template, owned by the test role."""
    made = []

    def make(template):
        name = f"{dbutil.DISPOSABLE_PREFIX}{uuid.uuid4().hex[:12]}"
        dbutil.create_db(name, template)
        made.append(name)
        return name

    yield make
    for name in made:
        dbutil.drop_db(name)


@pytest.fixture
def repeat(request):
    def report(x, n, what):
        pytest_record.add(request.node.nodeid, "x_of_n", {"x": x, "n": n, "what": what})
    return report


@pytest.fixture
def migrate():
    """migrate(direction, db, to=None): scripts/migrate.py on a disposable database, run by run_tests.py."""
    addr, token = os.environ.get("QA_MIGRATE_ADDR"), os.environ.get("QA_MIGRATE_TOKEN")
    if not addr or not token:
        pytest.fail("QA_MIGRATE_ADDR not set: run the tests with python scripts/run_tests.py <feature> --draft")
    host, port = addr.rsplit(":", 1)

    def run(direction, db, to=None):
        with socket.create_connection((host, int(port)), timeout=300) as s:
            s.sendall((json.dumps({"token": token, "direction": direction, "db": db, "to": to}) + "\n").encode())
            data = b""
            while not data.endswith(b"\n"):
                chunk = s.recv(65536)
                if not chunk:
                    break
                data += chunk
        res = json.loads(data or b"{}")
        assert res.get("ok"), res.get("output", "no answer from run_tests.py")
        return res.get("output", "")
    return run
