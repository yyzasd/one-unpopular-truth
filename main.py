#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry (v2, fresh angle).

Writes a single brutally honest, slightly unpopular truth about everyday
life and the internet to /output/entry.txt (1-200 characters, exactly
one sentence).

v2 angle (fresh vs. v1's work-life-balance line): nobody reaches for
their phone because something important happened — they reach for it
because nothing important is happening. Boredom, not urgency, drives
the habit everyone recognises in themselves but rarely admits.
"""

import os

ENTRY = (
    "Nobody checks their phone because something important happened; "
    "they check it because nothing important is happening."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1-200 chars, one sentence.
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    terminators = sum(text.count(c) for c in ".!?")
    assert terminators == 1 and text[-1] in ".!?", "must be exactly one sentence"
    assert text == text.strip() and "\n" not in text, "must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
