"""Session 6 drill: a timed coding round, with a change halfway through.

Read request.md first. Open change.md when the clock shows 12:00, not earlier.

Fill in the functions. Run the tests as often as you like:
    python3 -m unittest -v
Then print the report:
    python3 drill.py
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

OPEN, CLOSE = "8:00", "12:00"


def to_minutes(text: str) -> int:
    """"9:30" is 570."""
    raise NotImplementedError


def to_text(minutes: int) -> str:
    """570 is "9:30", and 485 is "8:05"."""
    raise NotImplementedError


def first_free(booked: list[tuple], length: int, clean: int = 0) -> str | None:
    """The earliest start for a scan of this many minutes, between OPEN and CLOSE. None if there is no room.

    Part 1: ignore clean. You may need it later.
    """
    raise NotImplementedError


def first_scanner(scanners: list[dict], length: int) -> tuple | None:
    """Part 2. Open change.md when the clock shows 12:00."""
    raise NotImplementedError


if __name__ == "__main__":
    booked = [("9:00", "9:30"), ("8:00", "8:45"), ("10:00", "11:30")]
    for length in (15, 30, 45):
        print(f"{length} minutes: {first_free(booked, length)}")
    scanners = [{"name": "A", "clean": 15, "booked": booked}, {"name": "B", "clean": 5, "booked": [("8:00", "9:20")]}]
    for length in (15, 30, 160):
        print(f"{length} minutes, two scanners: {first_scanner(scanners, length)}")
