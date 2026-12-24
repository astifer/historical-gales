"""Old Weather comparison ships. Run after extract.py on the three calendar years."""

import csv
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from inventory import months, identify
from statistics import median
from datetime import timedelta


def load(year):
    sources = {
        name: defaultdict(list) for name in ("ICOADS", "earlier", "revised", "ISPD")
    }

    def imma(src, line):
        if not line.startswith(str(year)):
            return
        ship = line[34:43].strip()
        if ship in ("Corwin", "Rodgers"):
            return
        try:
            hr, lat, lon, p = (
                int(line[a:b]) for a, b in ((8, 12), (12, 17), (17, 23), (59, 64))
            )
        except ValueError:
            return
        assert hr % 100 in (0, 99)
        minute = hr // 100 * 60 + round(hr % 100 * 0.6)
        d = date(year, int(line[4:6]), int(line[6:8]))
        if src == "ICOADS":
            offset = line.index("9815", 173) + 4
            tag = line[offset : offset + 6]
        elif src == "revised":
            tag = line.split()[-1]
        else:
            tag = ""
        sources[src][ship, minute, lat, lon % 36000, p].append((d, tag))

    for m in months(Path(f"raw/{year}.part").read_bytes(), year):
        for l in m:
            if l[118:121] == "710":
                imma("ICOADS", l)
    for name in ["Bear.1884", "Jeannette", "Yukon", "Rush"]:
        for ext, src in [("prev", "earlier"), ("new", "revised")]:
            for line in Path(f"raw/{name}.{ext}").read_text().splitlines():
                imma(src, line)
    with open(f"raw/{year}.csv") as f:
        for r in csv.DictReader(f):
            if r["ship"] in ["Corwin", "Rodgers"]:
                continue
            dt = r["date"]
            assert int(dt[:4]) == year
            d = date(year, int(dt[4:6]), int(dt[6:8]))
            assert not int(r["seconds"])
            sources["ISPD"][
                (r["ship"], *(int(r[k]) for k in ["minute", "lat", "lon", "slp"]))
            ].append((d, r["obsno"]))
    return sources


def byship(sets, ship, alias=False):
    out = []
    for source, obs in sets.items():
        match = "Yukon" if alias and source in {"revised", "ISPD"} else ship
        out.append({k[1:]: v for k, v in obs.items() if k[0] == match})
    return out


def matches(obs, drop=False):
    maps = []
    for m in obs:
        a = defaultdict(list)
        for k, vs in m.items():
            for day, tag in vs:
                a[k[:-1] if drop else k].append((day, tag, k[-1]))
        maps.append(a)
    return [
        [m[k][0] for m in maps]
        for k in sorted(maps[0])
        if all(len(m.get(k, ())) == 1 for m in maps)
    ]


def pressure(a, b):
    def clock(a):
        lookup = defaultdict(list)
        for (t, x, y, p), vs in a.items():
            for d, _ in vs:
                lookup[d, t].append(p)
        return lookup

    r, s = clock(a), clock(b)
    rows = []
    for (d, t), ps in sorted(r.items()):
        if len(ps) != 1:
            continue
        q = [s[d + timedelta(days=i), t] for i in [-1, 0, 1]]
        if all(len(p) == 1 for p in q):
            rows.append([abs(p[0] - ps[0]) / 10 for p in q])
    return rows


def paired_counts(rows):
    offsets = Counter((d[0] - a[0]).days for a, b, c, d in rows)
    return [
        len(rows),
        offsets[-1],
        offsets[0],
        offsets[1],
        offsets[2],
        sum(n for diff, n in offsets.items() if diff not in (-1, 0, 1, 2)),
        sum(len({v[2] for v in row}) == 1 for row in rows),
        sum(a[0] != b[0] or c[0] != d[0] for a, b, c, d in rows),
    ]


def analyze():
    groups = []
    stats = []
    lagged = []
    examples = []
    for y in [1881, 1880, 1884]:
        raw = identify(Path(f"raw/{y}.part").read_bytes(), y)
        data = load(y)
        if y == 1880:
            # Only the identification field in the Yukon file motivates this alternative.
            for version, expected in [("prev", "Unalga_II"), ("new", "Yukon")]:
                assert {
                    l[34:43].strip()
                    for l in Path("raw/Yukon." + version).read_text().splitlines()
                    if l.startswith("1880")
                } == {expected}
        labels = sorted(set(raw) - {"Corwin", "Rodgers"})
        for ship in labels:
            for alias in (
                [False, True] if y == 1880 and ship == "Unalga_II" else [False]
            ):
                g = [y, ship, "Yukon" if alias else ship]
                sets = byship(data, ship, alias)
                full = [
                    Counter((d, k) for k, vs in m.items() for d, tag in vs)
                    for m in sets
                ]
                groups.append(
                    [
                        *g,
                        raw[ship],
                        *(sum(m.values()) for m in full),
                        *(len(m) for m in full),
                        sum((full[0] & full[1]).values()),
                        sum((full[2] & full[-1]).values()),
                    ]
                )
                # Keep one copy of each full tuple only for a secondary sensitivity analysis.
                collapsed = [
                    {k: list(dict(vs).items()) for k, vs in m.items()} for m in sets
                ]
                for variant, links in [
                    ("exact", matches(sets)),
                    ("no_slp", matches(sets, True)),
                    ("collapsed", matches(collapsed)),
                ]:
                    stats.append([*g, variant, *paired_counts(links)])
                    if variant == "exact":
                        for (
                            (d, uid, p),
                            (b, _, _),
                            (c, page, _),
                            (e, obsno, _),
                        ) in links:
                            examples.append([*g, uid, d, b, c, e, (e - d).days, page])
                test = pressure(sets[0], sets[-1])
                for i in range(3):
                    vals = [r[i] for r in test]
                    lagged.append(
                        [
                            *g,
                            i - 1,
                            len(vals),
                            round(median(vals), 3) if vals else "",
                            vals.count(0),
                        ]
                    )
    names = "year early_id late_id "
    for file, header, rows in [
        (
            "inventory",
            "deck710 ICOADS earlier revised ISPD distinct_ICOADS distinct_earlier distinct_revised distinct_ISPD same_ICOADS_earlier same_revised_ISPD",
            groups,
        ),
        (
            "links",
            "variant n minus1 same plus1 plus2 other identical_slp lineage_date_disagreements",
            stats,
        ),
        ("lags", "ISPD_lag_days n median_abs_hPa exact", lagged),
        (
            "pairs",
            "ICOADS_UID ICOADS_date earlier_date revised_date ISPD_date change_days revised_page",
            examples,
        ),
    ]:
        with open("control_" + file + ".csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow((names + header).split())
            w.writerows(rows)


if __name__ == "__main__":
    analyze()
