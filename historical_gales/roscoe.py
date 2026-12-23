"""Check the weekday sequence and latitude transcription, preserving the written date."""

import csv
from collections import defaultdict
from datetime import date, timedelta


def verify_headings(folder):
    by_date = defaultdict(list)
    with (folder / "aowl_20250916.csv").open(encoding="utf-8") as f:
        for row in csv.DictReader(f):
            by_date[row["date"]].append(float(row["lat"]))
    with (folder / "chronology.csv").open(encoding="utf-8") as f:
        headings = list(csv.DictReader(f))
    result = []
    for i, r in enumerate(headings):
        day = date(1864, 7, 27) + timedelta(i)
        if "Mon Tue Wed Thu Fri Sat Sun".split()[day.weekday()] != r["hand_weekday"]:
            raise ValueError(f"weekday mismatch at {day}")
        diff = (date.fromisoformat(r["hand_date"]) - day).days
        value = r["hand_lat_ddmm"]

        def error(key):
            if not value or key not in by_date:
                return None
            lat = int(value[:2]) + int(value[2:]) / 60
            return min(abs(p - lat) for p in by_date[key])

        result.append(
            dict(
                written=r["hand_date"],
                weekday=r["hand_weekday"],
                inferred=day.isoformat(),
                delta=diff,
                ddmm=value,
                written_error=error(r["hand_date"]),
                inferred_error=error(day.isoformat()),
                note=r["match_note"],
                scan=r["scan"],
                other=r["crosscheck"],
            )
        )
    return result
