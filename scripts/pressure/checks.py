"""Run after preparing input files. Generates the tables used in the note."""

from compare import data, products, ships, pairs, series, defaultdict, Counter, csv
from statistics import median
from datetime import timedelta


def by_time(p, s):
    u = defaultdict(list)
    for (k, d), n in series(p, s).items():
        u[d, k[1]].extend([k] * n)
    return u


def pressure_check():
    # Here, only the vessel and clock select the rows; pressure and position are held out.
    summary = []
    days = []
    for s in ships:
        a, b = by_time("ICOADS", s), by_time("ISPD", s)
        for month in range(1, 13):
            daily = defaultdict(list)
            for (d, h), t in sorted(a.items()):
                if d.month != month or len(t) != 1:
                    continue
                ns = [b[d + timedelta(days=i), h] for i in [-1, 0, 1]]
                if any(len(n) != 1 for n in ns):
                    continue
                daily[d].append([abs(n[0][-1] - t[0][-1]) for n in ns])
            if not daily:
                continue
            vals = [v for vs in daily.values() for v in vs]
            for i, v in enumerate(zip(*vals)):
                summary.append(
                    [
                        s,
                        month,
                        i - 1,
                        len(vals),
                        median(v) / 10,
                        v.count(0),
                        sum(x > 50 for x in v),
                    ]
                )
            for d, vs in daily.items():
                days.append([s, d, len(vs), *[median(v) / 10 for v in zip(*vs)]])
    for fn, header, rows in [
        (
            "pressure_check",
            "ship ICOADS_month lag_days n median_abs_hPa exact above_5_hPa",
            summary,
        ),
        ("daily", "ship ICOADS_date n minus_hPa same_hPa plus_hPa", days),
    ]:
        with open(fn + ".csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header.split())
            w.writerows(rows)


def without_pressure():
    z = {p: defaultdict(list) for p in products}
    for p in products:
        for k, vs in data[p].items():
            for d, t in vs:
                z[p][k[:-1]].append((d, k[-1]))
    rows = [
        [z[p][k][0] for p in products]
        for k in z["ICOADS"]
        if all(len(z[p].get(k, ())) == 1 for p in products)
    ]
    print(
        "Leaving out pressure",
        len(rows),
        "identical pressures",
        sum(len({v[1] for v in r}) == 1 for r in rows),
        "date deltas",
        Counter((r[3][0] - r[0][0]).days for r in rows),
        "exceptions",
        sum(a[0] != b[0] or c[0] != d[0] for a, b, c, d in rows),
    )


def july_audit():
    # Reproduce the previous screening on the full Old Weather versions and July archive subsets.
    for legacy in (True, False):
        subset = {}
        for p in products:
            sub = defaultdict(list)
            for k, vs in data[p].items():
                ship, t, lat, lon, slp = k
                if p == "ISPD" and not (lat > 3500 and 13000 <= lon <= 23600):
                    continue
                if legacy:
                    # Reconstruct the two historical encodings before comparison.
                    hh, mm = divmod(t, 60)
                    t = 100 * hh + (99 if p != "ISPD" and mm == 59 else mm)
                sub[ship, t, lat, lon, slp].extend(
                    v for v in vs if p in ("before", "after") or v[0].month == 7
                )
            subset[p] = sub
        hits = {
            k
            for k in subset["ICOADS"]
            if all(len(subset[p].get(k, ())) == 1 for p in products)
        }
        print(
            "July, legacy clock comparison" if legacy else "July, same units",
            len(hits),
            Counter(
                (subset["ISPD"][k][0][0] - subset["ICOADS"][k][0][0]).days for k in hits
            ),
        )
        if not legacy:
            assert {r[1] for r in pairs if r[3].month == r[6].month == 7} == {
                subset["ICOADS"][k][0][1] for k in hits
            }


pressure_check()
without_pressure()
july_audit()
for m in sorted(set(r[3].month for r in pairs)):
    s = [r for r in pairs if r[3].month == m]
    print(
        "Month",
        m,
        len(s),
        Counter(r[7] for r in s),
        len({r[2] for r in s}),
        "changed month",
        Counter((r[0], r[3], r[6]) for r in s if m != r[6].month),
    )
for ship in ships:
    for p in ["ICOADS", "ISPD"]:
        print(
            "August minimum",
            p,
            ship,
            min((k[4] / 10, t, k, data[p][k]) for k, t in series(p, ship, 8)),
        )

# Keep one occurrence per calendar date and full key as a separate sensitivity check.
# Do not use the reduced sets to infer unique page IDs.
distinct = {
    p: {key: {d for d, _ in values} for key, values in data[p].items()}
    for p in products
}
collapsed = Counter(
    (next(iter(distinct["ISPD"][k])) - next(iter(ds))).days
    for k, ds in distinct["ICOADS"].items()
    if all(len(distinct[p].get(k, ())) == 1 for p in products)
)
print("Repeated dated keys counted once", collapsed)
assert collapsed == {0: 903, 1: 5580, 2: 21}
