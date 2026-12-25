"""One possible answer to the live build, with the change. Yours can look different and still be right.

Ask with a ticket and the last three digits of the phone:   python3 example.py T-101 142
Monday's list:                                              python3 example.py late
Tollgate Bikes is a constructed example. Today is Monday, 8 February 2027.
"""
import csv
import sys
from datetime import date, datetime
from pathlib import Path

TODAY = date(2027, 2, 8)
CALL = "Please call the shop. We will look for you."
SAY = {"ready": "Your {bike} is ready. Please bring your ticket.", "picked up": "Your {bike} was picked up. If that was not you, call the shop now.",
       "in repair": "We are working on your {bike}.", "waiting for part": "We are waiting for a part for your {bike}."}


def read_day(text):
    for shape in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(text.strip(), shape).date()
        except ValueError:
            pass
    return None


def load():
    """{ticket: row}. If a ticket comes twice, the later row wins. That is an assumption, and the owner should confirm it."""
    with (Path(__file__).parent / "repairs.csv").open() as file:
        return {row["ticket"].strip().upper(): row for row in csv.DictReader(file)}


def answer(repairs, ticket, digits):
    """What a caller may hear. A wrong number and an unknown ticket give the same answer, so nobody can guess tickets."""
    row = repairs.get(ticket.strip().upper())
    phone = "".join(c for c in row["phone"] if c.isdigit()) if row else ""
    if len(digits) != 3 or not phone.endswith(digits):
        return CALL
    return SAY.get(row["status"].strip().lower(), CALL).format(bike=row["bike"])


def late(repairs):
    """Bikes that should be ready and are not, the longest wait first. Rows that a person has to read come at the end."""
    found, unclear = [], []
    for ticket, row in repairs.items():
        status, day = row["status"].strip().lower(), read_day(row["promised"])
        if status in ("ready", "picked up"):
            continue
        if status not in SAY or not day:
            unclear.append(f"{ticket}: please check. Status \"{row['status']}\", promised \"{row['promised']}\"")
        elif day < TODAY:
            found.append((day, f"{ticket}: {(TODAY - day).days} days late, {status}, call {row['phone'] or 'no number'}"))
    return [text for _, text in sorted(found)] + unclear


if __name__ == "__main__":
    repairs = load()
    if sys.argv[1:] == ["late"]:
        print("\n".join(late(repairs)))
    elif len(sys.argv) == 3:
        print(answer(repairs, *sys.argv[1:]))
    else:
        for ask in (("T-101", "142"), ("t-103", "113"), ("T-101", "999"), ("T-999", "142"), ("T-104", ""), ("T-107", "171"), ("T-105", "166")):
            print(ask, "->", answer(repairs, *ask))
