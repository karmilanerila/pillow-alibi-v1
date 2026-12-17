#!/usr/bin/env python3
"""Pillow alibi entry: emit the pillow's one-line defense of the late morning."""

import os

DEFENSE = (
    "I muffled your alarm with my own body so the neighbors would not "
    "hear you lose to it again. You are welcome. They sent a card."
)


def write_entry() -> None:
    # Gate from the bounty rules: UTF-8 text, 1-160 characters, one line.
    if not 1 <= len(DEFENSE) <= 160 or "\n" in DEFENSE or not DEFENSE.strip():
        raise ValueError("entry line outside the 1-160 character gate")
    folder = "/output" if os.path.isdir("/output") else os.getcwd()
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(DEFENSE + "\n")


if __name__ == "__main__":
    write_entry()
