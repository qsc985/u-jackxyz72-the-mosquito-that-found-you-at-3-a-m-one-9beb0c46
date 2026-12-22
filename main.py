#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line, spoken by the mosquito, naming the time,
the place in the room, and the spot on the body it bit.
Pure standard library; no network, no input.
"""

import os

# The mosquito's one line, revised: it reviews the night like a guest
# who checked in, naming 3:07, the nightstand, and the left ankle
# left outside the blanket. Smug, specific, under 100 characters.
LINE = (
    "3:07, checked in on your nightstand, bit your left ankle "
    "outside the blanket. Five stars."
)


def output_dir():
    """Pick where entry.txt goes: env var, then /output, then ./output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    # Guard the spec: one line, at most 100 characters, no newline.
    assert len(LINE) <= 100 and "\n" not in LINE
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    # Exactly one line, no trailing newline, no second line.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
