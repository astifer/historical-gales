# What happened off Maui?

The whaler Oscar sailed from Lahaina in the fall of 1837. Before the port call, the log and the marine archive ICOADS agreed most closely on same-day latitudes. After departure, the next day’s records usually fit better.

Two years later, the Howard left the same island. We spotted a similar shift in its records. Could the stop explain it?

## Where the Oscar records diverge

In early October the same coordinates appear under the same date in both sources. By November they’re a day apart. The difference persists into March of the following year.

<details>
<summary>Four log dates and their ICOADS counterparts</summary>

| Scan and heading | Position in degrees and minutes | ICOADS date | UID |
|---|---|---|---|
| [October 4, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n54/mode/1up) | 21°19′ N, 153°09′ W | October 4 | 008W9T |
| [November 5, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n56/mode/1up) | 34°26′ N, 141°24′ W | November 6 | 008XLS |
| [March 13, 1838](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up) | 4°57′ S, 133°46′ W | March 14 | 00941Y |
| [March 14, 1838](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up) | 6°02′ S, 135°13′ W | March 15 | 00943V |

We compared the manuscript with the position field, which preserves minutes. The core coordinates are rounded. A [second log description](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) indicates that another manuscript covers part of the voyage. We haven’t checked its pages or the original Maury abstract. [Scan n55](https://archive.org/details/logbookofoscarba1836osca/page/n55/mode/1up) describes the October 9–20 stop. A pasted insert covers several dates around departure, leaving the exact day of the change uncertain. See also [18 manual checks](../data/oscar_dates.csv) and [time conventions](sources.md).

</details>

<details>
<summary>Identifying the ship and tracing the coordinates</summary>

[Voyage AV11021](https://github.com/dmoul/american-whaling/blob/46be9bec8a354b1ec5cc45e790c0c73c070110e9/data/AmericanOffshoreWhalingVoyages/voyages_20211020.txt), Captain Daggett. We found 681 OSCAR records in [ICOADS](https://doi.org/10.5065/D6ZS2TR3) from October 1, 1836 through November 6, 1838. All 681 belong to US Maury (DCK 701, SID 69), captain DAGGETT. In all 681 the C99 and IMMA core dates agree. All 680 unambiguous daily matches with AOWL lie within 2 km. The [history of AOWL](https://whalinghistory.org/av/logs/maury/about/) explains why. Compilers added whale data to NOAA coordinates and weather. Comparing these records with [WHOI](https://doi.org/10.26027/DATAWJBAVU) and the manuscript checks a different source chain. WHOI and the manuscript are themselves related.

The Oscar rows we checked lack time and pressure. These wind records could not themselves supply pressure observations to 20CRv3. We haven’t measured the effect on any specific climate product.

</details>

## When did the shift begin?

We searched using latitude alone, without port names. The result was an interval from October 6 to 22. The log places the stop inside that interval. An insert covers some dates around departure.

Then we compared wind direction. The next day’s ICOADS entries fit better here too. These records still come from one voyage. To tell which date is right, we need another witness.

<details>
<summary>Comparing latitude, full positions and wind</summary>

For every WHOI day with latitude we took ICOADS rows for the same ship on the previous, same and following day. We kept complete triplets so missing data could give no offset an advantage. Latitude distance in kilometers equals the absolute difference in degrees × 111.195. Whalers often omitted longitude. The noon sun made latitude easier to estimate.

Across 342 comparable dates we tried every single split with at least 30 points on each side and all nine combinations of −1, 0 and +1 day. We minimized the sum of absolute differences, capping each term to limit the influence of transcription errors. Caps of 20, 50, 100 and 200 km all gave the same optimum. Same-day matches win through October 6, then the following day in ICOADS wins from October 22. No complete latitude triplets fall in between. ICOADS itself has a gap between October 8 and 20, after which LAHINIA appears in C99. We tested sensitivity to the cap on the same data. We have no independent sample for estimating prevalence.

| Oscar comparison | Dates | ICOADS day before | Same day | Day after |
|---|---:|---:|---:|---:|
| Latitude before stop, km | 257 | 68.57 | **3.34** | 61.16 |
| Latitude after stop, km | 85 | 70.05 | 46.33 | **0.37** |
| Full position after stop, km | 55 | 230.10 | 116.31 | **49.76** |
| Wind direction before stop, degrees | 175 | 45 | 22.5 | 22.5 |
| Wind direction after stop, degrees | 36 | 22.75 | 23 | **0.5** |

Each row gives medians. After the stop, latitude improved on 77 dates, worsened on six and tied on two. Full positions improved on 45 and worsened on ten. We kept wind out of the split search. We used the smaller angle between directions, excluding calms and missing values. After the stop, 16 improved, six worsened and 14 tied. Compass points round off directions, dates are dependent and watches can differ. Wind gives us an additional check aboard the same ship. Independent replication would require another source. Close latitudes can still mask large distances between positions.

</details>

## What about the Howard?

A one-day shift helped in the fall. Yet when the Howard left Maui that spring, the original dates matched better. The same was true of the Vineyard. A port call alone doesn’t explain the shift.

So far we’ve checked only digital records for the Howard. We need to see how the crew counted days in port and at sea, and which log the compiler used for the dates.

<details>
<summary>Other departures from Maui and a check against the date line</summary>

We searched DCK 701 for 1800–1849 for exact WHOI ship names with at least 20 complete triplets. That gave us 16 series. Ships can share a name. To select plausible matches, we kept ten series with a median same-day latitude difference under 20 km. This can exclude voyages shifted throughout. We compared 30-day windows around gaps of 5–36 days in ICOADS, requiring the same captain and at least six triplets per side. We found 40 qualifying gaps in eight series. A gap alone cannot establish a port call. We chose the threshold and windows during exploration. Some windows overlap.

In three cases, comparing just same day and next day, the same day won before the gap and the next day won after it. On the Howard in February 1839, the difference after the gap was modest, 24.09 versus 18.16 km. The two strongest cases followed October departures from Maui. The same ships and region also give us counterexamples.

| Series and first day back | Dates before / after | Before, same / next day, km | After, same / next day, km |
|---|---:|---:|---:|
| Oscar, October 20, 1837 | 25 / 16 | 1.85 / 61.53 | 45.03 / **2.04** |
| Howard, October 29, 1839 | 15 / 22 | 0.37 / 114.53 | 57.27 / **0.37** |
| Howard, April 22, 1839 | 24 / 23 | 4.08 / 88.21 | **0.37** / 18.90 |
| Vineyard, March 31, 1845, near Maui | 18 / 23 | 0.37 / 87.10 | **0.37** / 131.95 |

Howard, Captain Wm. Worth. WHOI gives 14°45′ N on October 31, 1839. ICOADS gives 14.75° N on November 1, UID 009Y7F. The next latitude, 12°37′ N, also matches the next day (009Y9N). Shifting improves 18 of 22 complete triplets. The first 180° crossing in this ICOADS window falls between November 24 and 25. Even stopping at November 19, 14 of 15 improve. We compared digital data for the Howard and haven’t verified the original. Generalizing to fall departures requires fresh controls. Possibilities include a switch between port and sea time, a delayed adjustment after crossing 180°, a different log or a change by the abstract compiler. Agreement between two ICOADS date fields points us toward stages before or during creation of the attachment.

</details>

## Reproduce the check

Run `python3 -m historical_gales build` from the project root. See [methods](method.md) for selection criteria and monthly validation.

<details>
<summary>Reproduce the first analysis</summary>

Extract the [first version of the study](logbook-dates.zip). In `gale2eye-dates/oscar` run `check.py`, `screen.py` and `ports.py` in order with Python. The archive includes the extracts. To repeat extraction, save the [ICOADS archive](https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar) here as early.tar, SHA-256 4cc8822373ac1f27cbf12df1047a8e4071d3fb91fadfe4a9ae91ea3621790f35, and [full WHOI Tier 1](https://dataverse.whoi.edu/api/access/datafile/19276) as full_wind.tsv. Other sections document sources and usage rights. The parser targets specific records in collection 701. Check it before using other formats.

* oscar.imma and oscar.csv contain the extract and parsed fields. comparison.csv holds all matches, lag.csv summarizes offsets and vs_aowl.csv compares AOWL.
* screen_input.csv and tracks.csv contain observations for screening and digital tracks. screen.csv lists name matches, breaks.csv the split search results and gaps.csv all 40 gaps.

</details>
