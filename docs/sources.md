# Which date should we trust for the Oscar?

The November entries give the Oscar’s coordinates but no observation hour. Could conversion from ship time to Greenwich time account for the extra day?

We tried two possible observation times at the ship’s longitude. Both morning and noon would fall on the same date in Greenwich. We don’t know when the crew actually took the readings.

<details>
<summary>November NOAA extract and an example calculation</summary>

The [November NOAA extract](https://www.ncei.noaa.gov/thredds/dodsC/international-comprehensive-ocean-atmosphere-dataset-icoads/monthly/ICOADS_R3.0.0_d183711_c20230502.nc.ascii?date,HR,lat,lon,ID,D,W,SLP,DCK,SID,UID) contains 24 OSCAR entries, November 1–23 and 30. All belong to US Maury, DCK 701, SID 69. All lack hour and pressure. The first row is UID 008XDT, date 18371101, 32.70° N, 144.82° W. Across these longitudes both 9 a.m. and noon local solar time would fall on the same calendar day at Greenwich. This is a sensitivity check. The actual hour is unknown.

</details>

## When did a new day start aboard ship?

At sea, a day could begin at noon. In the afternoon the crew would already write tomorrow’s date. By morning the ship and shore calendars would agree again.

Another possibility is a delayed date change after crossing the date line. To test that, we need to trace the Oscar’s earlier route.

<details>
<summary>What Joe Elms and KNMI meteorologists wrote</summary>

1. [Joe D. Elms, Digitizing U.S. Historical Marine Collections, §2.1](https://www.ncei.noaa.gov/sites/default/files/2025-08/Preparation%20on%20Historical%20Marine%20Data%20and%20Metadata.pdf#page=20) described a beta plan. The daily summary would use the temperature reading time, often 9 a.m., and wind from the last part of the day, 4 a.m. to noon. Elms explicitly discusses two ways to start the day. The paper cannot tell us how compilers reviewed dates for a particular voyage.
2. [KNMI, table 2](https://cdn.knmi.nl/knmi/pdf/bibliotheek/knmipubDIV/HISKLIM/HISKLIM_11.pdf#page=16) shows the nautical heading one day ahead of the civil date after noon. They agree in the morning and at noon. [§3.5](https://cdn.knmi.nl/knmi/pdf/bibliotheek/knmipubDIV/HISKLIM/HISKLIM_11.pdf#page=15) mentions historical delays in changing dates at 180°. Assessing that effect requires the voyage history before November.

</details>

## Why agreement between two databases falls short

The Maury section of AOWL took its coordinates from NOAA files. A wrong date there could pass into both databases. Even speed and course checks can miss such a mistake. Shift a whole segment and the path between consecutive points stays the same.

<details>
<summary>Coordinate sources and ICOADS fields</summary>

- [Whaling History on Maury data](https://whalinghistory.org/av/logs/maury/about/) explains that compilers added whale information to NOAA files containing coordinates and weather. Agreement on position dates traces the same record across collections. Independent calendar verification requires a different source.
- [IMMA1, pp. 48–49](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=48) specifies UTC date and hour fields. TI describes time precision. It cannot establish whether the original calendar date was right.
- The [DCK](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=63) and [SID](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=70) lists assign codes 701 and 69 to the US Maury Collection. The [TC flag](https://rainbow.ldeo.columbia.edu/~alexeyk/ICOADS/R3.0/docs/R3.0-imma1.pdf#page=75) for this collection indicates a track check by an external provider. A whole segment of shifted dates can preserve plausible speed and course.

</details>

## Where else can we check the date?

The New Bedford Whaling Museum holds a copy of another Oscar log. The catalog matches the port, captain and voyage years. We still need to compare the entries.

<details>
<summary>Museum catalog entry</summary>

[New Bedford Whaling Museum, KWM 585](https://newbedford.emuseum.com/objects/333165/photocopy-of-a-journal-of-the-oscar-ship-of-fairhaven-mas) describes a copy covering part of the voyage. The ship, Fairhaven port, Captain William Daggett and dates match AV11021. The description alone cannot confirm an event date.

</details>
