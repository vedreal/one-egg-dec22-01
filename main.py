"""One Egg, One Seriously Upgraded Breakfast — make.fun one-liner entry.

Writes the single plain-text line to /output/entry.txt.
Candidate scoring against the judge rubric lives in NOTES.md.
"""

import os

LINE = (
    "Sizzle one egg in a spoon of chili crisp until edges turn lacy, "
    "spoon spicy oil over the jammy yolk: salty, crunchy, fiery richness "
    "in 3 minutes."
)


def main() -> None:
    # Gate checks: plain text, under 180 chars, no URLs or hashtags.
    assert 1 <= len(LINE) < 180, len(LINE)
    assert "http" not in LINE and "#" not in LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
