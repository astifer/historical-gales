"""Compare four historical products by observation content. Run from this directory."""

import csv, gzip, re, tarfile
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from marine_clock import imma_minute

ships = ["Corwin", "Rodgers"]
products = ["ICOADS", "before", "after", "ISPD"]
data = {p: defaultdict(list) for p in products}
skipped = Counter()


def consume(p, line):
    ship = line[34:43].strip()
    if ship not in ships or (p == "ICOADS" and line[118:121] != "710"):
        return
    try:
        hr, lat, lon, slp = [
            int(line[i:j]) for i, j in ((8, 12), (12, 17), (17, 23), (59, 64))
        ]
    except ValueError:
        skipped[p, ship] += 1
        return
    day = date(int(line[:4]), int(line[4:6]), int(line[6:8]))
    assert day.year == 1881 and hr % 100 in (0, 99)
    minute = imma_minute(hr)
    if p == "ICOADS":
        i = line.index("9815", 173) + 4
        tag = line[i : i + 6]
    elif p == "after":
        tag = line.split()[-1]
    else:
        tag = ""
    data[p][ship, minute, lat, lon % 36000, slp].append((day, tag))


for ship in ships:
    for p, ext in [("before", "prev"), ("after", "new")]:
        for l in Path(ship + "." + ext).read_text().splitlines():
            consume(p, l)
block = Path("imma.part").read_bytes()
months = []
for match in re.finditer(rb"IMMA1_R3.0.0T_1881-(\d\d).gz", block):
    i = match.start()
    header = tarfile.TarInfo.frombuf(block[i : i + 512], "ascii", "strict")
    months.append(int(match[1]))
    for l in (
        gzip.decompress(block[i + 512 : i + 512 + header.size])
        .decode("latin1")
        .splitlines()
    ):
        consume("ICOADS", l)
assert months == list(range(1, 13))
with open("pressure.csv") as f:
    for r in csv.DictReader(f):
        s = r["date"]
        d = date(int(s[:4]), int(s[4:6]), int(s[6:]))
        key = (r["ship"], *(int(r[t]) for t in ["minute", "lat", "lon", "slp"]))
        data["ISPD"][key].append((d, r["obsno"]))
print("Incomplete IMMA rows", skipped)


def series(p, ship, month=0):
    return Counter(
        (k, v[0])
        for k, vs in data[p].items()
        if k[0] == ship
        for v in vs
        if not month or v[0].month == month
    )


def common(a, b):
    return sum((a & b).values())


def collisions(c):
    times = Counter()
    for (k, d), n in c.items():
        times[d, k[1]] += n
    return sum(n > 1 for n in times.values())


def link(keys):
    out = []
    for k in sorted(keys):
        if not all(len(data[p].get(k, ())) == 1 for p in products):
            continue
        (a, u), (b, _), (c, page), (d, obs) = [data[p][k][0] for p in products]
        out.append([k[0], u, page, a, b, c, d, (d - a).days, k[1] % 60, k[1], k[4]])
    return out


pairs = link(data["ICOADS"])
with open("pairs.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        "ship ICOADS_UID OW_page ICOADS before after ISPD delta_days minute_of_hour utc_minute slp10".split()
    )
    w.writerows(pairs)
with open("monthly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        [
            "ship",
            "month",
            *products,
            "ICOADS_before",
            "ICOADS_after",
            "ISPD_before",
            "ISPD_after",
            "ICOADS_collisions",
            "ISPD_collisions",
            "links",
            "minus",
            "zero",
            "plus_one",
            "plus_other",
            "ICOADS_ne_before",
            "ISPD_ne_after",
        ]
    )
    for ship in ships:
        for month in [0, *range(1, 13)]:
            a, b, c, d = [series(p, ship, month) for p in products]
            if not any([a, b, c, d]):
                continue
            subset = [
                r for r in pairs if r[0] == ship and (not month or r[3].month == month)
            ]
            ct = Counter(r[7] for r in subset)
            row = [
                ship,
                month,
                *[sum(m.values()) for m in (a, b, c, d)],
                common(a, b),
                common(a, c),
                common(d, b),
                common(d, c),
                collisions(a),
                collisions(d),
                len(subset),
                sum(n for x, n in ct.items() if x < 0),
                ct[0],
                ct[1],
                sum(n for x, n in ct.items() if x > 1),
                sum(r[3] != r[4] for r in subset),
                sum(r[5] != r[6] for r in subset),
            ]
            print(*row, ct)
            w.writerow(row)
print(
    "all links",
    len(pairs),
    Counter(r[7] for r in pairs),
    len(set(r[2] for r in pairs)),
    len(set(r[2] for r in pairs if r[7])),
)
