# SPDX-License-Identifier: MIT
"""Exercise the entrypoint and confirm the deposited line."""

import subprocess
import sys

WANT = "OUT_OF_SERVICE: the elevator doors opened between floors onto a brick wall."


def deposited_line() -> str:
    done = subprocess.run([sys.executable, "main.py"], check=True, capture_output=True, text=True)
    assert done.returncode == 0
    with open("/output/entry.txt", encoding="utf-8") as handle:
        return handle.read()


def verify() -> None:
    raw = deposited_line()
    rows = raw.split("\n")
    assert rows[-1] == "" and len(rows) == 2, "want exactly one terminated line"
    line = rows[0]
    assert line == WANT, "deposited line drifted"
    assert 1 <= len(line) <= 180, "outside the sealed gate"
    assert line.count(".") == 1, "must stay a single sentence"
    assert "!" not in line and "?" not in line, "no extra sentence marks"
    tokens = line.split()
    assert len(tokens) <= 25, "over the word cap"
    assert tokens[0] == "OUT_OF_SERVICE:", "code leads the line"
    assert tokens[-1] == "wall.", "brick wall closes the line"
    for stale in ("ringgit", "404", "SYNC_COMPLETE", "RESTORE_COMPLETE", "401", "password", "Budget"):
        assert stale not in line, f"stale fragment: {stale}"
    print(f"ok: {len(line)} chars, {len(tokens)} words, one sentence, pivot last")
    print(line)


if __name__ == "__main__":
    verify()
