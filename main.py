#!/usr/bin/env python3
"""The Fridge Texts at 3AM entry.

Writes one short line - the text a fridge sends its owner at 3am -
to entry.txt in the output directory.
"""

import os
import sys

LINE = (
    "3am. you whispered 'there's nothing to eat' at my fullest shelf. "
    "i've been thinking about that all night"
)


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def main():
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "entry line must not be blank"
    target_dir = output_dir()
    os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Self-check: what landed on disk is exactly the entry line.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == LINE


if __name__ == "__main__":
    main()
