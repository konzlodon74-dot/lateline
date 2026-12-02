#!/usr/bin/env python3
"""Writes the Late Line, Big Laugh entry line to /output/entry.txt."""

import os
import sys

LINE = "Sorry I'm late — my GPS and I disagreed about which one of us was lost."


def validate(line):
    if "\n" in line or "\r" in line:
        sys.exit("invalid: line must be a single line")
    if any(ord(c) < 32 for c in line):
        sys.exit("invalid: line must not contain control characters")
    if not line.strip():
        sys.exit("invalid: line must not be only whitespace")
    if not (1 <= len(line) <= 140):
        sys.exit("invalid: line must be 1-140 characters")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        sys.exit("invalid: line must be UTF-8 encodable")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
