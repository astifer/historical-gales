# Did the 1881 dates change in ICOADS 3.1?

**The dates stayed the same for every report we could follow into ICOADS 3.1.** For *Corwin* and *Rodgers*, 7,185 reports in deck 710 have the same ICOADS identifier in both Final releases and in R3.0.0T (Total). All 108 characters in the main observation core agree, including the UTC date, time, position and pressure. We read every monthly file for 1881. We excluded supplementary lines that repeat the main record’s identifier.

The two Final releases contain exactly the same reports for these ships. The [IMMA1 specification](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf) explains the difference from Total under C1 DUPS and C98 IRF. All 182 missing identifiers carry IRF = 0 in Total. Of these, 170 carry duplicate status DUPS > 2 and 12 carry the landlocked grid flag LZ = 1. Every report marked for retention (IRF = 1) appears in both Final files.

## Does the one-day difference persist?

We rebuilt the links with the earlier and revised [Old Weather](https://github.com/oldweather/oldWeather3) files and [ISPD v4.7](https://doi.org/10.5065/9EYR-TY90) for each release. We required a unique match in all four products on ship, UTC minute of day, coordinates and pressure. We held the date out. The table counts calendar days from the ICOADS date to the ISPD date.

| ICOADS input | Reports | Unique links | Same day | One day later | Two days later |
| --- | ---: | ---: | ---: | ---: | ---: |
| R3.0.0T Total | 7,367 | 6,499 | 903 | 5,575 | 21 |
| R3.0.0 Final | 7,185 | 6,409 | 863 | 5,532 | 14 |
| R3.1.0 Final | 7,185 | 6,409 | 863 | 5,532 | 14 |

Of the original links, 90 drop out and no new links appear. The date in ICOADS always matches the earlier snapshot in these links. The date in ISPD always matches the revision. In August, all 1,443 Final links place ISPD one day later. The only August link lost in Final is *Rodgers* CZN96J, flagged DUPS = 8.

As a separate check we selected unique reports by ship and UTC time, holding out both position and pressure. We required an ISPD report at that time on each of three days around the ICOADS date. In August, pressure matched exactly at 0.1 hPa precision the following day in 1,381 of 1,387 comparisons, with the same counts in all three releases. Moving from the same day to the next reduced the median absolute difference from 4.7 to 0.0 hPa for *Corwin* and from 3.4 to 0.0 hPa for *Rodgers*.

This tests whether the discrepancy survives release changes. Shared upstream reports limit the independence of these records. The comparison alone cannot determine which UTC date is historically correct or how much the difference matters for a weather reconstruction. [NOAA’s release history](https://www.ncei.noaa.gov/products/international-comprehensive-ocean-atmosphere-data-set) places 1881 within R3.1.0. The near-real-time releases R3.0.2 and R3.0.3 cover years from 2015 onward.

## Reproduce

Use Python 3.10 or later and curl. Set `--inputs` to the study directory containing `pairs.csv`, the four Old Weather files (`Corwin.prev`, `Corwin.new`, `Rodgers.prev`, `Rodgers.new`) and `pressure.csv` extracted from the annual ISPD archive. With only `pairs.csv`, the script runs the identifier audit alone.

    python3 verify_releases.py --inputs ../ --cache .cache --out .

The script retrieves byte ranges of three [NCAR ICOADS archives](https://gdex.ucar.edu/datasets/d548000/dataaccess/) and checks their SHA-256 digests. It also accepts verified cached copies in either input directory. The three slices total about 26 MB. The code handles these specific archive layouts. HR is stored in hundredths of an hour, so .99 becomes minute 59 after rounding.

- [release_audit.csv](release_audit.csv) compares each release with Total by ICOADS identifier. It counts absent records, flag disagreements, changes to the first 12 UTC characters or the full core, and retained links from the original study.
- [release_rematch.csv](release_rematch.csv) rebuilds the links independently per release. The last five columns report the August comparison count, median absolute pressure differences for the previous, same and following day, and the number of exact matches the following day.

These derived tables use [ICOADS R3](https://doi.org/10.5065/D6ZS2TR3) from NCAR, NOAA and partners and ISPD v4.7 from Compo and collaborators under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We selected, matched and summarized the records. The proposed links are our own.
