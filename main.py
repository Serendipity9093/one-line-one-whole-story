#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
someone in it, something changing, and an ending that lands.

The story is validated before it is written: the gate requires
/output/entry.txt to hold 1 to 240 characters of UTF-8 text, so a line
outside that range fails loudly here instead of failing the gate.
"""

import os
import sys

STORY = "She kept the lighthouse lit for thirty years; the night the ships stopped coming, she finally lit it for herself."

MIN_LENGTH = 1
MAX_LENGTH = 240


def main() -> None:
    length = len(STORY)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        sys.exit(
            f"Story must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"but it is {length} characters long."
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
