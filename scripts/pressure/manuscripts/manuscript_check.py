"""Check paired 1881 weather and date leaves against the linked archive rows.

Run python3 manuscript_check.py [input_dir] in the directory for the outputs.
Inputs from the main comparison are pairs.csv, pressure.csv, imma.part,
Corwin.new and Rodgers.new. Only the optional --scans reads remote files.
"""

import argparse
import csv
import gzip
import hashlib
import math
import re
import tarfile
import urllib.request
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

# Our manual readings of the right halves. Keep the conflicting Saturday as written.
HEADINGS = {
    "Corwin": {
        243: ("Friday", "05-13"),
        244: ("Friday", "05-13"),
        327: ("Thursday", "08-04"),
        356: ("Friday", "09-02"),
        357: ("Saturday", "09-03"),
        358: ("Monday", "09-05"),
        359: ("Tuesday", "09-06"),
        362: ("Friday", "09-09"),
        363: ("", ""),
        364: ("Saturday", "09-10"),
    },
    "Rodgers": {
        14: ("Thursday", "06-09"),
        15: ("Thursday", "06-09"),
        16: ("Friday", "06-10"),
        17: ("Saturday", "06-10"),
        18: ("Sunday", "06-12"),
        19: ("Monday", "06-13"),
        27: ("Tuesday", "06-21"),
        28: ("Wednesday", "06-2?"),
        29: ("Thursday", "06-23"),
        31: ("Saturday", "06-25"),
        50: ("Thursday", "07-14"),
        51: ("Friday", "07-15"),
        52: ("Saturday", "07-16"),
        81: ("Sunday", "08-14"),
    },
}
# Ship, image number -> ship hour: (barometer in hundredths of an inch,
# attached thermometer in degrees F). Read from the scans with the archive
# values available for comparison. The Corwin 05:00 entry is faint.
READINGS = {
    ("Corwin", 327): {4: (2950, 60), 5: (2900, 60), 6: (2950, 58)},
    ("Corwin", 358): {12: (2972, 54)},
    ("Rodgers", 16): {1: (3018, 58)},
    ("Rodgers", 17): {1: (3014, 60)},
    ("Rodgers", 18): dict(
        enumerate(
            [
                (3016, 60),
                (3016, 60),
                (3016, 60),
                (3014, 59),
                (3014, 59),
                (3014, 59),
                (3014, 59),
                (3014, 59),
                (3016, 60),
                (3016, 60),
                (3018, 62),
                (3018, 61),
                (3016, 65),
                (3016, 65),
                (3016, 64),
                (3014, 64),
                (3014, 62),
                (3014, 62),
                (3012, 60),
                (3010, 60),
                (3005, 62),
                (3005, 62),
                (3005, 60),
                (3005, 60),
            ],
            start=1,
        )
    ),
    ("Rodgers", 81): {17: (2916, 59)},
}
PREFIX = "500dc366cd0db40002000"
# Left and right image numbers were checked in scripts/dump_events/<ship>.out
# at oldweather/oldWeather3 commit df77c6eaa12b51d65fb0c239279542d35b2ca3c5.
WEATHER = {
    ("Corwin", 327): "f11",
    ("Corwin", 358): "f4f",
    ("Rodgers", 16): "f7d",
    ("Rodgers", 17): "f7f",
    ("Rodgers", 18): "f81",
    ("Rodgers", 81): "fff",
}
MINIMA = {"CZN8MI", "CZN91G"}


def images(ship, number):
    base = f"https://oldweather.s3.amazonaws.com/ow3/USS%20{ship}/{ship}_1881/"
    stem = f"pics2%20{number}" if ship == "Corwin" else f"b001of010_{number:04}"
    return [base + stem + f"_{side}.jpg" for side in (0, 1)]


def scan_manifest(download):
    rows = []
    for ship, pages in HEADINGS.items():
        for n, (weekday, md) in pages.items():
            day = "1881-" + md if md else ""
            calendar = (
                date.fromisoformat(day).strftime("%A") if day and "?" not in day else ""
            )
            urls = images(ship, n)
            row = [ship, n, weekday, day, calendar, *urls]
            if download:
                for side, url in enumerate(urls):
                    path = Path(f"{ship[0]}{n}{side}.jpg")
                    if not path.exists():
                        with urllib.request.urlopen(url, timeout=60) as response:
                            data = response.read()
                        assert data.startswith(b"\xff\xd8")
                        path.write_bytes(data)
                    row.append(hashlib.sha256(path.read_bytes()).hexdigest())
            rows.append(row)
    fields = "ship image written_weekday written_date calendar_weekday weather_url heading_url"
    if download:
        fields += " weather_sha256 heading_sha256"
    if download or not Path("scan_manifest.csv").exists():
        save("scan_manifest", fields, rows)


def save(name, fields, rows):
    with open(name + ".csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields.split())
        w.writerows(rows)


def corrected(p100, temp, lat):
    # MarineOb/lmrlib.pm at IMMA be54ffb031c3919e138ce0fc5684a0abdf992eb7.
    # fwbptf, fxeimb, fwbpgv (mode 2), using the published rounded latitude.
    hot = 0.000101 * (temp - 32)
    scale = 0.0000102 * (temp - 62)
    pressure = p100 / 100 * (1 - (hot - scale) / (1 + hot)) * 33.86389
    c = math.cos(2 * math.radians(lat / 100))
    return pressure * (1 - 0.0026373 * c + 0.0000059 * c * c)


def imma(line):
    year, month, day, hh, lat, lon, slp = (
        int(line[i:j])
        for i, j in [(0, 4), (4, 6), (6, 8), (8, 12), (12, 17), (17, 23), (59, 64)]
    )
    hour, frac = divmod(hh, 100)
    assert frac in (0, 99)
    minute = 60 * hour + round(frac * 0.6)
    return date(year, month, day), minute, lat, lon % 36000, slp


def archive_rows(root, selected):
    uid_rows = {}
    block = (root / "imma.part").read_bytes()
    for match in re.finditer(rb"IMMA1_R3.0.0T_1881-(?:06|08|09)\.gz", block):
        i = match.start()
        header = tarfile.TarInfo.frombuf(block[i : i + 512], "ascii", "strict")
        raw = gzip.decompress(block[i + 512 : i + 512 + header.size])
        for line in raw.decode("latin1").splitlines():
            if line[34:43].strip() not in HEADINGS or line[118:121] != "710":
                continue
            j = line.index("9815", 173) + 4
            uid = line[j : j + 6]
            if uid in selected:
                assert (
                    uid not in uid_rows and selected[uid]["ship"] == line[34:43].strip()
                )
                uid_rows[uid] = imma(line)
    assert uid_rows.keys() == selected.keys()
    return uid_rows


def stamp(day, minute):
    return f"{day}T{minute // 60:02}:{minute % 60:02}Z"


def collision_audit(root, ispd):
    # Labels describe specific image pairs. They are not rules for redating.
    kinds = {
        ("0e69", "0e6b"): ("Corwin 243/244", "repeated weather image"),
        ("0f57", "0f59"): ("Corwin 362/363", "blank facing leaf"),
        ("0f79", "0f7b"): ("Rodgers 14/15", "repeated weather image"),
        ("0f7d", "0f7f"): (
            "Rodgers 16/17",
            "Friday and Saturday both labelled June 10",
        ),
        ("0f93", "0f95"): ("Rodgers 27/28", "Tuesday and Wednesday both coded June 21"),
        ("0f9b", "0f9c"): ("Rodgers 31", "weather and narrative halves"),
        ("0fc1", "0fc3"): ("Rodgers 50/51", "180 degree crossing"),
        ("0fc3", "0fc5"): ("Rodgers 51/52", "180 degree crossing"),
    }
    by_time = defaultdict(list)
    dateline = []
    for ship in HEADINGS:
        for line in (root / (ship + ".new")).read_text().splitlines():
            if not all(
                line[i:j].strip() for i, j in ((8, 12), (12, 17), (17, 23), (59, 64))
            ):
                continue
            d, minute, lat, lon, p = imma(line)
            page = line.split()[-1]
            by_time[ship, d, minute].append((page, lat, lon, p))
            if ship == "Rodgers" and page.endswith("0fc3"):
                # This page has 24 hourly rows in ship order. Replay rxltut.
                local = date.fromisoformat("1881-" + HEADINGS[ship][51][1])
                h = len(dateline) + 1
                local_minutes = h * 60 if h != 24 else 1439
                west = 36000 - lon
                offset = (west + 749) // 1500 - 24 * (west >= 18000)
                days, utc = divmod(local_minutes + offset * 60, 1440)
                assert (local + timedelta(days=days), utc) == (d, minute)
                dateline.append((h, lon / 100, offset, stamp(d, minute)))
    assert len(dateline) == 24
    assert [r[2] for r in dateline] == [12] * 11 + [-12] * 13
    print("Rodgers 51, before and after reaching 180 degrees", dateline[10:12])
    collisions = {k for k, v in by_time.items() if len(v) > 1}
    assert collisions == {k for k, v in ispd.items() if len(v) > 1}
    summary = []
    for ship, d, m in sorted(collisions):
        key = ship, d, m
        first, second = by_time[key]
        assert Counter([first[1:], second[1:]]) == Counter(ispd[key])
        a, lat, lon, p = first
        b, lat2, lon2, p2 = second
        if a == b:
            # All these same-page pairs occur near 172.5 or 157.5 W.
            # Minute 59 in this archive represents the final 23.99 ship hour.
            boundary = min((15750, 17250), key=lambda x: abs(36000 - lon - x))
            assert (
                lon < lon2 and 36000 - lon >= boundary and 36000 - lon2 <= boundary + 1
            )
            scans, label = "", "same page near a time zone boundary"
        else:
            scans, label = kinds[a[-4:], b[-4:]]
            if label == "repeated weather image":
                assert first[1:] == second[1:]
            if scans in ("Rodgers 16/17", "Rodgers 27/28"):
                assert p != p2
        summary.append(
            [
                ship,
                stamp(d, m),
                a,
                b,
                lat / 100,
                lon / 100,
                p / 10,
                lat2 / 100,
                lon2 / 100,
                p2 / 10,
                scans,
                label,
            ]
        )
    print("ISPD collision groups", Counter(r[-1] for r in summary))
    assert len(summary) == 145
    save(
        "collision_audit",
        "ship UTC OW_page_1 OW_page_2 lat1_N lon1_E hPa_1 lat2_N lon2_E hPa_2 images observation",
        summary,
    )


def check(root):
    with (root / "pairs.csv").open() as f:
        selected = {
            r["ICOADS_UID"]: r
            for r in csv.DictReader(f)
            if r["delta_days"] == "2" or r["ICOADS_UID"] in MINIMA
        }
    uid_rows = archive_rows(root, selected)
    rows = defaultdict(dict)
    ids = {PREFIX + suffix: key for key, suffix in WEATHER.items()}
    for ship in HEADINGS:
        for line in (root / (ship + ".new")).read_text().splitlines():
            page = line.split()[-1]
            if page not in ids:
                continue
            key = ids[page]
            assert key[0] == ship
            d, minute, lat, lon, slp = values = imma(line)
            # rxltut for the selected pages, all west of Greenwich.
            west = 36000 - lon
            assert 0 < west < 18000
            shift = (west + 749) // 1500
            local = d - timedelta(days=minute < shift * 60)
            assert local == date.fromisoformat("1881-" + HEADINGS[ship][key[1]][1])
            m = (minute - 60 * shift) % 1440
            assert m == 1439 or m % 60 == 0
            h = 24 if m == 1439 else m // 60
            assert h not in rows[key]
            rows[key][h] = values
    ispd = defaultdict(list)
    with (root / "pressure.csv").open() as f:
        for r in csv.DictReader(f):
            d = datetime.strptime(r["date"], "%Y%m%d").date()
            ispd[r["ship"], d, int(r["minute"])].append(
                tuple(int(r[k]) for k in ("lat", "lon", "slp"))
            )

    collision_audit(root, ispd)
    links = []
    for uid, pair in selected.items():
        ship, n = key = ids[pair["OW_page"]]
        a, m, lat, lon, p = uid_rows[uid]
        b = date.fromisoformat(pair["ISPD"])
        assert str(a) == pair["ICOADS"] and str(b) == pair["after"]
        assert (b - a).days == int(pair["delta_days"])
        assert ispd[ship, b, m].count((lat, lon, p)) == 1
        (h,) = (h for h, v in rows[key].items() if v == (b, m, lat, lon, p))
        obs, tf = READINGS[key][h]
        estimate = corrected(obs, tf, lat)
        links.append(
            [
                ship,
                n,
                pair["OW_page"],
                uid,
                "1881-" + HEADINGS[ship][n][1],
                h,
                stamp(a, m),
                stamp(b, m),
                (b - a).days,
                lat / 100,
                lon / 100,
                f"{obs/100:.2f}",
                tf,
                f"{estimate:.3f}",
                p / 10,
                round(estimate * 10) == p,
            ]
        )
    assert all(r[-1] for r in links)
    assert len(links) == 23 and sum(r[8] == 2 for r in links) == 21
    save(
        "manuscript_links",
        "ship image OW_page ICOADS_UID written_date ship_hour ICOADS_UTC ISPD_UTC delta_days lat_N lon_E inHg attached_F recalculated_hPa archive_hPa agrees_to_tenth",
        sorted(links),
    )
    print("Selected observations", Counter((r[0], r[1], r[-1]) for r in links))

    # Count all 24 pairs in revised IMMA and ISPD without requiring unique
    # pressure and position over the year. Check the following day's gap.
    friday, saturday = rows["Rodgers", 16], rows["Rodgers", 17]
    assert set(friday) == set(saturday) == set(range(1, 25))
    doubles = []
    for h in range(1, 25):
        d, m, lat, lon, p = friday[h]
        d2, m2, lat2, lon2, q = saturday[h]
        assert (d, m, lat, lon) == (d2, m2, lat2, lon2) and p != q
        assert sorted(ispd["Rodgers", d, m]) == sorted([(lat, lon, p), (lat, lon, q)])
        assert not ispd["Rodgers", d + timedelta(days=1), m]
        doubles.append(
            [h, stamp(d, m), p / 10, q / 10, stamp(d + timedelta(days=1), m), 0]
        )
    save(
        "rodgers_collision",
        "ship_hour revised_and_ISPD_UTC image16_hPa image17_hPa following_UTC following_ISPD_count",
        doubles,
    )
    print("Paired timestamps", len(doubles))
    for key, h in [
        (("Rodgers", 16), 1),
        (("Rodgers", 17), 1),
        (("Corwin", 327), 4),
        (("Corwin", 327), 6),
    ]:
        d, m, lat, lon, p = rows[key][h]
        print(key, h, stamp(d, m), corrected(*READINGS[key][h], lat), p / 10)
        assert round(corrected(*READINGS[key][h], lat) * 10) == p


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_dir", type=Path, nargs="?", default=Path("."))
    parser.add_argument(
        "--scans",
        action="store_true",
        help="Download missing images and include their hashes",
    )
    args = parser.parse_args()
    scan_manifest(args.scans)
    check(args.input_dir)
