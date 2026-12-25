"""Session 1 drill: find out where 300 referral letters wait.

letters.csv is a log from two systems. The mailbox writes 2026-11-02, and the front desk writes 02/11/2026, day first.
The rows are in no order, and some steps were saved twice. The letters are constructed.

One worked answer. Try drill.py first. To run the tests against this file:
    DRILL=solution python3 -m unittest -v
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
    return datetime.strptime(text.strip(), "%d/%m/%Y %H:%M" if "/" in text else "%Y-%m-%d %H:%M")


def timelines(rows: list[dict]) -> dict:
    """{letter: {step: time}}. Clean the step names, and keep the earliest time if a step was saved twice."""
    found = {}
    for row in rows:
        name = row["step"].strip().lower()
        step, when = NAMES.get(name, name), read_time(row["time"])
        steps = found.setdefault(row["letter"], {})
        steps[step] = min(when, steps.get(step, when))
    return found


def waits(line: dict) -> dict:
    """Days before each step, counted from the step before it: {"typed": 1.5, "booked": 2.0}.

    Skip the steps that this letter does not have. "received" is the start, so it has no wait.
    """
    have = [step for step in STEPS if step in line]
    return {step: (line[step] - line[before]).total_seconds() / 86400 for before, step in zip(have, have[1:])}


def average_days(lines: dict, without: str | None = None) -> float:
    """Average days from received to booked, for booked letters only.

    With `without`, leave out the wait before that step. This is the best case, if that wait were gone.
    """
    totals = [sum(days for step, days in waits(line).items() if step != without) for line in lines.values() if "booked" in line]
    return sum(totals) / len(totals)


def still_open(lines: dict, today: datetime) -> list[tuple]:
    """Letters that are not booked: (letter, last step, days since it was received). The longest wait comes first."""
    found = [(letter, [step for step in STEPS if step in line][-1], (today - line["received"]).total_seconds() / 86400)
             for letter, line in lines.items() if "booked" not in line]
    return sorted(found, key=lambda item: -item[2])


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
