"""Session 4 data: letters with missing details, 4 January to 2 February 2027. Constructed, always the same."""
import json, random
from datetime import date, timedelta
from pathlib import Path
r = random.Random(9)
OUT = Path(__file__).resolve().parent.parent / "starter/session-04/letters.json"
rows, n, d = [], 500, date(2027, 1, 4)
while d <= date(2027, 2, 2):
    if d.weekday() < 5:
        for _ in range(r.choice([1, 2, 2, 3])):
            n += 1
            wait = r.choice([2, 3, 4, 5, 6, 7, 8, 9])
            got = d + timedelta(days=wait) if r.random() < 0.80 else None
            rows.append({"id": f"L-{n}", "received": d.strftime("%d/%m/%Y"), "missing": r.choice(["blood test result", "blood test result", "phone number", "signature"]),
                         "answered": got.strftime("%d/%m/%Y") if got and got <= date(2027, 2, 2) else ""})
    d += timedelta(days=1)
r.shuffle(rows)
OUT.write_text("[\n" + ",\n".join(json.dumps(x) for x in rows) + "\n]\n")
print(len(rows), "letters")
