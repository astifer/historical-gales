"""Check UID retention and UTC data across three NCAR IMMA1 archives for 1881."""

import argparse
import csv
import gzip
import hashlib
import re
import subprocess
import tarfile
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from statistics import median

SHIPS = ("Corwin", "Rodgers")
RANGES = {
    "3.0.0T": (
        "imma.part",
        185000000,
        195999999,
        "ee9681a1815ba2ce01c82e09998b99268ee7d4bb7479b125919f75f400bb2fe2",
    ),
    "3.0.0": (
        "r30.part",
        184787456,
        192310783,
        "1099e218ab41cdeb325bf82f83000e13e0278d6215c7905da831935cac561334",
    ),
    "3.1.0": (
        "r31.part",
        184722432,
        192243199,
        "65e6e0fdb2f8845505e4d16f5cd9d1ec24f64912993726c5a7690f7637d9fb26",
    ),
}


def archive(version, cache, inputs):
    name, start, end, sha = RANGES[version]
    path = cache / name
    if not path.exists() and (inputs / name).is_file():
        path = inputs / name
    if path.exists():
        blob = path.read_bytes()
    else:
        url = f"https://data.gdex.ucar.edu/d548000/imma1_r{version.lower()}/IMMA1_R{version}_1850-1899.tar"
        blob = subprocess.check_output(
            [
                "curl",
                "-fsSL",
                "--retry",
                "2",
                "--max-time",
                "120",
                "--max-filesize",
                str(end - start + 1),
                "--range",
                f"{start}-{end}",
                url,
            ]
        )
    if len(blob) != end - start + 1 or hashlib.sha256(blob).hexdigest() != sha:
        raise ValueError(
            f"Unexpected archive slice for {version}. Check byte ranges and upstream version."
        )
    if not path.exists():
        path.write_bytes(blob)
    return blob


def ship(line):
    return line[34:43].strip()


def utc(line):
    return date(int(line[:4]), int(line[4:6]), int(line[6:8]))


def observations(version, blob):
    rows = {}
    months = []
    pattern = re.escape(f"IMMA1_R{version}_1881-".encode()) + rb"(\d\d)\.gz"
    for match in re.finditer(pattern, blob):
        i = match.start()
        info = tarfile.TarInfo.frombuf(blob[i : i + 512], "ascii", "strict")
        month = int(match[1])
        months.append(month)
        buf = gzip.decompress(blob[i + 512 : i + 512 + info.size])
        for line in buf.decode("latin1").splitlines():
            # Main records only. C1 starts after the 108-character core.
            if (
                line[108:112] != " 165"
                or line[118:121] != "710"
                or ship(line) not in SHIPS
            ):
                continue
            uid = line[177:183]
            if (
                line[173:177] != "9815"
                or line[183:186] != version[:5].replace(".", "")
                or uid in rows
            ):
                raise ValueError(
                    f"Unexpected C98 layout or duplicate UID in {version}, {uid}"
                )
            if (utc(line).year, utc(line).month) != (1881, month):
                raise ValueError(f"Date outside archive month for {uid}")
            rows[uid] = line
    if months != list(range(1, 13)) or not rows:
        raise ValueError(f"Missing IMMA data in {version}")
    return rows


def imkey(line):
    # In these extracts only .00 and .99 occur. HR is in hundredths of an hour.
    try:
        hour, lat, lon, slp = [
            int(line[i:j]) for i, j in ((8, 12), (12, 17), (17, 23), (59, 64))
        ]
    except ValueError:
        return None
    if hour % 100 not in (0, 99):
        raise ValueError(f"Unexpected fraction of an hour in {line[:12]}")
    return (
        ship(line),
        hour // 100 * 60 + round(hour % 100 * 0.6),
        lat,
        lon % 36000,
        slp,
    )


def records(path):
    with path.open(newline="") as f:
        yield from csv.DictReader(f)


def other_inputs(inputs):
    products = []
    for ext in ("prev", "new"):
        ow = defaultdict(list)
        for name in SHIPS:
            for line in (inputs / f"{name}.{ext}").read_text().splitlines():
                key = imkey(line)
                if key is not None:
                    ow[key].append(utc(line))
        products.append(ow)
    ispd = defaultdict(list)
    for row in records(inputs / "pressure.csv"):
        key = (row["ship"], *(int(row[k]) for k in ("minute", "lat", "lon", "slp")))
        d = row["date"]
        ispd[key].append(date(int(d[:4]), int(d[4:6]), int(d[6:8])))
    return *products, ispd


def match(obs, others):
    bykey = defaultdict(list)
    for uid, line in obs.items():
        key = imkey(line)
        if key is not None:
            bykey[key].append(uid)
    result = {}
    for key, ids in bykey.items():
        if len(ids) == 1 and all(len(p.get(key, ())) == 1 for p in others):
            uid = ids[0]
            earlier, later, ispd = (p[key][0] for p in others)
            d = utc(obs[uid])
            result[uid] = ((ispd - d).days, d != earlier, ispd != later)
    return result


def pressure_august(obs, ispd, name):
    # Hold out pressure and coordinates. Require one report for all four timestamps.
    a, b = defaultdict(list), defaultdict(list)
    for line in obs.values():
        k = imkey(line)
        if k is not None and k[0] == name and utc(line).month == 8:
            a[utc(line), k[1]].append(k[-1])
    for k, days in ispd.items():
        if k[0] == name:
            for d in days:
                b[d, k[1]].append(k[-1])
    errors = []
    for (d, t), x in a.items():
        ys = [b[d + timedelta(days=i), t] for i in (-1, 0, 1)]
        if len(x) == 1 and all(len(y) == 1 for y in ys):
            errors.append([abs(x[0] - y[0]) for y in ys])
    return [
        len(errors),
        *[median(v) / 10 for v in zip(*errors)],
        sum(e[2] == 0 for e in errors),
    ]


def save(out, name, columns, rows):
    with (out / name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(columns.split())
        w.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--inputs",
        type=Path,
        default=Path("."),
        help="Study directory with pairs.csv and optionally the four OW files + pressure.csv",
    )
    parser.add_argument("--cache", type=Path, default=Path(".cache"))
    parser.add_argument("--out", type=Path, default=Path("."))
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    data = {v: observations(v, archive(v, args.cache, args.inputs)) for v in RANGES}
    total = data["3.0.0T"]
    pairs = {}
    for row in records(args.inputs / "pairs.csv"):
        uid = row["ICOADS_UID"]
        line = total[uid]
        if (
            uid in pairs
            or row["ship"] != ship(line)
            or row["ICOADS"] != str(utc(line))
            or int(row["minute_of_hour"]) != imkey(line)[1] % 60
        ):
            raise ValueError(f"Unexpected study row {uid}")
        pairs[uid] = (date.fromisoformat(row["ISPD"]), int(row["delta_days"]))
    cols = "release ship records absent_from_total absent_from_release absent_dups_gt2 absent_lz1 irf_disagreements utc_changed core_changed retained_links same plus1 plus2 other"
    audit = []
    for version, obs in data.items():
        for name in SHIPS:
            a = {u for u, l in total.items() if ship(l) == name}
            b = {u for u, l in obs.items() if ship(l) == name}
            kept = a if version == "3.0.0T" else {u for u in a if total[u][187] == "1"}
            missed = a - b
            delta = Counter((pairs[u][0] - utc(obs[u])).days for u in b & pairs.keys())
            audit.append(
                [
                    version,
                    name,
                    len(b),
                    len(b - a),
                    len(missed),
                    sum(int(total[u][126:128]) > 2 for u in missed),
                    sum(total[u][170] == "1" for u in missed),
                    len(kept ^ b),
                    sum(total[u][:12] != obs[u][:12] for u in a & b),
                    sum(total[u][:108] != obs[u][:108] for u in a & b),
                    sum(delta.values()),
                    delta[0],
                    delta[1],
                    delta[2],
                    sum(n for d, n in delta.items() if d not in (0, 1, 2)),
                ]
            )
    save(args.out, "release_audit.csv", cols, audit)
    if not (args.inputs / "pressure.csv").exists():
        print("Only release_audit.csv written. Four-way rematch requires study inputs.")
        return
    others = other_inputs(args.inputs)
    checks = []
    for version, obs in data.items():
        rematch = match(obs, others)
        if version == "3.0.0T" and {u: x[0] for u, x in rematch.items()} != {
            u: x[1] for u, x in pairs.items()
        }:
            raise ValueError("Reconstructed R3.0.0T links differ from pairs.csv")
        for name in SHIPS:
            links = {u: x for u, x in rematch.items() if ship(obs[u]) == name}
            delta = Counter(x[0] for x in links.values())
            aug = [x[0] for u, x in links.items() if utc(obs[u]).month == 8]
            checks.append(
                [
                    version,
                    name,
                    len(links),
                    len(links.keys() - pairs.keys()),
                    delta[0],
                    delta[1],
                    delta[2],
                    sum(n for d, n in delta.items() if d not in (0, 1, 2)),
                    sum(x[1] for x in links.values()),
                    sum(x[2] for x in links.values()),
                    len(aug),
                    aug.count(1),
                    *pressure_august(obs, others[-1], name),
                ]
            )
    save(
        args.out,
        "release_rematch.csv",
        "release ship links added same plus1 plus2 other icoads_ne_before ispd_ne_after august_links august_plus1 august_times minus1_hPa same_hPa plus1_hPa plus1_exact",
        checks,
    )


if __name__ == "__main__":
    main()
