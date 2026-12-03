#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth — make.fun entry (v4, fresh angle).

v4 angle (new vs. v1's work-life-balance line, v2's phone-boredom line
and v3's honest-opinion line): the midnight fridge raid. The light has
never once revealed anything worth eating, yet everyone still opens
the door as if the fridge might have restocked itself out of pity.
One concrete image, one punchline twist, no sermon, no "most people
don't want X" structure.

The program prints one single sentence to entry.txt and nothing else.
"""

import os
import sys

TRUTH = (
    "The fridge light has never once revealed anything worth eating "
    "at midnight, yet everyone still opens it like it might have "
    "restocked itself out of pity."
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
