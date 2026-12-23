# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222o): Menai Bridge,
Cowbridge and Mold. Each photo was checked on Geograph for its place (title and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "menai-bridge-tysilio-church": fig("menai-bridge", "5336180", "Robin Drayton", 640, 427,
                                       "St Tysilio’s Church on Ynys Tysilio, Church Island, among its graves, with the Menai Strait beyond",
                                       "Eglwys Tysilio ar Ynys Tysilio, ymysg ei beddau, a’r Fenai y tu hwnt"),
    "menai-bridge-suspension-bridge": fig("menai-bridge", "3690157", "Ian Capper", 640, 424,
                                          "Telford’s Menai Suspension Bridge from the shore at low tide, its towers and arches over the strait",
                                          "Pont Grog Telford dros y Fenai o’r lan ar drai, a’i thyrau a’i bwâu dros y culfor"),
    "menai-bridge-belgian-promenade": fig("menai-bridge", "1718121", "David Dixon", 640, 480,
                                          "The Belgian Promenade at Menai Bridge, seen from the causeway to Church Island",
                                          "Promenâd y Belgiaid ym Mhorthaethwy, o’r sarn i Ynys Tysilio"),
    "cowbridge-holy-cross-church": fig("cowbridge", "3624395", "Jaggery", 640, 520,
                                       "The Church of the Holy Cross, Cowbridge, with its octagonal crenellated tower",
                                       "Eglwys y Groes Sanctaidd, y Bont-faen, gyda’i thŵr wythonglog a’i fylchfur"),
    "cowbridge-south-gate": fig("cowbridge", "2495932", "Jeremy Bolwell", 640, 480,
                                "The South Gate of Cowbridge, the one medieval town gate still standing",
                                "Porth y De yn y Bont-faen, yr unig borth canoloesol i’r dref sy’n dal i sefyll"),
    "cowbridge-old-grammar-school": fig("cowbridge", "3624440", "Jaggery", 640, 480,
                                        "The old Cowbridge Grammar School in Church Street, with the South Gate at the end of the street",
                                        "Hen Ysgol Ramadeg y Bont-faen yn Stryd yr Eglwys, a Phorth y De ym mhen draw’r stryd"),
    "mold-st-mary-church": fig("mold", "5275569", "Matt Harrop", 640, 427,
                               "St Mary’s Church, Mold, with its long battlemented nave and west tower, above Church Lane",
                               "Eglwys y Santes Fair, yr Wyddgrug, gyda chorff hir a bylchfur a thŵr gorllewinol, uwchben Lôn yr Eglwys"),
    "mold-bailey-hill-gorsedd": fig("mold", "2338634", "Eirian Evans", 640, 480,
                                    "The Gorsedd stones on Bailey Hill, Mold, the hill of the old castle, with the town below",
                                    "Meini’r Orsedd ar Fryn y Beili, yr Wyddgrug, bryn yr hen gastell, a’r dref islaw"),
    "mold-daniel-owen-statue": fig("mold", "7049400", "Philip Halling", 428, 640,
                                   "The bronze statue of Daniel Owen in Mold, by William Goscombe John, in frock coat and hat with a book in his hand",
                                   "Cerflun efydd Daniel Owen yn yr Wyddgrug, gan William Goscombe John, mewn cot laes a het a llyfr yn ei law"),
})
