"""Prints the call list for the front desk: the letters that have waited longest for missing details.

Written by D. for Brackenhall, January 2027. Runs every morning at 7:30.
Usage: python3 daily_list.py 29/01/2027
"""
import json
import sys
from datetime import datetime
from pathlib import Path

LINES = 8  # what the desk can call in one morning


def load():
    return json.loads((Path(__file__).parent / "letters.json").read_text())


def is_open(letter, today):
    # open = already received, and the doctor has not answered yet
    day = lambda text: datetime.strptime(text, "%d/%m/%Y")
    if day(letter["received"]) > day(today):
        return False
    return letter["answered"] == "" or day(letter["answered"]) > day(today)


def call_list(letters, today):
    waiting = [x for x in letters if is_open(x, today)]
    waiting.sort(key=lambda x: (x["received"], x["id"]))  # oldest first
    return waiting[:LINES]


if __name__ == "__main__":
    today = sys.argv[1] if len(sys.argv) > 1 else datetime.now().strftime("%d/%m/%Y")
    for x in call_list(load(), today):
        print(f"{x['id']}  received {x['received']}  ask for: {x['missing']}")
