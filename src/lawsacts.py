# Law and union: from the Law of Hywel to the Laws in Wales Acts of 1535 and 1542: the long read
# (story-laws-in-wales-acts.html, at /en/long-reads/laws-in-wales-acts and /cy/erthyglau/y-deddfau-uno: CY_NAMES in
# src/routes.py), with its pictures, its before-and-after map (the Principality and the March about 1500, the thirteen
# shires after 1542), its sources and its reading list. Ifan's two drafts (written with another AI tool) of 19 November
# 2026, "The Tudor Settlement: the Laws in Wales Acts (1535 & 1542)" and "Law, Conquest and Union: from Cyfraith Hywel to
# the Tudor Acts", made into one long read. The site already had the event pages "The Laws in Wales Acts", "The Court of
# Great Sessions", "Statute of Rhuddlan", the big page on the Laws of Hywel Dda (laws.html) and the long read on Hywel
# (story-hywel.html): they are linked, not repeated.
#
# Checked against the sources, 19 November 2026, and corrected where the record differs (Ifan was told each one):
#  - Dates: 27 Hen. VIII c. 26 had the royal assent on 14 April 1536 (last day of the Reformation Parliament; Ifan chose 16 Dec 2026 to give the true assent date) (its short title in law is the Laws in Wales Act
#    1535, the law year beginning on 25 March); 34 & 35 Hen. VIII c. 26 was passed in the session that met in January
#    1542 (short title: the Laws in Wales Act 1542). Both ways are given.
#  - "Over 130 Marcher lordships": no source outside Wikipedia-type pages gives a count that could be checked, so the page
#    says "dozens of lordships" and gives Bowen's figures for those added to the old shires (Glamorgan 9, Pembroke 12,
#    Cardigan 3, Merioneth 1).
#  - Members of Parliament: not "24 (later 27)". The 1535 Act gave one knight to each shire and one burgess to each shire
#    town except Merioneth's, with two knights and one burgess for Monmouthshire (Bowen), 26 in all; with Haverfordwest
#    (which gained its member soon after; the sources differ on 1543 or 1545, so no year is given) there were 27, the
#    number in the Commons from 1542 (WJEC) until 1832 (Bowen).
#  - "Section 20": the clause is quoted from the Act's own words; its number differs between editions, so the page calls
#    it the language clause and gives no section number. The draft's quotation was paraphrased in places.
#  - "Acts of Union" first used by O. M. Edwards in 1901: found only on Wikipedia and pages copied from it, so it is not
#    said; the page says the name came much later and that in law they are the Laws in Wales Acts (Oxford Reference).
#  - Rowland Lee: appointed in 1534 (right). He was not a Welshman (DWB); the page says he protested against making all of
#    Wales shire-ground with justices of the peace (DWB), and leaves out the "ruthless" framing.
#  - Repeal: the rest of the 1535 Act was repealed on 21 December 1993 by the Welsh Language Act 1993 (legislation.gov.uk).
#    The 1542 Act was repealed by the same Act except one section, which went in 1995 by the Sale of Goods (Amendment) Act
#    1994, not by the Statute Law (Repeals) Act 1995; the page gives only the 1993 date.
#  - The 1542 Act did not make "twelve shires (treating Monmouthshire separately)" by itself: it confirmed twelve (eight
#    old, four new under the 1535 Act) with Monmouthshire, made in 1535, as the thirteenth on the Oxford circuit.
#  - Statute of Rhuddlan: Bowen dates it the Sunday in Mid-Lent 1284; "3 March" is the day some give for its coming into
#    force, so the table says March 1284. It was the
#    king's ordinance, not an Act of Parliament. Welsh law of land and personal actions was kept (Bowen).
#  - Hywel Dda: his penny, by the moneyer Gillys, was "probably" struck at Chester (the British Museum and the site's
#    coins long read); the draft's "c. 880" birth year is not given. Lawbook dates as in Wade-Evans (Peniarth 28 and 29,
#    thirteenth century).
#  - "Tudor policy linguicidal", "colonial annexation", "Henry's fear of Catholic invasion": the draft's debate table and
#    the "disputed interpretations" are not used: the long read tells what happened. Nothing negative about the Welsh
#    gentry ("anglicised their speech" is left out); Sir John Price is told with pride.
#  - The draft's "Monmouthshire annexed to England" myth: the page tells it straight (Welsh lordships, English assize
#    circuit, "Wales and Monmouthshire", settled by the Local Government Act 1972).
#  - Pictures: the draft asked for a before-and-after map; it is drawn from the site's own county outlines (src/geo), as on
#    the Kingdoms map (src/kingdoms.py). Borders are approximate. Ludlow's pin is not added: the map pins are for Wales.
#  - No audio until every page is a five-minute read (Ifan, 19 November 2026).
# Sources: the cloud could not open legislation.gov.uk, biography.wales or historyofparliamentonline.org, so they were
# read through web search (EDITORIAL.md allows this); the site's own chips (g26-*, g05-*, g83-*, pt-*, tu-*) were checked
# earlier.

import json
import os
import re

from lawsacts_en import P as _EN
from lawsacts_cy import P as _CY
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "map16": _f("Wales 16C Map.png", "XrysD", _SA4,
                "Wales in the sixteenth century, with the thirteen shires made under the Laws in Wales Acts",
                "Cymru yn yr unfed ganrif ar bymtheg, gyda’r tair sir ar ddeg a wnaed dan Ddeddfau Cyfreithiau yng Nghymru", 942, 1000),
    "judge": _f("Laws of Hywel Dda (f.4.r) Judge & Hawker.jpg", "Unknown scribe, National Library of Wales (Peniarth MS 28)", _CC0,
                "The judge of the court and the falconer, two of the officers of the king’s court drawn in Peniarth 28, the Latin lawbook of the thirteenth century",
                "Ynad y llys a’r hebogydd, dau o swyddogion llys y brenin a dynnwyd yn Peniarth 28, llyfr cyfraith Lladin y drydedd ganrif ar ddeg", 777, 900),
    "statute": _f("Statute of Rhuddlan.jpg", "Unknown medieval scribe", _CC0,
                  "A medieval copy of the Statute of Wales, issued at Rhuddlan in 1284",
                  "Copi canoloesol o Statud Cymru, a gyhoeddwyd yn Rhuddlan yn 1284", 721, 1000),
    "penmynydd": _f("Plas Penmynydd, Mon, previous seat of the Tudor dynasty (1501978).jpg", "Geoff Charles, National Library of Wales", _SA4,
                    "Plas Penmynydd on Môn, the old home of the Tudors, the family of Owain Tudur, Harri Tudur and Henry VIII",
                    "Plas Penmynydd ym Môn, hen gartref y Tuduriaid, teulu Owain Tudur, Harri Tudur a Harri VIII", 1280, 981),
    "ludlow": _f("Ludlow Castle from Whitcliffe, 2011.jpg", "Ian Capper", _SA2,
                 "Ludlow Castle, where the Council in the Marches of Wales sat",
                 "Castell Llwydlo, lle’r eisteddai Cyngor Cymru a’r Gororau", 640, 425),
    "beaumaris": _f("Beaumaris Courthouse.jpg", "Necrothesp", _SA3,
                    "The old courthouse at Beaumaris, where the Great Sessions sat for Anglesey",
                    "Hen lys Biwmares, lle’r eisteddai’r Sesiwn Fawr dros Fôn", 1280, 960),
    "yny": _f("Yny Lhyvyr hwnn title page.jpg", "Sir John Price", _CC0,
              "The title page of Yny lhyvyr hwnn, 1546, by Sir John Price of Brecon, the first book printed in Welsh",
              "Wynebddalen Yny lhyvyr hwnn, 1546, gan Syr John Prys o Aberhonddu, y llyfr cyntaf a argraffwyd yn Gymraeg", 644, 1000),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Wales in the sixteenth century.
TOP = FIGS["map16"][0]
TOP_CREDIT = FIGS["map16"][1:6]


# ---------------------------------------------------------------- the before-and-after map ('!! maps')
# Each block is a modern council area (src/geo/la.json), with Powys and Gwynedd cut into their historic shires along the
# real old borders (src/geo/shires.json), as on the Kingdoms map (src/kingdoms.py). Borders are approximate.
AN, CAE, MEI, CON, DEN, FLI, WRE = "Isle of Anglesey", "Caernarfonshire", "Meirionnydd", "Conwy", "Denbighshire", "Flintshire", "Wrexham"
MON, RAD, BRE, CER, PEM, CAR, SWA = "Montgomeryshire", "Radnorshire", "Brecknockshire", "Ceredigion", "Pembrokeshire", "Carmarthenshire", "Swansea"
GLAM = ["Neath Port Talbot", "Bridgend", "Vale of Glamorgan", "Cardiff", "Rhondda Cynon Taf", "Merthyr Tydfil", "Caerphilly"]
GWENT = ["Blaenau Gwent", "Torfaen", "Monmouthshire", "Newport"]
BEFORE = [("#62a8d8", "The Principality: the Crown shires of 1284", "Y Dywysogaeth: siroedd y Goron, 1284", [AN, CAE, CON, MEI, FLI, CER, CAR]),
          ("#8a8f9c", "The March: the lordships of the Marcher lords", "Y Mers: arglwyddiaethau arglwyddi’r Mers", [DEN, WRE, MON, RAD, BRE, PEM, SWA] + GLAM + GWENT)]
AFTER = [("Anglesey", "Môn", "#e2453d", [AN]), ("Caernarfon", "Caernarfon", "#d39a62", [CAE, CON]), ("Merioneth", "Meirionnydd", "#7cc495", [MEI]),
         ("Denbigh", "Dinbych", "#93a0e0", [DEN, WRE]), ("Flint", "Fflint", "#c38fd6", [FLI]), ("Montgomery", "Trefaldwyn", "#e8c65a", [MON]),
         ("Radnor", "Maesyfed", "#62c6c4", [RAD]), ("Brecknock", "Brycheiniog", "#e58fb4", [BRE]), ("Cardigan", "Aberteifi", "#e2453d", [CER]),
         ("Pembroke", "Penfro", "#93a0e0", [PEM]), ("Carmarthen", "Caerfyrddin", "#d39a62", [CAR]), ("Glamorgan", "Morgannwg", "#7cc495", [SWA] + GLAM),
         ("Monmouth", "Mynwy", "#c38fd6", GWENT)]
NEW5 = {"Monmouth", "Brecknock", "Radnor", "Montgomery", "Denbigh"}  # the five shires made from the March in 1535
# label positions nudged by hand where the middle of a shire is crowded
NUDGE = {"Flint": (14, -6), "Anglesey": (0, -4), "Caernarfon": (0, 4), "Denbigh": (4, 0), "Glamorgan": (-6, 6), "Monmouth": (2, 2)}


def _blocks():
    here = os.path.dirname(os.path.abspath(__file__))
    la = json.load(open(os.path.join(here, "geo", "la.json"), encoding="utf-8"))
    la.pop("Powys", None), la.pop("Gwynedd", None)
    la.update(json.load(open(os.path.join(here, "geo", "shires.json"), encoding="utf-8")))
    return la


def _pts(d):
    return [(float(a), float(b)) for a, b in re.findall(r"(-?[\d.]+) (-?[\d.]+)", d)]


def _mid(ds):
    """The middle of a group of blocks, by area (each outline weighted by its own size, whichever way it is drawn)."""
    A = cx = cy = 0.0
    for d in ds:
        for ring in re.split(r"(?=M)", d):
            p = _pts(ring)
            a = x = y = 0.0
            for i in range(len(p)):
                x0, y0 = p[i - 1]
                x1, y1 = p[i]
                c = x0 * y1 - x1 * y0
                a += c
                x += (x0 + x1) * c
                y += (y0 + y1) * c
            if a:
                w = abs(a)
                A += w
                cx += x / (3 * a) * w
                cy += y / (3 * a) * w
    return (cx / A, cy / A) if A else (0, 0)


def _svg(groups, labels, aria, e):
    la = _blocks()
    xs, ys = [], []
    for d in la.values():
        for x, y in _pts(d):
            xs.append(x); ys.append(y)
    x0, y0, x1, y1 = min(xs) - 8, min(ys) - 8, max(xs) + 8, max(ys) + 8
    body = ""
    for colour, names in groups:
        body += "".join(f'<path d="{la[n]}" fill="{colour}" stroke="{colour}"/>' for n in names)
    txt = ""
    for en, cy, names, bold in labels:
        x, y = _mid([la[n] for n in names])
        dx, dy = NUDGE.get(en, (0, 0))
        cls = "lwm-l b" if bold else "lwm-l"
        txt += (f'<text class="{cls} l-en" x="{x + dx:.0f}" y="{y + dy:.0f}">{e(en)}</text>'
                f'<text class="{cls} l-cy" x="{x + dx:.0f}" y="{y + dy:.0f}">{e(cy)}</text>')
    return (f'<svg class="lwm-svg" viewBox="{x0:.0f} {y0:.0f} {x1 - x0:.0f} {y1 - y0:.0f}" role="img" aria-label="{e(aria)}">'
            f'<g class="lwm-land">{body}</g>{txt}</svg>')


def maps(bi, e):
    """'!! maps': Wales about 1500 (the Principality and the March) beside Wales after 1542 (the thirteen shires)."""
    before = _svg([(c, n) for c, _, _, n in BEFORE],
                  [("Principality", "Tywysogaeth", [AN, CAE, MEI], True), ("Principality", "Tywysogaeth", [CER, CAR], True),
                   ("March", "Mers", [RAD, BRE], True), ("March", "Mers", GLAM, True)],
                  "Wales about 1500: the Principality in the north and west, the lordships of the March along the border and in the south‖Cymru tua 1500: y Dywysogaeth yn y gogledd a’r gorllewin, arglwyddiaethau’r Mers ar hyd y ffin ac yn y de", e)
    after = _svg([(c, n) for _, _, c, n in AFTER],
                 [(en, cy, n[:1] if en == "Caernarfon" else n, en in NEW5) for en, cy, _, n in AFTER],
                 "Wales after 1542: the thirteen shires, with the five new shires made from the March in 1535 in bold‖Cymru wedi 1542: y tair sir ar ddeg, a’r pum sir newydd a wnaed o’r Mers yn 1535 mewn print trwm", e)
    key = "".join(f'<li><i style="background:{c}"></i>{bi(en, cy)}</li>' for c, en, cy, _ in BEFORE)
    return (f'<figure class="lr-fig lwm">'
            f'<div class="lwm-two"><div><p class="lwm-h">{bi("About 1500", "Tua 1500")}</p>{before}<ul class="lwm-key">{key}</ul></div>'
            f'<div><p class="lwm-h">{bi("After 1542", "Wedi 1542")}</p>{after}<p class="lwm-k2">{bi("In bold: the five new shires of 1535", "Mewn print trwm: pum sir newydd 1535")}</p></div></div>'
            f'<figcaption>{bi("Before and after the Acts. Left: the Principality, the Crown shires of 1284, and the March, the lordships along the border and across the south. Right: the thirteen shires of Wales after 1542, which lasted until 1974. Borders are drawn from today’s council areas and the old shire lines, so they are approximate.", "Cyn ac wedi’r Deddfau. Ar y chwith: y Dywysogaeth, siroedd y Goron 1284, a’r Mers, yr arglwyddiaethau ar hyd y ffin ac ar draws y de. Ar y dde: tair sir ar ddeg Cymru wedi 1542, a barhaodd hyd 1974. Tynnwyd y ffiniau o ardaloedd cynghorau heddiw a hen linellau’r siroedd, felly bras ydynt.")} · {bi("Map: History of Wales", "Map: Hanes Cymru")}</figcaption></figure>')


CSS = (".lwm-two { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem }"
       ".lwm-svg { width: 100%; height: auto; display: block; background: #0d1621; border-radius: 10px }"
       ".lwm-land path { stroke-width: 1.2; stroke-linejoin: round }"
       ".lwm-l { font: 600 13px/1 var(--sans, system-ui), sans-serif; fill: #fff; text-anchor: middle; dominant-baseline: middle; paint-order: stroke; stroke: rgba(0,0,0,.55); stroke-width: 3px }"
       ".lwm-l.b { font-weight: 800; font-size: 14px }"
       
       ".lwm-h { margin: 0 0 .4rem; font-weight: 700 }"
       ".lwm-key { list-style: none; padding: 0; margin: .5rem 0 0; font-size: .9rem }"
       ".lwm-key li { display: flex; gap: .45rem; align-items: center; margin: .2rem 0 }"
       ".lwm-key i { width: .9rem; height: .9rem; border-radius: 3px; flex: none }"
       ".lwm-k2 { margin: .5rem 0 0; font-size: .9rem }"
       "@media (max-width: 560px) { .lwm-two { grid-template-columns: 1fr } }")


STORY = dict(id="laws-in-wales-acts", era="tudor", art="book", mins=11, figs=FIGS,
  people=["hywel-dda", "llywelyn-ap-gruffudd", "harri-tudur", "john-price", "william-salesbury", "william-morgan"],
  places=["hendygwyn", "rhuddlan", "penmynydd", "library", "beaumaris"],
  events=["Hywel rules most of Wales", "Statute of Rhuddlan", "Victory at Bosworth", "The Laws in Wales Acts", "The Court of Great Sessions",
          "The first Welsh book", "An Act for the Bible in Welsh", "The Welsh Bible", "Welsh Language Act", "Welsh Language Act 1993"],
  links=[("laws.html#after-1284", "The Laws of Hywel Dda: the big page", "Cyfreithiau Hywel Dda: y dudalen fawr"),
         ("story-hywel.html", "Hywel Dda and the laws of Wales", "Hywel Dda a chyfraith Cymru"),
         ("event-the-laws-in-wales-acts.html", "The Laws in Wales Acts, 1535 and 1542", "Y Deddfau Uno, 1535 a 1542"),
         ("event-the-court-of-great-sessions.html", "The Court of Great Sessions", "Llys y Sesiwn Fawr"),
         ("event-statute-of-rhuddlan.html", "The Statute of Rhuddlan, 1284", "Statud Rhuddlan, 1284"),
         ("event-victory-at-bosworth.html", "Victory at Bosworth, 1485", "Buddugoliaeth Bosworth, 1485"),
         ("event-the-welsh-bible.html", "William Morgan’s Welsh Bible, 1588", "Beibl Cymraeg William Morgan, 1588"),
         ("event-welsh-language-act-1993.html", "The Welsh Language Act 1993", "Deddf yr Iaith Gymraeg 1993"),
         ("person-john-price.html", "Sir John Price of Brecon", "Syr John Prys o Aberhonddu")],
  en="Law and union: from the Law of Hywel to the Laws in Wales Acts of 1535 and 1542",
  cy="Cyfraith ac uno: o Gyfraith Hywel i Ddeddfau Cyfreithiau yng Nghymru 1535 a 1542",
  sumEn="Six hundred years of Cyfraith Hywel, the law the Cymry made for themselves, and the two Acts under Henry VIII that swept it away and shut Cymraeg out of the courts, while drawing the thirteen shires and giving Wales its members of Parliament and its own Great Sessions. The Cymry kept their language, and Parliament itself ordered the Bible in Cymraeg.",
  sumCy="Chwe chan mlynedd o Gyfraith Hywel, y gyfraith a wnaeth y Cymry iddynt eu hunain, a’r ddwy Ddeddf dan Harri VIII a’i hysgubodd ymaith ac a gaeodd y Gymraeg allan o’r llysoedd, gan lunio’r tair sir ar ddeg a rhoi i Gymru ei haelodau seneddol a’i Sesiwn Fawr ei hun. Cadwodd y Cymry eu hiaith, a gorchmynnodd y Senedd ei hun y Beibl yn Gymraeg.",
  pEn=_EN, pCy=_CY)


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("lw-dwb-lee", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "LEE (LEGH), ROWLAND (died 1543), bishop of Coventry and Lichfield",
         "William Llewelyn Davies, Dictionary of Welsh Biography (National Library of Wales)", "William Llewelyn Davies, Y Bywgraffiadur Cymreig (Llyfrgell Genedlaethol Cymru)",
         "Lee was not a Welshman, both his parents coming from the north of England, but he is included for his work as president of the Council at Ludlow; he was appointed bishop of Coventry and Lichfield and president of the Council in the Marches in 1534; he protested against the statute of 1535 which made the whole of Wales shire-ground and gave it justices of the peace and gaol delivery as in England; he died in 1543.",
         "Nid Cymro oedd Lee, gan fod ei rieni ill dau o ogledd Lloegr, ond fe’i cynhwysir am ei waith yn llywydd y Cyngor yn Llwydlo; fe’i penodwyd yn esgob Coventry a Lichfield ac yn llywydd Cyngor y Gororau yn 1534; protestiodd yn erbyn statud 1535 a wnaeth Gymru gyfan yn dir siroedd ac a roddodd iddi ynadon heddwch a sesiynau carchar fel yn Lloegr; bu farw yn 1543.",
         url="https://biography.wales/article/s-LEE0-ROW-1543"),
    _src("lw-oxref-union", "Oxford Reference", "Oxford Reference", "Union, Act of (Wales)", "Oxford Reference (Oxford University Press)", "Oxford Reference (Gwasg Prifysgol Rhydychen)",
         "Two Acts of Parliament, of 1535 and 1542/3, by which Wales was declared ‘incorporated, united and annexed’ to the English realm; the second Act added further details.",
         "Dwy Ddeddf Seneddol, 1535 a 1542/3, y datganwyd drwyddynt fod Cymru wedi ei ‘hymgorffori, ei huno a’i chysylltu’ â theyrnas Lloegr; ychwanegodd yr ail Ddeddf ragor o fanylion.",
         url="https://www.oxfordreference.com/display/10.1093/oi/authority.20110803110707792"),
    _src("lw-wjec-acts", "WJEC", "CBAC", "The Acts of Union 1535 and 1542 (teaching resource 1.3.5)", "WJEC / CBAC, Wales history resources", "CBAC, adnoddau hanes Cymru",
         "A resource for schools on the Acts: Wales given shires, justices of the peace and members of Parliament; in 1542, 27 people from Wales were elected to the House of Commons, most elections being uncontested.",
         "Adnodd i ysgolion am y Deddfau: rhoi siroedd, ynadon heddwch ac aelodau seneddol i Gymru; yn 1542 etholwyd 27 o bobl o Gymru i Dŷ’r Cyffredin, a’r rhan fwyaf o’r etholiadau heb gystadleuaeth.",
         url="https://resource.download.wjec.co.uk/vtc/2023-24/mfw/mfw23-24_8-28/pdf/en/1.3.5-the-acts-of-union-1536-and-1543.pdf"),
])


# ---------------------------------------------------------------- reading list
REFS = {
 "laws-in-wales-acts": dict(dwb=["harri-tudur", "john-price", "hywel-dda"], items=[
   (_O, "Parliament of Henry VIII", "The Laws in Wales Act 1535 (27 Hen. VIII c. 26)", "legislation.gov.uk",
    "The first Act, with its table of contents and the shires it made.", "Y Ddeddf gyntaf, â’i thabl cynnwys a’r siroedd a wnaeth.",
    "https://www.legislation.gov.uk/aep/Hen8/27/26/contents"),
   (_O, "Parliament of Henry VIII", "The Laws in Wales Act 1542 (34 & 35 Hen. VIII c. 26)", "legislation.gov.uk",
    "The second Act: the twelve shires, the Great Sessions and the justices of the peace.", "Yr ail Ddeddf: y deuddeg sir, y Sesiwn Fawr a’r ynadon heddwch.",
    "https://www.legislation.gov.uk/aep/Hen8/34-35/26/contents"),
   (_O, "Aneurin Owen (ed.)", "Ancient Laws and Institutes of Wales", "Record Commission, London, 1841",
    "The lawbooks of Hywel Dda in Welsh and English, with the Statute of Rhuddlan.", "Llyfrau cyfraith Hywel Dda yn Gymraeg ac yn Saesneg, gyda Statud Rhuddlan."),
   (_B, "Ivor Bowen (ed.)", "The Statutes of Wales", "T. Fisher Unwin, London, 1908",
    "Every statute for Wales from Rhuddlan onwards, with a long introduction on the Acts of 1535 and 1542.",
    "Pob statud dros Gymru o Ruddlan ymlaen, gyda rhagymadrodd hir ar Ddeddfau 1535 a 1542.",
    "https://archive.org/details/statuteswales01bowegoog"),
   (_B, "Glanmor Williams", "Recovery, Reorientation and Reformation: Wales c. 1415–1642", "Clarendon Press / University of Wales Press, 1987",
    "The great history of Tudor Wales, the Acts and the Welsh Bible.", "Hanes mawr Cymru’r Tuduriaid, y Deddfau a’r Beibl Cymraeg."),
   (_B, "Peter R. Roberts", "The ‘Act of Union’ in Welsh History", "Transactions of the Honourable Society of Cymmrodorion, 1972–3, pp. 49–72",
    "How the Acts were made, and how they came to be called the Act of Union.", "Sut y gwnaed y Deddfau, a sut y daethant i’w galw’n Ddeddf Uno."),
   (_B, "Dafydd Jenkins", "The Law of Hywel Dda: Law Texts from Medieval Wales", "Gomer, Llandysul, 1986",
    "The Law of Hywel in English, from the lawbooks themselves.", "Cyfraith Hywel yn Saesneg, o’r llyfrau cyfraith eu hunain."),
   JOHN_DAVIES,
   (_W, "National Library of Wales", "The Laws of Hywel Dda (Peniarth 28)", "library.wales",
    "The Latin lawbook with its pictures, page by page.", "Y llyfr cyfraith Lladin a’i luniau, dudalen wrth dudalen.",
    "https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/laws-of-hywel-dda"),
 ]),
}
