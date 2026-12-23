# How to check another ship’s log

Suppose the coordinates match in a log and an archive, but the dates differ by a day. First check the ship’s identity. Two ships could share a name, and two databases could draw their coordinates from the same abstract.

## What to keep

Record the ship, captain, voyage and dates. Trace the source of each digital copy. Count two copies of the same abstract as one piece of evidence.

Keep the date as written in a separate field. Link to pages before, during and after the gap. Flag uncertain readings and note when the ship’s day may have started.

## Test your idea

Prepare [two tables](data/README.md) and run this command from the project root.

```sh
python3 -m historical_gales audit log.csv archive.csv --out build/candidate
```

Check `screen.csv` for matched voyages and `breaks.csv` for changes in offset. To find gaps, fill in `captain` in `archive.csv`. The program looks for gaps only between records with the same captain.

Find a stretch where the adjustment should fail. Give an alternative explanation and say what would disprove yours. Another ship’s account of an encounter or a port record can be especially useful for checking a date.

Keep the original dates intact. Check that the terms of use allow you to publish the data.

<details>
<summary>Update the sample and rebuild the report</summary>

If you change the reference files, explain the new checksums and update the tests.

```sh
make test build
```

The page in `reports` uses code from `historical_gales` and files from `data`. Edit the text and styles in `historical_gales/web`. The renderer in `historical_gales/article.py` inserts numbers, scan links and CSVs. The `build` command leaves `docs` untouched.

</details>

<details>
<summary>Check the page and refresh the screenshots</summary>

Browser checks require Node.js, Playwright and Chromium. If you installed the module separately, set `PLAYWRIGHT_PATH` to its location.

```sh
mkdir -p build
SCREENSHOTS=1 node tests/browser.cjs
```

The test opens the local HTML offline at widths of 1280, 390 and 320 pixels. Inspect the screenshots in `build` before copying them to `docs`. To skip screenshots, run `node tests/browser.cjs`.

</details>

## Update the site

`make pages` recomputes the reports and builds five pages in `docs/`. Double-click `docs/index.html` to open the site. You can move the whole `docs/` directory and browse it without a server.

- The home page comes from `reports/index.html`. Edit the text in `historical_gales/web/index.html`.
- The storm map and its article share a source file, `docs/storm-1864.html`.
- The calendar, tracks and tables use templates in `historical_gales/web/`. Page scripts, coastline data and `pages.css` live in `docs/web/`.
- During the build, `scripts/pages.py` copies shared styles, images and fonts to `docs/web/` and the downloadable article to `docs/reports/`. It uses the `DATA` list to copy CSVs into `docs/data/` and `docs/reports/` and build `docs/web/records.js`. When removing a table from the list, remove its public copy too.

Before release, run `node tests/pages.cjs`. This Playwright test serves local files under `/historical-gales/` and follows links between the map, tables and calendar. Run `node scripts/cover.cjs` to render the README banner from the site design.

For [GitHub Pages](https://github.com/astifer/historical-gales/settings/pages), select **Deploy from a branch**, branch `main`, directory `/docs`. The file `docs/.nojekyll` disables Jekyll processing. Only files under `docs/` appear on the site. The home page is [astifer.github.io/historical-gales/](https://astifer.github.io/historical-gales/).
