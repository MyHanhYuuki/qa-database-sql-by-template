#!/usr/bin/env python3
"""Target guard (C-47): python scripts/check_target.py postgresql://host:port [...]

Exit 0 when every target is in qa-targets.json, 1 when one is not, 2 on wrong input. The scripts and the test fixtures
call the same check (lib/env.py assert_target) before every connection; run this before any other tool (psql, a
database client) touches a server."""
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lib import env  # noqa: E402


def main(argv=None, root=env.ROOT):
    argv = sys.argv[1:] if argv is None else argv
    if not argv:
        print("Cần ít nhất một đích dạng postgresql://host:cổng")
        return 2
    bad = 0
    for a in argv:
        u = urlsplit(a)
        if u.scheme not in ("postgresql", "postgres") or not u.hostname or not u.port:
            print(f"❌ {a}: cần dạng postgresql://host:cổng")
            return 2
        try:
            env.assert_target(u.hostname, u.port, root=root)
            print(f"✅ {env.origin(u.hostname, u.port)} có trong qa-targets.json")
        except env.TargetError as e:
            print(f"❌ {e}")
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    from lib import utf8_console
    utf8_console()
    sys.exit(main())
