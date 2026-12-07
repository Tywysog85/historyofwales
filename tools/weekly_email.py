"""The weekly email, "This week in Welsh history", sent every Monday morning by .github/workflows/weekly-email.yml.

It hands the email to Brevo (brevo.com, free plan: 300 emails a day, no time limit) to send to everyone on the sign-up list.
It only sends when BREVO_API_KEY (a GitHub secret), BREVO_LIST_ID and BREVO_SENDER are set (see SKILLS.md, "The weekly
email"). Without them it writes the email to email-preview.html (open it in a browser) and stops:
    python3 build.py && python3 tools/weekly_email.py

It reads what build.py wrote (_site/onthisday.json, _site/whatsnew.json and _site/email/pics.json) and picks, for the
seven days ahead:
  * a story of the week (the best anniversary that has its own page, else one of the long reads in turn), with a big picture
  * the anniversaries day by day, a panel for each day: the first with a big picture, the others with a small one
  * anything added to the site in the last week, with pictures
  * a Welsh word of the week from src/cymraeg.py, with the red dragon, and the weekly quiz
Every entry has a link to its English page and its Welsh twin, and a Welsh line under its title.
The look (redesigned 16 November 2026 at Ifan's request, like a magazine): night blue panels, a gold issue band, the
colour of each age, Gloock for headings. The masthead is src/static/email/head.jpg (drawn by tools/email_header.py).
Pictures are JPEG copies the build makes (src/emailpics.py); dark mode is held with tiny panel pictures plus a one-colour gradient (see bg()).
Email programs ignore most modern CSS, so the layout is tables with the styles written on each element.
Preview it in a browser with the pictures from your own build:  PREVIEW_LOCAL=1 python3 tools/weekly_email.py 2026-11-23
"""
import datetime, html, json, os, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
import routes as R  # noqa: E402  (page addresses: src/routes.py)
SITE = os.environ.get("SITE_URL", "https://historyofwales.cymru/")
SITE_DIR = os.path.join(ROOT, "_site")
KIND_ORDER = {"ev": 0, "born": 1, "died": 1, "custom": 2, "feast": 3}
KIND_TAG = {"born": "Born", "died": "Died", "feast": "Feast day", "custom": "Tradition"}
# the colours and names of the twelve ages (COL and ERA in build.py, src/ages12.py)
ERA = dict(ancient="#d39a62", britons="#b5c46a", roman="#e58fb4", saints="#b9a0ea", kings="#e8c65a", medieval="#f26a62", glyndwr="#d98be0",
           tudor="#62c6c4", revival="#6cb6e8", industrial="#93a0e0", modern="#7cc495", today="#f59a4a")
ERA_NAME = {"ancient": "The Stone Age", "britons": "The Britons", "roman": "Roman Wales", "saints": "The Age of Saints",
            "kings": "The Age of Kings", "medieval": "The Age of Princes", "glyndwr": "Glyndŵr’s Wales", "tudor": "Tudor and Stuart Wales",
            "revival": "The Age of Revival", "industrial": "Industrial Wales", "modern": "Twentieth-Century Wales", "today": "Wales Today"}
NIGHT, PANEL, PANEL2, LINE = "#0b0f17", "#161c28", "#1f1a22", "#2b3344"
INK, SOFT, MUTED, GOLD, RED = "#f3efe6", "#cdd2dc", "#9aa2b2", "#e8c65a", "#e2453d"
SERIF = "Gloock,'Iowan Old Style','Palatino Linotype',Georgia,serif"
SANS = "Figtree,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono',Menlo,Consolas,monospace"
e = lambda s: html.escape(str(s), quote=True)
DAYS_CY = ("Dydd Llun", "Dydd Mawrth", "Dydd Mercher", "Dydd Iau", "Dydd Gwener", "Dydd Sadwrn", "Dydd Sul")
MONTHS_CY = ("Ionawr", "Chwefror", "Mawrth", "Ebrill", "Mai", "Mehefin", "Gorffennaf", "Awst", "Medi", "Hydref", "Tachwedd", "Rhagfyr")
KIND_CY = {"born": "Ganwyd", "died": "Bu farw", "feast": "Gŵyl", "custom": "Traddodiad"}
FIRST_ISSUE = datetime.date(2026, 11, 16)   # the first Monday the email went to the list: issue 1
# the great days of the Welsh year always lead the email when they fall in its week: (title in onthisday.json, page to show)
GREAT_DAYS = {"03-01": ("Saint David’s Day", "person-dewi-sant.html"), "09-16": ("Owain Glyndŵr Day", "person-owain-glyndwr.html"),
              "12-11": ("Death at Cilmeri", "person-llywelyn-ap-gruffudd.html", "Llywelyn, Our Last Prince"), "01-25": ("Saint Dwynwen’s Day", "legend-dwynwen.html")}

# Pictures. The build makes JPEG copies of the pictures the email needs (src/emailpics.py: email/p/*-t.jpg square,
# *-w.jpg wide, and email/pics.json saying which page has which picture). The email checks each copy is on the live
# site before using it, and otherwise falls back to the site's own WebP picture, so a test sent from a branch before
# the deploy still has every picture. PREVIEW_LOCAL=1 points every picture at the local _site folder instead, for a
# preview in a browser before anything is published.
LOCAL = os.environ.get("PREVIEW_LOCAL") == "1"
ASSET = ("file://" + SITE_DIR + "/") if LOCAL else SITE
try:
    PICS = json.load(open(os.path.join(SITE_DIR, "email", "pics.json"), encoding="utf-8"))
except (OSError, ValueError):
    PICS = {"page": {}, "jpg": {}}
_seen = {}


def on_site(rel):
    """Is this file on the live site (or, for a local preview, in _site)?"""
    if LOCAL:
        return os.path.exists(os.path.join(SITE_DIR, rel))
    if rel not in _seen:
        try:
            req = urllib.request.Request(SITE + rel, method="HEAD", headers={"User-Agent": "historyofwales-email"})
            with urllib.request.urlopen(req, timeout=15) as r:
                _seen[rel] = r.status == 200
        except Exception:
            _seen[rel] = False
    return _seen[rel]


def pic(rel, wide=False):
    """The address of a site picture for the email: its JPEG copy when there is one, else the picture itself."""
    if not rel or rel.startswith("i:"):
        return None
    if rel.startswith(("http:", "https:")):
        return rel
    jp = PICS["jpg"].get(rel)
    if jp and on_site(jp[1 if wide else 0]):
        return ASSET + jp[1 if wide else 0]
    if wide and rel.endswith("-s.webp") and on_site(rel[:-7] + ".webp"):
        return ASSET + rel[:-7] + ".webp"
    return ASSET + rel


def page_pic(link):
    """The picture of a page of the site (as email/pics.json has it), as a site path, or None."""
    return PICS["page"].get((link or "").split("#")[0])


def row_pic(r):
    """An On this day row's picture: its own, else the fitting background the site shows behind it, else its page's."""
    own = r[9] if len(r) > 9 and not str(r[9]).startswith("i:") else None
    return own or (r[10] if len(r) > 10 and r[10] else None) or page_pic(r[7]) or page_pic("onthisday.html")


def bg(colour, tile):
    """A panel colour that every dark mode leaves alone.
    16 Nov 2026: Outlook's phone app (Ifan's) repaints plain background colours in dark mode (night blue showed grey) and
    ignores CSS gradients, but never touches pictures, so panels got a tiny picture of their own colour.
    20 Nov 2026: the picture in the CSS turned panels WHITE in the Gmail phone app, so it was swapped for a gradient,
    which brought Outlook's grey back (7 Dec 2026, Ifan's phone). Both are kept now: the picture rides in the old HTML
    `background` attribute, which Outlook paints and a CSS background beats; the CSS gradient is what Gmail and browsers
    show. Never remove either."""
    return (f'bgcolor="{colour}" background="{ASSET}email/{tile}.png"',
            f"background-color:{colour};background-image:linear-gradient({colour},{colour})")


def page_of(link):
    """The page a link points at, without its #part, if it is a page of the site."""
    p = (link or "").split("#")[0]
    if not p.endswith(".html") or "/" in p or p in ("index.html", "404.html") or not os.path.exists(os.path.join(SITE_DIR, R.file_for(p))):
        return None
    return p


CARDS = (os.environ.get("CARDS_URL", "").strip() or "https://historyofwales-cards.pages.dev").rstrip("/") + "/"   # build.py, CARDS_URL


def card(p):
    return f"{CARDS}cards/{p[:-5]}.jpg"


def button(href, text, colour=RED, fg="#ffffff"):   # Welsh red, not gold (Ifan, 20 November 2026)
    return (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0"><tr><td bgcolor="{colour}" style="border-radius:99px;background-color:{colour}">'
            f'<a href="{e(href)}" style="display:inline-block;padding:13px 26px;font:700 15px/1 {SANS};color:{fg};text-decoration:none;border-radius:99px">{text}</a>'
            '</td></tr></table>')


def links(page, colour=GOLD):
    """The two links under an item: the English page and its Welsh twin."""
    en = SITE + (page or "onthisday.html")
    cy = SITE + "cy/" + (page or "onthisday.html").split("#")[0]
    label = "Open the page" if page else "On this day"
    return (f'<p style="margin:12px 0 0;font:700 14px/1.4 {SANS}">'
            f'<a href="{e(en)}" style="color:{colour};text-decoration:none;white-space:nowrap">{label}&nbsp;&rarr;</a>'
            f'<span style="color:{LINE}">&nbsp;&nbsp;|&nbsp;&nbsp;</span>'
            f'<a href="{e(cy)}" style="color:{MUTED};text-decoration:none;font-weight:400;white-space:nowrap" lang="cy">Yn Gymraeg&nbsp;&rarr;</a></p>')


def kicker(text, colour):
    return f'<p style="margin:0 0 8px;font:700 12px/1.4 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{colour}">{text}</p>'


def section(title_en, title_cy, colour=GOLD):
    return (f'<tr><td class="pad" style="padding:44px 28px 8px"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>'
            f'<td width="6" style="width:6px;background-color:{colour}" bgcolor="{colour}">&nbsp;</td>'
            f'<td style="padding-left:14px"><p style="margin:0;font:400 30px/1.1 {SERIF};color:{INK}">{title_en}</p>'
            f'<p style="margin:5px 0 0;font:400 italic 16px/1.3 {SANS};color:{MUTED}">{title_cy}</p></td></tr></table></td></tr>')


def wide_img(src, href, alt, radius="14px"):
    return (f'<a href="{e(href)}"><img src="{e(src)}" width="544" alt="{e(alt)}" '
            f'style="display:block;width:100%;max-width:544px;height:auto;border:0;border-radius:{radius};{bg(PANEL, "panel")[1]};color:{MUTED};font:400 14px {SANS}"></a>')


def thumb_img(src, href, alt, size=104):
    return (f'<a href="{e(href)}"><img src="{e(src)}" width="{size}" height="{size}" alt="{e(alt)}" '
            f'style="display:block;width:{size}px;height:{size}px;border:0;border-radius:10px;object-fit:cover;{bg(PANEL, "panel")[1]}"></a>')


def item_text(r, url, colour, big=False):
    """Year, kind, title, its Welsh title when different, the line, and the links."""
    tag = KIND_TAG.get(r[2])
    meta = " · ".join(x for x in ((str(r[1]) if r[1] is not None else ""), (tag or "")) if x)
    cy = r[4] if r[4] and r[4] != r[3] else ""
    tag_cy = KIND_CY.get(r[2], "")
    out = ""
    if meta:
        out += (f'<p style="margin:0 0 6px;font:700 12px/1.3 {MONO};letter-spacing:.06em;color:{colour}">{e(meta.upper())}'
                + (f'<span style="color:{MUTED};font-weight:400"> &nbsp;·&nbsp; {e(tag_cy.upper())}</span>' if tag_cy else "") + '</p>')
    out += (f'<p style="margin:0;font:400 {26 if big else 20}px/1.2 {SERIF};color:{INK}"><a href="{e(url)}" style="color:{INK};text-decoration:none">{e(r[3])}</a></p>')
    if cy:
        out += f'<p style="margin:4px 0 0;font:400 italic 14px/1.4 {SANS};color:{MUTED}" lang="cy">{e(cy)}</p>'
    out += f'<p style="margin:8px 0 0;font:400 {16 if big else 15}px/1.55 {SANS};color:{SOFT}">{e(r[5])}</p>'
    return out + links(r[7], colour)


def pick_story(week, days):
    """The anniversary whose share picture matches it best (a person for a birth or death, a long read or event page for an
    event), preferring births and events to deaths; else one of the long reads in turn."""
    best = None
    for i, (d, rows) in enumerate(days):
        for r in rows:
            great = GREAT_DAYS.get(r[0])
            p = page_of(great[1]) if great and great[0] == r[3] else page_of(r[7])
            if not p:
                continue
            if great and great[0] == r[3]:
                fit = -1
            elif p.startswith("person-"):
                fit = 0
            elif p.startswith(("story-", "event-")) and r[2] == "ev":
                fit = 1
            elif p.startswith(("legend-", "place-")):
                fit = 2
            else:
                continue
            score = (fit, r[2] == "died", r[1] is None, page_pic(p) is None, i)
            if best is None or score < best[0]:
                best = (score, d, r, p)
    if best:
        _, d, r, p = best
        tag = KIND_TAG.get(r[2])
        when = f"{d:%A} {d.day} {d:%B}" + (f" · {tag + ' ' if tag in ('Born', 'Died') else ''}{r[1]}" if r[1] is not None else "")
        great = GREAT_DAYS.get(r[0])
        title = great[2] if great and great[0] == r[3] and len(great) > 2 else r[3]
        return {"page": p, "kicker": f"{ERA_NAME.get(r[8], 'Welsh history')} · {when}", "colour": ERA.get(r[8], GOLD),
                "title": title, "cy": r[4] if r[4] != r[3] else "", "text": r[5], "row": r}
    stories = sorted(p for p in ("story-" + f for f in os.listdir(os.path.dirname(os.path.join(SITE_DIR, R.file_for("story-x.html")))) if f.endswith(".html") and f != "index.html") if page_of(p))
    if not stories:
        return None
    p = stories[week % len(stories)]
    src = open(os.path.join(SITE_DIR, R.file_for(p)), encoding="utf-8").read()
    grab = lambda name: (src.split(f'<meta property="og:{name}" content="', 1)[1].split('"', 1)[0] if f'og:{name}" content="' in src else "")
    title = html.unescape(grab("title")).split(" | ")[0].split(" · ")[0]
    return {"page": p, "kicker": "A long read for the week", "colour": GOLD, "title": title, "cy": "", "text": html.unescape(grab("description")), "row": None}


def word_of_week(week):
    try:
        import cymraeg as C
    except Exception:
        return None
    w = C.WORDS[week % len(C.WORDS)]
    return {"word": w[1], "say": w[2], "means": w[3], "cy": w[4], "en": w[5], "note": w[6], "link": w[8]}


def build(today):
    otd = json.load(open(os.path.join(SITE_DIR, "onthisday.json"), encoding="utf-8"))
    news = json.load(open(os.path.join(SITE_DIR, "whatsnew.json"), encoding="utf-8"))
    week = today.isocalendar()[1]
    days = []
    for k in range(7):
        d = today + datetime.timedelta(days=k)
        rows = sorted((r for r in otd if r[0] == d.strftime("%m-%d")), key=lambda r: (r[1] is None, KIND_ORDER.get(r[2], 1)))
        days.append((d, rows))
    story = pick_story(week, days)
    end = days[-1][0]
    span = f"{today.day}–{end.day} {end.strftime('%B')}" if today.month == end.month else f"{today.day} {today.strftime('%B')} – {end.day} {end.strftime('%B')}"
    span_cy = (f"{today.day}–{end.day} {MONTHS_CY[end.month - 1]}" if today.month == end.month
               else f"{today.day} {MONTHS_CY[today.month - 1]} – {end.day} {MONTHS_CY[end.month - 1]}")
    issue = max(1, (today - FIRST_ISSUE).days // 7 + 1)
    subject = f"This week in Welsh history: {span}"
    if story:
        subject += f" · {story['title']}"
    count = sum(min(3, len(rows)) for _, rows in days)
    preview = (f"{story['title']}, and {count} more days to remember in the week ahead." if story
               else "The anniversaries of the week ahead, and what is new on History of Wales.")
    night_attrs, night_style = bg(NIGHT, "night")

    out = []
    # the masthead (src/static/email/head.jpg, drawn by tools/email_header.py) and the issue line
    out.append(f'<tr><td style="padding:0"><a href="{SITE}"><img src="{ASSET}email/head.jpg?v=2" width="600" alt="This week in Welsh history · Yr wythnos hon yn hanes Cymru" '
               f'style="display:block;width:100%;max-width:600px;height:auto;border:0;{night_style};color:{INK};font:400 28px {SERIF}"></a></td></tr>')
    out.append(f'<tr><td style="padding:0;background-color:{RED};background-image:linear-gradient({RED},{RED})" bgcolor="{RED}"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>'
               f'<td class="pad" style="padding:11px 28px;font:700 13px/1.3 {MONO};letter-spacing:.05em;color:#ffffff">{e(span.upper())} {end.year}</td>'
               f'<td class="pad" align="right" style="padding:11px 28px;font:700 13px/1.3 {MONO};letter-spacing:.05em;color:#ffffff">ISSUE {issue} · RHIFYN {issue}</td></tr></table></td></tr>')
    out.append(f'<tr><td class="pad" style="padding:30px 28px 0">'
               f'<p style="margin:0;font:400 34px/1.1 {SERIF};color:{INK}">Bore da<span style="color:{RED}">!</span></p>'
               f'<p style="margin:12px 0 0;font:400 17px/1.6 {SANS};color:{SOFT}">Here is the week ahead in Welsh history: the kings, saints, poets and heroes whose days fall this week, and what is new on the site.</p>'
               f'<p style="margin:8px 0 0;font:400 italic 15px/1.55 {SANS};color:{MUTED}" lang="cy">Dyma’r wythnos i ddod yn hanes Cymru, {e(span_cy)}: y brenhinoedd, y seintiau, y beirdd a’r arwyr, a’r hyn sy’n newydd ar y wefan.</p></td></tr>')

    # story of the week: the cover
    if story:
        url = SITE + story["page"]
        rel = page_pic(story["page"]) or (row_pic(story["row"]) if story["row"] else None)
        img = pic(rel, wide=True) if rel else card(story["page"])
        inner = (f'<tr><td style="padding:0">{wide_img(img, url, story["title"], "18px 18px 0 0")}</td></tr>'
                 f'<tr><td style="padding:22px 24px 26px">{kicker(e(story["kicker"]), story["colour"])}'
                 f'<p style="margin:0;font:400 32px/1.12 {SERIF};color:{INK}"><a href="{e(url)}" style="color:{INK};text-decoration:none">{e(story["title"])}</a></p>'
                 + (f'<p style="margin:6px 0 0;font:400 italic 16px/1.4 {SANS};color:{MUTED}" lang="cy">{e(story["cy"])}</p>' if story["cy"] else "")
                 + f'<p style="margin:14px 0 22px;font:400 17px/1.6 {SANS};color:{SOFT}">{e(story["text"])}</p>{button(url, "Read the story &rarr;")}'
                 f'<p style="margin:14px 0 0;font:400 14px/1.4 {SANS}"><a href="{e(SITE + "cy/" + story["page"])}" style="color:{MUTED};text-decoration:none">Darllen y stori yn Gymraeg&nbsp;&rarr;</a></p></td></tr>')
        a, st = bg(PANEL, "panel")
        out.append(section("Story of the week", "Stori’r wythnos", story["colour"]))
        out.append(f'<tr><td class="pad" style="padding:16px 28px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {a} '
                   f'style="{st};border:1px solid {LINE};border-top:4px solid {story["colour"]};border-radius:18px">{inner}</table></td></tr>')

    # the week, day by day: a panel for each day, its first entry with a big picture, the others with a small one
    out.append(section("The week ahead", "Yr wythnos i ddod", RED))
    any_rows = False
    for d, rows in days:
        rows = [r for r in rows if not (story and story["row"] is r)][:3]
        if not rows:
            continue
        any_rows = True
        rows.sort(key=lambda r: (row_pic(r) is None, not r[7], r[2] != "ev"))   # the entry with its own picture leads
        colour = ERA.get(rows[0][8], GOLD)
        head = (f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>'
                f'<td valign="bottom" style="padding:0 0 14px"><p style="margin:0;font:700 13px/1 {SANS};letter-spacing:.16em;color:{colour}">{d.strftime("%A").upper()}</p>'
                f'<p style="margin:6px 0 0;font:400 italic 14px/1 {SANS};color:{MUTED}" lang="cy">{DAYS_CY[d.weekday()]} {d.day} {MONTHS_CY[d.month - 1]}</p></td>'
                f'<td align="right" valign="bottom" style="padding:0 0 10px;font:400 46px/1 {SERIF};color:{INK}">{d.day}'
                f'<span style="font:700 13px/1 {SANS};letter-spacing:.14em;color:{MUTED}">&nbsp;{d.strftime("%b").upper()}</span></td></tr></table>')
        body = ""
        for i, r in enumerate(rows):
            url = SITE + (r[7] or "onthisday.html")
            c = ERA.get(r[8], GOLD)
            rel = row_pic(r)
            if i == 0:
                body += (f'<tr><td style="padding:0 0 4px">' + (wide_img(pic(rel, wide=True), url, r[3]) if rel else "")
                         + f'<div style="height:16px;line-height:16px;font-size:0">&nbsp;</div>{item_text(r, url, c, big=True)}</td></tr>')
            else:
                img = (f'<td width="104" valign="top" style="width:104px;padding:0 16px 0 0">{thumb_img(pic(rel), url, r[3])}</td>') if rel else ""
                body += (f'<tr><td style="padding:20px 0 0"><div style="height:1px;line-height:1px;font-size:0;background-color:{LINE}">&nbsp;</div></td></tr>'
                         f'<tr><td style="padding:20px 0 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>{img}'
                         f'<td valign="top">{item_text(r, url, c)}</td></tr></table></td></tr>')
        inner = (f'{head}<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">{body}</table>')
        a, st = bg(PANEL, "panel")
        out.append(f'<tr><td class="pad" style="padding:16px 28px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {a} '
                   f'style="{st};border:1px solid {LINE};border-top:4px solid {colour};border-radius:18px"><tr><td class="ipad" style="padding:20px 22px 24px">{inner}</td></tr></table></td></tr>')
    if not any_rows:
        out.append(f'<tr><td class="pad" style="padding:14px 28px 0;font:400 16px/1.6 {SANS};color:{SOFT}">A quiet week in the calendar. '
                   f'<a href="{SITE}onthisday.html" style="color:{GOLD}">Browse every day of the year</a>.</td></tr>')
    out.append(f'<tr><td class="pad" style="padding:18px 28px 0"><a href="{SITE}onthisday.html" style="font:700 15px/1.4 {SANS};color:{GOLD};text-decoration:none">Every day of the year in Welsh history &rarr;</a></td></tr>')

    # new on the site: the newest with a big picture, the rest with small ones
    week_ago = (today - datetime.timedelta(days=7)).isoformat()
    fresh = [n for n in news if n[0] >= week_ago and "/" not in n[5]]   # a Monday line added after the send comes next week
    if fresh:
        out.append(section("New on the site", "Newydd ar y wefan", "#7cc495"))
        body = ""
        for i, (d, te, tc, se, sc, link) in enumerate(fresh[:5]):
            url = SITE + link
            rel = page_pic(link)
            src = pic(rel, wide=i == 0) if rel else (card(page_of(link)) if page_of(link) else None)
            short = se if len(se) < 170 else se[:se.rfind(" ", 0, 165)].rstrip(",;:") + "…"
            title = (f'<p style="margin:0;font:400 {24 if i == 0 else 19}px/1.22 {SERIF}"><a href="{e(url)}" style="color:{INK};text-decoration:none">{e(te)}</a></p>'
                     + (f'<p style="margin:4px 0 0;font:400 italic 14px/1.4 {SANS};color:{MUTED}" lang="cy">{e(tc)}</p>' if tc and tc != te else "")
                     + f'<p style="margin:8px 0 0;font:400 15px/1.55 {SANS};color:{SOFT}">{e(short)}</p>' + links(link, "#7cc495"))
            if i == 0:
                body += (f'<tr><td style="padding:0">' + (wide_img(src, url, te) if src else "") + f'<div style="height:16px;line-height:16px;font-size:0">&nbsp;</div>{title}</td></tr>')
            else:
                img = (f'<td width="104" valign="top" style="width:104px;padding:0 16px 0 0">{thumb_img(src, url, te)}</td>') if src else ""
                body += (f'<tr><td style="padding:20px 0 0"><div style="height:1px;line-height:1px;font-size:0;background-color:{LINE}">&nbsp;</div></td></tr>'
                         f'<tr><td style="padding:20px 0 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>{img}<td valign="top">{title}</td></tr></table></td></tr>')
        more = len(fresh) - 5
        a, st = bg(PANEL, "panel")
        out.append(f'<tr><td class="pad" style="padding:16px 28px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {a} '
                   f'style="{st};border:1px solid {LINE};border-top:4px solid #7cc495;border-radius:18px"><tr><td class="ipad" style="padding:22px 22px 24px">'
                   f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">{body}</table></td></tr></table></td></tr>')
        out.append(f'<tr><td class="pad" style="padding:18px 28px 0"><a href="{SITE}whatsnew.html" style="font:700 15px/1.4 {SANS};color:{GOLD};text-decoration:none">'
                   + (f"And {more} more new on the site &rarr;" if more > 0 else "Everything new on the site &rarr;") + '</a></td></tr>')

    # Welsh word of the week, with the red dragon
    w = word_of_week(week)
    if w:
        wurl = SITE + (w["link"] or "welsh.html")
        a, st = bg(PANEL2, "panel2")
        out.append(section("Welsh word of the week", "Gair Cymraeg yr wythnos", RED))
        out.append(f'<tr><td class="pad" style="padding:16px 28px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {a} '
                   f'style="{st};border:1px solid #3a2a30;border-top:4px solid {RED};border-radius:18px"><tr><td class="ipad" style="padding:22px 24px 26px">'
                   f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%"><tr>'
                   f'<td valign="top"><p style="margin:0;font:400 46px/1.05 {SERIF};color:{INK}" lang="cy">{e(w["word"])}</p>'
                   f'<p style="margin:8px 0 0;font:400 15px/1.5 {SANS};color:{SOFT}">say <b style="color:{GOLD};font:700 14px {MONO}">{e(w["say"])}</b><br>{e(w["means"])}</p></td>'
                   f'<td width="150" align="right" valign="top" style="width:150px"><a href="{e(wurl)}"><img src="{ASSET}email/dragon.png" width="150" alt="Y Ddraig Goch" '
                   f'style="display:block;width:150px;height:auto;border:0"></a></td></tr></table>'
                   f'<p style="margin:18px 0 4px;font:400 italic 19px/1.45 {SERIF};color:{INK}" lang="cy">“{e(w["cy"])}”</p>'
                   f'<p style="margin:0 0 14px;font:400 14px/1.5 {SANS};color:{MUTED}">{e(w["en"])}</p>'
                   f'<p style="margin:0 0 16px;font:400 15px/1.6 {SANS};color:{SOFT}">{e(w["note"])}</p>'
                   f'<a href="{SITE}welsh.html" style="font:700 15px/1.4 {SANS};color:{GOLD};text-decoration:none">Learn a Welsh word every day &rarr;</a></td></tr></table></td></tr>')

    # the weekly quiz: a taste of this week's first question, and last week's top three from the leaderboard
    out.append(quiz_block(today))

    # sign-off and footer
    out.append(f'<tr><td class="pad" style="padding:48px 28px 0"><p style="margin:0;font:400 48px/1 {SERIF};color:{INK}">Diolch<span style="color:{RED}">.</span></p>'
               f'<p style="margin:12px 0 0;font:400 16px/1.6 {SANS};color:{SOFT}">Thank you for reading. Wales is a small country with a long memory; this is a way in. '
               f'If a friend would enjoy this, send it on: they can sign up at <a href="{SITE}" style="color:{GOLD}">historyofwales.cymru</a>.</p>'
               f'<p style="margin:8px 0 0;font:400 italic 15px/1.6 {SANS};color:{MUTED}" lang="cy">Diolch am ddarllen. Hwyl fawr tan ddydd Llun nesaf.</p></td></tr>')
    out.append(f'<tr><td class="pad" style="padding:34px 28px 36px"><div style="height:1px;line-height:1px;background-color:{LINE};font-size:0">&nbsp;</div>'
               f'<p style="margin:18px 0 0;font:400 12px/1.6 {SANS};color:#8a91a1">History of Wales · Hanes Cymru · <a href="{SITE}" style="color:#8a91a1">historyofwales.cymru</a><br>'
               'You are getting this because you signed up on the website. Pictures: Wikimedia Commons and others, credited on each page. '
               '<a href="{{ mirror }}" style="color:#8a91a1">View in your browser</a> · <a href="{{ mirror }}" style="color:#8a91a1">Gweld yn eich porwr</a></p>'
               # the way out: plain to see, in both languages, at the foot of every email (Brevo also adds a one-click
               # List-Unsubscribe header itself, so mail apps show their own Unsubscribe button)
               f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-top:18px;border:1px solid {LINE};border-radius:10px"><tr>'
               f'<td style="padding:14px 18px;font:400 14px/1.6 {SANS};color:{MUTED}">'
               f'No longer want these emails? <a href="{{{{ unsubscribe }}}}" style="color:{GOLD};font-weight:700;text-decoration:underline">Unsubscribe</a>, one click and you are off the list.<br>'
               f'Dim eisiau&rsquo;r e-byst hyn mwyach? <a href="{{{{ unsubscribe }}}}" style="color:{GOLD};font-weight:700;text-decoration:underline">Dad-danysgrifio</a>, un clic ac rydych chi oddi ar y rhestr.'
               '</td></tr></table></td></tr>')

    body = R.rewrite_text("".join(out), None, SITE)   # old page names -> the new addresses
    doc = f'''<!doctype html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="dark">
<meta name="supported-color-schemes" content="dark">
<title>{e(subject)}</title>
<link href="https://fonts.googleapis.com/css2?family=Figtree:ital,wght@0,400;0,700;1,400&family=Gloock&display=swap" rel="stylesheet">
<style>
  :root {{ color-scheme: dark; supported-color-schemes: dark; }}
  body {{ margin:0; padding:0; background-color:{NIGHT}; }}
  a {{ color:{GOLD}; }}
  @media (max-width:620px) {{
    .outer {{ padding:0 !important; }}
    .shell {{ border-radius:0 !important; border-left:0 !important; border-right:0 !important; }}
    .pad {{ padding-left:14px !important; padding-right:14px !important; }}
    .ipad {{ padding-left:16px !important; padding-right:16px !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;{night_style}" {night_attrs}>
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:{NIGHT}">{e(preview)}&#8199;&#65279;&#847;&#8199;&#65279;&#847;&#8199;&#65279;&#847;&#8199;&#65279;&#847;</div>
<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {night_attrs} style="{night_style}"><tr><td class="outer" align="center" style="padding:16px 8px 24px">
<!--[if mso]><table role="presentation" width="600" cellpadding="0" cellspacing="0" border="0"><tr><td><![endif]-->
<table role="presentation" class="shell" cellpadding="0" cellspacing="0" border="0" width="600" {night_attrs} style="width:100%;max-width:600px;{night_style};border:1px solid {LINE};border-radius:20px;overflow:hidden">
{body}
</table>
<!--[if mso]></td></tr></table><![endif]-->
</td></tr></table>
</body>
</html>'''
    return subject, preview, doc


def quiz_block(today):
    """This week's quiz (src/quiz_weeks.json), with last week's champions when the leaderboard is up."""
    wk = (today - datetime.timedelta(days=today.weekday())).isoformat()
    try:
        weeks = json.load(open(os.path.join(ROOT, "src", "quiz_weeks.json"), encoding="utf-8"))
    except (OSError, ValueError):
        weeks = {}
    w = weeks.get(wk)
    champs = []
    lb = os.environ.get("LEADERBOARD_URL", "").rstrip("/")
    try:
        if not lb:   # the address the live site uses (deploy.yml finds it)
            with urllib.request.urlopen(SITE + "quiz/index.json", timeout=20) as r:
                lb = (json.loads(r.read().decode()).get("lb") or "").rstrip("/")
        if lb and w:
            with urllib.request.urlopen(urllib.request.Request(f"{lb}/board?week={wk}", headers={"User-Agent": "historyofwales-email"}), timeout=20) as r:
                champs = json.loads(r.read().decode()).get("last") or []
    except Exception as err:   # no leaderboard yet, or it could not be reached: the email goes without it
        print("Leaderboard not read:", err)
    url = SITE + "weekly-quiz.html"
    teaser = ""
    if w:
        q = w["qs"][0]
        line = (q.get("t") or q["h"])[0]
        teaser = (f'<p style="margin:0 0 6px;font:700 12px/1.4 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{GOLD}">Question 1 · Cwestiwn 1</p>'
                  f'<p style="margin:0 0 20px;font:400 22px/1.3 {SERIF};color:{INK}">{e(q["h"][0])}' + (f'<br><span style="color:{MUTED};font-size:17px" lang="cy">{e(line)}</span>' if q.get("t") else "") + '</p>')
    rows = ""
    for i, (nick, score, secs) in enumerate(champs[:3]):
        rows += (f'<tr><td width="34" style="width:34px;padding:6px 0;font:400 18px/1 {SANS}">{["&#129351;", "&#129352;", "&#129353;"][i]}</td>'
                 f'<td style="padding:6px 0;font:700 16px/1.3 {SANS};color:{INK}">{e(nick)}</td>'
                 f'<td align="right" style="padding:6px 0;font:400 14px/1 {MONO};color:{MUTED}">{score}/10 &middot; {secs // 60}:{secs % 60:02d}</td></tr>')
    champ_html = (f'<p style="margin:22px 0 6px;font:700 12px/1.4 {SANS};letter-spacing:.12em;text-transform:uppercase;color:{MUTED}">Last week’s champions · Pencampwyr</p>'
                  f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%">{rows}</table>') if rows else ""
    num = f" · week {w['n']}" if w else ""
    rel = page_pic("weekly-quiz.html")
    img = f'<tr><td style="padding:0">{wide_img(pic(rel, wide=True), url, "The weekly quiz", "18px 18px 0 0")}</td></tr>' if rel else ""
    a, st = bg(PANEL, "panel")
    return (section("The weekly quiz" + num, "Cwis yr wythnos", "#b9a0ea")
            + f'<tr><td class="pad" style="padding:16px 28px 0"><table role="presentation" cellpadding="0" cellspacing="0" border="0" width="100%" {a} '
              f'style="{st};border:1px solid {LINE};border-top:4px solid #b9a0ea;border-radius:18px">{img}'
              f'<tr><td class="ipad" style="padding:22px 24px 26px"><p style="margin:0 0 18px;font:400 16px/1.6 {SANS};color:{SOFT}">Ten new questions are out, three of them on the anniversaries in this email. One go each, and a leaderboard to climb.</p>'
              f'{teaser}{button(url, "Take this week’s quiz &rarr;", RED, "#ffffff")}{champ_html}'
              f'<p style="margin:20px 0 0;font:400 15px/1.5 {SANS};color:{SOFT}">And every morning, a new <a href="{SITE}daily.html" style="color:{GOLD}">daily challenge</a>.</p></td></tr></table></td></tr>')


def api(path, body, key, method="POST"):
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request("https://api.brevo.com/v3" + path, data=data, method=method,
                                 headers={"api-key": key, "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        txt = r.read().decode()
        return json.loads(txt) if txt.strip() else {}


def main():
    today = datetime.datetime.now(datetime.timezone.utc).date()
    if len(sys.argv) > 1 and sys.argv[1][:4].isdigit():      # preview another week: python3 tools/weekly_email.py 2026-11-16
        today = datetime.date.fromisoformat(sys.argv[1])
    subject, preview, doc = build(today)
    key, lst, sender = (os.environ.get(k, "").strip() for k in ("BREVO_API_KEY", "BREVO_LIST_ID", "BREVO_SENDER"))
    test_to = os.environ.get("TEST_TO", "").strip().lower()   # the workflow's "Send a test" box: one address, never the list (Brevo keeps contacts in small letters and refuses a test to an address with capitals)
    if not (key and lst and sender):
        out = os.path.join(ROOT, "email-preview.html")
        open(out, "w", encoding="utf-8").write(doc)
        print(subject, f"\n{len(doc) // 1024} KB, written to {out}")
        print("BREVO_API_KEY, BREVO_LIST_ID and BREVO_SENDER are not all set, so nothing was sent.")
        return
    if test_to:
        # a test copy goes only to test_to, then the draft is deleted so it can never be sent to the list.
        # Brevo only sends tests to addresses that are already contacts in Brevo (on any list).
        made = None
        try:
            made = api("/emailCampaigns", {"name": "TEST " + subject, "subject": "[Test] " + subject,
                                           "sender": {"name": "History of Wales", "email": sender}, "htmlContent": doc,
                                           "previewText": preview}, key)
            api(f"/emailCampaigns/{made['id']}/sendTest", {"emailTo": [test_to]}, key)
            print("Brevo sent a test copy to", test_to)
        except urllib.error.HTTPError as err:
            print("Brevo refused the test:", err.code, err.read().decode()[:500])
            sys.exit(1)
        finally:
            if made:
                api(f"/emailCampaigns/{made['id']}", None, key, method="DELETE")
        return
    try:
        made = api("/emailCampaigns", {"name": subject, "subject": subject, "sender": {"name": "History of Wales", "email": sender},
                                       "htmlContent": doc, "recipients": {"listIds": [int(lst)]}, "previewText": preview}, key)
        api(f"/emailCampaigns/{made['id']}/sendNow", {}, key)
        print("Brevo is sending:", subject)
    except urllib.error.HTTPError as err:
        print("Brevo refused the email:", err.code, err.read().decode()[:500])
        sys.exit(1)


if __name__ == "__main__":
    main()
