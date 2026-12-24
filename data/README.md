# Data sources

For the Oscar, we compare entries in `whoi.csv` and `icoads.csv`. For the Roscoe, we start with the manuscript. We transcribed the headings into `chronology.csv` and saved the digital archive records in `aowl_20250916.csv`.

Dates follow each source. To convert a watch time to UTC, you need to know how the crew reckoned the day.

<details>
<summary>Files and record counts</summary>

| File | Contents |
|---|---|
| whoi.csv | 12,546 WHOI records, including days with missing fields |
| icoads.csv | 8,256 US Maury rows with latitude, matched by name and date range |
| voyages.txt | 16 series names from the initial search, including deliberately weak matches as controls |
| chronology.csv | 38 Roscoe headings. The code reconstructs the calendar from the sequence, using only handwritten fields, notes and links |
| aowl_20250916.csv | 39 CoML rows from voyage AV12570 |
| oscar_dates.csv | Hand-checked Oscar weekdays and comparisons with AOWL |
| logbooks-1864.csv | Ships’ accounts of the storm, English notes (`note_en`) and page links |
| SHA256SUMS | Checksums for local source extracts |

</details>

## Check your own logs

Prepare two CSV files. Give each voyage the same key in both files. If two ships shared a name, check the voyage identity first.

Start with the six required columns. To find gaps, add the captain’s name in a `captain` column in the archive file.

```csv
voyage,date,id,lat,lon,wind
```

Use one row per observation, UTF-8 encoding and comma separators. Leave missing fields empty and preserve header case.

If a voyage has multiple records for the same day in a file, the program excludes them all from that file. For hourly data, choose a watch in advance. We leave missing coordinates blank.

<details>
<summary>Fields, units and optional columns</summary>

| Field | Meaning |
|---|---|
| voyage | Shared voyage key in both files. Use different keys for different voyages of the same ship |
| date | Day label in YYYY-MM-DD format |
| id | Text record ID. Keep leading zeros |
| lat, lon | Decimal degrees, positive north and east. Longitude from −180 to +180 |
| wind | Direction the wind comes from, in degrees from 0 to 360. North is 0 or 360. Leave calms blank |
| captain, port | Optional. Gap detection needs the same nonempty captain on each side. The port field stores the original segment label |
| attached_date | Optional additional C99 date for this collection |

</details>

## Reproduce the extracts

The standard build uses the files in this repository. To start from the full archives, run the commands below at the project root. Use a separate directory and your own list of names for other voyages.

<details>
<summary>Sources, scans and terms of use</summary>

- Wimberly, Ummenhofer, Giacoppo and Walker. [Global wind data from nineteenth century New England whaling ship voyages](https://doi.org/10.26027/DATAWJBAVU), MBLWHOI Library Dataverse. [Tier 1](https://dataverse.whoi.edu/api/access/datafile/19276), [paper](https://www.nature.com/articles/s41597-026-07437-3). We use coordinates, dates and wind direction. See the Dataverse release for terms of use.
- NCAR, NOAA and collaborators. [ICOADS R3.0.0T](https://doi.org/10.5065/D6ZS2TR3), [1800–1849 archive](https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar). We extracted core IMMA fields and part of C99 from DCK 701 and converted longitude to signed degrees. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [American Offshore Whaling Logbook Data](https://whalinghistory.org/participate/download/), New Bedford Whaling Museum, Mystic Seaport Museum and Nantucket Historical Association. [ZIP](https://whalinghistory.org/aowl/AmericanOffshoreWhalingLogbookData.zip), September 16, 2025 release. We normalized the data and restricted the sample to the period around the storm. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- Original [Roscoe](https://archive.org/details/roscoebarkofnewb00rosc_2) and [Oscar](https://archive.org/details/logbookofoscarba1836osca) logs. The tables and notes link to pages where you can check our readings. The scans are hosted separately.

</details>

<details>
<summary>Downloads, verification and checksums</summary>

```shmkdir -p .raw build/extract
cp data/voyages.txt build/extract/
curl -fL 'https://dataverse.whoi.edu/api/access/datafile/19276' -o .raw/wind.tsv
curl -fL 'https://data.gdex.ucar.edu/d548000/imma1_r3.0.0t/IMMA1_R3.0.0T_1800-1849.tar' -o .raw/early.tar
python3 scripts/prepare.py .raw/wind.tsv .raw/early.tar --out build/extract
cmp data/whoi.csv build/extract/whoi.csv
cmp data/icoads.csv build/extract/icoads.csv
```

SHA-256 hashes of the full files used in this version

```text
3f854c539086e8155ff24ae1c947c15e7a2e9283811a877f026563282c9ccc9a  wind.tsv
4cc8822373ac1f27cbf12df1047a8e4071d3fb91fadfe4a9ae91ea3621790f35  early.tar
```

C99 parsing depends on the collection. Check the format before using the DCK 701 code elsewhere. The [archive report](../docs/logbook-dates.md) documents the rest of the study’s sources.

</details>

## The pressure records

The [1881 study](../docs/pressure.md) uses five additional tables. These are derived research results. [Reproduce them](../scripts/pressure/) using the hashed archives. The voyage audit CLI uses the original whaling files.

- [pressure_links.csv](pressure_links.csv) holds the unique four-source matches. Dates are UTC. The difference is ISPD minus ICOADS in days. The clock is minutes since midnight and slp10 is pressure in tenths of a hPa.
- [pressure_check.csv](pressure_check.csv) gives counts and median absolute differences by vessel, ICOADS month and ISPD offset, without selecting on the pressure or position.
- [rodgers.csv](rodgers.csv) gives the 24 pairs of readings. Columns marked skip and qc are ISPD assimilation feedback indicators. Three rows have shore comparisons in hPa. The second station reading is 24 hours later.
- [shore_controls.csv](shore_controls.csv) repeats the comparison for seven other eligible starts. Ranks are one plus the number of candidates with smaller errors.
- [shore_windows.csv](shore_windows.csv) compares that same three-value ship sequence with the station on each possible starting date in June. All three 24-hour changes must fit within June UTC.
