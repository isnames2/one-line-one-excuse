#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt.

Pure Python standard library. Deterministic: the same bytes on every run.
"""

import os

ENTRY = "We're delaying the game again because the final boss filed a formal complaint with HR, and we're legally not allowed to ship him until the investigation closes."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate self-check: 1-200 chars, non-blank, a single line.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
