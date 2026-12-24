# Can the method tell when dates agree?

A comparison for the Corwin and Rodgers study. The only other deck-710 vessel in 1881 has no usable four-way pressure links. Two nearby years help explain what this test can detect.

| ICOADS ship and year | Complete ICOADS rows | Unique links | Same UTC date | ISPD one day later | Other differences |
| --- | ---: | ---: | ---: | ---: | --- |
| Jeannette 1881 | 1,268 | 0 | — | — | — |
| Jeannette 1880 | 6,415 | 0 | — | — | — |
| Unalga_II 1880, unchanged ID | 822 | 0 | — | — | — |
| Unalga_II 1880, ID changed to Yukon | 822 | 422 | 417 | 2 | 3 one day earlier |
| Bear 1884 | 8,245 | 325 | 168 | 131 | 25 two days later, one 152 days later |
| Rush 1884 | 0 | 0 | — | — | — |

The Yukon rows are two analyses of the same material. Zero links offer no evidence about agreement.

## What changes the interpretation

**Jeannette.** In 1881 all 1,268 complete ICOADS records occur in the earlier Old Weather file when the key includes the date. All 1,261 revised records occur in ISPD. Yet the two sides share no unique four-way keys when the date is removed. Omitting pressure too leaves only one candidate, with a pressure difference of 5.3 hPa. We cannot use this same-year comparison to estimate a date offset. In 1880 none of the 79 pressure-free links agrees on pressure either.

**Yukon.** The earlier [Yukon file](https://github.com/oldweather/oldWeather3/blob/9e33ec7417917cebe6d02bc2a31cb6020dbcdff4/imma/Yukon.imma) labels all 901 lines dated 1880 as Unalga_II. The [revision](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/imma/Yukon.imma) labels all 899 as Yukon. We tried that specific mapping as an exploratory check. All 395 links selected without pressure agree on date and 384 agree on pressure. In a separate test using only vessel and clock time, 258 of 264 pressures match on the same date, versus six each on adjacent days. This demonstrates that the method can recover date agreement. The file association alone cannot establish the historical identity of a particular vessel. ISPD also has 356 more Yukon rows than the revised file.

**Bear.** Each of the two later products has 8,218 complete rows but only 4,439 distinct combinations of date, time, position and pressure. If identical combinations count once, links increase from 325 to 1,634. The one-day share changes from 131/325 to 934/1,634. The primary test keeps repeated rows. Removing pressure yields just two links. No complete three-day clock comparisons survive. One unique key links ICOADS UID CZNH7T on 24 April to 23 September in the revised file and ISPD. This could be a chance collision. We keep it visible. A unique key does not prove that two measurements came from the same log entry.

**Rush.** The single deck-710 record lacks a complete key.

## Selection and checks

Start with every ICOADS deck-710 identifier other than Corwin and Rodgers in 1881. Extend to 1880 and 1884, the nearby years identified from the [revised file inventory](https://github.com/oldweather/oldWeather3/tree/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/imma) with other vessels. Keep every identifier in those annual extracts, including those with no links. We chose years and names without a threshold on shifts. Earlier pilot material existed for Bear and Jeannette. This comparison was neither blinded nor preregistered. These records share processing histories and repeated measurements. We cannot infer a fleet-wide rate or decide which dates are historically correct.

For each ship and UTC year, require a key unique in ICOADS, both Old Weather snapshots and ISPD. The key includes minute of day, position to 0.01° and sea-level pressure to 0.1 hPa. A fractional hour of .99 rounds to minute 59. We retain complete rows, wrap longitudes eastward and compare dates only after linking. Year boundaries can hide shifts. The clock test uses all complete archive rows, independent of the links. It needs one ICOADS record and one ISPD record at the same UTC clock time on each of the preceding, same and following dates. It holds out pressure and position. Weather persistence and reused observations limit interpretation.

## Reproduce

Use a fresh directory containing the scripts and sources.json. Use Python with assertions enabled, h5py and curl. Downloads total about 611 MB. Run from that directory.

    python3 -m pip install h5py
    python3 fetch.py
    for year in 1880 1881 1884; do python3 extract.py "$year"; done
    python3 controls.py

The fetcher checks the SHA-256 hashes of new or cached files under `raw/`. It requires HTTP byte ranges for ICOADS. The reader validates the twelve monthly tar headers and counts 8,784, 8,760 and 8,784 hourly HDF5 members respectively. The analysis overwrites the four tables. Save originals elsewhere to compare.

- [Inventory](control_inventory.csv) counts deck records, complete rows, distinct dated tuples and multiset intersections including dates within each archive and its corresponding snapshot.
- [Links](control_links.csv) compares exact keys, keys without pressure and exact keys after collapsing identical dated tuples. Lineage disagreements count a date mismatch between ICOADS and earlier Old Weather or between revised Old Weather and ISPD.
- [Pairs](control_pairs.csv) lists the exact candidates with dates and revised page identifiers. The signed difference is ISPD minus ICOADS.
- [Lags](control_lags.csv) gives clock-only test counts and median absolute pressure differences. Positive lag selects later ISPD dates.

Sources include [Old Weather 3](https://github.com/oldweather/oldWeather3), [ICOADS R3.0.0T](https://doi.org/10.5065/D6ZS2TR3) from NCAR, NOAA and partners and [ISPD v4.7](https://doi.org/10.5065/9EYR-TY90) from Compo and colleagues. We selected, normalized and linked observations. The two GDEX datasets are credited under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The derived links are our own.
