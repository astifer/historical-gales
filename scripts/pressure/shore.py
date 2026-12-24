"""Exploratory test of the two June 10 pages against a nearby station in ISPD."""

import csv
import io
import tarfile
from collections import defaultdict
from datetime import datetime, timedelta
from statistics import mean, median
from math import asin, cos, radians, sin, sqrt
import h5py

from marine_clock import imma_minute

station = "CA-042165"
pages = ["500dc366cd0db40002000f7d", "500dc366cd0db40002000f7f"]
shore = {}
flags = {}
rows = defaultdict(dict)
start = datetime(1881, 6, 10, 9)
stop = start + timedelta(days=2)
with tarfile.open("1881.tar.gz", "r|gz") as src:
    for member in src:
        if "188106" not in member.name or not member.name.endswith(".h5"):
            continue
        with h5py.File(io.BytesIO(src.extractfile(member).read()), "r") as file:
            loc = file["Data/SpatialTemporalLocation/SpatialTemporalLocation"][:]
            for i, rec in enumerate(loc):
                name = rec["Observation ID"].strip().decode()
                if name not in (station, "Rodgers"):
                    continue
                obs = file["Data/Observations/Observations"][i]
                assert tuple(rec)[:2] == tuple(obs)[:2]
                when = datetime.strptime(rec["Timestamp"].decode(), "%Y%m%d%H%M")
                feedback = file["Data/AssimilationFeedback/AssimilationFeedBack"][i]
                assert tuple(rec)[:2] == tuple(feedback)[:2]
                skip_qc = int(feedback[9]), int(feedback[12])
                if name == "Rodgers":
                    if start <= when < stop:
                        pressure = round(float(obs[2]), 1)
                        assert pressure not in rows[when]
                        rows[when][pressure] = skip_qc
                    continue
                flags[when] = skip_qc
                # SLP is missing here. Use surface pressure only and estimate the offset.
                assert obs["Observed Sea Level Pressure"] > 9000
                assert when not in shore
                shore[when] = round(float(obs["Observed Surface Pressure"]), 2)
assert len(shore) == 90

ship = defaultdict(list)
with open("Rodgers.new") as source:
    for line in source:
        if line[12:23] != " 3771-12228" or not line[59:64].strip():
            continue
        day = datetime(int(line[:4]), int(line[4:6]), int(line[6:8]))
        when = day + timedelta(minutes=imma_minute(line[8:12]))
        ship[when].append((line.split()[-1], int(line[59:64]) / 10))

# Exclude duplicated ship times and both sides of the proposed date change from calibration.
control = [
    (t, rs[0][1], shore[t])
    for t, rs in sorted(ship.items())
    if t in shore
    and len(rs) == 1
    and rs[0][0] not in pages
    and not datetime(1881, 6, 10, 9) <= t < datetime(1881, 6, 12, 9)
]
bias = round(median(s - p for _, s, p in control), 2)
print("Calibration n, median ship minus station (hPa)", len(control), bias)
print(
    "Calibration median abs. residual", median(abs(s - p - bias) for _, s, p in control)
)
with open("shore_calibration.csv", "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["UTC", "ship_hPa", "surface_hPa"])
    out.writerows(control)

tests = []
for t, rs in sorted(ship.items()):
    if t not in shore:
        continue
    for page, s in rs:
        if page not in pages:
            continue
        p, q = shore[t], shore[t + timedelta(days=1)]
        tests.append(
            [page, t, s, p, q, round(abs(s - p - bias), 2), round(abs(s - q - bias), 2)]
        )
assert len(tests) == 6
with open("shore.csv", "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(
        "OW_page revised_UTC ship_hPa surface_same surface_next abs_same abs_next".split()
    )
    out.writerows(tests)
for page in pages:
    rs = [r for r in tests if r[0] == page]
    print(
        page,
        "median abs. residual at days 0, +1",
        *[median(r[i] for r in rs) for i in (5, 6)],
    )
    # Adjacent pressure differences eliminate any constant vertical/instrument offset.
    for i in (3, 4):
        print(
            "step residuals",
            *[round((b[2] - a[2]) - (b[i] - a[i]), 2) for a, b in zip(rs, rs[1:])],
        )


# Differencing the two pages cancels any constant ship/station pressure offset.
with open("rodgers.csv", "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(
        "UTC friday saturday friday_skip friday_qc saturday_skip saturday_qc station station_next ship_change station_change error_same error_next".split()
    )
    changes = []
    signature = []
    assert len(rows) == 24 and max(rows) < start + timedelta(days=1)
    for t, values in sorted(rows.items()):
        p, q = [dict(ship[t])[k] for k in pages]
        assert set(values) == {p, q} and p != q
        record = [t, p, q, *values[p], *values[q]]
        tomorrow = t + timedelta(days=1)
        if t in shore:
            change = round(q - p, 2)
            expected = round(shore[tomorrow] - shore[t], 2)
            errors = abs(change), round(abs(change - expected), 2)
            changes.append(errors)
            signature.append(change)
            print(t, change, expected, flags[t], flags[tomorrow])
            record += [shore[t], shore[tomorrow], change, expected, *errors]
        else:
            record += [""] * 6
        out.writerow(record)
print(
    "Ship flags",
    [(k, sum(x[k] for v in rows.values() for x in v.values())) for k in (0, 1)],
)
print("Median change errors", *[median(col) for col in zip(*changes)])
assert len(changes) == 3

# Descriptive timing control. A 15:00 start needs station readings two dates later
# at 05:00 for the last comparison. Limit every window to June.
windows = []
for day in range(1, 29):
    first = datetime(1881, 6, day, 15)
    ts = [first + timedelta(hours=h) for h in (0, 7, 14)]
    deltas = [round(shore[t + timedelta(days=1)] - shore[t], 2) for t in ts]
    errors = [round(abs(x - y), 2) for x, y in zip(deltas, signature)]
    windows.append([first.date(), *deltas, median(errors), round(mean(errors), 3)])
with open("shore_windows.csv", "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(
        "start_date change_15 change_22 change_05 median_abs_error mean_abs_error".split()
    )
    out.writerows(windows)
for i in (4, 5):
    by_error = sorted(windows, key=lambda r: r[i])
    print("Two closest windows", by_error[:2])
    assert by_error[0][0].day == 10 and by_error[0][i] < by_error[1][i]

# Transfer check on dates outside the case study. Freeze the station, hours, score and all
# 28 candidate starts. Hold out the June 10/11 incident. Require one unambiguous
# Rodgers reading at each of the six times within 50 km of the same station.
# This is a retrospective diagnostic on neighboring pages, not a blind trial.


def distance(lat, lon):
    a, b = radians(lat), radians(37.80)
    d = radians(lon - (-122.46))
    return 12742 * asin(sqrt(sin((a - b) / 2) ** 2 + cos(a) * cos(b) * sin(d / 2) ** 2))


nearby = defaultdict(list)
with open("Rodgers.new") as source:
    for line in source:
        if not all(
            line[i:j].strip() for i, j in [(8, 12), (12, 17), (17, 23), (59, 64)]
        ):
            continue
        t = datetime(int(line[:4]), int(line[4:6]), int(line[6:8])) + timedelta(
            minutes=imma_minute(line[8:12])
        )
        nearby[t].append(
            (
                distance(int(line[12:17]) / 100, int(line[17:23]) / 100),
                int(line[59:64]) / 10,
            )
        )

with open("shore_controls.csv", "w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(
        "archive_start ship_change_15 ship_change_22 ship_change_05 best_start median_rank mean_rank actual_median best_median".split()
    )
    for day in range(1, 29):
        if day in (9, 10, 11):
            continue
        first = datetime(1881, 6, day, 15)
        times = [first + timedelta(hours=h) for h in (0, 7, 14, 24, 31, 38)]
        if any(len(nearby[t]) != 1 or nearby[t][0][0] > 50 for t in times):
            continue
        p = [nearby[t][0][1] for t in times]
        observed = [round(p[i + 3] - p[i], 2) for i in range(3)]

        def scores(candidate):
            gaps = [round(abs(x - y), 2) for x, y in zip(observed, candidate[1:4])]
            return median(gaps), round(mean(gaps), 3)

        actual = scores(windows[day - 1])
        ranks = [1 + sum(scores(r)[i] < actual[i] for r in windows) for i in (0, 1)]
        best = min(windows, key=lambda r: scores(r)[0])
        out.writerow(
            [first.date(), *observed, best[0], *ranks, actual[0], scores(best)[0]]
        )
