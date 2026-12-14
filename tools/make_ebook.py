#!/usr/bin/env python3
"""Make a PDF ebook from the built site (_site), laid out like a printed book.

    CARDS=0 python3 build.py            # once, so _site is current
    python3 tools/make_ebook.py         # -> /mnt/project-files/ebooks/the-twelve-ages-of-wales.pdf (or OUT=...)

Each chapter is one of the twelve age pages (its story and any sections), then one or two long reads on that age,
then the age's key dates and its people. Citations become numbered notes at the end of each chapter.
Only pictures whose licence allows selling are used: public domain, CC0, CC BY and CC BY-SA (credited at the back).
Anything NC, ND or unknown is left out. Ifan's own scene is the cover.
Chromium (Playwright) prints the HTML to PDF; a first pass finds each chapter's page for the contents.
"""
import json, os, re, shutil, subprocess, sys, html as H
from pathlib import Path
from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"
OUT = Path(os.environ.get("OUT", "/mnt/project-files/ebooks/the-twelve-ages-of-wales.pdf"))
WORK = Path(os.environ.get("WORK", "/tmp/ebook-work"))
COVER = Path(os.environ.get("COVER", "/mnt/project-files/ebooks/cover-scene-new-flame.png"))

# (age page, long reads that tell that age best: the age page's own "Read Next" picks)
BOOK = [("ancient", ["sun-stones"]), ("britons", ["druids"]), ("roman", []), ("saints", ["arthur", "hen-ogledd"]),
        ("kings", ["hywel", "unconquered"]), ("medieval", ["rhys", "castles"]), ("glyndwr", []),
        ("tudor", ["nation-of-readers", "civil-war"]), ("revival", ["iolo", "eisteddfod"]),
        ("industrial", ["industry", "welsh-not"]), ("modern", ["tryweryn", "coal", "revival"]), ("today", ["welsh-revival"])]
NUM = "One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve".split()
SKIP_H2 = ("Full Lists", "Timeline", "People", "Places to Visit", "Read Next", "Further Reading", "Buy the Books")
OK_LIC = re.compile(r"public ?domain|publicdomain|cc0|/licenses/by/|/licenses/by-sa/|^cc by(-sa)? \d|ogl|open government", re.I)
BAD_LIC = re.compile(r"-nc|-nd|non-?commercial|noderiv", re.I)

credits_all = []      # (chapter, alt, who, licence)
seen_pics = set()


def soup(p):
    return BeautifulSoup(p.read_text(encoding="utf-8"), "html.parser")


def pic_credits(s):
    """alt/title -> (who, licence text, licence url) from the page's own picture-credit list and captions."""
    d = {}
    cr = s.find("section", class_="pic-cr")
    if cr:
        for li in cr.find_all("li"):
            a = li.find_all("a")
            if len(a) < 2:
                continue
            title = a[0].get_text(" ", strip=True).rstrip("…").strip()
            txt = li.get_text(" ", strip=True)
            who = txt.split("—", 1)[1].rsplit("·", 1)[0].strip() if "—" in txt else ""
            d[title] = (who, a[-1].get_text(" ", strip=True), a[-1].get("href", ""), a[0].get("href", ""))
    return d


def lic_for(alt, d):
    alt = (alt or "").strip()
    if not alt:
        return None
    for t, v in d.items():
        if t and (alt.startswith(t) or t.startswith(alt[:60])):
            return v
    return None


def allowed(v):
    return v and OK_LIC.search(v[1] + " " + v[2]) and not BAD_LIC.search(v[1] + " " + v[2])


def img_path(src):
    src = src.split("?")[0].lstrip("/")
    big = re.sub(r"-s(\.\w+)$", r"\1", src)
    for c in (big, src):
        if (SITE / c).exists():
            return small_jpeg(SITE / c)
    return None


def small_jpeg(f, width=1100):
    """A copy about 180 dpi across the page, as JPEG, so the PDF stays a sensible size to download."""
    from PIL import Image
    out = WORK / "img" / (re.sub(r"[^\w-]", "_", str(f.relative_to(f.anchor))) + ".jpg")
    if not out.exists():
        out.parent.mkdir(parents=True, exist_ok=True)
        im = Image.open(f).convert("RGB")
        im.thumbnail((width, width * 2))
        im.save(out, "JPEG", quality=80, optimize=True, progressive=True)
    return out.as_uri()


def cap_credit(cap):
    """(who, licence, licence url) from a site caption: 'text · Picture: who, <a rel=license>CC BY-SA 2.0</a>, ...'."""
    if not cap:
        return None
    a = cap.find("a", rel=lambda r: r and "license" in r)
    if not a:
        return None
    txt = cap.get_text(" ", strip=True)
    lic = a.get_text(" ", strip=True)
    who = txt.split("Picture", 1)[1] if "Picture" in txt else ""
    who = who.lstrip(" :").split(lic)[0]
    if "·" in who and cap.name == "p":
        who = who.split("·")[-1]
    orig = next((x.get("href", "") for x in cap.find_all("a") if x is not a and x.get("href", "").startswith("http")), "")
    return (who.strip(" ,·"), lic, a.get("href", ""), orig)


def figure(src, alt, d, chap, cls="fig", cap=None):
    v = cap_credit(cap) or lic_for(alt, d)
    p = img_path(src) if src else None
    if not (p and allowed(v)) or p in seen_pics:
        return ""
    seen_pics.add(p)
    credits_all.append((chap, alt, v[0], v[1], v[2], v[3] if len(v) > 3 else ""))
    return f'<figure class="{cls}"><img src="{p}" alt=""><figcaption>{H.escape(alt)}</figcaption></figure>'


# Key dates have no sources on the site; the book gives these their own note and title (Ifan, 1 Dec 2026).
KD_BOOK = {"A Cabinet That Meets in Cymraeg": ("A Cabinet Meeting in Cymraeg",
           "First Minister to chair first Cabinet meeting. Welsh Government, 18 May 2026. https://www.gov.wales/first-minister-chair-first-cabinet-meeting. "
           "See also Welcoming the first Welsh-language Cabinet meeting. Cymdeithas yr Iaith, 19 May 2026. "
           "https://cymdeithas.cymru/en/news/welcoming-the-first-welsh-language-cabinet-meeting-2026-05-19", ""),
           "Rhodri Mawr Defeats the Vikings": ("Rhodri Mawr and the Vikings", None, ""),
           "Offa’s Dyke": ("Offa’s Dyke", "Offa’s Dyke History, p. 7. Cadw",
                           "https://cadw.gov.wales/sites/default/files/2025-06/Offa%27s%20Dyke%20Resource%20English%20%281%29.pdf#page=7"),
           "The Education Act": ("The Education Act", "Schools and education: key dates. UK Parliament",
                                 "https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/school/keydates/"),
           "Law-making Powers": ("Law-making Powers", "Referendum on law-making powers, 2011. National Assembly for Wales",
                                 "https://senedd.wales/media/biydprdn/newreferendum_qa_welsh-english.pdf#page=2")}
KD_YEAR = {"Offa’s Dyke": "Eighth century"}
# Rows the book adds after a key date (no page of their own on the site): (year, title, text)
KD_AFTER = {"The Education Act": ("1880", "Schooling for All", "School attendance becomes compulsory for children aged five to ten.")}
PP_NOTES = {"Sir Robert Jones": ("Royal Australasian College of Surgeons. A ‘Humerus’ History: 1860–1970, p. 4",
            "https://www.surgeons.org/-/media/Project/RACS/surgeons-org/files/our-heritage-archives/Orthopaedic-surgery-history.pdf#page=4")}


def linkify(s):
    """Web addresses in already-escaped text as links you can click in the PDF."""
    return re.sub(r"(https?://[^\s<]+?)(\.?)(?=\s|$)", r'<a class=url href="\1">\1</a>\2', s)


class Notes:
    def __init__(self):
        self.items, self.keys = [], {}

    def add_text(self, txt, url=""):
        if txt not in self.keys:
            self.items.append((txt, url))
            self.keys[txt] = len(self.items)
        return self.keys[txt]

    def add(self, pop):
        t = pop.find(class_="cite-t")
        by = pop.find(class_="cite-by")
        a = t.find("a") if t else None
        txt = (t.get_text(" ", strip=True).replace("↗", "").strip() if t else "")
        if by:
            txt += ". " + by.get_text(" ", strip=True)
        url = a["href"] if a and a.get("href", "").startswith("http") else ""
        k = txt
        if k not in self.keys:
            self.items.append((txt, url))
            self.keys[k] = len(self.items)
        return self.keys[k]

    def html(self):
        if not self.items:
            return ""
        li = "".join(f'<li>{linkify(H.escape(t))}{(" <a class=url href=\"" + H.escape(u) + "\">" + H.escape(u) + "</a>") if u else ""}</li>'
                     for t, u in self.items)
        return f'<section class="notes"><h3>Sources</h3><ol>{li}</ol></section>'


# Sentences that only make sense on the website, and what the book says instead ("" drops them)
BOOK_WORDS = {
    "This page is the way in. It tells the whole story in brief, with the people and the places, and points on to my three longer reads and to the eight battle pages, each of which tells one fight in full.":
        "The war divided Wales unevenly. Much of the country stood for the king, while Pembroke and Tenby held out for Parliament.",
    "The story of Iolo is told in full in his own long read.": "The story of Iolo is told in full earlier in this chapter.",
    " Each place with a page of its own on this site is a link.": "",
    " On the map each town has one pin, with the years it has welcomed the festival; tap a pin to see them.": "",
    " A town with a page on this site is a link.": "",
    ". Outside Wales, so not on the map.": ". Outside Wales.",
}


def book_words(html):
    for a, b in BOOK_WORDS.items():
        html = html.replace(a, b)
    return html


def plain(el):
    """Text of a card line without the site's evidence labels, hidden helper text and source pop-ups."""
    if el is None:
        return ""
    for x in el.select(".evi, .vh, .cite-w, .cite-pop, button, .h-link"):
        x.decompose()
    return re.sub(r"\s+([.,;:)])", r"\1", el.get_text(" ", strip=True))


def clean(node, notes, d, chap, demote=0):
    """The readable part of a site section as book HTML."""
    for sel in ["button", "noscript", ".cite-njw", "nav", "aside", "svg", "script", "style", ".listen", ".no-print", ".share-row",
                ".l-links", ".vh", ".evi", ".byline", ".sup-by-p", ".crumbs", ".rw-mapfig", ".s-grid", ".pager", "details",
                ".mentions-box", "p.span", ".h-link", "a.wl"]:
        for x in node.select(sel):
            x.decompose()
    for w in node.select(".cite-w"):
        pop = w.find(class_="cite-pop")
        n = notes.add(pop) if pop else None
        w.replace_with(BeautifulSoup(f"<sup>{n}</sup>", "html.parser") if n else "")
    for f in node.find_all("figure"):
        img = f.find("img")
        new = figure(img.get("src"), img.get("alt"), d, chap, cap=f.find("figcaption")) if img else ""
        f.replace_with(BeautifulSoup(new, "html.parser"))
    for img in node.find_all("img"):
        if not img.find_parent("figure"):   # keep the book's own figures, made just above
            img.decompose()
    for a in node.find_all("a"):
        a.unwrap()
    for sp in node.find_all("span"):
        if not sp.get_text(strip=True):
            sp.decompose()
        else:
            sp.unwrap()
    for tag in node.find_all(["div", "section", "article", "header"]):
        tag.unwrap()
    if demote:
        for lvl in (4, 3, 2):
            for h in node.find_all(f"h{lvl}"):
                h.name = f"h{min(lvl + demote, 5)}"
    for t in node.find_all(True):
        keep = {"class"} if t.name in ("blockquote", "table") else set()
        t.attrs = {k: v for k, v in t.attrs.items() if k in keep or (t.name == "img" and k in ("src", "alt"))}
    for p in node.find_all("p"):
        if not p.get_text(strip=True) and not p.find("img"):
            p.decompose()
    for f in node.find_all("figure"):   # two pictures in a row leave a near-empty page: put a paragraph between them
        nxt = f.find_next_sibling()
        if nxt is not None and nxt.name == "figure":
            para = nxt.find_next_sibling("p")
            if para is not None:
                para.insert_after(nxt.extract())
    return book_words(node.decode_contents())


def age_chapter(i, aid, reads):
    s = soup(SITE / "en/ages" / f"{aid}.html")
    m = s.find("main")
    d = pic_credits(s)
    hdr = m.find("header")
    title = hdr.find("h1").get_text(" ", strip=True)
    span = hdr.find("p", class_="span").get_text(" ", strip=True) if hdr.find("p", class_="span") else ""
    span = re.sub(r"^Chapter\s*\d+\s*", "", span)
    lede = hdr.find("p", class_="lede").get_text(" ", strip=True) if hdr.find("p", class_="lede") else ""
    hero = hdr.find("img", class_="hero-frame") or hdr.find("img", class_="scene")
    notes = Notes()
    out = [f'<section class="opener" id="ch{i}"><span class="mark">@@CH{i}@@</span><p class="ageno">Age {NUM[i - 1]}</p>'
           f'<h1>{H.escape(title)}</h1><p class="dates">{H.escape(span)}</p><p class="lede">{H.escape(lede)}</p>'
           f'{figure(hero.get("src"), hero.get("alt"), d, title, "hero", hdr.find("p", class_="hero-credit")) if hero else ""}</section><section class="body">']
    for sec in m.find_all("section", recursive=False) or m.find_all("section"):
        if sec.find_parent("section") or set(sec.get("class", [])) & {"pinfo", "pic-cr", "page-refs"}:
            continue
        h = sec.find("h2")
        ht = h.get_text(" ", strip=True) if h else ""
        if h and "sub-h" in (h.get("class") or []):
            continue    # card rows, lists, links: the key dates and people are added below in book form
        if len(sec.get_text().split()) < 120:
            continue
        out.append(clean(sec, notes, d, title))
    for slug in reads:
        out.append(long_read(slug, notes, title))
    out.append(key_dates(m, notes))
    out.append(people(m, notes))
    out.append(notes.html())
    out.append("</section>")
    return title, span, "".join(out)


def long_read(slug, notes, chap):
    s = soup(SITE / "en/long-reads" / f"{slug}.html")
    m = s.find("main")
    d = pic_credits(s)
    hdr = m.find("header")
    t = hdr.find("h1").get_text(" ", strip=True)
    lede = hdr.find("p", class_="lede")
    hero = hdr.find("img", class_="hero-frame") or hdr.find("img", class_="scene")
    art = m.find("section", class_="article") or m
    body = clean(art, notes, d, chap, demote=1)
    return (f'<div class="lr"><h2 class="lr-t">{H.escape(t)}</h2>'
            f'{"<p class=lr-lede>" + H.escape(lede.get_text(" ", strip=True)) + "</p>" if lede else ""}'
            f'{figure(hero.get("src"), hero.get("alt"), d, chap, cap=hdr.find("p", class_="hero-credit")) if hero else ""}{body}</div>')


def key_dates(m, notes):
    ol = m.find("ol", class_="era-events")
    if not ol:
        return ""
    rows, waiting = [], []

    def num(y):
        m = re.search(r"\d{3,4}", y)
        return int(m.group()) if m and "BC" not in y else -1
    for li in ol.find_all("li", recursive=False):
        tm, h3, p = li.find("time") or li.find(class_="tm"), li.find("h3"), li.find("p")   # BC dates use <span class="tm">
        if not (tm and h3):
            continue
        yr, ti = tm.get_text(" ", strip=True), plain(h3)
        ti = re.sub(rf",\s*{re.escape(yr)}$", "", ti)   # "Wales Beat the All Blacks, 2026" beside the year 2026
        sup, key = "", ti
        while waiting and num(yr) > int(waiting[0][0]):
            ay, at, ax = waiting.pop(0)
            rows.append(f'<div class="kd"><b>{ay}</b><span><i>{H.escape(at)}.</i> {H.escape(ax)}</span></div>')
        yr = KD_YEAR.get(ti, yr)
        if ti in KD_BOOK:
            ti, ntxt, nurl = KD_BOOK[ti]
            sup = f"<sup>{notes.add_text(ntxt, nurl)}</sup>" if ntxt else ""
        rows.append(f'<div class="kd"><b>{H.escape(yr)}</b><span><i>{H.escape(ti)}.</i> '
                    f'{H.escape(plain(p))}{sup}</span></div>')
        if key in KD_AFTER:
            waiting.append(KD_AFTER[key])
    for ay, at, ax in waiting:
        rows.append(f'<div class="kd"><b>{ay}</b><span><i>{H.escape(at)}.</i> {H.escape(ax)}</span></div>')
    return f'<h2 class="sec">Key Dates</h2><div class="kds">{"".join(rows)}</div>'


def people(m, notes):
    box = m.find("div", class_="people")
    if not box:
        return ""
    rows = []
    for a in box.find_all("article"):
        h3 = a.find("h3")
        if not h3:
            continue
        dt, epi, p = a.find(class_="dates"), a.find(class_="epi"), a.find("p")
        rows.append(f'<div class="pp"><p><b>{H.escape(plain(h3))}</b>'
                    f'{" (" + H.escape(plain(dt)) + ")" if dt else ""}'
                    f'{". <i>" + H.escape(plain(epi)) + "</i>" if epi else ""}. '
                    f'{H.escape(plain(p))}{"<sup>" + str(notes.add_text(*PP_NOTES[plain(h3)])) + "</sup>" if plain(h3) in PP_NOTES else ""}</p></div>')
    return f'<h2 class="sec">People of the Age</h2><div class="pps">{"".join(rows)}</div>'


CSS = """
@page { size: 6in 9in; margin: 0.75in 0.7in 0.85in 0.7in;
  @bottom-center { content: counter(page); font: 9pt 'EB Garamond', serif; color: #555; } }
@page cover { margin: 0; @bottom-center { content: none; } }
@page front { @bottom-center { content: none; } }
html { font-family: 'EB Garamond', Georgia, serif; font-size: 11.2pt; line-height: 1.42; color: #1b1b1b; }
body { margin: 0; }
h1, h2, h3, h4, h5, .ageno, .ttl { font-family: 'Gloock', Georgia, serif; font-weight: 400; color: #1d2b44; }
p { margin: 0; text-align: justify; hyphens: auto; orphans: 2; widows: 2; }
p + p { text-indent: 1.4em; }
h2, h3, h4, h5 { break-after: avoid; line-height: 1.2; }
h2 { font-size: 15pt; margin: 1.3em 0 0.5em; }
h3 { font-size: 12.5pt; margin: 1.1em 0 0.4em; }
h4, h5 { font-size: 11.5pt; margin: 1em 0 0.3em; }
sup { font-size: 0.65em; line-height: 0; color: #8a1c1c; }
blockquote { margin: 0.8em 1.2em; font-style: italic; color: #333; }
blockquote p { text-indent: 0 !important; }
table { border-collapse: collapse; font-size: 9.5pt; margin: 0.8em 0; width: 100%; }
td, th { border-bottom: 0.5pt solid #bbb; padding: 3pt 4pt; text-align: left; vertical-align: top; }
ul, ol { margin: 0.5em 0 0.5em 1.2em; padding: 0; }
figure { margin: 1em 0; break-inside: avoid; text-align: center; }
figure img { max-width: 100%; max-height: 3.4in; object-fit: contain; }
figcaption { font-size: 8.6pt; color: #555; font-style: italic; margin-top: 4pt; text-align: center; }
.cover { page: cover; width: 6in; height: 9in; position: relative; background: #0d1a33; overflow: hidden; }
.cover img { width: 100%; height: 6.4in; object-fit: cover; object-position: 80% 50%; display: block; }
.cover .t { position: absolute; left: 0; right: 0; top: 6.25in; text-align: center; color: #fff; }
.cover .t .k { font: 10pt 'EB Garamond', serif; letter-spacing: 0.3em; text-transform: uppercase; color: #e9c46a; }
.cover .t h1 { color: #fff; font-size: 31pt; margin: 6pt 0 4pt; line-height: 1.05; }
.cover .t .s { font: italic 12pt 'EB Garamond', serif; color: #dfe6f2; }
.cover .t .by { font: 12pt 'EB Garamond', serif; letter-spacing: 0.2em; text-transform: uppercase; margin-top: 16pt; }
.front { page: front; break-before: page; }
.title-page { text-align: center; padding-top: 1.6in; }
.title-page h1 { font-size: 28pt; margin: 0; }
.title-page .s { font-style: italic; font-size: 13pt; margin: 10pt 0 40pt; }
.title-page .by { letter-spacing: 0.2em; text-transform: uppercase; }
.title-page img { width: 0.9in; margin-top: 1.2in; border-radius: 10pt; }
.copy { padding-top: 4.4in; font-size: 8.8pt; color: #444; }
.copy p { text-align: left; text-indent: 0 !important; margin-bottom: 6pt; }
.toc h2 { font-size: 20pt; margin: 0.3in 0 0.25in; }
.toc .row { display: flex; align-items: baseline; margin: 0 0 7pt; font-size: 11pt; }
.toc .row .n { width: 0.55in; color: #8a1c1c; font-size: 9.5pt; letter-spacing: 0.05em; }
.toc .row .ti { flex: 0 1 auto; }
.toc .row .ti small { display: block; color: #666; font-size: 8.8pt; }
.toc .row .dots { flex: 1; border-bottom: 0.6pt dotted #999; margin: 0 5pt; transform: translateY(-3pt); }
.intro h2 { font-size: 20pt; margin: 0.3in 0 0.2in; }
.opener { break-before: right; position: relative; text-align: center; padding-top: 0.5in; }
.opener .ageno { font-size: 11pt; letter-spacing: 0.3em; text-transform: uppercase; color: #8a1c1c; margin: 0; text-align: center; }
.opener h1 { font-size: 26pt; margin: 8pt 0 4pt; line-height: 1.1; }
.opener .dates { text-align: center; font-size: 11pt; letter-spacing: 0.1em; color: #444; }
.opener .lede { text-align: center; font-style: italic; margin: 14pt 0.2in 0; font-size: 11.5pt; }
.opener figure.hero img { max-height: 3.7in; }
.mark { position: absolute; top: 0; left: 0; font-size: 1pt; color: #fff; }
.body { break-before: page; }
.body > p:first-child::first-letter, .lr-lede + p::first-letter { font-family: 'Gloock', serif; float: left; font-size: 3.1em; line-height: 0.85; padding: 3pt 4pt 0 0; color: #8a1c1c; }
.lr { margin-top: 1.4em; }
.lr-t { font-size: 17pt; text-align: center; margin: 1.6em 0 0.3em; break-before: page; }
.lr-lede { text-align: center; font-style: italic; margin: 0 0.25in 1em; color: #444; }
.lr-lede + p, h2 + p, h3 + p, h4 + p, h5 + p, figure + p, blockquote + p, table + p { text-indent: 0; }
h2.sec { margin-top: 2.2em; text-align: center; font-size: 16pt; }
.kds { font-size: 9.6pt; line-height: 1.33; }
.kd { display: flex; gap: 8pt; margin-bottom: 4pt; break-inside: avoid; }
.kd b { flex: 0 0 0.6in; text-align: right; color: #8a1c1c; font-weight: 600; }
.pps { columns: 2; column-gap: 0.22in; font-size: 9pt; line-height: 1.3; }
.pp { break-inside: avoid; margin-bottom: 5pt; }
.pp p { text-align: left; }
.notes.tight { font-size: 7.9pt; line-height: 1.12; }
.body.tight1 figure img { max-height: 2.9in; }
.body.tight2 figure img { max-height: 2.5in; }
.notes { margin-top: 1.6em; font-size: 8.4pt; line-height: 1.2; color: #333; }
.notes h3 { text-align: center; font-size: 13pt; }
.notes ol { margin-left: 1.6em; }
.notes li { margin-bottom: 2.5pt; break-inside: avoid; }
.notes .url { color: #777; word-break: break-all; text-decoration: none; }
a { color: inherit; text-decoration: none; }
table { break-inside: avoid; }
.credits { break-before: page; font-size: 8.2pt; line-height: 1.25; }
.credits .url { color: #777; word-break: break-all; }
.credits p { break-inside: avoid; }
.credits h2 { font-size: 18pt; text-align: center; }
.credits h4 { margin: 0.8em 0 0.2em; font-size: 10pt; }
.credits p { text-align: left; text-indent: 0 !important; margin-bottom: 2pt; }
.end { break-before: page; text-align: center; padding-top: 2.4in; }
.end p { text-align: center; text-indent: 0 !important; margin-bottom: 8pt; }
"""

INTRO = """
<p>The Cymry are one of the oldest peoples of Europe, and Wales is one of its oldest nations. People have lived in this land for more than two hundred thousand years, and the language spoken here today, Cymraeg (Welsh), grew from Brittonic, the language of the ancient Britons, spoken across much of Britain before the Roman conquest. This book tells that story from the beginning, in twelve ages.</p>
<p>It starts in the caves of the Stone Age, where the oldest human remains in Wales were found, and among the builders of the great stone tombs. It goes on through the Britons of the hillforts, the long war against Rome, the saints who carried the faith along the western seas, and the kings whose laws set out the rights of women and offered mercy to the hungry. It follows the princes who held out against the Normans and the English crown for two hundred years, Owain Glyndŵr, who was proclaimed Prince of Wales in 1400 and was never taken, and the Welshman who won the crown of England at Bosworth. Then come the Welsh Bible that taught a nation to read, the revival of the bards and the eisteddfod, the coal and iron that moved the world, and the long fight, still being won, to keep Cymraeg alive.</p>
<p>Each age has its own chapter. The chapters tell the story of their age, and longer features explore particular events, people and places. At the end of each chapter are the key dates and the people of the age, so that you can see the whole of it at a glance, and the sources I have used, so that you can follow them for yourself.</p>
<p>I have written this book from the side of Wales and the Cymry. It is a proud story, and a true one. I hope you enjoy reading it as much as I have enjoyed writing it.</p>
<p class="sig" style="text-align:right;margin-top:12pt;font-style:italic">Ifan</p>
"""


def page_of_marks(pdf):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout).group(1))
    marks = {}
    for p in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
        for k in re.findall(r"@@(CH\d+|INTRO|CREDITS)@@", t):
            marks.setdefault(k, p)
    return marks, n


def sparse_pages(pdf, n):
    """Pages with a few lines of text and no picture (a spill of the sources), leaving out the last page."""
    out = []
    for p in range(1, n):
        t = subprocess.run(["pdftotext", "-f", str(p), "-l", str(p), str(pdf), "-"], capture_output=True, text=True).stdout
        if len([x for x in t.splitlines() if x.strip()]) > 8:
            continue
        im = subprocess.run(["pdfimages", "-list", "-f", str(p), "-l", str(p), str(pdf)], capture_output=True, text=True).stdout
        if len(im.splitlines()) <= 2:
            out.append(p)
    return out


def assemble(chapters, pages):
    def pg(k):
        return str(pages.get(k, "")) if pages else ""
    toc = [f'<a class="row" href="#intro"><span class="n"></span><span class="ti">Introduction</span><span class="dots"></span><span>{pg("INTRO")}</span></a>']
    for i, (t, span, _) in enumerate(chapters, 1):
        toc.append(f'<a class="row" href="#ch{i}"><span class="n">AGE {i}</span><span class="ti">{H.escape(t)}<small>{H.escape(span)}</small></span>'
                   f'<span class="dots"></span><span>{pg("CH" + str(i))}</span></a>')
    toc.append(f'<a class="row" href="#credits"><span class="n"></span><span class="ti">Picture Credits</span><span class="dots"></span><span>{pg("CREDITS")}</span></a>')
    cred, last = [], None
    def stop(s):   # one full stop, also after a closing quote that already ends with one
        return H.escape(s) + ("" if re.search(r"[.!?][’'\u201d\"]?$", s) else ".")
    for chap, alt, who, lic, lurl, orig in credits_all:
        if chap != last:
            cred.append(f"<h4>{H.escape(chap)}</h4>")
            last = chap
        licence = f'<a href="{H.escape(lurl)}">{stop(lic)}</a>' if lurl.startswith("http") else stop(lic)
        src = f' Original: <a class="url" href="{H.escape(orig)}">{H.escape(orig)}</a>' if orig.startswith("http") else ""
        cred.append(f"<p>{stop(alt)} {stop(who) + ' ' if who else ''}{licence}{src}</p>")
    logo = (ROOT / "src/static/icon-512.png").as_uri()
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The Twelve Ages of Wales</title><meta name="author" content="Ifan Davies">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap">
<style>@font-face {{ font-family: 'Gloock'; src: url('{(ROOT / "src/static/fonts/gloock-latin-400-normal.woff2").as_uri()}'); }}
@font-face {{ font-family: 'Gloock'; src: url('{(ROOT / "src/static/fonts/gloock-latin-ext-400-normal.woff2").as_uri()}'); unicode-range: U+0100-024F, U+1E00-1EFF; }}
{CSS}</style></head><body>
<section class="cover"><img src="{small_jpeg(COVER, 1800)}" alt=""><div class="t"><div class="k">Hanes Cymru</div><h1>The Twelve Ages<br>of Wales</h1>
<div class="s">The story of Wales and the Cymry, from the first people to today</div><div class="by">By Ifan Davies</div></div></section>
<section class="front title-page"><h1>The Twelve Ages of Wales</h1><p class="s" style="text-align:center">The story of Wales and the Cymry, from the first people to today</p>
<p class="by" style="text-align:center">Ifan Davies</p><img src="{logo}" alt=""><p style="text-align:center;margin-top:8pt;font-size:9.5pt"><a href="https://historyofwales.cymru">historyofwales.cymru</a></p></section>
<section class="front copy"><p><b>The Twelve Ages of Wales</b></p><p>Text © Ifan Davies, 2026. All rights reserved. This edition is for the buyer’s own reading; please do not share the file.</p>
<p>The cover picture is the author’s own. Every other picture is in the public domain or under an open licence that allows this use (CC0, CC BY or CC BY-SA); each is credited at the back of the book, with its licence.</p>
<p>The full story, with maps, timelines and the old texts of Wales, is free to read at <a href="https://historyofwales.cymru">historyofwales.cymru</a>.</p><p>Distances are given in miles.</p></section>
<section class="front toc"><h2>Contents</h2>{"".join(toc)}</section>
<section class="front intro" id="intro" style="position:relative"><span class="mark">@@INTRO@@</span><h2>Introduction</h2>{INTRO}</section>
{"".join(c[2] for c in chapters)}
<section class="credits" id="credits" style="position:relative"><span class="mark">@@CREDITS@@</span><h2>Picture Credits</h2><p><i>Each picture is reduced in size for this book and otherwise unchanged; none is cropped. Tap a licence to read it, and an address to see the original.</i></p>{"".join(cred)}</section>
<section class="front end"><p style="font-family:Gloock,serif;font-size:16pt;color:#1d2b44">Diolch am ddarllen</p><p><i>Thank you for reading</i></p>
<p style="margin-top:30pt">Read more, free, at<br><b><a href="https://historyofwales.cymru">historyofwales.cymru</a></b></p></section>
</body></html>"""


def render(html_path, pdf_path):
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{html_path}',{{waitUntil:'networkidle',timeout:300000}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'{pdf_path}',preferCSSPageSize:true,printBackground:true,timeout:0}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)


def set_info(pdf_path):
    """Put the author and title in the PDF's own details (File > Properties), which the browser's print leaves blank."""
    from pypdf import PdfReader, PdfWriter
    w = PdfWriter(clone_from=PdfReader(pdf_path))
    w.add_metadata({"/Author": "Ifan Davies", "/Title": "The Twelve Ages of Wales"})
    with open(pdf_path, "wb") as f:
        w.write(f)


def make_epub(book_html, epub_path, cover_jpg):
    """The same book as an EPUB (Kindle, Apple Books, Kobo) with pandoc: one file per age, the cover as the cover."""
    s = BeautifulSoup(book_html, "html.parser")
    for sel in [".cover", ".toc", ".mark", ".title-page img", "style", "link"]:
        for x in s.select(sel):
            x.decompose()
    for img in s.find_all("img"):
        img["src"] = img["src"].replace("file://", "")
    for h in s.select(".lr-t, h2.sec"):
        h.name = "h2"
    for kd in s.select("div.kd"):
        kd.name = "p"
    for box in s.find_all(["section", "div"]):   # pandoc only splits on headings that are not inside a box
        box.unwrap()
    src = WORK / "epub.html"
    src.write_text(str(s), encoding="utf-8")
    css = WORK / "epub.css"
    css.write_text("body{font-family:serif;line-height:1.45} h1,h2,h3{font-family:serif;color:#1d2b44} "
                   "p{margin:0 0 .5em} figure{margin:1em 0;text-align:center} img{max-width:100%} "
                   "figcaption{font-size:.85em;font-style:italic;color:#555} .ageno{text-transform:uppercase;letter-spacing:.2em;color:#8a1c1c;text-align:center} "
                   ".opener h1,.dates,.lede{text-align:center} .kd b{color:#8a1c1c;margin-right:.4em} .notes{font-size:.85em}", encoding="utf-8")
    subprocess.run(["pandoc", str(src), "-f", "html", "-t", "epub3", "-o", str(epub_path), "--split-level=1", "--toc", "--toc-depth=1",
                    f"--epub-cover-image={cover_jpg}", f"--css={css}", "--metadata", "title=The Twelve Ages of Wales",
                    "--metadata", "author=Ifan Davies", "--metadata", "lang=en-GB"], check=True)


def main():
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    chapters = [age_chapter(i, aid, reads) for i, (aid, reads) in enumerate(BOOK, 1)]
    h = WORK / "book.html"
    h.write_text(assemble(chapters, None), encoding="utf-8")
    render(h, WORK / "pass1.pdf")
    pages, n = page_of_marks(WORK / "pass1.pdf")
    level, base = {}, chapters
    for _ in range(4):   # a chapter that leaves a page nearly empty: set its sources closer and its pictures a little smaller
        new = {max((int(k[2:]) for k, v in pages.items() if k.startswith("CH") and v <= p), default=0)
               for p in sparse_pages(WORK / "pass1.pdf", n)} - {0}
        new = {i for i in new if level.get(i, 0) < 2}
        if not new:
            break
        for i in new:
            level[i] = level.get(i, 0) + 1
        print("tightening chapters", level)
        chapters = [(c[0], c[1], c[2].replace('<section class="notes">', '<section class="notes tight">')
                     .replace('<section class="body">', f'<section class="body tight{level[i]}">')) if i in level else c
                    for i, c in enumerate(base, 1)]
        h.write_text(assemble(chapters, None), encoding="utf-8")
        render(h, WORK / "pass1.pdf")
        pages, n = page_of_marks(WORK / "pass1.pdf")
    print("pages:", n, pages)
    final = re.sub(r"@@(CH\d+|INTRO|CREDITS)@@", "", assemble(chapters, pages))   # markers only for finding pages
    h.write_text(final, encoding="utf-8")
    render(h, OUT)
    set_info(OUT)
    cover = WORK / "cover.jpg"
    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "200", "-jpeg", "-singlefile", str(OUT), str(cover)[:-4]], check=True)
    make_epub(final, OUT.with_suffix(".epub"), cover)
    shutil.copy(cover, OUT.with_name(OUT.stem + "-cover.jpg"))
    print("pictures used:", len(credits_all), "->", OUT)


if __name__ == "__main__":
    main()
