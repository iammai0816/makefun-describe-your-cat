#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

One line, at most 200 characters, that describes my cat: how she looks,
how she acts, what she has done. The line has to carry the whole cat, so
it carries the one detail no other cat could wear: every email I have sent
since 2021 contains at least one sentence she wrote, because my laptop
keyboard is her heated throne and she sits on it whenever it is in use.
"""

import os

LINE = (
    "My cat treats my laptop keyboard as her heated throne, and every email "
    "I have sent since 2021 contains at least one sentence she wrote."
)


def main():
    # The gate refuses anything outside 1-200 characters or more than one
    # line, so validate before writing: a single line, 135 characters.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
