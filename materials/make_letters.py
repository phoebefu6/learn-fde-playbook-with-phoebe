"""Session 1 data: the log of 300 referral letters. Constructed, always the same."""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

r = random.Random(20270111)
OUT = Path(__file__).resolve().parent.parent / "starter/session-01/letters.csv"
TODAY = datetime(2027, 1, 11, 8, 0)
START = datetime(2026, 11, 2)
MISSING = ["blood test result"] * 9 + ["phone number"] * 4 + ["signature"] * 3
SAY = {"received": ["received"], "typed": ["Typed", "typed in", "TYPED"], "asked": ["asked doctor", "Asked"],
       "complete": ["details in", "Complete"], "booked": ["booked", "Booked "]}


def later(t, days):
    """This many days later, moved into the working day."""
    t2 = t + timedelta(days=days)
    if not 8 <= t2.hour < 18:
        t2 = t2.replace(hour=r.randint(8, 16), minute=r.randint(0, 59)) + timedelta(days=1 if t2.hour >= 18 else 0)
    return max(t2, t + timedelta(minutes=5))


rows = []
for n in range(1, 301):
    t = START + timedelta(days=r.uniform(0, 66)); t = t.replace(hour=r.randint(8, 16), minute=r.randint(0, 59), second=0, microsecond=0)
    steps = [("received", t, "")]
    t = later(t, r.choice([0.1, 0.2, 0.3, 1, 1, 1, 2, 2, 3]) if n != 17 else 7); steps.append(("typed", t, ""))
    if r.random() < 0.38 and n != 17:
        t = later(t, r.choice([0.1, 1, 1, 2, 3])); steps.append(("asked", t, r.choice(MISSING)))
        t = later(t, r.lognormvariate(2.3, 0.45)) if r.random() < 0.78 else TODAY + timedelta(days=9)
        steps.append(("complete", t, ""))
    t = later(t, r.choice([1, 1, 2, 2, 3, 3, 4, 5])); steps.append(("booked", t, ""))
    steps = [s for s in steps if s[1] < TODAY]
    if len(steps) > 1 and r.random() < 0.09:  # somebody pressed the button twice
        s = r.choice(steps[1:]); again = s[1] + timedelta(days=r.choice([0.01, 1, 2]))
        if again < TODAY: steps.append((s[0], again, s[2]))
    for step, when, note in steps:
        desk = step != "received"  # the mailbox writes 2026-11-02, the front desk writes 02/11/2026
        rows.append([f"L-{n:03d}", when.strftime("%d/%m/%Y %H:%M" if desk else "%Y-%m-%d %H:%M"), r.choice(SAY[step]), note])
r.shuffle(rows)
with OUT.open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["letter", "time", "step", "note"]); w.writerows(rows)
print(len(rows), "rows")
