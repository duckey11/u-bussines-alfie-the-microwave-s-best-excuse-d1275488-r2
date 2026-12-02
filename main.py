#!/usr/bin/env python3
"""Round 2 entry: the microwave's best excuse.

Writes a single one-line excuse, in the microwave's own voice, to
<output-dir>/entry.txt. Deterministic: identical bytes on every run.
No external dependencies; standard library only.
"""

import os
import sys

ENTRY = (
    "I spun your burrito for two full minutes, beeped like a proud little "
    "oven, and served it ice-cold in the middle because I was too busy "
    "admiring my own spin."
)


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    existed = os.path.isdir(out_dir)
    os.makedirs(out_dir, exist_ok=True)
    if not existed:
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
