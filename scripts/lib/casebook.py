"""Invariants of casebook.md: the violation query of every "## INV-nn." section (its ```sql block) and its hash.

One reader for check_docs.py, build_rtm.py and the neg fixture of tests/conftest.py: the negative control runs the
query written here, and the RTM compares the hash recorded by the run with the hash of the query committed now."""
import hashlib
import re
from pathlib import Path

SECTION = re.compile(r"^## (INV-\d{2})\.", re.M)
SQL_BLOCK = re.compile(r"^```sql[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S)


def normalize(query):
    return re.sub(r"\s+", " ", str(query)).strip().rstrip(";").strip().lower()


def query_hash(query):
    return hashlib.sha256(normalize(query).encode("utf-8")).hexdigest()


def sections(text):
    """{INV-nn: body of the section} in file order."""
    text = text.replace("\r", "")
    marks = list(SECTION.finditer(text))
    res = {}
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(text)
        nxt = re.search(r"^## ", text[m.end():end], re.M)
        res[m.group(1)] = text[m.start():m.end() + nxt.start() if nxt else end]
    return res


def queries(path):
    """{INV-nn: violation query} of a casebook file; a section without a ```sql block maps to None."""
    p = Path(path)
    if not p.is_file():
        return {}
    res = {}
    for inv, body in sections(p.read_text(encoding="utf-8")).items():
        m = SQL_BLOCK.search(body)
        res[inv] = m.group(1).strip() if m else None
    return res
