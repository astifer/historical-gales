"""Run the research pipeline and render a self-contained research article."""

import csv
import hashlib
from datetime import date
from pathlib import Path

from .analysis import load, match, stats, interval, gap_windows, best_break
from .article import render
from .roscoe import verify_headings
from .validation import leave_month_out, summarize

OSCAR = "Oscar (Bark) 1836-1838"
HOWARD = "Howard (Ship) 1838-1841"
CASES = [
    (OSCAR, "After the stop", "1837-10-20", "1838-03-30"),
    (OSCAR, "Before the stop", "1836-10-01", "1837-10-08"),
    (HOWARD, "Fall departure", "1839-10-29", "1839-11-27"),
    (HOWARD, "Spring departure", "1839-04-22", "1839-05-21"),
]
METRICS = ("latitude", "position", "direction")


def check_inputs(folder):
    for line in (folder / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"checksum mismatch: {name}")


def write_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        if not rows:
            return
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow(
                {k: round(v, 6) if isinstance(v, float) else v for k, v in row.items()}
            )


def audit(logfile, archivefile, out):
    logs, archive = load(logfile), load(archivefile)
    names = sorted(logs.keys() & archive.keys())
    if not names:
        raise ValueError("no common voyage labels")
    out.mkdir(exist_ok=True, parents=True)
    screening, breaks, windows, validation = [], [], [], []
    matched = {}
    for name in names:
        rows = match(logs[name], archive[name])
        matched[name] = rows
        s = stats(rows)
        include = s["n"] >= 20 and s["same"] < 20
        screening.append(dict(voyage=name, selected=include, **s))
        # Also report fits for poorly matched names. Their identity is not established.
        for cap in (20, 50, 100, 200):
            fit = best_break(rows, cap)
            if fit:
                breaks.append(dict(voyage=name, **fit))
        if include:
            windows.extend(
                dict(voyage=name, **window)
                for window in gap_windows(rows, archive[name])
            )
            validation.extend(
                dict(voyage=name, **fold) for fold in leave_month_out(rows)
            )
    for stem, items in [
        ("screen", screening),
        ("breaks", breaks),
        ("gaps", windows),
        ("holdout", validation),
        ("validation", list(summarize(validation))),
    ]:
        write_csv(out / (stem + ".csv"), items)
    return matched, windows, validation


def build(folder, out):
    check_inputs(folder)
    matched, windows, validation = audit(
        folder / "whoi.csv", folder / "icoads.csv", out
    )
    summary = []
    samples = []
    for name, title, start, end in CASES:
        rows = interval(
            matched[name], date.fromisoformat(start), date.fromisoformat(end)
        )
        for metric in METRICS:
            summary.append(
                dict(
                    voyage=name,
                    start=start,
                    end=end,
                    metric=metric,
                    **stats(rows, metric),
                )
            )
        for row in rows:
            for i, other in enumerate(row.archive):
                samples.append(
                    dict(
                        voyage=name,
                        day=row.log.day,
                        whoi=row.log.uid,
                        lag=i - 1,
                        archive_day=other.day,
                        uid=other.uid,
                        **{
                            key: getattr(row, key)[i] if getattr(row, key) else None
                            for key in METRICS
                        },
                    )
                )
    heads = verify_headings(folder)
    write_csv(out / "roscoe.csv", heads)
    write_csv(out / "cases.csv", summary)
    write_csv(out / "observations.csv", samples)
    render(out, summary, matched[OSCAR], validation, windows, heads, CASES)
    return summary
