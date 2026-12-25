"""Session 3 data: two exports from the old letter system. Constructed, always the same."""
import random
from pathlib import Path
r = random.Random(33)
OUT = Path(__file__).resolve().parent.parent / "starter/session-03"
WANT = ["heart scan", "knee scan", "skin specialist", "heart specialist", "back scan"]
MISS = ["", "", "", "blood test result", "phone number"]
base = []
for n in range(401, 441):
    d = r.randint(4, 21)
    base.append({"id": f"L-{n}", "p": f"P{r.randint(10000, 99999)}", "d": f"{d:02d}/01/2027", "w": r.choice(WANT), "m": r.choice(MISS), "c": f"{d + r.randint(0, 1):02d}/01/2027"})
mon = [dict(b) for b in base[:28]]
for i in (3, 9, 9, 17): mon.insert(r.randint(i + 1, len(mon)), dict(base[i]))      # the export repeats rows
mon[5]["p"] = ""; mon[14]["d"] = "31/02/2027"; mon[22]["id"] = "403"               # rows nobody can use as they are
lines = ["Letter No,Patient No,Received,Wants,Missing,Changed"] + [",".join(x[k] for k in ("id", "p", "d", "w", "m", "c")) for x in mon]
(OUT / "monday.csv").write_text("\n".join(lines) + "\n")
tue = [dict(b) for b in base[10:]]
for i in (0, 4, 7, 11): tue[i]["m"] = ""; tue[i]["c"] = "26/01/2027"               # the doctor has answered
tue.insert(20, dict(tue[2])); tue[25]["d"] = "soon"; tue[8]["c"] = "02/01/2027"; tue[8]["w"] = "OLD COPY"
lines = ["Received;Reference;Patient No;Changed;Wants;Fax;Missing"] + [";".join((x["d"], x["id"], x["p"], x["c"], x["w"], "", x["m"])) for x in tue]
(OUT / "tuesday.csv").write_text("\n".join(lines) + "\n")
(OUT / "wednesday.csv").write_text("Received;Reference;Changed;Wants;Fax;Missing\n25/01/2027;L-441;25/01/2027;knee scan;;\n")
