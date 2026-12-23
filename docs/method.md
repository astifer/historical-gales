# How we found a one-day shift

The Oscar’s log gives a position for November 5 that appears on November 6 in ICOADS. One pair tells us little. If the calendar slipped, neighboring entries should also fit better a day apart.

## What to compare

For each day in the log we take three archive entries for the same ship, one each for that day, the previous day and the following day. If any entry is missing, we skip the day entirely. Otherwise an offset might win simply because more records survived.

We can compare latitude even when the log omits longitude. We save wind for a separate check.

<details>
<summary>Reading the tables and interpreting units</summary>

1. In each source separately, we remove dates with multiple rows for a voyage. We compare the remaining dates only when all three archive entries are present.
2. We check availability separately for each measure. Latitude remains usable when longitude is missing. Within each measure, all three offsets use the same dates.
3. We convert latitude differences at 111.195 km per degree. For full positions we use great-circle distance on a sphere of radius 6,371 km. For wind we take the smaller angle between directions. These differences measure agreement between archives. The ship’s actual position could differ from both.
4. [cases.csv](../reports/cases.csv) reports medians for selected windows. `better` and `worse` compare +1 with 0. Subtract both from `n` to count ties. In [observations.csv](../reports/observations.csv), a blank measure means an incomplete triplet even if one pair is available.

</details>

## When the calendars diverged

First we fit one offset for the entire voyage. Then we try every possible split into two segments and fit an offset to each. If the scores tie, we keep the single offset.

On the Oscar, the original date worked best through October 6. The next day worked better from October 22. Too few records survived in between to pin down the day of the change.

<details>
<summary>Searching for a split and limiting the influence of typos</summary>

The search uses only latitude differences. For each offset we compute prefix sums of capped absolute differences. We try splits between consecutive usable observations with at least 30 on each side. Each split costs the sum of its two segment costs. After sorting, the search runs in linear time.

We compare six combinations of different offsets with three constant models. Ties favor a constant. In [breaks.csv](../reports/breaks.csv), `last` and `first` bracket the change. Both fields are blank for a constant model. Selecting the best model on the same data overstates its expected benefit, especially when the signal is weak. Even a tiny improvement creates a candidate, so we leave corrections to human review.

We repeat the calculation with caps of 20, 50, 100 and 200 km. All give the same interval for the Oscar. [Manuscript latitudes](field-notes.md) help verify that the entries really match on the relevant dates.

</details>

## What if we leave out November?

It’s easy to fit a familiar track. We set aside a month, searched the remaining dates for a change and checked the result on the days we’d set aside. We repeated this for every month of the voyage.

The Oscar’s mean latitude difference nearly halved. The Howard’s result hinged on November. Without that month the algorithm stopped finding a change.

<details>
<summary>Monthly calculations and limitations</summary>

We hold out each calendar month by WHOI date once. On the remaining dates we refit the best fixed offset and the model allowing one change. We skip a run if fewer than 60 training points remain. Within the possible transition interval we split at its midpoint. The field `ambiguous` counts dates in that interval.

We average over all held-out days, giving each day equal weight and capping its contribution at 100 km. In [holdout.csv](../reports/holdout.csv), fields ending in `loss` are sums. Divide by `n` for means. In [validation.csv](../reports/validation.csv), `raw` uses the original date, `constant` the best fixed offset and `fit` a model allowing one change. These scores differ from the medians for selected windows.

Of the Oscar’s 342 days, ten fall in the uncertain interval when October is held out. Dropping that test month entirely leaves 332 days and a mean error reduction from 23.67 to 13.01 km. On the Howard, excluding November leads to a constant offset. Losses rise when testing October, December and January. Only one month of the Milo qualifies, so we draw little from it.

This retrospective check tests stability. Training can include later months. Adjacent triplets can share ICOADS rows across month boundaries. We selected voyages on the full sample. Wind played no part in date selection, but weather and position within a voyage are dependent. Testing generalization requires separate voyages with independently verified dates.

</details>

## Why these voyages?

Ships in different ports could share a name. We checked how closely their tracks followed each other. That screen can miss a whole voyage if one calendar was off from the start.

<details>
<summary>Selecting ships and counting gaps</summary>

We began with 16 name pairs. For [gap analysis](../reports/gaps.csv) and monthly validation we kept series with at least 20 triplets and a median same-day latitude difference under 20 km. This can miss entirely shifted voyages. Matching names alone cannot establish identity.

We look for consecutive archive dates 5–36 calendar days apart under the same captain. We take 30 days ending on the last date before the gap and 30 starting on the first date after it. Each side needs at least six complete triplets. Eight of the ten selected series had 40 qualifying gaps in total. Windows can overlap. The `port` field records a name from the abstract. A port call still needs confirmation.

</details>

## Reconstructing the Roscoe’s calendar

Encounters at sea gave us a way to check. Two ships recorded the same visit under different dates but agreed on the weekday. We counted forward from the last Wednesday in July and checked against nearby ships’ logs.

This checks the heading. To date an individual watch we also need to know when the ship’s day began.

<details>
<summary>Checking headings and latitudes against AOWL</summary>

In the [heading table](../reports/roscoe.csv) we reconstructed the sequence from Wednesday, July 27, 1864. We checked weekdays, date discrepancies and encounters in other logs. Twenty-seven headings run a day ahead. One more also has the wrong month. The latitude comparison uses 20 legible readings offset by one day. For multiple AOWL rows on one date, we take the closest latitude. The tolerance is strictly below 0.01°. This identifies which date entered the table. It gives us no single correction for the entire voyage.

</details>
