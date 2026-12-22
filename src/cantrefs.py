"""The cantrefi of Wales (Ifan, 8 December 2026: yes to a hub "The Cantrefi of Wales" with a map and one page for each
cantref). The hub is src/cantrefhub.py (cantrefi.html, in the Menu under Places and Maps). Each cantref has its own
text file, src/place_long_cantref_<file>.py, holding CITES, LONG and ROWS, the same shape as the university pages
(src/unis.py); its In Brief and FAQ are src/inbrief_cantref_<file>.py and src/faq_cantref_<file>.py. Add a new file name
to FILES as each page is written. The writers' brief and the schedule: /mnt/project-files/cantrefi/brief.md and list.md.

ALL is every cantref on the hub map (the commote names there are only a guide for writers: each page confirms its own), grouped by land, after J. E. Lloyd, A History of Wales (1911), vol. 1, ch. VIII:
(place id, English name, Cymraeg name, lat, lon, commotes EN, commotes CY). Where a kingdom page already tells the
cantref's story (Rhos, Meirionnydd, Ergyng), KINGDOM sends the map entry there instead of a new page.
"""
import importlib

FILES = ("arfon", "cantref_mawr", "tegeingl", "aberffraw", "cemais_mon", "rhosyr", "llyn", "arllechwedd", "dunoding", "rhufoniog", "dyffryn_clwyd", "penllyn", "mechain", "cydewain", "arwystli", "buellt", "elfael", "maelienydd", "gwerthrynion_ceri", "powys_fadog", "powys_wenwynwyn", "penweddig", "uwch_aeron", "is_aeron", "cemais_dyfed", "pebidiog", "rhos_dyfed", "daugleddau", "penfro", "gwarthaf", "emlyn", "cantref_bychan", "eginog", "selyf", "tewdos", "talgarth", "gorfynydd", "penychen", "breiniol", "gwynllwg", "gwent_is_coed", "gwent_uwch_coed", "ewias")
MODS = []
for _f in FILES:
    try:
        MODS.append(importlib.import_module("place_long_cantref_" + _f))
    except ModuleNotFoundError as _err:
        if _err.name != "place_long_cantref_" + _f:
            raise

HUB = ("cantrefi.html", "The Cantrefi of Wales", "Cantrefi Cymru")
KINGDOM = {"cantref-rhos": "kings-rhos.html", "cantref-meirionnydd": "kings-meirionnydd.html", "cantref-ergyng": "kings-ergyng.html"}

_C = "Commotes: "
_Y = "Cymydau: "
ALL = [
    ("Gwynedd", "Gwynedd", [
        ("cantref-aberffraw", "Aberffraw", "Aberffraw", 53.1905, -4.4626, "Llifon and Malltraeth", "Llifon a Malltraeth"),
        ("cantref-cemais-mon", "Cemais (Anglesey)", "Cemais (Môn)", 53.4100, -4.4400, "Talybolion and Twrcelyn", "Talybolion a Thwrcelyn"),
        ("cantref-rhosyr", "Rhosyr", "Rhosyr", 53.1650, -4.3650, "Menai and Dindaethwy", "Menai a Dindaethwy"),
        ("cantref-arfon", "Arfon", "Arfon", 53.1100, -4.2000, "Uwch Gwyrfai and Is Gwyrfai", "Uwch Gwyrfai ac Is Gwyrfai"),
        ("cantref-arllechwedd", "Arllechwedd", "Arllechwedd", 53.2000, -3.9500, "Arllechwedd Uchaf and Arllechwedd Isaf", "Arllechwedd Uchaf ac Arllechwedd Isaf"),
        ("cantref-llyn", "Llŷn", "Llŷn", 52.8900, -4.5500, "Cymydmaen, Cafflogion and Dinllaen", "Cymydmaen, Cafflogion a Dinllaen"),
        ("cantref-dunoding", "Dunoding", "Dunoding", 52.9000, -4.1000, "Eifionydd and Ardudwy", "Eifionydd ac Ardudwy"),
        ("cantref-meirionnydd", "Meirionnydd", "Meirionnydd", 52.6500, -3.9500, "Talybont and Ystumanner", "Talybont ac Ystumanner"),
    ]),
    ("The Perfeddwlad", "Y Berfeddwlad", [
        ("cantref-rhos", "Rhos", "Rhos", 53.2500, -3.7500, "Uwch Dulas, Is Dulas and Creuddyn", "Uwch Dulas, Is Dulas a Chreuddyn"),
        ("cantref-rhufoniog", "Rhufoniog", "Rhufoniog", 53.1500, -3.5500, "Uwch Aled and Is Aled", "Uwch Aled ac Is Aled"),
        ("cantref-dyffryn-clwyd", "Dyffryn Clwyd", "Dyffryn Clwyd", 53.1140, -3.3100, "Dogfeiling, Llannerch and Coleion", "Dogfeiling, Llannerch a Choleion"),
        ("cantref-tegeingl", "Tegeingl", "Tegeingl", 53.2896, -3.4615, "Rhuddlan, Prestatyn and Coleshill", "Rhuddlan, Prestatyn a Chwnsyllt"),
    ]),
    ("Powys", "Powys", [
        ("cantref-penllyn", "Penllyn", "Penllyn", 52.9110, -3.5970, "Uwch Tryweryn and Is Tryweryn", "Uwch Tryweryn ac Is Tryweryn"),
        ("cantref-mechain", "Mechain", "Mechain", 52.7700, -3.2500, "Mechain Uwch Coed and Is Coed", "Mechain Uwch Coed ac Is Coed"),
        ("cantref-cydewain", "Cydewain", "Cedewain", 52.5500, -3.3000, "Cydewain, by the Rhiw and the Severn", "Cedewain, rhwng Rhiw a Hafren"),
        ("cantref-arwystli", "Arwystli", "Arwystli", 52.4700, -3.4800, "Uwch Coed and Is Coed", "Uwch Coed ac Is Coed"),
        ("cantref-powys-fadog", "The Commotes of Northern Powys", "Cymydau Gogledd Powys", 52.9700, -3.1600, "Maelor, Iâl, Nanheudwy, Cynllaith, Edeirnion and more", "Maelor, Iâl, Nanheudwy, Cynllaith, Edeirnion a mwy"),
        ("cantref-powys-wenwynwyn", "The Commotes of Southern Powys", "Cymydau De Powys", 52.6600, -3.3000, "Caereinion, Mochnant, Cyfeiliog, Mawddwy and more", "Caereinion, Mochnant, Cyfeiliog, Mawddwy a mwy"),
    ]),
    ("Between Wye and Severn", "Rhwng Gwy a Hafren", [
        ("cantref-buellt", "Buellt", "Buellt", 52.1500, -3.4000, "Treflys, Penbuellt, Dinan and Is Irfon", "Treflys, Penbuellt, Dinan ac Is Irfon"),
        ("cantref-elfael", "Elfael", "Elfael", 52.1100, -3.2100, "Uwch Mynydd and Is Mynydd", "Uwch Mynydd ac Is Mynydd"),
        ("cantref-maelienydd", "Maelienydd", "Maelienydd", 52.3000, -3.2500, "Rhiwlallt, Buddugre and Dinieithon", "Rhiwlallt, Buddugre a Dinieithon"),
        ("cantref-gwerthrynion-ceri", "Gwerthrynion and Ceri", "Gwerthrynion a Cheri", 52.3500, -3.5000, "two commotes of the uplands", "dau gwmwd yr ucheldir"),
    ]),
    ("Ceredigion", "Ceredigion", [
        ("cantref-penweddig", "Penweddig", "Penweddig", 52.4100, -4.0500, "Genau’r Glyn, Perfedd and Creuddyn", "Genau’r Glyn, Perfedd a Chreuddyn"),
        ("cantref-uwch-aeron", "Uwch Aeron", "Uwch Aeron", 52.2500, -3.9500, "Mefenydd, Anhuniog and Pennardd", "Mefenydd, Anhuniog a Phennardd"),
        ("cantref-is-aeron", "Is Aeron", "Is Aeron", 52.1000, -4.3500, "Caerwedros, Gwinionydd, Mabwynion and Is Coed", "Caerwedros, Gwinionydd, Mabwynion ac Is Coed"),
    ]),
    ("Dyfed", "Dyfed", [
        ("cantref-cemais-dyfed", "Cemais (Dyfed)", "Cemais (Dyfed)", 52.0250, -4.7900, "Uwch Nyfer and Is Nyfer", "Uwch Nyfer ac Is Nyfer"),
        ("cantref-pebidiog", "Pebidiog", "Pebidiog", 51.8800, -5.2000, "Mynyw and Pencaer", "Mynyw a Phencaer"),
        ("cantref-rhos-dyfed", "Rhos (Dyfed)", "Rhos (Dyfed)", 51.7800, -5.0300, "the land west of the Cleddau", "y tir i’r gorllewin o Gleddau"),
        ("cantref-daugleddau", "Daugleddau", "Daugleddau", 51.8200, -4.8300, "the land between the two Cleddau rivers", "y tir rhwng y ddwy Gleddau"),
        ("cantref-penfro", "Penfro", "Penfro", 51.6740, -4.9200, "Coed yr Haf and Maenor Bŷr", "Coed yr Haf a Maenor Bŷr"),
        ("cantref-gwarthaf", "Cantref Gwarthaf", "Cantref Gwarthaf", 51.8200, -4.6200, "eight commotes from Efelffre to Derllys", "wyth cwmwd o Efelffre i Dderllys"),
        ("cantref-emlyn", "Emlyn", "Emlyn", 52.0300, -4.4700, "Uwch Cuch and Is Cuch", "Uwch Cuch ac Is Cuch"),
    ]),
    ("Ystrad Tywi", "Ystrad Tywi", [
        ("cantref-mawr", "Cantref Mawr", "Y Cantref Mawr", 51.9500, -4.0200, "seven commotes, from Caeo and Mallaen to Maenor Deilo", "saith cwmwd, o Gaeo a Mallaen hyd Faenor Deilo"),
        ("cantref-bychan", "Cantref Bychan", "Y Cantref Bychan", 51.9950, -3.7950, "Hirfryn, Perfedd and Is Cennen", "Hirfryn, Perfedd ac Is Cennen"),
        ("cantref-eginog", "Cantref Eginog", "Cantref Eginog", 51.7400, -4.3100, "Gŵyr, Cydweli and Carnwyllion", "Gŵyr, Cydweli a Charnwyllion"),
    ]),
    ("Brycheiniog", "Brycheiniog", [
        ("cantref-selyf", "Cantref Selyf", "Cantref Selyf", 52.0300, -3.5000, "Selyf’s cantref in the north-west", "cantref Selyf yn y gogledd-orllewin"),
        ("cantref-tewdos", "Cantref Tewdos", "Cantref Tewdos", 51.9200, -3.4500, "Tewdos’s cantref round the Usk", "cantref Tewdos o gwmpas Wysg"),
        ("cantref-talgarth", "Cantref Talgarth", "Cantref Talgarth", 51.9950, -3.2300, "the eastern cantref of Brychan’s land", "cantref dwyreiniol tir Brychan"),
    ]),
    ("Morgannwg and Gwent", "Morgannwg a Gwent", [
        ("cantref-gorfynydd", "Gorfynydd", "Gorfynydd", 51.5000, -3.6500, "the land between Neath and Ogmore", "y tir rhwng Nedd ac Ogwr"),
        ("cantref-penychen", "Penychen", "Penychen", 51.4400, -3.3500, "the land from Ogmore to the Taff", "y tir o Ogwr i Daf"),
        ("cantref-breiniol", "Cantref Breiniol", "Cantref Breiniol", 51.5760, -3.2200, "the ‘privileged cantref’ between Taff and Rhymney", "y ‘cantref breiniol’ rhwng Taf a Rhymni"),
        ("cantref-gwynllwg", "Gwynllŵg", "Gwynllŵg", 51.5850, -2.9950, "Gwynllyw’s land between Rhymney and Usk", "tir Gwynllyw rhwng Rhymni ac Wysg"),
        ("cantref-gwent-is-coed", "Gwent Is Coed", "Gwent Is Coed", 51.6100, -2.7700, "Gwent below the wood, by Caerwent", "Gwent islaw’r coed, ger Caerwent"),
        ("cantref-gwent-uwch-coed", "Gwent Uwch Coed", "Gwent Uwch Coed", 51.8200, -3.0200, "Gwent above the wood, by Abergavenny", "Gwent uwchlaw’r coed, ger y Fenni"),
        ("cantref-ewias", "Ewias", "Ewias", 51.9500, -2.9500, "the hill land under the Black Mountains", "tir y bryniau dan y Mynydd Du"),
        ("cantref-ergyng", "Ergyng", "Ergyng", 51.9300, -2.7200, "the land by the Wye about Ariconium", "y tir ger Gwy o gwmpas Ariconium"),
    ]),
]

_LIC = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
        "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
        "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
        "CC0": "https://creativecommons.org/publicdomain/zero/1.0/", "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/"}

# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy) for places3.P()
PLACES, LINKS, PEOPLE, FIGS = [], {}, {}, {}
for _m in MODS:
    for _id, _r in _m.ROWS.items():
        PLACES.append((_id, _r["en"], _r["cy"], _r.get("era", "kings"), _r["lat"], _r["lon"], _r["year"], _r.get("ill", "crown"), "", _r["dEn"], _r["dCy"]))
        LINKS[_id] = [HUB] + [_l for _l in _r.get("links", []) if _l[0] != HUB[0]]
        if _r.get("people"):
            PEOPLE[_id] = list(_r["people"])
        if _r.get("photo"):
            _f, _ce, _cc, _cr = _r["photo"]
            _f = _f.replace("_", " ")
            _who, _lic = _cr.rsplit(", ", 1)
            FIGS[_id] = (_f, _who, _lic, _LIC[_lic], _ce, _cc)
WRITTEN = [_id for _m in MODS for _id in _m.ROWS]
