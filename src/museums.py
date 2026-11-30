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
