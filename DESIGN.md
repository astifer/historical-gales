# Designing Historical Gales

We open with a short story. People on the Roscoe and the Sarah described the same visit under different dates. Readers can see both accounts side by side and check them against the calendar.

Then we show how we tested the idea. For the Oscar, we compare two stretches of the voyage on a common scale. For the Howard, we explain where the same approach failed. Scans, tables and calculations expand beneath the finding they support.

## Cover

On wide screens the ship sits to the right of the text. On phones it sits above the headline. We generated the illustration of a ship in a storm. It tells us nothing about the appearance of the Roscoe or the weather that day.

<details>
<summary>Inspiration for the lighting, compass rose and crossed sabers</summary>

- [Ivan Aivazovsky, Storm at Sea on a Moonlit Night](https://commons.wikimedia.org/wiki/File:Storm_at_Sea_on_a_Moonlit_Night_(Aivazovsky).jpg). The cover borrows the transition from inky shadows to cold light on the wave crests.
- [Library of Congress portolan charts](https://guides.loc.gov/nautical-charts/portolan-charts) inspired the compass rose, fine lines and scale markings.
- [The Art of Piracy](https://www.seaofthieves.com/news/presenting-the-art-of-piracy). Brass details and a pair of crossed sabers in the divider hint at adventure. We drew the compass and sabers in SVG for this page.

</details>

## Type and charts

We set headings in Kurale and body text in Georgia. Captions and tables use the system font. Each colored bar has a number and a label. We show the original date first, followed by the shifted date.

<details>
<summary>Fonts, wood texture and licenses</summary>

- [Poly Haven, Weathered Planks](https://polyhaven.com/a/weathered_planks), [CC0](https://polyhaven.com/license). We saved the 1K color map as deck.webp. The grain shows most clearly in the navigation bar and behind the chart.
- [Kurale](https://fonts.google.com/specimen/Kurale) for headings, weight 400, with Latin and Cyrillic subsets. Local WOFF2 files from [Fontsource](https://fontsource.org/fonts/kurale). The standalone HTML includes the [SIL Open Font License](historical_gales/web/OFL.txt).

</details>

<details>
<summary>Page and label colors</summary>

| Role | Color |
|---|---|
| Night sea | `#04111e` |
| Light text | `#d8e3e9` |
| Headings | `#fff1d7` |
| Brass and highlighted findings | `#ebc17d` |
| Original date | `#f5ae67` |
| Shifted date | `#76dedb` |

CSS sets the colors. We keep textures clear of chart marks.

</details>

## After the build

`make build` produces a single file, `reports/index.html`. Open it offline and check the fonts, cover and tables. [Capture screenshots at different widths](CONTRIBUTING.md).

## Track map

The coastline comes from [Natural Earth, Land 1:50m](https://www.naturalearthdata.com/downloads/50m-physical-vectors/50m-land/), in the public domain. The file `docs/web/land.js` stores polygon rings from [ne_50m_land.geojson](https://github.com/nvkelso/natural-earth-vector/blob/master/geojson/ne_50m_land.geojson) with coordinates rounded to 0.001°.

The map uses linear longitude and latitude scales. A thin line connects consecutive days for the same ship in ICOADS. Highlighted points show the logged position and two archive positions. We use great-circle distances because the projection distorts scale.
