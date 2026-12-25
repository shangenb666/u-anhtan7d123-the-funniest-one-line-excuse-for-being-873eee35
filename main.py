#!/usr/bin/env python3
"""One-line excuse for being late to work.

Entry: 133 chars / 133 bytes, cap 140 characters (95% of cap).
Mechanism: paired count contrast (47 spawned invites vs 46 declined),
ending on an already-happened fact with a named person (Priya), a precise
time (8:41), and her exact reply-all words.
"""

import os
import stat

ENTRY = (
    "Sorry, your 8:00 'quick sync' duplicated itself 47 times; "
    "I declined 46 before Priya reply-all'd at 8:41: "
    "'whoever's free, it's you.'"
)
CAP = 140


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, cap {CAP}"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY and ENTRY, "entry must not be blank or padded"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "entry"):
        path = os.path.join(out_dir, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        try:
            os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
        except PermissionError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
