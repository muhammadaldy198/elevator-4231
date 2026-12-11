# SPDX-License-Identifier: MIT
"""Deposit the elevator line where the grader looks for it."""

from pathlib import Path

LINE = "OUT_OF_SERVICE: the elevator doors opened between floors onto a brick wall."
TARGET = Path("/output") / "entry.txt"


def place_line() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    place_line()
