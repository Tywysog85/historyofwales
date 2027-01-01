# The Eisteddfod: from Cardigan 1176 to the National of today, and every town that has welcomed it. A long read at
# /en/long-reads/eisteddfod and /cy/erthyglau/eisteddfod (CY_NAMES in src/routes.py), asked for by Ifan on 18 November 2026.
# The text is in src/eisteddfod_en.py and src/eisteddfod_cy.py (paragraph for paragraph). The site's seven Eisteddfod event
# pages (1176, Carmarthen, Caerwys, Corwen, the National, Llangollen International) are linked, not repeated.
# features.py adds STORY; cites.py adds CITES; build.py adds REFS and, in story_page(), the map and table (figs()).
# pictures.py adds TOP.
#
# Checked 18 November 2026. The year list is the Eisteddfod's own (eisteddfod.wales/node/1428 and its Welsh twin,
# 1880 to 2026), with 1861 to 1868 from the National Museum; both were read in full through Ifan's PC (the cloud cannot
# reach them). Slips in the Welsh list were put right (1970 "Cyfffiniau (Ammanford)", 1994 "Castellnewdd", 2002
# "Ty Ddewi", 2023 "Llyn"). What the brief had that could not be sourced, and was left out or changed:
#  - "the 18th-century almanac eisteddfodau": no source to hand ties the eisteddfodau to the almanacs. The page tells
#    of the tavern eisteddfodau (National Museum) and of Jonathan Hughes, whose songs filled the almanacs (DWB).
#  - the National Eisteddfod Association of 1880 is not named: the page says only that the National began again at
#    Caernarfon in 1880 and has been held every year since but three, as the Eisteddfod's list shows.
#  - 1940: the Eisteddfod lists Mountain Ash (radio); the BBC's Canrif o Brifwyl says it was meant for Bridgend. The text
#    says only that the festival could not be held and was saved as a radio Eisteddfod.
#  - Ab Ithel and Iolo are written of as what they gave Wales (EDITORIAL.md); the critics quoted by the DWB and the
#    museum are left out, and so is the Madog essay of 1858.
from refs import P as _O, B as _B, W as _W
from eisteddfod_en import P as _EN
from eisteddfod_cy import P as _CY

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/deed.en")
_BY4 = ("CC BY 4.0", _C + "by/4.0")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page: the Eisteddfod field from the air, Llŷn and Eifionydd, 2023
TOP = "Eisteddfod Genedlaethol Cymru Llŷn ac Eifionydd 2023 o'r awyr 15.jpg"
TOP_CREDIT = ("Llywelyn2000", "CC BY-SA 4.0", _C + "by-sa/4.0",
              "The National Eisteddfod from the air, Llŷn and Eifionydd, 2023",
              "Yr Eisteddfod Genedlaethol o’r awyr, Llŷn ac Eifionydd, 2023")

# The same pictures as the Eisteddfod event pages (src/event_long_*.py), and gallery ids (src/gallery_photos.py)
FIGS = {
    "greig": _f("Cardigan Castle (1131029).jpg", "J. Greig", _CC0,
                "Cardigan Castle in an old engraving, where the Lord Rhys held the first eisteddfod on record in 1176. From the National Library of Wales.",
                "Castell Aberteifi mewn hen ysgythriad, lle cynhaliodd yr Arglwydd Rhys yr eisteddfod gyntaf ar gof yn 1176. O’r Llyfrgell Genedlaethol.", 1000, 728),
    "gate": _f("Prif borth Castell Caerfyrddin 03.JPG", "Llywelyn2000", _SA3,
               "The main gateway of Carmarthen Castle", "Prif borth castell Caerfyrddin", 4272, 2848),
    "metres": _f("Hypynt.jpg", "John Jones (Pyll)", _PD,
                 "Two of the twenty-four strict metres of Welsh poetry, from a 19th-century book",
                 "Dau o’r pedwar mesur ar hugain, o lyfr o’r bedwaredd ganrif ar bymtheg", 361, 349),
    "square": _f("Caerwys Town Square.jpg", "George Lloyd", _SA2, "The town square at Caerwys", "Sgwâr y dref yng Nghaerwys", 640, 480),
    "myfyr": _f("Portrait of Owain Jones, Myfyr (4670959).jpg", "Unknown artist", _PD,
                "Owain Myfyr, the life and soul of the Gwyneddigion, from the Welsh Portrait Collection at the National Library of Wales",
                "Owain Myfyr, enaid y Gwyneddigion, o Gasgliad Portreadau Cymreig y Llyfrgell Genedlaethol", 881, 1055),
    "ticket": _f("1860 National Eisteddfod Ticket.jpg", "Unknown printer", _PD,
                 "A ticket for the first National Eisteddfod, Aberdare, 1861", "Tocyn i’r Eisteddfod Genedlaethol gyntaf, Aberdâr, 1861", 404, 327),
    "chair": _f("Cadair Ddu Wrecsam.jpg", "From O. M. Edwards, 1899", _PD,
                "The Black Chair of the Wrexham National Eisteddfod of 1876, from a book by O. M. Edwards",
                "Cadair Ddu Eisteddfod Genedlaethol Wrecsam 1876, o lyfr gan O. M. Edwards", 617, 396),
    "pavilion": _f("Bangor National Eisteddfod field and pavilion in 1971 (1571374).jpg", "Geoff Charles", _SA4,
                   "The Eisteddfod field and pavilion at Bangor, 1971, photographed by Geoff Charles",
                   "Maes a phafiliwn yr Eisteddfod ym Mangor, 1971, wedi’u tynnu gan Geoff Charles", 1828, 1200),
    "urdd": _f("Urdd Eisteddfod, Merionethshire (1505582).jpg", "Geoff Charles", _SA4,
               "An Urdd Eisteddfod in Meirionnydd, photographed by Geoff Charles",
               "Eisteddfod yr Urdd ym Meirionnydd, wedi’i thynnu gan Geoff Charles", 1650, 1250),
    "first": _f("First International Eisteddfod at Llangollen, 1947 (1459771).jpg", "Geoff Charles", _SA4,
                "The first International Eisteddfod at Llangollen, 1947, photographed by Geoff Charles",
                "Yr Eisteddfod Ryngwladol gyntaf yn Llangollen, 1947, wedi’i thynnu gan Geoff Charles", 1755, 1180),
    "aerial": _f("Eisteddfod Genedlaethol Cymru Llŷn ac Eifionydd 2023 o'r awyr 15.jpg", "Llywelyn2000", _SA4,
                 "The Maes of the National Eisteddfod from the air, Llŷn and Eifionydd, 2023",
                 "Maes yr Eisteddfod Genedlaethol o’r awyr, Llŷn ac Eifionydd, 2023", 3840, 2160),
    "puppet": _f("Pyped yr Arglwydd Rhys.jpg", "Els Pam Pels", _BY4,
                 "The giant puppet of the Lord Rhys at the National Eisteddfod of 2026, 850 years after his eisteddfod",
                 "Pyped anferth yr Arglwydd Rhys yn Eisteddfod Genedlaethol 2026, 850 mlynedd wedi ei eisteddfod ef", 3456, 5184),
    "iolo": "person-iolo-morganwg",
    "cynan": "druid-cynan-1952",
    "heddwyn": "person-hedd-wyn",
}

STORY = dict(id="eisteddfod", era="revival", art="gorsedd", mins=13, figs=FIGS,
  people=["yr-arglwydd-rhys", "iolo-morganwg", "hedd-wyn", "ifan-ab-owen-edwards", "owain-myfyr", "dafydd-ab-edmwnd", "tudur-aled", "twm-or-nant", "t-h-parry-williams"],
  events=["The first eisteddfod", "The Carmarthen eisteddfod", "The Caerwys eisteddfod", "The Corwen eisteddfod", "The National Eisteddfod", "The Llangollen International Eisteddfod"],
  links=[("story-joseph-jenkins-welsh-swagman.html", "Joseph Jenkins, the Welsh Swagman", "Joseph Jenkins, y Swagman o Gymro"),
         ("event-the-first-eisteddfod.html", "The first eisteddfod, Cardigan 1176", "Yr eisteddfod gyntaf, Aberteifi 1176"),
         ("event-the-carmarthen-eisteddfod.html", "The Carmarthen eisteddfod", "Eisteddfod Caerfyrddin"),
         ("event-the-caerwys-eisteddfod.html", "The Caerwys eisteddfod", "Eisteddfod Caerwys"),
         ("event-the-corwen-eisteddfod.html", "The Corwen eisteddfod, 1789", "Eisteddfod Corwen, 1789"),
         ("event-the-national-eisteddfod.html", "The National Eisteddfod", "Yr Eisteddfod Genedlaethol"),
         ("event-the-llangollen-international-eisteddfod.html", "The Llangollen International Eisteddfod", "Eisteddfod Ryngwladol Llangollen"),
         ("story-iolo.html", "Iolo Morganwg, the Bard of Liberty", "Iolo Morganwg, Bardd Rhyddid")],
  en="The Eisteddfod: from Cardigan Castle to the National",
  cy="Yr Eisteddfod: o Gastell Aberteifi i’r Genedlaethol",
  sumEn="Two chairs at Cardigan Castle at Christmas 1176 began what is now probably the largest travelling festival of its kind in Europe. Carmarthen and Caerwys, the tavern eisteddfodau, the Gwyneddigion, Iolo Morganwg and the Gorsedd, the Ivy Bush, Llangollen 1858, the Chair and the Crown, the Urdd and Llangollen International, and every home of the National Eisteddfod, year by year, on a map.",
  sumCy="Dwy gadair yng Nghastell Aberteifi adeg Nadolig 1176 a ddechreuodd yr hyn sydd heddiw, yn ôl pob tebyg, yr ŵyl deithiol fwyaf o’i bath yn Ewrop. Caerfyrddin a Chaerwys, eisteddfodau’r tafarnau, y Gwyneddigion, Iolo Morganwg a’r Orsedd, y Llwyn Iorwg, Llangollen 1858, y Gadair a’r Goron, yr Urdd ac Eisteddfod Ryngwladol Llangollen, a phob cartref i’r Eisteddfod Genedlaethol, flwyddyn wrth flwyddyn, ar fap.",
  pEn=_EN, pCy=_CY)


# ---------------------------------------------------------------- where the National Eisteddfod has been
YEARS = [  # (year, as the Eisteddfod lists it in English, in Welsh, place key or None)
    (1861, 'Aberdare', 'Aberdâr', 'aberdare'),
    (1862, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1863, 'Swansea', 'Abertawe', 'swansea'),
    (1864, 'Llandudno', 'Llandudno', 'llandudno'),
    (1865, 'Aberystwyth', 'Aberystwyth', 'aberystwyth'),
    (1866, 'Chester', 'Caer', 'chester'),
    (1867, 'Carmarthen', 'Caerfyrddin', 'carmarthen'),
    (1868, 'Ruthin', 'Rhuthun', 'ruthin'),
    (1880, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1881, 'Merthyr Tydfil', 'Merthyr Tydful', 'merthyr-tydfil'),
    (1882, 'Denbigh', 'Dinbych', 'denbigh'),
    (1883, 'Cardiff', 'Caerdydd', 'cardiff'),
    (1884, 'Liverpool', 'Lerpwl', 'liverpool'),
    (1885, 'Aberdare', 'Aberdâr', 'aberdare'),
    (1886, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1887, 'London', 'Llundain', 'london'),
    (1888, 'Wrexham', 'Wrecsam', 'wrexham'),
    (1889, 'Brecon', 'Aberhonddu', 'brecon'),
    (1890, 'Bangor', 'Bangor', 'bangor'),
    (1891, 'Swansea', 'Abertawe', 'swansea'),
    (1892, 'Rhyl', 'Rhyl', 'rhyl'),
    (1893, 'Pontypridd', 'Pontypridd', 'pontypridd'),
    (1894, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1895, 'Llanelli', 'Llanelli', 'llanelli'),
    (1896, 'Llandudno', 'Llandudno', 'llandudno'),
    (1897, 'Newport', 'Casnewydd', 'newport'),
    (1898, 'Blaenau Ffestiniog', 'Blaenau Ffestiniog', 'blaenau-ffestiniog'),
    (1899, 'Cardiff', 'Caerdydd', 'cardiff'),
    (1900, 'Liverpool', 'Lerpwl', 'liverpool'),
    (1901, 'Merthyr Tydfil', 'Merthyr Tydful', 'merthyr-tydfil'),
    (1902, 'Bangor', 'Bangor', 'bangor'),
    (1903, 'Llanelli', 'Llanelli', 'llanelli'),
    (1904, 'Rhyl', 'Rhyl', 'rhyl'),
    (1905, 'Mountain Ash', 'Aberpennar', 'mountain-ash'),
    (1906, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1907, 'Swansea', 'Abertawe', 'swansea'),
    (1908, 'Llangollen', 'Llangollen', 'llangollen'),
    (1909, 'London', 'Llundain', 'london'),
    (1910, 'Colwyn Bay', 'Bae Colwyn', 'colwyn-bay'),
    (1911, 'Carmarthen', 'Caerfyrddin', 'carmarthen'),
    (1912, 'Wrexham', 'Wrecsam', 'wrexham'),
    (1913, 'Abergavenny', 'Y Fenni', 'abergavenny'),
    (1914, 'No Eisteddfod (First World War)', 'Dim Eisteddfod (Rhyfel Byd Cyntaf)', None),
    (1915, 'Bangor', 'Bangor', 'bangor'),
    (1916, 'Aberystwyth', 'Aberystwyth', 'aberystwyth'),
    (1917, 'Birkenhead', 'Penbedw', 'birkenhead'),
    (1918, 'Neath', 'Castellnedd', 'neath'),
    (1919, 'Corwen', 'Corwen', 'corwen'),
    (1920, 'Barry', 'Y Barri', 'barry'),
    (1921, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1922, 'Ammanford', 'Rhydaman', 'ammanford'),
    (1923, 'Mold', 'Yr Wyddgrug', 'mold'),
    (1924, 'Pontypool', 'Pontypwl', 'pontypool'),
    (1925, 'Pwllheli', 'Pwllheli', 'pwllheli'),
    (1926, 'Swansea', 'Abertawe', 'swansea'),
    (1927, 'Holyhead', 'Caergybi', 'holyhead'),
    (1928, 'Treorchy', 'Treorci', 'treorchy'),
    (1929, 'Liverpool', 'Lerpwl', 'liverpool'),
    (1930, 'Llanelli', 'Llanelli', 'llanelli'),
    (1931, 'Bangor', 'Bangor', 'bangor'),
    (1932, 'Aberavon', 'Aberafan', 'aberavon'),
    (1933, 'Wrexham', 'Wrecsam', 'wrexham'),
    (1934, 'Neath', 'Castellnedd', 'neath'),
    (1935, 'Caernarfon', 'Caernarfon', 'caernarfon'),
    (1936, 'Fishguard', 'Abergwaun', 'fishguard'),
    (1937, 'Machynlleth', 'Machynlleth', 'machynlleth'),
    (1938, 'Cardiff', 'Caerdydd', 'cardiff'),
    (1939, 'Denbigh', 'Dinbych', 'denbigh'),
    (1940, 'Mountain Ash: a radio Eisteddfod, because of the Second World War', 'Aberpennar: Eisteddfod Radio oherwydd yr Ail Ryfel Byd', 'mountain-ash'),
    (1941, 'Old Colwyn', 'Hen Golwyn', 'oldcolwyn'),
    (1942, 'Cardigan', 'Aberteifi', 'cardigan'),
    (1943, 'Bangor', 'Bangor', 'bangor'),
    (1944, 'Llandybie', 'Llandybie', 'llandybie'),
    (1945, 'Rhos', 'Rhos', 'rhosllannerchrugog'),
    (1946, 'Mountain Ash', 'Aberpennar', 'mountain-ash'),
    (1947, 'Colwyn Bay and District', "Bae Colwyn a’r Cyffiniau", 'colwyn-bay'),
    (1948, 'Bridgend', 'Pen-y-bont', 'bridgend'),
    (1949, 'Dolgellau and District', "Dolgellau a’r Cyffiniau", 'dolgellau'),
    (1950, 'Caerphilly', 'Caerffili', 'caerphilly'),
    (1951, 'Llanrwst and District', "Llanrwst a’r Cyffiniau", 'llanrwst'),
    (1952, 'Aberystwyth', 'Aberystwyth', 'aberystwyth'),
    (1953, 'Rhyl and District', "Rhyl a’r Cyffiniau", 'rhyl'),
    (1954, 'Ystradgynlais and District', "Ystradgynlais a’r Cyffiniau", 'ystradgynlais'),
    (1955, 'Pwllheli and District', "Pwllheli a’r Cyffiniau", 'pwllheli'),
    (1956, 'Aberdare and District', "Aberdâr a’r Cyffiniau", 'aberdare'),
    (1957, 'Anglesey (Llangefni)', 'Ynys Môn (Llangefni)', 'llangefni'),
    (1958, 'Ebbw Vale and District', "Glyn Ebwy a’r Fro", 'ebbw-vale'),
    (1959, 'Caernarfon and Gwyrfai District', 'Caernarfon a Bro Gwyrfai', 'caernarfon'),
    (1960, 'Cardiff', 'Caerdydd', 'cardiff'),
    (1961, 'Dyffryn Maelor (Rhosllanerchrugog)', 'Dyffryn Maelor (Rhosllanerchrugog)', 'rhosllannerchrugog'),
    (1962, 'Llanelli and District', "Llanelli a’r Cyffiniau", 'llanelli'),
    (1963, 'Llandudno and District', "Llandudno a’r Cyffiniau", 'llandudno'),
    (1964, 'Swansea and District', "Abertawe a’r Cyffiniau", 'swansea'),
    (1965, 'Montgomeryshire (Newtown)', 'Sir Drefaldwyn (Y Drenewydd)', 'newtown'),
    (1966, 'Aberavon and District', "Aberafan a’r Cyffiniau", 'aberavon'),
    (1967, 'Meirionethshire, Y Bala', 'Y Bala', 'bala'),
    (1968, 'Barry and District', "Y Barri a’r Cyffiniau", 'barry'),
    (1969, 'Flint', 'Fflint', 'flint'),
    (1970, 'Ammanford and District (Ammanford)', "Rhydaman a’r Cyffiniau (Rhydaman)", 'ammanford'),
    (1971, 'Bangor and District (Bangor)', "Bangor a’r Cyffiniau (Bangor)", 'bangor'),
    (1972, 'Pembrokeshire, Haverfordwest', 'Sir Benfro, Hwlffordd', 'haverfordwest'),
    (1973, 'Vale of Clwyd (Ruthin)', 'Dyffryn Clwyd (Rhuthun)', 'ruthin'),
    (1974, 'Bro Myrddin (Carmarthen)', 'Bro Myrddin (Caerfyrddin)', 'carmarthen'),
    (1975, 'Bro Dwyfor (Cricieth)', 'Bro Dwyfor (Cricieth)', 'criccieth'),
    (1976, 'Cardigan and District (Cardigan)', "Aberteifi a’r Cyffiniau (Aberteifi)", 'cardigan'),
    (1977, 'Wrexham and District (Wrexham)', "Wrecsam a’r Cyffiniau (Wrecsam)", 'wrexham'),
    (1978, 'Cardiff (Pentwyn)', 'Caerdydd (Pentwyn)', 'cardiff'),
    (1979, 'Caernarfon and District (Caernarfon)', "Caernarfon a’r Cyffiniau (Caernarfon)", 'caernarfon'),
    (1980, 'Lliw Valley (Gowerton)', 'Dyffryn Lliw (Tre-gŵyr)', 'gowerton'),
    (1981, 'Maldwyn and District (Machynlleth)', "Maldwyn a’r Cyffiniau (Machynlleth)", 'machynlleth'),
    (1982, 'Swansea and District', "Abertawe a’r Cyffiniau", 'swansea'),
    (1983, 'Anglesey (Llangefni)', 'Ynys Môn (Llangefni)', 'llangefni'),
    (1984, 'Lampeter and District (Lampeter)', "Llambed a’r Cyffiniau (Llanbedr Pont Steffan)", 'lampeter'),
    (1985, 'Rhyl and District (Rhyl)', "Rhyl a’r Cyffiniau (Rhyl)", 'rhyl'),
    (1986, 'Fishguard and District (Fishguard)', "Abergwaun a’r Cyffiniau (Abergwaun)", 'fishguard'),
    (1987, 'Bro Madog (Porthmadog)', 'Bro Madog (Porthmadog)', 'porthmadog'),
    (1988, 'Newport', 'Casnewydd', 'newport'),
    (1989, 'Conwy Valley (Llanrwst)', 'Dyffryn Conwy (Llanrwst)', 'llanrwst'),
    (1990, 'Rhymney Valley', 'Cwm Rhymni', 'rhymney'),
    (1991, 'Bro Delyn (Mold)', 'Bro Delyn (Yr Wyddgrug)', 'mold'),
    (1992, 'Ceredigion, Aberystwyth', 'Ceredigion, Aberystwyth', 'aberystwyth'),
    (1993, 'South Powys, Llanelwedd', 'De Powys, Llanelwedd', 'llanelwedd'),
    (1994, 'Neath and District (Neath)', "Castell-nedd a’r Cyffiniau (Castell-nedd)", 'neath'),
    (1995, 'Bro Colwyn (Abergele)', 'Bro Colwyn (Abergele)', 'abergele'),
    (1996, 'Bro Dinefwr (Llandeilo)', 'Bro Dinefwr (Llandeilo)', 'llandeilo'),
    (1997, 'Meirion and District (Bala)', "Meirion a’r Cyffiniau (Bala)", 'bala'),
    (1998, 'Bro Ogwr (Pencoed)', 'Bro Ogwr (Pencoed)', 'pencoed'),
    (1999, 'Anglesey (Llanbedrgoch)', 'Ynys Môn (Llanbedrgoch)', 'llanbedrgoch'),
    (2000, 'Llanelli and District (Llanelli)', "Llanelli a’r Cyffiniau (Llanelli)", 'llanelli'),
    (2001, 'Denbighshire (Denbigh)', 'Sir Ddinbych (Dinbych)', 'denbigh'),
    (2002, 'Pembrokeshire, St Davids', 'Sir Benfro, Tyddewi', 'st-davids'),
    (2003, 'Montgomeryshire and the Marches (Meifod)', "Maldwyn a’r Gororau (Meifod)", 'meifod'),
    (2004, 'Newport and District (Newport)', "Casnewydd a’r Cyffiniau (Casnewydd)", 'newport'),
    (2005, 'Eryri and Region (Faenol)', "Eryri a’r Cyffiniau (Faenol)", 'faenol'),
    (2006, 'Swansea and District (Felindre)', 'Abertawe (Felindre)', 'swansea'),
    (2007, 'Flintshire (Mold)', 'Sir y Fflint (Yr Wyddgrug)', 'mold'),
    (2008, 'Cardiff (Pontcanna)', 'Caerdydd (Pontcanna)', 'cardiff'),
    (2009, 'Meirion and District (Bala)', "Meirion a’r Cyffiniau (Bala)", 'bala'),
    (2010, 'Blaenau Gwent and Heads of the Valleys (Ebbw Vale)', "Blaenau Gwent a Blaenau’r Cymoedd (Glyn Ebwy)", 'ebbw-vale'),
    (2011, 'Wrexham and District (Wrexham)', "Wrecsam a’r Cyffiniau (Wrecsam)", 'wrexham'),
    (2012, 'Vale of Glamorgan (Llandow)', 'Bro Morgannwg (Llandw)', 'llandow'),
    (2013, 'Denbighshire and District (Denbigh)', "Sir Ddinbych a’r Cyffiniau (Dinbych)", 'denbigh'),
    (2014, 'Carmarthenshire (Llanelli)', 'Sir Gâr (Llanelli)', 'llanelli'),
    (2015, 'Montgomeryshire and the Marches (Meifod)', "Maldwyn a’r Gororau (Meifod)", 'meifod'),
    (2016, 'Monmouthshire and District (Abergavenny)', "Sir Fynwy a’r Cyffiniau (Y Fenni)", 'abergavenny'),
    (2017, 'Anglesey (Bodedern)', 'Ynys Môn (Bodedern)', 'bodedern'),
    (2018, 'Cardiff (Cardiff Bay)', 'Caerdydd (Bae Caerdydd)', 'cardiff'),
    (2019, 'Conwy County (Llanrwst)', 'Sir Conwy (Llanrwst)', 'llanrwst'),
    (2020, 'Tregaron postponed (COVID-19): Eisteddfod AmGen held online, 1 to 8 August', 'Tregaron wedi’i gohirio (COVID-19): Eisteddfod AmGen ar-lein, 1 i 8 Awst', None),
    (2021, 'No Eisteddfod (COVID-19): a Television Eisteddfod held in Cardiff', 'Dim Eisteddfod (COVID-19): Eisteddfod deledu yng Nghaerdydd', None),
    (2022, 'Ceredigion (Tregaron)', 'Ceredigion (Tregaron)', 'tregaron'),
    (2023, 'Llŷn ac Eifionydd (Boduan)', 'Llŷn ac Eifionydd (Boduan)', 'boduan'),
    (2024, 'Rhondda Cynon Taf (Pontypridd)', 'Rhondda Cynon Taf (Pontypridd)', 'pontypridd'),
    (2025, 'Wrecsam', 'Wrecsam', 'wrexham'),
    (2026, 'Pembrokeshire (with south Ceredigion and west Carmarthenshire)', 'Sir Benfro (gyda de Ceredigion a gorllewin Sir Gâr)', 'llantood'),
]

PLACES = {  # key: (English, Welsh, lat, lon, town page id or None); lat None = outside Wales, listed without a pin
    'aberdare': ('Aberdare', 'Aberdâr', 51.7144, -3.4492, 'town-aberdare'),
    'caernarfon': ('Caernarfon', 'Caernarfon', 53.1413, -4.2702, 'town-caernarfon'),
    'swansea': ('Swansea', 'Abertawe', 51.6208, -3.9432, 'town-swansea'),
    'llandudno': ('Llandudno', 'Llandudno', 53.325, -3.8315, 'town-llandudno'),
    'aberystwyth': ('Aberystwyth', 'Aberystwyth', 52.4155, -4.0829, 'town-aberystwyth'),
    'chester': ('Chester', 'Caer', None, None, None),
    'carmarthen': ('Carmarthen', 'Caerfyrddin', 51.8555, -4.3053, 'town-carmarthen'),
    'ruthin': ('Ruthin', 'Rhuthun', 53.1137, -3.3178, 'town-ruthin'),
    'merthyr-tydfil': ('Merthyr Tydfil', 'Merthyr Tudful', 51.7479, -3.3778, 'town-merthyr-tydfil'),
    'denbigh': ('Denbigh', 'Dinbych', 53.1833, -3.4167, 'town-denbigh'),
    'cardiff': ('Cardiff', 'Caerdydd', 51.48, -3.18, 'town-cardiff'),
    'liverpool': ('Liverpool', 'Lerpwl', None, None, None),
    'london': ('London', 'Llundain', None, None, None),
    'wrexham': ('Wrexham', 'Wrecsam', 53.0466, -2.9913, 'town-wrexham'),
    'brecon': ('Brecon', 'Aberhonddu', 51.9461, -3.3889, 'town-brecon'),
    'bangor': ('Bangor', 'Bangor', 53.2275, -4.1294, 'town-bangor'),
    'rhyl': ('Rhyl', 'Y Rhyl', 53.3193, -3.4923, 'town-rhyl'),
    'pontypridd': ('Pontypridd', 'Pontypridd', 51.6021, -3.3421, 'town-pontypridd'),
    'llanelli': ('Llanelli', 'Llanelli', 51.682, -4.1619, 'town-llanelli'),
    'newport': ('Newport', 'Casnewydd', 51.5842, -2.9977, 'town-newport'),
    'blaenau-ffestiniog': ('Blaenau Ffestiniog', 'Blaenau Ffestiniog', 52.9946, -3.937, 'town-blaenau-ffestiniog'),
    'mountain-ash': ('Mountain Ash', 'Aberpennar', 51.681, -3.379, 'town-mountain-ash'),
    'llangollen': ('Llangollen', 'Llangollen', 52.9683, -3.1713, 'town-llangollen'),
    'colwyn-bay': ('Colwyn Bay', 'Bae Colwyn', 53.2948, -3.7267, 'town-colwyn-bay'),
    'abergavenny': ('Abergavenny', 'Y Fenni', 51.821, -3.0174, 'town-abergavenny'),
    'birkenhead': ('Birkenhead', 'Penbedw', None, None, None),
    'neath': ('Neath', 'Castell-nedd', 51.6632, -3.8044, 'town-neath'),
    'corwen': ('Corwen', 'Corwen', 52.979, -3.377, 'town-corwen'),
    'barry': ('Barry', 'Y Barri', 51.3998, -3.2838, 'town-barry'),
    'ammanford': ('Ammanford', 'Rhydaman', 51.7928, -3.9883, 'town-ammanford'),
    'mold': ('Mold', 'Yr Wyddgrug', 53.1667, -3.1414, 'town-mold'),
    'pontypool': ('Pontypool', 'Pont-y-pŵl', 51.7011, -3.0444, 'town-pontypool'),
    'pwllheli': ('Pwllheli', 'Pwllheli', 52.8899, -4.4145, 'town-pwllheli'),
    'holyhead': ('Holyhead', 'Caergybi', 53.3062, -4.6321, 'town-holyhead'),
    'treorchy': ('Treorchy', 'Treorci', 51.6596, -3.5059, 'town-treorchy'),
    'aberavon': ('Aberavon', 'Aberafan', 51.59, -3.8, 'town-port-talbot'),
    'fishguard': ('Fishguard', 'Abergwaun', 51.9938, -4.9763, 'town-fishguard'),
    'machynlleth': ('Machynlleth', 'Machynlleth', 52.5896, -3.8531, 'town-machynlleth'),
    'oldcolwyn': ('Old Colwyn', 'Hen Golwyn', 53.293, -3.705, 'town-colwyn-bay'),
    'cardigan': ('Cardigan', 'Aberteifi', 52.0837, -4.6623, 'town-cardigan'),
    'llandybie': ('Llandybie', 'Llandybïe', 51.8204, -4.0071, 'town-llandybie'),
    'rhosllannerchrugog': ('Rhosllannerchrugog', 'Rhosllannerchrugog', 53.013, -3.059, 'town-rhosllannerchrugog'),
    'bridgend': ('Bridgend', 'Pen-y-bont ar Ogwr', 51.5058, -3.5772, 'town-bridgend'),
    'dolgellau': ('Dolgellau', 'Dolgellau', 52.7422, -3.8861, 'town-dolgellau'),
    'caerphilly': ('Caerphilly', 'Caerffili', 51.5745, -3.218, 'town-caerphilly'),
    'llanrwst': ('Llanrwst', 'Llanrwst', 53.1402, -3.7953, 'town-llanrwst'),
    'ystradgynlais': ('Ystradgynlais', 'Ystradgynlais', 51.781, -3.75, 'town-ystradgynlais'),
    'llangefni': ('Llangefni', 'Llangefni', 53.2556, -4.3106, 'town-llangefni'),
    'ebbw-vale': ('Ebbw Vale', 'Glynebwy', 51.7771, -3.2079, 'town-ebbw-vale'),
    'newtown': ('Newtown', 'Y Drenewydd', 52.5167, -3.3, 'town-newtown'),
    'bala': ('Bala', 'Y Bala', 52.9111, -3.5972, 'town-bala'),
    'flint': ('Flint', 'Y Fflint', 53.2449, -3.1323, 'town-flint'),
    'haverfordwest': ('Haverfordwest', 'Hwlffordd', 51.8017, -4.9691, 'town-haverfordwest'),
    'criccieth': ('Criccieth', 'Cricieth', 52.9205, -4.2346, 'town-criccieth'),
    'gowerton': ('Gowerton, Lliw Valley', 'Tre-gŵyr, Dyffryn Lliw', 51.648, -4.036, None),
    'lampeter': ('Lampeter', 'Llanbedr Pont Steffan', 52.1129, -4.0804, 'town-lampeter'),
    'porthmadog': ('Porthmadog', 'Porthmadog', 52.9292, -4.1314, 'town-porthmadog'),
    'rhymney': ('Rhymney Valley', 'Cwm Rhymni', 51.66, -3.24, None),
    'llanelwedd': ('Llanelwedd, South Powys', 'Llanelwedd, De Powys', 52.153, -3.392, 'town-builth-wells'),
    'abergele': ('Abergele', 'Abergele', 53.2844, -3.5822, 'town-abergele'),
    'llandeilo': ('Llandeilo', 'Llandeilo', 51.8846, -3.9915, 'town-llandeilo'),
    'pencoed': ('Pencoed, Bro Ogwr', 'Pencoed, Bro Ogwr', 51.524, -3.501, None),
    'llanbedrgoch': ('Llanbedrgoch, Anglesey', 'Llanbedr-goch, Ynys Môn', 53.302, -4.237, None),
    'st-davids': ('St Davids', 'Tyddewi', 51.8809, -5.2655, 'town-st-davids'),
    'meifod': ('Meifod', 'Meifod', 52.715, -3.258, 'town-meifod'),
    'faenol': ('The Faenol, near Bangor', 'Y Faenol, ger Bangor', 53.196, -4.183, None),
    'llandow': ('Llandow, Vale of Glamorgan', 'Llandw, Bro Morgannwg', 51.433, -3.497, None),
    'bodedern': ('Bodedern, Anglesey', 'Bodedern, Ynys Môn', 53.292, -4.5, None),
    'tregaron': ('Tregaron', 'Tregaron', 52.2195, -3.9329, 'town-tregaron'),
    'boduan': ('Boduan, Llŷn', 'Boduan, Llŷn', 52.905, -4.487, None),
    'llantood': ('Llantood, Pembrokeshire', 'Llantwd, Sir Benfro', 52.066, -4.668, None),
}


def _href(key):
    t = PLACES[key][4] if key else None
    return t + ".html" if t else None


def figs(pin_map, bi, e):
    """The map of every home of the National (one pin a place, with its years) and the table, year by year, by decade.
    Goes in at '!! map' and '!! table' (story_page() in build.py)."""
    years = {}
    for y, _, _, k in YEARS:
        if k:
            years.setdefault(k, []).append(y)
    pins = []
    for k, ys in sorted(years.items(), key=lambda kv: kv[1][0]):
        en, cy, lat, lon, _ = PLACES[k]
        n = len(ys)
        ten = ", ".join(map(str, ys)) + (f" ({n} times)" if n > 1 else "")
        tcy = ", ".join(map(str, ys)) + (f" ({n} gwaith)" if n > 1 else "")
        if lat is None:
            ten, tcy = ten + ". Outside Wales, so not on the map.", tcy + ". Y tu allan i Gymru, felly nid yw ar y map."
        pins.append((en, cy, lat, lon, ten, tcy, _href(k)))
    the_map = pin_map(pins, "ei", "Map of the homes of the National Eisteddfod, 1861 to 2026‖Map o gartrefi’r Eisteddfod Genedlaethol, 1861 hyd 2026")
    out = ""
    for dec in range(1860, 2030, 10):
        rows = [r for r in YEARS if dec <= r[0] < dec + 10]
        if not rows:
            continue
        lis = ""
        for y, en, cy, k in rows:
            h = _href(k)
            name = bi(en, cy)
            lis += f'<li><b>{y}</b> ' + (f'<a href="{h}">{name}</a>' if h else (f"<span>{name}</span>" if k else f"<i>{name}</i>")) + "</li>"
        out += f'<div class="ei-dec"><h3>{dec}s</h3><ul>{lis}</ul></div>'
    css = ("<style>.ei-years{display:grid;grid-template-columns:repeat(auto-fill,minmax(15rem,1fr));gap:1rem 1.5rem;margin:1.2rem 0 2rem}"
           ".ei-dec h3{margin:.2rem 0 .4rem;font-size:1rem}.ei-dec ul{list-style:none;margin:0;padding:0}"
           ".ei-dec li{padding:.2rem 0;border-bottom:1px solid var(--line,#ddd);font-size:.92rem;line-height:1.35}"
           ".ei-dec li b{display:inline-block;min-width:2.9rem;font-variant-numeric:tabular-nums}.ei-dec li i{color:var(--muted,#666)}</style>")
    note = bi("Years 1861 to 1868: the first series, from the National Museum. From 1880: the Eisteddfod’s own list. A town with a page on this site is a link.",
              "Blynyddoedd 1861 hyd 1868: y gyfres gyntaf, o’r Amgueddfa Genedlaethol. O 1880: rhestr yr Eisteddfod ei hun. Mae tref sydd â thudalen ar y wefan hon yn ddolen.")
    return {"map": the_map, "table": css + f'<div class="ei-years" role="list">{out}</div><p class="small">{note}</p>'}


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_MW = ("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru")
CITES = dict([
    _src("ei-locations", "National Eisteddfod", "Yr Eisteddfod Genedlaethol", "Eisteddfod locations: list of locations of the modern day Eisteddfod",
         "The National Eisteddfod of Wales", "Eisteddfod Genedlaethol Cymru",
         "The Eisteddfod’s own list of where it was held each year from 1880 (Caernarfon) to 2026 (Pembrokeshire, with south Ceredigion and west Carmarthenshire); no Eisteddfod in 1914 (First World War) or 2020 and 2021 (COVID-19, with a Television Eisteddfod from Cardiff in 2021); 1940 Mountain Ash (radio).",
         "Rhestr yr Eisteddfod ei hun o’r mannau y’i cynhaliwyd bob blwyddyn o 1880 (Caernarfon) hyd 2026 (Sir Benfro, gyda de Ceredigion a gorllewin Sir Gâr); dim Eisteddfod yn 1914 (y Rhyfel Byd Cyntaf) nac yn 2020 a 2021 (COVID-19, gydag Eisteddfod deledu o Gaerdydd yn 2021); 1940 Aberpennar (radio).",
         url="https://eisteddfod.wales/node/1428"),
    _src("ei-mw-national", "Hywel Teifi Edwards, Museum Wales", "Hywel Teifi Edwards, Amgueddfa Cymru", "The Beginnings of the National Eisteddfod",
         "Hywel Teifi Edwards, for Amgueddfa Cymru – Museum Wales", "Hywel Teifi Edwards, i Amgueddfa Cymru",
         "By the 1850s railways ran the length and breadth of Wales and people began to talk of a National Eisteddfod; John Williams ab Ithel saw the significance of the train and held an eisteddfod complete with Gorsedd at Llangollen in September 1858; there Ceiriog made his first public appearance, coming from Manchester to take his prize for ‘Myfanwy Fychan of Dinas Brân’, an instant hit; at Denbigh in 1860 a national body, The Eisteddfod, was set up with an elected Council to hold a National Eisteddfod in north and south in turn; the first was at Aberdare in 1861, then Caernarfon 1862, Swansea 1863, Llandudno 1864, Aberystwyth 1865, Chester 1866, Carmarthen 1867 and Ruthin 1868, where the series ended in debt; each year a pavilion for eight to ten thousand people; in 1863 two choirs of miners and their families met at Swansea, and H. F. Chorley of the Athenaeum could think of no more than six choral societies in England to match them; from 1950, at Caerphilly, the Welsh rule.",
         "Erbyn y 1850au rhedai rheilffyrdd ar hyd a lled Cymru a dechreuodd pobl sôn am Eisteddfod Genedlaethol; gwelodd John Williams ab Ithel arwyddocâd y trên a chynnal eisteddfod gydag Orsedd yn Llangollen ym Medi 1858; yno ymddangosodd Ceiriog yn gyhoeddus am y tro cyntaf, gan ddod o Fanceinion i dderbyn ei wobr am ‘Myfanwy Fychan o Ddinas Brân’, a ddaeth yn boblogaidd ar unwaith; yn Ninbych yn 1860 sefydlwyd corff cenedlaethol, Yr Eisteddfod, â Chyngor etholedig i gynnal Eisteddfod Genedlaethol yn y gogledd a’r de bob yn ail; y gyntaf oedd Aberdâr yn 1861, yna Caernarfon 1862, Abertawe 1863, Llandudno 1864, Aberystwyth 1865, Caer 1866, Caerfyrddin 1867 a Rhuthun 1868, lle daeth y gyfres i ben mewn dyled; bob blwyddyn pafiliwn i wyth i ddeng mil o bobl; yn 1863 cyfarfu dau gôr o lowyr a’u teuluoedd yn Abertawe, ac ni allai H. F. Chorley o’r Athenaeum feddwl am fwy na chwe chymdeithas gorawl yn Lloegr i’w cyfateb; o 1950, yng Nghaerffili, y rheol Gymraeg.",
         url="https://museum.wales/collections/eisteddfodau/national/"),
    _src("ei-gorsedd-museum", "Museum Wales", "Amgueddfa Cymru", "Eisteddfod and Gorsedd join forces",
         _MW[0], _MW[1],
         "In 1858 Ab Ithel, rector of Llanymawddwy, set out to establish a national eisteddfod and gorsedd at Llangollen under the auspices of the Chair of Powys; thousands flocked to it; it was the first step towards a National Eisteddfod with the Gorsedd as an integral part; T. H. Thomas, Arlunydd Pen-y-garn, Herald Bard from 1895, designed the Gorsedd Banner and the Stone Circle and supported new robes; Cynan, Recorder from 1935 and twice Archdruid, created the Floral Dance in 1936 with teachers of the Machynlleth area, and brought the Gorsedd and the Eisteddfod Council together in one body, the Court of the Eisteddfod.",
         "Yn 1858 aeth Ab Ithel, rheithor Llanymawddwy, ati i sefydlu eisteddfod a Gorsedd genedlaethol yn Llangollen dan nawdd Cadair Powys; heidiodd miloedd yno; hwn oedd y cam cyntaf at Eisteddfod Genedlaethol â’r Orsedd yn rhan annatod ohoni; cynlluniodd T. H. Thomas, Arlunydd Pen-y-garn, Arwyddfardd o 1895, Faner yr Orsedd a’r Cylch Cerrig a chefnogi gwisgoedd newydd; creodd Cynan, Cofiadur o 1935 a dwywaith yn Archdderwydd, y Ddawns Flodau yn 1936 gydag athrawon ardal Machynlleth, a dod â’r Orsedd a Chyngor yr Eisteddfod ynghyd yn un corff, Llys yr Eisteddfod.",
         url="https://museum.wales/articles/1141/Eisteddfod-and-Gorsedd-join-forces"),
    _src("ei-mw-pebbles", "Museum Wales", "Amgueddfa Cymru", "Pebbles and plots: eisteddfodau after the Napoleonic Wars",
         _MW[0], _MW[1],
         "The Gorsedd was first held on 21 June 1792 on Primrose Hill in London; the Carmarthen eisteddfod of 1819 was the first of ten regional eisteddfodau that transformed the movement; Iolo, aged seventy-two, came from Merthyr and made a Gorsedd circle on the lawn of the Ivy Bush with a handful of pebbles from his pockets, admitting poets and druids with white, blue and green ribbons by rank; during the chairing a new rite took form, poets standing either side of the chair sheathing and unsheathing a sword above the winner’s head, and Iolo’s sword of 1819 is at St Fagans; Gwallter Mechain won the chair for his elegy to Sir Thomas Picton, hero of Waterloo.",
         "Cynhaliwyd yr Orsedd gyntaf ar 21 Mehefin 1792 ar Fryn y Briallu yn Llundain; eisteddfod Caerfyrddin 1819 oedd y gyntaf o ddeg eisteddfod ranbarthol a weddnewidiodd y mudiad; daeth Iolo, yn saith deg dau oed, o Ferthyr a gwneud cylch Gorsedd ar lawnt y Llwyn Iorwg â llond llaw o gerrig mân o’i bocedi, gan dderbyn beirdd a derwyddon â rhubanau gwyn, glas a gwyrdd yn ôl eu gradd; yn ystod y cadeirio daeth defod newydd, beirdd yn sefyll bob ochr i’r gadair yn gweinio a dadweinio cleddyf uwch pen yr enillydd, ac mae cleddyf Iolo o 1819 yn Sain Ffagan; enillodd Gwallter Mechain y gadair am ei farwnad i Syr Thomas Picton, arwr Waterloo.",
         url="https://museum.wales/articles/1128/Pebbles-and-plots-eisteddfodau-after-the-Napoleonic-Wars"),
    _src("ei-mw-what", "Museum Wales", "Amgueddfa Cymru", "What is the Eisteddfod?",
         _MW[0], _MW[1],
         "The history of the Eisteddfod may go back to the Lord Rhys’s contest at Cardigan Castle in 1176, but the roots of the modern National Eisteddfod lie in the late 1700s; in 1789, the year of the French Revolution, the Gwyneddigion Society of London decided to support and organise the small eisteddfodau then being held in taverns throughout north Wales; eisteddfod, from eistedd and bod, means ‘sitting together’ (Hywel Teifi Edwards); the Gorsedd was formally joined to the Eisteddfod at the Ivy Bush, Carmarthen, in 1819.",
         "Gall hanes yr Eisteddfod fynd yn ôl at ornest yr Arglwydd Rhys yng Nghastell Aberteifi yn 1176, ond yn niwedd y 1700au y mae gwreiddiau’r Eisteddfod Genedlaethol fodern; yn 1789, blwyddyn y Chwyldro Ffrengig, penderfynodd Cymdeithas y Gwyneddigion yn Llundain gefnogi a threfnu’r eisteddfodau bach a gynhelid bryd hynny mewn tafarnau ledled y gogledd; ystyr eisteddfod, o eistedd a bod, yw ‘cyd-eistedd’ (Hywel Teifi Edwards); unwyd yr Orsedd yn ffurfiol â’r Eisteddfod yn y Llwyn Iorwg, Caerfyrddin, yn 1819.",
         url="https://museum.wales/curatorial/social-cultural-history/online-collections/what-is-the-eisteddfod"),
    _src("ei-mw-chaircrown", "St Fagans, Museum Wales", "Sain Ffagan, Amgueddfa Cymru", "The Eisteddfod Chair and Crown",
         _MW[0] + ", St Fagans National Museum of History", _MW[1] + ", Amgueddfa Werin Sain Ffagan",
         "The chairing is held on the Friday of Eisteddfod week, for the awdl in strict metre; at Cardigan in 1176 the chief poet and chief musician each won a chair; a few years after the National Eisteddfod was founded a chair began to be commissioned each year; Welsh societies across the world gave chairs in the 1920s and 1930s, and the chair of Wrexham 1933 was made in Shanghai; the crowning is held on the Monday, for the pryddest in free metre; the pryddest came into the National in 1867, with a medal; a crown was first given for a pryddest at the Holywell eisteddfod of 1869, won by Mawddwy Jones of Dolwyddelan; the oldest crown in the collection was won by Ceiriog at Llangollen in 1858, of silvered birch sprigs, a Ceiriog valley love token.",
         "Cynhelir y cadeirio ar ddydd Gwener wythnos yr Eisteddfod, am yr awdl yn y mesurau caeth; yn Aberteifi yn 1176 enillodd y prif fardd a’r prif gerddor gadair yr un; ychydig flynyddoedd wedi sefydlu’r Eisteddfod Genedlaethol dechreuwyd comisiynu cadair bob blwyddyn; rhoddodd cymdeithasau Cymreig ledled y byd gadeiriau yn y 1920au a’r 1930au, a gwnaed cadair Wrecsam 1933 yn Shanghai; cynhelir y coroni ar y dydd Llun, am y bryddest yn y mesurau rhydd; daeth y bryddest i’r Genedlaethol yn 1867, gyda medal; rhoddwyd coron am bryddest gyntaf yn eisteddfod Treffynnon 1869, a enillwyd gan Mawddwy Jones o Ddolwyddelan; enillodd Ceiriog y goron hynaf yn y casgliad yn Llangollen yn 1858, o frigau bedw wedi’u harianu, arwydd cariad yn Nyffryn Ceiriog.",
         url="https://museum.wales/stfagans/eisteddfod/chair-and-crown/"),
    _src("ei-dwb-abithel", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "WILLIAMS, JOHN (Ab Ithel; 1811–1862), cleric and antiquary",
         "R. T. Jenkins, Dictionary of Welsh Biography (1959)", "R. T. Jenkins, Y Bywgraffiadur Cymreig (1959)",
         "Born 7 April 1811 at Ty-nant, Llangynhafal; Jesus College, Oxford; rector of Llan-ym-Mawddwy from 1849; co-founder of Archaeologia Cambrensis in 1846; editor for the government of Annales Cambriae and Brut y Tywysogion (1860); organised the Great Llangollen Eisteddfod of 1858, ‘an important milestone in the history of the national eisteddfod’; an exceedingly devoted parish priest, of wholehearted patriotism; died 27 August 1862.",
         "Ganwyd 7 Ebrill 1811 yn Nhy-nant, Llangynhafal; Coleg Iesu, Rhydychen; rheithor Llanymawddwy o 1849; cyd-sefydlydd Archaeologia Cambrensis yn 1846; golygydd Annales Cambriae a Brut y Tywysogion i’r llywodraeth (1860); trefnodd Eisteddfod Fawr Llangollen 1858, ‘carreg filltir bwysig yn hanes yr eisteddfod genedlaethol’; offeiriad plwyf hynod ymroddgar, o wladgarwch diffuant; bu farw 27 Awst 1862.",
         url="https://biography.wales/article/s-WILL-JOH-1811"),
    _src("ei-dwb-jhughes", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "HUGHES, JONATHAN (1721–1805), poet",
         "Thomas Parry, Dictionary of Welsh Biography (1959)", "Thomas Parry, Y Bywgraffiadur Cymreig (1959)",
         "Born 17 March 1721 at Pengwern, near Llangollen; his poems, full of cynghanedd and meant to be sung to the popular melodies, appear regularly in the almanacs published by Cain Jones, Philomath and others from 1755 to the end of the century; an enthusiastic supporter of eisteddfodau in the 18th century, named at the eisteddfod at Selattyn in 1748 and at Llangollen in January 1789; one of the three poets at Corwen in May 1789, with Twm o’r Nant and Gwallter Mechain; at Bala in September 1789; died 25 November 1805.",
         "Ganwyd 17 Mawrth 1721 ym Mhengwern, ger Llangollen; mae ei gerddi, yn llawn cynghanedd ac i’w canu ar alawon poblogaidd, yn ymddangos yn gyson yn almanaciau Cain Jones, Philomath ac eraill o 1755 hyd ddiwedd y ganrif; cefnogwr brwd i eisteddfodau’r ddeunawfed ganrif, a enwir yn eisteddfod Sellatyn yn 1748 ac yn Llangollen ym mis Ionawr 1789; un o’r tri bardd yng Nghorwen ym Mai 1789, gyda Thwm o’r Nant a Gwallter Mechain; yn y Bala ym Medi 1789; bu farw 25 Tachwedd 1805.",
         url="https://biography.wales/article/s-HUGH-JON-1721"),
])

REFS = {
 "eisteddfod": dict(dwb=["yr-arglwydd-rhys", "dafydd-ab-edmwnd", "iolo-morganwg", "owain-myfyr", "ifan-ab-owen-edwards", "hedd-wyn"], items=[
   (_O, "John Williams ab Ithel (trans.)", "Brut y Tywysogion, or The Chronicle of the Princes", "the year 1176",
    "The Lord Rhys’s festival at Cardigan, with its two chairs.", "Gŵyl yr Arglwydd Rhys yn Aberteifi, a’i dwy gadair.",
    "https://maryjones.us/ctexts/brut_y_tywysogion.html"),
   (_B, "Hywel Teifi Edwards", "The Eisteddfod", "University of Wales Press, 1990 (Writers of Wales)",
    "The short history of the Eisteddfod by its great historian; reissued in 2016.", "Hanes byr yr Eisteddfod gan ei hanesydd mawr; argraffiad newydd 2016.",
    "https://uwp.co.uk/book/the-eisteddfod"),
   (_W, "The National Eisteddfod", "Eisteddfod locations", "eisteddfod.wales",
    "Every home of the National since 1880.", "Pob cartref i’r Genedlaethol er 1880.", "https://eisteddfod.wales/node/1428"),
   (_W, "Amgueddfa Cymru", "The Beginnings of the National Eisteddfod", "museum.wales",
    "Hywel Teifi Edwards on 1858 to 1868, with the medals.", "Hywel Teifi Edwards ar 1858 hyd 1868, gyda’r medalau.",
    "https://museum.wales/collections/eisteddfodau/national/"),
   (_W, "Amgueddfa Cymru", "Eisteddfod and Gorsedd join forces", "museum.wales",
    "The Gorsedd from Primrose Hill and Carmarthen to Cynan.", "Yr Orsedd o Fryn y Briallu a Chaerfyrddin hyd Cynan.",
    "https://museum.wales/articles/1141/Eisteddfod-and-Gorsedd-join-forces"),
   (_W, "Amgueddfa Cymru", "The Eisteddfod Chair and Crown", "St Fagans",
    "How the Chair and the Crown are won and made.", "Sut mae ennill a gwneud y Gadair a’r Goron.",
    "https://museum.wales/stfagans/eisteddfod/chair-and-crown/"),
   (_W, "Urdd Gobaith Cymru", "Our history", "urdd.cymru",
    "The Urdd from 1922, and its first Eisteddfod at Corwen in 1929.", "Yr Urdd o 1922, a’i Eisteddfod gyntaf yng Nghorwen yn 1929.",
    "https://urdd.cymru/en/about-us/our-history"),
   (_W, "Llangollen International Musical Eisteddfod", "The Eisteddfod Archive", "limearchive.org.uk",
    "The story of Llangollen from 1943.", "Hanes Llangollen o 1943.", "https://www.limearchive.org.uk/eisteddfod-story/origins/"),
 ]),
}
