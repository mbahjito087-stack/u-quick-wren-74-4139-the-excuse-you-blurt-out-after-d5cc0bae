#!/usr/bin/env python3
"""Assemble the one-line excuse for the u-quick-wren bounty.

The entry is a single sentence a developer blurts out right after
wiping production. It is built from a few fixed text fragments so the
result is fully deterministic: every run produces the exact same
bytes. Before anything is written to disk, the line passes a small
self-check (length, one line only, no stray whitespace, clean UTF-8
round-trip). The program then writes it to /output/entry.txt, reads
the file back, and refuses to report success unless the bytes on
disk match the line exactly.

Standard library only; no third-party packages needed.
"""

from pathlib import Path

# The excuse, split into fragments so the assembly is easy to follow.
FRAGMENTS = [
    "Relax — the replica's fine. ",
    "It's just been faithfully copying my mistakes ",
    "for three years, including this one.",
]

# Where the finished entry line goes.
OUTPUT = Path("/output/entry.txt")

# Bounty limits for a one-liner entry.
SHORTEST = 1
LONGEST = 140


def assemble() -> str:
    """Join the fixed fragments into the single entry line."""
    return "".join(FRAGMENTS)


def self_check(line: str) -> None:
    """Raise ValueError unless the line clears every gate.

    The gates mirror the bounty rules: 1-140 characters, exactly one
    line, no leading or trailing spaces, no doubled spaces, and text
    that survives a UTF-8 encode/decode round-trip unchanged.
    """
    if not SHORTEST <= len(line) <= LONGEST:
        raise ValueError(
            f"length {len(line)} is outside {SHORTEST}-{LONGEST} characters"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("entry contains a double space")
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry fails a UTF-8 round-trip")


def write_entry(line: str) -> None:
    """Write the line with no trailing newline, then verify it.

    The file is written as raw UTF-8 bytes (so no newline sneaks in),
    given mode 0644, and read straight back for a byte-for-byte
    comparison against the line we intended to store.
    """
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_bytes(line.encode("utf-8"))
    OUTPUT.chmod(0o644)

    stored = OUTPUT.read_bytes().decode("utf-8")
    if stored != line:
        raise ValueError("read-back mismatch: file differs from the entry")


def main() -> None:
    line = assemble()
    self_check(line)
    write_entry(line)
    print(f"characters: {len(line)}")
    print(f"words: {len(line.split())}")


if __name__ == "__main__":
    main()
