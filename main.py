#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Builds a single spoken excuse, blurted the instant the production
database is gone, and hands it to the competition gate at
/output/entry.txt.

The line is assembled from three fixed fragments, so every run
produces byte-for-byte the same text. Before writing, the program
checks the gate itself: UTF-8, 1-140 characters, exactly one line,
no stray spaces.
"""

import os
import re
import sys

FRAGMENTS = (
    "Relax \u2014 the replica's fine.",
    "It's just been faithfully copying my mistakes",
    "for three years, including this one.",
)

CONTROL_CHAR = re.compile(r"[\x00-\x1f\x7f]")

MIN_LENGTH = 1
MAX_LENGTH = 140
DEFAULT_TARGET = "/output/entry.txt"


def build_line() -> str:
    """Join the fragments into the single entry line."""
    return " ".join(FRAGMENTS)


def check_length(line: str) -> None:
    """The gate accepts 1 to 140 characters."""
    size = len(line)
    if size < MIN_LENGTH or size > MAX_LENGTH:
        raise ValueError(
            "line is %d characters, outside the %d-%d range"
            % (size, MIN_LENGTH, MAX_LENGTH)
        )


def check_layout(line: str) -> None:
    """One line, no newlines, no leading/trailing/double spaces."""
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no line breaks")
    if line != line.strip():
        raise ValueError("line must not start or end with a space")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    sneaky = [ch for ch in line if ch.isspace() and ch != " "]
    if sneaky:
        raise ValueError(
            "line must use plain spaces only, found %r" % sneaky[0]
        )
    if CONTROL_CHAR.search(line):
        raise ValueError("line must not contain control characters")


def check_encodable(line: str) -> None:
    """The gate reads UTF-8, so the line must round-trip as UTF-8."""
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("line does not round-trip as UTF-8")


def validate(line: str) -> None:
    """Run every gate check on the finished line."""
    check_length(line)
    check_layout(line)
    check_encodable(line)


def write_entry(line: str, target: str) -> None:
    """Write the line with no trailing newline, mode 0644.

    Writes to a sibling temporary file first, then moves it into
    place, so a failed run never leaves a half-written entry behind.
    Afterwards the file is read back and compared byte for byte.
    """
    folder = os.path.dirname(target) or "."
    os.makedirs(folder, exist_ok=True)
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(staging, 0o644)
    os.replace(staging, target)
    with open(target, "rb") as handle:
        stored = handle.read()
    if stored.decode("utf-8") != line:
        raise ValueError("read-back mismatch: stored text differs")
    if stored.endswith(b"\n"):
        raise ValueError("stored text must not end with a newline")


def main(argv) -> int:
    """Assemble, validate, write and verify the entry line."""
    target = argv[1] if len(argv) > 1 else DEFAULT_TARGET
    line = build_line()
    validate(line)
    write_entry(line, target)
    print("wrote %d characters, %d words to %s"
          % (len(line), len(line.split()), target))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
