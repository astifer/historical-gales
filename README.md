[![Historical Gales. One visit, two dates. The Sarah recorded August 21, the Roscoe August 22.](docs/cover.png)](https://astifer.github.io/historical-gales/)

In the log of the whaler Roscoe, Saturday, July 30 goes straight to Sunday, August 1. Then August 28 happens twice.

We pieced the calendar back together from accounts of encounters with other ships. In the American Offshore Whaling Logbooks archive (AOWL), we found the Roscoe’s latitudes **under the same wrong dates as in the handwritten log**.

## Two readings at once

The log of the USS Rodgers says **Friday, June 10**. Turn the page and it says **Saturday, June 10**. In the pressure archive, two sets of readings share exactly the same times.

A few pages earlier, the camera caught the same spread twice. There, all 24 pairs of readings match. On the pages dated June 10, every pair differs. Throwing away duplicate timestamps would cost us a day of weather.

A shore station points to June 11 for Saturday. The same test picked the archived date for only two of seven other pairs of days. We would keep both readings and flag them for review.

[Compare the ship’s barometer with a station on shore](https://astifer.github.io/historical-gales/pressure.html) · [Read the evidence](docs/pressure.md)

## Can a ship’s track give away a date shift?

We checked another whaler, the Oscar, against the marine archive ICOADS. At first, latitudes matched best on the same day. Then, for most entries, the next day’s latitude was closer.

The algorithm found the change using latitude alone. When we opened the log at that point, the Oscar was anchored off Maui.

We still don’t know which date to trust. We’re looking for a second account of the Oscar’s departure from Lahaina and plan to check another log from the voyage.

[Explore the maps, calendar and tables](https://astifer.github.io/historical-gales/)

## Evidence and code

<details>
<summary>Scanned logs and archive records</summary>

[The Roscoe’s log for 1864](reports/roscoe.csv) lists 38 headings with links to the scans and accounts of encounters with other ships.

On [October 4, 1837](https://archive.org/details/logbookofoscarba1836osca/page/n54/mode/1up), the Oscar’s coordinates match ICOADS on the same day. We found the position from [November 5](https://archive.org/details/logbookofoscarba1836osca/page/n56/mode/1up) under November 6, record `008XLS`. The dates were still a day apart [the following March](https://archive.org/details/logbookofoscarba1836osca/page/n70/mode/1up).

[Manuscript notes](docs/field-notes.md) · [Second Oscar log](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) · [Digitization history](docs/sources.md)

</details>

<details>
<summary>Calculations and checks on other voyages</summary>

For each WHOI entry, we compared latitude with ICOADS on the same day and the following day. The table shows median latitude differences in kilometers. We kept the original dates.

| Voyage segment | Dates | Same day | Next day |
|---|---:|---:|---:|
| Oscar, before the 1837 stop | 257 | 3.34 | 61.16 |
| Oscar, after the stop | 85 | 46.33 | 0.37 |
| Howard, 30 days after leaving Maui in fall 1839 | 22 | 57.27 | 0.37 |
| Howard, 30 days after leaving Maui in spring 1839 | 23 | 0.37 | 18.90 |

The algorithm placed the change on the Oscar between October 6 and 22. After the stop, shifting one day reduced the latitude difference on 77 of 85 dates. Before the stop, it increased the difference on 227 of 257 dates.

Including longitude, the median distance between positions after the stop fell from 116.31 to 49.76 km across 55 dates. The median angle between wind directions fell from 23° to 0.5° across 36 dates.

We held out one month at a time and searched the remaining months for a change. On the month we’d set aside, we compared a fixed offset for the whole voyage with a model that could change the offset once. We capped each day’s error at 100 km.

Only the Oscar benefited from a change. Mean error fell from 24.10 to 13.17 km. On the Howard it rose from 22.61 to 26.44 km. The models tied on the other eight series. This sample cannot tell us how common date errors are in NOAA records.

- [Methods](docs/method.md) and [40 observation gaps](reports/gaps.csv)
- [All measures](reports/cases.csv) and [paired entries](reports/observations.csv)
- Results [by voyage](reports/validation.csv) and [by month](reports/holdout.csv)

</details>

<details>
<summary>Run the analysis and check your own logs</summary>

You need Python 3.10 or later. Run these commands from the project root.

```sh
python3 -m historical_gales verify
python3 -m historical_gales build
python3 -m unittest discover -s tests -v
```

Open [docs/index.html](docs/index.html) in your local copy to explore the site. Run `make pages` to rebuild it after changing the data.

The [standalone article](reports/index.html) works offline with JavaScript disabled. It includes the chart, tables and eight CSV files. [Preview](docs/preview.png).

For a separate build, add `--out build/report` to `build`. You can also run `make test` and `make build`.

To check your own logs, supply [two CSV files](data/README.md) with matching voyage IDs.

```sh
python3 -m historical_gales audit data/whoi.csv data/icoads.csv --out build/audit
```

`audit` generates tables for your data. `build` creates the article for the examples in this repository. To install the `historical-gales` command, run `python3 -m pip install .` in a virtual environment. The package excludes the data.

[Analysis code](historical_gales/) · [Contribute a case](CONTRIBUTING.md) · [Design and licenses](DESIGN.md)

</details>

<details>
<summary>Other investigations and open questions</summary>

[The storm of August 22, 1864](docs/storm-1864.html). We found no one-day shift in the [Marco Polo observations](data/logbooks-1864.csv) for August 20–24. The evidence so far falls short of what we’d need to propose a tropical cyclone for HURDAT2.

[Corwin and Rodgers, 1881](docs/pressure.md). Across both voyages, 5,596 of 6,499 linked observations differ in date between ICOADS R3.0.0T and ISPD v4.7. The Old Weather team documented the problem in 2017. We checked the original pages, later ICOADS releases and other vessels.

We corrected our [July analysis](docs/logbook-dates.md) to compare both clocks in minutes. Of 1,326 observations with both dates in July, 522 moved by a day. Another 40 crossed into August. [Reproduce the annual comparison](scripts/pressure/). The [research archive](docs/logbook-dates.zip) includes scripts, pressure data, records from the Francis Allyn and SHA-256 checksums. Extract it separately and follow the enclosed README. You’ll need NumPy and pandas.

We’re still looking for the Maury abstract for the Oscar and the original Howard log. The shift on the Howard may cover only part of the voyage. We’ll choose a rule before testing new voyages and compare it with both models. We keep evidence for and against each dating.

</details>
