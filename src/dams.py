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
 ("electric-mountain", "Dinorwig, the Electric Mountain", "Dinorwig, y Mynydd Trydan", "modern", 53.1177, -4.1023, "1984", "arches", "",
  "A pumped-storage power station of 1,728 megawatts built inside Elidir Fawr between 1974 and 1984, in the old Dinorwig slate quarry above Llyn Peris.",
  "Gorsaf bŵer storio drwy bwmpio o 1,728 megawat a godwyd y tu mewn i Elidir Fawr rhwng 1974 a 1984, yn hen chwarel lechi Dinorwig uwchben Llyn Peris."),
 ("nant-y-moch", "Nant-y-moch and the Rheidol Scheme", "Nant-y-moch a Chynllun Rheidol", "modern", 52.4600, -3.8338, "1964", "arches", "",
  "The buttressed concrete dam at the head of the Rheidol hydro-electric scheme on Pumlumon, opened in 1964, with the memorial to Owain Glyndŵr’s victory at Hyddgen in 1401 beside it.",
  "Yr argae concrit â bwtresi ar ben cynllun trydan dŵr Rheidol ar Bumlumon, a agorwyd yn 1964, gyda’r gofeb i fuddugoliaeth Owain Glyndŵr yn Hyddgen yn 1401 wrth ei ochr."),
 ("trawsfynydd", "Llyn Trawsfynydd", "Llyn Trawsfynydd", "modern", 52.9206, -3.9730, "1928", "arches", "", "A lake made in the 1920s for the Maentwrog hydro-electric station, beside the Roman fort of Tomen y Mur, Hedd Wyn’s Yr Ysgwrn and Britain’s only inland nuclear power station.", "Llyn a wnaed yn y 1920au ar gyfer gorsaf drydan dŵr Maentwrog, wrth gaer Rufeinig Tomen y Mur, Yr Ysgwrn Hedd Wyn ac unig atomfa fewndirol Prydain."),
 ("ffestiniog-stwlan", "Ffestiniog Pumped Storage: Llyn Stwlan", "Storfa Bwmp Ffestiniog: Llyn Stwlan", "modern", 52.9807, -3.9884, "1963", "arches", "", "Britain’s first major pumped storage power station, opened in 1963, with the buttressed Stwlan dam high on Moelwyn Mawr and the lower lake at Tanygrisiau.", "Gorsaf bŵer storfa bwmp fawr gyntaf Prydain, a agorwyd yn 1963, ag argae bwtresog Stwlan yn uchel ar y Moelwyn Mawr a’r llyn isaf yn Nhanygrisiau."),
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
 "electric-mountain": [_HUB, ("town-llanberis.html", "Llanberis", "Llanberis"), ("place-slate-museum.html", "The National Slate Museum", "Amgueddfa Lechi Cymru"),
              ("place-dolbadarn.html", "Dolbadarn Castle", "Castell Dolbadarn"), ("place-eigiau.html", "Llyn Eigiau and the Dolgarrog dam disaster", "Llyn Eigiau a thrychineb argae Dolgarrog")],
 "nant-y-moch": [_HUB, ("town-aberystwyth.html", "Aberystwyth", "Aberystwyth"), ("event-victory-at-hyddgen.html", "Owain Glyndŵr’s victory at Hyddgen, 1401", "Buddugoliaeth Owain Glyndŵr yn Hyddgen, 1401"),
                 ("place-clywedog.html", "Llyn Clywedog", "Llyn Clywedog"), ("place-claerwen.html", "Claerwen", "Claerwen")],
 "trawsfynydd": [_HUB, ("town-trawsfynydd.html", "Trawsfynydd", "Trawsfynydd"), ("person-hedd-wyn.html", "Hedd Wyn", "Hedd Wyn"), ("place-tomenymur.html", "Tomen y Mur", "Tomen y Mur"),
                 ("place-ffestiniog-stwlan.html", "Ffestiniog pumped storage", "Storfa bwmp Ffestiniog")],
 "ffestiniog-stwlan": [_HUB, ("town-blaenau-ffestiniog.html", "Blaenau Ffestiniog", "Blaenau Ffestiniog"), ("place-electric-mountain.html", "Dinorwig, the Electric Mountain", "Dinorwig, y Mynydd Trydan"),
                       ("place-trawsfynydd.html", "Llyn Trawsfynydd", "Llyn Trawsfynydd")],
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
 "electric-mountain": ("Dinorwig Power Station.jpg", "Denis Egan", *_BY2,
              "The Dinorwig power station above Llyn Peris, in the old slate quarry on Elidir Fawr",
              "Gorsaf bŵer Dinorwig uwchben Llyn Peris, yn yr hen chwarel lechi ar Elidir Fawr", 1500, 1004),
 "nant-y-moch": ("The Nant-y-moch dam - geograph.org.uk - 2468237.jpg", "David Purchase", *_SA2,
                 "The Nant-y-moch dam on Pumlumon, at the head of the Rheidol scheme",
                 "Argae Nant-y-moch ar Bumlumon, ym mhen cynllun Rheidol", 2592, 1944),
 "trawsfynydd": ("Argae Trawsfynydd - Trawsfynydd Dam - geograph.org.uk - 3884800.jpg", "Ian Medcalf", *_SA2,
                 "The Trawsfynydd dam across the Afon Prysor, at the north end of the lake",
                 "Argae Trawsfynydd ar draws Afon Prysor, ym mhen gogleddol y llyn", 3264, 2448),
 "ffestiniog-stwlan": ("Looking across Llyn Stwlan to Moelwyn Bach - geograph.org.uk - 4436243.jpg", "David Medcalf", *_SA2,
                       "Llyn Stwlan high under the Moelwynion, the upper lake of the Ffestiniog pumped storage scheme",
                       "Llyn Stwlan yn uchel dan y Moelwynion, llyn uchaf cynllun storfa bwmp Ffestiniog", 1600, 1200),
}
