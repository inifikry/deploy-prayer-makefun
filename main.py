#!/usr/bin/env python3
"""The 3 AM Deploy Prayer.

Writes a single whispered prayer to /output/entry.txt.
Deterministic, stdlib only: the same bytes every run.
"""

import os

PRAYER = (
    "Dear production, bless this merge I barely read, "
    "keep the pager asleep, and let the diff never find "
    "out I never read it."
)


def main() -> None:
    """Write the prayer as one line, no trailing newline."""
    assert 1 <= len(PRAYER) <= 180, "prayer must be 1-180 characters"
    assert "\n" not in PRAYER, "prayer must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PRAYER)


if __name__ == "__main__":
    main()
