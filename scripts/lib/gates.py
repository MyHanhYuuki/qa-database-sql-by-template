"""Human gates of a feature and committed run files: checked by run_tests.py --official and check_docs.py (rule 6)."""
import re
import subprocess
from datetime import date
from pathlib import Path

# (file of qa-runs/<feature>/, label). Filled = the value is "YYYY-MM-DD, <approver>" (a real date, a name or role), no
# <…> placeholder and no word saying it is not approved (chưa, không duyệt, TBD …).
GATES = (
    ("intake.md", "Chốt HITL #0"),
    ("q-and-a.md", "Chốt HITL #1"),
    ("data-plan.md", "Chốt HITL #2"),
)


def label_line(path, name):
    if not Path(path).is_file():
        return None
    for line in Path(path).read_text(encoding="utf-8").replace("\r", "").split("\n"):
        if line.startswith(f"- **{name}**:"):
            return line
    return None


APPROVAL = re.compile(r"^(\d{4}-\d{2}-\d{2})\s*,\s*(\S.*)$")
NOT_APPROVED = re.compile(r"chưa|không|từ chối|tbd|todo|pending|\?", re.I)


def filled(line):
    if not line or re.search(r"<[^>]*>", line):
        return False
    m = APPROVAL.match(line.split(":", 1)[1].strip()) if ":" in line else None
    if not m or NOT_APPROVED.search(m.group(2)):
        return False
    try:
        date.fromisoformat(m.group(1))
    except ValueError:
        return False
    return True


def gate_issues(root, feature):
    base = Path(root) / "qa-runs" / feature
    return [f"qa-runs/{feature}/{f}: thiếu nhãn \"- **{name}**:\" đã điền dạng YYYY-MM-DD, người duyệt"
            for f, name in GATES if not filled(label_line(base / f, name))]


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8")


def uncommitted(root, paths):
    """Files under paths that differ from HEAD or are untracked; a folder that is not a git repo counts as unclean."""
    r = git(root, "rev-parse", "--show-toplevel")
    if r.returncode != 0 or Path(r.stdout.strip()).resolve() != Path(root).resolve():
        return ["(không phải repo git)"]
    if git(root, "rev-parse", "--verify", "-q", "HEAD").returncode != 0:
        return ["(repo chưa có commit)"]
    st = git(root, "status", "--porcelain", "--untracked-files=all", "--", *paths)
    return [line[3:].strip().strip('"') for line in st.stdout.splitlines() if line.strip()]


def head(root):
    r = git(root, "rev-parse", "--short=7", "HEAD")
    return r.stdout.strip() if r.returncode == 0 else None
