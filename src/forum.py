"""The forum page forum.html (/en/forum, /cy/forum) and the YesCymru News headlines.

The forum runs on the free Cloudflare Worker that keeps the quiz leaderboard (worker/src/forum.js). Its address comes
from FORUM_URL (or, failing that, the leaderboard's LEADERBOARD_URL); without one the page says the forum cannot be reached.
Every message waits until Ifan has read it on the moderation page (SKILLS.md, "The forum").

YesCymru News (moved off the forum, Ifan 1 Dec 2026): the six newest on the What's New page, the three newest at the
foot of the Senedd and devolution pages (NEWS_PAGES). Headlines only, each linking to the story on yes.cymru, nothing of the stories copied. They come from
YesCymru's public news feed (https://www.yes.cymru/latest.rss) when the site is built, and from the last saved copy
(src/yescymru_news.json) when the feed cannot be reached. Headlines that call the Cymry "Celtic" are left out (EDITORIAL.md).
"""
import datetime
import html
import json
import os
import re
import urllib.request

g = {}
HERE = os.path.dirname(os.path.abspath(__file__))
FEEDS = {"en": "https://www.yes.cymru/latest.rss", "cy": "https://cy.yes.cymru/latest.rss"}   # YesCymru's own feeds, English and Cymraeg
SAVED = os.path.join(HERE, "yescymru_news.json")
# YesCymru agreed to their headlines on the site (Bronwen, YesCymru, 1 Dec 2026); YESCYMRU_NEWS=0 hides the block
NEWS_ON = os.environ.get("YESCYMRU_NEWS", "1") != "0"
_CELT = re.compile(r"celt|gelt|ngelt|chelt", re.I)   # headlines calling the Cymry Celtic are left out (EDITORIAL.md)

CATS = [("ask", "Ask a History Question", "Gofyn Cwestiwn Hanes", "Something you have always wondered about the past of Wales, from the Britons to the miners."),
        ("family", "Family and Local History", "Hanes Teulu a Hanes Lleol", "Your Welsh family, your village, your chapel, the old names of your fields."),
        ("places", "Places to Visit", "Lleoedd i Ymweld â Nhw", "Castles, courts, hillforts and churches: where to go, and what you found there."),
        ("cymraeg", "Learning Cymraeg", "Dysgu Cymraeg", "Help and company for anyone learning the oldest living language of Britain."),
        ("site", "Ideas for the Site", "Syniadau i’r Wefan", "What you would like to read here next, and anything I have got wrong.")]
CATS_CY = ["Gofyn rhywbeth rydych wedi meddwl amdano erioed am orffennol Cymru, o’r Brythoniaid i’r glowyr.",
           "Eich teulu Cymreig, eich pentref, eich capel, hen enwau eich caeau.",
           "Cestyll, llysoedd, bryngaerau ac eglwysi: ble i fynd, a beth a welsoch yno.",
           "Help a chwmni i unrhyw un sy’n dysgu iaith fyw hynaf Prydain.",
           "Beth hoffech ei ddarllen yma nesaf, ac unrhyw beth sydd gennyf yn anghywir."]

ABOUT_EN = [
    "This is a place to talk about the history of Wales: to ask a question, to share what your grandmother told you about the chapel, the pit or the farm, to tell others about a castle or a standing stone you found on a walk, or to help someone with their first words of Cymraeg (Welsh).",
    "You do not need an account or an email address. Choose a name to go by, write your message, and send it. I read every message before it goes on the forum, usually within a day, so it is a friendly place, kind to newcomers and to the figures of our history.",
]
ABOUT_CY = [
    "Dyma le i sgwrsio am hanes Cymru: i ofyn cwestiwn, i rannu’r hyn a ddywedodd eich mam-gu am y capel, y pwll neu’r fferm, i sôn wrth eraill am gastell neu faen hir a welsoch ar daith gerdded, neu i helpu rhywun gyda’u geiriau Cymraeg cyntaf.",
    "Nid oes angen cyfrif na chyfeiriad e-bost. Dewiswch enw, ysgrifennwch eich neges, a’i hanfon. Rwy’n darllen pob neges cyn iddi fynd ar y fforwm, fel arfer o fewn diwrnod, felly mae’n lle cyfeillgar, caredig i newydd-ddyfodiaid ac i ffigyrau ein hanes.",
]
RULES = [("Be kind. Disagree with an idea, never with a person.", "Byddwch yn garedig. Anghytunwch â syniad, byth â pherson."),
         ("Write in English or Cymraeg, whichever you like. Learners are very welcome.", "Ysgrifennwch yn Saesneg neu’n Gymraeg, pa un bynnag a fynnwch. Mae croeso mawr i ddysgwyr."),
         ("Say where you read something, if you can: a book, a record office, a gravestone.", "Dywedwch ble y darllenoch rywbeth, os gallwch: llyfr, archifdy, carreg fedd."),
         ("No adverts, and no more than two links in a message.", "Dim hysbysebion, a dim mwy na dwy ddolen mewn neges."),
         ("Keep your own email, address and phone number to yourself: the forum is open for anyone to read.", "Cadwch eich e-bost, eich cyfeiriad a’ch rhif ffôn i chi’ch hun: gall unrhyw un ddarllen y fforwm."),
         ("I read every message before it goes up, and I may turn down or take off anything that breaks these rules.", "Rwy’n darllen pob neges cyn iddi fynd i fyny, a gallaf wrthod neu dynnu unrhyw beth sy’n torri’r rheolau hyn.")]

CSS = """
.fm-cats{display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:.6rem;margin:0 0 1rem}
.fm-cat{font:inherit;text-align:left;color:var(--ink);background:var(--slate);border:1px solid var(--edge);border-left:5px solid var(--e-today,#c8102e);border-radius:14px;padding:.75rem .95rem;cursor:pointer;min-height:3rem}
.fm-cat b{display:block;font-size:1rem}.fm-cat span.d{display:block;color:var(--muted);font-size:.86rem;line-height:1.35;margin-top:.15rem}
.fm-cat[aria-pressed=true]{outline:2px solid var(--e-today,#c8102e);outline-offset:1px}
.fm-bar{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;justify-content:space-between;margin:0 0 .8rem}
.fm-bar h3{margin:0;font-size:1.25rem}
.fm-list{list-style:none;padding:0;margin:0;display:grid;gap:.55rem}
.fm-list a{display:block;color:inherit;text-decoration:none;background:var(--slate);border:1px solid var(--edge);border-left:5px solid var(--e-today,#c8102e);border-radius:14px;padding:.75rem 1rem}
.fm-list a:hover,.fm-list a:focus-visible{border-color:var(--e-today,#c8102e)}
.fm-list b{display:block;font-size:1.05rem;line-height:1.3}.fm-list .m{display:block;color:var(--muted);font-size:.85rem;margin-top:.2rem}
.fm-post{background:var(--slate);border:1px solid var(--edge);border-radius:14px;padding:.9rem 1.05rem;margin:0 0 .7rem}
.fm-post .m{color:var(--muted);font-size:.85rem;margin:0 0 .35rem}.fm-post p{margin:0 0 .6rem}.fm-post p:last-child{margin:0}
.fm-post.first{border-left:5px solid var(--e-today,#c8102e)}
.fm-form{background:var(--slate);border:1px solid var(--edge);border-radius:14px;padding:1rem 1.05rem;display:grid;gap:.7rem;margin:1rem 0}
.fm-form label{font-weight:700;display:grid;gap:.3rem}
.fm-form input,.fm-form select,.fm-form textarea{font:inherit;color:var(--ink);background:var(--night);border:1px solid var(--edge);border-radius:12px;padding:.6rem .8rem;min-height:48px;width:100%;box-sizing:border-box}
.fm-form textarea{min-height:9rem;resize:vertical}.fm-form .hp{position:absolute;left:-9999px}
.fm-form .note{color:var(--muted);font-size:.88rem;margin:0}.fm-msg{font-weight:700}
.fm-empty{color:var(--muted)}
#fm-view h3{margin:1.1rem 0 .7rem}
.fm-rules{padding-left:1.2rem}.fm-rules li{margin:0 0 .4rem}
@media (max-width:600px){.fm-cats{grid-template-columns:repeat(2,minmax(0,1fr))}.fm-cat span.d{display:none}}
"""


YN_CSS = """.yn-list{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(17rem,1fr));gap:.6rem}.yn-list a{display:flex;gap:.8rem;align-items:flex-start;color:inherit;text-decoration:none;background:var(--slate);border:1px solid var(--edge);border-left:5px solid #f6d21f;border-radius:14px;padding:.75rem .95rem;height:100%;box-sizing:border-box}.yn-list a:hover,.yn-list a:focus-visible{border-color:#f6d21f}.yn-list time{flex:0 0 auto;font:500 .78rem var(--f-mono,monospace);color:var(--muted);padding-top:.2rem;min-width:3.6rem}.yn-list b{font-weight:600;line-height:1.35}.yn-note{color:var(--muted);font-size:.88rem;margin:.8rem 0 0}@media (max-width:600px){.yn-list{grid-template-columns:1fr}}.yn-box{margin:2rem 0 0}"""

# pages on the Senedd, devolution and the road to self-government: a box of the latest three YesCymru headlines at the foot
NEWS_PAGES = {"event-cymru-fydd.html", "event-the-welsh-office.html", "event-devolution-rejected.html", "event-yes-to-devolution.html",
              "event-the-first-assembly-election.html", "event-a-bigger-senedd.html", "event-senedd-cymru.html", "event-the-senedd-building-opens.html",
              "event-plaid-cymru-founded.html", "event-plaid-cymru-leads-wales.html", "place-senedd.html", "era-today.html",
              "person-gwynfor-evans.html", "person-ron-davies.html"}


def setup(build_globals):
    g.update(build_globals)


def api():
    return (os.environ.get("FORUM_URL") or os.environ.get("LEADERBOARD_URL") or "").strip().rstrip("/")


def _fetch_feed(lang, url=None):
    req = urllib.request.Request(url or FEEDS[lang], headers={"User-Agent": "historyofwales.cymru headlines"})
    with urllib.request.urlopen(req, timeout=8) as r:
        x = r.read().decode("utf-8", "replace")
    import email.utils
    out = []
    for it in re.findall(r"(?s)<item>(.*?)</item>", x):
        t, l, d = (re.search(p, it, re.S) for p in (r"<title>(.*?)</title>", r"<link>(.*?)</link>", r"<pubDate>(.*?)</pubDate>"))
        if not (t and l):
            continue
        out.append(dict(t=html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", t.group(1))).strip(),
                        u=l.group(1).strip().replace("http://", "https://"),
                        d=email.utils.parsedate_to_datetime(d.group(1)).date().isoformat() if d else ""))
    return out


def headlines(lang="en", n=6):
    """The newest YesCymru headlines in one language: [{t, u, d}], from the feed or the saved copy. Only links on
    yes.cymru (or cy.yes.cymru) are kept."""
    items = []
    if os.environ.get("YESCYMRU_FETCH", "1") != "0":
        try:
            items = _fetch_feed(lang)
        except Exception as ex:   # no network, or the feed is down: use the saved copy
            print(f"YesCymru News ({lang}): feed not reached ({type(ex).__name__}); using src/yescymru_news.json")
    if not items and os.path.exists(SAVED):
        with open(SAVED, encoding="utf-8") as fh:
            items = json.load(fh).get("items" if lang == "en" else "items_cy", [])
    items = [i for i in items if re.match(r"^https://(www\.|cy\.)?yes\.cymru/", i.get("u", ""))
             and not _CELT.search(i.get("t", "") + " " + i.get("u", ""))]
    return items[:n]


def _date(iso):
    try:
        d = datetime.date.fromisoformat(iso)
    except ValueError:
        return "", ""
    cy = ["Ion", "Chwef", "Maw", "Ebr", "Mai", "Meh", "Gorff", "Awst", "Medi", "Hyd", "Tach", "Rhag"]
    return d.strftime("%-d %b") if os.name != "nt" else f"{d.day} {d.strftime('%b')}", f"{d.day} {cy[d.month - 1]}"


def news_block(n=6):
    """The YesCymru News list: headline links out to yes.cymru, nothing copied."""
    bi, e = g["bi"], g["e"]
    if not NEWS_ON:
        return ""
    lists = ""
    for lang in ("en", "cy"):
        items = headlines(lang, n) or (headlines("en", n) if lang == "cy" else [])   # Welsh feed down and no copy: the English headlines
        if not items:
            return ""
        li = ""
        for i in items:
            de, dc = _date(i.get("d", ""))
            tl = "cy" if "//cy." in i["u"] else "en"
            li += (f'<li><a href="{e(i["u"])}" target="_blank" rel="noopener"><time datetime="{e(i.get("d", ""))}">{de if lang == "en" else dc}</time>'
                   f'<b lang="{tl}">{e(i["t"])}</b></a></li>')
        lists += f'<ul class="yn-list l-{lang}" lang="{lang}">{li}</ul>'
    note = bi("The latest headlines from YesCymru’s own news page. Each one opens the full story on yes.cymru.",
              "Penawdau diweddaraf tudalen newyddion YesCymru ei hun. Mae pob un yn agor y stori lawn ar yes.cymru.")
    more = (f'<a class="btn l-en" lang="en" href="https://www.yes.cymru/latest" target="_blank" rel="noopener">All YesCymru news →</a>'
            f'<a class="btn l-cy" lang="cy" href="https://cy.yes.cymru/latest" target="_blank" rel="noopener">Holl newyddion YesCymru →</a>')
    return f'<style>{YN_CSS}</style>{lists}<p class="yn-note">{note}</p><p class="more-row">{more}</p>'


def news_box(name, doc):
    """The latest three YesCymru headlines at the foot of the Senedd and devolution pages (NEWS_PAGES), just before
    "Read next"; the What's New page has the six newest (build.py whatsnew_page)."""
    base = name[3:] if name.startswith("cy/") else name
    if base not in NEWS_PAGES or not isinstance(doc, str) or "<!--read-next-->" not in doc:
        return doc
    if "_box" not in _CACHE:
        nb = news_block(3)
        bi = g["bi"]
        _CACHE["_box"] = (f'<section class="tight yn-box"><div class="wrap"><h2 class="sub-h">{bi("From YesCymru", "Gan YesCymru")}</h2>{nb}<p class="more-row"><a class="btn" href="wales-today.html">{bi("More news and politics: Wales Today", "Rhagor o newyddion a gwleidyddiaeth: Cymru Heddiw")} →</a></p></div></section>' if nb else "")
    return doc.replace("<!--read-next-->", _CACHE["_box"] + "<!--read-next-->", 1) if _CACHE["_box"] else doc


_CACHE = {}

# Will Hayward's Substack (Ifan, 3 Dec 2026): Welsh journalist writing on Wales and Welsh politics. Headlines only, each
# linking to his post; English only (his newsletter is in English). Saved copy src/hayward_news.json when the feed is down.
HW_FEED = "https://willhaywardwales.substack.com/feed"
HW_HOME = "https://substack.com/@willhayward"
HW_SAVED = os.path.join(HERE, "hayward_news.json")
# the What's New section holding both (name chosen by Ifan, 3 Dec 2026)
NP_TITLE = ("Wales Today: News and Politics", "Cymru Heddiw: Newyddion a Gwleidyddiaeth")


def hayward_headlines(n=6):
    items = []
    if os.environ.get("YESCYMRU_FETCH", "1") != "0":
        try:
            items = _fetch_feed("en", HW_FEED)
        except Exception as ex:
            print(f"Will Hayward ({type(ex).__name__}): feed not reached; using src/hayward_news.json")
    if not items and os.path.exists(HW_SAVED):
        with open(HW_SAVED, encoding="utf-8") as fh:
            items = json.load(fh).get("items", [])
    items = [i for i in items if re.match(r"^https://willhaywardwales\.substack\.com/p/", i.get("u", ""))
             and not _CELT.search(i.get("t", "") + " " + i.get("u", ""))]
    return items[:n]


def hayward_block(n=6):
    """Will Hayward's newest Substack posts: headline links out, nothing copied. Same cards as the YesCymru list."""
    bi, e = g["bi"], g["e"]
    items = hayward_headlines(n)
    if not items:
        return ""
    lists = ""
    for lang in ("en", "cy"):
        li = ""
        for i in items:
            de, dc = _date(i.get("d", ""))
            li += (f'<li><a href="{e(i["u"])}" target="_blank" rel="noopener"><time datetime="{e(i.get("d", ""))}">{de if lang == "en" else dc}</time>'
                   f'<b lang="en">{e(i["t"])}</b></a></li>')
        lists += f'<ul class="yn-list hw-list l-{lang}" lang="{lang}">{li}</ul>'
    note = bi("The latest from Will Hayward, the award-winning journalist who writes on Wales and Welsh politics. Each one opens on his Substack (in English).",
              "Y diweddaraf gan Will Hayward, y newyddiadurwr arobryn sy’n ysgrifennu am Gymru a gwleidyddiaeth Cymru. Mae pob un yn agor ar ei Substack (yn Saesneg).")
    more = (f'<a class="btn l-en" lang="en" href="{HW_HOME}" target="_blank" rel="noopener">Will Hayward on Substack →</a>'
            f'<a class="btn l-cy" lang="cy" href="{HW_HOME}" target="_blank" rel="noopener">Will Hayward ar Substack →</a>')
    return f'<style>{YN_CSS}.yn-list.hw-list a{{border-left-color:#ff6719}}.yn-list.hw-list a:hover,.yn-list.hw-list a:focus-visible{{border-color:#ff6719}}</style>{lists}<p class="yn-note">{note}</p><p class="more-row">{more}</p>'


# More Wales Today sources (Ifan, 4 Dec 2026): Nation.Cymru (English), Golwg360 (Cymraeg) and the Senedd's own news
# (English and Cymraeg lists; the Senedd has no feed, so its "Latest" list is read from its news page). Headlines only,
# each linking to the story on their own site, nothing copied. Saved copies in src/wales_today_news.json.
WT_SAVED = os.path.join(HERE, "wales_today_news.json")
WT_SOURCES = [
    dict(key="nation", en="From Nation.Cymru", cy="Gan Nation.Cymru", colour="#e4002b", lang="en",
         feed="https://nation.cymru/feed/", ok=r"^https://nation\.cymru/",
         home=("https://nation.cymru/news/", "https://nation.cymru/news/"), btn=("All Nation.Cymru news", "Holl newyddion Nation.Cymru"),
         note=("The latest from Nation.Cymru, the national news service for Wales. Each one opens the full story on nation.cymru (in English).",
               "Y diweddaraf gan Nation.Cymru, gwasanaeth newyddion cenedlaethol Cymru. Mae pob un yn agor y stori lawn ar nation.cymru (yn Saesneg).")),
    dict(key="golwg", en="From Golwg360", cy="Gan Golwg360", colour="#00a3e0", lang="cy",
         feed="https://golwg.360.cymru/ffrwd", ok=r"^https://golwg\.360\.cymru/",
         home=("https://golwg.360.cymru/newyddion", "https://golwg.360.cymru/newyddion"), btn=("All Golwg360 news", "Holl newyddion Golwg360"),
         note=("The latest from Golwg360, the daily news service in Cymraeg. Each one opens the full story on golwg.360.cymru (in Cymraeg).",
               "Y diweddaraf gan Golwg360, y gwasanaeth newyddion dyddiol yn Gymraeg. Mae pob un yn agor y stori lawn ar golwg.360.cymru.")),
    dict(key="senedd", en="From the Senedd", cy="Gan y Senedd", colour="#00843d", lang="both",
         page=("https://senedd.wales/senedd-now/news/", "https://senedd.cymru/senedd-nawr/newyddion/"), ok=r"^https://senedd\.(wales|cymru)/senedd-n",
         home=("https://senedd.wales/senedd-now/news/", "https://senedd.cymru/senedd-nawr/newyddion/"), btn=("All Senedd news", "Holl newyddion y Senedd"),
         note=("The latest news and explainers from the Senedd, the Welsh Parliament, on its own website.",
               "Y newyddion a’r esboniadau diweddaraf gan y Senedd, Senedd Cymru, ar ei gwefan ei hun.")),
]


def _clean_url(u):
    return re.sub(r"[?#].*$", "", html.unescape(u))   # no tracking codes (Golwg360 adds ?mtm_...)


def _fetch_senedd(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (historyofwales.cymru headlines)"})
    with urllib.request.urlopen(req, timeout=8) as r:
        x = r.read().decode("utf-8", "replace")
    base = re.match(r"https://[^/]+", url).group(0)
    return [dict(t=html.unescape(t).strip(), u=base + h, d="")
            for h, t in re.findall(r'class="grid-item__title-link" href="(/[^"]+)"[^>]*aria-label="([^"]+)"', x)]


def wt_headlines(src, lang="en", n=6):
    """[{t, u, d}] for one Wales Today source, from its feed (or news page) or the saved copy."""
    items = []
    if os.environ.get("YESCYMRU_FETCH", "1") != "0":
        try:
            if "page" in src:
                items = _fetch_senedd(src["page"][0 if lang == "en" else 1])
            else:
                items = [dict(i, u=_clean_url(i["u"])) for i in _fetch_feed("en", src["feed"])]
        except Exception as ex:
            print(f"Wales Today {src['key']} ({type(ex).__name__}): not reached; using src/wales_today_news.json")
    if not items and os.path.exists(WT_SAVED):
        with open(WT_SAVED, encoding="utf-8") as fh:
            items = json.load(fh).get(src["key"] + ("_cy" if lang == "cy" and "page" in src else ""), [])
    items = [i for i in items if re.match(src["ok"], i.get("u", "")) and not _CELT.search(i.get("t", "") + " " + i.get("u", ""))]
    return items[:n]


def wt_block(src, n=6):
    bi, e = g["bi"], g["e"]
    lists = ""
    for lang in ("en", "cy"):
        items = wt_headlines(src, lang if src["lang"] == "both" else "en", n)
        if not items:
            return ""
        tl = lang if src["lang"] == "both" else src["lang"]
        li = ""
        for i in items:
            de, dc = _date(i.get("d", ""))
            t = f'<time datetime="{e(i["d"])}">{de if lang == "en" else dc}</time>' if i.get("d") else ""
            li += f'<li><a href="{e(i["u"])}" target="_blank" rel="noopener">{t}<b lang="{tl}">{e(i["t"])}</b></a></li>'
        lists += f'<ul class="yn-list wt-{src["key"]} l-{lang}" lang="{lang}">{li}</ul>'
    c = src["colour"]
    more = (f'<a class="btn l-en" lang="en" href="{src["home"][0]}" target="_blank" rel="noopener">{src["btn"][0]} →</a>'
            f'<a class="btn l-cy" lang="cy" href="{src["home"][1]}" target="_blank" rel="noopener">{src["btn"][1]} →</a>')
    return (f'<style>{YN_CSS}.yn-list.wt-{src["key"]} a{{border-left-color:{c}}}.yn-list.wt-{src["key"]} a:hover,.yn-list.wt-{src["key"]} a:focus-visible{{border-color:{c}}}</style>'
            f'{lists}<p class="yn-note">{bi(*src["note"])}</p><p class="more-row">{more}</p>')


def politics_section():
    """The Wales Today page (wales-today.html): Nation.Cymru, YesCymru, Golwg360, the Senedd and Will Hayward, each under its own heading."""
    bi = g["bi"]
    parts = ""
    # order (Ifan, 4 Dec 2026, 10 PM): Nation.Cymru, YesCymru, Golwg360, the Senedd, then Will Hayward's politics below the news
    src = {x["key"]: x for x in WT_SOURCES}
    w = lambda k: (wt_block(src[k]), src[k]["en"], src[k]["cy"])
    blocks = [w("nation"), (news_block(6), "From YesCymru", "Gan YesCymru"), w("golwg"), w("senedd"),
              (hayward_block(6), "From Will Hayward", "Gan Will Hayward")]
    for blk, en, cy in blocks:
        if blk:
            parts += f'<h2 class="sub-h np-h" style="margin:2.2rem 0 .8rem">{bi(en, cy)}</h2>{blk}'
    return parts


def page():
    bi, e, section = g["bi"], g["e"], g["section"]
    a = api()
    cats = (f'<button type="button" class="fm-cat" data-cat="" aria-pressed="true"><b>{bi("All Topics", "Pob Pwnc")}</b>'
            f'<span class="d">{bi("Everything on the forum, the newest first.", "Popeth ar y fforwm, y newyddaf yn gyntaf.")}</span></button>'
            + "".join(f'<button type="button" class="fm-cat" data-cat="{k}" aria-pressed="false"><b>{bi(en, cy)}</b><span class="d">{bi(d, dcy)}</span></button>'
                      for (k, en, cy, d), dcy in zip(CATS, CATS_CY)))
    data = json.dumps({k: [en, cy] for k, en, cy, _ in CATS}, ensure_ascii=False)
    # what shows before the script has drawn the forum: a plain loading line, never a launch promise (second 30 Nov 2026 review, item 12)
    closed = (f'<p class="fm-empty" role="status">{bi("Loading the forum…", "Wrthi’n llwytho’r fforwm…")}</p>' if a else
              f'<p class="fm-empty">{bi("The forum cannot be reached just now. You can write to me from any page with “Report a mistake”.", "Nid oes modd cyrraedd y fforwm ar hyn o bryd. Gallwch ysgrifennu ataf o unrhyw dudalen gyda “Rhoi gwybod am gamgymeriad”.")}</p>')
    app = (f'<div id="fm-root" data-api="{e(a)}" data-cats="{e(data)}">'
           f'<div class="fm-cats" role="group" aria-label="Topics‖Pynciau">{cats}</div>'
           f'<div id="fm-view">{closed}</div></div>'
           f'<noscript><p class="fm-empty">{bi("The forum needs JavaScript switched on.", "Mae angen JavaScript ar y fforwm.")}</p></noscript>')
    about = g["paras"](ABOUT_EN, ABOUT_CY, "story prose")
    rules = ('<ul class="fm-rules l-en" lang="en">' + "".join(f"<li>{e(x)}</li>" for x, _ in RULES) + "</ul>"
             '<ul class="fm-rules l-cy" lang="cy">' + "".join(f"<li>{e(y)}</li>" for _, y in RULES) + "</ul>"
             f'<p class="fm-empty">{bi("The forum keeps only the name you choose, your message and when you sent it. No email addresses, no accounts and no tracking.", "Dim ond yr enw a ddewiswch, eich neges a phryd y’i hanfonwyd a gedwir gan y fforwm. Dim cyfeiriadau e-bost, dim cyfrifon a dim tracio.")} '
             f'<a href="about.html#privacy">{bi("Your privacy", "Eich preifatrwydd")}</a></p>')
    main = (g["hero"]("today", f'<a href="index.html">{g["SITE"]}</a> / <a href="about.html">{bi("About", "Amdanom")}</a>', "book",
                      "Join In", "Ymunwch", "The History of Wales Forum", "Fforwm Hanes Cymru",
                      "Ask a question, share your family’s story, and talk about the history of Wales with people who love it as much as you do.",
                      "Gofynnwch gwestiwn, rhannwch hanes eich teulu, a sgwrsio am hanes Cymru gyda phobl sy’n ei garu gymaint â chi.")
            + f"<style>{CSS}</style>"
            + section(about + app, "Talk About Welsh History", "Sgwrsio am Hanes Cymru", top=True)
            + section(rules, "Forum Rules", "Rheolau’r Fforwm"))
    extra = f'<script src="forum.js?v={g["_static_fp"]("forum.js")}" defer></script>\n'
    return g["page"]("forum.html", "The History of Wales Forum · History of Wales",
                     "A free, friendly forum on Welsh history: ask a question, share your family and local history, places to visit and help with learning Welsh.",
                     main, era="today", og_type="website", active="about.html", extra=extra,
                     cy=("Fforwm Hanes Cymru · Hanes Cymru", "Fforwm cyfeillgar am ddim ar hanes Cymru: gofyn cwestiwn, rhannu hanes teulu a hanes lleol, lleoedd i ymweld â nhw a help i ddysgu Cymraeg."))
