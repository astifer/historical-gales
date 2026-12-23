"""Rebuild the two curated observation tables from WHOI Tier 1 and ICOADS R3.0.0T."""

import argparse
import csv
import gzip
import tarfile
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

FIELDS = "voyage date id lat lon wind captain port attached_date".split()


def dump(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(sorted(rows))
    print(path, len(rows))


def maury(archive):
    # Specific to US Maury DCK 701. C99 is not interchangeable across decks.
    with tarfile.open(archive) as tar:
        for member in tar:
            if not member.name.endswith(".gz"):
                continue
            with gzip.open(tar.extractfile(member), "rt", encoding="latin1") as f:
                for s in f:
                    if s[118:121] != "701" or not s[12:17].strip():
                        continue
                    try:
                        day = date(int(s[:4]), int(s[4:6]), int(s[6:8]))
                    except ValueError:
                        continue
                    name = s[34:43].strip()
                    lat = int(s[12:17]) / 100
                    lon = int(s[17:23]) if s[17:23].strip() else None
                    if lon is not None:
                        lon = ((lon + 18000) % 36000 - 18000) / 100
                    bearing = int(s[46:49].strip() or 0)
                    uid = s.index("9815", 173)
                    ext = s[uid + 27 :]
                    yield name, day, (
                        s[uid + 4 : uid + 10],
                        lat,
                        lon,
                        bearing if 1 <= bearing <= 360 else None,
                        ext[170:186].strip(),
                        ext[186:210].strip(),
                        ext[:8].strip(),
                    )


def prepare(wind, archive, out):
    selected = set((out / "voyages.txt").read_text().splitlines())
    logs = []
    dates = defaultdict(list)
    with wind.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            voyage = r["LogBook ID"]
            if voyage not in selected:
                continue
            d = date.fromisoformat(r["Entry Date"])
            dates[voyage].append(d)
            logs.append(
                (
                    voyage,
                    d,
                    r["ID"],
                    r["Latitude_decimal"],
                    r["Longitude_decimal"],
                    r["WD_Bearing"],
                    "",
                    "",
                    "",
                )
            )
    if dates.keys() != selected:
        raise ValueError(f"Missing journals: {selected - dates.keys()}")
    windows = defaultdict(list)
    for voyage, days in dates.items():
        name = voyage.split(" (")[0].strip().upper()
        windows[name].append(
            (voyage, min(days) - timedelta(1), max(days) + timedelta(1))
        )
    observations = []
    for name, day, values in maury(archive):
        for voyage, start, end in windows.get(name, ()):
            if start <= day <= end:
                observations.append((voyage, day, *values))
    dump(out / "whoi.csv", logs)
    dump(out / "icoads.csv", observations)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("wind", type=Path)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--out", type=Path, default=Path("data"))
    args = parser.parse_args()
    prepare(args.wind, args.archive, args.out)
