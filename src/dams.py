"""The dams and reservoirs of Wales (Ifan, 27 November 2026; the list is notes/dams-reservoirs-todo.md). Vyrnwy, Elan and
Celyn are in src/drowned.py and data.py; each new one goes here: its map entry in PLACES (places3.py adds it with P()),
its picture in FIGS (pictures.py), its links in LINKS (places3.py), and its fuller text in src/place_long_<era>_*.py.
"""
_C = "https://creativecommons.org/licenses/"
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")
_BY2 = ("CC BY 2.0", _C + "by/2.0")

# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("brianne", "Llyn Brianne", "Llyn Brianne", "modern", 52.1300, -3.7450, "1972", "arches", "",
  "The reservoir at the head of the Tywi, behind the tallest dam in Britain, built 1968 to 1972 to send water down the river to Swansea; Soar-y-Mynydd chapel stands at its head and Twm Siôn Cati’s cave below it.",
  "Y gronfa ddŵr ym mlaenau’r Tywi, y tu ôl i’r argae talaf ym Mhrydain, a godwyd rhwng 1968 a 1972 i anfon dŵr i lawr yr afon i Abertawe; saif capel Soar-y-Mynydd yn ei ben ac ogof Twm Siôn Cati islaw iddo."),
 ("eigiau", "Llyn Eigiau and the Dolgarrog Dam Disaster", "Llyn Eigiau a Thrychineb Argae Dolgarrog", "modern", 53.1650, -3.9120, "1911", "arches", "",
  "The lake under the Carneddau whose dam, built in 1911 for the Dolgarrog aluminium works, burst on 2 November 1925, breaking the Coedty dam below and killing sixteen people in Dolgarrog; with the Skelmorlie failure in Scotland that August, it led to the first dam-safety law for Great Britain.",
  "Y llyn dan y Carneddau y torrodd ei argae, a godwyd yn 1911 i waith alwminiwm Dolgarrog, ar 2 Tachwedd 1925, gan dorri argae Coedty islaw a lladd un ar bymtheg o bobl yn Nolgarrog; gyda methiant Skelmorlie yn yr Alban y mis Awst hwnnw, arweiniodd at y gyfraith gyntaf ar ddiogelwch argaeau i Brydain Fawr."),
 ("claerwen", "Claerwen", "Claerwen", "modern", 52.2660, -3.6650, "1952", "arches", "",
  "The last and greatest of the Elan Valley dams, built 1946 to 1952 by 470 men and faced in stone by Italian masons to match the Victorian dams below; opened by Queen Elizabeth II on 23 October 1952.",
  "Yr olaf a’r mwyaf o argaeau Cwm Elan, a godwyd rhwng 1946 a 1952 gan 470 o ddynion ac a wynebwyd â charreg gan seiri maen o’r Eidal i gyd-fynd â’r argaeau Fictoraidd islaw; agorwyd gan y Frenhines Elizabeth II ar 23 Hydref 1952."),
 ("clywedog", "Llyn Clywedog", "Llyn Clywedog", "modern", 52.4750, -3.6130, "1967", "arches", "",
  "The reservoir above Llanidloes, behind the tallest concrete dam in Britain, built 1963 to 1967 to keep the River Severn flowing in summer; farms of the valley lie under it, and the Bryntail lead mine below it.",
  "Y gronfa ddŵr uwchben Llanidloes, y tu ôl i’r argae concrit talaf ym Mhrydain, a godwyd rhwng 1963 a 1967 i gadw afon Hafren i lifo yn yr haf; mae ffermydd y cwm odano, a mwynglawdd plwm Bryntail islaw iddo."),
 ("brenig", "Llyn Brenig", "Llyn Brenig", "modern", 53.0780, -3.5350, "1976", "arches", "",
  "The lake on Mynydd Hiraethog made 1973 to 1976 to keep the Dee flowing; fifty sites were dug first, and its Bronze Age cairns, Hen Ddinbych and the summer houses of the hafotai can be walked on the archaeology trail.",
  "Y llyn ar Fynydd Hiraethog a wnaed rhwng 1973 a 1976 i gadw Dyfrdwy i lifo; cloddiwyd hanner cant o safleoedd yn gyntaf, a gellir cerdded at ei garneddau o Oes yr Efydd, Hen Ddinbych a thai haf yr hafotai ar y llwybr archaeoleg."),
]

_DRV = ("story-drowned-valleys.html", "Water and the drowned valleys: from Vyrnwy and Cwm Elan to Capel Celyn",
        "Dŵr a’r cymoedd a foddwyd: o Efyrnwy a Chwm Elan i Gapel Celyn")
_HUB = ("dams-and-reservoirs.html", "Dams and Reservoirs of Wales", "Argaeau a Chronfeydd Dŵr Cymru")
LINKS = {
 "brianne": [_HUB, _DRV, ("town-llandovery.html", "Llandovery", "Llanymddyfri"), ("town-tregaron.html", "Tregaron", "Tregaron"),
             ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan"), ("place-vyrnwy.html", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn")],
 "claerwen": [_HUB, _DRV, ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan"), ("town-rhayader.html", "Rhayader", "Rhaeadr Gwy"),
              ("place-brianne.html", "Llyn Brianne", "Llyn Brianne"), ("place-vyrnwy.html", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn")],
 "clywedog": [_HUB, _DRV, ("town-llanidloes.html", "Llanidloes", "Llanidloes"), ("place-celyn.html", "Capel Celyn and Tryweryn", "Capel Celyn a Thryweryn"),
              ("place-claerwen.html", "Claerwen", "Claerwen"), ("place-brianne.html", "Llyn Brianne", "Llyn Brianne")],
 "brenig": [_HUB, _DRV, ("town-denbigh.html", "Denbigh", "Dinbych"), ("place-celyn.html", "Capel Celyn and Tryweryn", "Capel Celyn a Thryweryn"),
            ("place-eigiau.html", "Llyn Eigiau and the Dolgarrog dam disaster", "Llyn Eigiau a thrychineb argae Dolgarrog"), ("place-clywedog.html", "Llyn Clywedog", "Llyn Clywedog")],
 "eigiau": [_HUB, ("town-llanrwst.html", "Llanrwst", "Llanrwst"), ("town-conwy.html", "Conwy", "Conwy"), ("town-trefriw.html", "Trefriw", "Trefriw"),
            ("place-brenig.html", "Llyn Brenig", "Llyn Brenig"), ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan")],
}
PEOPLE = {"brianne": ["twm-sion-cati", "henry-richard"]}

# (file on Wikimedia Commons, by, licence name, licence url, caption EN, caption CY, width, height); filled from the PC's Commons research
FIGS = {
 "brianne": ("Llyn Brianne Dam - geograph.org.uk - 5727072.jpg", "Peter Jeffery", *_SA2,
             "The Llyn Brianne dam, a hill of rock with a clay core, with its long spillway and the water let out to the Tywi below",
             "Argae Llyn Brianne, bryn o graig â chraidd o glai, gyda’i orlifan hir a’r dŵr a ollyngir i’r Tywi islaw", 3598, 2399),
 "claerwen": ("Claerwen Dam from below (53376113084).jpg", "Charlie Marshall", *_BY2,
              "The Claerwen dam from below, with the lake pouring over its stone face in a white curtain",
              "Argae Claerwen oddi isod, gyda’r llyn yn tywallt dros ei wyneb carreg yn llen wen", 6720, 4480),
 "clywedog": ("Clywedog Dam - geograph.org.uk - 2040363.jpg", "Nigel Davies", *_SA2,
              "The Clywedog dam, its concrete buttresses curving across the valley, with the lake behind",
              "Argae Clywedog, ei ategion concrit yn crymu ar draws y cwm, gyda’r llyn y tu ôl iddo", 2100, 1400),
 "brenig": ("Llyn Brenig - geograph.org.uk - 53137.jpg", "Dot Potter", *_SA2,
            "Llyn Brenig on Mynydd Hiraethog, seen from the nature trail on its western shore",
            "Llyn Brenig ar Fynydd Hiraethog, o’r llwybr natur ar ei lan orllewinol", 512, 384),
 "eigiau": ("The breached Cwm Eigiau dam - geograph.org.uk - 3127183.jpg", "Philip Halling", *_SA2,
            "The broken wall of the Eigiau dam under the Carneddau, with the channel the water cut in 1925",
            "Mur toredig argae Eigiau dan y Carneddau, gyda’r sianel a dorrodd y dŵr yn 1925", 1024, 680),
}
