"""Shared code of the run scripts, the checkers and the test fixtures (tooling-database-sql.md section 4)."""
import sys


def utf8_console():
    """Vietnamese messages on a console whose encoding is not UTF-8 (Windows code pages): write UTF-8 instead of failing."""
    for s in (sys.stdout, sys.stderr):
        if (getattr(s, "encoding", "") or "").lower().replace("-", "") != "utf8" and hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
