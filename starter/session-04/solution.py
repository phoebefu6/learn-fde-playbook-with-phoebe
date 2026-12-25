"""Session 4 drill: repair a program that somebody else wrote.

daily_list.py prints the call list for the front desk. It worked all January. On Tuesday, 2 February 2027, the desk
says that an old letter is not on it. Find out why, repair it, and find out what else it touched.
The letters and the program are constructed.

One worked answer. Try drill.py first. To run the tests against this file:
    DRILL=solution python3 -m unittest -v
Brackenhall Clinics is a constructed example.
"""
from __future__ import annotations

from datetime import date, datetime, timedelta

import daily_list


def read_day(text: str) -> date:
    """"02/02/2027" is 2 February 2027."""
    return datetime.strptime(text, "%d/%m/%Y").date()


def call_list(letters: list[dict], today: str) -> list[dict]:
    """The repaired version of daily_list.call_list. Same input, same shape of answer, same number of lines.

    Start with a copy of the old one, and change as little as you can. You may use daily_list.is_open.
    """
    waiting = [letter for letter in letters if daily_list.is_open(letter, today)]
    waiting.sort(key=lambda letter: (read_day(letter["received"]), letter["id"]))
    return waiting[:daily_list.LINES]


def left_out(letters: list[dict], today: str) -> list[str]:
    """IDs that belong on today's list, but were not on the old one. Keep the order of the right list."""
    shown = {letter["id"] for letter in daily_list.call_list(letters, today)}
    return [letter["id"] for letter in call_list(letters, today) if letter["id"] not in shown]


def bad_days(letters: list[dict], first: str, last: str) -> dict[str, list[str]]:
    """{day: IDs that were left out} for each day from first to last. Only the days when something was left out."""
    day, found = read_day(first), {}
    while day <= read_day(last):
        text = day.strftime("%d/%m/%Y")
        lost = left_out(letters, text)
        if lost:
            found[text] = lost
        day += timedelta(days=1)
    return found


def check_message(text: str, facts: dict) -> list[str]:
    """What is wrong with a message to the customer. An empty list means: ready to send.

    facts: {"letters": 3, "since": "1 February", "next": "16:00"}. Check in this order, ignoring upper and lower case:
    "say how many letters", "say since when", "say when you will write again": the value from facts is not in the text.
    "too long": more than 80 words. "no computer words": it contains one of bug, sort, string, code, function.
    """
    low, problems = text.lower(), []
    for key, what in (("letters", "say how many letters"), ("since", "say since when"), ("next", "say when you will write again")):
        if str(facts[key]).lower() not in low:
            problems.append(what)
    if len(text.split()) > 80:
        problems.append("too long")
    if any(word.strip(".,:;!?\"'()") in {"bug", "sort", "string", "code", "function"} for word in low.split()):
        problems.append("no computer words")
    return problems


if __name__ == "__main__":
    letters = daily_list.load()
    today = "02/02/2027"
    by_id = {letter["id"]: letter for letter in letters}
    print(f"{'the old list':<24}the right list")
    for old, new in zip(daily_list.call_list(letters, today), call_list(letters, today)):
        print(f"{old['id']}  {old['received']:<17}{new['id']}  {new['received']}")
    print()
    for day, lost in bad_days(letters, "04/01/2027", today).items():
        print(f"{day}: left out {len(lost)}: " + ", ".join(lost))
    lost = left_out(letters, today)
    oldest = by_id[lost[0]]
    print(f"\ncall first: {oldest['id']}, waiting {(read_day(today) - read_day(oldest['received'])).days} days for: {oldest['missing']}")
