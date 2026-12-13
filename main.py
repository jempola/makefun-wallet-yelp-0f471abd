#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a wallet about its owner."""

import os

LINE = (
    "★★☆☆☆ Ambience: back pocket, lint. "
    "Service: summoned only for card details. "
    "Bill: $13.99/mo for 27 unused audiobook credits "
    "and an $86 air fryer that reheats pizza. "
    "Lovely owner; I'm tired."
)


def main() -> None:
    # Gate checks: one non-blank line, 1-199 characters, no line breaks.
    assert LINE.strip(), "entry must be non-blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 chars, got {len(LINE)}"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
