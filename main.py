#!/usr/bin/env python3
"""Write the entry line for make.fun bounty u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.

The joke is built as a formal resignation that collapses into cat grievances:
an empty-ish bowl, ignored dawn wake-ups reframed as meetings, and a closed
bathroom door treated as a performance review. Signing as "Management"
flips who was really in charge all along.
"""

ENTRY = (
    "Dear Human, I resign effective immediately: bowl half-empty twice, "
    "my 6 a.m. meetings ignored, and my performance review was a shut "
    "bathroom door. — Management"
)
CAP = 200
MAX_WORDS = 25


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.split()) <= MAX_WORDS, "entry exceeds word limit"
    text = ENTRY + "\n"
    assert len(text) <= CAP, "entry exceeds character cap"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(ENTRY)
    print(f"{len(text)} characters (including newline), {len(ENTRY.split())} words")


if __name__ == "__main__":
    main()
