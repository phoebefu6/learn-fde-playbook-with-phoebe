"""Session 5 drill: a second clinic wants your program. Serve both without a copy.

settings.json says what is different at each clinic. The program must not contain a clinic's name.
use.csv shows how many letters were on the list each day, and how many the desk called. All data is constructed.

Fill in the functions. Run the tests as often as you like:
    python3 -m unittest -v
Then print the report:
    python3 drill.py
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

import csv
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent


def settings_for(clinic: str, settings: dict) -> dict:
    """The settings of "all clinics", with this clinic's own values on top. Do not change the input.

    "must_have" is a dict: a clinic can replace the list for "scan" and keep the one for "specialist".
    Unknown clinic: KeyError. A setting that "all clinics" does not have: ValueError("unknown setting: ask-by").
    """
    raise NotImplementedError


def missing(letter: dict, rules: dict) -> list[str]:
    """What this letter needs and does not have. rules come from settings_for. The order is the order in must_have."""
    raise NotImplementedError


def call_list(letters: list[dict], clinic: str, settings: dict) -> list[str]:
    """Lines for this clinic's front desk, longest waiting first: "L-601 by phone: signature, weight".

    Only this clinic's letters, only those with something missing, and not more than "lines" of them.
    """
    raise NotImplementedError


def weekly_use(rows: list[dict]) -> dict[str, dict[str, float]]:
    """{clinic: {Monday of the week: called / on the list}}. row["day"] is "2027-01-18", the numbers are text.

    Add up the week first, then divide. Monday is text too, like "2027-01-18".
    """
    raise NotImplementedError


def falling(use: dict[str, dict[str, float]]) -> list[str]:
    """Clinics where the last week is below half of the first week. Visit these before you leave."""
    raise NotImplementedError


if __name__ == "__main__":
    letters = json.loads((HERE / "letters.json").read_text())
    settings = json.loads((HERE / "settings.json").read_text())
    with (HERE / "use.csv").open() as file:
        use = weekly_use(list(csv.DictReader(file)))
    for clinic in settings:
        if clinic == "all clinics":
            continue
        print(clinic)
        for line in call_list(letters, clinic, settings):
            print("  " + line)
        print("  used: " + ", ".join(f"week of {monday[5:]} {share:.0%}" for monday, share in use[clinic].items()) + "\n")
    print("visit before you leave:", ", ".join(falling(use)) or "nobody")
