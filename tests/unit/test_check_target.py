"""Target guard (C-47): only database servers listed in qa-targets.json; every connection of the scripts goes through it."""
import json

import pytest

import check_target
from lib import env


@pytest.fixture
def targets(tmp_path):
    (tmp_path / "qa-targets.json").write_text(json.dumps({
        "targets": [{"origin": "postgresql://127.0.0.1:55432", "role": "test"}], "loopbackAliases": True}), encoding="utf-8")
    return tmp_path


def test_listed_target_is_allowed(targets):
    env.assert_target("127.0.0.1", 55432, root=targets)
    env.assert_target("localhost", 55432, root=targets)  # loopback alias


@pytest.mark.parametrize("host,port", [("db.example.com", 5432), ("127.0.0.1", 5432), ("10.0.0.5", 55432)])
def test_unlisted_target_is_refused(targets, host, port):
    with pytest.raises(env.TargetError):
        env.assert_target(host, port, root=targets)


def test_missing_or_malformed_list_is_refused(tmp_path):
    with pytest.raises(env.TargetError):
        env.assert_target("127.0.0.1", 55432, root=tmp_path)
    (tmp_path / "qa-targets.json").write_text('{"targets": ["postgresql://127.0.0.1:55432"]}', encoding="utf-8")
    with pytest.raises(env.TargetError, match="origin"):
        env.assert_target("127.0.0.1", 55432, root=tmp_path)


def test_cli_exit_codes(targets, capsys):
    assert check_target.main(["postgresql://127.0.0.1:55432"], root=targets) == 0
    assert check_target.main(["postgresql://db.example.com:5432"], root=targets) == 1
    assert check_target.main([], root=targets) == 2


def test_connection_parameters_never_print_the_password(monkeypatch):
    monkeypatch.setenv("QA_DB_TEST_PASSWORD", "x" * 12)
    p = env.conn_params("test", "pagila")
    assert p["user"] == "qa_test" and p["dbname"] == "pagila"
    assert "x" * 12 not in env.describe(p)
