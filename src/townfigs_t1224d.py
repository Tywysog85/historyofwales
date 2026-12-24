# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224d): Carmarthen, Caerwys and
Holyhead. Each photo was checked on Geograph for its place (title, grid square and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "carmarthen-amphitheatre": fig("carmarthen", "6881772", "Philip Halling", 640, 480,
                                   "The grassy banks and stone arena wall of the Roman amphitheatre of Moridunum, Carmarthen",
                                   "Llethrau glaswelltog a mur carreg arena amffitheatr Rufeinig Moridunum, Caerfyrddin"),
    "carmarthen-castle-gatehouse": fig("carmarthen", "7638607", "Eirian Evans", 640, 480,
                                       "The twin-towered gatehouse of Carmarthen Castle over Nott Square",
                                       "Porthdy dau dŵr Castell Caerfyrddin uwchben Sgwâr Nott"),
    "carmarthen-picton-monument": fig("carmarthen", "73459", "Nigel Davies", 640, 504,
                                      "The Picton Monument, the tall stone obelisk to Sir Thomas Picton at the west end of Carmarthen",
                                      "Cofeb Picton, yr obelisg carreg uchel i Syr Thomas Picton ym mhen gorllewinol Caerfyrddin"),
    "caerwys-st-michael": fig("caerwys", "6069471", "Eirian Evans", 640, 480,
                              "St Michael’s Church, Caerwys, with its battlemented tower behind the churchyard wall and lychgate",
                              "Eglwys Sant Mihangel, Caerwys, a’i thŵr bylchog y tu ôl i fur y fynwent a’r porth"),
    "caerwys-west-window": fig("caerwys", "6069479", "Eirian Evans", 640, 480,
                               "The west window of St Michael’s, Caerwys, of 1959, showing the royal decree for the eisteddfod of 1523 being presented",
                               "Ffenestr orllewinol Sant Mihangel, Caerwys, o 1959, yn dangos cyflwyno’r gorchymyn brenhinol ar gyfer eisteddfod 1523"),
    "caerwys-old-court": fig("caerwys", "6069484", "Eirian Evans", 640, 480,
                             "Old Court, Caerwys, the former court house where the Great Sessions met until 1672",
                             "Yr Hen Lys, Caerwys, yr hen lys lle y cyfarfu’r Sesiwn Fawr hyd 1672"),
    "holyhead-st-cybi": fig("holyhead", "742776", "Eric Jones", 640, 480,
                            "The south side of St Cybi’s Church, Holyhead, with its tower, porch and battlemented transept",
                            "Ochr ddeheuol Eglwys Cybi, Caergybi, gyda’i thŵr, ei chyntedd a’i chroesfa fylchog"),
    "holyhead-george-iv-arch": fig("holyhead", "7670157", "Colin Park", 640, 360,
                                   "The George IV Arch of 1822–24 at the head of the Admiralty Pier, Holyhead",
                                   "Bwa Siôr IV o 1822–24 ym mhen Pier y Morlys, Caergybi"),
    "holyhead-breakwater": fig("holyhead", "7155244", "Mat Fascione", 640, 457,
                               "The top of Holyhead Breakwater, with Holyhead Mountain beyond, the source of its stone",
                               "Pen Morglawdd Caergybi, a Mynydd Caergybi y tu hwnt, o ble y daeth ei gerrig"),
})
