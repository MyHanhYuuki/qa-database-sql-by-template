"""Outcome of a run from the pytest report and the baselines, code hash, run id (tooling-database-sql.md section 4).

Order of the outcome (the first that applies wins):
  run-error               the report cannot be trusted: pytest exit 2-5, no test, collected != reported, error in
                          setup / teardown, test without TC id, exit code inconsistent with the results, a framework
                          fixture defined outside tests/conftest.py or another conftest.py (lib/pytest_record.py)
  invalid-dirty-template  baseline of the fresh copy differs from the row counts pinned in db/snapshots.json, or from
                          the content hash recorded when the template was loaded (test-results/snapshots/)
  invalid-leak            baseline after the tests differs from before (rows, content, new table, catalog of user
                          objects: schema, function, view, sequence, trigger, owner), or a disposable database was left
  failed                  a test failed (xpassed counts as failed: xfail_strict)
  incomplete              a test was skipped or xfailed: never a pass
  passed                  every test passed and the run is valid
Only passed, failed and incomplete are valid runs; build_rtm.py ignores the others."""
import hashlib
from datetime import datetime, timezone
from pathlib import Path

VALID = ("passed", "failed", "incomplete")
COUNTED = ("passed", "failed", "skipped", "xfailed", "xpassed", "error")


def run_id(now=None):
    return "run-" + (now or datetime.now(timezone.utc)).strftime("%Y%m%dT%H%M%SZ")


def counts_of(snapshot):
    """Row count per table; keys starting with # (the catalog entry of dbutil.snapshot) are not tables."""
    return {k: v["rows"] for k, v in snapshot.items() if not k.startswith("#")}


def diff(before, after):
    keys = sorted(set(before) | set(after))
    return {k: {"before": before.get(k), "after": after.get(k)} for k in keys if before.get(k) != after.get(k)}


def evaluate(report, expected_counts, baseline_before, baseline_after, leftover_dbs=(), expected_baseline=None):
    tests = (report or {}).get("tests") or []
    status = (report or {}).get("exitstatus")
    by = {k: sum(1 for t in tests if t["outcome"] == k) for k in COUNTED}
    errors = []
    if report is None:
        errors.append("không có báo cáo của pytest")
    else:
        if status not in (0, 1):
            errors.append(f"pytest thoát {status} (2 dừng giữa chừng, 3 lỗi nội bộ, 4 sai tham số, 5 không có test)")
        if not tests:
            errors.append("không test nào chạy")
        if report.get("collected") != len(tests):
            errors.append(f"pytest thu {report.get('collected')} test, báo cáo có {len(tests)}")
        errors += [f"lỗi ở setup / teardown: {t['nodeid']}" for t in tests if t["outcome"] == "error"]
        errors += [f"test không có mã TC: {t['nodeid']}" for t in tests if not t.get("tc")]
        errors += [f"khung bị thay: {v}" for v in report.get("framework_violations") or []]
        failing = by["failed"] + by["xpassed"]
        if status == 1 and not failing and not by["error"]:
            errors.append("pytest thoát 1 nhưng không test nào hỏng")
        if status == 0 and failing:
            errors.append("pytest thoát 0 nhưng có test hỏng")
    dirty = []
    for ds, snap in sorted(baseline_before.items()):
        want = expected_counts.get(ds)
        if want is None:
            dirty.append(f"{ds}: không có số dòng ghim trong db/snapshots.json")
        elif counts_of(snap) != want:
            dirty.append(f"{ds}: bản sao mới khác số dòng ghim ({len(diff(want, counts_of(snap)))} bảng lệch)")
        elif (expected_baseline or {}).get(ds) is not None and snap != expected_baseline[ds]:
            dirty.append(f"{ds}: bản sao mới khác nội dung lúc nạp ({', '.join(sorted(diff(expected_baseline[ds], snap)))})")
    bdiff = {ds: d for ds in sorted(set(baseline_before) | set(baseline_after))
             if (d := diff(baseline_before.get(ds, {}), baseline_after.get(ds, {})))}
    leak = [f"{ds}: baseline sau khác trước ở {', '.join(sorted(d))}" for ds, d in bdiff.items()]
    leak += [f"CSDL tạo trong lần chạy chưa xoá: {x}" for x in leftover_dbs]
    if errors:
        outcome, reasons = "run-error", errors
    elif dirty:
        outcome, reasons = "invalid-dirty-template", dirty
    elif leak:
        outcome, reasons = "invalid-leak", leak
    elif by["failed"] or by["xpassed"]:
        outcome, reasons = "failed", []
    elif by["skipped"] or by["xfailed"]:
        outcome, reasons = "incomplete", [f"{by['skipped']} skipped, {by['xfailed']} xfailed: không tính là đạt"]
    else:
        outcome, reasons = "passed", []
    return {"outcome": outcome, "valid": outcome in VALID, "reasons": reasons, "baseline_diff": bdiff,
            "results": {k: v for k, v in by.items()}, "total": len(tests)}


def exit_code(result):
    return {"passed": 0, "failed": 1, "incomplete": 1}.get(result["outcome"], 3)


# Files that decide what a run does; their hash ties a result to the code that produced it (build_rtm.py, C-05).
CODE_PATHS = ("tests", "scripts", "db", "pyproject.toml", "requirements-lock.txt", "docker-compose.yml")
SKIP_PARTS = {"__pycache__", "downloads", ".pytest_cache"}


def code_files(root):
    root = Path(root)
    out = []
    for p in CODE_PATHS:
        q = root / p
        files = [q] if q.is_file() else sorted(x for x in q.rglob("*") if x.is_file()) if q.is_dir() else []
        out += [f for f in files if not SKIP_PARTS & set(f.relative_to(root).parts) and f.suffix != ".pyc"]
    return out


def code_hash(root):
    h = hashlib.sha256()
    for f in code_files(root):
        h.update(f.relative_to(root).as_posix().encode() + b"\0")
        h.update(f.read_bytes().replace(b"\r\n", b"\n") + b"\0")
    return h.hexdigest()
