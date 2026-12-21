# Lines across the land: the ley lines and cairns of Wales (story-leys.html). Alfred Watkins and his old straight
# tracks, the cairns, standing stones, hillforts, mounds and churches that fall in line across Wales, the churches
# built on the old holy places, and ten lines measured on the Ordnance Survey's National Grid
# (the ninth and tenth, and three more points on the first eight, found on the six-inch maps of 1888 to 1913, December 2026).
# Asked for by Ifan, 16 November 2026: "I want a page on the ley lines in Wales and Britain, and the cairns that run in
# a perfectly straight line ... and churches being built on these ley lines as well", "make sure you talk about the
# straight lines across the land, cairns, standing stones, hill forts, mounds, old churches and forts, all aligning
# with these lines", and "Yeah, show images. Give examples on ordnance survey maps if you can." Title chosen by Ifan.
#
# The words are in src/leylines_en.py and src/leylines_cy.py (paragraph for paragraph). features.py adds STORY;
# cites.py adds CITES; build.py adds REFS and puts in the maps (figs() below) at '!! wales-map', '!! os-<map id>' and
# '!! sites-<line id>'.
#
# THE LINES. Each line was found by measuring, not by eye: tools/ley_maps.py takes Cadw's list of the 4,239 scheduled
# monuments of Wales (tools/data/sites_cadw.json, the middle of each monument), turns each into a National Grid
# position, and for each line fits the straightest line through its monuments and measures how far each lies from it.
# Every monument on every line below lies within 40 metres of its line. The lines were first found by a search of
# every pair of cairns, barrows, standing stones, circles, tombs, hillforts, mounds, crosses and churches on the list
# for straight lines with at least five more within 40 metres (November 2026). The maps are the Ordnance Survey
# One-inch Popular Edition (1919 to 1926), the maps Watkins worked from, out of copyright, scanned by the National
# Library of Scotland. Run tools/ley_maps.py again after changing LINES or MAPS (it writes src/leylines_data.json and
# src/static/leys/*.webp).
#
# House rules (EDITORIAL.md): proud; the Britons and the Cymry, never "Celts"; Watkins's view given as his own; no doubt
# lines ("Other historians may see it differently." is no longer used); Arthur named only as Welsh tradition names him.

import json
import os
from html import escape as _e

from leylines_en import P as _EN
from leylines_cy import P as _CY

_HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(_HERE, "leylines_data.json"), encoding="utf-8")) if os.path.exists(os.path.join(_HERE, "leylines_data.json")) else {"lines": {}, "maps": {}}

# What each kind of monument is called (Cadw's SiteType -> English, Welsh)
KIND = {
    "Chambered Tomb": ("burial chamber", "siambr gladdu"),
    "Round Barrow": ("round barrow", "crug crwn"),
    "Round Cairn": ("cairn", "carnedd"),
    "Ring Cairn": ("ring cairn", "carnedd gylchog"),
    "Cairn": ("cairns", "carneddau"),
    "Cairn Cemetery": ("group of cairns", "mynwent garneddau"),
    "Platform Cairn": ("platform cairn", "carnedd lwyfan"),
    "Cross": ("cross carved in the rock", "croes wedi’i cherfio yn y graig"),
    "Promontory Fort - inland": ("promontory fort", "caer bentir"),
    "Motte": ("castle mound", "tomen castell"),
    "Hillfort": ("hillfort", "bryngaer"),
    "Standing Stone": ("standing stone", "maen hir"),
    "Stone Row": ("stone row", "rhes gerrig"),
    "Stone Alignment": ("stone row", "rhes gerrig"),
    "Stone Circle": ("stone circle", "cylch cerrig"),
    "Stone Setting": ("four standing stones", "pedwar maen hir"),
    "Church": ("church", "eglwys"),
    "Enclosure - Defensive": ("defended enclosure", "clostir amddiffynedig"),
    "Rath": ("camp", "gwersyll"),
    "Enclosure": ("enclosure", "clostir"),
    "Henge": ("henge", "henge"),
    # found on the Ordnance Survey six-inch maps of 1888 to 1913, not on Cadw's list
    "Old Map Stone": ("stone marked on the old six-inch map", "maen ar yr hen fap chwe modfedd"),
    "Old Map Cairn": ("cairn marked on the old six-inch map", "carnedd ar yr hen fap chwe modfedd"),
    "Holy Well": ("holy well, on the old six-inch map", "ffynnon sanctaidd, ar yr hen fap chwe modfedd"),
    "Old Church": ("church, on the old six-inch map", "eglwys, ar yr hen fap chwe modfedd"),
}

# The lines: id, name, and each monument as (Cadw number, English name, Welsh name), in order along the line.
LINES = [
    dict(id="ingli", en="The Carn Ingli line", cy="Llinell Carn Ingli", sites=[
        ("PE025", "Colston burial chamber", "Siambr gladdu Colston"),
        ("PE341", "Marsh round barrow", "Crug crwn Marsh"),
        ("PE544", "Carn Briw", "Carn Briw"),
        ("PE495", "Carn Llwyd", "Carn Llwyd"),
        ("PE019", "The barrows on Carn Ingli", "Y crugiau ar Garn Ingli"),
        ("PE161", "The pilgrims’ cross, Nevern", "Croes y pererinion, Nanhyfer"),
        ("PE353", "Tre-fach camp", "Gwersyll Tre-fach"),
        ("PE386", "Penrallt yr Esgob cairn", "Carnedd Penrallt yr Esgob")]),
    dict(id="ridge", en="The Preseli line", cy="Llinell y Preseli", sites=[
        ("PE221", "The castle mound at Hayscastle", "Tomen castell Cas-lai"),
        ("PE255", "Sealyham Quarries camp", "Gwersyll Chwareli Sealyham"),
        ("PE025", "Colston burial chamber", "Siambr gladdu Colston"),
        ("PE300", "The cairns on Foel Cwmcerwyn", "Y carneddau ar Foel Cwmcerwyn"),
        ("PE498", "Carn Menyn", "Carn Menyn"),
        ("PE499", "Carn Ferched", "Carn Ferched"),
        ("maendu", "Carreg Maen-du", "Carreg Maen-du", 216184, 233208, "Old Map Stone"),
        ("PE325", "Round barrow near Crymych", "Crug crwn ger Crymych")]),
    dict(id="coast", en="The Pencaer line", cy="Llinell Pencaer", sites=[
        ("PE471", "Garn Fechan", "Garn Fechan"),
        ("PE032", "Garn Gilfach burial chamber", "Siambr gladdu Garn Gilfach"),
        ("PE518", "Parc Hen standing stone", "Maen hir Parc Hen"),
        ("PE033", "Pen-rhiw burial chamber", "Siambr gladdu Pen-rhiw"),
        ("PE030", "Garn Wen burial chambers", "Siambrau claddu Garn Wen"),
        ("PE503", "Standing stone near Hendre", "Maen hir ger Hendre"),
        ("keeping", "The Keeping Stone, Newport", "Y Keeping Stone, Trefdraeth", 204600, 239277, "Old Map Stone"),
        ("PE056", "Carreg Coetan Arthur", "Carreg Coetan Arthur")]),
    dict(id="elan", en="The Elan and Radnor line", cy="Llinell Elan a Maesyfed", sites=[
        ("RD195", "Rhos y Gelynnen stone row", "Rhes gerrig Rhos y Gelynnen"),
        ("RD194", "Rhos y Gelynnen ring cairn", "Carnedd gylchog Rhos y Gelynnen"),
        ("BR375", "Nant y Gro cairns", "Carneddau Nant y Gro"),
        ("BR274", "Crugian Bach stone circle", "Cylch cerrig Crugian Bach"),
        ("BR421", "The fallen stone by Crugian Bach", "Y maen gorwedd ger Crugian Bach"),
        ("BR213", "The cairns on Y Gamriw", "Carneddau’r Gamriw"),
        ("RD034", "Gelli Hill barrow", "Crug Gelli Hill"),
        ("RD069", "Bryn y Maen stone row", "Rhes gerrig Bryn y Maen"),
        ("RD109", "Bryn y Maen barrow", "Crug Bryn y Maen"),
        ("RD242", "Gilwern Brook barrow", "Crug Nant Gilwern")]),
    dict(id="pumlumon", en="The Pumlumon line", cy="Llinell Pumlumon", sites=[
        ("MG171", "Barrows west of Staylittle", "Crugiau i’r gorllewin o Benffordd-las"),
        ("CD037", "The middle cairn on Pen Pumlumon Fawr", "Y garnedd ganol ar Ben Pumlumon Fawr"),
        ("CD150", "The south cairn on Pen Pumlumon Fawr", "Y garnedd ddeheuol ar Ben Pumlumon Fawr"),
        ("CD043", "Cairn above Lle’r Neuaddau", "Carnedd uwchlaw Lle’r Neuaddau"),
        ("CD231", "Buwch a’r Llo", "Buwch a’r Llo"),
        ("CD065", "Carn Dol-gau", "Carn Dol-gau"),
        ("CD056", "Hillfort above Goginan", "Bryngaer uwchlaw Goginan")]),
    dict(id="mon", en="The Menai line", cy="Llinell y Fenai", sites=[
        ("AN054", "The old church of St Nidan, Llanidan", "Hen eglwys Sant Nidan, Llanidan"),
        ("pentir", "The stone near Pentir", "Y maen ger Pentir", 256917, 368968, "Old Map Stone"),
        ("CN344", "Cairn above Cras", "Carnedd uwchlaw Cras"),
        ("CN345", "Ring cairn above Cras", "Carnedd gylchog uwchlaw Cras"),
        ("CN342", "Cairn by Foel Dduarth", "Carnedd ger Foel Dduarth"),
        ("CN354", "Cefn Maen Amor cairn", "Carnedd Cefn Maen Amor"),
        ("CN355", "Cefn Maen Amor stone circle", "Cylch cerrig Cefn Maen Amor"),
        ("CN126", "Maen Penddu", "Maen Penddu")]),
    dict(id="hay", en="The Hay line", cy="Llinell y Gelli", sites=[
        ("BR077", "The castle mound at Hay", "Tomen castell y Gelli"),
        ("BR059", "Mynydd Llangors cairn", "Carnedd Mynydd Llangors"),
        ("BR125", "The cairns on Cefn Moel", "Y carneddau ar Gefn Moel"),
        ("BR271", "Bwlch enclosure", "Clostir Bwlch"),
        ("BR354", "Carreg Wen Fawr y Rugos cairns", "Carneddau Carreg Wen Fawr y Rugos"),
        ("BR355", "Carn Caws", "Carn Caws"),
        ("BR322", "Garn Fawr", "Garn Fawr")]),
    dict(id="four", en="Watkins’s ley from the Four Stones", cy="Ley Watkins o’r Pedwar Maen", sites=[
        ("RD064", "The standing stone by the Four Stones", "Y maen hir ger y Pedwar Maen"),
        ("RD004", "The Four Stones, Walton", "Y Pedwar Maen, Walton"),
        ("RD069", "Bryn y Maen stone row", "Rhes gerrig Bryn y Maen"),
        ("RD109", "Bryn y Maen barrow", "Crug Bryn y Maen")]),
    dict(id="glandy", en="The Meini Gwyr line", cy="Llinell Meini Gwyr", sites=[
        ("PE509", "Standing stone by Trehale", "Maen hir ger Trehale"),
        ("PE297", "Ty Newydd Grug standing stone", "Maen hir Tŷ Newydd Grug"),
        ("PE025", "Colston burial chamber", "Siambr gladdu Colston"),
        ("PE240", "Castell Hendre", "Castell Hendre"),
        ("PE409", "Standing stone south of Prysg", "Maen hir i’r de o’r Prysg"),
        ("teilo", "St Teilo’s Well, Maenclochog", "Ffynnon Deilo, Maenclochog", 210146, 226985, "Holy Well"),
        ("colman", "St Colman’s church, Llangolman", "Eglwys Sant Colman, Llangolman", 211637, 226818, "Old Church"),
        ("CM052", "Yr Allor", "Yr Allor"),
        ("CM051", "Meini Gwyr", "Meini Gwyr")]),
    dict(id="myarth", en="The Myarth line", cy="Llinell y Myarth", sites=[
        ("BR116", "Myarth camp", "Gwersyll y Myarth"),
        ("BR374", "Pant Serthfa stone row", "Rhes gerrig Pant Serthfa"),
        ("BR286", "Buarth y Caerau cairn", "Carnedd Buarth y Caerau"),
        ("GM569", "Garn Pontsticill", "Garn Pontsticill"),
        ("GM600", "Cefn Cil-sanws enclosure", "Clostir Cefn Cil-sanws"),
        ("rhigos", "The cairn above Rhigos", "Y garnedd uwchlaw’r Rhigos", 295003, 204119, "Old Map Cairn"),
        ("GM564", "Craig y Bwlch cairn", "Carnedd Craig y Bwlch")]),
]
LINES.sort(key=lambda x: ["ingli", "ridge", "coast", "elan", "four", "pumlumon", "mon", "hay", "glandy", "myarth"].index(x["id"]))  # the order of the text
for _l in LINES:
    _l["names"] = {s[0]: (s[1], s[2]) for s in _l["sites"]}
    # a place not on Cadw's list, found on the old six-inch map: (key, English, Welsh, easting, northing, kind)
    _l["sites"] = [s[0] if len(s) == 3 else (s[0], s[3], s[4], s[5]) for s in _l["sites"]]

# The Ordnance Survey maps: one for the whole of each line, and closer views (z = map zoom; around = the middle as an
# OS grid easting and northing; km = width and height). "also" draws a second line on the same map.
MAPS = [dict(id=x["id"], line=x["id"]) for x in LINES if x["id"] != "four"] + [
    dict(id="ingli-near", line="ingli", z=15, around=(207500, 239300), km=(4.6, 3.6), w=1300),
    dict(id="ridge-near", line="ridge", z=14, around=(212600, 232100), km=(7.6, 3.6), w=1300),
    dict(id="elan-near", line="elan", z=15, around=(293000, 262600), km=(5.6, 2.6), w=1300),
    dict(id="pumlumon-near", line="pumlumon", z=15, around=(275700, 285700), km=(5.2, 3.0), w=1300),
    dict(id="mon-near", line="mon", z=14, around=(270600, 372600), km=(10.0, 4.2), w=1300),
    dict(id="four", line="four", also=["elan"], z=14, around=(319800, 258900), km=(14.4, 7.4), w=1500),
]

MAP_CREDIT = ("Map: Ordnance Survey One-inch Popular Edition, 1919 to 1926, the maps Alfred Watkins used (out of copyright). "
              "Courtesy of the National Library of Scotland. Line and numbers drawn by History of Wales.",
              "Map: Argraffiad Poblogaidd yr Arolwg Ordnans, modfedd i’r filltir, 1919 i 1926, y mapiau a ddefnyddiodd Alfred Watkins "
              "(allan o hawlfraint). Trwy garedigrwydd Llyfrgell Genedlaethol yr Alban. Y llinell a’r rhifau gan Hanes Cymru.")


def _bi(en, cy, tag="span"):
    if en == cy:
        return _e(en)
    return f'<{tag} class="l-en" lang="en">{_e(en)}</{tag}><{tag} class="l-cy" lang="cy">{_e(cy)}</{tag}>'


def line(lid):
    return next(x for x in LINES if x["id"] == lid)


def _km(v):
    """A length in km from the data, shown in miles (the site always uses miles)."""
    return f"{v * 0.621371:.1f}".rstrip("0").rstrip(".")


def sites_list(lid):
    """'!! sites-<line>': the numbered list of the monuments on a line, with grid reference and how far each is from it."""
    ln, d = line(lid), DATA["lines"].get(lid)
    if not d:
        return ""
    items = ""
    for i, p in enumerate(d["pts"], 1):
        en, cy = ln["names"][p["sam"]]
        ken, kcy = KIND.get(p["type"], (p["type"].lower(), p["type"].lower()))
        off = p["off"]
        if ken.lower() in en.lower():  # "Bryn y Maen stone row" needs no "stone row" after it
            ken = ""
        if kcy.lower() in cy.lower():
            kcy = ""
        kind = f'<span class="k">{_bi(ken, kcy)}</span>' if ken or kcy else ""
        items += (f'<li><b>{_bi(en, cy)}</b>{kind}'
                  f'<span class="g"><code>{_e(p["ngr"])}</code> · {_bi(f"{_km(p["km"])} miles along", f"{_km(p["km"])} milltir ar hyd")} · '
                  f'{_bi(f"{off} m from the line", f"{off} m o’r llinell")}</span></li>')
    head = _bi(f"{len(d['pts'])} monuments in {_km(d['km'])} miles, every one within {d['maxoff']} metres of one straight line",
               f"{len(d['pts'])} heneb mewn {_km(d['km'])} milltir, pob un o fewn {d['maxoff']} metr i’r un llinell syth")
    return f'<div class="ley-sites" id="sites-{lid}"><p class="ley-sum">{head}</p><ol>{items}</ol></div>'


def os_fig(mid, cen, ccy):
    """'!! os-<map>': an Ordnance Survey map with the line and the numbered monuments drawn over it."""
    m = DATA["maps"].get(mid)
    if not m:
        return ""
    w, h = m["w"], m["h"]
    r = max(w, h) / 62  # pin size in map pixels
    def draw(pts, ends, cls):
        (x1, y1), (x2, y2) = ends
        dx, dy = x2 - x1, y2 - y1
        n = max((dx * dx + dy * dy) ** .5, 1)
        k = (w + h) / n  # carry the line on past both ends, off the edge of the picture
        out = f'<line class="{cls}" x1="{x1 - dx * k:.0f}" y1="{y1 - dy * k:.0f}" x2="{x2 + dx * k:.0f}" y2="{y2 + dy * k:.0f}" stroke-width="{r / 3.2:.1f}"/>'
        return out
    svg = draw(m["pts"], m["ends"], "ley-ln")
    for a in m.get("also", []):
        svg += draw(a["pts"], a["ends"], "ley-ln ley-ln2")
    seen, pins = [], ""  # the dots and leads first, then the numbered pins on top of them all
    for i, (x, y) in enumerate(m["pts"], 1):
        if not (-r < x < w + r and -r < y < h + r):
            continue
        tx, ty = x, y
        for px, py in seen:  # a pin that would cover another moves along the line a little
            if (px - tx) ** 2 + (py - ty) ** 2 < (r * 1.9) ** 2:
                tx, ty = tx + r * 1.65, ty - r * 1.65
        seen.append((tx, ty))
        if (tx, ty) != (x, y):
            svg += f'<line class="ley-lead" x1="{x:.0f}" y1="{y:.0f}" x2="{tx:.0f}" y2="{ty:.0f}" stroke-width="{r / 6:.1f}"/>'
        svg += f'<circle class="ley-dot" cx="{x:.0f}" cy="{y:.0f}" r="{r / 3:.1f}"/>'
        pins += (f'<g class="ley-pin"><circle cx="{tx:.0f}" cy="{ty:.0f}" r="{r:.1f}" stroke-width="{r / 6:.1f}"/>'
                f'<text x="{tx:.0f}" y="{ty + r * .36:.0f}" font-size="{r:.0f}">{i}</text></g>')
    svg += pins
    label = cen + "‖" + ccy
    src = f"leys/{mid}.webp"
    return (f'<figure class="ley-os" id="map-{mid}"><a class="ley-box" href="{src}" target="_blank" rel="noopener" '
            f'title="{_e("Open the map full size‖Agor y map yn llawn")}" style="aspect-ratio:{w}/{h};max-width:{w}px;margin-inline:auto">'
            f'<img src="{src}" width="{w}" height="{h}" alt="{_e(label)}" loading="lazy" decoding="async">'
            f'<svg viewBox="0 0 {w} {h}" aria-hidden="true" preserveAspectRatio="none">{svg}</svg></a>'
            f'<figcaption>{_bi(cen, ccy)} {_bi("Tap the map to open it full size.", "Tapiwch y map i’w agor yn llawn.")} '
            f'<span class="cr">{_bi(*MAP_CREDIT)}</span></figcaption></figure>')


def wales_map(geo):
    """'!! wales-map': all the lines on one map of Wales, each numbered, each number linking to its own map."""
    sc, k, minx, maxy = geo["sc"], geo["k"], geo["minx"], geo["maxy"]
    xy = lambda lat, lon: ((lon - minx) * k * sc, (maxy - lat) * sc)  # noqa: E731
    svg, items = "", ""
    for i, ln in enumerate(LINES, 1):
        d = DATA["lines"].get(ln["id"])
        if not d:
            continue
        (a, b) = [xy(*p) for p in d["ends"]]
        svg += f'<line class="ley-wl" x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}"/>'
        for p in d["pts"]:
            x, y = xy(p["lat"], p["lon"])
            svg += f'<circle class="ley-wd" cx="{x:.1f}" cy="{y:.1f}" r="2.6"/>'
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        off = {"ingli": (30, -24), "ridge": (8, 22), "coast": (-34, -16), "four": (16, -16), "elan": (0, 22), "hay": (22, 4), "mon": (0, -22), "pumlumon": (-4, 22), "glandy": (-30, 26), "myarth": (-34, -6)}.get(ln["id"], (0, -20))
        href = f"#map-{ln['id']}" if ln["id"] in DATA["maps"] else f"#sites-{ln['id']}"
        svg += (f'<a href="{href}" class="ar-pin"><circle cx="{mx + off[0]:.0f}" cy="{my + off[1]:.0f}" r="12"/>'
                f'<text x="{mx + off[0]:.0f}" y="{my + off[1] + 5:.0f}">{i}</text><title data-cy="{_e(ln["cy"])}">{_e(ln["en"])}</title></a>')
        items += (f'<li class="wl-card"><b>{_bi(ln["en"], ln["cy"])}</b><p>'
                  f'{_bi(f"{len(d["pts"])} monuments in {_km(d["km"])} miles, all within {d["maxoff"]} m of the line", f"{len(d["pts"])} heneb mewn {_km(d["km"])} milltir, pob un o fewn {d["maxoff"]} m i’r llinell")}'
                  f'<a class="wl" href="{href}">{_bi(ln["en"], ln["cy"])}</a></p></li>')
    label = "The ley lines measured across Wales‖Y llinellau ley a fesurwyd ar draws Cymru"
    return (f'<div class="ar-grid ley-wales"><div class="ar-mapbox"><svg class="ar-map" viewBox="-10 -10 630 691" role="img" aria-label="{_e(label)}">'
            f'<path class="land" d="{geo["outline"]}"/>{svg}</svg></div><ol class="ar-list">{items}</ol></div>')


def figs(geo):
    """Every map of the long read, by its '!! key'."""
    out = {"wales-map": wales_map(geo)}
    caps = {
        "ingli": ("The Carn Ingli line on the Ordnance Survey map: from the cromlech at Colston, over the cairns of Carn Briw, Carn Llwyd and Carn Ingli, past the pilgrims’ cross at Nevern to the cairn at Penrallt yr Esgob.",
                  "Llinell Carn Ingli ar fap yr Arolwg Ordnans: o’r gromlech yn Colston, dros garneddau Carn Briw, Carn Llwyd a Charn Ingli, heibio i groes y pererinion yn Nanhyfer at y garnedd ym Mhenrallt yr Esgob."),
        "ingli-near": ("Closer: Carn Ingli above Newport, its ‘Cairns’ and ‘Circles’ marked on the 1920s map, and the line running on down to the pilgrims’ cross and the camp at Tre-fach.",
                       "Yn nes: Carn Ingli uwchben Trefdraeth, a’i ‘Cairns’ a’i ‘Circles’ ar fap y 1920au, a’r llinell yn rhedeg i lawr at groes y pererinion a’r gwersyll yn Nhre-fach."),
        "ridge": ("The Preseli line: from the castle mound at Hayscastle, through the camp at Sealyham and the cromlech at Colston, along the high ridge over Foel Cwmcerwyn and Carn Menyn, to Crymych.",
                  "Llinell y Preseli: o domen castell Cas-lai, drwy’r gwersyll yn Sealyham a’r gromlech yn Colston, ar hyd y grib uchel dros Foel Cwmcerwyn a Charn Menyn, i Grymych."),
        "ridge-near": ("Closer: the line runs along the top of Mynydd Preseli, from the cairns on Foel Cwmcerwyn, the highest point of the hills, to Carn Menyn, the crag of the bluestones.",
                       "Yn nes: mae’r llinell yn rhedeg ar hyd pen Mynydd Preseli, o’r carneddau ar Foel Cwmcerwyn, man uchaf y mynydd, i Garn Menyn, craig y cerrig gleision."),
        "coast": ("The Pencaer line: from the fort of Garn Fechan, past four cromlechi and two standing stones, almost due east to Carreg Coetan Arthur at Newport.",
                  "Llinell Pencaer: o gaer Garn Fechan, heibio i bedair cromlech a dau faen hir, bron yn union tua’r dwyrain i Garreg Coetan Arthur yn Nhrefdraeth."),
        "elan": ("The Elan and Radnor line: ten monuments in 18 miles, from the stone row on Rhos y Gelynnen to the barrow by Gilwern Brook.",
                 "Llinell Elan a Maesyfed: deg heneb mewn 18 milltir, o’r rhes gerrig ar Ros y Gelynnen i’r crug ger Nant Gilwern."),
        "elan-near": ("Closer: the first six monuments of the line, the stone row and ring cairn of Rhos y Gelynnen, the cairns of Nant y Gro, the stone circle of Crugian Bach and its fallen stone, and the cairns on Y Gamriw.",
                      "Yn nes: chwe heneb gyntaf y llinell, rhes gerrig a charnedd gylchog Rhos y Gelynnen, carneddau Nant y Gro, cylch cerrig Crugian Bach a’i faen gorwedd, a’r carneddau ar y Gamriw."),
        "pumlumon": ("The Pumlumon line: from the barrows west of Staylittle, over the summit cairns of Pen Pumlumon Fawr, past the stones of Buwch a’r Llo to the hillfort above Goginan.",
                     "Llinell Pumlumon: o’r crugiau i’r gorllewin o Benffordd-las, dros garneddau copa Pen Pumlumon Fawr, heibio i feini Buwch a’r Llo at y fryngaer uwchlaw Goginan."),
        "pumlumon-near": ("Closer: the great cairns on the top of Pen Pumlumon Fawr, 752 metres up, where the Severn, the Wye and the Rheidol begin.",
                          "Yn nes: y carneddau mawr ar gopa Pen Pumlumon Fawr, 752 metr i fyny, lle mae Hafren, Gwy a Rheidol yn tarddu."),
        "mon": ("The Menai line: from the old church of St Nidan on Môn, across the Menai Strait, to the cairns, stone circle and standing stone of the Carneddau above the Conwy valley.",
                "Llinell y Fenai: o hen eglwys Sant Nidan ym Môn, ar draws Afon Menai, at garneddau, cylch cerrig a maen hir y Carneddau uwchlaw Dyffryn Conwy."),
        "mon-near": ("Closer: the cairns above Cras and Foel Dduarth, and Cefn Maen Amor, where a cairn, a stone circle and Maen Penddu stand together on the line.",
                     "Yn nes: y carneddau uwchlaw Cras a Foel Dduarth, a Chefn Maen Amor, lle saif carnedd, cylch cerrig a Maen Penddu gyda’i gilydd ar y llinell."),
        "hay": ("The Hay line: from the castle mound by St Mary’s church at Hay, south over the cairns of Mynydd Llangors and Cefn Moel to the cairns of Mynydd Llangynidr.",
                "Llinell y Gelli: o domen y castell ger eglwys y Santes Fair yn y Gelli, tua’r de dros garneddau Mynydd Llan-gors a Chefn Moel i garneddau Mynydd Llangynidr."),
        "glandy": ("The Meini Gwyr line: from the standing stone by Trehale, past Colston and Castell Hendre, St Teilo’s Well and St Colman’s church, to Yr Allor and the stone ring of Meini Gwyr at Glandy Cross.",
                   "Llinell Meini Gwyr: o’r maen hir ger Trehale, heibio i Colston a Chastell Hendre, Ffynnon Deilo ac eglwys Sant Colman, at Yr Allor a chylch cerrig Meini Gwyr yng Nglandy Cross."),
        "myarth": ("The Myarth line: from the camp on Myarth above the Usk, over the stone row of Pant Serthfa and the cairns above Pontsticill, to the cairns on the mountain above Rhigos.",
                   "Llinell y Myarth: o’r gwersyll ar y Myarth uwchlaw Wysg, dros res gerrig Pant Serthfa a’r carneddau uwchlaw Pontsticill, at y carneddau ar y mynydd uwchlaw’r Rhigos."),
        "four": ("Watkins’s own ley of 1921 from the Four Stones near Walton, in red, and the Elan and Radnor line, in gold, crossing it at Bryn y Maen.",
                 "Ley Watkins ei hun o 1921 o’r Pedwar Maen ger Walton, mewn coch, a llinell Elan a Maesyfed, mewn aur, yn ei chroesi ym Mryn y Maen."),
    }
    for mid, (cen, ccy) in caps.items():
        out["os-" + mid] = os_fig(mid, cen, ccy)
    for ln in LINES:
        out["sites-" + ln["id"]] = sites_list(ln["id"])
    return out


# ---------------------------------------------------------------- pictures (Wikimedia Commons)
_BYSA4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_BYSA3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_BYSA2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_PD = ("Public domain", "https://en.wikipedia.org/wiki/Public_domain")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "carningli": _f("Preseli Hills H2a.jpg", "Helge Klaus Rieder", _CC0,
                    "Carn Ingli above Newport, the hill where, Welsh tradition holds, Saint Brynach spoke with angels",
                    "Carn Ingli uwchben Trefdraeth, y mynydd lle, yn ôl traddodiad Cymru, y siaradai Sant Brynach ag angylion", 4592, 3448),
    "watkins-map": _f("Alfred Watkins - Map of two leys.jpg", "Alfred Watkins", _PD,
                      "Two of Alfred Watkins’s leys, drawn by Watkins himself: each line passes through mounds, camps, churches and crossroads marked with rings",
                      "Dwy o leys Alfred Watkins, wedi’u tynnu gan Watkins ei hun: mae pob llinell yn mynd trwy dwmpathau, gwersylloedd, eglwysi a chroesffyrdd a nodir â chylchoedd", 800, 582),
    "watkins": _f("Alfred Watkins statue.JPG", "Helen Morris", _BYSA4,
                  "Alfred Watkins in bronze in Hereford, with his camera and his bicycle",
                  "Alfred Watkins mewn efydd yn Henffordd, gyda’i gamera a’i feic", 960, 720),
    "drygarn": _f("Foel Drygarn Hillfort Cairns.jpg", "Hoddyfool", _BYSA4,
                  "The three great cairns of Foel Drygarn, the hill of the three cairns, in a row along the top of the Preseli hillfort",
                  "Tair carnedd fawr Foel Drygarn, bryn y tair carnedd, mewn rhes ar hyd pen y fryngaer yn y Preseli", 6648, 1455),
    "carningli-top": _f("The top of Carn Ingli - geograph.org.uk - 2577903.jpg", "Bill Boaden", _BYSA2,
                        "The rocks and stone walls of the top of Carn Ingli",
                        "Creigiau a muriau cerrig pen Carn Ingli", 3872, 2592),
    "pilgrims": _f("Pilgrims' cross, Nevern - geograph.org.uk - 204779.jpg", "ceridwen", _BYSA2,
                   "The pilgrims’ cross carved into the rock beside the old path into Nevern, where coins are still pushed into the cracks",
                   "Croes y pererinion wedi’i cherfio yn y graig ger yr hen lwybr i Nanhyfer, lle mae ceiniogau’n dal i gael eu gwthio i’r holltau", 640, 480),
    "goldenroad": _f("On the 'Golden Road' across Mynydd Preseli - geograph.org.uk - 301096.jpg", "Gordon Hatton", _BYSA2,
                     "On the Golden Road, the old way along the top of Mynydd Preseli",
                     "Ar y Ffordd Aur, yr hen ffordd ar hyd pen Mynydd Preseli", 640, 305),
    "carnmenyn": _f("Carn Meini-Menyn - geograph.org.uk - 1450597.jpg", "ceridwen", _BYSA2,
                    "The crags of Carn Menyn on Mynydd Preseli",
                    "Creigiau Carn Menyn ar Fynydd Preseli", 640, 480),
    "beddarthur": _f("Bedd Arthur in the Preseli Hills - geograph.org.uk - 3448320.jpg", "Jeremy Bolwell", _BYSA2,
                     "Bedd Arthur, Arthur’s Grave, the oval of stones beside the Golden Road",
                     "Bedd Arthur, yr hirgrwn o gerrig ger y Ffordd Aur", 640, 480),
    "coetan": _f("Carreg Coetan Arthur H1a.jpg", "Helge Klaus Rieder", _CC0,
                 "Carreg Coetan Arthur at Newport, the cromlech at the east end of the Pencaer line",
                 "Carreg Coetan Arthur yn Nhrefdraeth, y gromlech ar ben dwyreiniol llinell Pencaer", 4592, 3448),
    "garnfechan": _f("Garn Fechan - geograph.org.uk - 2107041.jpg", "John Duckfield", _BYSA2,
                     "The rocks of Garn Fechan on Pencaer, where the line begins",
                     "Creigiau Garn Fechan ar Bencaer, lle mae’r llinell yn dechrau", 1600, 1266),
    "garnwen": _f("Garn Wen burial chambers, 1 - geograph.org.uk - 580736.jpg", "ceridwen", _BYSA2,
                  "One of the Garn Wen burial chambers above Goodwick harbour",
                  "Un o siambrau claddu Garn Wen uwchben harbwr Wdig", 640, 480),
    "gelynnen": _f("Rhos y Gelynnen prehistoric stone row - geograph.org.uk - 6413686.jpg", "Sandy Gerrard", _BYSA2,
                   "The stone row on Rhos y Gelynnen, where the Elan and Radnor line begins",
                   "Y rhes gerrig ar Ros y Gelynnen, lle mae llinell Elan a Maesyfed yn dechrau", 1024, 602),
    "pumlumon": _f("Northern cairn on Pumlumon Fawr - geograph.org.uk - 2973656.jpg", "Bill Boaden", _BYSA2,
                   "One of the great cairns on Pumlumon Fawr",
                   "Un o’r carneddau mawr ar Bumlumon Fawr", 3872, 2592),
    "buwch": _f("Standing stones - Buwch a'r Llo - geograph.org.uk - 7803860.jpg", "Alan Hughes", _BYSA2,
                "Buwch a’r Llo, the cow and the calf, two standing stones below Pumlumon",
                "Buwch a’r Llo, dau faen hir islaw Pumlumon", 4032, 3024),
    "llanidan": _f("Llanidan Old Church crop.jpg", "Bencherlite, cropped by Benoit Rochon", _BYSA3,
                   "The old church of St Nidan at Llanidan, Môn, where the Menai line begins",
                   "Hen eglwys Sant Nidan yn Llanidan, Môn, lle mae llinell y Fenai yn dechrau", 2592, 2052),
    "maenpenddu": _f("Maen Penddu a'r ardal gerllaw - Maen Penddu and surrounding area, nr Henryd, Dyffryn Conwy, Cymru (Wales) 03.jpg", "Llywelyn2000", _BYSA4,
                     "The moorland round Maen Penddu, on the northern slopes of Tal y Fan",
                     "Y rhostir o gwmpas Maen Penddu, ar lethrau gogleddol Tal y Fan", 5184, 3888),
    "llangors": _f("Cairn on Mynydd Llangorse - geograph.org.uk - 5935759.jpg", "Philip Halling", _BYSA2,
                   "The cairn on Mynydd Llangors, on the Hay line",
                   "Y garnedd ar Fynydd Llangors, ar linell y Gelli", 1024, 768),
    "corwen": _f("Standing stone incorporated into church porch - geograph.org.uk - 712413.jpg", "Eirian Evans", _BYSA2,
                 "Carreg y Big yn y Fach Rewlyd, the standing stone built into the porch of the church of Mael and Sulien at Corwen",
                 "Carreg y Big yn y Fach Rewlyd, y maen hir a adeiladwyd i gyntedd eglwys Mael a Sulien yng Nghorwen", 640, 480),
    "ysbyty": _f("Churchyard at Ysbyty Cynfyn - geograph.org.uk - 1389455.jpg", "Penny Mayes", _BYSA2,
                 "The tall standing stone in the round churchyard of Ysbyty Cynfyn, Ceredigion",
                 "Y maen hir tal ym mynwent gron Ysbyty Cynfyn, Ceredigion", 480, 640),
    "rudston": _f("Rudston monolith and All Saints Parish Church, in the East Riding of Yorkshire.JPG", "Mum's taxi", _BYSA3,
                  "The Rudston monolith, the tallest standing stone in Britain, in the churchyard of All Saints, Rudston",
                  "Maen Rudston, y maen hir talaf ym Mhrydain, ym mynwent eglwys yr Holl Saint, Rudston", 4272, 2848),
    "knowlton": _f("Knowlton Church within the Henge.jpg", "Ethan Doyle White", _BYSA4,
                   "Knowlton church in Dorset, built in the middle of a henge of the New Stone Age",
                   "Eglwys Knowlton yn Dorset, a godwyd yng nghanol hensh o Oes Newydd y Cerrig", 4896, 3264),
    "skirrid": _f("St Michaels Chapel, Skirrid Fawr, Llantilio Pertholey.JPG", "Robevans123", _BYSA3,
                  "The remains of St Michael’s chapel on the top of Ysgyryd Fawr, the holy mountain",
                  "Olion capel Sant Mihangel ar ben Ysgyryd Fawr, y mynydd sanctaidd", 3968, 2976),
    "arthursstone": _f("Arthur's Stone, Dorstone Hill, Herefordshire - geograph.org.uk - 6827018.jpg", "Peter Evans", _BYSA2,
                       "Arthur’s Stone on Dorstone Hill, where Piper’s line of 1882 ends, and which Watkins found on two of his leys",
                       "Carreg Arthur ar Fryn Dorstone, lle mae llinell Piper o 1882 yn gorffen, ac a gafodd Watkins ar ddwy o’i leys", 6000, 3125),
}

STORY = dict(id="leys", era="britons", art="dolmen", mins=30, top="carningli",
  people=["brynach", "edward-lhuyd"],
  places=["pentreifan", "nanhyfer", "brynceliddu", "carregsamson"],
  events=["The bluestones of Preseli", "Bryn Celli Ddu"],
  links=[("story-stones.html", "The standing stones of Wales: what the old stones say", "Meini hirion Cymru: yr hyn a ddywed yr hen gerrig"),
         ("story-druids.html", "The Druids, teachers of the Britons", "Y Derwyddon, athrawon y Brythoniaid"),
         ("story-christianity.html", "The coming of Christianity to Britain", "Dyfodiad Cristnogaeth i Brydain"),
         ("event-the-bluestones-of-preseli.html", "The bluestones of Preseli", "Cerrig gleision y Preseli"),
         ("place-nanhyfer.html", "Nevern and the cross of Brynach", "Nanhyfer a chroes Brynach"),
         ("index.html#language", "The place-name decoder: what carn, crug and maen mean", "Datgodiwr enwau lleoedd: ystyr carn, crug a maen"),
         ("map.html", "The map of historic Wales", "Map Cymru hanesyddol")],
  en="Lines across the land: the ley lines and cairns of Wales",
  cy="Llinellau ar draws y tir: llinellau ley a charneddau Cymru",
  sumEn="Cairns on the mountain tops, standing stones, hillforts, mounds and old churches that fall in a straight line across the land. Alfred Watkins and his old straight tracks, the churches built on the holy places of old, and eight lines across Wales, measured on the Ordnance Survey’s own grid and drawn on the maps Watkins used, with the grid reference of every site.",
  sumCy="Carneddau ar bennau’r mynyddoedd, meini hirion, bryngaerau, tomenni a hen eglwysi sy’n disgyn mewn llinell syth ar draws y tir. Alfred Watkins a’i hen ffyrdd syth, yr eglwysi a godwyd ar hen leoedd sanctaidd, ac wyth llinell ar draws Cymru, wedi’u mesur ar grid yr Arolwg Ordnans ei hun a’u tynnu ar y mapiau a ddefnyddiodd Watkins, gyda chyfeirnod grid pob safle.",
  figs=FIGS, pEn=_EN, pCy=_CY)


# ---------------------------------------------------------------- reading list
_O, _B, _W = "p", "b", "w"
REFS = {
 "leys": dict(items=[
   (_O, "Alfred Watkins", "Early British Trackways, Moats, Mounds, Camps and Sites", "The Watkins Meter Co., Hereford, 1922",
    "The lecture of September 1921 in which Watkins first set out his leys, with his photographs of the mark points of the Welsh border.",
    "Darlith Medi 1921 lle y gosododd Watkins ei leys allan gyntaf, gyda’i ffotograffau o farcbwyntiau’r gororau.", "https://archive.org/details/earlybritishtrac00watkuoft"),
   (_O, "Alfred Watkins", "The Old Straight Track: its Mounds, Beacons, Moats, Sites and Mark Stones", "Methuen, London, 1925",
    "Watkins’s great book on the leys, with thirty chapters, maps and many of his own photographs; reprinted many times since.",
    "Llyfr mawr Watkins ar y leys, gyda deg pennod ar hugain, mapiau a llawer o’i ffotograffau ei hun; fe’i hailargraffwyd lawer gwaith."),
   (_O, "Alfred Watkins", "The Ley Hunter’s Manual: a Guide to Early Tracks", "The Watkins Meter Co., Hereford, 1927",
    "How to look for leys on the map and on the ground.",
    "Sut i chwilio am leys ar y map ac ar y tir."),
   (_O, "Bede, translated by A. M. Sellar", "Bede’s Ecclesiastical History of England", "George Bell and Sons, London, 1907",
    "Book 1, chapter 30: the letter of Pope Gregory to Mellitus about the old holy places.",
    "Llyfr 1, pennod 30: llythyr y Pab Gregori at Mellitus am yr hen leoedd sanctaidd.", "https://www.gutenberg.org/ebooks/38326"),
   (_B, "John Michell", "The View Over Atlantis", "Sago Press, London, 1969",
    "The book that brought Watkins’s leys to a new generation.",
    "Y llyfr a ddaeth â leys Watkins at genhedlaeth newydd."),
   (_B, "Paul Devereux and Ian Thomson", "The Ley Hunter’s Companion: Aligned Ancient Sites", "Thames and Hudson, London, 1979",
    "A field guide to leys across Britain, with maps.",
    "Arweinlyfr maes i leys ledled Prydain, gyda mapiau."),
   (_B, "Paul Devereux", "Fairy Paths and Spirit Roads", "Vega, London, 2003",
    "The straight paths of the spirits and the dead in the old beliefs of Britain and the world.",
    "Llwybrau syth yr ysbrydion a’r meirw yn hen gredoau Prydain a’r byd."),
   (_W, "Cadw and DataMapWales", "Scheduled monuments of Wales", "online map and data, Open Government Licence",
    "The place, name and kind of every scheduled monument in Wales: the list our lines were measured from.",
    "Lleoliad, enw a math pob heneb gofrestredig yng Nghymru: y rhestr y mesurwyd ein llinellau ohoni.", "https://datamap.gov.wales/"),
   (_W, "National Library of Scotland", "Ordnance Survey One-inch Popular Edition, England and Wales, 1919 to 1926", "online maps",
    "The maps Watkins worked from, scanned and joined into one seamless map.",
    "Y mapiau y gweithiodd Watkins arnynt, wedi’u sganio a’u huno’n un map di-dor.", "https://maps.nls.uk/os/"),
   (_W, "GB1900 partners and volunteers, National Library of Scotland", "OS 1900 text search (GB1900 gazetteer)", "online gazetteer, CC BY-SA",
    "Every word printed on the Ordnance Survey six-inch maps of 1888 to 1913, read off by volunteers: the list the extra points and the ninth and tenth lines were found in.",
    "Pob gair a argraffwyd ar fapiau chwe modfedd yr Arolwg Ordnans 1888 i 1913, wedi’u darllen gan wirfoddolwyr: y rhestr y cafwyd y pwyntiau ychwanegol a’r nawfed a’r degfed llinell ynddi.", "https://maps.nls.uk/projects/os1900/"),
   (_W, "National Library of Scotland", "Ordnance Survey six-inch maps, England and Wales, second edition, 1888 to 1913", "online maps",
    "The six-inch maps on which every new point was checked by eye.",
    "Y mapiau chwe modfedd y gwiriwyd pob pwynt newydd arnynt â’r llygad.", "https://maps.nls.uk/os/6inch-england-and-wales/index.html"),
 ]),
}

# ---------------------------------------------------------------- sources beside the claims
def _wp(key, title, en, cy, note_en, note_cy):
    return key, dict(short=(f"Wikipedia: {en}", f"Wicipedia: {cy}"), t=title, by=("Wikipedia", "Wicipedia"), note=(note_en, note_cy),
                     url="https://en.wikipedia.org/wiki/" + title.replace(" ", "_"), lang="en")


CITES = dict([
    ("ley-ebt", dict(short=("Watkins, Early British Trackways, 1922", "Watkins, Early British Trackways, 1922"),
        t="Early British Trackways, Moats, Mounds, Camps and Sites", by=("Alfred Watkins, 1922", "Alfred Watkins, 1922"),
        note=("His lecture of September 1921: the line found on 30 June at Blackwardine; mark points named tump, twt, cairn, garn, tomen, moat and camp; the method with a one-inch map and a straight edge; fords; the Four Stones and Bryn y Maen; Hay Tump; Arthur’s Stone; churches on the leys.",
              "Ei ddarlith ym mis Medi 1921: y llinell a gafwyd ar 30 Mehefin yn Blackwardine; marcbwyntiau o’r enw tump, twt, cairn, garn, tomen, moat a camp; y dull gyda map modfedd ac ymyl syth; rhydau; y Pedwar Maen a Bryn y Maen; Hay Tump; Carreg Arthur; eglwysi ar y leys."),
        url="https://archive.org/details/earlybritishtrac00watkuoft", lang="en")),
    _wp("ley-watkins-wiki", "Alfred Watkins", "Alfred Watkins", "Alfred Watkins",
        "Born in Hereford 27 January 1855, died 15 April 1935; the Bee Meter; the Progress Medal of 1910; Blackwardine, 30 June 1921; his books; the Old Straight Track Club; 3,000 photographs at Hereford Library.",
        "Ganed yn Henffordd 27 Ionawr 1855, bu farw 15 Ebrill 1935; y Bee Meter; Medal Cynnydd 1910; Blackwardine, 30 Mehefin 1921; ei lyfrau; Clwb yr Old Straight Track; 3,000 o ffotograffau yn Llyfrgell Henffordd."),
    _wp("ley-wiki", "Ley line", "ley lines", "llinellau ley",
        "G. H. Piper’s line of 1882 from Ysgyryd Fawr to Arthur’s Stone; Watkins and Lockyer; the revival of the 1960s and The Ley Hunter.",
        "Llinell G. H. Piper yn 1882 o Ysgyryd Fawr i Garreg Arthur; Watkins a Lockyer; adfywiad y 1960au a The Ley Hunter."),
    ("ley-cadw", dict(short=("Cadw: scheduled monuments", "Cadw: henebion cofrestredig"), t="Scheduled monuments (Cadw), on DataMapWales",
        by=("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru"),
        note=("The list of the 4,239 scheduled monuments of Wales, with the place and kind of each: 403 round cairns, 413 round barrows, 248 standing stones, 287 hillforts and more.",
              "Rhestr 4,239 o henebion cofrestredig Cymru, gyda lleoliad a math pob un: 403 carnedd gron, 413 crug crwn, 248 maen hir, 287 bryngaer a mwy."),
        url="https://datamap.gov.wales/", lang="en")),
    ("ley-nls", dict(short=("NLS: OS Popular Edition", "LlGA: Argraffiad Poblogaidd yr OS"), t="Ordnance Survey One-inch Popular Edition, 1919 to 1926",
        by=("National Library of Scotland", "Llyfrgell Genedlaethol yr Alban"),
        note=("The one-inch maps of England and Wales printed between 1919 and 1926, the edition Watkins used, scanned by the Library.",
              "Mapiau modfedd i’r filltir Cymru a Lloegr a argraffwyd rhwng 1919 a 1926, yr argraffiad a ddefnyddiodd Watkins, wedi’u sganio gan y Llyfrgell."),
        url="https://maps.nls.uk/os/", lang="en")),
    ("ley-gb1900", dict(short=("GB1900: the words on the OS six-inch maps", "GB1900: y geiriau ar fapiau chwe modfedd yr OS"),
        t="GB1900 gazetteer: every word on the Ordnance Survey six-inch maps of 1888 to 1913",
        by=("GB1900 partners and volunteers; National Library of Scotland", "Partneriaid a gwirfoddolwyr GB1900; Llyfrgell Genedlaethol yr Alban"),
        note=("About 2.55 million words read off the six-inch maps by volunteers, each with its place, begun in Wales as Cymru1900Wales; searched here for every cairn, tumulus, cromlech, standing stone, camp, cross, holy well and old church.",
              "Tua 2.55 miliwn o eiriau a ddarllenwyd oddi ar y mapiau chwe modfedd gan wirfoddolwyr, pob un â’i leoliad, a ddechreuwyd yng Nghymru fel Cymru1900Wales; chwiliwyd yma am bob carnedd, tomen, cromlech, maen hir, gwersyll, croes, ffynnon sanctaidd a hen eglwys."),
        url="https://maps.nls.uk/projects/os1900/", lang="en")),
    _wp("ley-preseli", "Preseli Mountains", "the Preseli hills", "Mynydd Preseli",
        "Foel Cwmcerwyn, 536 m, the highest point; the Golden Road, about 8 miles of old track along the top; Bedd Arthur and Carn Menyn.",
        "Foel Cwmcerwyn, 536 m, y man uchaf; y Ffordd Aur, tua 8 milltir o hen ffordd ar hyd y pen; Bedd Arthur a Charn Menyn."),
    _wp("ley-drygarn", "Foel Drygarn", "Foel Drygarn", "Foel Drygarn",
        "Three Bronze Age cairns inside an Iron Age hillfort with at least 227 hut platforms; the cairns were never plundered for their stone.",
        "Tair carnedd o’r Oes Efydd y tu mewn i fryngaer o Oes yr Haearn ag o leiaf 227 llwyfan cwt; ni ladratawyd cerrig y carneddau erioed."),
    ("ley-carningli", dict(short=("National Park: Carn Ingli", "Parc Cenedlaethol: Carn Ingli"), t="Newport and Carn Ingli",
        by=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"),
        note=("Saint Brynach and the angels on Carn Ingli, the Mons Angelorum of the Middle Ages.",
              "Sant Brynach a’r angylion ar Garn Ingli, Mons Angelorum yr Oesoedd Canol."),
        url="https://pembrokeshirecoast.wales/about-the-national-park/culture-and-heritage/land-of-legends/newport-and-carn-ingli", lang="en")),
    ("ley-pilgrims", dict(short=("Geograph: the pilgrims’ cross", "Geograph: croes y pererinion"), t="Pilgrims’ cross, Nevern",
        by=("ceridwen, Geograph", "ceridwen, Geograph"),
        note=("The cross carved in the rock on the Pilgrims’ Way footpath from Newport into Nevern; coins are still pushed into its crevices.",
              "Y groes a gerfiwyd yn y graig ar lwybr y Pererinion o Drefdraeth i Nanhyfer; mae ceiniogau’n dal i gael eu gwthio i’w holltau."),
        url="https://commons.wikimedia.org/wiki/File:Pilgrims%27_cross,_Nevern_-_geograph.org.uk_-_204779.jpg", lang="en")),
    _wp("ley-pumlumon", "Plynlimon", "Pumlumon", "Pumlumon",
        "Pen Pumlumon Fawr, 752 m, the highest point; the source of the Severn, the Wye and the Rheidol.",
        "Pen Pumlumon Fawr, 752 m, y man uchaf; tarddiad Hafren, Gwy a Rheidol."),
    _wp("ley-llanidan", "Old Church of St Nidan, Llanidan", "the old church of Llanidan", "hen eglwys Llanidan",
        "Nidan, a seventh-century saint, confessor of the monastery at Penmon; the stone chest found under the altar of the old church, by local tradition holding his relics.",
        "Nidan, sant o’r seithfed ganrif, cyffeswr mynachlog Penmon; y gist garreg a gafwyd o dan allor yr hen eglwys, sy’n dal ei greiriau yn ôl traddodiad lleol."),
    _wp("ley-llanwrthwl", "Llanwrthwl", "Llanwrthwl", "Llanwrthwl",
        "A prehistoric standing stone about 1.75 m high near the south porch of the church; cairns on the hills of the parish.",
        "Maen hir cynhanesyddol tua 1.75 m o uchder ger cyntedd deheuol yr eglwys; carneddau ar fryniau’r plwyf."),
    ("ley-corwen", dict(short=("Geograph: the Corwen stone", "Geograph: maen Corwen"), t="Standing stone incorporated into church porch, Corwen",
        by=("Eirian Evans, Geograph", "Eirian Evans, Geograph"),
        note=("The prehistoric standing stone called Carreg y Big yn y Fach Rewlyd, built into the porch of the church of Mael and Sulien.",
              "Y maen hir cynhanesyddol o’r enw Carreg y Big yn y Fach Rewlyd, a adeiladwyd i gyntedd eglwys Mael a Sulien."),
        url="https://commons.wikimedia.org/wiki/File:Standing_stone_incorporated_into_church_porch_-_geograph.org.uk_-_712413.jpg", lang="en")),
    _wp("ley-ysbyty", "Ysbyty Cynfyn", "Ysbyty Cynfyn", "Ysbyty Cynfyn",
        "The walls of the round churchyard take in a prehistoric stone circle.",
        "Mae muriau’r fynwent gron yn cynnwys cylch cerrig cynhanesyddol."),
    _wp("ley-rudston", "Rudston Monolith", "the Rudston monolith", "maen Rudston",
        "Over 7.6 m tall, the tallest standing stone in the United Kingdom, in the churchyard of All Saints; the Norman church almost certainly built on a site already sacred.",
        "Dros 7.6 m o uchder, y maen hir talaf yn y Deyrnas Unedig, ym mynwent yr Holl Saint; codwyd yr eglwys Normanaidd bron yn sicr ar safle a oedd eisoes yn sanctaidd."),
    _wp("ley-knowlton", "Knowlton Circles", "Knowlton", "Knowlton",
        "The church stands in the middle of Church Henge, 106 by 94 metres; its oldest parts are of the twelfth century.",
        "Saif yr eglwys yng nghanol Church Henge, 106 wrth 94 metr; mae ei rhannau hynaf o’r ddeuddegfed ganrif."),
    _wp("ley-skirrid", "Skirrid Fawr", "Ysgyryd Fawr", "Ysgyryd Fawr",
        "The Holy Mountain: an Iron Age hillfort and a medieval chapel of Saint Michael on the summit; pilgrimages on Michaelmas Eve; its earth carried away to bless fields, coffins and the foundations of churches.",
        "Y Mynydd Sanctaidd: bryngaer o Oes yr Haearn a chapel canoloesol Sant Mihangel ar y copa; pererindodau ar noswyl Gŵyl Fihangel; ei bridd yn cael ei gario i fendithio caeau, eirch a sylfeini eglwysi."),
    ("ley-bede", dict(short=("Bede, book 1, chapter 30", "Beda, llyfr 1, pennod 30"), t="Bede’s Ecclesiastical History of England, translated by A. M. Sellar",
        by=("Project Gutenberg", "Project Gutenberg"),
        note=("Pope Gregory’s letter to Abbot Mellitus, 601: the temples are not to be destroyed but made into churches.",
              "Llythyr y Pab Gregori at yr Abad Mellitus, 601: nid yw’r temlau i’w dinistrio ond i’w troi’n eglwysi."),
        url="https://www.gutenberg.org/ebooks/38326", lang="en")),
    _wp("ley-lockyer", "Norman Lockyer", "Norman Lockyer", "Norman Lockyer",
        "Stonehenge and Other British Stone Monuments Astronomically Considered, 1906: monuments set out to sunrise at midsummer.",
        "Stonehenge and Other British Stone Monuments Astronomically Considered, 1906: henebion wedi’u gosod at godiad haul canol haf."),
    _wp("ley-michell", "John Michell (writer)", "John Michell", "John Michell",
        "The View Over Atlantis, 1969, and the leys likened to the lung mei, the dragon paths of China.",
        "The View Over Atlantis, 1969, a’r leys wedi’u cymharu â lung mei, llwybrau’r ddraig yn Tsieina."),
    _wp("ley-devereux", "Paul Devereux", "Paul Devereux", "Paul Devereux",
        "Editor of The Ley Hunter from 1976; The Ley Hunter’s Companion, 1979; Fairy Paths and Spirit Roads, 2003.",
        "Golygydd The Ley Hunter o 1976; The Ley Hunter’s Companion, 1979; Fairy Paths and Spirit Roads, 2003."),
])
