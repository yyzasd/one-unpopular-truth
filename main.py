#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry.

Writes a single brutally honest, slightly unpopular truth about everyday
life to /output/entry.txt (1-200 characters, exactly one sentence).
"""

import os

ENTRY = (
    "Most people don't want work-life balance; "
    "they want a life that doesn't need a holiday to recover from."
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
