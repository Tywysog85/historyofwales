# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222h): Pwllheli, Valley and
Dolwyddelan. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "pwllheli-old-market-hall": fig("pwllheli", "3088595", "Penny Mayes", 480, 640,
                                    "The old town hall and market hall of Pwllheli on Market Square, with its arches and clock tower",
                                    "Hen neuadd y dref a neuadd farchnad Pwllheli ar Sgwâr y Farchnad, gyda’i bwâu a’i thŵr cloc"),
    "pwllheli-st-peters": fig("pwllheli", "608609", "Eric Jones", 640, 413,
                              "St Peter’s Church, Pwllheli, built in 1886–7",
                              "Eglwys San Pedr, Pwllheli, a godwyd yn 1886–7"),
    "pwllheli-inner-harbour": fig("pwllheli", "8304312", "Stephen McKay", 640, 427,
                                  "The inner harbour at Pwllheli, with the marina beyond",
                                  "Yr harbwr mewnol ym Mhwllheli, a’r marina y tu hwnt"),
    "valley-stanley-embankment": fig("valley", "6618599", "Gordon Hatton", 640, 480,
                                     "The A5 on Telford’s Stanley Embankment, the Cob, with the railway behind the wall on the left",
                                     "Yr A5 ar Gob Stanley Telford, a’r rheilffordd y tu ôl i’r wal ar y chwith"),
    "valley-telford-milestone": fig("valley", "7739457", "Christopher Leather", 640, 463,
                                    "Telford’s milestone beside the A5 at Valley: Holyhead 4, Mona 9, Bangor 21",
                                    "Carreg filltir Telford wrth yr A5 yn y Fali: Holyhead 4, Mona 9, Bangor 21"),
    "valley-four-mile-bridge": fig("valley", "6305625", "Eirian Evans", 640, 480,
                                   "The Cymyran Strait at Four Mile Bridge, Pont Rhydbont, with the bridge beyond",
                                   "Culfor Cymyran ym Mhont Rhydbont, a’r bont y tu hwnt"),
    "dolwyddelan-castle-keep": fig("dolwyddelan", "2417683", "Jeff Buck", 640, 480,
                                   "The keep of Dolwyddelan Castle, with its outside stair to the first-floor door",
                                   "Gorthwr Castell Dolwyddelan, a’i risiau allanol at y drws ar y llawr cyntaf"),
    "dolwyddelan-st-gwyddelan": fig("dolwyddelan", "4119804", "Richard Hoare", 640, 480,
                                    "St Gwyddelan’s Church, Dolwyddelan, built about 1500, in its churchyard",
                                    "Eglwys Sant Gwyddelan, Dolwyddelan, a godwyd tua 1500, yn ei mynwent"),
    "dolwyddelan-moriah": fig("dolwyddelan", "7703602", "Richard Hoare", 640, 427,
                              "Moriah chapel of 1880, Dolwyddelan, above the Lledr meadows",
                              "Capel Moreia, 1880, Dolwyddelan, uwchlaw dolydd Lledr"),
})
