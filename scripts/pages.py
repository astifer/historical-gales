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
    "index": "История",
    "calendar": "Календарь",
    "map": "Маршруты",
    "storm": "Шторм",
    "tables": "Таблицы",
}
DATA = {
    "roscoe": "Календарь Roscoe",
    "observations": "Пары наблюдений",
    "cases": "Сравнение дат",
    "validation": "Проверка по рейсам",
    "holdout": "Проверка по месяцам",
    "breaks": "Смена датировки",
    "gaps": "Перерывы в записях",
    "screen": "Отбор рейсов",
    "logbooks-1864": "Шторм 1864 года",
    "chronology": "Рукопись Roscoe",
    "aowl_20250916": "Архив AOWL",
    "oscar_dates": "Рукопись Oscar",
    "whoi": "Наблюдения WHOI",
    "icoads": "Наблюдения ICOADS",
}


def datasets():
    # A plain JS data file also works when the reader double-clicks a local HTML file.
    tables = {}
    for name, title in DATA.items():
        file = name + ".csv"
        path = ROOT / "reports" / file
        if not path.exists():
            path = ROOT / "data" / file
        # Preserve the relative download URLs, but only publish the listed CSVs.
        shutil.copyfile(path, SITE / path.relative_to(ROOT))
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
<div class="actions"><a href="calendar.html">Сверить даты <span>→</span></a>
<a href="map.html">Открыть карту</a></div>
</div></section>""",
        1,
    )

    def add(section, html):
        nonlocal body
        at = body.index("<details", body.index('id="' + section + '"'))
        body = body[:at] + '<p class="more">' + html + "</p>\n" + body[at:]

    add("calendar", '<a href="calendar.html">Разобрать календарь Roscoe →</a>')
    add("oscar", '<a href="map.html">Сравнить позиции на карте →</a>')
    add("checks", '<a href="tables.html?set=validation">Проверить все рейсы →</a>')
    body = body.replace(
        "<details><summary>Скачать таблицы в CSV</summary>",
        '<p class="more"><a href="tables.html">Все таблицы и исходные данные →</a></p>\n'
        "<details><summary>Скачать таблицы в CSV</summary>",
    )
    body = re.sub(
        r'download="([a-z]+\.csv)" href="data:[^"]+"',
        r'download="\1" href="reports/\1"',
        body,
    )
    return (
        body
        + """
<section class="essay"><div class="eyebrow">Ещё одно расследование</div>
<h2>Был ли это глаз урагана?</h2>
<p>В августе 1864 года на двух китобоях записали штормовой ветер с противоположных сторон. А между ними на Marco Polo дважды отметили штиль.</p>
<p class="more"><a href="storm.html">Посмотреть, куда двигался шторм →</a></p>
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
    text = text.replace("<h2>Что видно на карте</h2>", "")
    legend = re.search("<p>Светлые стрелки.*?</p>", text)[0]
    text = text.replace(legend, "").replace(
        '<div class="weather">', '<div class="weather">' + legend
    )
    script = raw[raw.index("<script>") : raw.index("</script>") + 9]
    return (
        text
        + '<p class="more"><a href="tables.html?set=logbooks-1864">Наблюдения со сканами журналов →</a></p>'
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
        title = "Куда исчезло 31 июля?" if key == "index" else label
        page = f"""<!doctype html>
<!-- Generated by scripts/pages.py. Edit docs/web/ or historical_gales/web/. -->
<html lang="ru"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Historical Gales</title>
<meta name="description" content="Как мы нашли потерянные сутки в судовых журналах XIX века. Записи моряков, маршруты китобоев и карта шторма 1864 года.">
<meta property="og:image" content="{BASE}cover.png">
<link rel="stylesheet" href="web/style.css"><link rel="stylesheet" href="web/pages.css">
</head><body id="top" class="page-{key}">
{logo}<nav aria-label="Исследование">{''.join(menu)}</nav></div></header>
<main>{content}</main>
<footer><a href="https://github.com/astifer/historical-gales">GitHub ↗</a>
<a href="https://github.com/astifer/historical-gales/blob/main/docs/method.md">Методика ↗</a>
<a href="reports/index.html" download>Скачать статью</a><a href="#top">Наверх ↑</a></footer>
</body></html>
"""
        (SITE / (key + ".html")).write_text(page, encoding="utf-8")


if __name__ == "__main__":
    build()
