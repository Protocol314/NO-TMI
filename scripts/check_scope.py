#!/usr/bin/env python3
"""
NO-TMI helper: simple scope checker.
Usage: python check_scope.py <file>
Prints warnings if common TMI patterns are detected.
"""
import sys
import re

TMI_PATTERNS = [
    r"(?i)note that",
    r"(?i)disclaimer",
    r"(?i)this is a (demo|prototype|simplified)",
    r"(?i)in production",
    r"(?i)results may vary",
    r"(?i)not (legal|financial|medical) advice",
    r"(?i)for illustration",
    r"# TODO",
    r'"""[\s\S]*Note:',
]

def check(path: str) -> int:
    try:
        text = open(path, encoding="utf-8").read()
    except Exception as e:
        print(f"Error reading {path}: {e}")
        return 1
    hits = []
    for pat in TMI_PATTERNS:
        if re.search(pat, text):
            hits.append(pat)
    if hits:
        print(f"TMI patterns found in {path}:")
        for h in hits:
            print(f"  - {h}")
        return 1
    print(f"Clean: {path}")
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_scope.py <file>")
        sys.exit(1)
    sys.exit(check(sys.argv[1]))