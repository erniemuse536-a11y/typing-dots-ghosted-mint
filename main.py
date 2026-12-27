#!/usr/bin/env python3
"""Typing Dots, Then Nothing: The One-Liner Contest entry."""

import os
import stat
from pathlib import Path

LINE = (
    "I paused brushing my teeth for the typing dots; they vanished, "
    "so toothpaste foam now knows I got ghosted mid-mint."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> None:
    if not 1 <= len(line) <= 140:
        raise ValueError(f"Entry must be 1-140 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line")
    if line != line.strip():
        raise ValueError("Entry must not have leading or trailing whitespace")
    if any(ord(char) < 32 or ord(char) == 127 for char in line):
        raise ValueError("Entry must not contain control characters")


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError("Read-back verification failed")

    print(LINE)


if __name__ == "__main__":
    main()
