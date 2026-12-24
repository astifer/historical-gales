"""Generate the static GitHub Pages entry points. Run after the research build."""

import csv
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "docs"
WEB = SITE / "web"
SOURCE = ROOT / "historical_gales" / "web"
ASSETS = ("style.css", "gale.webp", "deck.webp", "latin.woff2", "cyrillic.woff2", "OFL.txt")
BASE = "https://astifer.github.io/historical-gales/"
NAV = {
    "index": "Story",
    "calendar": "Calendar",
    "map": "Tracks",
    "pressure": "Pressure",
    "storm": "Storm",
    "tables": "Tables",
}
DATA = {
    "roscoe": "Roscoe’s calendar",
    "observations": "Paired observations",
    "cases": "Date comparisons",
    "validation": "Voyage validation",
    "holdout": "Monthly validation",
    "breaks": "Date shifts",
    "gaps": "Observation gaps",
    "screen": "Voyage screening",
    "shore_controls": "Can pressure recover a date?",
    "shore_windows": "June station comparisons",
    "collision_audit": "Repeated UTC times",
    "manuscript_links": "Pressure readings from scans",
    "rodgers": "Rodgers and the shore station",
    "pressure_links": "1881 archive links",
    "pressure_check": "1881 pressure checks",
    "logbooks-1864": "The 1864 storm",
    "chronology": "Roscoe manuscript",
    "aowl_20250916": "AOWL archive",
    "oscar_dates": "Oscar manuscript",
    "whoi": "WHOI observations",
    "icoads": "ICOADS observations",
}


def datasets():
    # A plain JS data file also works when the reader double-clicks a local HTML file.
    tables = {}
    for name, title in DATA.items():
        file = name + ".csv"
        path = ROOT / "reports" / file
        if not path.exists():
            path = ROOT / "data" / file
        if name in {"collision_audit", "manuscript_links"}:
            path = ROOT / "scripts" / "pressure" / "manuscripts" / file
        # Preserve the relative download URLs, but only publish the listed CSVs.
        destination = SITE / path.relative_to(ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, destination)
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = csv.reader(f)
            tables[name] = dict(
                title=title,
                file=path.relative_to(ROOT).as_posix(),
                fields=next(rows),
                rows=list(rows),
            )
    return (
        "const catalog = "
        + json.dumps(tables, ensure_ascii=False, separators=(",", ":"))
        + ";\n"
    )


def home(article):
    body = article.split("<main>", 1)[1].split("</main>", 1)[0]
    body = body.replace(
        "</div></section>",
        """
<div class="actions"><a href="calendar.html">Compare dates <span>→</span></a>
<a href="map.html">Open map</a></div>
</div></section>""",
        1,
    )

    def add(section, html):
        nonlocal body
        at = body.index("<details", body.index('id="' + section + '"'))
        body = body[:at] + '<p class="more">' + html + "</p>\n" + body[at:]

    add("sources", '<a href="pressure.html">Compare the two days with a station on shore →</a>')
    add("calendar", '<a href="calendar.html">Explore Roscoe’s calendar →</a>')
    add("oscar", '<a href="map.html">Compare positions on the map →</a>')
    add("checks", '<a href="tables.html?set=validation">Check all voyages →</a>')
    body = body.replace(
        "<details><summary>Download the CSV tables</summary>",
        '<p class="more"><a href="tables.html">All tables and source data →</a></p>\n'
        "<details><summary>Download the CSV tables</summary>",
    )
    body = re.sub(
        r'download="([a-z]+\.csv)" href="data:[^"]+"',
        r'download="\1" href="reports/\1"',
        body,
    )
    return (
        body
        + """
<section class="essay"><div class="eyebrow">Another investigation</div>
<h2>Was it the eye of a hurricane?</h2>
<p>In August 1864, two whalers reported gale winds from opposite directions. Between them, the Marco Polo recorded two spells of calm.</p>
<p class="more"><a href="storm.html">Follow the storm →</a></p>
</section>"""
    )


def storm():
    # Keep the map, observations and analysis in one place with the offline version.
    raw = (SITE / "storm-1864.html").read_text(encoding="utf-8")
    text = raw[raw.index("<header>") : raw.index("<script>")]
    text = text.replace("<header>", '<article class="storm-lead">').replace(
        "</header>", "</article>"
    )
    text = text.replace("<footer>", "<article>").replace("</footer>", "</article>")
    text = text.replace('class="label"', 'class="eyebrow"').replace(
        'class="bar"', 'class="time-controls"'
    )
    start = text.index("<figure>")
    end = text.index("</figure>") + len("</figure>")
    figure = (
        text[start:end]
        .replace("<figure>", '<div class="weather">')
        .replace("</figure>", "</div>")
        .replace("figcaption", "p")
    )
    text = text[:start] + text[end:]
    at = text.index("</article>")
    text = text[:at] + figure + text[at:]
    text = text.replace("<h2>Reading the map</h2>", "")
    legend = re.search("<p>Light arrows.*?</p>", text)[0]
    text = text.replace(legend, "").replace(
        '<div class="weather">', '<div class="weather">' + legend
    )
    script = raw[raw.index("<script>") : raw.index("</script>") + 9]
    return (
        text
        + '<p class="more"><a href="tables.html?set=logbooks-1864">Observations and logbook scans →</a></p>'
        + script
    )


def build():
    for directory in (WEB, SITE / "data", SITE / "reports"):
        directory.mkdir(parents=True, exist_ok=True)
    for asset in ASSETS:
        shutil.copyfile(SOURCE / asset, WEB / asset)
    offline = SITE / "reports/index.html"
    shutil.copyfile(ROOT / "reports/index.html", offline)
    article = offline.read_text(encoding="utf-8")
    logo = article[article.index('<svg width="0"') : article.index("<nav ")].replace(
        'href="#top"', 'href="index.html"'
    )
    (WEB / "records.js").write_text(datasets(), encoding="utf-8")
    for key, label in NAV.items():
        menu = []
        for target, text in NAV.items():
            active = ' aria-current="page"' if target == key else ""
            menu.append(f'<a href="{target}.html"{active}>{text}</a>')
        if key == "index":
            content = home(article)
        elif key == "storm":
            content = storm()
        else:
            content = (SOURCE / (key + ".html")).read_text(encoding="utf-8")
            content += '<script src="web/records.js"></script><script src="web/shared.js"></script>'
            content += f'<script src="web/{key}.js"></script>'
        title = "Where did July 31 go?" if key == "index" else label
        description = ("Two pages dated June 10 in the log of USS Rodgers. Compare the ship’s barometer with a shore station and follow a correction through ICOADS and ISPD."
                       if key == "pressure" else "How we tracked down a missing day in 19th-century logbooks. Explore the sailors’ accounts, whaling routes and a map of the 1864 storm.")
        page = f"""<!doctype html>
<!-- Generated by scripts/pages.py. Edit docs/web/ or historical_gales/web/. -->
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Historical Gales</title>
<meta name="description" content="{description}">
<meta property="og:image" content="{BASE}cover.png">
<link rel="stylesheet" href="web/style.css"><link rel="stylesheet" href="web/pages.css">
</head><body id="top" class="page-{key}">
{logo}<nav aria-label="Research">{''.join(menu)}</nav></div></header>
<main>{content}</main>
<footer><a href="https://github.com/astifer/historical-gales">GitHub ↗</a>
<a href="https://github.com/astifer/historical-gales/blob/main/docs/method.md">Methods ↗</a>
<a href="reports/index.html" download>Download article</a><a href="#top">Back to top ↑</a></footer>
</body></html>
"""
        (SITE / (key + ".html")).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
