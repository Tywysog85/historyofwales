"""The dams and reservoirs of Wales (Ifan, 27 November 2026; the list is notes/dams-reservoirs-todo.md). Vyrnwy, Elan and
Celyn are in src/drowned.py and data.py; each new one goes here: its map entry in PLACES (places3.py adds it with P()),
its picture in FIGS (pictures.py), its links in LINKS (places3.py), and its fuller text in src/place_long_<era>_*.py.
"""
_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")

# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("brianne", "Llyn Brianne", "Llyn Brianne", "modern", 52.1300, -3.7450, "1972", "arches", "",
  "The reservoir at the head of the Tywi, behind the tallest dam in Britain, built 1968 to 1972 to send water down the river to Swansea; Soar-y-Mynydd chapel stands at its head and Twm Siôn Cati’s cave below it.",
  "Y gronfa ddŵr ym mlaenau’r Tywi, y tu ôl i’r argae talaf ym Mhrydain, a godwyd rhwng 1968 a 1972 i anfon dŵr i lawr yr afon i Abertawe; saif capel Soar-y-Mynydd yn ei ben ac ogof Twm Siôn Cati islaw iddo."),
]

_DRV = ("story-drowned-valleys.html", "Water and the drowned valleys: from Vyrnwy and Cwm Elan to Capel Celyn",
        "Dŵr a’r cymoedd a foddwyd: o Efyrnwy a Chwm Elan i Gapel Celyn")
_HUB = ("dams-and-reservoirs.html", "Dams and Reservoirs of Wales", "Argaeau a Chronfeydd Dŵr Cymru")
LINKS = {
 "brianne": [_HUB, _DRV, ("town-llandovery.html", "Llandovery", "Llanymddyfri"), ("town-tregaron.html", "Tregaron", "Tregaron"),
             ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan"), ("place-vyrnwy.html", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn")],
}
PEOPLE = {"brianne": ["twm-sion-cati", "henry-richard"]}

# (file on Wikimedia Commons, by, licence name, licence url, caption EN, caption CY, width, height); filled from the PC's Commons research
FIGS = {
 "brianne": ("Llyn Brianne Dam - geograph.org.uk - 5727072.jpg", "Peter Jeffery", *_SA2,
             "The Llyn Brianne dam, a hill of rock with a clay core, with its long spillway and the water let out to the Tywi below",
             "Argae Llyn Brianne, bryn o graig â chraidd o glai, gyda’i orlifan hir a’r dŵr a ollyngir i’r Tywi islaw", 3598, 2399),
}
