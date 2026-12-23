import base64
import csv
import re
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

from historical_gales.analysis import (
    Observation,
    Match,
    load,
    match,
    errors,
    stats,
    best_break,
)
from historical_gales.validation import leave_month_out
from historical_gales.report import build, check_inputs, OSCAR
from historical_gales.roscoe import verify_headings

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
START = date(1837, 1, 1)


def sample(i, lat=1, lon=1, wind=1):
    return Observation(START + timedelta(i), str(i), lat, lon, wind)


def synthetic(i, lag):
    return Match(
        sample(i), (), tuple(abs(k - lag) * 10 for k in [-1, 0, 1]), None, None
    )


class Tests(unittest.TestCase):
    def test_dateline_and_north(self):
        lat, km, wind = errors(sample(0, 0, 179.9, 359), sample(0, 0, -179.9, 1))
        self.assertEqual(lat, 0)
        self.assertAlmostEqual(km, 22.239, places=3)
        self.assertEqual(wind, 2)
        self.assertEqual(errors(sample(0, wind=0), sample(0, wind=360))[2], 0)

    def test_missing_neighbors_and_missing_fields(self):
        logs = {START: sample(0)}
        arch = {sample(i).day: sample(i) for i in [-1, 0]}
        self.assertFalse(match(logs, arch))
        arch[sample(1).day] = sample(1, lon=None, wind=None)
        rows = match(logs, arch)
        self.assertEqual(stats(rows)["n"], 1)
        for key in ["direction", "position"]:
            self.assertEqual(stats(rows, key)["n"], 0)

    def test_duplicates_removed_and_bad_lat_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "rows.csv"
            header = "voyage,date,id,lat,lon,wind\n"
            path.write_text(header + "v,1800-02-01,1,0,0,0\nv,1800-02-01,2,0,0,0\n")
            self.assertEqual(load(path)["v"], {})
            for v in ["nan", "inf", "91"]:
                path.write_text(header + f"v,1800-02-01,1,{v},0,0\n")
                with self.assertRaisesRegex(ValueError, "lat"):
                    load(path)

    def test_fit_both_signs_ignores_order(self):
        for lag in [1, -1]:
            rows = [synthetic(i, 0 if i < 35 else lag) for i in range(80)]
            result = best_break(reversed(rows))
            self.assertEqual((result["before"], result["after"]), (0, lag))
            self.assertEqual(result["first"], sample(35).day)
            self.assertEqual(result["cost"], 0)

    def test_no_change_and_short_input(self):
        self.assertIsNone(best_break([synthetic(i, 0) for i in range(59)]))
        fit = best_break([synthetic(i, 1) for i in range(60)])
        self.assertEqual(fit["before"], fit["after"])
        self.assertIsNone(fit["last"])
        with self.assertRaises(ValueError):
            best_break([], cap=0)

    def test_holdout_does_not_read_hidden_month(self):
        def february(offset):
            rows = [
                synthetic(i, offset if sample(i).day.month == 2 else int(i > 60))
                for i in range(125)
            ]
            return list(leave_month_out(rows))[1]

        a, b = february(0), february(1)
        self.assertEqual(a["month"], "1837-02")
        for key in ("before", "after", "first", "last", "constant"):
            self.assertEqual(a[key], b[key])
        self.assertNotEqual(a["fit_loss"], b["fit_loss"])

    def test_roscoe(self):
        rows = verify_headings(DATA)
        self.assertEqual(sum(x["delta"] != 0 for x in rows), 28)
        shifted = [r for r in rows if r["delta"] == 1 and r["ddmm"]]
        self.assertEqual(len(shifted), 20)
        self.assertTrue(
            all(
                r["written_error"] < 0.01 and r["inferred_error"] >= 0.01
                for r in shifted
            )
        )
        self.assertEqual(rows[4]["inferred"], "1864-07-31")

    def test_snapshot(self):
        check_inputs(DATA)
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp)
            summary = build(DATA, out)

            def read(name):
                with (out / name).open() as file:
                    return list(csv.DictReader(file))

            self.assertEqual(len(read("gaps.csv")), 40)
            for record, n, same, plus in [
                (summary[0], 85, 46.33, 0.37),
                (summary[2], 36, 23, 0.5),
                (summary[6], 22, 57.27, 0.37),
                (summary[9], 23, 0.37, 18.90),
            ]:
                self.assertEqual(record["n"], n)
                self.assertAlmostEqual(record["same"], same, places=2)
                self.assertAlmostEqual(record["plus"], plus, places=2)
            fits = [r for r in read("breaks.csv") if r["voyage"] == OSCAR]
            self.assertEqual(len(fits), 4)
            for fit in fits:
                self.assertEqual(
                    (fit["last"], fit["first"], fit["before"], fit["after"]),
                    ("1837-10-06", "1837-10-22", "0", "1"),
                )
            folds = [r for r in read("holdout.csv") if r["voyage"] == OSCAR]
            self.assertEqual(len(folds), 18)
            self.assertEqual(sum(int(r["n"]) for r in folds), 342)
            self.assertAlmostEqual(
                sum(float(r["fit_loss"]) for r in folds) / 342, 13.17, places=2
            )
            howard = next(
                r for r in read("validation.csv") if r["voyage"].startswith("Howard")
            )
            self.assertAlmostEqual(float(howard["fit"]), 26.44, places=2)
            self.assertGreater(float(howard["fit"]), float(howard["constant"]))
            html = (out / "index.html").read_text()
            self.assertIn("00943V", html)
            self.assertIn('<html lang="en">', html)
            self.assertIn("Same day", html)
            self.assertIn("77 of 85", html)
            self.assertIn("227 of 257", html)
            self.assertIn("20 out of 20", html)
            self.assertIn("008XLS", html)
            self.assertNotIn("<select", html)
            self.assertNotIn("<script", html)
            self.assertNotRegex(html, r"{{\w+}}")
            downloads = re.findall(
                r'download="(\w+\.csv)" href="data:text/csv;base64,([^"]+)"', html
            )
            self.assertEqual(
                {name for name, _ in downloads}, {f.name for f in out.glob("*.csv")}
            )
            for name, encoded in downloads:
                self.assertEqual(base64.b64decode(encoded), (out / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
