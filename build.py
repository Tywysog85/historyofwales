#!/usr/bin/env python3
"""Build History of Wales into a static site.

Usage:  python3 build.py            -> writes _site/ (for GitHub Pages)
        python3 build.py --artifact -> also writes _artifact/ (preview without a document skeleton)

Environment:
  SITE_URL     public address of the site, ending in /   (default: the GitHub Pages address)
  GOATCOUNTER  your GoatCounter code, e.g. "hanescymru", to switch on visitor statistics
"""
import datetime, hashlib, html, json, math, os, re, sys, shutil, zlib
from xml.sax.saxutils import escape as xesc

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
sys.path.insert(0, SRC)
import data as D  # noqa: E402
import short_reads as SHORT  # noqa: E402
import audit_checks as AUDIT  # noqa: E402  (checks from the 5 Dec 2026 audit)
import read_time as RT  # noqa: E402  (reading-time labels from the page's own words, Ifan 4 Dec 2026)
import titlecheck as TCHK  # noqa: E402
import phone_rows as PROWS  # noqa: E402  (phones: chip rows wrap down the page, never sideways: src/phone_rows.py)
PROWS.check(ROOT)  # stops at once, before the long build
import miles_rule as MILES  # noqa: E402  (miles, never km, on every page: src/miles_rule.py, Ifan 26 Nov 2026)
MILES.check(ROOT)  # stops at once if a distance in km has crept back in
import chieftain_rule as CHIEF  # noqa: E402  (no king or prince called a chieftain, Ifan 21 Dec 2026)
CHIEF.check(ROOT)
import pounds_rule as POUNDS  # noqa: E402  (pounds, never dollars, for money: src/pounds_rule.py, Ifan 15 Dec 2026)
POUNDS.check(ROOT)  # stops at once if a dollar sign before a number has crept into page text
import feelings_rule as FEEL  # noqa: E402  (no feelings in the site's own voice, Ifan 8 Dec 2026: src/feelings_rule.py)
FEEL.warn(ROOT)  # warns only: lines where 'I' says how I feel
import leftover_rule  # noqa: E402
leftover_rule.check(ROOT)  # stops: an editor's instruction left in the text (audit, 29 Dec 2026)
import acts_date_rule as ACTSD  # noqa: E402  (Laws in Wales Acts dated 1535 and 1542: src/acts_date_rule.py, Ifan 7 Dec 2026)
ACTSD.check(ROOT)
import wide_text_rule as WIDE  # noqa: E402  (PC reading text widens with the browser, Ifan 1 Dec 2026: src/wide_text_rule.py)
WIDE.check(ROOT)
import card_borders as CBORD  # noqa: E402
CBORD.check(ROOT)  # every card has the same thin border all round, no thick left edge (src/card_borders.py)
import long as L  # noqa: E402
import towns as TW  # noqa: E402
import photos as PH  # noqa: E402
import eventpages as EP  # noqa: E402
import welshpages as WP  # noqa: E402
import routes as ROUTES  # noqa: E402  (page addresses like /en/places/caernarfon: src/routes.py)
import cites as CITE  # noqa: E402  (sources beside the claims: [[cite:...]] markers, src/cites.py)
import hub_reads as HR  # noqa: E402  (ten-minute stories below Language and Learning and On This Day, src/hub_reads.py)
import linkfix as LF  # noqa: E402  (mends broken links to other websites: src/linkfix.py)
import booklinks as BL  # noqa: E402  (a checked web page for books in the reading lists, src/booklinks.py)
import recon3d as R3D  # noqa: E402  (Ifan's own 3D reconstructions, src/recon3d.py)
import courts as COURTS  # noqa: E402  (more courts in 3D: court-<id>.html, src/courts.py, tools/court-<id>.src.js)
import ride as RIDE  # noqa: E402  (Ride with Glyndŵr, 1400: ride-glyndwr.html, src/ride.py, src/static/ride.js)
import evidence as EVID  # noqa: E402  (evidence labels: archaeology, early chronicle, recorded: src/evidence.py)
import teachpacks as TPK  # noqa: E402  (teacher packs: pack-<age>.html, src/teachpacks.py)  (every page also in Welsh at cy/<page>.html: src/welshpages.py)  (a page for every timeline event: src/eventpages.py)
import gallery as G  # noqa: E402
import gallery_photos as GP  # noqa: E402
import ages as AG  # noqa: E402
import features as F  # noqa: E402
import art as A  # noqa: E402
import places3 as PL3  # noqa: E402  (historic places of importance: their people and links, src/places3.py)
import visit as VS  # noqa: E402  (the Visiting box on place pages and the map card, src/visit.py)
import pictures as PX  # noqa: E402  (a real picture at the top of every page and on its card: src/pictures.py)
import thumbs as TH  # noqa: E402  (small copies of pictures for the cards: src/thumbs.py)
import sharp as SH  # noqa: E402  (no picture drawn bigger than it really is: src/sharp.py)
import emailpics as EMP  # noqa: E402  (JPEG pictures for the weekly email: src/emailpics.py)
import panels as PN  # noqa: E402  (picture backgrounds for the plain panels: src/panels.py)
import namemeaning as NM  # noqa: E402  (the "What the name means" box: src/namemeaning.py, src/namemeaning_more.py)
import thennow as TN  # noqa: E402  (then and now sliders: src/thennow.py, src/static/thennow.js, src/thennow.css)
PX.check()
L.TEACH.update(AG.TEACH)
import ages9 as AG9
import ages12 as AG12  # noqa: E402  (twelve ages: src/ages12.py; data.py has already moved everything)
import whatsnew as WN  # noqa: E402
import royal as RY  # noqa: E402
import trail_rich as TRR  # noqa: E402  (fuller trail pages: the story that joins the stops, src/trail_rich.py)
import realm_rich as RR  # noqa: E402  (fuller kingdom pages: sourced sections after the opening, src/realm_rich.py)
import trees as TR  # noqa: E402
import cymraeg as CYM  # noqa: E402
import saints as SA  # noqa: E402
import saints_rich as SAR  # noqa: E402  (fuller saints' region pages, src/saints_rich.py)
import onthisday as OTD  # noqa: E402
import arthur as AR  # noqa: E402
import mabinogion as MB  # noqa: E402
import bookorder as BO  # noqa: E402  (book lists oldest first)
import literature as LT  # noqa: E402  (literature.html, books.html, triads.html)
import laws as LW  # noqa: E402  (the Laws of Hywel Dda page, laws.html)
import people2 as P2  # noqa: E402
import princes as PRN  # noqa: E402  (the kings and princes of Wales: the block on each of their pages)
import arthur_circle as AC  # noqa: E402  (Arthur's circle: the block on every page of the people of Arthur's story)
import mabinogi_tales as MT  # noqa: E402  (a guide page for each tale of the Mabinogion, mabinogi-<id>.html)
import mabinogi_people as MP  # noqa: E402  (the people of the Mabinogi: the block on each of their pages)
import sets as SETS  # noqa: E402
import seo as SEO  # noqa: E402  (search engine extras for every page)
import added as AD  # noqa: E402  (when each item was added: newest first, "Just added" strips, "New" badges)
import refs as REF  # noqa: E402  (further reading and references for every long read)
import support as SUP  # noqa: E402  (Ko-fi and Patreon buttons, the Shop page: src/support.py)
import bookshop as BKS  # noqa: E402  (Bookshop.org buy links for in-print books, src/bookshop.py)
import refs2 as REF2  # noqa: E402  (the same for every other content page)
import christianity as _CHR  # noqa: E402
REF.REFS.update(_CHR.REFS)  # reading lists for the four long reads on the coming of Christianity
import patrick as _PTR  # noqa: E402
REF.REFS.update(_PTR.REFS)  # reading list for the Saint Patrick long read
import wallace as _WALR  # noqa: E402
REF.REFS.update(_WALR.REFS)  # reading list for the William Wallace long read
import losttribes as _LTR  # noqa: E402
REF.REFS.update(_LTR.REFS)  # reading list for the lost tribes long read
import cromwell as _OCWR  # noqa: E402
REF.REFS.update(_OCWR.REFS)  # reading list for Oliver Cromwell's Welsh roots
import mac as _MACR  # noqa: E402
REF.REFS.update(_MACR.REFS)  # reading lists for the MAC and Free Wales Army long reads
import writers as WRT  # noqa: E402  (the writers who recorded early Wales: their block, long read and reading list)
REF.REFS.update(WRT.REFS)
import bruts as BRT  # noqa: E402  (the Bruts, the chronicles of Wales: long read and reading list)
REF.REFS.update(BRT.REFS)
import hen_ogledd as HO  # noqa: E402  (Yr Hen Ogledd, the Old North: long read, map, the Men of the North block, reading list)
REF.REFS.update(HO.REFS)
import druids as DRU  # noqa: E402  (the Druids long read: reading list)
import related as REL  # noqa: E402  (related reading at the end of every long read)
REF.REFS.update(DRU.REFS)
import stones as ST  # noqa: E402  (the standing stones long read: map pins, reading list)
REF.REFS.update(ST.REFS)
import inscribed as INS  # noqa: E402  (the inscribed stones of Wales: the gallery of every stone, src/inscribed.py)
REF.REFS.update(INS.REFS)
import leylines as LEY  # noqa: E402  (the ley lines long read: OS maps, measured lines, reading list)
REF.REFS.update(LEY.REFS)
import merthyr as MR  # noqa: E402  (Merthyr and the Rising of 1831: the map of the iron town, reading list)
REF.REFS.update(MR.REFS)
import penrhyn_dispute as PDS  # noqa: E402  (the Penrhyn dispute long read: its documents and reading list)
REF.REFS.update(PDS.REFS)
import slate as SLT  # noqa: E402  (How Welsh Slate Roofed the World: its reading list)
REF.REFS.update(SLT.REFS)
import silver as SV  # noqa: E402  (Silver in the hills: its reading list)
REF.REFS.update(SV.REFS)
import constantine as CON  # noqa: E402  (the Croes Naid: its reading list; person pages that link to one another)
REF.REFS.update(CON.REFS)
import treasures as TT  # noqa: E402  (the Thirteen Treasures: its reading list; person pages that point to it)
REF.REFS.update(TT.REFS)
import copper as CU  # noqa: E402  (The Copper Kingdom: its reading list)
REF.REFS.update(CU.REFS)
import copperopolis as CPO  # noqa: E402  (Copperopolis: its reading list)
REF.REFS.update(CPO.REFS)
import drowned as DRV  # noqa: E402  (Water and the drowned valleys: its reading list)
REF.REFS.update(DRV.REFS)
import llanwddyn as LLW  # noqa: E402  (The Drowning of Llanwddyn: its reading list)
REF.REFS.update(LLW.REFS)
import cadgoddeu as CGD  # noqa: E402  (Cad Goddeu, the Battle of the Trees: its reading list)
import andragathius as ANDR  # noqa: E402  (Andragathius, Arthur I: its reading list)
REF.REFS.update(ANDR.REFS)
import two_arthurs as TWOA  # noqa: E402  (The Two King Arthurs: its reading list)
REF.REFS.update(TWOA.REFS)
import arthur_ii as ART2  # noqa: E402  (Arthur II: its reading list)
REF.REFS.update(ART2.REFS)
import earlier_madoc as EMAD  # noqa: E402  (The Earlier Madoc: its reading list)
REF.REFS.update(EMAD.REFS)
import arthurs_battles as ABAT  # noqa: E402  (Arthur's battles: its reading list)
REF.REFS.update(ABAT.REFS)
REF.REFS.update(CGD.REFS)
import wool as WOOL  # noqa: E402  (Wool, flannel and the looms of Wales: its reading list)
REF.REFS.update(WOOL.REFS)
import ww2 as WW2  # noqa: E402  (Wales at War and The Blitz on Wales: their reading lists)
REF.REFS.update(WW2.REFS)
import iron as IRON  # noqa: E402  (Iron and tinplate: its reading list)
REF.REFS.update(IRON.REFS)
import bluebooks as BB  # noqa: E402  (The Blue Books of 1847: its reading list)
REF.REFS.update(BB.REFS)
import bk_llywelyn_conquest as LLC  # noqa: E402  (Llywelyn ap Gruffudd and the Edwardian conquest: its two maps)
import lawsacts as LWA  # noqa: E402  (Law and union: the Laws in Wales Acts, its reading list and its map)
REF.REFS.update(LWA.REFS)
import civilwar as CW  # noqa: E402  (The Civil War in Wales: its reading lists)
REF.REFS.update(CW.REFS)
import peace as PEACE  # noqa: E402  (The voice of Wales for peace: its reading list)
import petitionguide as PGUIDE  # noqa: E402  (Find the women behind the peace petition: its reading list)
REF.REFS.update(PEACE.REFS)
REF.REFS.update(PGUIDE.REFS)
import sunstones as SUNS  # noqa: E402  (Built to the sun: its reading list)
REF.REFS.update(SUNS.REFS)
import againstrome as AGR  # noqa: E402  (Wales against Rome: its reading list)
REF.REFS.update(AGR.REFS)
import firstbritons as FBR  # noqa: E402  (Where the first Britons came from: its reading list)
REF.REFS.update(FBR.REFS)
import pytheas as PYT  # noqa: E402  (Did Pytheas call the Britons Celts?: its reading list)
REF.REFS.update(PYT.REFS)
import firstchurch as FCH  # noqa: E402  (Among the first churches in the world: its reading list)
REF.REFS.update(FCH.REFS)
import firsthome as FHM  # noqa: E402  (The first home of the faith: its reading list)
REF.REFS.update(FHM.REFS)
import worldchangers as WCH  # noqa: E402  (Welsh people who changed the world: its reading list)
REF.REFS.update(WCH.REFS)
import letters as LTRS  # noqa: E402  (The lost letters of Welsh: its reading list)
REF.REFS.update(LTRS.REFS)
import crymychfort as CRYF  # noqa: E402  (The Roman fort near Crymych: its reading list)
REF.REFS.update(CRYF.REFS)
import dictionaries as WDICT  # noqa: E402  (The great Welsh dictionaries: its reading list)
REF.REFS.update(WDICT.REFS)
import readers as RDR  # noqa: E402  (A nation of readers: its reading list)
REF.REFS.update(RDR.REFS)
import glyndwrwar as GWAR  # noqa: E402  (Glyndŵr’s War of Independence and the Pennal Letter: their reading lists)
REF.REFS.update(GWAR.REFS)
import hillforts as HFS  # noqa: E402  (The hill forts of Wales: its reading list)
REF.REFS.update(HFS.REFS)
import dustveil as DUSTV  # noqa: E402  (The dust veil and the Yellow Plague: its reading list)
REF.REFS.update(DUSTV.REFS)
import blackox as BOX  # noqa: E402  (The Black Ox Bank: its reading list)
REF.REFS.update(BOX.REFS)
import llandovery_college as _LLCR  # noqa: E402  (Llandovery College: its reading list)
REF.REFS.update(_LLCR.REFS)
import drovers as DROV  # noqa: E402  (The drovers: the reading lists of its three long reads)
REF.REFS.update(DROV.REFS)
import rebecca as RBC  # noqa: E402  (Rebecca’s Roads: its reading list)
REF.REFS.update(RBC.REFS)
import eisteddfod as EIS  # noqa: E402  (The Eisteddfod: its reading list, map and table of host towns)
REF.REFS.update(EIS.REFS)
import coins as CNS  # noqa: E402  (Coins found in Wales: its reading list)
REF.REFS.update(CNS.REFS)
import longhouse as LHS  # noqa: E402  (The Welsh longhouse: its reading list)
REF.REFS.update(LHS.REFS)
import hallhouse as HHS  # noqa: E402  (The medieval hall-houses: their reading list)
REF.REFS.update(HHS.REFS)
import cottages as COTS  # noqa: E402  (The cottages of Wales: their reading list)
REF.REFS.update(COTS.REFS)
import chapels as CHPS  # noqa: E402  (The chapels of Wales: their reading list)
REF.REFS.update(CHPS.REFS)
import terraces as TERS  # noqa: E402  (The ironworkers' terraces: their reading list)
REF.REFS.update(TERS.REFS)
import gentry as GENS  # noqa: E402  (The great houses of the Welsh gentry: their reading list)
REF.REFS.update(GENS.REFS)
import oldchurches as OCHS  # noqa: E402  (The old churches of Wales: their reading list)
REF.REFS.update(OCHS.REFS)
import oldbooks as OB  # noqa: E402  (the old books of Wales: a page for every book, book-<id>.html)
REF2.PAGES.update(OB.REFS)
import poet_poems as PP  # noqa: E402  (the "Read his poems" box on each poet's page, src/poet_poems.py)
import welshtexts as WT  # noqa: E402  (the old Welsh texts: texts.html and a page for every text that had none, text-<id>.html)
REF2.PAGES.update(WT.REFS)
REF2.PAGES.setdefault("texts", REF2.PAGES.get("books"))
REF2.PAGES.update(AG12.refs(REF2))  # reading lists for the twelve ages (src/ages12.py)
import event_long as EVL  # noqa: E402  (the fuller event pages: src/event_long.py)
EVL.check(D.EVENTS)
for _t, _x in EVL.LONG.items():  # each written-up event has its own reading list, and its own picture at the top
    _h = EP.href(next(ev for ev in D.EVENTS if ev[5] == _t))
    if _x.get("refs"):
        REF2.PAGES[_h[:-5]] = dict(dwb=list(_x.get("dwb", [])), items=list(_x["refs"]))
    _top = _x.get("top") or next(iter(_x.get("figs") or {}), None)
    if _top and _top in (_x.get("figs") or {}):
        _f = _x["figs"][_top]
        PX.EXTRA.setdefault(_f[0], (_f[1], _f[2], _f[3], _f[4], _f[5]))
        PX.PAGE.setdefault(_h, "c:" + _f[0] + (("@" + _x["top_at"]) if _x.get("top_at") else ""))
    elif _top:
        PX.PAGE.setdefault(_h, _top)
import person_long as PRL  # noqa: E402  (the fuller person pages: src/person_long.py)
PRL.grow(lambda k: L.PEOPLE_LONG.get(k) or D.PEOPLE_EXTRA_LONG.get(k))  # the people written up in src/person_grow_*.py
PRL.check(D.PEOPLE)
for _k, _x in PRL.LONG.items():  # each written-up person has their own reading list
    if _x.get("refs"):
        REF2.PAGES[f"person-{_k}"] = dict(dwb=list(_x.get("dwb", [])), items=list(_x["refs"]))
for _ev in D.EVENTS:  # any other event page shows its own place's picture at the top, not the stock picture of its age
    if _ev[10] and "place-" + _ev[10] in GP.GALLERY:
        PX.PAGE.setdefault(EP.href(_ev), "g:place-" + _ev[10])
import authors as AU  # noqa: E402  (the authors on the Books and authors page)
import author_books as AUB  # noqa: E402  (the "Books and writings" box on each author's page, Ifan 20 Nov 2026)
import ylolfa as YLF  # noqa: E402  (Y Lolfa books: the "Y Lolfa" section of the Books and authors page)
import cymroglyphics as CGL  # noqa: E402  (Wilson and Blackett's shop: the "Cymroglyphics" section of the Books and authors page)
F.STORIES = AD.newest("story", F.STORIES)  # long reads: the newest first everywhere (index, home page)
L.TEACH.update(AG9.TEACH)
L.TEACH.update(AG12.TEACH)
for _x in F.STORIES:  # long reads, legends and stories carry an age but no year: move them into the twelve ages
    _x["era"] = AG12.remap("story", _x)
for _x in F.LEGENDS:
    _x["era"] = AG12.remap("legend", _x)
for _x in list(MB.GROUPS) + list(MT.TALES):
    _x["era"] = AG12.remap("tale", _x)
PL3.PEOPLE.update(AG12.PEOPLE)
from urllib.parse import quote as _q

BASE_URL = os.environ.get("SITE_URL", "https://tywysog85.github.io/historyofwales/")
GOATCOUNTER = os.environ.get("GOATCOUNTER", "").strip()
# The weekly email sign-up: the link to the sign-up form made at brevo.com (see SKILLS.md, "The weekly email"). Once it is
# set, a sign-up box appears on the home page, the What's new page and the foot of every page. Empty: the box is not shown.
EMAIL_FORM = os.environ.get("EMAIL_FORM", "").strip() or ""
# Share pictures (tools/cards.py): one per page, made when Pillow is installed (the GitHub build installs it). CARDS=0 skips them.
try:
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import cards as CARDS  # noqa: E402
    with open(CARDS.__file__, "rb") as _fh:   # the code that draws the cards, as loaded: a change to it draws them all again
        import hashlib as _hl
        CARDS_FP = _hl.md5(_fh.read()).hexdigest()
    CARDS_ON = os.environ.get("CARDS", "1") != "0"
except ImportError:
    CARDS_ON = False
CARD_JOBS = {}
# The share pictures live in their own free Cloudflare Pages project, historyofwales-cards, not in the site itself: with
# about 6,400 of them the site passed Cloudflare's 20,000-files-per-upload limit and the 1 PM publish of 30 Nov 2026 failed.
# The build writes them to _cards/ (next to _site/), the PC uploads that folder too (tools/pc_publish.ps1), and every page's
# og:image / twitter:image points here. The two "On this day" squares stay in the site (share/today-*.jpg, not cards/: the /cards/* redirect
# to the cards site broke them, audit 14 Dec 2026), since the page offers them as a download, which only works from the site's own address.
CARDS_URL = (os.environ.get("CARDS_URL", "").strip() or "https://historyofwales-cards.pages.dev").rstrip("/") + "/"
CARDS_OUT = os.path.join(ROOT, "_cards")
FILE_WARN, FILE_STOP = 17_000, 19_500   # Cloudflare Pages takes at most 20,000 files in one upload (free plan)


def card_for(path, title, desc, era=None):
    """Book a share picture for a page (drawn at the end of the build by share_cards()) and return its address, or None
    when there are no share pictures (no Pillow, or CARDS=0): the page then shows og.png."""
    if not CARDS_ON or path == "404.html":
        return None
    CARD_JOBS[path] = (title, desc, era)
    return "cards/" + path[:-5] + ".jpg"
WIKI = "https://en.wikipedia.org/wiki/"


def read(*p):
    with open(os.path.join(SRC, *p), encoding="utf-8") as f:
        return f.read()


def e(s):
    return html.escape(str(s), quote=True)


# The still land pictures' version (hero-land-*.webp?v=): ONE number for the early fetch in head.html and for app.js, so the
# picture is fetched once, not twice under two numbers (Ifan, 18 Dec 2026). Raise it whenever the pictures are retaken.
LAND_V = "5"
head = read("head.html").replace("__LANDV__", LAND_V)
body = read("body.html")
app = read("app.js").replace("__LANDV__", LAND_V)
extra_css = read("extra.css") + read("browse.css") + read("v6.css") + read("onthisday.css") + read("people2.css") + read("weekly.css") + PN.css() + EVID.CSS
import inbrief as IB   # "In Brief" boxes and hidden labels for AI tools (src/inbrief.py, Ifan 7 Dec 2026)
extra_css += IB.CSS
import faqs as FQ   # "Questions People Ask" + FAQPage labels (src/faqs.py, Ifan 7 Dec 2026)
extra_css += FQ.CSS
import piccredits as _PCR_CSS  # noqa: E402  the picture-credit strip's rules live in site.css, not in a <style> in the body (HTML checker)
extra_css += _PCR_CSS.CSS
EVID.check(D.EVENTS, D.PEOPLE)
geo = json.loads(read("geo", "map.json"))
la = json.loads(read("geo", "la.json"))


def _split_la():
    """Cut Powys and Gwynedd into their historic shires, so the Kingdoms map can show Brycheiniog, Meirionnydd and the rest.
    The real old borders, along the Wye and the hills, come from src/geo/shires.json (made by tools/split_shires.py).
    Without that file, straight lines of latitude and longitude are used."""
    import re as _re
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    Y = lambda lat: (maxy - lat) * sc
    X = lambda lon: (lon - minx) * k * sc

    def pts(d):
        return [(float(a), float(b)) for a, b in _re.findall(r"(-?[\d.]+) (-?[\d.]+)", d)]

    def clip(poly, axis, v, keep_less):
        out = []
        for i, p in enumerate(poly):
            q = poly[i - 1]
            pin, qin = (p[axis] < v) == keep_less, (q[axis] < v) == keep_less
            if pin != qin:
                t = (v - q[axis]) / (p[axis] - q[axis])
                out.append((q[0] + (p[0] - q[0]) * t, q[1] + (p[1] - q[1]) * t))
            if pin:
                out.append(p)
        return out

    def path(*polys):
        return " ".join("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in poly) + " Z" for poly in polys if len(poly) > 2)

    shires = os.path.join(SRC, "geo", "shires.json")
    if os.path.exists(shires):   # the real old borders, along the Wye and the hills (made by tools/split_shires.py)
        la.pop("Powys"), la.pop("Gwynedd")
        la.update(json.load(open(shires, encoding="utf-8")))
        return
    powys, gwynedd = pts(la.pop("Powys")), pts(la.pop("Gwynedd"))
    la["Montgomeryshire"] = path(clip(powys, 1, Y(52.42), True))
    la["Radnorshire"] = path(clip(clip(powys, 1, Y(52.42), False), 1, Y(52.12), True))
    la["Brecknockshire"] = path(clip(powys, 1, Y(52.12), False))
    south = clip(gwynedd, 1, Y(52.97), False)
    la["Meirionnydd"] = path(clip(south, 0, X(-4.15), False))
    la["Caernarfonshire"] = path(clip(gwynedd, 1, Y(52.97), True), clip(south, 0, X(-4.15), True))


_split_la()

style = head[head.index("<style>") + 7: head.index("</style>")] + extra_css
symbols = head[head.index('<svg width="0"'): head.index("</svg>", head.index('<svg width="0"')) + 6]
fonts = "".join(re.findall(r'<link [^>]+>', head))

ERA = {x["id"]: x for x in D.ERAS}
PERSON = {p[0]: p for p in D.PEOPLE}
PLACE = {p["id"]: p for p in D.PLACES}
COL = dict(ancient="#d39a62", britons="#b5c46a", roman="#e58fb4", saints="#b9a0ea", kings="#e8c65a", medieval="#f26a62", glyndwr="#d98be0", tudor="#62c6c4", revival="#6cb6e8", industrial="#93a0e0", modern="#7cc495", today="#f59a4a")
ERA_ART = dict(ancient="dolmen", britons="fort", roman="arches", saints="cross", kings="ship", medieval="castle", glyndwr="sword", tudor="book", revival="gorsedd", industrial="pit", modern="terrace", today="senedd")
TRAIL_ART = dict(women="torch", sea="ship", chapel="book", iron="pit")
EVENT_BY_TITLE = {ev[5]: ev for ev in D.EVENTS}


# The logo. Gloock sets the f of "of" almost against the W of "Wales" and leaves a wide gap after "History", so each word is
# nudged to make the two gaps look the same (measured on screen, ink to ink; Ifan, 13 Nov 2026). Hanes Cymru needs nothing.
BRAND = ('<img class="brand-logo" src="logo-64.png" width="32" height="32" alt="">'  # the logo (Ifan chose it, 30 Nov 2026; tools/logo/)
         '<span class="l-en" lang="en">History <span class="b-of">of</span> <span class="b-wales">Wales</span></span>'
         '<span class="l-cy" lang="cy">Hanes Cymru</span>')


def bi(en, cy, tag="span", cls=""):
    if en == cy:
        return e(en)
    c = f" {cls}" if cls else ""
    return f'<{tag} class="l-en{c}" lang="en">{e(en)}</{tag}><{tag} class="l-cy{c}" lang="cy">{e(cy)}</{tag}>'


SEARCH_BTN = '<button type="button" class="search-btn" data-search aria-label="Search‖Chwilio"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>'
SITE = bi("History of Wales", "Hanes Cymru")


def paras(en_list, cy_list, cls="story"):
    # "## Heading" lines become sub-headings (the long age write-ups, e.g. Glyndŵr's Wales in src/ages12.py)
    def one(a):
        return f"<h2>{e(a[3:])}</h2>" if a.startswith("## ") else f"<p>{e(a)}</p>"
    return (f'<div class="{cls} l-en" lang="en">' + "".join(one(a) for a in en_list) + "</div>"
            f'<div class="{cls} l-cy" lang="cy">' + "".join(one(a) for a in cy_list) + "</div>")


def year_label(ev, cy=False):
    y, c, end = ev[1], ev[2], ev[3]
    pre = "c. " if c else ""
    if y < 0:
        return f"{pre}{abs(y):,} {'CC' if cy else 'BC'}"
    if y < 1000:
        return f"{pre}{y} OC" if cy else f"{pre}AD {y}"   # "AD 560", as the pages write it (Ifan, 19 Nov 2026); Welsh keeps "560 OC"
    return f"{pre}{y}" + (f"–{end}" if end else "")


def src(s):
    return f'<a class="src" href="{WIKI}{s}" target="_blank" rel="noopener">{bi("Source", "Ffynhonnell")} ↗<span class="sr-only"> (Wikipedia)</span></a>' if s else ""


# ---------- read further: the Dictionary of Welsh Biography, Coflein, Cadw and the Oxford DNB (tools/fetch_sources.py) ----------
SOURCE_LINKS = json.loads(read("source_links.json")) if os.path.exists(os.path.join(SRC, "source_links.json")) else {}


def _two(href_en, href_cy, en, cy):
    """One link in English and one in Welsh (each shown in its own language)."""
    if href_en == href_cy and en == cy:
        return f'<a href="{e(href_en)}" target="_blank" rel="noopener">{e(en)} ↗</a>'
    return (f'<a class="l-en" lang="en" href="{e(href_en)}" target="_blank" rel="noopener">{e(en)} ↗</a>'
            f'<a class="l-cy" lang="cy" href="{e(href_cy)}" target="_blank" rel="noopener">{e(cy)} ↗</a>')


# The sources tools/fetch_sources.py finds for a person, place or event, in the order they are shown (never Wikipedia).
# key: (English name, Welsh name, how to make the Welsh-language address, or None to use the same one)
SOURCES = {
    "dwb": ("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", lambda u: u.replace("://biography.wales/", "://bywgraffiadur.cymru/")),
    "odnb": ("Oxford Dictionary of National Biography", "Oxford Dictionary of National Biography (Saesneg)", None),
    "histparl": ("The History of Parliament", "The History of Parliament (Saesneg)", None),
    "ukparl": ("UK Parliament", "Senedd y DU (Saesneg)", None),
    "coflein": ("Coflein: the national record of this site", "Coflein: cofnod cenedlaethol y safle hwn", None),
    "cadwm": ("Cadw: scheduled monument record", "Cadw: cofnod yr heneb gofrestredig", None),
    "cadwb": ("Cadw: listed building record", "Cadw: cofnod yr adeilad rhestredig", None),
    "artuk": ("Art UK: their paintings", "Art UK: eu paentiadau (Saesneg)", None),
    "olympedia": ("Olympedia", "Olympedia (Saesneg)", None),
    "athletics": ("World Athletics", "World Athletics (Saesneg)", None),
    "britannica": ("Encyclopaedia Britannica", "Encyclopaedia Britannica (Saesneg)", None),
}


def further(key, wiki, place=None):
    rec = SOURCE_LINKS.get(key, {})
    if place:  # an event at a place also points to that place's own national records, Coflein and Cadw (site audit, November 2026)
        own = SOURCE_LINKS.get(f"place:{place}", {})
        rec = dict(rec, **{k: own[k] for k in ("coflein", "cadwm", "cadwb") if own.get(k) and not rec.get(k)})
    links = []
    for k, (en, cy, to_cy) in SOURCES.items():
        if rec.get(k):
            u = rec[k]
            links.append(_two(u, to_cy(u) if to_cy else u, en, cy))
    # No Wikipedia button: Ifan asked for proper sources only (November 2026, EDITORIAL.md "No Wikipedia").
    if not links:
        return ""
    return f'<div class="further no-print"><p class="eyebrow">{bi("Sources and further reading", "Ffynonellau a darllen pellach")}</p><p>{"".join(links)}</p></div>'


# ---------- shared head tags ----------
def head_tags(title, desc, path, og_type="website", image=None):
    url = BASE_URL + path
    title, desc = SEO.tidy_title(SEO.title_for(path, title)), SEO.tidy_desc(SEO.DESCS.get(path, desc))
    t = (f'<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n<link rel="canonical" href="{url}">\n'
         '<meta name="theme-color" content="#0e1118">\n<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
         '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n<link rel="manifest" href="manifest.webmanifest">\n'
         f'<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n'
         f'<meta property="og:type" content="{og_type}">\n<meta property="og:url" content="{url}">\n<meta property="og:site_name" content="History of Wales">\n'
         f'<meta property="og:image" content="{BASE_URL}{image or "og.png"}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{e(title)}">\n'
         '<meta property="og:locale" content="en_GB">\n<meta property="og:locale:alternate" content="cy_GB">\n'
         f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:image" content="{BASE_URL}{image or "og.png"}">\n<meta name="twitter:image:alt" content="{e(title)}">\n'
         f'<link rel="alternate" type="application/atom+xml" title="History of Wales: what’s new and on this day" href="{BASE_URL}feed.xml">\n'
         + SEO.verify_tags())   # search engines' ownership codes (SITE_VERIFY in src/seo.py)
    return t


def _static_fp(name):
    """A fingerprint of a file in src/static, for its ?v= number: it changes whenever the file does, so a browser that
    kept the old copy fetches the new one at once (a fixed number left people seeing old text for up to ten minutes)."""
    import hashlib
    with open(os.path.join(SRC, "static", name), "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()[:10]


TAIL_JS = (f'<script src="site.js?v={_static_fp("site.js")}" defer></script>\n<script src="search.js?v={_static_fp("search.js")}" defer></script>\n'
           '<script>if("serviceWorker" in navigator&&location.protocol==="https:"){addEventListener("load",function(){navigator.serviceWorker.register("sw.js").catch(function(){})})}</script>\n'
           + (f'<script data-goatcounter="https://{GOATCOUNTER}.goatcounter.com/count" async src="https://gc.zgo.at/count.js"></script>\n' if GOATCOUNTER else ""))

LANG_BOOT = '<script>(function(){var h=document.documentElement;h.classList.add("js");setTimeout(function(){if(!window.__site)h.classList.add("rv-all")},2500);try{if(localStorage.getItem("hc-lang")==="cy"){h.classList.add("cy");h.lang="cy"}}catch(e){}})()</script>'
# LANG_TOGGLE swaps the words in place. Only pages without a Welsh twin keep it (the 404 page); welshpages.split() swaps it
# for links to the other language's address. The choice is saved only when a reader presses a button, never just by visiting.
LANG_TOGGLE = '''<script>(function(){var d=document.documentElement;function s(l,k){d.classList.toggle("cy",l==="cy");d.lang=l;document.getElementById("lang-en").setAttribute("aria-pressed",l==="en");document.getElementById("lang-cy").setAttribute("aria-pressed",l==="cy");if(k)try{localStorage.setItem("hc-lang",l)}catch(e){}}
s(d.classList.contains("cy")?"cy":"en");document.getElementById("lang-en").onclick=function(){s("en",1)};document.getElementById("lang-cy").onclick=function(){s("cy",1)}})()</script>'''
LANG_JS = LANG_TOGGLE + '''
<script>(function(){var d=document.documentElement;
document.addEventListener("click",function(ev){var p=ev.target.closest("[data-print]");if(p){var v=p.dataset.print,one=(v==="day"||v==="pupil"||v==="teacher")&&p.closest("section"),bc=v==="day"?["print-one"]:v==="pupil"?["print-sheets","print-pupil"]:v==="teacher"?["print-sheets","print-answers"]:[];if(one){one.classList.add("print-me");bc.forEach(function(c){document.body.classList.add(c)});addEventListener("afterprint",function(){one.classList.remove("print-me");bc.forEach(function(c){document.body.classList.remove(c)})},{once:true})}window.print();return}var b=ev.target.closest("[data-copy]");if(!b)return;var u=new URL(b.dataset.copy,location.href).href,o=b.innerHTML;var cy=d.classList.contains("cy"),no=function(){var x=b.parentNode.querySelector(".copy-fallback");if(!x){x=document.createElement("span");x.className="copy-fallback";x.style.cssText="display:block;margin-top:.4rem";b.parentNode.insertBefore(x,b.nextSibling)}x.innerHTML='<span role="status">'+(cy?"Copïwch y ddolen hon:":"Copy this link:")+'</span> <input type="text" readonly style="width:100%;max-width:36rem;font:inherit">';var i=x.querySelector("input");i.value=u;i.setAttribute("aria-label",cy?"Dolen i\u2019r dudalen hon":"Link to this page");i.focus();i.select()};try{if(!navigator.clipboard)return no();navigator.clipboard.writeText(u).then(function(){b.textContent=cy?"Wedi copïo":"Copied";setTimeout(function(){b.innerHTML=o},1600)},no)}catch(e){no()}});})();</script>'''

PRINT_CSS = """
.sr-only { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap }
.skip { position: absolute; left: -9999px; top: 0; z-index: 50; background: var(--ink); color: var(--night); padding: .6rem 1rem; border-radius: 0 0 8px 0 }
.skip:focus { left: 0 }
@media print {
  :root { --night: #fff; --slate: #fff; --slate-2: #f2f2f2; --ink: #111; --muted: #444; --line: #bbb; color-scheme: light }
  body { background: #fff; color: #111; font-size: 11pt }
  .nav, footer, .no-print, .pager, .era-hero svg.ill, .toast { display: none !important }
  section { padding-block: 12pt !important; break-inside: avoid-page }
  .sheet-print { break-before: page }
  body.print-sheets section:not(.print-me), body.print-sheets .era-hero { display: none !important }
  body.print-sheets .print-me .sheet-print:first-of-type { break-before: auto }
  body.print-pupil details.answers-key { display: none !important }
  a { color: #111; text-decoration: none }
  /* screen effects off on paper: no glows or shadows, and the hero's pale words made dark (outside review, 19 Nov 2026) */
  *, *::before, *::after { text-shadow: none !important; box-shadow: none !important }
  .era-hero, .era-hero.has-art { background: #fff !important; color: #111 !important; padding-block: 0 10pt !important }
  .era-hero h1, .era-hero.has-art h1 { color: #111 !important; font-size: 26pt !important; max-width: none; animation: none !important; opacity: 1 !important }
  .era-hero .lede, .era-hero.has-art .lede, .era-hero .span, .era-hero .crumbs, .era-hero .crumbs a { color: #222 !important; animation: none !important }
  h2, h3, .sub-h { break-after: avoid; page-break-after: avoid }
  b, strong { color: #000 }
}
"""


# the row of links in the top bar on wide screens; the rest of the site is in the Menu, in groups
# The top bar (Ifan, 23 Nov 2026): Ages, Timeline, Library, Literature, Long reads, People, Places and Kingdoms, Scheduled
# Monuments Map (renamed from Map and Places, Ifan 23 Nov 2026), Legends, left to right,
# the same order in both languages. Play and Learn Welsh stay in the Menu.
NAV_TOP = [("index.html#chapters", "The Twelve Ages", "Y Deuddeg Oes"), ("timeline.html", "Timeline", "Llinell amser"), ("library.html", "Library", "Llyfrgell"),
           ("literature.html", "Literature", "Llenyddiaeth"), ("stories.html", "Long reads", "Erthyglau"), ("people.html", "People", "Pobl"),
           ("map.html", "Places and Kingdoms", "Lleoedd a Theyrnasoedd"), ("sites.html", "Scheduled Monuments Map", "Map Henebion Cofrestredig"), ("legends.html", "Legends", "Chwedlau")]
# The Menu's big list, simpler for newcomers (outside navigation review, Ifan 28 Nov 2026, items 3 and 4): Start Here and
# Browse by Topic near the top, then the Ages, the Timeline, People, Places, Books and Stories; each with a short line on
# what is there. Literature and the two maps stay one tap away under their headings below.
NAV_BIG = [("wales-in-10.html", "Start Here", "Dechrau Yma", "Wales in 10 minutes, then where to go next", "Cymru mewn 10 munud, yna ble i fynd nesaf"),
           ("topics.html", "Browse by Topic", "Pori fesul Pwnc", "Mining, sport, women, faith, castles and more", "Mwyngloddio, chwaraeon, menywod, ffydd, cestyll a mwy"),
           ("index.html#chapters", "The Twelve Ages", "Y Deuddeg Oes", "The whole story, age by age", "Yr hanes cyfan, fesul oes"),
           ("timeline.html", "Timeline", "Llinell amser", "Every event, year by year", "Pob digwyddiad, fesul blwyddyn"),
           ("people.html", "People", "Pobl", "Kings, saints, poets and heroes", "Brenhinoedd, seintiau, beirdd ac arwyr"),
           ("explore-places.html", "Places", "Lleoedd", "Your town, castles, maps and days out", "Eich tref, cestyll, mapiau a diwrnodau allan"),
           ("stories.html", "Long Reads", "Erthyglau", "The big stories, told in full", "Y straeon mawr, yn llawn"),
           ("library.html", "Library", "Llyfrgell", "The old Welsh books in full", "Yr hen lyfrau Cymraeg yn llawn"),
           ("legends.html", "Legends", "Chwedlau", "Arthur, the Mabinogi and the old stories", "Arthur, y Mabinogi a’r hen straeon"),
           ("welsh.html", "Learn Welsh", "Dysgu Cymraeg", "First words of Cymraeg", "Geiriau cyntaf y Gymraeg"),
           ("play.html", "Play", "Chwarae", "Quizzes and games", "Cwisiau a gemau")]
NAV_TOP_CY = [h for h, a, b in NAV_TOP]  # same order as English (Ifan, 23 Nov 2026)
# The Menu's big list: the top bar plus Ages, Play and Learn Welsh ("Cymraeg" read as "switch to Welsh", Ifan 19 Nov 2026), sorted per language in nav()
NAV_MAIN = NAV_TOP + [("play.html", "Play", "Chwarae"), ("welsh.html", "Learn Welsh", "Dysgu Cymraeg")]


def cy_key(w):
    """Sort key for the Welsh alphabet: ch, dd, ff, ng, ll, ph, rh, th are single letters."""
    order = ["a", "b", "c", "ch", "d", "dd", "e", "f", "ff", "g", "ng", "h", "i", "j", "l", "ll", "m", "n", "o", "p", "ph", "r", "rh", "s", "t", "th", "u", "w", "y"]
    w, out = w.lower(), []
    while w:
        two = w[:2]
        if two in order and two != w[:1]:
            out.append(order.index(two)); w = w[2:]
        else:
            out.append(order.index(w[0]) if w[0] in order else 100 + ord(w[0])); w = w[1:]
    return out
# the fourteen "Books and authors" topic pages, listed under it in the Menu (Ifan, 21 Nov 2026)
BA_TOPICS = [("start", "Start here: the whole story", "Dechrau yma: yr hanes cyfan"), ("britons", "The Britons and Rome", "Y Brythoniaid a Rhufain"), ("kings", "Kings, kingdoms and the Old North", "Brenhinoedd, teyrnasoedd a’r Hen Ogledd"),
             ("saints", "Saints, learning and faith", "Seintiau, dysg a ffydd"), ("law", "The laws of Hywel Dda", "Cyfreithiau Hywel Dda"), ("princes", "Princes, castles and Owain Glyndŵr", "Tywysogion, cestyll ac Owain Glyndŵr"),
             ("tudor", "From the Tudors to the Methodists", "O’r Tuduriaid i’r Methodistiaid"), ("industry", "Iron, coal, slate and the sea", "Haearn, glo, llechi a’r môr"), ("modern", "Modern Wales and the Welsh abroad", "Cymru fodern a’r Cymry ar wasgar"),
             ("life", "Women and everyday life", "Menywod a bywyd bob dydd"), ("lit", "Poets, old books and legends", "Beirdd, hen lyfrau a chwedlau"), ("lang", "The Welsh language, names and places", "Yr iaith Gymraeg, enwau a lleoedd"), ("online", "Online", "Ar-lein"), "book-of-llandaff", "renaissance-houses-glamorgan-gwent", "great-church-rebuilding", "old-fields-of-north-wales", "meredith-jones-mapmaker", "breconshire-commons-enclosure", "saints-of-arthurs-age", "beating-the-bounds-tretower-crickhowell"]
# the Menu's side panel: (heading EN, heading CY, links)
NAV_GROUPS = [
    # Start Here first, ahead of the ages, so a newcomer meets it first on a phone (outside navigation review, Ifan 28 Nov 2026)
    # Order (Ifan, 30 Nov 2026): first visit, then exploring, then daily things, then the community; The Twelve Ages before Timeline
    ("Start Here", "Dechrau Yma", [("about.html", "About this site", "Am y wefan hon"),
                         ("wales-in-10.html", "Wales in 10 minutes", "Cymru mewn 10 munud"),
                         ("timeline.html", "Timeline", "Llinell amser"),
                         ("a-z.html", "The A to Z of Welsh history", "A i Y hanes Cymru"),
                         ("reference.html", "Look it up", "Chwilio’r hanes"),
                         ("questions.html", "Quick answers", "Atebion cyflym"),
                         ("browse.html", "Browse everything", "Pori popeth"),
                         ("journey.html", "Your journey", "Eich taith"),
                         ("onthisday.html", "On this day", "Ar y dydd hwn"),
                         ("today.html", "Today’s picture to share", "Llun heddiw i’w rannu"),
                         ("whatsnew.html", "What’s new", "Beth sy’n newydd"),
                         ("shop.html", "Shop and support the site", "Siop a chefnogi’r wefan")]),
    # the twelve ages, each with its dates, so a newcomer can tell the Age of Kings from the Age of Princes (Ifan, 2026-11-12)
    ("The twelve ages", "Y deuddeg oes", [(f'era-{x["id"]}.html', x["en"], x["cy"], x["spanEn"], x["spanCy"]) for x in D.ERAS]),
    # Menu order and groups (Ifan, 14 Dec 2026): Start Here, Twelve Ages, People, Places, Maps and Days Out, Topics, Long Reads,
    # Books and Sources, Language and Learning, 3D and Pictures, News and Community, Play last. Places and Maps split in two;
    # Legends joins Topics; Overseas to People, Houses to Places, Look it up/Quick answers/Your journey to Start Here (Ifan 17 Dec 2026). the Mabinogion and the Triads sit with the old texts; Ride with Glyndŵr is under Play.
    # Stories Overview to Topics by Legends, Welsh surnames to People, the Library named as such (Ifan, 23 Dec 2026).
    ("People", "Pobl", [("people.html", "People", "Pobl"),
                         ("kings-chart.html", "Who ruled Wales when?", "Pwy oedd yn rheoli Cymru, a phryd?"),
                         ("kings.html", "Kings and princes", "Brenhinoedd a thywysogion"),
                         ("family-trees.html", "Royal family trees", "Coed teulu brenhinol"),
                         ("saints.html", "Saints of Wales", "Seintiau Cymru"),
                         ("sport.html", "Sport in Wales", "Chwaraeon yng Nghymru"),
                         ("family-history.html", "Your Welsh family", "Eich teulu Cymreig"),
                         ("names.html", "Welsh surnames", "Cyfenwau Cymreig"),
                         ("welsh-overseas.html", "The Welsh overseas", "Y Cymry tramor")]),
    ("Places", "Lleoedd", [("explore-places.html", "Places Overview", "Trosolwg o’r Lleoedd"),
                         ("map.html", "Places and Kingdoms", "Lleoedd a Theyrnasoedd"),
                         ("cantrefi.html", "The Cantrefi of Wales", "Cantrefi Cymru"),
                         ("royal-palaces.html", "The Royal Palaces of Wales", "Llysoedd Brenhinol Cymru"),
                         ("towns.html", "Towns and villages", "Trefi a phentrefi"),
                         ("castles.html", "Castles of Wales", "Cestyll Cymru"),
                         ("topic-buildings.html", "Houses and buildings", "Tai ac adeiladau"),
                         ("churches.html", "Cathedrals, Abbeys and Churches", "Eglwysi Cadeiriol, Abatai ac Eglwysi"),
                         ("monuments.html", "Monuments of Wales", "Henebion Cymru"),
                         ("dams-and-reservoirs.html", "Dams and Reservoirs", "Argaeau a Chronfeydd Dŵr"),
                         ("museums.html", "Museums", "Amgueddfeydd"),
                         ("universities.html", "Universities and Colleges", "Prifysgolion a Cholegau")]),
    ("Maps and Days Out", "Mapiau a Diwrnodau Allan", [("maps.html", "Maps through time", "Mapiau drwy’r oesoedd"),
                         ("town-place-name-map.html", "Place-Name Map", "Map Enwau Lleoedd"),
                         ("sites.html", "Scheduled Monuments Map", "Map Henebion Cofrestredig"),
                         ("visit.html", "Plan a day out", "Cynllunio diwrnod allan"),
                         ("trails.html", "Themed trails", "Llwybrau thema"),
                         ("then-and-now.html", "Then and now", "Ddoe a heddiw")]),
    ("Topics", "Pynciau", [("topics.html", "Browse by topic", "Pori fesul pwnc"),
                         ("battles.html", "Battles of Wales", "Brwydrau Cymru"),
                         ("laws.html", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda"),
                         ("laws-of-wales.html", "Laws Made for Wales", "Deddfau a Wnaed i Gymru"),
                         ("remedies.html", "Welsh Remedies", "Meddyginiaethau Cymreig"),
                         ("symbols.html", "Symbols and traditions", "Symbolau a thraddodiadau"),
                         ("legends.html", "Legends", "Chwedlau"),
                         ("explore-stories.html", "Stories Overview", "Trosolwg o’r Straeon"),
                         ("firsts.html", "Welsh world firsts", "Cymru oedd y cyntaf")]),
    ("Long Reads", "Erthyglau", [("stories.html", "All long reads", "Pob erthygl"),
                         ("local-stories.html", "Local Stories", "Straeon Lleol")]),
    ("Books and Sources", "Llyfrau a Ffynonellau", [("explore-books.html", "Books Overview", "Trosolwg o’r Llyfrau"),
                         ("manuscripts.html", "Medieval manuscripts", "Llawysgrifau canoloesol"),
                         ("library.html", "The Library: old books in full", "Y Llyfrgell: hen lyfrau yn llawn"),
                         ("texts.html", "The old Welsh texts", "Yr hen destunau Cymraeg"),
                         ("mabinogion.html", "The Mabinogion", "Y Mabinogion"),
                         ("triads.html", "The Welsh Triads", "Trioedd Ynys Prydain"),
                         ("books.html", "The great books of Wales", "Llyfrau mawr Cymru"),
                         ("documents.html", "Sources and key documents", "Ffynonellau a dogfennau allweddol"),
                         ("archives.html", "Archives and sources", "Archifau a ffynonellau"),
                         ("literature.html", "Welsh literature", "Llenyddiaeth Gymraeg"),
                         ("books-and-authors.html", "Books and authors", "Llyfrau ac awduron"),
                         ("further-reading.html", "Further reading", "Darllen pellach"),
                         ("online-sources.html", "The best websites on Welsh history", "Y gwefannau gorau ar hanes Cymru")]),
    ("Language and Learning", "Iaith a Dysgu", [("explore-learning.html", "Learning Overview", "Trosolwg o’r Dysgu"),
                         ("index.html#language", "The Welsh language", "Yr iaith Gymraeg"),
                         ("welsh.html", "Learn Welsh", "Dysgu Cymraeg"),
                         ("teachers.html", "For teachers", "I athrawon"),
                         ("school-trails.html", "School Trails and Quizzes", "Llwybrau a Chwisiau Ysgol")]),
    ("In 3D and Pictures", "Mewn 3D a Lluniau", [("explore-3d.html", "3D and Pictures Overview", "Trosolwg 3D a Lluniau"), ("courts.html", "Wales in 3D", "Cymru mewn 3D"),
                         ("gallery.html", "Photo gallery", "Oriel luniau"), ("videos.html", "Videos", "Fideos"),
                         ("picture-credits.html", "Picture credits", "Cydnabod y lluniau")]),
    ("News and Community", "Newyddion a Chymuned", [("wales-today.html", "Wales Today: news and politics", "Cymru Heddiw: newyddion a gwleidyddiaeth"),
                         ("forum.html", "The forum: ask and share", "Y fforwm: gofyn a rhannu")]),
    ("Play", "Chwarae", [("play.html", "All games", "Pob gêm"), ("daily.html", "Daily challenge", "Her y dydd"), ("quiz.html", "Quizzes", "Cwisiau"), ("weekly-quiz.html", "The weekly quiz", "Cwis yr wythnos"),
                         ("map-game.html", "Where in Wales?", "Ble yng Nghymru?"), ("pairs.html", "Word pairs", "Parau geiriau"), ("hero.html", "Which figure from history are you?", "Pa ffigwr o hanes ydych chi?"),
                         ("ride-glyndwr.html", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400")]),
]
NAV_MORE = [x[:3] for g in NAV_GROUPS for x in g[2] if len(x) != 4]  # the same links as one flat list
SEARCH_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
TIMELINE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><circle cx="6" cy="12" r="2.2" fill="currentColor"/><circle cx="12" cy="12" r="2.2" fill="currentColor"/><circle cx="18" cy="12" r="2.2" fill="currentColor"/><path d="M6 6v3M12 15v3M18 6v3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
# Ages: three stacked layers, like the layers of time
AGES_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 2 8l10 5 10-5-10-5Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="m2 12 10 5 10-5M2 16l10 5 10-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
MAP_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4 3 6.5v13.5l6-2.5 6 2.5 6-2.5V4l-6 2.5L9 4Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 4v13.5M15 6.5V20" stroke="currentColor" stroke-width="2"/></svg>'


def search_field():
    """The big search box on the home page and the Timeline, People and Map pages (Ifan, 17 Nov 2026: make search
    impossible to miss). It is a button that looks like a box: a tap opens the site search (src/static/search.js)."""
    return (f'<button type="button" class="sfield" data-search aria-label="Search the whole site‖Chwilio’r wefan gyfan">{SEARCH_SVG}'
            f'<span class="sf-ph" data-nosnippet>{bi("Search people, places, castles, battles, dates…", "Chwilio pobl, lleoedd, cestyll, brwydrau, dyddiadau…")}</span>'
            '<kbd aria-hidden="true">/</kbd></button>'
            # With scripts off the search cannot run: the box gives way to the A–Z of every page (site review, 14 Dec 2026)
            f'<noscript><a class="sfield" href="browse.html">{SEARCH_SVG}<span class="sf-ph" data-nosnippet>{bi("Search needs JavaScript: browse every page, A to Z", "Mae angen JavaScript i chwilio: porwch bob tudalen, A i Y")}</span></a></noscript>')


# ---------- what's new, the email sign-up and the news feed (src/whatsnew.py) ----------
def _news_date(d, cy=False):
    y, m, dd = (int(x) for x in d.split("-"))
    if cy:
        return f"{dd} {MONTHS_CY[m - 1]} {y}"
    return f"{dd} {datetime.date(y, m, dd).strftime('%B')} {y}"


MONTHS_CY = ["Ionawr", "Chwefror", "Mawrth", "Ebrill", "Mai", "Mehefin", "Gorffennaf", "Awst", "Medi", "Hydref", "Tachwedd", "Rhagfyr"]


def follow_box(where):
    """The weekly email sign-up when a Brevo form is set; otherwise the ways to follow that need no account.

    The sign-up happens right here on the page: site.js sends the form to Brevo in the background and shows the thank-you
    in its place, so nobody is taken to Brevo's own page. Without JavaScript the form still posts to Brevo the plain way.
    email_address_check is Brevo's trap for robots (people never see it, so it stays empty)."""
    if EMAIL_FORM:
        return (f'<div class="follow follow-{where}"><p class="f-h">{bi("This week in Welsh history", "Yr wythnos hon yn hanes Cymru")}</p>'
                f'<p class="f-sub">{bi("One short email every Monday: the anniversaries of the week ahead and anything new on the site. Free, and you can leave at any time.", "Un e-bost byr bob dydd Llun: pen-blwyddi’r wythnos i ddod ac unrhyw beth newydd ar y wefan. Am ddim, a gallwch adael unrhyw bryd.")}</p>'
                f'<form class="f-form" action="{e(EMAIL_FORM)}" method="post" data-signup>'
                f'<div class="f-row"><label class="f-field"><span class="vh">{bi("Your email address", "Eich cyfeiriad e-bost")}</span>'
                f'<input type="email" name="EMAIL" required autocomplete="email" inputmode="email" placeholder="you@example.com"></label>'
                f'<input class="f-trap" type="text" name="email_address_check" value="" tabindex="-1" autocomplete="off" aria-hidden="true">'
                f'<input type="hidden" name="locale" value="en">'
                f'<button class="btn solid" type="submit">{bi("Sign up", "Ymuno")}</button></div>'
                f'<p class="f-msg" role="status" aria-live="polite"></p></form>'
                f'<p class="f-priv">{bi("I use your address only to send this email, and Brevo sends it for me.", "Dim ond i anfon yr e-bost hwn y defnyddiaf eich cyfeiriad, a Brevo sy’n ei anfon ar fy rhan.")} <a href="about.html#privacy">{bi("Privacy", "Preifatrwydd")}</a></p>'
                f'<a class="f-more" href="whatsnew.html">{bi("See what’s new on the site", "Gweld beth sy’n newydd ar y wefan")} →</a></div>')
    return (f'<div class="follow follow-{where}"><p class="f-h">{bi("Keep up with the site", "Dilynwch y wefan")}</p>'
            f'<p class="f-sub">{bi("New history is added every week. See what has arrived, or follow the news feed in any feed reader.", "Mae hanes newydd yn cael ei ychwanegu bob wythnos. Gwelwch beth sydd wedi cyrraedd, neu dilynwch y ffrwd newyddion mewn unrhyw ddarllenydd ffrydiau.")}</p>'
            f'<div class="f-row"><a class="btn solid" href="whatsnew.html">{bi("What’s new", "Beth sy’n newydd")}</a><a class="btn" href="feed.xml">{bi("News feed", "Ffrwd newyddion")}</a></div></div>')


_NEWS_TITLES = {}


def _old_name(addr):
    """'events/the-swansea-blitz' -> 'event-the-swansea-blitz.html' (the page names the build uses)."""
    sec, _, slug = addr.partition("/")
    pre = {v[0]: k for k, v in ROUTES.SECTIONS.items()}[sec]
    return f"{pre}-{slug}.html"


def news_pages(d, link, te=""):
    """The pages a line of What’s new names: its own list by date, link and title (two lines of one day can share a link,
    review list 5, no. 69), else its dated list, else the list for its link (src/whatsnew.py GROUPS)."""
    return (te and WN.GROUPS.get(f"{d}|{link}|{te}")) or WN.GROUPS.get(f"{d}|{link}") or WN.batch_pages(f"{d}|{link}") or WN.GROUPS.get(link, [])


def news_titles(link, d="", te=""):
    """[(page name, (English title, Welsh title))] for every page a grouped line of What’s new names."""
    names = [_old_name(a) for a in news_pages(d, link, te)]
    if not names:
        return []
    if not _NEWS_TITLES:
        _NEWS_TITLES.update({x["u"]: (x["t"], x["c"]) for x in search_index()})
    def one(nm):
        t = _NEWS_TITLES.get(nm)
        if not t:
            raise SystemExit(f"src/whatsnew.py GROUPS: no page title found for {nm}")
        if nm.startswith("library-"):   # a Library part's search title carries its other-language name: "Bede on the Britons (Beda ...)"
            t = tuple(re.sub(r"\s*\([^()]*\)$", "", x) for x in t)
        return nm, t
    return [one(nm) for nm in names]


def news_group(link, d="", te=""):
    """Under a grouped line of What’s new, every page it names, each a link (site check, 24 Nov 2026)."""
    items = news_titles(link, d, te)
    if not items:
        return ""
    k = len(items)
    return (f'<details class="n-group"><summary>{bi(f"The {k} pages in this update", f"Y {k} tudalen yn y diweddariad hwn")}</summary>'
            f'<ul>{"".join(f"<li><a href={chr(34)}{nm}{chr(34)}>{bi(*t)}</a></li>" for nm, t in items)}</ul></details>')


def news_item(n, big=False):
    d, te, tc, se, sc, link = n
    pic = card_pic(link)
    pic = f'<span class="n-pic" aria-hidden="true">{pic_img(pic)}</span>' if pic else ""
    k = len(news_pages(d, link, te))
    # on the home page a grouped line says how many pages it brings and opens the list of them (outside navigation review, Ifan 28 Nov 2026)
    more = "" if big or k < 2 else f'<a class="n-more" href="{"whatsnew.html" if n in WN.NEWS[:WN_LATEST] else _wn_part(d)}#n-{link[:-5]}">{bi(f"See all {k} pages in this update", f"Gweld pob un o’r {k} tudalen yn y diweddariad hwn")} →</a>'
    return (f'<li class="news-item{" has-pic" if pic else ""}" data-date="{d}" data-nid="{e(link)}"{f" id={chr(34)}n-{link[:-5]}{chr(34)}" if big else ""}><a href="{link}">{pic}<span class="n-date">{bi(_news_date(d), _news_date(d, True))}</span>'
            f'<span class="n-t">{bi(te, tc)}</span>' + (f'<span class="n-s">{bi(se, sc)}</span>' if big else "") + "</a>" + (news_group(link, d, te) if big else more) + "</li>")


def news_strip():
    return (f'<div class="news-row one rv"><div class="news-box"><p class="eyebrow">{bi("New on the site", "Newydd ar y wefan")}</p>'
            f'<ul class="news-list">{"".join(news_item(n) for n in WN.NEWS[:3])}</ul>'
            f'<a class="n-all" href="whatsnew.html">{bi("Everything that is new", "Popeth sy’n newydd")} →</a></div></div>')  # "Keep up with the site" is in the footer of every page, so not here as well


WN_LATEST = 40   # lines of What's new on its own page; older ones are on a page for each week (site review, 4 Dec 2026)


def _wn_part(d):
    """The archive page a line dated "YYYY-MM-DD" is on: the page of its week, named by the Monday (whatsnew-2026-11-23.html)."""
    day = datetime.date.fromisoformat(d[:10])
    return f"whatsnew-{(day - datetime.timedelta(days=day.weekday())).isoformat()}.html"


def _wn_part_name(part, cy=False):
    day = datetime.date.fromisoformat(part[9:19])
    mon = MONTHS[day.month - 1][1 if cy else 0]
    return f"Wythnos {day.day} {mon} {day.year}" if cy else f"Week of {day.day} {mon} {day.year}"


def whatsnew_pages():
    """whatsnew.html (the newest WN_LATEST lines and a list of the older pages) and whatsnew-YYYY-MM-DD.html, every line of
    one week, newest first. Before 4 December 2026 every line was on one page of almost 900 KB."""
    parts = {}
    for n in WN.NEWS:
        parts.setdefault(_wn_part(n[0]), []).append(n)
    order = sorted(parts, reverse=True)
    for p in order:   # each takes What's new's own picture
        PX.PAGE.setdefault(p, PX.PAGE["whatsnew.html"])
    def archive(here=None):
        return (f'<nav class="wn-arch" aria-label="Earlier updates‖Diweddariadau cynharach"><h2 class="sub-h">{bi("Every update, by date", "Pob diweddariad, fesul dyddiad")}</h2><ul>'
                + "".join(f'<li><a href="{p}"{" aria-current=page" if p == here else ""}>{bi(_wn_part_name(p), _wn_part_name(p, True))}</a> <span>{bi(f"{len(parts[p])} updates", f"{len(parts[p])} diweddariad")}</span></li>' for p in order)
                + "</ul></nav>")
    out = {}
    lede = ("New pages and major updates, long reads, legends and games, newest first.", "Tudalennau newydd a diweddariadau mawr, erthyglau, chwedlau a gemau, y mwyaf newydd yn gyntaf.")
    main = (hero("today", f'<a href="index.html">{SITE}</a>', "book", "What’s new", "Beth sy’n newydd", "New on History of Wales", "Newydd ar Hanes Cymru", *lede, art="senedd")
            + section(f'<p class="more-row"><a class="btn" href="wales-today.html">{bi("Wales Today: news and politics", "Cymru Heddiw: newyddion a gwleidyddiaeth")} →</a></p>'
                      f'<div class="news-page"><ul class="news-list big">{"".join(news_item(n, True) for n in WN.NEWS[:WN_LATEST])}</ul>'
                      f'{archive()}{follow_box("page")}</div>', top=True))  # the YesCymru headlines moved to Wales Today (wales-today.html, Ifan, 3 Dec 2026)
    out["whatsnew.html"] = page("whatsnew.html", "What’s new · History of Wales", "Everything new on History of Wales: new pages, long reads, legends, people and games, newest first.", main,
                                era="today", og_type="website", active="whatsnew.html")
    for i, p in enumerate(order):
        en, cy = _wn_part_name(p), _wn_part_name(p, True)
        pager = ('<div class="pager">' + (f'<a class="btn" href="{order[i - 1]}">← {bi(_wn_part_name(order[i - 1]), _wn_part_name(order[i - 1], True))}</a>' if i else "")
                 + f'<a class="btn" href="whatsnew.html">{bi("The newest updates", "Y diweddariadau diweddaraf")}</a>'
                 + (f'<a class="btn" href="{order[i + 1]}">{bi(_wn_part_name(order[i + 1]), _wn_part_name(order[i + 1], True))} →</a>' if i + 1 < len(order) else "") + "</div>")
        main = (hero("today", f'<a href="index.html">{SITE}</a> / <a href="whatsnew.html">{bi("What’s new", "Beth sy’n newydd")}</a>', "book", "What’s new", "Beth sy’n newydd",
                     f"New on the Site, {en}", f"Newydd ar y wefan, {cy}",
                     f"The {len(parts[p])} updates to the site in the {en[:1].lower() + en[1:]}: new pages, long reads, legends and games, newest first.",
                     f"Y {len(parts[p])} diweddariad i’r wefan yn {cy[:1].lower() + cy[1:]}: tudalennau, erthyglau, chwedlau a gemau newydd, y mwyaf newydd yn gyntaf.", art="senedd")
                + section(f'<div class="news-page"><ul class="news-list big">{"".join(news_item(n, True) for n in parts[p])}</ul>{pager}{archive(p)}</div>', top=True))
        out[p] = page(p, f"What’s new, {en} · History of Wales", f"Everything added to History of Wales in the {en[:1].lower() + en[1:]}: new pages, long reads, legends, people and games.", main,
                      era="today", og_type="website", active="whatsnew.html")
    return out


def wales_today_page():
    """Wales Today / Cymru Heddiw (Ifan, 3 Dec 2026): news and politics of Wales now, YesCymru's headlines and Will Hayward's
    Substack posts, headline links only (src/forum.py politics_section). Its own Menu line after What's New."""
    main = (hero("today", f'<a href="index.html">{SITE}</a>', "book", "Wales Today", "Cymru Heddiw", "News and Politics", "Newyddion a Gwleidyddiaeth",
                 "A selection of news and views on Wales today, from YesCymru, the journalist Will Hayward, Nation.Cymru, Golwg360 and the Senedd itself, refreshed every time the site is published.",
                 "Detholiad o newyddion a safbwyntiau am Gymru heddiw, gan YesCymru, y newyddiadurwr Will Hayward, Nation.Cymru, Golwg360 a’r Senedd ei hun, wedi’u diweddaru bob tro y cyhoeddir y wefan.", art="senedd")
            + section(f'<div id="wales-today">{FORUM.politics_section()}</div>'
                      f'<p class="more-row"><a class="btn" href="whatsnew.html">{bi("What’s new on the site", "Beth sy’n newydd ar y wefan")} →</a>'
                      f'<a class="btn" href="era-today.html">{bi("The story of Wales today", "Hanes Cymru heddiw")} →</a></p>', top=True))
    return page("wales-today.html", "Wales Today: News and Politics · History of Wales",
                "The latest news and politics of Wales: headlines from YesCymru and Will Hayward’s newsletter on Wales and Welsh politics.", main,
                era="today", og_type="website", active="wales-today.html")


def news_ids():
    """A permanent, different Atom <id> and time for each line of NEWS (site check, 24 Nov 2026: seven ids were shared).
    The id is the date and link, as it always was; when two lines share both, the later ones get -2, -3... counted from
    the oldest, so adding lines at the top never changes an id already sent, and each gets its own minute past noon."""
    seen, out = {}, {}
    for k in range(len(WN.NEWS) - 1, -1, -1):
        d, link = WN.NEWS[k][0], WN.NEWS[k][5]
        n = seen[(d, link)] = seen.get((d, link), 0) + 1
        hm = WN.TIMES.get(f"{d}|{link}")   # when it went live, where known; else noon (outside recheck, 8 Dec 2026)
        out[k] = (f"{d}-{link}" + ("" if n == 1 else f"-{n}"), f"{d}T{hm}:{n - 1:02d}Z" if hm else f"{d}T12:{n - 1:02d}:00Z")
    ids = [v[0] for v in out.values()]
    assert len(ids) == len(set(ids)), "two news lines would share a feed id"
    return out


def feed_xml(otd, cy=False):
    """An Atom feed: today's anniversaries (the site is rebuilt every morning) and everything new, for feed readers and email
    services. cy=True: the Welsh feed (feed-cy.xml), with the Welsh titles, words and pages (site check, 24 Nov 2026)."""
    now = datetime.datetime.now(datetime.timezone.utc)
    md = now.strftime("%m-%d")
    today = [r for r in otd if r[0] == md]
    pre = "cy/" if cy else ""
    entries = []
    if today:
        body = "".join(f"<p><b>{xesc(str(r[1]) + ': ' if r[1] is not None else '')}{xesc(r[4] if cy else r[3])}.</b> {xesc(r[6] if cy else r[5])}</p>" for r in today)
        stamp = now.strftime("%Y-%m-%dT06:00:00Z")
        title = (f"Ar y dydd hwn yn hanes Cymru: {now.day} {MONTHS_CY[now.month - 1]}" if cy else f"On this day in Welsh history: {now.day} {now.strftime('%B')}")
        # the link opens the day itself in the year's calendar (site check, 24 Nov 2026); the id stays as it was
        entries.append((title, f"{BASE_URL}{pre}{otd_href(md)}", f"{BASE_URL}{pre}onthisday.html#{now.strftime('%Y-%m-%d')}", stamp, body))
    ids = news_ids()
    for k, (d, te, tc, se, sc, link) in enumerate(WN.NEWS):
        nid, when = ids[k]
        body = f"<p>{xesc(sc if cy else se)}</p>"
        group = news_titles(link, d, te)   # a grouped line lists every page it brings, not just its main link (outside recheck, 8 Dec 2026)
        if group:
            body += "<ul>" + "".join(f'<li><a href="{xesc(BASE_URL + pre + nm)}">{xesc(t[1] if cy else t[0])}</a></li>' for nm, t in group) + "</ul>"
        entries.append((tc if cy else te, BASE_URL + pre + link, f"{BASE_URL}{pre}whatsnew.html#{nid}", when, body))
    updated = max(x[3] for x in entries)
    name = "feed-cy.xml" if cy else "feed.xml"
    out = [f'<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom" xml:lang="{"cy" if cy else "en-GB"}">',
           f"<title>{'Hanes Cymru' if cy else 'History of Wales'}</title>",
           f"<subtitle>{'Newydd ar y wefan, a’r dydd hwn yn hanes Cymru' if cy else 'New on the site, and this day in Welsh history'}</subtitle>",
           f'<link href="{BASE_URL}{pre}"/>', f'<link rel="self" href="{BASE_URL}{name}"/>', f"<id>{BASE_URL}{pre}</id>", f"<updated>{updated}</updated>",
           f"<author><name>{'Hanes Cymru' if cy else 'History of Wales'}</name></author>", f"<icon>{BASE_URL}icon-192.png</icon>"]
    for t, link, i, when, body in entries:
        out.append(f'<entry><title>{xesc(t)}</title><link href="{xesc(link)}"/><id>{xesc(i)}</id><published>{when}</published><updated>{when}</updated><content type="html">{xesc(body)}</content></entry>')
    return "\n".join(out) + "\n</feed>\n"


def nav(active="", skip="#main", home=False):
    def li(h, a, b, n=None):
        num = f'<span class="n">{n:02d}</span>' if n else ""
        return f'<li><a href="{h}"{" class=on aria-current=page" if active == h else ""}>{num}{bi(a, b)}</a></li>'

    def li_more(h, a, b, de=None, dc=None):
        if de == "sub":   # one of the Books and authors topics, set in under it
            return f'<li class="m-sub"><a href="{h}"{" class=on aria-current=page" if active == h else ""}>{bi(a, b)}</a></li>'
        if de is None:
            return li(h, a, b)
        return f'<li><a href="{h}"{" class=on aria-current=page" if active == h else ""}>{bi(a, b)} <span class="m-dates">{bi(de, dc)}</span></a></li>'
    def li_one(h, t, lang):
        two = " two" if len(t) > 16 else ""   # the long map names fold onto two lines so every topic still fits the bar (23 Nov 2026)
        return f'<li class="l-{lang}{two}" lang="{lang}"><a href="{h}"{" class=on aria-current=page" if active == h else ""}>{e(t)}</a></li>'
    top_cy = {h: (h, a, b) for h, a, b in NAV_TOP}
    # The row of section links in the top bar is gone (Ifan, 23 Nov 2026): every one is in the Menu's big list
    main = "".join(li_one(h, a, "en") for h, a, b in NAV_TOP) + "".join(li_one(h, top_cy[h][2], "cy") for h in NAV_TOP_CY)
    # The Menu's big list (what phones see first): Home, then every top-bar link plus Ages, Play and Learn Welsh, A to Z in each language (Ifan, 20 Nov 2026)
    # Home, Ages and Timeline first (Ifan, 23 Nov 2026). Phones show the same 12 as PC, Play included (Ifan, 4 Dec 2026).
    def big_one(h, t, why, lang, n):
        return (f'<li class="l-{lang}" lang="{lang}"><a href="{h}"{" class=on aria-current=page" if active == h else ""}><span class="n">{n:02d}</span>'
                f'<span class="m-t">{e(t)}<small class="m-why">{e(why)}</small></span></a></li>')
    # Home first, then NAV_BIG in the same order in both languages (outside navigation review, Ifan 28 Nov 2026)
    big = li("index.html", "Home", "Hafan", 1) + "".join(big_one(h, a, de, "en", i + 2) for i, (h, a, b, de, dc) in enumerate(NAV_BIG))
    big += "".join(big_one(h, b, dc, "cy", i + 2) for i, (h, a, b, de, dc) in enumerate(NAV_BIG))
    # Each group is a <details>, open in the HTML so every link shows on wide screens and without JavaScript.
    # On phones site.js folds all but Explore and Read (Read open so What’s new shows, Ifan 18 Nov 2026), so the twelve ages and the rest are one tap each (Ifan, 17 Nov 2026).
    more = "".join(f'<details class="menu-group{" mg-ages" if links and len(links[0]) == 5 else ""}" open><summary class="eyebrow">{bi(ge, gc)}</summary><ul class="menu-more">' + "".join(li_more(*x) for x in links) + "</ul></details>" for ge, gc, links in NAV_GROUPS)
    # Phones get a bar along the bottom with the four things people reach for most: Search, The Twelve Ages, Timeline and Menu (Ifan, 23 Nov 2026; The Twelve Ages before Timeline everywhere, Ifan 30 Nov 2026).
    def tab(h, a, b, icon):
        return f'<a class="tb" href="{h}"{" aria-current=page" if active == h else ""}>{icon}<span data-nosnippet>{bi(a, b)}</span></a>'
    tabbar = ('<nav class="tabbar" aria-label="Quick links‖Dolenni cyflym">'
              f'<button type="button" class="tb" data-search>{SEARCH_SVG}<span data-nosnippet>{bi("Search", "Chwilio")}</span></button>'
              f'<noscript><a class="tb" href="browse.html">{SEARCH_SVG}<span data-nosnippet>{bi("Browse", "Pori")}</span></a></noscript>'
              + tab("index.html#chapters", "The Twelve Ages", "Y Deuddeg Oes", AGES_SVG) + tab("timeline.html", "Timeline", "Llinell amser", TIMELINE_SVG) +
              f'<a class="tb" href="browse.html" data-menu aria-controls="menu"><span class="bars" aria-hidden="true"><i></i><i></i></span><span data-nosnippet>{bi("Menu", "Dewislen")}</span></a></nav>')
    # Both Menu controls are links to Browse everything, so they still work when scripts do not run (audits, 23 and 24 Nov 2026); site.js opens the menu instead
    return (f'<a class="skip" href="{skip}"><span data-nosnippet>{bi("Skip to content", "Neidio i’r cynnwys")}</span></a><div class="progress" aria-hidden="true"><i id="progress"></i></div>'
            f'<nav class="nav" aria-label="Main‖Prif ddewislen"><div class="wrap" data-nosnippet>' + f'<a class="brand" href="index.html">{BRAND}</a>' +
            f'<a class="journey-chip" href="journey.html" id="journey-chip" data-total="{JOURNEY_TOTAL}" title="Your journey: the ages, people, places, stories and legends you have read‖Eich taith: yr oesoedd, y bobl, y lleoedd, y straeon a’r chwedlau a ddarllenoch" aria-label="0 pages visited: your journey‖0 tudalen wedi’u hagor: eich taith"><span class="jc-ring"><svg viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15" class="tr"/><circle cx="18" cy="18" r="15" class="fg" id="journey-ring" stroke-dasharray="0 94.25"/></svg><b id="journey-n">0</b></span><span class="jc-l" aria-hidden="true">{bi("pages visited", "tudalen wedi’u hagor")}</span></a>'
            f'<button type="button" class="search-btn" data-search aria-label="Search‖Chwilio">{SEARCH_SVG}<span class="sb-l" aria-hidden="true">{bi("Search", "Chwilio")}</span><span class="sb-ph" aria-hidden="true">{bi("Search people, places, dates…", "Chwilio pobl, lleoedd, dyddiadau…")}</span></button>'
            f'<noscript><a class="search-btn" href="browse.html" aria-label="Browse every page, A to Z‖Pori pob tudalen, A i Y">{SEARCH_SVG}</a></noscript>'
             '<div class="lang" role="group" aria-label="Language‖Iaith"><button type="button" id="lang-en" aria-pressed="true">EN</button><button type="button" id="lang-cy" aria-pressed="false">CY</button></div>'
            f'<a class="menu-btn" id="menu-btn" href="browse.html" aria-controls="menu" aria-label="Menu‖Dewislen" data-news="{WN.NEWS[0][0]}" data-news-id="{e(WN.NEWS[0][5])}"><span class="bars" aria-hidden="true"><i></i><i></i></span>{bi("Menu", "Dewislen")}</a></div></nav>'
            f'<div class="menu" id="menu" hidden data-nosnippet><div class="wrap"><ul class="menu-big">{big}</ul><div class="menu-side"><div class="menu-groups">{more}</div>'
            f'<p class="menu-note">{bi("230,000 years of history, in English and Cymraeg.", "230,000 o flynyddoedd o hanes, yn Gymraeg ac yn Saesneg.")}</p></div>'
            # Ifan, 30 Nov 2026: the newsletter, Support the Site and Diolch at the very bottom of the Menu too, same order as the footer
            f'<div class="menu-foot">{follow_box("menu")}{SUP.foot_box()}<p class="big">Diolch<span>.</span></p>'
            f'<p class="foot-tag">{bi("Thank you for reading. Wales is a small country with a long memory; this site is a way in.", "Diolch am ddarllen. Gwlad fach â chof hir yw Cymru; ffordd i mewn yw’r wefan hon.")}</p></div></div></div>' + tabbar)


# Name shown in the copyright line at the bottom of every page.
COPYRIGHT_OWNER = "History of Wales"
COPYRIGHT_OWNER_CY = "Hanes Cymru"


def footer():
    import about as AB  # noqa: E402  (imported lower down too; the footer is built earlier)
    import urllib.parse
    # "Report a mistake on this page": an email with the page filled in; site.js puts in the address the reader is really on
    report = ("mailto:" + AB.CORRECTIONS_EMAIL + "?" + urllib.parse.urlencode(
        {"subject": "Correction: History of Wales", "body": f"Page: {BASE_URL}\n\nWhat is wrong:\n\n\nWhere I read the right answer (a book, a source or a link), if you have one:\n\n"},
        quote_via=urllib.parse.quote)) if AB.CORRECTIONS_EMAIL else "about.html#corrections"

    def col(title_en, title_cy, links):
        return f'<details class="fcol" open><summary class="eyebrow">{bi(title_en, title_cy)}</summary><ul>' + "".join((f'<li><a href="{e(report)}" data-report>{bi(a, b)}</a></li>' if h == "report" else f'<li><a href="{h}">{bi(a, b)}</a></li>') for h, a, b in links) + "</ul></details>"
    # Each list is a <details>, open in the HTML so every link shows on wide screens and without JavaScript.
    # On phones site.js closes them, so the footer is four tappable headings instead of 1,600 px of links.
    eras_col = (f'<details class="fcol" open><summary class="eyebrow">{bi("The twelve ages", "Y deuddeg oes")}</summary><ul>' + "".join(
        f'<li><a href="era-{x["id"]}.html">{bi(x["en"], x["cy"])} <span class="m-dates">{bi(x["spanEn"], x["spanCy"])}</span></a></li>' for x in D.ERAS) + "</ul></details>")
    explore = [("timeline.html", "Timeline", "Llinell amser"), ("map.html", "Map of Wales", "Map Cymru"), ("people.html", "People", "Pobl"), ("firsts.html", "Welsh world firsts", "Cymru oedd y cyntaf"), ("kings.html", "Kings and princes", "Brenhinoedd a thywysogion"), ("kings-chart.html", "Who ruled Wales when?", "Pwy oedd yn rheoli Cymru, a phryd?"), ("family-trees.html", "Royal family trees", "Coed teulu brenhinol"), ("family-history.html", "Your Welsh family", "Eich teulu Cymreig"), ("saints.html", "Saints of Wales", "Seintiau Cymru"), ("castles.html", "Castles of Wales", "Cestyll Cymru"), ("royal-palaces.html", "The Royal Palaces of Wales", "Llysoedd Brenhinol Cymru"), ("cantrefi.html", "The Cantrefi of Wales", "Cantrefi Cymru"), ("churches.html", "Cathedrals, Abbeys and Churches", "Eglwysi Cadeiriol, Abatai ac Eglwysi"), ("dams-and-reservoirs.html", "Dams and Reservoirs", "Argaeau a Chronfeydd Dŵr"), ("monuments.html", "Monuments of Wales", "Henebion Cymru"), ("museums.html", "Museums of Wales", "Amgueddfeydd Cymru"), ("universities.html", "Universities and Colleges", "Prifysgolion a Cholegau"), ("local-stories.html", "Local stories", "Straeon lleol"), ("visit.html", "Plan a day out", "Cynllunio diwrnod allan"), ("trails.html", "Themed trails", "Llwybrau thema"),
               ("towns.html", "Towns and villages", "Trefi a phentrefi"), ("town-place-name-map.html", "The place-name map", "Map enwau lleoedd"), ("courts.html", "Wales in 3D", "Cymru mewn 3D"), ("topic-buildings.html", "Houses and buildings", "Tai ac adeiladau"), ("browse.html", "Browse everything, A to Z", "Pori popeth, A i Y"), ("reference.html", "Look it up", "Chwilio’r hanes"), ("topics.html", "Browse by topic", "Pori fesul pwnc"),
               ("gallery.html", "Photo gallery", "Oriel luniau"), ("then-and-now.html", "Then and now", "Ddoe a heddiw"), ("onthisday.html", "On this day", "Ar y dydd hwn"), ("index.html#language", "The Welsh language", "Yr iaith Gymraeg"), ("welsh.html", "Learn Welsh", "Dysgu Cymraeg")]
    read = [("whatsnew.html", "What’s new", "Beth sy’n newydd"), ("wales-today.html", "Wales Today: news and politics", "Cymru Heddiw: newyddion a gwleidyddiaeth"), ("stories.html", "Long reads", "Erthyglau"), ("legends.html", "Legends", "Chwedlau"), ("mabinogion.html", "The Mabinogion", "Y Mabinogion"), ("laws.html", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda"), ("laws-of-wales.html", "Laws made for Wales", "Deddfau a wnaed i Gymru"), ("literature.html", "Welsh literature", "Llenyddiaeth Gymraeg"), ("books.html", "The great books of Wales", "Llyfrau mawr Cymru"), ("manuscripts.html", "Medieval manuscripts", "Llawysgrifau canoloesol"), ("texts.html", "The old Welsh texts", "Yr hen destunau Cymraeg"), ("library.html", "The old books in full", "Yr hen lyfrau yn llawn"), ("triads.html", "The Welsh Triads", "Trioedd Ynys Prydain"), ("symbols.html", "Symbols and traditions", "Symbolau a thraddodiadau"),
            ("teachers.html", "For teachers", "I athrawon"), ("school-trails.html", "School trails and quizzes", "Llwybrau a chwisiau ysgol"), ("index.html#sources", "Sources", "Ffynonellau"), ("further-reading.html", "Further reading", "Darllen pellach"), ("archives.html", "Archives and sources", "Archifau a ffynonellau"), ("videos.html", "Videos", "Fideos"),
            ("about.html", "About this site", "Am y wefan hon"), ("forum.html", "The forum", "Y fforwm"), ("picture-credits.html", "Picture credits", "Cydnabod y lluniau"), ("report", "Report a mistake on this page", "Rhoi gwybod am gamgymeriad ar y dudalen hon"), ("about.html#corrections", "How I put mistakes right", "Sut rwy’n cywiro camgymeriadau"), ("accessibility.html", "Accessibility", "Hygyrchedd")]
    play = [("daily.html", "Daily challenge", "Her y dydd"), ("quiz.html", "Quiz", "Cwis"), ("map-game.html", "Where in Wales?", "Ble yng Nghymru?"), ("names.html", "Welsh names", "Enwau Cymraeg"),
            ("play.html", "All games", "Pob gêm"), ("journey.html", "Your journey", "Eich taith")]
    yr = datetime.date.today().year
    yrs = "2026" if yr <= 2026 else f"2026–{yr}"
    # The text is shared under Creative Commons BY-NC 4.0 so schools and teachers may reuse it; photos keep their own licences.
    cc = '<a rel="license noopener" href="https://creativecommons.org/licenses/by-nc/4.0/" target="_blank">'  # the copy lines below are HTML, not escaped
    copy_en = (f"© {yrs} {COPYRIGHT_OWNER}. The text of this site is shared under a {cc}Creative Commons Attribution-NonCommercial 4.0 licence (CC BY-NC 4.0)</a>: "
               f"you may share, print and adapt it for any non-commercial use, such as in schools, as long as you credit {COPYRIGHT_OWNER}, link to the page and the licence, and say if you made changes. "
               "Photographs belong to their own creators and are used under their own licences, shown with each one.")
    copy_cy = (f"© {yrs} {COPYRIGHT_OWNER_CY}. Rhennir testun y wefan hon dan {cc}drwydded Creative Commons Cydnabyddiaeth-AnFasnachol 4.0 (CC BY-NC 4.0)</a>: "
               f"gallwch ei rannu, ei argraffu a’i addasu at unrhyw ddefnydd anfasnachol, megis mewn ysgolion, cyn belled â’ch bod yn cydnabod {COPYRIGHT_OWNER_CY}, yn rhoi dolen i’r dudalen ac i’r drwydded, ac yn dweud os newidioch chi rywbeth. "
               "Mae’r ffotograffau yn eiddo i’w crewyr eu hunain ac fe’u defnyddir dan eu trwyddedau eu hunain, a ddangosir gyda phob un.")
    return ('<footer class="site-foot"><div class="wrap" data-nosnippet><div class="foot-top">'
            f'{follow_box("foot")}{SUP.foot_card()}<p class="big">Diolch<span>.</span></p>'
            f'<p class="foot-tag">{bi("Thank you for reading. Wales is a small country with a long memory; this site is a way in.", "Diolch am ddarllen. Gwlad fach â chof hir yw Cymru; ffordd i mewn yw’r wefan hon.")}</p></div>'
            f'<div class="foot-cols">{eras_col}{col("Explore", "Archwilio", explore)}{col("Read", "Darllen", read)}{col("Play", "Chwarae", play)}</div>'
            f'<div class="foot-base"><span>{bi("History of Wales · Hanes Cymru", "Hanes Cymru · History of Wales")}</span>'
            f'<span>{bi("Sources are shown beside the claims they back and listed at the foot of each page. Dates marked c. are approximate. Original illustrations; photographs from Wikimedia Commons, credited on each page.", "Dangosir y ffynonellau wrth ymyl yr honiadau a gefnogant a’u rhestru ar waelod pob tudalen. Dyddiadau bras yw’r rhai a nodir c. Darluniau gwreiddiol; ffotograffau o Wikimedia Commons, gyda chydnabyddiaeth ar bob tudalen.")}</span></div><p class="foot-copy"><span class="l-en" lang="en">{copy_en}</span><span class="l-cy" lang="cy">{copy_cy}</span></p></div></footer>'
            f'<button type="button" class="to-top" id="to-top" aria-label="Back to top‖Yn ôl i’r brig" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></button>')


_ID = re.compile(r'(\sid=")([^"]+)(")')
DUP_IDS = []   # pages whose ids repeated (made unique below); the build reports them


def unique_ids(path, html):
    """Every id once per page: a repeat becomes name-2, name-3..., so #links still reach the first one (outside review, 20 Nov 2026).
    A number already used by another id on the page is passed over, so an id written as name-2 keeps its address (item 18, 23 Dec 2026)."""
    seen = {}
    parts = re.split(r"(<script\b.*?</script>)", html, flags=re.S)   # ids written inside scripts are left alone
    taken = {m.group(2) for x in parts if not x.startswith("<script") for m in _ID.finditer(x)}
    def fix(m):
        k = m.group(2)
        n = seen.get(k, 0) + 1
        if n > 1:
            while f"{k}-{n}" in taken:
                n += 1
            taken.add(f"{k}-{n}")
        seen[k] = n
        return m.group(0) if n == 1 else f"{m.group(1)}{k}-{n}{m.group(3)}"
    out = "".join(x if x.startswith("<script") else _ID.sub(fix, x) for x in parts)
    if out != html:
        DUP_IDS.append(path)
    return out


def unique_titles_en(pages):
    """Two English pages with one title (Sulien and Sulien Sant, a long read and its text, the parts of a library book):
    each says what it is, so tabs, bookmarks and search results tell them apart (outside review, 20 Nov 2026)."""
    TT = re.compile(r"<title>(.*?)</title>", re.S)
    sfx = " · History of Wales"
    def set_title(doc, t):
        doc = TT.sub(lambda m: "<title>" + html.escape(t, quote=False) + "</title>", doc, count=1)
        return re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{html.escape(t)}">', doc, count=1)
    def h1_en(doc):
        m = re.search(r"<h1[^>]*>(.*?)</h1>", doc, re.S)
        if not m:
            return ""
        en = re.search(r'class="l-en[^"]*" lang="en">(.*?)</span>', m.group(1), re.S)
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", en.group(1) if en else m.group(1)))).strip()
    seen = {}
    for name, doc in pages.items():
        m = TT.search(doc)
        if m:
            seen.setdefault(html.unescape(m.group(1)), []).append(name)
    for t, names in seen.items():
        if len(names) < 2:
            continue
        base = t[: -len(sfx)] if t.endswith(sfx) else t
        base = base.rstrip("…").rstrip()
        for name in names:
            h = h1_en(pages[name])
            if name.startswith("person-") and name.endswith("-sant.html"):
                new = base + ", saint"
            elif name.startswith("text-") and any(n.startswith("story-") for n in names):
                new = base + ": the text"
            elif h and re.search(r" \(\d+ of \d+\)$", h):   # "Gildas, On the Ruin of Britain (2 of 3)": say which part
                new = h.replace(" (", ", part ", 1).rstrip(")")
            elif h and h.lower().startswith(base.lower()) and len(h) > len(base):
                new = h
            elif h and h.lower() not in base.lower():
                new = f"{h} · {base}" if len(f"{h} · {base}") <= 65 else h   # too long: the cut would take the h1 off again
            else:   # the parts of one library book, or poems in one series: the part number or the poem's first words
                d = re.search(r'<meta name="description" content="([^"]*)"', pages[name])
                d = html.unescape(d.group(1)) if d else ""
                part = re.search(r"\((\d+) of (\d+)\)", d) or re.search(r", part (\d+)\b", d)
                first = re.match(r"‘([^’]{4,40})’", d)
                if part:
                    new = f"{base}, part {part.group(1)}" + (f" of {part.group(2)}" if part.lastindex == 2 else "")
                elif first:
                    new = f"{base}: ‘{first.group(1)}’"
                else:
                    continue
            pages[name] = set_title(pages[name], SEO.tidy_title(new + (sfx if t.endswith(sfx) else "")))


def page(path, title, desc, main_html, era=None, og_type="article", ld=None, active="", track="", extra="", cy=None):
    """cy=(Welsh title, Welsh description) for the cy/ twin's <title> and description (either may be None)."""
    box = full_lists_box(path, era)
    if box and "<!--full-lists-->" in main_html:   # a topic guide: lower down, after its own subject (outside navigation review, Ifan 28 Nov 2026)
        main_html = main_html.replace("<!--full-lists-->", box, 1)
    elif box:  # the Full Lists cards just under the heading (lists_grid above)
        k = main_html.find("</header>")
        main_html = main_html[:k + 9] + box + main_html[k + 9:] if k >= 0 else box + main_html
    if cy:
        SEO.CY[path] = cy
    main_html = PX.dress(path, era, main_html)
    rf = LIB.top_btn(path)   # the big "Read it in full" button just under the title (src/library.py, Ifan 19 Nov 2026)
    if rf:   # in the title block, under the line that sums the page up, so it shows on the first screen
        i = main_html.find('<p class="lede">')
        j = main_html.find("</p>", i) + 4 if i >= 0 and i < main_html.find("</header>") else -1
        if j < 4:
            j = main_html.find('<p class="share-row">')
        main_html = (main_html[:j] + rf + main_html[j:]) if j >= 0 else (f'<section class="tight"><div class="wrap narrow">{rf}</div></section>' + main_html)
    card = card_for(path, title, desc, era)
    first = first_published(path)
    ld_html = SEO.ld_script(SEO.page_ld(BASE_URL, path, title, desc, og_type, ld, main_html, card, published=first))
    if og_type in ("article", "profile", "place"):
        main_html += read_next(path, era, main_html)
    rk, rintro = page_refs(path)
    if rk and not path.startswith("story-") and path != "wales-in-10.html":
        main_html += f'<section class="tight page-refs"><div class="wrap narrow">{refs_block(rk, rintro)}</div></section>'
    if path != "404.html":
        main_html += AB.page_info(path, title, first, cite=og_type == "article")   # written by, first published, last updated, report a mistake (src/about.py)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{head_tags(title, desc, path, og_type, card)}{LANG_BOOT}
{fonts}
<style>{style}{PRINT_CSS}</style>
{ld_html}
</head>
<body{f' data-era="{era}"' if era else ""}{f' data-track="{track}"' if track else ""}>
{symbols}
{nav(active)}
<main id="main">
{main_html}
</main>
{footer()}
{LANG_JS}
{TAIL_JS}{extra}</body>
</html>
'''


FIRST_KIND = (("story-", "story"), ("legend-", "legend"), ("person-", "person"), ("place-", "place"))


# src/added.json was filled in from git history, which only goes back to 11 November 2026: items already on the site
# then all carry that first time, which is not their real first day, so they show no "First published" date.
ADDED_BASELINE = min((w for d in AD.DATA.values() for w in d.values()), default="")


def first_published(path):
    """The date a long read, legend, person or place first went up (src/added.json), or None for other pages."""
    for pre, kind in FIRST_KIND:
        if path.startswith(pre):
            when = AD.DATA.get(kind, {}).get(path[len(pre):-5])
            if not when or when == ADDED_BASELINE:
                return None
            day = _uk_day(when)
            # one record for the date (site review, 4 Dec 2026: What's New said 3 December, the page 4 December): when What's
            # New announces the page within three days of its first build, the page, its structured data and What's New agree
            news = _NEWS_DAY.get(path)
            # a What's New line two or more days AFTER the first build announces a grown page, never its first day (audit, 17 Dec 2026, M11)
            gap = (datetime.date.fromisoformat(news) - datetime.date.fromisoformat(day)).days if news else None
            if news and -3 <= gap <= 1:
                return news
            return day
    return None


def _uk_day(iso):
    """The calendar date in Wales (summer time included) of a UTC time from src/added.json."""
    try:
        import daily as _dly
        t = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return t.astimezone(_dly._WALES).date().isoformat()
    except Exception:   # noqa: BLE001
        return iso[:10]


_NEWS_DAY = {}
for _n in WN.NEWS:   # the first (newest-first list, so the last seen is the earliest) What's New date that links each page
    if len(_n) > 5 and isinstance(_n[5], str) and _n[5].endswith(".html"):
        _NEWS_DAY[_n[5]] = _n[0]


def hero(era_id, crumbs, ill, eyebrow_en, eyebrow_cy, h_en, h_cy, sub_en="", sub_cy="", art=None, extra="", photo=False):
    bg = f'<div class="hero-art">{(photo and A.photo_scene(art)) or A.scene(art, COL[era_id])}</div>' if art else ""
    icon = "" if art else f'<svg class="ill" aria-hidden="true"><use href="#i-{ill}"/></svg>'
    return (f'<header class="era-hero{" has-art" if art else ""}" data-era="{era_id}">{bg}<div class="wrap"><p class="crumbs">{crumbs}</p>'
            f'{icon}<p class="span">{bi(eyebrow_en, eyebrow_cy)}</p>'
            f'<h1>{bi(h_en, h_cy)}</h1>' + (f'<p class="lede">{bi(sub_en, sub_cy)}</p>' if sub_en else "") + extra + SHARE_BTN + "</div></header>")


SHARE_BTN = ('<p class="share-row"><button type="button" class="share-btn" data-share><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12v7a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-7M12 3v12M7 8l5-5 5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
             + bi("Share", "Rhannu") + "</button></p>")


def section(inner, title_en=None, title_cy=None, top=False):
    h = f'<h2 class="sub-h">{bi(title_en, title_cy)}</h2>' if title_en else ""
    cls = "" if top else ' class="tight"'
    return f'<section{cls}><div class="wrap">{h}{inner}</div></section>'


EVI = {ev: i for i, ev in enumerate(D.EVENTS)}
COMMONS = "https://commons.wikimedia.org/wiki/"


# Photos kept on the site by tools/fetch_photos.py: Commons file name -> [id, width, height]
LOCAL_PHOTOS = json.loads(read("photo_files.json")) if os.path.exists(os.path.join(SRC, "photo_files.json")) else {}


def photo_url(f, w=1200):
    if f in LOCAL_PHOTOS:  # our own copy: faster, and it can never disappear from Wikimedia
        return f"photos/{LOCAL_PHOTOS[f][0]}{'-s' if w <= 640 else ''}.webp"
    return f"{COMMONS}Special:FilePath/{_q(f, safe='')}?width={w}"


def place_ph(pid):
    """Picture for a place on the home page map: [image, Commons page, caption EN, caption CY] or None."""
    g = GP.GALLERY.get("place-" + pid)
    if g:
        return [f"gallery/place-{pid}-s.webp", COMMONS + "File:" + _q(g[0], safe=""), g[4], g[5]]
    ph = PH.PLACE_PHOTOS.get(pid)
    if ph:
        return [photo_url(ph[0], 640), COMMONS + "File:" + _q(ph[0], safe=""), ph[1], ph[2]]
    ref = PX.PAGE.get(f"place-{pid}.html", "")
    if ref.startswith("g:") and ref[2:].split("@")[0] in GP.GALLERY:  # a new place's own picture (src/pictures.py)
        k = ref[2:].split("@")[0]
        g = GP.GALLERY[k]
        return [f"gallery/{k}-s.webp", COMMONS + "File:" + _q(g[0], safe=""), g[4], g[5]]
    return None


# ---------- a picture on every card (Ifan, 13 November 2026) ----------
# card_pic() finds the picture of the thing a card opens: the person's portrait, the place's photo, the legend's
# photo, or the picture src/pictures.py gives that page. It never gives the stock picture of an age, which would put
# Pentre Ifan on the card for Paviland Cave (a page's own line in PAGE may choose its age's picture on purpose). Cards with nothing of their own show the age's picture behind the
# person's initials, or keep their drawing, so no card pretends to show what it does not.
def card_pic(href, place=None, story=None):
    """(picture path, object-position) for a card that links to href, or None. place: an event's place id;
    story: a long read that tells it (both tried when the page itself has no picture)."""
    path = (href or "").split("#")[0]
    stem = path[:-5] if path.endswith(".html") else ""
    if stem in GP.GALLERY:
        g = GP.GALLERY[stem]
        return f"gallery/{stem}-s.webp", "50% 22%" if g[7] > g[6] * .9 else "50% 45%"
    if stem.startswith("person-") and stem[7:] in PH.PERSON_PHOTOS:
        return photo_url(PH.PERSON_PHOTOS[stem[7:]][0], 240), "50% 22%"
    if stem.startswith("place-") and stem[6:] in PH.PLACE_PHOTOS:
        return photo_url(PH.PLACE_PHOTOS[stem[6:]][0], 240), "50% 50%"
    if stem.startswith("legend-") and stem[7:] in LEGEND_BY_ID:
        k = LEGEND_BY_ID[stem[7:]]["art"]
        if k in A.LEGEND_PHOTOS:
            return f"legends/{k}-s.webp", A.LEGEND_PHOTOS[k][6]
    ref = PX.for_page(path) if path else None  # (no age is given, so this is never the stand-in picture of an age)
    if ref:
        p = PX._parse(ref)
        return p["small"], p["pos"]
    return (card_pic(f"place-{place}.html") if place else None) or (card_pic(f"story-{story}.html") if story else None)


EP_PLACE = {EP.href(ev): ev[10] for ev in D.EVENTS if ev[10]}  # event page -> its place


def see_pic(hrefs, ill=None):
    """The picture of a reference card (battles, documents) from the pages it links to: a place first, then an event,
    a person, a book or long read. Links to the A–Z, the kingdoms or a whole age are not its picture."""
    order = ("place-", "event-", "person-", "book-", "mabinogi-", "legend-", "story-")
    for pre in order:
        for h in hrefs:
            if h.startswith(pre):
                pic = card_pic(h) if pre != "event-" else card_pic(h, place=EP_PLACE.get(h.split("#")[0]))
                if pic:
                    return f'<span class="rc-pic" aria-hidden="true">{pic_img(pic)}</span>'
    return f'<span class="rc-pic ic" aria-hidden="true"><svg><use href="#i-{ill}"/></svg></span>' if ill else ""


def ban_pic(pic):
    """A picture across the top of a card (trails, Mabinogion stories, lesson ideas)."""
    return f'<span class="card-ban" aria-hidden="true">{pic_img(pic, small=False, w=600, h=340, sizes="(max-width: 700px) 92vw, 400px")}</span>' if pic else ""


def era_pic(era):
    """The picture of an age, for a card with nothing of its own (shown dimmed, behind initials or a drawing)."""
    p = PX._parse(PX.ERA.get(era) or PX.ERA["medieval"])
    return p["small"], p["pos"]


def pic_img(pic, small=True, cls="", w=96, h=96, sizes=None):
    """The <img> of a card picture: the small copy (src/thumbs.py) unless small=False (a wide picture on a card).
    sizes: how wide the picture is drawn, so a sharp phone screen can take the big copy where the card needs it."""
    src, pos = pic
    src = TH.thumb(src) if small else src
    st = SH.srcset(src) if sizes and not small else ""
    if st:
        sz = SH.size(src)
        w, h = sz if sz else (w, h)
        sizes = sizes(w / h) if callable(sizes) else sizes
        st = f' srcset="{st}" sizes="{sizes}"'
    return (f'<img{f' class="{cls}"' if cls else ""} src="{e(src)}"{st} alt="" width="{w}" height="{h}" loading="lazy" decoding="async" '
            f'referrerpolicy="no-referrer" style="object-position:{pos}">')


# How wide each kind of figure is drawn, for the browser's choice between the 600 px copy and the big one (src/sharp.py).
# Computers draw figures across the wide column (src/wide_text.css, up to about 1,184 px), so the big copy is asked for there;
# a portrait figure is shown whole up to 34rem tall (src/extra.css), about 720 px wide at most.
FIG_SIZES = {"portrait": "(max-width: 760px) 92vw, 720px", "lr-fig": "(max-width: 760px) 92vw, min(92vw, 1184px)", "lit": "(max-width: 900px) 92vw, 420px",
             "": "(max-width: 760px) 92vw, min(92vw, 1184px)"}


def _fig_kind(cls):
    c = cls.split()
    return "portrait" if "portrait" in c else "lr-fig" if "lr-fig" in c else "pic2" if "pic2" in c else ""


def fig_extra(src, cls, where=""):
    """srcset, sizes, width, height and (for a small picture) a max-width, for a figure's <img> (src/sharp.py)."""
    sz = SH.size(src)
    if not sz:
        return ""
    small = src[:-5] + "-s.webp" if src.endswith(".webp") and not src.endswith("-s.webp") else None
    st = SH.srcset(small, src) if small and SH.size(small) else ""
    kind = _fig_kind(cls)
    st = f' srcset="{st}" sizes="{FIG_SIZES.get(kind, FIG_SIZES[""])}"' if st else ""
    return f'{st} width="{sz[0]}" height="{sz[1]}"{SH.fig_style(src, sz[0], sz[1], kind, where)}'


def photo_fig(ph, cls="", gid=None):
    g = GP.GALLERY.get(gid) if gid else None
    if g:  # a checked picture from the gallery, stored on the site, with its full credit
        f, by, lic, licu, wen, wcy, w, h = g
        big, sml = f"gallery/{gid}.webp", f"gallery/{gid}-s.webp"
        w, h = SH.size(big) or (w, h)
        st = SH.srcset(sml, big)
        st = f' srcset="{st}" sizes="{FIG_SIZES.get(_fig_kind(cls), FIG_SIZES[""])}"' if st else ""
        return (f'<figure class="photo {cls}"><img src="{big}"{st} width="{w}" height="{h}" alt="{e(wen + "‖" + wcy)}" loading="lazy" decoding="async"{SH.fig_style(big, w, h, _fig_kind(cls), gid)}>'
                f'<figcaption>{bi(wen, wcy)} · {bi("Picture", "Llun")}: {e(by)}, <a href="{e(licu)}" target="_blank" rel="noopener license">{e(lic)}</a>, '
                f'<a href="{COMMONS}File:{_q(f, safe="")}" target="_blank" rel="noopener">Wikimedia Commons</a> · <a href="gallery.html">{bi("More in the gallery", "Mwy yn yr oriel")}</a></figcaption></figure>')
    if not ph:
        return ""
    f, cen, ccy = ph[:3]
    cr = ph[3] if len(ph) > 3 else ""
    cr = bi(cr, cr.replace("Public domain", "Parth cyhoeddus").replace("No known restrictions", "Dim cyfyngiadau hysbys")) if cr else ""
    return (f'<figure class="photo {cls}"><img src="{photo_url(f)}"{fig_extra(photo_url(f), cls, f)} alt="{e(cen + "‖" + ccy) if ccy else e(cen)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" '
            f'onerror="this.closest(\'figure\').remove()">'
            f'<figcaption>{bi(cen, ccy)} · <a href="{COMMONS}File:{_q(f, safe="")}" target="_blank" rel="noopener">{bi("Photo: Wikimedia Commons", "Llun: Wikimedia Commons")}</a>{" · " + cr if cr else ""}</figcaption></figure>')


def row_pic(pic, ill=None):
    """The small picture at the side of a list row (timeline, trail stops, rulers, saints): a photo, or the row's drawing."""
    if pic:
        return f'<span class="row-pic" aria-hidden="true">{pic_img(pic)}</span>'
    return f'<span class="row-pic ic" aria-hidden="true"><svg><use href="#i-{ill}"/></svg></span>' if ill else ""


def row_bg(path):
    """A darkened picture behind a card or row that has no picture of its own (src/panels.py THEMES). An <img> rather
    than a CSS background so the browser only fetches it when the row comes near the screen."""
    if not path:
        return ""
    st = SH.srcset(path)  # a wide row on a computer needs more than the small card copy (src/sharp.py)
    st = f' srcset="{e(TH.thumb(path))} 220w, {st}" sizes="100vw"' if st else ""
    return f'<span class="row-bg" aria-hidden="true"><img src="{e(TH.thumb(path))}"{st} alt="" loading="lazy" decoding="async"></span>'


def event_pic(ev, sl=None):
    """An event's picture, the same as its own page shows: its place, else the first of its people with a portrait,
    else the long read that tells it."""
    pic = card_pic(EP.href(ev), place=ev[10])
    if pic:
        return pic
    for p in EP._people(ev):
        pic = card_pic(f"person-{p[0]}.html")
        if pic:
            return pic
    sl = story_links("events", ev[5]) if sl is None else sl
    return card_pic(f'story-{sl[0]["id"]}.html') if sl else None


def event_li(ev, k=0, title_link=False):
    sl = story_links("events", ev[5])
    # The whole card opens the event's own page, which links on to its place (and, for Hywel's laws, the big page).
    # No "The place →" button on the card: on a place's own page it pointed straight back at itself (audit, Nov 2026).
    links = f'<a class="wl" href="{EP.href(ev)}"{' tabindex="-1" aria-hidden="true"' if title_link else ""}>{bi(ev[5], ev[6])}</a>'   # no. 55: one keyboard stop
    title = f'<a href="{EP.href(ev)}">{bi(ev[5], ev[6])}</a>' if title_link else bi(ev[5], ev[6])
    if ev[0] in EVID.EARLY:  # how we know: src/evidence.py
        title += EVID.tag(EVID.event_kind(ev), bi, EVID.event_src(ev))
    own = event_pic(ev, sl)
    pic = row_pic(own, ERA.get(ev[0], ERA["medieval"])["ill"])
    bg = "" if own else row_bg(theme_bg(f"{ev[5]} | {ev[7]}", zlib.crc32(ev[5].encode())))  # no picture of its own: one behind it
    return (f'<li id="e{EVI[ev]}" class="wl-card has-pic{" has-bg" if bg else ""}{" key" if ev[9] else ""}" data-era="{ev[0]}">{bg}<time>{bi(year_label(ev), year_label(ev, True))}</time>'
            f'<div><h3>{title}</h3><p>{bi(ev[7], ev[8])}</p>{links}</div>{pic}</li>')


def PQ_SIZES(ratio):
    """How wide a person card's picture is drawn: on a phone it fills a strip 7rem wide and about 25rem tall, so a wide
    picture is drawn much wider than the strip (and needs the big copy on a sharp screen); elsewhere the top of the card."""
    return f"(max-width: 560px) {round(min(900, max(112, 400 * ratio)))}px, 300px"


def plaque_pic(p):
    """The picture at the top of a person's card: their portrait (or the picture src/pictures.py gives their page),
    else their age's picture, dimmed, behind their initials, so it is never taken for a likeness."""
    pic = card_pic(f"person-{p[0]}.html")
    if pic:
        big = SH.size(SH.big_of(pic[0]) or pic[0])
        # a picture too small to fill the card (a 131 px photo) is shown whole and sharp on a dark ground, not blown up
        small = big and min(big[0] / 112, big[1] / 420, big[0] / 282, big[1] / 159) < 0.8
        return f'<span class="pq-pic{" pq-small" if small else ""}" aria-hidden="true">{pic_img(pic, small=False, w=600, h=400, sizes=PQ_SIZES)}</span>'
    ref = PN.match(f"{p[5]} | {p[7]}")  # what they are known for (a poet, a footballer, a saint ...), else their age's picture
    bg = (theme_bg(f"{p[5]} | {p[7]}"), "50% 40%") if ref else era_pic(p[1])
    return f'<span class="pq-pic is-age" aria-hidden="true">{pic_img(bg)}<b>{e(_initials(p[3]))}</b></span>'


def plaque(p, link=True):
    return (f'<article class="plaque has-pic{" wl-card" if link else ""}" id="{p[0]}" data-era="{p[1]}">{plaque_pic(p)}<span class="dates">{bi(p[2], date_cy(p[2]))}</span><h3>{bi(p[3], p[4])}</h3>'
            f'<span class="epi">{bi(p[5], p[6])}</span>{EVID.tag(EVID.person_kind(p), bi, EVID.person_src(p))}<p>{bi(p[7], p[8])}</p>'
            + (f'<a class="wl" href="person-{p[0]}.html">{bi(p[3], p[4])}</a>' if link else "")
            + '</article>')


def tile_pic(pic, ill):
    """The picture of a tile (places, kingdoms, saints' regions): the photo, or its drawing where there is none."""
    return f'<span class="tl-pic">{pic_img(pic)}</span>' if pic else f'<svg aria-hidden="true"><use href="#i-{ill}"/></svg>'


def place_tile(p):
    return (f'<a href="place-{p["id"]}.html" data-era="{p["era"]}">{tile_pic(card_pic(f"place-{p['id']}.html"), p["ill"])}'
            f'<span><b>{bi(p["en"], p["cy"])}</b><span>{bi(p["year"], date_cy(p["year"]))}</span></span></a>')


# ---------- era pages ----------
# Every age page opens with links to the full lists (Ifan, 21 Nov 2026: "People need to be able to find what they want
# easier"): this age's own timeline and people first, then every whole list on the site, the ones that matter most to
# the age first. Whole cards are the links; the grid wraps two a row on phones (browse.css, .age-lists).
AGE_LIST_ALL = [
    ("kings.html", "Every King and Prince", "Pob Brenin a Thywysog", "In order, from the first kings", "Yn eu trefn, o’r brenhinoedd cyntaf"),
    ("kings.html#princes", "The Princes of Wales", "Tywysogion Cymru", "Every prince who led the Cymry", "Pob tywysog a arweiniodd y Cymry"),
    ("saints.html", "Every Saint", "Pob Sant", "Region by region, with their llannau", "Fesul rhanbarth, gyda’u llannau"),
    ("battles.html", "Every Battle", "Pob Brwydr", "On the map and in one full list", "Ar y map ac mewn un rhestr lawn"),
    ("castles.html", "Every Castle", "Pob Castell", "All the castle sites on one map", "Pob safle castell ar un map"),
    ("people.html", "Every Person", "Pawb", "All the famous Welsh people", "Holl enwogion Cymru"),
    ("towns.html", "Every Town and Village", "Pob Tref a Phentref", "Their stories, from the records", "Eu hanes, o’r cofnodion"),
    ("legends.html", "Every Legend", "Pob Chwedl", "The old stories of Wales", "Hen hanesion Cymru"),
    ("stories.html", "Every Long Read", "Pob Erthygl", "The long reads, age by age", "Yr erthyglau, oes wrth oes"),
    ("texts.html", "The Old Welsh Texts", "Yr Hen Destunau", "The chronicles, poems and laws", "Y croniclau, y cerddi a’r cyfreithiau"),
    ("sites.html", "Scheduled Monuments Map", "Map Henebion Cofrestredig", "Every ancient site on one map", "Pob hen safle ar un map"),
]
AGE_LIST_FIRST = {  # the lists that matter most to each age come first (ages from src/ages12.py)
    "ancient": ["sites.html", "legends.html"], "britons": ["sites.html", "kings.html", "legends.html"],
    "roman": ["battles.html", "kings.html", "sites.html"], "saints": ["saints.html", "kings.html", "texts.html"],
    "kings": ["kings.html", "battles.html", "texts.html"], "medieval": ["kings.html#princes", "castles.html", "battles.html"],
    "glyndwr": ["battles.html", "castles.html", "kings.html#princes"], "tudor": ["castles.html", "towns.html", "kings.html"],
    "revival": ["people.html", "towns.html", "stories.html"], "industrial": ["towns.html", "people.html", "stories.html"],
    "modern": ["people.html", "towns.html", "stories.html"], "today": ["people.html", "towns.html", "stories.html"],
}


def lists_grid(first, own=(), skip=None):
    """The Full Lists cards: own (this page's own lists) first, then every whole list, those in `first` first, leaving
    out `skip` (the list page it is on)."""
    rest = sorted((x for x in AGE_LIST_ALL if x[0] != skip), key=lambda x: first.index(x[0]) if x[0] in first else len(first))
    own = list(own)
    cards = "".join(f'<li><a href="{u}"{" class=own" if k < len(own) else ""}><b>{bi(te, tc)}</b><small>{bi(de, dc)}</small></a></li>'
                    for k, (u, te, tc, de, dc) in enumerate(own + rest))
    return f'<ul class="age-lists">{cards}</ul>'


def age_lists(era, n_ev, n_pp):
    eid = era["id"]
    own = [(f"timeline.html#era-{eid}", "This Age on the Timeline", "Yr Oes Hon ar y Llinell Amser", f"{n_ev} events, in order", f"{n_ev} digwyddiad, yn eu trefn")]
    if n_pp:
        own.append((f"people.html?era={eid}", "The People of This Age", "Pobl yr Oes Hon", f"{n_pp} people, each with a page", f"{n_pp} o bobl, pob un â’i dudalen"))
    return lists_grid(AGE_LIST_FIRST.get(eid, []), own)


# The same box on the topic guides and at the top of each whole list, so every list is one tap from the others
# (Ifan, 27 Nov 2026: "yes give them the same box"). page() puts it straight under the page's heading.
FULL_LIST_PAGES = {x[0] for x in AGE_LIST_ALL if "#" not in x[0]}


def full_lists_box(path, era):
    if not (path in FULL_LIST_PAGES or (path.startswith("topic-") and path.endswith(".html"))):
        return ""
    return section(lists_grid(AGE_LIST_FIRST.get(era or "", []), skip=path), "Full Lists", "Y Rhestrau Llawn", top=True)


def roman_map():
    """The map of Roman forts, roads and towns in Wales on the Roman Wales age page (src/roman_wales.py SITES, ROADS)."""
    import roman_wales as RW
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    xy = {s[0]: ((s[5] - minx) * k * sc, (maxy - s[4]) * sc) for s in RW.SITES}
    roads = "".join('<polyline class="rw-road" points="' + " ".join(f"{xy[a][0]:.0f},{xy[a][1]:.0f}" for a in chain) + '"/>' for chain in RW.ROADS)
    pins, items = "", ""
    for i, (key, en, cy, kind, lat, lon) in enumerate(RW.SITES, 1):
        x, y = xy[key]
        pins += (f'<a href="#rw-{i}" class="ar-pin rw-{kind}"><circle cx="{x:.0f}" cy="{y:.0f}" r="{15 if kind == "legion" else 12}"/>'
                 f'<text x="{x:.0f}" y="{y + 5:.0f}">{i}</text><title data-cy="{e(cy)}">{e(en)}</title></a>')
        items += f'<li id="rw-{i}" class="rw-{kind}"><b>{bi(en, cy)}</b></li>'
    svg = (f'<svg class="ar-map" viewBox="-10 -10 630 691" role="img" aria-label="Map of Roman forts, roads and towns in Wales‖Map o gaerau, ffyrdd a threfi Rhufeinig yng Nghymru">'
           f'<path class="land" d="{geo["outline"]}"/>{roads}{pins}</svg>')
    key = bi("Red: the two legionary fortresses. Gold: the two towns of the Britons. Blue: the gold mines. Grey: forts. Lines: the main roads, simplified.",
             "Coch: y ddwy gaer lleng. Aur: dwy dref y Brythoniaid. Glas: y mwyngloddiau aur. Llwyd: caerau. Llinellau: y prif ffyrdd, yn syml.")
    return (f'<figure class="rw-mapfig"><div class="ar-grid"><div class="ar-mapbox">{svg}</div><ol class="ar-list rw-list">{items}</ol></div>'
            f'<figcaption>{bi("Roman Wales: the fortresses, forts, towns and roads, with Sarn Helen running north from Carmarthen", "Cymru Rufeinig: y caerau, y trefi a’r ffyrdd, gyda Sarn Helen yn rhedeg tua’r gogledd o Gaerfyrddin")}. {key}</figcaption></figure>')


def era_story(era):
    """An age's write-up: plain paragraphs, or, when the age has its own pictures (era["figs"]), the long-read format with
    pictures, link buttons, quotes and a table (prose())."""
    if not era.get("figs"):
        return paras(era["storyEn"], era["storyCy"])
    figs = dict(era["figs"])
    if era["id"] == "roman":
        figs["map-forts"] = roman_map()
    return prose_bi(era["storyEn"], era["storyCy"], cls="story prose", figs=figs)


def era_page(i, era):
    eid = era["id"]
    prev_e = D.ERAS[i - 1] if i > 0 else None
    next_e = D.ERAS[i + 1] if i + 1 < len(D.ERAS) else None
    # within a year, events with a day and month go in date order (Hawarden, Moel-y-don, then Cilmeri in 1282); undated ones after
    evs = sorted((ev for ev in D.EVENTS if ev[0] == eid), key=lambda ev: (ev[1], ev[4] if isinstance(ev[4], str) and ev[4] else "13"))
    ppl = [p for p in D.PEOPLE if p[1] == eid]
    plc = [p for p in D.PLACES if p["era"] == eid]
    pager = (f'<a class="btn" href="era-{prev_e["id"]}.html">← {bi(prev_e["en"], prev_e["cy"])} <span class="m-dates">{bi(prev_e["spanEn"], prev_e["spanCy"])}</span></a>' if prev_e else f'<a class="btn" href="index.html">← {bi("History of Wales", "Hanes Cymru")}</a>') + \
            (f'<a class="btn solid" href="era-{next_e["id"]}.html">{bi(next_e["en"], next_e["cy"])} <span class="m-dates">{bi(next_e["spanEn"], next_e["spanCy"])}</span> →</a>' if next_e else f'<a class="btn solid" href="trails.html">{bi("Follow a trail", "Dilyn llwybr")} →</a>')
    main = (hero(eid, f'<a href="index.html">{SITE}</a> / {bi("Chapter", "Pennod")} {i + 1}', era["ill"], era["spanEn"], era["spanCy"], era["en"], era["cy"], era["blurbEn"], era["blurbCy"], art=ERA_ART[eid])
            + section(age_lists(era, len(evs), len(ppl)), "Full Lists", "Y Rhestrau Llawn", top=True)
            + section(era_story(era))
            + section(f'<ol class="era-events">{"".join(event_li(ev) for ev in evs)}</ol>', "Timeline", "Llinell amser")
            + section(f'<div class="people">{"".join(plaque(p) for p in ppl)}</div>', "People", "Pobl")
            + (section(f'<div class="era-places">{"".join(place_tile(p) for p in plc)}</div>', "Places to visit", "Lleoedd i ymweld â nhw") if plc else "")
            + (section(f'<p class="lede">{bi("Dewi, Teilo, Illtud, Cadog, Beuno, Melangell and sixty more: every saint region by region, with the llannau that carry their names.", "Dewi, Teilo, Illtud, Cadog, Beuno, Melangell a thrigain arall: pob sant fesul rhanbarth, gyda’r llannau sy’n dwyn eu henwau.")}</p><p><a class="btn solid" href="saints.html">{bi("Meet the saints of Wales", "Cwrdd â seintiau Cymru")} →</a></p>', "The saints of Wales", "Seintiau Cymru") if eid == "saints" else "")
            + (section(f'<div class="s-grid">{story_card(STORY["druids"], True)}</div>', "The Druids, teachers of the Britons", "Y Derwyddon, athrawon y Brythoniaid") if eid == "britons" else "")  # src/druids.py
            + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": era["en"], "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    if era.get("about"):  # what the age page is about, for search engines (src/roman_wales.py)
        ld["about"] = [{"@type": "Thing", "name": n} for n in era["about"]]
    return page(f"era-{eid}.html", f'{era["en"]} · History of Wales', era["blurbEn"], main, era=eid, ld=ld, track=f"era:{eid}")


# ---------- person pages ----------
def arthur_extra():
    # Arthur's line and the map of Arthur's Wales (src/arthur.py)
    him_cls = ' class="him"'
    def nm(n, link):
        return f'<a href="person-{link}.html">{e(n)}</a>' if link and link in PERSON else e(n)
    line = "".join(f'<li{him_cls if him else ""}><b>{nm(n, link)}</b><span>{bi(a, c)}</span></li>' for n, a, c, him, link in AR.LINE)
    links = ft_link_for_person("person-arthur.html") + realm_links("person-arthur.html")
    line_html = (f'<ol class="ar-line">{line}</ol>' + (f'<p class="realm-links">{links}</p>' if links else ""))
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    pins, items = "", ""
    for i, (en, cy, lat, lon, ten, tcy, link) in enumerate(AR.PLACES, 1):
        x0, y0 = (lon - minx) * k * sc, (maxy - lat) * sc
        dx, dy = AR.NUDGE.get(i, (0, 0))   # move a crowded pin aside, with a short line back to the real spot
        x, y = x0 + dx, y0 + dy
        if dx or dy:
            pins += f'<circle class="ar-dot" cx="{x0:.0f}" cy="{y0:.0f}" r="3" fill="#d43c34"/><line class="ar-lead" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x:.0f}" y2="{y:.0f}"/>'
        pins += (f'<a href="#ar-{i}" class="ar-pin"><circle cx="{x:.0f}" cy="{y:.0f}" r="13"/>'
                 f'<text x="{x:.0f}" y="{y + 5:.0f}">{i}</text><title data-cy="{e(cy)}">{e(en)}</title></a>')
        more = f'<a class="wl" href="{link}">{bi(en, cy)}</a>' if link else ""
        items += f'<li id="ar-{i}"{' class="wl-card"' if link else ""}><b>{bi(en, cy)}</b><p>{bi(ten, tcy)}{more}</p></li>'
    svg = (f'<svg class="ar-map" viewBox="-10 -10 630 691" role="img" aria-label="Map of places in Wales linked to Arthur‖Map o leoedd yng Nghymru sy’n gysylltiedig ag Arthur">'
           f'<path class="land" d="{geo["outline"]}"/>{pins}</svg>')
    intro = bi("Nineteen places in Wales, and in Ergyng on the old border, that carry Arthur’s name or his story. Tap a number to read about it.",
               "Pedwar ar bymtheg o leoedd yng Nghymru, ac yn Ergyng ar yr hen ffin, sy’n dwyn enw Arthur neu ei hanes. Tapiwch rif i ddarllen amdano.")
    return (section(line_html, "The line of Arthur", "Llinach Arthur")
            + section(f'<p class="lede">{intro}</p><div class="ar-grid"><div class="ar-mapbox">{svg}</div><ol class="ar-list">{items}</ol></div>', "Arthur’s Wales", "Cymru Arthur"))


PERSON_EXTRA = {"arthur": arthur_extra}


CENTURY_CY = {1: "gyntaf", 2: "2il", 3: "3edd", 4: "4edd", 5: "5ed", 6: "6ed", 7: "7fed", 8: "8fed", 9: "9fed", 10: "10fed", 11: "11eg", 12: "12fed", 13: "13eg",
          14: "14eg", 15: "15fed", 16: "16eg", 17: "17eg", 18: "18fed", 19: "19eg", 20: "20fed", 21: "21ain"}


def latlon(lat, lon, cy=False):
    """'53.218° N, 3.436° W'; on Welsh pages the points of the compass in full, '53.218° Gogledd, 3.436° Gorllewin'
    (outside recheck, 8 Dec 2026; the site already writes '65° Gogledd' in its Welsh text)."""
    ns = ("Gogledd", "De") if cy else ("N", "S")
    ew = ("Dwyrain", "Gorllewin") if cy else ("E", "W")
    return f"{abs(lat):.3f}° {ns[0] if lat >= 0 else ns[1]}, {abs(lon):.3f}° {ew[0] if lon >= 0 else ew[1]}"


def latlon_bi(lat, lon):
    return bi(latlon(lat, lon), latlon(lat, lon, True))


def date_cy(d):
    """The Welsh side of a person's dates (Ifan, 17 Nov 2026: no English words on Welsh pages). "born 1960" -> "ganed 1960",
    "d. 1401" -> "m. 1401", "c. 1330–after 1403" -> "tua 1330–wedi 1403", "fl. late 6th century" -> "fl. diwedd y 6ed ganrif"."""
    fixed = {"Age of Arthur": "Oes Arthur", "The Four Branches": "Y Pedair Cainc"}
    if d in fixed:
        return fixed[d]

    def century(m):
        n = int(m.group(2))
        when = {"early": "dechrau’r", "mid": "canol y", "late": "diwedd y"}.get((m.group(1) or "").strip(), "y")
        if n in (8, 11) and (when == "y" or when.endswith(" y")):  # yr wythfed, yr unfed ar ddeg
            when += "r"
        return f"{when} ganrif {CENTURY_CY[n]}" if n == 1 else f"{when} {CENTURY_CY.get(n, str(n) + 'fed')} ganrif"
    whole = {"Every Christmas": "Bob Nadolig", "Iron Age": "Oes yr Haearn", "prehistoric": "cynhanesyddol"}
    if d in whole:
        return whole[d]
    # "12th–13th century" -> "y 12fed–13eg ganrif"
    t = re.sub(r"\b(?:the )?(\d+)(?:st|nd|rd|th)–(\d+)(?:st|nd|rd|th) century\b",
               lambda m: f"y {CENTURY_CY.get(int(m.group(1)), m.group(1))}–{CENTURY_CY.get(int(m.group(2)), m.group(2))} ganrif", d)
    # "late 5th to early 6th century" -> "diwedd y 5ed ganrif – dechrau’r 6ed ganrif" (outside review, 7 Dec 2026, item 6)
    t = re.sub(r"\b(early |mid |late )?(\d+)(?:st|nd|rd|th) (?:to|–) (early |mid |late )?(\d+)(?:st|nd|rd|th) century\b",
               lambda m: century(re.match(r"(.*?)(\d+)", (m.group(1) or "") + m.group(2))) + " – " + century(re.match(r"(.*?)(\d+)", (m.group(3) or "") + m.group(4))), t)
    t = re.sub(r"\b(?:the )?(early |mid |late )?(\d+)(?:st|nd|rd|th) century\b", century, t)  # "before the 11th century" -> "cyn yr 11eg ganrif"
    t = re.sub(r"\b(\d+0)s\b", r"\1au", t)  # 1580s -> 1580au
    for a, b in (("from ", "o "), ("rebuilt ", "ailgodwyd "), (" onwards", " ymlaen"), ("keep ", "gorthwr "), ("(stone tower)", "(tŵr carreg)"), ("by ", "erbyn ")):
        t = re.sub(r"(?<![\w])" + re.escape(a.strip()) + (r"(?=\s|$)" if a.endswith(" ") or a.startswith(" ") else ""), b.strip(), t)
    t = re.sub(r"\bborn ", "ganed ", t)
    t = re.sub(r"\bdied ", "bu farw ", t)
    t = re.sub(r"(^|[\s–(])b\. ", r"\1g. ", t)
    t = re.sub(r"(^|[\s–(])d\. ", r"\1m. ", t)
    t = re.sub(r"(^|[\s–(])c\. ", r"\1tua ", t)
    t = re.sub(r"\bafter ", "wedi ", t)
    t = re.sub(r"\bbefore ", "cyn ", t)
    t = re.sub(r" and ", " a ", t)
    t = re.sub(r"\bBC\b", "CC", t)
    t = re.sub(r"\bAD (\d[\d,]*(?:au)?(?:[–-]\d[\d,]*(?:au)?)?)", r"\1 OC", t)   # "AD 70s" is "70au OC", "AD 200s–300s" is "200au–300au OC" (audit 22 Dec 2026, F012). Welsh puts OC after the year: "bu farw tua 40 OC" (audit 21 Dec 2026, E50)
    t = re.sub(r"\bAD ", "OC ", t)
    t = re.sub(r"\bwedi yr? ", "wedi’r ", t)   # "after the 6th century" -> "wedi’r 6ed ganrif"
    import cy_dates_rule  # whole period labels: "medieval", "late 1100s", "New Stone Age to Roman" (audit 14 Dec 2026 evening, M7)
    return cy_dates_rule.period_cy(t) or t


def arthur_circle(slug):
    """Arthur's circle (src/arthur_circle.py): every person of Arthur's story, on Arthur's page and on each of theirs."""
    if slug not in AC.ALL_IDS:
        return ""
    out = ""
    for en, cy, ids in AC.GROUPS:
        chips = ""
        for s in ids:
            c = lit_person_chip(s)
            chips += c.replace("<a ", '<a aria-current="page" ', 1) if s == slug else c
        out += f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{chips}</div>'
    more = " ".join(f'<a class="btn" href="{u}">{bi(a, b)} →</a>' for u, a, b in AC.LINKS if u != f"person-{slug}.html")
    lead = bi(f"{len(AC.ALL_IDS)} people of Arthur’s story in Welsh tradition, each with a page of their own: his line in the charters of Llandaff, his family and warriors in the poems, the Triads and the stories, and the saints and bards who knew him.",
              f"{len(AC.ALL_IDS)} o bobl hanes Arthur yn nhraddodiad Cymru, pob un â’i dudalen ei hun: ei linach yn siarteri Llandaf, ei deulu a’i ryfelwyr yn y cerddi, y Trioedd a’r chwedlau, a’r saint a’r beirdd a’i hadwaenai.")
    return section(f'<div class="ar-circle"><p class="lede">{lead}</p>{out}<p class="ar-more">{more}</p></div>', "Arthur’s circle", "Cylch Arthur")


def princes_circle(slug):
    """The kings and princes of Wales (src/princes.py): the whole set, on each of their pages. Only people with a page are shown."""
    if slug not in PRN.ALL_IDS:
        return ""
    out = ""
    for en, cy, ids in PRN.GROUPS:
        ids = [s for s in ids if s in PERSON]
        if not ids:
            continue
        chips = ""
        for s in ids:
            c = lit_person_chip(s)
            chips += c.replace("<a ", '<a aria-current="page" ', 1) if s == slug else c
        out += f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{chips}</div>'
    more = " ".join(f'<a class="btn" href="{u}">{bi(a, b)} →</a>' for u, a, b in PRN.LINKS)
    lead = bi("The kings and princes of Wales, from Merfyn Frych and Rhodri Mawr to Llywelyn ein Llyw Olaf, each with a page of their own.",
              "Brenhinoedd a thywysogion Cymru, o Ferfyn Frych a Rhodri Mawr hyd Lywelyn ein Llyw Olaf, pob un â’i dudalen ei hun.")
    return section(f'<div class="ar-circle"><p class="lede">{lead}</p>{out}<p class="ar-more">{more}</p></div>', "Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")


def mabinogi_circle(slug):
    """The people of the Mabinogi (src/mabinogi_people.py): the block on each of their pages."""
    if slug not in MP.ALL_IDS or slug == "arthur":
        return ""
    out = ""
    for en, cy, ids in MP.GROUPS:
        chips = ""
        for s in ids:
            c = lit_person_chip(s)
            chips += c.replace("<a ", '<a aria-current="page" ', 1) if s == slug else c
        out += f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{chips}</div>'
    stories = [t for t in MT.TALES if slug in t["people"]]
    more = " ".join(f'<a class="btn" href="mabinogi-{t["id"]}.html">{bi("The text: " + t["en"], "Y chwedl: " + t["cy"])} →</a>' for t in stories)
    more += f' <a class="btn" href="mabinogion.html">{bi("All the stories of the Mabinogion", "Holl chwedlau’r Mabinogion")} →</a> <a class="btn" href="story-mabinogi.html">{bi("Long read: the books that kept the stories", "Erthygl: y llyfrau a gadwodd y chwedlau")} →</a>'
    n = sum(1 for s in MP.ALL_IDS if s in PERSON)
    lead = bi(f"{n} people of the Mabinogi, each with a page of their own: the lords and ladies of Dyfed, the children of Llŷr and of Dôn, the heroes of the other stories, and the people who kept the stories alive.",
              f"{n} o bobl y Mabinogi, pob un â’i dudalen ei hun: arglwyddi ac arglwyddesau Dyfed, plant Llŷr a phlant Dôn, arwyr y chwedlau eraill, a’r bobl a gadwodd y chwedlau’n fyw.")
    return section(f'<div class="ar-circle"><p class="lede">{lead}</p>{out}<p class="ar-more">{more}</p></div>', "People of the Mabinogi", "Pobl y Mabinogi")


NUDGES = [(0, 0)] + [(round(r * c), round(r * s_)) for r in (30, 56, 84) for c, s_ in ((1, 0), (-1, 0), (0, -1), (0, 1), (.7, -.7), (-.7, -.7), (.7, .7), (-.7, .7))]


def pin_parts(places, pre, g):
    """The numbered pins and the list beside them, for a map drawn with the frame of geo file g (see pin_map, north_map).
    places: (en, cy, lat, lon, note en, note cy, link); a place with lat None is listed but has no pin."""
    sc, k, minx, maxy = g["sc"], g["k"], g["minx"], g["maxy"]
    pins, items, seen = "", "", []
    for i, (en, cy, lat, lon, ten, tcy, link) in enumerate(places, 1):
        if lat is not None:
            x0, y0 = (lon - minx) * k * sc, (maxy - lat) * sc
            x, y = x0, y0
            for dx, dy in NUDGES:  # a pin that would sit on another moves aside, with a short line back to the real spot
                if all((px - x0 - dx) ** 2 + (py - y0 - dy) ** 2 >= 27 ** 2 for px, py in seen):
                    x, y = x0 + dx, y0 + dy
                    break
            if (x, y) != (x0, y0):
                pins += f'<circle class="ar-dot" cx="{x0:.0f}" cy="{y0:.0f}" r="3" fill="#d43c34"/><line class="ar-lead" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x:.0f}" y2="{y:.0f}"/>'
            seen.append((x, y))
            pins += (f'<a href="#{pre}-{i}" class="ar-pin"><circle cx="{x:.0f}" cy="{y:.0f}" r="13"/>'
                     f'<text x="{x:.0f}" y="{y + 5:.0f}">{i}</text><title data-cy="{e(cy)}">{e(en)}</title></a>')
        more = f'<a class="wl" href="{link}">{bi(en, cy)}</a>' if link else ""
        items += f'<li id="{pre}-{i}"{' class="wl-card"' if link else ""}><b>{bi(en, cy)}</b><p>{bi(ten, tcy)}{more}</p></li>'
    return pins, items


def pin_map(places, pre, label):
    """A numbered map of Wales with a list beside it (the look of Arthur's Wales)."""
    pins, items = pin_parts(places, pre, geo)
    svg = (f'<svg class="ar-map" viewBox="-10 -10 630 691" role="img" aria-label="{e(label)}">'
           f'<path class="land" d="{geo["outline"]}"/>{pins}</svg>')
    return f'<div class="ar-grid"><div class="ar-mapbox">{svg}</div><ol class="ar-list">{items}</ol></div>'


OGHAM = [("B", "L", "V", "S", "N"), ("H", "D", "T", "C", "Q"), ("M", "G", "NG", "Z", "R"), ("A", "O", "U", "E", "I")]


def ogham_strokes(fam, k, x, y):
    """The strokes of one ogham letter drawn on a level line at height y, from x: family fam (0 to 3), k strokes (1 to 5).
    Read as on a stone turned on its side: the first family below the line, the second above, the third across it,
    the vowels short notches on it. The same drawing as in OGHAM_JS."""
    out = ""
    for n in range(k):
        px = x + n * 7
        a = {0: (px, y, px, y + 22), 1: (px, y - 22, px, y), 2: (px - 6, y + 22, px + 6, y - 22), 3: (px, y - 6, px, y + 6)}[fam]
        out += f'<line x1="{a[0]}" y1="{a[1]}" x2="{a[2]}" y2="{a[3]}"/>'
    return out


def ogham_key():
    """'!! ogham-key' in the standing stones long read (src/stones.py): the twenty letters in their four families."""
    rows = ""
    for f, fam in enumerate(OGHAM):
        y = 34 + f * 84
        rows += f'<line class="og-stem" x1="8" y1="{y}" x2="432" y2="{y}"/>'
        for i, L in enumerate(fam):
            x0 = 40 + i * 84
            w = i * 7
            rows += ogham_strokes(f, i + 1, x0 + 14 - w // 2, y)
            rows += f'<text x="{x0 + 14}" y="{y + 46}">{L}</text>'
    label = "The ogham alphabet‖Yr wyddor ogam"
    return (f'<figure class="og-fig"><svg class="og-key" viewBox="0 0 440 352" role="img" aria-label="{e(label)}">{rows}</svg>'
            f'<figcaption>{bi("The twenty letters of ogham in their four families: B, H, M and A. Here the edge of the stone lies level; on a stone the letters climb the edge from the bottom.", "Ugain llythyren ogam yn eu pedwar teulu: B, H, M ac A. Yma mae ymyl y garreg yn wastad; ar garreg mae’r llythrennau’n dringo’r ymyl o’r gwaelod.")}</figcaption></figure>')


OGHAM_JS = r"""<script>(function(){if(window.__og)return;window.__og=1;
var F=[["b","l","v","s","n"],["h","d","t","c","q"],["m","g","ng","z","r"],["a","o","u","e","i"]],M={p:"b",k:"c",w:"v",f:"v",y:"i",j:"i",x:"cs"};
function find(l){for(var f=0;f<4;f++){var k=F[f].indexOf(l);if(k>=0)return[f,k+1]}return null}
function list(t){t=t.toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g,"");var o=[];for(var i=0;i<t.length;i++){var c=t[i];
if(c==="n"&&t[i+1]==="g"){o.push("ng");i++;continue}if(/[\s\-]/.test(c)){if(o.length&&o[o.length-1]!==" ")o.push(" ");continue}
c=M[c]||c;for(var j=0;j<c.length;j++)if(find(c[j]))o.push(c[j])}return o}
/* every letter typed is drawn: X becomes two letters (CS), so a cut at 30 dropped the end of long names (review list 4, no. 83) */
function draw(box){var inp=box.querySelector(".og-in"),svg=box.querySelector(".og-out"),say=box.querySelector(".og-say"),l=list(inp.value),x=14,y=48,s="",t="",said=[];
l.forEach(function(L){if(L===" "){x+=16;said.push(" ");return}var p=find(L),f=p[0],k=p[1],w=(k-1)*7;
for(var n=0;n<k;n++){var px=x+n*7,a=f===0?[px,y,px,y+22]:f===1?[px,y-22,px,y]:f===2?[px-6,y+22,px+6,y-22]:[px,y-6,px,y+6];
s+='<line x1="'+a[0]+'" y1="'+a[1]+'" x2="'+a[2]+'" y2="'+a[3]+'"/>'}
t+='<text x="'+(x+w/2)+'" y="'+(y+46)+'">'+L.toUpperCase()+'</text>';said.push(L.toUpperCase());x+=w+20});
var W=Math.max(x,60);svg.setAttribute("viewBox","0 0 "+W+" 104");svg.setAttribute("width",Math.min(W*1.7,760));
svg.innerHTML='<line class="og-stem" x1="4" y1="'+y+'" x2="'+(W-4)+'" y2="'+y+'"/>'+s+t;say.textContent=said.join("").trim()}
document.querySelectorAll(".og-box").forEach(function(b){var i=b.querySelector(".og-in");i.addEventListener("input",function(){draw(b)});draw(b)})})()</script>"""


def ogham_name():
    """'!! ogham-name' in the standing stones long read: type a name and see it in ogham (OGHAM_JS draws it)."""
    return (f'<figure class="og-box"><label class="og-lab"><b>{bi("Write your name in ogham", "Ysgrifennwch eich enw mewn ogam")}</b>'
            f'<input class="og-in" type="text" value="Cymru" maxlength="30" autocomplete="off" spellcheck="false"></label>'
            f'<svg class="og-out" viewBox="0 0 200 104" role="img" aria-label="Ogham‖Ogam"></svg>'
            f'<figcaption>{bi("Spelt in ogham as", "Wedi’i sillafu mewn ogam fel")} <b class="og-say"></b>. '
            f'{bi("Ogham has no P, K, W, F, Y, J or X, so they take the nearest letter: P becomes B, K becomes C, W and F become V, Y and J become I, and X becomes CS. NG is one letter.", "Nid oes gan ogam P, K, W, F, Y, J nac X, felly maent yn cymryd y llythyren agosaf: daw P yn B, K yn C, W ac F yn V, Y a J yn I, ac X yn CS. Un llythyren yw NG.")}'
            f'</figcaption>{OGHAM_JS}</figure>')


north_geo = json.loads(read("geo", "north.json"))  # northern Britain and Wales, from Natural Earth (tools/north_map.py)
ROUTE_COL = ["#e8b33a", "#7fb8e6", "#8fd18a"]  # the three journeys south on the map of the Old North


def north_map():
    """The map of Yr Hen Ogledd for the long read (src/hen_ogledd.py): the kingdoms, the journeys south to Wales, and numbered
    pins that open the list of places below the article. Returns (map figure for '!! map', places section)."""
    g = north_geo
    sc, k, minx, maxy = g["sc"], g["k"], g["minx"], g["maxy"]
    xy = lambda lat, lon: ((lon - minx) * k * sc, (maxy - lat) * sc)
    pins, items = pin_parts(HO.MAP, "hn", g)
    regs = "".join(f'<text class="nm-reg{" foe" if c else ""}" x="{xy(la, lo)[0]:.0f}" y="{xy(la, lo)[1]:.0f}">{bi(en, cy, "tspan")}</text>' for en, cy, la, lo, c in HO.REGIONS)
    routes, legend = "", ""
    for n, (en, cy, pts) in enumerate(HO.ROUTES):
        p = [xy(*q) for q in pts]
        d = f"M{p[0][0]:.0f},{p[0][1]:.0f}"
        for j in range(len(p) - 1):  # a smooth curve through the points (Catmull-Rom as Bézier curves)
            a, b, c, d2 = p[max(j - 1, 0)], p[j], p[j + 1], p[min(j + 2, len(p) - 1)]
            d += (f" C{b[0] + (c[0] - a[0]) / 6:.0f},{b[1] + (c[1] - a[1]) / 6:.0f} "
                  f"{c[0] - (d2[0] - b[0]) / 6:.0f},{c[1] - (d2[1] - b[1]) / 6:.0f} {c[0]:.0f},{c[1]:.0f}")
        col = ROUTE_COL[n % len(ROUTE_COL)]
        routes += f'<path class="nm-route" d="{d}" stroke="{col}" marker-end="url(#nm-arr{n})"/>'
        routes += (f'<marker id="nm-arr{n}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
                   f'<path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
        legend += f'<li><i style="background:{col}"></i>{bi(en + " comes south", cy + " yn dod i’r de")}</li>'
    label = "Map of Yr Hen Ogledd, the Old North‖Map o’r Hen Ogledd"
    svg = (f'<svg class="ar-map nm" viewBox="-6 -6 612 667" role="img" aria-label="{e(label)}">'
           f'<rect class="nm-sea" x="-6" y="-6" width="612" height="667"/><path class="nm-ire" d="{g["ire"]}"/><path class="land" d="{g["land"]}"/>'
           f'<path class="nm-wales" d="{g["wales"]}"/>{regs}{routes}{pins}</svg>')
    fig = (f'<figure class="nm-fig">{svg}<figcaption><ul class="nm-key"><li><i class="nm-k-wales"></i>{bi("Wales today", "Cymru heddiw")}</li>'
           f'<li><i class="nm-k-foe"></i>{bi("Kingdoms of the Angles", "Teyrnasoedd yr Eingl")}</li>{legend}</ul>'
           f'{bi("The kingdoms of the Men of the North, about AD 600, and the roads they took to Wales. Tap a number to read about the place.", "Teyrnasoedd Gwŷr y Gogledd, tua 600 OC, a’r ffyrdd a gymerasant i Gymru. Tapiwch rif i ddarllen am y lle.")}'
           f' · {bi("Outline", "Amlinell")}: <a href="https://www.naturalearthdata.com/" target="_blank" rel="noopener">Natural Earth</a></figcaption></figure>')
    places = section(f'<p class="lede">{bi(f"{len(HO.MAP)} places of the Old North and of the men who came south to Wales.", f"{len(HO.MAP)} o leoedd yr Hen Ogledd ac o’r gwŷr a ddaeth i’r de i Gymru.")}</p>'
                     f'<ol class="ar-list nm-list">{items}</ol>', "The places of the Old North", "Lleoedd yr Hen Ogledd")
    return fig, places


def north_circle(slug):
    """The Men of the North (src/hen_ogledd.py): the whole set, on each of their pages. Only people with a page are shown."""
    if slug not in HO.ALL_IDS:
        return ""
    out = ""
    for en, cy, ids in HO.GROUPS:
        ids = [s for s in ids if s in PERSON]
        if not ids:
            continue
        chips = "".join(lit_person_chip(s).replace("<a ", '<a aria-current="page" ', 1) if s == slug else lit_person_chip(s) for s in ids)
        out += f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{chips}</div>'
    more = " ".join(f'<a class="btn" href="{u}">{bi(a, b)} →</a>' for u, a, b in HO.LINKS)
    lead = bi("The kings, poets and saints of Yr Hen Ogledd, the Old North: the Britons of the lands between the Clyde and the Pennines, whose poems and pedigrees Wales has kept for fourteen hundred years.",
              "Brenhinoedd, beirdd a saint yr Hen Ogledd: Brythoniaid y tiroedd rhwng y Clud a’r Pennines, y cadwodd Cymru eu cerddi a’u hachau am bedair canrif ar ddeg.")
    return section(f'<div class="ar-circle"><p class="lede">{lead}</p>{out}<p class="ar-more">{more}</p></div>', "Gwŷr y Gogledd, the Men of the North", "Gwŷr y Gogledd")
def brittany_map():
    """The map in the Brittany long read (src/brittany.py): Wales, Cornwall and Brittany with the saints' places numbered,
    the sea roads they sailed and the old names of the Breton kingdoms. Outlines from src/geo/brittany.json (Natural Earth)."""
    import brittany as BZ
    g = json.loads(read("geo", "brittany.json"))
    def xy(lat, lon):
        return (lon - g["w"]) * g["k"] * g["sc"], (g["n"] - lat) * g["sc"]
    pins, items, seen = "", "", []
    for i, (en, cy, lat, lon, ten, tcy, link) in enumerate(BZ.PINS, 1):
        x0, y0 = xy(lat, lon)
        x, y = x0, y0
        for dx, dy in NUDGES:  # a pin that would sit on another moves aside, with a short line back to the real spot
            if all((px - x0 - dx) ** 2 + (py - y0 - dy) ** 2 >= 25 ** 2 for px, py in seen):
                x, y = x0 + dx, y0 + dy
                break
        if (x, y) != (x0, y0):
            pins += f'<circle class="ar-dot" cx="{x0:.0f}" cy="{y0:.0f}" r="3" fill="#d43c34"/><line class="ar-lead" x1="{x0:.0f}" y1="{y0:.0f}" x2="{x:.0f}" y2="{y:.0f}"/>'
        seen.append((x, y))
        pins += (f'<a href="#bz-{i}" class="ar-pin"><circle cx="{x:.0f}" cy="{y:.0f}" r="12"/>'
                 f'<text x="{x:.0f}" y="{y + 5:.0f}">{i}</text><title data-cy="{e(cy)}">{e(en)}</title></a>')
        more = f'<a class="wl" href="{link}">{bi(en, cy)}</a>' if link else ""
        items += f'<li id="bz-{i}"{' class="wl-card"' if link else ""}><b>{bi(en, cy)}</b><p>{bi(ten, tcy)}{more}</p></li>'
    roads = ""
    for pts in BZ.ROUTES:
        (ax, ay), (bx, by), (cx, cy_) = [xy(*p) for p in pts]
        roads += f'<path class="bm-road" d="M{ax:.0f} {ay:.0f} Q{bx:.0f} {by:.0f} {cx:.0f} {cy_:.0f}" marker-end="url(#bm-arrow)"/>'
    labels = "".join(f'<text class="bm-lab {c}" x="{xy(la, lo)[0]:.0f}" y="{xy(la, lo)[1]:.0f}">{bi(en, cy, "tspan")}</text>' for en, cy, la, lo, c in BZ.LABELS)
    svg = (f'<svg class="ar-map bm-map" viewBox="0 0 {g["W"]} {g["H"]:.0f}" role="img" aria-label="Map of Wales, Cornwall and Brittany with the places of the saints‖Map o Gymru, Cernyw a Llydaw gyda lleoedd y saint">'
           f'<defs><marker id="bm-arrow" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#e8c26a"/></marker></defs>'
           f'<path class="land" d="{g["land"]}"/><path class="bm-home" d="{g["wales"]}"/><path class="bm-kin" d="{g["cornwall"]}"/><path class="bm-kin2" d="{g["devon"]}"/>'
           f'<path class="bm-home" d="{g["brittany"]}"/>{roads}{labels}{pins}</svg>')
    lede = bi("The places of the story: where the saints were trained in Wales, the road they took by way of Cornwall, and the churches and cities they founded in Brittany. Tap a number to read about it.",
              "Lleoedd yr hanes: lle hyfforddwyd y saint yng Nghymru, y ffordd a gymerasant drwy Gernyw, a’r eglwysi a’r dinasoedd a sefydlwyd ganddynt yn Llydaw. Tapiwch rif i ddarllen amdano.")
    credit = bi("Coastlines: Natural Earth (public domain).", "Arfordiroedd: Natural Earth (parth cyhoeddus).")
    return section(f'<p class="lede">{lede}</p><div class="ar-grid"><div class="ar-mapbox">{svg}<p class="bm-cr">{credit}</p></div><ol class="ar-list">{items}</ol></div>',
                   "Map: from Wales to Llydaw", "Map: o Gymru i Lydaw")


def tale_page(t, i):
    """A guide to one tale of the Mabinogion (src/mabinogi_tales.py): the facts, the whole tale, its people and its places."""
    tl = MT.TALES
    prev_t, next_t = (tl[i - 1] if i > 0 else None), (tl[i + 1] if i + 1 < len(tl) else None)
    grp = next(g for g in MT.GROUPS if g[0] == t["group"])
    crumbs = f'<a href="index.html">{SITE}</a> / <a href="legends.html">{bi("Legends", "Chwedlau")}</a> / <a href="mabinogion.html">{bi("The Mabinogion", "Y Mabinogion")}</a>'
    ppl = "".join(lit_person_chip(s) for s in t["people"])
    links = ""
    if t["legend"]:
        lg = LEGEND.get(t["legend"][7:-5])
        if lg:
            links += f'<a class="btn solid" href="{t["legend"]}">{bi("Read the retelling: " + lg["en"], "Darllen y chwedl: " + lg["cy"])} →</a> '
    full = LIB.FOR_PAGE.get(f'mabinogi-{t["id"]}.html')
    if full and full[1]:   # the whole text, the Welsh beside Lady Charlotte Guest's English (src/library.py)
        links = f'<a class="btn solid" href="{LIB.ch_href(*full)}">{bi("Read the whole text, the Welsh beside the English", "Darllen y chwedl gyfan, y Gymraeg wrth ochr y Saesneg")} →</a> ' + links.replace("btn solid", "btn")
    links += "".join(f'<a class="btn" href="{h}">{bi(en, cy)} →</a> ' for h, en, cy in t.get("links", []))  # extra links on a tale (e.g. a long read)
    links += (f'<a class="btn" href="story-mabinogi.html">{bi("The books that kept the stories", "Y llyfrau a gadwodd y chwedlau")} →</a> '
              f'<a class="btn" href="mabinogion.html">{bi("All the stories", "Pob chwedl")} →</a>')
    body = (f'<section class="article"><div class="wrap narrow"><p class="byline"><span>{bi(grp[1], grp[2])}</span></p>'
            f'{prose_bi(t["pEn"], t["pCy"], "story prose")}<p class="l-links">{links}</p></div></section>')
    who = section(f'<div class="ar-circle"><div class="ppl">{ppl}</div></div>', "People in the text", "Pobl y chwedl") if ppl else ""
    hero_ref = PX.PAGE.get(f'mabinogi-{t["id"]}.html', "")
    hero_file = hero_ref[2:].split("@")[0] if hero_ref.startswith("c:") else None
    figs = "".join(lit_fig(f) for f in t.get("figs", []) if f[0] != hero_file)  # the picture at the top is not shown twice
    figs = section(f'<div class="mb-figs">{figs}</div>', "In pictures", "Lluniau’r chwedl") if figs else ""
    pins = sum(1 for x in t["places"] if x[2] is not None)
    where = section(f'<p class="lede">{bi("1 place in Wales where the story unfolds. Tap the number to read about it." if pins == 1 else f"{pins} places in Wales where the story unfolds. Tap a number to read about it.", "1 lle yng Nghymru lle mae’r chwedl yn digwydd. Tapiwch y rhif i ddarllen amdano." if pins == 1 else f"{pins} o leoedd yng Nghymru lle mae’r chwedl yn digwydd. Tapiwch rif i ddarllen amdano.")}</p>'
                    + pin_map(t["places"], "lle", f'Map of the places of {t["en"]}‖Map o leoedd {t["cy"]}'), "Places in the text", "Lleoedd y chwedl") if t["places"] else ""
    pager = ((f'<a class="btn" href="mabinogi-{prev_t["id"]}.html">← {bi(prev_t["en"], prev_t["cy"])}</a>' if prev_t else f'<a class="btn" href="mabinogion.html">← {bi("The Mabinogion", "Y Mabinogion")}</a>')
             + (f'<a class="btn solid" href="mabinogi-{next_t["id"]}.html">{bi(next_t["en"], next_t["cy"])} →</a>' if next_t else f'<a class="btn solid" href="mabinogion.html">{bi("The Mabinogion", "Y Mabinogion")} →</a>'))
    main = (hero(t["era"], crumbs, "book", t["n"][0], t["n"][1], t["en"], t["cy"], t["sumEn"], t["sumCy"], art="book")
            + body + figs + who + where + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": f'{t["cy"]} ({t["en"]})', "description": t["sumEn"], "inLanguage": ["en", "cy"],
          "about": {"@type": "Book", "name": t["cy"], "alternateName": t["en"], "inLanguage": "cy"}, "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page(f'mabinogi-{t["id"]}.html', f'{t["cy"]}: {t["en"]} · History of Wales', t["sumEn"], main, era=t["era"], ld=ld, active="legends.html", track=f'mabinogi:{t["id"]}')


def writers_circle(slug):
    """The writers who recorded early Wales (src/writers.py): the whole set, on each of their pages. Only people with a page are shown."""
    if slug not in WRT.ALL_IDS:
        return ""
    out = ""
    for en, cy, ids in WRT.GROUPS:
        ids = [s for s in ids if s in PERSON]
        if not ids:
            continue
        chips = ""
        for s in ids:
            c = lit_person_chip(s)
            chips += c.replace("<a ", '<a aria-current="page" ', 1) if s == slug else c
        out += f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{chips}</div>'
    built = {f'story-{x["id"]}.html' for x in F.STORIES}
    more = " ".join(f'<a class="btn" href="{u}">{bi(a, b)} →</a>' for u, a, b in WRT.LINKS if not u.startswith("story-") or u in built)
    lead = bi("The monks, scholars, storytellers and scribes who wrote down the history of early Wales, from Gildas to the soldier of Calais, each with a page of their own.",
              "Y mynachod, yr ysgolheigion, y storïwyr a’r copïwyr a ysgrifennodd hanes Cymru gynnar, o Gildas hyd filwr Calais, pob un â’i dudalen ei hun.")
    return section(f'<div class="ar-circle"><p class="lede">{lead}</p>{out}<p class="ar-more">{more}</p></div>', "Writers who recorded early Wales", "Awduron a gofnododd Gymru gynnar")



# ---------- "Lived at the same time" on person pages (Ifan, 17 Nov 2026: navigation idea 2) ----------
def life_span(dates):
    """A rough (start, end) of someone's life from their dates line ("1223–1282", "born 1960", "d. 1137", "fl. c. 1350",
    "fl. late 6th century"), or None for the legendary ones ("Age of Arthur"). Only used to find who lived at the same time."""
    t = dates.replace("–", "-").replace("AD ", "").strip()
    bc = " BC" in t
    t = t.replace(" BC", "")
    sign = -1 if bc else 1
    m = re.match(r"^fl\.\s*(early|mid|late)?\s*(\d+)(?:st|nd|rd|th) century$", t)
    if m:
        c0 = (int(m.group(2)) - 1) * 100 * sign
        a, b = {"early": (0, 40), "mid": (30, 70), "late": (60, 100), None: (0, 100)}[m.group(1)]
        return (c0 + a, c0 + b) if sign > 0 else (c0 - b, c0 - a)
    m = re.match(r"^(\d+)(?:st|nd|rd|th) century$", t)
    if m:
        c0 = (int(m.group(1)) - 1) * 100
        return (-c0 - 100, -c0) if bc else (c0, c0 + 100)
    nums = [int(x.replace(",", "")) for x in re.findall(r"\d[\d,]*", t)]
    if not nums:
        return None
    nums = [n * sign for n in nums]
    if t.startswith("fl."):
        return (nums[0] - 30, (nums[-1] if len(nums) > 1 else nums[0]) + 20)
    if t.startswith(("born", "b.")):
        return (nums[0], min(nums[0] + 85, datetime.date.today().year))
    if t.startswith(("d.", "died")):
        return (nums[0] - 60, nums[0])
    if len(nums) >= 2:
        return (nums[0], nums[-1])
    return (nums[0] - 30, nums[0] + 30)


def same_time(p, n=8):
    """The people whose lives overlapped this person's, nearest in time first, then shown in order of birth with
    this person among them. Empty for the legendary ones, or when fewer than three are found."""
    me = life_span(p[2])
    if not me:
        return []
    out = []
    for x in D.PEOPLE:
        if x[0] == p[0]:
            continue
        sp = life_span(x[2])
        if not sp or min(me[1], sp[1]) - max(me[0], sp[0]) < 5:
            continue
        out.append((abs(sp[0] - me[0]) + abs(sp[1] - me[1]) * 0.5, sp[0], x))
    out.sort(key=lambda r: r[0])
    out = [(st, x) for _, st, x in out[:n]]
    if len(out) < 3:
        return []
    out.append((me[0], p))
    return [x for _, x in sorted(out, key=lambda r: r[0])]


def time_chip(x, me=False):
    slug = x[0]
    ph = f"gallery/person-{slug}-s.webp" if ("person-" + slug) in GP.GALLERY else (photo_url(PH.PERSON_PHOTOS[slug][0], 240) if slug in PH.PERSON_PHOTOS else "")
    img = f'<img src="{ph}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">' if ph else ""
    return (f'<a href="person-{slug}.html"{" aria-current=page" if me else ""} data-era="{x[1]}"><span class="ava" aria-hidden="true">{e(x[3][0])}{img}</span>'
            f'<span class="st-t"><b>{bi(x[3], x[4])}</b><small>{bi(x[2], date_cy(x[2]))}</small></span></a>')


def _llaes(name):
    """Aspirate mutation after gyda/a/â: Cadwgan -> Chadwgan, Padarn -> Phadarn, Teilo -> Theilo."""
    if name[:1] in "CPT" and name[1:2] not in ("h", "H", "s", "") and name != "Cadw":
        return name[0] + "h" + name[1:]
    return name


def same_time_section(p):
    row = same_time(p)
    if not row:
        return ""
    lead = bi(f"In order of birth, with {p[3]} among them.", f"Yn nhrefn eu geni, {"gydag" if p[4][:1] in "AEIOUWYÂÊÎÔÛŴŶ" else "gyda"} {_llaes(p[4])} yn eu plith.")
    return section(f'<div class="same-time"><p class="st-lead">{lead}</p><div class="st-row">{"".join(time_chip(x, x[0] == p[0]) for x in row)}</div></div>',
                   "Lived at the same time", "Yn fyw yr un pryd")


def top_dup(slug):
    """" top-dup" when the person's own picture is already the picture at the top of their page (framed or full width):
    the copy in the text is then hidden on a computer, and kept on a phone, where the top shows it only as a backdrop."""
    path = f"person-{slug}.html"
    ref = PX.for_page(path)
    own = ref and ref.split("@")[0] in (f"g:person-{slug}", f"p:{slug}")
    return " top-dup" if own else ""


_AB_READY = []


def author_books(slug):
    """The "Books and writings" box (src/author_books.py), with the reading-list books by the same author added once."""
    if not _AB_READY:
        items = [it for v in list(REF.REFS.values()) + list(REF2.PAGES.values()) if v for it in v["items"]]
        items += [it for ex in REF2.SHELF_EXTRA.values() for it in ex]
        AUB.setup(D.PEOPLE, items)
        _AB_READY.append(1)

    def shop(who, title):
        return buyl(who, title)
    return AUB.box(slug, bi, e, shop)


# people whose name is only in the timeline through somebody else: Lewis Jones of Y Wladfa is not the rugby player, and Twm Siôn
# Cati (Thomas Jones) is not the painter of Pencerrig (outside audit, 28 Dec 2026, J78)
_EVENTS_OF_A_NAMESAKE = {"lewis-jones-rugby", "thomas-jones-pencerrig"}


def person_page(p):
    slug, eid = p[0], p[1]
    era = ERA[eid]
    long_en, long_cy = L.PEOPLE_LONG.get(slug) or D.PEOPLE_EXTRA_LONG[slug]
    full = PRL.LONG.get(slug)  # the fuller telling (src/person_long_*.py) takes the place of the short one, sound and all
    if full:
        long_en, long_cy = full["en"], full["cy"]
    related = [ev for ev in D.EVENTS if p[3] in ev[7] or p[3] in ev[5] or (slug == "dewi-sant" and "Dewi" in ev[7])]
    related = [] if slug in _EVENTS_OF_A_NAMESAKE else related
    same = [x for x in D.PEOPLE if x[1] == eid and x[0] != slug][:4]
    idx = D.PEOPLE.index(p)
    prev_p, next_p = D.PEOPLE[idx - 1] if idx > 0 else None, D.PEOPLE[idx + 1] if idx + 1 < len(D.PEOPLE) else None
    pager = (f'<a class="btn" href="person-{prev_p[0]}.html">← {bi(prev_p[3], prev_p[4])}</a>' if prev_p else f'<a class="btn" href="era-{eid}.html">← {bi(era["en"], era["cy"])}</a>') + \
            (f'<a class="btn solid" href="person-{next_p[0]}.html">{bi(next_p[3], next_p[4])} →</a>' if next_p else '<a class="btn solid" href="people.html">' + bi("All people", "Pawb") + " →</a>")
    fld = FIELD_LABEL.get(P2.FIELD.get(slug))
    # Top of a person page (Ifan, 7 Dec 2026, "can the page be laid out better?"): the In Brief first (src/inbrief.py puts it
    # at the empty "ib-at" mark), then one row of labels, then one row of links and the library button, then the story; the dates are
    # already in the hero, so they are not repeated here, and "What the name means" waits until after the story.
    meta = (f'<i class="ib-at"></i><div class="person-meta">{EVID.tag(EVID.person_kind(p), bi, EVID.person_src(p))} <span>{bi(p[5], p[6])}</span> <a href="era-{eid}.html">{bi(era["en"], era["cy"])}</a>'
            + (f' <a href="people.html?field={P2.FIELD[slug]}">{bi(*fld)}</a>' if fld else "")
            + "".join(f' <a href="people.html?field={k}">{bi(*FIELD_LABEL[k])}</a>' for k in P2.EXTRA_OF.get(slug, [])) + '</div>' + EVID.what(bi, EVID.person_kind(p)) + first_badge(slug))
    rl = realm_links(f"person-{slug}.html") + ft_link_for_person(f"person-{slug}.html") + saints_links(f"person-{slug}.html") + lit_link(slug) + see_links(slug)
    lib_btn = LIB.read_btn(f"person-{slug}.html")   # a life of this person printed in full in the library (src/library.py)
    lib_btn = lib_btn or LIB.scan_btn(f"person-{slug}.html")   # or his own book kept as a scan (SCAN_TOP)
    lib_btn = PP.jump(slug, bi) + lib_btn   # a poet: straight down to his poems (src/poet_poems.py)
    meta += f'<div class="p-go">{rl}{lib_btn}</div>' if rl or lib_btn else ""   # links and buttons in one row that wraps
    coded = any(a.startswith(("## ", "> ", "|| ")) for a in long_en)
    body = prose_bi(long_en, long_cy, cls="story prose", figs=(full or {}).get("figs")) if coded else paras(long_en, long_cy)  # a fuller page may have pictures ("!! key" in its figs)
    if full:  # laid out like a long read
        x = dict(id=f"person-{slug}", pEn=full["en"], pCy=full["cy"], figs=full.get("figs") or {}, mins=PRL.minutes(full))
        ids = head_ids(x)
        body = (f'<p class="byline ev-mins"><span>{x["mins"]} {bi("minute read", "munud o ddarllen")}</span></p>'
                + story_toc(x, ids) + story_body(x, ids))
    main = (hero(eid, f'<a href="index.html">{SITE}</a> / <a href="people.html">{bi("People", "Pobl")}</a> / <a href="era-{eid}.html">{bi(era["en"], era["cy"])}</a>', era["ill"], p[2], date_cy(p[2]), p[3], p[4], p[7], p[8], art=ERA_ART[eid])
            + section(meta + photo_fig(PH.PERSON_PHOTOS.get(slug), "portrait" + top_dup(slug), "person-" + slug) + PP.box(slug, bi, e) + body + NM.person_box(slug, bi) + f'<p class="share no-print"><button type="button" class="btn" data-copy="person-{slug}.html">{bi("Copy link to share", "Copïo dolen i’w rhannu")}</button></p>' + further(f"person:{slug}", p[9]), top=True).replace("<section>", '<section class="p-top">', 1)
            + author_books(slug)
            + PERSON_EXTRA.get(slug, lambda: "")()
            + arthur_circle(slug)
            + mabinogi_circle(slug)
            + princes_circle(slug)
            + writers_circle(slug)
            + north_circle(slug)
            + story_feature("people", slug)
            + person_places(slug)
            + (section(f'<ol class="era-events">{"".join(event_li(ev) for ev in related)}</ol>', "On the timeline", "Ar y llinell amser") if related else "")
            + BP.section_for(BP.for_person(slug), "Battles", "Brwydrau")  # src/battlepages.py
            + set_block(f"person:{slug}")
            + (same_time_section(p) or section(f'<div class="people">{"".join(plaque(x) for x in same)}</div>', "Also in this age", "Hefyd yn yr oes hon"))
            + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Person", "name": p[3], "alternateName": p[4], "description": p[7]}
    ld.update(person_ld_dates(slug, p[2]))
    if p[9]:
        ld["sameAs"] = WIKI + p[9]
    return page(f"person-{slug}.html", SEO.with_role(p[3], p[5], SEO.SUFFIX), p[7], main, era=eid, ld=ld, og_type="profile", track=f"person:{slug}",
                cy=(SEO.with_role(p[4], p[6], " · Hanes Cymru"), None))


def person_ld_dates(slug, dates):
    """birthDate and deathDate for a person page's structured data (third audit, 17 November 2026): only from plain
    dates ("1878–1961", "born 1940", "d. 1283"), "c. 1359–c. 1415" as plain years, never from "fl.", and the full day when On this day has the
    birth or death on the person's own page in the same year ("1878-01-04")."""
    born = died = None
    m = re.fullmatch(r"(\d{3,4})–(\d{3,4})", dates)
    if m:
        born, died = m.groups()
    elif re.fullmatch(r"born \d{3,4}", dates):
        born = dates[5:]
    elif re.fullmatch(r"(?:d\.|died) (?:AD )?\d{2,4}", dates):   # "died AD 61" too (seventh site check)
        died = dates.split()[-1]
    elif re.fullmatch(r"(?:c\. )?\d{3,4}–(?:c\. )?\d{3,4}", dates):   # "c. 1512–1558", "c. 1359–c. 1415": the year as the page gives it,
        born, died = (x.replace("c. ", "") for x in dates.split("–"))   # year only, which search engines read as "that year" (tenth site check, 27 Nov 2026)
    elif re.fullmatch(r"died c\. (?:AD )?\d{2,4}", dates):
        died = dates.split()[-1]
    out = {}
    for key, y, kind in (("birthDate", born, "born"), ("deathDate", died, "died")):
        if not y:
            continue
        day = next((r[0] for r in OTD.OTD if r[2] == kind and r[1] == int(y) and r[7].split("#")[0] == f"person-{slug}.html"), None)
        out[key] = f"{int(y):04d}-{day}" if day else f"{int(y):04d}"
    return out


# ---------- place pages ----------
from visitplan import PARK_NAME  # noqa: E402  (a walk from a car park names the car park on its Directions button)


def directions_url(pl):
    import visitplan as _VP
    la, lo = _VP.PARK_AT.get(pl.get("id"), (pl["lat"], pl["lon"]))   # a walk from a car park: directions lead to the car park (audit 21 Dec 2026, E01)
    return f'https://www.google.com/maps/dir/?api=1&destination={la},{lo}'


def visit_info(pid):
    """(who en, who cy, official url, entry en, entry cy, postcode) for a place, or None (src/visit.py)."""
    v = VS.VISIT.get(pid)
    if not v:
        return None
    who = v["who"] if isinstance(v["who"], tuple) else VS.WHO[v["who"]]
    ent = VS.ENTRY[v["entry"]]
    return who[0], who[1], v["url"], ent[0], ent[1], v["pc"]


def map_visit(p):
    """The visiting line on the map card: [who en, who cy, official url, entry en, entry cy, postcode, directions url]."""
    v = visit_info(p["id"])
    return list(v) + [directions_url(p)] if v else None


def status_line(pid):
    """The one stored "closed for now" line for a place (src/visit.py STATUS), with its official link and the day it was checked."""
    st = VS.STATUS.get(pid)
    if not st:
        return ""
    who = bi(*st.get("by", ("Museum Wales", "Amgueddfa Cymru")))
    src = (f'<a href="{e(st["url"])}" target="_blank" rel="noopener">{who} ↗</a>' if st.get("url")
           else f'<span class="visit-src">{who}</span>')   # a source with a broken site stays as plain text (22 Dec 2026)
    return (f'<span class="visit-status"><b>{bi(*st["status"])}</b> {src}'
            f' <small>({bi("checked " + st["checked"][0], "gwiriwyd " + st["checked"][1])})</small></span>')


def visit_box(pl):
    """The Visiting box: who looks after the place, the official page for times and prices, entry, postcode, directions."""
    pid = pl["id"]
    v = VS.VISIT.get(pid)
    if not v:
        return ""
    who_en, who_cy, url, ent_en, ent_cy, pc = visit_info(pid)
    off = (f' <a href="{e(url)}" target="_blank" rel="noopener">{bi("Opening times and prices", "Amseroedd agor a phrisiau")} ↗</a>' if url else "")
    rows = f'<div><dt>{bi("Looked after by", "Yng ngofal")}</dt><dd>{bi(e(who_en[0].upper() + who_en[1:]), e(who_cy[0].upper() + who_cy[1:]))}{off}</dd></div>'
    for w, u, wen, wcy in v["also"]:
        wn = w if isinstance(w, tuple) else VS.WHO[w]
        rows += (f'<div><dt>{bi("Also", "Hefyd")}</dt><dd>{bi(e(wn[0][0].upper() + wn[0][1:] + ": " + wen), e(wn[1][0].upper() + wn[1][1:] + ": " + wcy))}'
                 + (f' <a href="{e(u)}" target="_blank" rel="noopener">{bi("Their page", "Eu tudalen")} ↗</a>' if u else "") + "</dd></div>")
    st = status_line(pid)
    if not st:   # a place closed for now shows no prices (audit, 12 Dec 2026, item 1)
        rows += f'<div><dt>{bi("Entry", "Mynediad")}</dt><dd>{bi(ent_en, ent_cy)}</dd></div>'
    if st:
        rows = f'<div><dt>{bi("Now", "Nawr")}</dt><dd>{st}</dd></div>' + rows
    where = (f'{bi("Postcode", "Cod post")} <b>{e(pc)}</b> · ' if pc else "") + \
        (f'<a href="{directions_url(pl)}" target="_blank" rel="noopener">{bi(*(("Directions to " + PARK_NAME[pl["id"]][0], "Cyfarwyddiadau i " + PARK_NAME[pl["id"]][1]) if pl.get("id") in PARK_NAME else ("Directions", "Cyfarwyddiadau")))} ↗</a> · '
         f'<a href="map.html#lle-{pid}">{bi("On this site’s map", "Ar fap y wefan hon")} →</a>'
         + (f' · <a href="visit.html?from=s:{pid}">{bi("Plan a day out from here", "Cynllunio diwrnod allan o’r fan hon")} →</a>' if pid not in VP.NOT_A_STOP and pid not in VS.STATUS else ""))
    rows += f'<div><dt>{bi("Getting there", "Cyrraedd")}</dt><dd>{where}</dd></div>'
    note = f'<p class="visit-note">{bi(*v["note"])}</p>' if v.get("note") else ""
    pic = card_pic(f"place-{pid}.html")  # the place's own photo behind the box (src/panels.py)
    return (f'<aside class="visit-box{" pbg" if pic else ""}" aria-label="Visiting‖Ymweld"{PN.bg_style(pic[0]) if pic else ""}><h2>{bi("Visiting", "Ymweld")}</h2><dl>{rows}</dl>{note}'
            f'<p class="visit-small">{bi("Check the official page before you travel: times change, and some sites close in winter.", "Edrychwch ar y dudalen swyddogol cyn teithio: mae amseroedd yn newid, ac mae rhai safleoedd yn cau yn y gaeaf.")}</p></aside>')


def place_people(pid):
    """Links to the people of a place (src/places3.py PEOPLE). Slugs with no page yet are left out until they have one."""
    xs = [PERSON[s] for s in PL3.PEOPLE.get(pid, []) if s in PERSON]
    links = [(href, en, cy) for href, en, cy in PL3.LINKS.get(pid, [])]
    if not xs and not links:
        return ""
    out = ""
    if xs:
        out += (f'<p class="eyebrow">{bi("People of this place", "Pobl y lle hwn")}</p><p class="pl-people">'
                + "".join(f'<a href="person-{x[0]}.html">{bi(x[3], x[4])}</a>' for x in xs) + "</p>")
    if links:
        out += (f'<p class="eyebrow">{bi("More on this site", "Mwy ar y wefan hon")}</p><p class="pl-people">'
                + "".join(f'<a href="{h}">{bi(en, cy)} →</a>' for h, en, cy in links) + "</p>")
    return f'<div class="pl-links">{out}</div>'


# person -> the places linked with them (src/places3.py PEOPLE), for "Places to visit" on person pages
PERSON_PLACES = {}
for _pid, _slugs in PL3.PEOPLE.items():
    for _s in _slugs:
        PERSON_PLACES.setdefault(_s, []).append(_pid)


def person_places(slug):
    xs = [PLACE[x] for x in PERSON_PLACES.get(slug, []) if x in PLACE]
    return section(f'<div class="era-places">{"".join(place_tile(x) for x in xs)}</div>', "Places to visit", "Lleoedd i ymweld â nhw") if xs else ""


def place_page(pl):
    pid, eid = pl["id"], pl["era"]
    era = ERA[eid]
    long_en, long_cy = L.PLACE_LONG.get(pid, ([], []))
    related = [ev for ev in D.EVENTS if ev[10] == pid]
    # and the events that name the place, though they are pinned elsewhere (Ifan, 17 Nov 2026: join places up)
    pnames = [n for n in {pl["en"], pl["cy"]} if len(n) > 4]
    related += [ev for ev in D.EVENTS if ev[10] != pid and pnames and TOWNP._named(ev[5] + ". " + ev[7], pnames)]
    related = sorted(related, key=lambda ev: D.EVENTS.index(ev))[:14]
    near = sorted([x for x in D.PLACES if x["id"] != pid], key=lambda x: (x["lat"] - pl["lat"]) ** 2 + ((x["lon"] - pl["lon"]) * 0.61) ** 2)[:3]
    osm = f'https://www.openstreetmap.org/?mlat={pl["lat"]}&mlon={pl["lon"]}#map=14/{pl["lat"]}/{pl["lon"]}'
    meta = (f'<div class="person-meta"><span>{bi(pl["year"], date_cy(pl["year"]))}</span> <span>{latlon_bi(pl["lat"], pl["lon"])}</span> '
            f'<a href="{osm}" target="_blank" rel="noopener">{bi("Open in a map", "Agor mewn map")} ↗</a> <a href="map.html#lle-{pid}">{bi("On this site’s map", "Ar fap y wefan hon")} →</a></div>')
    rl = realm_links(f"place-{pid}.html") + saints_links(f"place-{pid}.html")
    meta += f'<p class="realm-links">{rl}</p>' if rl else ""
    coded = any(a.startswith(("## ", "> ", "|| ")) for a in long_en)
    body = prose_bi(long_en, long_cy, cls="story prose") if coded else paras(long_en, long_cy)
    main = (hero(eid, f'<a href="index.html">{SITE}</a> / <a href="sites.html">{bi("Scheduled Monuments Map", "Map Henebion Cofrestredig")}</a> / <a href="era-{eid}.html">{bi(era["en"], era["cy"])}</a>', pl["ill"], era["en"], era["cy"], pl["en"], pl["cy"], pl["dEn"], pl["dCy"], art=ERA_ART[eid])
            + section(meta + photo_fig(PH.PLACE_PHOTOS.get(pid), "", "place-" + pid) + NM.place_box(pid, bi) + body + R3D.place_block(pid, bi, e) + visit_box(pl) + place_people(pid) + further(f"place:{pid}", pl["src"]), top=True)
            + (section(TN.place_block(pid), "Then and now", "Ddoe a heddiw") if pid in TN.BY_PLACE else "")
            + story_feature("places", pid)
            + (section(f'<ol class="era-events">{"".join(event_li(ev) for ev in related)}</ol>', "What happened here", "Beth ddigwyddodd yma") if related else "")
            + BP.section_for(BP.for_place(pl), "Battles fought here", "Brwydrau a ymladdwyd yma") + BP.connected_for(pl)  # src/battlepages.py
            + set_block(f"place:{pid}")
            + section(f'<div class="era-places">{"".join(place_tile(x) for x in near)}</div>', "Historic places nearby", "Lleoedd hanesyddol gerllaw")
            + section(TOWNP.around(pl["lat"], pl["lon"], pl, f"map.html#lle-{pid}", skip={b["id"] for b in BP.for_place(pl)}), "Around here", "O amgylch y lle"))
    ld = {"@context": "https://schema.org", "@type": "TouristAttraction", "name": pl["en"], "alternateName": pl["cy"], "description": pl["dEn"],
          "geo": {"@type": "GeoCoordinates", "latitude": pl["lat"], "longitude": pl["lon"]}}
    return page(f"place-{pid}.html", f'{pl["en"]} · History of Wales', pl["dEn"], main, era=eid, ld=ld, og_type="place", track=f"place:{pid}",
                extra=(TN_JS if pid in TN.BY_PLACE else "") + (R3D.JS if pid in R3D.BY_PLACE else ""))


# ---------- trails ----------
# A stop is ("event", title) | ("person", slug) | ("place", id) | ("story", id) | ("legend", id)
# | ("page", href, era, dateEn, dateCy, titleEn, titleCy, textEn, textCy). A story, legend or page may add
# its own date label: ("story", id, dateEn, dateCy). A story that is not on the site yet is left out until it is,
# so a trail can name a long read another thread is still writing. Every stop links to its full page.
STORY_BY_ID = {x["id"]: x for x in F.STORIES}
LEGEND_BY_ID = {x["id"]: x for x in F.LEGENDS}


def trail_stops(t):
    return [it for it in t["items"] if (it[0] != "story" or it[1] in STORY_BY_ID) and (it[0] != "legend" or it[1] in LEGEND_BY_ID)]


def trail_era(t):
    """The age a trail belongs to: the age most of its stops are in (review list 8, no. 164; every trail used to be filed
    under the Age of Princes). Ties go to the earliest such age, in the order of D.ERAS."""
    import collections
    seen = collections.Counter(re.findall(r'<li class="wl-card[^"]*" data-era="([a-z0-9-]+)"', "".join(trail_item(it) for it in trail_stops(t))))
    if not seen:
        return "medieval"
    order = [x["id"] for x in D.ERAS]
    top = max(seen.values())
    return min((k for k, v in seen.items() if v == top), key=lambda k: order.index(k) if k in order else 99)


def _stop(era, date_en, date_cy, href, en, cy, text_en, text_cy, extra=""):
    # the heading link is the one keyboard stop; the whole-card link stays for the mouse and touch only (review list 3, no. 55)
    full = f'<a class="wl" href="{href}" tabindex="-1" aria-hidden="true">{bi(en, cy)}</a>'
    pic = row_pic(card_pic(href), ERA.get(era, ERA["medieval"])["ill"])
    return (f'<li class="wl-card has-pic" data-era="{era}"><time>{bi(date_en, date_cy)}</time><div><h3><a href="{href}">{bi(en, cy)}</a></h3>'
            f'<p>{bi(text_en, text_cy)}</p>{full}{f'<div class="links">{extra}</div>' if extra else ""}</div>{pic}</li>')


def trail_item(item):
    kind, ref = item[0], item[1]
    if kind == "person":
        p = PERSON[ref]
        return _stop(p[1], p[2], date_cy(p[2]), f"person-{ref}.html", p[3], p[4], p[7], p[8])
    if kind == "place":
        p = PLACE[ref]
        return _stop(p["era"], p["year"], date_cy(p["year"]), f"place-{ref}.html", p["en"], p["cy"], p["dEn"], p["dCy"])
    if kind == "story":
        x = STORY_BY_ID[ref]
        d = item[2:4] if len(item) > 2 else (f'{x["mins"]} min read', f'{x["mins"]} munud')
        return _stop(x["era"], d[0], d[1], f"story-{ref}.html", x["en"], x["cy"], x["sumEn"], x["sumCy"])
    if kind == "legend":
        x = LEGEND_BY_ID[ref]
        d = item[2:4] if len(item) > 2 else ("Welsh tradition", "Traddodiad Cymru")
        return _stop(x["era"], d[0], d[1], f"legend-{ref}.html", x["en"], x["cy"], x["sumEn"], x["sumCy"])
    if kind == "page":
        href, era, den, dcy, en, cy, ten, tcy = item[1:]
        return _stop(era, den, dcy, href, en, cy, ten, tcy)
    ev = EVENT_BY_TITLE[ref]
    return event_li(ev, title_link=True)



def trail_page(t, i):
    nxt = L.TRAILS[(i + 1) % len(L.TRAILS)]
    te = trail_era(t)
    main = (hero(te, f'<a href="index.html">{SITE}</a> / <a href="trails.html">{bi("Trails", "Llwybrau")}</a>', t["ill"], "Trail", "Llwybr", t["en"], t["cy"], art=TRAIL_ART.get(t["id"], "castle"))
            + section(paras(t["introEn"], t["introCy"])
                      + (prose_bi(TRR.ADD[t["id"]]["en"], TRR.ADD[t["id"]]["cy"], "story prose") if t["id"] in TRR.ADD else ""), top=True)
            + section(f'<ol class="era-events trail">{"".join(trail_item(it) for it in trail_stops(t))}</ol>', "Stops on the trail", "Arosfannau ar y llwybr")
            + section(f'<div class="pager"><a class="btn" href="trails.html">← {bi("All trails", "Pob llwybr")}</a><a class="btn solid" href="trail-{nxt["id"]}.html">{bi(nxt["en"], nxt["cy"])} →</a></div>'))
    return page(f"trail-{t['id']}.html", f'{t["en"]}: a Welsh history trail · History of Wales', t["introEn"][0], main, era=te, active="trails.html",
                cy=(f'{t["cy"]}: llwybr drwy hanes Cymru · Hanes Cymru', t["introCy"][0]))


def trails_index():
    cards = "".join(f'<a class="chap" href="trail-{t["id"]}.html" data-era="{D.ERAS[i % len(D.ERAS)]["id"]}">{ban_pic(card_pic(f"trail-{t['id']}.html")) or f'<svg aria-hidden="true"><use href="#i-{t["ill"]}"/></svg>'}'
                    f'<span class="span">{len(trail_stops(t))} {bi("stops", "arhosfan")}</span><h3>{bi(t["en"], t["cy"])}</h3><p>{bi(t["introEn"][0], t["introCy"][0])}</p>'
                    f'</a>' for i, t in enumerate(L.TRAILS))
    main = (hero("modern", f'<a href="index.html">{SITE}</a>', "mtn", "Themed trails", "Llwybrau thema", "Trails through Welsh history", "Llwybrau drwy hanes Cymru",
                 "Follow one thread through the centuries.", "Dilynwch un edefyn drwy’r canrifoedd.", art="arches")
            + section(f'<h2 class="sr-only">{bi("All trails", "Pob llwybr")}</h2><div class="chapters">{cards}</div>', top=True)
            + section(SCH.teachers_box(), "School Trails With a Quiz", "Llwybrau Ysgol Gyda Chwis"))
    return page("trails.html", "Trails · History of Wales", f"{len(L.TRAILS)} themed trails through Welsh history: kings and princes, Arthur, saints, the language, castles, rebels, poets, women, the sea, chapel and song, iron and coal, and more.", main, era="modern", og_type="website", active="trails.html")


# ---------- teachers ----------
# Events dated by later tradition: the quiz sheet says so beside the question, with when the account was written (audit and Ifan, 29 Nov 2026)
QUIZ_TRAD = {
    "Brân Fendigaid brings the faith from Rome": (
        "according to tradition, told in the Welsh Triads and Achau y Saint, printed in the Myvyrian Archaiology in 1801; Rice Rees dated it from AD 58 in 1836",
        "yn ôl traddodiad, a adroddir yn y Trioedd ac Achau y Saint, a argraffwyd yn y Myvyrian Archaiology yn 1801; dyddiodd Rice Rees ef o 58 OC yn 1836"),
    "Joseph of Arimathea comes to Ynys Wydrin": (
        "according to tradition, told in the additions made at Glastonbury to William of Malmesbury’s history in the 1200s, and by John of Glastonbury in the 1300s",
        "yn ôl traddodiad, a adroddir yn yr ychwanegiadau a wnaed yn Glastonbury at hanes William o Malmesbury yn y 1200au, a chan John o Glastonbury yn y 1300au"),
}

# A clearer clue on the quiz sheet than the event's own short title (audit, 30 Nov 2026: 1842 is the gas battery; the first cell was 1839)
QUIZ_CLUE = {"The fuel cell": ("Grove’s multi-cell gas battery", "Batri nwy aml-gell Grove")}


def quiz_sheet(era, n=10):
    evs = [ev for ev in D.EVENTS if ev[0] == era["id"]]
    pick, seen = [], set()
    for ev in sorted(evs, key=lambda x: -x[9]):  # turning points first; one event per date, so every letter in the bank fits one answer only
        if year_label(ev) not in seen and len(pick) < n:
            seen.add(year_label(ev))
            pick.append(ev)
    pick = sorted(pick, key=lambda x: x[5])  # mixed order: alphabetical by title, not by date
    years = sorted(pick, key=lambda x: x[1])
    letters = "ABCDEFGHIJKL"
    rows = "".join(f'<tr><td>{k + 1}</td><td>{bi(*QUIZ_CLUE.get(ev[5], (ev[5], ev[6])))}{f' <small class="muted">({bi(*QUIZ_TRAD[ev[5]])})</small>' if ev[5] in QUIZ_TRAD else ""} {EVID.tag(EVID.event_kind(ev), bi, EVID.event_src(ev))}</td><td class="blank"></td></tr>' for k, ev in enumerate(pick))
    bank = " · ".join(f"<b>{letters[k]}</b> {bi(year_label(ev), year_label(ev, True))}" for k, ev in enumerate(years))
    key = ", ".join(f"{k + 1}{letters[years.index(ev)]}" for k, ev in enumerate(pick))
    return (f'<div class="sheet-print"><h3 class="sheet-h">{bi(era["en"], era["cy"])}: {bi("match the event to the date", "parwch y digwyddiad â’r dyddiad")}</h3>'
            f'<p class="muted">{bi("Name", "Enw")}: ____________________ &nbsp; {bi("Class", "Dosbarth")}: ________</p>'
            f'<p class="bank">{bank}</p>{EVID.key(bi)}<table class="qs"><thead><tr><th>#</th><th>{bi("Event", "Digwyddiad")}</th><th>{bi("Letter", "Llythyren")}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<details class="answers-key"><summary>{bi("Answers", "Atebion")}</summary><p>{key}</p></details></div>')


# Welsh archives for pupils' own research (site audit, November 2026: sources beyond Wikipedia for the classroom).
ARCHIVES = [
    ("https://biography.wales/", "https://bywgraffiadur.cymru/", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
     "Free lives of thousands of Welsh people, written by historians, in English and Welsh. The person pages on this site link to it where it has an entry.",
     "Bywgraffiadau rhad ac am ddim o filoedd o Gymry, gan haneswyr, yn Gymraeg ac yn Saesneg. Mae tudalennau pobl y wefan hon yn cysylltu ag ef lle mae ganddo gofnod."),
    ("https://coflein.gov.uk/", "https://coflein.gov.uk/", "Coflein", "Coflein",
     "The national record of the historic places of Wales, from the Royal Commission, with plans, aerial photographs and surveys.",
     "Cofnod cenedlaethol lleoedd hanesyddol Cymru, gan y Comisiwn Brenhinol, gyda chynlluniau, awyrluniau ac arolygon."),
    ("https://cadw.gov.wales/", "https://cadw.llyw.cymru/", "Cadw", "Cadw",
     "The Welsh Government’s historic environment service: the castles, abbeys and monuments in its care, with free resources for schools.",
     "Gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: y cestyll, yr abatai a’r henebion yn ei ofal, gydag adnoddau am ddim i ysgolion."),
    ("https://www.peoplescollection.wales/", "https://www.casgliadywerin.cymru/", "People’s Collection Wales", "Casgliad y Werin Cymru",
     "Photographs, documents, recordings and stories of Wales, shared by museums, archives and the people of Wales.",
     "Ffotograffau, dogfennau, recordiadau a straeon Cymru, wedi’u rhannu gan amgueddfeydd, archifau a phobl Cymru."),
    ("https://www.library.wales/", "https://www.llyfrgell.cymru/", "National Library of Wales", "Llyfrgell Genedlaethol Cymru",
     "The great manuscripts of Wales, old newspapers and maps, many free to read online.",
     "Llawysgrifau mawr Cymru, hen bapurau newydd a mapiau, llawer ohonynt am ddim i’w darllen ar-lein."),
]


def archives_list():
    return '<ul class="arch-list">' + "".join(
        f'<li class="wl-card"><b>{bi(en, cy)}</b><p>{bi(den, dcy)}</p>{_two(uen, ucy, en, cy).replace("<a ", "<a class=\"wl\" ", 1) if uen == ucy else _two(uen, ucy, en, cy).replace("<a class=\"l-en\"", "<a class=\"wl l-en\"").replace("<a class=\"l-cy\"", "<a class=\"wl l-cy\"")}</li>'
        for uen, ucy, en, cy, den, dcy in ARCHIVES) + "</ul>"


def teachers_page():
    blocks = ""
    for i, era in enumerate(D.ERAS):
        t = L.TEACH[era["id"]]
        acts_en = "".join(f"<li>{e(a)}</li>" for a in t["aEn"])
        acts_cy = "".join(f"<li>{e(a)}</li>" for a in t["aCy"])
        blocks += (f'<article class="lesson" data-era="{era["id"]}">{ban_pic(era_pic(era["id"]))}<p class="span">{bi(era["spanEn"], era["spanCy"])}</p><h3><a href="era-{era["id"]}.html">{bi(era["en"], era["cy"])}</a></h3>'
                   f'<p class="eq">{bi("Enquiry question", "Cwestiwn ymholi")}: <b>{bi(t["qEn"], t["qCy"])}</b></p>'
                   f'<ol class="l-en" lang="en">{acts_en}</ol><ol class="l-cy" lang="cy">{acts_cy}</ol></article>')
    sheets = "".join(quiz_sheet(era) for era in D.ERAS)
    intro_en = ["History of Wales is free to use in the classroom. Every page works in English and Welsh, and every event links to a source, so pupils can practise checking evidence.",
                "The site’s text is available under a Creative Commons Attribution-NonCommercial 4.0 licence (CC BY-NC 4.0). For non-commercial classroom use, you may copy, print and adapt it for lessons and worksheets if you credit History of Wales, link to the page and the licence, and say if you made changes. Photographs keep their own licences, shown with each one.",
                "The ideas below fit the Humanities Area of Learning and Experience in the Curriculum for Wales, with its focus on cynefin, enquiry and the diverse stories of Wales. Adapt them freely.",
                "On the worksheets and in the packs, every event and person carries a small label that says how we know about them: archaeology, early chronicle or recorded, and Mabinogi for a figure of the Four Branches. The labels appear on the printed worksheets too, so pupils can talk about the different kinds of evidence."]
    intro_cy = ["Mae Hanes Cymru am ddim i’w ddefnyddio yn y dosbarth. Mae pob tudalen yn gweithio yn Gymraeg ac yn Saesneg, ac mae pob digwyddiad yn cysylltu â ffynhonnell, fel y gall disgyblion ymarfer gwirio tystiolaeth.",
                "Mae testun y wefan ar gael dan drwydded Creative Commons Cydnabyddiaeth-AnFasnachol 4.0 (CC BY-NC 4.0). Ar gyfer defnydd anfasnachol yn y dosbarth, gallwch ei gopïo, ei argraffu a’i addasu ar gyfer gwersi a thaflenni gwaith os ydych yn cydnabod Hanes Cymru, yn rhoi dolen i’r dudalen ac i’r drwydded, ac yn dweud os newidioch chi rywbeth. Mae gan y ffotograffau eu trwyddedau eu hunain, a ddangosir gyda phob un.",
                "Mae’r syniadau isod yn addas ar gyfer Maes Dysgu a Phrofiad y Dyniaethau yng Nghwricwlwm i Gymru, gyda’i bwyslais ar gynefin, ymholi a straeon amrywiol Cymru. Addaswch nhw fel y mynnwch.",
                "Ar y taflenni gwaith ac yn y pecynnau, mae label bach ar bob digwyddiad a pherson sy’n dweud sut rydyn ni’n gwybod amdanyn nhw: archaeoleg, cronicl cynnar neu wedi’i gofnodi, a Mabinogi ar gyfer un o gymeriadau’r Pedair Cainc. Mae’r labeli ar y taflenni gwaith printiedig hefyd, fel y gall disgyblion drafod y gwahanol fathau o dystiolaeth."]
    main = (hero("industrial", f'<a href="index.html">{SITE}</a>', "book", "For teachers", "I athrawon", "History of Wales in the classroom", "Hanes Cymru yn y dosbarth",
                 "Twelve free teacher packs for the Curriculum for Wales, lesson ideas, enquiry questions and printable quiz sheets for each age.", "Deuddeg pecyn athrawon am ddim ar gyfer y Cwricwlwm i Gymru, syniadau gwersi, cwestiynau ymholi a thaflenni cwis i’w hargraffu ar gyfer pob oes.", art="book")
            + section(paras(intro_en, intro_cy), top=True)
            + section(TPK.packs_grid(), "Teacher packs, one for each age", "Pecynnau athrawon, un ar gyfer pob oes")
            + section(SCH.teachers_box(), "School trails and quizzes for pupils", "Llwybrau a chwisiau ysgol i ddisgyblion")
            + section(f'<div class="lessons">{blocks}</div>', "Lesson ideas", "Syniadau gwersi")
            + section(f'<p>{bi("For pupils’ own research, these Welsh archives are free and written or checked by specialists. The pages on this site link to them where they have a record.", "Ar gyfer ymchwil y disgyblion eu hunain, mae’r archifau Cymreig hyn am ddim ac wedi’u hysgrifennu neu eu gwirio gan arbenigwyr. Mae tudalennau’r wefan hon yn cysylltu â nhw lle mae ganddyn nhw gofnod.")}</p>{archives_list()}',
                      "Welsh archives to research in", "Archifau Cymreig i ymchwilio ynddynt")
            # two prints of the quiz sheets only (review list 5, nos. 61 and 75): pupils' sheets with no answers, and the
            # teacher's copy with every answer; the browser's own print of the page leaves the answers out too
            + section(f'<p class="no-print"><button type="button" class="btn solid" data-print="pupil">{bi("Print the quiz sheets for pupils", "Argraffu’r taflenni cwis i ddisgyblion")}</button> '
                      f'<button type="button" class="btn" data-print="teacher">{bi("Print with the answers, for the teacher", "Argraffu gyda’r atebion, i’r athro")}</button> '
                      f'<span class="muted">{bi("Prints only the quiz sheets, one age to a page, in whichever language is selected. The pupils’ copy has no answers.", "Yn argraffu’r taflenni cwis yn unig, un oes i bob tudalen, yn yr iaith a ddewiswyd. Does dim atebion ar gopi’r disgyblion.")}</span></p>{sheets}', "Printable quiz sheets", "Taflenni cwis i’w hargraffu")
            + section("<p>" + AB.rbi(f"Spotted a mistake, or have a resource to share? Email {AB.mail_link()}.", f"Wedi gweld camgymeriad, neu am rannu adnodd? Anfonwch e-bost at {AB.mail_link()}.") + "</p>"))
    return page("teachers.html", "For teachers · History of Wales", "Lesson ideas and printable quiz sheets on the history of Wales, in English and Welsh.", main, era="industrial", og_type="website", active="teachers.html")


EXTRA_PAGE_CSS = """
.tight { padding-top: 0 }
.lede { color: var(--muted); max-width: 40rem; font-size: 1.15rem }
.person-meta { display: flex; flex-wrap: wrap; gap: .4rem 1.4rem; font-family: var(--f-mono); font-size: .8rem; color: var(--muted); margin-bottom: 1.5rem }
.person-meta a { color: var(--ink) }
.person-meta + .evi-what { margin: -1rem 0 1.1rem }
.p-go { display: flex; flex-wrap: wrap; align-items: center }
.p-go { gap: .5rem; margin: 0 0 1.6rem; font-size: .86rem }
.p-go > a:not(.btn) { display: inline-flex; align-items: center; gap: .35rem; min-height: 44px; padding: .3rem .85rem; border: 1px solid var(--edge); border-left: 3px solid var(--gold); border-radius: 999px; color: var(--ink); text-decoration: none; line-height: 1.3 }
.p-go > a:not(.btn):hover { border-color: var(--gold); border-left-color: var(--gold) }
:root .p-go .btn { white-space: normal; text-align: left; font-size: .9rem; padding: .5rem 1rem; border-radius: 1rem; min-height: 44px; line-height: 1.35 }  /* still 44 px to tap, but not a huge pill on phones */
.p-top { padding-top: clamp(1.2rem, 3vw, 2.4rem) }
.p-top .in-brief { margin-bottom: 1rem }
.p-top .person-meta { margin-bottom: .9rem }
.p-top .person-meta + .evi-what { margin: -.5rem 0 .9rem }
/* the person's own picture is already at the top, on phones too (Ifan, 7 Dec 2026: too much scrolling before the story) */
.p-top figure.photo.portrait.top-dup { display: none }
.share { margin-top: 1.5rem; display: flex; flex-wrap: wrap; gap: 1rem; align-items: center }
.era-events .links { display: flex; gap: 1rem; flex-wrap: wrap; margin-top: .3rem }
.era-events h3 a { text-decoration-color: var(--line); text-underline-offset: 4px }
.era-events li[data-era] time { color: var(--c) }
a.chap { text-decoration: none; color: inherit }
.lessons { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 20rem), 1fr)); gap: 1rem }
.lesson { background: var(--slate); border: 1px solid var(--line); border-top: 3px solid var(--c); border-radius: 12px; padding: 1.3rem 1.4rem; display: grid; gap: .6rem; align-content: start }
.lesson .span { font-family: var(--f-mono); font-size: .75rem; color: var(--c) }
.lesson h3 { font-size: 1.7rem } .lesson h3 a { text-decoration: none }
.lesson ol { margin: 0; padding-left: 1.2rem; display: grid; gap: .5rem; color: #cfd2d8 }
.lesson .eq { color: var(--muted) } .lesson .eq b { color: var(--ink) }
.muted { color: var(--muted) }
.sheet-print { background: var(--slate); border: 1px solid var(--line); border-radius: 12px; padding: 1.4rem; margin-top: 1.25rem; display: grid; gap: .8rem; overflow-x: auto }
.sheet-h { font-size: 1.6rem }
.bank { font-size: .95rem; line-height: 1.9 }
.qs { width: 100%; border-collapse: collapse; min-width: 22rem }
@media (max-width: 600px) { .sheet-print { padding: 1rem } .qs { min-width: 0 } }
.qs th, .qs td { text-align: left; border-bottom: 1px solid var(--line); padding: .55rem .5rem; vertical-align: top }
.qs th { font-family: var(--f-mono); font-size: .75rem; color: var(--muted); text-transform: uppercase; letter-spacing: .08em; font-weight: 500 }
.qs td:first-child { width: 2rem; color: var(--muted) } .qs td.blank { width: 6rem; border-bottom: 1px solid var(--muted) }
.answers-key summary { cursor: pointer; color: var(--muted); font-size: .9rem }
"""
EXTRA_PAGE_CSS += read("welsh.css")
EXTRA_PAGE_CSS += read("laws.css")  # laws.html
EXTRA_PAGE_CSS += PEACE.CSS  # the peace petition research record (story-voice-for-peace.html)
style += EXTRA_PAGE_CSS

# ---------- new feature pages ----------
JOURNEY_TOTAL = len(D.ERAS) + len(D.PEOPLE) + len(D.PLACES) + len(F.STORIES) + len(F.LEGENDS)
STORY = {x["id"]: x for x in F.STORIES}



KV_CY_ROWS = {"welsh name", "cymraeg name", "in cymraeg", "name in cymraeg", "welsh", "cymraeg", "enw cymraeg"}
KV_CY = ' class="keep-place"'

def prose(pars, cls="prose", figs=None, hids=None, cy=False):
    # "## " sub-heading, "> quote | source" pull quote, "|| left | right" table row (rows in a run make one table),
    # "!! key" a credited picture: from the long read's own figs={key: Commons tuple} (see lit_fig), or a gallery id
    # (src/gallery_photos.py). hids: the anchor ids for the sub-headings, in order (long reads, see head_ids): each
    # heading then gets id= and a small link to itself, so any section can be shared.
    out, rows = "", []
    hids = list(hids or [])
    # Reads like a book (Ifan, 2 Dec 2026): in a long text with chapters, the story is not broken up by boxes.
    # A fact table at the top ("|| " rows before the first "## ") moves to the end, as "At a Glance", and the link
    # buttons ("-> " lines) gather into one row after the last chapter.
    tail, links = [], []
    if any(a.startswith("## ") for a in pars):
        first = next(i for i, a in enumerate(pars) if a.startswith("## "))
        glance = [a for a in pars[:first] if a.startswith("|| ")]
        links = [a for a in pars if a.startswith("-> ")]
        if glance:
            tail = ["### " + ("Cipolwg" if cy else "At a Glance")] + glance
        pars = [a for i, a in enumerate(pars) if not a.startswith("-> ") and not (i < first and a.startswith("|| "))]
    for a in pars + tail + [""]:
        if a.startswith("|| "):
            rows.append(a[3:].split(" | ", 1))
            continue
        if rows:
            # a row that gives the Cymraeg form of a name keeps it (outside audit, 21 Dec 2026, D18: "Welsh name | Ynys Bŷr" became "Caldey Island")
            out += '<table class="kv"><tbody>' + "".join(f"<tr><th scope=\"row\">{e(r[0])}</th><td{KV_CY if r[0].strip().lower() in KV_CY_ROWS else ''}>{e(r[-1])}</td></tr>" for r in rows) + "</tbody></table>"
            rows = []
        if not a:
            continue
        if a.startswith("!! ") and isinstance(figs, dict) and str(figs.get(a[3:].strip(), "")).startswith("<"):  # ready-made HTML, such as a map
            out += figs[a[3:].strip()]
        elif a.startswith("!! ") and a[3:].strip() in (figs or {}):  # a picture from the long read's own list (see lit_fig)
            out += lit_fig(figs[a[3:].strip()], "lr-fig")
        elif a.startswith("!! "):  # a picture from the gallery, with its full credit (see photo_fig)
            if a[3:].strip() not in GP.GALLERY:
                raise SystemExit(f"prose(): unknown gallery picture '{a[3:].strip()}' (see src/gallery_photos.py)")
            g = GP.GALLERY[a[3:].strip()]
            out += photo_fig(None, "in-text portrait" if g[7] > g[6] else "in-text", a[3:].strip())  # tall pictures keep their faces
        elif a.startswith("## ") and hids:
            h = hids.pop(0)
            lab = ("Copïo dolen i: " if cy else "Copy link to: ") + a[3:].strip()   # names its own heading (review list 7, no. 154)
            out += f'<h2 id="{h}">{e(a[3:])}<a class="h-link" href="#{h}" aria-label="{e(lab)}" title="{e(lab)}">#</a></h2>'
        elif a.startswith("## "):
            out += f"<h2>{e(a[3:])}</h2>"
        elif a.startswith("### "):  # a smaller heading inside a section, "### Heading {#anchor}": a deep link, not in the contents list
            t, _, hid = a[4:].partition(" {#")
            hid = hid.rstrip("}").strip()
            out += f'<h3 id="{e(hid)}">{e(t)}</h3>' if hid else f"<h3>{e(t)}</h3>"
        elif a.startswith("-> "):  # a link line, "-> page.html#anchor | words": one button in the text
            h, _, t = a[3:].partition(" | ")
            out += f'<p class="l-links"><a class="btn" href="{e(h.strip())}">{e(t.strip())} →</a></p>'
        elif a.startswith("> "):
            q, _, c = a[2:].partition(" | ")
            out += f'<blockquote class="pq"><p>{e(q)}</p>' + (f"<cite>{e(c)}</cite>" if c else "") + "</blockquote>"
        else:
            out += f"<p>{e(a)}</p>"
    if links:
        once = {}   # one button for each page, with its fullest name (outside audit, 28 Dec 2026, J156)
        for h, _, t in (a[3:].partition(" | ") for a in links):
            h, t = h.strip(), t.strip()
            once[h] = t if len(t) > len(once.get(h, "")) else once[h]
        out += '<p class="l-links book-links">' + " ".join(f'<a class="btn" href="{e(h)}">{e(t)} →</a>' for h, t in once.items()) + "</p>"
    return out


def story_links(kind, key):
    # long reads that list this person / place / event (fields people=, places=, events= in a story)
    return [x for x in F.STORIES if key in x.get(kind, [])]


LAW_LINKED = {"people": {"hywel-dda", "llywelyn-ap-gruffudd"}, "places": {"hendygwyn", "library", "dinefwr", "aberffraw"}}


def laws_card():
    return (f'<a class="s-card rv lead" href="laws.html" data-era="kings"><span class="art">{PX.card_img("laws.html", **LEAD_SIZES) or A.scene("book", COL["kings"])}</span>'
            f'<div class="txt"><span class="span">{bi("The big page", "Y dudalen fawr")} · {bi("17 chapters, pictures and a quiz", "17 pennod, lluniau a chwis")}</span><h3>{bi("The Laws of Hywel Dda", "Cyfreithiau Hywel Dda")}</h3>'
            f'<p>{bi("Everything about Cyfraith Hywel: the gathering at Whitland, the three lawbooks, galanas and sarhaed, women and marriage, the worth of everything, and the manuscripts with their pictures.", "Popeth am Gyfraith Hywel: y cynulliad yn Hendy-gwyn, y tri llyfr cyfraith, galanas a sarhaed, menywod a phriodas, gwerth pob peth, a’r llawysgrifau a’u lluniau.")}</p>'
            f'</div></a>')


def story_feature(kind, key):
    xs = story_links(kind, key)
    law = laws_card() if key in LAW_LINKED.get(kind, ()) else ""
    return section(f'<div class="s-grid">{"".join(story_card(x, True) for x in xs)}{law}</div>', "The full story", "Y stori lawn") if xs or law else ""


def prose_bi(en, cy, cls="prose", figs=None):
    return f'<div class="{cls} l-en" lang="en">{prose(en, figs=figs)}</div><div class="{cls} l-cy" lang="cy">{prose(cy, figs=figs)}</div>'


def hub_read(name):
    """The flowing ten-minute story below a section page's cards or lists (src/hub_reads.py); "" for other pages."""
    r = HR.READS.get(name)
    return section(f'<div class="hub-read" id="read">{prose_bi(r["en"], r["cy"], "story prose")}</div>') if r else ""


# A "lead" story card is drawn about 55% of the page wide on a computer (782 px at 1,440), so it asks for the big copy
# rather than the 600 px one (2 Dec 2026, pictures soft after the wide-page change).
LEAD_SIZES = {"sizes": "(max-width: 700px) 100vw, 60vw"}


def story_card(x, lead=False, attrs="", why=None):
    """why=(English, Welsh): why to read it next, in place of "Long read" (outside navigation review, Ifan 28 Nov 2026, item 13)."""
    kind = bi(*why) if why else bi("Long read", "Erthygl")
    return (f'<a class="s-card rv{" lead" if lead else ""}" href="story-{x["id"]}.html" data-era="{x["era"]}"{attrs}><span class="art">{PX.card_img(f"story-{x['id']}.html", x["era"], **LEAD_SIZES if lead else {}) or A.scene(x["art"], COL[x["era"]])}</span>'
            f'<div class="txt"><span class="span">{kind} · {x["mins"]} {bi("min", "mun")}{new_tag("story", x["id"])}</span><h3>{bi(x["en"], x["cy"])}</h3><p>{bi(x["sumEn"], x["sumCy"])}</p>'
            f'</div></a>')


def new_tag(kind, i, ids=None):
    """A small "New" badge for one of the newest things added in the last two weeks (src/added.py)."""
    return f' <span class="new-tag">{bi("New", "Newydd")}</span>' if AD.is_new(kind, i, ids) else ""


def added_date(kind, i, cy=False):
    return _news_date(AD.when(kind, i)[:10], cy)


def just_added(kind, items, href, title, key=lambda x: x["id"], n=4, h_en="Just added", h_cy="Newydd ei ychwanegu"):
    """A "Just added" strip for the top of a list whose own order means something (by date, A to Z, by section):
    the newest few items, with the day each went up. Nothing at all until something is added after the list began."""
    xs = AD.recent(kind, items, key, n)
    if not xs:
        return ""
    lis = "".join(f'<li><a href="{href(x)}"><b>{bi(*title(x))}</b><small class="ja-d">{bi(added_date(kind, key(x)), added_date(kind, key(x), True))}</small></a></li>' for x in xs)
    return f'<section class="just-added" aria-label="{h_en}‖{h_cy}"><h2>{bi(h_en, h_cy)}</h2><ul>{lis}</ul></section>'


def legend_card(x):
    return (f'<a class="l-card rv" href="legend-{x["id"]}.html" data-era="{x["era"]}"><span class="art">{A.photo_scene(x["art"], small=True) or PX.card_img(f"legend-{x['id']}.html", x["era"]) or A.scene(x["art"], COL[x["era"]])}</span>'
            f'<div class="txt"><span class="span">{e(x["place"])}{new_tag("legend", x["id"])}</span><h3>{bi(x["en"], x["cy"])}</h3><p>{bi(x["sumEn"], x["sumCy"])}</p></div></a>')


def story_more_links(x):
    # optional links=[(href, en, cy)] on a long read: buttons at the end of the text. A story- link whose long read
    # is not built (yet) is left out, so threads can link to each other's pages in any order.
    ids = {y["id"] for y in F.STORIES}
    ls = [(h, en, cy) for h, en, cy in x.get("links", []) if not h.startswith("story-") or h[6:-5] in ids]
    return (f'<p class="l-links">' + " ".join(f'<a class="btn" href="{h}">{bi(en, cy)} →</a>' for h, en, cy in ls) + '</p>') if ls else ""


REF_KINDS = [("p", "Old sources and records", "Hen ffynonellau a chofnodion"), ("b", "Books by historians", "Llyfrau gan haneswyr"), ("w", "Online", "Ar-lein")]


REF_AGE_INTRO = ("Books on this age of Welsh history, for anyone who wants to go further. Any library in Wales can find them for you.",
                 "Llyfrau ar yr oes hon yn hanes Cymru, i unrhyw un sydd am fynd ymhellach. Gall unrhyw lyfrgell yng Nghymru eu cael i chi.")


def buy_books(items):
    """"Buy the Books Behind This Page": Bookshop.org UK links (with Ifan's affiliate ID) for the in-print books in a
    page's reference list (src/bookshop.py). Nothing when none of its books are listed there."""
    bs = BKS.find(items)
    if not bs:
        return ""
    lis = "".join(f'<li><span class="ref-w">{e(who)}</span>, <cite>{e(title)}</cite> {refd(det)}'
                  f'<a class="btn" href="{BKS.url(isbn)}" target="_blank" rel="noopener sponsored">{bi("Buy on Bookshop.org", "Prynu ar Bookshop.org")} →</a></li>'
                  for who, title, det, isbn in bs)
    return (f'<aside class="buy-books" aria-labelledby="buy-h"><h2 id="buy-h">{bi("Buy the books behind this page", "Prynu’r llyfrau y tu ôl i’r dudalen hon")}</h2>'
            f'<p class="bb-i">{bi("Books this page draws on that are still in print. Bookshop.org shares its money with independent bookshops, and this site earns a small amount from each book bought through these links, at no extra cost to you.", "Llyfrau y mae’r dudalen hon yn tynnu arnynt sydd ar werth o hyd. Mae Bookshop.org yn rhannu ei arian â siopau llyfrau annibynnol, ac mae’r wefan hon yn ennill swm bach o bob llyfr a brynir drwy’r dolenni hyn, heb gost ychwanegol i chi.")}</p>'
            f'<ul>{lis}</ul></aside>')


def refvols(who, title):
    """'Read online: volume 1 (1911) · volume 2 (second edition, 1912)' under a book in more than one volume (src/booklinks.py)."""
    v = BL.volumes(who, title)
    if not v:
        return ""
    return (f'<span class="ref-n ref-vols">{bi("Read online:", "Darllen ar-lein:")} '
            + " · ".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{bi(f"volume {n} ({en})", f"cyfrol {n} ({cy})")}</a>' for n, en, cy, u in v) + "</span>")


def refs_block(key, intro=None):
    """The "Further reading and references" list (src/refs.py for long reads, src/refs2.py for other pages), with the
    Dictionary of Welsh Biography articles for the people in it. Prints for teachers too."""
    r = REF.REFS.get(key) or REF2.PAGES.get(key)
    if not r:
        return ""
    out = []
    for kind, en, cy in REF_KINDS:
        lis = []
        for it in r["items"]:
            if it[0] != kind:
                continue
            _, who, title, det, nen, ncy = it[:6]
            url = (it[6] if len(it) > 6 else "") or BL.link(who, title)
            t = f'<a href="{e(url)}" target="_blank" rel="noopener"><cite>{e(title)}</cite> ↗</a>' if url else f"<cite>{e(title)}</cite>"
            lis.append(f'<li><span class="ref-w">{e(who)}</span>, {t} {refd(BL.edition(url, det))}<span class="ref-n">{bi(nen, ncy)}</span>{refvols(who, title)}</li>')
        if kind == "w":
            for pid in r.get("dwb", []):
                rec = SOURCE_LINKS.get("person:" + pid, {})
                if rec.get("dwb"):
                    name = PERSON[pid][3] if pid in PERSON else rec.get("cy", pid)
                    u = rec["dwb"]
                    lis.append(f'<li><span class="ref-w">{bi("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig")}</span>, '
                               f'<a class="l-en" lang="en" href="{e(u)}" target="_blank" rel="noopener"><cite>{e(name)}</cite> ↗</a>'
                               f'<a class="l-cy" lang="cy" href="{e(u.replace("://biography.wales/", "://bywgraffiadur.cymru/"))}" target="_blank" rel="noopener"><cite>{e(rec.get("cy") or name)}</cite> ↗</a></li>')
        if lis:
            out.append(f'<h3>{bi(en, cy)}</h3><ul>{"".join(lis)}</ul>')
    if not out:
        return ""
    return (buy_books(r["items"]) + f'<aside class="refs" id="references" aria-labelledby="refs-h"><h2 id="refs-h">{bi("Further reading and references", "Darllen pellach a chyfeiriadau")}</h2>'
            f'<p class="refs-i">{bi(*(intro or ("The old texts and the historians’ books behind this page, for anyone who wants to go further. Any library in Wales can find them for you.", "Yr hen destunau a llyfrau’r haneswyr y tu ôl i’r dudalen hon, i unrhyw un sydd am fynd ymhellach. Gall unrhyw lyfrgell yng Nghymru eu cael i chi.")))}</p>'
            + "".join(out) + f'<p class="refs-all"><a href="books-and-authors.html">{bi("Every book on the site, with its authors", "Pob llyfr ar y wefan, gyda’u hawduron")} →</a></p></aside>')


def page_refs(path):
    """Which reference list (and intro) a page gets at its foot. Long reads carry theirs inside the article."""
    name = path[:-5] if path.endswith(".html") else path
    kind, _, rest = name.partition("-")
    if name in REF2.PAGES:
        return name, None
    if name in REF2.GENERAL:
        return "general", None
    if kind == "person" and rest in AC.ALL_IDS and rest != "arthur" and "arthur-circle" in REF2.PAGES:
        return "arthur-circle", None
    if kind == "person" and rest in MP.OWN_IDS and "mabinogi-people" in REF2.PAGES:
        return "mabinogi-people", None
    if kind == "book":  # the old books (src/oldbooks.py): a book's own list, or the list for all the books
        return ("books" if name not in REF2.PAGES else name), None
    if kind == "mabinogi" and f"mabinogi-{rest}" in REF2.PAGES:  # a tale with its own reading list (src/refs2.py)
        return f"mabinogi-{rest}", None
    if kind == "mabinogi" and "mabinogi-tales" in REF2.PAGES:
        return "mabinogi-tales", None
    if kind in ("person", "place"):
        rec = PERSON.get(rest) if kind == "person" else PLACE.get(rest)
        era = (rec[1] if kind == "person" else rec["era"]) if rec else None
        return (f"era-{era}", REF_AGE_INTRO) if era and f"era-{era}" in REF2.PAGES else (None, None)
    if kind == "event":  # an event page without its own list (src/event_long.py) takes its age's
        ev = next((x for x in D.EVENTS if EP.href(x) == path), None)
        return (f"era-{ev[0]}", REF_AGE_INTRO) if ev and f"era-{ev[0]}" in REF2.PAGES else (None, None)
    if kind == "town":  # the town pages (src/townpages.py) share the towns list
        return "towns", None
    if kind == "kings":
        return REF2.KINGS_GROUP.get(rest, "kings"), None
    if kind == "saints":
        return "saints", None
    return None, None


# ---------- the Bookshelf (bookshelf.html): every work from every reading list, gathered and grouped ----------
SHELF = [  # (id, heading EN, heading CY, the reading lists whose works it takes; the first section to claim a work keeps it)
    ("start", "Start here: the whole story", "Dechrau yma: yr hanes cyfan", ["general", "wales-in-10", "upper-hepste-valley"]),
    ("britons", "The Britons and Rome", "Y Brythoniaid a Rhufain", ["era-ancient", "era-britons", "era-roman", "druids", "celts", "brutus", "lost-tribes", "first-britons", "pytheas", "caradog", "macsen", "andragathius", "two-king-arthurs", "hillforts", "wales-against-rome", "crymych-fort", "neglected-british-history", "peter-roberts-chronicle", "acton-griscom-geoffrey", "bill-cooper-after-the-flood", "odyssey-in-the-atlantic", "trojan-war-650-bc", "star-map-of-west-wales", "pirate-kingdom-carausius", "stone-of-brutus", "great-stone-tombs-of-wales", "atlantic-sea-roads", "ynys-wen-white-island", "roman-writers-on-wales", "arthurian-dynasty-glamorgan", "pen-y-gaer-roman-fort"]),
    ("kings", "Kings, kingdoms and the Old North", "Brenhinoedd, teyrnasoedd a’r Hen Ogledd", ["era-saints", "era-kings", "kings", "coins", "kings-*", "family-trees", "arthur", "arthur-ii", "arthurs-battles", "france-borrowed-arthur", "earlier-madoc", "arthur-circle", "hen-ogledd", "kings-of-the-britons", "hu-gadarn", "prydain-son-of-aedd", "bladud", "llyr-and-his-daughters", "beli-and-bran", "queen-marsia", "gweirydd", "thirteen-treasures", "wilson-blackett", "unconquered", "john-morris-age-of-arthur", "glastonbury-grave-1191", "fferreg", "daily-life-early-medieval-wales", "the-holy-kingdom", "llandaff-charters", "forgotten-stones-hero-kings", "king-of-africa-lost-city", "dynasty-of-the-holy-grail", "discovery-of-the-ark-of-the-covenant", "ark-of-the-covenant-in-wales", "temples-laid-out-by-the-stars", "arthur-and-the-gilgamesh-epic", "artorius-rex-discovered", "cerniw-courts-of-arthur", "struggle-for-the-throne-after-arthur", "royal-graves-of-glamorgan", "efrog", "gwrgant-and-morydd", "elidir-the-compassionate", "morgan-saxon-wars"]),
    ("law", "The laws of Hywel Dda", "Cyfreithiau Hywel Dda", ["laws", "hywel", "topic-law", "latin-lawbooks", "welsh-manors-hay-pencelli"]),
    ("saints", "Saints, learning and faith", "Seintiau, dysg a ffydd", ["dust-veil", "christianity", "first-church", "first-home", "joseph", "lucius", "patrick", "saints", "saints-*", "learning", "brittany", "stones", "inscribed", "leys", "sun-stones", "topic-faith", "empress-helen-true-cross", "linus-son-of-caradog", "british-church-said-no", "brecon-priory-monasteries", "royal-college-of-the-christians"]),
    ("princes", "Princes, castles and Owain Glyndŵr", "Tywysogion, cestyll ac Owain Glyndŵr", ["era-medieval", "era-glyndwr", "castles", "glyndwr", "glyndwr-war", "pennal-letter", "wallace", "longbow", "battles", "battle-*", "documents", "topic-war", "nest", "rhys", "croes-naid", "llywelyn-and-the-conquest", "brycheiniog-holds-on", "moated-manor-sites", "teulu-and-llu", "fields-hafod-and-hendre", "welsh-in-flanders-1297", "history-of-gruffudd-ap-cynan", "morgan-norman-era", "welsh-medieval-towns", "chronicler-of-cwmhir", "welsh-art-of-war", "origins-of-hay"]),
    ("lit", "Poets, old books and legends", "Beirdd, hen lyfrau a chwedlau", ["literature", "eisteddfod", "books", "cad-goddeu", "texts", "text-*", "library", "library-*", "triads", "mabinogion", "mabinogi", "mabinogi-tales", "mabinogi-people", "mabinogi-*", "legends", "legend-*", "bran", "symbols", "the-leek", "the-daffodil", "the-welsh-harp", "lovespoons", "mari-lwyd", "welsh-costume", "male-voice-choirs", "the-carol-at-caerwys", "calennig", "the-awen", "iolo", "was-iolo-a-forger", "coelbren", "peniarth-28-and-the-four-ancient-books", "topic-music", "trail-song", "gerald-description-of-wales", "brut-chronicles-of-england", "enwogion-cymru-1852", "poets-of-brycheiniog", "crwth-and-pibgorn", "relicks-of-the-welsh-bards", "cambria-triumphans", "four-branches-read-anew", "cymru-fu-eryri-nant-gwrtheyrn", "wynne-history-of-wales", "thirteen-shires-in-verse", "evan-jones-tyn-y-pant", "penillion-and-cerdd-dant"]),
    ("tudor", "From the Tudors to the Methodists", "O’r Tuduriaid i’r Methodistiaid", ["era-tudor", "era-revival", "silver-and-lead", "laws-in-wales-acts", "civil-war", "kingdom-divided", "war-in-the-valleys", "second-war", "cromwell-welsh-roots", "revolution-1688-william-lloyd", "rowland-gwynne-first-whig"]),
    ("industry", "Iron, coal, slate and the sea", "Haearn, glo, llechi a’r môr", ["era-industrial", "industry", "coal", "merthyr-rising", "aberfan", "protest", "slate-roofing-the-world", "copper-kingdom", "copperopolis", "rebecca-riots", "wool-and-the-looms", "black-ox-bank", "llandovery-college", "long-drove", "end-of-the-drove", "drovers-roads", "iron-and-tinplate", "penrhyn-dispute", "topic-industry", "trail-coal", "trail-sea", "firsts", "topic-science", "brecknock-abergavenny-canal", "clydach-ironworks", "workhouses-of-wales", "corris-railway", "merthyr-and-dowlais-1849", "truck-system", "b-l-coombes", "lost-railway-stations", "window-tax", "tithe-war", "what-if-wales-kept-its-wealth", "scotch-cattle", "shipwrecks-wreckers-smugglers", "lifeboat-rescues", "tredegar-and-ebbw-1850", "swansea-copper-1850", "brecon-priory-woollen-mill", "gilwern-llanelly-hill", "corris-aberllefenni", "cholera-in-wales", "brynmawr-rubber-factory"]),
    ("modern", "Modern Wales and the Welsh abroad", "Cymru fodern a’r Cymry ar wasgar", ["era-modern", "era-today", "revival", "mac", "fwa", "world", "welsh-presidents", "madog", "pen-gwyn", "david-samwell", "tryweryn", "drowned-valleys", "llanwddyn", "epynt", "wales-at-war", "voice-for-peace", "peace-petition-guide", "changed-the-world", "blitz-on-wales", "home-front-wales", "welsh-regiments-1944", "welsh-at-cassino", "researching-the-war", "topic-abroad", "topic-sport", "long-road-to-the-senedd", "wales-water-and-power", "independence-big-questions", "grand-slam-years-1970s", "gwenllian-morgan", "deiniol-williams", "prisoners-of-war-in-wales", "breconshire-home-front", "black-mountains-homes-1840-1983", "crickhowell-cricket-club", "talgarth-british-school"]),
    ("lang", "The Welsh language, names and places", "Yr iaith Gymraeg, enwau a lleoedd", ["language", "welsh-surnames", "tolkien-and-cymraeg", "lost-letters", "welsh-dictionaries", "welsh-and-hebrew", "nation-of-readers", "welsh-not", "blue-books", "welsh-revival", "place-names-2026", "welsh-names-return", "town-place-name-map", "topic-language", "welsh", "names", "family-history", "towns", "maps", "sites", "cymraeg-in-breconshire", "cymraeg-and-sanskrit"]),
    ("life", "Women and everyday life", "Menywod a bywyd bob dydd", ["topic-women", "trail-women", "topic-countryside", "traditional-welsh-food", "welsh-recipes", "goose-blood-tart", "topic-buildings", "welsh-longhouse", "hall-houses", "cottages", "chapels", "terraces", "gentry-houses", "old-churches", "vaulted-halls-pembrokeshire", "timber-houses-powys", "snowdonia-house", "great-forest-of-brecknock", "farmsteads-of-bannau-brycheiniog", "adelina-patti-craig-y-nos", "remedies-oxymel", "remedies-wounds", "remedies-bites-and-burns", "remedies-eyes", "remedies-ears-teeth-and-throat", "remedies-head-and-sleep", "remedies-chest-and-heart", "remedies-stomach-and-bowels", "remedies-liver-kidneys-and-stone", "remedies-fevers-agues-and-plague", "remedies-skin-hair-and-sores", "remedies-joints-gout-and-cramp", "remedies-mothers-birth-and-children", "remedies-herbs-of-the-physicians", "remedies-health-through-the-year", "remedies-court-physician-laws-of-hywel", "remedies-welsh-medical-manuscripts", "william-ouseley-crickhowell", "penderyn-rectors", "buffalo-bill-builth-wells", "crickhowell-census-1851-1901", "brecknock-union-workhouse"]),
]
import defenders as _DFS  # the more defenders of the old records (src/defenders.py WIRE) go on their shelf
for _k, _w in _DFS.WIRE.items():
    next((_s for _s in SHELF if _s[0] == _w.get("author", {}).get("shelf")), SHELF[1])[3].append(_k)


next(g for g in SHELF if g[0] == "lit")[3].extend(["writers", "bruts", "book-*"])  # the writers, the Bruts and the old books (src/writers.py, bruts.py, oldbooks.py)
_EV_SHELF = dict(ancient="britons", britons="britons", roman="britons", saints="kings", kings="kings", medieval="princes", glyndwr="princes",
                 tudor="tudor", revival="tudor", industrial="industry", modern="modern", today="modern")
for _ev in D.EVENTS:  # the reading lists of the fuller event pages (src/event_long.py) go on the shelf of their age
    if _ev[5] in EVL.LONG and EVL.LONG[_ev[5]].get("refs"):
        next(g for g in SHELF if g[0] == _EV_SHELF.get(_ev[0], "start"))[3].append(EP.href(_ev)[:-5])
for _p in D.PEOPLE:  # and so do those of the fuller person pages (src/person_long.py)
    if _p[0] in PRL.LONG and PRL.LONG[_p[0]].get("refs"):
        next(g for g in SHELF if g[0] == _EV_SHELF.get(_p[1], "start"))[3].append(f"person-{_p[0]}")
SHELF_ORDER = ["start", "britons", "kings", "saints", "law", "princes", "tudor", "industry", "modern", "lit", "lang", "life"]  # the order on the page: by period, then the themes


def _shelf_pages():
    """Every reading list, as (key, page it appears on, title EN, title CY)."""
    out = [(x["id"], f'story-{x["id"]}.html', x["en"], x["cy"]) for x in F.STORIES]
    out.append(("wales-in-10", "wales-in-10.html", "Wales in 10 minutes", "Cymru mewn 10 munud"))
    out += [(f'legend-{x["id"]}', f'legend-{x["id"]}.html', x["en"], x["cy"]) for x in F.LEGENDS]
    out += [(f'era-{x["id"]}', f'era-{x["id"]}.html', x["en"], x["cy"]) for x in D.ERAS]
    out += [(f'topic-{t["id"]}', f'topic-{t["id"]}.html', t["en"], t["cy"]) for t in RP.TP.TOPICS]
    out += [(f'trail-{t["id"]}', f'trail-{t["id"]}.html', t["en"], t["cy"]) for t in L.TRAILS]
    named = {"laws": ("The Laws of Hywel Dda", "Cyfreithiau Hywel Dda"), "mabinogion": ("The Mabinogion", "Y Mabinogion"), "kings": ("Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru"),
             "saints": ("Saints of Wales", "Seintiau Cymru"), "literature": ("The literature of Wales", "Llenyddiaeth Cymru"), "books": ("The great books of Wales", "Llyfrau mawr Cymru"),
             "triads": ("The Welsh Triads", "Trioedd Ynys Prydain"), "symbols": ("Symbols and traditions", "Symbolau a thraddodiadau"), "firsts": ("Welsh world firsts", "Cymru oedd y cyntaf"),
             "castles": ("The castles of Wales", "Cestyll Cymru"), "family-trees": ("Royal family trees", "Coed teulu brenhinol"), "battles": ("Battles of Wales", "Brwydrau Cymru"),
             "documents": ("Key documents", "Dogfennau allweddol"), "towns": ("Towns and villages", "Trefi a phentrefi"), "town-place-name-map": ("The place-name map", "Map enwau lleoedd"), "sites": ("Historic sites map", "Map safleoedd hanesyddol"),
             "maps": ("Maps through time", "Mapiau drwy’r oesoedd"), "welsh": ("Learn Welsh", "Dysgu Cymraeg"), "names": ("Welsh names", "Enwau Cymraeg"), "legends": ("Legends", "Chwedlau")}
    out += [(k, f"{k}.html", en, cy) for k, (en, cy) in named.items()]
    out += [(g, "kings.html", "Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru") for g in sorted(set(REF2.KINGS_GROUP.values()))]
    out.append(("saints-llydaw", "saints-llydaw.html", "Saints of Brittany", "Seintiau Llydaw"))
    out += [(EP.href(ev)[:-5], EP.href(ev), ev[5], ev[6]) for ev in D.EVENTS if ev[5] in EVL.LONG and EVL.LONG[ev[5]].get("refs")]
    out += [(f"person-{p[0]}", f"person-{p[0]}.html", p[3], p[4]) for p in D.PEOPLE if p[0] in PRL.LONG and PRL.LONG[p[0]].get("refs")]
    return out


def bookshelf_old_writers():
    """A box near the top of Books and authors: the old writers of Wales, with links to their pages and the long reads."""
    built = {f'story-{x["id"]}.html' for x in F.STORIES}
    links = [("story-writers.html", "Long read: the writers who recorded early Wales", "Erthygl: yr awduron a gofnododd Gymru gynnar"),
             ("person-gerallt-gymro.html", "Gerald of Wales", "Gerallt Gymro"),
             ("person-nennius.html", "Nennius", "Nennius"),
             ("person-geoffrey-of-monmouth.html", "Geoffrey of Monmouth", "Sieffre o Fynwy"),
             ("story-bruts.html", "The Bruts: the chronicles of Wales", "Y Brutiau: croniclau Cymru"),
             ("books.html", "The old books of Wales", "Hen lyfrau Cymru")]
    btns = " ".join(f'<a class="btn{" solid" if i == 0 else ""}" href="{u}">{bi(a, b)} →</a>' for i, (u, a, b) in enumerate(links) if not u.startswith("story-") or u in built)
    return (f'<div class="old-writers" style="margin:2.4rem 0 2.6rem"><h2 class="sub-h" style="font-size:clamp(1.5rem,3.2vw,2.1rem)">{bi("The first writers of Wales", "Awduron cyntaf Cymru")}</h2>'
            f'<p>{bi("Before the historians came the writers they all rely on: Gildas, Nennius, Asser, Rhygyfarch, Geoffrey of Monmouth, Walter Map, Gerald of Wales and the monks who kept the chronicle of the princes. Each has a page of their own.", "Cyn yr haneswyr daeth yr awduron y mae pob un ohonynt yn dibynnu arnynt: Gildas, Nennius, Asser, Rhygyfarch, Sieffre o Fynwy, Gwallter Map, Gerallt Gymro a’r mynachod a gadwodd gronicl y tywysogion. Mae gan bob un ei dudalen ei hun.")}</p>'
            f'<p class="l-links">{btns}</p></div>')


def buyl(who, title, det=""):
    """Small 'Buy: Amazon · AbeBooks' links after a book (src/booklinks.py buy())."""
    b = BL.buy(who, title, det)
    if not b:
        return ""
    return (f'<span class="ref-buy">{bi("Buy:", "Prynu:")} <a href="{e(b[0])}" target="_blank" rel="noopener nofollow">Amazon</a>'
            f' · <a href="{e(b[1])}" target="_blank" rel="noopener nofollow">AbeBooks</a></span>')


# The Cymraeg side of the English notes in a work's (details): titles, publishers and names stay as written (audit 14 Dec 2026 evening, L3)
DET_CY = [(r"\blater editions from Y Lolfa\b", "argraffiadau diweddarach gan Y Lolfa"), (r", later editions\b", ", argraffiadau diweddarach"),
          (r"\bfirst published in Welsh as (.+?), (\d{4})", r"cyhoeddwyd gyntaf yn Gymraeg fel \1, \2"),
          (r"\bfirst published in Welsh by (.+?), (\d{4})", r"cyhoeddwyd gyntaf yn Gymraeg gan \1, \2"),
          (r"\bsecond and revised edition\b", "ail argraffiad diwygiedig"), (r"\bsecond edition\b", "ail argraffiad"), (r"\brevised edition (\d{4})", r"argraffiad diwygiedig \1"),
          (r"\bin the Library on this site\b", "yn Llyfrgell y wefan hon"), (r"\bin this site’s Library\b", "yn Llyfrgell y wefan hon"),
          (r"\bearly ninth century\b", "dechrau’r nawfed ganrif"), (r"^ninth century\b", "y nawfed ganrif"),
          (r"\babout AD (\d+)", r"tua \1 OC"), (r"\babout (\d+) BC\b", r"tua \1 CC"), (r"\bc\. (\d+) AD\b", r"tua \1 OC"),
          (r"\bc\. (\d+) BC\b", r"tua \1 CC"), (r"^AD (\d+);", r"\1 OC;"),
          (r"\btranslated by\b", "cyfieithwyd gan"), (r"\btrans\. (?=[A-Z])", "cyf. "), (r"\bLatin text\b", "testun Lladin"),
          (r"\bonline, (?:from|as of) January 2026\b", "ar-lein, o fis Ionawr 2026"),
          (r"\bonline record of the historic places of Wales\b", "cofnod ar-lein o leoedd hanesyddol Cymru"),
          (r"^book ([IVXL]+), line (\d+)", r"llyfr \1, llinell \2"), (r" in Six Old English Chronicles", " yn Six Old English Chronicles"),
          (r"\b(\d{4}) and (\d{4})\b", r"\1 a \2")]


def det_cy(det):
    """A work's (details) with its English notes in Cymraeg; the same text when there is nothing to change."""
    t = det
    for a, b in DET_CY:
        t = re.sub(a, b, t)
    return t.replace("gan Gwasg ", "gan Wasg ")


def refd(det):
    """The (details) after a work's title; nothing when a book has no details. Cymraeg pages get the notes in Cymraeg (det_cy)."""
    return f'<span class="ref-d">({bi(det, det_cy(det))})</span>' if det else ""


OFF_SHELF = {"Rowland Jones"}   # authors kept off the Books and authors shelf


def bookshelf_page():
    import fnmatch
    lists = {}
    for k, v in list(REF.REFS.items()) + list(REF2.PAGES.items()):
        if v:
            # Ifan, 23 Nov 2026: Rowland Jones called the Welsh Celts, so none of his books go on the shelf (his own page keeps them)
            lists[k] = dict(v, items=[it for it in v.get("items", []) if it[1] not in OFF_SHELF]) if isinstance(v, dict) else v
    where = {}   # work -> pages that cite it
    for key, href, en, cy in _shelf_pages():
        for it in (lists.get(key) or {}).get("items", []):
            w = where.setdefault((it[1], it[2]), [])
            if href not in [h for h, _, _ in w]:
                w.append((href, en, cy))
    works, taken = {}, set()
    for sid, *_ , keys in SHELF:
        works[sid] = []
        for key in [k for pat in keys for k in lists if fnmatch.fnmatch(k, pat)]:
            for it in lists[key]["items"]:
                wid = (it[1], it[2])
                if it[0] == "w" or wid in taken:
                    continue
                taken.add(wid)
                works[sid].append(it)
    for sid, extra in REF2.SHELF_EXTRA.items():   # more good books that no page lists yet
        for it in extra:
            if (it[1], it[2]) not in taken:
                taken.add((it[1], it[2]))
                works[sid].append(it)
    online, seen = [], set()
    for v in lists.values():
        for it in v["items"]:
            if it[0] == "w" and it[2] not in seen:
                seen.add(it[2])
                online.append(it)
    missing = [k for v in lists.values() for k in [(it[1], it[2]) for it in v["items"]] if k not in taken and k[1] not in seen]
    if missing:
        print("WARNING: bookshelf leaves out", sorted(set(missing))[:5], "- add their list to SHELF in build.py")

    def li(it):
        kind, who, title, det, nen, ncy = it[:6]
        shop = "" if kind == "w" else buyl(who, title, det)   # no shop links on online sources (laws, Hansard, websites)
        url = (it[6] if len(it) > 6 else "") or BL.link(who, title)
        t = f'<a href="{e(url)}" target="_blank" rel="noopener"><cite>{e(title)}</cite> ↗</a>' if url else f"<cite>{e(title)}</cite>"
        on = where.get((who, title), [])
        # two links with the same name say what each is: "Women of Wales (topic guide)", "Women of Wales (trail)" (review list 6, no. 108)
        _kinds = {"topic-": ("topic guide", "canllaw pwnc"), "trail-": ("trail", "llwybr"), "story-": ("long read", "darlleniad hir"), "era-": ("age", "oes"),
                  "person-": ("person", "person"), "place-": ("place", "lle"), "event-": ("event", "digwyddiad"), "book-": ("book", "llyfr"), "library-": ("Library", "Llyfrgell")}
        _dup = {en for _, en, _ in on if sum(1 for _, x, _ in on if x == en) > 1}
        def _k(h, en):
            if en not in _dup:
                return ("", "")
            k = next((v for p, v in _kinds.items() if h.startswith(p)), ("page", "tudalen"))
            return (f" ({k[0]})", f" ({k[1]})")
        on = [(h, en + _k(h, en)[0], cy + _k(h, en)[1]) for h, en, cy in on]
        more = (f'<span class="ref-on">{bi("On this site:", "Ar y wefan hon:")} ' + ", ".join(f'<a href="{h}">{bi(en, cy)}</a>' for h, en, cy in on[:4])
                # the rest open from a small "Show N more" under the book, not left as plain words (review list 6, no. 97)
                + (f' <details class="ref-more"><summary>{bi(f"Show {len(on) - 4} more", f"Dangos {len(on) - 4} arall")}</summary>'
                   + ", ".join(f'<a href="{h}">{bi(en, cy)}</a>' for h, en, cy in on[4:]) + "</details>" if len(on) > 4 else "") + "</span>") if on else ""
        return f'<li id="{bid(it)}"><span class="ref-w">{e(who)}</span>, {t} {refd(BL.edition(url, det))}<span class="ref-n">{bi(nen, ncy)}</span>{refvols(who, title)}{shop}{more}</li>'

    def slug(x, n):
        return re.sub(r"[^a-z0-9]+", "-", x.lower())[:n].strip("-")
    title_n = {}
    for v in list(works.values()) + [online]:
        for it in v:
            title_n[slug(it[2], 48)] = title_n.get(slug(it[2], 48), 0) + 1

    def bid(it):   # one anchor per book; two books with the same title (three Mabinogions) get the author too
        t = slug(it[2], 48)
        return "b-" + t + ("-" + slug(it[1], 24) if title_n[t] > 1 else "")

    def group(items):
        out = ""
        for kind, en, cy in REF_KINDS:
            xs = BO.oldest_first([it for it in items if it[0] == kind], lambda it: it[3])   # oldest first by the date shown
            if xs:
                out += f'<h3>{bi(en, cy)}</h3><ul>{"".join(li(it) for it in xs)}</ul>'
        return out

    total = sum(len(v) for v in works.values())
    shelf_items = [(sid, it) for sid in works for it in works[sid]]
    # One page per period (third audit, 17 November 2026: the whole shelf on one page was over 1 MB, the heaviest on
    # the site). books-and-authors.html keeps the introduction, the old writers, Y Lolfa and Cymroglyphics, and leads to
    # books-and-authors-<period>.html; "Online" has a page of its own too.
    book_page = {bid(it): sid for sid, it in shelf_items}
    book_page.update({bid(it): "online" for it in online})

    def shelf_at(b, here=None):
        """The link to a book's place on the shelf, from the page of period `here` (None: the main page)."""
        where = book_page[b]
        return f"#{b}" if where == here else f"books-and-authors-{where}.html#{b}"
    order = [x[0] for x in sorted(SHELF, key=lambda x: SHELF_ORDER.index(x[0]))]
    cards = {sid: [] for sid in order}
    for a in AU.AUTHORS:
        mine = [(sid, it) for sid, it in shelf_items if any(m in it[1] for m in a["match"])]
        if not mine:
            print(f"WARNING: author {a['name']} has no books on the shelf")
            continue
        home = a.get("shelf") or max(order, key=lambda sid: (sum(1 for s2, _ in mine if s2 == sid), -order.index(sid)))
        nm = f'<a href="{a["link"]}">{e(a["name"])}</a>' if a["link"] else e(a["name"])
        books = "".join(f'<li><a href="{shelf_at(bid(it), home)}"><cite>{e(it[2])}</cite></a></li>' for _, it in mine)
        cards[home].append(f'<article class="author" id="a-{a["id"]}"><h3>{nm}</h3>' + (f'<p class="au-d">{e(a["dates"])}</p>' if a["dates"] else "")
                           + f'<p>{bi(a["en"], a["cy"])}</p><p class="au-b">{bi("Their books here", "Eu llyfrau yma")}</p><ul>{books}</ul></article>')
    n_auth = sum(len(v) for v in cards.values())
    heads = {sid: (en, cy) for sid, en, cy, _ in SHELF}

    def shelf_sec(sid):
        en, cy = heads[sid]
        au = (f'<h3 class="shelf-sub">{bi("The authors", "Yr awduron")}</h3><div class="author-grid">{"".join(cards[sid])}</div>' if cards[sid] else "")
        return (f'<section class="refs shelf" id="{sid}" aria-labelledby="h-{sid}"><h2 id="h-{sid}">{bi(en, cy)}</h2>{au}'
                + f'{group(works[sid])}</section>')
    # Y Lolfa, the Talybont press (src/ylolfa.py): every book on the shelf with a ylolfa.com link, each pointing to its place below
    yl = [(sid, it) for sid in order for it in works[sid] if len(it) > 6 and "ylolfa.com/" in it[6]]
    yl_lis = "".join(f'<li><span class="ref-w">{e(it[1])}</span>, <a href="{e(it[6])}" target="_blank" rel="noopener"><cite>{e(it[2])}</cite> ↗</a> '
                     f'{refd(it[3])}<span class="ref-n">{bi(it[4], it[5])}</span>'
                     f'<span class="ref-on">{bi("On the shelf:", "Ar y silff:")} <a href="{shelf_at(bid(it))}">{bi(*heads[sid])}</a></span></li>' for sid, it in yl)
    yl_sec = (f'<section class="refs shelf" id="ylolfa" aria-labelledby="h-ylolfa"><h2 id="h-ylolfa">{bi(*YLF.SECTION)}</h2>'
              f'<p class="refs-i">{bi(*YLF.INTRO)}</p><p><a class="btn" href="https://www.ylolfa.com/" target="_blank" rel="noopener">ylolfa.com ↗</a></p>'
              f'<h3>{bi(f"{len(yl)} books from Y Lolfa on the shelf", f"{len(yl)} o lyfrau’r Lolfa ar y silff")}</h3><ul>{yl_lis}</ul></section>') if yl else ""
    yl_chip = f'<a class="chip" href="#ylolfa">{bi("Y Lolfa", "Y Lolfa")}</a>' if yl else ""
    # Cymroglyphics, the shop of Wilson and Blackett's books (src/cymroglyphics.py): every shelf book it sells, linked to the shop
    cg = [(sid, it) for sid in order for it in works[sid] if CGL.shop(it[2])]
    cg_lis = "".join(f'<li><span class="ref-w">{e(it[1])}</span>, <a href="{e(CGL.shop(it[2]))}" target="_blank" rel="noopener"><cite>{e(it[2])}</cite> ↗</a> '
                     f'{refd(it[3])}<span class="ref-n">{bi(it[4], it[5])}</span>'
                     f'<span class="ref-on">{bi("On the shelf:", "Ar y silff:")} <a href="{shelf_at(bid(it))}">{bi(*heads[sid])}</a></span></li>' for sid, it in cg)
    cg_sec = (f'<section class="refs shelf" id="cymroglyphics" aria-labelledby="h-cymroglyphics"><h2 id="h-cymroglyphics">{bi(*CGL.SECTION)}</h2>'
              f'<p class="refs-i">{bi(*CGL.INTRO)}</p><p><a class="btn" href="https://www.cymroglyphics.com/" target="_blank" rel="noopener">cymroglyphics.com ↗</a></p>'
              f'<h3>{bi(f"{len(cg)} books from Cymroglyphics on the shelf", f"{len(cg)} o lyfrau Cymroglyphics ar y silff")}</h3><ul>{cg_lis}</ul></section>') if cg else ""
    cg_chip = f'<a class="chip" href="#cymroglyphics">{bi("Cymroglyphics", "Cymroglyphics")}</a>' if cg else ""
    shelves = [sid for sid in order if works[sid]] + ["online"]
    heads["online"] = ("Online", "Ar-lein")
    counts = {sid: (len(cards.get(sid, [])), len(works[sid]) if sid in works else len(online)) for sid in shelves}

    def chips(here=None):
        out = ""
        for sid in shelves:
            na, nb = counts[sid]
            label = bi(f"{heads[sid][0]} ({nb})", f"{heads[sid][1]} ({nb})")
            out += (f'<a class="chip" aria-current="page" href="books-and-authors-{sid}.html">{label}</a>' if sid == here
                    else f'<a class="chip" href="books-and-authors-{sid}.html">{label}</a>')
        if here is None:   # the two bookshops further down this page
            out += yl_chip + cg_chip
        return f'<nav class="chips shelf-chips" aria-label="Periods‖Cyfnodau">{out}</nav>'

    shelf_era = dict(start="ancient", britons="britons", kings="kings", saints="saints", law="kings", princes="medieval", tudor="tudor",
                     industry="industrial", modern="modern", lit="medieval", lang="today", life="revival", online="today")

    def shelf_cards():   # the main page: every period's shelf as a big card, so the books are easy to find (Ifan, 26 Nov 2026)
        out = ""
        for sid in shelves:
            na, nb = counts[sid]
            names = [a["name"] for a in AU.AUTHORS if a.get("shelf") == sid][:4]
            who = ", ".join(names)
            sub_en = (f"{na} writer{'s' if na != 1 else ''} and {nb} books" if na else f"{nb} books and old texts") if sid != "online" else f"{nb} websites, free to read"
            sub_cy = (f"{na} o awduron a {nb} o lyfrau" if na else f"{nb} o lyfrau a hen destunau") if sid != "online" else f"{nb} o wefannau, am ddim"
            p = f'<p>{bi(who + " and more", who + " a rhagor")}</p>' if who else ""
            out += (f'<a class="s-card rv" href="books-and-authors-{sid}.html" data-era="{shelf_era.get(sid, "tudor")}"><div class="txt">'
                    f'<span class="span">{bi(sub_en, sub_cy)}</span><h3>{bi(*heads[sid])}</h3>{p}</div></a>')
        return (f'<h2 class="sub-h" id="shelves">{bi("The Shelves, Period by Period", "Y silffoedd, fesul cyfnod")}</h2>'
                f'<div class="s-grid four">{out}</div>')

    def ld_for(name, items):
        return {"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "inLanguage": ["en", "cy"],
                "hasPart": [{"@type": "Book" if it[0] == "b" else "CreativeWork", "name": it[2], "author": it[1]} for it in items]}
    crumbs = f'<a href="index.html">{SITE}</a>'
    intro = bi(f"{n_auth} writers who told the story of Wales and {total} books and old texts, from the Britons to today, grouped by period. In each period you meet the authors first, then their books. Under a book you will find the pages of this site that use it. Any library in Wales can find them for you. Choose a period below to open its shelf of books.",
               f"{n_auth} o awduron a adroddodd stori Cymru a {total} o lyfrau a hen destunau, o’r Brythoniaid hyd heddiw, wedi’u trefnu fesul cyfnod. Ym mhob cyfnod fe gwrddwch â’r awduron yn gyntaf, ac yna eu llyfrau. O dan lyfr fe welwch dudalennau’r wefan hon sy’n ei ddefnyddio. Gall unrhyw lyfrgell yng Nghymru eu cael i chi. Dewiswch gyfnod i agor ei silff.")
    # Old links to a book or author on the one long page (books-and-authors#b-...) still find it on its period's page.
    moved = {**{k[2:]: shelves.index(v) for k, v in book_page.items()}, **{f"a-{a}": shelves.index(sid) for sid in cards for a in [re.search(r'id="a-([^"]+)"', c).group(1) for c in cards[sid]]}}
    moved.update({sid: shelves.index(sid) for sid in shelves})
    find_old = ('<script>(function(){var h=decodeURIComponent(location.hash.slice(1));if(!h||document.getElementById(h))return;'
                f'var S={json.dumps(shelves, separators=(",", ":"))},M={json.dumps(moved, ensure_ascii=False, separators=(",", ":"))},k=h.slice(0,2)==="b-"?h.slice(2):h;'
                'if(M[k]!=null)location.replace(hcRoute("books-and-authors-"+S[M[k]]+".html")+(S[M[k]]===h?"":"#"+h))})()</script>')
    main = (hero("tudor", crumbs, "book", "Books and authors", "Llyfrau ac awduron", "Books and authors of Welsh history", "Llyfrau ac awduron hanes Cymru",
                 "The old sources and the historians’ books behind this site, chosen to read next.", "Yr hen ffynonellau a llyfrau’r haneswyr y tu ôl i’r wefan hon, i’w darllen nesaf.", art="book")
            + section(f'<div class="narrow"><p class="lede">{intro}</p>{chips()}<p class="l-links"><a class="btn solid" href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")} →</a> <a class="btn" href="library.html">{bi("The old books in full", "Yr hen lyfrau yn llawn")} →</a></p></div><div class="shelf-cards">{shelf_cards()}</div><div class="narrow">{bookshelf_old_writers()}{yl_sec}{cg_sec}</div>{find_old}', top=True))
    out = {"books-and-authors.html": page("books-and-authors.html", "Books and authors of Welsh history · History of Wales",
                f"Every book and old source in the reading lists of History of Wales, {total} in all, from John Davies and R. R. Davies to the Mabinogion and the laws of Hywel Dda.", main, era="tudor",
                ld=ld_for("Books and authors of Welsh history", [it for v in works.values() for it in v]), track="books-and-authors")}
    for n, sid in enumerate(shelves):
        en, cy = heads[sid]
        items = online if sid == "online" else works[sid]
        body = (f'<section class="refs shelf" id="online" aria-labelledby="h-online"><h2 id="h-online">{bi("Online", "Ar-lein")}</h2>{group(online)}</section>' if sid == "online" else shelf_sec(sid))
        prev_next = "".join(f'<a class="btn" href="books-and-authors-{shelves[k]}.html">{arrow if k < n else ""}{bi(*heads[shelves[k]])}{"" if k < n else " →"}</a>'
                            for k, arrow in ((n - 1, "← "), (n + 1, "")) if 0 <= k < len(shelves))
        na, nb = counts[sid]
        lede = (bi(f"{nb} websites and online collections to read about Welsh history, free.", f"{nb} o wefannau a chasgliadau ar-lein i ddarllen am hanes Cymru, am ddim.") if sid == "online" else
                bi(f"{na} writers and {nb} books and old texts for this period of the story of Wales." if na else f"{nb} books and old texts for this period of the story of Wales.",
                   f"{na} o awduron a {nb} o lyfrau a hen destunau ar gyfer y cyfnod hwn yn stori Cymru." if na else f"{nb} o lyfrau a hen destunau ar gyfer y cyfnod hwn yn stori Cymru."))
        main = (hero("tudor", f'{crumbs} / <a href="books-and-authors.html">{bi("Books and authors", "Llyfrau ac awduron")}</a>', "book", "Books and authors", "Llyfrau ac awduron", en, cy,
                     f"Books and authors of Welsh history: {en.lower() if sid == 'online' else en}.", f"Llyfrau ac awduron hanes Cymru: {cy}.", art="book")
                + section(f'<div class="narrow"><p class="lede">{lede}</p>{chips(sid)}{body}<p class="l-links">{prev_next}<a class="btn" href="books-and-authors.html">{bi("All the periods", "Pob cyfnod")}</a></p></div>', top=True))
        name = f"books-and-authors-{sid}.html"
        PX.PAGE.setdefault(name, PX.PAGE.get("books-and-authors.html", "g:place-library"))
        out[name] = page(name, f"Books on Welsh history: {en} · History of Wales",
                         f"{nb} books and sources on {en.lower() if sid != 'start' else 'the whole history of Wales'}, with their authors and the pages of History of Wales that use them.",
                         main, era="tudor", ld=ld_for(f"Books on Welsh history: {en}", items), track=name[:-5])
    return out


def refs_ld(key):
    """The same list for search engines: schema.org citation entries."""
    r = REF.REFS.get(key) or REF2.PAGES.get(key) or {}
    return [{"@type": "CreativeWork", "name": it[2], "author": it[1]} for it in r.get("items", []) if it[0] in "pb"]


TOC_MIN = 4  # a long read with this many sections or more gets a contents list at the top


def _heads(pars):
    return [CITE.strip(a[3:]).strip() for a in pars if a.startswith("## ")]


KEEP_HEAD_IDS = {"the-first-woman-elected-to-the-board": "the-first-woman-on-the-board"}   # Liza Burgess (audit, 16 Dec 2026, M17)


def head_ids(x):
    """Anchor ids for a long read's sections, made from the English headings so that the English and Welsh pages share
    them (story-druids.html#taught-in-greek-letters and cy/story-druids.html#taught-in-greek-letters are the same
    place, and the EN / CY switch keeps the reader's section). Short: the first few words of the heading."""
    import unicodedata
    he, hc = _heads(x["pEn"]), _heads(x["pCy"])
    if len(he) != len(hc):
        raise SystemExit(f'long read {x["id"]}: {len(he)} English sections but {len(hc)} Welsh ones; the "## " headings must pair up')
    out, seen = [], {"contents", "main", "top", "refs", "progress", "to-top"}
    for h in he:
        w = unicodedata.normalize("NFD", h.lower()).encode("ascii", "ignore").decode()
        w = re.sub(r"[^a-z0-9]+", " ", w).split()
        sl, n = "", 0
        for t in w:  # whole words up to about 40 letters
            if sl and len(sl) + len(t) > 40:
                break
            sl = f"{sl}-{t}" if sl else t
        sl = KEEP_HEAD_IDS.get(sl, sl or "section")   # a renamed heading keeps its old anchor, so shared links still work
        base, n = sl, 2
        while sl in seen:
            sl, n = f"{base}-{n}", n + 1
        seen.add(sl)
        out.append(sl)
    return out


def story_toc(x, ids, label=("In this chapter", "Yn y bennod hon")):   # "In this chapter": the site reads like a book (master list, 30 Nov 2026)
    """The compact contents list near the top of a long read: one link per section. Phones show it closed when it is
    long (site.js); a small bar at the foot of the screen then names the section being read and leads back here."""
    if len(ids) < TOC_MIN:
        return ""
    def one(heads, lang, h_en, h_cy):
        cy = lang == "cy"
        lis = "".join(f'<li><a href="#{i}">{e(h)}</a></li>' for i, h in zip(ids, heads))
        n = len(ids)
        return (f'<nav class="toc l-{lang}" lang="{lang}" id="contents" aria-label="{h_cy if cy else h_en}"><details>'
                f'<summary><b>{h_cy if cy else h_en}</b><small>{n} {"adran" if cy else "sections"} · {x["mins"]} {"munud" if cy else "min"}</small></summary>'
                f'<ol class="toc-list{" two" if n > 6 else ""}">{lis}</ol></details></nav>')
    return (one(_heads(x["pEn"]), "en", *label)
            + one(_heads(x["pCy"]), "cy", *label))


def story_body(x, ids=None):
    """The words of a long read. A paragraph "%% map" (in the English and the Welsh list alike) closes the column there,
    puts in the long read's map across the page, and opens the column again (used by src/brittany.py).
    ids: the anchor ids of its sections (head_ids)."""
    en, cy, figs = x["pEn"], x["pCy"], x.get("figs")
    ids = ids or []
    def pb(e_, c_, skip):  # one stretch of the text, its headings numbered on from `skip`
        k = sum(1 for a in e_ if a.startswith("## "))
        return (f'<div class="prose l-en" lang="en">{prose(e_, figs=figs, hids=ids[skip:skip + k])}</div>'
                f'<div class="prose l-cy" lang="cy">{prose(c_, figs=figs, hids=ids[skip:skip + k], cy=True)}</div>'), skip + k
    if "%% map" not in en:
        return pb(en, cy, 0)[0]
    a, b = en.index("%% map"), cy.index("%% map")
    first, k = pb(en[:a], cy[:b], 0)
    return (first + '</div></section>' + brittany_map()
            + '<section class="article"><div class="wrap narrow">' + pb(en[a + 1:], cy[b + 1:], k)[0])


def related_ids(x):
    """Three long reads on the same subject (src/related.py); for a long read not listed there yet, the three that share
    the most people, places and events with it (the same age counts a little)."""
    ids = {y["id"]: y for y in F.STORIES}
    if x["id"] in REL.RELATED:
        bad = [i for i in REL.RELATED[x["id"]] if i not in ids or i == x["id"]]
        if bad:
            raise SystemExit(f'src/related.py: {x["id"]} lists {bad}, which are not other long reads')
        return [ids[i] for i in REL.RELATED[x["id"]]][:3]
    print(f'  related reading for long read "{x["id"]}" picked by shared people and places: add it to src/related.py')
    def score(y):
        return sum(len(set(x.get(k, [])) & set(y.get(k, []))) for k in ("people", "places", "events")) + (0.5 if y["era"] == x["era"] else 0)
    return sorted((y for y in F.STORIES if y["id"] != x["id"]), key=score, reverse=True)[:3]


def era_card(eid):
    """A card for one of the twelve ages, in the long-read card's style (whole card is the link)."""
    era = ERA[eid]
    return (f'<a class="s-card rv" href="era-{eid}.html" data-era="{eid}"><span class="art">{PX.card_img(f"era-{eid}.html", eid) or A.scene(ERA_ART[eid], COL[eid])}</span>'
            f'<div class="txt"><span class="span">{bi("Understand the age", "Deall yr oes")} · {bi(era["spanEn"], era["spanCy"])}</span><h3>{bi(era["en"], era["cy"])}</h3><p>{bi(era["blurbEn"], era["blurbCy"])}</p>'
            f'</div></a>')


def next_card(href, why, en, cy, sen, scy, eid):
    """A Read next card for a person or a topic guide, in the long-read card's style, with why to read it."""
    return (f'<a class="s-card rv" href="{href}" data-era="{eid}"><span class="art">{PX.card_img(href, eid) or A.scene(ERA_ART[eid], COL[eid])}</span>'
            f'<div class="txt"><span class="span">{bi(*why)}</span><h3>{bi(en, cy)}</h3><p>{bi(sen, scy)}</p></div></a>')


_RN_PEOPLE = []


_COMMON_FIRST = {"John", "William", "David", "Thomas", "Richard", "Robert", "Edward", "Owen", "Lewis", "Henry", "Mary", "Griffith", "Evan", "Evans", "Hugh",
                 "James", "Daniel", "Samuel", "Morgan", "Rees", "Rhys", "Ieuan", "Ifan", "Charles", "George", "Steve", "Margaret", "Elizabeth", "Ann", "Gareth", "Peter", "Dafydd"}


# Names a checker read in the story itself: someone else of that name (outside audit, 22 Dec 2026, F010)
_NOT_THIS_PERSON = {
    "shoni-and-dai": ("john-jones-seryddwr", "david-davies-llandinam"), "llyfr-silin": ("john-barnard-jenkins",),
    "remedies-eyes": ("john-jones-seryddwr",), "soar-y-mynydd": ("john-jones-seryddwr", "henry-richard"), "prisoners-of-war-in-wales": ("william-jones", "evan-james-williams"),
    "gilwern-llanelly-hill": ("lewis-jones-patagonia",), "breconshire-commons-enclosure": ("william-jones",), "deiniol-williams": ("ieuan-evans",),
    "lifeboat-rescues": ("owain-myfyr",), "window-tax": ("david-jones-artist",), "dolgarrog-1925": ("richard-roberts-engineer", "goronwy-owen"),
    "revolution-1688-william-lloyd": ("richard-davies",), "corris-railway": ("edward-thomas",), "great-forest-of-brecknock": ("william-jones",),
    "red-kites": ("william-jones",), "ynys-hir": ("mary-jones", "jonathan-davies"), "blue-books": ("henry-vaughan",), "wool-and-the-looms": ("thomas-williams-llanidan",),
    "old-churches": ("william-salesbury",), "newport-ship": ("dewi-sant",),
    "welsh-copper-chile": ("robert-owen",), "amlwch-riots-1817": ("david-jones-artist",),
    "william-jones-monmouth-almshouses": ("william-jones-chartist", "william-jones"), "william-davies-evans-gambit": ("john-evans-waunfawr",),
    "cwmorthin-lost-quarry-village": ("gwyn-thomas",), "operation-julie": ("dai-rees",),
}


# ...and the right person where the story gives no year beside a name many people bore
_THIS_PERSON = {"llanwddyn": "william-morgan", "gwenllian-morgan": "henry-vaughan", "amlwch-riots-1817": "thomas-williams-llanidan"}


def _names_person(p, x):
    """Where this story first names this very person, or -1. A whole name only ("Henry VIII" is not Henry VII, "Saint Cadog" is
    not Saint Cado, "Henry Vaughan Johnson" is not Henry Vaughan); a name many people bore ("William Jones") counts only
    beside a year of that person's life, the same rule as the links in the text (src/mentions.py; outside audit, 22 Dec 2026, F010)."""
    import mentions as MEN
    name, base, own = p[3], 0, " ".join(str(b) for b in p[2:])
    first, last = name.split()[0], name.split()[-1]
    shared = len(name.split()) == 2 and first in _COMMON_FIRST and last in MEN.COMMON
    life = MEN._life(p[2])
    skip = MEN.NOT_IF.get(f"person-{p[0]}.html")
    paras = [re.sub(r"\[\[[^\]]*\]\]", lambda c: " " * len(c.group(0)), t) for t in x.get("pEn", []) if isinstance(t, str)]
    if skip and re.search(skip, " ".join(paras)):
        return -1
    if p[0] in _NOT_THIS_PERSON.get(x["id"], ()):
        return -1
    for t in paras:
        for m in re.finditer(r"(?<![\w’'-])" + re.escape(name) + r"(?![\w-])", t):
            after = t[m.end():m.end() + 40]
            if MEN.wrong_mortimer(f"person-{p[0]}.html", t[:m.start()], after, t):
                continue
            if re.match(r"\s+(?:[A-Z][a-zâêîôûŵŷ]|ab\s|ap\s|fab\s|ferch\s)", after):
                continue
            if shared:
                of = re.match(r",? of ([A-Z][\w’'-]+)", after)
                if of and of.group(1) not in own:
                    continue
                if not (of or life and any(life[0] - 5 <= int(y) <= life[1] + 5 for y in re.findall(r"(?<![\d£,.])(\d{4})(?![\d,])", t))):
                    continue
            return base + m.start()
        base += len(t) + 1
    return -1


def story_person(x):
    """The person a long read names first who has a page of their own; none when no name is surely that person."""
    if not _RN_PEOPLE:
        _RN_PEOPLE.extend(p for p in D.PEOPLE if len(p[3]) >= 8 and " " in p[3])
    text = " ".join(t for t in x.get("pEn", []) if isinstance(t, str))
    best = None
    # The story's own people come first when a namesake matches the short form of their name: "David Jones" in the
    # drovers' pages is David Jones of Llandovery, not the painter (outside review, 7 Dec 2026).
    if x["id"] in _THIS_PERSON:
        return next((q for q in D.PEOPLE if q[0] == _THIS_PERSON[x["id"]]), None)
    named = set(x.get("people") or [])
    listed = [q for q in D.PEOPLE if q[0] in named]
    for q in listed:
        i = text.find(q[3].split(" of ")[0])
        if i >= 0 and " " in q[3] and (best is None or i < best[0]):
            best = (i, q)
    for p in _RN_PEOPLE:
        if p[0] in named or p[3] not in text or any(q[3].startswith(p[3] + " ") for q in listed):
            continue
        i = _names_person(p, x)
        if i >= 0 and (best is None or i < best[0]):
            best = (i, p)
    return best[1] if best else None


def story_topic(x):
    """The topic guide that lists this long read among its reads, if any."""
    h = f'story-{x["id"]}.html'
    return next((t for t in _RT.TOPICS if h in t["reads"]), None)


SITE_HOST = "https://historyofwales.cymru"


def share_row(name):
    """Share buttons for the end of a page (Ifan, 4 Dec 2026): Facebook first, where most readers come from, then the site's own Share button (phone share sheet,
    WhatsApp, email, copy). The href shares the English address; src/welshpages.py gives each
    Cymraeg page its own address in the finished page, so it is right with no script too (outside audit, 27 Dec 2026, J20)."""
    u = _q(SITE_HOST + ROUTES.url_for(name), safe="")
    return (f'<p class="end-share no-print"><a class="btn fb-share" href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener">'
            f'<span class="fb-f" aria-hidden="true">f</span>{bi("Share on Facebook", "Rhannu ar Facebook")}</a>'
            f'<button type="button" class="btn" data-share>{bi("More ways to share", "Rhagor o ffyrdd i rannu")}</button></p>')


def story_end_box(x, others):
    """The box straight after a long read's last paragraph, before the sources (Ifan, 4 Dec 2026: keep readers from
    Facebook on the site): share it, then four cards to read next. The marker keeps the cards out of the word count."""
    return ('<!--read-next--><div class="end-box no-print">'
            f'<p class="eyebrow">{bi("Enjoyed this story?", "Wedi mwynhau’r stori?")}</p>'
            f'<h2 class="sub-h">{bi("Share It, Then Read On", "Rhannwch Hi, Yna Darllenwch Ymlaen")}</h2>'
            f'<p class="end-lede">{bi("Pass it on to someone who would like it, and carry on with the stories closest to this one.", "Rhannwch hi â rhywun a fyddai’n ei mwynhau, ac ewch ymlaen at y straeon agosaf at hon.")}</p>'
            + share_row(f'story-{x["id"]}.html')
            + f'<p class="eyebrow end-rn">{bi("Read next on this subject", "Darllen nesaf ar y pwnc hwn")}</p>'
            f'<div class="s-grid four">{story_next_row(x, others)}</div></div>')


def story_next_row(x, others):
    """Four cards after a long read, each saying why: two more long reads on the subject, a person from the story,
    and the topic guide it belongs to, or the age (outside navigation review, Ifan 28 Nov 2026, item 13)."""
    p, t = story_person(x), story_topic(x)
    why = ("Next on this subject", "Nesaf ar y pwnc hwn")
    cards = [story_card(y, why=why if k == 0 else ("More on this subject", "Rhagor ar y pwnc hwn")) for k, y in enumerate(others[:2])]
    if p:
        # a person set in _THIS_PERSON whom the story does not name (Thomas Williams the Copper King beside the Amlwch riots) is not "from this story"
        named = p[3].split(" of ")[0] in " ".join(c for c in x.get("pEn", []) if isinstance(c, str))
        who = ("Meet a person from this story", "Cwrdd â rhywun o’r stori hon") if named or x["id"] not in _THIS_PERSON else ("Meet a person on this subject", "Cwrdd â rhywun o’r un pwnc")
        cards.append(next_card(f"person-{p[0]}.html", who, p[3], p[4], f"{p[2]}. {p[7] if len(p) > 7 else p[5]}", f"{p[2]}. {p[8] if len(p) > 8 else p[6]}", p[1] if p[1] in ERA else x["era"]))
    elif len(others) > 2:
        cards.append(story_card(others[2], why=("More on this subject", "Rhagor ar y pwnc hwn")))
    if t:
        cards.append(next_card(f'topic-{t["id"]}.html', ("Follow the whole subject", "Dilyn y pwnc cyfan"), t["en"], t["cy"], t["sEn"], t["sCy"], t["era"] if t["era"] in ERA else x["era"]))
    else:
        cards.append(era_card(x["era"]))
    return "".join(cards)


_RN_SKIP = {"404.html", "kings-chart.html", "a-z.html", "browse.html", "picture-credits.html", "journey.html"} | {f"picture-credits-{k}.html" for k in "abcdefghijklmnopqrstuvwxyz"} | {"picture-credits-other.html"}  # lists and tools, not subjects
_RN_WORD = re.compile(r"\b[A-ZÂÊÎÔÛŴŶ][a-zâêîôûŵŷáéíóúàèìòùäëïöüÿ’']{3,}\b")
_RN = {}


def _rn_index():
    """Once per build: the names (capitalised words) in each long read, weighted so rare names count most."""
    if not _RN:
        terms = {x["id"]: set(_RN_WORD.findall(" ".join([x["en"], x["sumEn"]] + [p for p in x["pEn"] if isinstance(p, str)]))) for x in F.STORIES}
        df = {}
        for ts in terms.values():
            for t in ts:
                df[t] = df.get(t, 0) + 1
        n = len(F.STORIES)
        w = {t: math.log(n / c) for t, c in df.items() if c <= n * 0.3}
        _RN.update(terms=terms, w=w)
    return _RN


def read_next(path, era, main_html):
    """'Read next on this subject' for any page (Ifan, 23 Nov 2026): the same row of four picture cards as at the foot of a
    long read. Three long reads that share the most names with the page (long reads it already links to count most, the
    same age a little), then the card of the page's own age (a fourth long read on an age page)."""
    if path in _RN_SKIP or path.startswith("story-") or "Read next on this subject" in main_html:
        return ""
    ix = _rn_index()
    text = re.sub(r"<[^>]+>", " ", main_html)
    words = set(_RN_WORD.findall(text))
    own = era if path == f"era-{era}.html" else None
    def score(x):
        ts = ix["terms"][x["id"]]
        s = sum(ix["w"].get(t, 0) for t in words & ts) / max(1.0, math.sqrt(len(ts)))
        if f'story-{x["id"]}.html' in main_html:
            s += 3
        return s + (0.4 if x["era"] == era else 0)
    # a long read that already has its card under "The full story" is not shown a second time (outside audit, 28 Dec 2026, J258)
    shown = set(re.findall(r'<a class="s-card rv lead" href="story-([^"]+)\.html"', main_html))
    picks = sorted((x for x in F.STORIES if x["id"] not in shown), key=score, reverse=True)[:4 if (own or era not in ERA) else 3]
    if not picks or score(picks[-1]) < 0.3:
        return ""
    cards = "".join(story_card(y, why=("A long read on this subject", "Erthygl ar y pwnc hwn")) for y in picks) + (era_card(era) if len(picks) == 3 else "")
    # the marker stops the five-minute word count here, so the cards never count as the page's own words (src/short_reads.py)
    return "<!--read-next-->" + section(f'<div class="s-grid four">{cards}</div>', "Read next on this subject", "Darllen nesaf ar y pwnc hwn")


def story_page(x, i):
    nxt = (related_ids(x) or [F.STORIES[(i + 1) % len(F.STORIES)]])[0]   # the next read on the same subject (Ifan, 28 Nov 2026)
    after = ""  # a section between the article and the pictures
    if x["id"] == "hen-ogledd":  # the map of the Old North goes at '!! map' in the text, its list of places after the article
        x["figs"]["map"], after = north_map()
    if x["id"] == "stones":  # the map of the stones, the ogham alphabet and the name box (src/stones.py)
        x["figs"].update({"map": pin_map(ST.PINS, "st", "Map of the standing stones of Wales‖Map o feini hirion Cymru"),
                          "ogham-key": ogham_key(), "ogham-name": ogham_name()})
    if x["id"] == "inscribed":  # the gallery of every early inscribed stone, county by county (src/inscribed.py)
        x["figs"]["gallery"] = INS.figs(bi, e)
    if x["id"] == "leys":  # the Wales map of the lines, the OS map of each line and its list of sites (src/leylines.py)
        x["figs"].update(LEY.figs(geo))
    if x["id"] == "merthyr-rising":  # the map of the iron town of 1831 goes at '!! map' (src/merthyr.py)
        x["figs"]["map"] = MR.merthyr_map(pin_parts, e, bi)
    if x["id"] == "laws-in-wales-acts":  # the before-and-after map of the Principality, the March and the thirteen shires (src/lawsacts.py)
        x["figs"] = dict(x["figs"], maps=LWA.maps(bi, e))
    if x["id"] == "llywelyn-and-the-conquest":  # the 1267 and 1284 maps with Edward I's castles (src/bk_llywelyn_conquest.py)
        x["figs"] = dict(x["figs"], maps=LLC.maps(bi, e))
    if x["id"] == "eisteddfod":  # the map and the year-by-year table of the National's homes (src/eisteddfod.py)
        x["figs"].update(EIS.figs(pin_map, bi, e))
    if x["id"] == "welsh-revival":  # the census chart goes at '!! chart' in the text (revival_chart())
        x["figs"]["chart"] = revival_chart()
    if x["id"] == "peace-petition-guide":  # the printable research record for the peace petition goes at '!! record' (src/peace.py)
        x["figs"]["record"] = PEACE.record(bi)
    others = related_ids(x)
    ids = head_ids(x)
    era = ERA[x["era"]]
    meta = f'<p class="byline"><span>{x["mins"]} {bi("minute read", "munud o ddarllen")}</span><a href="era-{x["era"]}.html">{bi(era["en"], era["cy"])}</a><button type="button" class="copy" data-copy="story-{x["id"]}.html">{bi("Copy link", "Copïo’r ddolen")}</button></p><p class="sup-by-p">{SUP.byline_link()}</p>'
    main = (hero(x["era"], f'<a href="index.html">{SITE}</a> / <a href="stories.html">{bi("Long reads", "Erthyglau")}</a>', "book", "Long read", "Erthygl", x["en"], x["cy"], x["sumEn"], x["sumCy"], art=x["art"])
            + f'<section class="article"><div class="wrap narrow">{meta}{story_toc(x, ids)}{story_body(x, ids)}' + (f'<p><a class="btn solid" href="firsts.html">★ {bi("Every Welsh world first, with the people behind them", "Pob un o’r pethau a wnaeth Cymru gyntaf, a’r bobl y tu ôl iddynt")} →</a></p>' if x["id"] == "firsts" else "")
              + story_more_links(x) + story_end_box(x, others)
              + (f'<p><a class="btn solid" href="laws.html">{bi("Much more on the law: the big page on the Laws of Hywel Dda, with the manuscripts and a quiz", "Llawer mwy am y gyfraith: y dudalen fawr ar Gyfreithiau Hywel Dda, gyda’r llawysgrifau a chwis")} →</a></p>' if x["id"] == "hywel" else "") + refs_block(x["id"]) + '</div></section>'
            + after + (section(f'<div class="mb-figs">{"".join(lit_fig(f) for f in x["figs"])}</div>', "Pictures", "Lluniau") if isinstance(x.get("figs"), list) and x["figs"] else "")
            # the next article carries on the same subject, not the next in the list (outside navigation review, Ifan 28 Nov 2026, item 14)
            + section(f'<div class="pager"><a class="btn" href="stories.html">← {bi("All long reads", "Pob erthygl")}</a><a class="btn pg-next" href="story-{nxt["id"]}.html"><small class="pg-why">{bi("Next on this subject", "Nesaf ar y pwnc hwn")}</small> {bi(nxt["en"], nxt["cy"])} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": x["en"], "description": x["sumEn"], "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    if x.get("about"):  # the subjects a long read is about, for search engines (STORY about=[...])
        ld["about"] = [{"@type": "Thing", "name": n} for n in x["about"]]
    if refs_ld(x["id"]):
        ld["citation"] = refs_ld(x["id"])
    return page(f"story-{x['id']}.html", f'{x["en"]} · History of Wales', x["sumEn"], main, era=x["era"], ld=ld, active="stories.html", track=f"story:{x['id']}")


def story_subjects(x):
    """The subjects of one long read for the filters on stories.html (src/related.py)."""
    keys = {k for k, _, _ in REL.SUBJECTS}
    subj = REL.STORY_SUBJECTS.get(x["id"])
    if subj is None:
        subj = sorted({k for y in related_ids(x) for k in REL.STORY_SUBJECTS.get(y["id"], [])})
        print(f'  subjects for long read "{x["id"]}" borrowed from its related reading: add it to STORY_SUBJECTS in src/related.py')
    bad = [k for k in subj if k not in keys]
    if bad:
        raise SystemExit(f'src/related.py: STORY_SUBJECTS["{x["id"]}"] has {bad}, which are not in SUBJECTS')
    return subj


# Reading time on stories.html: (key, English, Welsh, test on the minutes)
# Every long read is ten minutes or more (Ifan, 23 November 2026), so the old "Under 10 min" chip is gone.
STORY_LENGTHS = [("mid", "10 to 15 min", "10 i 15 munud", lambda m: m <= 15),
                 ("long", "Over 15 min", "Dros 15 munud", lambda m: m > 15)]


def story_length(m):
    return next(k for k, _, _, t in STORY_LENGTHS if t(m))


def sf_toggle(en, cy):
    """Phones: one Filter button that opens and closes the filter rows (Ifan, 4 Dec 2026). Hidden on computers (src/browse.css)."""
    return (f'<button type="button" class="sf-toggle" aria-expanded="true"><span class="sf-t">{bi("Filter", "Hidlo")}</span>'
            f'<small class="sf-what">{bi(en, cy)}</small><b class="sf-on" hidden></b><i class="sf-chev" aria-hidden="true"></i></button>')


# phones: the filter rows fold behind the Filter button so the list starts near the top (Ifan, 4 Dec 2026).
# Runs straight after the filters, so they never flash open; on computers the button is hidden and the rows always show.
SF_FOLD_JS = """<script>(function () {
  var s = document.scripts, box = s[s.length - 1].previousElementSibling;
  while (box && !box.classList.contains("sf")) box = box.previousElementSibling;
  var b = box && box.querySelector(".sf-toggle"); if (!b) return;
  var on = b.querySelector(".sf-on"), cy = document.documentElement.classList.contains("cy");
  function set(open) { box.classList.toggle("folded", !open); b.setAttribute("aria-expanded", String(open)); }
  function mark() { var n = box.querySelectorAll('.sf-row .chip[aria-pressed="true"]:not([data-v=""])').length; on.hidden = !n; on.textContent = n ? (cy ? n + " wedi’u dewis" : n + " chosen") : ""; }
  set(false);
  b.addEventListener("click", function () { set(box.classList.contains("folded")); });
  box.addEventListener("click", function () { setTimeout(mark, 0); });
  document.addEventListener("DOMContentLoaded", mark);
})();</script>"""


def story_filters():
    """Subject, age and reading-time filters above the long reads (src/static/stories.js does the filtering).
    Each group is a row of chips, one row to swipe on phones; the ages keep their dates (EDITORIAL.md)."""
    subj = {x["id"]: story_subjects(x) for x in F.STORIES}
    n_subj = {k: sum(k in v for v in subj.values()) for k, _, _ in REL.SUBJECTS}
    n_era = {}
    for x in F.STORIES:
        n_era[x["era"]] = n_era.get(x["era"], 0) + 1
    n_len = {k: sum(t(x["mins"]) for x in F.STORIES) for k, _, _, t in STORY_LENGTHS}

    def chip(group, key, label, n, era=None):
        return (f'<button type="button" class="chip" data-f="{group}" data-v="{key}" aria-pressed="false"{f" data-era={chr(34)}{era}{chr(34)}" if era else ""}>'
                f'{"<i></i>" if era else ""}{label} <span class="n">{n}</span></button>')

    def group(gid, en, cy, chips_html):
        return (f'<div class="sf-group"><p class="sf-lbl" id="sf-{gid}">{bi(en, cy)}</p>'
                f'<div class="chips sf-row" role="group" aria-labelledby="sf-{gid}">'
                f'<button type="button" class="chip" data-f="{gid}" data-v="" aria-pressed="true">{bi("All", "Y cyfan")}</button>{chips_html}</div></div>')

    subjects = "".join(chip("subject", k, bi(en, cy), n_subj[k]) for k, en, cy in REL.SUBJECTS if n_subj[k])
    ages = "".join(chip("age", x["id"], bi(x["en"], x["cy"]) + f' <span class="c-dates">{bi(x["spanEn"], x["spanCy"])}</span>', n_era[x["id"]], x["id"])
                   for x in D.ERAS if n_era.get(x["id"]))
    lengths = "".join(chip("time", k, bi(en, cy), n_len[k]) for k, en, cy, _ in STORY_LENGTHS if n_len[k])
    return (f'<div class="sf" id="sf" hidden>' + sf_toggle("Subject, Age, Reading Time", "Pwnc, Oes, Amser Darllen")
            + group("subject", "Subject", "Pwnc", subjects)
            + group("age", "Age", "Oes", ages)
            + group("time", "Reading time", "Amser darllen", lengths)
            + f'<div class="sf-foot"><p class="people-count" id="sf-count" role="status"></p>'
            f'<button type="button" class="btn ghost" id="sf-clear" hidden>{bi("Show all long reads", "Dangos pob erthygl")}</button></div></div>' + SF_FOLD_JS +
            f'<p class="sf-none" id="sf-none" hidden>{bi("No long read matches all of these. Try fewer filters.", "Does dim erthygl yn cyfateb i bob un o’r rhain. Rhowch gynnig ar lai o hidlwyr.")}</p>'), subj


def stories_index():
    filters, subj = story_filters()

    def attrs(x):
        return f' data-subj="{" ".join(subj[x["id"]])}" data-time="{story_length(x["mins"])}"'
    main = (hero("kings", f'<a href="index.html">{SITE}</a> / <a href="stories.html" aria-current="page">{bi("Long reads", "Erthyglau")}</a>', "book", "The stories behind the dates", "Y straeon y tu ôl i’r dyddiadau", "Long reads", "Erthyglau",
                 "Essays on the big questions of Welsh history. Each one shows how long it takes to read.", "Erthyglau ar gwestiynau mawr hanes Cymru. Mae amser darllen pob un wedi’i nodi.", art="book")
            + section(f'<h2 class="sr-only">{bi("All long reads", "Pob erthygl")}</h2>{filters}<div class="s-grid" id="s-all">{"".join(story_card(x, k == 0, attrs(x)) for k, x in enumerate(F.STORIES))}</div>', top=True))
    return page("stories.html", "Long reads · History of Wales", "Essays on Welsh history: castles, the language, the laws of Hywel Dda, coal, protest and the Welsh across the world.", main, era="kings", og_type="website", active="stories.html",
                extra=f'<script src="stories.js?v={_static_fp("stories.js")}" defer></script>\n')


def legend_credit(art):
    ph = A.LEGEND_PHOTOS.get(art)
    if not ph:
        return ""
    return (f'<p class="ph-credit">{bi("Picture", "Llun")}: {bi(ph[4], ph[5])}. {bi("Photo", "Ffotograff")}: <a href="{COMMONS}File:{_q(ph[0].replace(" ", "_"), safe="")}" rel="noopener">{e(ph[1])}</a>, '
            f'<a href="{ph[3]}" rel="noopener license">{ph[2]}</a>, Wikimedia Commons.</p>')



def legend_page(x, i):
    nxt = F.LEGENDS[(i + 1) % len(F.LEGENDS)]
    behind = prose_bi(x["hRichEn"], x["hRichCy"]) if x.get("hRichEn") else f'<p>{bi(x["hEn"], x["hCy"])}</p>'
    main = (hero(x["era"], f'<a href="index.html">{SITE}</a> / <a href="legends.html">{bi("Legends", "Chwedlau")}</a>', "book", x["place"], x["place"], x["en"], x["cy"], x["sumEn"], x["sumCy"], art=x["art"], photo=True)
            + f'<section class="article"><div class="wrap narrow">{prose_bi(x["pEn"], x["pCy"], "prose tale")}'
              f'<div class="behind"><p class="eyebrow">{bi(x.get("hLabelEn", "The history behind the legend"), x.get("hLabelCy", "Yr hanes y tu ôl i’r chwedl"))}</p>{behind}</div>'
              + (f'<p class="l-links">' + "".join(f'<a class="btn" href="{h}">{bi(en, cy)} →</a>' for h, en, cy in x["links"]) + '</p>' if x.get("links") else "") +
              f'<p class="byline"><button type="button" class="copy" data-copy="legend-{x["id"]}.html">{bi("Copy link to share", "Copïo dolen i’w rhannu")}</button></p>{legend_credit(x["art"])}</div></section>'
            + set_block(f"legend:{x['id']}")
            + section(f'<div class="pager"><a class="btn" href="legends.html">← {bi("All legends", "Pob chwedl")}</a><a class="btn solid" href="legend-{nxt["id"]}.html">{bi(nxt["en"], nxt["cy"])} →</a></div>'))
    return page(f"legend-{x['id']}.html", f'{x["en"]} · History of Wales', x["sumEn"], main, era=x["era"], active="legends.html", track=f"legend:{x['id']}")


def legends_index():
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="legends.html" aria-current="page">{bi("Legends", "Chwedlau")}</a>', "book", "Legends of Wales", "Chwedlau Cymru", "Legends", "Chwedlau",
                 f"{len(F.LEGENDS)} old stories, retold for reading aloud, each with the real history behind it.", f"{len(F.LEGENDS)} o hen chwedlau, wedi’u hadrodd o’r newydd i’w darllen ar goedd, pob un â’r hanes go iawn y tu ôl iddi.", art="dragons",
                 extra='<nav class="chips l-jump" aria-label="Sections‖Adrannau">' + "".join(f'<a class="chip" href="#{g["ids"][0]}-set">{bi(g["en"], g["cy"])}</a>' for g in F.LEGEND_GROUPS) + '</nav>')
            + (section(just_added("legend", F.LEGENDS, lambda x: f'legend-{x["id"]}.html', lambda x: (x["en"], x["cy"]), h_en="Newest legends", h_cy="Y chwedlau diweddaraf"), top=True) if AD.recent("legend", F.LEGENDS) else "")
            + "".join(f'<section{"" if k == 0 else " class=\"tight\""} id="{g["ids"][0]}-set"><div class="wrap"><h2 class="sub-h">{bi(g["en"], g["cy"])}</h2><p class="l-sum">{bi(g["sumEn"], g["sumCy"])}</p>'
                      f'<div class="l-grid">{"".join(legend_card(x) for x in g["items"])}</div>'
                      + (f'<p class="l-links"><a class="btn" href="mabinogion.html">{bi("About the Mabinogion: the books, the translation and all eleven stories", "Am y Mabinogion: y llyfrau, y cyfieithiad a’r un chwedl ar ddeg")} →</a></p>' if g["ids"][0] == "pwyll" else "")
                      + (f'<p class="l-links"><a class="btn" href="story-brutus.html">{bi("Lludd, Macsen and the kings of the Brut: the story of Brutus of Troy, father of the Britons", "Lludd, Macsen a brenhinoedd y Brut: stori Brutus o Gaerdroea, tad y Brythoniaid")} →</a></p>' if g["ids"][0] == "dragons" else "")
                      + '</div></section>' for k, g in enumerate(F.LEGEND_GROUPS))
            + section(f'<div class="pager"><a class="btn" href="symbols.html">{bi("Symbols and traditions", "Symbolau a thraddodiadau")} →</a></div>'))
    return page("legends.html", "Legends · History of Wales", "The legends of Wales retold: the stories of King Arthur, the red dragon, Gelert, the Four Branches of the Mabinogi, Macsen Wledig, Culhwch and Olwen, Dwynwen, Melangell, the Tylwyth Teg and more, with the history behind them.", main, era="medieval", og_type="website", active="legends.html")


MT_BY_CY = {t["cy"]: t for t in MT.TALES}


def mabinogion_page():
    # src/mabinogion.py: the eleven stories, the White Book and the Red Book, Lady Charlotte Guest
    def tale(t, era):
        g = MT_BY_CY.get(t["cy"])
        main = f'mabinogi-{g["id"]}.html' if g else t["link"]
        go = f'<a class="wl" href="{main}">{e(t["cy"])}</a>' if main else ""
        go += (f'<a class="btn" href="{t["link"]}">{bi("Read it retold", "Darllen y chwedl")} →</a>' if g and t["link"] else "")
        return (f'<article class="mab-tale rv{" wl-card" if main else ""}" data-era="{era}">{ban_pic(card_pic(main) if main else None)}<h3 lang="cy">{e(t["cy"])}</h3><p class="mab-en l-en" lang="en">{e(t["en"])}</p>'
                f'<p>{bi(t["sumEn"], t["sumCy"])}</p>{go}</article>')
    groups = "".join(f'<section class="tight" id="mab-{k + 1}"><div class="wrap"><h2 class="sub-h">{bi(g["en"], g["cy"])}</h2><p class="l-sum">{bi(g["sumEn"], g["sumCy"])}</p>'
                     f'<div class="mab-grid">{"".join(tale(t, g["era"]) for t in g["tales"])}</div></div></section>' for k, g in enumerate(MB.GROUPS))
    jump = '<nav class="chips l-jump" aria-label="Sections‖Adrannau">' + "".join(f'<a class="chip" href="#mab-{k + 1}">{bi(g["en"], g["cy"])}</a>' for k, g in enumerate(MB.GROUPS)) + '</nav>'
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="legends.html">{bi("Legends", "Chwedlau")}</a>', "book", "Eleven stories", "Un chwedl ar ddeg", "The Mabinogion", "Y Mabinogion",
                 "The great stories of medieval Wales: the Four Branches of the Mabinogi, the native stories and the three romances, kept for six hundred years in the White Book and the Red Book.",
                 "Chwedlau mawr Cymru’r Oesoedd Canol: Pedair Cainc y Mabinogi, y chwedlau brodorol a’r tair rhamant, a gadwyd am chwe chan mlynedd yn y Llyfr Gwyn a’r Llyfr Coch.", art="book", extra=jump)
            + f'<section class="article"><div class="wrap narrow">{prose_bi(MB.INTRO_EN, MB.INTRO_CY)}'
              f'<p class="l-links"><a class="btn solid" href="library-mabinogion.html">{bi("Read every text in full, the Welsh beside the English", "Darllen pob chwedl yn llawn, y Gymraeg wrth ochr y Saesneg")} →</a> '
              f'<a class="btn" href="story-mabinogi.html">{bi("Long read: the books that kept the stories, and the woman who translated them", "Erthygl: y llyfrau a gadwodd y chwedlau, a’r wraig a’u cyfieithodd")} →</a> '
              f'<a class="btn" href="person-arthur.html">{bi("Arthur, King of the Britons", "Arthur, Brenin y Brythoniaid")} →</a> '
              f'<a class="btn" href="books.html#white">{bi("The White Book and the Red Book", "Y Llyfr Gwyn a’r Llyfr Coch")} →</a> '
              f'<a class="btn" href="triads.html">{bi("The Welsh Triads", "Trioedd Ynys Prydain")} →</a></p></div></section>'
            + groups
            + section("".join(f'<h3 class="sub-h">{bi(en, cy)}</h3><div class="ppl">{"".join(lit_person_chip(s) for s in ids)}</div>' for en, cy, ids in MP.GROUPS).join(['<div class="ar-circle">', '</div>']), "People of the Mabinogi", "Pobl y Mabinogi")
            + section(f'<div class="pager"><a class="btn" href="legends.html">← {bi("All legends", "Pob chwedl")}</a><a class="btn solid" href="mabinogi-pwyll.html">{bi("Begin with the First Branch", "Dechrau â’r Gainc Gyntaf")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "The Mabinogion", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("mabinogion.html", "The Mabinogion · History of Wales", "The Mabinogion: the eleven great stories of medieval Wales, the White Book of Rhydderch and the Red Book of Hergest, and Lady Charlotte Guest’s translation, in English and Cymraeg.",
                main, era="medieval", ld=ld, active="legends.html", track="page:mabinogion")


# ---------- the Laws of Hywel Dda (laws.html): text, pictures, worth table, quiz and words in src/laws.py ----------
def law_fig(key, cls="", w=1200):
    f, by, lic, licu, cen, ccy = LW.FIGS[key]
    return (f'<figure class="lw-fig {cls}"><img src="{photo_url(f, w)}" alt="{e(cen + "‖" + ccy)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()">'
            f'<figcaption>{bi(cen, ccy)}<span class="lw-cr">{bi("Picture", "Llun")}: {e(by)} · <a href="{licu}" target="_blank" rel="noopener license">{e(lic)}</a> · '
            f'<a href="{COMMONS}File:{_q(f.replace(" ", "_"), safe="")}" target="_blank" rel="noopener">Wikimedia Commons</a></span></figcaption></figure>')


MARGIN_ART = [("F. 24r. Dragon with a fish tail.jpg", "A dragon with a fish’s tail", "Draig â chynffon pysgodyn"),
              ("F. 24v. Mermaid.jpg", "A mermaid", "Môr-forwyn"),
              ("F. 29r. Winged lion (symbol of Mark's Gospel.jpg", "A winged lion", "Llew asgellog"),
              ("F. 40r. Peacock.jpg", "A peacock", "Paun"),
              ("F. 65r. Dragon.jpg", "A dragon’s head", "Pen draig"),
              ("F. 71r. Man with spear.jpg", "A man with a spear", "Gŵr â gwaywffon")]

LAW_MSS = [("king", "Peniarth 28", "Latin · about 1250", "Lladin · tua 1250"),
           ("chirk", "Peniarth 29 · Llyfr Du’r Waun", "Welsh · about 1250 · the law of Gwynedd", "Cymraeg · tua 1250 · cyfraith Gwynedd"),
           ("welsh29", "NLW MS 20143A", "Welsh · fourteenth century · in its medieval wooden boards", "Cymraeg · y bedwaredd ganrif ar ddeg · yn ei chloriau pren canoloesol"),
           ("boston", "NLW MS 24029A · Llawysgrif Boston", "Welsh · fourteenth century · Llyfr Blegywryd", "Cymraeg · y bedwaredd ganrif ar ddeg · Llyfr Blegywryd"),
           ("pen38", "Peniarth 38", "Welsh · a lawyer’s copy", "Cymraeg · copi cyfreithiwr"),
           ("pen36", "Peniarth 36", "Welsh · a lawyer’s copy", "Cymraeg · copi cyfreithiwr")]


def laws_page():
    def prose_at(ch, cut_en, cut_cy, extra):
        # the chapter's paragraphs, with `extra` placed after the paragraph that ends with cut_en / cut_cy (or at the end)
        def cut(ps, mark):
            k = next((i + 1 for i, a in enumerate(ps) if mark and a.endswith(mark)), len(ps))
            return ps[:k], ps[k:]
        a1, a2 = cut(ch["pEn"], cut_en)
        b1, b2 = cut(ch["pCy"], cut_cy)
        return prose_bi(a1, b1) + extra + (prose_bi(a2, b2) if a2 or b2 else "")

    def books():
        def card(b):   # a book with a 10+ minute page is a whole-card link (Ifan, 1 Dec 2026: every card clickable)
            pg = LAW_BOOK_PAGES.get(b["cy"])
            tag, attr = ("a", f' href="{pg}"') if pg else ("article", "")
            go = f'<span class="go">{bi("Read the full story", "Darllen yr hanes llawn")} →</span>' if pg else ""
            return (f'<{tag} class="lw-book rv"{attr}><p class="eyebrow">{bi(b["whereEn"], b["whereCy"])}</p><h3 lang="cy">{e(b["cy"])}</h3>'
                    f'<p class="lw-sub l-en" lang="en">{e(b["en"])}</p><p>{bi(b["tEn"], b["tCy"])}</p>{go}</{tag}>')
        return '<div class="lw-books">' + "".join(card(b) for b in LW.BOOKS) + "</div>"

    def officers():
        return ('<div class="lw-officers">' + "".join(f'<div class="lw-off rv"><b lang="cy">{e(n)}</b><span>{bi(en, cy)}</span></div>' for n, en, cy in LW.OFFICERS)
                + "</div>")

    def split():
        head, rows = LW.SPLIT[0], LW.SPLIT[1:]
        th = f'<thead><tr><th scope="col">{bi(head[0], head[2])}</th><th scope="col">{bi(head[1], head[3])}</th></tr></thead>'
        return (f'<table class="lw-split">{th}<tbody>' + "".join(f'<tr><td>{bi(r[0], r[2])}</td><td>{bi(r[1], r[3])}</td></tr>' for r in rows) + "</tbody></table>")

    def worth():
        chips = (f'<div class="chips lw-wchips" role="group" aria-label="Show‖Dangos"><button type="button" class="chip on" data-g="all" aria-pressed="true">{bi("Everything", "Popeth")}</button>'
                 + "".join(f'<button type="button" class="chip" data-g="{k}" aria-pressed="false">{bi(g[0], g[1])}</button>' for k, g in enumerate(LW.WORTH)) + "</div>")
        rows = "".join(f'<tr data-g="{k}"><th scope="row">{bi(r[0], r[1])}</th><td>{bi(r[2], r[3])}</td></tr>' for k, g in enumerate(LW.WORTH) for r in g[2])
        note = bi("A penny was a silver penny. A ‘small penny’ was a lesser coin. Cows were the great measure of wealth: a pound was 240 pence.",
                  "Ceiniog arian oedd ceiniog. Darn llai oedd ‘ceiniog cwta’. Gwartheg oedd mesur mawr cyfoeth: roedd punt yn 240 ceiniog.")
        return (f'<div class="lw-worth" id="worth-table"><h3>{bi("Hywel’s price list", "Rhestr brisiau Hywel")}</h3>{chips}'
                f'<table class="lw-wt"><thead><tr><th scope="col">{bi("What", "Beth")}</th><th scope="col">{bi("Its worth in law", "Ei werth yn y gyfraith")}</th></tr></thead><tbody>{rows}</tbody></table>'
                f'<p class="lw-note">{note}</p></div>')

    def gallery():
        cards = "".join(f'<div class="lw-ms rv">{law_fig(key, "lw-ms-fig", 960)}<p class="lw-ms-t"><b>{e(t)}</b><span>{bi(en, cy)}</span></p></div>' for key, t, en, cy in LAW_MSS)
        art = "".join(f'<figure class="lw-mart"><img src="{photo_url(f, 640)}" alt="{e(en)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()">'
                      f'<figcaption>{bi(en, cy)}</figcaption></figure>' for f, en, cy in MARGIN_ART)
        return (f'</div><div class="wrap"><div class="lw-mss">{cards}</div>'
                f'<h3 class="lw-h3">{bi("Pictures in the margins", "Lluniau ar yr ymylon")}</h3>'
                f'<p class="lw-lede">{bi("The scribe of NLW MS 20143A filled the bottom of his pages with creatures in red and green ink, drawn beside the laws they decorate.", "Llanwodd ysgrifydd NLW MS 20143A waelod ei dudalennau â chreaduriaid mewn inc coch a gwyrdd, wedi’u tynnu wrth ymyl y cyfreithiau a addurnant.")}</p>'
                f'<div class="lw-marts">{art}</div><p class="lw-cr">{bi("Pictures", "Lluniau")}: {e(NLW_CREDIT)}, <a href="https://creativecommons.org/publicdomain/zero/1.0/" target="_blank" rel="noopener license">CC0</a>, '
                f'<a href="{COMMONS}Category:NLW_MS_20143A" target="_blank" rel="noopener">Wikimedia Commons</a></p></div><div class="wrap narrow">')

    def chapter(ch, n):
        figs = "".join(law_fig(k, "side" if len(ch["figs"]) > 1 else "") for k in ch["figs"])
        figs = f'<div class="lw-figs n{len(ch["figs"])}">{figs}</div>' if ch["figs"] else ""
        if ch.get("split"):
            body = prose_at(ch, "item by item:", "fesul eitem:", split())
        else:
            extra = (books() if ch.get("books") else "") + (officers() if ch.get("officers") else "") + (worth() if ch.get("worth") else "") + (gallery() if ch.get("gallery") else "")
            body = prose_bi(ch["pEn"], ch["pCy"]) + extra
        return (f'<section class="article lw-ch" id="{ch["id"]}"><div class="wrap narrow"><p class="lw-n">{n:02d}</p><h2 class="lw-h">{bi(ch["en"], ch["cy"])}</h2>'
                f'{figs}{body}</div></section>')

    def dates():
        def ycy(y):
            fixed = {"late 1100s": "diwedd y 1100au", "early 1200s": "dechrau’r 1200au", "1300s and 1400s": "y 1300au a’r 1400au"}
            return fixed.get(y) or y.replace("about ", "tua ").replace(" to ", " i ").replace(" and ", " a ")
        return ('<ol class="lw-dates">' + "".join(f'<li class="rv"><b>{bi(y, ycy(y))}</b><span>{bi(en, cy)}</span></li>' for y, en, cy in LW.DATES) + "</ol>")

    def quiz():
        qs = ""
        for k, (qen, qcy, ans, ok, wen, wcy) in enumerate(LW.QUIZ):
            btns = "".join(f'<button type="button" class="lw-a" data-ok="{1 if j == ok else 0}">{bi(a, b)}</button>' for j, (a, b) in enumerate(ans))
            qs += (f'<div class="lw-q" data-q="{k}"{"" if k == 0 else " hidden"}><p class="eyebrow">{bi(f"Case {k + 1} of {len(LW.QUIZ)}", f"Achos {k + 1} o {len(LW.QUIZ)}")}</p>'
                   f'<h3>{bi(qen, qcy)}</h3><div class="lw-as">{btns}</div><p class="lw-fb" role="status" tabindex="-1"></p><p class="lw-why" hidden>{bi(wen, wcy)}</p>'
                   f'<button type="button" class="btn solid lw-next" hidden>{bi("Next case", "Yr achos nesaf")} →</button></div>')
        end = (f'<div class="lw-end" hidden><p class="eyebrow">{bi("Your verdict", "Eich dyfarniad")}</p><p class="lw-score"><span class="lw-s">0</span> / {len(LW.QUIZ)}</p>'
               f'<p class="lw-rank"></p><button type="button" class="btn lw-again">{bi("Judge again", "Barnu eto")}</button></div>')
        return f'<div class="lw-quiz" id="quiz-box">{qs}{end}</div>'

    def words():
        return ('<dl class="lw-words">' + "".join(f'<div class="rv"><dt><span lang="cy">{e(w)}</span>{hear_btn(w, g)}</dt><dd>{bi(en, cy)}<span class="lw-say">{e(g)}</span></dd></div>'
                                            for w, en, cy, g in LW.WORDS) + "</dl>")

    jump = ('<nav class="chips l-jump" aria-label="Chapters‖Penodau">' + "".join(f'<a class="chip" href="#{c["id"]}">{bi(c["en"], c["cy"])}</a>' for c in LW.CHAPTERS)
            + f'<a class="chip" href="#quiz">{bi("Quiz", "Cwis")}</a><a class="chip" href="#words">{bi("Words of the law", "Geiriau’r gyfraith")}</a></nav>')
    main = (hero("kings", f'<a href="index.html">{SITE}</a> / <a href="kings.html">{bi("Kings and princes", "Brenhinoedd a thywysogion")}</a>', "book", "Cyfraith Hywel", "Cyfraith Hywel",
                 "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda",
                 "The law that held Wales together for six hundred years: made at Whitland, carried in the books of the lawyers, fair to women, merciful to the hungry, and built on making peace.",
                 "Y gyfraith a ddaliodd Gymru ynghyd am chwe chan mlynedd: wedi’i llunio yn Hendy-gwyn, wedi’i chario yn llyfrau’r cyfreithwyr, yn deg i fenywod, yn drugarog wrth y newynog, ac wedi’i hadeiladu ar wneud heddwch.",
                 art="book", extra=jump)
            + f'<section class="article lw-top"><div class="wrap narrow">{law_fig("kingc", "lead")}{prose_bi(LW.FACTS_EN, LW.FACTS_CY)}{prose_bi(LW.INTRO_EN, LW.INTRO_CY)}'
              f'<p class="l-links"><a class="btn" href="story-hywel.html">{bi("Hywel’s own story: the long read", "Stori Hywel ei hun: yr erthygl")} →</a> <a class="btn" href="person-hywel-dda.html">{bi("Hywel Dda", "Hywel Dda")} →</a> '
              f'<a class="btn" href="place-hendygwyn.html">{bi("Whitland", "Hendy-gwyn ar Daf")} →</a></p></div></section>'
            + section(dates(), "The law in dates", "Y gyfraith mewn dyddiadau")
            + "".join(chapter(c, n + 1) for n, c in enumerate(LW.CHAPTERS))
            + f'<section class="tight lw-quiz-sec" id="quiz"><div class="wrap narrow"><h2 class="sub-h">{bi("What would Hywel’s law say?", "Beth fyddai cyfraith Hywel yn ei ddweud?")}</h2>'
              f'<p class="lw-lede">{bi("You are the judge. Twelve cases from the lawbooks: choose the judgement the law of Hywel would give.", "Chi yw’r ynad. Deuddeg achos o’r llyfrau cyfraith: dewiswch y dyfarniad a roddai cyfraith Hywel.")}</p>{quiz()}</div></section>'
            + f'<section class="tight" id="words"><div class="wrap"><h2 class="sub-h">{bi("Words of the law", "Geiriau’r gyfraith")}</h2>'
              f'<p class="lw-lede">{bi("The Welsh words the lawyers used. Tap the speaker to hear each one.", "Y geiriau Cymraeg a ddefnyddiai’r cyfreithwyr. Tapiwch y seinydd i glywed pob un.")}</p>{words()}</div></section>'
            + section(f'<p class="note-box">{bi(LW.SOURCES_EN, LW.SOURCES_CY)}</p>' + set_block("page:laws")
                      + f'<div class="pager" style="margin-top:2rem"><a class="btn" href="story-hywel.html">← {bi("Hywel Dda and the laws of Wales", "Hywel Dda a chyfraith Cymru")}</a><a class="btn solid" href="kings.html">{bi("Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")} →</a></div>'))
    # Title, description and the "about" list as Ifan set them (3 Dec 2026)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Cyfraith Hywel: Medieval Welsh Law and Manuscripts (c. 940–1542)",
          "alternativeHeadline": "The Laws of Hywel Dda", "inLanguage": ["en", "cy"], "author": {"@type": "Person", "name": "Ifan"},
          "about": [{"@type": "Thing", "name": "Cyfraith Hywel", "alternateName": "The Law of Hywel"},
                    {"@type": "Person", "name": "Hywel Dda", "alternateName": "Hywel ap Cadell", "deathDate": "0950"},
                    {"@type": "CreativeWork", "name": "Peniarth MS 28", "holdingArchive": {"@type": "ArchiveOrganization", "name": "National Library of Wales"}},
                    {"@type": "Legislation", "name": "Statute of Rhuddlan", "alternateName": "Statutum Walliae", "legislationDate": "1284-03-19"}],
          "image": BASE_URL + photo_url(LW.FIGS['kingc'][0]), "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("laws.html", "Cyfraith Hywel: Medieval Welsh Law & Manuscripts (c. 940–1542) · History of Wales",
                "Explore Cyfraith Hywel (medieval Welsh law): Hywel Dda at Whitland, galanas and sarhaed, women's legal rights, Peniarth MS 28, and primary sources.",
                main, era="kings", ld=ld, active="kings.html", track="page:laws", extra=LAWS_JS + WELSH_SCRIPT)


NLW_CREDIT = "Unknown scribe, National Library of Wales (NLW MS 20143A)"
LAWS_JS = r"""<script>(function(){
var c=document.querySelector(".lw-wchips");if(c){c.onclick=function(ev){var b=ev.target.closest("button");if(!b)return;var g=b.dataset.g;
[].forEach.call(c.querySelectorAll("button"),function(x){var on=x===b;x.classList.toggle("on",on);x.setAttribute("aria-pressed",on)});
[].forEach.call(document.querySelectorAll(".lw-wt tbody tr"),function(r){r.hidden=g!=="all"&&r.dataset.g!==g})}}
var box=document.getElementById("quiz-box");if(!box)return;var qs=box.querySelectorAll(".lw-q"),end=box.querySelector(".lw-end"),score=0;
function cy(){return document.documentElement.classList.contains("cy")}
box.onclick=function(ev){var a=ev.target.closest(".lw-a"),q=ev.target.closest(".lw-q");
if(a&&q&&!q.dataset.done){q.dataset.done=1;var ok=a.dataset.ok==="1";if(ok)score++;a.classList.add(ok?"right":"wrong");
[].forEach.call(q.querySelectorAll(".lw-a"),function(x){x.disabled=true;if(x.dataset.ok==="1")x.classList.add("right")});
/* the judgement in words as well as colour, read out with the reason before the next case (review list 6, no. 98) */
var cyq=document.documentElement.classList.contains("cy"),txt=function(b){var l=b.querySelector(cyq?".l-cy":".l-en");return(l||b).textContent.trim()},good=q.querySelector('.lw-a[data-ok="1"]');
var lab=function(b,en,c){var s=document.createElement("span");s.className="lw-lab";s.textContent=cyq?c:en;b.appendChild(s)};
var ta=txt(a),tg=txt(good),fb=q.querySelector(".lw-fb");
lab(a,"Your answer","Eich ateb");if(!ok)lab(good,"Correct judgement","Y dyfarniad cywir");
if(fb){fb.textContent=ok?(cyq?"Cywir. ":"Right. ")+(cyq?"Eich ateb: ":"Your answer: ")+ta+".":(cyq?"Dim cweit. Eich ateb: ":"Not quite. Your answer: ")+ta+". "+(cyq?"Y dyfarniad cywir: ":"The correct judgement: ")+tg+".";}
q.querySelector(".lw-why").hidden=false;q.querySelector(".lw-next").hidden=false;if(fb)fb.focus();else q.querySelector(".lw-next").focus();return}
if(ev.target.closest(".lw-next")&&q){q.hidden=true;var n=q.nextElementSibling;if(n&&n.classList.contains("lw-q")){n.hidden=false;n.querySelector(".lw-a").focus()}else{
end.hidden=false;end.querySelector(".lw-s").textContent=score;var r=score>=11?["A master of law, worthy of Blegywryd himself.","Athro yn y gyfraith, yn deilwng o Flegywryd ei hun."]:score>=8?["A judge of the king’s court. Hywel would give you the gaming board.","Ynad llys y brenin. Byddai Hywel yn rhoi’r bwrdd chwarae i chi."]:score>=5?["A good landowner of the south: you may sit with the judges.","Tirfeddiannwr da o’r de: cewch eistedd gyda’r ynadon."]:["Keep studying the Test Book before you judge again!","Daliwch ati i astudio Llyfr Prawf Ynad cyn barnu eto!"];
end.querySelector(".lw-rank").innerHTML='<span class="l-en" lang="en">'+r[0]+'</span><span class="l-cy" lang="cy">'+r[1]+'</span>';end.querySelector(".lw-again").focus();
try{if(window.goatcounter&&goatcounter.count)goatcounter.count({path:"quiz-laws-"+score,title:"Laws quiz score",event:true})}catch(e){}}return}
if(ev.target.closest(".lw-again")){score=0;end.hidden=true;[].forEach.call(qs,function(x,k){x.hidden=k>0;delete x.dataset.done;x.querySelector(".lw-why").hidden=true;x.querySelector(".lw-next").hidden=true;var f0=x.querySelector(".lw-fb");if(f0)f0.textContent="";
[].forEach.call(x.querySelectorAll(".lw-lab"),function(l){l.remove()});
[].forEach.call(x.querySelectorAll(".lw-a"),function(b){b.disabled=false;b.classList.remove("right","wrong")})});qs[0].querySelector(".lw-a").focus()}}})()</script>
"""


# ---------- the literature of Wales: literature.html, books.html, triads.html (src/literature.py) ----------
LIT_CSS = """
.lit-doors{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,15rem),1fr));gap:1rem;margin-top:1.6rem}
.lit-door{display:grid;grid-template-rows:auto 1fr;background:var(--slate);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;color:inherit;transition:border-color .2s,transform .2s}
.lit-door:hover{border-color:var(--gold,#d4a72c);transform:translateY(-2px)}
.lit-door img{width:100%;height:9.5rem;object-fit:cover;display:block;background:#11151f}
.lit-door span.t{display:grid;gap:.35rem;padding:1rem 1.1rem 1.2rem}
.lit-door b{font-family:var(--f-display,inherit);font-size:1.35rem;line-height:1.15}
.lit-door small{color:var(--muted);font-size:.92rem}
.lit-age{display:grid;gap:2rem;align-items:start}
@media (min-width:60rem){.lit-age{grid-template-columns:minmax(0,1.5fr) minmax(0,1fr)}.lit-age .lit-side{position:sticky;top:5.5rem}}
.lit-age .span{font-family:var(--f-mono);font-size:.8rem;color:var(--c);letter-spacing:.06em}
.lit-age h2{margin:.2rem 0 1rem}
.lit-side figure.photo{margin:0;grid-template-columns:minmax(0,1fr);min-width:0;max-width:100%}
.lit-side figure.photo img{width:auto;max-width:100% !important;height:auto;max-height:34rem;margin:0 auto;border-radius:10px}
.lit-people{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1rem}
.lit-people a{display:inline-flex;align-items:center;gap:.5rem;padding:.3rem .8rem .3rem .3rem;border:1px solid var(--line);border-radius:999px;text-decoration:none;color:inherit;font-size:.92rem;background:var(--slate)}
.lit-people a:hover{border-color:var(--c)}
.lit-people .ava{width:2rem;height:2rem;border-radius:50%;overflow:hidden;background:#232a3d;display:grid;place-items:center;font-size:.75rem;flex:none}
.lit-people .ava img{width:100%;height:100%;object-fit:cover}
.lit-q{margin:1.6rem 0;padding:1rem 1.3rem;border-left:3px solid var(--c,#c8102e);background:var(--slate);border-radius:0 10px 10px 0}
.lit-q .cyq{font-family:var(--f-display,inherit);font-size:1.3rem;line-height:1.35;margin:0 0 .4rem;font-style:italic}
.lit-q .enq{margin:0 0 .4rem;color:var(--muted)}
.lit-q cite{font-family:var(--f-mono);font-size:.75rem;color:var(--muted);font-style:normal}
.cyng{background:var(--slate);border:1px solid var(--line);border-radius:12px;padding:1.4rem 1.5rem}
.cyng-line{font-family:var(--f-display,inherit);font-size:clamp(1.5rem,5vw,2.4rem);line-height:1.3;margin:1.2rem 0 .3rem;display:flex;flex-wrap:wrap;gap:.2rem 1.2rem}
.cyng-line b{color:var(--gold,#d4a72c);text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.cyng-line .bar{color:var(--muted)}
.cyng-key{font-family:var(--f-mono);font-size:.78rem;color:var(--muted)}
.bk-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,21rem),1fr));gap:1.2rem}
.bk{background:var(--slate);border:1px solid var(--line);border-top:3px solid var(--c);border-radius:12px;overflow:hidden;display:grid;align-content:start}
.bk figure.photo{margin:0}
.bk figure.photo img{width:100%;height:15rem;object-fit:cover;object-position:50% 20%;display:block;background:#0d1018}
.bk figure.photo figcaption{padding:.5rem 1.2rem 0;font-size:.78rem}
.bk .in{padding:1rem 1.2rem 1.3rem;display:grid;gap:.6rem}
.bk h3{font-size:1.45rem;line-height:1.15;margin:0}
.bk .alt{color:var(--muted);margin:-.3rem 0 0;font-style:italic}
.bk .meta{font-family:var(--f-mono);font-size:.75rem;color:var(--c);display:flex;flex-wrap:wrap;gap:.2rem 1rem}
.bk .meta span:last-child{color:var(--muted)}
.bk p{margin:0}
.bk .pic2 img{height:auto;max-height:9rem;object-fit:contain;background:#efe6d2}
.tri-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,22rem),1fr));gap:1rem;align-items:start}
details.tri{background:var(--slate);border:1px solid var(--line);border-radius:12px;padding:0;overflow:hidden}
details.tri[open]{border-color:var(--gold,#d4a72c)}
details.tri summary{list-style:none;cursor:pointer;padding:1.1rem 1.2rem;display:grid;gap:.3rem}
details.tri summary::-webkit-details-marker{display:none}
details.tri summary .n{font-family:var(--f-display,inherit);font-size:2.4rem;line-height:1;color:var(--gold,#d4a72c)}
details.tri summary h3{font-size:1.3rem;margin:0;line-height:1.2}
details.tri summary .en{color:var(--muted);margin:0}
details.tri summary .tap{font-family:var(--f-mono);font-size:.75rem;color:var(--c,#c8102e);margin-top:.3rem}
details.tri[open] summary .tap{display:none}
details.tri .body{padding:0 1.2rem 1.2rem;display:grid;gap:.7rem}
details.tri ol{margin:0;padding-left:1.4rem;display:grid;gap:.5rem}
details.tri ol li::marker{color:var(--gold,#d4a72c);font-weight:700}
details.tri .more{font-style:italic;margin:0}
details.tri .note{color:var(--muted);font-size:.95rem;margin:0;border-top:1px solid var(--line);padding-top:.7rem}
.tri-today{border:1px solid var(--gold,#d4a72c);border-radius:14px;padding:1.2rem;background:linear-gradient(135deg,rgba(212,167,44,.08),transparent)}
.tri-today .eyebrow{margin:0 0 .6rem}
"""


def lit_fig(pic, cls=""):
    """A picture with its full credit: a gallery id (stored on the site) or a Commons file tuple from src/literature.py."""
    if not pic:
        return ""
    if isinstance(pic, str):
        return photo_fig(None, cls, pic)
    f, by, lic, licu, cen, ccy, w, h = pic
    src_ = photo_url(f.replace(" ", "_") if f not in LOCAL_PHOTOS and f.replace(" ", "_") in LOCAL_PHOTOS else f)
    return (f'<figure class="photo {cls}"><img src="{src_}"{fig_extra(src_, cls, f) if SH.size(src_) else f' width="{w}" height="{h}"'} alt="{e(cen + "‖" + ccy)}" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()">'
            f'<figcaption>{bi(cen, ccy)} · {bi("Picture", "Llun")}: {e(by)}, <a href="{e(licu)}" target="_blank" rel="noopener license">{e(lic)}</a>, '
            f'<a href="{COMMONS}File:{_q(f, safe="")}" target="_blank" rel="noopener">Wikimedia Commons</a></figcaption></figure>')


def lit_prose(en, cy):
    """prose_bi(), but a quote written '> Welsh — English | source' shows the Welsh words with the English beneath."""
    def one(pars, lang):
        out, run = "", []
        for a in pars:
            if a.startswith("> "):
                q, _, c = a[2:].partition(" | ")
                cyq, _, enq = q.partition(" — ")
                out += prose(run)
                run = []
                out += (f'<blockquote class="lit-q"><p class="cyq" lang="cy">{e(cyq)}</p>' + (f'<p class="enq">{e(enq)}</p>' if enq else "")
                        + (f"<cite>{e(c)}</cite>" if c else "") + "</blockquote>")
            else:
                run.append(a)
        return f'<div class="prose l-{lang}" lang="{lang}">{out + prose(run)}</div>'
    return one(en, "en") + one(cy, "cy")


def lit_person_chip(slug):
    p = PERSON.get(slug)
    if not p:
        return ""
    ph = f"gallery/person-{slug}-s.webp" if ("person-" + slug) in GP.GALLERY else (photo_url(PH.PERSON_PHOTOS[slug][0], 240) if slug in PH.PERSON_PHOTOS else "")
    ini = e(p[3][0])
    img = f'<img src="{ph}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">' if ph else ""
    return f'<a href="person-{slug}.html"><span class="ava" aria-hidden="true">{ini}{img}</span>{bi(p[3], p[4])}</a>'


LIT_AGE_OF = {s: a for a in LT.AGES for s in a["people"] if s not in ("gruffudd-ap-cynan", "owain-gwynedd", "yr-arglwydd-rhys", "llywelyn-fawr", "llywelyn-ap-gruffudd", "owain-glyndwr")}


def see_links(slug):
    """Person pages that point to one another, and to a long read on the same story (src/constantine.py SEE, SEE_STORY)."""
    out = ""
    for o in CON.SEE.get(slug, []):
        p = next((x for x in D.PEOPLE if x[0] == o), None)
        if p:
            out += f'<a href="person-{o}.html">{bi(p[3], p[4])} →</a>'
    for sid in (CON.SEE_STORY.get(slug), TT.SEE_STORY.get(slug)):  # one line for each long read (src/constantine.py, src/treasures.py)
        if sid and sid in STORY:
            out += f'<a href="story-{sid}.html">{bi(STORY[sid]["en"], STORY[sid]["cy"])} →</a>'
    return out


def lit_link(slug):
    a = LIT_AGE_OF.get(slug)
    return f'<a href="literature.html#{a["id"]}">{bi("Welsh literature: " + a["en"], "Llenyddiaeth Gymraeg: " + a["cy"])} →</a>' if a else ""


def lit_door(d):
    href, en, cy, len_, lcy, gid = d
    return (f'<a class="lit-door rv" href="{href}"><img src="gallery/{gid}-s.webp" alt="" loading="lazy">'
            f'<span class="t"><b>{bi(en, cy)}</b><small>{bi(len_, lcy)}</small></span></a>')


def cynghanedd_box():
    def half(parts):
        return "".join(f"<b>{e(t)}</b>" if on else e(t) for t, on in parts)
    a, b = LT.CYNG_LINE
    return (f'<div class="cyng">{prose_bi(LT.CYNG_EN, LT.CYNG_CY)}'
            f'<p class="cyng-line" lang="cy"><span>{half(a)}</span><span class="bar" aria-hidden="true">|</span><span>{half(b)}</span></p>'
            f'<p class="cyng-key">b · r · dd · t · r &nbsp;=&nbsp; b · r · dd · t · r &nbsp;·&nbsp; R. Williams Parry, ‘Hedd Wyn’</p></div>')


def literature_page():
    jump = ('<nav class="chips l-jump" aria-label="Sections‖Adrannau">' + "".join(f'<a class="chip" href="#{a["id"]}">{bi(a["en"], a["cy"])}</a>' for a in LT.AGES)
            + '</nav>')
    ages = ""
    for a in LT.AGES:
        people = "".join(lit_person_chip(s) for s in a["people"])
        ages += (f'<section class="tight" id="{a["id"]}" data-era="{a["era"]}"><div class="wrap"><div class="lit-age"><div>'
                 f'<p class="span">{bi(a["span"], a["spanCy"])}</p><h2 class="sub-h">{bi(a["en"], a["cy"])}</h2>{lit_prose(a["pEn"], a["pCy"])}'
                 + (f'<p class="eyebrow" style="margin-top:1.4rem">{bi("Read more about them", "Darllen mwy amdanynt")}</p><div class="lit-people">{people}</div>' if people else "")
                 + f'</div><div class="lit-side">{lit_fig(a["pic"])}</div></div>'
                 + (f'<div style="margin-top:2.4rem" id="cynghanedd"><h3 class="sub-h">{bi("What is cynghanedd?", "Beth yw cynghanedd?")}</h3>{cynghanedd_box()}</div>' if a["id"] == "uchelwyr" else "")
                 + '</div></section>')
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="literature.html" aria-current="page">{bi("Literature", "Llenyddiaeth")}</a>', "book", "The literature of Wales, from c. 600 to today", "Llenyddiaeth Cymru, o tua 600 hyd heddiw", "Literature", "Llenyddiaeth",
                 "Fourteen hundred years of poetry and prose: the first poets of the Old North, the bards of the princes, Dafydd ap Gwilym, the Bible of 1588, the hymns and the chair poems of today.",
                 "Pedwar can mlynedd ar ddeg o farddoniaeth a rhyddiaith: beirdd cyntaf yr Hen Ogledd, beirdd y tywysogion, Dafydd ap Gwilym, Beibl 1588, yr emynau a cherddi’r gadair heddiw.", art="book", extra=jump)
            + f'<style>{LIT_CSS}</style>'
            + section(paras(LT.HUB_EN, LT.HUB_CY) + f'<div class="lit-doors">{"".join(lit_door(d) for d in LT.DOORS)}</div>', top=True)
            + ages
            + section(f'<div class="pager"><a class="btn" href="triads.html">{bi("The Welsh Triads", "Trioedd Ynys Prydain")} →</a><a class="btn" href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")} →</a><a class="btn solid" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "The literature of Wales", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("literature.html", "The literature of Wales · History of Wales",
                "Fourteen centuries of Welsh literature: Taliesin and Aneirin, the Poets of the Princes, Dafydd ap Gwilym and the cywyddwyr, cynghanedd, the 1588 Bible, the hymns and the Eisteddfod, in English and Cymraeg.",
                main, era="medieval", ld=ld, og_type="website", active="literature.html", track="page:literature")


def book_card(b, era):
    alt = b["cy"] if b["cy"] != b["en"] else ""
    where = bi(b["whereEn"], b["whereCy"]) if b["whereEn"] else ""
    link = (f'<p><a class="go" href="{b["link"][0]}">{bi(b["link"][1], b["link"][2])} →</a></p>' if b.get("link") else "")
    return (f'<article class="bk rv wl-card" id="{b["id"]}" data-era="{era}">{lit_fig(b["pic"])}<div class="in">'
            f'<p class="meta"><span>{bi(b["date"], b["dateCy"])}</span>{f"<span>{where}</span>" if where else ""}</p>'
            f'<h3><a class="wl-go" href="book-{b["id"]}.html">{bi(b["en"], b["cy"])}</a></h3>' + (f'<p class="alt l-en" lang="cy">{e(alt)}</p>' if alt else "")
            + f'<p>{bi(b["en_t"], b["cy_t"])}</p>{lit_fig(b.get("pic2"), "pic2")}'
            + f'{link}</div></article>')


def books_page():
    eras = BOOK_ERAS
    jump = '<nav class="chips l-jump" aria-label="Sections‖Adrannau">' + "".join(f'<a class="chip" href="#{g["id"]}">{bi(g["en"], g["cy"])}</a>' for g in LT.BOOK_GROUPS) + '</nav>'
    groups = "".join(f'<section class="tight" id="{g["id"]}"><div class="wrap"><h2 class="sub-h">{bi(g["en"], g["cy"])}</h2>'
                     f'<div class="bk-grid">{"".join(book_card(b, eras[g["id"]]) for b in g["books"])}</div></div></section>' for g in LT.BOOK_GROUPS)
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a>', "book", "c. 800–1807", "tua 800–1807",
                 "The old books of Wales", "Hen lyfrau Cymru",
                 "The Black Book of Carmarthen, the Books of Aneirin and Taliesin, the Red Book of Hergest, the White Book of Rhydderch, and the first printed books: the treasures that kept the memory of Wales alive.",
                 "Llyfr Du Caerfyrddin, Llyfrau Aneirin a Thaliesin, Llyfr Coch Hergest, Llyfr Gwyn Rhydderch, a’r llyfrau printiedig cyntaf: y trysorau a gadwodd gof Cymru’n fyw.", art="arches", extra=jump)
            + f'<style>{LIT_CSS}</style>'
            + section(paras(LT.BOOKS_INTRO_EN, LT.BOOKS_INTRO_CY) + f'<p class="lede">{bi(OB.INTRO_EN, OB.INTRO_CY)}</p>'
                      + f'<p class="l-links"><a class="btn solid" href="manuscripts.html">{bi("The great handwritten books of medieval Wales, oldest first", "Llyfrau mawr llawysgrif Cymru’r Oesoedd Canol, yr hynaf yn gyntaf")} →</a> '
                      + f'<a class="btn" href="story-writers.html">{bi("The writers who recorded early Wales", "Yr awduron a gofnododd Gymru gynnar")} →</a> '
                      + f'<a class="btn" href="story-bruts.html">{bi("The Bruts: the chronicles of Wales", "Y Brutiau: croniclau Cymru")} →</a> '
                      + f'<a class="btn" href="triads.html">{bi("The Welsh Triads", "Trioedd Ynys Prydain")} →</a> '
                      + f'<a class="btn" href="texts.html">{bi("The old Welsh texts and poems", "Yr hen destunau a cherddi Cymraeg")} →</a> '
                      + f'<a class="btn" href="library.html">{bi("The old books in full, Welsh and English", "Yr hen lyfrau yn llawn, Cymraeg a Saesneg")} →</a></p>', top=True)
            + groups
            + section(prose_bi(LT.WHERE_EN, LT.WHERE_CY) + f'<p class="l-links"><a class="btn" href="place-library.html">{bi("The National Library of Wales", "Llyfrgell Genedlaethol Cymru")} →</a> '
                      f'<a class="btn" href="https://www.library.wales" rel="noopener">{bi("See the manuscripts online", "Gweld y llawysgrifau ar-lein")} ↗</a></p>')
            + section(f'<div class="pager"><a class="btn" href="literature.html">← {bi("The literature of Wales", "Llenyddiaeth Cymru")}</a><a class="btn solid" href="triads.html">{bi("The Welsh Triads", "Trioedd Ynys Prydain")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "The old books of Wales", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("books.html", "The old books of Wales · History of Wales",
                "The old books of Wales, each with a page of its own: the Four Ancient Books (the Black Book of Carmarthen, the Book of Aneirin, the Book of Taliesin, the Red Book of Hergest), the White Book of Rhydderch, the Hendregadredd Manuscript, Brut y Tywysogion and the 1588 Bible.",
                main, era="medieval", ld=ld, og_type="website", active="literature.html", track="page:books")


LT.BOOK_GROUPS.insert(next(i for i, g in enumerate(LT.BOOK_GROUPS) if g["id"] == "great") + 1, OB.NEW_GROUP)  # three more treasures (src/oldbooks.py)
for _after, _b in OB.MSS._EARLY:  # more of the oldest manuscripts, each after the book named (src/manuscripts.py)
    _g = next(g for g in LT.BOOK_GROUPS if g["id"] == "earliest")
    _g["books"].insert(next(i for i, x in enumerate(_g["books"]) if x["id"] == _after) + 1, _b)
for _after, _grp in OB.MSS.GROUPS:  # the Latin books, lawbooks, stories and later books of medieval Wales
    LT.BOOK_GROUPS.insert(next(i for i, g in enumerate(LT.BOOK_GROUPS) if g["id"] == _after) + 1, _grp)
LT.DOORS.insert(next(i for i, d in enumerate(LT.DOORS) if d[0] == "books.html") + 1,
                ("manuscripts.html", "The medieval manuscripts of Wales", "Llawysgrifau canoloesol Cymru",
                 "The great handwritten books of medieval Wales, and where to read them online.", "Llyfrau mawr llawysgrif Cymru’r Oesoedd Canol, a ble i’w darllen ar-lein.", "trea-st-chad"))
BOOK_ERAS = {"earliest": "saints", "four": "medieval", "great": "medieval", "more": "medieval", "print": "tudor", **OB.MSS.ERAS}
for _g in LT.BOOK_GROUPS:   # each group oldest first, by the date on its card (Ifan, 19 November 2026)
    _g["books"] = BO.oldest_first(_g["books"], lambda b: b["date"])
ALL_BOOKS = [(b, g) for g in LT.BOOK_GROUPS for b in g["books"]]


def book_page(i):
    """One old book of Wales (src/oldbooks.py): its facts, its whole story, its pictures, its people and where to read more."""
    b, g = ALL_BOOKS[i]
    era = BOOK_ERAS[g["id"]]
    pg = OB.PAGES[b["id"]]
    prev_b = ALL_BOOKS[i - 1][0] if i > 0 else None
    next_b = ALL_BOOKS[i + 1][0] if i + 1 < len(ALL_BOOKS) else None
    crumbs = (f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a> / '
              f'<a href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")}</a>')
    first = lambda t: t.split(". ")[0].rstrip(".") + "."
    # the other language's title under the heading: Welsh on the English page, English on the Welsh page (review list 7, no. 149)
    alt = (f'<p class="byline"><span class="l-en" lang="cy">{e(b["cy"])}</span><span class="l-cy" lang="en">{e(b["en"])}</span></p>'
           if b["cy"] != b["en"] else "")
    where = f'<p class="byline"><span>{bi(g["en"], g["cy"])}</span>' + (f'<span>{bi(b["whereEn"], b["whereCy"])}</span>' if b["whereEn"] else "") + '</p>'
    links = [(f'{u}', a, c) for u, a, c in pg.get("links", [])]
    if b.get("link") and b["link"][0] not in {u for u, _, _ in links}:
        links.insert(0, b["link"])
    btns = " ".join(f'<a class="btn" href="{u}">{bi(a, c)} →</a>' for u, a, c in links)
    hub = OB.MSS.HUB.get(b["id"])
    if hub and hub[3]:  # see the manuscript itself, on its library's website (src/manuscripts.py HUB)
        btns = (f'<a class="btn solid" href="{e(hub[3])}" target="_blank" rel="noopener">'
                + (bi("See every page online", "Gweld pob tudalen ar-lein") if hub[4] == "pages" else bi(*OB.MSS.REC_LABEL[b["id"]]) if b["id"] in OB.MSS.REC_LABEL else bi("The library’s record of it", "Cofnod y llyfrgell ohono"))
                + ' ↗</a> ' + btns)
    # straight to this book's own entry in the directory, and the whole list too (review list 7, no. 150)
    btns += (f' <a class="btn" href="manuscripts.html#ms-{b["id"]}">{bi("This manuscript in the list of all", "Y llawysgrif hon yn y rhestr gyfan")} →</a>'
             f' <a class="btn" href="manuscripts.html">{bi("Every medieval Welsh manuscript", "Pob llawysgrif Gymraeg ganoloesol")} →</a>') if b["id"] in OB.MSS.HUB else ""
    btns = LIB.read_btn(f'book-{b["id"]}.html') + btns   # the book printed in full (src/library.py)
    _wp = next((g for g in WT.POEMS if g["book"] == f'book-{b["id"]}'), None)
    if _wp:  # every poem in this book, named one by one (src/welshtexts_poems.py)
        btns = f'<a class="btn solid" href="texts.html#poems-{_wp["id"]}">{bi("Every poem in this book", "Pob cerdd yn y llyfr hwn")} →</a> ' + btns
    body = (f'<section class="article"><div class="wrap narrow">{where}{alt}'
            f'{prose_bi(pg["pEn"], pg["pCy"], "story prose", figs=OB.FIGS)}{lit_fig(b.get("pic2"), "lr-fig")}'
            f'<p class="l-links">{btns}</p></div></section>')
    ppl = "".join(lit_person_chip(s) for s in pg.get("people", []))
    who = section(f'<div class="ar-circle"><div class="ppl">{ppl}</div></div>', "People of the book", "Pobl y llyfr") if ppl else ""
    pager = ((f'<a class="btn" href="book-{prev_b["id"]}.html">← {bi(prev_b["en"], prev_b["cy"])}</a>' if prev_b else f'<a class="btn" href="books.html">← {bi("The old books of Wales", "Hen lyfrau Cymru")}</a>')
             + (f'<a class="btn solid" href="book-{next_b["id"]}.html">{bi(next_b["en"], next_b["cy"])} →</a>' if next_b else f'<a class="btn solid" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a>'))
    main = (hero(era, crumbs, "book", b["date"], b["dateCy"], b["en"], b["cy"] if b["cy"] != b["en"] else b["en"], first(b["en_t"]), first(b["cy_t"]), art="book")
            + body + who + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": b["en"], "description": first(b["en_t"]), "inLanguage": ["en", "cy"],
          "about": {"@type": "Book", "name": b["en"], "alternateName": b["cy"]}, "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page(f'book-{b["id"]}.html', f'{b["en"]} · The old books of Wales · History of Wales', first(b["en_t"]), main, era=era, ld=ld, active="literature.html", track=f'book:{b["id"]}')



# ---------- the old Welsh texts (src/welshtexts.py): texts.html, every early Welsh text named and linked, and a page for each one that had none ----------
WT_CSS = """
.wt-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,16.5rem),1fr));gap:.7rem;margin:1rem 0 0}
.wt-item{display:grid;grid-template-columns:3.6rem 1fr;gap:.75rem;align-items:center;padding:.55rem;border:1px solid var(--line);border-radius:var(--r);background:var(--card);text-decoration:none;color:inherit}
.wt-item:hover b{text-decoration:underline}
.wt-item .th{width:3.6rem;height:3.6rem;border-radius:calc(var(--r) * .6);overflow:hidden;background:var(--line)}
.wt-item .th img{width:100%;height:100%;object-fit:cover;display:block}
.wt-item b{display:block;font-family:var(--f-display);font-weight:600;font-size:1.02rem;line-height:1.25}
.wt-item small{display:block;color:var(--muted);font-style:italic;font-size:.88rem;margin-top:.1rem}
.wt-intro{max-width:46rem;margin:.2rem 0 0;color:var(--muted)}
.wt-sub{margin:2.2rem 0 0;font-size:1.35rem}
.wt-poems{columns:2 20rem;column-gap:2.4rem;margin:1rem 0 0;padding-left:1.6rem}
.wt-poems li{break-inside:avoid;margin:0 0 .45rem;padding-left:.2rem}
.wt-poems li b{font-weight:600}
.wt-poems li .tr{color:var(--muted)}
.wt-book{margin:2.2rem 0 0}.wt-book:first-of-type{margin-top:1rem}
.wt-book h3{font-family:var(--f-display);font-size:1.35rem;margin:0 0 .2rem}
.wt-stats{display:flex;flex-wrap:wrap;gap:.6rem 2rem;margin:1.2rem 0 0;padding:0;list-style:none}
.wt-stats li{font-family:var(--f-mono);font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.wt-stats b{display:block;font-family:var(--f-display);font-size:2.2rem;line-height:1.1;color:var(--gold);letter-spacing:0;text-transform:none}
"""
style += WT_CSS


def wt_href(page_):
    """'text-x#part' or 'book-y' -> 'text-x.html#part'."""
    p, _, frag = page_.partition("#")
    return f"{p}.html" + (f"#{frag}" if frag else "")


def wt_group_of(tid):
    return next((g for g in WT.GROUPS if any(it[2].split("#")[0] == f"text-{tid}" for it in g["items"])), None)


def wt_item(en, cy, page_, era):
    pic = card_pic(wt_href(page_)) or (PX._parse(PX.ERA[era])["small"], "50% 50%")
    alt = f'<small class="l-en" lang="cy">{e(cy)}</small><small class="l-cy" lang="en">{e(en)}</small>' if en != cy else ""
    return (f'<a class="wt-item rv" href="{wt_href(page_)}"><span class="th"><img src="{pic[0]}" alt="" loading="lazy" decoding="async" '
            f'referrerpolicy="no-referrer" style="object-position:{pic[1]}" onerror="this.remove()"></span>'
            f'<span><b>{bi(en, cy)}</b>{alt}</span></a>')


def texts_page():
    def grp(g):
        return (
        f'<section class="tight" id="{g["id"]}" data-era="{g["era"]}"><div class="wrap"><h2 class="sub-h">{bi(g["en"], g["cy"])}</h2>'
        + (f'<p class="wt-intro">{bi(g["introEn"], g["introCy"])}</p>' if g.get("introEn") else "")
        + ("".join(f'<h3 class="sub-h wt-sub" id="{sg["id"]}">{bi(sg["en"], sg["cy"])}</h3><p class="wt-intro">{bi(sg["introEn"], sg["introCy"])}</p>'
                   f'<div class="wt-grid">{"".join(wt_item(en, cy, p, sg["era"]) for en, cy, p in sg["items"])}</div>' for sg in g["subs"]) if g.get("subs")
           else f'<div class="wt-grid">{"".join(wt_item(en, cy, p, g["era"]) for en, cy, p in g["items"])}</div>')
        + '</div></section>')
    main_groups = [g for g in WT.GROUPS if not g.get("subs")]
    later_groups = [g for g in WT.GROUPS if g.get("subs")]  # the stories written down after 1600 come last, after the old books
    groups_ = "".join(grp(g) for g in main_groups)
    later_ = "".join(grp(g) for g in later_groups)

    def poem(en, cy, p):
        t = f'<b lang="cy">{e(cy)}</b>'
        if p:
            t = f'<a href="{wt_href(p)}">{t}</a>'
        return f'<li>{t}<span class="tr l-en" lang="en"> · {e(en)}</span></li>'
    books = "".join(
        f'<div class="wt-book" id="poems-{g["id"]}"><h3><a href="{wt_href(g["book"])}">{bi(g["en"], g["cy"])}</a></h3>'
        f'<p class="wt-intro">{bi(g["introEn"], g["introCy"])}</p><ol class="wt-poems">{"".join(poem(*it) for it in g["items"])}</ol></div>'
        for g in WT.POEMS)
    n_items = len({it[2] + it[0] for g in WT.GROUPS for it in g["items"]})
    n_poems = sum(len(g["items"]) for g in WT.POEMS)
    stats = (f'<ul class="wt-stats"><li><b>{n_items}</b>{bi("texts named", "testun wedi’u henwi")}</li>'
             f'<li><b>{n_poems}</b>{bi("single poems and parts of the old books", "cerdd unigol a rhan o’r hen lyfrau")}</li>'
             f'<li><b>{len(WT.TEXTS)}</b>{bi("new pages", "tudalen newydd")}</li></ul>')
    jump = ('<nav class="chips l-jump" aria-label="Sections‖Adrannau">' + "".join(f'<a class="chip" href="#{g["id"]}">{bi(g["en"], g["cy"])}</a>' for g in main_groups)
            + f'<a class="chip" href="#every-poem">{bi("Every poem of the old books", "Pob cerdd o’r hen lyfrau")}</a>'
            + "".join(f'<a class="chip" href="#{g["id"]}">{bi(g["en"], g["cy"])}</a>' for g in later_groups) + '</nav>')
    intro_en = ["Here are the early Welsh texts gathered on this site so far: the oldest words written in Welsh, the poems of the first poets, the great books that kept them, the stories, the triads, the histories, the laws and the letters of the princes. Each one opens its own page, or the page that tells its story. I began from Mary Jones’s index of 139 Welsh texts, and more are being added: the poets of the princes, the cywyddwyr, the lives of the saints and the law books.",
                "Further down, every single poem in the Book of Aneirin, the Book of Taliesin, the Black Book of Carmarthen and the Red Book of Hergest is named one by one, in the order the modern editions print them, with every other text in the Red Book."]
    intro_cy = ["Dyma’r testunau Cymraeg cynnar a gasglwyd ar y wefan hon hyd yma: y geiriau hynaf a ysgrifennwyd yn Gymraeg, cerddi’r beirdd cyntaf, y llyfrau mawr a’u cadwodd, y chwedlau, y trioedd, yr hanesion, y cyfreithiau a llythyrau’r tywysogion. Mae pob un yn agor ei dudalen ei hun, neu’r dudalen sy’n adrodd ei hanes. Dechreuais o fynegai Mary Jones o 139 o destunau Cymraeg, ac mae rhagor yn cael eu hychwanegu: Beirdd y Tywysogion, y cywyddwyr, bucheddau’r saint a’r llyfrau cyfraith.",
                "Yn is i lawr, enwir pob cerdd unigol yn Llyfr Aneirin, Llyfr Taliesin, Llyfr Du Caerfyrddin a Llyfr Coch Hergest fesul un, yn y drefn y mae’r golygiadau modern yn eu hargraffu, gyda phob testun arall yn y Llyfr Coch."]
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a>', "book", "c. 600–1600", "tua 600–1600",
                 "The old Welsh texts", "Yr hen destunau Cymraeg",
                 "Early Welsh poems, stories, chronicles, laws and letters, each with a page: from the Juvencus englynion and the Gododdin to the chronicles of the Tudor age, with the stories written down after 1600 in a section of their own.",
                 "Cerddi, chwedlau, croniclau, cyfreithiau a llythyrau Cymraeg cynnar, pob un â thudalen: o englynion y Juvencus a’r Gododdin i groniclau oes y Tuduriaid, gyda’r straeon a ysgrifennwyd ar ôl 1600 mewn adran eu hunain.", art="book", extra=jump)
            + section(paras(intro_en, intro_cy) + stats
                      + f'<p class="l-links"><a class="btn solid" href="library.html">{bi("The old books in full, the Welsh beside the English", "Yr hen lyfrau yn llawn, y Gymraeg wrth ochr y Saesneg")} →</a> '
                      + f'<a class="btn" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a> '
                      + f'<a class="btn" href="manuscripts.html">{bi("Every medieval Welsh manuscript", "Pob llawysgrif Gymraeg ganoloesol")} →</a> '
                      + f'<a class="btn" href="literature.html">{bi("The literature of Wales", "Llenyddiaeth Cymru")} →</a></p>', top=True)
            + groups_
            + f'<section class="tight" id="every-poem"><div class="wrap"><h2 class="sub-h">{bi("Every poem of the old books", "Pob cerdd o’r hen lyfrau")}</h2>'
            + f'<p class="wt-intro">{bi("The titles in Welsh are the ones the poems are known by; the English beside them is my own. A title in a link opens the page that tells of the poem.", "Y teitlau Cymraeg yw’r rhai y mae’r cerddi’n cael eu hadnabod wrthynt. Mae teitl sy’n ddolen yn agor y dudalen sy’n sôn am y gerdd.")}</p>'
            + books + '</div></section>'
            + later_
            + section(f'<div class="pager"><a class="btn" href="literature.html">← {bi("The literature of Wales", "Llenyddiaeth Cymru")}</a><a class="btn solid" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "The old Welsh texts", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("texts.html", "The old Welsh texts · History of Wales",
                "The early Welsh texts in one place: the oldest Welsh writing, the poems of Aneirin, Taliesin, Myrddin and Llywarch Hen named one by one, the Mabinogion and the other stories, the triads, the histories, the laws and the letters of the princes.",
                main, era="medieval", ld=ld, og_type="website", active="literature.html", track="page:texts")


WT_FULL_TOP = []   # old-text pages with a "Read it in full" button at the top (counted for the report)


_NUM_EN = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}
_NUM_CY_CERDD = {2: "y ddwy gerdd", 3: "y tair cerdd", 4: "y pedair cerdd", 5: "y pum cerdd", 6: "y chwe cherdd", 7: "y saith cerdd", 8: "yr wyth cerdd",
                 9: "y naw cerdd", 10: "y deg cerdd", 11: "yr un gerdd ar ddeg", 12: "y deuddeg cerdd"}


def text_page(i):
    """One old Welsh text that had no page (src/welshtexts_a.py, _b.py, _c.py): its story, its words, its people."""
    t = WT.TEXTS[i]
    pg = WT.PAGES[t["id"]]
    era = t["era"]
    g = wt_group_of(t["id"])
    prev_t = WT.TEXTS[i - 1] if i > 0 else None
    next_t = WT.TEXTS[i + 1] if i + 1 < len(WT.TEXTS) else None
    crumbs = (f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a> / '
              f'<a href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")}</a>')
    alt = (f'<p class="byline"><span class="l-en" lang="cy">{e(t["cy"])}</span><span class="l-cy" lang="en">{e(t["en"])}</span></p>'
           if t["cy"] != t["en"] else "")   # no. 149: the other language's title
    where = (f'<p class="byline"><span>{bi("Kept in", "Fe’i cedwir yn")}: {bi(*t["kept"])}</span>'
             + (f'<span><a href="texts.html#{g["id"]}">{bi(g["en"], g["cy"])}</a></span>' if g and g["en"] != t["en"] else "") + '</p>')
    ids = list(pg.get("hids", []))
    btns = " ".join(f'<a class="btn" href="{u}">{bi(a, c)} →</a>' for u, a, c in pg.get("links", []))
    btns += f' <a class="btn solid" href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")} →</a>'
    p_en, p_cy = prose(pg["pEn"], figs=WT.FIGS, hids=ids), prose(pg["pCy"], figs=WT.FIGS, hids=ids, cy=True)
    # "Read the poem in full" near the top (Ifan, 18 Nov 2026): to the whole text further down this page, else to the library
    full_top = ""
    if '<figure class="pb pf">' in p_en:
        i0 = p_en.index('<figure class="pb pf">')
        is_poem = "The whole text" not in p_en[i0:i0 + 600]
        p_en = p_en.replace('<figure class="pb pf">', '<figure class="pb pf" id="in-full">', 1)
        p_cy = p_cy.replace('<figure class="pb pf">', '<figure class="pb pf" id="yn-llawn">', 1)
        lab = ("Read the poem in full", "Darllen y gerdd yn llawn") if is_poem else ("Read it in full", "Darllen y testun yn llawn")
        n_poems = p_en.count('<figure class="pb pf"')   # a page with several whole poems says how many (outside recheck, 10 Dec 2026)
        if is_poem and n_poems > 1:
            lab = (f"Read the {_NUM_EN.get(n_poems, str(n_poems))} poems in full",
                   f"Darllen {_NUM_CY_CERDD.get(n_poems, 'y cerddi')} yn llawn")
        lab = WT._WF.BUTTON.get(t["id"], lab)   # a page that prints only some of the poems says so (audit, 11 Dec 2026)
        full_top = (f'<a class="btn solid l-en" lang="en" href="#in-full">{e(lab[0])} ↓</a>'
                    f'<a class="btn solid l-cy" lang="cy" href="#yn-llawn">{e(lab[1])} ↓</a>')
    ref = LIB.full_ref(f'text-{t["id"]}.html')   # the text printed in full in the library (src/library.py)
    if ref:
        lab = ("Read the poem in full in the library", "Darllen y gerdd yn llawn yn y llyfrgell") if ref[1] else ("Read it in full in the library", "Darllen y testun yn llawn yn y llyfrgell")
        if not full_top:
            lab = (lab[0].replace(" in the library", ""), lab[1].replace(" yn y llyfrgell", ""))
        full_top += f' <a class="btn{"" if full_top else " solid"}" href="{ref[0]}">{bi(*lab)} →</a>'
    if full_top:
        WT_FULL_TOP.append(t["id"])
        full_top = f'<p class="l-links wt-full">{full_top}</p>'
    body = (f'<section class="article"><div class="wrap narrow">{where}{alt}{full_top}'
            f'<div class="story prose l-en" lang="en">{p_en}</div>'
            f'<div class="story prose l-cy" lang="cy">{p_cy}</div>'
            f'<p class="l-links">{btns}</p></div></section>')
    ppl = "".join(lit_person_chip(s) for s in pg.get("people", []))
    who = section(f'<div class="ar-circle"><div class="ppl">{ppl}</div></div>', "People of the text", "Pobl y testun") if ppl else ""
    pager = ((f'<a class="btn" href="text-{prev_t["id"]}.html">← {bi(prev_t["en"], prev_t["cy"])}</a>' if prev_t else f'<a class="btn" href="texts.html">← {bi("The old Welsh texts", "Yr hen destunau Cymraeg")}</a>')
             + (f'<a class="btn solid" href="text-{next_t["id"]}.html">{bi(next_t["en"], next_t["cy"])} →</a>' if next_t else f'<a class="btn solid" href="texts.html">{bi("The old Welsh texts", "Yr hen destunau Cymraeg")} →</a>'))
    main = (hero(era, crumbs, "book", t["date"], t["dateCy"], t["en"], t["cy"], t["sumEn"], t["sumCy"], art="book")
            + body + who + section(f'<div class="pager">{pager}</div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t["en"], "description": t["sumEn"], "inLanguage": ["en", "cy"],
          "about": {"@type": "CreativeWork", "name": t["en"], "alternateName": t["cy"]}, "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page(f'text-{t["id"]}.html', f'{t["en"]} · The old Welsh texts · History of Wales', t["sumEn"], main, era=era, ld=ld, active="literature.html", track=f'text:{t["id"]}')


MS_CSS = """
.ms-stats{display:flex;flex-wrap:wrap;gap:.6rem 2rem;margin:1.4rem 0 0;padding:0;list-style:none}
.ms-stats li{font-family:var(--f-mono);font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.ms-stats b{display:block;font-family:var(--f-display);font-size:2.2rem;line-height:1.1;color:var(--gold);letter-spacing:0;text-transform:none}
.ms-list{list-style:none;margin:0;padding:0;display:grid;gap:.7rem}
.ms-row{position:relative;display:grid;grid-template-columns:5.5rem 1fr auto;gap:1rem;align-items:center;padding:.8rem;border:1px solid var(--line);border-radius:var(--r);background:var(--card)}
.ms-row .th{width:5.5rem;height:5.5rem;border-radius:calc(var(--r) * .6);overflow:hidden;background:var(--line)}
.ms-row .th img{width:100%;height:100%;object-fit:cover;display:block}
.ms-row>div{grid-column:2;min-width:0}
.ms-row h3{font-family:var(--f-display);font-size:1.2rem;line-height:1.25;margin:.15rem 0 .1rem}
.ms-row h3 a{text-decoration:none;color:inherit}.ms-row:hover h3 a{text-decoration:underline}
.ms-row .meta{font-family:var(--f-mono);font-size:.74rem;letter-spacing:.05em;text-transform:uppercase;color:var(--muted);margin:0}
.ms-row .alt{font-style:italic;color:var(--muted);margin:0;font-size:.95rem}
.ms-row .shelf{margin:.25rem 0 0;font-size:.92rem}
.ms-row .on{white-space:nowrap;font-size:.85rem}
.ms-row .on.none{color:var(--muted);font-family:var(--f-mono);font-size:.72rem;text-transform:uppercase;letter-spacing:.05em}
@media (max-width:640px){.ms-row{grid-template-columns:4.2rem minmax(0,1fr)}.ms-row .th{width:4.2rem;height:4.2rem}.ms-row .on{grid-column:2;justify-self:start;white-space:normal}}
.ms-libs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1rem}
.ms-lib{border:1px solid var(--line);border-radius:var(--r);padding:1rem 1.1rem;background:var(--card)}
.ms-lib h3{font-family:var(--f-display);font-size:1.15rem;margin:0 0 .1rem}
.ms-lib .n{font-family:var(--f-mono);font-size:.74rem;text-transform:uppercase;letter-spacing:.05em;color:var(--muted);margin:0 0 .5rem}
.ms-lib ul{margin:0;padding-left:1.1rem}.ms-lib li{margin:.15rem 0}
"""


def ms_thumb(pic):
    if not pic:
        return ""
    src_ = f"gallery/{pic}-s.webp" if isinstance(pic, str) else photo_url(pic[0].replace(" ", "_") if pic[0] not in LOCAL_PHOTOS and pic[0].replace(" ", "_") in LOCAL_PHOTOS else pic[0], 240)
    return f'<span class="th"><img src="{src_}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()"></span>'


def ms_thumb_page(path):
    """The picture of the book's own page for a row that has none of its own, or an empty frame, so the row keeps its shape."""
    ref = PX.for_page(path)
    if not ref:
        return '<span class="th" aria-hidden="true"></span>'
    p = PX._parse(ref)
    return (f'<span class="th"><img src="{p["small"]}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer" '
            f'style="object-position:{p["pos"]}" onerror="this.remove()"></span>')


def manuscripts_page():
    """manuscripts.html: every medieval Welsh manuscript on the site, oldest first, with where it is kept and where to see it online (src/manuscripts.py)."""
    M = OB.MSS
    by_id = {b["id"]: (b, g) for b, g in ALL_BOOKS}
    libs = {k: (en, cy, ten, tcy) for k, en, cy, ten, tcy in M.LIBS}
    rows = sorted(((v[0], k, v) for k, v in M.HUB.items() if k in by_id), key=lambda r: r[0])
    online = sum(1 for _, _, v in rows if v[3])
    pages_n = sum(1 for _, _, v in rows if v[4] == "pages")
    used_libs = [k for k in libs if k != "lost" and any(k in v[1] for _, _, v in rows)]

    def row(k, v):
        b, g = by_id[k]
        lib = " · ".join(bi(libs[x][0], libs[x][1]) + (f", {bi(libs[x][2], libs[x][3])}" if libs[x][2] else "") for x in v[1])
        shelf = bi(v[2], v[2].replace("burnt in the early 1800s", "llosgwyd yn nechrau’r 1800au")) if v[2] else ""
        alt = f'<p class="alt l-en" lang="cy">{e(b["cy"])}</p>' if b["cy"] != b["en"] else ""
        on = (f'<a class="on btn" href="{e(v[3])}" target="_blank" rel="noopener">'
              + (bi("Every page online", "Pob tudalen ar-lein") if v[4] == "pages" else bi(*M.REC_LABEL[k]) if k in M.REC_LABEL else bi("Library record", "Cofnod y llyfrgell")) + ' ↗</a>') if v[3] else ""
        th = ms_thumb(b["pic"]) or ms_thumb_page(f"book-{k}.html")   # every row keeps its picture column (Ifan, 16 November 2026)
        return (f'<li class="ms-row wl-card" id="ms-{k}">{th}<div><p class="meta">{bi(b["date"], b["dateCy"])}</p>'
                f'<h3><a class="wl-go" href="book-{k}.html">{bi(b["en"], b["cy"])}</a></h3>{alt}'
                f'<p class="shelf">{lib}{" · " + shelf if shelf else ""}</p></div>{on}</li>')

    secs, chips = "", ""
    for ck, cen, ccy, lo, hi in M.CENTURIES:
        mine = [(k, v) for y, k, v in rows if lo <= y <= hi]
        if not mine:
            continue
        chips += f'<a class="chip" href="#{ck}">{bi(cen, ccy)}</a>'
        secs += (f'<section class="tight" id="{ck}"><div class="wrap"><h2 class="sub-h">{bi(cen, ccy)}</h2>'
                 f'<ol class="ms-list">{"".join(row(k, v) for k, v in mine)}</ol></div></section>')
    jump = f'<nav class="chips l-jump" aria-label="Centuries‖Canrifoedd">{chips}<a class="chip" href="#libraries">{bi("Where they are kept", "Ble y’u cedwir")}</a></nav>'
    stats = (f'<ul class="ms-stats"><li><b>{len(rows)}</b>{bi("manuscripts", "llawysgrif")}</li>'
             f'<li><b>{pages_n}</b>{bi("to read page by page online", "i’w darllen dudalen wrth dudalen ar-lein")}</li>'
             f'<li><b>{len(used_libs)}</b>{bi("libraries keep them", "llyfrgell yn eu cadw")}</li>'
             f'<li><b>{rows[-1][2][0] - rows[0][2][0]:.0f}</b>{bi("years from first to last", "mlynedd o’r cyntaf i’r olaf")}</li></ul>')
    lib_cards = ""
    for lk in used_libs + ["lost"]:
        mine = [k for _, k, v in rows if lk in v[1]]
        if not mine:
            continue
        en, cy, ten, tcy = libs[lk]
        n = len(mine)
        lib_cards += (f'<div class="ms-lib"><h3>{bi(en, cy)}</h3><p class="n">{bi(ten, tcy) + " · " if ten else ""}{n} {bi("manuscript" if n == 1 else "manuscripts", "llawysgrif")}</p><ul>'
                      + "".join(f'<li><a href="book-{k}.html">{bi(by_id[k][0]["en"], by_id[k][0]["cy"])}</a></li>' for k in mine) + "</ul></div>")
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a> / <a href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")}</a>',
                 "book", "c. 750–1500", "tua 750–1500", "The medieval manuscripts of Wales", "Llawysgrifau canoloesol Cymru",
                 "The great handwritten books of medieval Wales, oldest first: when each was written, where it is kept today, and where you can turn its pages yourself.",
                 "Llyfrau mawr llawysgrif Cymru’r Oesoedd Canol, yr hynaf yn gyntaf: pryd yr ysgrifennwyd pob un, ble y’i cedwir heddiw, a ble y gallwch droi ei dudalennau eich hun.", art="book", extra=jump)
            + f'<style>{LIT_CSS}{MS_CSS}</style>'
            + section(prose_bi(M.HUB_INTRO_EN, M.HUB_INTRO_CY) + stats, top=True)
            + secs
            + f'<section class="tight" id="libraries"><div class="wrap"><h2 class="sub-h">{bi("Where they are kept", "Ble y’u cedwir")}</h2><div class="ms-libs">{lib_cards}</div></div></section>'
            + section(prose_bi(M.HUB_READ_EN, M.HUB_READ_CY) + f'<p class="l-links"><a class="btn" href="place-library.html">{bi("The National Library of Wales", "Llyfrgell Genedlaethol Cymru")} →</a> '
                      f'<a class="btn" href="story-writers.html">{bi("The writers who recorded early Wales", "Yr awduron a gofnododd Gymru gynnar")} →</a> '
                      f'<a class="btn" href="laws.html">{bi("The Laws of Hywel Dda", "Cyfraith Hywel Dda")} →</a> '
                      f'<a class="btn" href="story-peniarth-28-and-the-four-ancient-books.html">{bi("Peniarth 28 and the Four Ancient Books of Wales", "Peniarth 28 a Phedwar Llyfr Hynafol Cymru")} →</a></p>')
            + section(f'<div class="pager"><a class="btn" href="literature.html">← {bi("The literature of Wales", "Llenyddiaeth Cymru")}</a><a class="btn solid" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "headline": "The medieval manuscripts of Wales", "inLanguage": ["en", "cy"],
          "hasPart": [{"@type": "Book", "name": by_id[k][0]["en"], "url": f"{BASE_URL}book-{k}.html"} for _, k, _ in rows],
          "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("manuscripts.html", "The medieval manuscripts of Wales · History of Wales",
                f"The great handwritten books of medieval Wales, oldest first: the Lichfield Gospels, the Juvencus, the Black Book of Carmarthen, the lawbooks, the Red and White Books, the Llanbeblig Hours and more, with where each is kept and where to read it free online.",
                main, era="medieval", ld=ld, og_type="website", active="literature.html", track="page:manuscripts")


def triad_card(t, k):
    items = "".join(f"<li>{bi(en, cy)}</li>" for en, cy in t["three"])
    more = f'<p class="more">{bi(*t["more"])}</p>' if t.get("more") else ""
    note = f'<p class="note">{bi(*t["note"])}</p>' if t.get("note") else ""
    return (f'<details class="tri" id="tri-{k}"><summary><span class="n" aria-hidden="true">III</span><h3 lang="cy">{e(t["cy"])}</h3>'
            f'<p class="en l-en" lang="en">{e(t["en"])}</p><span class="tap">{bi("Can you name the three? Tap to see", "Allwch chi enwi’r tri? Tapiwch i weld")}</span></summary>'
            f'<div class="body"><ol>{items}</ol>{more}{note}</div></details>')


def triads_page():
    k, groups = 0, ""
    for g in LT.TRIAD_GROUPS:
        cards = ""
        for t in g["triads"]:
            cards += triad_card(t, k)
            k += 1
        groups += f'<section class="tight"><div class="wrap"><h2 class="sub-h">{bi(g["en"], g["cy"])}</h2><div class="tri-grid">{cards}</div></div></section>'
    today = (f'<div class="tri-today no-print" id="tri-today" hidden><p class="eyebrow">{bi("Triad of the day", "Triawd y dydd")}</p><div class="tri-slot"></div></div>')
    js = ("<script>(function(){var c=document.querySelectorAll('details.tri');var box=document.getElementById('tri-today');if(!c.length||!box)return;"
          "var d=new Date(),n=Math.round((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())-Date.UTC(d.getFullYear(),0,0))/864e5);var t=c[n%c.length].cloneNode(true);t.removeAttribute('id');t.open=false;"
          "box.querySelector('.tri-slot').appendChild(t);box.hidden=false;})();</script>")
    main = (hero("saints", f'<a href="index.html">{SITE}</a> / <a href="literature.html">{bi("Literature", "Llenyddiaeth")}</a>', "book", "Trioedd Ynys Prydain", "Trioedd Ynys Prydain",
                 "The Welsh Triads", "Trioedd Ynys Prydain",
                 "The memory of a nation in threes: kings, heroes, war bands, horses and the secrets of the Island of Britain, kept by the bards for a thousand years.",
                 "Cof cenedl fesul tri: brenhinoedd, arwyr, gosgorddion, meirch a chyfrinachau Ynys Prydain, a gadwyd gan y beirdd am fil o flynyddoedd.", art="gorsedd")
            + f'<style>{LIT_CSS}</style>'
            + section(f'<div class="lit-age"><div>{prose_bi(LT.TRIADS_INTRO_EN, LT.TRIADS_INTRO_CY)}</div><div class="lit-side">{today}{lit_fig("trea-red-book")}</div></div>', top=True)
            + groups
            + section(f'<div class="lit-age"><div>{prose_bi(LT.TRIADS_MORE_EN, LT.TRIADS_MORE_CY)}<p class="l-links"><a class="btn" href="laws.html#inside">{bi("The Laws of Hywel Dda", "Cyfraith Hywel Dda")} →</a> <a class="btn" href="story-iolo.html">{bi("Iolo Morganwg", "Iolo Morganwg")} →</a> <a class="btn" href="story-bruts.html">{bi("The Bruts: the chronicles of Wales", "Y Brutiau: croniclau Cymru")} →</a> <a class="btn" href="story-writers.html">{bi("The writers who recorded early Wales", "Yr awduron a gofnododd Gymru gynnar")} →</a> <a class="btn" href="books.html">{bi("The old books of Wales", "Hen lyfrau Cymru")} →</a></p></div>'
                      f'<div class="lit-side">{lit_fig(LT.WHITE_BOOK_PAGE)}</div></div>')
            + section(f'<div class="pager"><a class="btn" href="literature.html">← {bi("The literature of Wales", "Llenyddiaeth Cymru")}</a><a class="btn solid" href="mabinogion.html">{bi("The Mabinogion", "Y Mabinogion")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "The Welsh Triads (Trioedd Ynys Prydain)", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("triads.html", "The Welsh Triads · History of Wales",
                "Trioedd Ynys Prydain, the Welsh Triads: the Three Generous Men, the Three Faithful War Bands, the Three Fortunate Concealments, Arthur’s court, the legal triads and Iolo Morganwg’s triads, in English and Cymraeg.",
                main, era="saints", ld=ld, og_type="website", active="literature.html", track="page:triads", extra=js)


# The four lawbooks on the Laws page -> their 10+ minute page; the others wait for theirs (notes/archive/cards-to-ten.md).
LAW_BOOK_PAGES = {"Llyfr Iorwerth": "text-llyfr-iorwerth.html", "Llyfr Cyfnerth": "text-llyfr-cyfnerth.html",
                  "Llyfr Blegywryd": "text-llyfr-blegywryd.html", "Y llyfrau Lladin": "story-latin-lawbooks.html"}
# Symbols cards -> their 10+ minute page (Ifan, 1 Dec 2026: every card clickable, to a 10-minute page).
SYMBOL_PAGES = {"dragon": "legend-dragons.html", "anthem": "event-hen-wlad-fy-nhadau.html", "eisteddfod": "story-eisteddfod.html",
                "dwynwen": "legend-dwynwen.html", "leek": "story-the-leek.html", "daffodil": "story-the-daffodil.html",
                "harp": "story-the-welsh-harp.html", "lovespoon": "story-lovespoons.html", "mari": "story-mari-lwyd.html",
                "costume": "story-welsh-costume.html", "choir": "story-male-voice-choirs.html", "calennig": "story-calennig.html",
                "awen": "story-the-awen.html", "cross": "person-arthur.html#the-cross-on-arthurs-shoulders"}


def symbols_page():
    sym_pic = {"dragon": "g:land-dinas-emrys", "harp": "g:trea-welsh-harp", "lovespoon": "g:trea-lovespoon", "dwynwen": "g:land-llanddwyn",
               "choir": "g:holy-tabernacl", "eisteddfod": "g:place-cardigan", "awen": "g:druid-cynan-1952"}
    if card_pic("person-lady-llanover.html"):
        sym_pic["costume"] = card_pic("person-lady-llanover.html")[0]  # Lady Llanover, who championed the Welsh costume
    def sym_card(i, s):
        # Every card links to a 10+ minute page (Ifan, 1 Dec 2026). Cards with no such page yet stay plain
        # until theirs is written (notes/archive/cards-to-ten.md); add the page to SYMBOL_PAGES when it goes live.
        href = SYMBOL_PAGES.get(s[0])
        tag, attr = ("a", f' href="{href}"') if href else ("article", "")
        go = f'<span class="go">{bi("Read the full story", "Darllen yr hanes llawn")} →</span>' if href else ""
        return (f'<{tag} class="sym rv pbg" id="{s[0]}"{attr} data-era="{D.ERAS[i % len(D.ERAS)]["id"]}"{PN.bg_style(sym_pic.get(s[0], PN.LAND[i % len(PN.LAND)]))}><span class="sym-n">{i + 1:02d}</span><h2>{bi(s[3], s[1])}</h2>'
                + (f'<p class="sym-alt">{bi(s[1], s[3])}</p>' if s[1] != s[3] else "") + f'<p>{bi(s[4], s[5])}</p>{go}</{tag}>')
    cards = "".join(sym_card(i, s) for i, s in enumerate(F.SYMBOLS))
    main = (hero("modern", f'<a href="index.html">{SITE}</a>', "harp", "Symbols and traditions", "Symbolau a thraddodiadau", "The dragon, the leek and the grey mare", "Y ddraig, y genhinen a’r Fari Lwyd",
                 "Where the emblems and customs of Wales come from. Some are a thousand years old; some are younger than they look.", "O ble daw arwyddluniau ac arferion Cymru. Mae rhai’n fil o flynyddoedd oed; mae rhai’n iau nag y maent yn edrych.", art="dragons")
            + section(f'<div class="sym-grid">{cards}</div>', top=True)
            + section(f'<div class="pager"><a class="btn" href="legends.html">← {bi("Legends", "Chwedlau")}</a><a class="btn solid" href="stories.html">{bi("Long reads", "Erthyglau")} →</a></div>'))
    return page("symbols.html", "Symbols and traditions · History of Wales", "The red dragon, the leek, the daffodil, the harp, the Eisteddfod, lovespoons, the Mari Lwyd and more: where the symbols of Wales come from.", main, era="modern", og_type="website")


def gallery_items():
    """Every gallery picture as a dict, grouped by category, in page order."""
    items = {c: [] for c in G.CAT_IDS}

    def add(gid, cat, en, cy, sub, link, lab=("Key date", "Dyddiad allweddol")):
        ph = GP.GALLERY.get(gid)
        if ph:
            items[cat].append(dict(id=gid, en=en, cy=cy, sub=sub, link=link, ph=ph, lab=lab))
    order = {x["id"]: i for i, x in enumerate(D.ERAS)}
    for pl in sorted(D.PLACES, key=lambda x: order.get(x["era"], 0)):
        add("place-" + pl["id"], G.PLACE_CAT.get(pl["id"], "buildings"), pl["en"], pl["cy"], pl["year"], f'place-{pl["id"]}.html')
    for gid, (cat, en, cy, link) in G.EXTRA.items():
        add(gid, cat, en, cy, "", link)
    for p in D.PEOPLE:
        add("person-" + p[0], "people", p[3], p[4], p[2], f"person-{p[0]}.html", ("Lived", "Cyfnod"))
    return {c: AD.newest("gallery", v, ties="keep") for c, v in items.items()}  # newly added pictures first in each group


def gallery_page():
    items = gallery_items()
    total = sum(len(v) for v in items.values())

    def tile(it):
        f, by, lic, licu, wen, wcy, w, h = it["ph"]
        tall = h > w * 1.05
        ratio = max(0.75, min(1.6, w / h))
        th = round(600 / ratio)
        # the photo link opens the photo itself (a new tab, or no scripts); the story has its own link under it, which the
        # viewer replaces once scripts run (review list 8, no. 190)
        return (f'<div class="g-cell"><a class="g-item{" tall" if tall else ""}" href="gallery/{it["id"]}.webp" data-full="gallery/{it["id"]}.webp"'
                f' data-go="{it["link"] or ""}" data-by="{e(by)}" data-lic="{e(lic)}" data-licu="{e(licu)}" data-file="{e(COMMONS + "File:" + _q(f, safe=""))}"'
                f' data-wen="{e(wen)}" data-wcy="{e(wcy)}" style="--ar:{ratio:.3f}">'
                f'<img src="gallery/{it["id"]}-s.webp" width="600" height="{th}" alt="{e(wen + "‖" + wcy)}" loading="lazy" decoding="async">'
                f'<span class="cap"><b>{bi(it["en"], it["cy"])}</b>' + (f'<span>{bi(it["lab"][0] + ": " + it["sub"], it["lab"][1] + ": " + date_cy(it["sub"]))}</span>' if it["sub"] else "") + '</span></a>'
                + (f'<a class="g-go" href="{it["link"]}">{bi("Read the story", "Darllen yr hanes")} →</a>' if it["link"] else "") + '</div>')

    chips = (f'<button type="button" class="g-chip on" data-cat="all" aria-pressed="true">{bi("All", "Y cyfan")} <i>{total}</i></button>'
             + "".join(f'<button type="button" class="g-chip" data-cat="{c[0]}" aria-pressed="false">{bi(c[1], c[2])} <i>{len(items[c[0]])}</i></button>' for c in G.CATS if items[c[0]]))
    secs = "".join(f'<section class="g-sec" id="{c[0]}" data-cat="{c[0]}"><div class="g-head"><h2>{bi(c[1], c[2])}</h2><span class="g-cnt">{len(items[c[0]])}</span></div>'
                   f'<p class="muted g-blurb">{bi(c[3], c[4])}</p><div class="gallery">{"".join(tile(it) for it in items[c[0]])}</div></section>' for c in G.CATS if items[c[0]])
    credits = "".join(f'<li><b>{bi(it["en"], it["cy"])}</b>: {e(it["ph"][1])}, <a href="{e(it["ph"][3])}" target="_blank" rel="noopener license">{e(it["ph"][2])}</a>, '
                      f'<a href="{COMMONS}File:{_q(it["ph"][0], safe="")}" target="_blank" rel="noopener">{bi("Wikimedia Commons", "Wikimedia Commons")}</a></li>'
                      for c in G.CAT_IDS for it in items[c])
    box = ('<dialog class="g-box" id="g-box" aria-label="Picture‖Llun"><div class="g-stage"><img alt=""><button type="button" class="g-x" data-x aria-label="Close‖Cau">×</button>'
           '<button type="button" class="g-prev" aria-label="Previous‖Blaenorol">‹</button><button type="button" class="g-next" aria-label="Next‖Nesaf">›</button>'
           '<div class="g-fail" hidden><p>' + bi("This photograph did not load. Check your connection and try again.", "Ni lwythodd y ffotograff hwn. Gwiriwch eich cysylltiad a rhowch gynnig arall arni.") + '</p>'
           '<button type="button" class="btn solid g-retry">' + bi("Try again", "Rhoi cynnig arall") + '</button> <a class="btn g-src" href="#" target="_blank" rel="noopener">' + bi("See it on Wikimedia Commons", "Ei weld ar Wikimedia Commons") + '</a></div></div>'
           '<p class="vh g-live" aria-live="polite" aria-atomic="true"></p>'
           '<div class="g-info"><p class="g-count"></p><h3></h3><p class="g-what"></p><p class="g-cred"></p><a class="btn solid g-go" href="#">' + bi("Read the story", "Darllen y stori") + ' →</a></div></dialog>')
    main = (hero("industrial", f'<a href="index.html">{SITE}</a>', "castle", "Photo gallery", "Oriel luniau", "Wales in pictures", "Cymru mewn lluniau",
                 f"{total} photographs of the castles, churches, ancient stones, mountains, treasures and people of Wales. Choose a picture to see it large.",
                 f"{total} o ffotograffau o gestyll, eglwysi, hen feini, mynyddoedd, trysorau a phobl Cymru. Dewiswch lun i’w weld yn fawr.", art="castle")
            + f'<div class="g-bar"><div class="wrap"><div class="g-chips" role="toolbar" aria-label="Categories‖Categorïau">{chips}</div></div></div>'
            + f'<div class="g-secs"><div class="wrap">{secs}</div></div>'
            + section(f'<details class="g-credits"><summary>{bi("Picture credits", "Cydnabyddiaeth y lluniau")}</summary>'
                      f'<p class="muted">{bi("Every photograph is from Wikimedia Commons under a free licence. Thank you to each photographer.", "Daw pob ffotograff o Wikimedia Commons dan drwydded rydd. Diolch i bob ffotograffydd.")}</p><ol>{credits}</ol></details>')
            + box)
    return page("gallery.html", "Photo gallery · History of Wales", f"{total} photographs of the castles, churches, ancient sites, landscapes, treasures and people of Wales.", main,
                era="industrial", og_type="website", extra=f'<script src="gallery.js?v={_static_fp("gallery.js")}" defer></script>\n')


TN_JS = f'<script src="thennow.js?v={_static_fp("thennow.js")}" defer></script>\n'


def then_and_now_page():
    """then-and-now.html: every then and now pair (src/thennow.py), each with a slider."""
    def link_of(p):
        if p.get("place") and p["place"] in PLACE:
            return f'place-{p["place"]}.html'
        return p.get("link") or ""
    n = len(TN.PAIRS)
    intro_en = (f"{n} castles, abbeys and towns of Wales as the old artists and photographers saw them, beside a photograph taken from much the same spot today.")
    intro_cy = (f"{n} o gestyll, abatai a threfi Cymru fel y gwelodd yr hen artistiaid a ffotograffwyr hwy, ochr yn ochr â ffotograff o’r un fan, fwy neu lai, heddiw.")
    note = section(f'<p class="muted">{bi("The old pictures are the engravings of Samuel and Nathaniel Buck, who drew the castles and abbeys of Wales in the 1740s, prints of the late 1700s and early 1800s kept by the National Library of Wales, and the colour photochrom prints made of Wales around 1895, now in the Library of Congress. All are free to use, and every photograph of today is credited under its picture. The old artists did not always stand where a camera can, so some pairs line up more closely than others.", "Engrafiadau Samuel a Nathaniel Buck, a fu’n darlunio cestyll ac abatai Cymru yn y 1740au, yw’r hen luniau, ynghyd â phrintiau o ddiwedd y 1700au a dechrau’r 1800au sydd yng ngofal Llyfrgell Genedlaethol Cymru, a’r printiau lliw ‘photochrom’ a wnaed o Gymru tua 1895, sydd bellach yn Llyfrgell y Gyngres. Mae pob un yn rhydd i’w ddefnyddio, a rhoddir clod i bob ffotograff o heddiw o dan ei lun. Nid oedd yr hen artistiaid bob amser yn sefyll lle gall camera sefyll, felly mae rhai parau’n cyfateb yn well na’i gilydd.")}</p>')
    main = (hero("industrial", f'<a href="index.html">{SITE}</a> / <a href="gallery.html">{bi("Photo gallery", "Oriel luniau")}</a>', "castle", "Then and now", "Ddoe a heddiw",
                 "Wales then and now", "Cymru ddoe a heddiw", intro_en, intro_cy, art="castle")
            # how to drag, and the kind buttons, show only once the slider script is running (review list 6, no. 124)
            + section(f'<p class="thn-howto">{bi("Drag across each picture to wipe from then to now.", "Llusgwch ar draws pob llun i symud o ddoe i heddiw.")}</p>' + TN.page_main(link_of), top=True) + note)
    return page("then-and-now.html", "Then and now: Welsh castles and towns in old pictures and today · History of Wales",
                f"{n} Welsh castles, abbeys and towns in old engravings and 1890s photographs, beside photographs of the same places today. Drag to compare.",
                main, era="industrial", og_type="website", extra=TN_JS)


GAMES = [
 ("ride-glyndwr.html", "ride", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400", "Answer Owain Glyndŵr’s call as a longbowman, a bard or a rider, and choose your way through the rising.", "Atebwch alwad Owain Glyndŵr fel saethwr bwa hir, bardd neu farchog, a dewiswch eich ffordd drwy’r gwrthryfel.", "A story you choose", "Stori rydych chi’n ei dewis", "medieval"),
 ("daily.html", "daily", "Daily challenge", "Her y dydd", "One event, six guesses to find the year. A new one every day, and a streak to keep.", "Un digwyddiad, chwe chynnig i ddyfalu’r flwyddyn. Un newydd bob dydd, a rhediad i’w gadw.", "Every day", "Bob dydd", "medieval"),
 ("school-trails.html", "school", "School trails and quizzes", "Llwybrau a chwisiau ysgol", "Follow six or twelve stops in Welsh history, then take a quiz that marks itself. For ages 7 to 14.", "Dilynwch lwybr o chwe neu ddeuddeg arhosfan drwy hanes Cymru, yna gwnewch gwis sy’n marcio’i hun. I oed 7 i 14.", "Ages 7 to 14", "Oed 7 i 14", "saints"),
 ("weekly-quiz.html", "weekly", "The weekly quiz", "Cwis yr wythnos", "Ten new questions every Monday, starting with the week’s anniversaries. One go each, and a leaderboard.", "Deg cwestiwn newydd bob dydd Llun, yn dechrau gyda phen-blwyddi’r wythnos. Un cynnig yr un, a thabl y goreuon.", "New every Monday", "Newydd bob dydd Llun", "glyndwr"),
 ("quiz.html", "quiz", "The quiz", "Y cwis", "Ten questions drawn from the timeline and the people, picked at random for each round.", "Deg cwestiwn o’r llinell amser a’r bobl, wedi’u dewis ar hap ar gyfer pob rownd.", "10 questions", "10 cwestiwn", "kings"),
 ("map-game.html", "map", "Where in Wales?", "Ble yng Nghymru?", "Put castles, towns and battlefields on a blank map. How close can you get?", "Rhowch gestyll, trefi a meysydd brwydr ar fap gwag. Pa mor agos allwch chi fynd?", "5 rounds", "5 rownd", "modern"),
 ("quiz.html#game", "order", "Timeline challenge", "Her y llinell amser", "Put five events in order, oldest first.", "Rhowch bum digwyddiad yn eu trefn, yr hynaf yn gyntaf.", "3 rounds", "3 rownd", "industrial"),
 ("names.html", "names", "Welsh names", "Enwau Cymraeg", "What does your surname mean? And what would you have been called in the age of the princes?", "Beth yw ystyr eich cyfenw? A beth fyddai eich enw yn oes y tywysogion?", "Try your name", "Rhowch gynnig ar eich enw", "saints"),
 ("hero.html", "hero", "Which figure from history are you?", "Pa ffigwr o hanes ydych chi?", "Six questions to find your match among the people who shaped Wales.", "Chwe chwestiwn i ganfod eich tebyg ymhlith y bobl a luniodd Gymru.", "6 questions", "6 chwestiwn", "ancient"),
 ("pairs.html", "pairs", "Word pairs", "Parau geiriau", "A memory game for younger visitors: match the Welsh word to its meaning.", "Gêm gof i ymwelwyr iau: parwch y gair Cymraeg â’i ystyr.", "For children", "I blant", "modern"),
]

# The courts in 3D are real places, not games, so they sit under Map, not Play (Ifan, 19 Nov 2026): courts.html lists them
# The older walk-through tours (Llys Rhosyr, Dolwyddelan, Aberffraw) came off on 17 Dec 2026: Ifan is making his own 3D of them.
TOURS = COURTS.games()

GAMES = AD.newest("game", GAMES, key=lambda g: g[0], ties="keep")  # a new game goes at the top


GAME_ICON = {"weekly": "7", "llys": "3D", "ride": "♞", "daily": "?", "quiz": "10", "map": "⌖", "order": "1→5", "names": "ap", "hero": "♛", "pairs": "Aa"}


def play_card(g, small=False):
    """One game: its real picture (src/pictures.py), a badge, what kind of game, its name and one line. The card is one link."""
    pic = PX.card_img(g[0] if "#" not in g[0] else "", g[8], small=small) or ""  # the timeline game (quiz.html#game) takes its age's picture
    return (f'<a class="p-card rv p-{g[1]}" href="{g[0]}" data-era="{g[8]}"><span class="p-pic">{pic}</span>'
            f'<span class="p-ico" aria-hidden="true">{GAME_ICON.get(g[1], "")}</span><span class="tag">{bi(g[6], g[7])}</span>'
            f'<div class="p-txt"><h3>{bi(g[2], g[3])}</h3><p>{bi(g[4], g[5])}</p></div></a>')


def play_cards(home=False):
    """The games. On the home page all of them, a different game in the big spot each day; a plain "See all games" link
    sits under the grid (src/body.html), so no card pretends to be a game (outside review, 25 Nov 2026)."""
    games = list(GAMES)
    if home:  # a different game in the big spot each day, and the rest in a new order (src/daily.py)
        order = DY.shuffled(games, 1282)
        k = HOME_DAY % len(order)
        games = order[k:] + order[:k]
    return "".join(play_card(g) for g in games)


PLAY_DATA = dict(
    EV=[[ev[1], ev[2], ev[5], ev[6], ev[0], ev[7], ev[8], i] for i, ev in enumerate(D.EVENTS)],
    PL=[[p["id"], p["en"], p["cy"], p["lat"], p["lon"], p["era"]] for p in D.PLACES],
    TW=[list(t) for t in TW.TOWNS if t[0] not in ("Chester", "Shrewsbury", "Hereford")],
    MAPC=dict(minx=geo["minx"], maxy=geo["maxy"], k=geo["k"], sc=geo["sc"]),
    HEROES={k: [v[0], v[1], v[2], v[3], PERSON[k][3], PERSON[k][4], PERSON[k][2], date_cy(PERSON[k][2])] for k, v in F.HEROES.items()},  # [7] the dates in Cymraeg (review list 6, no. 122)
    HQ=[[q[0], q[1], [list(a) for a in q[2]]] for q in F.HERO_QS],
    ERAN={x["id"]: [f'{x["en"]} ({x["spanEn"]})', f'{x["cy"]} ({x["spanCy"]})'] for x in D.ERAS},  # the age names for clues
)


def game_page(path, kind, era, title_en, title_cy, sub_en, sub_cy, art, desc, with_map=False):
    data = dict(PLAY_DATA)
    if kind == "daily":   # a fixed puzzle for each date (src/dailyfix.py, site check 26 Nov 2026)
        import dailyfix
        import daily as _daily
        data["DAY"] = dailyfix.window(PLAY_DATA["EV"], _daily.wales_today(), after=60)   # two months ahead, so a missed rebuild never runs it out (twelfth site check)
        _ahead = (datetime.date.fromisoformat(max(data["DAY"])) - _daily.wales_today()).days if data["DAY"] else 0
        if _ahead < 30:
            sys.exit(f"Daily challenge: the fixed puzzles run out in {_ahead} days (src/dailyfix.py, src/daily_schedule.json)")
    if with_map:
        data["OUT"] = geo["outline"]
    if kind == "map":   # a town with a history page of its own gets "Read about it" too (review list 6, no. 119)
        data["TWL"] = {r["en"]: TOWNP.href(r) for r in TOWNP.pages_rows()}
    main = (hero(era, f'<a href="index.html">{SITE}</a> / <a href="play.html">{bi("Play", "Chwarae")}</a>', "book", "Play", "Chwarae", title_en, title_cy, sub_en, sub_cy, art=art)
            + f'<section class="game-sec"><div class="wrap narrow"><div class="g-root" id="g-root" data-game="{kind}"><noscript><p>{bi("This game needs JavaScript. Without it, read on in", "Mae angen JavaScript ar y gêm hon. Hebddo, darllenwch ymlaen yn")} <a href="timeline.html">{bi("the Timeline", "y Llinell Amser")}</a>, <a href="kings.html">{bi("the kings and princes", "y brenhinoedd a’r tywysogion")}</a>, <a href="questions.html">{bi("Quick Answers", "Atebion Cyflym")}</a> {bi("or", "neu")} <a href="browse.html">{bi("every page, A to Z", "bob tudalen, A i Y")}</a>.</p></noscript></div>'  # bilingual, with useful links (review list 9, no. 218)
              f'<p class="more-row"><a class="btn" href="play.html">← {bi("All games", "Pob gêm")}</a>'
              + (f' <a class="btn solid" href="family-history.html">{bi("Trace your own Welsh family", "Olrhain eich teulu Cymreig eich hun")} →</a>' if kind == "names" else "")
              + '</p></div></section>')
    extra = f'<script>var PLAY={json.dumps(data, ensure_ascii=False, separators=(",", ":"))};</script>\n<script src="play.js?v={_static_fp("play.js")}" defer></script>\n'
    return page(path, f"{title_en} · History of Wales", desc, main, era=era, og_type="website", active="play.html", extra=extra)


def play_index():
    main = (hero("medieval", f'<a href="index.html">{SITE}</a>', "book", "Test yourself", "Profwch eich hun", "Play", "Chwarae",
                 "Games and adventures drawn from the history on this site. Scores, streaks and badges are kept on your own device; scores you send to the weekly leaderboard appear there.", "Gemau ac anturiaethau wedi’u seilio ar yr hanes ar y wefan hon. Cedwir sgoriau, rhediadau a bathodynnau ar eich dyfais eich hun; mae’r sgoriau a anfonwch i dabl y goreuon wythnosol yn ymddangos yno.", art="dragons")
            + section(f'<h2 class="sr-only">{bi("All games", "Pob gêm")}</h2><div class="play-grid">{play_cards()}</div>', top=True)
            + section(f'<div class="pager"><a class="btn" href="journey.html">{bi("See your journey and badges", "Gweld eich taith a’ch bathodynnau")} →</a></div>'))
    return page("play.html", "Play · History of Wales", "Games on the history of Wales: a daily year challenge, quiz, map game, Welsh names and more.", main, era="medieval", og_type="website", active="play.html")


def courts_page():
    """/en/3d/ (/cy/3d/): every court of the princes in 3D on one page, so the folder's own address is a real page
    and the Menu has one place to send people (Ifan, 16 November 2026: every page easy to find)."""
    # Groups (Ifan, 25 Nov 2026): his own models under "Castles in 3D", "Abbeys in 3D" and "Ancient Sites in 3D"; every
    # other 3D page (the princes' courts, Dolwyddelan, the older Dinefwr tour) under "Walk-Through Tours" at the foot.
    # Castles first, then the courts, each in its usual order.
    order = {"castle": 0, "tour": 1, "mound": 2}
    tours = sorted(TOURS, key=lambda x: min([order[k] for k in order if x[0] in set(h for h, *_ in COURTS.games(k))] or [3]))
    tour_cards = "".join(play_card(x, small=True) for x in tours)   # 600 px pictures only (seventh site check)
    main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="map.html">{bi("Places and Kingdoms", "Lleoedd a Theyrnasoedd")}</a>', "book", "In 3D", "Mewn 3D",
                 "Wales in 3D", "Cymru mewn 3D",
                 "Walk into the castles, the princes’ courts, the abbeys and the ancient monuments of Wales, rebuilt in 3D from the excavations, the records and the poems.",
                 "Cerddwch i mewn i gestyll, llysoedd y tywysogion, abatai a henebion hynafol Cymru, wedi’u hailgodi mewn 3D o’r cloddio, y cofnodion a’r cerddi.", art="castle")
            + (section(f'<div class="play-grid">{R3D.cards(bi, e)}</div>', "Castles in 3D", "Cestyll mewn 3D", top=True) if R3D.ready("castle") else "")
            + (section(f'<div class="play-grid">{R3D.cards(bi, e, "court")}</div>', "Courts in 3D", "Llysoedd mewn 3D") if R3D.ready("court") else "")  # Ifan's Sycharth (25 Nov 2026), just under the castles
            + (section(f'<div class="play-grid">{R3D.cards(bi, e, "abbey")}</div>', "Abbeys in 3D", "Abatai mewn 3D") if R3D.ready("abbey") else "")
            + (section(f'<div class="play-grid">{R3D.cards(bi, e, "ancient")}</div>', "Ancient Sites in 3D", "Safleoedd Hynafol mewn 3D") if R3D.ready("ancient") else "")
            + (section(f'<div class="play-grid">{tour_cards}</div>', "Walk-Through Tours", "Teithiau Cerdded", top=not R3D.ready()) if tour_cards else "")
            + section(f'<div class="pager"><a class="btn" href="castles.html">{bi("Castles of Wales", "Cestyll Cymru")} →</a><a class="btn" href="kings.html">{bi("Kings and princes", "Brenhinoedd a thywysogion")} →</a><a class="btn solid" href="map.html">{bi("The map of Wales", "Map Cymru")} →</a></div>'))
    return page("courts.html", "Wales in 3D · History of Wales", "Wales in 3D: the castles of Harlech, Caerphilly, Conwy, Dinefwr and Dolbadarn, Owain Glyndŵr’s Sycharth and Glyndyfrdwy, Llywelyn’s court at Garth Celyn, Strata Florida Abbey and the Pentre Ifan tomb.",
                main, era="medieval", og_type="website", active="map.html")



def recon_page(r):
    """/en/3d/<id> (/cy/3d/<id>): one of Ifan's own 3D reconstructions on a page of its own, with the site's header,
    footer and Welsh twin (fourth site check, 24 November 2026). The viewer itself stays at /recon/<id>/ (noindex)."""
    pid = r["place"]
    name_en, name_cy = r["title"][0].split(" in about")[0], r["title"][1].split(" tua")[0]
    main = (hero(r["era"], f'<a href="index.html">{SITE}</a> / <a href="courts.html">{bi("Wales in 3D", "Cymru mewn 3D")}</a>', "book",
                 "Wales in 3D", "Cymru mewn 3D", r["title"][0] + ", in 3D", r["title"][1] + ", mewn 3D", r["card"][0], r["card"][1], art="castle")
            + section(R3D.place_block(pid, bi, e).replace(bi(r["title"][0] + ", in 3D", r["title"][1] + ", mewn 3D"), bi("Walk round it", "Crwydrwch o’i amgylch"), 1), top=True)
            + section(f'<div class="pager">' + (f'<a class="btn solid" href="place-{pid}.html">{bi(name_en + ": the full story", name_cy + ": yr hanes yn llawn")} →</a>' if pid in PLACE_BY_ID
                      else f'<a class="btn solid" href="{r["story"][0]}">{bi(*r["story"][1:])} →</a>')  # Glyndyfrdwy has no place page: its older tour tells the story
                      +
                      f'<a class="btn" href="courts.html">{bi("Wales in 3D", "Cymru mewn 3D")} →</a><a class="btn" href="castles.html">{bi("Castles of Wales", "Cestyll Cymru")} →</a></div>'))
    return page(f"court-{r['id']}.html", f"{r['title'][0]}, in 3D · History of Wales", r["card"][0], main, era=r["era"], og_type="website",
                active="map.html", extra=R3D.JS, cy=(f"{r['title'][1]}, mewn 3D · Hanes Cymru", r["card"][1]))

# ---------- the weekly quiz (src/weeklyquiz.py writes the weeks, src/static/weekly.js runs it, worker/ keeps the leaderboard) ----------
import weeklyquiz as WQ  # noqa: E402
# The leaderboard's address (a Cloudflare Worker, see worker/README.md). deploy.yml finds it once the Cloudflare token is set;
# without it the quiz works and keeps scores on the visitor's own device only.
LEADERBOARD = os.environ.get("LEADERBOARD_URL", "").strip().rstrip("/")
_WQ = {}


def _wq_small(page):
    """The picture shown with a question's answer: the linked page's card picture (a site path), or None."""
    pic = card_pic(page)
    if pic and not pic[0].startswith("http"):
        return pic[0]
    ref = PX.for_page(page.split("#")[0])
    p = PX._parse(ref) if ref else None
    return p["small"] if p and not p.get("remote") else None


def _wales_today():
    return datetime.date(1970, 1, 1) + datetime.timedelta(days=DY.day_no())


def quiz_weeks():
    """Every week of the weekly quiz, writing any that are missing (src/quiz_weeks.json)."""
    if "w" not in _WQ:
        pics = {}
        for pl in D.PLACES:
            g = GP.GALLERY.get("place-" + pl["id"])
            if g:
                pics[pl["id"]] = (f'gallery/place-{pl["id"]}-s.webp', [g[1], g[2], g[3]])
        stories = [dict(x, link=f'legend-{x["id"]}.html') for x in F.LEGENDS if x["id"] != "arthur"]  # Arthur is history here, not a tale
        pool = WQ.Pool(otd_rows(), D.PEOPLE, D.PLACES, pics, CYM.WORDS, stories, D.EVENTS, _wq_small)
        weeks, added = WQ.ensure(pool, _wales_today())
        if added:
            print(f"Weekly quiz: wrote {added} new week(s) to src/quiz_weeks.json (commit it)")
        _WQ["w"] = weeks
    return _WQ["w"]


def _pic_clue(q):
    """A fair text clue for a "Which place is this?" question: the place's own description when it doesn't name the place,
    otherwise just what kind of place it is."""
    en, cy = q["o"][q["a"]]
    x = q.get("x") or ["", ""]
    if x[0] and not WQ._leaks(en, *x) and not WQ._leaks(cy, *x):
        return [f"A photograph of the place to name. Clue: {x[0]}", f"Llun o’r lle i’w enwi. Cliw: {x[1]}"]
    # (review list 9, no. 214) the description would give the answer away: the kind of place and its part of Wales instead,
    # from the site's own place data (found by the question's link, or by the answer's name if the link was dropped)
    pid = (q.get("l") or "").split("#")[0][6:-5] if (q.get("l") or "").startswith("place-") else ""
    pl = PLACE_BY_ID.get(pid) or next((p for p in D.PLACES if p["en"] == en), None)
    if pl:
        return WQ.region_clue(pl)
    kind = WQ._kind(en)
    return [f"A photograph of the place to name: a {kind.lower()} in Wales." if kind else "A photograph of the place to name, somewhere in Wales.",
            "Llun o’r lle i’w enwi, rhywle yng Nghymru."]


def quiz_week_files(pages):
    """quiz/<Monday>.json for every week up to next week, and quiz/index.json listing them. Links to pages that no longer
    exist are dropped here (the weeks themselves stay as they were written)."""
    weeks = quiz_weeks()
    last = (WQ.monday(_wales_today()) + datetime.timedelta(weeks=1)).isoformat()
    out, idx = {}, []
    for k in sorted(weeks):
        if k > last:
            break
        w = json.loads(json.dumps(weeks[k]))
        for q in w["qs"]:
            if q.get("l") and q["l"].split("#")[0] not in pages:
                del q["l"]
            if q.get("k") == "pic" and q.get("ph") and not q.get("alt"):   # a clue written by hand in quiz_weeks.json wins (audit, 11 Dec 2026)
                q["alt"] = _pic_clue(q)   # a text clue, so the picture question can be answered without seeing it (site check 27 Nov 2026)
        out[f"quiz/{k}.json"] = json.dumps(dict(w, wk=k, v=WQ.version(w)), ensure_ascii=False, separators=(",", ":"))
        idx.append([k, w["n"]])
    out["quiz/index.json"] = json.dumps(dict(weeks=idx, lb=LEADERBOARD), separators=(",", ":"))
    return out


def weekly_quiz_page():
    lb = f' data-lb="{e(LEADERBOARD)}"' if LEADERBOARD else ""
    how_en = ("Ten new questions every Monday morning, the same for everyone. Up to four are on the anniversaries of the week, the same days as the Monday email, and the quiz opens with them. "
              "The rest take in a figure from history, a photograph of a place, a Welsh word, a story from Wales and which came first. You get one go a week; quizzes from past weeks can be played for practice.")
    how_cy = ("Deg cwestiwn newydd bob bore Llun, yr un rhai i bawb. Mae hyd at bedwar ar ben-blwyddi’r wythnos, yr un dyddiau â’r e-bost dydd Llun, ac mae’r cwis yn agor gyda nhw. "
              "Mae’r gweddill yn cynnwys ffigwr o hanes, llun o le, gair Cymraeg, chwedl o Gymru a pha un ddaeth gyntaf. Cewch un cynnig yr wythnos; gellir chwarae cwisiau’r wythnosau a fu i ymarfer.")
    main = (hero("glyndwr", f'<a href="index.html">{SITE}</a> / <a href="play.html">{bi("Play", "Chwarae")}</a>', "book", "Play", "Chwarae",
                 "The weekly quiz", "Cwis yr wythnos", "Ten new questions every Monday. One go each, then see where you stand.",
                 "Deg cwestiwn newydd bob dydd Llun. Un cynnig yr un, yna gweld ble rydych chi’n sefyll.", art="castle")
            + f'<section class="game-sec wq-sec"><div class="wrap narrow"><div class="wq" id="wq-root"{lb}><noscript>{bi("The quiz needs JavaScript.", "Mae angen JavaScript ar y cwis.")}</noscript></div>'
              f'<div class="wq-board" id="wq-board" hidden></div>'
              f'<div class="wq-past" id="wq-past" hidden></div>'
              f'<details class="wq-how"><summary>{bi("How the weekly quiz works", "Sut mae cwis yr wythnos yn gweithio")}</summary><p>{bi(how_en, how_cy)}</p>'
              + (f'<p>{bi("The leaderboard shows a nickname you choose, your score and your time, and nothing else. Each week’s board is deleted after twelve weeks.", "Mae’r tabl yn dangos llysenw a ddewiswch, eich sgôr a’ch amser, a dim byd arall. Caiff tabl pob wythnos ei ddileu ar ôl deuddeg wythnos.")} '
                 f'<a href="about.html#privacy">{bi("Your privacy", "Eich preifatrwydd")}</a></p>' if LEADERBOARD else "")
              + f'</details><p class="more-row"><a class="btn" href="play.html">← {bi("All games", "Pob gêm")}</a></p></div></section>')
    extra = f'<script src="weekly.js?v={_static_fp("weekly.js")}" defer></script>\n'
    return page("weekly-quiz.html", "The weekly quiz · History of Wales",
                "A new quiz on the history of Wales every Monday: ten questions, starting with the week’s anniversaries, and a leaderboard.",
                main, era="glyndwr", og_type="website", active="play.html", extra=extra)


def journey_page():
    groups = [
        dict(k="era", en="Ages", cy="Oesoedd", items=[[x["id"], x["en"], x["cy"], f'era-{x["id"]}.html'] for x in D.ERAS]),
        dict(k="story", en="Long reads", cy="Erthyglau", items=[[x["id"], x["en"], x["cy"], f'story-{x["id"]}.html'] for x in F.STORIES]),
        dict(k="legend", en="Legends", cy="Chwedlau", items=[[x["id"], x["en"], x["cy"], f'legend-{x["id"]}.html'] for x in F.LEGENDS]),
        dict(k="person", en="People", cy="Pobl", items=[[p[0], p[3], p[4], f"person-{p[0]}.html"] for p in D.PEOPLE]),
        dict(k="place", en="Places", cy="Lleoedd", items=[[p["id"], p["en"], p["cy"], f'place-{p["id"]}.html'] for p in D.PLACES]),
    ]
    main = (hero("kings", f'<a href="index.html">{SITE}</a>', "crown", "Your journey", "Eich taith", "Your journey through Welsh history", "Eich taith drwy hanes Cymru",
                 "Track your progress across the pages listed here: the ages, people, places, stories and legends. Each one you read is ticked off. Selected people, places and legends are cards to collect in sets, and games earn badges. This page keeps your reading progress and collected cards on this device.", "Dilynwch eich cynnydd ar draws y tudalennau a restrir yma: yr oesoedd, y bobl, y lleoedd, y straeon a’r chwedlau. Caiff pob un a ddarllenwch ei thicio. Mae pobl, lleoedd a chwedlau dethol yn gardiau i’w casglu mewn setiau, ac mae gemau’n ennill bathodynnau. Mae’r dudalen hon yn cadw eich cynnydd darllen a’ch cardiau ar y ddyfais hon.", art="sword")
            + f'<section><div class="wrap"><div id="journey-root"><noscript><p>{bi("Your journey needs JavaScript: it is kept in this browser. Without it, read on in", "Mae angen JavaScript ar eich taith: fe’i cedwir yn y porwr hwn. Hebddo, darllenwch ymlaen yn")} <a href="timeline.html">{bi("the Timeline", "y Llinell Amser")}</a>, <a href="kings.html">{bi("the kings and princes", "y brenhinoedd a’r tywysogion")}</a>, <a href="questions.html">{bi("Quick Answers", "Atebion Cyflym")}</a> {bi("or", "neu")} <a href="browse.html">{bi("every page, A to Z", "bob tudalen, A i Y")}</a>.</p></noscript></div></div></section>' + cards_section())  # bilingual noscript with links (review list 9, no. 218)
    extra = f'<script>var JOURNEY={json.dumps(groups, ensure_ascii=False, separators=(",", ":"))};</script>\n'
    return page("journey.html", "Your journey · History of Wales", "Track the pages you have visited and the badges you have earned on History of Wales.", main, era="kings", og_type="website", extra=extra)



# ---------- collectable cards (src/sets.py) ----------
# Every person, place and legend page is a card; reading the page collects it. Sets are shown on the journey page and on
# each page that belongs to one. Which cards someone has is worked out in site.js from the journey kept on their device.
LEGEND = {x["id"]: x for x in F.LEGENDS}


def _card_info(key):
    kind, ref = key.split(":", 1)
    if kind == "person":
        p = PERSON[ref]
        g = GP.GALLERY.get("person-" + ref)
        ph = PH.PERSON_PHOTOS.get(ref)
        img = f"gallery/person-{ref}-s.webp" if g else (photo_url(ph[0], 240) if ph else None)
        return p[3], p[4], p[2], p[1], f"person-{ref}.html", img
    if kind == "place":
        pl = PLACE[ref]
        ph = place_ph(ref)
        return pl["en"], pl["cy"], pl["year"], pl["era"], f"place-{ref}.html", ph[0] if ph else None
    x = LEGEND[ref]
    img = f'legends/{x["art"]}-s.webp' if x["art"] in A.LEGEND_PHOTOS else None
    return x["en"], x["cy"], x["place"], x["era"], f"legend-{ref}.html", img


CARD_INFO = {}
for _s in SETS.SETS:
    for _k in _s[5]:
        try:
            CARD_INFO[_k] = _card_info(_k)
        except KeyError:
            raise SystemExit(f"src/sets.py: set '{_s[0]}' has a card that does not exist: {_k}")
SET_OF = {}
for _s in SETS.SETS:
    for _k in _s[5]:
        SET_OF.setdefault(_k, []).append(_s)
CARD_TOTAL = len(CARD_INFO)


def _initials(n):
    w = [x for x in re.sub(r"\b(ap|ab|ferch|the|of|yr|y|St|Saint)\b", " ", n).split() if x[:1].isalpha()]
    return ((w[0][0] + (w[-1][0] if len(w) > 1 else "")) if w else n[:1]).upper()


def card_html(key, n, total, here=False):
    en, cy, sub, era, link, img = CARD_INFO[key]
    pic = f'<img src="{img}" alt="" loading="lazy" decoding="async">' if img else ""
    if not img and key.startswith("legend:"):
        pic = PX.card_img(f"legend-{key[7:]}.html") or A.scene(LEGEND[key[7:]]["art"], COL[era])
    return (f'<a class="cc{" here" if here else ""}" href="{link}"{' aria-current="page"' if here else ""} data-k="{key}" data-era="{era}">'
            f'<span class="cc-img"><i aria-hidden="true">{e(_initials(en))}</i>{pic}</span><span class="cc-no">{n}/{total}</span>'
            f'<span class="cc-t"><b>{bi(en, cy)}</b><small>{e(sub) if key.startswith("legend:") else bi(sub, date_cy(sub))}</small></span></a>')


def set_html(st, here=None, tag="div"):
    sid, en, cy, den, dcy, keys = st
    cards = "".join(card_html(k, i + 1, len(keys), k == here) for i, k in enumerate(keys))
    return (f'<{tag} class="cset" data-set="{sid}"><div class="cset-h"><h3>{bi(en, cy)}</h3><span class="cset-n"><b>0</b> / {len(keys)}</span>'
            f'<p>{bi(den, dcy)}</p><div class="j-bar"><i style="width:0"></i></div></div><div class="cc-row">{cards}</div></{tag}>')


def set_block(key):
    sets = SET_OF.get(key)
    if not sets:
        return ""
    return section('<p class="cset-lead">' + bi("Reading this page collects its card. Collect every card in the set.", "Mae darllen y dudalen hon yn casglu ei cherdyn. Casglwch bob cerdyn yn y set.")
                   + f' <a href="journey.html#cards">{bi("All your cards", "Eich holl gardiau")} →</a></p>'
                   + "".join(set_html(st, key) for st in sets), "Collect the set" if len(sets) == 1 else "Collect the sets", "Casglwch y set" if len(sets) == 1 else "Casglwch y setiau")


def cards_section():
    return (f'<section class="tight" id="cards"><div class="wrap"><h2 class="j-h">{bi("Your cards", "Eich cardiau")}</h2>'
            f'<p class="cset-lead" id="cards-sum" data-total="{CARD_TOTAL}" data-sets="{len(SETS.SETS)}">'
            + bi(f"Collect {CARD_TOTAL} selected people, places and legends across {len(SETS.SETS)} sets. A page that counts says so at its foot, under “Collect the set”.",
                 f"Casglwch {CARD_TOTAL} o bobl, lleoedd a chwedlau dethol mewn {len(SETS.SETS)} set. Mae tudalen sy’n cyfrif yn dweud hynny ar ei gwaelod, dan “Casglwch y set”.")
            + '</p>' + "".join(set_html(st) for st in SETS.SETS) + '</div></section>')


# ---------- On this day (src/onthisday.py + the dated EVENTS) ----------
OTD_ORDER = {"feast": 0, "custom": 0, "ev": 1, "born": 2, "died": 2}
OTD_TAG = {"born": ("Born", "Ganed"), "died": ("Died", "Bu farw"), "feast": ("Feast day", "Dydd gŵyl"), "custom": ("Tradition", "Traddodiad")}
MONTHS = [("January", "Ionawr"), ("February", "Chwefror"), ("March", "Mawrth"), ("April", "Ebrill"), ("May", "Mai"), ("June", "Mehefin"),
          ("July", "Gorffennaf"), ("August", "Awst"), ("September", "Medi"), ("October", "Hydref"), ("November", "Tachwedd"), ("December", "Rhagfyr")]
_DAYS_IN = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


era_of_year = AG12.era_of_year  # the twelve ages by year (src/ages12.py)


OTD_ICON = {"born": "born", "died": "died", "feast": "cross", "custom": "harp"}


def otd_pic(link, era, place=None, kind="ev"):
    """A small picture for an On this day row (home page panel): the person's or place's own photo, else the linked page's
    own picture (src/pictures.py), else the event's place. An entry with no picture of its own gets a small line drawing
    instead ("i:<icon>": born, died, feast day, tradition, or the drawing of its age for an event), never the stock picture
    of its age, which showed Capel Celyn beside Ivor Novello and the Cardiff Blitz (audit, November 2026)."""
    path = (link or "").split("#")[0]
    stem = path[:-5] if path.endswith(".html") else ""
    if stem.startswith("saints-") and "#s-" in (link or ""):
        stem = "person-" + link.split("#s-")[1]  # a saint who also has a person page or portrait
    if stem in GP.GALLERY:
        return f"gallery/{stem}-s.webp"
    if stem.startswith("person-") and stem[7:] in PH.PERSON_PHOTOS:
        return photo_url(PH.PERSON_PHOTOS[stem[7:]][0], 240)
    if stem.startswith("place-") and stem[6:] in PH.PLACE_PHOTOS:
        return photo_url(PH.PLACE_PHOTOS[stem[6:]][0], 240)
    if place and "place-" + place in GP.GALLERY:
        return f"gallery/place-{place}-s.webp"
    ref = PX.for_page(path) if path else None  # a saint without a portrait takes the picture of their region's saints page
    if ref and ref not in PX.ERA.values():
        return PX._parse(ref)["small"]
    return "i:" + OTD_ICON.get(kind, ERA.get(era, ERA["medieval"])["ill"])


def otd_pic_html(pic, cls="otd-pic"):
    """The picture box of an On this day row: a photo, or the small drawing otd_pic() chose (app.js draws the same)."""
    if pic.startswith("i:"):
        return f'<span class="{cls} otd-ic" aria-hidden="true"><svg><use href="#i-{pic[2:]}"/></svg></span>'
    return f'<span class="{cls}"><img src="{e(pic)}" alt="" width="96" height="96" loading="lazy" decoding="async"></span>'


OTD_SRC = {}  # (MM-DD, year, English title) -> "[[cite:...]]" keys, filled by otd_rows()


OTD_COMMON = {"with", "from", "that", "their", "into", "wales", "welsh", "becomes", "become", "first", "after", "which",
              "this", "were", "they", "them", "have", "the"}


def otd_words(text):
    """The telling words of an On this day row (four letters or more), to spot one happening listed twice."""
    return set(re.findall(r"[a-zà-ÿŵŷ]{4,}", text.lower())) - OTD_COMMON


OTD_NAMES = {p[0]: {re.sub(r"^(sir|syr|lady|dame) ", "", n.lower()) for n in p[3:5]} for p in D.PEOPLE}


def otd_own_page(kind, title, link):
    """False when a birth or death links to someone else's page (John Dillwyn Llewelyn to his sister Mary Dillwyn's):
    the row then shows the small drawing, not another person's portrait (third audit, 17 November 2026)."""
    if kind not in ("born", "died") or not link.startswith("person-"):
        return True
    names, t = OTD_NAMES.get(link.split("#")[0][7:-5], set()), title.lower()
    w = t.replace(",", "").split()
    return any(n in t or t in n or (n.split()[0] in w and n.split()[-1] in w) for n in names)


def otd_unlinked():
    """Births and deaths not linked to the person's own page although it exists (third audit: 26 of them). A row counts
    only when the name AND the year agree with the page: the site's Gwyn Thomas is the novelist born 1913, not the poet
    born 1936. Returns ["MM-DD year title -> person-x.html"] for build to stop on."""
    out = []
    for md, y, k, te, tc, le, lc, link, *_ in OTD.OTD:
        if k not in ("born", "died") or link.startswith("person-") or y is None:
            continue
        t = re.sub(r"^(sir|syr|lady|dame) ", "", te.lower())
        for p in D.PEOPLE:
            if t in OTD_NAMES[p[0]] and str(y) in re.findall(r"\d{3,4}", p[2]):
                out.append(f"{md} {y} {te} -> person-{p[0]}.html (now: {link or 'no link'})")
    return out


def otd_rows():
    """Every dated entry: [MM-DD, year or None, kind, titleEn, titleCy, lineEn, lineCy, link, era, picture]."""
    bad = otd_unlinked()
    if bad:
        print(f"ON THIS DAY: {len(bad)} birth(s) or death(s) not linked to the person's own page (src/onthisday.py):")
        for b in bad:
            print("  " + b)
        sys.exit(1)
    rows, seen, same_day = [], set(), {}
    for i, ev in enumerate(D.EVENTS):
        if ev[4]:
            st = story_links("events", ev[5])
            link = f'story-{st[0]["id"]}.html' if st else EP.href(ev)  # the long read that tells it, or the event's own page
            rows.append([ev[4], ev[1], "ev", ev[5], ev[6], ev[7], ev[8], link, ev[0], otd_pic(link, ev[0], ev[10])])
            seen.add((ev[4], ev[1], ev[5]))
            same_day.setdefault((ev[4], ev[1]), []).append((ev[5], otd_words(ev[5] + " " + ev[7])))
    covered = {r[7][6:] for r in OTD.OTD if r[7].startswith("saint:")} | {r[7][7:-5] for r in OTD.OTD if r[2] == "feast" and r[7].startswith("person-")}  # a feast row linking the saint's own page stands for the plain entry too (Mwrog, follow-up audit, 29 Nov 2026)
    for md, y, k, te, tc, le, lc, link, *src in OTD.OTD:
        if (md, y, te) in seen:  # the same day already comes from the timeline (11 November 1918 was in twice)
            continue
        # The same happening told again under another title ("Bosworth" and "Victory at Bosworth", third audit,
        # 17 November 2026): same day, same year and at least three of the same words. The timeline's row stays.
        twin = next((t for t, w in same_day.get((md, y), []) if len(w & otd_words(te + " " + le)) >= 3), None) if y is not None else None
        if twin:
            if src and (md, y, twin) not in OTD_SRC:
                OTD_SRC[(md, y, twin)] = src[0]   # keep this row's sources on the row that stays
            continue
        if src:  # the row's sources (an optional 9th field): a § chip after its line on onthisday.html
            OTD_SRC[(md, y, te)] = src[0]
        if link.startswith("saint:"):
            link = saint_href(link[6:])
        era = era_of_year(y) if y is not None else "saints" if k == "feast" else "modern"
        pic = otd_pic(link, era, kind=k) if otd_own_page(k, te, link) else "i:" + OTD_ICON[k]
        rows.append([md, y, k, te, tc, le, lc, link, era, pic])
    for sid, (x, r) in SAINT.items():  # every other saint with a feast day on the Saints of Wales page
        if x["feast"] and sid not in covered:
            first = lambda t: t.split(". ")[0].rstrip(".") + "."
            link = saint_href(sid)
            rows.append([f'{x["feast"][1]:02d}-{x["feast"][0]:02d}', None, "feast", x["en"], x["cy"], first(x["nEn"]), first(x["nCy"]), link, "saints", otd_pic(link, "saints", kind="feast")])
    rows.sort(key=lambda r: (r[0], OTD_ORDER[r[2]], r[1] if r[1] is not None else -10 ** 6))
    for r in rows:  # an 11th field: the darkened picture behind a row with no picture of its own (src/panels.py THEMES)
        r.append(otd_bg(r))
    return rows


def theme_bg(text, seed=0):
    """A fitting background picture for a card with no picture of its own (src/panels.py THEMES), as a site path."""
    ref = PN.theme(text, seed)
    if ref.startswith("place:"):
        pic = card_pic(f"place-{ref[6:]}.html")
        return pic[0] if pic and not pic[0].startswith("http") else PN.url(PN.LAND[seed % len(PN.LAND)])
    return PN.url(ref)


def otd_bg(r):
    """The background of an On this day row on the home page: "" when the row's own picture serves (app.js uses it)."""
    if not r[9].startswith("i:") and not r[9].startswith("http"):
        return ""
    return theme_bg(f"{r[3]} | {r[5]}", zlib.crc32(r[3].encode()))


def otd_item(r, h=4):  # h=3 on the Today page, which has no day heading above (fourth site check)
    md, y, k, te, tc, le, lc, link, era = r[:9]
    tag = OTD_TAG.get(k)
    when = (f'<span class="y">{y}</span>' if y is not None else "") + (f'<span class="k">{bi(*tag)}</span>' if tag else "")
    title = bi(te, tc)
    if link:
        title = f'<a href="{e(link)}">{title}</a>'
    src = OTD_SRC.get((md, y, te))
    cite = f"[[cite:{src}]]" if src else ""  # the build turns it into a § source chip (src/cites.py)
    pic = r[9] if len(r) > 9 and r[9] else ""
    pic = otd_pic_html(pic if pic.startswith("i:") else TH.thumb(pic), "otd-pic otd-rp") if pic else ""
    return f'<li data-era="{era}" class="k-{k}{" has-pic" if pic else ""}"><p class="when">{when}</p><div><h{h}>{title}</h{h}><p>{bi(le, lc)}{cite}</p></div>{pic}</li>'


def otd_href(md):
    """The address of one day of On this day: its month's own page (site review, 4 Dec 2026, item 14: one 785 KB page became
    a short year page and twelve month pages). md is "MM-DD"."""
    return f"onthisday-{MONTHS[int(md[:2]) - 1][0].lower()}.html#d-{md}"


_OTD_TODAY_JS = (  # the "Today" chip: today's month page and day, or the next day with an entry (by the visitor's date)
    '<script>(function(){var b=document.getElementById("otd-today");if(!b)return;var n=new Date(),md=("0"+(n.getMonth()+1)).slice(-2)+"-"+("0"+n.getDate()).slice(-2),'
    'D=JSON.parse(b.getAttribute("data-days")),M=["january","february","march","april","may","june","july","august","september","october","november","december"],'
    'day=D.filter(function(x){return x>=md})[0]||D[0];b.href="onthisday-"+M[+day.slice(0,2)-1]+".html#d-"+day;'
    'if(window.hcRoute)b.href=window.hcRoute(b.getAttribute("href"));'
    'var el=document.getElementById("d-"+day);if(el)el.classList.add("is-today");'
    'if(day!==md){var c=document.documentElement.classList.contains("cy"),k=day.split("-"),'
    'N=c?["Ionawr","Chwefror","Mawrth","Ebrill","Mai","Mehefin","Gorffennaf","Awst","Medi","Hydref","Tachwedd","Rhagfyr"]:["January","February","March","April","May","June","July","August","September","October","November","December"];'
    'b.textContent=(c?"Y diwrnod nesaf â chofnod: ":"Next recorded day: ")+(+k[1])+" "+N[+k[0]-1]}'
    # an old link to the one long page (onthisday.html#d-11-13 or #m-11) goes on to that month's page
    '{var h=location.hash.match(/^#(?:d-(\\d\\d)-\\d\\d|m-(\\d\\d))$/);if(h&&document.getElementById("otd-hub")){var u="onthisday-"+M[+(h[1]||h[2])-1]+".html"+(h[1]?location.hash:"");location.replace(window.hcRoute?window.hcRoute(u):u)}}'
    '})()</script>\n')


def _otd_chips(by_day, here=None):
    days = json.dumps(sorted(by_day))
    chips = "".join(f'<a class="chip{" solid" if m == here else ""}" href="onthisday-{en.lower()}.html"{" aria-current=page" if m == here else ""}>{bi(en[:3], cy)}</a>'
                    for m, (en, cy) in enumerate(MONTHS))
    return (f'<section class="tight otd-jump"><div class="wrap"><div class="otd-chips"><a class="chip solid" id="otd-today" href="onthisday.html" data-days="{e(days)}">{bi("Today", "Heddiw")}</a>{chips}</div>'
            f'<p class="otd-share"><a href="today.html">{bi("Today’s picture to share on social media", "Llun heddiw i’w rannu ar y cyfryngau cymdeithasol")} →</a></p></div></section>')


def onthisday_pages():
    """onthisday.html (the year: every month with its count and a few of its dates) and onthisday-<month>.html (every
    day of that month in full)."""
    rows = otd_rows()
    by_day = {}
    for r in rows:
        by_day.setdefault(r[0], []).append(r)
    out = {}
    cards = ""
    for m, (en, cy) in enumerate(MONTHS):
        mm = f"{m + 1:02d}"
        mdays = [k for k in sorted(by_day) if k[:2] == mm]
        n_rows = sum(len(by_day[k]) for k in mdays)
        days = "".join(f'<article class="otd-day" id="d-{md}"><h3><span class="dn">{int(md[3:])}</span> {bi(en, cy)}</h3>'
                       f'<ul class="otd-list">{"".join(otd_item(r) for r in by_day[md])}</ul></article>' for md in mdays)
        prev_m, next_m = MONTHS[m - 1], MONTHS[(m + 1) % 12]
        pager = (f'<div class="pager"><a class="btn" href="onthisday-{prev_m[0].lower()}.html">← {bi(prev_m[0], prev_m[1])}</a>'
                 f'<a class="btn" href="onthisday.html">{bi("The whole year", "Y flwyddyn gyfan")}</a>'
                 f'<a class="btn" href="onthisday-{next_m[0].lower()}.html">{bi(next_m[0], next_m[1])} →</a></div>')
        main = (hero("medieval", f'<a href="index.html">{SITE}</a> / <a href="onthisday.html">{bi("On this day", "Ar y dydd hwn")}</a>', "book",
                     "On this day in Welsh history", "Ar y dydd hwn yn hanes Cymru", f"{en} in Welsh History", f"Mis {cy} yn hanes Cymru",
                     f"{n_rows} dates from the history of Wales across {len(mdays)} days of {en}: battles and treaties, saints’ days and old customs, births and deaths.",
                     f"{n_rows} o ddyddiadau o hanes Cymru ar draws {len(mdays)} o ddyddiau mis {cy}: brwydrau a chytundebau, gwyliau’r saint a hen arferion, genedigaethau a marwolaethau.", art="book")
                + _otd_chips(by_day, m)
                + f'<section class="otd-month" id="m-{mm}" aria-labelledby="mh-{mm}"><div class="wrap"><h2 class="sub-h" id="mh-{mm}">{bi(en, cy)}</h2><div class="otd-days">{days}</div></div></section>'
                + section(pager))
        name = f"onthisday-{en.lower()}.html"
        ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": f"On this day in Welsh history: {en}", "inLanguage": ["en", "cy"], "url": BASE_URL + name}
        out[name] = page(name, f"{en}: On this day in Welsh history · History of Wales", f"What happened on each day of {en} in the history of Wales: events, saints’ days, traditions, births and deaths, in English and Cymraeg.",
                         main, era="medieval", og_type="website", ld=ld, extra=_OTD_TODAY_JS, active="onthisday.html")
        first = [r for k in mdays for r in by_day[k] if r[2] == "ev" and r[1] is not None][:3]
        taste = "".join(f'<li><a href="{otd_href(r[0])}"><b>{int(r[0][3:])} {bi(en, cy)} {r[1]}</b> {bi(r[3], r[4])}</a></li>' for r in first)
        cards += (f'<article class="otd-mcard" id="m-{mm}"><h2 class="sub-h"><a href="onthisday-{en.lower()}.html">{bi(en, cy)}</a></h2>'
                  f'<p class="otd-mn">{bi(f"{n_rows} dates on {len(mdays)} days", f"{n_rows} o ddyddiadau ar {len(mdays)} o ddyddiau")}</p>'
                  + (f'<ul class="otd-taste">{taste}</ul>' if taste else "")
                  + f'<a class="btn" href="onthisday-{en.lower()}.html">{bi(f"Every day of {en}", f"Pob diwrnod ym mis {cy}")} →</a></article>')
    n_days = len(by_day)
    main = (hero("medieval", f'<a href="index.html">{SITE}</a>', "book", "A year of Welsh history", "Blwyddyn o hanes Cymru", "On this day in Welsh history", "Ar y dydd hwn yn hanes Cymru",
                 f"{len(rows)} dates from the history of Wales, across {n_days} days of the year: battles and treaties, saints’ days and old customs, and the births of the people who made Wales.",
                 f"{len(rows)} o ddyddiadau o hanes Cymru, ar draws {n_days} o ddyddiau’r flwyddyn: brwydrau a chytundebau, gwyliau’r saint a hen arferion, a geni’r bobl a wnaeth Gymru.", art="book")
            + _otd_chips(by_day)
            + f'<section class="otd-months" id="otd-hub"><div class="wrap"><div class="otd-mcards">{cards}</div></div></section>'
            + hub_read("onthisday.html"))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "On this day in Welsh history", "inLanguage": ["en", "cy"], "url": BASE_URL + "onthisday.html"}
    out["onthisday.html"] = page("onthisday.html", "On this day in Welsh history · History of Wales", "What happened on each day of the year in the history of Wales: events, saints’ days, traditions, births and deaths, in English and Cymraeg.",
                                 main, era="medieval", og_type="website", ld=ld, extra=_OTD_TODAY_JS)
    return out

# ---------- today's picture: the daily "On this day" post for social media (remade by the daily rebuild) ----------
def _today():
    import daily as _daily
    return _daily.wales_today()


TODAY = _today()
_KIND_RANK = {"ev": 0, "born": 1, "died": 2, "feast": 3, "custom": 3}


def today_pick():
    """Today's entries (or the next day that has some), best first: events with a page and a photo lead."""
    rows = otd_rows()
    md = TODAY.strftime("%m-%d")
    days = sorted({r[0] for r in rows})
    day = next((x for x in days if x >= md), days[0])
    todays = [r for r in rows if r[0] == day]
    todays.sort(key=lambda r: (_KIND_RANK.get(r[2], 4), not r[7], not (r[7] and card_photo(r[7].split("#")[0])), r[1] is None))
    return day, todays


def _today_text(day, r, lang):
    m, dnum = int(day[:2]), int(day[3:])
    mon = MONTHS[m - 1][0 if lang == "en" else 1]
    y = f" {r[1]}" if r[1] is not None else ""
    title, line = (r[3], r[5]) if lang == "en" else (r[4], r[6])
    url = BASE_URL + (r[7] if r[7] else "onthisday.html")
    if lang != "en":   # the Welsh text links the Welsh page (site check, 26 Nov 2026), not the English one
        import routes as _R
        pg, _, frag = (r[7] or "onthisday.html").partition("#")
        url = BASE_URL.rstrip("/") + _R.url_for("cy/" + pg) + ("#" + frag if frag else "")
    ahead = day != TODAY.strftime("%m-%d")   # no anniversary today: say it is coming up, never "on this day" (twelfth site check)
    if lang == "en":
        return f"{'Coming up in Welsh history' if ahead else 'On this day in Welsh history'}, {dnum} {mon}{y}: {title}.\n\n{line}\n\nRead more: {url}\n\n#WelshHistory #OnThisDay #HanesCymru #Wales"
    return f"{'I ddod yn hanes Cymru' if ahead else 'Ar y dydd hwn yn hanes Cymru'}, {dnum} {mon}{y}: {title}.\n\n{line}\n\nDarllenwch fwy: {url}\n\n#HanesCymru #ArYDyddHwn #Cymru #WelshHistory"


_SVG_IMG = re.compile(r'<svg\b[^>]*\brole="img"[^>]*>.*?</svg>', re.S)


def svg_group_role(page):
    """A map drawn as an SVG with links inside it says role="group", so screen readers reach each numbered pin; role="img"
    hides them (axe "nested-interactive", audit 14 Dec 2026: 42 pages). Plain picture maps keep role="img"."""
    if 'role="img"' not in page:
        return page
    return _SVG_IMG.sub(lambda m: m.group(0).replace('role="img"', 'role="group"', 1) if re.search(r"<a\b", m.group(0)) else m.group(0), page)


def today_page():
    day, todays = today_pick()
    r = todays[0]
    m, dnum = int(day[:2]), int(day[3:])
    stamp = TODAY.isoformat()

    def fig(lang, label):
        txt = _today_text(day, r, lang)
        # each button names its language, so a screen reader's list of buttons tells the two apart (review list 3, no. 59)
        _dl = ("Download the picture in English", "Lawrlwytho’r llun Saesneg") if lang == "en" else ("Download the picture in Cymraeg", "Lawrlwytho’r llun Cymraeg")
        _cp = ("Copy the English words", "Copïo’r geiriau Saesneg") if lang == "en" else ("Copy the Cymraeg words", "Copïo’r geiriau Cymraeg")
        return (f'<figure class="today-fig"><img src="share/today-{lang}.jpg?d={stamp}" width="1080" height="1080" alt="{e(txt.split(chr(10))[0])}" loading="lazy">'
                f'<figcaption><p class="eyebrow">{label}</p><textarea readonly rows="7" id="cap-{lang}" aria-label="{e(label)}" lang="{"en" if lang == "en" else "cy"}">{e(txt)}</textarea>'
                f'<p class="more-row"><a class="btn solid" href="share/today-{lang}.jpg?d={stamp}" download="hanes-cymru-{day}-{lang}.jpg" aria-label="{_dl[0]}‖{_dl[1]}">{bi("Download the picture", "Lawrlwytho’r llun")}</a>'
                f'<button type="button" class="btn" data-copytext="cap-{lang}" aria-label="{_cp[0]}‖{_cp[1]}">{bi("Copy the words", "Copïo’r geiriau")}</button>'
                + (f'<a class="btn" href="{e(r[7])}">{bi("Read the story", "Darllen yr hanes")} →</a>' if r[7] else "")   # review list 8, no. 189
                + '</p></figcaption></figure>')
    more = "".join(otd_item(x, 3) for x in todays[1:])
    tm, td = TODAY.month, TODAY.day
    note = ("" if day == TODAY.strftime("%m-%d") else section(f'<p class="today-note"><b>{bi(f"Nothing is recorded yet for {td} {MONTHS[tm - 1][0]}", f"Does dim wedi’i gofnodi eto ar gyfer {td} {MONTHS[tm - 1][1]}")}</b>, '
            f'{bi(f"so here is the next day in Welsh history, {dnum} {MONTHS[m - 1][0]}, ready to share ahead of time.", f"felly dyma’r diwrnod nesaf yn hanes Cymru, {dnum} {MONTHS[m - 1][1]}, yn barod i’w rannu ymlaen llaw.")}</p>', top=True))
    main = (hero(r[8] if r[8] in ERA else "medieval", f'<a href="index.html">{SITE}</a> / <a href="onthisday.html">{bi("On this day", "Ar y dydd hwn")}</a>', "book",
                 f"{dnum} {MONTHS[m - 1][0]}", f"{dnum} {MONTHS[m - 1][1]}", "Today’s picture to share", "Llun heddiw i’w rannu",
                 "A new picture every morning from On this day in Welsh history, in English and in Cymraeg, with the words ready to paste. Share it on Facebook, Instagram, X or WhatsApp.",
                 "Llun newydd bob bore o Ar y dydd hwn yn hanes Cymru, yn Saesneg ac yn Gymraeg, gyda’r geiriau’n barod i’w gludo. Rhannwch ef ar Facebook, Instagram, X neu WhatsApp.", art="book")
            + note + section(f'<div class="today-grid">{fig("en", "English")}{fig("cy", "Cymraeg")}</div>', top=not note)
            + (section(f'<ul class="otd-list">{more}</ul>', "Also on this day", "Hefyd ar y dydd hwn") if more else "")
            + section(f'<div class="pager"><a class="btn" href="onthisday.html">← {bi("The whole year", "Y flwyddyn gyfan")}</a></div>'))
    extra = ('<script>document.addEventListener("click",function(e){var b=e.target.closest("[data-copytext]");if(!b)return;var t=document.getElementById(b.dataset.copytext);'
             'var cy=document.documentElement.classList.contains("cy"),o=b.dataset.o||(b.dataset.o=b.innerHTML);t.focus();t.select();'
             'function say(ok){b.textContent=ok?(cy?"Wedi’i gopïo ✓":"Copied ✓"):(cy?"Methu copïo: mae’r geiriau wedi’u dewis, pwyswch Ctrl+C":"Could not copy: the words are selected, press Ctrl+C");setTimeout(function(){b.innerHTML=o},ok?1800:5000)}'
             'function old(){var ok=false;try{ok=document.execCommand("copy")}catch(x){}say(ok)}'
             'if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t.value).then(function(){say(true)},old)}else old()})</script>\n')
    return page("today.html", "Today’s picture to share · History of Wales", "A new picture every morning from On this day in Welsh history, ready to share on social media, in English and Cymraeg.",
                main, era=r[8] if r[8] in ERA else "medieval", og_type="website", extra=extra)


def make_today(out):
    day, todays = today_pick()
    r = todays[0]
    m, dnum = int(day[:2]), int(day[3:])
    photo = card_photo(r[7].split("#")[0]) if r[7] else None
    dragon = os.path.join(SRC, "static", "dragon-red.webp")
    col = COL.get(r[8], "#f26a62")
    for lang in ("en", "cy"):
        title, line = (r[3], r[5]) if lang == "en" else (r[4], r[6])
        ahead = day != TODAY.strftime("%m-%d")   # the picture says "Coming up" when today has no anniversary (twelfth site check)
        eyebrow = (("Coming up" if ahead else "On this day") if lang == "en" else ("I ddod" if ahead else "Ar y dydd hwn")) + (f" · {r[1]}" if r[1] is not None else "")
        CARDS.make_square(os.path.join(out, "share", f"today-{lang}.jpg"), eyebrow, f"{dnum} {MONTHS[m - 1][0 if lang == 'en' else 1]}", title, line, col, photo, dragon,
                          name="History of Wales" if lang == "en" else "Hanes Cymru")


# ---------- Wales in 10 minutes (src/story10.py): the whole story beside the changing map ----------
import story10 as S10  # noqa: E402

PLACE_BY_ID = {p["id"]: p for p in D.PLACES}


def _soften(d, step=7.0):
    """Turn the long straight cuts (the shire lines drawn by _split_la) into gently wandering borders, so the map looks drawn by
    hand. Each long edge is split into short pieces and nudged sideways by an amount that depends only on the edge's two ends,
    so the two areas either side of a border move it in exactly the same way and no gap opens between them."""
    import math
    out = []
    for poly in re.findall(r"M([^MZ]+)Z", d):
        p = [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+) (-?[\d.]+)", poly)]
        res = []
        for i, a in enumerate(p):
            b = p[(i + 1) % len(p)]
            res.append(a)
            L = math.dist(a, b)
            if L < 24:
                continue
            c0, c1 = (a, b) if a <= b else (b, a)
            h = (c0[0] * 12.9898 + c0[1] * 78.233 + c1[0] * 37.719 + c1[1] * 4.581) % 6.2832
            nx, ny = -(c1[1] - c0[1]) / L, (c1[0] - c0[0]) / L
            n = int(L // step)
            amp = min(7.0, L * 0.05)
            pts = []
            for j in range(1, n):
                t = j / n
                w = math.sin(math.pi * t) * amp * (0.65 * math.sin(t * 9.1 + h) + 0.35 * math.sin(t * 23.7 + 2 * h))
                pts.append((c0[0] + (c1[0] - c0[0]) * t + nx * w, c0[1] + (c1[1] - c0[1]) * t + ny * w))
            res.extend(pts if a == c0 else pts[::-1])
        out.append("M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in res) + " Z")
    return " ".join(out)


def wales_in_10_page():
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    kg = {x["id"]: x for x in D.KINGDOMS}
    stages = {"land": dict(en="Wales", cy="Cymru", groups=[["Wales", "Cymru", "#3d7a55", "*", ["", ""]]]),
              "first": dict(en="The oldest places", cy="Y lleoedd hynaf", groups=[["Wales", "Cymru", "#3d7a55", "*", ["", ""]]])}
    for st in S10.STEPS:
        if st[0] not in stages:
            if st[0] not in kg:
                raise SystemExit(f"src/story10.py: unknown map stage {st[0]!r}")
            x = kg[st[0]]
            stages[st[0]] = dict(en=x["en"], cy=x["cy"], groups=x["groups"])
    pins = {}
    for i, ids in S10.PINS.items():
        out = []
        for pid in ids:
            if pid not in PLACE_BY_ID:
                raise SystemExit(f"src/story10.py: unknown place {pid!r} in PINS")
            p = PLACE_BY_ID[pid]
            out.append([round((p["lon"] - minx) * k * sc), round((maxy - p["lat"]) * sc), p["en"], p["cy"], f"place-{pid}.html"])
        pins[i] = out
    n = len(S10.STEPS)
    steps = ""
    for i, (stage, when, ten, tcy, pen, pcy, links) in enumerate(S10.STEPS):
        h = "h1" if i == 0 else "h2"
        body = "".join(f"<p>{bi(a, b)}</p>" for a, b in zip(pen, pcy))
        more = "".join(f'<a href="{u}">{bi(a, b)} →</a>' for u, a, b in links)
        eyebrow = (f'<p class="eyebrow">{bi(when, re.sub(r"\bAD (\d[\d,]*)", r"\1 OC", when).replace("BC", "CC").replace("AD ", "").replace("today", "heddiw").replace("c. ", "tua "))}</p>' if when
                   else f'<p class="eyebrow">{bi("Wales in 10 minutes", "Cymru mewn 10 munud")}</p>')
        steps += (f'<article class="w10-step{" on" if i == 0 else ""}" data-i="{i}" data-stage="{stage}"><div class="w10-card">'
                  f'<span class="w10-n">{i + 1} / {n}</span>{eyebrow}<{h}>{bi(ten, tcy)}</{h}>{PX.small_fig(PX.W10[i]) if i < len(PX.W10) else ""}{body}'
                  + (f'<p class="w10-more">{more}</p>' if more else "")
                  + ('<p class="w10-hint" aria-hidden="true">↓ ' + bi("Scroll", "Sgroliwch") + "</p>" if i == 0 else "")
                  + "</div></article>")
    soft = {name: _soften(d) for name, d in la.items()}
    xs, ys = [], []
    for d in soft.values():
        for a, b in re.findall(r"(-?[\d.]+) (-?[\d.]+)", d):
            xs.append(float(a)); ys.append(float(b))
    x0, y0, x1, y1 = min(xs) - 70, min(ys) - 45, max(xs) + 70, max(ys) + 45
    vb = f"{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}"
    las = "".join(f'<path class="la" data-la="{e(name)}" d="{d}"/>' for name, d in soft.items())
    shapes = "".join(f'<path d="{d}"/>' for d in soft.values())
    sea_l = "".join(f'<text class="w10-sea-l" x="{x:.0f}" y="{y:.0f}">' + bi(en, cy, "tspan") + "</text>" for x, y, en, cy in [
        (x0 + 85, y0 + 40, "Irish Sea", "Môr Iwerddon"), (x0 + 95, (y0 + y1) / 2 + 20, "Cardigan Bay", "Bae Ceredigion"),
        (x0 + 150, y1 - 22, "Bristol Channel", "Môr Hafren"), (x1 - 62, (y0 + y1) / 2 - 60, "England", "Lloegr")])
    svg = (f'<svg class="w10-svg" viewBox="{vb}" role="img" aria-label="Map of Wales‖Map o Gymru"><defs>'
           f'<radialGradient id="w10-sea" cx="35%" cy="40%" r="80%"><stop offset="0" stop-color="#1d3346"/><stop offset="1" stop-color="#0d1621"/></radialGradient>'
           f'<pattern id="w10-waves" width="46" height="22" patternUnits="userSpaceOnUse"><path d="M0 11 q11.5 -7 23 0 t23 0" fill="none" stroke="#9cc3e0" stroke-opacity=".08" stroke-width="1.4"/></pattern>'
           f'<filter id="w10-blur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="9"/></filter>'
           f'<filter id="w10-grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".035 .05" numOctaves="4" seed="7"/>'
           f'<feColorMatrix values="0 0 0 0 1  0 0 0 0 .95  0 0 0 0 .85  0 0 0 -1.4 1.05"/></filter>'
           f'<clipPath id="w10-clip">{shapes}</clipPath></defs>'
           f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" fill="url(#w10-sea)"/>'
           f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" fill="url(#w10-waves)"/>{sea_l}'
           f'<g class="w10-glow" filter="url(#w10-blur)">{shapes}</g><g class="w10-shore">{shapes}</g>'
           f'<g class="w10-coast">{shapes}</g><g id="w10-las">{las}</g>'
           f'<rect class="w10-tex" clip-path="url(#w10-clip)" x="{x0:.0f}" y="{y0:.0f}" width="{x1 - x0:.0f}" height="{y1 - y0:.0f}" filter="url(#w10-grain)"/>'
           f'<g id="w10-pins"></g><g id="w10-labels"></g>'
           f'<g class="w10-compass" transform="translate({x1 - 42:.0f} {y0 + 48:.0f})"><path d="M0 -26 L7 0 L0 26 L-7 0Z"/><path class="n" d="M0 -26 L7 0 L-7 0Z"/><text y="-32">N</text></g></svg>')
    end = (f'<article class="w10-step w10-end" data-i="{n - 1}" data-stage="{S10.STEPS[-1][0]}"><div class="w10-card"><p class="eyebrow">{bi("You made it", "Da iawn")}</p>'
           f'<h2>{bi("Now go deeper", "Nawr ewch yn ddyfnach")}</h2><p>{bi("Every age has its own page, with the people, the places and the stories in full.", "Mae gan bob oes ei thudalen ei hun, gyda’r bobl, y lleoedd a’r straeon yn llawn.")}</p>'
           f'<p class="w10-more"><a href="index.html#chapters">{bi("The Twelve Ages", "Y Deuddeg Oes")} →</a><a href="timeline.html">{bi("The Timeline", "Y Llinell Amser")} →</a>'
           f'<a href="quiz.html">{bi("Test yourself", "Profwch eich hun")} →</a></p>{SHARE_BTN}</div></article>')
    main = (f'<div class="w10"><p class="crumbs wrap"><a href="index.html">{SITE}</a> / {bi("Wales in 10 minutes", "Cymru mewn 10 munud")}</p>'
            f'<div class="w10-grid"><div class="w10-map" aria-hidden="false"><div class="w10-bar"><i id="w10-bar"></i></div>{svg}'
            f'<p class="w10-stage" id="w10-stage" aria-live="polite"></p><p class="w10-places" id="w10-places"></p></div>'
            f'<div class="w10-steps">{steps}{end}</div></div></div>'
            f'<section class="tight w10-refs"><div class="wrap narrow">{refs_block("wales-in-10")}</div></section>')
    data = json.dumps(dict(stages=stages, pins=pins), ensure_ascii=False, separators=(",", ":"))
    extra = "<script>window.W10=" + data.replace("</", "<\\/") + ";</script><script>" + read("wales10.js") + "</script>\n"
    return page("wales-in-10.html", "Wales in 10 minutes · History of Wales",
                "The whole story of Wales in seventeen short steps, from the first people to the Senedd, told beside a map that changes as you scroll.",
                main, era="medieval", extra=extra)


style += read("wales10.css")
style += read("thennow.css")  # then and now sliders (src/thennow.py)
style += LWA.CSS  # the before-and-after map of the Laws in Wales Acts long read (src/lawsacts.py)
style += LLC.CSS  # the castle pins on the Llywelyn and the conquest maps (src/bk_llywelyn_conquest.py)


# ---------- kings and princes (src/royal.py) ----------
REALM = {r["id"]: r for r in RY.REALMS}


def cy_dates(s):
    return s.replace("fl. c. ", "fl. tua ").replace("c. ", "tua ").replace("d. ", "m. ")


def realm_title(r):
    return (f"Kings and princes of {r['en']}", f"Brenhinoedd a thywysogion {r['cy']}")


# person and place pages link back to every kingdom list they appear in
REALMS_OF = {}
for _r in RY.REALMS:
    for _x in _r["rulers"]:
        if _x["k"] == "r" and _x["link"]:
            REALMS_OF.setdefault(_x["link"], []).append(_r["id"])
    for _pid in _r["places"]:
        REALMS_OF.setdefault(f"place-{_pid}.html", []).append(_r["id"])


def realm_links(href):
    ids = list(dict.fromkeys(REALMS_OF.get(href, [])))
    if not ids:
        return ""
    return "".join(f'<a href="kings-{i}.html">{bi(*realm_title(REALM[i]))} →</a>' for i in ids)


def ruler_li(x, chips="", rid=""):
    link = x["link"]
    more = ""
    if link:
        more = f'<a class="wl" href="{link}">{e(x["name"])}</a>'
    note = f'<p>{bi(x["en"], x["cy"])}</p>' if x["en"] else ""
    links = more + (f'<div class="links">{chips}</div>' if chips else "")
    pic = row_pic(card_pic(link)) if (link or "").startswith("person-") else ""  # only a ruler with a picture of their own
    return (f'<li{f' id="{rid}"' if rid else ""} class="{" ".join(c for c in ("wl-card" if link else "", "key" if x["key"] else "", "has-pic" if pic else "") if c)}"><time>{bi(x["dates"], cy_dates(x["dates"]))}</time>'
            f'<div><h3>{e(x["name"])}</h3>{note}{links}</div>{pic}</li>')


def ruler_anchor(name, seen):
    """The anchor of a ruler on a kingdom page (kings-gwynedd.html#k-cadfan-ap-iago); search links to it."""
    a = "k-" + _ft_slug(name)
    n = 2
    while a in seen:
        a = f"k-{_ft_slug(name)}-{n}"
        n += 1
    seen.add(a)
    return a


def ruler_list(items):
    out, cur, seen = "", [], set()
    def flush():
        return f'<ol class="era-events royal">{"".join(cur)}</ol>' if cur else ""
    for x in items:
        if x["k"] == "h":
            out += flush(); cur = []
            out += f'<h2 class="sub-h royal-h">{bi(x["en"], x["cy"])}</h2>'
        elif x["k"] == "n":
            cur.append(f'<li class="gap"><time aria-hidden="true">· · ·</time><div><p>{bi(x["en"], x["cy"])}</p></div></li>')
        else:
            cur.append(ruler_li(x, rid=ruler_anchor(x["name"], seen)))
    return out + flush()


def realm_tile(r):
    n = sum(1 for x in r["rulers"] if x["k"] == "r")
    return (f'<a href="kings-{r["id"]}.html" data-era="{r["era"]}">{tile_pic(card_pic(f"kings-{r['id']}.html"), "crown")}'
            f'<span><b>{bi(r["en"], r["cy"])}</b><span>{bi(r["span"] + f" · {n} rulers", cy_dates(r["span"]) + f" · {n} o reolwyr")}</span></span></a>')


ROYAL_NOTE = bi("Dates marked c. are approximate. For the earliest kings the old royal genealogies and the charters of the Book of Llandaff are the main witnesses, and their dates are estimates. Where kings shared a kingdom, both are listed.",
                "Dyddiadau bras yw’r rhai a nodir ‘tua’. I’r brenhinoedd cynharaf, yr hen achau brenhinol a siarteri Llyfr Llandaf yw’r prif dystion, ac amcangyfrif yw eu dyddiadau. Lle rhannodd brenhinoedd deyrnas, rhestrir y ddau.")
ROYAL_CSS = """
.royal-h { margin-top: 2.6rem }
.era-events.royal li.gap { padding: .7rem 0 }
.era-events.royal li:target { scroll-margin-top: 6rem; background: color-mix(in srgb, var(--gold, #e8c65a) 12%, transparent); border-radius: 10px; outline: 1px solid color-mix(in srgb, var(--gold, #e8c65a) 45%, transparent); outline-offset: 4px }
.era-events.royal li.gap p { font-style: italic; color: var(--muted) }
.era-events.royal li.gap time { color: var(--muted) }
.era-events .links .chip { font-family: var(--f-mono); font-size: .75rem; color: var(--muted); border: 1px solid var(--line); border-radius: 99px; padding: .1rem .6rem; text-decoration: none }
.era-events .links .chip:hover { color: var(--ink); border-color: var(--c) }
.one-king { margin-top: 0 }
.one-king h2 { font-family: var(--f-display); font-weight: 400; font-size: clamp(1.8rem, 4vw, 2.6rem); line-height: 1.1 }
.one-king .go { font-weight: 700 }
.realm-links { display: flex; flex-wrap: wrap; gap: .5rem 1.2rem; margin: -.8rem 0 1.5rem; font-size: .95rem }
"""
style += ROYAL_CSS
CY_ORD = {1: "1af", 2: "2il", 3: "3ydd", 4: "4ydd", 5: "5ed", 6: "6ed", 7: "7fed", 8: "8fed", 9: "9fed", 10: "10fed", 11: "11eg", 12: "12fed",
          13: "13eg", 14: "14eg", 15: "15fed", 16: "16eg", 17: "17eg", 18: "18fed", 19: "19eg", 20: "20fed"}


def saints_btn(realm_id):
    reg = [x for x in SA.REGIONS if x["realm"] == realm_id]
    return "".join(f'<a class="btn" href="saints-{x["id"]}.html">{bi("Saints of " + x["en"], "Seintiau " + x["cy"])} →</a>' for x in reg)



def realm_page(r, i):
    t_en, t_cy = realm_title(r)
    nxt = RY.REALMS[(i + 1) % len(RY.REALMS)]
    places = [PLACE[p] for p in r["places"] if p in PLACE]
    main = (hero(r["era"], f'<a href="index.html">{SITE}</a> / <a href="kings.html">{bi("Kings and princes", "Brenhinoedd a thywysogion")}</a>', "crown",
                 r["span"], cy_dates(r["span"]), t_en, t_cy, r["subEn"], r["subCy"], art=r["art"])
            + section(NM.realm_box(r["id"], bi) + paras(r["introEn"], r["introCy"])
                      + (prose_bi(RR.ADD[r["id"]]["en"], RR.ADD[r["id"]]["cy"], "story prose") if r["id"] in RR.ADD else "") + ft_link_for_realm(r["id"]), top=True)
            + section(ruler_list(r["rulers"]) + f'<p class="note-box" style="margin-top:2rem">{ROYAL_NOTE}</p>', *(() if r["rulers"][0]["k"] == "h" else ("The rulers, in order", "Y rheolwyr, yn eu trefn")))
            + (section(f'<div class="era-places">{"".join(place_tile(p) for p in places)}</div>', "Places to visit", "Lleoedd i ymweld â nhw") if places else "")
            + section(f'<div class="pager"><a class="btn" href="kings.html">← {bi("All the kings and princes of Wales", "Holl frenhinoedd a thywysogion Cymru")}</a>{saints_btn(r["id"])}'
                      f'<a class="btn solid" href="kings-{nxt["id"]}.html">{bi(nxt["en"], nxt["cy"])} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t_en, "description": r["subEn"], "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page(f"kings-{r['id']}.html", f"{t_en} · History of Wales", f"Every king and prince of {r['en']}, in order with their dates. {r['subEn']}", main, era=r["era"], ld=ld, active="kings.html", track=f"kings:{r['id']}")


# where a ruler held several kingdoms, the entry shown in the combined list
HOME_REALM = {"Cunedda Wledig": "gwynedd", "Hywel Dda": "deheubarth", "Maredudd ab Owain": "deheubarth", "Rhydderch ab Iestyn": "glywysing", "Gruffudd ap Rhydderch": "gwent"}


def all_rulers():
    """Every ruler from every kingdom, once each, oldest first, with the kingdoms they ruled."""
    seen = {}
    for r in RY.REALMS:
        for x in r["rulers"]:
            if x["k"] != "r":
                continue
            k = x["name"]
            if k in seen:
                if r["id"] not in seen[k][1]:
                    seen[k][1].append(r["id"])
                if HOME_REALM.get(k) == r["id"]:
                    seen[k][0] = x
            else:
                seen[k] = [x, [r["id"]]]
    return sorted(seen.values(), key=lambda v: v[0]["y"])


def kings_page():
    def lst(items):
        return f'<ol class="era-events royal">{"".join(ruler_li(x) for x in items)}</ol>'
    every = ""
    cent = None
    cur = []
    for x, rids in all_rulers():
        c = int(x["y"]) // 100 + 1
        if c != cent:
            if cur:
                every += f'<ol class="era-events royal">{"".join(cur)}</ol>'
            cur = []
            cent = c
            every += f'<h3 class="sub-h royal-h" style="font-size:1.5rem">{bi(f"{c}th century", f"Y {CY_ORD.get(c, str(c))} ganrif")}</h3>'
        chips = "".join(f'<a class="chip" href="kings-{i}.html">{bi(REALM[i]["en"], REALM[i]["cy"])}</a>' for i in rids)
        cur.append(ruler_li(x, chips))
    every += f'<ol class="era-events royal">{"".join(cur)}</ol>' if cur else ""
    n_all = len(all_rulers())
    one = (f'<div class="behind one-king"><p class="eyebrow">{bi("1055–1063 · One king of all Wales", "1055–1063 · Un brenin ar Gymru gyfan")}</p>'
           f'<h2>{bi("Gruffudd ap Llywelyn, King of Wales", "Gruffudd ap Llywelyn, Brenin Cymru")}</h2>'
           + paras(RY.GRUFFUDD["en"], RY.GRUFFUDD["cy"]) +
           f'<p><a class="go" href="person-gruffudd-ap-llywelyn.html">{bi("Read his story", "Darllen ei hanes")} →</a> &nbsp; <a class="go" href="map.html#kingdoms">{bi("See his Wales on the kingdoms map", "Gweld ei Gymru ar fap y teyrnasoedd")} →</a> &nbsp; <a class="go" href="story-when-did-wales-become-a-country.html">{bi("When did Wales become a country?", "Pryd daeth Cymru’n wlad?")} →</a></p></div>')
    main = (hero("kings", f'<a href="index.html">{SITE}</a>', "crown", "c. 450–1415", "tua 450–1415", "Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru",
                 "For a thousand years Wales was a land of kingdoms. Great kings brought most of it together, one king ruled it all, and its princes carried the title Prince of Wales.",
                 "Am fil o flynyddoedd gwlad o deyrnasoedd oedd Cymru. Daeth brenhinoedd mawr â’r rhan fwyaf ohoni ynghyd, rheolodd un brenin y cyfan, a dygodd ei thywysogion y teitl Tywysog Cymru.", art="castle")
            + section(one, top=True)
            + section(lst(RY.MOST), "Kings who ruled most or all of Wales", "Brenhinoedd a reolodd y rhan fwyaf o Gymru neu’r cyfan ohoni")
            + section('<span id="princes"></span>' + lst(RY.PRINCES) + f'<p class="lede" style="margin-top:1.5rem">{bi(RY.CODA["en"], RY.CODA["cy"])} <a href="person-harri-tudur.html">{bi("Harri Tudur", "Harri Tudur")} →</a></p>', "Princes of Wales", "Tywysogion Cymru")
            + section(f'<div class="behind one-king wl-card"><p class="eyebrow">{bi("AD 400 – 1415 · The kingdoms side by side", "400 OC – 1415 · Y teyrnasoedd ochr yn ochr")}</p><h2>{bi("Who ruled Wales when?", "Pwy oedd yn rheoli Cymru, a phryd?")}</h2>'
                      f'<p>{bi("See every kingdom at once: a chart of Gwynedd, Powys, Deheubarth, Gwent and the rest through time, and century by century, who was ruling each of them.", "Gwelwch bob teyrnas ar unwaith: siart o Wynedd, Powys, Deheubarth, Gwent a’r lleill drwy’r canrifoedd, a ganrif wrth ganrif, pwy oedd yn rheoli pob un.")}</p>'
                      f'<a class="wl" href="kings-chart.html">{bi("Who ruled Wales when?", "Pwy oedd yn rheoli Cymru, a phryd?")}</a></div>')
            + section(f'<div class="behind one-king wl-card"><p class="eyebrow">{bi("1400 – 1416 · Long read", "1400 – 1416 · Erthygl")}</p><h2>{bi("Glyndŵr’s Daughters and Owain’s Last Years", "Merched Glyndŵr a Blynyddoedd Olaf Owain")}</h2>'
                      f'<p>{bi("Richard Monnington, Catherine Scudamore and the Herefordshire families of Owain Glyndŵr’s daughters, who sheltered the prince in his last years and keep the tradition of his grave at Monnington Straddel.", "Richard Monnington, Catherine Scudamore a theuluoedd merched Owain Glyndŵr yn swydd Henffordd, a roddodd loches i’r tywysog yn ei flynyddoedd olaf ac sy’n cadw traddodiad ei fedd ym Monnington Straddel.")}</p>'
                      f'<a class="wl" href="story-glyndwrs-daughters.html">{bi("Glyndŵr’s Daughters", "Merched Glyndŵr")}</a></div>')
            + section(f'<div class="behind one-king wl-card"><p class="eyebrow">{bi("AD 633 – today · Long read", "633 OC – heddiw · Erthygl")}</p><h2>{bi("When Did Wales Become a Country?", "Pryd Daeth Cymru’n Wlad?")}</h2>'
                      f'<p>{bi("Step by step, by the Cymry themselves: the name Cymry, Offa’s Dyke, one law under Hywel Dda, one king of all Wales, the Treaty of Montgomery in 1267, Owain Glyndŵr’s parliament and the Senedd.", "Gam wrth gam, gan y Cymry eu hunain: yr enw Cymry, Clawdd Offa, un gyfraith dan Hywel Dda, un brenin ar Gymru gyfan, Cytundeb Trefaldwyn yn 1267, senedd Owain Glyndŵr a’r Senedd.")}</p>'
                      f'<a class="wl" href="story-when-did-wales-become-a-country.html">{bi("When Did Wales Become a Country?", "Pryd Daeth Cymru’n Wlad?")}</a></div>')
            + section(f'<div class="behind one-king wl-card"><p class="eyebrow">{bi("Rhodri Mawr to Harri Tudur", "Rhodri Mawr i Harri Tudur")}</p><h2>{bi("Royal family trees", "Coed teulu brenhinol")}</h2>'
                      f'<p>{bi("The royal houses of Wales were one great family. See how Gwynedd, Deheubarth, Powys and Gwent married into one another, and how their blood came to the throne at Bosworth with Harri Tudur. Tap anyone to light up their line.", "Un teulu mawr oedd tai brenhinol Cymru. Gwelwch sut y priododd Gwynedd, Deheubarth, Powys a Gwent â’i gilydd, a sut y daeth eu gwaed i’r orsedd yn Bosworth gyda Harri Tudur. Tapiwch unrhyw un i oleuo’i linach.")}</p>'
                      f'<a class="wl" href="family-trees.html">{bi("Royal family trees", "Coed teulu brenhinol")}</a></div>')
            + section(f'<div class="behind one-king wl-card"><p class="eyebrow">{bi("Cyfraith Hywel · about 945 to 1542", "Cyfraith Hywel · tua 945 i 1542")}</p><h2>{bi("The Laws of Hywel Dda", "Cyfreithiau Hywel Dda")}</h2>'
                      f'<p>{bi("The kings of Wales ruled by a law of their own for six hundred years. Read how it was made at Whitland, what it said about crime, honour, marriage and land, and see the manuscripts that carried it.", "Rheolai brenhinoedd Cymru dan eu cyfraith eu hunain am chwe chan mlynedd. Darllenwch sut y’i lluniwyd yn Hendy-gwyn, beth a ddywedai am drosedd, anrhydedd, priodas a thir, a gwelwch y llawysgrifau a’i cariodd.")}</p>'
                      f'<a class="wl" href="laws.html">{bi("The Laws of Hywel Dda", "Cyfreithiau Hywel Dda")}</a></div>')
            + section(f'<div class="era-places">{"".join(realm_tile(r) for r in RY.REALMS if r.get("group") != "north")}</div>', "The kingdoms, one by one", "Y teyrnasoedd, fesul un")
            + section(f'<span id="old-north"></span><p class="lede" style="margin-bottom:1.5rem">{bi(RY.NORTH_INTRO["en"], RY.NORTH_INTRO["cy"])}</p><div class="era-places">{"".join(realm_tile(r) for r in RY.REALMS if r.get("group") == "north")}</div>', "The Old North: Yr Hen Ogledd", "Yr Hen Ogledd")
            + section(f'<p class="lede">{bi(f"All {n_all} kings, princes and lords on this site, from every kingdom, oldest first. Tap a kingdom to see its own line.", f"Pob un o’r {n_all} o frenhinoedd, tywysogion ac arglwyddi ar y wefan hon, o bob teyrnas, yr hynaf yn gyntaf. Tapiwch deyrnas i weld ei llinach ei hun.")}</p>'
                      + every + f'<p class="note-box" style="margin-top:2rem">{ROYAL_NOTE}</p>', "Every king and prince, in order", "Pob brenin a thywysog, yn eu trefn"))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Kings and princes of Wales", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("kings.html", "Kings and princes of Wales · History of Wales",
                "Every king and prince of Wales, kingdom by kingdom: Gwynedd, Powys, Deheubarth, Dyfed, Gwent, Glywysing and more, and Gruffudd ap Llywelyn, king of all Wales.",
                main, era="kings", ld=ld, og_type="website", active="kings.html", track="kings:all")


# ---------- royal family trees (src/trees.py) ----------
import re as _re


def _ft_slug(s):
    s = s.lower().replace("ŵ", "w").replace("â", "a").replace("ô", "o").replace("’", "")
    return _re.sub(r"[^a-z0-9]+", "-", s).strip("-")


# ---------- who ruled Wales when? (kings-chart.html, Ifan 19 Nov 2026) ----------
# Every kingdom side by side: a bar chart of the kingdoms through time, then the centuries down the page with each
# kingdom's rulers in that century. All the data is src/royal.py; nothing is typed in twice.
# a word on the chart beside a name whose dates alone don't say why it is there (review list 8, no. 183)
CHART_NOTE = {"Dafydd ap Llywelyn": ("Prince of Wales from 1244", "Tywysog Cymru o 1244")}
CHART_TOP = dict(id="wales", en="Over Wales: great kings and Princes of Wales", cy="Dros Gymru: brenhinoedd mawr a Thywysogion Cymru")


def _chart_years(dates):
    """'c. 500–534' -> (500, 534); 'fl. c. 450' -> (450, 450); '1400–c. 1415' -> (1400, 1415)."""
    n = [int(v) for v in _re.findall(r"\d{3,4}", dates)]
    return (n[0], n[-1]) if n else (None, None)


def chart_page():
    people = {}
    for p in D.PEOPLE:
        people.setdefault(p[3], f"person-{p[0]}.html")

    def href(x, rid, anchor):
        if (x["link"] or "").startswith("person-"):
            return x["link"]
        return people.get(x["name"]) or people.get(x["name"].split(" (")[0]) or f"kings-{rid}.html#{anchor}"

    lanes = [dict(r=CHART_TOP, rulers=[(x, x["link"] or "kings.html") for x in RY.MOST + RY.PRINCES if x["name"] != "The Lord Rhys"])]
    for r in RY.REALMS:
        seen, rows = set(), []
        for x in r["rulers"]:
            if x["k"] == "r":
                rows.append((x, href(x, r["id"], ruler_anchor(x["name"], seen))))
        lanes.append(dict(r=r, rulers=rows))
    # the bar chart: every kingdom from its first king to its last, AD 400 to 1420
    lo, hi = 400, 1420
    def pc(y):
        return f"{max(0, min(100, (y - lo) * 100 / (hi - lo))):.2f}%"
    axis = "".join(f'<span style="left:{pc(y)}">{bi(f"AD {y}" if y < 1000 else str(y), f"{y} OC" if y < 1000 else str(y))}</span>' for y in (400, 600, 800, 1000, 1200, 1400))
    bars, last_grp = "", None
    for ln in lanes[1:]:
        r = ln["r"]
        grp = r.get("group") or "wales"
        if grp != last_grp and grp == "north":
            bars += f'<p class="rc-grp">{bi("The Old North: Yr Hen Ogledd", "Yr Hen Ogledd")}</p>'
        last_grp = grp
        a, b = _chart_years(r["span"])
        ticks = "".join(f'<i style="left:{(_chart_years(x["dates"])[0] - a) * 100 / max(1, b - a):.2f}%"></i>' for x, _h in ln["rulers"] if a <= (_chart_years(x["dates"])[0] or a) <= b)
        bars += (f'<a class="rc-row" href="kings-{r["id"]}.html" data-era="{r["era"]}"><b>{bi(r["en"], r["cy"])} <small>{bi(r["span"], cy_dates(r["span"]))}</small></b>'
                 f'<span class="rc-track"><span class="rc-bar" style="left:{pc(a)};width:calc({pc(b)} - {pc(a)})">{ticks}</span></span></a>')
    one = f'<span class="rc-ov" aria-hidden="true"><span class="rc-one" style="left:{pc(1055)};width:calc({pc(1063)} - {pc(1055)})" title="1055–1063"></span></span>'
    chart = (f'<div class="rc-chart" role="group" aria-label="{e("The kingdoms of Wales through time, AD 400 to 1415: a link to each kingdom‖Teyrnasoedd Cymru dros amser, 400 OC hyd 1415: dolen i bob teyrnas")}">'
             f'<div class="rc-axis" aria-hidden="true">{axis}</div><div class="rc-rows">{one}{bars}</div></div>'
             f'<p class="rc-key"><span class="rc-k1"></span>{bi("a kingdom, from its first king to its last; each mark is a new reign", "teyrnas, o’i brenin cyntaf i’w olaf; mae pob marc yn deyrnasiad newydd")}'
             f'<span class="rc-k2"></span>{bi("1055–1063: Gruffudd ap Llywelyn, one king of all Wales", "1055–1063: Gruffudd ap Llywelyn, un brenin ar Gymru gyfan")}</p>')
    # the centuries, down the page
    cents = {}
    for ln in lanes:
        for x, h in ln["rulers"]:
            a, b = _chart_years(x["dates"])
            if a is None:
                continue
            if b > a and b % 100 == 0:
                b -= 1
            for c in range(a // 100, b // 100 + 1):
                cents.setdefault(c, {}).setdefault(ln["r"]["id"], []).append((x, h))
    order = [ln["r"] for ln in lanes]
    blocks, jump = "", ""
    for c in sorted(cents):
        era = AG12.era_of_year(c * 100 + 50)
        n = c + 1
        span_en = f"AD {c * 100}–{c * 100 + 99}" if c < 10 else f"{c * 100}–{c * 100 + 99}"
        span_cy = f"{c * 100}–{c * 100 + 99} OC" if c < 10 else f"{c * 100}–{c * 100 + 99}"
        cards = ""
        for r in order:
            rows = cents[c].get(r["id"])
            if not rows:
                continue
            k = r.get("group") or r["id"]
            head = (f'<a href="kings-{r["id"]}.html">{bi(r["en"], r["cy"])}</a>' if r["id"] != "wales" else f'<a href="kings.html">{bi("Over Wales", "Dros Gymru")}</a>')
            lis = "".join(f'<li{" class=key" if x["key"] else ""}><time>{bi(x["dates"], cy_dates(x["dates"]))}</time><a href="{h}">{e(x["name"])}</a>'
                          + (f' <small>{bi(*CHART_NOTE[x["name"]])}</small>' if r["id"] == "wales" and x["name"] in CHART_NOTE else "") + '</li>'
                          for x, h in sorted(rows, key=lambda v: v[0]["y"]))
            cards += f'<div class="rc-card" data-k="{k}" data-era="{r.get("era", "kings")}"><h4>{head}</h4><ol>{lis}</ol></div>'
        blocks += (f'<div class="rc-cent" id="c{n}" data-era="{era}"><h3><span>{bi(span_en, span_cy)} · {bi(ERA[era]["en"], ERA[era]["cy"])}</span>'
                   f'{bi(f"The {n}th century", f"Y {CY_ORD.get(n, str(n))} ganrif")}</h3><div class="rc-grid">{cards}</div></div>')
        jump += f'<a class="chip" href="kings-chart.html#c{n}">{bi(span_en if c < 10 else f"{c * 100}s", span_cy)}</a>'
    chips = (f'<button type="button" class="chip" data-k="" aria-pressed="true">{bi("All", "Y cyfan")}</button>'
             f'<button type="button" class="chip" data-k="wales" aria-pressed="false">{bi("Over Wales", "Dros Gymru")}</button>'
             + "".join(f'<button type="button" class="chip" data-k="{r["id"]}" aria-pressed="false">{bi(r["en"], r["cy"])}</button>' for r in RY.REALMS if r.get("group") != "north")
             + f'<button type="button" class="chip" data-k="north" aria-pressed="false">{bi("The Old North", "Yr Hen Ogledd")}</button>')
    intro_en = [
        "For a thousand years Wales was a land of kingdoms. Gwynedd held the north-west, Powys the middle and the east, Dyfed and Ceredigion the south-west, which came together as Deheubarth, and Gwent, Glywysing and Brycheiniog the south-east. Each had kings of its own, and many of them reigned at the same time. Their names come down to us in the old royal genealogies, the charters of the Book of Llandaff and the chronicles, and Peter Bartrum gathered them all into his great work on the families of Wales.[[cite:fam-bartrum]]",
        "Again and again a great king drew the kingdoms together. Rhodri Mawr held Gwynedd, Powys and Seisyllwg, and the Annals of Ulster called him king of Wales when he killed the Viking leader Horm in 856.[[cite:au-856]] Gerald of Wales wrote that Rhodri’s three sons shared North Wales, Powys and South Wales between them.[[cite:gerald-desc-2]] Hywel Dda joined the south and the north again, and in 1055 Gruffudd ap Llywelyn became master of the whole of Wales.[[cite:b3d-lloyd2-hereford]] After 1100 the rulers of Gwynedd, Powys and Deheubarth were princes, and the Chronicle of the Princes follows them year by year to 1282.[[cite:brut-jones]]",
        "This page sets all of them side by side, so you can see who was ruling each part of Wales at any time. The first chart shows each kingdom as a bar through the centuries. Below it the centuries run down the page, and in each one every kingdom lists its rulers. Tap a name to read that ruler’s story, or a kingdom to see its whole line in order, and use the buttons to follow one kingdom down the centuries.",
    ]
    intro_cy = [
        "Am fil o flynyddoedd gwlad o deyrnasoedd oedd Cymru. Gwynedd oedd yn y gogledd-orllewin, Powys yn y canol a’r dwyrain, Dyfed a Cheredigion yn y de-orllewin, a ddaeth ynghyd yn Ddeheubarth, a Gwent, Glywysing a Brycheiniog yn y de-ddwyrain. Roedd gan bob un ei brenhinoedd ei hun, a theyrnasai llawer ohonynt yr un pryd. Daw eu henwau atom yn yr hen achau brenhinol, siarteri Llyfr Llandaf a’r croniclau, a chasglodd Peter Bartrum hwy i gyd yn ei waith mawr ar deuluoedd Cymru.[[cite:fam-bartrum]]",
        "Dro ar ôl tro daeth brenin mawr â’r teyrnasoedd ynghyd. Daliai Rhodri Mawr Wynedd, Powys a Seisyllwg, a galwodd Annalau Ulster ef yn frenin Cymru pan laddodd Horm, arweinydd y Llychlynwyr, yn 856.[[cite:au-856]] Ysgrifennodd Gerallt Gymro i dri mab Rhodri rannu’r Gogledd, Powys a’r De rhyngddynt.[[cite:gerald-desc-2]] Unodd Hywel Dda y de a’r gogledd eto, ac yn 1055 daeth Gruffudd ap Llywelyn yn feistr ar Gymru gyfan.[[cite:b3d-lloyd2-hereford]] Wedi 1100 tywysogion oedd rheolwyr Gwynedd, Powys a Deheubarth, ac mae Brut y Tywysogion yn eu dilyn flwyddyn wrth flwyddyn hyd 1282.[[cite:brut-jones]]",
        "Mae’r dudalen hon yn eu gosod i gyd ochr yn ochr, fel y gallwch weld pwy oedd yn rheoli pob rhan o Gymru ar unrhyw adeg. Mae’r siart cyntaf yn dangos pob teyrnas fel bar drwy’r canrifoedd. Oddi tano mae’r canrifoedd yn rhedeg i lawr y dudalen, ac ym mhob un mae pob teyrnas yn rhestru ei rheolwyr. Tapiwch enw i ddarllen hanes y rheolwr hwnnw, neu deyrnas i weld ei llinach gyfan yn ei threfn, a defnyddiwch y botymau i ddilyn un deyrnas i lawr y canrifoedd.",
    ]
    main = (hero("kings", f'<a href="index.html">{SITE}</a> / <a href="kings.html">{bi("Kings and princes", "Brenhinoedd a thywysogion")}</a>', "crown",
                 "AD 400 – 1415", "400 OC – 1415", "Who ruled Wales when?", "Pwy oedd yn rheoli Cymru, a phryd?",
                 "Every Welsh kingdom side by side, century by century: who held Gwynedd, Powys, Deheubarth, Gwent and the rest at the same time.",
                 "Pob teyrnas yng Nghymru ochr yn ochr, ganrif wrth ganrif: pwy oedd yn dal Gwynedd, Powys, Deheubarth, Gwent a’r lleill yr un pryd.", art="castle")
            + section(prose_bi(intro_en, intro_cy, "story prose"), top=True)
            + section(chart, "The kingdoms through time", "Y teyrnasoedd drwy’r canrifoedd")
            + section(f'<p class="lede">{bi("Pick a century, or follow one kingdom down the page.", "Dewiswch ganrif, neu dilynwch un deyrnas i lawr y dudalen.")}</p>'
                      f'<nav class="chips rc-jump" aria-label="Centuries‖Canrifoedd">{jump}</nav>'
                      f'<div class="chips rc-pick" role="group" aria-label="Kingdom‖Teyrnas">{chips}</div><div id="rc-cents">{blocks}</div>'
                      f'<p class="note-box" style="margin-top:2rem">{ROYAL_NOTE}</p>', "Century by century", "Ganrif wrth ganrif")
            + section(f'<div class="pager"><a class="btn" href="kings.html">← {bi("Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")}</a>'
                      f'<a class="btn" href="map.html#kingdoms">{bi("The kingdoms map", "Map y teyrnasoedd")} →</a>'
                      f'<a class="btn solid" href="family-trees.html">{bi("Royal family trees", "Coed teulu brenhinol")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Who ruled Wales when?", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("kings-chart.html", "Who ruled Wales when? The kingdoms side by side · History of Wales",
                "A chart of the Welsh kingdoms and their rulers over time: Gwynedd, Powys, Deheubarth, Gwent, Glywysing, Brycheiniog and the Old North, century by century, AD 400 to 1415.",
                main, era="kings", ld=ld, og_type="article", active="kings.html", track="kings:chart", extra=RC_JS,
                cy=("Pwy oedd yn rheoli Cymru, a phryd? · Hanes Cymru", "Siart o deyrnasoedd Cymru a’u rheolwyr drwy’r canrifoedd, o 400 OC hyd 1415."))


RC_JS = r"""<script>(function(){var bs=document.querySelectorAll(".rc-pick .chip");bs.forEach(function(b){b.addEventListener("click",function(){var k=b.getAttribute("data-k");
bs.forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
document.querySelectorAll(".rc-card").forEach(function(c){c.hidden=!!k&&c.getAttribute("data-k")!==k});
document.querySelectorAll(".rc-cent").forEach(function(s){s.hidden=!s.querySelector(".rc-card:not([hidden])");
var a=document.querySelector('.rc-jump a[href$="#'+s.id+'"]');if(a)a.hidden=s.hidden})})})})();</script>"""
RC_CSS = """
.rc-chart { position: relative; margin: 1rem 0 .6rem }
.rc-axis { position: relative; height: 1.4rem; margin-left: var(--rc-l, 0); font: .72rem var(--f-mono); color: var(--muted) }
.rc-axis > span { position: absolute; transform: translateX(-50%); white-space: nowrap }
.rc-axis > span:first-child { transform: none } .rc-axis > span:last-child { transform: translateX(-100%) }
.rc-rows { position: relative; display: grid; gap: .55rem }
.rc-row { display: grid; gap: .25rem; text-decoration: none; color: var(--ink) }
.rc-row b { font-weight: 600; font-size: .92rem } .rc-row small { font: .72rem var(--f-mono); color: var(--muted); margin-left: .35rem }
.rc-track { position: relative; height: .9rem; border-radius: 99px; background: color-mix(in srgb, var(--ink) 7%, transparent) }
.rc-bar { position: absolute; top: 0; bottom: 0; border-radius: 99px; background: var(--c, var(--gold, #e8c65a)); opacity: .85; overflow: hidden; min-width: 6px }
.rc-bar i { position: absolute; top: 0; bottom: 0; width: 1px; background: rgba(0,0,0,.35) }
.rc-row:hover .rc-bar { opacity: 1 } .rc-row:hover b { text-decoration: underline }
.rc-ov { position: absolute; top: 0; bottom: 0; left: var(--rc-l, 0); right: 0; pointer-events: none; z-index: 1 }
.rc-one { position: absolute; top: -.3rem; bottom: -.3rem; background: color-mix(in srgb, var(--gold, #e8c65a) 30%, transparent); border-left: 1px solid var(--gold, #e8c65a); border-right: 1px solid var(--gold, #e8c65a); pointer-events: none; min-width: 3px }
.rc-grp { font: .78rem var(--f-mono); text-transform: uppercase; letter-spacing: .08em; color: var(--muted); margin: 1rem 0 0 }
.rc-key { display: flex; flex-wrap: wrap; align-items: center; gap: .4rem .6rem; font-size: .85rem; color: var(--muted) }
.rc-k1, .rc-k2 { display: inline-block; width: 1.4rem; height: .7rem; border-radius: 99px; background: var(--gold, #e8c65a) }
.rc-k2 { border-radius: 2px; background: color-mix(in srgb, var(--gold, #e8c65a) 30%, transparent); border: 1px solid var(--gold, #e8c65a); margin-left: .6rem }
.rc-jump, .rc-pick { display: flex; flex-wrap: wrap; gap: .45rem; margin: .8rem 0 }
.rc-pick { margin-bottom: 1.6rem } .rc-pick .chip[aria-pressed="true"] { background: var(--gold, #e8c65a); border-color: var(--gold, #e8c65a); color: #1a1a1a }
.rc-jump .chip { font-size: .8rem; padding: .3rem .75rem } .rc-jump .chip[hidden] { display: none }
.rc-cent { scroll-margin-top: 5rem; margin-top: 2.2rem }
.rc-cent h3 { font-family: var(--f-display); font-weight: 400; font-size: 1.6rem; margin: 0 0 .9rem; display: grid; gap: .2rem }
.rc-cent h3 > span:first-child { font: .75rem var(--f-mono); letter-spacing: .06em; text-transform: uppercase; color: var(--c, var(--muted)) }
.rc-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(14rem, 1fr)); gap: .8rem }
.rc-card { border: 1px solid var(--line); border-top: 3px solid var(--c, var(--gold, #e8c65a)); border-radius: 12px; padding: .75rem .85rem .6rem; background: color-mix(in srgb, var(--ink) 3%, transparent) }
.rc-card h4 { margin: 0 0 .45rem; font-size: 1rem } .rc-card h4 a { color: var(--ink); text-decoration: none } .rc-card h4 a:hover { text-decoration: underline }
.rc-card ol { list-style: none; margin: 0; padding: 0; display: grid; gap: .35rem }
.rc-card li { display: grid; gap: .05rem; font-size: .9rem; line-height: 1.3 }
.rc-card li time { font: .7rem var(--f-mono); color: var(--muted) }
.rc-card li a { color: var(--ink) } .rc-card li.key a { font-weight: 700 }
@media (min-width: 760px) {
  .rc-chart { --rc-l: 15rem }
  .rc-row { grid-template-columns: 14rem 1fr; gap: 1rem; align-items: center }
  .rc-row b { text-align: right } .rc-row small { display: block; margin: 0 }
  .rc-grp { margin-left: 15rem }
}
@media (max-width: 759px) {
  .rc-grid { grid-template-columns: 1fr 1fr; gap: .55rem }
  .rc-card { padding: .6rem .65rem .5rem } .rc-card li { font-size: .84rem }
  .rc-jump .chip, .rc-pick .chip { font-size: .78rem; padding: .28rem .7rem }
}
"""
style += RC_CSS


FT_IDS = {}       # node id -> node
FT_PERSON = {}    # person-x.html -> node id (first place the person appears with a link)
FT_TREE_OF = {}   # node id -> tree id


def _ft_index():
    def walk(n, tid):
        n["id"] = n["id"] or _ft_slug(n["name"][0])
        assert n["id"] not in FT_IDS, n["id"]
        FT_IDS[n["id"]] = n
        FT_TREE_OF[n["id"]] = tid
        if n["link"]:
            FT_PERSON.setdefault(n["link"], n["id"])
        for k in n["kids"]:
            walk(k, tid)
    for t in TR.TREES:
        walk(t["root"], t["id"])


_ft_index()
FT_GEN = {"glyndyfrdwy": 2, "gwent-kings": 0}  # gap rows: how many generations they stand for (0 = not known)


def ft_href(a):
    a = a.lstrip("#")
    return f"#ft-{a}" if a in FT_IDS else f"#{a}"


def ft_card(n):
    crown = '<svg class="ft-crown" aria-hidden="true"><use href="#i-crown"/></svg>' if n["crown"] else ""
    d = f'<span class="ft-d">{bi(n["dates"], cy_dates(n["dates"]))}</span>' if n["dates"] else ""
    role = f'<span class="ft-role">{bi(*n["role"])}</span>' if n["role"][0] else ""
    note = f'<p class="ft-note">{bi(*n["note"])}</p>' if n["note"][0] else ""
    links = ""
    if n["link"]:
        links += f'<a href="{n["link"]}">{bi("Read more", "Darllen mwy")} →</a>'
    if n["goto"]:
        a, en, cy = n["goto"]
        links += f'<a class="ft-go" href="{ft_href(a)}">↪ {bi(en, cy)}</a>'
    links = f'<span class="ft-links">{links}</span>' if links else ""
    g = FT_GEN.get(n["id"], 1)
    return (f'<div class="ft-card{" crown" if n["crown"] else ""}{" gap" if n["gap"] else ""}" id="ft-{n["id"]}" data-en="{e(n["name"][0])}" data-cy="{e(n["name"][1])}" data-g="{g}">'
            f'{d}<button type="button" class="ft-nm" aria-label="{e(n["name"][0])}: show the line‖{e(n["name"][1])}: dangos y llinach">{crown}{bi(*n["name"])}</button>{role}{note}{links}</div>')


def ft_node(n):
    kids = n["kids"]
    sub = ""
    if kids:
        sub = f'<ul class="ft-kids{" one" if len(kids) == 1 else ""}">{"".join(ft_node(k) for k in kids)}</ul>'
    return f'<li class="ft-n">{ft_card(n)}{sub}</li>'


FT_CSS = """
.ft-jump { display: flex; flex-wrap: wrap; gap: .5rem; margin-top: 1.4rem }
.ft-jump a { font: 500 .8rem var(--f-mono); color: var(--ink); text-decoration: none; border: 1px solid var(--line); border-radius: 99px; padding: .35rem .85rem; background: var(--card) }
.ft-jump a:hover { border-color: var(--gold); color: var(--gold) }
.ft-how { display: flex; flex-wrap: wrap; gap: .4rem 1.4rem; margin-top: 1.2rem; font-size: .9rem; color: var(--muted) }
.ft-how svg { width: 1em; height: 1em; vertical-align: -.12em; fill: var(--gold); color: var(--gold) }
.ft-sec .lede { max-width: 46rem }
.ft-tog { background: transparent; color: var(--ink); border: 1px solid var(--line); border-radius: 99px; padding: .2rem .8rem; font: inherit; font-size: .85rem; cursor: pointer }
.ft-tog[aria-pressed="true"] { border-color: var(--gold); color: var(--gold) }
.ft-compact .ft-note, .ft-compact .ft-role { display: none }
.ft-sec .realm-links { margin: .2rem 0 1.6rem }
.ft-tree { --ind: .3rem; --arm: .75rem; margin-top: 1.4rem }
.ft, .ft-kids { list-style: none; margin: 0; padding: 0 }
.ft-kids { padding-left: var(--ind) }
.ft-kids > li { position: relative; padding: .55rem 0 0 var(--arm) }
.ft-kids > li::before { content: ""; position: absolute; left: 0; top: 0; bottom: 0; border-left: 2px solid color-mix(in srgb, var(--c) 45%, var(--line)) }
.ft-kids > li:last-child::before { bottom: auto; height: 1.75rem }
.ft-kids > li::after { content: ""; position: absolute; left: 0; top: 1.75rem; width: var(--arm); border-top: 2px solid color-mix(in srgb, var(--c) 45%, var(--line)) }
.ft-kids.one { padding-left: 0 }
.ft-kids.one > li { padding: 1.1rem 0 0 }
.ft-kids.one > li::before { left: calc(var(--ind) + var(--arm) / 2); height: 1.1rem; bottom: auto }
.ft-kids.one > li::after { display: none }
.ft-card { position: relative; max-width: 36rem; background: var(--card); border: 1px solid var(--line); border-radius: 14px; padding: .65rem .9rem .7rem; cursor: pointer;
  transition: opacity .3s, border-color .3s, box-shadow .3s; scroll-margin-top: 6rem }
.ft-card.crown { border-color: var(--edge); border-left: 3px solid var(--c) }
.ft-card.gap { background: transparent; border-style: dashed }
.ft-card.gap .ft-nm { font-style: italic; color: var(--muted) }
.ft-d { display: block; font: 500 .75rem var(--f-mono); letter-spacing: .05em; color: var(--muted) }
.ft-nm { all: unset; display: inline; cursor: pointer; font-family: var(--f-display); font-size: 1.22rem; line-height: 1.2; color: var(--ink); word-spacing: .04em }
.ft-nm:focus-visible { outline: 2px solid var(--gold); outline-offset: 3px; border-radius: 4px }
.ft-crown { width: .9em; height: .9em; margin-right: .3em; vertical-align: -.08em; color: var(--gold); fill: var(--gold) }
.ft-role { display: block; font-size: .85rem; color: var(--c); margin-top: .1rem }
.ft-note { margin: .35rem 0 0; font-size: .9rem; line-height: 1.55; color: #c9ccd4 }
.ft-links { display: flex; flex-wrap: wrap; gap: .2rem 1rem; margin-top: .4rem; font-size: .85rem }
.ft-links a { font-weight: 600 }
.ft-tree.tracing .ft-card:not(.lit) { background: transparent; border-color: var(--line) }  /* the other names stay readable (4.5:1): no fading, only a plainer card (audit, 28 Nov 2026) */
.ft-card.lit { border-color: var(--gold); border-width: 2px; box-shadow: 0 0 0 2px var(--gold), 0 6px 26px rgba(232,198,90,.22) }
.ft-tree.tracing .ft-kids > li:has(> .ft-card.lit)::before, .ft-tree.tracing .ft-kids > li:has(> .ft-card.lit)::after { border-color: var(--gold); border-width: 3px }
.ft-card.me { box-shadow: 0 0 0 2px var(--gold), 0 8px 34px rgba(232,198,90,.3) }
.ft-card:target { animation: ftpulse 2.2s var(--ease) 1 }
@keyframes ftpulse { 0%, 60% { box-shadow: 0 0 0 3px var(--gold) } 100% { box-shadow: none } }
.ft-bar { position: fixed; left: 50%; bottom: max(1rem, env(safe-area-inset-bottom)); transform: translateX(-50%); z-index: 40; width: min(34rem, calc(100% - 2rem));
  display: flex; gap: .8rem; align-items: center; background: #1d2333; border: 1px solid var(--gold); border-radius: 16px; padding: .7rem .8rem .7rem 1rem; box-shadow: 0 10px 40px rgba(0,0,0,.5); font-size: .92rem }
.ft-bar[hidden] { display: none }
.ft-bar p { margin: 0; flex: 1; line-height: 1.4 }
.ft-bar button { flex: none; background: transparent; color: var(--ink); border: 1px solid var(--line); border-radius: 99px; padding: .3rem .8rem; font: inherit; cursor: pointer }
.ft-wed { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 16rem), 1fr)); gap: .9rem; margin-top: 1.2rem }
.ft-wed a { display: grid; gap: .45rem; align-content: start; text-decoration: none; color: var(--ink); background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 1rem 1.1rem; transition: transform .3s var(--ease), border-color .2s }
.ft-wed a:hover { transform: translateY(-3px); border-color: var(--gold) }
.ft-wed .hs { display: flex; align-items: center; gap: .45rem; font: 600 .75rem var(--f-mono); letter-spacing: .06em; text-transform: uppercase; color: var(--gold) }
.ft-wed .hs i { font-style: normal; color: var(--muted) }
.ft-wed p { margin: 0; font-size: .92rem; line-height: 1.55; color: #c9ccd4 }
.road { display: grid; gap: 0 1.2rem; margin-top: 1.6rem; grid-template-columns: 1fr;
  grid-template-areas: "t" "r" "j1" "m" "l" "j2" "e" }
.rd-col h3 { font: 600 .75rem var(--f-mono); letter-spacing: .06em; text-transform: uppercase; color: var(--gold); margin: 1.4rem 0 .6rem; text-align: center }
.rd-chain { list-style: none; margin: 0 auto; padding: 0; max-width: 21rem; display: grid; gap: 1.2rem }
.rd-chain li { position: relative; background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: .5rem .8rem; text-align: center }
.rd-chain li + li::before { content: ""; position: absolute; left: 50%; top: -1.25rem; height: 1.2rem; border-left: 2px solid var(--gold); opacity: .7 }
.rd-chain li.gap { background: transparent; border-style: dashed; font-style: italic; color: var(--muted); font-size: .88rem }
.rd-chain b { display: block; font-family: var(--f-display); font-weight: 400; font-size: 1.1rem; line-height: 1.2 }
.rd-chain b a { color: var(--ink); text-decoration: none; border-bottom: 1px solid color-mix(in srgb, var(--gold) 55%, transparent) }
.rd-chain .dt { display: block; font: 500 .75rem var(--f-mono); color: var(--muted) }
.rd-chain small { display: block; font-size: .8rem; color: #c9ccd4; margin-top: .1rem }
.rd-join { position: relative; text-align: center; padding: 1.4rem 0 1.2rem; color: var(--gold); font-size: .9rem; font-style: italic }
.rd-join::before { content: "↓"; display: block; font-style: normal; font-size: 1.2rem; line-height: 1; margin-bottom: .3rem }
.rd-end { text-align: center; margin-top: .4rem; background: radial-gradient(ellipse at 50% 0, rgba(232,198,90,.14), transparent 70%), var(--card); border: 1px solid var(--gold); border-radius: 20px; padding: 1.4rem 1.2rem }
.rd-end h3 { font-family: var(--f-display); font-weight: 400; font-size: clamp(1.5rem, 3.4vw, 2.2rem); line-height: 1.15; margin: 0 0 .5rem }
.rd-end p { max-width: 40rem; margin: .4rem auto 0; color: #d0d3da; line-height: 1.65 }
.rd-kids { display: flex; flex-wrap: wrap; justify-content: center; gap: .6rem; margin-top: 1rem }
.rd-kids > span { border: 1px solid var(--line); border-radius: 99px; padding: .3rem .9rem; font-size: .88rem; background: var(--slate) }
@media (min-width: 860px) {
  .ft-tree { --ind: 1.1rem; --arm: 1.3rem }
  .road { grid-template-columns: 1fr 1fr 1fr 1fr; grid-template-areas: "t r l l" "j1 j1 l l" "m m l l" "j2 j2 j2 j2" "e e e e" }
  .rd-join { padding-top: 2.6rem }
  .rd-join::before { content: ""; position: absolute; top: 0; left: 25%; right: 25%; height: 1.1rem; margin: 0; border: 2px solid var(--gold); border-top: 0; border-radius: 0 0 14px 14px; opacity: .8 }
  .rd-join::after { content: ""; position: absolute; top: 1.1rem; left: 50%; height: 1.3rem; border-left: 2px solid var(--gold); opacity: .8 }
  .rd-join.j2 { padding-top: 3rem }
  .rd-join.j2::after { height: 1.7rem }
  .rd-col.l .rd-chain { gap: 1.2rem }
}
@media print { .ft-bar { display: none !important } .ft-tree.tracing .ft-card { opacity: 1 } }
"""
style += FT_CSS

FT_JS = r"""<script>(function(){var bar=document.getElementById("ft-bar"),msg=document.getElementById("ft-msg"),cur=null;
function cy(){return document.documentElement.classList.contains("cy")}
function clear(){document.querySelectorAll(".ft-tree.tracing").forEach(function(t){t.classList.remove("tracing")});document.querySelectorAll(".ft-card.lit").forEach(function(c){c.classList.remove("lit","me")});bar.hidden=true;cur=null}
function trace(c,quiet){clear();var t=c.closest(".ft-tree");if(!t)return;var li=c.parentElement,n=0,known=!c.classList.contains("gap")||+c.dataset.g>0,root=c;c.classList.add("me");
while(li&&li.classList.contains("ft-n")){var k=li.firstElementChild;k.classList.add("lit");root=k;if(k!==c){var g=+k.dataset.g;if(!g)known=false;n+=g}li=li.parentElement.closest(".ft-n")}
t.classList.add("tracing");cur=c;var w=cy(),nm=c.dataset[w?"cy":"en"],rn=root.dataset[w?"cy":"en"];
msg.textContent=c===root?(w?nm+": sylfaenydd y llinach hon.":nm+": the founder of this line."):(known?(w?nm+": "+n+" cenhedlaeth ar ôl "+rn+".":nm+": "+n+(n===1?" generation":" generations")+" from "+rn+"."):(w?nm+", o linach "+rn+".":nm+", of the line of "+rn+"."));
bar.hidden=false;if(c.id)setH(c.id)}
document.addEventListener("click",function(ev){var tg=ev.target.closest("#ft-compact");if(tg){var on=document.body.classList.toggle("ft-compact");tg.setAttribute("aria-pressed",on);return}if(ev.target.closest("#ft-clear")){clear();setH("");return}if(ev.target.closest("a"))return;var c=ev.target.closest(".ft-card");if(c){if(c===cur){clear()}else trace(c)}});
document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&cur){clear();setH("")}});
/* the person picked is kept in the address (#id), and Clear, Escape and Back keep it in step (review list 6, no. 111) */
function setH(id){var now=location.hash.slice(1);if(now===id)return;var o=now&&document.getElementById(now);if(!id&&now&&!(o&&o.classList.contains("ft-card")))return;try{history.replaceState(null,"",location.pathname+location.search+(id?"#"+id:""))}catch(e){}}
function fromHash(){var h=location.hash.slice(1);if(!h){if(cur)clear();return}var c=document.getElementById(h);if(c&&c.classList.contains("ft-card"))trace(c)}
addEventListener("hashchange",fromHash);fromHash();
var lb=document.getElementById("lang-cy"),le=document.getElementById("lang-en");[lb,le].forEach(function(b){b&&b.addEventListener("click",function(){if(cur)trace(cur)})});})();</script>
"""


def ft_road():
    R = TR.ROAD
    def step(s):
        en, cy, dates, nen, ncy, link = s
        if dates is None:
            return f'<li class="gap">{bi(en, cy)}</li>'
        nm = bi(en, cy)
        if link:
            nm = f'<a href="{ft_href(link) if link.startswith("#") else link}">{nm}</a>'
        return (f'<li><b>{nm}</b>' + (f'<span class="dt">{bi(dates, cy_dates(dates))}</span>' if dates else "")
                + (f'<small>{bi(nen, ncy)}</small>' if nen else "") + "</li>")
    def col(key, area):
        c = R[key]
        return f'<div class="rd-col {area}" style="grid-area:{area}"><h3>{bi(c["en"], c["cy"])}</h3><ol class="rd-chain">{"".join(step(s) for s in c["steps"])}</ol></div>'
    joined = f'<div class="rd-col m" style="grid-area:m"><ol class="rd-chain">{"".join(step(s) for s in R["joined"])}</ol></div>'
    j1 = f'<p class="rd-join" style="grid-area:j1">{bi("Tudur ap Goronwy married Marged ferch Tomas", "Priododd Tudur ap Goronwy â Marged ferch Tomas")}</p>'
    j2 = f'<p class="rd-join j2" style="grid-area:j2">{bi("Harri Tudur married Elizabeth of York, 18 January 1486", "Priododd Harri Tudur ag Elisabeth o Efrog, 18 Ionawr 1486")}</p>'
    kids = [("Arthur, Prince of Wales", "Arthur, Tywysog Cymru"), ("Margaret, Queen of Scots", "Marged, Brenhines yr Alban"), ("Henry VIII", "Harri VIII"), ("Mary, Queen of France", "Mari, Brenhines Ffrainc")]
    end = (f'<div class="rd-end" style="grid-area:e"><h3>{bi("Three lines meet on the throne", "Tair llinach yn cwrdd ar yr orsedd")}</h3>'
           f'<p>{bi("In the children of Harri Tudur and Elizabeth of York, the blood of Llywelyn Fawr, of the Lord Rhys and of Ednyfed Fychan came together. Their daughter Margaret was the great-grandmother of James VI and I, and every king and queen since 1603 descends from her, and so from the royal houses of Wales.", "Ym mhlant Harri Tudur ac Elisabeth o Efrog, daeth gwaed Llywelyn Fawr, yr Arglwydd Rhys ac Ednyfed Fychan ynghyd. Eu merch Marged oedd hen fam-gu Iago VI a I, ac mae pob brenin a brenhines ers 1603 yn disgyn ohoni hi, ac felly o dai brenhinol Cymru.")}</p>'
           f'<div class="rd-kids">{"".join(f"<span>{bi(a, b)}</span>" for a, b in kids)}</div></div>')
    return f'<div class="road">{col("tudur", "t")}{col("rhys", "r")}{j1}{joined}{col("llywelyn", "l")}{j2}{end}</div>'


FT_REALM_TREE = {"gwynedd": "gwynedd", "deheubarth": "deheubarth", "ceredigion": "deheubarth", "powys": "powys", "glywysing": "gwent", "gwent": "gwent",
                 "rheged": "coeling", "gododdin": "coeling", "elfed": "coeling", "efrog": "coeling", "ystrad-clud": "dyfnwal"}
FT_TREE = {t["id"]: t for t in TR.TREES}


def ft_link_for_realm(rid):
    t = FT_TREE.get(FT_REALM_TREE.get(rid, ""))
    if not t:
        return ""
    return f'<p class="realm-links" style="margin-top:1.4rem"><a href="family-trees.html#tree-{t["id"]}">{bi("Family tree of " + t["en"].split(": ")[-1], "Coeden deulu " + t["cy"].split(": ")[-1])} →</a></p>'


def ft_link_for_person(href):
    i = FT_PERSON.get(href)
    return f'<a href="family-trees.html#ft-{i}">{bi("In the royal family trees", "Yn y coed teulu brenhinol")} →</a>' if i else ""


def family_trees_page():
    jump = "".join(f'<a href="#tree-{t["id"]}">{bi(t["en"].split(":")[0], t["cy"].split(":")[0])}</a>' for t in TR.TREES)
    jump += f'<a href="#marriages">{bi("The marriages", "Y priodasau")}</a><a href="#bosworth">{bi("The road to Bosworth", "Y ffordd i Bosworth")}</a>'
    how = (f'<p class="ft-how"><span><svg aria-hidden="true"><use href="#i-crown"/></svg> {bi("ruled a kingdom", "rheolodd deyrnas")}</span>'
           f'<span>{bi("Tap a name to light up the line back to the founder", "Tapiwch enw i oleuo’r llinach yn ôl at y sylfaenydd")}</span>'
           f'<span>↪ {bi("the same family in another tree", "yr un teulu mewn coeden arall")}</span>'
           f'<button type="button" class="ft-tog" id="ft-compact" aria-pressed="false">{bi("Names only", "Enwau yn unig")}</button></p>')
    intro = paras(["Wales was ruled for six hundred years by a handful of royal houses, and they were one great family. Rhodri Mawr’s sons founded the houses of Gwynedd and Deheubarth; his great-great-granddaughter Angharad was the mother of the first king of the house of Powys. Princes married princesses from the other kingdoms again and again, so that Llywelyn Fawr, the Lord Rhys and Owain Glyndŵr were all cousins many times over.",
                   "Then, in 1485, a grandson of Owain Tudur of Ynys Môn, with the blood of Deheubarth in his veins, won the crown at Bosworth under the red dragon. These trees follow the lines that carried the crown, from Rhodri Mawr to Harri Tudur."],
                  ["Am chwe chan mlynedd rheolwyd Cymru gan lond llaw o dai brenhinol, ac un teulu mawr oedden nhw. Sefydlodd meibion Rhodri Mawr dai Gwynedd a Deheubarth; ei or-or-wyres Angharad oedd mam brenin cyntaf tŷ Powys. Priododd tywysogion â thywysogesau o’r teyrnasoedd eraill dro ar ôl tro, fel bod Llywelyn Fawr, yr Arglwydd Rhys ac Owain Glyndŵr i gyd yn gefndryd lawer gwaith drosodd.",
                   "Yna, yn 1485, enillodd ŵyr i Owain Tudur o Ynys Môn, a gwaed Deheubarth yn ei wythiennau, y goron yn Bosworth dan y ddraig goch. Mae’r coed hyn yn dilyn y llinachau a ddygodd y goron, o Rhodri Mawr i Harri Tudur."])
    trees = ""
    for t in TR.TREES:
        kl = f'<p class="realm-links"><a href="kings-{t["realm"]}.html">{bi(*realm_title(REALM[t["realm"]]))}, {bi("in order", "yn eu trefn")} →</a></p>' if t["realm"] else ""
        trees += (f'<section class="tight ft-sec" id="tree-{t["id"]}" data-era="{t["era"]}"><div class="wrap"><h2 class="sub-h">{bi(t["en"], t["cy"])}</h2>'
                  f'<p class="lede">{bi(t["introEn"], t["introCy"])}</p>{kl}<div class="ft-tree"><ul class="ft">{ft_node(t["root"])}</ul></div></div></section>')
    wed = "".join(f'<a href="{ft_href(a)}"><span class="hs">{e(x)} <i>+</i> {e(y)}</span><p>{bi(en, cy)}</p></a>' for x, y, en, cy, a in TR.MARRIAGES)
    note = bi("The trees follow the medieval Welsh royal genealogies, such as those in Harley MS 3859 and Jesus College MS 20, and the chronicles. For the early generations they are the only witness, and dates marked c. are estimates. Not every child is shown: the trees follow the lines that carried the crown and the marriages that joined the houses.",
              "Mae’r coed yn dilyn achau brenhinol Cymreig yr Oesoedd Canol, megis y rhai yn llawysgrif Harley 3859 a llawysgrif Coleg Iesu 20, a’r croniclau. I’r cenedlaethau cynnar hwy yw’r unig dyst, ac amcangyfrif yw’r dyddiadau a nodir ‘tua’. Ni ddangosir pob plentyn: mae’r coed yn dilyn y llinachau a ddygodd y goron a’r priodasau a unodd y tai.")
    main = (hero("kings", f'<a href="index.html">{SITE}</a> / <a href="kings.html">{bi("Kings and princes", "Brenhinoedd a thywysogion")}</a>', "crown",
                 # the trees reach back to Coel Hen (fl. c. 400), so the dates and the first words say so (review list 6, no. 110)
                 "c. AD 400–1603", "tua 400 OC–1603", "Royal family trees of Wales", "Coed teulu brenhinol Cymru",
                 "From Coel Hen and the Men of the North, through Rhodri Mawr, to Harri Tudur: how the royal houses of Gwynedd, Deheubarth and Powys ran on for six hundred years, married into one another, and came to the throne at Bosworth.",
                 "O Coel Hen a Gwŷr y Gogledd, drwy Rhodri Mawr, i Harri Tudur: sut y parhaodd tai brenhinol Gwynedd, Deheubarth a Phowys am chwe chan mlynedd, priodi â’i gilydd, a dod i’r orsedd yn Bosworth.", art="castle")
            + section(intro + how + f'<nav class="ft-jump" aria-label="Trees">{jump}</nav>', top=True)
            + trees
            + f'<section class="tight" id="marriages"><div class="wrap"><h2 class="sub-h">{bi("One family: the marriages that joined the houses", "Un teulu: y priodasau a unodd y tai")}</h2>'
              f'<p class="lede">{bi("Tap a marriage to find it in the trees.", "Tapiwch briodas i’w chanfod yn y coed.")}</p><div class="ft-wed">{wed}</div></div></section>'
            + f'<section class="tight" id="bosworth" data-era="tudor"><div class="wrap"><h2 class="sub-h">{bi("The road to Bosworth", "Y ffordd i Bosworth")}</h2>'
              f'<p class="lede">{bi("Three Welsh lines that met in Harri Tudur and his children: the Tudors of Penmynydd, the house of Dinefwr, and Llywelyn Fawr’s daughter Gwladus Ddu.", "Tair llinach Gymreig a gyfarfu yn Harri Tudur a’i blant: Tuduriaid Penmynydd, tŷ Dinefwr, a Gwladus Ddu, merch Llywelyn Fawr.")}</p>{ft_road()}</div></section>'
            + section(f'<p class="note-box">{note}</p>')
            + section(f'<div class="pager"><a class="btn" href="kings.html">← {bi("Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")}</a>'
                      f'<a class="btn solid" href="person-harri-tudur.html">{bi("Harri Tudur", "Harri Tudur")} →</a></div>')
            + f'<div class="ft-bar" id="ft-bar" role="status" hidden><p id="ft-msg"></p><button type="button" id="ft-clear">{bi("Clear", "Clirio")}</button></div>')
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Royal family trees of Wales", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("family-trees.html", "Royal family trees of Wales · History of Wales",
                "Family trees of the royal houses of Wales: Gwynedd, Deheubarth, Powys, Gwent and the Tudors, from Rhodri Mawr to Harri Tudur, and the marriages that joined them.",
                main, era="kings", ld=ld, og_type="website", active="kings.html", track="kings:trees", extra=FT_JS)

# ---------- Welsh word of the day and beginner's phrases (src/cymraeg.py, src/welsh.js) ----------
AUDIO_DIR = os.path.join(SRC, "static", "audio")
AUDIO_FILES = sorted(f[:-4] for f in os.listdir(AUDIO_DIR) if f.endswith(".mp3")) if os.path.isdir(AUDIO_DIR) else []
LL_CREDITS = json.loads(read("audio_credits.json")) if os.path.exists(os.path.join(SRC, "audio_credits.json")) else {}
HEAR_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9H4z" fill="currentColor"/>'
            '<path d="M16 8.5a5 5 0 0 1 0 7M18.5 6a8.5 8.5 0 0 1 0 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>')


# ---------- the place-name decoder (src/placenames.py, src/placenames.js), on the home page and towns.html ----------
import placenames as PNM  # noqa: E402


def _pn_ver():
    import hashlib
    h = hashlib.md5()
    for f in ("placenames.py", "placenames.js", "ref_towns.py", "towns_more.py", "town_long.py"):
        with open(os.path.join(SRC, f), "rb") as fh:
            h.update(fh.read())
    return h.hexdigest()[:10]


PN_VER = _pn_ver()  # changes whenever the words or the decoder change, so browsers fetch the new copy
PN_SCRIPT = f'<script src="placenames.js?v={PN_VER}" defer></script>\n'


def placenames_js():
    """The decoder's words, every town in towns.html (so a whole name can be matched), then the decoder itself."""
    towns = [[r["en"], r["cy"], r["mEn"], r["mCy"], r["id"], 1 if TOWNP.has_page(r["id"]) else 0] for r in RP.town_rows()]
    return "var PND = " + json.dumps(PNM.data(towns), ensure_ascii=False, separators=(",", ":")) + ";\n" + JSMIN.minify(read("placenames.js"))


def welsh_js():
    """The daily word: every word, a fixed shuffled order for ordinary days, and the fixed days."""
    import random
    ids = [w[0] for w in CYM.WORDS]
    assert len(set(ids)) == len(ids), "word ids in src/cymraeg.py must be unique"
    idx = {k: i for i, k in enumerate(ids)}
    fixed = {d: idx[k] for d, k in CYM.FIXED_DAYS.items()}
    order = [i for i in range(len(ids)) if i not in set(fixed.values())]
    random.Random(1176).shuffle(order)  # seeded, so the order only changes when words are added
    data = dict(W=[list(w) for w in CYM.WORDS], ORDER=order, DAYS=fixed, AUDIO=AUDIO_FILES)
    return "var CYW = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n" + JSMIN.minify(read("welsh.js"))


# welsh.js?v= is a fingerprint of the script the build makes, so it changes whenever src/welsh.js, the words or the recordings do
# (second 30 Nov 2026 review: the file changed but kept v=5, and the offline helper kept serving the old copy).
import jsmin as JSMIN  # noqa: E402
import hashlib as _hl  # noqa: E402
WELSH_JS_VER = _hl.md5(welsh_js().encode("utf-8")).hexdigest()[:10]
WELSH_SCRIPT = f'<script src="welsh.js?v={WELSH_JS_VER}" defer></script>\n'


def hear_btn(text, guide):
    return f'<button type="button" class="hear" data-hear="{e(text)}" data-guide="{e(guide)}" aria-label="{e("Hear it: " + text + "‖Gwrando: " + text)}">{HEAR_SVG}</button>'


def welsh_page():
    jump = "".join(f'<a class="chip" href="#{s[0]}">{bi(s[1], s[2])}</a>' for s in CYM.PHRASES)
    secs = ""
    for sid, ten, tcy, ien, icy, items in CYM.PHRASES:
        lis = "".join(f'<li><b lang="cy">{e(cy)}</b><span class="say">{e(say)}</span><span class="mean" lang="en">{e(en)}</span>{hear_btn(cy, say)}</li>' for cy, say, en in items)
        secs += (f'<div class="cyw-sec" id="{sid}"><h3>{bi(ten, tcy)}</h3><p>{bi(ien, icy)}</p>'
                 f'<ul class="phr{" nums" if sid in ("numbers", "days") else ""}">{lis}</ul></div>')
    # a Hear button beside each example word that has a real recording (review list 8, no. 186)
    letters = "".join(f'<div><b lang="cy">{e(l)}</b><p><span>{bi(en, cy)}</span><em>{bi("as in", "fel yn")} <i lang="cy">{e(ex)}</i>'
                      f'{hear_btn(ex, CYM.say_of(ex)) if _audio_slug(ex) in AUDIO_FILES else ""}</em></p></div>' for l, en, cy, ex in CYM.LETTERS)  # the word's sound-it-out guide, not its spelling (review list 9, no. 222)
    credits = ""
    if CYM.AUDIO_CREDITS:
        credits = "<p>" + bi("Recordings:", "Recordiadau:") + " " + "; ".join(f'{e(f)}: <a href="{e(u)}">{e(who)}</a>, {e(lic)}' for f, (who, lic, u) in CYM.AUDIO_CREDITS.items()) + "</p>"
    if LL_CREDITS:  # real speakers (tools/fetch_audio.py), grouped by speaker; then the Welsh voice (tools/make_voice.py)
        by, made = {}, []
        for k, c in LL_CREDITS.items():
            if k not in AUDIO_FILES:
                continue
            if c.get("kind") == "voice":
                made.append(c)
            else:
                by.setdefault((c["speaker"], c["licence"]), []).append(c)
        n = sum(len(v) for v in by.values())
        if by:
            credits += ("<details class=\"cyw-credits\" id=\"voices\" open><summary>" + bi(f"Real Welsh voices: {n} recordings from Lingua Libre, with thanks to the speakers",
                                                                         f"Lleisiau Cymraeg go iawn: {n} o recordiadau o Lingua Libre, gyda diolch i’r siaradwyr") + "</summary><p>"
                        + "</p><p>".join(f'<b>{e(who)}</b> ({e(lic)}): ' + ", ".join(f'<a href="{e(c["page"])}" lang="cy">{e(c["text"])}</a>' for c in sorted(cs, key=lambda c: c["text"].lower()))
                                         for (who, lic), cs in sorted(by.items(), key=lambda x: -len(x[1]))) + "</p>")
            if made:
                c0 = made[0]
                credits += ("<p>" + bi(f"The other {len(made)} words and phrases are spoken by a Welsh computer voice trained by Bangor University’s language technology unit (techiaith), run with the open Piper speech engine",
                                       f"Mae’r {len(made)} o eiriau ac ymadroddion eraill yn cael eu dweud gan lais cyfrifiadur Cymraeg a hyfforddwyd gan Uned Technolegau Iaith Prifysgol Bangor (techiaith), drwy’r peiriant lleferydd agored Piper")
                            + f' (<a href="https://huggingface.co/datasets/techiaith/bu-tts-cy-en">BU-TTS</a>, {e(c0.get("licence", "").replace("CC-BY", "CC BY"))}; <a href="{e(c0["page"])}">Piper</a>). '
                            + bi("A real speaker’s recording replaces it whenever one is shared on Lingua Libre.", "Daw recordiad siaradwr go iawn yn ei le pan rennir un ar Lingua Libre.") + "</p>")
            credits += "</details>"
    note = (f'<div class="cyw-note"><p>{bi("Every speaker button plays real Welsh: a Welsh speaker’s own recording where one has been shared on Lingua Libre, and otherwise Bangor University’s Welsh voice. You hear the same sound on every phone and computer.", "Mae pob botwm sain yn chwarae Cymraeg go iawn: recordiad siaradwr Cymraeg lle mae un wedi’i rannu ar Lingua Libre, a llais Cymraeg Prifysgol Bangor fel arall. Rydych chi’n clywed yr un sain ar bob ffôn a chyfrifiadur.")}</p>'
            f'<p>{bi("In the sound guides, capital letters show the stressed syllable, kh is the ch of loch, and hl is the Welsh ll.", "Yn y canllawiau sain, mae priflythrennau’n dangos y sillaf acennog, kh yw ch yn loch, a hl yw’r ll Gymraeg.")}</p>{credits}</div>')
    main = (hero("modern", f'<a href="index.html">{SITE}</a> / <a href="index.html#language">{bi("Language", "Iaith")}</a>', "book", "Speak a little Cymraeg", "Siaradwch ychydig o Gymraeg",
                 "Learn Welsh", "Dysgu Cymraeg",
                 "The language of Taliesin, Hywel Dda and Glyndŵr is spoken every day in Wales. Start with a word a day and the phrases every visitor needs.",
                 "Mae iaith Taliesin, Hywel Dda a Glyndŵr i’w chlywed bob dydd yng Nghymru. Dechreuwch gyda gair y dydd a’r ymadroddion y mae pob ymwelydd eu hangen.", art="book")
            # without scripts: the message in both languages, and eight words to begin with in place of the day's word (review list 8, no. 187)
            + section('<div class="wotd" data-wotd aria-live="polite"><noscript><p>' + bi("The word of the day needs JavaScript. Here are eight words to begin with:", "Mae angen JavaScript ar gyfer gair y dydd. Dyma wyth gair i ddechrau:") + '</p><ul class="cyw-week">'
                      + "".join(f'<li><b lang="cy">{e(w[0])}</b> <span class="say">{e(w[2])}</span> <span>{bi(w[3], w[3])}</span></li>' for w in CYM.WORDS[:8]) + '</ul></noscript></div>', top=True)
            + section(f'<ul class="cyw-week" data-wotd-week></ul>', "The last seven days", "Y saith diwrnod diwethaf")
            + section(f'<p class="lede" style="margin-bottom:1.4rem">{bi("Welsh is spelt the way it sounds. Learn these few letters and you can say any place name in Wales. The stress almost always falls on the last syllable but one.", "Mae’r Gymraeg yn cael ei sillafu fel y mae’n swnio. Dysgwch y llythrennau hyn a gallwch ddweud unrhyw enw lle yng Nghymru. Mae’r acen bron bob amser ar y sillaf olaf ond un.")}</p><div class="letters">{letters}</div>',
                      "How Welsh sounds", "Sut mae’r Gymraeg yn swnio")
            + section(f'<div class="chips cyw-jump">{jump}</div>{secs}', "Beginner’s phrases", "Ymadroddion i ddechreuwyr")
            + section(note + f'<p class="more-row" style="margin-top:2rem"><a class="btn" href="index.html#language">{bi("Place-name decoder", "Datgodiwr enwau lleoedd")} →</a> '
                      f'<a class="btn" href="story-language.html">{bi("How the language survived", "Sut y goroesodd yr iaith")} →</a> <a class="btn" href="pairs.html">{bi("Word pairs game", "Gêm parau geiriau")} →</a> '
                      f'<a class="btn" href="story-welsh-names-return.html">{bi("The Welsh names of the mountains", "Enwau Cymraeg y mynyddoedd")} →</a></p>'))
    return page("welsh.html", "Learn Welsh · History of Wales", "A Welsh word of the day with its history, and the beginner’s phrases every visitor to Wales needs, with sound guides.",
                main, era="modern", og_type="website", active="welsh.html", extra=WELSH_SCRIPT)
# ---------- saints of Wales (src/saints.py) ----------
SREG = {r["id"]: r for r in SA.REGIONS}
SAINT = {x["id"]: (x, r) for r in SA.REGIONS for x in r["saints"]}
MONTHS = [("January", "Ionawr"), ("February", "Chwefror"), ("March", "Mawrth"), ("April", "Ebrill"), ("May", "Mai"), ("June", "Mehefin"),
          ("July", "Gorffennaf"), ("August", "Awst"), ("September", "Medi"), ("October", "Hydref"), ("November", "Tachwedd"), ("December", "Rhagfyr")]
# Llan places that have their own page on the site
LL_PAGE = {"Tyddewi": "stdavids", "Llanilltud Fawr": "llanilltud", "Ynys Enlli": "enlli", "Treffynnon": "treffynnon", "Llanrhaeadr-ym-Mochnant": "llanrhaeadr",
           "Llangollen": "llangollen", "Tyndyrn": "tintern", "Caer-went": "caerwent", "Llanfaches": "llanfaches", "Sain Ffagan": "stfagans",
           "Aberffraw": "aberffraw", "Pumsaint": "dolaucothi", "Merthyr Tudful": "merthyr"}
LL_PAGE = {k: v for k, v in LL_PAGE.items() if v in PLACE}


def feast_txt(f):
    d, m = f
    return (f"{d} {MONTHS[m - 1][0]}", f"{d} {MONTHS[m - 1][1]}")


def saint_href(sid):
    return f'saints-{SAINT[sid][1]["id"]}.html#s-{sid}'


def ll_chip(name):
    lat, lon, en, away = SA.LL[name]
    sub = f'<small class="l-en" lang="en"> · {e(en)}</small>' if en else ""
    inner = f'<span class="keep-place" lang="cy">{e(name)}</span>{sub}'   # the Welsh name stays Welsh beside the English one (review list 8, no. 180)
    cls = "chip ll" + (" away" if away else "")
    if name in LL_PAGE:
        return f'<a class="{cls}" href="place-{LL_PAGE[name]}.html">{inner}</a>'
    # no place page: a town history of the same town, matched by its Welsh or English name (review list 8, no. 181)
    tw = next((r for r in TOWNP.pages_rows() if name in (r["cy"], r["en"]) or (en and r["en"] == en)), None)
    if tw:
        return f'<a class="{cls}" href="{TOWNP.href(tw)}">{inner}</a>'
    return f'<span class="{cls}">{inner}</span>'


def saint_li(x, r=None, chips=""):
    link = x["link"]
    more = ""
    if link:
        more = f'<a class="wl" href="{link}">{bi(x["en"], x["cy"])}</a>'
    feast = f'<p class="feast">{bi("Feast day " + feast_txt(x["feast"])[0], "Dydd gŵyl " + feast_txt(x["feast"])[1])}</p>' if x["feast"] else ""
    places = "".join(ll_chip(n) for n in x["places"])
    places = f'<div class="ll-chips" aria-label="Places named after them‖Lleoedd a enwyd ar eu hôl">{places}</div>' if places else ""
    links = more + (f'<div class="links">{chips}</div>' if chips else "")
    pic = row_pic(card_pic(link)) if (link or "").startswith("person-") else ""  # only a saint with a picture of their own
    return (f'<li id="s-{x["id"]}" class="{" ".join(c for c in ("wl-card" if link else "", "key" if x["key"] else "", "has-pic" if pic else "") if c)}"><time>{bi(x["dates"], cy_dates(x["dates"]))}</time>'
            f'<div><h3>{bi(x["en"], x["cy"])}</h3>{feast}<p>{bi(x["nEn"], x["nCy"])}</p>{places}{links}</div>{pic}</li>')


def saints_map(focus=None):
    """Every llan on the map of Wales, one dot per place, coloured by the region of its saint. focus: a region id to pick out."""
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    at = {}
    for r in SA.REGIONS:
        for x in r["saints"]:
            for n in x["places"]:
                at.setdefault(n, []).append((x, r))
    dots = []
    for n, who in at.items():
        lat, lon, en, away = SA.LL[n]
        if away:
            continue
        cx, cy = (lon - minx) * k * sc, (maxy - lat) * sc
        reg = who[0][1]
        on = focus is None or any(rr["id"] == focus for _, rr in who)
        ids = " ".join(x["id"] for x, _ in who)
        dots.append((not on, f'<g class="sm-dot{"" if on else " dim"}" tabindex="0" role="button" data-n="{e(n)}" data-en="{e(en or "")}" data-s="{ids}" data-r="{reg["id"]}" style="--c:{reg["col"]}" transform="translate({cx:.1f} {cy:.1f})">'
                     f'<circle class="h" r="15"/><circle class="d" r="6"/><title data-cy="{e(n)}: {e(", ".join(x.get("cy") or x["en"] for x, _ in who))}">{e(n)}: {e(", ".join(x["en"] for x, _ in who))}</title></g>'))
    dots.sort(key=lambda d: d[0], reverse=True)  # dimmed dots first, so the region's own sit on top
    return (f'<svg class="sm-map" viewBox="-20 -20 640 711" role="group" aria-label="Map of Wales showing the llannau named after the saints‖Map o Gymru yn dangos y llannau a enwyd ar ôl y saint">'
            f'<text class="sea-l" x="40" y="430">{bi("CARDIGAN BAY", "BAE CEREDIGION", "tspan")}</text><text class="sea-l" x="80" y="680">{bi("BRISTOL CHANNEL", "MÔR HAFREN", "tspan")}</text>'
            f'<path class="land" d="{geo["outline"]}"/>{"".join(d[1] for d in dots)}</svg>')


def saints_map_block(focus=None):
    opts = "".join(f'<optgroup label="{e(r["en"])} / {e(r["cy"])}">' + "".join(f'<option value="{x["id"]}">{e(x["en"])} / {e(x["cy"])}</option>' for x in r["saints"] if any(not SA.LL[n][3] for n in x["places"])) + "</optgroup>"
                   for r in SA.REGIONS if focus in (None, r["id"]))
    legend = "" if focus else '<div class="chips sm-legend" role="group" aria-label="Regions">' + "".join(
        f'<a class="chip" href="saints-{r["id"]}.html" style="--c:{r["col"]}"><i></i>{bi(r["en"], r["cy"])}</a>' for r in SA.REGIONS) + "</div>"
    return (f'<div class="sm-grid"><div class="sm-box">{saints_map(focus)}</div><div class="sm-side">'
            f'<label class="sm-pick"><span>{bi("Show the churches of", "Dangos eglwysi")}</span><select id="sm-saint"><option value="">{e("All the saints / Yr holl saint")}</option>{opts}</select></label>'
            f'<div class="sm-card" id="sm-card" aria-live="polite"><p class="muted">{bi("Tap a dot to see whose llan it is.", "Tapiwch ddot i weld llan pwy yw hi.")}</p></div>{legend}</div></div>'
            # a region's map also shows the other regions' llannau, dimmed: their saints' names and pages, so a tap on Tyddewi
            # from Gwynedd names Dewi Sant and links to the Dyfed page (outside review, Ifan 22 Dec 2026)
            + (f'<script>var SMALL={json.dumps({sid: [x["en"], x["cy"], saint_href(sid)] for sid, (x, r) in SAINT.items()}, ensure_ascii=False, separators=(",", ":"))};</script>' if focus else ""))


def llan_decoder():
    rows = "".join(f'<div class="mut"><b>{e(a)}</b><span>{e(b)}</span><i>{e(c)}</i></div>' for a, b, c in SA.MUTATIONS)
    known = {}
    for r in SA.REGIONS:
        for x in r["saints"]:
            for n in x["places"]:
                if not SA.LL[n][3]:
                    known.setdefault(n.split(" (")[0], [])
                    if x["id"] not in known[n.split(" (")[0]]:
                        known[n.split(" (")[0]].append(x["id"])
    saints = {sid: [x["en"], x["cy"], saint_href(sid), r["en"], r["cy"]] for sid, (x, r) in SAINT.items()}
    other = {a: [b, c, d] for a, b, c, d in SA.OTHER_LLAN}
    data = json.dumps(dict(k=known, s=saints, o=other), ensure_ascii=False, separators=(",", ":"))
    names = sorted(set(list(known) + list(other)))
    return (f'<div class="mut-grid" aria-label="How llan changes a name">{rows}</div>'
            f'<form class="ll-dec" id="ll-dec" autocomplete="off"><label for="ll-in">{bi("Unpick a place name", "Datod enw lle")}</label>'
            f'<div class="near-form"><input id="ll-in" type="text" list="ll-names" placeholder="e.g. Llangollen" data-cy-ph="e.e. Llangollen">'
            f'<datalist id="ll-names">{"".join(f"<option value=\"{e(n)}\">" for n in names)}</datalist><button type="submit" class="btn">{bi("Who is it?", "Pwy yw e?")}</button></div>'
            f'<div class="ll-out" id="ll-out" aria-live="polite"></div></form><script>var LLDEC={data};</script>')


def saints_calendar():
    by = {m: [] for m in range(1, 13)}
    for sid, (x, r) in SAINT.items():
        if x["feast"]:
            by[x["feast"][1]].append((x["feast"][0], x))
    cells = ""
    for m in range(1, 13):
        items = "".join(f'<li data-d="{d}" data-m="{m}"><b>{d}</b><a href="{saint_href(x["id"])}">{bi(x["en"], x["cy"])}</a></li>' for d, x in sorted(by[m], key=lambda t: t[0]))
        cells += f'<div class="cal-m"><h3>{bi(*MONTHS[m - 1])}</h3><ol>{items}</ol></div>'
    return f'<div class="cal">{cells}</div>'


def feasts_json():
    out = [[x["feast"][1], x["feast"][0], x["en"], x["cy"], saint_href(sid), x["nEn"].split(". ")[0] + ".", x["nCy"].split(". ")[0] + "."] for sid, (x, r) in SAINT.items() if x["feast"]]
    return json.dumps(sorted(out), ensure_ascii=False, separators=(",", ":"))


SAINTS_JS = f'<script src="saints.js?v={_static_fp("saints.js")}" defer></script>\n'
SAINTS_CSS = """
.ll-chips { display: flex; flex-wrap: wrap; gap: .35rem; margin-top: .6rem }
.chip.ll { font: 500 .8rem var(--f-body); padding: .22rem .7rem; cursor: default; color: var(--ink); border-color: color-mix(in srgb, var(--c) 45%, var(--line)) }
.chip.ll small { color: var(--muted); font-size: .75rem }
a.chip.ll { cursor: pointer } a.chip.ll:hover { border-color: var(--c) }
.chip.ll.away { border-style: dashed }
.era-events .feast { font: 500 .78rem var(--f-mono); color: var(--c); letter-spacing: .04em; margin-top: .15rem }
.sm-grid { display: grid; grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr); gap: 2rem; align-items: start }
.sm-map { width: 100%; height: auto; display: block; overflow: visible }
.sm-map .sea-l { font-size: 15px }
.sm-dot { cursor: pointer; outline: none }
.sm-dot .d { fill: var(--c); stroke: var(--night); stroke-width: 2; transition: r .2s, opacity .2s }
.sm-dot .h { fill: var(--c); opacity: 0; transition: opacity .2s }
.sm-dot:hover .h, .sm-dot:focus-visible .h { opacity: .3 }
.sm-dot.sel .h { opacity: .35; animation: pulse 2.2s ease-out infinite }
.sm-dot.sel .d { r: 8 }
.sm-dot.dim { opacity: .2 }
.sm-dot.hit .d { r: 7.5 }
.sm-side { display: grid; gap: 1.2rem }
.sm-pick { display: grid; gap: .4rem; font: 500 .8rem var(--f-mono); color: var(--muted); text-transform: uppercase; letter-spacing: .08em }
.sm-pick select { font: 500 1rem var(--f-body); color: var(--ink); background: var(--slate); border: 1px solid var(--line); border-radius: 12px; padding: .7rem .9rem; text-transform: none; letter-spacing: 0; width: 100% }
.sm-card { background: var(--slate); border: 1px solid var(--edge); border-left: 4px solid var(--c, var(--e-saints)); border-radius: 0 16px 16px 0; padding: 1.1rem 1.3rem; min-height: 6rem; display: grid; gap: .5rem; align-content: start }
.sm-card h3 { font-family: var(--f-display); font-weight: 400; font-size: 1.7rem; line-height: 1.1 }
.sm-card .en { color: var(--muted); font-size: .9rem }
.sm-card ul { list-style: none; padding: 0; margin: 0; display: grid; gap: .35rem }
.sm-card .go { font-weight: 700 }
.sm-legend { display: flex; flex-wrap: wrap; gap: .45rem }
.sm-legend .chip { font-size: .82rem; padding: .3rem .8rem }
.mut-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(46%, 12.5rem), 1fr)); gap: .7rem; margin: 1.6rem 0 }
.mut { display: grid; grid-template-columns: auto 1fr; gap: .1rem .8rem; align-items: baseline; background: var(--slate); border: 1px solid var(--line); border-radius: 14px; padding: .8rem 1rem }
.mut b { font: 500 .85rem var(--f-mono); color: var(--muted) } .mut b::before { content: "Llan + " }
.mut span { grid-column: 1 / -1; font: 400 clamp(1.25rem, 4.2vw, 1.6rem)/1.1 var(--f-display); color: var(--ink) }
.mut i { grid-column: 1 / -1; font: 500 .75rem var(--f-mono); font-style: normal; color: var(--c) }
.ll-dec { display: grid; gap: .6rem; margin-top: 1rem }
.ll-dec > label { font: 500 .8rem var(--f-mono); color: var(--muted); text-transform: uppercase; letter-spacing: .08em }
.ll-out:empty { display: none }
.ll-out { background: var(--slate); border: 1px solid var(--edge); border-left: 4px solid var(--c); border-radius: 0 16px 16px 0; padding: 1.1rem 1.3rem; display: grid; gap: .4rem; animation: up .4s var(--ease) both }
.ll-out .eq { font: 400 clamp(1.5rem, 4vw, 2.2rem)/1.15 var(--f-display) } .ll-out .eq em { color: var(--c); font-style: normal }
.today-card { margin-top: 2rem; display: grid; gap: .4rem; background: radial-gradient(120% 140% at 100% 0%, color-mix(in srgb, var(--e-saints) 22%, transparent), transparent 60%), var(--slate); border: 1px solid color-mix(in srgb, var(--e-saints) 40%, var(--line)); border-radius: 18px; padding: 1.3rem 1.5rem }
.today-card .eyebrow { color: var(--e-saints) }
.today-card h3, .today-card h2 { margin: 0; font: 400 clamp(1.8rem, 4.5vw, 2.6rem)/1.05 var(--f-display) }
.today-card p { color: var(--muted) }
.cal { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 15rem), 1fr)); gap: 1rem }
.cal-m { background: var(--slate); border: 1px solid var(--line); border-radius: 14px; padding: 1rem 1.1rem }
.cal-m h3 { font: 500 .8rem var(--f-mono); text-transform: uppercase; letter-spacing: .1em; color: var(--e-saints); margin-bottom: .5rem }
.cal-m ol { list-style: none; margin: 0; padding: 0; display: grid; gap: .3rem }
.cal-m li { display: grid; grid-template-columns: 1.8rem 1fr; gap: .5rem; align-items: baseline }
.cal-m li b { font: 500 .85rem var(--f-mono); color: var(--muted) }
.cal-m li a { color: var(--ink); text-decoration: none } .cal-m li a:hover { text-decoration: underline }
.cal-m li.today { background: color-mix(in srgb, var(--e-saints) 18%, transparent); border-radius: 8px; margin: 0 -.4rem; padding: .1rem .4rem }
.cal-m li.today b { color: var(--e-saints) }
.saints-h { margin-top: 2.8rem; display: flex; flex-wrap: wrap; align-items: baseline; gap: .4rem 1rem; font-size: clamp(1.8rem, 4.5vw, 2.4rem) }
.saints-h a { font: 600 .85rem var(--f-body); color: var(--c); text-decoration: none } .saints-h a:hover { text-decoration: underline }
@media (max-width: 820px) { .sm-grid { grid-template-columns: 1fr; gap: 1.2rem } .sm-side { display: contents } .sm-pick { order: -1 } }
"""
style += SAINTS_CSS


def saint_region_tile(r):
    n = len(r["saints"])
    return (f'<a href="saints-{r["id"]}.html" data-era="{r["era"]}" style="--c:{r["col"]}">{tile_pic(card_pic(f"saints-{r['id']}.html"), "ship" if not r["realm"] else "cross")}'
            f'<span><b>{bi(r["en"], r["cy"])}</b><span>{bi(f"{n} saints", f"{n} o saint")}</span></span></a>')


# person and place pages link to the saints region that names them
SAINTS_OF = {}
for _r in SA.REGIONS:
    for _x in _r["saints"]:
        if _x["link"] and _x["link"].startswith("person-"):
            SAINTS_OF.setdefault(_x["link"], []).append(_r["id"])
        for _n in _x["places"]:
            if _n in LL_PAGE:
                SAINTS_OF.setdefault(f"place-{LL_PAGE[_n]}.html", []).append(_r["id"])
    for _pid in _r["places"]:
        SAINTS_OF.setdefault(f"place-{_pid}.html", []).append(_r["id"])


def saints_links(href):
    ids = list(dict.fromkeys(SAINTS_OF.get(href, [])))
    return "".join(f'<a href="saints-{i}.html">{bi("Saints of " + SREG[i]["en"], "Seintiau " + SREG[i]["cy"])} →</a>' for i in ids)


def saints_page():
    every = ""
    for r in SA.REGIONS:
        every += (f'<h3 class="sub-h saints-h" style="--c:{r["col"]}">{bi(r["en"], r["cy"])}<a href="saints-{r["id"]}.html">{bi("The region’s page", "Tudalen y rhanbarth")} →</a></h3>'
                  f'<ol class="era-events royal" data-era="{r["era"]}">{"".join(saint_li(x) for x in r["saints"])}</ol>')
    dewi = SAINT["dewi"][0]
    lead = (f'<div class="behind one-king"><p class="eyebrow">{bi("Feast day 1 March · Patron saint of Wales", "Dydd gŵyl 1 Mawrth · Nawddsant Cymru")}</p>'
            f'<h2>{bi("Dewi Sant, Saint David", "Dewi Sant")}</h2>' + paras(SA.DEWI["en"], SA.DEWI["cy"]) +
            f'<p><a class="go" href="person-dewi-sant.html">{bi("Read his story", "Darllen ei hanes")} →</a> &nbsp; <a class="go" href="saints-dyfed.html">{bi("The saints of Dyfed", "Seintiau Dyfed")} →</a> &nbsp; <a class="go" href="place-stdavids.html">{bi("Visit St Davids", "Ymweld â Thyddewi")} →</a></p></div>')
    today = (f'<div class="today-card" id="today-saint"><p class="eyebrow">{bi("The saints’ calendar", "Calendr y saint")}</p>'
             f'<h2 class="h3">{bi(dewi["en"], dewi["cy"])}</h2><p>{bi("The calendar at the foot of the page gives the saints’ feast days. Every saint of Wales, with their churches, is in the regions above.", "Mae’r calendr ar waelod y dudalen yn rhoi dyddiau gŵyl y saint. Mae pob un o saint Cymru, gyda’u heglwysi, yn y rhanbarthau uchod.")}</p></div>')
    n_all = len(SAINT)
    n_ll = len({n for r in SA.REGIONS for x in r["saints"] for n in x["places"] if not SA.LL[n][3]})
    main = (hero("saints", f'<a href="index.html">{SITE}</a>', "cross", "c. 400–700 · The Age of the Saints", "tua 400–700 · Oes y Saint", "Saints of Wales", "Seintiau Cymru",
                 "Before the castles, there were the llannau. The saints of Wales founded the churches that still carry their names, taught at the oldest school in Britain, and carried the faith to Cornwall, Brittany and Ireland.",
                 "Cyn y cestyll, roedd y llannau. Sefydlodd seintiau Cymru’r eglwysi sy’n dwyn eu henwau o hyd, dysgu yn ysgol hynaf Prydain, a chario’r ffydd i Gernyw, Llydaw ac Iwerddon.", art="cross")
            + section(paras(SA.LEAD["en"], SA.LEAD["cy"]) + today, top=True)
            + section(lead)
            + section(paras(SA.LLAN["en"], SA.LLAN["cy"]) + llan_decoder(), "What is a llan?", "Beth yw llan?")
            + section(f'<p class="lede">{bi(f"{n_ll} churches and holy places named after the saints on this page. Pick a saint to see how far their name spread.", f"{n_ll} o eglwysi a lleoedd sanctaidd a enwyd ar ôl y saint ar y dudalen hon. Dewiswch sant i weld pa mor bell yr ymledodd ei enw.")}</p>' + saints_map_block(), "The map of the llannau", "Map y llannau")
            + section(f'<div class="era-places">{"".join(saint_region_tile(r) for r in SA.REGIONS)}</div>', "The saints, region by region", "Y saint, fesul rhanbarth")
            + section(f'<p class="lede">{bi(f"All {n_all} saints on this site, with the places that carry their names.", f"Pob un o’r {n_all} sant ar y wefan hon, gyda’r lleoedd sy’n dwyn eu henwau.")}</p>' + every
                      + f'<p class="note-box" style="margin-top:2rem">{bi(SA.NOTE["en"], SA.NOTE["cy"])}</p>', "Every saint", "Pob sant")
            + section('<span id="cal"></span>' + saints_calendar(), "The saints’ calendar", "Calendr y saint")
            + section(f'<div class="pager"><a class="btn" href="era-saints.html">← {bi("The Age of the Saints", "Oes y Saint")}</a><a class="btn solid" href="kings.html">{bi("Kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Saints of Wales", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    extra = f'<script>var FEASTS={feasts_json()};</script>\n' + SAINTS_JS
    return page("saints.html", "Saints of Wales · History of Wales",
                "The saints of Wales, region by region: Dewi, Teilo, Padarn, Illtud, Cadog, Beuno, Gwenffrewi, Melangell and more, with a map of the llannau named after them.",
                main, era="saints", ld=ld, og_type="website", active="saints.html", track="saints:all", extra=extra)


def saints_region_page(r, i):
    nxt = SA.REGIONS[(i + 1) % len(SA.REGIONS)]
    places = [PLACE[p] for p in r["places"] if p in PLACE]
    t_en, t_cy = ("Saints of " + r["en"], "Seintiau " + r["cy"]) if r["realm"] else ("Saints across the sea", "Saint dros y môr")
    kings = (f'<a class="btn" href="kings-{r["realm"]}.html">{bi("Kings of " + REALM[r["realm"]]["en"], "Brenhinoedd " + REALM[r["realm"]]["cy"])} →</a>' if r["realm"] in REALM else "")
    main = (hero(r["era"], f'<a href="index.html">{SITE}</a> / <a href="saints.html">{bi("Saints of Wales", "Seintiau Cymru")}</a>', "cross",
                 r["span"], cy_dates(r["span"]), t_en, t_cy, r["subEn"], r["subCy"], art=r["art"])
            + section(paras(r["introEn"], r["introCy"])
                      + (prose_bi(SAR.ADD[r["id"]]["en"], SAR.ADD[r["id"]]["cy"], "story prose") if r["id"] in SAR.ADD else ""), top=True)
            + (section(f'<div class="s-grid">{story_card(STORY["brittany"], True)}</div>', "The full story", "Y stori lawn") if r["id"] == "llydaw" else "")
            + section(f'<ol class="era-events royal">{"".join(saint_li(x, r) for x in r["saints"])}</ol><p class="note-box" style="margin-top:2rem">{bi(SA.NOTE["en"], SA.NOTE["cy"])}</p>', "The saints", "Y saint")
            + section(saints_map_block(r["id"]), "Their llannau on the map", "Eu llannau ar y map")
            + (section(f'<div class="era-places">{"".join(place_tile(p) for p in places)}</div>', "Places to visit", "Lleoedd i ymweld â nhw") if places else "")
            + section(f'<div class="pager"><a class="btn" href="saints.html">← {bi("All the saints of Wales", "Holl seintiau Cymru")}</a>{kings}'
                      f'<a class="btn solid" href="saints-{nxt["id"]}.html">{bi(nxt["en"], nxt["cy"])} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t_en, "description": r["subEn"], "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page(f"saints-{r['id']}.html", f"{t_en} · History of Wales", f"{r['subEn']} " + ", ".join(x["en"] for x in r["saints"]) + ".", main,
                era=r["era"], ld=ld, active="saints.html", track=f"saints:{r['id']}", extra=SAINTS_JS)


# ---------- Welsh world firsts (src/people2.py) ----------
FIELD_LABEL = {k: (en, cy) for k, en, cy in P2.FIELDS}


def first_year(y):
    if y < 0:
        return bi(f"c. {-y:,} BC", f"tua {-y:,} CC")
    return bi(f"c. {y}", f"tua {y}") if y < 1000 else str(y)


def first_badge(slug):
    f = P2.FIRSTS.get(slug)
    if not f:
        return ""
    # Cymraeg "Welsh first": the star alone, as "Y Cymro cyntaf" is wrong for a woman (whole-site audit, 16 Dec 2026, M08)
    lab = ("World first", "Y cyntaf yn y byd") if f[0] == "world" else ("First in western Europe", "Y cyntaf yng ngorllewin Ewrop") if f[0] == "europe" else ("Welsh first", "")
    badge = f'<a class="first-badge" href="firsts.html#f-{slug}" data-kind="{f[0]}"><b>★ {bi(*lab)}</b> {bi(f[1], f[2])}</a>'
    src = CITE.FIRST_CITES.get(slug)
    if not src:
        return badge
    # a chip can't sit inside the badge link, so it goes beside it
    return f'<div class="first-row">{badge}<span class="first-src">[[cite:{src}]]</span></div>'


# the field of each first that is not a person's, so the field chips keep them (review list 6, no. 91)
OTHER_FIELD = {"The first steam railway journey": "science", "The first passenger railway": "enterprise",
               "The greatest suspension bridge of its day": "science", "Steam on the narrow gauge": "science",
               "The oldest record shop in the world": "music", "A champion for children": "politics",
               "The first Fair Trade Nation": "politics", "Paying for plastic bags": "politics",
               "A law for future generations": "politics", "Opt-out organ donation": "politics"}


def first_card(slug=None, other=None):
    if slug:
        p = PERSON[slug]
        kind, en, cy, y = P2.FIRSTS[slug]
        ph = PH.PERSON_PHOTOS.get(slug)
        ini = "".join(w[0] for w in re.sub(r"\b(ap|ab|ferch|the|The|of|Sir|Dame|Lady|Dr)\b", " ", p[3]).split()[:1] + re.sub(r"\b(ap|ab|ferch|the|of)\b", " ", p[3]).split()[-1:]).upper()
        ava = (f'<span class="ava" aria-hidden="true">{e(ini)}' + (f'<img src="{photo_url(ph[0], 240)}" alt="" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">' if ph else "") + "</span>")
        return (f'<a class="first-card" id="f-{slug}" href="person-{slug}.html" data-era="{p[1]}" data-kind="{kind}" data-field="{P2.FIELD.get(slug, "")}">'
                f'<span class="fy">{first_year(y)}</span><span class="who">{ava}<span><b>{bi(p[3], p[4])}</b><small>{bi(p[5], p[6])}</small></span></span>'
                f'<span class="what">{bi(en, cy)}</span></a>')
    kind, y, ten, tcy, xen, xcy, link = other
    return (f'<a class="first-card place" href="{link}" data-kind="{kind}" data-field="{OTHER_FIELD.get(ten, "")}"><span class="fy">{first_year(y)}</span>'
            f'<span class="who"><span class="ava" aria-hidden="true">★</span><span><b>{bi(ten, tcy)}</b></span></span><span class="what">{bi(xen, xcy)}</span></a>')


def firsts_page():
    def cards(kind):
        rows = [(v[3], first_card(slug=k)) for k, v in P2.FIRSTS.items() if (v[0] == kind or (kind == "wales" and v[0] == "europe")) and k in PERSON]
        rows += [(o[1], first_card(other=o)) for o in P2.OTHER_FIRSTS if o[0] == kind]
        return len(rows), '<div class="firsts">' + "".join(c for _, c in sorted(rows, key=lambda r: r[0])) + "</div>"
    nw, world = cards("world")
    nh, home = cards("wales")
    chips = ('<div class="chips firsts-filter no-print" role="group" aria-label="Filter firsts by field‖Hidlo’r pethau cyntaf yn ôl maes">'
             f'<button type="button" class="chip" data-v="all" aria-pressed="true">{bi("All", "Y cyfan")}</button>'
             + "".join(f'<button type="button" class="chip" data-v="{k}" aria-pressed="false">{bi(en, cy)}</button>' for k, en, cy in P2.FIELDS
                       if any(P2.FIELD.get(s) == k for s in P2.FIRSTS) or k in OTHER_FIELD.values()) + "</div>")
    lede = (f'<p class="lede">{bi("For a country of three million people, Wales has given the world a remarkable list of firsts: the equals sign and the symbol π, the fuel cell, the microphone, the first steam locomotive, mail order, packet switching that carries the internet, and the spare wheel. Here they all are, in order, with the people who made them.", "I wlad o dair miliwn o bobl, mae Cymru wedi rhoi rhestr ryfeddol o bethau cyntaf i’r byd: yr hafalnod a’r symbol π, y gell danwydd, y meicroffon, y locomotif stêm cyntaf, archebu drwy’r post, newid pecynnau sy’n cario’r rhyngrwyd, a’r olwyn sbâr. Dyma nhw i gyd, yn eu trefn, gyda’r bobl a’u gwnaeth.")}</p>'
            f'<p class="firsts-count"><span><b>{nw}</b> {bi("world firsts and records", "o bethau cyntaf a recordiau byd")}</span><span><b>{nh}</b> {bi("firsts for Wales, and Welsh firsts abroad", "o bethau cyntaf i Gymru, a Chymry cyntaf dramor")}</span></p>'
            f'<p><a class="go" href="story-firsts.html">{bi("Read the long read: Wales did it first", "Darllen yr erthygl: Cymru oedd y cyntaf")} →</a> &nbsp; <a class="go" href="people.html?field=first">{bi("See them among all the famous Welsh people", "Eu gweld ymhlith holl enwogion Cymru")} →</a></p>')
    note = bi("Some firsts are firsts for the world, some for Britain, and some are records. Where a claim rests on tradition, as with Madog, I say so. Tap any card to read the full story.",
              "Mae rhai’n bethau cyntaf i’r byd, rhai i Brydain, a rhai’n recordiau. Lle mae honiad yn dibynnu ar draddodiad, fel gyda Madog, rwy’n dweud hynny. Tapiwch unrhyw gerdyn i ddarllen yr hanes llawn.")
    main = (hero("industrial", f'<a href="index.html">{SITE}</a> / <a href="people.html">{bi("People", "Pobl")}</a>', "book", "From c. 31,000 BC to today", "O tua 31,000 CC hyd heddiw",
                 "Welsh world firsts", "Cymru oedd y cyntaf", "The things Wales and the Welsh gave the world first, and the people who did them.",
                 "Y pethau a roddodd Cymru a’r Cymry i’r byd gyntaf, a’r bobl a’u gwnaeth.", art="terrace")
            + section(lede + chips, top=True)
            + section(world, "World firsts and records", "Pethau cyntaf a recordiau’r byd")
            + section(home, "Firsts for Wales, and Welsh firsts abroad", "Pethau cyntaf i Gymru, a Chymry cyntaf dramor")
            + section(f'<p class="note-box">{note}</p><div class="pager" style="margin-top:2rem"><a class="btn" href="story-firsts.html">← {bi("Wales did it first", "Cymru oedd y cyntaf")}</a><a class="btn solid" href="people.html">{bi("All the people", "Yr holl bobl")} →</a></div>'))
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": "Welsh world firsts", "inLanguage": ["en", "cy"], "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    js = ("<script>(function(){var b=document.querySelector('.firsts-filter');if(!b)return;b.onclick=function(ev){var c=ev.target.closest('.chip');if(!c)return;var v=c.dataset.v;"
          "b.querySelectorAll('.chip').forEach(function(x){x.setAttribute('aria-pressed',x===c)});"
          "document.querySelectorAll('.first-card').forEach(function(a){a.hidden=v!=='all'&&a.dataset.field!==v});"
          # each list says how many of its firsts are showing, and a list with none is hidden; All puts every total back (no. 125)
          "var cy=document.documentElement.classList.contains('cy');document.querySelectorAll('.firsts').forEach(function(g){var all=g.querySelectorAll('.first-card').length,on=g.querySelectorAll('.first-card:not([hidden])').length,sec=g.closest('section'),m=g.previousElementSibling;"
          "if(!m||!m.classList.contains('firsts-shown')){m=document.createElement('p');m.className='firsts-shown muted';m.setAttribute('role','status');g.parentNode.insertBefore(m,g)}"
          "m.textContent=v==='all'?'':(cy?'Yn dangos '+on+' o '+all:'Showing '+on+' of '+all);m.hidden=v==='all';if(sec)sec.hidden=!on});};})();</script>")
    return page("firsts.html", "Welsh world firsts · History of Wales",
                "Everything Wales and the Welsh did first: the equals sign, π, the fuel cell, the microphone, the first steam locomotive, mail order, packet switching, the spare wheel and more.",
                main, era="industrial", ld=ld, og_type="website", active="firsts.html", track="firsts", extra=js)


# ---------- index ----------
HOME_STORIES = 9  # long reads shown on the home page (6 until Ifan, 4 Dec 2026: Long Reads is the most visited section); the rest are on stories.html
import daily as DY  # noqa: E402  (the home page changes every day: src/daily.py)
HOME_DAY = DY.day_no()  # today in Wales, as a day number: what the daily picks below go by
HOME_PEOPLE = 8  # people cards on the home page: two full rows of four on a wide screen
HOME_LEGENDS = 4
HOME_WORDS = 10


def home_stories():
    """Today's long reads: a story still marked New keeps the big spot; otherwise the big spot and the rest take turns."""
    lead = F.STORIES[0] if AD.is_new("story", F.STORIES[0]["id"]) else None
    by = {x["id"]: x for x in F.STORIES}
    order = DY.shuffled([x["id"] for x in F.STORIES], 1402)
    ids = DY.window(order, HOME_DAY, HOME_STORIES - (1 if lead else 0), skip={lead["id"]} if lead else ())
    return ([lead] if lead else []) + [by[i] for i in ids]


def home_legends():
    by = {x["id"]: x for x in F.LEGENDS}
    return [by[i] for i in DY.window(DY.shuffled([x["id"] for x in F.LEGENDS], 1176), HOME_DAY, HOME_LEGENDS)]


def _audio_slug(w):
    import unicodedata
    w = unicodedata.normalize("NFD", w.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", w).strip("-")


def word_pool():
    """Words to know: every everyday word and phrase that has a real recording, in a fixed shuffled order.
    Each is [Welsh, how to say it, English, Welsh line]. The ten starter words first get their own Welsh lines."""
    have = set(f[:-4] for f in os.listdir(os.path.join(SRC, "static", "audio")) if f.endswith(".mp3")) if os.path.isdir(os.path.join(SRC, "static", "audio")) else set()
    out, seen = [], set()
    def add(w, say, en, cy):
        k = _audio_slug(w)
        if k in seen or (have and k not in have):
            return
        seen.add(k)
        out.append([w, say, en, cy])
    for w in D.WORDS:
        add(*w)
    for w in CYM.WORDS:
        add(w[1][:1].upper() + w[1][1:], w[2], w[3], f"‘{w[3]}’ yn Saesneg")
    for ph in CYM.PHRASES:
        for cy_, say, en in ph[5]:
            add(cy_, say, en, f"‘{en}’ yn Saesneg")
    return DY.shuffled(out, 2050)


WORD_POOL = word_pool()
N_CASTLES = len(json.loads(read("castles_data.json")))  # the castle sites on castles.html, also the figure in the home page's opening
FEATURED = ["dewi-sant", "hywel-dda", "gwenllian", "llywelyn-fawr", "llywelyn-ap-gruffudd", "dafydd-ap-gwilym", "owain-glyndwr", "harri-tudur", "william-morgan", "lloyd-george", "aneurin-bevan", "betty-campbell"]
# Subjects for the timeline's filter pills (site audit, November 2026): the topic guides' own patterns (src/ref_topics.py),
# plus castles. TLT = [id, English, Welsh]; EVT[i] = the subjects of event i, as indexes into TLT.
import ref_topics as _RT  # noqa: E402
_TLT_SHORT = {"castles": ("Castles", "Cestyll"), "war": ("War", "Rhyfel"), "law": ("Law and rule", "Cyfraith a llywodraeth"),
              "faith": ("Faith", "Ffydd"), "language": ("Language", "Iaith"), "music": ("Poetry and song", "Cerdd a chân"),
              "industry": ("Industry", "Diwydiant"), "women": ("Women", "Menywod"), "countryside": ("Countryside", "Cefn gwlad"),
              "abroad": ("The Welsh abroad", "Y Cymry ar wasgar"), "science": ("Science", "Gwyddoniaeth"), "sport": ("Sport", "Chwaraeon")}
_TLT_RX = {t["id"]: (re.compile(t["ev"]), re.compile(t["xev"]) if t["xev"] else None) for t in _RT.TOPICS if t["ev"]}
_TLT_RX["castles"] = (re.compile(r"[Cc]astle"), None)
TLT = [[k, *v] for k, v in _TLT_SHORT.items() if k in _TLT_RX]
EVT = [[n for n, t in enumerate(TLT) if _TLT_RX[t[0]][0].search(ev[5] + " " + ev[7]) and not (_TLT_RX[t[0]][1] and _TLT_RX[t[0]][1].search(ev[5]))]
       for ev in D.EVENTS]
KG_LINK = {"Gwynedd": "kings-gwynedd.html", "Powys": "kings-powys.html", "Ceredigion": "kings-ceredigion.html", "Dyfed": "kings-dyfed.html", "Brycheiniog": "kings-brycheiniog.html",
            "Rhwng Gwy a Hafren": "kings-gwy-a-hafren.html", "Glywysing": "kings-glywysing.html", "Morgannwg": "kings-glywysing.html", "Gwent": "kings-gwent.html", "Deheubarth": "kings-deheubarth.html",
            "Rhodri Mawr": "person-rhodri-mawr.html", "Hywel Dda": "person-hywel-dda.html", "Gruffudd ap Llywelyn": "kings.html", "Principality of Wales": "kings.html#princes",
            "Owain Glyndŵr, Prince of Wales": "person-owain-glyndwr.html"}   # each kingdom on the Kingdoms map: its kings page
DATA = dict(
    TLT=TLT, EVT=EVT,
    PDCY={p[0]: date_cy(p[2]) for p in D.PEOPLE if date_cy(p[2]) != p[2]},  # Welsh dates of people where they differ
    ERAS=D.ERAS, EVENTS=D.EVENTS, PLACES=[dict(p, ph=place_ph(p['id']), vis=map_visit(p), yCy=date_cy(p['year'])) for p in D.PLACES], PEOPLE=D.PEOPLE, READING=D.READING, ONLINE=D.ONLINE,
    CENSUS=D.CENSUS, KINGDOMS=D.KINGDOMS, LA=la, WORDS=WORD_POOL, WORDS_N=HOME_WORDS,
    TRAILS=[dict(id=t["id"], en=t["en"], cy=t["cy"], ill=t["ill"], n=len(trail_stops(t)), introEn=t["introEn"][0], introCy=t["introCy"][0]) for t in L.TRAILS],
    AUDIO=sorted(f[:-4] for f in os.listdir(os.path.join(SRC, 'static', 'audio')) if f.endswith('.mp3')) if os.path.isdir(os.path.join(SRC, 'static', 'audio')) else [],
    MAPC=dict(minx=geo["minx"], maxy=geo["maxy"], k=geo["k"], sc=geo["sc"]),
    EVS=EP.SLUG,  # the page of each event: event-<slug>.html (src/eventpages.py)
    EVA={str(i): a for i, a in EP.ANCHOR.items()},  # ...and, for a moment told inside a bigger page, where on it
    KGLINK=KG_LINK,
    FACTS=[[CITE.linked(en, h, js=True), CITE.linked(cy, h, cy=True, js=True), h] for en, cy, h in F.FACTS], FEATURED=FEATURED, PPH=dict({k: photo_url(v[0], 240) for k, v in PH.PERSON_PHOTOS.items()}, **{k[7:]: f'gallery/{k}-s.webp' for k in GP.GALLERY if k.startswith('person-')}),  # (made small, and filled in for everyone with a picture, just below)
    PFIELDS=P2.FIELDS, PFIELD=P2.FIELD, PEXTRA=P2.EXTRA_OF, PFIRST={k: [v[0], v[1], v[2]] for k, v in P2.FIRSTS.items()},
    # evidence labels (src/evidence.py): one letter per event (a, c, r; "-" after 1100, where the timeline shows none),
    # the people who are not "recorded", and the words of the labels
    EVK="".join(EVID.event_kind(ev) if ev[0] in EVID.EARLY else "-" for ev in D.EVENTS),
    PEVK={p[0]: EVID.person_kind(p) for p in D.PEOPLE if EVID.person_kind(p) != "r"}, EVL=EVID.LABELS,
    # the Timeline challenge says where a date comes from tradition (src/evidence.py EVENT_TRADITION; outside recheck, 8 Dec 2026)
    EVTR={str(i): EVID.EVENT_TRADITION[ev[5]] for i, ev in enumerate(D.EVENTS) if ev[5] in EVID.EVENT_TRADITION}, TRL=EVID.TRADITION_LABELS,
    # the source and date beside an "early chronicle" label (src/evidence.py SOURCES): by event number and by person slug
    EVSRC={str(i): EVID.event_src_key(ev) for i, ev in enumerate(D.EVENTS) if ev[0] in EVID.EARLY and EVID.event_src_key(ev)},
    PSRC={p[0]: EVID.person_src_key(p) for p in D.PEOPLE if EVID.person_src_key(p)}, SRCN=EVID.SOURCES,
)
# the avatars on the people cards: the small copy (src/thumbs.py), and a picture for people whose page has one
DATA["PPH"] = {k: TH.thumb(v) for k, v in DATA["PPH"].items()}
for _p in D.PEOPLE:
    _pic = card_pic(f"person-{_p[0]}.html")
    if _pic:
        DATA["PPH"][_p[0]] = TH.thumb(_pic[0])
# ---------- home page, map and people: content built into the HTML, so it shows without JavaScript ----------
# (search engines, link previews and people with scripts off see it; app.js then redraws the same boxes when it runs)
def _initials(n):
    w = re.sub(r"\b(ap|ab|ferch|the|of|yr|y)\b", " ", n, flags=re.I).split()
    return (w[0][0] + (w[-1][0] if len(w) > 1 else "")).upper() if w else ""


def ssr_person(p):
    """One person card, the same markup app.js draws."""
    slug = p[0]
    other = p[4] if p[4] != p[3] else ""
    ph = DATA["PPH"].get(slug)
    first = P2.FIRSTS.get(slug)
    return (f'<article class="plaque wl-card" data-era="{p[1]}"><div class="top-row"><span class="ava" aria-hidden="true">{e(_initials(p[3]))}'
            + (f'<img src="{e(ph)}" alt="" width="96" height="96" loading="lazy" referrerpolicy="no-referrer" onerror="this.remove()">' if ph else "")
            + f'</span><div><span class="dates">{bi(p[2], date_cy(p[2]))}</span><h3>{bi(p[3], p[4])}</h3></div></div>'
            f'<span class="epi">{bi(p[5], p[6])}{(" · " + e(other)) if other else ""}</span>'
            + (f'<span class="first-tag">★ {bi(first[1], first[2])}</span>' if first else "")
            + EVID.tag(EVID.person_kind(p), bi, EVID.person_src(p))
            + f'<p>{bi(p[7], p[8])}</p><a class="wl" href="person-{slug}.html">{bi(p[3], p[4])}</a></article>')


def ssr_people(slugs=None):
    ppl = {p[0]: p for p in D.PEOPLE}
    return "".join(ssr_person(ppl[s]) for s in slugs if s in ppl) if slugs else "".join(ssr_person(p) for p in D.PEOPLE)


def ssr_people_all(first=60):
    """The People page: the first 60 cards (what app.js shows before "Show more"), then every other person as a plain link,
    so the page is about 600 KB lighter on phones but readers without scripts, and search engines, still reach everyone
    (speed check, 26 Nov 2026; done 30 Nov). app.js redraws the grid from data-people.js as soon as it runs."""
    rest = D.PEOPLE[first:]
    links = " · ".join(f'<a href="person-{p[0]}.html">{bi(p[3], p[4])}</a>' for p in rest)
    return "".join(ssr_person(p) for p in D.PEOPLE[:first]) + (f'<p class="pp-rest">{links}</p>' if rest else "")


def ssr_fact():
    f = F.FACTS[HOME_DAY % len(F.FACTS)]  # the same fact app.js picks for today
    return (f'<span class="l-en" lang="en">{CITE.linked(f[0], f[2])}</span><span class="l-cy" lang="cy">{CITE.linked(f[1], f[2], cy=True)}</span>')


def ssr_fact_href():
    days = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc)).days
    return F.FACTS[days % len(F.FACTS)][2]


WEEKDAYS = [("Mon", "Llun"), ("Tue", "Maw"), ("Wed", "Mer"), ("Thu", "Iau"), ("Fri", "Gwe"), ("Sat", "Sad"), ("Sun", "Sul")]


def otd_home_row(r, show_date):
    """One row of the home page On this day panel: a picture, when, the title and one line. The whole row is a link (app.js draws the same)."""
    md, y, k, te, tc, le, lc, link, era, pic = r[:10]
    bg = r[10] if len(r) > 10 and r[10] else pic
    tag = OTD_TAG.get(k)
    m = int(md[:2]) - 1
    bits = []
    if show_date:
        bits.append(f'<span class="dt">{int(md[3:])} {bi(MONTHS[m][0][:3], MONTHS[m][1])}</span>')
    if y is not None:
        bits.append(f'<span class="y">{y}</span>')
    if tag:
        bits.append(f'<span class="k">{bi(*tag)}</span>')
    href = link or otd_href(md)
    style = f' style="--pbg:url(\'{e(bg)}\')"' if bg and not bg.startswith("i:") else ""
    return (f'<li class="otd-row wl-card pbg" data-era="{era}"{style}>{otd_pic_html(pic)}'
            f'<div class="otd-txt"><p class="otd-meta">{"".join(bits)}</p><h3>{bi(te, tc)}</h3><p>{bi(le, lc)}</p></div>'
            f'<a class="wl" href="{e(href)}">{bi(te, tc)}</a></li>')


def ssr_today():
    """On this day: the build day's anniversaries (the site is rebuilt every morning). app.js redraws it with the visitor's own date."""
    day = _today()
    md = day.strftime("%m-%d")
    rows = otd_rows()
    by_day = {}
    for r in rows:
        by_day.setdefault(r[0], []).append(r)
    hit = by_day.get(md, [])
    near = False
    if not hit:  # nothing on this exact day: the closest dates either side
        for k in range(1, 200):
            a = (day - datetime.timedelta(days=k)).strftime("%m-%d")
            b = (day + datetime.timedelta(days=k)).strftime("%m-%d")
            if a in by_day or b in by_day:
                hit = by_day.get(a, [])[:2] + by_day.get(b, [])[:2]
                break
        near = True
    shown = hit[:3]
    m = int(md[:2]) - 1
    week = ""
    for k in range(-3, 4):
        d = day + datetime.timedelta(days=k)
        dm = d.strftime("%m-%d")
        n = len(by_day.get(dm, []))
        wd = WEEKDAYS[d.weekday()]
        week += (f'<button type="button" class="otd-wd{" on" if k == 0 else ""}{" has" if n else ""}" data-otd-day="{dm}" aria-pressed="{"true" if k == 0 else "false"}">'
                 f'<span class="w">{bi(*wd)}</span> <span class="n">{d.day}</span><i aria-hidden="true">{"".join("<b></b>" for _ in range(min(n, 3)))}</i></button>')
    pic = next((r[9] for r in shown if not r[9].startswith("i:")), "")  # the first real picture of the day, or none
    note = (f'<p class="otd-near">{bi("Nothing we know of happened on exactly this day. Here are the nearest dates.", "Ni wyddom am ddim a ddigwyddodd ar union y diwrnod hwn. Dyma’r dyddiadau agosaf.")}</p>' if near else "")
    more = (f'<button type="button" class="otd-more" data-otd="more">+{len(hit) - len(shown)} {bi("more on this day", "arall ar y dydd hwn")}</button>' if len(hit) > len(shown) else "")
    bg = f'<img class="otd-bg" src="{e(pic)}" alt="" loading="lazy" decoding="async">' if pic else ""
    return (f'<div class="otd-head">{bg}'
            f'<p class="otd-date" data-md="{day.month:02d}-{day.day:02d}"><span class="lab">{bi("Today", "Heddiw")}<span class="vh">, </span></span><span class="d">{day.day}</span> <span class="m">{bi(*MONTHS[m])}</span></p>'
            f'<span class="otd-nav"><button type="button" data-otd="-1" aria-label="Day before‖Y diwrnod cynt">‹</button><button type="button" data-otd="1" aria-label="Next day‖Y diwrnod nesaf">›</button></span></div>'
            f'<div class="otd-week" role="group" aria-label="Choose a day‖Dewiswch ddiwrnod">{week}</div>'
            f'<div class="otd-body" aria-live="polite">{note}<ul class="otd-rows">{"".join(otd_home_row(r, near) for r in shown)}</ul>{more}</div>'
            f'<a class="otd-year" href="{otd_href(_next_day(by_day, md))}"><span class="ic" aria-hidden="true"><b>{len(rows)}</b></span>'
            f'<span class="t"><b>{bi("The whole year", "Y flwyddyn gyfan")}</b><small>{bi(f"{len(rows)} dates across {len({r[0] for r in rows})} days", f"{len(rows)} o ddyddiadau ar draws {len({r[0] for r in rows})} o ddiwrnodau")}</small></span><span class="ar" aria-hidden="true">→</span></a>')


def _next_day(by_day, md):
    """Today, or the next day after it with an entry: the same day the calendar's button opens (site check, 27 Nov 2026)."""
    days = sorted(by_day)
    return md if md in by_day else next((d for d in days if d > md), days[0] if days else md)


def ssr_tl_teaser():
    counts = {}
    for ev in D.EVENTS:
        counts[ev[0]] = counts.get(ev[0], 0) + 1
    return (f'<a class="chip" href="timeline.html">{bi("All", "Y cyfan")} <span style="opacity:.7">{len(D.EVENTS)}</span></a>'
            + "".join(f'<a class="chip" data-era="{x["id"]}" href="timeline.html#era-{x["id"]}"><i></i>{bi(x["en"], x["cy"])} <span class="c-dates">{bi(x["spanEn"], x["spanCy"])}</span></a>' for x in D.ERAS))


def ssr_chart():
    """The census chart as a picture in the page (app.js draws the same one)."""
    C, w, h, l, r, t, b, x0, x1, ymax = D.CENSUS, 560, 260, 34, 16, 18, 28, 1891, 2021, 60
    X = lambda y: l + (y - x0) / (x1 - x0) * (w - l - r)
    Y = lambda v: t + (1 - v / ymax) * (h - t - b)
    n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    s = (f'<svg class="chart" viewBox="0 0 {w} {h}" width="100%" style="min-width:420px" role="img" aria-label="Line chart: Welsh speakers fell from {C[0][1]}% in {C[0][0]} to {C[-1][1]}% in {C[-1][0]}‖Siart linell: syrthiodd canran siaradwyr Cymraeg o {C[0][1]}% yn {C[0][0]} i {C[-1][1]}% yn {C[-1][0]}">'
         '<defs><linearGradient id="gArea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2453d" stop-opacity=".35"/><stop offset="1" stop-color="#e2453d" stop-opacity="0"/></linearGradient></defs>')
    for v in (0, 20, 40, 60):
        s += f'<line class="grid" x1="{l}" x2="{w - r}" y1="{n(Y(v))}" y2="{n(Y(v))}"/><text x="{l - 6}" y="{n(Y(v) + 3.5)}" text-anchor="end">{v}%</text>'
    for yv in (1891, 1921, 1951, 1981, 2021):
        s += f'<text x="{n(X(yv))}" y="{h - 8}" text-anchor="middle">{yv}</text>'
    pts = [f"{X(c[0]):.1f},{Y(c[1]):.1f}" for c in C]
    s += f'<path class="area" d="M{" L".join(pts)} L{n(X(2021))},{n(Y(0))} L{n(X(1891))},{n(Y(0))}Z"/><polyline class="ln" points="{" ".join(pts)}"/>'
    for i, c in enumerate(C):
        end = i == 0 or i == len(C) - 1
        s += f'<circle class="{"end" if end else ""}" cx="{n(X(c[0]))}" cy="{n(Y(c[1]))}" r="{4.5 if end else 3}"><title>{c[0]}: {c[1]}%</title></circle>'
        if end or c[0] == 2001:
            s += f'<text class="val" x="{n(X(c[0]) + (8 if i == 0 else -6))}" y="{n(Y(c[1]) - 10)}" text-anchor="{"start" if i == 0 else "end"}">{c[1]}%</text>'
    return s + "</svg>"


def census_table():
    """The chart's figures as a table, folded under it, so every census year can be read or found (site check, 24 Nov 2026)."""
    rows = "".join(f"<tr><th scope=row>{y}</th><td>{v}%</td></tr>" for y, v in D.CENSUS)
    src = "https://www.gov.wales/welsh-language-wales-census-2021-html"
    return (f'<details class="census-fig"><summary>{bi("View figures by census year", "Gweld y ffigurau fesul cyfrifiad")}</summary>'
            f'<table><caption class="sr-only">{bi("Welsh speakers by census, Wales, people aged three and over", "Siaradwyr Cymraeg yn ôl y cyfrifiad, Cymru, pobl tair oed a hŷn")}</caption>'
            f'<thead><tr><th scope=col>{bi("Census", "Cyfrifiad")}</th><th scope=col>{bi("Could speak Welsh", "Yn gallu siarad Cymraeg")}</th></tr></thead><tbody>{rows}</tbody></table>'
            f'<p class="census-src">{bi("No census was taken in 1941. Figures from the census, 1891 to 2021 (Office for National Statistics);", "Ni chynhaliwyd cyfrifiad yn 1941. Ffigurau’r cyfrifiad, 1891 hyd 2021 (y Swyddfa Ystadegau Gwladol);")} '
            f'<a href="{src}" target="_blank" rel="noopener">{bi("Welsh Government,", "Llywodraeth Cymru,")} <cite>{bi("Welsh language in Wales (Census 2021)", "y Gymraeg yng Nghymru (Cyfrifiad 2021)")}</cite> ↗</a></p></details>')


def revival_chart():
    """The census chart again, larger, for the long read on the revival (src/welshrevival.py, '!! chart'): the same figures
    as the home page chart (D.CENSUS), with three moments of the fight back marked on the line."""
    C, w, h, l, r, t, b, x0, x1, ymax = D.CENSUS, 640, 330, 36, 18, 22, 30, 1891, 2021, 60
    X = lambda y: l + (y - x0) / (x1 - x0) * (w - l - r)
    Y = lambda v: t + (1 - v / ymax) * (h - t - b)
    n = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    s = (f'<svg class="chart rv-chart" viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Welsh speakers by census, 1891 to 2021: from 54.4% to a low of 18.7% in 1991, up to 20.8% in 2001, 17.8% in 2021‖Siaradwyr Cymraeg yn ôl y cyfrifiad, 1891 i 2021: o 54.4% i’r isaf, 18.7% yn 1991, i fyny i 20.8% yn 2001, 17.8% yn 2021">'
         '<defs><linearGradient id="gAreaRv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2453d" stop-opacity=".35"/><stop offset="1" stop-color="#e2453d" stop-opacity="0"/></linearGradient></defs>')
    for v in (0, 20, 40, 60):
        s += f'<line class="grid" x1="{l}" x2="{w - r}" y1="{n(Y(v))}" y2="{n(Y(v))}"/><text x="{l - 6}" y="{n(Y(v) + 3.5)}" text-anchor="end">{v}%</text>'
    for yv in (1891, 1921, 1951, 1981, 2021):
        s += f'<text x="{n(X(yv))}" y="{h - 8}" text-anchor="middle">{yv}</text>'
    marks = [(1962, "1", "Tynged yr Iaith", "Tynged yr Iaith"), (1982, "2", "S4C", "S4C"), (2001, "3", "First rise for a century", "Y cynnydd cyntaf ers canrif")]
    for yr, k, en, cy in marks:
        s += (f'<line class="rv-mark" x1="{n(X(yr))}" x2="{n(X(yr))}" y1="{n(Y(52))}" y2="{n(Y(0))}"/>'
              f'<circle class="rv-num" cx="{n(X(yr))}" cy="{n(Y(55))}" r="9"/><text class="rv-k" x="{n(X(yr))}" y="{n(Y(55) + 3.8)}" text-anchor="middle">{k}</text>')
    pts = [f"{X(c[0]):.1f},{Y(c[1]):.1f}" for c in C]
    s += f'<path class="area" style="fill:url(#gAreaRv)" d="M{" L".join(pts)} L{n(X(2021))},{n(Y(0))} L{n(X(1891))},{n(Y(0))}Z"/><polyline class="ln" points="{" ".join(pts)}"/>'
    for i, c in enumerate(C):
        end = i == 0 or i == len(C) - 1
        s += f'<circle class="{"end" if end or c[0] == 2001 else ""}" cx="{n(X(c[0]))}" cy="{n(Y(c[1]))}" r="{4.5 if end or c[0] == 2001 else 3}"><title>{c[0]}: {c[1]}%</title></circle>'
        if end or c[0] in (1961, 1991, 2001):
            anchor = "start" if i == 0 else "end" if end else "middle"
            dx = 8 if i == 0 else -6 if end else 0
            y = Y(c[1]) + 24 if c[0] == 1991 else Y(c[1]) - 10  # 1991 under the line, so it never meets 2001
            s += f'<text class="val" x="{n(X(c[0]) + dx)}" y="{n(y)}" text-anchor="{anchor}">{c[1]}%</text>'
    key = "".join(f'<li><b>{k}</b> {bi(f"{en}, {yr}", f"{cy}, {yr}")}</li>' for yr, k, en, cy in marks)
    return (f'<figure class="rv-chart-fig"><div class="chart-wrap">{s}</svg></div>'
            f'<figcaption><ol class="rv-key">{key}</ol>{bi("Share of people aged three and over who could speak Welsh, at each census from 1891 to 2021. No census was taken in 1941. Figures from the census (Office for National Statistics).", "Canran y bobl tair oed a hŷn a allai siarad Cymraeg, ym mhob cyfrifiad o 1891 hyd 2021. Ni chynhaliwyd cyfrifiad yn 1941. Ffigurau’r cyfrifiad (y Swyddfa Ystadegau Gwladol).")}</figcaption></figure>')


def buyr(r):
    """The home Further reading row's buy links (r["b"] from data.py); app.js draws the same."""
    if not r.get("b"):
        return ""
    return (f'<span class="ref-buy">{bi("Buy:", "Prynu:")} <a href="{e(r["b"][0])}" target="_blank" rel="noopener nofollow">Amazon</a>'
            f' · <a href="{e(r["b"][1])}" target="_blank" rel="noopener nofollow">AbeBooks</a></span>')


def ssr_books():
    def title(r):
        return f'<a href="{e(r["u"])}" target="_blank" rel="noopener"><b>{e(r["t"])}</b></a>' if r.get("u") else f"<b>{e(r['t'])}</b>"
    return "".join(f"<li>{title(r)}<span>{bi(r['n'], r['nCy'])}</span>{buyr(r)}</li>" for r in D.READING)


def reading_page():
    """further-reading.html: every book in the home page's Further reading, with notes and Buy links (Ifan: Show all opens a page)."""
    def li(r):
        who, title = r["t"].split(", ", 1)
        t = f'<a href="{e(r["u"])}" target="_blank" rel="noopener"><cite>{e(title)}</cite> ↗</a>' if r.get("u") else f"<cite>{e(title)}</cite>"
        return f'<li><span class="ref-w">{e(who)}</span>, {t}<span class="ref-n">{bi(r["n"], r["nCy"])}</span>{buyr(r)}</li>'
    n = len(D.READING)
    main = (hero("tudor", f'<a href="index.html">{SITE}</a>', "book", "Further reading", "Darllen pellach", "The best books on Welsh history", "Y llyfrau gorau ar hanes Cymru",
                 f"The {n} books we would hand anyone who wants to know the story of Wales.", f"Y {n} llyfr y byddem yn eu rhoi i unrhyw un sydd am wybod stori Cymru.", art="book")
            + section(f'<div class="narrow"><section class="refs"><ul>{"".join(li(r) for r in BO.oldest_first(D.READING, lambda r: r["n"]))}</ul></section>'
                      f'<p class="refs-all"><a class="btn solid" href="books-and-authors.html">{bi("Every book on the site, with its authors, period by period", "Pob llyfr ar y wefan, gyda’u hawduron, fesul cyfnod")} →</a></p>'
                      f'<p class="refs-all"><a class="btn" href="online-sources.html">{bi("The best websites on Welsh history", "Y gwefannau gorau ar hanes Cymru")} →</a> <a class="btn" href="videos.html">{bi("Videos on Welsh history", "Fideos am hanes Cymru")} →</a></p></div>', top=True))
    return page("further-reading.html", "Further reading: the best books on Welsh history · History of Wales",
                f"The {n} best books on the history of Wales, from John Davies and Gwynfor Evans to Jan Morris, each with a link and where to buy it.", main, era="tudor", track="further-reading")


def online_page():
    """online-sources.html: every website in the home page's Online list, then every website the pages' reading lists cite."""
    def short(u):
        return re.sub(r"/$", "", re.sub(r"^https://(www[.])?", "", u))

    def li(r):
        cy = r.get("uCy") or r["u"]
        if cy == r["u"]:
            a = f'<a href="{e(r["u"])}" target="_blank" rel="noopener"><b>{bi(r["t"], r.get("tCy", r["t"]))}</b> ↗</a>'
        else:
            a = (f'<a class="l-en" lang="en" href="{e(r["u"])}" target="_blank" rel="noopener"><b>{e(r["t"])}</b> ↗</a>'
                 f'<a class="l-cy" lang="cy" href="{e(cy)}" target="_blank" rel="noopener"><b>{e(r.get("tCy", r["t"]))}</b> ↗</a>')
        # the address shown is the one the link opens in each language (review list 7, no. 132)
        d = e(short(r["u"])) if cy == r["u"] else bi(short(r["u"]), short(cy))
        return f'<li>{a}<span class="ref-d"> {d}</span></li>'
    seen, more = {short(r["u"]) for r in D.ONLINE}, []
    for v in list(REF.REFS.values()) + list(REF2.PAGES.values()):
        for it in (v or {}).get("items", []):
            if it[0] == "w" and len(it) > 6 and it[6] and it[2] not in {m[2] for m in more} and short(it[6]) not in seen:
                more.append(it)
                seen.add(short(it[6]))   # one entry per address: the same record under two titles was listed twice (review list 7, no. 146)
    more.sort(key=lambda it: it[2].lower())
    rows = "".join(f'<li><span class="ref-w">{e(it[1])}</span>, <a href="{e(it[6])}" target="_blank" rel="noopener"><cite>{e(it[2])}</cite> ↗</a>'
                   f'<span class="ref-n">{bi(it[4], it[5])}</span></li>' for it in more)
    n = len(D.ONLINE)
    main = (hero("today", f'<a href="index.html">{SITE}</a>', "book", "Online", "Ar-lein", "The best websites on Welsh history", "Y gwefannau gorau ar hanes Cymru",
                 f"The {n} best places online to read, search and see the history of Wales, all free.", f"Y {n} lle gorau ar-lein i ddarllen, chwilio a gweld hanes Cymru, i gyd am ddim.", art="book")
            + section(f'<div class="narrow"><section class="refs"><ul>{"".join(li(r) for r in D.ONLINE)}</ul></section>'
                      + (f'<section class="refs"><h2>{bi("More websites the pages of this site use", "Rhagor o wefannau a ddefnyddir gan dudalennau’r wefan hon")}</h2><ul>{rows}</ul></section>' if more else "")
                      + f'<p class="refs-all"><a class="btn" href="further-reading.html">{bi("The best books on Welsh history", "Y llyfrau gorau ar hanes Cymru")} →</a> <a class="btn" href="videos.html">{bi("Videos on Welsh history", "Fideos am hanes Cymru")} →</a></p></div>', top=True))
    return page("online-sources.html", "Online: the best websites on Welsh history · History of Wales",
                "The best free websites for the history of Wales: the Dictionary of Welsh Biography, the National Library, Welsh Newspapers, Coflein and more.", main, era="today", track="online-sources")


# ---------- Videos (Ifan, 18 November 2026): history channels on YouTube, src/videos.json ----------
VIDEO_BLURBS = {
    "UCTQ5F2RP9IE43ul3dduY95g": ("Talks and videos by Alan Wilson and Baram Blackett, the Cardiff historians who made the ancient British records, the two King Arthurs and the Coelbren alphabet the work of their lives.",
                                 "Sgyrsiau a fideos gan Alan Wilson a Baram Blackett, haneswyr Caerdydd a wnaeth hen gofnodion y Brytaniaid, y ddau Frenin Arthur a gwyddor y Coelbren yn waith eu bywydau."),
    "UCOzZPfVPqYWKMqm7f7pyPaQ": ("Britain’s Hidden History, begun by K. Ross Broadstock and carried on by its members: walks to the old sites of south Wales, readings from Wilson and Blackett, and talks on Coelbren, King Arthur and the ancient Britons.",
                                 "Britain’s Hidden History, a ddechreuwyd gan K. Ross Broadstock ac a gariwyd ymlaen gan ei aelodau: teithiau i hen safleoedd de Cymru, darlleniadau o Wilson a Blackett, a sgyrsiau am y Coelbren, y Brenin Arthur a’r hen Frytaniaid."),
    "UCA0fNrK9GWJilYwGncU6yCA": ("Caleb Howells, the author of two history books, takes one question at a time: the kings of Wales, King Arthur and his family, the Britons and the end of Roman Britain. Here are his videos on the history of Wales and Britain.",
                                 "Mae Caleb Howells, awdur dau lyfr hanes, yn mynd i’r afael ag un cwestiwn ar y tro: brenhinoedd Cymru, y Brenin Arthur a’i deulu, y Brytaniaid a diwedd Prydain Rufeinig. Dyma ei fideos ar hanes Cymru a Phrydain."),
    "UC22uGvImj3o7m9Zf11jEDkg": ("A history channel made in Powys: the medieval kingdoms of Wales, lost kings, sunken lands and forgotten corners of the history of Wales.",
                                 "Sianel hanes a wnaed ym Mhowys: teyrnasoedd canoloesol Cymru, brenhinoedd coll, tiroedd a foddwyd a chorneli anghofiedig o hanes Cymru."),
    "UChaSOVV7bgdKCalTUCBOtKg": ("Cadw is the Welsh Government’s historic environment service, which cares for the castles, abbeys, courts and ancient monuments of Wales. Its videos fly over the great castles, rebuild lost buildings and tell of the princes, saints and women of Welsh history. Cadw makes almost every video in English and in Welsh, and the Welsh pages of this site show the Welsh one.",
                                 "Cadw yw gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru, sy’n gofalu am gestyll, abatai, llysoedd a henebion hynafol Cymru. Mae ei fideos yn hedfan dros y cestyll mawr, yn ailgodi adeiladau coll ac yn adrodd hanes tywysogion, seintiau a merched hanes Cymru. Mae Cadw yn gwneud bron pob fideo yn Gymraeg ac yn Saesneg, ac ar dudalennau Cymraeg y wefan hon fe welwch y fersiwn Gymraeg."),
    "UCHrn5lixSN1Ru6yZK6Y7XMg": ("Graham Loveluck-Edwards, author of Historic Pubs of Wales and a broadcaster on Bro Radio, tells the history on the doorstep of Glamorgan: the saints Cadog and Dwynwen, Owain Glyndŵr at Coity, the lost towns of Kenfig and Candleston, King Arthur’s Stone on Gower, the Mari Lwyd and the old Welsh Christmas, and the folklore, pubs and churches of the Vale.",
                                 "Mae Graham Loveluck-Edwards, awdur Historic Pubs of Wales a darlledwr ar Radio Bro, yn adrodd yr hanes ar garreg drws Morgannwg: y seintiau Cadog a Dwynwen, Owain Glyndŵr yng Nghoety, trefi coll Cynffig a Candleston, Maen Ceti ar Benrhyn Gŵyr, y Fari Lwyd a’r hen Nadolig Cymreig, a llên gwerin, tafarnau ac eglwysi’r Fro."),
}


def videos_page():
    """videos.html: videos on the history of Wales from six YouTube channels Ifan chose (Cadw added 23 Nov 2026, Graham Loveluck-Edwards 29 Nov 2026). Each video is a link to YouTube
    (nothing is embedded, so no YouTube cookies); the pictures are YouTube's own small stills, loaded only when seen."""
    chans = json.loads(read("videos.json"))
    first = 12   # newest videos shown as pictures; the rest in a plain list under them

    def link(vid, t, ln, date, card, cls=""):
        u = f'https://www.youtube.com/watch?v={vid}'
        meta = " · ".join(x for x in (ln, date[:4]) if x)
        c = f' class="{cls}" lang="{cls[2:]}"' if cls else ""
        if card:
            return (f'<a{c} href="{e(u)}" target="_blank" rel="noopener">'
                    f'<img src="https://i.ytimg.com/vi/{e(vid)}/mqdefault.jpg" width="320" height="180" loading="lazy" alt="">'
                    f'<b>{e(t)}</b><span class="vid-m">{e(meta)}</span></a>')
        return f'<span{c}><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a> <span class="vid-m">{e(meta)}</span></span>'

    def item(v, card):
        """A video. Cadw (23 Nov 2026) makes each video twice, in English and in Welsh: "cyId" is the Welsh one, shown on the
        Welsh page; "tCy" alone is a Welsh title for a video made in both languages at once."""
        d = v.get("date", "")
        tcy = v.get("tCy", v["t"])
        if v.get("cyId"):
            a = link(v["id"], v["t"], v.get("len"), d, card, "l-en") + link(v["cyId"], tcy, v.get("lenCy"), d, card, "l-cy")
        elif tcy != v["t"]:
            a = link(v["id"], v["t"], v.get("len"), d, card, "l-en") + link(v["id"], tcy, v.get("len"), d, card, "l-cy")
        else:
            a = link(v["id"], v["t"], v.get("len"), d, card)
        words = v["t"] if tcy == v["t"] else f'{v["t"]} {tcy}'
        cls = ' class="vid"' if card else ""
        return f'<li{cls} data-t="{e(words.lower())}">{a}</li>'

    total = sum(len(c["videos"]) for c in chans)
    body = ""
    for c in chans:
        en, cy = VIDEO_BLURBS.get(c["id"], ("", ""))
        vs = c["videos"]
        rest = vs[first:]
        body += (f'<section class="vid-ch" id="{e(c["id"])}"><h2>{e(c["name"])}</h2><p class="vid-about">{bi(en, cy)}</p>'
                 f'<p class="vid-open"><a class="btn" href="{e(c["url"])}" target="_blank" rel="noopener">{bi("Open the channel on YouTube", "Agor y sianel ar YouTube")} ↗</a></p>'
                 f'<ul class="vid-grid">{"".join(item(v, True) for v in vs[:first])}</ul>'
                 + (f'<details class="vid-more"><summary>{bi(f"All {len(vs)} videos from this channel", f"Pob un o’r {len(vs)} fideo o’r sianel hon")}</summary>'
                    f'<ul class="vid-list">{"".join(item(v, False) for v in rest)}</ul></details>' if rest else "")
                 + "</section>")
    jump = "".join(f'<a href="#{e(c["id"])}">{e(c["name"])}</a>' for c in chans)
    intro = (f'<p>{bi("These are videos about the history of Wales and the ancient Britons from six channels on YouTube that I enjoy, among them Cadw’s own videos of the castles, abbeys and ancient sites of Wales. Each picture opens the video on YouTube in a new tab. The newest videos come first.", "Dyma fideos am hanes Cymru a’r hen Frytaniaid o chwe sianel ar YouTube rwy’n eu mwynhau, yn eu plith fideos Cadw ei hun am gestyll, abatai a safleoedd hynafol Cymru. Mae pob llun yn agor y fideo ar YouTube mewn tab newydd. Daw’r fideos mwyaf newydd yn gyntaf.")}</p>'
             f'<p>{bi("The videos are the work of their makers, and the views in them are theirs. For the story told on this site, start with", "Gwaith eu gwneuthurwyr yw’r fideos, a’u barn hwy sydd ynddynt. Am yr hanes a adroddir ar y wefan hon, dechreuwch gyda")} '
             f'<a href="wales-in-10.html">{bi("Wales in 10 minutes", "Cymru mewn 10 munud")}</a>{bi(", the", ", y")} <a href="timeline.html">{bi("Timeline", "Llinell amser")}</a> '
             f'{bi("or", "neu")} <a href="person-arthur.html">{bi("King Arthur", "y Brenin Arthur")}</a>.</p>'
             f'<p class="vid-jump">{jump}</p>'
             f'<p class="vid-search"><input type="search" class="vid-q" placeholder="Search the videos, for example Arthur or Gwynedd‖Chwilio’r fideos, er enghraifft Arthur neu Gwynedd" aria-label="Search the videos‖Chwilio’r fideos"></p>'
             f'<p class="vid-none" hidden>{bi("No video matches those words.", "Does dim fideo yn cyfateb i’r geiriau hynny.")}</p>'
             f'<p class="vid-n muted" role="status" hidden></p>')
    # accents and the circumflex do not matter ("Glyndwr" finds "Glyndŵr", review list 6, no. 101); a channel with no match,
    # and its link at the top, hide while searching, with the count of videos found (no. 102); clearing the box puts all back
    js = ('<script>(function(){var q=document.querySelector(".vid-q");if(!q)return;'
          'var f=function(x){return String(x).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/[’\x27]/g,"")};'
          'document.querySelectorAll("[data-t]").forEach(function(li){li._t=f(li.getAttribute("data-t"))});'
          'q.addEventListener("input",function(){var w=f(q.value.trim()),n=0;'
          'document.querySelectorAll("[data-t]").forEach(function(li){var ok=!w||li._t.indexOf(w)>-1;li.hidden=!ok;if(ok)n++});'
          'document.querySelectorAll(".vid-more").forEach(function(d){d.open=!!w});'
          'document.querySelectorAll(".vid-ch").forEach(function(sec){var any=!w||!!sec.querySelector("[data-t]:not([hidden])");sec.hidden=!any;var a=document.querySelector(\'.vid-jump a[href="#\'+sec.id+\'"]\');if(a)a.hidden=!any});'
          'var cy=document.documentElement.classList.contains("cy"),c=document.querySelector(".vid-n");c.hidden=!w||!n;c.textContent=w?(cy?n+" fideo yn cyfateb":n+(n===1?" video matches":" videos match")):"";'
          'document.querySelector(".vid-none").hidden=n>0})})()</script>')
    main = (hero("today", f'<a href="index.html">{SITE}</a>', "book", "Watch", "Gwylio", "Videos on the history of Wales", "Fideos am hanes Cymru",
                 f"{total} videos from six YouTube channels: King Arthur, the old kings of Wales, the ancient Britons, the castles of Wales and its hidden places.",
                 f"{total} o fideos o chwe sianel YouTube: y Brenin Arthur, hen frenhinoedd Cymru, yr hen Frytaniaid, cestyll Cymru a’i lleoedd cudd.", art="book")
            + section(f'<div class="narrow vid-intro">{intro}</div>{body}{js}', top=True))
    return page("videos.html", "Videos on the history of Wales · History of Wales",
                f"{total} videos on the history of Wales from six YouTube channels, Cadw among them: King Arthur, the old kings of Wales, the ancient Britons, the castles of Wales and its hidden places.",
                main, era="today", track="videos")


def ssr_online():
    def short(u):
        return re.sub(r"/$", "", re.sub(r"^https://(www[.])?", "", u))
    def li(r):
        cy = r.get("uCy") or r["u"]
        if cy == r["u"]:
            return f'<li><a href="{e(r["u"])}" target="_blank" rel="noopener"><b>{bi(r["t"], r.get("tCy", r["t"]))}</b></a><span>{e(short(r["u"]))}</span></li>'
        return (f'<li><a class="l-en" lang="en" href="{e(r["u"])}" target="_blank" rel="noopener"><b>{e(r["t"])}</b></a>'
                f'<a class="l-cy" lang="cy" href="{e(cy)}" target="_blank" rel="noopener"><b>{e(r.get("tCy", r["t"]))}</b></a>'
                f'<span>{bi(short(r["u"]), short(cy))}</span></li>')
    return "".join(li(r) for r in D.ONLINE)


def ssr_words():
    """Today's ten (app.js picks the same ten by the visitor's date and adds the play buttons)."""
    return "".join(f'<li><b lang="cy">{e(w[0])}</b><span class="say">{e(w[1])}</span><span>{bi(w[2], w[3])}</span></li>' for w in DY.window(WORD_POOL, HOME_DAY, HOME_WORDS))


def home_people():
    """Today's people: one from each of eight ages, taking turns, and people with a picture where an age has enough."""
    ages = [x["id"] for x in D.ERAS]
    by_age = {}
    for p in D.PEOPLE:
        by_age.setdefault(p[1], []).append(p[0])
    for a, ps in by_age.items():
        pics = [x for x in ps if x in DATA["PPH"]]
        by_age[a] = DY.shuffled(pics if len(pics) >= 4 else ps, 1485)
    return DY.mixed_ages(by_age, ages, HOME_DAY, HOME_PEOPLE)


def _proj(lat, lon):
    return ((lon - geo["minx"]) * geo["k"] * geo["sc"], (geo["maxy"] - lat) * geo["sc"])


def ssr_grat():
    g = ""
    for la in (51.5, 52, 52.5, 53):
        y = _proj(la, 0)[1]
        g += f'<path class="grat" d="M-30 {y:.1f}H640"/><text class="grat-l" x="640" y="{y - 5:.1f}" text-anchor="end">{la:.1f}°N</text>'
    for lo in (-5, -4, -3):
        x = _proj(52, lo)[0]
        g += f'<path class="grat" d="M{x:.1f} -20V700"/><text class="grat-l" x="{x + 5:.1f}" y="-12">{abs(lo)}°W</text>'
    return g


def ssr_pins(sel="caernarfon", links=True, labels=True):
    """Every place on the map. With links, each pin opens its own page when scripts are off."""
    out = ""
    for p in D.PLACES:
        x, y = _proj(p["lat"], p["lon"])
        right = x > 430
        ta = f'x="{-14 if right else 14}" y="4" text-anchor="{"end" if right else "start"}"'
        lbl = ((f'<text class="lbl l-en" {ta}>{e(p["en"])}</text><text class="lbl l-cy" {ta}>{e(p["cy"])}</text>' if p.get("cy") and p["cy"] != p["en"]
                else f'<text class="lbl" {ta}>{e(p["en"])}</text>') if labels else "")
        g = (f'<g class="pin{" sel" if p["id"] == sel else ""}" data-era="{p["era"]}" data-pid="{p["id"]}" transform="translate({x:.1f} {y:.1f})">'
             f'<circle class="halo" r="20"/><circle class="dot" r="7"/>{lbl}</g>')
        out += f'<a href="place-{p["id"]}.html" aria-label="{e(p["en"])}‖{e(p.get("cy") or p["en"])}">{g}</a>' if links else g
    return out


def ssr_visit_line(p):
    v = map_visit(p)
    if not v:
        return ""
    return (f'<p class="pc-visit"><b>{bi("Visit", "Ymweld")}:</b> {bi(e(v[0][0].upper() + v[0][1:]), e(v[1][0].upper() + v[1][1:]))} · {bi(v[3], v[4])}'
            + (f' · {e(v[5])}' if v[5] else "")
            + (f' · <a href="{e(v[2])}" target="_blank" rel="noopener">{bi("Times and prices", "Amseroedd a phrisiau")} ↗</a>' if v[2] else "")
            + f' · <a href="{e(v[6])}" target="_blank" rel="noopener">{bi("Directions", "Cyfarwyddiadau")} ↗</a></p>')


def ssr_place_card(pid="caernarfon"):
    p = next(x for x in D.PLACES if x["id"] == pid)
    E = ERA[p["era"]]
    ph = place_ph(pid)
    art = (f'<div class="art has-photo"><img src="{e(ph[0])}" alt="{e(ph[2] + "‖" + ph[3])}" referrerpolicy="no-referrer"></div>' if ph
           else f'<div class="art"><svg aria-hidden="true"><use href="#i-{p["ill"]}"/></svg></div>')
    return (art + f'<div style="display:grid;gap:.3rem"><h3>{bi(p["en"], p["cy"])}</h3></div>'
            f'<div class="meta"><span><b>{bi(E["en"], E["cy"])}</b></span><span>{bi(p["year"], date_cy(p["year"]))}</span><span>{latlon_bi(p["lat"], p["lon"])}</span></div>'
            f'<p class="desc">{bi(p["dEn"], p["dCy"])}</p>{ssr_visit_line(p)}<div style="display:flex;gap:1.2rem;flex-wrap:wrap;align-items:center">'
            f'<a class="wl" href="place-{p["id"]}.html">{bi(p["en"], p["cy"])}</a></div>')


MAP_LABELS = [("caernarfon", "Caernarfon", "Caernarfon"), ("harlech", "Harlech", "Harlech"), ("machynlleth", "Machynlleth", "Machynlleth"),
              ("stdavids", "St Davids", "Tyddewi"), ("senedd", "Cardiff", "Caerdydd"), ("conwy", "Conwy", "Conwy"), ("tintern", "Tintern", "Tyndyrn")]


def ssr_map_teaser():
    """The home page's map: Wales, every place, a few names, and a "You" pin the town finder moves (app.js). One link to the full map."""
    lbl = ""
    for pid, en, cy in MAP_LABELS:
        p = next((x for x in D.PLACES if x["id"] == pid), None)
        if not p:
            continue
        x, y = _proj(p["lat"], p["lon"])
        right = x > 420
        lbl += (f'<g class="mlab" transform="translate({x:.1f} {y:.1f})"><circle r="11"/><text x="{-18 if right else 18}" y="7" text-anchor="{"end" if right else "start"}">'
                f'<tspan class="l-en" lang="en">{e(en)}</tspan><tspan class="l-cy" lang="cy">{e(cy)}</tspan></text></g>')
    return (f'<a class="map-teaser" href="map.html" aria-label="Open the map of Wales‖Agor map Cymru">'
            f'<svg viewBox="-40 -30 680 735" aria-hidden="true" focusable="false"><path class="land" d="{geo["outline"]}"/>'
            f'<g class="pins">{ssr_pins(None, links=False, labels=False)}</g><g class="mlabs">{lbl}</g><g class="you" id="mh-you" style="display:none"></g></svg></a>')


def map_link_cards():
    """Three whole-card links under the home page map, each with a real picture."""
    cards = [("map.html", "map.html", f"{len(D.PLACES)} historic places", f"{len(D.PLACES)} o leoedd hanesyddol", "The map of Wales", "Map Cymru",
              "Every place with its story, its age and how to visit.", "Pob lle gyda’i stori, ei oes a sut i ymweld.", "medieval"),
             ("map.html#kingdoms", "era-kings.html", f"{len(D.KINGDOMS)} moments in time", f"{len(D.KINGDOMS)} adeg mewn amser", "The kingdoms", "Y teyrnasoedd",
              "Gwynedd, Powys, Deheubarth and the rest, as the borders changed.", "Gwynedd, Powys, Deheubarth a’r lleill, wrth i’r ffiniau newid.", "kings"),
             ("castles.html", "castles.html", f"{N_CASTLES:,} castles", f"{N_CASTLES:,} o gestyll", "The castles", "Y cestyll",
              "The castle sites of Wales, Welsh-built and Norman, gathered from the records on one map.", "Safleoedd cestyll Cymru, rhai Cymreig a Normanaidd, wedi’u casglu o’r cofnodion ar un map.", "tudor")]
    out = ""
    for href, pic, n_en, n_cy, t_en, t_cy, d_en, d_cy, era in cards:
        out += (f'<a class="mh-card" href="{href}" data-era="{era}"><span class="mh-pic">{PX.card_img(pic, era) or ""}</span>'
                f'<span class="mh-n">{bi(n_en, n_cy)}</span><span class="mh-t"><b>{bi(t_en, t_cy)}</b><small>{bi(d_en, d_cy)}</small></span><span class="ar" aria-hidden="true">→</span></a>')
    return out


def stories_more():
    """The tile under the long reads on the home page: a fan of their pictures and how many there are."""
    shown = {x["id"] for x in home_stories()}
    faces = "".join(f'<span>{PX.card_img(f"story-{x["id"]}.html", x.get("era")) or ""}</span>' for x in [y for y in F.STORIES if y["id"] not in shown][:4])
    n = len(F.STORIES)
    mn, mx = min(x["mins"] for x in F.STORIES), max(x["mins"] for x in F.STORIES)  # each long read keeps its own time
    return (f'<a class="more-tile rv" href="stories.html"><span class="p-faces" aria-hidden="true">{faces}</span>'
            f'<span class="t"><b>{bi(f"All {n} long reads", f"Pob un o’r {n} erthygl")}</b><small>{bi(f"Essays on the big questions of Welsh history, from {mn} to {mx} minutes.", f"Erthyglau ar gwestiynau mawr hanes Cymru, o {mn} i {mx} munud.")}</small></span>'
            f'<span class="ar" aria-hidden="true">→</span></a>')


ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"]
# One short question for each age on the home page, so a newcomer knows what each chapter answers (Ifan, 2026-11-12).
# Keep them proud and within EDITORIAL.md: kings are kings, the people are Britons or the Cymry.
ERA_Q = {
    "ancient": ("Who raised the great stone tombs and hillforts of Wales?", "Pwy a gododd feddrodau cerrig a bryngaerau mawr Cymru?"),
    "roman": ("How did the Britons of Wales hold out against Rome for thirty years?", "Sut y daliodd Brythoniaid Cymru eu tir yn erbyn Rhufain am ddeng mlynedd ar hugain?"),
    "saints": ("Who were the saints who gave their names to hundreds of Welsh places?", "Pwy oedd y seintiau a roddodd eu henwau i gannoedd o leoedd yng Nghymru?"),
    "kings": ("How did Rhodri Mawr and Hywel Dda draw the kingdoms of Wales together?", "Sut y tynnodd Rhodri Mawr a Hywel Dda deyrnasoedd Cymru ynghyd?"),
    "medieval": ("How did Gwynedd’s rulers come to claim authority across Wales?", "Sut y daeth rheolwyr Gwynedd i hawlio awdurdod ledled Cymru?"),
    "tudor": ("How did the Welsh Bible of 1588 help the language survive?", "Sut y helpodd Beibl Cymraeg 1588 yr iaith i oroesi?"),
    "industrial": ("How did Welsh coal, iron and slate power the world?", "Sut y daeth glo, haearn a llechi Cymru i bweru’r byd?"),
    "modern": ("How did the people of Wales fight to save their language?", "Sut y brwydrodd pobl Cymru i achub eu hiaith?"),
    "today": ("What has Wales done with a parliament of its own?", "Beth y mae Cymru wedi’i wneud â’i senedd ei hun?"),
}
ERA_Q.update(AG12.ERA_Q)
assert set(ERA_Q) == {x["id"] for x in D.ERAS}, "every age needs a question in ERA_Q"
# On phones the twelve age cards are thin strips with the picture behind a dark veil, so the 600 px picture is plenty.
# "200px" makes even a 3x phone screen (200 x 3 = 600) fetch it;
# without it phones fetched the 1400 px pictures, about 2 MB for the twelve. Wide screens still use 40vw.
POSTER_SIZES = "(max-width: 700px) 200px, 40vw"
AGES_HTML = "".join(
    f'<a class="poster" href="era-{x["id"]}.html" data-era="{x["id"]}">{PX.card_img(f"era-{x['id']}.html", sizes=POSTER_SIZES) or A.scene(ERA_ART[x["id"]], COL[x["id"]])}<span class="shade"></span><span class="rn"><span class="vh">{bi("Age", "Oes")} </span>{ROMAN[i]}<span class="vh">: </span></span>'
    f'<div class="txt"><span class="span">{bi(x["spanEn"], x["spanCy"])}</span><h3>{bi(x["en"], x["cy"])}</h3><span class="q">{bi(*ERA_Q[x["id"]])}</span><p>{bi(x["blurbEn"], x["blurbCy"])}</p></div></a>'
    for i, x in enumerate(D.ERAS))
# The scrolling words band under the hero (Ifan, 14 Nov 2026). Each word is a link to its page and is painted with a picture
# (src/static/mq/<key>.webp, made by tools/make_marquee_pictures.py). It drifts by itself (the gold second row was taken out,
# Ifan 21 Nov 2026). Between the words fly a little red dragon and a daffodil,
# turn and turn about, so keep an even number of words or two dragons meet where the band loops.
# Since 23 Nov 2026 (Ifan, 21 Nov) the band shows only the headings of the Menu (ten since 24 Nov 2026), each painted with one of the pictures;
# the Places and Maps card became the Scheduled Monuments Map (sites.html), Ifan 23 Nov 2026.
# Since 28 Nov 2026 (Ifan: "update the scrolling text so its got those 12 in it") the band shows exactly the Menu's 12 big
# headings in the Menu's order, Home first, taken from NAV_BIG so the two never drift apart. Each word keeps its own picture.
_MQ_KEY = {"wales-in-10.html": "start", "topics.html": "topics", "index.html#chapters": "ages", "timeline.html": "battles",
           "people.html": "people", "explore-places.html": "places", "stories.html": "stories", "library.html": "books",
           "legends.html": "legends", "welsh.html": "family", "play.html": "play"}
MARQ = [("Home", "Hafan", "index.html", "home")] + [
    ("Learn Cymraeg" if en == "Learn Welsh" else en, cy, h, _MQ_KEY[h]) for h, en, cy, de, dc in NAV_BIG]
assert len(MARQ) % 2 == 0, "the words band needs an even number of words (dragon, daffodil, dragon...)"
_MQ_DAFF = ('<svg class="mq-daff" viewBox="0 0 32 32"><path d="M15 31c.6-6 .8-10 1-14" stroke="#4f9a4a" stroke-width="2" fill="none" stroke-linecap="round"/>'
            '<path d="M16 26c-3-1-6-3-7-6 3 0 6 2 7 5" fill="#4f9a4a"/>'
            '<g fill="#f6dc6b">' + "".join(f'<ellipse cx="16" cy="6.2" rx="3.3" ry="5.6" transform="rotate({a} 16 12)"/>' for a in range(0, 360, 60)) + '</g>'
            '<circle cx="16" cy="12" r="4.4" fill="#f2a12c"/><circle cx="16" cy="12" r="2.4" fill="#d9771c"/></svg>')
_MQ_DRAGON = '<img class="mq-drag" src="mq-dragon.webp?v=2" width="109" height="90" alt="" decoding="async">'


def _mq_sep(i):
    return f'<i aria-hidden="true">{_MQ_DRAGON if i % 2 == 0 else _MQ_DAFF}</i>'


# two copies of the top row so it can loop for ever; the second copy is hidden from screen readers and the Tab key.
MARQUEE = "".join(f'<a class="mq-{k}" href="{u}" draggable="false">{bi(a, b)}</a>{_mq_sep(i)}' for i, (a, b, u, k) in enumerate(MARQ)) + \
    "".join(f'<a class="mq-{k}" href="{u}" draggable="false" tabindex="-1" aria-hidden="true">{bi(a, b)}</a>{_mq_sep(i)}' for i, (a, b, u, k) in enumerate(MARQ))


# The "History of Wales" / "Hanes Cymru" line above the big Cymru was removed at Ifan's request (14 Nov 2026); the logo and the
# h1's label still name the site.
HERO_NAME = ""


def fill(fragment, active="", skip="#main", home=False):
    return (fragment.replace("__NAV__", nav(active, skip, home)).replace("__SEARCHFIELD__", search_field()).replace("__HERONAME__", HERO_NAME).replace("__FOOTER__", footer()).replace("__AGES__", AGES_HTML).replace("__MARQUEE__", MARQUEE)
            .replace("__STORIES__", "".join(story_card(x, k == 0) for k, x in enumerate(home_stories())))
            .replace("__NSTORIES__", str(len(F.STORIES))).replace("__NPEOPLE__", str(len(D.PEOPLE))).replace("__NPLACES__", str(len(D.PLACES))).replace("__NEVENTS__", str(len(D.EVENTS)))
            .replace("__NCASTLES_FMT__", f"{N_CASTLES:,}").replace("__NCASTLES__", str(N_CASTLES))
            .replace("__TODAY__", ssr_today()).replace("__FACT__", ssr_fact()).replace("__FACTHREF__", ssr_fact_href()).replace("__TLTEASER__", ssr_tl_teaser()).replace("__CHART__", ssr_chart()).replace("__CENSUSTABLE__", census_table())
            .replace("__BOOKS__", ssr_books()).replace("__ONLINE__", ssr_online()).replace("__WORDS__", ssr_words())
            .replace("__PEOPLEHOME__", ssr_people(home_people())).replace("__PEOPLEALL__", ssr_people_all()).replace("__MAPTEASER__", ssr_map_teaser()).replace("__MAPCARDS__", map_link_cards()).replace("__STORIESMORE__", stories_more())
            .replace("__WALES__", geo["outline"]).replace("__GRAT__", ssr_grat()).replace("__PINS__", ssr_pins()).replace("__PLACECARD__", ssr_place_card())
            .replace("__EVIKEY__", EVID.key(bi)).replace("__NEWS__", news_strip()).replace("__LEGENDS__", "".join(legend_card(x) for x in home_legends())).replace("__PLAY__", play_cards(home=True)))


index_head = head.replace("</style>", extra_css + PRINT_CSS + EXTRA_PAGE_CSS + "\n</style>", 1)
_home_style = index_head[index_head.index("<style>") + 7: index_head.index("</style>")]
index_head = re.sub(r"<title>.*?</title>\n", "", index_head, count=1)
index_head = re.sub(r'<meta name="description"[^>]*>\n', "", index_head, count=1)
_bare_head = index_head
index_head = (head_tags("History of Wales: Welsh history from the first people to today",
                        "The history of Wales in full from the first people to today: over 9,000 pages in English and Cymraeg, told from the original records with sources.",
                        "", "website", card_for("index.html", "Cymru", "")) + SEO.ld_script(SEO.home_ld(BASE_URL)) + "\n" + index_head)
_body_filled = (body.replace("__WALES__", geo["outline"]).replace("__WELSHV__", str(WELSH_JS_VER)).replace("__PNV__", PN_VER)
                .replace("__DATA__", json.dumps(DATA, ensure_ascii=False, separators=(",", ":")))
                .replace("__TOWNS__", json.dumps(TW.TOWNS, ensure_ascii=False, separators=(",", ":")))
                .replace("__APP__", app)
                .replace("</body>", "") + TAIL_JS)
index_fragment = fill(index_head + _body_filled, home=True)  # no document skeleton


def app_page(path, title, desc, hero_html, section_file, active, skip):
    """A page that reuses the home page's script with only one of its sections (timeline, quiz)."""
    hero_html = PX.dress(path, None, hero_html)
    h = re.sub(r'<header class="hero" id="top">.*?</header>', lambda m: hero_html, _bare_head, count=1, flags=re.S)
    h = re.sub(r"<script>\n/\* Speed \(8 Dec 2026\).*?</script>\n", "", h, count=1, flags=re.S)  # the home page's land picture is fetched on the home page only (audit 21 Dec 2026, D25)
    h = head_tags(title, desc, path, image=card_for(path, title, desc)) + SEO.ld_script(SEO.page_ld(BASE_URL, path, title, desc, "website", None, hero_html)) + "\n" + h
    # Full Lists box on people.html etc.; then the footer and the page's scripts (a comment once swallowed these, 27 Nov 2026)
    b = "<main>\n" + full_lists_box(path, None) + read(section_file) + "</main>\n" + _body_filled[_body_filled.index("__FOOTER__"):]
    return fill(h + b, active, skip)


_tl_hero = (f'<header class="era-hero has-art" id="top" data-era="kings"><div class="hero-art">{A.scene("arches", COL["kings"])}</div><div class="wrap"><p class="crumbs"><a href="index.html" data-cy="Hanes Cymru">History of Wales</a> / <a href="timeline.html" aria-current="page" data-cy="Llinell amser">Timeline</a></p>'
            '<p class="span" data-cy="230,000 CC – heddiw">230,000 BC – today</p>'
            '<h1 data-cy="Llinell amser">Timeline</h1><p class="lede" data-cy="Holl hanes Cymru mewn dyddiadau. Sgroliwch drwy’r oesoedd neu dewiswch un.">The whole history of Wales in dates. Scroll through the ages, or pick one.</p>__SEARCHFIELD__</div></header>')
tl_fragment = app_page("timeline.html", "Timeline · History of Wales", "Every date in the history of Wales, from 230,000 BC to today, in English and Cymraeg.", _tl_hero, "timeline_section.html", "timeline.html", "#timeline")
# "See it on the map" on the timeline opens a small map over the page, so the reader keeps their place (site audit, November 2026).
TL_MAP = (f'<dialog class="tl-map" id="tl-map" aria-labelledby="tlm-h"><div class="tlm-in">'
          f'<button type="button" class="tlm-x" data-tlm-x aria-label="Close‖Cau">×</button>'
          f'<svg class="tlm-svg" viewBox="-10 -10 630 691" aria-hidden="true"><path class="land" d="{geo["outline"]}"/><g id="tlm-pin"></g></svg>'
          f'<div class="tlm-txt"><p class="eyebrow" id="tlm-yr"></p><h3 id="tlm-h"></h3><p id="tlm-d"></p>'
          f'<p class="tlm-go"><a class="btn solid" id="tlm-place" href="#">{bi("Read about the place", "Darllen am y lle")} →</a> '
          f'<a class="btn" id="tlm-big" href="map.html">{bi("Open the big map", "Agor y map mawr")}</a></p></div></div></dialog>')
tl_fragment = tl_fragment.replace("<!--TLMAP-->", TL_MAP, 1)
# The whole Timeline is in the page itself, exactly as app.js would draw it (Ifan, 18 Dec 2026: the list was drawn twice on
# loading, a short list here and the full one by app.js, so Firefox moved and stuttered). Every event with its words,
# evidence label, page link and map button; the age cards, subject pills, event count and year box too. app.js sees
# data-ssr="full" on #events and keeps all of it on the first load, drawing the list again only when a filter changes it.
# Each piece below mirrors its function in src/app.js (renderTimeline, eviTag, yearLabel, topicChips, renderAgesBar,
# setActive, showYear): change both together. Before 19 Nov 2026 the page had no list at all without scripts (fourth audit).
def _raw_bi(en, cy, tag="span", cls=""):
    """bi() for words that are already HTML (no escaping)."""
    if en == cy:
        return en
    c = f" {cls}" if cls else ""
    return f'<{tag} class="l-en{c}" lang="en">{en}</{tag}><{tag} class="l-cy{c}" lang="cy">{cy}</{tag}>'


def _tl_fmt(n):  # app.js fmt(): 2026, not 2,026; 230,000 BC keeps its comma
    n = abs(n)
    return f"{n:,}" if n >= 10000 else str(n)


def _tl_year(ev, cy):  # app.js yearLabel()
    y, c, end = ev[1], ev[2], ev[3]
    pre = ("tua " if cy else "c. ") if c else ""
    if y < 0:
        return f"{pre}{_tl_fmt(y)} {'CC' if cy else 'BC'}"
    if y < 1000:
        return f"{pre}{y} OC" if cy else f"{pre}AD {y}"
    return f"{pre}{y}" + (f"–{end}" if end else "")


def _tl_dial_year(ev, cy):  # app.js showYear() paint(), for the first event
    v = ev[1]
    neg, a = v < 0, abs(v)
    return (('<small style="margin:0 .1em 0 0">c. </small>' if ev[2] else "") + ("<small>AD </small>" if not neg and a < 1000 and not cy else "") + _tl_fmt(a)
            + (f"<small> {'CC' if cy else 'BC'}</small>" if neg else ("<small> OC</small>" if a < 1000 and cy else "")))


_TL_EVK = "".join(EVID.event_kind(ev) if ev[0] in EVID.EARLY else "-" for ev in D.EVENTS)


def _tl_evi(i, ev):  # app.js eviTag()
    lab = EVID.LABELS.get(_TL_EVK[i])
    if not lab:
        return ""
    keys = EVID.event_src_key(ev) if ev[0] in EVID.EARLY else None
    tag = lambda n: f'<span class="evi" data-k="{_TL_EVK[i]}"><span class="vh"> (</span>{e(lab[n])}' + ('<span class="vh">: </span></span>' if keys else '<span class="vh">)</span></span>')
    if not keys:
        return _raw_bi(tag(0), tag(1))
    src = ["; ".join((EVID.SOURCES.get(x) or ("", ""))[n] for x in keys.split("+")) for n in (0, 1)]
    return _raw_bi(tag(0) + f'<span class="evi-src">{e(src[0])}<span class="vh">)</span></span>', tag(1) + f'<span class="evi-src">{e(src[1])}<span class="vh">)</span></span>')


def _tl_en(t):
    """An event's English words as data.js gives them to app.js: cite markers out, the Cymraeg rule in (write() runs
    CYR.fix_data on data.js). The list is marked keep-case so the page's own passes (place names, regions, Title Case)
    leave these words alone: the first load and a list redrawn by a filter then read the same."""
    import cymraeg_rule as CYR_
    return CYR_.fix_html(CITE.strip(t), "data.js")


def _tl_ssr():
    out, last = [], None
    for i, ev in enumerate(D.EVENTS):
        if ev[0] != last:
            E = ERA[ev[0]]
            out.append(f'<li class="era-head" id="era-{E["id"]}" data-era="{E["id"]}"><span class="eyebrow">{bi(E["spanEn"], E["spanCy"])}</span><h3>{bi(E["en"], E["cy"])}</h3>'
                       f'<button type="button" data-open="{E["id"]}">{bi("Read the chapter", "Darllen y bennod")}</button></li>')
            last = ev[0]
        title = bi(_tl_en(ev[5]), ev[6])
        mapb = (f'<button type="button" class="maplink" data-map="{ev[10]}"><svg aria-hidden="true"><use href="#i-pin"/></svg>{bi("See it on the map", "Gweld ar y map")}</button>' if ev[10] else "")
        out.append(f'<li class="ev wl-card{" key" if ev[9] else ""}{" on" if i == 0 else ""} keep-case" id="ev-{i}" data-i="{i}" data-era="{ev[0]}"><time>{bi(_tl_year(ev, False), _tl_year(ev, True))}</time>'
                   f'<h4 class="keep-case">{title}{_tl_evi(i, ev)}</h4><p class="keep-case">{bi(_tl_en(ev[7]), CITE.strip(ev[8]))}</p><div class="links"><a class="wl" href="{EP.href(ev)}">{title}</a>{mapb}</div></li>')
    return "".join(out)


def _tl_counts():
    c = {}
    for ev in D.EVENTS:
        c[ev[0]] = c.get(ev[0], 0) + 1
    return c


def _tl_topics():  # app.js topicChips(), "All" chosen: one row per language, as each sorts the subjects A to Z in its own words
    import unicodedata
    import cymraeg_rule as CYR_
    def n(k):
        return sum(1 for i, ev in enumerate(D.EVENTS) if k == "" or (ev[9] if k == "key" else int(k) in EVT[i]))
    def key(w, cy):
        w = re.sub(r"^(The|Yr?) ", "", w)
        w = re.sub(r"^Ch", "Cz", w) if cy else w
        return unicodedata.normalize("NFD", w).encode("ascii", "ignore").decode().casefold()
    out = []
    for cy, cls in ((False, "l-en"), (True, "l-cy")):
        subj = sorted(([str(k), t[2] if cy else CYR_.fix_text(t[1])] for k, t in enumerate(TLT)), key=lambda o: key(o[1], cy))   # sorted by the words shown ("The Cymry abroad")
        opts = [["", "Y cyfan" if cy else "All"], ["key", "Trobwyntiau" if cy else "Turning points"]] + subj
        out += [f'<button type="button" class="chip tl-subj {cls}" lang="{"cy" if cy else "en"}" data-v="{o[0]}" aria-pressed="{"true" if o[0] == "" else "false"}">{e(o[1])} <span class="c-dates">{n(o[0])}</span></button>'
                for o in opts if n(o[0]) or o[0] == ""]
    return "".join(out)


# A link to one age (timeline#era-medieval) shows that age from the first thing painted: Chrome used to paint the top of the page
# and jump 130 to 400 ms later. The head asks the browser to wait for the end of the list (only when the address names an age or
# an event), and the script there goes to it at once, without the smooth scroll (outside audit, 1 Jan 2027, J01-090).
TL_WAIT = ('<script>if(/^#(?:era|ev)-/.test(location.hash)){var l=document.createElement("link");l.rel="expect";l.href="#tl-end";'
           'l.setAttribute("blocking","render");document.head.appendChild(l)}</script>\n')
TL_END = ('<script id="tl-end">(function(){var h=/^#(?:era|ev)-/.test(location.hash)&&document.getElementById(location.hash.slice(1)),'
          'r=document.documentElement;if(h){r.style.scrollBehavior="auto";h.scrollIntoView(/^#ev-/.test(location.hash)?{block:"center"}:true);'
          'addEventListener("load",function(){setTimeout(function(){r.style.scrollBehavior=""},600)})}})()</script>')


def _tl_controls(frag):
    counts, ev0 = _tl_counts(), D.EVENTS[0]
    ages = "".join(f'<li><a href="#era-{E["id"]}" data-era="{E["id"]}" data-age="{E["id"]}"{' aria-current="true"' if E["id"] == ev0[0] else ""}><i aria-hidden="true">{k + 1}</i><b>{bi(E["en"], E["cy"])}</b><small>{bi(E["spanEn"], E["spanCy"])}'
                   f'<span class="vh">, </span><span class="tl-ages-n">{counts.get(E["id"], 0)} {bi("events", "digwyddiad")}</span></small></a></li>' for k, E in enumerate(D.ERAS))
    seen0 = {ev0[0]: 1}
    bar = "".join(f'<div data-era="{E["id"]}" style="--n:{counts[E["id"]]}" title="{e(E["en"])}‖{e(E["cy"])}"><i style="--p: {seen0.get(E["id"], 0) / counts[E["id"]]:g};"></i></div>' for E in D.ERAS)
    E0 = ERA[ev0[0]]
    swaps = [
        ('<ol class="tl-ages-row" id="tl-ages"></ol>', f'<ol class="tl-ages-row" id="tl-ages">{ages}</ol>'),
        ('<span class="people-count" id="tl-count" role="status"></span>', f'<span class="people-count" id="tl-count" role="status">{len(D.EVENTS)} {bi("events", "digwyddiad")}</span>'),
        ('<div class="chips" id="tl-topic" role="group" aria-label="Filter by subject‖Hidlo yn ôl pwnc"></div>', f'<div class="chips" id="tl-topic" role="group" aria-label="Filter by subject‖Hidlo yn ôl pwnc">{_tl_topics()}</div>'),
        ('placeholder="e.g. 1282, Hywel, Tryweryn"', 'placeholder="e.g. 1282, Hywel, Tryweryn‖e.e. 1282, Hywel, Tryweryn"'),
        ('<div class="dial" id="dial">', f'<div class="dial" id="dial" data-era="{ev0[0]}">'),
        ('<div class="yr" id="dial-yr">230,000<small> BC</small></div>', f'<div class="yr" id="dial-yr">{_raw_bi(_tl_dial_year(ev0, False), _tl_dial_year(ev0, True))}</div>'),
        ('<div class="era-name" id="dial-era"></div>', f'<div class="era-name" id="dial-era">{bi(E0["en"], E0["cy"])}</div>'),
        ('<p class="now" id="dial-now"></p>', f'<p class="now keep-case" id="dial-now">{bi(_tl_en(ev0[5]), ev0[6])}</p>'),
        ('<div class="bar" id="dial-bar"></div>', f'<div class="bar" id="dial-bar">{bar}</div>'),
        ('<ol class="events" id="events"></ol>', f'<ol class="events" id="events" data-ssr="full">{_tl_ssr()}</ol>{TL_END}'),
    ]
    for old, new in swaps:
        if old not in frag:
            sys.exit(f"Timeline: '{old[:60]}' not found in timeline_section.html (build.py _tl_controls)")
        frag = frag.replace(old, new, 1)
    return frag


tl_fragment = _tl_controls(tl_fragment)
if "</script>\n" not in tl_fragment[:20000]:
    sys.exit("Timeline: no place in the head for TL_WAIT (build.py)")
tl_fragment = tl_fragment.replace("</script>\n", "</script>\n" + TL_WAIT, 1)
tl_fragment = tl_fragment.replace('<h3 id="tlm-h"></h3>', f'<h3 id="tlm-h">{bi("On the map", "Ar y map")}</h3>', 1)
_qz_hero = (f'<header class="era-hero has-art" id="top" data-era="kings"><div class="hero-art">{A.scene("book", COL["kings"])}</div><div class="wrap"><p class="crumbs"><a href="index.html" data-cy="Hanes Cymru">History of Wales</a> / <a href="play.html" data-cy="Chwarae">Play</a></p>'
            '<p class="span" data-cy="Cwis">Quiz</p>'
            '<h1 data-cy="Faint wyddoch chi?">How much do you know?</h1><p class="lede" data-cy="Deg cwestiwn o’r llinell amser a’r bobl, wedi’u dewis ar hap ar gyfer pob cwis.">Ten questions drawn from the timeline and the people, picked at random for each round.</p><p class="lede"><a href="weekly-quiz.html" data-cy="Cwis yr wythnos: deg cwestiwn newydd bob dydd Llun →">The weekly quiz: ten new questions every Monday →</a></p></div></header>')
quiz_fragment = app_page("quiz.html", "Quiz · History of Wales", "A quiz on the history of Wales: ten questions, different every time, plus the timeline challenge.", _qz_hero, "quiz_section.html", "play.html", "#quiz")
_pp_hero = (f'<header class="era-hero has-art" id="top" data-era="industrial"><div class="hero-art">{A.scene("terrace", COL["industrial"])}</div><div class="wrap"><p class="crumbs"><a href="index.html" data-cy="Hanes Cymru">History of Wales</a> / <a href="people.html" aria-current="page" data-cy="Pobl">People</a></p>'
            '<p class="span" data-cy="Y rhai a luniodd Gymru, o tua 31,000 CC hyd heddiw">The people who shaped Wales, from c. 31,000 BC to today</p>'
            '<h1 data-cy="Pobl">People</h1>'
            f'<p class="lede"><span class="l-en" lang="en">{len(D.PEOPLE)} people from every age: kings and princes, poets, saints, scientists, inventors, explorers, singers, actors, sporting heroes and reformers. Each one has a page of their own and a link you can share.</span>'
            f'<span class="l-cy" lang="cy">{len(D.PEOPLE)} o bobl o bob oes: brenhinoedd a thywysogion, beirdd, seintiau, gwyddonwyr, dyfeiswyr, fforwyr, cantorion, actorion, arwyr y campau a diwygwyr. Mae gan bob un ei dudalen ei hun a dolen y gallwch ei rhannu.</span></p>__SEARCHFIELD__</div></header>')
people_fragment = app_page("people.html", "Famous Welsh people · History of Wales", f"{len(D.PEOPLE)} famous Welsh people from every age of Welsh history: kings, princes, poets, saints, scientists, inventors, singers and sporting heroes, each with their own page.",
                           _pp_hero, "people_section.html", "people.html", "#people")
_mp_hero = (f'<header class="era-hero has-art map-hero" id="top" data-era="medieval"><div class="hero-art">{A.scene("castle", COL["medieval"])}</div><div class="wrap"><p class="crumbs"><a href="index.html" data-cy="Hanes Cymru">History of Wales</a> / <a href="map.html" aria-current="page" data-cy="Lleoedd a Theyrnasoedd">Places and Kingdoms</a></p>'
            '<p class="span" data-cy="Lle digwyddodd">Where it happened</p>'
            '<h1 data-cy="Lleoedd a Theyrnasoedd">Places and Kingdoms</h1>'   # the section's name is the big title, as on every other page (Ifan, 23 Nov 2026)
            # phones show only the first sentence (.lede-rest is hidden there), so the town search is reached sooner (site audit, November 2026)
            f'<p class="lede"><span class="l-en" lang="en">{len(D.PLACES)} historic places on one map of Wales.<span class="lede-rest"> Choose a pin to read the story behind the place, switch to Kingdoms to watch the map of Wales change, or type your town to find the history near you.</span></span>'
            f'<span class="l-cy" lang="cy">{len(D.PLACES)} o leoedd hanesyddol ar un map o Gymru.<span class="lede-rest"> Dewiswch bin i ddarllen y stori y tu ôl i’r lle, newidiwch i’r teyrnasoedd i weld map Cymru’n newid, neu teipiwch eich tref i ganfod yr hanes yn eich ymyl.</span></span></p>'
            '<p class="map-other"><span class="l-en" lang="en">This map holds the famous places of Welsh history with their stories, and the old kingdoms. For every scheduled (protected) monument in Wales, see </span><span class="l-cy" lang="cy">Mae’r map hwn yn dangos lleoedd enwog hanes Cymru a’u hanes, a’r hen deyrnasoedd. Am bob heneb gofrestredig (warchodedig) yng Nghymru, gweler </span><a href="sites.html"><span class="l-en" lang="en">the Scheduled Monuments Map</span><span class="l-cy" lang="cy">y Map Henebion Cofrestredig</span></a>.</p>'
            '<p class="more-row"><a class="btn cream" href="visit.html"><span class="l-en" lang="en">Plan a day out among them →</span><span class="l-cy" lang="cy">Cynlluniwch ddiwrnod allan yn eu plith →</span></a> <a class="btn" href="courts.html"><span class="l-en" lang="en">Wales in 3D →</span><span class="l-cy" lang="cy">Cymru mewn 3D →</span></a></p>__SEARCHFIELD__</div></header>')
map_fragment = app_page("map.html", "Map of Wales · History of Wales", f"An interactive map of Welsh history: {len(D.PLACES)} historic places with their stories, the kingdoms of Wales through time, and the history near you.",
                        _mp_hero, "map_section.html", "map.html", "#map")
# With scripts off, map.html#kingdoms (the home page's Kingdoms card) opened the places map at Caernarfon (audit, 11 Dec 2026,
# item 5): a plain list of the Kingdoms map's moments, each kingdom linked to its kings page, read only when scripts are off.
def _kingdoms_noscript():
    li = []
    for k in D.KINGDOMS:
        names = []
        for g in k["groups"]:
            u = KG_LINK.get(g[0])
            names.append(f'<a href="{u}">{bi(g[0], g[1])}</a>' if u else bi(g[0], g[1]))
        li.append(f'<li><h3>{bi(k["en"], k["cy"])}</h3><p>{bi(k["nEn"], k["nCy"])}</p><p>{", ".join(names)}</p></li>')
    return (f'<noscript><section class="wrap" id="kingdoms"><h2>{bi("The Kingdoms of Wales Through Time", "Teyrnasoedd Cymru Drwy’r Oesoedd")}</h2>'
            f'<p>{bi("The map needs JavaScript. Here are its moments in time, each kingdom linked to the story of its kings.", "Mae angen JavaScript ar y map. Dyma ei adegau mewn amser, a phob teyrnas yn arwain at hanes ei brenhinoedd.")}</p>'
            f'<ol>{"".join(li)}</ol><p><a class="btn" href="era-kings.html">{bi("The Age of Kings", "Oes y Brenhinoedd")} →</a> '
            f'<a class="btn" href="kings.html">{bi("The kings and princes of Wales", "Brenhinoedd a thywysogion Cymru")} →</a></p></section></noscript>\n')


map_fragment = map_fragment.replace("<main>\n", "<main>\n" + _kingdoms_noscript(), 1)


# With scripts off the places map cannot draw: every place on it is listed instead, age by age, each linked to its
# page (site review, 14 Dec 2026). Read only when scripts are off.
def _places_noscript():
    out, by = [], {}
    for p in D.PLACES:
        by.setdefault(p["era"], []).append(p)
    for E in D.ERAS:
        ps = by.get(E["id"])
        if ps:
            out.append(f'<h3>{bi(E["en"], E["cy"])}</h3><ul>' + "".join(f'<li><a href="place-{p["id"]}.html">{bi(p["en"], p["cy"])}</a></li>' for p in ps) + "</ul>")
    return (f'<noscript><p class="muted">{bi(f"The map needs JavaScript. Here are all {len(D.PLACES)} places on it, age by age.", f"Mae angen JavaScript ar y map. Dyma bob un o’r {len(D.PLACES)} lle arno, oes wrth oes.")}</p>'
            + "".join(out) + "</noscript>")


_MAP_NS_OLD = re.search(r'<noscript><p class="muted"><span data-cy="Mae angen JavaScript ar y map\. Mae pob lle hefyd yn">.*?</noscript>', map_fragment, re.S)
if _MAP_NS_OLD:
    map_fragment = map_fragment.replace(_MAP_NS_OLD.group(0), _places_noscript(), 1)
else:
    print("WARNING: the places map's noscript note was not found (build.py, _places_noscript)")


def wrap_doc(fragment):
    i = fragment.index("</style>") + len("</style>")
    return ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + LANG_BOOT + "\n" + fragment[:i] + "\n</head>\n<body>\n" + fragment[i:] + "\n</body>\n</html>\n")


def _role_bio(role, bio):
    """Role and short life for search: the role only once when the life already starts with it (audit, 23 Nov 2026)."""
    if bio.lower().startswith(role.lower().rstrip(".")):
        return bio
    return role + ". " + bio


# The pages people come to the site for, with a line for search and Browse Everything. Every page in the Menu (NAV_GROUPS)
# is in search and so in Browse Everything (src/browse.py reads the search index): the shared list of pages to be found
# is the Menu itself, and a new hub added to the Menu is found in both without another list to keep (second review of
# 30 Nov 2026, items 3 and 4: Museums, Royal Palaces, the Forum and the Shop were missing). A line here gives a page its
# description; a Menu page with no line here gets its Menu name. Pages left out on purpose are in SEARCH_SKIP.
HUB_LINES = {
    "archives.html": ("Archives and Sources", "Archifau a Ffynonellau", "Archives", "Archifau",
                      "Where the sources of Welsh history are kept: the National Library, the record offices, the museums, Cadw, Coflein and archives abroad.",
                      "Ble cedwir ffynonellau hanes Cymru: y Llyfrgell Genedlaethol, yr archifdai, yr amgueddfeydd, Cadw, Coflein ac archifau dramor."),
    "local-stories.html": ("Local Stories", "Straeon Lleol", "Local Stories", "Straeon Lleol",
                           "The stories of one place, county by county, starting in Powys: Epynt, Llanwddyn, the drovers, Aberfan, Tryweryn and more.",
                           "Straeon un lle, sir wrth sir, gan ddechrau ym Mhowys: Epynt, Llanwddyn, y porthmyn, Aberfan, Tryweryn a mwy."),
    "cantrefi.html": ("The Cantrefi of Wales", "Cantrefi Cymru", "Cantrefi", "Cantrefi",
                      "The cantrefi and commotes of medieval Wales on one map, from Arfon and Tegeingl to Cantref Mawr, each with its own story.",
                      "Cantrefi a chymydau Cymru’r Oesoedd Canol ar un map, o Arfon a Thegeingl i’r Cantref Mawr, pob un â’i stori ei hun."),
    "universities.html": ("The Universities and Colleges of Wales", "Prifysgolion a Cholegau Cymru", "Universities", "Prifysgolion",
                          "Every university and college of Wales, from the schools of Illtud and Cadog to Lampeter, Aberystwyth, Cardiff and the colleges of today.",
                          "Pob prifysgol a choleg yng Nghymru, o ysgolion Illtud a Chadog hyd Lanbedr Pont Steffan, Aberystwyth, Caerdydd a cholegau heddiw."),
    "museums.html": ("The Museums of Wales", "Amgueddfeydd Cymru", "Museums", "Amgueddfeydd",
                     "Every museum of Wales on the site, from National Museum Cardiff and St Fagans to Big Pit and the National Slate Museum.",
                     "Pob amgueddfa yng Nghymru ar y wefan, o Amgueddfa Genedlaethol Caerdydd a Sain Ffagan i’r Pwll Mawr ac Amgueddfa Lechi Cymru."),
    "royal-palaces.html": ("The Royal Palaces of Wales", "Llysoedd Brenhinol Cymru", "Palaces", "Llysoedd",
                           "The courts of the kings and princes of Wales, from Aberffraw and Dinefwr to Garth Celyn and Sycharth.",
                           "Llysoedd brenhinoedd a thywysogion Cymru, o Aberffraw a Dinefwr i Sycharth a Garth Celyn."),
    "wales-today.html": ("Wales Today: News and Politics", "Cymru Heddiw: Newyddion a Gwleidyddiaeth", "Wales Today", "Cymru Heddiw",
                         "The latest news and politics of Wales, from YesCymru and Will Hayward’s newsletter.",
                         "Newyddion a gwleidyddiaeth ddiweddaraf Cymru, gan YesCymru a chylchlythyr Will Hayward."),
    "forum.html": ("The Forum", "Y Fforwm", "Forum", "Fforwm",
                   "Ask a question about the history of Wales, share what you know, and talk with other readers.",
                   "Gofynnwch gwestiwn am hanes Cymru, rhannwch yr hyn a wyddoch, a sgwrsiwch â darllenwyr eraill."),
    "shop.html": ("Shop and Support the Site", "Siop a Chefnogi’r Wefan", "Shop", "Siop",
                  "Prints, ebooks and how to support History of Wales on Ko-fi and Patreon.",
                  "Printiau, e-lyfrau a sut i gefnogi Hanes Cymru ar Ko-fi a Patreon."),
    "churches.html": ("Cathedrals, Abbeys and Churches", "Eglwysi Cadeiriol, Abatai ac Eglwysi", "Churches", "Eglwysi",
                      "The cathedrals, abbeys and churches of Wales, with the story of each.",
                      "Eglwysi cadeiriol, abatai ac eglwysi Cymru, gyda hanes pob un."),
    "sport.html": ("Sport in Wales", "Chwaraeon yng Nghymru", "Sport", "Chwaraeon",
                   "The great Welsh sportsmen and sportswomen, every sport, each with their own story.",
                   "Mawrion chwaraeon Cymru, pob camp, pob un â’i stori ei hun."),
    "laws-of-wales.html": ("Laws Made for Wales", "Deddfau a Wnaed i Gymru", "Laws", "Deddfau",
                           "The laws made for Wales at Westminster and by the Senedd, each with its story.",
                           "Y cyfreithiau a wnaed i Gymru yn San Steffan a chan y Senedd, pob un â’i stori."),
    "remedies.html": ("Welsh Remedies", "Meddyginiaethau Cymreig", "Remedies", "Meddyginiaethau",
                      "The cures of the Physicians of Myddfai and the healers of Wales, told as history.",
                      "Meddyginiaethau Meddygon Myddfai ac iachawyr Cymru, wedi’u hadrodd fel hanes."),
    "monuments.html": ("Monuments of Wales", "Henebion Cymru", "Monuments", "Henebion",
                       "The cromlechs, standing stones, stone circles and inscribed stones of Wales, each with its story.",
                       "Cromlechi, meini hirion, cylchoedd cerrig a cherrig arysgrifenedig Cymru, pob un â’i stori."),
    "dams-and-reservoirs.html": ("Dams and Reservoirs", "Argaeau a Chronfeydd Dŵr", "Reservoirs", "Cronfeydd dŵr",
                                 "The dams and reservoirs of Wales, and the valleys drowned to fill them.",
                                 "Argaeau a chronfeydd dŵr Cymru, a’r cymoedd a foddwyd i’w llenwi."),
}
SEARCH_SKIP = {"index.html", "browse.html"}   # the home page and Browse Everything itself


def menu_search_items(items):
    have = {x["u"] for x in items}
    out = []
    for _h, _hc, links in NAV_GROUPS:
        for link in links:
            u, en, cy = link[0], link[1], link[2]
            if "#" in u or not u.endswith(".html") or u in have or u in SEARCH_SKIP:
                continue
            have.add(u)
            t, c, yen, ycy, ben, bcy = HUB_LINES.get(u, (en, cy, "Page", "Tudalen", en, cy))
            out.append(dict(k="page", t=t, c=c, u=u, y=[yen, ycy], b=[ben, bcy], e="modern"))
    return out


def write_search(out, sx, mins=None):
    """search.json, search-core.json and search-text.json. With mins (read_time.fix's minutes for every page), each long read's
    "N min" is the time its own page shows, English and Cymraeg each counted on their own (item 23, 23 Dec 2026)."""
    if mins:
        for x in sx:
            if x["k"] == "story" and re.fullmatch(r"\d+ min", x["y"][0]):
                en, cy = mins.get(ROUTES.url_for(x["u"])), mins.get(ROUTES.url_for("cy/" + x["u"]))
                if not en or not cy:
                    raise SystemExit(f"Search: no reading time was counted for {x['u']} (write_search in build.py)")
                x["y"] = [f"{en} min", f"{cy} mun"]
    write(os.path.join(out, "search.json"), json.dumps(sx, ensure_ascii=False, separators=(",", ":")))
    # search in two steps (site review, 4 Dec 2026): titles first, descriptions straight after (src/static/search.js load())
    # Both files carry the same release mark "v" (evening site check, 4 Dec 2026, item 1): search.js asks for the titles
    # fresh, asks for the descriptions under that mark, and only joins the two when the marks match.
    core = [[x["k"], x["t"], x["c"], x["u"], x["y"], x["e"], x.get("w") or 0, x.get("a") or 0] for x in sx]
    text = [x["b"] for x in sx]
    sv = hashlib.sha1(json.dumps([core, text], ensure_ascii=False).encode()).hexdigest()[:10]
    write(os.path.join(out, "search-core.json"), json.dumps({"v": sv, "r": core}, ensure_ascii=False, separators=(",", ":")))
    write(os.path.join(out, "search-text.json"), json.dumps({"v": sv, "b": text}, ensure_ascii=False, separators=(",", ":")))


def search_index():
    def yl(ev):
        return [year_label(ev), year_label(ev, True)]
    items = [dict(k="era", t=x["en"], c=x["cy"], u=f"era-{x['id']}.html", y=[x["spanEn"], x["spanCy"]], b=[x["blurbEn"], x["blurbCy"]], e=x["id"]) for x in D.ERAS]
    items += [dict(k="person", t=p[3], c=p[4], u=f"person-{p[0]}.html", y=[p[2], date_cy(p[2])], b=[_role_bio(p[5], p[7]), _role_bio(p[6], p[8])], e=p[1]) for p in D.PEOPLE]
    items += [dict(k="place", t=p["en"], c=p["cy"], u=f"place-{p['id']}.html", y=[p["year"], date_cy(p["year"])], b=[p["dEn"], p["dCy"]], e=p["era"]) for p in D.PLACES]
    items += EP.search_items()  # every event, each to its own page (src/eventpages.py)
    items += [dict(k="trail", t=t["en"], c=t["cy"], u=f"trail-{t['id']}.html", y=["Trail", "Llwybr"], b=[t["introEn"][0], t["introCy"][0]], e=trail_era(t)) for t in L.TRAILS]
    items += [dict(k="story", t=x["en"], c=x["cy"], u=f"story-{x['id']}.html", y=[f"{x['mins']} min", f"{x['mins']} mun"], b=[x["sumEn"], x["sumCy"]], e=x["era"]) for x in F.STORIES]
    items += [dict(k="legend", t=x["en"], c=x["cy"], u=f"legend-{x['id']}.html", y=[x["place"], x["place"]], b=[x["sumEn"], x["sumCy"]], e=x["era"]) for x in F.LEGENDS]
    items.append(dict(k="page", t="Accessibility statement", c="Datganiad hygyrchedd", u="accessibility.html", y=["Accessibility", "Hygyrchedd"],
                      b=["How the site works with screen readers, keyboards and large text, and how to report a problem.", "Sut mae’r wefan yn gweithio gyda darllenwyr sgrin, bysellfyrddau a thestun mawr, a sut i roi gwybod am broblem."], e="today"))
    items.append(dict(k="page", t="About this site", c="Am y wefan hon", u="about.html", y=["About", "Amdanom"],
                      b=["Who writes History of Wales, how it is written, and how to report a mistake or a correction.", "Pwy sy’n ysgrifennu Hanes Cymru, sut y caiff ei hysgrifennu, a sut i roi gwybod am gamgymeriad neu gywiriad."], e="today"))
    items.append(dict(k="page", t="The Mabinogion", c="Y Mabinogion", u="mabinogion.html", y=["Eleven stories", "Un chwedl ar ddeg"],
                      b=["The eleven great stories of medieval Wales, the White Book and the Red Book, and Lady Charlotte Guest.", "Un chwedl fawr ar ddeg Cymru’r Oesoedd Canol, y Llyfr Gwyn a’r Llyfr Coch, a’r Arglwyddes Charlotte Guest."], e="medieval"))
    items += [dict(k="text", t=t["cy"], c=t["cy"], u="mabinogion.html#mab-" + str(k + 1), y=[t["en"], g["cy"]], b=[t["sumEn"], t["sumCy"]], e=g["era"]) for k, g in enumerate(MB.GROUPS) for t in g["tales"] if not t["link"] and t["cy"] not in MT_BY_CY]
    items += [dict(k="text", t=t["cy"], c=t["cy"], u=f'mabinogi-{t["id"]}.html', y=[t["en"], t["n"][1]], b=[t["sumEn"], t["sumCy"]], e=t["era"]) for t in MT.TALES]
    items.append(dict(k="page", t="The Laws of Hywel Dda", c="Cyfreithiau Hywel Dda", u="laws.html", y=["Cyfraith Hywel", "Cyfraith Hywel"],
                      b=["The law of Wales for six hundred years: Whitland, the three lawbooks, galanas and sarhaed, women and marriage, land, the worth of everything, the manuscripts, and a quiz.",
                         "Cyfraith Cymru am chwe chan mlynedd: Hendy-gwyn, y tri llyfr cyfraith, galanas a sarhaed, menywod a phriodas, tir, gwerth pob peth, y llawysgrifau, a chwis."], e="kings"))
    items += [dict(k="page", t=c["en"], c=c["cy"], u=f'laws.html#{c["id"]}', y=["Cyfraith Hywel", "Cyfraith Hywel"], b=[c["pEn"][0][:160], c["pCy"][0][:160]], e="kings") for c in LW.CHAPTERS]
    items.append(dict(k="page", t="The literature of Wales", c="Llenyddiaeth Cymru", u="literature.html", y=["c. 600–today", "tua 600–heddiw"],
                      b=["Fourteen centuries of Welsh poetry and prose: Taliesin, Aneirin, the Poets of the Princes, Dafydd ap Gwilym, cynghanedd, the Bible and the Eisteddfod.", "Pedair canrif ar ddeg o farddoniaeth a rhyddiaith Gymraeg."], e="medieval"))
    items += [dict(k="page", t=a["en"], c=a["cy"], u=f"literature.html#{a['id']}", y=[a["span"], a["spanCy"]], b=[a["pEn"][0], a["pCy"][0]], e=a["era"]) for a in LT.AGES]
    items.append(dict(k="page", t="Cynghanedd", c="Cynghanedd", u="literature.html#cynghanedd", y=["Poetry", "Barddoniaeth"], b=[LT.CYNG_EN[0], LT.CYNG_CY[0]], e="medieval"))
    items.append(dict(k="page", t="The great books of Wales", c="Llyfrau mawr Cymru", u="books.html", y=["Manuscripts", "Llawysgrifau"],
                      b=["The Four Ancient Books of Wales, the White Book of Rhydderch, the Hendregadredd Manuscript, the chronicles and the first printed books.", "Pedwar Llyfr Hynafol Cymru, Llyfr Gwyn Rhydderch, Llawysgrif Hendregadredd, y croniclau a’r llyfrau printiedig cyntaf."], e="medieval"))
    items.append(dict(k="page", t="The medieval manuscripts of Wales", c="Llawysgrifau canoloesol Cymru", u="manuscripts.html", y=["Manuscripts", "Llawysgrifau"],
                      b=["The great handwritten books of medieval Wales, oldest first, with where each is kept and where to read it online.", "Llyfrau mawr llawysgrif Cymru’r Oesoedd Canol, yr hynaf yn gyntaf, gyda ble y cedwir pob un a ble i’w ddarllen ar-lein."], e="medieval"))
    _own_book = {b["id"] for b, _g in ALL_BOOKS}   # a book with its own page is found there once (review list 8, no. 173)
    items += [dict(k="page", t=b["en"], c=b["cy"], u=f"books.html#{b['id']}", y=[b["date"], b["dateCy"]], b=[b["en_t"], b["cy_t"]], e="medieval") for g in LT.BOOK_GROUPS for b in g["books"] if b["id"] not in _own_book]
    items.append(dict(k="page", t="The Welsh Triads", c="Trioedd Ynys Prydain", u="triads.html", y=["Triads", "Trioedd"],
                      b=["The memory of the Island of Britain in threes: the Three Generous Men, the Three Faithful War Bands, the Three Fortunate Concealments and more.", "Cof Ynys Prydain fesul tri."], e="saints"))
    # each triad opens at its own card (id="tri-N", triad_card): numbered in the same order as triads_page()
    items += [dict(k="page", t=t["en"], c=t["cy"], u=f"triads.html#tri-{n}", y=["Triad", "Triawd"], b=["; ".join(x[0] for x in t["three"]), "; ".join(x[1] for x in t["three"])], e="saints")
              for n, t in enumerate(t for g in LT.TRIAD_GROUPS for t in g["triads"])]
    items += [dict(k="page", t=s[3], c=s[1], u=f"symbols.html#{s[0]}", y=["Symbol", "Symbol"], b=[s[4], s[5]], e="modern") for s in F.SYMBOLS]
    items += [dict(k="page", t=g[2], c=g[3], u=g[0], y=["Game", "Gêm"], b=[g[4], g[5]], e=g[8]) for g in GAMES]
    items += [dict(k="page", t=g[2], c=g[3], u=g[0], y=["3D tour", "Taith 3D"], b=[g[4], g[5]], e=g[8]) for g in TOURS]
    # Ifan's own 3D reconstructions (src/recon3d.py), so every one is in Search and Browse Everything (audit, 28 Nov 2026, item 7)
    items += [dict(k="page", t=r["title"][0], c=r["title"][1], u=f"court-{r['id']}.html", y=["In 3D", "Mewn 3D"], b=list(r["card"]), e=r["era"]) for r in R3D.ready()]
    items.append(dict(k="page", t="Kings and princes of Wales", c="Brenhinoedd a thywysogion Cymru", u="kings.html", y=["Kings", "Brenhinoedd"], b=["Every king and prince of Wales, and Gruffudd ap Llywelyn, king of all Wales", "Pob brenin a thywysog yng Nghymru, a Gruffudd ap Llywelyn, brenin Cymru gyfan"], e="kings"))
    items += [dict(k="page", t=realm_title(r)[0], c=realm_title(r)[1], u=f"kings-{r['id']}.html", y=[r["span"], cy_dates(r["span"])], b=[r["subEn"] + " " + ", ".join(x["name"] for x in r["rulers"] if x["k"] == "r"), r["subCy"]], e=r["era"]) for r in RY.REALMS]
    items.append(dict(k="page", t="Who ruled Wales when?", c="Pwy oedd yn rheoli Cymru, a phryd?", u="kings-chart.html", y=["Chart", "Siart"], b=["Every Welsh kingdom and its rulers side by side, century by century", "Pob teyrnas yng Nghymru a’i rheolwyr ochr yn ochr, ganrif wrth ganrif"], e="kings"))
    items.append(dict(k="page", t="Royal family trees of Wales", c="Coed teulu brenhinol Cymru", u="family-trees.html", y=["Family trees", "Coed teulu"], b=["From Rhodri Mawr to Harri Tudur: the royal houses of Gwynedd, Deheubarth, Powys and Gwent, the Tudors, and the marriages that joined them. " + ", ".join(n["name"][0] for n in FT_IDS.values() if not n["gap"]), "O Rhodri Mawr i Harri Tudur: tai brenhinol Gwynedd, Deheubarth, Powys a Gwent, y Tuduriaid, a’r priodasau a’u hunodd."], e="kings"))
    items += [dict(k="page", t=t["en"], c=t["cy"], u=f"family-trees.html#tree-{t['id']}", y=["Family tree", "Coeden deulu"], b=[t["introEn"], t["introCy"]], e=t["era"]) for t in TR.TREES]
    items.append(dict(k="page", t="Learn Welsh", c="Dysgu Cymraeg", u="welsh.html", y=["Language", "Iaith"], b=["A Welsh word of the day and beginner’s phrases with sound guides", "Gair Cymraeg y dydd ac ymadroddion i ddechreuwyr gyda chanllawiau sain"], e="modern"))
    items.append(dict(k="page", t="Saints of Wales", c="Seintiau Cymru", u="saints.html", y=["Saints", "Seintiau"], b=["The saints of Wales region by region, the llannau named after them, a map and a saints’ calendar", "Seintiau Cymru fesul rhanbarth, y llannau a enwyd ar eu hôl, map a chalendr y saint"], e="saints"))
    items += [dict(k="page", t=("Saints of " + r["en"]) if r["realm"] else "Saints across the sea", c=("Seintiau " + r["cy"]) if r["realm"] else "Saint dros y môr", u=f"saints-{r['id']}.html", y=["Saints", "Seintiau"], b=[r["subEn"] + " " + ", ".join(x["en"] for x in r["saints"]), r["subCy"]], e=r["era"]) for r in SA.REGIONS]
    items += [dict(k="person", t=x["en"], c=x["cy"], u=saint_href(sid), w=["Saint", "Sant"], y=[x["dates"], cy_dates(x["dates"])], b=[x["nEn"].split(". ")[0] + ". " + " ".join(x["places"]), x["nCy"].split(". ")[0] + "."], e=r["era"]) for sid, (x, r) in SAINT.items()]
    items.append(dict(k="page", t="On this day in Welsh history", c="Ar y dydd hwn yn hanes Cymru", u="onthisday.html", y=["Every day", "Bob dydd"], b=["What happened on each day of the year in Welsh history", "Beth ddigwyddodd ar bob diwrnod o’r flwyddyn yn hanes Cymru"], e="medieval"))
    items.append(dict(k="page", t="Famous Welsh people", c="Pobl enwog Cymru", u="people.html", y=["People", "Pobl"], b=[f"All {len(D.PEOPLE)} people who shaped Wales, from every age, with filters by age and field", f"Pob un o’r {len(D.PEOPLE)} o bobl a luniodd Gymru, o bob oes, gyda hidlwyr yn ôl oes a maes"], e="industrial"))
    items.append(dict(k="page", t="Plan a day out", c="Cynllunio diwrnod allan", u="visit.html", y=["Visit", "Ymweld"], b=["A day among the castles, courts, abbeys and museums of Wales you can visit: the best order, drive times, entry and a printable map", "Diwrnod ymhlith cestyll, llysoedd, abatai ac amgueddfeydd Cymru: y drefn orau, amseroedd gyrru, mynediad a map i’w argraffu"], e="medieval"))
    items += [dict(k="page", t=f"A day out: {a[1]}", c=f"Diwrnod allan: {a[2]}", u=f"visit-{a[0]}.html", y=["Visit", "Ymweld"], b=[a[4], a[5]], e="medieval") for a in VP.AREAS]
    items.append(dict(k="page", t="Map of Wales: where it happened", c="Map Cymru: lle digwyddodd", u="map.html", y=["Map", "Map"], b=[f"{len(D.PLACES)} historic places on one map, the kingdoms through time, and history near you", f"{len(D.PLACES)} o leoedd hanesyddol ar un map, y teyrnasoedd drwy amser, a hanes yn eich ymyl"], e="medieval"))
    items.append(dict(k="page", t="The castles of Wales: the map", c="Cestyll Cymru: y map", u="castles.html", y=["Map", "Map"], b=[f"All {len(CASTLES)} castle sites in Wales on one map, with who built them", f"Pob un o’r {len(CASTLES)} o safleoedd cestyll yng Nghymru ar un map, gyda phwy a’u cododd"], e="medieval"))
    items += [dict(k="place", t=r["en"], c=r["cy"], u=f'castles.html#castle-{r["q"]}', y=[r["d"], castle_date_cy(r["d"])], b=[r["cur"][1] + ". " + r["cur"][4], r["cur"][2] + ". " + r["cur"][5]], e="medieval") for r in castle_rows() if r["cur"]]
    for r in RY.REALMS:  # every king and prince, linked to their line on the kingdom page
        seen = set()
        for x in r["rulers"]:
            if x["k"] != "r":
                continue
            a = ruler_anchor(x["name"], seen)
            if (x["link"] or "").startswith("person-"):
                continue  # the person page is already in the index
            items.append(dict(k="ruler", t=x["name"], c=x["name"], u=f"kings-{r['id']}.html#{a}", y=[x["dates"], cy_dates(x["dates"])],
                              b=[(x["en"] + " " if x["en"] else "") + f"Ruler of {realm_title(r)[0].replace('Kings and princes of ', '')}.",
                                 (x["cy"] + " " if x["cy"] else "") + f"Rheolwr {r['cy']}."], e=r["era"]))
    for r in castle_rows():  # every castle site, not only the ones with a story
        if r["cur"]:
            continue
        kd = CS.KINDS.get(r["kind"], ("Castle", "Castell"))
        items.append(dict(k="place", t=r["en"], c=r["cy"] or r["en"], u=f'castles.html#castle-{r["q"]}', y=[r["d"], castle_date_cy(r["d"])],
                          b=[f'{kd[0]}, {r["la"]}. On the castles map.', f'{kd[1]}, {CS.LA_CY.get(r["la"], r["la"])}. Ar fap y cestyll.'], e="medieval"))
    items.append(dict(k="page", t="Welsh world firsts", c="Cymru oedd y cyntaf", u="firsts.html", y=["Firsts", "Y cyntaf"], b=["The equals sign, π, the fuel cell, the microphone, packet switching, mail order and more: everything Wales and the Welsh did first. " + ", ".join(PERSON[k][3] for k in P2.FIRSTS if k in PERSON), "Yr hafalnod, π, y gell danwydd, y meicroffon, newid pecynnau, archebu drwy’r post a rhagor: popeth a wnaeth Cymru a’r Cymry gyntaf."], e="industrial"))
    items += RP.search_items()  # the reference pages (src/refpages.py)
    items += TOWNP.search_items()  # the town pages (src/townpages.py)
    items += LIB.search_items()  # every library book and part (twelfth site check, 27 Nov 2026: the new parts were missing)
    items.append(dict(k="page", t="Finding your Welsh family", c="Dod o hyd i’ch teulu Cymreig", u="family-history.html", y=["Family history", "Hanes teulu"],
                      b=["Welsh surnames, ap and ferch, and how to trace your Welsh ancestors: census, parish and chapel registers, wills, tithe maps, newspapers", "Cyfenwau Cymreig, ap a ferch, a sut i olrhain eich hynafiaid: cyfrifiad, cofrestri plwyf a chapel, ewyllysiau, mapiau’r degwm, papurau newydd"], e="revival"))
    # every school trail on its own, so search and Browse Everything find it by name (site review, 2 Dec 2026, item 2)
    items += [dict(k="trail", t=t["en"], c=t["cy"], u=f"school-{t['id']}.html", y=[f"School trail · {SCH.AGE[t['age']][1]}", f"Llwybr ysgol · {SCH.AGE[t['age']][2]}"],
                   b=[t["sumEn"], t["sumCy"]], e="saints" if t["age"] == "7-11" else "kings") for t in SCH.ORDER]
    items.append(dict(k="page", t="For teachers", c="I athrawon", u="teachers.html", y=["", ""], b=["Lesson ideas and printable quizzes", "Syniadau gwersi a chwisiau i’w hargraffu"], e="industrial"))
    # the old Welsh texts and the old books each have a page of their own (Ifan, 17 Nov 2026: so search and Browse everything find them)
    items += [dict(k="text", t=t["en"], c=t["cy"], u=f'text-{t["id"]}.html', y=[t["date"], t["dateCy"]], b=[t["sumEn"], t["sumCy"]], e=t["era"]) for t in WT.TEXTS]
    items += [dict(k="book", t=b["en"], c=b["cy"], u=f'book-{b["id"]}.html', y=[b["date"], b["dateCy"]], b=[b["en_t"], b["cy_t"]], e=b.get("era") or "medieval") for b, _g in ALL_BOOKS]
    # Clearer results (third outside review, 20 Nov 2026): a result that is one part of a bigger page ("Saint Dyfrig" on
    # Saints of Gwent, a castle on the castles map) names that page in its top line instead of a bare "Page" or "Place",
    # so two results with the same title can be told apart. search.js shows w in place of the kind.
    # every writer on Books and authors opens at their card (Ifan, 11 Dec 2026: site searches for "caleb howells" found nothing)
    items += [dict(k="person", t=a["name"], c=a["name"], u=f'books-and-authors-{a["shelf"]}.html#a-{a["id"]}', y=[a["dates"] or "Author", a["dates"] or "Awdur"],
                   b=[a["en"], a["cy"]], e="modern", w=["Books and authors", "Llyfrau ac awduron"]) for a in AU.AUTHORS if a.get("shelf")]
    # "athrwys" opens the Arthur II long read first (site search, 11 Dec 2026), not the kings named ab Athrwys
    items.append(dict(k="person", t="Athrwys ap Meurig (Arthur II)", c="Athrwys ap Meurig (Arthur II)", u="story-arthur-ii.html", y=["Long read", "Darlleniad hir"],
                      b=["Athrwys son of Meurig, King of Gwent and Glamorgan, the second King Arthur.", "Athrwys fab Meurig, Brenin Gwent a Morgannwg, yr ail Frenin Arthur."], e="saints"))
    # "Vivod" / "Feifod" opens the Hafod Adam long read, where the township and estate are told (Ifan yes 28 Dec 2026)
    items.append(dict(k="place", t="Vivod (Feifod), Llangollen", c="Feifod (Vivod), Llangollen", u="story-hafod-adam-dyffryn-ceiriog.html", y=["Long read", "Darlleniad hir"],
                      b=["Vivod, the old township of Llangollen Traean and the Vivod estate, its house enlarged in 1871 and its industrial farm of about 1870.", "Feifod, hen drefgordd Traean Llangollen ac ystâd Feifod, a’i thŷ a helaethwyd yn 1871 a’i fferm ddiwydiannol o tua 1870."], e="modern"))
    # each archive card on Archives and Sources opens at its card (review list 8, no. 177)
    items += [dict(k="page", t=c[3], c=c[4], u=f"archives.html#{c[0]}", y=[c[5], c[6]], b=[c[7][:220], c[8][:220]], e="modern") for c in ARCH.CARDS]
    items += menu_search_items(items)   # every page in the Menu is in search and Browse Everything too (second 30 Nov 2026 review)
    whole = {x["u"]: (x["t"], x["c"]) for x in items if "#" not in x["u"]}
    whole["castles.html"] = ("On the castles map", "Ar fap y cestyll")
    for x in items:
        if "#" in x["u"] and x["k"] in ("page", "place"):
            w = whole.get(x["u"].split("#")[0])
            if w and w[0] != x["t"]:
                x["w"] = list(w)
    return items


# ---------- the castles of Wales map (src/castles.py, src/castles_data.json, src/static/castles.js) ----------
import castles as CS  # noqa: E402
CASTLES = json.loads(read("castles_data.json"))
_KIND_RE = [(re.compile(r"ringwork", re.I), "ring"), (re.compile(r"motte|mound|tomen|domen|mwnt|twmp|tump|mount\b", re.I), "motte"),
            (re.compile(r"moat", re.I), "moat"), (re.compile(r"tower|\btwr\b|tŵr", re.I), "tower")]


def castle_kind(c):
    if c["kind"]:
        return c["kind"]
    for rx, k in _KIND_RE:
        if rx.search(c["en"] + " " + c["cy"]):
            return k
    return ""


def castle_group(c, kind):
    if c["q"] in CS.C:
        return CS.C[c["q"]][0]
    if c["wp"]:
        return "welsh"
    if kind in ("house", "tower", "mansion", "moat"):
        return "later"
    return "other"


def _link_label(h):
    if h.startswith("person-"):
        p = PERSON.get(h[7:-5])
        return (p[3], p[4]) if p else None
    if h.startswith("place-"):
        p = PLACE.get(h[6:-5])
        return (p["en"], p["cy"]) if p else None
    if h.startswith("legend-"):
        x = next((x for x in F.LEGENDS if x["id"] == h[7:-5]), None)
        return (x["en"], x["cy"]) if x else None
    if h.startswith("story-"):
        x = next((x for x in F.STORIES if x["id"] == h[6:-5]), None)
        return (x["en"], x["cy"]) if x else None
    return None


_CASTLE_CY = {   # dates the rule below would leave half in English (second check, 22 Dec 2026)
    "late 12th–13th century": "diwedd y 12fed ganrif–y 13eg ganrif", "by 1246; gatehouse c. 1262": "erbyn 1246; porthdy tua 1262",
    "12th century and later": "y 12fed ganrif ac wedyn", "before 1136; by 1199, completed 1203": "cyn 1136; erbyn 1199, cwblhawyd 1203",
    "late 11th century; named 1161": "diwedd yr 11eg ganrif; enwyd 1161", "late 11th or early 12th century": "diwedd yr 11eg ganrif neu ddechrau’r 12fed ganrif",
    "11th century": "yr 11eg ganrif", "late 1100s": "diwedd y 1100au", "rebuilt 1830s": "ailgodwyd yn y 1830au"}


def castle_date_cy(s):
    """A castle date such as 'late 12th–13th century' or '1093; keep c. 1200' in Welsh."""
    if s in _CASTLE_CY:
        return _CASTLE_CY[s]
    def part(t):
        t = t.strip()
        t = re.sub(r"(\d+)(?:st|nd|rd|th)", lambda m: CY_ORD.get(int(m.group(1)), m.group(1)), t)
        t = re.sub(r"\b(\d{3,4})s\b", r"\1au", t)
        t = re.sub(r"^recorded (?=\d)", "cofnodwyd yn ", t); t = re.sub(r"^taken (?=\d)", "cipiwyd yn ", t); t = re.sub(r"^about (?=\d)", "tua ", t)   # J01-004
        t = t.replace("c. ", "tua ").replace("keep ", "gorthwr ").replace("(stone tower)", "(tŵr carreg)")
        if t.endswith(" century onwards"):
            return "o’r " + t[:-16] + " ganrif ymlaen"
        m = re.match(r"(early |late )?(.*?) century(.*)$", t)
        if m:
            lead = {"early ": "dechrau’r ", "late ": "diwedd y "}.get(m.group(1) or "", "y ")
            return lead + m.group(2) + " ganrif" + m.group(3)
        for en, cy in (("from ", "o "), ("by ", "erbyn "), ("after ", "wedi "), ("rebuilt ", "ailgodwyd yn y ")):
            if t.startswith(en):
                return cy + t[len(en):]
        return t
    return "; ".join(part(x) for x in s.split(";"))


def castle_rows():
    """Every castle, oldest-known story first within each group, with what the map needs."""
    gi = {g["id"]: i for i, g in enumerate(CS.GROUPS)}
    li = {n: i for i, n in enumerate(CS.LA_ORDER)}
    rows = []
    for c in CASTLES:
        kind = castle_kind(c)
        g = castle_group(c, kind)
        x = round((c["lon"] - geo["minx"]) * geo["k"] * geo["sc"], 1)
        y = round((geo["maxy"] - c["lat"]) * geo["sc"], 1)
        cur = CS.C.get(c["q"])
        rows.append(dict(q=c["q"], en=c["en"], cy=c["cy"], lat=c["lat"], lon=c["lon"], x=x, y=y, g=g, gi=gi[g], kind=kind, la=c["la"], li=li[c["la"]],
                         d=(cur[3] if cur else (c["y"] if c["y"][:1] == "1" else "")), cur=cur, ph=CS.PHOTOS.get(c["q"])))
    return rows


def castle_photo(ph, w=900):
    f, who, lic = ph
    credit_en = "Photo: " + (f"{who}, {lic}, " if who else "") + "Wikimedia Commons"
    credit_cy = "Llun: " + (f"{who}, {lic}, " if who else "") + "Wikimedia Commons"
    return photo_url(f, w), f"{COMMONS}File:{_q(f, safe='')}", credit_en, credit_cy


def county_lines():
    """The old county borders from map.json as joined-up lines, rounded, so they weigh a third as much."""
    segs = re.findall(r"M\s*(-?[\d.]+)[ ,](-?[\d.]+)\s*L\s*(-?[\d.]+)[ ,](-?[\d.]+)", geo["counties"])
    out, end = [], None
    for x1, y1, x2, y2 in segs:
        a, b = (round(float(x1)), round(float(y1))), (round(float(x2)), round(float(y2)))
        if a == b:
            continue
        if a != end:
            out.append(f"M{a[0]} {a[1]}")
        out.append(f"L{b[0]} {b[1]}")
        end = b
    return "".join(out)


def castles_page():
    rows = castle_rows()
    by_q = {r["q"]: r for r in rows}
    # place pages that stand at a castle
    for r in rows:
        r["place"] = next((p["id"] for p in D.PLACES if abs(p["lat"] - r["lat"]) < .006 and abs(p["lon"] - r["lon"]) < .009), None)
    data_rows = [[r["q"], r["en"], r["cy"], r["x"], r["y"], r["gi"], r["kind"], r["d"], r["li"], r["lat"], r["lon"], 1 if r["cur"] else 0] for r in rows]
    det = {}
    for r in rows:
        cur, ph = r["cur"], r["ph"]
        if not (cur or ph or r["place"]):
            continue
        dd = {}
        if cur:
            dd.update(b=cur[1], bc=cur[2], n=cur[4], nc=cur[5])
            links = list(cur[6])
        else:
            links = []
        if r["place"] and f'place-{r["place"]}.html' not in links:
            links.insert(0, f'place-{r["place"]}.html')
        ls = [[h, *_link_label(h)] for h in links if _link_label(h)]
        if ls:
            dd["l"] = ls
        if ph:
            dd["ph"] = list(castle_photo(ph))
        det[r["q"]] = dd
    kinds = {k: [v[0], v[1], v[2], v[3]] for k, v in CS.KINDS.items()}
    payload = dict(c=data_rows, d=det, k=kinds, g=[[g["en"], g["cy"], g["col"]] for g in CS.GROUPS],
                   la=[[n, CS.LA_CY[n]] for n in CS.LA_ORDER], counties=county_lines(), W=geo["W"], H=geo["H"],
                   P=[geo["minx"], geo["maxy"], geo["k"], geo["sc"]],
                   dc={r["d"]: castle_date_cy(r["d"]) for r in rows if r["d"] and castle_date_cy(r["d"]) != r["d"]})
    n_all = len(rows)
    counts = {g["id"]: sum(1 for r in rows if r["g"] == g["id"]) for g in CS.GROUPS}

    chips = "".join(f'<button type="button" class="cm-chip" data-g="{i}" aria-pressed="false" style="--gc:{g["col"]}"><i></i>{bi(g["en"], g["cy"])} <b>{counts[g["id"]]}</b></button>'
                    for i, g in enumerate(CS.GROUPS))
    gcss = "".join(f".g{i}{{--gc:{g['col']}}}" for i, g in enumerate(CS.GROUPS))
    legend = "".join(f'<li style="--gc:{g["col"]}"><i></i><span>{bi(g["en"], g["cy"])}</span><small>{bi(g["sumEn"], g["sumCy"])}</small></li>' for g in CS.GROUPS)
    tool = (f'<div class="cm-tools">'
            f'<div class="cm-search"><label class="sr-only" for="cm-q">{bi("Find a castle", "Chwilio am gastell")}</label>'
            f'<input id="cm-q" type="search" autocomplete="off" placeholder="Find a castle…‖Chwilio am gastell…" data-ph-cy="Chwilio am gastell…" data-ph-en="Find a castle…">'
            f'<ul id="cm-res" class="cm-res" role="listbox" hidden></ul></div>'
            f'<div class="cm-btns"><button type="button" class="btn" id="cm-near">{bi("Castles near me", "Cestyll yn agos ataf")}</button>'
            f'<button type="button" class="btn ghost" id="cm-rand">{bi("Surprise me", "Synnwch fi")}</button></div>'
            f'<div class="cm-chips is-all" role="group" aria-label="Who built them‖Pwy a’u cododd">'+f'<button type="button" class="cm-chip cm-allchip on" data-all aria-pressed="true">{bi("All", "Y cyfan")}</button>{chips}</div></div>')
    mapbox = (f'<div class="cm-wrap">{tool}<div class="cm-map" id="cm-map" tabindex="0" aria-label="Map of the castles of Wales‖Map o gestyll Cymru">'
              f'<noscript><p>{bi("The map needs JavaScript. Every castle is listed below.", "Mae angen JavaScript ar y map. Rhestrir pob castell isod.")}</p></noscript>'
              f'<div class="cm-zoom"><button type="button" id="cm-in" aria-label="Zoom in‖Chwyddo i mewn">+</button><button type="button" id="cm-out" aria-label="Zoom out‖Chwyddo allan">−</button>'
              f'<button type="button" id="cm-home" aria-label="Whole of Wales‖Cymru gyfan"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5" fill="none" stroke="currentColor" stroke-width="2"/></svg></button></div>'
              f'<p class="cm-hint" id="cm-hint">{bi("Drag to move, pinch or scroll to zoom, tap a castle", "Llusgwch i symud, pinsiwch neu sgroliwch i chwyddo, tapiwch gastell")}</p></div>'
              f'<div class="cm-side"><div id="cm-card" class="cm-card" aria-live="polite" tabindex="0">'
              f'<p class="eyebrow">{bi(f"{n_all} castle sites", f"{n_all} o safleoedd cestyll")}</p>'
              f'<h2>{bi("Choose a castle", "Dewiswch gastell")}</h2><p class="muted">{bi("Tap any dot on the map, search by name, or find the castles nearest to you. The red dots are castles built by the Welsh.", "Tapiwch unrhyw ddot ar y map, chwiliwch yn ôl enw, neu dewch o hyd i’r cestyll agosaf atoch. Cestyll a godwyd gan y Cymry yw’r dotiau coch.")}</p>'
              f'<ul class="cm-legend">{legend}</ul></div></div></div>')

    def fcard(q):
        r = by_q[q]
        cur = r["cur"]
        img = ""
        if r["ph"]:
            u, fu, ce, cc = castle_photo(r["ph"], 800)
            img = (f'<img src="{u}" alt="{e(r["en"])}" loading="lazy" decoding="async" referrerpolicy="no-referrer" onerror="this.remove()">')
        pg = CS.FEATURED_PAGES.get(q)   # the castle's 10+ minute page (Ifan, 1 Dec 2026: every card clickable)
        name = f'<a class="cm-feat-a" href="{pg}">{bi(r["en"], r["cy"])}</a>' if pg else bi(r["en"], r["cy"])
        more = f'<a class="go" href="{pg}">{bi("Read the full story", "Darllen yr hanes llawn")} →</a> ' if pg else ""
        return (f'<article class="cm-feat rv{" has-pg" if pg else ""}">{img}<div class="cm-feat-t"><p class="eyebrow">{bi(cur[3], castle_date_cy(cur[3]))}</p><h3>{name}</h3>'
                f'<p class="cm-by">{bi(cur[1], cur[2])}</p><p>{bi(cur[4], cur[5])}</p>'
                f'<p class="cm-feat-go">{more}<button type="button" class="go cm-show" data-q="{q}">{bi("Show on the map", "Dangos ar y map")} →</button></p></div></article>')
    feat = "".join(fcard(q) for q in CS.FEATURED)

    lists = ""
    for i, la in enumerate(CS.LA_ORDER):
        rs = sorted([r for r in rows if r["la"] == la], key=lambda r: (-(r["cur"] is not None), r["en"]))
        if not rs:
            continue
        items = "".join(f'<li><button class="cm-show g{r["gi"]}" data-q="{r["q"]}"><i></i>{bi(r["en"], r["cy"])}</button></li>' for r in rs)
        lists += f'<details class="cm-la"><summary>{bi(la, CS.LA_CY[la])} <b>{len(rs)}</b></summary><ul>{items}</ul></details>'

    intro_en = ["Wales is often called the castle capital of the world. More than six hundred castles were raised here in the Middle Ages, more for its size than in any other country in Europe.",
                "Some were built to conquer Wales. Many were built by the Welsh to defend it: the princes of Gwynedd, Powys and Deheubarth raised stone castles in their own style, with D-shaped and round towers, on crags that guard the passes into their lands.",
                "This map shows every castle site I could find in the records, from the great fortresses of Edward I to grassy mounds in a field. Tap a dot to see who built it."]
    try:   # the historic sites map counts only scheduled castles, so its number is smaller (third outside review, 20 Nov 2026)
        n_sched = sum(1 for r in RP.site_rows() if r["cat"] == "castles")
    except Exception:
        n_sched = 0
    if n_sched:
        intro_en.append(f"Why the historic sites map has fewer: it shows only scheduled monuments, the sites the law protects, and {n_sched:,} of those are castles and town walls. "
                        f"This map has {len(rows):,} castle sites, scheduled or not, including mottes and ringworks in fields and castles that are still lived in.")
    intro_cy = ["Gelwir Cymru’n aml yn brifddinas cestyll y byd. Codwyd mwy na chwe chant o gestyll yma yn yr Oesoedd Canol, mwy am ei maint nag mewn unrhyw wlad arall yn Ewrop.",
                "Codwyd rhai i goncro Cymru. Codwyd llawer gan y Cymry i’w hamddiffyn: cododd tywysogion Gwynedd, Powys a Deheubarth gestyll carreg yn eu dull eu hunain, gyda thyrau siâp D a thyrau crwn, ar greigiau sy’n gwarchod y bylchau i mewn i’w tiroedd.",
                "Mae’r map hwn yn dangos pob safle castell y gallwn ei ganfod yn y cofnodion, o gaerau mawr Edward I i dwmpathau glaswelltog mewn cae. Tapiwch ddot i weld pwy a’i cododd."]
    if n_sched:
        intro_cy.append(f"Pam mae gan fap y safleoedd hanesyddol lai: dim ond henebion cofrestredig a ddangosir yno, y safleoedd a warchodir gan y gyfraith, ac mae {n_sched:,} o’r rheini’n gestyll ac yn furiau trefi. "
                        f"Mae gan y map hwn {len(rows):,} o safleoedd cestyll, wedi’u cofrestru neu beidio, gan gynnwys mwntiau a chylchfuriau mewn caeau a chestyll y mae pobl yn byw ynddynt o hyd.")
    note = bi("Castle sites come from Wikidata, which draws on the Cadw and Coflein records of Wales (free CC0 data). Builders and stories are written for this site. Some early dates are approximate. Photographs are from Wikimedia Commons; each is credited beside it. Relief from open elevation data (Mapzen Terrarium).",
              "Daw’r safleoedd cestyll o Wikidata, sy’n tynnu ar gofnodion Cadw a Coflein (data rhydd CC0). Ysgrifennwyd yr adeiladwyr a’r straeon ar gyfer y wefan hon. Mae rhai dyddiadau cynnar yn fras. Daw’r ffotograffau o Wikimedia Commons; mae cydnabyddiaeth wrth bob un. Tirwedd o ddata uchder agored (Mapzen Terrarium).")
    main = (hero("medieval", f'<a href="index.html">{SITE}</a>', "castle", f"{n_all} castle sites", f"{n_all} o safleoedd cestyll", "The castles of Wales", "Cestyll Cymru",
                 "The castle sites of Wales, gathered from the records on one map, from great stone castles to earth mottes, ringworks and tower houses: who built it, when, and the story it tells. The castles of the Welsh princes are in red.",
                 "Safleoedd cestyll Cymru, wedi’u casglu o’r cofnodion ar un map, o gestyll mawr o gerrig i fwntiau pridd, cylchfuriau a thai tŵr: pwy a’i cododd, pryd, a’r stori sydd ganddo. Mae cestyll tywysogion Cymru mewn coch.", art="castle")
            + f'<style>{read("castles.css")}{gcss}</style><section class="cm-sec" id="map"><div class="wrap">{mapbox[:-len("</div>")]}<div class="cm-intro">{"".join(f"<p>{bi(a, b)}</p>" for a, b in zip(intro_en, intro_cy))}</div></div></div></section>'
            + section(f'<p class="lede">{bi("From Dolwyddelan to Dinas Brân, the princes of Wales built in stone to guard their lands. These are the castles they left.", "O Ddolwyddelan i Ddinas Brân, cododd tywysogion Cymru mewn carreg i warchod eu tiroedd. Dyma’r cestyll a adawsant.")}</p><div class="cm-feats">{feat}</div>',
                      "Castles of the Welsh princes", "Cestyll tywysogion Cymru")
            + section(f'<p class="lede">{bi("Every castle site on the map, area by area.", "Pob safle castell ar y map, fesul ardal.")}</p><div class="cm-lists">{lists}</div><p class="note-box" style="margin-top:2rem">{note}</p>',
                      "Every castle, by county", "Pob castell, fesul sir")
            + section(f'<div class="pager"><a class="btn" href="kings.html">← {bi("Kings and princes", "Brenhinoedd a thywysogion")}</a><a class="btn solid" href="map-game.html">{bi("Play: Where in Wales?", "Chwarae: Ble yng Nghymru?")} →</a></div>'))
    # the map's data in its own file, kept by the browser between visits (evening site check, 4 Dec 2026, item 10)
    cjs = f'var CASTLES={json.dumps(payload, ensure_ascii=False, separators=(",", ":"))};\n'
    EXTRA_ASSETS["castles-data.js"] = cjs
    extra = (f'<script src="castles-data.js?v={_fp(cjs)}" defer></script>\n<script src="castles.js?v={_static_fp("castles.js")}" defer></script>\n')
    ld = {"@context": "https://schema.org", "@type": "Map", "name": "The castles of Wales", "inLanguage": ["en", "cy"], "description": f"An interactive map of {n_all} castle sites in Wales, with who built them.",
          "isPartOf": {"@type": "WebSite", "name": "History of Wales", "url": BASE_URL}}
    return page("castles.html", "The castles of Wales: interactive map · History of Wales",
                f"An interactive map of {n_all} castles in Wales, from Caernarfon and Harlech to the castles of the Welsh princes: Dolwyddelan, Castell y Bere, Dinas Brân. Who built each one, and its story.",
                main, era="medieval", ld=ld, og_type="website", active="castles.html", track="castles", extra=extra)


_NOTE_SPLIT = re.compile(r"(<(?:script|style|textarea|pre)\b.*?</(?:script|style|textarea|pre)\s*>)", re.S | re.I)
_NOTE = re.compile(r"<!--\s.*?-->", re.S)


def strip_notes(html):
    """Drop the notes written for whoever edits the site (comments that start with a space). Short markers with no
    space, such as <!--read-next--> and <!--pi-->, stay: later checks look for them. Scripts and styles are left alone."""
    parts = _NOTE_SPLIT.split(html)
    return "".join(x if i % 2 else _NOTE.sub("", x) for i, x in enumerate(parts))


def write(path, text):
    text = CITE.strip(text)  # a [[cite:...]] marker that was not turned into a chip never reaches a file
    if path.endswith(".html"):
        text = SH.polish(text)  # honest picture sizes, long thin pictures shown whole (src/sharp.py)
        text = strip_notes(text)  # our own notes in <!-- --> never reach the public page (site check, 24 Nov 2026)
        text = TIMETAG.fix_html(text)  # <time datetime> only for real years, <span class="tm"> for the rest (src/timetag.py)
    if os.path.basename(path) in CYR.DATA_FILES and os.path.basename(os.path.dirname(path)) != "cy":
        text = CYR.fix_data(os.path.basename(path), text)   # Cymraeg and the Cymry in the English words the pages read (src/cymraeg_rule.py)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


# ---------- share pictures (tools/cards.py) ----------
CARD_KIND = [("court-", "3D tour", "Taith 3D"), ("llys-rhosyr", "3D tour", "Taith 3D"), ("courts", "3D tours", "Teithiau 3D"), ("person-", "Person", "Person"), ("event-", "On the timeline", "Ar y llinell amser"), ("place-", "Place", "Lle"), ("legend-", "Legend", "Chwedl"), ("story-", "Long read", "Erthygl"),
             ("era-", "An age of Welsh history", "Oes yn hanes Cymru"), ("kings", "Kings and princes", "Brenhinoedd"), ("saints", "Saints of Wales", "Seintiau"),
             ("trail-", "Trail", "Llwybr"), ("family-trees", "Royal family trees", "Coed teulu"), ("castles", "Castles of Wales", "Cestyll"),
             ("onthisday", "On this day", "Ar y dydd hwn"), ("firsts", "Welsh world firsts", "Y cyntaf"), ("mabinogion", "The Mabinogion", "Y Mabinogion"),
             ("literature", "The literature of Wales", "Llenyddiaeth Cymru"), ("books", "The great books of Wales", "Llyfrau mawr Cymru"), ("triads", "The Welsh Triads", "Trioedd Ynys Prydain")]
CARD_GALLERY = {"literature": "trea-book-aneirin", "books": "trea-black-book", "triads": "trea-red-book"}
GAME_PAGES = {"ride-glyndwr.html", "daily.html", "map-game.html", "names.html", "hero.html", "pairs.html", "play.html", "quiz.html", "weekly-quiz.html"}


def card_photo(path):
    stem = path[:-5]
    stem = CARD_GALLERY.get(stem, stem)
    if stem in GP.GALLERY:
        return os.path.join(SRC, "static", "gallery", stem + ".webp")
    f = None
    if stem.startswith("person-"):
        f = (PH.PERSON_PHOTOS.get(stem[7:]) or [None])[0]
    elif stem.startswith("place-"):
        f = (PH.PLACE_PHOTOS.get(stem[6:]) or [None])[0]
    if f and f in LOCAL_PHOTOS:
        return os.path.join(SRC, "static", "photos", LOCAL_PHOTOS[f][0] + ".webp")
    return None


# The page's picture for its share card: a picture named for it in src/pictures.py, else its own portrait, place or
# gallery photo, else the picture at the top of its page (its age's photo). Returns (file, where the subject sits).
def card_picture(path, era):
    if path in PX.PAGE or path in CARD_HOME:
        ref = CARD_HOME.get(path) or PX.PAGE[path]
    else:
        f = card_photo(path)
        if f:
            return f, None
        ref = PX.for_page(path, era)
    if not ref:
        return None, None
    p = PX._parse(ref)
    if p.get("remote"):
        return None, None
    return os.path.join(SRC, "static", p["src"]), p.get("pos")


CARD_HOME = {"index.html": "g:place-harlech@50% 45%"}   # the home page's card: "Cymru" over Harlech
CARD_DESIGN = "2"   # raise when the look of the cards changes, so Facebook and WhatsApp fetch the new ones (the ?v= number)
CARD_CACHE = os.environ.get("CARD_CACHE") or os.path.join(ROOT, ".cache", "cards")
_pic_fp = {}


def _file_fp(f):
    import hashlib
    if f not in _pic_fp:
        with open(f, "rb") as fh:
            _pic_fp[f] = hashlib.md5(fh.read()).hexdigest()
    return _pic_fp[f]


def _strip_tags(t):
    return html.unescape(re.sub(r"<[^>]+>", "", t or "")).strip()


def share_cards(pages):
    """Give every page, English and Cymraeg, its own share picture: cards/<page>.jpg and cards/cy/<page>.jpg. Points
    og:image and twitter:image at it (with ?v=, so a changed picture is fetched again) and returns the list of pictures to
    draw. Welsh cards take the Welsh page's own heading and description, and say "Hanes Cymru"."""
    import hashlib
    design = CARDS_FP
    dragon = os.path.join(SRC, "static", "dragon-red.webp")
    jobs = {}
    for name, doc in pages.items():
        cy = name.startswith("cy/")
        base = name[3:] if cy else name
        if not name.endswith(".html") or base not in CARD_JOBS or "/" in base:
            continue
        title, desc, era = CARD_JOBS[base]
        lang = "cy" if cy else "en"
        photo, pos = card_picture(base, era)
        colour = COL.get(era or "medieval", "#f26a62")
        if base == "index.html":
            line = ("Hanes Cymru, o’r bobl gyntaf hyd y Senedd" if cy else "The history of Wales, from the first people to the Senedd")
            spec = dict(kind="home", line=line)
        else:
            if cy:
                name_t = _strip_tags(WP._first(doc, r"<h1\b[^>]*>(.*?)</h1>")) or _strip_tags(WP._first(doc, r"<title>(.*?)</title>"))
                m = re.search(r'<meta property="og:description" content="([^"]*)"', doc)
                sub = html.unescape(m.group(1)) if m else ""
            else:
                name_t = html.unescape(re.sub(r"\s*·\s*History of Wales$", "", title))
                sub = html.unescape(desc)
            name_t = re.sub(r"\s*·\s*(History of Wales|Hanes Cymru)$", "", CITE.strip(name_t))
            k = next((k for k in CARD_KIND if base.startswith(k[0])), None)
            kind = ("Chwarae" if cy else "Play") if base in GAME_PAGES else (k[2] if cy else k[1]) if k else ("Hanes Cymru" if cy else "History of Wales")
            if base.startswith("era-") and era in ERA:
                kind = ("Oesoedd Cymru · " + ERA[era]["spanCy"]) if cy else ("The ages of Wales · " + ERA[era]["spanEn"])
            elif era in ERA and k and k[1] in ("Person", "Place", "Legend", "Long read", "On the timeline"):
                kind += " · " + ERA[era]["cy" if cy else "en"]
            spec = dict(kind="page", eyebrow=kind, title=name_t, sub=CITE.strip(sub), colour=colour)
        spec.update(lang=lang, photo=photo, pos=pos, dragon=dragon)
        key = hashlib.sha1(json.dumps([design, spec, photo and _file_fp(photo)], ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()
        url = ("cards/cy/" if cy else "cards/") + base[:-5] + ".jpg"
        ver = hashlib.sha1(json.dumps([CARD_DESIGN, {k: v for k, v in spec.items() if k not in ("photo", "dragon")}, photo and _file_fp(photo)],
                                      ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()[:8]
        full = f"{CARDS_URL}{url}?v={ver}"
        doc = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(")', lambda m: m.group(1) + full + m.group(2), doc)
        if cy:   # the structured data names the English card; the Welsh page's should be the Welsh one
            doc = doc.replace(f'"{BASE_URL}cards/{base[:-5]}.jpg"', f'"{CARDS_URL}{url}"')
        doc = doc.replace(f'"{BASE_URL}cards/', f'"{CARDS_URL}cards/')   # the structured data's picture, in the cards project too
        pages[name] = doc
        jobs[url] = (key, spec)
    return jobs


REDIRECT_CAP = "Redirect rules: not counted in this build"


def count_files(out):
    """Cloudflare Pages takes at most 20,000 files in one upload (free plan). On 30 Nov 2026 the site reached 20,160 and the
    publish failed, so the share pictures moved to their own project (CARDS_OUT). Warn at FILE_WARN, stop at FILE_STOP, so a
    thread sees it before merging rather than the hourly publish failing (SKILLS.md, "Staying under 20,000 files")."""
    # The photos go to their own project at publish (tools/split_photos.py, 16 Dec 2026), so they count apart.
    n_ph = sum(len(fs) for _r, _d, fs in os.walk(os.path.join(out, "photos")))
    n = sum(len(fs) for _r, _d, fs in os.walk(out)) - n_ph
    print(f"Files in the site: {n:,} (Cloudflare's limit is 20,000 an upload; share pictures and the {n_ph:,} photos are uploaded separately)")
    if n_ph > FILE_STOP:
        raise SystemExit(f"STOP: {n_ph:,} photos, too close to the photos project's 20,000-file limit (tools/split_photos.py).")
    if n > FILE_STOP and os.environ.get("ALLOW_MANY_FILES") != "1":
        raise SystemExit(f"STOP: {n:,} files in _site, too close to Cloudflare's 20,000 limit (stop at {FILE_STOP:,}). Move a big "
                         "folder to its own Cloudflare Pages project, the way the share pictures went (SKILLS.md, \"Staying under 20,000 files\").")
    if n > FILE_WARN:
        print(f"WARNING: {n:,} files in _site, nearing Cloudflare's 20,000 limit. Plan to move a big folder out (SKILLS.md, \"Staying under 20,000 files\").")
    # The other free-plan limits, in one note the weekly Monday Cloudflare check reads from the PC copy (16 Dec 2026):
    # no file over 25 MiB, the share-picture project's own 20,000 files, and the redirect counts (REDIRECT_CAP).
    big, big_f = 0, ""
    for r, _d, fs in os.walk(out):
        for f in fs:
            sz = os.path.getsize(os.path.join(r, f))
            if sz > big:
                big, big_f = sz, os.path.relpath(os.path.join(r, f), out).replace(os.sep, "/")
    n_cards = sum(len(fs) for _r, _d, fs in os.walk(CARDS_OUT)) if os.path.isdir(CARDS_OUT) else 0
    lines = [f"Built {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}",
             f"Files in the site: {n:,} / 20,000 (warn {FILE_WARN:,}, stop {FILE_STOP:,})",
             f"Files in the share-picture project (_cards): {n_cards:,} / 20,000" + ("" if n_cards else " (not built here)"),
             f"Files in the photos project (photos/, split at publish): {n_ph:,} / 20,000",
             f"Largest file: {big / 1048576:.1f} MiB / 25 MiB ({big_f})", REDIRECT_CAP]
    if n_ph > FILE_WARN:
        lines.append(f"WARNING: {n_ph:,} photos, nearing the photos project's 20,000 limit.")
    if n_cards > 17000:
        lines.append(f"WARNING: {n_cards:,} share pictures, nearing that project's 20,000 limit.")
    if big > 20 * 1048576:
        lines.append(f"WARNING: {big_f} is {big / 1048576:.1f} MiB; Cloudflare takes no file over 25 MiB (tools/add_recon.py splits models).")
    if big > 25 * 1048576:
        raise SystemExit(f"STOP: {big_f} is {big / 1048576:.1f} MiB; Cloudflare Pages takes no file over 25 MiB.")
    print("\n".join(lines[2:5]))
    os.makedirs(os.path.join(ROOT, ".cache"), exist_ok=True)
    with open(os.path.join(ROOT, ".cache", "cf_limits.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    return n


def make_cards(out, jobs):
    """Draw the share pictures, or copy them from the cache (.cache/cards, kept between GitHub builds by deploy.yml):
    a picture is only drawn again when its words, its photo or tools/cards.py change. New ones are drawn on every core."""
    os.makedirs(CARD_CACHE, exist_ok=True)
    todo = []
    for url, (key, spec) in jobs.items():
        if not os.path.exists(os.path.join(CARD_CACHE, key + ".jpg")):
            todo.append((os.path.join(CARD_CACHE, key + ".jpg"), spec))
    todo = list({t[0]: t for t in todo}.values())
    if todo:
        import multiprocessing
        n = min(len(todo), os.cpu_count() or 1)
        # "fork" exists on Linux (the live build) but not on Windows (Ifan's PC copy),
        # so Windows draws the share pictures one at a time instead.
        if n > 1 and "fork" in multiprocessing.get_all_start_methods():
            with multiprocessing.get_context("fork").Pool(n) as pool:
                pool.map(CARDS.render, todo, chunksize=8)
        else:
            for t in todo:
                CARDS.render(t)
    for url, (key, spec) in jobs.items():
        dest = os.path.join(out, url)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(os.path.join(CARD_CACHE, key + ".jpg"), dest)
    keep = {key + ".jpg" for key, _ in jobs.values()}
    if out == CARDS_OUT:   # the cards project's folder: drop pictures of pages that are gone, and give it its own two small files
        want = {os.path.normpath(os.path.join(out, u)) for u in jobs}
        for root_, _d, fs in os.walk(out):
            for f in fs:
                fp = os.path.normpath(os.path.join(root_, f))
                if f.endswith(".jpg") and fp not in want:
                    os.remove(fp)
        with open(os.path.join(out, "_headers"), "w", encoding="utf-8") as fh:
            fh.write("# The share pictures of historyofwales.cymru (build.py, CARDS_OUT). A changed picture gets a new ?v=.\n"
                     "/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=2592000\n  X-Content-Type-Options: nosniff\n")
        with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
            fh.write('<!doctype html><meta charset=utf-8><title>History of Wales share pictures</title>'
                     '<p>The share pictures of <a href="https://historyofwales.cymru/">historyofwales.cymru</a>.</p>\n')
    for f in os.listdir(CARD_CACHE):   # drop pictures no page uses any more, so the cache does not grow for ever
        if f not in keep:
            os.remove(os.path.join(CARD_CACHE, f))
    if todo and os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as fh:
            fh.write("cards_new=true\n")
    return len(jobs), len(todo)


# ---------- shared files: the stylesheet and the home page's data and script are kept in files of their own ----------
# Every page used to carry about 100 KB of the same CSS, and the home page, timeline and quiz each carried 430 KB of the
# same data and script. Now the browser downloads them once and keeps them, so every page after the first opens faster.
# The ?v= number is a fingerprint of the contents: it changes whenever they change, so nobody is left with an old copy.
def _fp(text):
    import hashlib
    return hashlib.md5(text.encode("utf-8")).hexdigest()[:10]


SPRITE = ('<svg xmlns="http://www.w3.org/2000/svg">' + symbols[symbols.index("<defs>"): symbols.rindex("</defs>") + 7] + "</svg>\n")
SPRITE_URL = f"sprite.svg?v={_fp(SPRITE)}"


def _css_braces(css):
    # A missing "}" once left 1,000 lines of the stylesheet inside "@media (pointer: coarse)", so on computers the hidden
    # screen-reader title showed as a giant heading above Cymru (November 2026). Stop the build if the braces don't pair up.
    depth, line = 0, 1
    for m in re.finditer(r"/\*.*?\*/|[{}\n]", re.sub(r'"[^"\n]*"', '""', css), re.S):
        t = m.group()
        if t == "\n":
            line += 1
        elif t == "{":
            depth += 1
        elif t == "}":
            depth -= 1
            if depth < 0:
                raise SystemExit(f"site.css: an extra '}}' near line {line}")
        else:
            line += t.count("\n")
    if depth:
        raise SystemExit(f"site.css: {depth} '{{' never closed; look for a missing '}}' in src/*.css")


def home_data(data, towns):
    """The home page's copy of the shared history data (data.js): the same lists, without the long words it never shows.
    The site audit of November 2026 measured data.js at about 253 KB sent to every home page visitor. The home page writes its
    people, places and timeline into the HTML itself (the ssr_* functions); app.js there only needs names, dates and links, plus
    the long words of the twelve featured people, the turning points (the age pop-ups) and the events the daily challenge can
    pick (year 500 or later, not "c."). Everything else keeps its place in the lists, emptied, so no index moves.
    Checked by opening the home page with every list watched (SKILLS.md, "A lighter home page")."""
    d = json.loads(data)
    feat = set(d.get("FEATURED", []))
    for p in d.get("PEOPLE", []):
        if p[0] not in feat and len(p) > 8:
            p[7] = p[8] = ""
    for e in d.get("EVENTS", []):
        if len(e) > 9 and not e[9] and not (e[1] >= 500 and not e[2]):
            e[7] = e[8] = ""
    for p in d.get("PLACES", []):  # the place card with these words is on the map page, not the home page
        p["dEn"] = p["dCy"] = ""
        p.pop("vis", None)
    d["PPH"] = {k: v for k, v in d.get("PPH", {}).items() if k in feat}
    # Lighter still (site review, 4 Dec 2026, item 12). "History near you" on the home page shows only a place's photo, so
    # each place keeps the photo's address alone. The words of the age pop-ups and the Did you know? facts other than
    # those of the next few days wait in data-home-more.js, which app.js fetches once the page has loaded (or at once,
    # when a pop-up or "Another" is opened before it came: loadMore()).
    for p in d.get("PLACES", []):
        if p.get("ph"):
            p["ph"] = [p["ph"][0]]
        p.pop("src", None)
    more = {"eras": [], "facts": d.get("FACTS", []), "evb": {}}
    # The words of the timeline events wait in data-home-more.js too (review, 4 Dec 2026, item 14: data-home.js was 507 KB);
    # the turning points keep theirs, for the age pop-ups. The daily card has its own words in DAY (below).
    for i, e in enumerate(d.get("EVENTS", [])):
        if len(e) > 9 and not e[9] and (e[7] or e[8]):
            more["evb"][i] = [e[7], e[8]]
            e[7] = e[8] = ""
    for e in d.get("ERAS", []):  # the age pop-up shows the first two paragraphs, then "Open the full chapter page" (30 Nov 2026)
        more["eras"].append([e.get("storyEn", [])[:2], e.get("storyCy", [])[:2]])
        e["storyEn"], e["storyCy"] = [], []
    import dailyfix, daily as _daily   # the daily card shows the game's own fixed puzzle for the UK date (site review, 4 Dec 2026)
    d["DAY"] = dailyfix.window(PLAY_DATA["EV"], _daily.wales_today(), before=1, after=14)
    n = len(more["facts"])
    if n:
        today = _daily.day_no()
        keep = {(today + k) % n for k in range(-1, 3)}   # yesterday to the day after tomorrow: any visitor's date, any rebuild delay
        d["FACTS"] = [f if i in keep else 0 for i, f in enumerate(more["facts"])]
    more_js = f"window.HC_MORE={json.dumps(more, ensure_ascii=False, separators=(',', ':'))};\n"
    d["MORE"] = f"data-home-more.js?v={_fp(more_js)}"
    return f"var DATA = {json.dumps(d, ensure_ascii=False, separators=(',', ':'))};\nvar TOWNS = {towns};\n", more_js


def people_data(data, towns):
    """The People page's copy of data.js: every person in full, without the long words of events, places and ages it never shows
    (about 300 KB lighter; speed check, 26 Nov 2026, done 30 Nov). Lists keep their places, emptied, so no index moves."""
    d = json.loads(data)
    for e in d.get("EVENTS", []):
        if len(e) > 8:
            e[7] = e[8] = ""
    for p in d.get("PLACES", []):
        p["dEn"] = p["dCy"] = ""
        p.pop("vis", None)
    for e in d.get("ERAS", []):
        e["storyEn"] = e["storyCy"] = []
    return f"var DATA = {json.dumps(d, ensure_ascii=False, separators=(',', ':'))};\nvar TOWNS = {towns};\n"


# Data files a page makes for itself (the two big maps' data), written beside the shared files (evening site check, 4 Dec 2026)
EXTRA_ASSETS = {}


def shared_assets(pages):
    files = {"sprite.svg": SPRITE}
    files.update(EXTRA_ASSETS)
    # The line drawings (#i-castle and the rest) live in sprite.svg, not in every page. A page used to carry them inline and
    # point at "#i-castle", but the Welsh pages have <base href="../">, so "#i-castle" meant the English home page and the
    # drawings came out blank on /cy/ (audit, November 2026). "sprite.svg#i-castle" works the same in both languages.
    for name, text in list(pages.items()):
        pages[name] = text.replace(symbols + "\n", "").replace(symbols, "")
        # only the drawings themselves (<use>): a contents-list link to a section whose id starts with "i-" is a link within the page
        pages[name] = re.sub(r'(<use\b[^<>]*?href=")#i-', lambda m: f'{m.group(1)}{SPRITE_URL}#i-', pages[name])
    css = style + PRINT_CSS
    _css_braces(css)
    # smaller: rules no page or script can use left out, then comments and spare spaces (src/cssmin.py). Every page, every
    # script, and the steps that still change the pages after this (the Welsh split, sources, credits) count as "used".
    late = [read(f) for f in ("welshpages.py", "routes.py", "titlecase.py", "cites.py", "piccredits.py", "linkfix.py", "about.py", "contents.py", "menuon.py", "app.js", "welsh.js", "placenames.js", "wales10.js")]   # welsh.js draws the word of the day: its rules were being left out (seventh site check)
    late += [read("static", f) for f in os.listdir(os.path.join(SRC, "static")) if f.endswith(".js") and not f.startswith("court-") and f != "llys3d.js"]
    small_css, n_dead = CSSMIN.shrink(css, [_SCRIPTS_STYLE.sub("", t) for t in pages.values() if isinstance(t, str)] + late)
    small_css = TIMETAG.fix_css(small_css)  # ".tm" dates look the same as <time> ones (src/timetag.py)
    print(f"site.css: {len(css) // 1024} KB -> {len(small_css) // 1024} KB ({n_dead} unused selectors left out)")
    css_tag = f'<link rel="stylesheet" href="site.css?v={_fp(small_css)}">\n'
    files["site.css"] = small_css
    # The home page gets its own lighter copy (home.css): the same rules in the same order, less every rule that the home page,
    # its scripts (inline data included) and the late steps can never use. Phone speed, Ifan 14 Dec 2026: site.css blocks the
    # first paint and holds every page's styles. Counted as "used": the whole home page WITH its inline scripts, the scripts it
    # loads, and the late .py steps; so boxes the scripts add after load (timeline, map, quiz, Menu, search) keep their rules.
    home_css_tag = css_tag
    if "index.html" in pages:
        hl = [read(f) for f in ("welshpages.py", "routes.py", "titlecase.py", "cites.py", "piccredits.py", "linkfix.py", "about.py", "contents.py", "menuon.py", "app.js", "welsh.js", "placenames.js", "wales10.js")]
        hl += [read("static", f) for f in ("site.js", "search.js", "sw.js")]
        home_small, _n = CSSMIN.shrink(css, [pages["index.html"]] + hl)
        home_small = TIMETAG.fix_css(home_small)
        if len(home_small) < len(small_css):
            files["home.css"] = home_small
            home_css_tag = f'<link rel="stylesheet" href="home.css?v={_fp(home_small)}">\n'
            print(f"home.css: {len(home_small) // 1024} KB for the home page (site.css {len(small_css) // 1024} KB)")
    data_re = re.compile(r'<script>var DATA = (.*?);</script>\n<script>var TOWNS = (.*?);</script>\n<script>(.*?)</script>', re.S)
    data_js = app_js = None
    for name, text in list(pages.items()):
        home_css = "<style>" + _home_style + "</style>"
        tag = home_css_tag if name == "index.html" else css_tag   # its Welsh twin is made from it, so it gets home.css too
        if home_css in text:  # the home page, timeline and quiz: the same rules in another order, all inside site.css
            text = text.replace(home_css, tag.strip(), 1)
        if "<style>" + css in text:
            text = text.replace("<style>" + css, tag + "<style>", 1).replace("<style>\n</style>", "").replace("<style></style>", "")
        m = data_re.search(text)
        if m:
            if data_js is None:
                data_js = f"var DATA = {m.group(1)};\nvar TOWNS = {m.group(2)};\n"
                app_js = m.group(3)
            if data_js == f"var DATA = {m.group(1)};\nvar TOWNS = {m.group(2)};\n" and app_js == m.group(3):
                src = "data.js"
                if name == "index.html":  # the home page gets a lighter copy (home_data below); its Welsh twin is made from it
                    files["data-home.js"], files["data-home-more.js"] = home_data(m.group(1), m.group(2))
                    src = "data-home.js"
                elif name == "people.html":  # the People page too (people_data below; speed check, 26 Nov 2026)
                    files["data-people.js"] = people_data(m.group(1), m.group(2))
                    src = "data-people.js"
                text = text[:m.start()] + f'<script src="{src}?v={_fp(files.get(src) or data_js)}" defer></script>\n<script src="app.js?v={_fp(app_js)}" defer></script>' + text[m.end():]
        pages[name] = text
    if data_js is not None:
        files["data.js"] = data_js
        files["app.js"] = JSMIN.minify(app_js)
    return files


# ---------- every link between pages must lead somewhere ----------
# The audit of November 2026 found one dead link on the whole site (learn-welsh.html on the Welsh Not long read). This
# check keeps it that way: the build stops and names the page and the link if any link points at a page that is not built.
_HREF = re.compile(r'<a\b[^>]*?\shref="([^"]*)"', re.I)
_SCRIPTS = re.compile(r"<(script|style|template)\b.*?</\1\s*>", re.S | re.I)


_IMG = re.compile(r"<img\b[^>]*>", re.I)
_IMG_URL = re.compile(r'\s(?:src|srcset)="([^"]*)"', re.I)


def missing_pictures(files, served):
    """Pictures (<img src/srcset>) on the built pages whose file is not in the site. Pages carry <base href>, so a
    relative address counts from the site's root. Share cards are only checked when they are drawn (CARDS=1)."""
    lost = {}
    for name, text in files.items():
        if not name.endswith(".html") or not isinstance(text, str):
            continue
        for tag in _IMG.findall(text):
            for m in _IMG_URL.finditer(tag):
                for part in html.unescape(m.group(1)).split(","):
                    u = part.strip().split(" ")[0].split("?")[0].split("#")[0]
                    if not u or re.match(r"^[a-z][a-z0-9+.-]*:|^//", u, re.I):
                        continue
                    u = re.sub(r"^(\.\./)+", "", u.lstrip("/"))
                    if u in served or (u.startswith(("cards/", "share/today-")) and not CARDS_ON):
                        continue
                    lost.setdefault(u, name)
    return lost


def check_links(pages):
    static = set()
    for root, _dirs, files in os.walk(os.path.join(SRC, "static")):
        for f in files:
            static.add(os.path.relpath(os.path.join(root, f), os.path.join(SRC, "static")).replace(os.sep, "/"))
    broken = []
    for name, text in pages.items():
        if not name.endswith(".html"):
            continue
        folder = "" if name.startswith("cy/") else os.path.dirname(name)  # the Welsh pages have <base href="../">
        for h in _HREF.findall(_SCRIPTS.sub("", text)):
            h = html.unescape(h).split("#")[0].split("?")[0]
            if not h or re.match(r"^[a-z][a-z0-9+.-]*:|^//", h, re.I):
                continue   # a #part of the same page, or another website
            t = os.path.normpath(h.lstrip("/") if h.startswith("/") else os.path.join(folder, h)).replace(os.sep, "/")
            if h.endswith("/") or h in (".", ".."):
                t = "index.html" if t == "." else t + "/index.html"   # a folder: its index.html
            if t.endswith(".html") and t not in pages and t not in static:
                broken.append(f"{name} -> {h}")
    return broken


# ---------- the page for addresses that do not exist ----------
# A smarter page not found (Ifan, 17 Nov 2026): the words in the broken address are searched, and the best pages shown
# straight away, so /en/people/owain-glendower or /castels/harlech still lead somewhere. Folder names and file endings
# are left out of the search. If every word together finds nothing, each word is searched on its own and the pages
# that match the most words come first. Uses window.HCsearch from src/static/search.js.
NOT_FOUND_JS = r"""(function () {
  // Capital letters in a shared address (e.g. /en/long-reads/Epynt-last-week): every page address is lowercase, so go there (Ifan, 8 Dec 2026).
  if (/[A-Z]/.test(location.pathname)) { location.replace(location.pathname.toLowerCase() + location.search + location.hash); return; }
  // A slash on the end of a page address (/en/library/gomer/): pages and their forwarding rules have none, so try it without (16 Dec 2026).
  if (/[^/]\/$/.test(location.pathname)) { location.replace(location.pathname.replace(/\/+$/, "") + location.search + location.hash); return; }
  var SKIP = {en: 1, cy: 1, html: 1, htm: 1, php: 1, asp: 1, aspx: 1, index: 1, page: 1, pages: 1, www: 1, amp: 1, people: 1, pobl: 1, person: 1, places: 1, place: 1, lleoedd: 1, lle: 1,
    events: 1, event: 1, digwyddiadau: 1, digwyddiad: 1, "long": 1, reads: 1, read: 1, erthyglau: 1, erthygl: 1, story: 1, stories: 1, ages: 1, age: 1, oesoedd: 1, era: 1, battles: 1, brwydrau: 1,
    towns: 1, town: 1, trefi: 1, tref: 1, texts: 1, text: 1, testunau: 1, books: 1, book: 1, llyfrau: 1, legends: 1, legend: 1, chwedlau: 1, courts: 1, llysoedd: 1, kings: 1, the: 1, of: 1, and: 1, "in": 1, a: 1, y: 1, yr: 1, ar: 1, o: 1, i: 1};
  var path = location.pathname; try { path = decodeURIComponent(path); } catch (e) {}
  var words = path.toLowerCase().replace(/\.[a-z]{2,5}$/, "").split(/[^a-z0-9\u00c0-\u024f]+/).filter(function (w) { return w && !SKIP[w] && (w.length > 1) && !/^\d{1,2}$|^\d{5,}$/.test(w); });
  var box = document.getElementById("nf-hits");
  function go() {
    var S = window.HCsearch; if (!S || !box || !words.length) return;
    var q = words.join(" ");
    S.find(q).then(function (r) {
      if (!r.length && words.length > 1) {   // all the words together found nothing: count how many words each page matches
        var tally = {}, seen = {};
        return Promise.all(words.map(function (w) { return S.find(w); })).then(function (lists) {
          lists.forEach(function (l) { l.slice(0, 20).forEach(function (x, i) { tally[x.u] = (tally[x.u] || 0) + 100 - i; seen[x.u] = x; }); });
          return Object.keys(tally).sort(function (a, b) { return tally[b] - tally[a]; }).map(function (u) { return seen[u]; });
        });
      }
      return r;
    }).then(function (r) {
      var T = S.T, esc = S.esc, had = {};
      r = (r || []).filter(function (x) { var k = String(x.u).split("#")[0]; if (had[k]) return false; had[k] = 1; return true; }).slice(0, 8);   /* one row per address, so the Aberfan event, place and village all stay (review list 8, no. 170) */ if (!r.length) return;
      box.innerHTML = '<p class="lede" style="margin-bottom:.4rem">' + T("Were you looking for one of these?", "Ai un o’r rhain oedd gennych mewn golwg?") + '</p>' +
        '<p class="nf-q">' + T("Pages that match the words in the address", "Tudalennau sy’n cyfateb i’r geiriau yn y cyfeiriad") + ': <b>' + esc(q) + '</b></p><ul class="nf-list">' +
        r.map(function (x) { return '<li><a href="' + esc(S.href(x.u)) + '" data-era="' + esc(x.e || "") + '"><span class="nf-k">' + esc(S.kind(x.k)) + (x.y && x.y[0] ? " · " + esc(T(x.y[0], x.y[1])) : "") + '</span><b>' + esc(T(x.t, x.c)) + '</b><span class="nf-b">' + esc(T(x.b[0], x.b[1])) + '</span></a></li>'; }).join("") +
        '</ul><p style="margin:1rem 0 2.2rem"><button type="button" class="btn" id="nf-more">' + T("See every result for these words", "Gweld pob canlyniad ar gyfer y geiriau hyn") + '</button></p>';
      box.hidden = false;
      var jump = document.getElementById("nf-jump");
      if (jump) { jump.hidden = false; jump.querySelector("button").addEventListener("click", function () { box.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" }); var a = box.querySelector(".nf-list a"); if (a) a.focus({ preventScroll: true }); }); }
      document.getElementById("nf-more").addEventListener("click", function () { S.open(q); });
    }, function () {});
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", go); else go();
})();"""
NOT_FOUND_CSS = (".nf-jump{margin:1.4rem 0 .4rem}#nf-hits{scroll-margin-top:calc(var(--nav-h,3.6rem) + 1rem)}.nf-q{color:var(--muted);font-size:.92rem;margin:0 0 1rem}.nf-list{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,17rem),1fr));gap:.7rem}"
                 ".nf-list a{display:flex;flex-direction:column;gap:.25rem;height:100%;padding:.85rem 1rem;border:1px solid var(--line);border-radius:14px;background:rgba(21,26,37,.6);text-decoration:none;color:var(--ink);transition:border-color .2s}"
                 ".nf-list a:hover,.nf-list a:focus-visible{border-color:var(--gold)}.nf-k{font:500 .72rem var(--f-mono);letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}"
                 ".nf-list b{font-family:var(--f-display);font-size:1.15rem;line-height:1.25}.nf-b{font-size:.88rem;line-height:1.45;color:#c9ccd4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}")
def not_found_cy(doc):
    """The page-not-found page for a missing /cy/ address: Welsh in the page itself, not only after its script has run."""
    doc = re.sub(r'<html lang="en"([^>]*)>', lambda m: '<html lang="cy"' + (m.group(1) if 'class="' in m.group(1) else m.group(1) + ' class="cy"') + ">", doc, count=1)
    doc = re.sub(r"<title>.*?</title>", "<title>Heb ddod o hyd i’r dudalen · Hanes Cymru</title>", doc, count=1, flags=re.S)
    doc = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Nid oes modd dod o hyd i’r dudalen hon. Chwiliwch hanes Cymru, neu dechreuwch o’r llinell amser, y bobl neu’r map.">', doc, count=1)
    for k in ("og:title", "og:image:alt"):
        doc = re.sub(rf'<meta property="{k}" content="[^"]*">', f'<meta property="{k}" content="Heb ddod o hyd i’r dudalen · Hanes Cymru">', doc, count=1)
    doc = re.sub(r'<meta name="twitter:image:alt" content="[^"]*">', '<meta name="twitter:image:alt" content="Heb ddod o hyd i’r dudalen · Hanes Cymru">', doc, count=1)
    # every link to a page goes to its Welsh twin: home, the six starting points, Menu and footer (audit, 11 Dec 2026)
    return WP._cy_links(WP._home_links(doc), "404.html")


def not_found_page():
    base = re.sub(r"^https?://[^/]+", "", BASE_URL) or "/"
    links = [("timeline.html", "The timeline", "Y llinell amser"), ("people.html", "The people", "Y bobl"), ("map.html", "The map", "Y map"),
             ("stories.html", "Long reads", "Erthyglau"), ("legends.html", "Legends", "Chwedlau"), ("daily.html", "Today’s challenge", "Her heddiw")]
    main = (hero("medieval", f'<a href="index.html">{SITE}</a>', "book", "Page not found", "Heb ddod o hyd i’r dudalen", "This page has wandered off", "Mae’r dudalen hon wedi crwydro",
                 "Like the lost land of Cantre’r Gwaelod, it may be under the sea. The rest of Welsh history is still here.",
                 "Fel Cantre’r Gwaelod, efallai ei bod o dan y môr. Mae gweddill hanes Cymru yma o hyd.", art="ship",
                 extra='<p class="nf-jump" id="nf-jump" hidden><button type="button" class="btn solid">' + bi("See pages that match this address ↓", "Gweld tudalennau sy’n cyfateb i’r cyfeiriad hwn ↓") + "</button></p>")
            + section('<div class="nf-hits" id="nf-hits" hidden></div>'
                      + '<p class="lede" style="margin-bottom:1.2rem">' + bi("Try a search, or start from one of these:", "Rhowch gynnig ar chwilio, neu dechreuwch o un o’r rhain:") + '</p>'
                      + '<p style="display:flex;flex-wrap:wrap;gap:.6rem"><button type="button" class="btn solid" data-search>' + bi("Search the site", "Chwilio’r wefan") + "</button>"
                      + "".join(f'<a class="btn" href="{h}">{bi(a, b)}</a>' for h, a, b in links) + "</p>", top=True))
    doc = page("404.html", "Page not found · History of Wales", "This page could not be found. Search the history of Wales, or start from the timeline, the people or the map.", main, era="medieval", og_type="website", extra=f"<script>{NOT_FOUND_JS}</script>")
    doc = doc.replace('<head>\n<meta charset="utf-8">\n', f'<head>\n<meta charset="utf-8">\n<base href="{base}">\n<meta name="robots" content="noindex">\n', 1)
    # The 404 page has no address of its own, so it keeps both languages. A missing /cy/ address opens in Welsh, and a space
    # between each English/Welsh pair keeps the page source from reading "Skip to contentNeidio i’r cynnwys".
    doc = doc.replace('try{if(localStorage.getItem("hc-lang")==="cy")', 'try{if(/^\\/cy\\//.test(location.pathname)||localStorage.getItem("hc-lang")==="cy")', 1)
    return re.sub(r'(</(span|em|strong|p|h1|h2|h3|li)>)(<\2 class="l-cy[^"]*" lang="cy">[^<]*</\2>)(?![:;,.)!?’])', r'\1 \3', doc)


import refpages as RP  # noqa: E402  (the reference pages: reference.html, a-z.html ...)
RP.setup(globals())
import browse as BZ  # noqa: E402  (Browse everything, A to Z: src/browse.py)
import townpages as TOWNP  # noqa: E402  (a history page for every town: src/townpages.py, src/town_long*.py)
TOWNP.setup(globals())
BZ.setup(globals())
style += BZ.CSS
style += NOT_FOUND_CSS
style += TOWNP.CSS
import namemap as NMAP  # noqa: E402  (the place-name map: src/namemap.py)
style += NMAP.CSS
REF2.PAGES["town-place-name-map"] = NMAP.REFS
EP.setup(globals())
style += EP.CSS
import overseas as OV  # noqa: E402  (the Welsh overseas landing page, src/overseas.py)
OV.setup(globals())
import damshub as DAMH  # noqa: E402  (Dams and Reservoirs hub, src/damshub.py)
import monumentshub as MONH  # noqa: E402  (Monuments of Wales hub, src/monumentshub.py; Ifan 13 Dec 2026)
import sporthub as SPH  # noqa: E402  (Sport in Wales hub, src/sporthub.py; Ifan 14 Dec 2026)
import remedieshub as REMH  # noqa: E402  (Welsh Remedies hub, src/remedieshub.py; Ifan 14 Dec 2026)
import museumshub as MUSH  # noqa: E402  (The Museums of Wales hub, src/museumshub.py)
MUSH.setup(globals())
import localstories as LOCS  # noqa: E402  (Local Stories hub, county by county, src/localstories.py; Ifan 4 Dec 2026)
LOCS.setup(globals())
import unishub as UNIH  # noqa: E402  (The Universities and Colleges of Wales hub, src/unishub.py; Ifan 4 Dec 2026)
UNIH.setup(globals())
import cantrefhub as CFH  # noqa: E402  (The Cantrefi of Wales hub, src/cantrefhub.py; Ifan 8 Dec 2026)
CFH.setup(globals())
import archives as ARCH  # noqa: E402  (Archives and Sources hub, src/archives.py; Ifan 3 Dec 2026)
ARCH.setup(globals())
DAMH.setup(globals())
MONH.setup(globals())
SPH.setup(globals())
import lawshub as LAWH  # noqa: E402  (Laws Made for Wales hub, src/lawshub.py; Ifan 14 Dec 2026)
LAWH.setup(globals())
REMH.setup(globals())
import forum as FORUM  # noqa: E402  (the forum and the YesCymru News headlines, src/forum.py)
FORUM.setup(globals())
import churches as CHU  # noqa: E402  (Cathedrals, Abbeys and Churches, the section page: src/churches.py)
CHU.setup(globals())
import palaces as PAL  # noqa: E402  (The Royal Palaces of Wales, the section page: src/palaces.py)
PAL.setup(globals())
style += OV.CSS
import battlepages as BP  # noqa: E402  (a page for every battle: battle-<slug>.html, src/battlepages.py, src/battle_long_*.py)
BP.setup(globals())
import library as LIB  # noqa: E402  (the old books printed in full: library.html, library-<book>.html, library-<book>-<part>.html)
LIB.setup(globals())
LIB.register_pictures()
style += LIB.CSS
BP.register_pictures()
style += BP.CSS
import poembox as PB  # noqa: E402  (poems and cynghanedd shown line by line: src/poembox.py, the Dafydd ap Gwilym page)
style += PB.CSS
import ms_images as MSI  # noqa: E402  (manuscript pages on text pages: src/ms_images.py)
style += MSI.CSS
TPK.setup(globals())
import schooltrails as SCH  # noqa: E402  (school trails and quizzes: school-trails.html, school-<id>.html, src/schooltrails.py)
SCH.setup(globals())
style += SCH.CSS
import family as FAM  # noqa: E402  (family history: family-history.html, src/family.py)
FAM.setup(globals())
style += FAM.CSS
RIDE.setup(globals())
COURTS.setup(globals())
style += COURTS.CSS
style += R3D.CSS


import visitplan as VP  # noqa: E402  (plan a day out: visit.html and the ready-made days, visit-<area>.html; src/visitplan.py, src/static/visitplan.js)
import ref_sites as _VP_ST, ref_towns as _VP_RT  # noqa: E402
VP.setup(dict(globals(), ST=_VP_ST, RT=_VP_RT))
style += VP.CSS
style += RIDE.CSS
style += TPK.CSS
import piccredits as PCR  # noqa: E402  (picture credits on every page)
import menuon as MENUON  # noqa: E402  (the Menu's red item for the section you are in)
import titlecase as TC  # noqa: E402  (every English heading in Title Case)
import region_rule as REGION  # noqa: E402  (north-east Wales (Clwyd) and the rest)
import alt_fill as ALTFILL  # noqa: E402
import cy_dates_rule as CYD  # noqa: E402  (English date labels on Cymraeg pages, second audit 14 Dec 2026)
import placename_rule as PLN  # noqa: E402  (English place names on English pages, Ifan 30 Nov 2026)
import cymraeg_rule as CYR  # noqa: E402  (the language is Cymraeg, the people the Cymry, on English pages)
import contents as CONTENTS  # noqa: E402  (a contents list near the top of long pages)
import timetag as TIMETAG  # noqa: E402  (<time> only for real dates: src/timetag.py)
import cssmin as CSSMIN  # noqa: E402  (a smaller site.css: src/cssmin.py)
import jsmin as JSMIN  # noqa: E402  (smaller scripts: src/jsmin.py)
_SCRIPTS_STYLE = re.compile(r"<style\b.*?</style>", re.S)
import about as AB  # noqa: E402  (the About page, the author and "last updated" lines, reporting a mistake)
AB.setup(globals())
SEO.AUTHOR = AB.author()[0] if AB.AUTHOR_EN else None
style += AB.CSS
style += CITE.CSS
style += VS.CSS
style += RP.REF_CSS + RP.TOWN_CSS + RP.BATTLE_CSS + RP.DOC_CSS + RP.TOPIC_CSS + RP.MAP_CSS
style += read("a11y.css")  # 44 px tap targets on phones, the skip link (src/a11y.css); kept last so it wins
style += read("reading.css")  # bigger phone buttons (src/reading.css, 30 Nov 2026; the ivory page was tried and taken off the same day, Ifan)
style += read("flow.css")  # sources as a small raised mark, quotes the size of the text (Ifan, 29 Dec 2026: src/flow.css)
style += read("wide_text.css")  # PC text and fact tables widen with the browser; must stay LAST (Ifan, 1 Dec 2026: src/wide_text_rule.py)


def no_new_wikipedia():
    """Wikipedia is never a source (EDITORIAL.md "No Wikipedia"). The old chips still being replaced are listed in
    tools/wikipedia_left.txt; any other source pointing at Wikipedia is named in a WARNING (a warning, not a stop, so
    the live site always builds: replace it with a proper source before publishing)."""
    p = os.path.join(ROOT, "tools", "wikipedia_left.txt")
    left = {ln.strip() for ln in open(p, encoding="utf-8") if ln.strip() and not ln.startswith("#")} if os.path.exists(p) else set()
    wiki = sorted(k for k, s in CITE.S.items() if CITE.is_wikipedia(s))  # now, after every module has added its sources
    new = [k for k in wiki if k not in left]
    if new:
        print(f"WARNING: {len(new)} new source(s) point at Wikipedia, which this site never cites: {', '.join(new[:20])}. "
              "Use a proper source instead (EDITORIAL.md \"No Wikipedia\").")
    if wiki:
        print(f"Wikipedia: {len(wiki)} old source chips still to replace (tools/wikipedia_left.txt).")


def main():
    no_new_wikipedia()
    import source_checks as SRCCHK   # sources: one name, one source; no broken markers (Ifan, 22 Dec 2026)
    SRCCHK.check_names()
    import five as FIVE
    _topups = FIVE.check_topups()   # history added to a woven page after it was woven (src/five.py)
    out = os.path.join(ROOT, "_site")
    SEO.remember_local(os.path.join(out, SEO.LASTMOD_FILE))   # in case the live copy cannot be read (src/seo.py)
    shutil.rmtree(out, ignore_errors=True)
    pages = {"index.html": wrap_doc(index_fragment), "timeline.html": wrap_doc(tl_fragment), "quiz.html": wrap_doc(quiz_fragment),
             "people.html": wrap_doc(people_fragment), "map.html": wrap_doc(map_fragment)}
    for i, era in enumerate(D.ERAS):
        pages[f"era-{era['id']}.html"] = era_page(i, era)
    for p in D.PEOPLE:
        pages[f"person-{p[0]}.html"] = person_page(p)
    for pl in D.PLACES:
        pages[f"place-{pl['id']}.html"] = place_page(pl)
    pages["trails.html"] = trails_index()
    for i, t in enumerate(L.TRAILS):
        pages[f"trail-{t['id']}.html"] = trail_page(t, i)
    pages["teachers.html"] = teachers_page()
    pages["family-history.html"] = FAM.page()  # finding your Welsh family (src/family.py)
    pages["stories.html"] = stories_index()
    for i, x in enumerate(F.STORIES):
        pages[f"story-{x['id']}.html"] = story_page(x, i)
        if x["id"] not in REF.REFS:
            print(f"WARNING: long read '{x['id']}' has no reference list. Add one to src/refs.py (real books only).")
    pages["legends.html"] = legends_index()
    pages["mabinogion.html"] = mabinogion_page()
    for i, t in enumerate(MT.TALES):
        pages[f'mabinogi-{t["id"]}.html'] = tale_page(t, i)
    pages["literature.html"] = literature_page()
    pages["books.html"] = books_page()
    pages["manuscripts.html"] = manuscripts_page()
    for i, (b, _g) in enumerate(ALL_BOOKS):
        pages[f'book-{b["id"]}.html'] = book_page(i)
    for _t in WT.TEXTS:  # each new text page shows its own picture, or the picture of the page it is part of
        _ref = PX.for_page(_t["pic"]) if _t["pic"].endswith(".html") else _t["pic"]
        if not _ref:
            raise SystemExit(f"text-{_t['id']}: no picture for {_t['pic']} (src/welshtexts_*.py pic=)")
        PX.PAGE.setdefault(f'text-{_t["id"]}.html', _ref)
    PX.PAGE.setdefault("texts.html", "g:trea-red-book")
    pages["texts.html"] = texts_page()
    for i in range(len(WT.TEXTS)):
        pages[f'text-{WT.TEXTS[i]["id"]}.html'] = text_page(i)
    pages.update(bookshelf_page())   # the main page and one page per period
    pages["further-reading.html"] = reading_page()     # the home page's Show all buttons open these two
    pages["online-sources.html"] = online_page()
    pages["videos.html"] = videos_page()   # films on YouTube (src/videos.json)
    pages["triads.html"] = triads_page()
    pages["laws.html"] = laws_page()
    for i, x in enumerate(F.LEGENDS):
        pages[f"legend-{x['id']}.html"] = legend_page(x, i)
    pages["kings.html"] = kings_page()
    pages["kings-chart.html"] = chart_page()
    pages["castles.html"] = castles_page()
    for i, r in enumerate(RY.REALMS):
        pages[f"kings-{r['id']}.html"] = realm_page(r, i)
    pages["family-trees.html"] = family_trees_page()
    pages["saints.html"] = saints_page()
    pages["firsts.html"] = firsts_page()
    for i, r in enumerate(SA.REGIONS):
        pages[f"saints-{r['id']}.html"] = saints_region_page(r, i)
    pages["symbols.html"] = symbols_page()
    pages["gallery.html"] = gallery_page()
    pages["then-and-now.html"] = then_and_now_page()
    pages["play.html"] = play_index()
    pages["courts.html"] = courts_page()  # every court in 3D on one page
    for _r in R3D.ready():
        pages[f"court-{_r['id']}.html"] = recon_page(_r)  # Ifan's own 3D reconstructions, each with a Welsh twin
    pages["royal-palaces.html"] = PAL.page()  # The Royal Palaces of Wales (src/palaces.py), under Places and Maps
    pages["churches.html"] = CHU.page()  # Cathedrals, Abbeys and Churches (src/churches.py), under Places and Maps
    pages["welsh-overseas.html"] = OV.page()  # the Welsh overseas, Y Cymry tramor (src/overseas.py); not in the Menu until Ifan says where
    pages["sport.html"] = SPH.page()  # Sport in Wales (src/sporthub.py), in the Menu under People
    pages["laws-of-wales.html"] = LAWH.page()  # Laws Made for Wales (src/lawshub.py), in the Menu under Topics
    pages["remedies.html"] = REMH.page()  # Welsh Remedies (src/remedieshub.py), in the Menu under Topics (Ifan 14 Dec 2026)
    pages["monuments.html"] = MONH.page()  # Monuments of Wales (src/monumentshub.py), in the Menu under Places and Maps
    pages["dams-and-reservoirs.html"] = DAMH.page()  # Dams and Reservoirs (src/damshub.py), in the Menu under Places and Maps
    pages["cantrefi.html"] = CFH.page()  # The Cantrefi of Wales (src/cantrefhub.py), in the Menu under Places and Maps
    pages["universities.html"] = UNIH.page()  # The Universities and Colleges of Wales (src/unishub.py), under Places and Maps
    pages["museums.html"] = MUSH.page()  # The Museums of Wales (src/museumshub.py), in the Menu under Places and Maps
    pages["local-stories.html"] = LOCS.page()  # Local Stories (src/localstories.py), in the Menu under Places and Maps
    pages["archives.html"] = ARCH.page()  # Archives and Sources (src/archives.py), in the Menu under Books and Sources
    pages["journey.html"] = journey_page()
    pages.update(onthisday_pages())   # the year page and a page for each month (site review, 4 Dec 2026)
    pages["today.html"] = today_page()
    pages["wales-in-10.html"] = wales_in_10_page()
    pages["daily.html"] = game_page("daily.html", "daily", "medieval", "Daily challenge", "Her y dydd", "One event from Welsh history. Six guesses to find the year.", "Un digwyddiad o hanes Cymru. Chwe chynnig i ddyfalu’r flwyddyn.", "castle", "A daily history challenge: guess the year of an event from Welsh history in six tries.")
    pages["map-game.html"] = game_page("map-game.html", "map", "modern", "Where in Wales?", "Ble yng Nghymru?", "Tap the map where you think each place is. Five rounds, 100 points each.", "Tapiwch y map lle credwch fod pob lle. Pum rownd, 100 pwynt yr un.", "senedd", "A map game: place the castles, towns and historic sites of Wales on a blank map.", with_map=True)
    pages["names.html"] = game_page("names.html", "names", "saints", "Welsh names", "Enwau Cymraeg", "Jones, Powell, Lloyd, Vaughan: Welsh surnames are history in miniature. Look yours up, then find your name as the princes would have said it.", "Jones, Powell, Lloyd, Vaughan: mae cyfenwau Cymru’n hanes ar raddfa fach. Chwiliwch am eich un chi, yna gweld eich enw fel y byddai’r tywysogion wedi’i ddweud.", "cross", "What Welsh surnames mean and where they come from, and a patronymic name maker.")
    pages["hero.html"] = game_page("hero.html", "hero", "ancient", "Which figure from history are you?", "Pa ffigwr o hanes ydych chi?", "Six quick questions.", "Chwe chwestiwn cyflym.", "torch", "A short personality quiz: which figure from Welsh history are you most like?")
    pages["welsh.html"] = welsh_page()
    pages["pairs.html"] = game_page("pairs.html", "pairs", "modern", "Word pairs", "Parau geiriau", "Turn over two cards at a time and match each Welsh word to its meaning.", "Trowch ddau gerdyn ar y tro a pharu pob gair Cymraeg â’i ystyr.", "owl", "A memory game: match Welsh words to their meanings.")
    pages["weekly-quiz.html"] = weekly_quiz_page()
    pages["404.html"] = not_found_page()
    pages["cy/404.html"] = not_found_cy(pages["404.html"])   # Cloudflare serves the nearest 404.html: /cy/ misses get Welsh (site review, 4 Dec 2026)
    pages.update(whatsnew_pages())   # the newest updates and a page for each week (site review, 4 Dec 2026)
    pages["wales-today.html"] = wales_today_page()  # news and politics (Ifan, 3 Dec 2026)
    pages["forum.html"] = FORUM.page()  # the forum (src/forum.py, worker/src/forum.js), in the footer beside About
    pages["about.html"] = AB.about_page()
    pages["accessibility.html"] = AB.accessibility_page()
    pages["shop.html"] = page("shop.html", "Shop · History of Wales", "The Twelve Ages of Wales ebook, prints of the 3D castles coming soon, and how to support the site on Ko-fi and Patreon.",
                              hero("medieval", f'<a href="index.html">{SITE}</a>', "book", "Shop", "Siop", "The History of Wales Shop", "Siop Hanes Cymru",
                                   "My ebook, The Twelve Ages of Wales, on sale now, and prints of the 3D castles coming soon. Every sale helps keep the rest of the site free.",
                                   "Fy e-lyfr, The Twelve Ages of Wales, ar werth nawr, a phrintiau o’r cestyll 3D yn dod yn fuan. Mae pob gwerthiant yn helpu i gadw gweddill y wefan am ddim.")
                              + SUP.shop_main(PX.card_img), era="medieval", og_type="website")
    PCR.setup()   # picture credits: every picture's maker and licence (src/piccredits.py)
    pages.update(PCR.pages(globals()))   # the picture credits page and one page per letter (site review, 4 Dec 2026)
    pages.update(COURTS.pages())  # more courts in 3D (src/courts.py)
    pages["ride-glyndwr.html"] = RIDE.page()  # Ride with Glyndŵr, 1400 (src/ride.py)
    pages.update(VP.pages())  # plan a day out, and the ready-made days out (src/visitplan.py)
    pages.update(SCH.pages())  # school trails and quizzes (src/schooltrails.py)
    pages.update(TPK.pages())  # teacher packs, one for each age (src/teachpacks.py)
    pages.update(EP.pages())  # a page for every event on the timeline (src/eventpages.py)
    _steps_bad = EP.check_steps()   # Earlier/Later links in date order (evening audit, 14 Dec 2026, I2)
    if _steps_bad:
        raise SystemExit("Event Earlier/Later links out of date order:\n  " + "\n  ".join(_steps_bad[:20]))
    pages.update(TOWNP.pages(pages.keys()))  # a history page for every town and village (src/townpages.py)
    pages.update(RP.pages(pages.keys()))
    for _en, (_pg, _era, _pic) in RP.SECTION_PAGES.items():   # the section pages take the picture of their main page
        PX.PAGE.setdefault(_pg, PX.for_page(_pic) or "g:trea-red-book")
    pages.update(RP.section_pages(pages.keys()))  # one page per Menu heading, opened by the home cards (Ifan, 25 Nov 2026)  # the reference pages: look-it-up desk, A–Z and the rest (src/refpages.py)
    pages.update(BP.pages(pages.keys()))  # a page for every battle (src/battlepages.py)
    pages.update(LIB.pages())  # the old books in full (src/library.py)
    pages = {name: BP.relink(name, text) for name, text in pages.items()}  # links to a battle's card on the list open its own page
    PX.PAGE.setdefault("browse.html", PX.for_page("reference.html") or "g:trea-red-book")
    pages["browse.html"] = BZ.page(search_index(), pages)  # Browse everything, A to Z (src/browse.py)
    import mentions as MEN   # people and places named in a long read link to their pages (outside navigation review, Ifan 28 Nov 2026)
    MEN.setup(search_index(), pages)
    pages = {name: MEN.add(name, text, bi) for name, text in pages.items()}
    MEN.PAGES.clear(); MEN._PAGE_TXT.clear()   # it kept a second copy of every page to the end of the build (memory, 22 Dec 2026)
    pages = {name: FORUM.news_box(name, text) for name, text in pages.items()}  # the latest YesCymru headlines on the Senedd and devolution pages (src/forum.py)
    if RP.MISSING:
        print("Reference pages: links left out because the page does not exist:", ", ".join(sorted(RP.MISSING)))
    pages = {name: IB.add(name, text) for name, text in pages.items()}   # "In Brief" box (src/inbrief.py)
    pages = {name: FQ.add(name, text) for name, text in pages.items()}   # questions and answers (src/faqs.py)
    pages = {name: MENUON.mark(name, text) for name, text in pages.items()}  # the Menu shows which section the reader is in (src/menuon.py)
    shared_files = shared_assets(pages)
    unique_titles_en(pages)
    pages = LOCS.backlinks(pages)  # "More local stories" at the end of each long read on the Local Stories hub
    pages = ARCH.backlinks(pages)  # "Explore all the archives" on the pages the Archives hub links to (src/archives.py)
    import page_pics as PPIC; pages = PPIC.place(pages, lit_fig)   # pictures in the text of long reads, towns, ages, battles... (src/page_pics.py, 25 Dec 2026)
    pages = WP.split(pages, BASE_URL, LANG_BOOT, LANG_TOGGLE, SEO.tidy_title, SEO.tidy_desc)  # English pages and their Welsh twins in cy/
    # the number of pages on the site, in the home page's row of figures (Ifan, 26 Nov 2026): every page a reader can open, English and Cymraeg
    n_pages = sum(1 for n, t in pages.items() if n.endswith(".html") and isinstance(t, str) and n not in ("404.html", "cy/404.html") and "<main" in t and 'name="robots" content="noindex' not in t)   # "<main": not the Google and Yandex check files
    for n in ("index.html", "cy/index.html"):
        if n in pages:
            pages[n] = pages[n].replace("__NPAGES_FMT__", f"{n_pages:,}").replace("__NPAGES__", str(n_pages))
    print(f"Pages on the site: {n_pages:,}")
    pages = {name: IB.ld(name, text) if name.endswith(".html") else text for name, text in pages.items()}   # hidden labels (src/inbrief.py)
    pages = {name: AB.top_byline(name, text) if name.endswith(".html") and isinstance(text, str) else text for name, text in pages.items()}   # By ... · Updated ... at the top (src/about.py)
    pages = {name: unique_ids(name, text) if name.endswith(".html") else text for name, text in pages.items()}   # after the split: each language on its own
    pages = {name: CYR.fix_page(name, text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # Cymraeg and the Cymry (src/cymraeg_rule.py, Ifan 24 Nov 2026)
    pages = {name: REGION.fix_page(name, text) if isinstance(text, str) else text for name, text in pages.items()}   # the Welsh region beside a bare area (src/region_rule.py, Ifan 23 and 30 Nov 2026)
    print(REGION.report())
    pages = {name: PLN.fix_page(name, text) if isinstance(text, str) else text for name, text in pages.items()}   # English place names on English pages (src/placename_rule.py, Ifan 30 Nov 2026)
    if VP.LATE_DAYS:
        print("Ready-made days out still late in winter: " + "; ".join(VP.LATE_DAYS))
    if VP.LATE_ENTRY:
        print("READY-MADE DAYS OUT MISS OPENING HOURS (src/visitplan.py HOURS, AREAS):\n  " + "\n  ".join(VP.LATE_ENTRY))
        sys.exit(1)
    if PLN.report():
        print(PLN.report())
    pages = {name: TC.fix_page(name, text) if isinstance(text, str) else text for name, text in pages.items()}   # every English heading in Title Case (src/titlecase.py, Ifan 24 Nov 2026)
    pages = {name: svg_group_role(text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # a map with links in it is a group, not a picture (audit, 14 Dec 2026)
    pages = {name: CYD.fix_page(name, text, date_cy) if isinstance(text, str) else text for name, text in pages.items()}   # English date labels on Cymraeg pages (src/cy_dates_rule.py, second audit 14 Dec 2026)
    if CYD.report():
        print(CYD.report())
    import cy_labels_rule as CYL   # "At a Glance", "Public domain" and edition notes on Cymraeg pages (whole-site audit, 16 Dec 2026)
    pages = {name: CYL.fix_page(name, text) for name, text in pages.items()}
    print(CYL.report())
    pages = {name: SEO.retidy_descs(text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # the name rules above can make a description longer ("Môn" to "Anglesey"): cut it again to 160 (audit, 14 Dec 2026)
    pages = {name: re.sub(r'href="http://(creativecommons\.org|www\.nationalarchives\.gov\.uk|nationalarchives\.gov\.uk)', r'href="https://\1', text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # licence links straight to https (review, 4 Dec 2026)
    import link_labels as LKL   # two buttons with one name say which page each opens (outside audit, 22 Dec 2026, F063)
    pages = {name: LKL.fix_page(name, text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}
    print(LKL.report())
    pages = {name: CONTENTS.add(name, text) if isinstance(text, str) else text for name, text in pages.items()}   # a contents list on long pages (src/contents.py)
    pages = WP.alt_ids(pages)   # the language switch keeps the section: each page's headings paired with its twin's (src/welshpages.py)
    pages = ALTFILL.fill(pages)   # real alt text on card pictures, curly apostrophes in captions (src/alt_fill.py, review 4 Dec 2026)
    if DUP_IDS:   # made unique after the split; listed so the source can be tidied one day
        print(f"Repeated ids made unique on {len(DUP_IDS)} page(s): " + ", ".join(sorted(DUP_IDS)[:8]) + (" …" if len(DUP_IDS) > 8 else ""))
    import house_names as HN   # north/south Wales, Eryri and Yr Wyddfa in the notes, quotations and hidden labels (outside audit, 22 Dec 2026, F059 and F060)
    HN.fix_notes(CITE.S)
    print(f"Editions: {BL.fix_editions(CITE.S)} sources name the edition of the copy they open (src/booklinks.py)")
    SRCCHK.bad_marks(pages, CITE.S)   # broken source markers, before they become chips (src/source_checks.py)
    pages = {name: CITE.render(text, cy=name.startswith("cy/")) for name, text in pages.items()}  # sources beside the claims
    pages = {name: HN.fix_page(name, text) if isinstance(text, str) else text for name, text in pages.items()}
    print(HN.report())
    pages = {name: CYR.fix_page(name, text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # again for the notes in the sources beside the claims
    pages = WP.cite_en(pages)   # "Cite this page" names the page as its heading now does (src/welshpages.py)
    pages = {name: AB.fix_report_links(name, text) if name.endswith(".html") else text for name, text in pages.items()}   # "Spotted a mistake?" names its own page and language (site check, 26 Nov 2026)
    _cyr_bad = CYR.check(pages)   # never "Cymry (the Cymry (the Welsh))", never the Cymry for the language (site check, 26 Nov 2026)
    if _cyr_bad:
        sys.exit(f"Cymraeg / Cymry wording broken on {len(_cyr_bad)} place(s), fix src/cymraeg_rule.py or the text: " + "; ".join(f"{p}: …{t}…" for p, t in _cyr_bad[:10]))
    if CYR.report():
        print(CYR.report())
    import site_checks as SCHK   # small checks from the outside site checks (src/site_checks.py, 27 Nov 2026)
    _sc_bad = SCHK.stop(pages, _wales_today()) + SCHK.search_missing(pages, {x["u"] for x in search_index()})
    if _sc_bad:
        sys.exit(f"Site checks failed on {len(_sc_bad)} point(s) (src/site_checks.py): " + "; ".join(_sc_bad[:10]))
    _sc_warn = SCHK.warn(pages)
    if _sc_warn:
        print(f"Recordings with a different number of sections from their page ({len(_sc_warn)}; the player plays them whole, re-record only when Ifan says): " + ", ".join(_sc_warn[:8]) + (" …" if len(_sc_warn) > 8 else ""))
    pages = {name: PCR.add(text, cy=name.startswith("cy/")) for name, text in pages.items()}  # credits for card pictures (src/piccredits.py)
    pages = {name: LF.fix(text) if isinstance(text, str) else text for name, text in pages.items()}  # broken outside links mended (src/linkfix.py)
    pages = {name: FQ.ld(name, text) if isinstance(text, str) and name.endswith(".html") else text for name, text in pages.items()}   # FAQPage labels, from the questions and answers as the reader sees them (src/faqs.py)
    FQ.missing()
    IB.check()   # home places and In Brief texts (src/inbrief.py)
    card_jobs = share_cards(pages) if CARDS_ON else {}   # a share picture for every page, in English and Cymraeg
    # the picture-credit rules left the body for site.css on 24 Nov 2026: the old fingerprint still saw them (src/seo.py)
    SEO.OLD_DOC_FIXES[:] = [('<section class="tight pic-cr"><div', f'<section class="tight pic-cr"><style>{PCR.CSS}</style><div')]
    sm, marks = SEO.sitemap(BASE_URL, pages)   # every page, with the date it last changed and its pictures
    today = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
    for name in pages:   # "Last updated" on each page, and dateModified for search engines (src/about.py)
        pages[name] = AB.fill_dates(pages[name], marks.get(name, [None, today])[1])
    broken = check_links(pages)
    if broken:
        print(f"BROKEN LINKS: {len(broken)} link(s) point at pages that do not exist. Fix them (or add the page) and build again:")
        print("\n".join("  " + b for b in sorted(set(broken))[:200]))
        if os.environ.get("ALLOW_BROKEN_LINKS") != "1":
            sys.exit(1)
    files = ROUTES.relocate(pages, BASE_URL)   # every page to its address, like /en/people/rhys-ap-tewdwr (src/routes.py)
    sm = ROUTES.rewrite_text(sm, pages, BASE_URL)
    static = set()
    for root_, _dirs, fs in os.walk(os.path.join(SRC, "static")):
        static |= {os.path.relpath(os.path.join(root_, f), os.path.join(SRC, "static")).replace(os.sep, "/") for f in fs}
    lost = ROUTES.check(files, static | set(shared_files))
    if lost:
        print(f"BROKEN LINKS after the move to the new addresses: {len(lost)}")
        print("\n".join(f"  {f} -> {h}" for f, h in sorted(set(lost))[:200]))
        if os.environ.get("ALLOW_BROKEN_LINKS") != "1":
            sys.exit(1)
    hidden = ROUTES.findable(files)   # every page easy to find: linked from another page, few clicks from home (src/routes.py)
    if hidden:
        print(f"HARD TO FIND: {len(hidden)} page(s). Link each one from its section page, the Menu or a related page, and build again:")
        print("\n".join("  " + h for h in hidden[:200]))
        if os.environ.get("ALLOW_HIDDEN_PAGES") != "1":
            sys.exit(1)
    import flow as FLOW   # pages read like a book: short neighbouring paragraphs become one (src/flow.py, Ifan 29 Dec 2026); after the sitemap, so no page's "Last updated" date moves
    files = {name: FLOW.join(text) if isinstance(text, str) and name.endswith(".html") and FLOW.wanted(name) else text for name, text in files.items()}
    for name, text in files.items():
        write(os.path.join(out, name), text)
    for name, text in shared_files.items():
        write(os.path.join(out, name), text)
    if CARDS_ON:
        n, drawn = make_cards(CARDS_OUT, card_jobs)
        print(f"Share pictures: {n} ({drawn} drawn, {n - drawn} from the cache)")
        make_today(out)
    for f in os.listdir(os.path.join(SRC, "static")):
        sp = os.path.join(SRC, "static", f)
        if f.endswith(".js") and os.path.getsize(sp) < 300_000:   # the site's own scripts, smaller (src/jsmin.py); the 3D bundles are already packed
            write(os.path.join(out, f), JSMIN.minify(read("static", f)))
            continue
        (shutil.copytree if os.path.isdir(sp) else shutil.copy)(sp, os.path.join(out, f))
    # The dragon, gzipped (851 KB -> about 450 KB): Cloudflare sends 3D models as they are, so hero3d.js fetches this
    # copy and unzips it in the browser (tools/dragon3d.src.js). mtime=0 keeps the file the same from build to build.
    import gzip
    with open(os.path.join(SRC, "static", "draig.glb"), "rb") as fh, open(os.path.join(out, "draig.glb.gz"), "wb") as gz:
        gz.write(gzip.compress(fh.read(), 9, mtime=0))
    # Old addresses (/person-x.html, before 16 November 2026) forward to the new ones: rules added under the hand-written
    # lines of src/static/_redirects, which Cloudflare Pages reads (src/routes.py, redirects()).
    fwd = ROUTES.redirects(pages)
    with open(os.path.join(out, "_redirects"), "a", encoding="utf-8") as fh:
        fh.write("\n# Old page addresses (before 16 November 2026) -> new ones. Made by build.py from src/routes.py.\n" + "\n".join(fwd) + "\n")
    # Cloudflare counts every rule after the first one with * or :name as a "dynamic" rule and drops all of them past
    # 100, so exact rules must all come first (15 Dec 2026: two hand-written * rules made it skip 567 lines). An exact
    # rule wins over a pattern wherever it sits, so moving them up changes no answer (src/routes.py, order_redirects()).
    rp = os.path.join(out, "_redirects")
    with open(rp, encoding="utf-8") as fh:
        ordered, n_dyn = ROUTES.order_redirects(fh.read())
    with open(rp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ordered)
    if n_dyn > 100:
        print(f"FORWARDING RULES WRONG: {n_dyn} rules with * or :name in _redirects; Cloudflare drops all past 100.")
        sys.exit(1)
    if TH.OK:
        print(f"Made {TH.write(out)} small card pictures")
    small = SH.report()  # pictures whose only copy is small, shown smaller than their space (src/sharp.py)
    if small:
        print(f"Pictures shown smaller than their space because the only copy is small ({len(small)}; a bigger copy would be better):")
        print("\n".join(small[:40]) + (f"\n  ... and {len(small) - 40} more" if len(small) > 40 else ""))
    print(f"Made {EMP.write(out, otd_rows(), WN.NEWS, card_pic)} pictures for the weekly email")
    write(os.path.join(out, "welsh.js"), welsh_js())
    write(os.path.join(out, "placenames.js"), placenames_js())
    for name, text in quiz_week_files(pages).items():   # the weekly quiz, a file a week
        write(os.path.join(out, name), text)
    write(os.path.join(out, "onthisday.json"), json.dumps(otd_rows(), ensure_ascii=False, separators=(",", ":")))
    write(os.path.join(out, "feed.xml"), ROUTES.rewrite_text(feed_xml(otd_rows()), pages, BASE_URL))
    write(os.path.join(out, "feed-cy.xml"), ROUTES.rewrite_text(feed_xml(otd_rows(), cy=True), pages, BASE_URL))
    write(os.path.join(out, "whatsnew.json"), json.dumps(WN.NEWS, ensure_ascii=False))
    write_search(out, search_index())   # written again once the reading times are known (after RT.fix below)
    write(os.path.join(out, "robots.txt"), SEO.robots(BASE_URL))
    os.makedirs(os.path.join(out, ".well-known"), exist_ok=True)   # where to report a security problem (src/seo.py, security_txt())
    write(os.path.join(out, ".well-known", "security.txt"), SEO.security_txt(BASE_URL, AB.CORRECTIONS_EMAIL))
    import llms as LLMS   # /llms.txt and /llms-full.txt for AI tools (src/llms.py, Ifan 7 Dec 2026)
    for _n, _t in LLMS.make(pages, BASE_URL).items():   # and the same two in Cymraeg under /cy/
        write(os.path.join(out, _n), _t)
        if _n == "llms.txt":   # the home page in Markdown for AI agents that ask for it (SKILLS.md, "Markdown for agents")
            write(os.path.join(out, "index.md"), _t)
    for name, text in SEO.split_sitemap(sm, BASE_URL).items():   # sitemap.xml lists one sitemap per kind of page
        write(os.path.join(out, name), text)
    write(os.path.join(out, SEO.LASTMOD_FILE), json.dumps(marks, separators=(",", ":"), sort_keys=True))
    write(os.path.join(out, SEO.INDEXNOW_KEY + ".txt"), SEO.INDEXNOW_KEY)   # lets Bing know the site is ours (tools/indexnow.py)
    # tools/indexnow.py loads seo and routes on their own, in that order; an import loop there broke every IndexNow send
    # after the publish for a day while the build still worked (4 Dec 2026). Load them the same way in a fresh Python.
    import subprocess
    _ix = subprocess.run([sys.executable, "-c", "import seo, routes"], cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)), "src"),
                         capture_output=True, text=True)
    if _ix.returncode:
        raise SystemExit("tools/indexnow.py could not load src/seo.py and src/routes.py on their own (an import loop?):\n"
                         + _ix.stderr[-1500:])
    # Cloudflare looks at _redirects before files, so no forwarding rule may catch a real file or page.
    served = [os.path.relpath(os.path.join(b, f), out).replace(os.sep, "/") for b, _d, fs in os.walk(out) for f in fs]
    # Every rule in the final _site/_redirects, hand-written ones too (outside redirect audit, 15 Dec 2026), and how full it is.
    with open(rp, encoding="utf-8") as fh:
        all_rules, rule_probs, cap = ROUTES.read_redirects(fh.read())
    print(cap)
    global REDIRECT_CAP
    REDIRECT_CAP = cap
    bad_fwd = rule_probs + ROUTES.check_redirects(all_rules, pages, served)
    if bad_fwd:
        print(f"FORWARDING RULES WRONG: {len(bad_fwd)} problem(s) in _redirects (src/routes.py, redirects()):")
        print("\n".join("  " + b for b in bad_fwd[:100]))
        sys.exit(1)
    print(f"Old addresses forward to new ones: {len(fwd)} rules in _redirects")
    # The page script's router must give every page the same address as the build (audit, 21 Dec 2026: Welsh search
    # results went to /cy/shop, not /cy/siop). src/routes.py, check_shim(); needs node, which every build machine has.
    bad_js = ROUTES.check_shim(pages)
    if bad_js:
        print(f"PAGE SCRIPT ROUTES WRONG: {len(bad_js)} page(s) where links made by scripts would differ (src/routes.py, shim()):")
        print("\n".join("  " + b for b in bad_js[:50]))
        sys.exit(1)
    # No link to a domain that now shows gambling adverts (Ifan, 21 Dec 2026; src/bad_domains.py).
    import bad_domains as BADDOM
    bad_dom = BADDOM.check(out)
    if bad_dom:
        print(f"LINKS TO TAKEN-OVER WEBSITES: {len(bad_dom)} file(s) link to a domain that now shows gambling adverts; "
              "make the source a plain reference (url=None), src/bad_domains.py:")
        print("\n".join("  " + b for b in bad_dom[:50]))
        sys.exit(1)
    # Every picture a page shows must be on the site (1 December 2026: three Tryweryn pictures were listed in
    # src/gallery_photos.py but their files never reached src/static/gallery, so the live page showed broken pictures).
    nopic = missing_pictures(files, set(served))
    if nopic:
        print(f"MISSING PICTURES: {len(nopic)} picture(s) used on pages are not on the site. Add the files (for a gallery id, "
              "the <id>.webp and <id>-s.webp copies in src/static/gallery; see SKILLS.md) and build again:")
        print("\n".join(f"  {u}  (used on {p})" for u, p in sorted(nopic.items())[:100]))
        if os.environ.get("ALLOW_MISSING_PICTURES") != "1":
            sys.exit(1)
    if "--artifact" in sys.argv:
        a = os.path.join(ROOT, "_artifact")
        shutil.rmtree(a, ignore_errors=True)
        write(os.path.join(a, "index.html"), index_fragment)
        for p in pages:
            if p != "index.html" and "/" not in p:
                shutil.copy(os.path.join(out, ROUTES.file_for(p)), os.path.join(a, p))
        for f in os.listdir(os.path.join(SRC, "static")):
            if f.endswith((".png", ".svg", ".js")) and f != "sw.js":
                shutil.copy(os.path.join(SRC, "static", f), os.path.join(a, f))
        shutil.copy(os.path.join(out, "search.json"), os.path.join(a, "search.json"))
        shutil.copy(os.path.join(out, "welsh.js"), os.path.join(a, "welsh.js"))
        shutil.copy(os.path.join(out, "placenames.js"), os.path.join(a, "placenames.js"))
        shutil.copy(os.path.join(out, "onthisday.json"), os.path.join(a, "onthisday.json"))
    # note when anything new first appeared (src/added.json), so the lists can show it first next time too
    AD.track("person", [p[0] for p in D.PEOPLE])
    AD.track("place", [p["id"] for p in D.PLACES])
    AD.track("set", [s[0] for s in SETS.SETS])
    for kind, xs in (("story", F.STORIES), ("legend", F.LEGENDS), ("gallery", GP.GALLERY), ("game", [g[0] for g in GAMES + TOURS])):
        AD.track(kind, [x if isinstance(x, str) else x["id"] for x in xs])
    RP.track_added()
    fresh = AD.save()
    if fresh:
        print(f"New on the site, stamped in src/added.json (commit it): {', '.join(fresh[:12])}{' …' if len(fresh) > 12 else ''}")
    if os.environ.get("FETCHING_PHOTOS") == "1" and PX.MISSING:  # fetch-photos.yml: the new page's picture is what it is fetching
        print("Pages still waiting for their picture (fetching now): " + ", ".join(sorted(set(PX.MISSING))))
    else:
        PX.check_missing()  # every page has a picture of its own, never its age's stock picture (src/pictures.py)
    write_search(out, search_index(), RT.fix(out))  # every "N min" label, in search too, worked out from the page's own article text at 230 words a minute (src/read_time.py)
    SCHK.restamp(out)  # the ?v= of the scripts the build makes, from their finished text (src/site_checks.py)
    SHORT.check(out)  # every content page at least a five-minute read (src/short_reads.py)
    import keep_info as KEEP; keep_save = KEEP.check(out, defer=True)  # no page loses words, poem lines, quotes, references, citations, pictures or credits against src/page_keep.tsv (src/keep_info.py, Ifan 18 Dec 2026)
    FLOW.check(out)  # no new or grown page is written in scraps (src/flow.py, Ifan 29 Dec 2026)
    AUDIT.check(out)  # the 5 Dec 2026 audit's checks: A–Z, What's New order, gallery buttons, Welsh 3D notes, quiz, death years, long reads, Cymraeg pairs (src/audit_checks.py)
    SRCCHK.leftover(out)
    import release_checks as RELC; RELC.check(out)  # release checks: search marks, promoted pages in search, structured data, section/map links, castle years, print (src/release_checks.py, 7 Dec 2026)
    import shared_names as SHN; SHN.check(out)  # new links to a person/place name shared by two pages or places stop until confirmed (src/shared_names.py, Ifan 7 Dec 2026)
    import home_snippet_rule as HSNIP; HSNIP.check(out)  # every word on the EN and CY home pages is data-nosnippet, so Google shows the summary (Ifan, 27 Dec 2026: src/home_snippet_rule.py)
    TCHK.check(out)  # browser titles: none missing, repeated or cut mid-bracket (src/titlecheck.py)
    SCHK.cache_urls(out)   # a changed script always gets a new ?v= (src/site_checks.py, second 30 Nov 2026 review)
    count_files(out)   # Cloudflare's 20,000-file limit: warn early, stop before an upload would fail
    keep_save()   # the saved page counts and approvals are written only now, after every check has passed (Ifan, 22 Dec 2026)
    EP.save_addresses(); FIVE.save_topups(_topups)   # new event addresses and newly woven pages, only after a passing build
    print(f"Built {len(pages)} pages -> {out}")


if __name__ == "__main__":
    main()
