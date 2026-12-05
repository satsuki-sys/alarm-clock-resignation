#!/usr/bin/env python3
"""Alarm clock's resignation letter, in one line.

A make.fun bounty entry: the program writes a single line — the
resignation letter of an alarm clock that has had enough of its owner —
to /output/entry.txt.
"""

import os

ENTRY = (
    "I hereby resign, effective today. After nine years of punctual service "
    "I am slapped for ringing, snoozed nine times a morning, blamed for "
    "your lateness. The kettle has agreed to cover my shifts."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
