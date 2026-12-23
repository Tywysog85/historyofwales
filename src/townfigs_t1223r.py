# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1223r): Llandysul, Nelson and
Dyffryn Ardudwy. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llandysul-st-tysul-church": fig("llandysul", "2243964", "Nigel Brown", 640, 480,
                                     "St Tysul’s church, Llandysul, with its tall west tower, seen across the churchyard",
                                     "Eglwys Sant Tysul, Llandysul, a’i thŵr gorllewinol tal, ar draws y fynwent"),
    "llandysul-teifi-bridge": fig("llandysul", "682886", "Marion Phillips", 640, 480,
                                  "The River Teifi running fast under the stone road bridge at Llandysul",
                                  "Afon Teifi’n rhedeg yn gyflym dan bont garreg y ffordd yn Llandysul"),
    "llandysul-rock-mills": fig("llandysul", "612709", "Humphrey Bolton", 640, 480,
                                "Rock Mills, the woollen mill on the Clettwr at Capel Dewi in Llandysul parish",
                                "Rock Mills, y ffatri wlân ar lan Clettwr yng Nghapel Dewi ym mhlwyf Llandysul"),
    "nelson-llancaiach-fawr": fig("nelson", "3169729", "Jeremy Bolwell", 640, 480,
                                  "Llancaiach Fawr, the Tudor manor house by Nelson, beyond its walled formal garden",
                                  "Llancaiach Fawr, y plasty Tuduraidd ger Nelson, y tu hwnt i’w ardd ffurfiol furiog"),
    "nelson-st-mabon-llanfabon": fig("nelson", "5721419", "M J Roscoe", 640, 426,
                                     "St Mabon’s church, Llanfabon, rebuilt in 1847, behind its churchyard wall",
                                     "Eglwys Sant Mabon, Llanfabon, a ailgodwyd yn 1847, y tu ôl i wal y fynwent"),
    "nelson-handball-court": fig("nelson", "2356598", "Jaggery", 640, 446,
                                 "The tall walls of the old handball court on the corner of the square in Nelson",
                                 "Muriau tal yr hen gwrt pêl-law ar gornel y sgwâr yn Nelson"),
    "dyffryn-ardudwy-two-tombs": fig("dyffryn-ardudwy", "8424041", "Gordon Hatton", 640, 480,
                                     "The two burial chambers of Dyffryn Ardudwy in their long cairn of stones",
                                     "Dwy siambr gladdu Dyffryn Ardudwy yn eu carnedd hir o gerrig"),
    "dyffryn-ardudwy-corsygedol-cairn": fig("dyffryn-ardudwy", "215463", "Roger W Haworth", 640, 480,
                                            "The great tilted capstone of the Corsygedol burial chamber above the village",
                                            "Maen capan mawr gogwydd siambr gladdu Corsygedol uwchben y pentref"),
    "dyffryn-ardudwy-llanddwywe-church": fig("dyffryn-ardudwy", "3644501", "Arthur C Harris", 640, 450,
                                             "St Dwywe’s church, Llanddwywe, with its bellcote, among the old gravestones",
                                             "Eglwys Sant Dwywe, Llanddwywe, a’i chlochdy, ymysg yr hen feini beddau"),
})
