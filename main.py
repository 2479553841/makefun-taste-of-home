#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick -- make.fun program/v1 entry.

Writes one home recipe line -- a named dish and the single trick that
makes it taste like home -- to entry.txt in the output directory.

Fully deterministic: the same line on every run, no network, no clock,
no randomness. The output file is left readable by every user
(mode 0644); the output directory itself is never chmodded.
"""

import os

LINE = (
    "Dad's leftover fried rice tastes like home: soy sauce splashed "
    "round the white-hot wok's rim, never on the rice, sizzles into "
    "smoky caramel the grains catch \u2014 the darkest bits are his "
    "chef's tax."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    # Gate self-check: one line, 1-200 characters, no stray whitespace.
    assert "\n" not in LINE and LINE == LINE.strip()
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Verify the bytes on disk are exactly the line, nothing more.
    with open(path, "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
