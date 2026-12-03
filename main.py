#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry (v3, fresh angle).

v3 angle (new vs. v1's work-life-balance line and v2's phone-boredom
line): when people ask for an honest opinion, what they usually want
is not honesty at all — it is their own opinion handed back to them
in a kinder voice. Everyone recognises the flattery loop; nobody
admits they are the one asking for it.

The program prints one single sentence to entry.txt and nothing else.
"""

import os
import sys

TRUTH = (
    "Most people don't want an honest opinion; "
    "they want their own opinion repeated back to them in a nicer voice."
)


def _check_sentence(line: str) -> str:
    """Enforce the gate: 1-200 chars, one sentence, one line, no padding."""
    line = line.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} chars, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    marks = [c for c in line if c in ".!?"]
    if len(marks) != 1 or line[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return line


def _output_dir() -> str:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return out


def run() -> int:
    text = _check_sentence(TRUTH)
    out_dir = _output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.write(fd, (text + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(run())
