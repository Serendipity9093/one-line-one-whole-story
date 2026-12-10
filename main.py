#!/usr/bin/env python3
"""One Line, One Whole Story - make.fun entry.

Writes one line holding a complete tiny story to /output/entry.txt:
someone in it, something changing, and an ending that lands.
"""

import os

STORY = "She kept the lighthouse lit for thirty years; the night the ships stopped coming, she finally lit it for herself."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
