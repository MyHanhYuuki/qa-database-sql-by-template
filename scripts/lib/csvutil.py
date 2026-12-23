"""CSV frame of test-cases.csv (tooling-database-sql.md section 5): one definition for check_docs.py and build_rtm.py."""
import csv
import io
from pathlib import Path

# The 16 columns of the shared test case frame, then the three columns of the database topic.
TC_HEADER = (
    "tc_id", "viewpoint_id", "title", "preconditions", "steps", "expected_result", "test_data_ref", "priority", "type",
    "technique", "automation_feasibility", "linked_ac", "tags", "status", "notes", "screen",
    "object", "data_layer", "invariant",
)
DATA_LAYERS = ("snapshot", "transaction", "disposable")


def read_csv(path):
    """Header and rows as dicts; rows with more cells than the header keep the extra cells under None."""
    text = Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")
    rows = list(csv.reader(io.StringIO(text)))
    if not rows:
        return [], []
    header = rows[0]
    return header, [dict(zip(header, r)) | ({None: r[len(header):]} if len(r) > len(header) else {}) for r in rows[1:] if any(r)]


def split(cell):
    return [x.strip() for x in (cell or "").split(";") if x.strip() and x.strip() != "-"]
