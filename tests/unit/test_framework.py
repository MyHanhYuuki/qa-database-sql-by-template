"""Red cases of the framework guards that need a pytest run but no database (R8C-03, R8C-09): a child conftest.py or a
test module redefining a framework fixture makes the run record carry framework_violations (run-error); the statements
of an exploration file are split as written."""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import explore

ROOT = Path(__file__).resolve().parents[2]

TEST = '''import pytest

pytestmark = pytest.mark.feature("f1")


@pytest.mark.tc("TC-001")
def test_uses_neg(neg):
    assert neg
'''


def run_pytest(tmp_path, extra):
    (tmp_path / "tests").mkdir()
    shutil.copy(ROOT / "tests" / "conftest.py", tmp_path / "tests" / "conftest.py")
    shutil.copy(ROOT / "pyproject.toml", tmp_path / "pyproject.toml")
    for rel, text in {"tests/test_a.py": TEST, **extra}.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text, encoding="utf-8")
    out = tmp_path / "r.json"
    env = {**os.environ, "QA_RESULTS_FILE": str(out), "PYTHONDONTWRITEBYTECODE": "1",
           "PYTHONPATH": os.pathsep.join([str(ROOT / "scripts"), str(ROOT / "db")])}
    subprocess.run([sys.executable, "-m", "pytest", "tests", "-p", "lib.pytest_record", "-q", "--rootdir", str(tmp_path)],
                   cwd=tmp_path, env=env, capture_output=True, text=True)
    return json.loads(out.read_text(encoding="utf-8"))


def test_control_framework_fixture_of_tests_conftest_is_no_violation(tmp_path):
    assert run_pytest(tmp_path, {})["framework_violations"] == []


NEG = "\n".join(["", "", "@pytest.fixture", "def neg():", "    return lambda *a: [1]", ""])


@pytest.mark.parametrize("extra", [
    {"tests/sub/conftest.py": "import pytest" + NEG, "tests/sub/test_b.py": TEST},
    {"tests/test_a.py": TEST + NEG},
])
def test_fg56_framework_fixture_redefined_is_recorded_as_violation(tmp_path, extra):
    assert run_pytest(tmp_path, extra)["framework_violations"]


def test_fg60_exploration_file_split_into_statements():
    text = "-- note\nselect 1;\nselect ';' as x; -- end\n\nselect 2\n"
    assert explore.statements(text) == ["select 1", "select ';' as x", "select 2"]
