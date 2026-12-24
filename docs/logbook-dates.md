# The day that vanished from a ship’s log

In late July the Roscoe’s log skipped a date. In late August it used the same date twice. Open the book in September and you’d never guess from the dates that anything had gone wrong that summer.

We traced dates from handwritten logs to digital archives. The Roscoe’s mistake survived. For the Corwin and the Rodgers we found evidence of a correction. The Oscar still has two plausible calendars.

<details>
<summary>Archives we checked and questions still open</summary>

In the tables, “one day later” means comparing a November 5 log entry with November 6 in the database. A match alone doesn’t justify rewriting the original dates.

| Stage | What we verified | Open question |
|---|---|---|
| Roscoe manuscript | July 31, 1864 is missing and August 28 occurs twice. Encounters with other ships provide checks | Exact civil time of individual events |
| AOWL whaling history database | All 20 Roscoe latitudes retained the wrong date. The Francis Allyn shows a systematic shift in the opposite direction | No link to NOAA records established for either ship |
| ICOADS marine archive | The Oscar offset relative to another manuscript persists in US Maury. The Howard has a similar stretch | Which calendar is right after departure? |
| Inputs to the 20CRv3 weather reconstruction | Corrected Corwin and Rodgers dates reached the ISPD pressure database. The UTC date changed on 522 of 1,326 observations with both dates in July 1881 | How often does this happen across collections? |
| Storm of August 22, 1864 | No one-day transfer detected in the Marco Polo digital fields we could check | This test misses errors inherited by every field |

We still need the original Oscar Maury abstract, pages of the second log in New Bedford and an independent account of the departure from Lahaina. If another witness supports Maury, the first log alone cannot justify changing ICOADS. If two independent witnesses support the manuscript, we could ask for review of a specific ICOADS segment. All results below are exploratory. We make no claim of priority and have submitted no archive corrections.

</details>

## How do you check a date in mid-ocean?

Captain Handy of the Sarah paid a visit to the Roscoe. Both logs put the visit on Sunday. The Sarah gives August 21 and the Roscoe gives August 22. That year Sunday fell on the 21st.

There’s a catch. The ship’s day could start at noon. Handy went visiting after supper. If the Sarah counted from noon, it was still Saturday evening ashore.

We checked other encounters too. The Roscoe’s weekdays stayed in order even as the dates slipped. In the digital archive AOWL we found the latitudes under those same wrong dates.

<details>
<summary>Where the dates diverged and what nearby ships recorded</summary>

Voyage AV12570, George H. Macomber, 1860–1864. In the [Roscoe log](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n340/mode/1up), 28 consecutive headings disagree with the calendar. AOWL assigns at least 20 latitudes from this stretch to the erroneous handwritten dates. We can check that association in this specific whaling history dataset. The test tells us nothing about storm classification or possible effects on HURDAT2.

### Where the shift began

The handwritten weekdays run uninterrupted across 38 entries from July 27 to September 2, 1864. We start at Wednesday, July 27. The dates agree with the calendar at both ends. The voyage and neighboring logs establish the year. In chronology.csv we read the weekdays, dates, months and 25 latitudes by hand. Each heading links to a scan. A blank latitude means we left that reading out of the test.

| Roscoe heading | Date from weekday sequence | Evidence |
|---|---|---|
| [Saturday, July 30 → Sunday, August 1](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n340/mode/1up) | July 30 → 31 | The 31st is missing. Sunday’s latitude of 38°54′ and two pilot whales taken appear in AOWL on August 1. |
| [Tuesday, July 3](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n340/mode/1up) | August 2 | July reappears between August 2 and 4. The month is also wrong. |
| [Sunday, August 22](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n345/mode/1up) | August 21 | The Sarah’s captain visits. The Roscoe gives no latitude at the end of this entry. AOWL gives 39.01° on the 22nd between 38.65° and 39.38°, consistent with interpolation. |
| [Monday, August 23](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n346/mode/1up) | August 22 | Latitude 39°23′ and sail damage. AOWL has 39.38° on the 23rd, sequence 95816. The table has no text about the sail. |
| [Saturday, August 28](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n347/mode/1up) → [Sunday, August 28](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n348/mode/1up) | August 27 → 28 | The 28th repeats. Saturday gives 38°25′. We see no latitude on Sunday. AOWL has two rows on the 28th at 38.41°, −41.21°. The chase followed by a catch suggests Sight for Saturday and Strike for Sunday. |

In all, 27 headings run one day ahead. Another reads “July 3” where we expect August 2. AOWL has an entry for July 31 and two for August 28, ruling out simply subtracting a day across the table. Two rows in a day are valid when each represents a separate event.

### Checks against encounters

* **High confidence.** [Benjamin Franklin, Tuesday, August 2](https://archive.org/details/benjaminfranklin00benj_1/page/n76/mode/1up) mentions an encounter with the President and the Roscoe. The Roscoe lists the President and B. Franklin under Tuesday “July 3”. All three vessels match.
* **Context, moderate confidence.** [Ohio, Thursday the 4th and Friday the 5th](https://archive.org/details/ohiobarkmastered00ohio/page/n198/mode/1up) lists the Roscoe in company both days. The [Roscoe on Thursday the 5th and Friday the 6th](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n341/mode/1up) mentions the Ohio. They traveled together for several days, weakening this pair as an independent indicator of an exact date.
* **High confidence.** [Gifford aboard the Sarah, Saturday, August 20](https://archive.org/details/journalofboafebr00boaf/page/n95/mode/1up) records speaking to the Roscoe in the afternoon. Then [on Sunday the 21st](https://archive.org/details/journalofboafebr00boaf/page/n96/mode/1up) the captain went aboard the Roscoe after supper and returned by ten. The Roscoe records [both encounters on one sheet](https://archive.org/details/roscoebarkofnewb00rosc_2/page/n345/mode/1up) under Saturday the 21st and Sunday the 22nd. These two entries are related and count as a single line of evidence.

**Interpreting the date.** We reconstructed the ship’s day heading. The sequence “afternoon → evening → night → morning” suggests both writers ended the day at local noon. Under the August 21 heading, the evening visit would then fall on civil August 20 and Gifford’s wind around 8 a.m. on August 21. Likewise, the first contact under Saturday probably occurred on Friday evening, the 19th. We did not reconstruct UTC. A different start of day cannot explain a weekday and date that disagree in the same heading. By contrast, [Gifford on Monday the 29th at 4 p.m.](https://archive.org/details/journalofboafebr00boaf/page/n98/mode/1up) and [Marcella on Sunday the 28th](https://archive.org/details/NBW-1368/page/n184/mode/1up) could describe the same encounter under different day conventions with both calendars correct.

</details>

<details>
<summary>Checking dates in AOWL and locating the scans</summary>

### Which dates reached AOWL?

We compare latitude in degrees and minutes with decimal latitude for AV12570 in AOWL. We use the written date first, then the independently reconstructed heading. A tolerance strictly below 0.01° accounts for tabular precision. With multiple rows we take the smallest difference. Both August 28 latitudes are identical. The affected sample includes entries labeled August 1 and August 9–28 except the 22nd.

| AOWL row selection | Matches | Median absolute difference |
|---|---:|---:|
| Written date | 20 of 20 | 0.0033° |
| Reconstructed date | 0 of 20 | 0.3533° |
| Control, August 29–September 2, dates agree | 5 of 5 | 0.0033° |

We’re checking how numbers were copied. The ship’s true position remains unknown. The reading was unblinded and we checked some digits against the table. Independent logs and the uninterrupted weekday sequence support the chronology. The observations belong to one episode. We can’t extrapolate this rate to the archive.

### Sources and reproduction

Run `python3 compare.py` from `roscoe`. The standard library and two CSVs suffice. The 39 source rows for July 27–September 2 agree on all eight selected fields in both versions after normalizing blanks and numbers. The versions share a source.

* [AOWL downloads](https://whalinghistory.org/participate/download/), [official ZIP](https://whalinghistory.org/aowl/AmericanOffshoreWhalingLogbookData.zip), aowl_20250916.txt. We read bytes 0–1049999 of the ZIP and decompressed through AV13348, covering the full interval under study. We did not verify the entire file or its checksum. [2018 mirror](https://github.com/dmoul/american-whaling/blob/46be9bec8a354b1ec5cc45e790c0c73c070110e9/data/AmericanOffshoreWhalingLogbookData/aowl_download_20180104.txt), [voyage register](https://github.com/dmoul/american-whaling/blob/46be9bec8a354b1ec5cc45e790c0c73c070110e9/data/AmericanOffshoreWhalingVoyages/voyages_20211020.txt). Extraction and field transformations run automatically when the source TSVs are available as `until.txt` and `aowl_download_20180104.txt`. American Offshore Whaling data from the New Bedford Whaling Museum, Mystic Seaport Museum, Inc. and Nantucket Historical Association, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* All rows come from CoML. The [database description](https://whalinghistory.org/av/logs/aowl/about/) warns that compilers interpolated missing values. Voyage, events and latitudes give a strong identification, although the compilers could have used another manuscript copy of the same observations.
* We found no Roscoe by name in the [WHOI wind sample](https://dataverse.whoi.edu/api/access/datafile/19276). The [Sarah, Providence Public Library](https://dataverse.whoi.edu/file.xhtml?fileId=19535) is present. WHOI wind rows 61244–61245 give no account of the meeting. We also found no Roscoe by name in the regional ICOADS sample for August 19–25. Anonymous records and other releases remain possible. We have no evidence that this shift reached NOAA data.
* [Whaling History correction form](https://whalinghistory.org/participate/corrections/). We submitted nothing.

</details>

## Why the Oscar has two calendars

Before the Maui stop the log and ICOADS agree closely. After departure we almost always have to turn to the next day in the archive.

Latitude tells us where the shift occurred. Its origin remains unclear. An insert covers some dates in the log. Another log survives for the same voyage, and we don’t know which manuscript the abstract compiler used.

The Howard shows a similar shift after a fall stop off the same island. In spring, same-day entries matched better there. We therefore kept separate offsets for different cases rather than applying a blanket adjustment to departures from Maui.

<details>
<summary>Identifying a ship when the archive shortens its name</summary>

The `links` directory contains three NOAA NCEI responses. URLs and checksums are in `manifest.json`. We checked [November 1837](https://www.ncei.noaa.gov/thredds/dodsC/international-comprehensive-ocean-atmosphere-dataset-icoads/monthly/ICOADS_R3.0.0_d183711_c20230502.nc.ascii?date,HR,lat,lon,ID,D,W,SLP,DCK,SID,UID), [August 1864](https://www.ncei.noaa.gov/thredds/dodsC/international-comprehensive-ocean-atmosphere-dataset-icoads/monthly/ICOADS_R3.0.0_d186408_c20230502.nc.ascii?date,HR,lat,lon,ID,D,W,SLP,DCK,SID,UID) and [May 1893](https://www.ncei.noaa.gov/thredds/dodsC/international-comprehensive-ocean-atmosphere-dataset-icoads/monthly/ICOADS_R3.0.0_d189305_c20230502.nc.ascii?date,HR,lat,lon,ID,D,W,SLP,DCK,SID,UID). For each AOWL position we search for the nearest record within ±3 days in the same month. This tests whether position can identify a ship despite a missing name. All 24 November Oscar positions have a same-day match under the same name within 1.5 km. The minimum distances for the Roscoe and the Francis Allyn were 22.2 and 27.6 km. Neither name appeared in the months checked. Interpolated positions, gaps, abbreviations and missing names make a single negative test inconclusive.

</details>

<details>
<summary>Oscar scans, positions and wind checks</summary>

For two whalers in ICOADS we found stretches after gaps where latitudes matched the previous day in WHOI more closely. This merits review by collection custodians. It doesn’t justify automatic date corrections.

### Checking the Oscar

[Voyage AV11021](https://github.com/dmoul/american-whaling/blob/46be9bec8a354b1ec5cc45e790c0c73c070110e9/data/AmericanOffshoreWhalingVoyages/voyages_20211020.txt), Captain Daggett. We found 681 OSCAR records in [ICOADS](https://doi.org/10.5065/D6ZS2TR3) from October 1, 1836 through November 6, 1838. All 681 belong to US Maury (DCK 701, SID 69), captain DAGGETT. In all 681 the C99 and IMMA core dates agree. All 680 unambiguous daily matches with AOWL lie within 2 km. The [history of AOWL](https://whalinghistory.org/av/logs/maury/about/) explains why. Compilers added whale data to NOAA coordinates and weather. Comparing these records with [WHOI](https://doi.org/10.26027/DATAWJBAVU) and the manuscript checks a different source chain. WHOI and the manuscript are themselves related.

| Scan and heading | Position in degrees and minutes | ICOADS date | UID |
|---|---|---|---|
| [October 4, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n54/mode/1up) | 21°19′ N, 153°09′ W | October 4 | 008W9T |
| [November 5, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n56/mode/1up) | 34°26′ N, 141°24′ W | November 6 | 008XLS |
| [March 13, 1838](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up) | 4°57′ S, 133°46′ W | March 14 | 00941Y |
| [March 14, 1838](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up) | 6°02′ S, 135°13′ W | March 15 | 00943V |

We compared the manuscript with the position field, which preserves minutes. The core coordinates are rounded. A [second log description](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) indicates that another manuscript covers part of the voyage. We haven’t checked its pages or the original Maury abstract. [Scan n55](https://archive.org/details/logbookofoscarba1836osca/page/n55/mode/1up) describes the October 9–20 stop. A pasted insert covers several dates around departure, leaving the exact day of the change uncertain. See also the 18 manual checks and time conventions.

### Finding the change without port names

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

<details>
<summary>Other voyages off Maui</summary>

### Does this happen on other ships?

We searched DCK 701 for 1800–1849 for exact WHOI ship names with at least 20 complete triplets. That gave us 16 series. Ships can share a name. To select plausible matches, we kept ten series with a median same-day latitude difference under 20 km. This can exclude voyages shifted throughout. We compared 30-day windows around gaps of 5–36 days in ICOADS, requiring the same captain and at least six triplets per side. We found 40 qualifying gaps in eight series. A gap alone cannot establish a port call. We chose the threshold and windows during exploration. Some windows overlap.

In three cases, comparing just same day and next day, the same day won before the gap and the next day won after it. On the Howard in February 1839, the difference after the gap was modest, 24.09 versus 18.16 km. The two strongest cases followed October departures from Maui. The same ships and region also give us counterexamples.

| Series and first day back | Dates before / after | Before, same / next day, km | After, same / next day, km |
|---|---:|---:|---:|
| Oscar, October 20, 1837 | 25 / 16 | 1.85 / 61.53 | 45.03 / **2.04** |
| Howard, October 29, 1839 | 15 / 22 | 0.37 / 114.53 | 57.27 / **0.37** |
| Howard, April 22, 1839 | 24 / 23 | 4.08 / 88.21 | **0.37** / 18.90 |
| Vineyard, March 31, 1845, near Maui | 18 / 23 | 0.37 / 87.10 | **0.37** / 131.95 |

Howard, Captain Wm. Worth. WHOI gives 14°45′ N on October 31, 1839. ICOADS gives 14.75° N on November 1, UID 009Y7F. The next latitude, 12°37′ N, also matches the next day (009Y9N). Shifting improves 18 of 22 complete triplets. The first 180° crossing in this ICOADS window falls between November 24 and 25. Even stopping at November 19, 14 of 15 improve. We compared digital data for the Howard and haven’t verified the original. Generalizing to fall departures requires fresh controls. Possibilities include a switch between port and sea time, a delayed adjustment after crossing 180°, a different log or a change by the abstract compiler. Agreement between two ICOADS date fields points us toward stages before or during creation of the attachment.

### Reproducing the analysis

In `oscar`, run check.py, screen.py and ports.py in order with Python. The data are included. To repeat extraction, save the [ICOADS archive](https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar) here as early.tar, SHA-256 4cc8822373ac1f27cbf12df1047a8e4071d3fb91fadfe4a9ae91ea3621790f35, and [full WHOI Tier 1](https://dataverse.whoi.edu/api/access/datafile/19276) as full_wind.tsv. Other sections document sources and usage rights. The parser targets specific records in collection 701. Check it before using other formats.

* oscar.imma and oscar.csv contain the extract and parsed fields. comparison.csv holds all matches, lag.csv summarizes offsets and vs_aowl.csv compares AOWL.
* screen_input.csv and tracks.csv contain observations for screening and digital tracks. screen.csv lists name matches, breaks.csv the split search results and gaps.csv all 40 gaps.
* The Oscar rows we checked lack time and pressure. These wind records could not themselves supply pressure observations to 20CRv3. We haven’t measured the effect on any specific climate product.

</details>

<details>
<summary>How sailors counted days and what we know about the Maury abstracts</summary>

[New Bedford Whaling Museum, KWM 585](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) describes a copy covering part of the voyage. The ship, Fairhaven port, Captain William Daggett and dates match AV11021. The description alone cannot confirm an event date.

The [November NOAA extract](https://www.ncei.noaa.gov/thredds/dodsC/international-comprehensive-ocean-atmosphere-dataset-icoads/monthly/ICOADS_R3.0.0_d183711_c20230502.nc.ascii?date,HR,lat,lon,ID,D,W,SLP,DCK,SID,UID) contains 24 OSCAR entries, November 1–23 and 30. All belong to US Maury, DCK 701, SID 69. All lack hour and pressure. The first row is UID 008XDT, date 18371101, 32.70° N, 144.82° W. Across these longitudes both 9 a.m. and noon local solar time would fall on the same calendar day at Greenwich. This is a sensitivity check. The actual hour is unknown.

1. [Joe D. Elms, Digitizing U.S. Historical Marine Collections, §2.1](https://www.ncei.noaa.gov/sites/default/files/2025-08/Preparation%20on%20Historical%20Marine%20Data%20and%20Metadata.pdf#page=20) described a beta plan. The daily summary would use the temperature reading time, often 9 a.m., and wind from the last part of the day, 4 a.m. to noon. Elms explicitly discusses two ways to start the day. The paper cannot tell us how compilers reviewed dates for a particular voyage.
2. [KNMI, table 2](https://cdn.knmi.nl/knmi/pdf/bibliotheek/knmipubDIV/HISKLIM/HISKLIM_11.pdf#page=16) shows the nautical heading one day ahead of the civil date after noon. They agree in the morning and at noon. [§3.5](https://cdn.knmi.nl/knmi/pdf/bibliotheek/knmipubDIV/HISKLIM/HISKLIM_11.pdf#page=15) mentions historical delays in changing dates at 180°. Assessing that effect requires the voyage history before November.
3. [Whaling History on Maury data](https://whalinghistory.org/av/logs/maury/about/) explains that compilers added whale information to NOAA files containing coordinates and weather. Agreement on position dates traces the same record across collections. Independent calendar verification requires a different source.
4. [IMMA1, pp. 48–49](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=48) specifies UTC date and hour fields. TI describes time precision. It cannot establish whether the original calendar date was right.
5. The [DCK](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=63) and [SID](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=70) lists assign codes 701 and 69 to the US Maury Collection. The [TC flag](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=75) for this collection indicates a track check by an external provider. A whole segment of shifted dates can preserve plausible speed and course.

</details>

## What if we look a day earlier?

We found a similar run on the Francis Allyn, but had to turn the pages the other way. The coordinates in the log more often appear a day earlier in AOWL. On the Oscar they appeared a day later.

For both ships, the dates on the scanned pages agree with the WHOI transcriptions we checked. We haven’t linked the Francis Allyn observations to NOAA records.

<details>
<summary>Which positions we compared and how we checked the manuscripts</summary>

On parts of two voyages, ship positions in WHOI Tier 1 and American Offshore Whaling Logbook Data (AOWL) match only after a one-day shift. The manuscript headings on the pages we checked agree with WHOI. AOWL dates differ there. We don’t know exactly which logs supplied the abstracts. See the separate Oscar section for a direct ICOADS check. We confirmed a link for the Oscar. The Francis Allyn remains unlinked.

### Comparing positions

Run `python3 check.py` in `whales` with pandas and NumPy. The extracts retain the original column names and cover only these two voyages. For each WHOI record with both coordinates, we search the same voyage in AOWL within ±3 days for positions less than 2 km away by great-circle distance. We exclude ambiguous matches with multiple hits for one AOWL date or WHOI ID. The `matches_*.csv` files retain excluded rows with valid=False. The lag is AOWL date minus WHOI date in days.

| Voyage | Unique pairs | Longest shifted run |
|---|---|---|
| Francis Allyn, AV05169, CoML | 76 same day, 50 one day earlier | 47 of 47 one day earlier, February 27–May 26, 1893 |
| Oscar, AV11021, Maury | 5 same day, 14 one day later | 13 of 13 one day later, November 2, 1837–March 24, 1838 |

A run consists of consecutive qualifying pairs. Gaps can occur between them. The 2018 and 2025 AOWL releases agree. Two releases of one database share the same underlying evidence.

For a sensitivity check, we dropped the distance threshold and kept every WHOI row with exactly one AOWL position on each of the three neighboring dates. See `median.csv` for median distances in kilometers on identical rows and `distances.csv` for individual measurements.

| Voyage, WHOI dates | n | AOWL day before | Same day | Day after |
|---|---:|---:|---:|---:|
| Francis Allyn October 1, 1891–October 22, 1892 | 143 | 185.9 | 5.5 | 196.2 |
| Francis Allyn February 27–May 26, 1893 | 67 | 0.81 | 238.1 | 462.6 |
| Oscar January 1–October 4, 1837 | 99 | 149.6 | 62.8 | 137.1 |
| Oscar November 2, 1837–March 24, 1838 | 63 | 204.3 | 116.3 | 46.0 |
| Oscar, March 1838 | 19 | 242.8 | 121.0 | 10.8 |

We chose periods and voyages after searching for long runs. This descriptive robustness check cannot estimate error prevalence across the archive. Distances measure discrepancies between tables. The ship’s actual position could differ from both estimates.

### Where to look in the logs

* **Francis Allyn.** On [October 22, 1892](https://archive.org/details/francisallynscho00fran_0/page/n83/mode/1up) the position date agrees in both tables. On [October 25](https://archive.org/details/francisallynscho00fran_0/page/n84/mode/1up) the log explicitly records no fix. On [October 26](https://archive.org/details/francisallynscho00fran_0/page/n85/mode/1up) 45°40′ S, 55°19′30″ E matches WHOI ID 127503 to the minute. AOWL puts a nearly identical position, −45.66°, 55.31°, on October 25, sequence 41733. These Indian Ocean records lie far from the date line. [May 15, 1893](https://archive.org/details/francisallynscho00fran_0/page/n140/mode/1up) was a Monday, 20°50′ N, 55°15′ W, WHOI ID 128988. AOWL sequence 41922 gives May 14. [May 21 and 22](https://archive.org/details/francisallynscho00fran_0/page/n142/mode/1up) and [May 24–26](https://archive.org/details/francisallynscho00fran_0/page/n143/mode/1up) again agree with WHOI dates. For example, WHOI ID 128994 gives 27°42′ N, 62°55′ W on May 21. AOWL puts the nearby position 27.70°, −62.91° on May 20, sequence 41928.
* **Oscar.** [November 5](https://archive.org/details/logbookofoscarba1836osca/page/n56/mode/1up) and [November 10, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n57/mode/1up), [March 7](https://archive.org/details/logbookofoscarba1836osca/page/n69/mode/1up), [March 13, 14 and 16, 1838](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up), [March 20 and 24](https://archive.org/details/logbookofoscarba1836osca/page/n71/mode/1up). For example, Tuesday, March 13 in the manuscript and WHOI ID 142017 gives 4°57′ S, 133°46′ W. AOWL sequence 257697 gives −4.95°, −133.76° on March 14. The last two scans have whale marks on March 10, 19 and 27. All three March Strike rows in AOWL fall on March 11, 20 and 28 (257708, 258325, 258333). A different feature checks the same sequence of events. The [catalog record](https://archive.org/details/logbookofoscarba1836osca/page/n2/mode/1up) ends the log on March 30, 1838. AOWL continues to November 6, 1838, so this volume alone cannot account for the whole series.

### Why we keep the original dates

[Whaling History](https://whalinghistory.org/av/logs/aowl/about/) describes a nautical day running from noon on the previous date to noon on the written date. An evening under that heading can fall on the preceding civil date. We compare date headings and coordinates. We cannot reconstruct UTC for each event. Different log copies, abstracting errors and calendar adjustments are all possible. Both ships match better on the original date early in the voyage, so a blanket adjustment would make those stretches worse.

The [WHOI paper](https://www.nature.com/articles/s41597-026-07437-3) describes checks for repeated dates, including date line crossings. The [code description](https://github.com/finnwimberly/whaling_logbooks/blob/32c48877da6a98ba7772dfbcc6c899e9c0fe658c/README.md) covers combining the date with local time, reviewing duplicates by hand with the option to correct dates and retaining distinct observations from one day. Our Tier 1 table has a date without a time. Those checks can miss a long run of consecutive dates with a constant offset. The paper’s comparison of wind with NOAA reanalysis alone says nothing about whether NOAA received these observations.

### Source tables

* Wimberly F., Ummenhofer C. C., Giacoppo T., Walker T. D., [Global wind data from nineteenth century New England whaling ship voyages](https://doi.org/10.26027/DATAWJBAVU), MBLWHOI Library Dataverse. [Tier 1](https://dataverse.whoi.edu/api/access/datafile/19276) → wind.tsv, 1,204 rows.
* New Bedford Whaling Museum and Mystic Seaport Museum, Inc., American Offshore Whaling Logbook Data, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), [description and downloads](https://whalinghistory.org/participate/download/). [January 4, 2018 release copy](https://raw.githubusercontent.com/dmoul/american-whaling/main/data/AmericanOffshoreWhalingLogbookData/aowl_download_20180104.txt) and [September 16, 2025 release archive](https://whalinghistory.org/aowl/AmericanOffshoreWhalingLogbookData.zip) → aowl_2018.tsv and aowl_2025.tsv, 1,197 rows each.

</details>

<details>
<summary>Before the shift and how we searched for long runs</summary>

### The Oscar before the persistent discrepancy

Run `python3 oscar_dates.py` to compare 18 manually read weekdays with calendar dates inferred from the sequence. The latitude comparison in `oscar_dates.csv` illustrates the transition. Latitude alone cannot establish a position match.

* [Scan n54](https://archive.org/details/logbookofoscarba1836osca/page/n54/mode/1up). Friday the 29th and Saturday the 30th of September precede Sunday the 1st under a heading that reads like August. August 1, 1837 was Tuesday. October 1 was Sunday. On Wednesday, October 4 the position 21°19′ N, 153°09′ W matches WHOI and AOWL to within 1 km on the same date.
* [Scan n55](https://archive.org/details/logbookofoscarba1836osca/page/n55/mode/1up). Sunday, October 8, Monday, October 9 and a joint entry for the October 9–20 stop. A pasted drawing of a bird labeled Gigantic Crane obscures dates beside the next two paragraphs about departure and strong winds. Saturday the 21st and Sunday the 22nd are visible farther on. Latitude on October 22 lies much closer to AOWL on the 23rd. On October 26 the log gives 30°48′ N and AOWL gives 30.80° on the 27th. Longitude differs.
* [Scan n56](https://archive.org/details/logbookofoscarba1836osca/page/n56/mode/1up). A marginal reading of 32°41′ N on Tuesday, October 31 is close to AOWL on November 1. Wednesday, November 1 and Thursday, November 2 also find their closest AOWL latitudes one day later. The manuscript calendar runs consistently from October into November.

A single slip in the month cannot explain the shift. It already appears after departure from Hawaii, before the month changes. Other logs could test whether the sources used different departure dates. The [New Bedford Whaling Museum index, object 333165](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) lists a photocopy dated June 3, 1837–November 30, 1838. We haven’t examined its pages. The Oscar mentions the Vineyard repeatedly, giving us another route to an independent check.

### Finding runs with the same offset

Run `python3 analyze.py` on the supplied candidates.csv. Among pairs less than 2 km apart within ±3 days, we removed ambiguous matches within each voyage and collection. runs.csv contains 41 combinations of log, voyage and AOWL source with at least ten unique pairs, spanning 37 distinct VoyageIDs. Of 4,477 pairs, 4,239 agree on the date. Seven VoyageIDs have runs of at least five consecutive qualifying pairs with the same nonzero offset. Ships and sources recur, and false matches are possible. This search identifies cases worth checking. It cannot estimate error rates. To repeat the search, put the complete Tier 1 file here as full_wind.tsv alongside the full aowl_download_20180104.txt and run `python3 search.py` before analysis.

</details>

## Did the correction reach the weather archive?

The Old Weather team found that its software sometimes assigned the wrong date when the page itself had none. The developers fixed the software and updated observations from the Corwin and the Rodgers.

We took records from before and after the fix. To identify the same observation across archives we matched ship, UTC minute of day, coordinates and pressure, deliberately leaving the date out.

ICOADS kept the old dates. We found the revised dates in the pressure archive ISPD. With both dates in July, 522 of 1,326 observations moved by one day. All came from just 24 logbook pages.

<details>
<summary>What Old Weather fixed and what changed in the two archives</summary>

### How Old Weather dated a page

In March 2017 the [Rodgers fix description](https://github.com/oldweather/oldWeather3/commit/98805eeea570583a0171ca695ca12742f50d72eb) spelled out the mechanism. When a page lacks a date, “look for a date on the next page”. The author also mentions checking mistyped dates. In April the team [refined page handling](https://github.com/oldweather/oldWeather3/commit/f4cd11e99e483fcfc3b8d98277e1e0907564f3c9). In July they updated [rules and tables for the Corwin and the Rodgers](https://github.com/oldweather/oldWeather3/commit/af02121c242ade9ebc4e239b92713a972e3ed008), then [the ICOADS3+ observations](https://github.com/oldweather/oldWeather3/commit/df77c6eaa12b51d65fb0c239279542d35b2ca3c5). The authors identified and fixed the problem themselves. We checked which archives received the correction.

The [Corwin table](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Corwin/dates.qc) and [Rodgers table](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Rodgers/dates.qc) give 648 page identifiers for the available portions of the 1881 voyages. Of these, 643 have both dates. The new date is one day later in 296 cases and two days later in two. All 298 changed identifiers end in an odd hexadecimal digit. None of the 322 even identifiers with both dates shifted. This pattern belongs to these two series. Identifier parity cannot safely transfer to another archive or automate corrections.

### Following the correction through 1881

[Read the annual analysis](pressure.html) and [its sources and checks](pressure.md). Among 6,499 unique links, 5,575 dates advance one day and 21 advance two. The two-day group comes from two logbook spreads. We kept the original, narrower July analysis below so its results can be checked against the offline download.

### Matching July 1881 observations

We selected the two ships named in the fix and one month when both were active. That lets us check a known correction but cannot estimate prevalence. We used [ICOADS R3.0.0T](https://doi.org/10.5065/D6ZS2TR3), ISPD [4.7](https://gdex.ucar.edu/datasets/d132002/) for July 1881 and Old Weather 3 IMMA versions before the March and after the July changes. We matched ship name, UTC minute of day, coordinates to 0.01° and pressure to 0.1 hPa, excluding the day. Each key had to be unique in all four sources. We checked uniqueness across the full voyage file for Old Weather and the July extracts for the other two, with a further regional restriction for ISPD (below). We found no ISPD UID for these ships, so these matches carry no official archive linkage. We dropped ambiguous and incomplete matches. Month boundaries, coordinate changes, missing values and duplicates can shrink the sample.

| Ship | ICOADS | ISPD sample | Unique matches | Same date | Date +1 day |
|---|---:|---:|---:|---:|---:|
| Corwin | 743 | 743 | 711 | 424 | 287 |
| Rodgers | 753 | 750 | 615 | 380 | 235 |
| Total | 1496 | 1493 | 1326 | 804 | 522 |

**Correction to our July count.** We previously reported 500 of 1,270. We had compared hundredths of an hour in [IMMA](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf) directly with HHMM in [ISPD](https://osdata.gdex.ucar.edu/web/datasets/d132002/docs/International_Surface_Pressure_Data_Bank_format_v11.A2.pdf). For example, 12.99 hours rounds to 12:59. Matching in minutes recovered 56 observations, including 22 with a changed date.

**Which July?** Requiring both archive dates to fall in July excludes 40 observations that went from July 31 to August 1. Searching all of 1881 and grouping by the ICOADS date gives 562 changes among 1,366 July links. The archive below reproduces the narrower comparison.

In all 1,326 rows the ICOADS date matches the original Old Weather version and the ISPD date matches the revised version. All 522 shifted rows have skipped=0 and qc_fail=0. One other row was skipped. The 522 observations trace back to just 24 page identifiers in the new version. Rows from the same page are dependent.

Consider the Corwin, UID CZN79Q. ICOADS R3.0.0T gives July 1, 1881 at 00 UTC, 65.96° N, 190.24° E (169.76° W), pressure 1010.9 hPa. ISPD and the corrected version give the same fields on July 2 at 00 UTC. In [row 123 of the table](https://github.com/oldweather/oldWeather3/blob/df77c6eaa12b51d65fb0c239279542d35b2ca3c5/ICOADS3%2B/Corwin/dates.qc#L123), page 500dc366cd0db40002000ecd changed local date from June 30 to July 1. The local correction in dates.qc and the UTC date difference between archives use different reference points. Of 1,289 matched rows with a +1 day page correction, 522 changed UTC calendar date between versions. For the other 767, UTC dates already agreed. The new version links directly to the page. The old one omits its ID. We checked selected manuscript headings. Most timestamps remain unverified.

</details>

<details>
<summary>When the day began at midnight and how to reproduce the corrections</summary>

### What we know about 1864

[Slivinski et al., 2019](https://doi.org/10.1002/qj.3598) and the [20CRv3 description](https://reanalyses.org/task-forces/20crv3-details) report a dating fix and the assignment of local noon to some observations with missing times. The [20CRv3 release of ICOADS3.plus](https://github.com/oldweather/ICOADS3.plus/releases/tag/20CRv3) identifies a specific version. The [collection replacement code](https://github.com/oldweather/ICOADS3.plus/blob/0a39d88cc06318325cadb331fd6da65f0bfb29ed/copy_and_merge_month.R#L13-L17) lists 249, 710 and 246. Old Weather 3 corresponds to 710. This prepares inputs specifically for the reanalysis. The [authors](https://github.com/oldweather/ICOADS3.plus/blob/0a39d88cc06318325cadb331fd6da65f0bfb29ed/README.md) describe ICOADS3+ as an unofficial product. Checking one version cannot establish the status of every current NOAA product.

[Noon imputation](https://github.com/oldweather/ICOADS3.plus/blob/0a39d88cc06318325cadb331fd6da65f0bfb29ed/make.noon.assumptions.perl#L33-L52) applies when the hour is missing and pressure, date and coordinates are present. The [rxltut function](https://github.com/oldweather/IMMA/blob/be54ffb031c3919e138ce0fc5684a0abdf992eb7/Perl/MarineOb/lmrlib.pm#L636-L653) handles midnight crossings and rounds longitude to time zones. It doesn’t check weekdays. We need separate confirmation that this version ran on any particular source archive.

In [IMMA1, pp. 7 and 75](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=75), core dates and hours use UTC. TI=0 means rounding to the nearest hour. For German Maury 721, the supplier checked the track. Flag TC gives no details on the extent of calendar checks. DCK 721 and 193 are absent from the ICOADS3.plus replacement list. Other stages may have applied corrections.

A blanket adjustment of ship days across collections is particularly risky. [KNMI HISKLIM 14, pp. 18 and 44](https://cdn.knmi.nl/knmi/pdf/bibliotheek/knmipubDIV/HISKLIM/HISKLIM_14.pdf#page=44) says of the Dutch system from 1854, “The new day started at midnight”. The sixth watch in code 02 corresponds to midnight at the start of the day. For an anonymous DCK 193 row, this tells us about collection practice without identifying the original. [Carella et al., appendix A3](https://doi.org/10.1002/joc.4492) describe a separate correction to pre-1899 DCK 201 midnight observations. That study-specific rule tells us nothing about corrections to 193 or 721.

### Reproducing the analysis

In `weather` run `python3 audit.py` offline. See sources.json for sources and SHA-256 hashes. pages.csv compares local dates and linked.csv contains four-way matches. The utc_minute field counts minutes since midnight UTC, coordinates use hundredths of a degree with longitude 0–360° east, and pressure uses tenths of a hPa.

To extract ISPD again, download [1881.tar.gz](https://data.gdex.ucar.edu/d132002/ispdv4.7_tarfiles/1881.tar.gz) and run `python3 ispd.py` with Python 3.11+ and h5py. The script selects July, north of 35° N and between 130° and 236° E. Counts refer to this window. The annual check uses the entire 1881 file. We extracted IMMA1 data from the specified tar starting at byte 189930496 (zero-based), length 690582 bytes. Source credits go to [ICOADS](https://doi.org/10.5065/D6ZS2TR3), [ISPD](https://doi.org/10.5065/9EYR-TY90) and Old Weather Phase 3 via the links above. The extracts and derived tables support the date checks.

</details>

## What about the August 1864 storm?

On the Marco Polo we could compare two timestamps within one archive record. For several days in May they differed by about a day. During the August storm we found no such discrepancy.

An error shared by both fields would escape this comparison. Compilers also filled in some missing times. In November, seven Marco Polo records without an observation hour reached the pressure archive with the same timestamp.

<details>
<summary>Where the observation hour came from and how the 1864 archives connect</summary>

In `marine` run `python3 results.py` with NumPy and pandas. See result.txt for results. The directory contains all inputs for the main calculation. We tested the fixed-width parser on these files only. Other IMMA formats may differ.

### Matching by identifier

* [ICOADS R3.0.0T](https://doi.org/10.5065/D6ZS2TR3), NCAR, NOAA et al. The 12 monthly IMMA files for 1864 contain 91,091 records, including 61,559 with pressure, across all oceans for the full year. To retrieve them, save bytes 118000000–126999999 inclusive from the [tar](https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1850-1899.tar) to a file named section and run `python3 extract.py section 1864`.
* [ISPD v4.7](https://doi.org/10.5065/9EYR-TY90), Compo et al. We built ispd1864.csv from 8,784 hourly HDF5 files. To rebuild, download [1864.tar.gz](https://data.gdex.ucar.edu/d132002/ispdv4.7_tarfiles/1864.tar.gz) with SHA-256 65b48e55907d90117db0fc62fcbb93e6f5a9576d328efe1d7a286211ceabba34 and run `python3 ispd.py 1864` with h5py and Python 3.11+. We selected nonempty UIDs in TrackingICOADS. Extracts and derived tables under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* 59,759 ISPD rows matched ICOADS unambiguously. For 59,750, both sources give times and agree to the minute. The other nine lack an ICOADS hour. This checks timestamp transfer. Original log dates and records without UIDs are outside the test. The slp and p fields in hPa can differ due to [barometer corrections](https://github.com/oldweather/ICOADS3.plus/blob/0a39d88cc06318325cadb331fd6da65f0bfb29ed/README.md).
* An example of time imputation appears in nov.csv. On November 7 the Marco Polo has seven distinct UIDs missing the hour and an eighth at hour 15 in ICOADS. In ISPD all eight share coordinates at 15 UTC, with pressures of 1022.7–1025.2 hPa. All have skipped=0 and qc_fail=0. This fits the practice of [assigning local noon to missing times](https://github.com/oldweather/ICOADS3.plus/blob/0a39d88cc06318325cadb331fd6da65f0bfb29ed/make.noon.assumptions.perl#L33-L52). The eight rows cannot independently confirm conditions at a single instant. We haven’t measured the effect on the reconstruction.

</details>

<details>
<summary>Two time fields, a pressure check and the storm dates</summary>

### Two dates in one row

The [German Maury collection, DCK 721](https://repository.library.noaa.gov/view/noaa/14538/noaa_14538_DS1.pdf#page=6) has an extra C99 string. For this year’s files we read 11 characters at offset 164 from the start of section 9815. Our working interpretation is YYYYMMDDhhA/P in local time, with 12A for midnight and 12P for noon. This is indirect evidence. The field cannot reconstruct the manuscript. We subtract four minutes per degree of signed east longitude, allowing for midnight crossings, then compare with the UTC date and hour in the core. We allow 0.501 hours for rounding to a whole hour.

Of 5,844 rows in german1864.csv, 5,635 fall within tolerance, 102 differ by about a day, 97 show other discrepancies and ten lack usable times. Other differences include the year and the interpretation of midnight. The categories describe differences between fields. Only a manuscript check or external date evidence can establish which field is right.

* **Method check.** The Marco Polo reports CZLOQA and CZLOR7 both carry 1864052212P in the attachment, yet the positions are 340.3 km apart. Conversion gives nearly simultaneous noons in different places. The core gives May 22 and 23 at 16 UTC. From May 23 at 00 UTC to May 29 at 03 UTC all 63 rows fall a day later than the C99 calculation, followed by a gap until June 1. Of these, 47 link to ISPD and 45 have both flags zero. The core timeline resolves the contradiction. Without the manuscript we can’t tell whether processing corrected the date or the attachment was wrong. Positions may have been interpolated along an already established timeline.
* **Pressure check.** For discrepancies of about a day in near.csv we compare pressure with Dutch collection DCK 193, keeping position fixed and changing only the day. For each UID and time choice we take the median absolute difference within ±3 hours, then average across UIDs with neighbors under both choices. At 400 km the Marco Polo’s ten pairs give 4.5 hPa on the core date versus 5.4 on the alternative. The Mathilde’s seven pairs give 3.0 versus 4.8. At 250 km only three and one pairs remain respectively, and the alternative wins in both groups. Few dependent observations, systematic barometer differences and large distances make this a weak and unstable test.
* **Storm.** In storm.csv all 50 Marco Polo times for August 20–24 UTC agree within 25 minutes. Forty link to ISPD and 39 have both flags zero. For example, CZLQNR on August 22 gives 03P at 42.29° W, implying about 17:49 UTC. Both archives give 18 UTC. We found no one-day digital shift between these fields in this interval. An error common to both dates would go undetected.

</details>

## Reproducing the calculations

Extract the [research archive](logbook-dates.zip). All paths in this report refer to directories inside it. See [methods](method.md) for the current Oscar and Howard analysis.

<details>
<summary>Python versions, output files and instructions</summary>

Run `python3 run.py` in `gale2eye-dates` with Python 3.10+ and NumPy and pandas installed. It reproduces the tables from the included extracts without downloading full collections. Check manuscript readings by hand via the page links. Each section gives instructions for extracting observations again. In particular, oscar/gaps.csv lists all comparable gaps and weather/linked.csv contains matches across four archive versions. Import identifiers such as 008XLS as text.

</details>
