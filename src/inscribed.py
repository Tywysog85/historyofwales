# The early inscribed stones of Wales: a long read and a gallery of every stone (story-inscribed.html).
# Asked for by Ifan, 18 November 2026: "i want a page on The old inscribed stones of Wales are in Latin and Ogham -
# with pictures of every stone".
# The words are in src/inscribed_en.py and src/inscribed_cy.py (paragraph for paragraph). features.py adds STORY,
# cites.py adds CITES, build.py adds REFS and puts the gallery in at '!! gallery' (figs() below, from story_page()).
# The list of stones is src/inscribed_stones.tsv: every Welsh stone in the CISP database (UCL Celtic Inscribed Stones
# Project, read from its recovery mirror on linkedopenogham.github.io because the UCL pages now answer 404), 213 stones,
# with the reading, language, date and where the stone is now as CISP gives them. Pictures: Wikimedia Commons only,
# matched stone by stone on Ifan's PC (Commons is blocked from the cloud) and accepted only when the file's title,
# description or category names that stone; 59 of 213 have one. No picture is drawn or borrowed for the rest: the card
# says so and links to the stone's record. More photos can be added to the tsv as they are found.
# House rules (EDITORIAL.md): ogham is an Irish-derived alphabet used in Britain; the Britons and the Cymry, never
# "Celts" (the CISP project's own name is given as published).

import html as _html
import json
import os
import re
from urllib.parse import quote as _q

from inscribed_en import P as _EN
from inscribed_cy import P as _CY

MIRROR = "https://linkedopenogham.github.io/cisp-recovery/cisp/database/"
COMMONS = "https://commons.wikimedia.org/wiki/"
_LOCAL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "photo_files.json"), encoding="utf-8"))

COUNTIES = [  # north to south; (CISP name, English, Welsh)
    ("Anglesey", "Anglesey (Môn)", "Môn"),
    ("Caernarvonshire", "Caernarfonshire", "Sir Gaernarfon"),
    ("Denbighshire", "Denbighshire", "Sir Ddinbych"),
    ("Flintshire", "Flintshire", "Sir y Fflint"),
    ("Merionethshire", "Merioneth (Meirionnydd)", "Meirionnydd"),
    ("Montgomeryshire", "Montgomeryshire", "Sir Drefaldwyn"),
    ("Cardigan", "Cardiganshire (Ceredigion)", "Ceredigion"),
    ("Pembrokeshire", "Pembrokeshire", "Sir Benfro"),
    ("Carmarthenshire", "Carmarthenshire", "Sir Gaerfyrddin"),
    ("Brecknock", "Brecknockshire (Brycheiniog)", "Brycheiniog"),
    ("Glamorgan", "Glamorgan (Morgannwg)", "Morgannwg"),
]

LANG = {
    "Latin": ("Latin", "Lladin"),
    "Latin (name only)": ("Latin, a name", "Lladin, enw"),
    "Latin+ogham": ("Latin and ogham", "Lladin ac ogam"),
    "ogham": ("ogham", "ogam"),
    "ogham (Irish)": ("ogham", "ogam"),
    "Old Welsh": ("Old Welsh", "Hen Gymraeg"),
    "Latin+Old Welsh": ("Latin and Old Welsh", "Lladin a Hen Gymraeg"),
    "Greek letters": ("Greek letters for the name of Christ", "llythrennau Groeg am enw Crist"),
    "Greek letters+Latin": ("Greek letters and Latin", "llythrennau Groeg a Lladin"),
    "uncertain": ("not certain", "ansicr"),
    "": ("not certain", "ansicr"),
}

# Where the stone is now, in Welsh: whole phrases first, then patterns.
_NOW_CY = {
    "lost": "ar goll", "unknown": "anhysbys",
    "National Museum Cardiff": "Amgueddfa Genedlaethol Caerdydd",
    "Carmarthenshire Museum": "Amgueddfa Sir Gaerfyrddin, Abergwili",
    "Margam Stones Museum": "Amgueddfa Cerrig Margam",
    "Brecknock Museum, Brecon": "Amgueddfa Brycheiniog, Aberhonddu",
    "Swansea Museum": "Amgueddfa Abertawe",
    "Gwynedd Museum, Bangor": "Amgueddfa Gwynedd, Bangor",
    "British Museum, London": "yr Amgueddfa Brydeinig, Llundain",
    "Cyfarthfa Castle Museum, Merthyr Tydfil": "Amgueddfa Castell Cyfarthfa, Merthyr Tudful",
    "Scolton Manor Museum": "Amgueddfa Maenordy Scolton",
    "St Davids Cathedral": "Eglwys Gadeiriol Tyddewi",
    "field gate near Llanol farm, Llanbabo": "giât cae ger fferm Llanol, Llanbabo",
    "field at Bodfeddan, Llanfaelog": "cae ym Modfeddan, Llanfaelog",
    "Nant Crew farmyard, Vaynor": "buarth Nant Crew, y Faenor",
    "roadside, Scethrog (Brecon-Bwlch road)": "ochr y ffordd, Sgethrog (ffordd Aberhonddu i’r Bwlch)",
    "Llanfihangel Cwm Du church (buttress)": "bwtres eglwys Llanfihangel Cwm Du",
    "Cwm Criban, Pontsticill": "Cwm Criban, Pontsticill",
    "beside Sarn Helen, Ystradfellte (Maen Madog)": "ger Sarn Helen, Ystradfellte (Maen Madog)",
    "Wesleyan chapel, Bardsey": "capel y Wesleaid, Ynys Enlli",
    "Eglwys-rhos church, Llandudno": "eglwys Llan-rhos, Llandudno",
    "Ashmolean Museum (shown at Plas Glyn-y-Weddw, Llanbedrog)": "Amgueddfa Ashmolean (i’w gweld ym Mhlas Glyn-y-Weddw, Llanbedrog)",
    "Llystyn-gwyn farmyard": "buarth Llystyn-gwyn",
    "shelter at Penmorfa church": "cysgodfan wrth eglwys Penmorfa",
    "Llanddewi Brefi church wall": "mur eglwys Llanddewi Brefi",
    "garden at Llanllyr House": "gardd Plas Llanllyr",
    "field near Penbryn (Corbalengi stone)": "cae ger Penbryn",
    "garden of High Mead House, Llanybydder": "gardd High Mead, Llanybydder",
    "High Mead House, Llanybydder": "High Mead, Llanybydder",
    "field (Parc y Maen) near Parciau, Henllan Amgoed": "cae Parc y Maen ger Parciau, Henllan Amgoed",
    "farm at Llangernyw": "fferm yn Llangernyw",
    "Pillar of Eliseg, near Valle Crucis": "Piler Eliseg, ger Glyn y Groes",
    "Pentrefoelas Hall": "Plas Pentrefoelas",
    "Cefn Gelligaer moorland": "rhos Cefn Gelli-gaer",
    "Galilee chapel, Llantwit Major church": "capel Galilea, eglwys Llanilltud Fawr",
    "St Roque's Chapel, Merthyr Mawr": "capel Sant Roque, Merthyr Mawr",
    "St Leonard church, Newcastle (Bridgend)": "eglwys Sant Leonard, y Castellnewydd (Pen-y-bont)",
    "Barmouth (Llanaber) church": "eglwys Llanaber, Abermaw",
    "St Cadfan church, Tywyn": "eglwys Sant Cadfan, Tywyn",
    "roadside by Carew Castle": "ochr y ffordd ger Castell Caeriw",
    "stable corner, Llangwarren House": "cornel stabl, Plas Llangwarren",
    "Llandeilo (Pembs) churchyard gate": "giât mynwent Llandeilo (Sir Benfro)",
    "Glandwr Baptist chapel graveyard": "mynwent capel y Bedyddwyr, Glandŵr",
    "field NE of Llangan church": "cae i’r gogledd-ddwyrain o eglwys Llan-gan",
    "St Illtud priory church, Caldey": "eglwys priordy Sant Illtud, Ynys Bŷr",
    "Carnhedryn chapel-of-ease porch": "cyntedd capel anwes Carnhedryn",
    "St Tydfil church, Merthyr Tydfil": "eglwys Santes Tudful, Merthyr Tudful",
    "St Cadoc church, Llancarfan": "eglwys Sant Cadog, Llancarfan",
    "Llangefni old church porch": "cyntedd hen eglwys Llangefni",
    "Llanddewi Aber-arth church porch": "cyntedd eglwys Llanddewi Aber-arth",
}


def now_cy(s):
    if s in _NOW_CY:
        return _NOW_CY[s]
    for end, cy in ((" church porch", "cyntedd eglwys "), (" churchyard", "mynwent "), (" church", "eglwys ")):
        if s.endswith(end):
            return cy + s[: -len(end)]
    return s


def _date(d):
    if not d:
        return ("date not certain", "dyddiad ansicr")
    a, _, b = d.partition("-")
    if not b:
        return (f"about {a}", f"tua {a}")
    return (f"about {a} to {b}", f"tua {a} i {b}")


def reading(r):
    """CISP's reading made easier to read: line breaks as ' / ', faces as ' — ', its editorial marks taken out."""
    r = r.replace("[LHAML/1/2]", "").replace("…", " …")
    r = re.sub(r"(?<=[A-Za-z\]])/(?=[A-Za-z\[])", "", r)  # ligature marks
    r = r.replace("{", "").replace("}", "").replace("~", "")
    r = re.sub(r"\s*\|\|\|?\s*", " — ", r)
    r = re.sub(r"\s*\|\s*", " / ", r)
    r = re.sub(r"(\s*—\s*)+", " — ", r)
    return r.strip(" —/")


def load():
    rows = []
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inscribed_stones.tsv")
    with open(path, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        for line in f:
            if line.strip():
                v = line.rstrip("\n").split("\t")
                rows.append(dict(zip(head, v + [""] * (len(head) - len(v)))))
    for r in rows:
        if r["now"] == "Ashmolean; shown at Plas Glyn-y-Weddw":
            r["now"] = "Ashmolean Museum (shown at Plas Glyn-y-Weddw, Llanbedrog)"
    return rows


STONES = load()
PICTURED = sum(1 for r in STONES if r["commons_file"])


def url(cid):
    return MIRROR + "stone/" + cid.lower().replace("/", "_") + ".html"


def figs(bi, e):
    """'!! gallery': every stone, county by county. Each card: picture (Commons) or a plain note, then the words."""
    out = ['<div class="ins-gallery">',
           '<p class="ins-key">' + bi(f"{len(STONES)} stones · {PICTURED} with a free photograph · tap a name for the stone’s full record",
                                       f"{len(STONES)} o gerrig · {PICTURED} gyda ffotograff rhydd · tapiwch enw i weld cofnod llawn y garreg") + "</p>"]
    for key, en, cy in COUNTIES:
        group = sorted((r for r in STONES if r["county"] == key), key=lambda r: (r["site"], r["cisp_id"]))
        n = sum(1 for r in group if r["commons_file"])
        out.append(f'<h3 class="ins-county" id="ins-{key.lower()}">{bi(en, cy)} <small>{bi(f"{len(group)} stones, {n} pictured", f"{len(group)} o gerrig, {n} â llun")}</small></h3>')
        out.append('<div class="ins-grid">')
        for r in group:
            le, lc = LANG.get(r["language"], LANG[""])
            de, dc = _date(r["date"])
            og = "ogham" in r["language"]
            num = f'ECMW {r["ecmw"]}' if r["ecmw"] else "CISP " + r["cisp_id"]
            if r["commons_file"]:
                f = r["commons_file"]
                w = min(500, int(r["width"] or 500))
                loc = _LOCAL.get(f) or _LOCAL.get(f.replace(" ", "_")) or _LOCAL.get(f.replace("_", " "))
                # our own copy (src/photo_files.json, tools/fetch_photos.py): no pictures loaded from Wikimedia (fourth site check)
                src = f"photos/{loc[0]}-s.webp" if loc else f"{COMMONS}Special:FilePath/{_q(f, safe='')}?width={w}"
                note = r["match_note"]
                kind = ("", "")
                if "illustration" in note or "drawing" in note or "engraving" in note:
                    kind = (" (an old drawing of the stone)", " (hen ddarlun o’r garreg)")
                elif "both" in note or "group" in note or "row of" in note:
                    kind = (" (with the stones beside it)", " (gyda’r cerrig wrth ei hymyl)")
                pic = (f'<img src="{e(src)}" alt="{e("The " + r["site"] + " stone" + "‖" + "Carreg " + r["site"])}" loading="lazy" decoding="async" referrerpolicy="no-referrer"'
                       f' width="{e(r["width"] or "500")}" height="{e(r["height"] or "500")}">'
                       f'<span class="ins-credit">{bi("Picture", "Llun")}{bi(kind[0], kind[1])}: {e(r["author"])}, '
                       f'<a href="{e(r["licence_url"])}" target="_blank" rel="noopener license">{e(r["licence"])}</a>, '
                       f'<a href="{COMMONS}File:{_q(f, safe="")}" target="_blank" rel="noopener">Wikimedia Commons</a></span>')
            else:
                lost = r["now"] == "lost"
                pic = ('<span class="ins-nopic">' + (bi("This stone is lost. Its words are known from old records.", "Collwyd y garreg hon. Gwyddom ei geiriau o hen gofnodion.") if lost else
                       bi("No free photograph of this stone yet. Its record has the details.", "Dim ffotograff rhydd o’r garreg hon eto. Mae’r manylion yn ei chofnod.")) + "</span>")
            out.append(
                f'<div class="ins-stone{" ins-ogham" if og else ""}"><div class="ins-pic">{pic}</div>'
                f'<h4><a href="{e(url(r["cisp_id"]))}" target="_blank" rel="noopener">{e(r["site"])}</a> <span class="ins-num">{e(num)}</span></h4>'
                f'<p class="ins-read" lang="la">{e(reading(r["reading"]) or "—")}</p>'
                f'<p class="ins-meta">{bi(le, lc)}{" · <b>" + bi("ogham", "ogam") + "</b>" if og and "Latin" in r["language"] else ""} · {bi(de, dc)}</p>'
                f'<p class="ins-now">{bi("Now: ", "Heddiw: ")}{bi(e(r["now"]), e(now_cy(r["now"])))}</p></div>')
        out.append("</div>")
    out.append("</div>")
    return "\n".join(out)


def _f(file, by, lic, licu, en, cy, w, h):
    return (file, by, lic, licu, en, cy, w, h)


FIGS = {
    "top": _f("Catamanus Stone, in Llangadwaladr church. November 2018.jpg", "Richard Keatinge", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0",
              "The stone of King Cadfan, CATAMANUS REX SAPIENTISIMUS, in the church at Llangadwaladr, Môn",
              "Carreg y Brenin Cadfan, CATAMANUS REX SAPIENTISIMUS, yn yr eglwys yn Llangadwaladr, Môn", 4032, 1960),
}

STORY = dict(id="inscribed", era="saints", art="dolmen", mins=14,
  people=["cadfan", "edward-lhuyd", "illtud", "samson", "gildas", "dewi-sant"],
  places=["nanhyfer", "carewcross", "llanilltud", "margam", "eliseg", "llanddewibrefi"],
  events=["The Déisi in Dyfed", "The Tywyn stone"],
  links=[("story-stones.html", "The standing stones of Wales: meini hirion, ogham stones and great crosses", "Meini hirion Cymru: y meini hirion, y cerrig ogam a’r croesau mawr"),
         ("story-christianity.html", "The coming of Christianity to Britain", "Dyfodiad Cristnogaeth i Brydain"),
         ("story-learning.html", "Llanilltud Fawr and the first schools of Britain", "Llanilltud Fawr ac ysgolion cyntaf Prydain"),
         ("place-eliseg.html", "The Pillar of Eliseg", "Piler Eliseg"),
         ("place-carewcross.html", "The Carew Cross", "Croes Caeriw"),
         ("person-edward-lhuyd.html", "Edward Lhuyd, who copied the stones", "Edward Lhuyd, a gopïodd y cerrig")],
  en="The inscribed stones of Wales: every stone in Latin and ogham",
  cy="Cerrig arysgrifenedig Cymru: pob carreg mewn Lladin ac ogam",
  sumEn=f"The oldest writing made in Wales after the Romans: about two hundred stones of the age of the saints, carved in Latin, in ogham and at last in Welsh, for kings, priests, a doctor and a girl of thirteen. Their story, and a gallery of all {len(STONES)} stones, county by county, with what each one says and where it is today.",
  sumCy=f"Yr ysgrifen hynaf a wnaed yng Nghymru wedi’r Rhufeiniaid: tua dau gant o gerrig oes y saint, wedi’u cerfio mewn Lladin, mewn ogam ac o’r diwedd yn Gymraeg, i frenhinoedd, offeiriaid, meddyg a merch dair ar ddeg oed. Eu hanes, ac oriel o bob un o’r {len(STONES)} carreg, sir wrth sir, gyda’r hyn a ddywed pob un a lle mae hi heddiw.",
  figs=FIGS, pEn=_EN, pCy=_CY)

_O, _B, _W = "p", "b", "w"
REFS = {
 "inscribed": dict(dwb=["edward-lhuyd"], items=[
   (_B, "V. E. Nash-Williams", "The Early Christian Monuments of Wales", "University of Wales Press, 1950",
    "The first full catalogue: every early inscribed stone and carved cross in Wales, numbered (the ECMW numbers in the gallery).",
    "Y catalog llawn cyntaf: pob carreg arysgrifenedig gynnar a chroes gerfiedig yng Nghymru, wedi’u rhifo (rhifau ECMW yr oriel)."),
   (_B, "Mark Redknap and John M. Lewis", "A Corpus of Early Medieval Inscribed Stones and Stone Sculpture in Wales, volume I: South-East Wales and the English Border", "University of Wales Press, 2007",
    "Glamorgan, Gwent and Brycheiniog.", "Morgannwg, Gwent a Brycheiniog."),
   (_B, "Nancy Edwards", "A Corpus of Early Medieval Inscribed Stones and Stone Sculpture in Wales, volume II: South-West Wales", "University of Wales Press, 2007",
    "Dyfed and Ceredigion, with most of the ogham stones.", "Dyfed a Cheredigion, gyda’r rhan fwyaf o’r cerrig ogam."),
   (_B, "Nancy Edwards", "A Corpus of Early Medieval Inscribed Stones and Stone Sculpture in Wales, volume III: North Wales", "University of Wales Press, 2013",
    "Gwynedd, Powys and the north-east.", "Gwynedd, Powys a’r gogledd-ddwyrain."),
   (_O, "J. O. Westwood", "Lapidarium Walliae: the Early Inscribed and Sculptured Stones of Wales", "Oxford, 1876 to 1879",
    "The nineteenth-century book of drawings of the stones.", "Llyfr darluniau’r cerrig o’r bedwaredd ganrif ar bymtheg."),
   (_W, "University College London", "CISP: Celtic Inscribed Stones Project database (recovered copy)", "online database",
    "A record for every early inscribed stone, with readings by each scholar, dates and history; the list behind the gallery.",
    "Cofnod i bob carreg arysgrifenedig gynnar, gyda darlleniadau pob ysgolhaig, dyddiadau a hanes; y rhestr y tu ôl i’r oriel.", MIRROR),
   (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Coflein", "online database",
    "The national record of the historic places of Wales, with a page for most inscribed stones.",
    "Cofnod cenedlaethol lleoedd hanesyddol Cymru, gyda thudalen i’r rhan fwyaf o’r cerrig arysgrifenedig.", "https://coflein.gov.uk/"),
 ]),
}


def _cisp(key, en, cy, cid, note_en, note_cy):
    return key, dict(short=(f"CISP: {en}", f"CISP: {cy}"), t=f"CISP database of early inscribed stones: {cid}",
                     by=("University College London (recovered copy)", "Coleg Prifysgol Llundain (copi wedi’i adfer)"), note=(note_en, note_cy),
                     url=url(cid), lang="en")


CITES = dict([
    ("in-cisp", dict(short=("CISP database", "Cronfa ddata CISP"), t="CISP: Celtic Inscribed Stones Project database",
        by=("University College London; recovered copy on linkedopenogham.github.io", "Coleg Prifysgol Llundain; copi wedi’i adfer ar linkedopenogham.github.io"),
        note=("A record for every early inscribed stone of Britain and Ireland; 213 of them in Wales, county by county, with their readings and dates.",
              "Cofnod i bob carreg arysgrifenedig gynnar ym Mhrydain ac Iwerddon; 213 ohonynt yng Nghymru, sir wrth sir, gyda’u darlleniadau a’u dyddiadau."),
        url=MIRROR, lang="en")),
    ("in-nash", dict(short=("Nash-Williams, 1950", "Nash-Williams, 1950"), t="The Early Christian Monuments of Wales",
        by=("V. E. Nash-Williams, University of Wales Press, Cardiff, 1950", "V. E. Nash-Williams, Gwasg Prifysgol Cymru, Caerdydd, 1950"),
        note=("The first full catalogue of the stones, sorted into inscribed stones of the fifth to seventh centuries, cross-carved stones, and the later carved crosses; on the formulas and the change from vertical to horizontal lines.",
              "Y catalog llawn cyntaf o’r cerrig, wedi’u didoli’n gerrig arysgrifenedig o’r bumed i’r seithfed ganrif, cerrig â chroesau, a’r croesau cerfiedig diweddarach; am y fformiwlâu a’r newid o linellau fertigol i rai llorweddol."),
        url=None, lang="en")),
    _cisp("in-catamanus", "the Catamanus stone", "carreg Catamanus", "LGADW/1",
          "CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, in Llangadwaladr church, Môn; dated about 625.",
          "CATAMANUS REX SAPIENTISIMUS OPINATISIMUS OMNIUM REGUM, yn eglwys Llangadwaladr, Môn; tua 625."),
    _cisp("in-rosteece", "the Rustece stone", "carreg Rustece", "LNFYL/1",
          "HIC [IN] TUMULO IACIT R[.]STAECE FILIA PATERNINI ANI XIII IN PA[CE], in Llanerfyl church.",
          "HIC [IN] TUMULO IACIT R[.]STAECE FILIA PATERNINI ANI XIII IN PA[CE], yn eglwys Llanerfyl."),
])
