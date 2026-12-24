"""Run locally with standard Python 3.9+. Compare series ignoring the dates."""

from datetime import date
from collections import Counter, defaultdict
from pathlib import Path
import csv, gzip
from marine_clock import imma_minute, hhmm_minute

names = ["Corwin", "Rodgers"]


def imma(s):
    try:
        return (
            s[34:43].strip(),
            imma_minute(s[8:12]),
            int(s[12:17]),
            int(s[17:23]) % 36000,
            int(s[59:64]),
        ), date(int(s[:4]), int(s[4:6]), int(s[6:8]))
    except ValueError:
        return None, None


def load(records):
    d = defaultdict(list)
    for k, v in records:
        if k:
            d[k].append(v)
    return d


def issued(which):
    return load(
        imma(s)
        for name in names
        for s in Path(name + "." + which).read_text().splitlines()
    )


from datetime import datetime


def diff(a, b):
    return (
        None
        if "NA" in (a, b)
        else (datetime.strptime(b, "%d/%m/%Y") - datetime.strptime(a, "%d/%m/%Y")).days
    )


pages = {}
for n in names:
    for line in Path(n + ".qc").read_text().splitlines():
        key, a, b = line.split()
        pages[key] = (n, a, b, diff(a, b), int(key[-1], 16) % 2)
for n in names:
    print(
        n,
        "ID parity, local shifts",
        Counter((par, d) for ship, a, b, d, par in pages.values() if ship == n),
    )
assert len(pages) == 648
with open("pages.csv", "w") as f:
    w = csv.writer(f)
    w.writerow("asset ship old_local new_local shift_local_days asset_parity".split())
    for key, row in pages.items():
        w.writerow([key, *row])
old, new = issued("prev"), issued("new")
ids = {
    imma(s): s.split()[-1]
    for n in names
    for s in Path(n + ".new").read_text().splitlines()
}

with open("ispd.csv") as h:
    I = load(
        (
            (
                r["id"],
                hhmm_minute(r["ts"][8:12]),
                round(float(r["lat"]) * 100),
                round(float(r["lon"]) * 100),
                round(float(r["slp"]) * 10),
            ),
            (date(1881, 7, int(r["ts"][6:8])), r["skip"], r["qc"], r["obsno"]),
        )
        for r in csv.DictReader(h)
        if r["id"] in names
    )
with gzip.open("IMMA1_R3.0.0T_1881-07.gz", "rt", encoding="latin1") as h:
    raw = [
        (imma(s), s[s.index("9815", 173) + 4 : s.index("9815", 173) + 10])
        for s in h
        if s[118:121] == "710" and s[34:43].strip() in names
    ]
R = load((k, (d, u)) for (k, d), u in raw)
rows = []
for k, v in R.items():
    if not all(len(m[k]) == 1 for m in [R, I, old, new]):
        continue
    d, u = v[0]
    di, skip, qc, n = I[k][0]
    do = old[k][0]
    dn = new[k][0]
    key = ids[k, dn]
    assert d == do and dn == di
    assert pages[key][0] == k[0]
    rows.append(
        [*k, d, u, do, dn, di, n, key, *pages[key][1:], skip, qc, (di - d).days]
    )
with open("linked.csv", "w") as f:
    w = csv.writer(f)
    w.writerow(
        "ship utc_minute lat100 lon100E slp10 date_ICOADS_R300 uid date_old_weather_before date_old_weather_after date_ISPD obsno asset old_local new_local shift_local_days asset_parity skipped qc_fail shift_days".split()
    )
    w.writerows(rows)
for name in names:
    a = [r for r in rows if r[0] == name]
    print(
        name,
        "R raw",
        sum(k and k[0] == name for (k, d), u in raw),
        "R key valid",
        sum(len(v) for k, v in R.items() if k[0] == name),
        "I",
        sum(len(v) for k, v in I.items() if k[0] == name),
        "matched",
        len(a),
    )
    print(Counter((r[5] == r[7], r[8] == r[9], r[-1], r[-3], r[-2]) for r in a))
    print(
        "R:I direct",
        Counter(
            (I[k][0][0] - v[0][0]).days
            for k, v in R.items()
            if k[0] == name and len(v) == len(I[k]) == 1
        ),
    )
    print(
        "old vs new entire voyage",
        Counter(
            (new[k][0] - v[0]).days
            for k, v in old.items()
            if k[0] == name and len(v) == len(new[k]) == 1
        ),
    )


print("Local vs UTC shifts", Counter((r[-5], r[-1]) for r in rows))
assert len(rows) == 1326 and sum(r[-1] == 1 for r in rows) == 522
print(
    "Distinct pages",
    len(set(r[11] for r in rows)),
    len(set(r[11] for r in rows if r[-1] == 1)),
)
