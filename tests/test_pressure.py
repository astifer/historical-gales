"""Offline regressions for the two clocks, month boundaries and manuscript checks."""

import csv
import hashlib
import subprocess
import sys
import tempfile
import unittest
from collections import Counter
from datetime import date
from pathlib import Path
from statistics import median
from zipfile import ZipFile

from scripts.pressure.marine_clock import hhmm_minute, imma_minute

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CODE = ROOT / "scripts" / "pressure"


def read(path):
    with path.open(encoding="utf-8", newline="") as src:
        return list(csv.DictReader(src))


class PressureTests(unittest.TestCase):
    def test_clock_units(self):
        for hr, hhmm, minute in [
            ("   0", "0000", 0),
            (" 150", "0130", 90),
            ("1299", "1259", 779),
            ("2399", "2359", 1439),
        ]:
            self.assertEqual(imma_minute(hr), minute)
            self.assertEqual(hhmm_minute(hhmm), minute)
        for code in ["1260", "1299", "2400", "-1", ""]:
            with self.assertRaises(ValueError):
                hhmm_minute(code)
        for code in ["2400", "-1", ""]:
            with self.assertRaises(ValueError):
                imma_minute(code)

    def test_july_download(self):
        with tempfile.TemporaryDirectory() as tmp:
            with ZipFile(ROOT / "docs/logbook-dates.zip") as archive:
                base = "gale2eye-dates/"
                for line in archive.read(base + "SHA256SUMS").decode().splitlines():
                    digest, path = line.split("  ", 1)
                    self.assertEqual(
                        hashlib.sha256(archive.read(base + path)).hexdigest(),
                        digest,
                        path,
                    )
                    if path.startswith("weather/"):
                        archive.extract(base + path, tmp)
            folder = Path(tmp) / base / "weather"
            self.assertEqual(
                (folder / "audit.py").read_bytes(), (CODE / "july.py").read_bytes()
            )
            self.assertEqual(
                (folder / "marine_clock.py").read_bytes(),
                (CODE / "marine_clock.py").read_bytes(),
            )
            expected = read(folder / "linked.csv")
            subprocess.run(
                [sys.executable, "-B", "audit.py"],
                cwd=folder,
                stdout=subprocess.PIPE,
                check=True,
            )
            july = read(folder / "linked.csv")
            self.assertEqual(expected, july)
            self.assertEqual(
                Counter((r["ship"], r["shift_days"]) for r in july),
                {
                    ("Corwin", "0"): 424,
                    ("Corwin", "1"): 287,
                    ("Rodgers", "0"): 380,
                    ("Rodgers", "1"): 235,
                },
            )
            annual = read(DATA / "pressure_links.csv")
            subset = {
                r["ICOADS_UID"]: (r["utc_minute"], r["ISPD"])
                for r in annual
                if r["ICOADS"][5:7] == r["ISPD"][5:7] == "07"
            }
            self.assertEqual(
                {r["uid"]: (r["utc_minute"], r["date_ISPD"]) for r in july}, subset
            )
            extra = [
                r
                for r in annual
                if r["ICOADS"][5:7] == "07" and r["ICOADS_UID"] not in subset
            ]
            self.assertEqual(
                Counter((r["ICOADS"], r["ISPD"]) for r in extra),
                {("1881-07-31", "1881-08-01"): 40},
            )

    def test_annual_links(self):
        rows = read(DATA / "pressure_links.csv")
        self.assertEqual(len({r["ICOADS_UID"] for r in rows}), 6499)
        self.assertEqual(
            Counter(r["delta_days"] for r in rows), {"0": 903, "1": 5575, "2": 21}
        )
        for r in rows:
            self.assertEqual((r["before"], r["after"]), (r["ICOADS"], r["ISPD"]))
            self.assertEqual(
                (date.fromisoformat(r["ISPD"]) - date.fromisoformat(r["ICOADS"])).days,
                int(r["delta_days"]),
            )
        scanned = read(CODE / "manuscripts/manuscript_links.csv")
        self.assertEqual(
            {r["ICOADS_UID"] for r in scanned if r["agrees_to_tenth"] == "True"},
            {r["ICOADS_UID"] for r in rows if r["delta_days"] == "2"}
            | {"CZN8MI", "CZN91G"},
        )
        releases = read(CODE / "releases/release_rematch.csv")
        for version, n in [("3.0.0T", 6499), ("3.0.0", 6409), ("3.1.0", 6409)]:
            sample = [r for r in releases if r["release"] == version]
            self.assertEqual(sum(int(r["links"]) for r in sample), n)
            self.assertEqual(sum(int(r["plus1_exact"]) for r in sample), 1381)
        tests = read(DATA / "pressure_check.csv")
        for month, n, now, later in [(7, 1194, 707, 473), (8, 1387, 7, 1381)]:
            for lag, total in [(0, now), (1, later)]:
                part = [
                    r
                    for r in tests
                    if int(r["ICOADS_month"]) == month and int(r["lag_days"]) == lag
                ]
                self.assertEqual(sum(int(r["n"]) for r in part), n)
                self.assertEqual(sum(int(r["exact"]) for r in part), total)

    def test_two_june_days(self):
        repeated = read(CODE / "manuscripts/collision_audit.csv")
        self.assertEqual(len(repeated), 145)
        for scans, identical in [("14/15", True), ("16/17", False)]:
            group = [r for r in repeated if r["images"] == "Rodgers " + scans]
            self.assertEqual(len(group), 24)
            self.assertTrue(all((r["hPa_1"] == r["hPa_2"]) == identical for r in group))
        ship = read(DATA / "rodgers.csv")
        self.assertEqual(len(ship), 24)
        self.assertTrue(all(r["friday"] != r["saturday"] for r in ship))
        comparison = [r for r in ship if r["station"]]
        self.assertEqual(len(comparison), 3)
        changes = [
            round(float(r["saturday"]) - float(r["friday"]), 2) for r in comparison
        ]
        self.assertEqual(median(map(abs, changes)), 2.8)
        windows = read(DATA / "shore_windows.csv")
        self.assertEqual(len(windows), 28)
        for window in windows:
            errors = [
                abs(x - float(window[key]))
                for x, key in zip(changes, ("change_15", "change_22", "change_05"))
            ]
            self.assertAlmostEqual(median(errors), float(window["median_abs_error"]))
            self.assertAlmostEqual(
                sum(errors) / 3, float(window["mean_abs_error"]), places=3
            )
        for metric in ("median_abs_error", "mean_abs_error"):
            best = min(windows, key=lambda r: float(r[metric]))
            self.assertEqual(best["start_date"], "1881-06-10")
            self.assertEqual(float(best["median_abs_error"]), 0.32)

    def test_transfer(self):
        rows = read(DATA / "shore_controls.csv")
        self.assertEqual(len(rows), 7)
        self.assertEqual(
            [r["archive_start"] for r in rows if r["median_rank"] == "1"],
            ["1881-06-06", "1881-06-13"],
        )
        self.assertFalse(any(r["mean_rank"] == "1" for r in rows))
