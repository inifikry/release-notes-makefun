#!/usr/bin/env python3
"""Release Notes From Real Life - entry program.

Writes exactly one changelog line (no trailing newline) to
/output/entry.txt. Deterministic: no network, no randomness, no
reads of files outside this repository.
"""

import os

ENTRY = "v3.0.1: Fixed the 3 a.m. wake-up; it now happens at 2:47 a.m. so I can worry earlier. (BUG-1187)"


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert not ENTRY.endswith("\n"), "entry must have no trailing newline"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
