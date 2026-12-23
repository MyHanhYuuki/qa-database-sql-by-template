#!/usr/bin/env python3
"""Document checker of a database project: python scripts/check_docs.py [feature]
(default: every folder of qa-runs/ plus README.md, CLAUDE.md, docs/). Mechanical defects only, before the qa-reviewer.

Checks (❌ error, exit 1; ⚠️ warning):
   1 line endings: CRLF in md / csv / json
   2 relative markdown links: the target exists inside the project
   3 test-cases.csv: header equal to the frame (lib/csvutil.py TC_HEADER, tooling section 5), no row longer than it
   4 ids: TC-xxx well formed and unique; linked_ac points to an AC-n of requirement/requirement.md; invariant points to
     an INV-nn of casebook.md; data_layer is snapshot, transaction or disposable
   5 casebook.md (frame of template-casebook-database-sql.md): every "## INV-nn." section has the labels Nguồn,
     Đối tượng, Trạng thái, TC, a ```sql block (the violation query) and a negative control ("Đối chứng âm" paragraph)
   6 gates: an official run record needs Chốt HITL #0 (intake.md), #1 (q-and-a.md), #2 (data-plan.md) filled (lib/gates.py,
     the same check as run_tests.py --official)
   7 privacy: e-mail addresses outside reserved test domains, machine paths of a user folder
   8 run records: no password (key or inside a connection URL), mode official under run-results/
  11 body layout (warning): a placeholder bound to a pipeline step outside "## Lịch sử thay đổi"; headings and files
     under reviews/ are skipped (doc-standard-core.md section 15; same expression as the kit checker)."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import gates  # noqa: E402
from lib.csvutil import DATA_LAYERS, TC_HEADER, read_csv, split  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
# Same literal as tools/check-kit.mjs of the kit, character for character (written in JavaScript syntax; translated below).
STEP_PLACEHOLDER = r"/(?<!\p{L})(?:(?:chờ|đợi|đọc|bổ sung|quan sát|điền|xem lại|cập nhật)(?: lại)? (?:ở |tại |sau |đến |tới )?bước \[?\d|(?:chờ|đợi) (?:đến |tới |sau )?(?:lúc|khi) viết (?:code|script)|sẽ (?:\p{L}+ ){1,3}(?:ở |tại |sau )bước \[?\d)/iu"
STEP_RE = re.compile(STEP_PLACEHOLDER[1:STEP_PLACEHOLDER.rindex("/")].replace(r"\p{L}", r"[^\W\d_]"), re.I)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
RESERVED = re.compile(r"@([a-z0-9-]+\.)*(example\.(com|net|org)|test|invalid|example|localhost)$|@users\.noreply\.github\.com$", re.I)
MACHINE_PATH = re.compile(r"\b[A-Za-z]:[\\/](Users|Documents and Settings)[\\/][^\\/\s]+|/(home|Users)/[a-z][\w.-]*/")
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
PASSWORD = re.compile(r"postgres(?:ql)?://[^/\s:@\"]+:[^@\s\"]+@|\"(?:password|passwd|pwd)\"\s*:", re.I)
CASEBOOK_LABELS = ("Nguồn", "Đối tượng", "Trạng thái", "TC")


def files_of(root, rel):
    p = Path(root) / rel
    if p.is_file():
        return [rel]
    if not p.is_dir():
        return []
    return [x.relative_to(root).as_posix() for x in sorted(p.rglob("*")) if x.is_file() and ".git" not in x.parts]


def check(root=ROOT, feature=None):
    root = Path(root)
    errors, warns = [], []
    qa = root / "qa-runs"
    features = [feature] if feature else sorted(d.name for d in qa.iterdir() if d.is_dir()) if qa.is_dir() else []
    files = [f for ft in features for f in files_of(root, f"qa-runs/{ft}")]
    if not feature:
        files += [f for x in ("README.md", "CLAUDE.md", "docs") for f in files_of(root, x)]
    for f in [x for x in files if x.endswith((".md", ".csv", ".json"))]:
        raw = (root / f).read_bytes()
        if b"\r\n" in raw:
            errors.append(f"1 {f}: CRLF (lưu LF)")
        lines = raw.decode("utf-8", "replace").replace("\r", "").split("\n")
        for i, line in enumerate(lines, 1):
            for m in EMAIL.finditer(line):
                if not RESERVED.search(m.group(0)):
                    errors.append(f"7 {f}:{i}: email {m.group(0)} (riêng tư)")
            if MACHINE_PATH.search(line):
                errors.append(f"7 {f}:{i}: đường dẫn máy có tên người dùng")
        if f.endswith(".json") and "/run-results/" in f:
            text = "\n".join(lines)
            if PASSWORD.search(text):
                errors.append(f"8 {f}: có mật khẩu (khoá password hay URL kết nối có mật khẩu)")
            try:
                if json.loads(text).get("mode") != "official":
                    errors.append(f"8 {f}: mode khác official trong run-results/")
            except ValueError:
                errors.append(f"8 {f}: JSON hỏng")
        if not f.endswith(".md"):
            continue
        fence = history = False
        record_doc = "/reviews/" in f"/{f}"
        for i, line in enumerate(lines, 1):
            if re.match(r"^\s*(```|~~~)", line):
                fence = not fence
                continue
            if fence:
                continue
            if line.startswith("## "):
                history = bool(re.match(r"^## (Lịch sử thay đổi|Change history)", line, re.I))
            for m in LINK.finditer(re.sub(r"`[^`]*`", "", line)):
                target = m.group(1)
                if re.match(r"^(https?:|mailto:|#)", target):
                    continue
                q = (root / f).parent / target.split("#")[0]
                try:
                    inside = q.resolve().is_relative_to(root.resolve())
                except OSError:
                    inside = False
                if not inside:
                    errors.append(f"2 {f}:{i}: link {target} ra ngoài đồ án")
                elif not q.exists():
                    errors.append(f"2 {f}:{i}: link {target} gãy")
            if not history and not record_doc and not line.lstrip().startswith("#") and STEP_RE.search(re.sub(r"`[^`]*`", "``", line)):
                warns.append(f"11 {f}:{i}: chữ hẹn theo bước (ghi trạng thái hiện tại, doc-standard-core.md mục 15)")
    for ft in features:
        errors += check_feature(root, ft)
    return errors, warns


def check_feature(root, ft):
    errors = []
    base = root / "qa-runs" / ft
    acs, invs = set(), set()
    req = base / "requirement" / "requirement.md"
    if req.is_file():
        acs = set(re.findall(r"^(?:- \*\*|\|\s*|#+\s*)(AC-\d+)\b", req.read_text(encoding="utf-8"), re.M))
    cb = base / "casebook.md"
    if cb.is_file():
        text = cb.read_text(encoding="utf-8").replace("\r", "")
        blocks = re.split(r"^## ", text, flags=re.M)[1:]
        for b in blocks:
            m = re.match(r"(INV-\d{2})\.", b)
            if not m:
                continue
            invs.add(m.group(1))
            for lab in CASEBOOK_LABELS:
                if not re.search(rf"^- \*\*{re.escape(lab)}\*\*:", b, re.M):
                    errors.append(f"5 qa-runs/{ft}/casebook.md: {m.group(1)} thiếu nhãn **{lab}**")
            if not re.search(r"^```sql\s*$", b, re.M):
                errors.append(f"5 qa-runs/{ft}/casebook.md: {m.group(1)} thiếu khối ```sql của truy vấn vi phạm")
            if not re.search(r"^Đối chứng âm\b", b, re.M):
                errors.append(f"5 qa-runs/{ft}/casebook.md: {m.group(1)} thiếu đối chứng âm")
    tcf = base / "test-cases.csv"
    if tcf.is_file():
        header, rows = read_csv(tcf)
        if tuple(header) != TC_HEADER:
            errors.append(f"3 qa-runs/{ft}/test-cases.csv: dòng tiêu đề khác khuôn ({len(header)} cột, khuôn {len(TC_HEADER)})")
        seen = set()
        for n, r in enumerate(rows, 2):
            where = f"qa-runs/{ft}/test-cases.csv:{n}"
            if None in r:
                errors.append(f"3 {where}: dòng nhiều ô hơn tiêu đề")
            tc = r.get("tc_id", "")
            if not re.fullmatch(r"TC-\d{3}", tc or ""):
                errors.append(f"4 {where}: tc_id {tc!r} sai dạng TC-xxx")
            elif tc in seen:
                errors.append(f"4 {where}: {tc} lặp")
            seen.add(tc)
            for ac in split(r.get("linked_ac")):
                if acs and ac not in acs:
                    errors.append(f"4 {where}: {ac} không có trong requirement/requirement.md")
            for inv in split(r.get("invariant")):
                if inv not in invs:
                    errors.append(f"4 {where}: {inv} không có trong casebook.md")
            if r.get("data_layer") and r["data_layer"] not in DATA_LAYERS:
                errors.append(f"4 {where}: data_layer {r['data_layer']!r} ngoài {', '.join(DATA_LAYERS)}")
    rr = base / "run-results"
    official = rr.is_dir() and any(rr.glob("run-*.json"))
    if official:
        errors += [f"6 {x}" for x in gates.gate_issues(root, ft)]
    return errors


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    errors, warns = check(ROOT, argv[0] if argv else None)
    for e in errors:
        print(f"❌ {e}")
    for w in warns:
        print(f"⚠️ {w}")
    print(f"check_docs: {len(errors)} lỗi, {len(warns)} cảnh báo")
    return 1 if errors else 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
