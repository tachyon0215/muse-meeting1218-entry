#!/usr/bin/env python3
"""Write the entry line for the missed-meeting excuse bounty."""

import os

ENTRY = (
    "Sorry, I joined the wrong call and spent twenty minutes "
    "nodding professionally at an empty screen."
)


def check(entry: str) -> None:
    # Gate: one English sentence, at most 20 words, 1-150 characters.
    assert 1 <= len(entry) <= 150
    assert len(entry.split()) <= 20
    assert "\n" not in entry
    assert entry.endswith(".") and entry.count(".") == 1


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
