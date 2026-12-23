#!/usr/bin/env python3
"""Compare the latest draft run of a feature with its latest valid official run: python scripts/compare_draft.py <feature>

Why: CI runs a draft of every feature (official runs need the human gates and happen on a local machine). A feature whose
official run found bugs fails its draft as well, so the exit code of the draft alone keeps CI red for as long as the
bugs stay open, and a red CI that is always red hides a new failure. CI therefore asks a stricter question: does the
draft reproduce the official run, test by test?
- the draft is valid (outcome passed, failed or incomplete; run-error, invalid-dirty-template, invalid-leak fail here);
- the draft has the same tests (nodeid) as the official run, each with the same outcome (a test that now passes is a
  difference too: the bug may be fixed, the official run must be repeated, not the draft accepted);
- a test that fails in both fails at the same place with the same exception (signature "file:line: Exception" of the
  run record, path separators made equal), so another cause behind an already red test is a difference too;
- every invariant recorded by neg in the official run is recorded again in the draft with the same query hash;
- x/N of repeated tests is printed for both runs; only the outcome of the test decides (x/N of a race may vary).
No valid official run yet: the draft must have passed (as without this script).
Exit 0 same, 1 differs or the draft is not valid, 2 wrong input (no draft, unknown feature)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALID = ("passed", "failed", "incomplete")


def latest(folder, valid_only=False):
    runs = []
    for p in sorted(Path(folder).glob("run-*.json")):
        try:
            r = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if not valid_only or (r.get("valid") and r.get("outcome") in VALID and r.get("mode") == "official"):
            runs.append(r)
    return runs[-1] if runs else None


def signature(test):
    """Where and how a failed test failed: 'file:line: Exception' of the run record, same on Windows and Linux."""
    if test.get("outcome") == "passed":
        return None
    return (test.get("message") or "").replace("\\", "/").strip()


def by_test(run):
    out = {}
    for t in run.get("tests", []):
        negs = sorted((n.get("invariant"), n.get("query_sha256"))
                      for n in t.get("properties", {}).get("negative_control", []))
        out[t["nodeid"]] = {"outcome": t.get("outcome"), "neg": negs, "signature": signature(t),
                            "x_of_n": [(r.get("x"), r.get("n")) for r in t.get("properties", {}).get("x_of_n", [])]}
    return out


def compare(draft, official):
    problems = []
    if draft.get("outcome") not in VALID or not draft.get("valid"):
        return [f"lần nháp {draft.get('run_id')} không hợp lệ: {draft.get('outcome')} {draft.get('reasons')}"]
    if official is None:
        if draft.get("outcome") != "passed":
            problems.append(f"chưa có lần chính thức hợp lệ, lần nháp phải đạt: {draft.get('outcome')}")
        return problems
    d, o = by_test(draft), by_test(official)
    for nodeid in sorted(set(o) - set(d)):
        problems.append(f"thiếu ở lần nháp: {nodeid}")
    for nodeid in sorted(set(d) - set(o)):
        problems.append(f"không có ở lần chính thức: {nodeid}")
    for nodeid in sorted(set(d) & set(o)):
        if d[nodeid]["outcome"] != o[nodeid]["outcome"]:
            problems.append(f"{nodeid}: chính thức {o[nodeid]['outcome']}, nháp {d[nodeid]['outcome']}")
        elif d[nodeid]["signature"] != o[nodeid]["signature"]:
            problems.append(f"{nodeid}: hỏng ở chỗ khác: chính thức {o[nodeid]['signature']!r}, "
                            f"nháp {d[nodeid]['signature']!r}")
        missing = [n for n in o[nodeid]["neg"] if n not in d[nodeid]["neg"]]
        if missing:
            problems.append(f"{nodeid}: đối chứng âm của lần chính thức không có ở lần nháp: {missing}")
    return problems


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("Dùng: python scripts/compare_draft.py <feature>")
        return 2
    feature = argv[0]
    fdir = ROOT / "qa-runs" / feature
    if not fdir.is_dir():
        print(f"Không có qa-runs/{feature}/")
        return 2
    draft = latest(ROOT / "test-results" / "db-draft" / feature)
    if draft is None:
        print(f"Không có lần nháp của {feature} ở test-results/db-draft/")
        return 2
    official = latest(fdir / "run-results", valid_only=True)
    problems = compare(draft, official)
    ref = official["run_id"] if official else "chưa có lần chính thức"
    if official and official.get("code_hash") != draft.get("code_hash"):
        print(f"Lưu ý: code đã đổi sau {ref} (code_hash khác); RTM ghi kết quả cũ là Hết hiệu lực")
    for nodeid, v in sorted(by_test(draft).items()):
        if v["x_of_n"]:
            o = by_test(official).get(nodeid, {}).get("x_of_n") if official else None
            print(f"x/N {nodeid}: nháp {v['x_of_n']}, chính thức {o}")
    if problems:
        print(f"{feature}: lần nháp {draft['run_id']} khác {ref}:")
        for p in problems:
            print(f"  - {p}")
        return 1
    res = draft.get("results", {})
    print(f"{feature}: lần nháp {draft['run_id']} khớp {ref} từng test "
          f"({res.get('passed', 0)} passed, {res.get('failed', 0)} failed)")
    return 0


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
