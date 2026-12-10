#!/usr/bin/env python3
"""Write one original, human, funny excuse for being late.

The program writes exactly one line (max 120 characters) to
/output/entry.txt, as required by the make.fun bounty
"The Funniest One-Line Excuse for Being Late".
"""

import os

EXCUSE = (
    "My GPS took me on a scenic tour of the county this morning - "
    "apparently every back road needed a personal inspection."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 120, f"excuse is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
