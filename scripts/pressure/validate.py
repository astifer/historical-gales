"""Check headline figures from the derived tables using the standard library."""

import csv
from collections import Counter
from datetime import date


def read(name):
    with open(name + ".csv") as f:
        return list(csv.DictReader(f))


pairs = read("pairs")
assert len(pairs) == len({r["ICOADS_UID"] for r in pairs}) == 6499
assert len(set(r["OW_page"] for r in pairs)) == 299
for r in pairs:
    assert r["ICOADS"] == r["before"] and r["ISPD"] == r["after"]
    assert (
        date.fromisoformat(r["ISPD"]) - date.fromisoformat(r["ICOADS"])
    ).days == int(r["delta_days"])


def offsets(rs):
    return Counter(int(r["delta_days"]) for r in rs)


assert offsets(pairs) == {0: 903, 1: 5575, 2: 21}
assert len(set(r["OW_page"] for r in pairs if r["delta_days"] == "2")) == 2
assert offsets(r for r in pairs if r["minute_of_hour"] == "0") == {
    0: 863,
    1: 5344,
    2: 21,
}
assert offsets(r for r in pairs if r["ICOADS"][5:7] == "07") == {0: 804, 1: 562}
assert offsets(r for r in pairs if r["ICOADS"][5:7] == r["ISPD"][5:7] == "07") == {
    0: 804,
    1: 522,
}
assert offsets(r for r in pairs if r["ICOADS"][5:7] == "08") == {1: 1444}
for uid, day in [("CZN8MI", 3), ("CZN91G", 14)]:
    r = next(r for r in pairs if r["ICOADS_UID"] == uid)
    assert r["ICOADS"] == f"1881-08-{day:02d}" and r["delta_days"] == "1"
pc = read("pressure_check")
for m, n, e in [(7, 1194, [707, 473]), (8, 1387, [7, 1381])]:
    for i in (0, 1):
        x = [r for r in pc if int(r["ICOADS_month"]) == m and int(r["lag_days"]) == i]
        assert (
            sum(int(r["n"]) for r in x) == n and sum(int(r["exact"]) for r in x) == e[i]
        )
from statistics import median

ship = read("rodgers")
assert len(ship) == 24 and all(r["friday"] != r["saturday"] for r in ship)
land = [r for r in ship if r["station"]]
assert len(land) == 3
assert median(float(r["error_same"]) for r in land) == 2.80
assert median(float(r["error_next"]) for r in land) == 0.32
windows = read("shore_windows")
assert len(windows) == 28
for field in ("mean_abs_error", "median_abs_error"):
    assert min(windows, key=lambda w: float(w[field]))["start_date"] == "1881-06-10"
controls = read("shore_controls")
assert len(controls) == 7
assert sum(r["median_rank"] == "1" for r in controls) == 2
assert sum(r["mean_rank"] == "1" for r in controls) == 0
print("All headline checks passed.")
