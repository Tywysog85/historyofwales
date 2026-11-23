#!/usr/bin/env python3
"""Weekly Monday search report, in plain words for Ifan.

Reads the numbers the PC fetches (notes/searchconsole-latest.json from job "search",
notes/goatcounter-latest.json from job "stats") and, if given, last week's saved copy of
the Search Console numbers, then writes a short Markdown report.

  python3 tools/search_report.py --out report.md [--prev last-week.json]

Standard library only. See SKILLS.md, "Weekly Monday search report".
"""
import argparse, datetime as dt, json, os

SITE = "https://historyofwales.cymru"
COUNTRY = {"gbr": "the UK", "usa": "the USA", "can": "Canada", "aus": "Australia", "irl": "Ireland",
           "deu": "Germany", "fra": "France", "nld": "the Netherlands", "bra": "Brazil", "ind": "India",
           "bgd": "Bangladesh", "nzl": "New Zealand", "arg": "Argentina", "esp": "Spain", "phl": "the Philippines"}


def load(path):
    if path and os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return None


def change(now, before):
    if not before:
        return "new this week" if now else "no change"
    pct = round((now - before) * 100 / before)
    if pct >= 200:
        return f"about {round(now / before)} times last week ({before:,})"
    if pct == 0:
        return "about the same as last week"
    return f"{'up' if pct > 0 else 'down'} {abs(pct)}% on last week ({before:,})"


def day(s):
    return dt.date.fromisoformat(s).strftime("%-d %b")


def link(page):
    slug = page.rstrip("/").rsplit("/", 1)[-1] or "home"
    name = slug.replace("-", " ").capitalize()
    if page.startswith("/cy/"):
        name += " (Welsh)"
    return f"[{name}]({SITE}{page})"


def n(k, word):
    return f"{k} {word}" if k == 1 else f"{k} {word}s"


def goat_weeks(g):
    days = [d for d in (g or {}).get("days", []) if d.get("day")]
    days.sort(key=lambda d: d["day"])
    if len(days) < 8:
        return None
    # The newest day is usually today and only part-counted, so leave it out.
    full = days[:-1]
    this = sum(d.get("visitors") or 0 for d in full[-7:])
    last = sum(d.get("visitors") or 0 for d in full[-14:-7])
    return this, last, full[-7]["day"], full[-1]["day"]


def report(sc, prev, goat):
    tw, lw = sc["this_week"], sc["last_week"]
    out = [f"# Weekly search report, {dt.date.today():%-d %B %Y}", ""]
    out.append(f"Google week: {day(tw['start'])} to {day(tw['end'])} (Google's numbers run about two days behind).")
    out.append("")
    out.append("## The headline")
    out.append(f"- **People who saw the site in Google:** {tw['impressions']:,}, {change(tw['impressions'], lw['impressions'])}.")
    out.append(f"- **People who clicked through:** {tw['clicks']:,}, {change(tw['clicks'], lw['clicks'])}.")
    out.append(f"- **Average place in the results:** {tw['avg_position']} (last week {lw['avg_position']}; lower is better, 1 to 10 is page one).")
    gw = goat_weeks(goat)
    if gw:
        this, last, a, b = gw
        out.append(f"- **Real readers on the site (GoatCounter, {day(a)} to {day(b)}):** {this:,}, {change(this, last)}.")
    out.append("")

    out.append("## What people searched for")
    for s in sc["searches"][:10]:
        c = f", {s['clicks']} clicked" if s["clicks"] else ""
        out.append(f"- \"{s['search']}\": seen {s['impressions']} times, place {s['position']}{c}")
    out.append("")

    out.append("## Pages Google showed most")
    for p in sc["pages"][:10]:
        c = f", {n(p['clicks'], 'click')}" if p["clicks"] else ""
        out.append(f"- {link(p['page'])}: seen {p['impressions']} times, place {p['position']}{c}")
    out.append("")

    if prev:
        before = {p["page"]: p for p in prev.get("pages", [])}
        moves = []
        for p in sc["pages"]:
            b = before.get(p["page"], {"impressions": 0})
            moves.append((p["impressions"] - b["impressions"], p["page"], b["impressions"], p["impressions"]))
        up = [m for m in sorted(moves, reverse=True) if m[0] > 0][:5]
        down_pages = [(p["impressions"], p["page"]) for p in prev.get("pages", [])]
        now = {p["page"]: p["impressions"] for p in sc["pages"]}
        down = sorted(((now.get(pg, 0) - i, pg, i, now.get(pg, 0)) for i, pg in down_pages))
        down = [m for m in down if m[0] < 0][:5]
        if up or down:
            out.append("## Biggest changes since last week")
            for d, pg, a, b in up:
                out.append(f"- Up: {link(pg)}, {a} to {b}")
            for d, pg, a, b in down:
                out.append(f"- Down: {link(pg)}, {a} to {b}")
            out.append("")

    # Pages that need a look: seen a lot but never clicked, or just off page one.
    noclick = [p for p in sc["pages"] if p["impressions"] >= 20 and p["clicks"] == 0][:6]
    near = [p for p in sc["pages"] if 10 < p["position"] <= 20 and p["impressions"] >= 15][:6]
    out.append("## Pages that need a look")
    if noclick:
        out.append("Seen often in Google but nobody clicked (the title or description shown in Google may need to be more inviting):")
        out += [f"- {link(p['page'])}: seen {p['impressions']} times, place {p['position']}" for p in noclick]
    if near:
        out.append("Just off the first page of Google (places 11 to 20), so a little more depth could lift them onto page one:")
        out += [f"- {link(p['page'])}: place {p['position']}, seen {p['impressions']} times" for p in near]
    if not noclick and not near:
        out.append("- Nothing stands out this week.")
    out.append("")

    out.append("## Where and how")
    cs = sc.get("countries", [])[:4]
    if cs:
        out.append("- Top countries: " + ", ".join(f"{COUNTRY.get(c['country'], c['country'].upper())} ({c['impressions']})" for c in cs) + ".")
    dv = {d["device"]: d for d in sc.get("devices", [])}
    if dv:
        out.append("- Devices: " + ", ".join(f"{k.title()} {v['impressions']} seen, {v['clicks']} clicks" for k, v in dv.items()) + ".")
    cy = [p for p in sc["pages"] if p["page"].startswith("/cy/")]
    if cy:
        out.append(f"- Welsh pages: {sum(p['impressions'] for p in cy):,} of the {tw['impressions']:,} times seen, {sum(p['clicks'] for p in cy)} clicks.")
    out.append("")

    out.append("## Suggestions")
    tips, used = [], set()
    nc = [p for p in noclick if p["position"] <= 10] or noclick
    if nc:
        used.add(nc[0]["page"])
        tips.append(f"Give {link(nc[0]['page'])} a clearer Google title and description, as it is seen {nc[0]['impressions']} times with no clicks.")
    nr = [p for p in near if p["page"] not in used]
    if nr:
        used.add(nr[0]["page"])
        tips.append(f"Add more depth to {link(nr[0]['page'])} (place {nr[0]['position']}) to push it onto page one.")
    slugs = " ".join(used).replace("-", " ")
    top = [s for s in sc["searches"] if s["position"] > 10 and s["search"] not in slugs][:1]
    if top:
        tips.append(f"Write more on \"{top[0]['search']}\": people search for it ({top[0]['impressions']} times) but the site sits at place {top[0]['position']}.")
    tips.append("Ask one Welsh history group, school or society a week to link to the site; links from other sites are what lifts it most.")
    out += [f"{i}. {t}" for i, t in enumerate(tips[:3], 1)]
    out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sc", default="notes/searchconsole-latest.json")
    ap.add_argument("--goat", default="notes/goatcounter-latest.json")
    ap.add_argument("--prev", help="last week's saved searchconsole JSON")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    text = report(load(a.sc), load(a.prev), load(a.goat))
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
