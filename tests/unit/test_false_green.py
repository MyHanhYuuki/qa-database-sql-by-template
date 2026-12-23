"""False-green list: every way a run could report a pass wrongly, one red test each (written before the code).

Ids FG-nn are local to the unit tests; tooling-database-sql.md section 4 lists them. Cases that need a real database are
in test_guards_db.py (FG-30 onwards)."""
from pathlib import Path

import pytest
from fakes import TS, FakeConn, Seq

import build_rtm
from lib import dbutil, sqlguard
from lib.record import evaluate, exit_code

ROWS = {"public.rental": {"rows": 3, "hash": "a"}}
EXPECTED = {"pagila": {"public.rental": 3}}


def report(tests, collected=None, exitstatus=0):
    return {"collected": len(tests) if collected is None else collected, "exitstatus": exitstatus, "tests": tests}


def t(outcome, nodeid="tests/test_x.py::test_a", tc=("TC-001",), **extra):
    return {"nodeid": nodeid, "tc": list(tc), "invariant": [], "outcome": outcome, "properties": {}, **extra}


def run(rep, before=None, after=None, expected=None, leftover=()):
    return evaluate(rep, expected_counts=EXPECTED if expected is None else expected,
                    baseline_before={"pagila": ROWS if before is None else before},
                    baseline_after={"pagila": ROWS if after is None else after},
                    leftover_dbs=list(leftover))


# Controls: the green cases. Every FG case below must not come out as "passed".
def test_control_all_passed_clean_baseline_is_pass():
    r = run(report([t("passed")]))
    assert (r["outcome"], r["valid"], exit_code(r)) == ("passed", True, 0)


def test_control_real_failure_is_failed_and_valid():
    r = run(report([t("failed")], exitstatus=1))
    assert (r["outcome"], r["valid"], exit_code(r)) == ("failed", True, 1)


def test_fg01_no_test_collected_is_run_error():
    r = run(report([], exitstatus=5))
    assert r["outcome"] == "run-error" and not r["valid"]
    assert run(report([], exitstatus=0))["outcome"] == "run-error"


def test_fg02_pytest_interrupted_or_usage_error_is_run_error():
    for status in (2, 3, 4):
        assert run(report([t("passed")], exitstatus=status))["outcome"] == "run-error"


def test_fg03_nonzero_exit_with_every_test_passed_is_run_error():
    assert run(report([t("passed")], exitstatus=1))["outcome"] == "run-error"


def test_fg04_collected_more_tests_than_reported_is_run_error():
    assert run(report([t("passed")], collected=2))["outcome"] == "run-error"


def test_fg05_skipped_test_is_not_a_pass():
    r = run(report([t("passed"), t("skipped", nodeid="tests/test_x.py::test_b", tc=("TC-002",))]))
    assert r["outcome"] == "incomplete" and exit_code(r) == 1


def test_fg06_xfailed_and_xpassed_are_not_a_pass():
    assert run(report([t("xfailed")]))["outcome"] == "incomplete"
    assert run(report([t("xpassed")], exitstatus=1))["outcome"] == "failed"


def test_fg07_error_in_setup_or_teardown_is_run_error_even_when_the_call_passed():
    r = run(report([t("error", phases={"setup": "passed", "call": "passed", "teardown": "failed"})], exitstatus=1))
    assert r["outcome"] == "run-error" and exit_code(r) == 3


def test_fg08_row_count_after_differs_from_before_invalidates_the_run():
    r = run(report([t("passed")]), after={"public.rental": {"rows": 4, "hash": "b"}})
    assert (r["outcome"], r["valid"], exit_code(r)) == ("invalid-leak", False, 3)
    assert "public.rental" in r["baseline_diff"]["pagila"]


def test_fg09_same_row_count_but_changed_content_invalidates_the_run():
    r = run(report([t("passed")]), after={"public.rental": {"rows": 3, "hash": "changed"}})
    assert r["outcome"] == "invalid-leak"


def test_fg10_table_left_in_another_schema_invalidates_the_run():
    r = run(report([t("passed")]), after={**ROWS, "mine.t": {"rows": 0, "hash": "x"}})
    assert r["outcome"] == "invalid-leak"


def test_fg11_dirty_template_invalidates_the_run():
    r = run(report([t("passed")]), before={"public.rental": {"rows": 5, "hash": "a"}},
            after={"public.rental": {"rows": 5, "hash": "a"}})
    assert r["outcome"] == "invalid-dirty-template" and not r["valid"]


def test_fg12_disposable_database_left_behind_invalidates_the_run():
    assert run(report([t("passed")]), leftover=["qa_tmp_ab12"])["outcome"] == "invalid-leak"


def test_fg13_test_without_tc_id_is_run_error():
    assert run(report([t("passed", tc=())]))["outcome"] == "run-error"


def test_fg14_sequences_are_not_part_of_the_baseline():
    # nextval is not rolled back: comparing sequences would turn every insert test red, so only tables are counted
    assert set(dbutil.BASELINE_RELKINDS) == {"r", "p"}


def test_fg15_fixture_refuses_a_connection_without_outer_transaction():
    # psycopg: conn.transaction() without an outer transaction COMMITS at block exit
    with pytest.raises(sqlguard.GuardError, match="outer transaction"):
        sqlguard.begin_outer_tx(FakeConn(status=TS.IDLE), probe=False)


def test_fg16_outer_transaction_replaced_inside_the_test_is_caught():
    conn = FakeConn(xids=(100, 101))
    xid = sqlguard.begin_outer_tx(conn)
    with pytest.raises(sqlguard.GuardError, match="commit"):
        sqlguard.check_outer_tx(conn, xid)


def test_fg17_outer_transaction_ended_inside_the_test_is_caught():
    conn = FakeConn()
    xid = sqlguard.begin_outer_tx(conn)
    conn.info.transaction_status = TS.IDLE
    with pytest.raises(sqlguard.GuardError):
        sqlguard.check_outer_tx(conn, xid)


def test_fg18_superuser_or_postgres_connection_is_refused():
    with pytest.raises(sqlguard.GuardError, match="superuser"):
        sqlguard.check_role(FakeConn(superuser="on"))
    with pytest.raises(sqlguard.GuardError):
        sqlguard.check_role(FakeConn(user="postgres"))
    sqlguard.check_role(FakeConn())


@pytest.mark.parametrize("value", ['""', "''", "pg_catalog", '"$user"'])
def test_fg19_search_path_without_public_is_refused(value):
    with pytest.raises(sqlguard.GuardError, match="search_path"):
        sqlguard.check_search_path(value)


def test_fg19_control_search_path_with_public_is_accepted():
    sqlguard.check_search_path('"$user", public')


def test_fg20_oracle_equal_to_the_sql_under_test_is_refused():
    q = sqlguard.Queries(sut_objects=[])
    q.sut(FakeConn(), "SELECT x FROM t WHERE id = %s", (1,))
    with pytest.raises(sqlguard.OracleReuseError):
        q.oracle(FakeConn(), "select x\n  from t where id = %s", (1,))


@pytest.mark.parametrize("oracle_sql", ["select * from public.film_in_stock(1, 1)", "select FILM_IN_STOCK(1,1)"])
def test_fg21_oracle_calling_the_object_under_test_is_refused(oracle_sql):
    q = sqlguard.Queries(sut_objects=["public.film_in_stock"])
    with pytest.raises(sqlguard.OracleReuseError):
        q.oracle(FakeConn(), oracle_sql)


def test_fg22_negative_control_that_stays_green_fails():
    conn = FakeConn(answers=[("select bad", [])])
    with pytest.raises(sqlguard.NegativeControlNotRed):
        sqlguard.negative_control(conn, "select bad", "update t set q = %s", (2,))


def test_fg23_negative_control_without_outer_transaction_is_refused():
    conn = FakeConn(status=TS.IDLE, answers=[("select bad", Seq([[], [(7,)], []]))])
    with pytest.raises(sqlguard.GuardError, match="outer transaction"):
        sqlguard.negative_control(conn, "select bad", "update t set q = %s", (2,))


def test_fg23_control_negative_control_red_and_rolled_back():
    conn = FakeConn(answers=[("select bad", Seq([[], [(7,)], []]))])
    rows = sqlguard.negative_control(conn, "select bad", "update t set q = %s", (2,))
    assert rows == [(7,)]
    assert conn.log == ["select bad", "savepoint", "update t set q = %s", "select bad", "rollback to savepoint", "select bad"]


def test_fg49_red_query_without_mutation_is_not_a_negative_control():
    # R8C-03: a query that returns rows on the data itself ("select 1") proves nothing: the check fails first
    conn = FakeConn(answers=[("select 1", [(1,)])])
    with pytest.raises(sqlguard.InvariantViolated):
        sqlguard.negative_control(conn, "select 1", "select 1")


def test_fg49_rows_left_after_the_rollback_are_refused():
    conn = FakeConn(answers=[("select bad", Seq([[], [(7,)], [(7,)]]))])
    with pytest.raises(sqlguard.GuardError, match="rollback"):
        sqlguard.negative_control(conn, "select bad", "update t set q = %s", (2,))


# RTM: a result counts only from a valid official run of the current code.
def _rtm_run(outcome="passed", valid=True, code_hash="h1", tests=None, mode="official"):
    return {"run_id": "run-20261223T000000Z", "mode": mode, "outcome": outcome, "valid": valid, "code_hash": code_hash,
            "tests": tests if tests is not None else [t("passed")]}


def test_fg24_run_error_run_gives_no_result_to_the_rtm():
    assert "TC-001" not in build_rtm.results_by_tc([_rtm_run(outcome="run-error", valid=False)], code_hash="h1")


def test_fg25_invalid_run_gives_no_result_to_the_rtm():
    assert "TC-001" not in build_rtm.results_by_tc([_rtm_run(outcome="invalid-leak", valid=False)], code_hash="h1")


def test_fg26_result_of_older_code_is_stale_not_passed():
    res = build_rtm.results_by_tc([_rtm_run(code_hash="old")], code_hash="h1")
    assert res["TC-001"]["status"] == "Hết hiệu lực"


def test_fg27_draft_run_gives_no_result_to_the_rtm():
    assert build_rtm.results_by_tc([_rtm_run(mode="draft")], code_hash="h1") == {}


CSV_INV = {"TC-003": {"INV-01"}}
INV_HASH = {"INV-01": "hash-of-casebook-query"}
NEG = {"invariant": "INV-01", "query_sha256": "hash-of-casebook-query", "before": 0, "broken": 1, "after": 0}


def _inv_test(props=None, marker=("INV-01",), outcome="passed", nodeid="tests/test_x.py::test_inv"):
    test = t(outcome, nodeid=nodeid, tc=("TC-003",))
    test["invariant"] = list(marker)
    test["properties"] = {"negative_control": [dict(NEG)]} if props is None else props
    return test


def _status(runs, tc="TC-003"):
    return build_rtm.results_by_tc(runs, code_hash="h1", csv_inv=CSV_INV, inv_hash=INV_HASH)[tc]


def test_fg28_invariant_passed_without_red_negative_control_is_not_passed():
    assert _status([_rtm_run(tests=[_inv_test(props={})])])["status"] == "Chưa đủ bằng chứng"
    assert _status([_rtm_run(tests=[_inv_test()])])["status"] == "Passed"


def test_fg44_invariant_of_the_csv_without_marker_on_the_test_is_not_passed():
    # R8C-02: test-cases.csv is the source of truth; a test that drops the marker does not skip the negative control
    res = _status([_rtm_run(tests=[_inv_test(props={}, marker=())])])
    assert res["status"] == "Chưa đủ bằng chứng" and "khác test-cases.csv" in res["note"]


def test_fg45_negative_control_not_written_by_the_fixture_is_not_counted():
    # R8C-03: a string written with record_property, a record of another query, a record without the rollback check
    for props in ({"negative_control": ["red: forged"]},
                  {"negative_control": [dict(NEG, query_sha256="hash-of-select-1")]},
                  {"negative_control": [dict(NEG, before=None)]},
                  {"negative_control": [dict(NEG, invariant="INV-02")]}):
        assert _status([_rtm_run(tests=[_inv_test(props=props)])])["status"] == "Chưa đủ bằng chứng", props


def test_fg43_one_failed_test_of_a_tc_fails_the_tc_whatever_the_order():
    # R8C-01: two tests (parametrize) of TC-001, the failed one first: the TC is Failed, 1/2 passed
    for order in (("failed", "passed"), ("passed", "failed")):
        tests = [t(o, nodeid=f"tests/test_x.py::test_p[{i}]") for i, o in enumerate(order)]
        res = build_rtm.results_by_tc([_rtm_run(outcome="failed", tests=tests)], code_hash="h1")["TC-001"]
        assert (res["status"], res["tests"]) == ("Failed", "1/2")


def test_fg43_skipped_or_unproven_test_of_a_tc_keeps_it_from_passed():
    tests = [t("passed"), t("skipped", nodeid="tests/test_x.py::test_b")]
    assert build_rtm.results_by_tc([_rtm_run(outcome="incomplete", tests=tests)], code_hash="h1")["TC-001"]["status"] == "Skipped"
    both = [_inv_test(), _inv_test(props={}, nodeid="tests/test_x.py::test_inv2")]
    assert _status([_rtm_run(tests=both)])["status"] == "Chưa đủ bằng chứng"


def test_fg46_run_again_on_the_same_code_does_not_hide_the_failed_run():
    # R8C-06: official run failed 19/20, the same code run again passed 20/20: the TC stays Failed, both runs listed
    runs = []
    for i, (out, x) in enumerate((("failed", 19), ("passed", 20))):
        test = t(out, tc=("TC-005",), properties={"x_of_n": [{"x": x, "n": 20, "what": "w"}]})
        runs.append({**_rtm_run(outcome=out, tests=[test]), "run_id": f"run-2026122{i}T000000Z"})
    res = build_rtm.results_by_tc(runs, code_hash="h1")["TC-005"]
    assert res["status"] == "Failed"
    assert res["runs"] == ["run-20261220T000000Z", "run-20261221T000000Z"]
    assert "chạy lại cùng code: Failed 0/1 → Passed 1/1" in res["note"] and res["x_of_n"] == "39/40 w"
    # a new code_hash starts again: only the run of the current code counts
    runs[0]["code_hash"] = "old"
    assert build_rtm.results_by_tc(runs, code_hash="h1")["TC-005"]["status"] == "Passed"


def test_fg55_framework_fixture_redefined_makes_the_run_a_run_error():
    rep = report([t("passed")])
    rep["framework_violations"] = ["tests/sub/conftest.py: neg"]
    assert run(rep)["outcome"] == "run-error"


def test_fg29_skipped_is_not_passed_in_the_rtm():
    res = build_rtm.results_by_tc([_rtm_run(outcome="incomplete", tests=[t("skipped")])], code_hash="h1")
    assert res["TC-001"]["status"] == "Skipped"


def test_fg39_recorded_property_is_counted_once_and_test_written_values_are_ignored(tmp_path, monkeypatch):
    # pytest hands the whole user_properties list to the setup, call and teardown reports: x/N must not be repeated.
    # R8C-03: only the fixtures (pytest_record.add) write properties; record_property of a test is listed, not counted
    import json
    from types import SimpleNamespace

    from lib import pytest_record as pr
    pr._items["t::fg39"] = {"nodeid": "t::fg39", "tc": ["TC-001"], "invariant": [], "sut": [], "feature": []}
    pr.add("t::fg39", "x_of_n", {"x": 20, "n": 20, "what": "w"})
    forged = [("negative_control", "red: forged"), ("x_of_n", {"x": 1, "n": 1, "what": "w"})]
    for when in ("setup", "call", "teardown"):
        pr.pytest_runtest_logreport(SimpleNamespace(nodeid="t::fg39", when=when, outcome="passed", skipped=False,
                                                    failed=False, duration=0.0, user_properties=list(forged)))
    monkeypatch.setenv("QA_RESULTS_FILE", str(tmp_path / "r.json"))
    pr.pytest_sessionfinish(None, 0)
    rec = next(x for x in json.loads((tmp_path / "r.json").read_text(encoding="utf-8"))["tests"] if x["nodeid"] == "t::fg39")
    assert rec["properties"] == {"x_of_n": [{"x": 20, "n": 20, "what": "w"}]}
    assert rec["ignored_properties"] == ["negative_control", "x_of_n"] and rec["outcome"] == "passed"


def test_fg39b_written_records_are_lf_on_every_machine(tmp_path):
    # Path.write_text translates "\n" to CRLF on Windows: check_docs rule 1 would then fail every record and RTM
    import shutil
    root = tmp_path
    shutil.copytree(Path(__file__).resolve().parents[2] / "qa-runs" / "example", root / "qa-runs" / "example")
    build_rtm.build(root, "example")
    assert b"\r\n" not in (root / "qa-runs" / "example" / "rtm.md").read_bytes()


def test_fg11b_template_changed_in_place_with_same_row_counts_invalidates_the_run():
    loaded = {"pagila": {"public.rental": {"rows": 3, "hash": "at-load"}}}
    r = evaluate(report([t("passed")]), expected_counts=EXPECTED, baseline_before={"pagila": ROWS},
                 baseline_after={"pagila": ROWS}, expected_baseline=loaded)
    assert r["outcome"] == "invalid-dirty-template"
    ok = evaluate(report([t("passed")]), expected_counts=EXPECTED, baseline_before={"pagila": ROWS},
                  baseline_after={"pagila": ROWS}, expected_baseline={"pagila": ROWS})
    assert ok["outcome"] == "passed"


def test_fg57_test_marked_sut_without_oracle_call_fails_at_teardown():
    # R8C-04, runtime side of SQL-1: q.sut alone (expected value from anywhere else) is refused by the fixture q
    q = sqlguard.Queries(sut_objects=["public.film_in_stock"])
    q.sut(FakeConn(), "select * from public.film_in_stock(1, 1)")
    with pytest.raises(sqlguard.GuardError, match="q.oracle"):
        q.check_used()
    q.oracle(FakeConn(), "select inventory_id from public.inventory")
    q.check_used()


def test_fg58_catalog_entry_is_not_a_table_of_the_pinned_counts():
    # R8C-08: the catalog fingerprint is part of the baseline but not of the row counts of db/snapshots.json
    snap = {**ROWS, "#catalog": {"rows": 10, "hash": "c1"}}
    assert run(report([t("passed")]), before=snap, after=snap)["outcome"] == "passed"
    leak = run(report([t("passed")]), before=snap, after={**ROWS, "#catalog": {"rows": 13, "hash": "c2"}})
    assert leak["outcome"] == "invalid-leak" and "#catalog" in leak["baseline_diff"]["pagila"]
