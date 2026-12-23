"""Red cases of scripts/check_docs.py on a feature folder built in a temporary directory; the example feature passes."""
import json
import shutil
from pathlib import Path

import pytest

import check_docs
from lib.csvutil import TC_HEADER

ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def proj(tmp_path):
    shutil.copytree(ROOT / "qa-runs" / "example", tmp_path / "qa-runs" / "example")
    return tmp_path


def codes(proj, kind=0):
    return sorted({m.split(" ")[0] for m in check_docs.check(proj, "example")[kind]})


def edit(p, old, new):
    text = p.read_text(encoding="utf-8")
    assert old in text, old
    p.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")


def test_example_feature_has_no_error(proj):
    assert check_docs.check(proj, "example")[0] == []


def test_1_crlf(proj):
    p = proj / "qa-runs/example/casebook.md"
    p.write_bytes(p.read_bytes().replace(b"\n", b"\r\n"))
    assert "1" in codes(proj)


def test_2_broken_relative_link(proj):
    with open(proj / "qa-runs/example/data-plan.md", "a", encoding="utf-8") as f:
        f.write("\n- Xem [thiếu](khong-co.md).\n")
    assert "2" in codes(proj)


def test_3_csv_header_differs_from_the_frame(proj):
    edit(proj / "qa-runs/example/test-cases.csv", ",invariant\n", ",invariants\n")
    assert "3" in codes(proj)


def test_4_tc_linked_to_unknown_ac_or_invariant(proj):
    p = proj / "qa-runs/example/test-cases.csv"
    rows = p.read_text(encoding="utf-8").splitlines()
    assert rows[0] == ",".join(TC_HEADER)
    p.write_text("\n".join([rows[0], rows[1].replace("AC-1", "AC-99", 1)] + rows[2:]) + "\n", encoding="utf-8")
    assert "4" in codes(proj)
    shutil.copy(ROOT / "qa-runs/example/test-cases.csv", p)
    edit(p, ",INV-01\n", ",INV-77\n")
    assert "4" in codes(proj)


@pytest.mark.parametrize("old,new", [("Đối chứng âm (", "Ghi chú ("), ("```sql", "```text"), ("- **Nguồn**:", "- **Gốc**:")])
def test_5_invariant_without_negative_control_query_or_label(proj, old, new):
    edit(proj / "qa-runs/example/casebook.md", old, new)
    assert codes(proj) == ["5"]


def test_6_official_run_with_unfilled_gate(proj):
    rr = proj / "qa-runs/example/run-results"
    rr.mkdir()
    (rr / "run-20261223T000000Z.json").write_text(json.dumps({"mode": "official", "run_id": "run-20261223T000000Z"}), encoding="utf-8")
    assert "6" in codes(proj)


def test_7_privacy(proj):
    with open(proj / "qa-runs/example/data-plan.md", "a", encoding="utf-8") as f:
        f.write("\n- Liên hệ: someone" + "@" + "realcompany.vn\n")  # built at run time: no real-looking address in the file
    assert "7" in codes(proj)


def test_8_run_record_with_password(proj):
    rr = proj / "qa-runs/example/run-results"
    rr.mkdir()
    (rr / "run-x.json").write_text(json.dumps({"mode": "official", "dsn": "postgresql://qa_test:pw@127.0.0.1/x"}), encoding="utf-8")
    assert "8" in codes(proj)


def test_11_step_placeholder_is_a_warning(proj):
    with open(proj / "qa-runs/example/data-plan.md", "a", encoding="utf-8") as f:
        f.write("\n- Số dòng: chờ bước 4.\n")
    assert "11" in codes(proj, kind=1)


def test_step_placeholder_matches_the_kit_expression():
    # Same literal as tools/check-kit.mjs (K20 compares the two lines); \p{L} is translated for Python re
    assert check_docs.STEP_RE.search("quan sát ở bước 3")
    assert not check_docs.STEP_RE.search("đã chốt ở HITL #1")
