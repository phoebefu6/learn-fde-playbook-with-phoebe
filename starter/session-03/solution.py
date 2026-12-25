"""Session 3 drill: import letters from an old system, and account for every row.

Three exports, three layouts. Columns change their names and their order, rows come twice, and some rows are broken.
Never put a patient number in a report. The letters are constructed.

One worked answer. Try drill.py first. To run the tests against this file:
    DRILL=solution python3 -m unittest -v
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

import csv
import re
from datetime import date, datetime
from pathlib import Path

HERE = Path(__file__).parent
# Our name for a field, and the names that the old system has used for it, in small letters
COLUMNS = {"id": ["letter no", "reference"], "patient": ["patient no"], "received": ["received"],
           "wants": ["wants"], "missing": ["missing"], "changed": ["changed"]}


def find_columns(header: list[str]) -> dict[str, int]:
    """{our name: position} for every field. Ignore spaces around a name, and upper and lower case.

    If a field is not there, raise ValueError("no column for: patient"). With several, list them: "patient, wants".
    Extra columns do not matter.
    """
    names = [name.strip().lower() for name in header]
    found = {field: names.index(name) for field, known in COLUMNS.items() for name in known if name in names}
    lost = [field for field in COLUMNS if field not in found]
    if lost:
        raise ValueError("no column for: " + ", ".join(lost))
    return found


def read_date(text: str) -> date | None:
    """"05/01/2027" is 5 January 2027. None if it is not a real date."""
    try:
        return datetime.strptime(text.strip(), "%d/%m/%Y").date()
    except ValueError:
        return None


def problem(letter: dict) -> str | None:
    """Why this letter cannot be used, or None. Check in this order.

    "bad letter number" (it must be L- and three digits), "no patient number", "bad date" (received or changed).
    The reason must not contain anything from the letter.
    """
    if not re.fullmatch(r"L-\d{3}", letter["id"]):
        return "bad letter number"
    if not letter["patient"]:
        return "no patient number"
    if not read_date(letter["received"]) or not read_date(letter["changed"]):
        return "bad date"
    return None


def read_export(text: str) -> tuple[list[dict], list[tuple]]:
    """(good letters, refused rows). A refused row is (line number, reason). The header is line 1.

    The fields are separated by ; if there is one in the header, otherwise by a comma. Each letter is a dict with our
    names as keys, and no spaces around the values.
    """
    lines = text.splitlines()
    rows = list(csv.reader(lines, delimiter=";" if ";" in lines[0] else ","))
    where, good, refused = find_columns(rows[0]), [], []
    for number, row in enumerate(rows[1:], start=2):
        letter = {field: row[at].strip() if at < len(row) else "" for field, at in where.items()}
        reason = problem(letter)
        if reason:
            refused.append((number, reason))
        else:
            good.append(letter)
    return good, refused


def save(store: dict, letters: list[dict]) -> dict[str, int]:
    """Put letters into store, {id: letter}. Return {"new": .., "updated": .., "same": .., "older": ..}.

    Same letter again: "same". A later "changed" date replaces what we have: "updated". An earlier one, or the same
    date with other content, does not: "older". Running the same file twice must change nothing.
    """
    counts = {"new": 0, "updated": 0, "same": 0, "older": 0}
    for letter in letters:
        have = store.get(letter["id"])
        if have == letter:
            counts["same"] += 1
        elif have and read_date(letter["changed"]) <= read_date(have["changed"]):
            counts["older"] += 1
        else:
            counts["updated" if have else "new"] += 1
            store[letter["id"]] = letter
    return counts


if __name__ == "__main__":
    store = {}
    for name in ("monday.csv", "tuesday.csv", "tuesday.csv", "wednesday.csv"):
        text = (HERE / name).read_text()
        rows = len(text.splitlines()) - 1
        try:
            good, refused = read_export(text)
        except ValueError as error:
            print(f"{name:<14}{rows:>3} rows: file refused, {error}")
            continue
        counts = save(store, good)
        print(f"{name:<14}{rows:>3} rows: " + ", ".join(f"{n} {what}" for what, n in counts.items()) + f", {len(refused)} refused")
        assert rows == sum(counts.values()) + len(refused), "a row is lost"
        for number, reason in refused:
            print(f"{'':<14}line {number}: {reason}")
    print(f"\n{len(store)} letters, {sum(bool(letter['missing']) for letter in store.values())} with something missing")
