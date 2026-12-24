# Two days, one timestamp

[Explore the barometer](pressure.html) · [Scans and readings](../scripts/pressure/manuscripts/) · [Reproduce the study](../scripts/pressure/)

The USS Rodgers was in San Francisco Bay in June 1881. Four consecutive spreads in the digital archive give us two nearly identical problems. In both cases the ship has two pressure readings at each of 24 UTC times.

| Images | What we saw | What survived in ISPD v4.7 |
|---|---|---|
| [14](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0014_0.jpg) and [15](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0015_0.jpg) | The camera captured the same June 9 spread twice, one second apart | All 24 pairs agree on position and pressure |
| [16](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0016_1.jpg) and [17](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0017_1.jpg) | Friday and Saturday both say June 10. [Sunday](https://oldweather.s3.amazonaws.com/ow3/USS%20Rodgers/Rodgers_1881/b001of010_0018_1.jpg) says June 12 | All 24 pairs disagree on pressure. No readings for the ship at those times the next day |

**A rule that keeps just one reading per ship and time would lose a day of observations.** Both repetitions appear in the [Old Weather notes](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/scripts/dump_events/Rodgers.out#L155-L211). The Saturday entry even has a note identifying June 11. We traced what happened to the two sets of measurements.

The [revised weather dates](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Rodgers/dates.qc#L27-L36) put both sheets on June 10. From June 10 at 09:00 through June 11 at 07:59 UTC, ISPD carries both. All 48 records have zero in the skip and failure fields of the assimilation feedback. Those flags alone cannot tell us how the weather reconstruction would change if Saturday moved forward a day.

## A check from shore

At the ship’s reported position (37.71° N, 122.28° W), station CA-042165 (37.80° N, 122.46° W) was about 19 km away. The ship reports sea-level pressure. The station at 15 m reports surface pressure. We compared changes to cancel any constant offset. For each time, subtract the Friday reading from Saturday’s. Compare that difference with zero if the timestamps stand, and with the 24-hour change on shore if the second belongs a day later.

| First UTC | Ship change | Station change | Absolute gap if simultaneous | Gap if 24 h apart |
|---|---:|---:|---:|---:|
| Jun 10, 15:00 | −0.60 | −0.28 | 0.60 | 0.32 |
| Jun 10, 22:00 | −2.80 | −2.89 | 2.80 | 0.09 |
| Jun 11, 05:00 | −4.20 | −3.28 | 4.20 | 0.92 |

All values are in hPa. The median gap falls from **2.80 to 0.32 hPa**. June 10 also gives the smallest median and mean gaps among [all 28 starts](../data/shore_windows.csv) that fit within June. Each comparison needs readings through 05:00 UTC two dates after the start. The next closest start by median was June 8 at 0.76 hPa.

As a separate check, we estimated a 2.74 hPa median ship-minus-station offset from 18 unambiguous observations at this ship position outside the test interval. With that offset removed, Friday’s median absolute gap is smaller on its recorded day (0.23 vs 2.66 hPa). Saturday’s is smaller on the following day (0.87 vs 3.03 hPa). The first of Saturday’s three comparisons alone favors the recorded day. The calibration includes an unusual 993.58 hPa surface value on June 14. The primary change comparison uses no calibration.

We chose this test after reading the manuscript. Three observations share one weather episode, the windows overlap and the two instruments share an archive. The result supports the calendar evidence. It cannot establish a general error rate or an exact historical time. [Inspect all 24 pairs](../data/rodgers.csv).

### Would the pressure test recover a date on its own?

For a [retrospective transfer check](../data/shore_controls.csv), we kept the station, three UTC times and 28 candidate dates fixed. We took every other pair of days with one complete ship observation within 50 km at each of the six times, excluding June 9–11 starts to avoid the target days. The test searches the 28 shore windows using the three ship changes. We checked the winning date against the revised archive date.

With median absolute error, the archive start ranked first for June 6 and 13, **two of seven** comparisons. With mean absolute error it never ranked first. The windows overlap, the samples are small and those other archive dates are not independent ground truth. The June 10 result supports a reading of the manuscript. The test is too weak to redate a voyage by itself.

## A correction across archives

[Old Weather documented a page-dating problem in 2017](https://github.com/oldweather/oldWeather3/commit/98805eeea570583a0171ca695ca12742f50d72eb). [Slivinski et al.](https://doi.org/10.1002/qj.3598) described the revised marine inputs to 20CRv3. We selected the Corwin and Rodgers because the project named them in the correction.

We searched all 12 months of 1881 in ICOADS R3.0.0T, deck 710, and 8,760 hourly ISPD v4.7 files. We required a unique combination of ship, UTC minute of day, latitude and longitude to 0.01° and pressure to 0.1 hPa in both archives and in each of two Old Weather snapshots. No date entered the key. The [6,499 links](../data/pressure_links.csv) are proposed matches. ICOADS agreed with the earlier date and ISPD with the revision on every link.

| UTC date in ISPD relative to ICOADS | Corwin | Rodgers | Both |
|---|---:|---:|---:|
| Same | 504 | 399 | 903 |
| One day later | 2,166 | 3,409 | 5,575 |
| Two days later | 1 | 20 | 21 |

Pressure is part of that matching rule. To test it separately we selected complete archive records using ship and clock alone, requiring a unique ISPD observation at the same time on the preceding, same and following days. In August, the [pressure comparison](../data/pressure_check.csv) gave 7 exact matches out of 1,387 on the same date and 1,381 the following day. In July the same day won, 707 to 473 out of 1,194. Both products draw on the same observations.

### Three checks before release

- **[Original pages](../scripts/pressure/manuscripts/README.md).** The 21 two-day differences come from two spreads. The headings support June 12 for the Rodgers and September 5 for the Corwin, both in ship time. We reconstructed 23 readings including two August minima to 0.1 hPa with the archive values in view. The Corwin’s apparent 981.2 hPa minimum is faint and flanked by 998.1 and 998.3. We would not infer a storm from it. All [145 repeated UTC times](../scripts/pressure/manuscripts/collision_audit.csv) in the complete revised rows recur in ISPD. Some coincide with time-zone changes or a crossing of 180°.
- **[Other releases](../scripts/pressure/releases/README.md).** All 7,185 retained ICOADS observation cores agree byte for byte in R3.0.0T, R3.0.0 and R3.1.0. Final releases exclude 182 flagged observations, including 90 study links. Both yield 6,409 links with the earlier dates. The August pressure test is unchanged.
- **[Other ships](../scripts/pressure/controls/README.md).** No unique four-way matches survived for Jeannette in 1881. Allowing a specific identifier change for Yukon in 1880 yielded 417 same-day links out of 422. On Bear in 1884, counting identical dated keys once raised the link count from 325 to 1,634. One apparent match spans 152 days and may be spurious. On the primary ships this sensitivity check changed 6,499 to 6,504. The samples cannot represent the fleet.

### Correction to the earlier July analysis

We compared raw clock codes in the [original script](https://github.com/astifer/historical-gales/blob/9fb7c6e431414c3e8960ca1ddfb5d2c3ad5f1c8c/docs/logbook-dates.zip). A time of 12.99 hours in IMMA rounds to 12:59 in ISPD. After conversion to minutes the count went from 500 of 1,270 to **522 of 1,326** with both dates in July. The annual search adds 40 observations from July 31 that appeared on August 1 in ISPD. Grouping by ICOADS month therefore gives **562 of 1,366**. [Corrected offline audit](logbook-dates.zip) · [July methods](logbook-dates.md).

[ICOADS Release 3](https://doi.org/10.5065/D6ZS2TR3) comes from NCAR, NOAA and partners, [ISPD](https://doi.org/10.5065/9EYR-TY90) from Compo and collaborators. Both are credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We selected, converted, linked and summarized records. The [Old Weather project](https://github.com/oldweather/oldWeather3) supplies the historical snapshots and links to the manuscript images. We have left archive dates intact.
