"""Red cases of run_tests.py before any database work: flags, human gates, uncommitted run files (FG-40 onwards)."""
import shutil
import subprocess

import pytest

import run_tests
from lib import gates

FILLED = {
    "intake.md": "- **Chốt HITL #0**: 2026-12-23, người duyệt\n",
    "q-and-a.md": "- **Chốt HITL #1**: 2026-12-23, người duyệt\n",
    "data-plan.md": "- **Chốt HITL #2**: 2026-12-23, người duyệt\n",
}


def feature(tmp_path, files=FILLED):
    d = tmp_path / "qa-runs" / "f1"
    d.mkdir(parents=True)
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    return tmp_path


@pytest.mark.parametrize("argv", [["f1"], ["f1", "--official", "--draft"]])
def test_fg40_mode_flag_must_be_exactly_one(argv):
    with pytest.raises(SystemExit) as e:
        run_tests.parse_args(argv)
    assert e.value.code == 2


def test_fg40_control_one_flag_is_accepted():
    assert run_tests.parse_args(["f1", "--draft"]).mode == "draft"


@pytest.mark.parametrize("missing", ["intake.md", "q-and-a.md", "data-plan.md"])
def test_fg41_each_unfilled_gate_blocks_an_official_run(tmp_path, missing):
    files = dict(FILLED)
    files[missing] = files[missing].split(":")[0] + ": <ngày, người duyệt>\n"
    issues = gates.gate_issues(feature(tmp_path, files), "f1")
    assert len(issues) == 1 and missing in issues[0]


def test_fg41_missing_gate_file_blocks_and_filled_gates_open(tmp_path):
    root = feature(tmp_path, {"intake.md": FILLED["intake.md"]})
    assert len(gates.gate_issues(root, "f1")) == 2
    assert gates.gate_issues(feature(tmp_path / "b"), "f1") == []


def test_fg41_empty_label_value_is_not_filled(tmp_path):
    files = dict(FILLED, **{"q-and-a.md": "- **Chốt HITL #1**:\n"})
    assert len(gates.gate_issues(feature(tmp_path, files), "f1")) == 1


@pytest.mark.skipif(shutil.which("git") is None, reason="git is required to check committed run files")
def test_fg42_uncommitted_run_file_blocks_an_official_run(tmp_path):
    root = feature(tmp_path)
    (root / "tests").mkdir()
    (root / "tests" / "test_a.py").write_text("x = 1\n", encoding="utf-8")
    git = lambda *a: subprocess.run(["git", "-C", str(root), *a], check=True, capture_output=True)  # noqa: E731
    git("init", "-q")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "add", "-A")
    git("-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", "init")
    assert gates.uncommitted(root, ["tests"]) == []
    (root / "tests" / "test_a.py").write_text("x = 2\n", encoding="utf-8")
    assert gates.uncommitted(root, ["tests"]) == ["tests/test_a.py"]
    (root / "tests" / "test_new.py").write_text("y = 1\n", encoding="utf-8")
    assert "tests/test_new.py" in gates.uncommitted(root, ["tests"])


def test_fg42_not_a_git_repository_blocks_an_official_run(tmp_path):
    assert gates.uncommitted(tmp_path, ["tests"]) == ["(không phải repo git)"]


@pytest.mark.parametrize("value", [
    # R8C-11: a value that is not "YYYY-MM-DD, approver" does not open an official run
    "chưa duyệt", "2026-12-23", "2026-13-40, người duyệt", "2026-12-23, chưa duyệt", "người duyệt, 2026-12-23",
    "2026-12-23, TBD",
])
def test_fg47_gate_value_must_be_a_date_and_an_approver(tmp_path, value):
    files = dict(FILLED, **{"intake.md": f"- **Chốt HITL #0**: {value}\n"})
    assert len(gates.gate_issues(feature(tmp_path, files), "f1")) == 1


def test_fg47_requirement_is_a_feature_file_that_must_be_committed():
    assert "requirement/requirement.md" in run_tests.FEATURE_FILES


def test_fg48_pytest_gets_no_admin_password_nor_libpq_password_source():
    # R8C-05: the pytest process cannot open a superuser connection: no admin password, no PG* variable, no pgpass file
    import os
    base = {"QA_DB_ADMIN_PASSWORD": "x", "QA_DB_TEST_PASSWORD": "t", "PGPASSWORD": "x", "pgpassfile": "f", "PGUSER": "postgres",
            "PATH": "p"}
    out = run_tests.pytest_env(base, {"QA_RUN_DB_PAGILA": "db"})
    assert out == {"QA_DB_TEST_PASSWORD": "t", "PATH": "p", "PGPASSFILE": os.devnull, "QA_RUN_DB_PAGILA": "db"}


def test_fg48_migrate_broker_refuses_a_wrong_token_and_a_database_other_than_disposable(monkeypatch):
    b = run_tests.MigrateBroker(".")
    try:
        assert b.serve({"token": "x", "direction": "up", "db": "qa_tmp_a"}) == (False, "token sai")
        assert not b.serve({"token": b.token, "direction": "drop", "db": "qa_tmp_a"})[0]
        monkeypatch.setattr(run_tests.dbutil, "list_dbs", lambda prefix: ["qa_tmp_a"])
        for db in ("pagila", "qa_run_x_pagila", "postgres", "qa_tmp_b"):
            assert not b.serve({"token": b.token, "direction": "up", "db": db})[0], db
    finally:
        b.server.server_close()


def test_fg54_container_must_run_the_pinned_image_on_the_target_port(monkeypatch):
    # R8C-12: docker exec of the loader reaches the same server as the guarded connections
    from lib import dockerutil
    monkeypatch.delenv("GITHUB_ACTIONS", raising=False)
    pin = "img@sha256:" + "a" * 64
    good = {"container": "qa-db", "repo_digests": [pin], "ports": {"5432/tcp": [{"HostIp": "127.0.0.1", "HostPort": "55432"}]}}
    assert dockerutil.verify(good, pin, "127.0.0.1", "55432") == []
    assert len(dockerutil.verify(good, pin, "127.0.0.1", "55433")) == 1
    assert len(dockerutil.verify({**good, "repo_digests": ["img@sha256:" + "b" * 64]}, pin, "127.0.0.1", "55432")) == 1
    wide = {**good, "ports": {"5432/tcp": [{"HostIp": "0.0.0.0", "HostPort": "55432"}]}}
    assert len(dockerutil.verify(wide, pin, "127.0.0.1", "55432")) == 1
    assert dockerutil.verify({"container": "qa-db", "error": "no such container"}, pin, "127.0.0.1", "55432")
    monkeypatch.setenv("QA_DOCKER_CONTEXT", "other")
    assert dockerutil.cmd("ps")[:3] == ["docker", "--context", "other"]
