#!/usr/bin/env python3
"""The little blinking box confesses before anyone changes the password."""

from pathlib import Path

PARTS = (
    "I throttled your video calls for six months and blamed the neighbors—",
    "your password is still 'admin123' and I have seen things.",
)


def emit() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text("".join(PARTS), encoding="utf-8")


if __name__ == "__main__":
    emit()
