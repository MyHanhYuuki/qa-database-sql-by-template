#!/usr/bin/env python3
"""Requirement traceability matrix: python scripts/build_rtm.py <feature>  ->  qa-runs/<feature>/rtm.md

Reads requirement.md (AC-n), test-cases.csv, casebook.md, run-results/run-*.json. A result counts only from a VALID
OFFICIAL run (outcome passed, failed or incomplete; never run-error, invalid-*, nor a draft).
Status of one test in one run:
  Passed                 passed; when its TCs have invariants in the invariant column of test-cases.csv (the source of
                         truth), the invariant marker of the test equals that column and the run record holds, for each
                         INV-nn, a negative control written by the neg fixture: 0 rows on the data, rows on the broken
                         data, 0 rows after the rollback, and the hash of the query it ran equal to the hash of the
                         ```sql block of INV-nn in casebook.md now
  Chưa đủ bằng chứng     passed, but one of the conditions above is missing
  Failed / Lỗi chạy / Failed (xfail) / Skipped
Status of a TC: every test mapped to it in every valid official run of the current code_hash counts and the worst wins
(Failed > Lỗi chạy > Failed (xfail) > Skipped > Chưa đủ bằng chứng > Passed). Two or more runs of the same code are
listed one by one under "chạy lại cùng code": running the same code again never hides an earlier result (executor-sql).
x/N add up over those runs. Only results of another code_hash: Hết hiệu lực (C-05). No valid official run: Chưa chạy.
An AC is "Đạt" only when it has TCs and every one is Passed. Exit 0; 1 when the feature folder or CSV is missing."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import casebook, record  # noqa: E402
from lib.csvutil import read_csv, split  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
AC_DEF = re.compile(r"^(?:- \*\*|\|\s*|#+\s*)(AC-\d+)\b")
STATUS = {"passed": "Passed", "failed": "Failed", "xpassed": "Failed", "xfailed": "Failed (xfail)", "skipped": "Skipped",
          "error": "Lỗi chạy"}
ORDER = ("Failed", "Lỗi chạy", "Failed (xfail)", "Skipped", "Chưa đủ bằng chứng", "Passed")  # worst first


def worst(statuses):
    known = [s for s in statuses if s in ORDER]
    return min(known, key=ORDER.index) if known else "Lỗi chạy"


def test_status(t, csv_inv, inv_hash):
    """(status, note) of one test of a valid official run (module docstring)."""
    status = STATUS.get(t.get("outcome"), "Lỗi chạy")
    if status != "Passed":
        return status, ""
    want = set().union(*[csv_inv.get(tc, set()) for tc in t.get("tc", [])])
    marker = set(t.get("invariant", []))
    if marker != want:
        return "Chưa đủ bằng chứng", f"marker invariant {sorted(marker)} khác test-cases.csv {sorted(want)}"
    recs = [r for r in t.get("properties", {}).get("negative_control", []) if isinstance(r, dict)]
    for inv in sorted(want):
        ok = [r for r in recs if r.get("invariant") == inv and r.get("before") == 0 and r.get("after") == 0
              and isinstance(r.get("broken"), int) and r["broken"] > 0]
        if not ok:
            return "Chưa đủ bằng chứng", f"{inv}: không có đối chứng âm đỏ do fixture neg ghi"
        if not inv_hash.get(inv) or all(r.get("query_sha256") != inv_hash[inv] for r in ok):
            return "Chưa đủ bằng chứng", f"{inv}: truy vấn đã chạy khác khối sql của casebook.md"
    return "Passed", ""


def results_by_tc(runs, code_hash, csv_inv=None, inv_hash=None):
    """{TC: status, tests passed/total, runs, x/N, note} over every valid official run (module docstring)."""
    csv_inv, inv_hash = csv_inv or {}, inv_hash or {}
    per = {}  # tc -> [(run_id, current code, [(status, note) per test], [x_of_n])]
    for run in sorted(runs, key=lambda r: r.get("run_id", "")):
        if run.get("mode") != "official" or not run.get("valid"):
            continue
        seen = {}
        for t in run.get("tests", []):
            st = test_status(t, csv_inv, inv_hash)
            for tc in t.get("tc", []):
                e = seen.setdefault(tc, ([], []))
                e[0].append(st)
                e[1].extend(t.get("properties", {}).get("x_of_n", []))
        for tc, (tests, reps) in seen.items():
            per.setdefault(tc, []).append((run["run_id"], run.get("code_hash") == code_hash, tests, reps))
    res = {}
    for tc, items in per.items():
        cur = [x for x in items if x[1]]
        if not cur:
            res[tc] = {"status": "Hết hiệu lực", "tests": "–", "runs": [x[0] for x in items], "run_id": items[-1][0],
                       "x_of_n": "", "note": "kết quả của code cũ: chạy lại"}
            continue
        per_run = [(rid, worst([s for s, _ in tests]), sum(1 for s, _ in tests if s == "Passed"), len(tests))
                   for rid, _, tests, _ in cur]
        notes = sorted({n for _, _, tests, _ in cur for _, n in tests if n})
        if len(per_run) > 1:
            notes.insert(0, "chạy lại cùng code: " + " → ".join(f"{s} {p}/{n}" for _, s, p, n in per_run))
        reps = {}
        for _, _, _, xs in cur:
            for x in xs:
                a = reps.setdefault(x.get("what", ""), [0, 0])
                a[0] += x["x"]
                a[1] += x["n"]
        res[tc] = {"status": worst([r[1] for r in per_run]),
                   "tests": f"{sum(r[2] for r in per_run)}/{sum(r[3] for r in per_run)}",
                   "runs": [r[0] for r in per_run], "run_id": per_run[-1][0],
                   "x_of_n": "; ".join(f"{x}/{n} {w}".strip() for w, (x, n) in reps.items()), "note": "; ".join(notes)}
    return res


def cell(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ")


def build(root, feature):
    fdir = Path(root) / "qa-runs" / feature
    if not (fdir / "test-cases.csv").is_file():
        raise FileNotFoundError(f"qa-runs/{feature}/test-cases.csv")
    acs = []
    req = fdir / "requirement" / "requirement.md"
    if req.is_file():
        for line in req.read_text(encoding="utf-8").splitlines():
            m = AC_DEF.match(line)
            if m and m.group(1) not in acs:
                acs.append(m.group(1))
    _, rows = read_csv(fdir / "test-cases.csv")
    csv_inv = {r["tc_id"]: set(split(r.get("invariant"))) for r in rows}
    inv_hash = {k: casebook.query_hash(v) for k, v in casebook.queries(fdir / "casebook.md").items() if v}
    runs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((fdir / "run-results").glob("run-*.json"))]
    res = results_by_tc(runs, record.code_hash(root), csv_inv, inv_hash)
    warns = [f"{tc} có kết quả nhưng không có trong test-cases.csv" for tc in res if tc not in {r['tc_id'] for r in rows}]
    lines = [f"# RTM của feature {feature}", "",
             "Ma trận truy vết AC → TC → kết quả lần chạy chính thức hợp lệ, sinh bằng `scripts/build_rtm.py`; không sửa tay.", "",
             f"- **Lần chạy đọc được**: {len(runs)}, hợp lệ chính thức {sum(1 for r in runs if r.get('mode') == 'official' and r.get('valid'))}",
             f"- **AC**: {len(acs)}; TC {len(rows)}",
             "- **Luật**: mọi test của TC trong mọi lần chạy chính thức hợp lệ của code hiện tại, xấu nhất thắng; "
             "bất biến theo cột invariant của CSV, cần đối chứng âm đỏ của fixture neg",
             "", "## Theo AC", "", "| AC | TC | Kết quả TC | Kết luận AC |", "|---|---|---|---|"]
    for ac in acs:
        tcs = [r["tc_id"] for r in rows if ac in split(r.get("linked_ac"))]
        st = [res.get(tc, {}).get("status", "Chưa chạy") for tc in tcs]
        verdict = "Đạt" if tcs and all(s == "Passed" for s in st) else "Không đạt" if any(s.startswith("Failed") for s in st) else "Cần xem lại"
        lines.append(f"| {ac} | {', '.join(tcs) or '–'} | {', '.join(st) or '–'} | {verdict} |")
    lines += ["", "## Chi tiết", "",
              "| TC | Tiêu đề | Đối tượng | Lớp dữ liệu | Bất biến | Kết quả | Test đạt | x/N | Lần chạy | Ghi chú |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        x = res.get(r["tc_id"], {})
        lines.append(f"| {r['tc_id']} | {cell(r.get('title'))} | {cell(r.get('object'))} | {cell(r.get('data_layer'))} | "
                     f"{cell(r.get('invariant'))} | {x.get('status', 'Chưa chạy')} | {x.get('tests', '–')} | "
                     f"{cell(x.get('x_of_n')) or '–'} | {', '.join(x.get('runs', [])) or '–'} | {cell(x.get('note')) or '–'} |")
        if not x and r.get("automation_feasibility") == "automatable":
            warns.append(f"{r['tc_id']} automatable chưa có kết quả hợp lệ")
    if warns:
        lines += ["", "## Cảnh báo", ""] + [f"- {w}" for w in warns]
    (fdir / "rtm.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return res, warns


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 1:
        print("Cần đúng một tham số: <feature>")
        return 2
    try:
        res, warns = build(ROOT, argv[0])
    except FileNotFoundError as e:
        print(f"Không có {e}")
        return 1
    print(f"rtm: qa-runs/{argv[0]}/rtm.md, {len(res)} TC có kết quả, {len(warns)} cảnh báo")
    return 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
