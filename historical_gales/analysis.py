"""Complete-case lag comparisons. Positive lag means a later archive date."""

import csv
import math
from collections import defaultdict
from dataclasses import dataclass
from datetime import date, timedelta
from itertools import accumulate, pairwise, product
from statistics import median

LAGS = (-1, 0, 1)


@dataclass(frozen=True)
class Observation:
    day: date
    uid: str
    lat: float | None
    lon: float | None
    wind: float | None
    captain: str = ""
    port: str = ""


def load(path):
    """Index single observations by voyage and civil label. Reject malformed fields."""
    groups = defaultdict(lambda: defaultdict(list))
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not {"voyage", "date", "id", "lat", "lon", "wind"} <= set(
            reader.fieldnames or []
        ):
            raise ValueError(f"{path}: expected voyage,date,id,lat,lon,wind")
        for row in reader:
            try:
                voyage = row["voyage"].strip()
                day = date.fromisoformat(row["date"])
                if not voyage or not row["id"].strip():
                    raise ValueError("missing voyage or id")
                values = []
                for key, low, high in (
                    ("lat", -90, 90),
                    ("lon", -180, 180),
                    ("wind", 0, 360),
                ):
                    number = float(row[key]) if row[key] else None
                    if number is not None and not low <= number <= high:
                        raise ValueError(f"invalid {key}")
                    values.append(number)
                obs = Observation(
                    day, row["id"], *values, row.get("captain", ""), row.get("port", "")
                )
                groups[voyage][day].append(obs)
            except (ValueError, AttributeError) as exc:
                raise ValueError(f"{path}:{reader.line_num}: {exc}") from exc
    return {
        name: {d: rows[0] for d, rows in sorted(days.items()) if len(rows) == 1}
        for name, days in groups.items()
    }


def distance(a, b):
    if None in (a.lat, b.lat, a.lon, b.lon):
        return None
    y, x, p, q = map(math.radians, (a.lat, a.lon, b.lat, b.lon))
    value = (
        math.sin((p - y) / 2) ** 2
        + math.cos(y) * math.cos(p) * math.sin((q - x) / 2) ** 2
    )
    return 12742 * math.asin(math.sqrt(min(1, value)))


def errors(a, b):
    lat = abs(a.lat - b.lat) * 111.195 if None not in (a.lat, b.lat) else None
    wind = (
        abs((a.wind - b.wind + 180) % 360 - 180)
        if None not in (a.wind, b.wind)
        else None
    )
    return lat, distance(a, b), wind


@dataclass(frozen=True)
class Match:
    log: Observation
    archive: tuple[Observation, ...]
    latitude: tuple[float, ...] | None
    position: tuple[float, ...] | None
    direction: tuple[float, ...] | None


def match(logs, archive):
    rows = []
    for day, a in sorted(logs.items()):
        triple = tuple(archive.get(day + timedelta(days=k)) for k in LAGS)
        if None in triple:
            continue
        metrics = zip(*(errors(a, b) for b in triple))
        rows.append(Match(a, triple, *(None if None in v else v for v in metrics)))
    return rows


def stats(rows, metric="latitude"):
    values = [getattr(r, metric) for r in rows if getattr(r, metric) is not None]
    if not values:
        return dict(n=0, minus=None, same=None, plus=None, better=0, worse=0)
    minus, same, plus = map(median, zip(*values))
    return dict(
        n=len(values),
        minus=minus,
        same=same,
        plus=plus,
        better=sum(p < s for _, s, p in values),
        worse=sum(p > s for _, s, p in values),
    )


def interval(rows, start, end):
    return [r for r in rows if start <= r.log.day <= end]


def best_break(rows, cap=100, min_points=30):
    """Fit zero or one change of lag with a capped L1 cost, O(n) for fixed lags."""
    if min_points < 1 or not math.isfinite(cap) or cap <= 0:
        raise ValueError("positive cap and min_points required")
    rows = sorted((r for r in rows if r.latitude), key=lambda r: r.log.day)
    if len(rows) < 2 * min_points:
        return None
    totals = {
        lag: list(
            accumulate((min(r.latitude[lag + 1], cap) for r in rows), initial=0.0)
        )
        for lag in LAGS
    }
    baseline = min((totals[i][-1], abs(i), i) for i in LAGS)
    # Ties favor the constant model. Report the bounding observations, never invent a day.
    cost, split, left, right = min(
        (totals[a][j] + (totals[b][-1] - totals[b][j]), j, a, b)
        for a, b in product(LAGS, repeat=2)
        if a != b
        for j in range(min_points, len(rows) - min_points + 1)
    )
    changed = cost < baseline[0] and not math.isclose(cost, baseline[0])
    return dict(
        n=len(rows),
        cap=cap,
        constant=baseline[2],
        constant_cost=baseline[0],
        cost=cost if changed else baseline[0],
        before=left if changed else baseline[2],
        after=right if changed else baseline[2],
        last=rows[split - 1].log.day if changed else None,
        first=rows[split].log.day if changed else None,
    )


def gap_windows(rows, archive):
    """A gap is not necessarily a port call. Require the same named captain."""
    for a, b in pairwise(sorted(archive.values(), key=lambda r: r.day)):
        if (
            not a.captain
            or a.captain != b.captain
            or not 5 <= (b.day - a.day).days <= 36
        ):
            continue
        pre = stats(interval(rows, a.day - timedelta(29), a.day))
        post = stats(interval(rows, b.day, b.day + timedelta(29)))
        if min(pre["n"], post["n"]) < 6:
            continue
        yield dict(
            last=a.day,
            first=b.day,
            port=b.port,
            captain=b.captain,
            **{"pre_" + k: v for k, v in pre.items()},
            **{"post_" + k: v for k, v in post.items()},
        )
