"""Session 1 drill: find out where 300 referral letters wait.

letters.csv is a log from two systems. The mailbox writes 2026-11-02, and the front desk writes 02/11/2026, day first.
The rows are in no order, and some steps were saved twice. The letters are constructed.

Fill in the functions. Run the tests as often as you like:
    python3 -m unittest -v
Then print the report:
    python3 drill.py
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

import csv
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).parent
TODAY = datetime(2027, 1, 11, 8, 0)
# The steps in order. "asked" and "complete" happen only if something was missing in the letter
STEPS = ["received", "typed", "asked", "complete", "booked"]
# What people wrote, in small letters, and the step it means
NAMES = {"typed in": "typed", "asked doctor": "asked", "details in": "complete"}
WAIT = {"typed": "to be typed", "asked": "to be checked", "complete": "for missing details", "booked": "to be booked"}


def read_time(text: str) -> datetime:
    """Read both ways of writing a time: "2026-11-02 09:30" and "02/11/2026 09:30" (day first)."""
    raise NotImplementedError


def timelines(rows: list[dict]) -> dict:
    """{letter: {step: time}}. Clean the step names, and keep the earliest time if a step was saved twice."""
    raise NotImplementedError


def waits(line: dict) -> dict:
    """Days before each step, counted from the step before it: {"typed": 1.5, "booked": 2.0}.

    Skip the steps that this letter does not have. "received" is the start, so it has no wait.
    """
    raise NotImplementedError


def average_days(lines: dict, without: str | None = None) -> float:
    """Average days from received to booked, for booked letters only.

    With `without`, leave out the wait before that step. This is the best case, if that wait were gone.
    """
    raise NotImplementedError


def still_open(lines: dict, today: datetime) -> list[tuple]:
    """Letters that are not booked: (letter, last step, days since it was received). The longest wait comes first."""
    raise NotImplementedError


if __name__ == "__main__":
    with (HERE / "letters.csv").open() as file:
        log = list(csv.DictReader(file))
    lines = timelines(log)
    done = [waits(line) for line in lines.values() if "booked" in line]
    everything = sum(sum(w.values()) for w in done)
    now = average_days(lines)
    print(f"{len(lines)} letters, {len(done)} booked. Average: {now:.1f} days\n")
    print(f"{'waiting':<21}{'letters':>8}{'days each':>11}{'all days':>10}{'without it':>12}")
    for step, name in WAIT.items():
        days = [w[step] for w in done if step in w]
        print(f"{name:<21}{len(days):>8}{sum(days) / len(days):>11.1f}{sum(days) / everything:>10.0%}{average_days(lines, step):>12.1f}")
    left = still_open(lines, TODAY)
    print(f"\nnot booked yet: {len(left)}. Last step: " + ", ".join(f"{step} {n}" for step, n in Counter(item[1] for item in left).most_common()))
    print(f"longest: {left[0][0]}, {left[0][2]:.0f} days, last step: {left[0][1]}")
    print(f"open for more than 30 days: {sum(item[2] > 30 for item in left)}")
    first = {row["letter"]: row["note"] for row in log if row["note"]}
    print("missing: " + ", ".join(f"{note} {n}" for note, n in Counter(first.values()).most_common()))
