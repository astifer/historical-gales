"""Render the evidence directly into an offline, script-free article."""

import base64
import re
from html import escape
from pathlib import Path

from .validation import summarize

WEB = Path(__file__).parent / "web"


def number(value):
    return f"{value:.2f}".replace(".", ",")


def date_label(iso):
    return ".".join(iso.split("-")[::-1])


def row(*cells, outcome=""):
    start = f'<tr class="{outcome}">' if outcome else "<tr>"
    return start + "".join(f"<td>{escape(str(c))}</td>" for c in cells) + "</tr>"


def uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def comparisons(pre, post):
    # Use a shared scale so the four distances can be compared visually.
    scale = max(r[k] for r in (pre, post) for k in ("same", "plus"))
    for title, data in (("До стоянки", pre), ("После стоянки", post)):
        yield f'<div><h3>{title} <small>· {data["n"]} дат</small></h3>'
        for key, name in (("same", "Та же дата"), ("plus", "День спустя")):
            value = data[key]
            yield (
                f'<div class="bar {key}">{name}<span aria-hidden="true">'
                f'<i style="width:{100*value/scale:.3f}%"></i></span>'
                f"<b>{number(value)} км</b></div>"
            )
        yield "</div>"


def manuscript(oscar):
    # Manual readings and scan numbers are documented in docs/field-notes.md.
    readings = [
        ("1837-10-04", 54, 0, "21°19′ N, 153°09′ W"),
        ("1837-11-05", 56, 1, "34°26′ N, 141°24′ W"),
        ("1838-03-13", 70, 1, "4°57′ S, 133°46′ W"),
        ("1838-03-14", 70, 1, "6°02′ S, 135°13′ W"),
    ]
    matches = {r.log.day.isoformat(): r for r in oscar}
    for day, scan, offset, position in readings:
        obs = matches[day].archive[1 + offset]
        url = f"https://archive.org/details/logbookofoscarba1836osca/page/n{scan}/mode/1up"
        yield (
            f'<tr><td><a href="{url}">{date_label(day)} ↗</a></td>'
            f"<td>{position}</td><td>{obs.day:%d.%m.%Y}</td><td>{escape(obs.uid)}</td></tr>"
        )


def scan_link(url, title):
    if not url:
        return "—"
    if not url.startswith("https://archive.org/"):
        raise ValueError("Unexpected scan host")
    return f'<a href="{escape(url)}">{title} ↗</a>'


def roscoe(heads):
    readable = [r for r in heads if r["delta"] == 1 and r["ddmm"]]
    visit = next(r for r in heads if r["inferred"] == "1864-08-21")

    def hits(key):
        return sum(r[key] is not None and r[key] < 0.01 for r in readable)

    chronology = []
    for r in heads:
        written = scan_link(r["scan"], date_label(r["written"]))
        other = scan_link(r["other"], "Второй журнал")
        chronology.append(
            f'<tr><td>{written}</td><td>{date_label(r["inferred"])}</td><td>{other}</td></tr>'
        )
    return dict(
        readable=len(readable),
        anomalies=sum(r["delta"] != 0 for r in heads),
        hits=hits("written_error"),
        calendar_hits=hits("inferred_error"),
        visit_scan=escape(visit["scan"]),
        visit_other=escape(visit["other"]),
        chronology="".join(chronology),
    )


def render(out, summary, oscar, validation, windows, heads, cases):
    names = {
        (ship, start): ship.split()[0] + " · " + title.lower()
        for ship, title, start, end in cases
    }
    metrics = {
        "latitude": "Широта, км",
        "position": "Позиция, км",
        "direction": "Ветер, °",
    }
    results = {(s["voyage"], s["start"], s["metric"]): s for s in summary}
    ship = cases[0][0]
    pre = results[ship, "1836-10-01", "latitude"]
    post = results[ship, "1837-10-20", "latitude"]
    position = results[ship, "1837-10-20", "position"]
    wind = results[ship, "1837-10-20", "direction"]
    scores = list(summarize(validation))
    improved = [s for s in scores if s["fit"] < s["constant"]]
    header = roscoe(heads)
    if (
        [s["voyage"] for s in improved] != [ship]
        or header["hits"] != header["readable"]
        or header["calendar_hits"]
    ):
        raise ValueError("Updated data require a review of the article's conclusions")
    values = dict(
        **header,
        days=pre["n"] + post["n"],
        pre_n=pre["n"],
        post_n=post["n"],
        wins=post["better"],
        losses=pre["worse"],
        pre_same=number(pre["same"]),
        pre_plus=number(pre["plus"]),
        post_plus=number(post["plus"]),
        pos_n=position["n"],
        pos_same=number(position["same"]),
        pos_plus=number(position["plus"]),
        wind_same=number(wind["same"]).removesuffix(",00"),
        wind_plus=number(wind["plus"]).rstrip("0").rstrip(","),
        wind_n=wind["n"],
        wind_win=wind["better"],
        wind_loss=wind["worse"],
        wind_tie=wind["n"] - wind["better"] - wind["worse"],
        bars="".join(comparisons(pre, post)),
        records="".join(manuscript(oscar)),
        metrics="".join(
            row(
                names[s["voyage"], s["start"]],
                metrics[s["metric"]],
                s["n"],
                number(s["minus"]),
                number(s["same"]),
                number(s["plus"]),
            )
            for s in summary
        ),
        n_scores=len(scores),
        unchanged=sum(s["fit"] == s["constant"] for s in scores),
        scores="".join(
            row(s["voyage"], s["n"], number(s["constant"]), number(s["fit"]))
            for s in scores
        ),
        contrast="".join(
            row(
                s["voyage"].split()[0],
                number(s["constant"]) + " км",
                number(s["fit"]) + " км",
                outcome="better" if s["fit"] < s["constant"] else "worse",
            )
            for s in scores
            if s["fit"] != s["constant"]
        ),
        folds="".join(
            row(
                v["month"],
                v["n"],
                number(v["constant_loss"] / v["n"]),
                number(v["fit_loss"] / v["n"]),
                v["ambiguous"],
            )
            for v in validation
            if v["voyage"] == ship
        ),
        n_gaps=len(windows),
        gaps="".join(
            row(
                g["voyage"].split()[0],
                g["first"].strftime("%d.%m.%Y"),
                number(g["pre_same"]) + " / " + number(g["pre_plus"]),
                number(g["post_same"]) + " / " + number(g["post_plus"]),
            )
            for g in windows
        ),
        STYLE=(WEB / "style.css").read_text(encoding="utf-8"),
        OFL=(WEB / "OFL.txt").read_text(encoding="utf-8"),
        downloads="".join(
            f'<a download="{file}.csv" href="{uri(out/(file+".csv"),"text/csv")}">{label} ↓</a>'
            for file, label in [
                ("observations", "Пары записей"),
                ("cases", "Медианы"),
                ("breaks", "Границы сдвига"),
                ("validation", "Рейсы"),
                ("holdout", "Месяцы"),
                ("gaps", "Перерывы"),
                ("screen", "Отбор"),
                ("roscoe", "Журнал Roscoe"),
            ]
        ),
    )
    html = re.sub(
        r"{{(\w+)}}",
        lambda m: str(values[m[1]]),
        (WEB / "index.html").read_text(encoding="utf-8"),
    )
    for filename in ("gale.webp", "deck.webp", "cyrillic.woff2", "latin.woff2"):
        mime = "image/webp" if filename.endswith("webp") else "font/woff2"
        html = html.replace(f'url("{filename}")', f'url("{uri(WEB/filename,mime)}")')
    (out / "index.html").write_text(html, encoding="utf-8")
