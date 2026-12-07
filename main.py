#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are - make.fun entry.

Writes exactly one funny line, spoken by a GPS unit to a driver who
is completely lost, to /output/entry.txt. Stdlib only, fully
deterministic: the same line, byte for byte, on every run.
"""

from pathlib import Path

LINE = "You are now entering an area I have never been to either. In 500 metres, we will both learn something."
# The joke stays in the GPS's own calm register: it never breaks
# character, never explains itself, and the punchline is the shared
# lostness - "both" quietly admits the navigator is lost too.


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"line is {len(text)} characters, must be 1-200")
    out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
