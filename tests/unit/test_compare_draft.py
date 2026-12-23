"""Red cases of scripts/compare_draft.py: CI may only accept a failing draft when it reproduces the official run."""
import compare_draft


def run(outcome="failed", valid=True, tests=None, mode="official"):
    return {"run_id": "run-x", "mode": mode, "outcome": outcome, "valid": valid, "reasons": [], "code_hash": "h",
            "tests": tests if tests is not None else [
                {"nodeid": "t::a", "outcome": "passed",
                 "properties": {"negative_control": [{"invariant": "INV-02", "query_sha256": "q2"}]}},
                {"nodeid": "t::b", "outcome": "failed", "properties": {},
                 "message": "tests\\test_x.py:10: AssertionError"},
            ]}


def test_same_tests_same_outcomes_is_accepted():
    assert compare_draft.compare(run(mode="draft"), run()) == []


def test_invalid_draft_is_refused_even_when_tests_match():
    for outcome in ("run-error", "invalid-leak", "invalid-dirty-template"):
        assert compare_draft.compare(run(outcome=outcome, valid=False, mode="draft"), run())


def test_a_new_failure_is_refused():
    d = run(mode="draft")
    d["tests"][0]["outcome"] = "failed"
    assert any("t::a" in p for p in compare_draft.compare(d, run()))


def test_a_test_that_now_passes_is_refused():
    d = run(mode="draft")
    d["tests"][1]["outcome"] = "passed"
    assert any("t::b" in p for p in compare_draft.compare(d, run()))


def test_a_failure_at_another_place_is_refused():
    d = run(mode="draft")
    d["tests"][1]["message"] = "scripts/lib/sqlguard.py:118: InvariantViolated"
    assert any("t::b" in p for p in compare_draft.compare(d, run()))


def test_the_same_failure_on_another_os_is_accepted():
    d = run(mode="draft")
    d["tests"][1]["message"] = "tests/test_x.py:10: AssertionError"
    assert compare_draft.compare(d, run()) == []


def test_a_missing_or_extra_test_is_refused():
    d = run(mode="draft")
    d["tests"] = d["tests"][:1] + [{"nodeid": "t::c", "outcome": "passed", "properties": {}}]
    problems = compare_draft.compare(d, run())
    assert any("t::b" in p for p in problems) and any("t::c" in p for p in problems)


def test_a_lost_negative_control_is_refused():
    d = run(mode="draft")
    d["tests"][0]["properties"] = {}
    assert any("INV-02" in p for p in compare_draft.compare(d, run()))


def test_without_official_run_the_draft_must_pass():
    assert compare_draft.compare(run(mode="draft"), None)
    assert compare_draft.compare(run(outcome="passed", mode="draft",
                                     tests=[{"nodeid": "t::a", "outcome": "passed", "properties": {}}]), None) == []


def test_a_changed_negative_control_query_is_refused():
    d = run(mode="draft")
    d["tests"][0]["properties"]["negative_control"][0]["query_sha256"] = "other"
    assert any("INV-02" in p for p in compare_draft.compare(d, run()))


def test_main_exit_codes(tmp_path, monkeypatch):
    import json
    monkeypatch.setattr(compare_draft, "ROOT", tmp_path)
    assert compare_draft.main([]) == 2
    assert compare_draft.main(["f"]) == 2  # no qa-runs/f
    (tmp_path / "qa-runs" / "f" / "run-results").mkdir(parents=True)
    assert compare_draft.main(["f"]) == 2  # no draft
    drafts = tmp_path / "test-results" / "db-draft" / "f"
    drafts.mkdir(parents=True)
    (tmp_path / "qa-runs" / "f" / "run-results" / "run-1.json").write_text(json.dumps(run()), encoding="utf-8")
    (drafts / "run-2.json").write_text(json.dumps(run(mode="draft")), encoding="utf-8")
    assert compare_draft.main(["f"]) == 0
    bad = run(mode="draft")
    bad["tests"][0]["outcome"] = "failed"
    (drafts / "run-3.json").write_text(json.dumps(bad), encoding="utf-8")
    assert compare_draft.main(["f"]) == 1


def test_latest_skips_invalid_and_draft_runs(tmp_path):
    import json
    for name, r in (("run-1.json", run()), ("run-2.json", run(outcome="invalid-leak", valid=False)),
                    ("run-3.json", run(mode="draft"))):
        r["run_id"] = name
        (tmp_path / name).write_text(json.dumps(r), encoding="utf-8")
    assert compare_draft.latest(tmp_path, valid_only=True)["run_id"] == "run-1.json"
    assert compare_draft.latest(tmp_path)["run_id"] == "run-3.json"
