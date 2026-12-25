"""Session 5 data: letters of two clinics, and who opened the list. Constructed, always the same."""
import csv, json, random
from datetime import date, timedelta
from pathlib import Path
r = random.Random(52)
OUT = Path(__file__).resolve().parent.parent / "starter/session-05"
DETAILS = ["phone number", "signature", "blood test result", "weight"]
rows = []
for n in range(601, 631):
    clinic = "Mill Lane" if n % 5 < 3 else "Orchard Road"
    d = date(2027, 2, 1) + timedelta(days=r.randint(0, 7))
    rows.append({"id": f"L-{n}", "clinic": clinic, "wants": r.choice(["scan", "scan", "specialist"]), "received": d.isoformat(),
                 "has": [x for x in DETAILS if r.random() < (0.45 if x == "weight" else 0.75)]})
(OUT / "letters.json").write_text("[\n" + ",\n".join(json.dumps(x) for x in rows) + "\n]\n")
log = []
for i in range(15):                                                  # three working weeks from 18 January 2027
    d = date(2027, 1, 18) + timedelta(days=i + 2 * (i // 5))
    for clinic, p in (("Mill Lane", (1, 1, 1)), ("Orchard Road", (1, .6, .2))):
        opened = r.random() < p[i // 5]
        log.append([d.isoformat(), clinic, 6 if clinic == "Mill Lane" else 3, (r.randint(4, 6) if clinic == "Mill Lane" else r.randint(1, 3)) if opened else 0])
with (OUT / "use.csv").open("w", newline="") as f:
    w = csv.writer(f); w.writerow(["day", "clinic", "on_list", "called"]); w.writerows(log)
