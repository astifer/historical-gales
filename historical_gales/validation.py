"""Sensitivity checks for the fitted calendar. No month is used to predict itself."""

from collections import defaultdict
from statistics import median

from .analysis import best_break


def leave_month_out(rows, cap=100, min_points=30):
    blocks = defaultdict(list)
    for r in rows:
        if r.latitude:
            blocks[r.log.day.strftime("%Y-%m")].append(r)
    for key, held in sorted(blocks.items()):
        training = [r for month, part in blocks.items() if month != key for r in part]
        model = best_break(training, cap, min_points)
        if not model:
            continue
        # If the interval between bordering observations covers the held month,
        # use the midpoint and report the number of ambiguous predictions.
        cut = None
        if model["last"]:
            cut = model["last"] + (model["first"] - model["last"]) // 2
        estimated = []
        reference = []
        fixed = []
        uncertain = 0
        for r in held:
            d = r.log.day
            if cut and model["last"] < d < model["first"]:
                uncertain += 1
            lag = model["after"] if cut and d > cut else model["before"]
            estimated.append(r.latitude[lag + 1])
            reference.append(r.latitude[1])
            fixed.append(r.latitude[model["constant"] + 1])

        def loss(series):
            return sum(min(cap, x) for x in series)

        yield dict(
            month=key,
            n=len(held),
            ambiguous=uncertain,
            before=model["before"],
            after=model["after"],
            last=model["last"],
            first=model["first"],
            constant=model["constant"],
            raw_median=median(reference),
            fit_median=median(estimated),
            raw_loss=loss(reference),
            constant_loss=loss(fixed),
            fit_loss=loss(estimated),
        )


def summarize(folds):
    grouped = defaultdict(list)
    for f in folds:
        grouped[f["voyage"]].append(f)
    for name, parts in grouped.items():
        n = sum(f["n"] for f in parts)
        yield dict(
            voyage=name,
            months=len(parts),
            n=n,
            ambiguous=sum(f["ambiguous"] for f in parts),
            **{
                k: sum(f[k + "_loss"] for f in parts) / n
                for k in ("raw", "constant", "fit")
            },
        )
