# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224e): Llandeilo, Bangor and
Ruabon. Each photo was checked on Geograph for its place (title, grid square and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llandeilo-st-teilo": fig("llandeilo", "383965", "Gerry Lewis", 640, 425,
                              "St Teilo’s Church, Llandeilo, rebuilt in 1848–9, with its tower and churchyard",
                              "Eglwys Teilo, Llandeilo, a ailgodwyd yn 1848–9, gyda’i thŵr a’i mynwent"),
    "llandeilo-dinefwr": fig("llandeilo", "21307", "Nigel Davies", 640, 268,
                             "Inside the walls of Dinefwr Castle near Llandeilo, with its round keep",
                             "Y tu mewn i furiau Castell Dinefwr ger Llandeilo, gyda’i orthwr crwn"),
    "llandeilo-bridge": fig("llandeilo", "2479206", "Jaggery", 640, 468,
                            "The single great arch of Llandeilo Bridge over the Tywi, seen from the Ffairfach side",
                            "Bwa mawr unigol Pont Llandeilo dros Dywi, o ochr Ffair-fach"),
    "bangor-cathedral": fig("bangor", "5461121", "Jeff Buck", 640, 427,
                            "Bangor Cathedral from the south, with Bishop Skevington’s west tower on the left",
                            "Eglwys Gadeiriol Bangor o’r de, gyda thŵr gorllewinol yr Esgob Skevington ar y chwith"),
    "bangor-menai-bridge": fig("bangor", "5418742", "Jeff Buck", 640, 427,
                               "Telford’s Menai Suspension Bridge, seen from the Bangor side of the strait",
                               "Pont Grog Telford dros y Fenai, o ochr Bangor i’r culfor"),
    "bangor-garth-pier": fig("bangor", "8412938", "Stuart Wilding", 640, 400,
                             "Garth Pier, Bangor, looking back towards its landward end",
                             "Pier y Garth, Bangor, yn edrych yn ôl tua’r lan"),
    "ruabon-st-marys": fig("ruabon", "567840", "Eirian Evans", 640, 480,
                           "St Mary’s Church, Ruabon, a church of the 1300s, with its west tower",
                           "Eglwys y Santes Fair, Rhiwabon, eglwys o’r 1300au, gyda’i thŵr gorllewinol"),
    "ruabon-works-of-mercy": fig("ruabon", "589735", "Alexander P Kapp", 640, 480,
                                 "The wall painting of the Seven Works of Mercy in St Mary’s Church, Ruabon",
                                 "Paentiad mur Saith Gweithred y Drugaredd yn Eglwys y Santes Fair, Rhiwabon"),
    "ruabon-wynnstay-gates": fig("ruabon", "567784", "Eirian Evans", 640, 480,
                                 "The Ruabon gateway into Wynnstay Park, where the long avenue led to the hall",
                                 "Porth Rhiwabon i Barc Wynnstay, lle’r arweiniai’r rhodfa hir at y plasty"),
})
