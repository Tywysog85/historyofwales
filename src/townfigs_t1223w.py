# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223w): Barmouth, Shotton and
Tregaron. Each photo was checked on Geograph for its place (title, grid square, position and the picture itself)."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "barmouth-st-davids": fig("barmouth", "601400", "David Bowen", 640, 480,
                              "St David’s Church, built in 1830 as the first church in the town, at the approach to the lower town, Barmouth",
                              "Eglwys Dewi Sant, a godwyd yn 1830 yn eglwys gyntaf y dref, wrth y ffordd at ran isaf y dref, Abermaw"),
    "barmouth-st-johns": fig("barmouth", "608052", "David Bowen", 640, 480,
                             "St John’s Church on its terrace below the rocky hillside of Dinas Oleu, above the streets of Barmouth",
                             "Eglwys Sant Ioan ar ei theras dan lethr creigiog Dinas Oleu, uwchben strydoedd Abermaw"),
    "barmouth-viaduct": fig("barmouth", "1760700", "Walter Dendy", 640, 354,
                            "The railway viaduct across the Mawddach estuary at Barmouth, with the mountains of Cadair Idris beyond",
                            "Y draphont reilffordd dros aber y Fawddach yn Abermaw, a mynyddoedd Cadair Idris y tu hwnt"),
    "shotton-st-ethelwold": fig("shotton", "6036801", "Jaggery", 640, 448,
                                "The church of St Ethelwold, Shotton, built in 1898–1902 to the design of Douglas and Minshull of Chester",
                                "Eglwys Sant Ethelwold, Shotton, a godwyd yn 1898–1902 i gynllun Douglas a Minshull o Gaer"),
    "shotton-summers-office": fig("shotton", "6598049", "Kevin Williams", 640, 360,
                                  "The head office of John Summers and Sons, built in 1907, with its clock tower of red brick and yellow terracotta",
                                  "Prif swyddfa John Summers a’i Feibion, a godwyd yn 1907, a’i thŵr cloc o frics coch a theracota melyn"),
    "shotton-steelworks": fig("shotton", "3792368", "Ceri Thomas", 640, 480,
                              "The steelworks at Shotton seen across the flat land won from the Dee",
                              "Y gwaith dur yn Shotton dros y tir gwastad a enillwyd oddi ar y Ddyfrdwy"),
    "tregaron-st-caron": fig("tregaron", "4386100", "Ian Capper", 424, 640,
                             "The fourteenth-century tower of St Caron’s church above its lychgate, Tregaron",
                             "Tŵr eglwys Caron o’r bedwaredd ganrif ar ddeg uwchben porth y fynwent, Tregaron"),
    "tregaron-talbot": fig("tregaron", "1061695", "Roger D Kidd", 640, 321,
                           "The Talbot, the old drovers’ inn on the square at Tregaron, with the statue of Henry Richard in front",
                           "Y Talbot, hen dafarn y porthmyn ar y sgwâr yn Nhregaron, a cherflun Henry Richard o’i blaen"),
    "tregaron-cors-caron": fig("tregaron", "5940359", "Roger D Kidd", 640, 480,
                               "The boardwalk beside a pool on Cors Caron, the great raised bog north of Tregaron",
                               "Y llwybr pren wrth ymyl pwll ar Gors Caron, y gors godi fawr i’r gogledd o Dregaron"),
})
