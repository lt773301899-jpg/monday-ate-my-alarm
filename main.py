#!/usr/bin/env python3
"""Monday ate my alarm — one excuse line, written to /output/entry.txt (149 characters)."""
import os

ENTRY = (
    "Monday ate my alarm clock for breakfast, then ate my motivation "
    "for lunch — by the time I got up, it had already filed a "
    "complaint about my attitude."
)

LIMIT = 160
OUT = "/output/entry.txt"


def _valid(text):
    return 1 <= len(text) <= LIMIT


def main():
    if not _valid(ENTRY):
        raise SystemExit("entry length out of gate")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
