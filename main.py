# SPDX-License-Identifier: MIT
"""Deposit the elevator line where the grader looks for it."""

from pathlib import Path

LINE = "OUT_OF_SERVICE: the elevator doors opened between floors onto a brick wall."
OUT_DIR = Path("/output")


def place_line() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    place_line()
