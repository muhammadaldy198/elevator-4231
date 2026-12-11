# SPDX-License-Identifier: MIT
"""Write the single error-message line to the grader slot."""

import os

TEXT = "OUT_OF_SERVICE: the elevator doors opened between floors onto a brick wall."
SLOT = os.path.join(os.sep, "output", "entry.txt")


def deposit() -> None:
    folder = os.path.dirname(SLOT)
    os.makedirs(folder, exist_ok=True)
    with open(SLOT, "w", encoding="utf-8") as handle:
        handle.write(f"{TEXT}\n")


if __name__ == "__main__":
    deposit()
