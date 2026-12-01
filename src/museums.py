"""The museums of Wales (Ifan, 29 November 2026: "Yes do the main ones Monday then the rest depends on usage"). The hub is
src/museumshub.py (museums.html, in the Menu under Places and Maps). New museum place pages go here: the map entry in
PLACES (places3.py adds it with P()), the links in LINKS, the people in PEOPLE, the picture in PAGE_PICS (pictures.py),
and the fuller text in a src/place_long_<era>_*.py file (the era must match). Museums already on the site under other
ids (stfagans, bigpit, margam, waterfront-museum, wool-museum, newtown-textile-museum) are only linked from the hub.
"""
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("slate-museum", "The National Slate Museum, Llanberis", "Amgueddfa Lechi Cymru, Llanberis", "modern", 53.1206, -4.1146, "1972", "slate", "",
  "The Victorian workshops of the Dinorwig quarry at Gilfach Ddu, saved by the quarry’s own engineer when it closed in 1969, with the largest working water-wheel on mainland Britain and the slate-splitters who tell how Welsh slate roofed the world.",
  "Gweithdai Fictoraidd chwarel Dinorwig yng Ngilfach Ddu, a achubwyd gan beiriannydd y chwarel ei hun pan gaeodd yn 1969, gyda’r olwyn ddŵr weithredol fwyaf ar dir mawr Prydain a’r holltwyr sy’n adrodd sut y toeodd llechi Cymru’r byd."),
 ("national-museum-cardiff", "National Museum Cardiff", "Amgueddfa Genedlaethol Caerdydd", "modern", 51.4859, -3.1774, "1922", "senedd", "",
  "The first of the national museums of Wales, founded in 1907 and opened in Cathays Park in 1922: the Davies sisters’ Impressionists, five hundred years of art, the Evolution of Wales and the largest leatherback turtle ever found.",
  "Y gyntaf o amgueddfeydd cenedlaethol Cymru, a sefydlwyd yn 1907 ac a agorwyd ym Mharc Cathays yn 1922: Argraffiadwyr y chwiorydd Davies, pum can mlynedd o gelf, Esblygiad Cymru a’r crwban lledraidd mwyaf a gafwyd erioed."),
]

HUB = ("museums.html", "The Museums of Wales", "Amgueddfeydd Cymru")
LINKS = {
 "slate-museum": [HUB, ("place-dinorwig.html", "The Slate Landscape and the Dinorwig quarry", "Tirwedd y Llechi a chwarel Dinorwig"),
                  ("event-the-slate-museum-opens-at-llanberis.html", "The slate museum opens at Llanberis, 1972", "Agor yr amgueddfa lechi yn Llanberis, 1972"),
                  ("story-slate-roofing-the-world.html", "How Welsh slate roofed the world", "Sut y toeodd llechi Cymru’r byd"),
                  ("town-llanberis.html", "Llanberis", "Llanberis")],
 "national-museum-cardiff": [HUB, ("event-national-library-and-museum.html", "The National Library and Museum are founded, 1907", "Sefydlu’r Llyfrgell a’r Amgueddfa Genedlaethol, 1907"),
                             ("place-stfagans.html", "St Fagans National Museum of History", "Sain Ffagan Amgueddfa Werin Cymru"),
                             ("town-cardiff.html", "Cardiff", "Caerdydd")],
}
PEOPLE = {"slate-museum": ["arafon"], "national-museum-cardiff": ["gwendoline-margaret-davies"]}

# page -> picture from the site's gallery (src/gallery_photos.py)
PAGE_PICS = {"place-slate-museum.html": "g:indu-gilfach-ddu", "place-national-museum-cardiff.html": "g:buil-national-museum",
             "museums.html": "g:buil-national-museum"}

# More museums (1 December 2026, Ifan: "Do these now to get them done"): the Roman Legion Museum, Swansea Museum and Tenby
# Museum (text in src/place_long_industrial_g.py), the National Library and Oriel Ynys Môn (src/place_long_modern_e.py).
# Each text file ends with ROWS, the short data for the map, the links, the people and the picture; it is wired in here.
import place_long_industrial_g as _MI
import place_long_modern_e as _MM

_ILL = {"roman-legion-museum": "stone", "swansea-museum": "arches", "tenby-museum": "castle",
        "national-library-of-wales": "book", "oriel-ynys-mon": "harp"}
FIGS = {}  # place id -> (file, author, licence, licence url, caption en, caption cy); src/pictures.py adds them
_LIC = {"CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/", "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/",
        "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/",
        "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/",
        "CC0": "https://creativecommons.org/publicdomain/zero/1.0/", "Public domain": "https://creativecommons.org/publicdomain/mark/1.0/"}
for _mod, _era in ((_MI, "industrial"), (_MM, "modern")):
    for _id, _r in _mod.ROWS.items():
        if _id == "national-library-of-wales":  # the Library already has its place, "library" (src/more.py); its new text is LONG["library"]
            LIBRARY_LINKS = [_l for _l in _r.get("links", []) if _l[0] != HUB[0]]
            continue
        PLACES.append((_id, _r["en"], _r["cy"], _era, _r["lat"], _r["lon"], _r["year"], _ILL.get(_id, "book"), "", _r["dEn"], _r["dCy"]))
        LINKS[_id] = [HUB] + [_l for _l in _r.get("links", []) if _l[0] != HUB[0]]
        if _r.get("people"):
            PEOPLE[_id] = list(_r["people"])
        _f, _ce, _cc, _cr = _r["photo"]
        _who, _lic = _cr.rsplit(", ", 1)
        FIGS[_id] = (_f, _who, _lic, _LIC[_lic], _ce, _cc)
