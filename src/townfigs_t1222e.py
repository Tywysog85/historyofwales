# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222e): Blaenavon, Goodwick and
Betws-y-Coed. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "blaenavon-furnaces": fig("blaenavon", "6924974", "Philip Halling", 640, 425,
                              "The blast furnaces of Blaenavon Ironworks, built into the hillside",
                              "Ffwrneisi chwyth Gwaith Haearn Blaenafon, wedi’u codi yn y llethr"),
    "blaenavon-stacksquare": fig("blaenavon", "6925687", "Philip Halling", 640, 425,
                                 "Stack Square, the ironworkers’ cottages of 1789–92 at Blaenavon Ironworks",
                                 "Stack Square, bythynnod gweithwyr haearn 1789–92 yng Ngwaith Haearn Blaenafon"),
    "blaenavon-workmenshall": fig("blaenavon", "1855042", "Jaggery", 640, 571,
                                  "The Workmen’s Hall and Institute of 1894, Blaenavon, with the war memorial clock tower in front",
                                  "Neuadd a Sefydliad y Gweithwyr o 1894, Blaenafon, a thŵr cloc y gofeb ryfel o’i blaen"),
    "goodwick-bayhotel": fig("goodwick", "4602358", "Jaggery", 577, 640,
                             "The Fishguard Bay Hotel, the Great Western Railway’s hotel on the cliff above the harbour at Goodwick",
                             "Gwesty Bae Abergwaun, gwesty Rheilffordd y Great Western ar y clogwyn uwchben yr harbwr yn Wdig"),
    "goodwick-mosaic": fig("goodwick", "7186182", "Eirian Evans", 640, 480,
                           "A mosaic on Goodwick promenade showing the liner, the train and the aeroplane of the town’s story",
                           "Mosaig ar bromenâd Wdig yn dangos y llong fawr, y trên a’r awyren yn hanes y dref"),
    "goodwick-stpeter": fig("goodwick", "3721155", "Dylan Moore", 640, 500,
                            "St Peter’s Church, Goodwick, built in 1910–11",
                            "Eglwys San Pedr, Wdig, a godwyd yn 1910–11"),
    "betws-y-coed-stmichael": fig("betws-y-coed", "1138477", "Eirian Evans", 640, 480,
                                  "St Michael’s, the old church of Betws-y-Coed, seen from the footbridge over the Conwy",
                                  "Sant Mihangel, hen eglwys Betws-y-Coed, o’r bont droed dros y Gonwy"),
    "betws-y-coed-pontypair": fig("betws-y-coed", "6035086", "David Dixon", 640, 480,
                                  "Pont-y-Pair over the Llugwy at Betws-y-Coed, its arches set on the rocks",
                                  "Pont-y-Pair dros y Llugwy ym Metws-y-Coed, a’i bwâu ar y creigiau"),
    "betws-y-coed-waterloo": fig("betws-y-coed", "2430433", "David Dixon", 640, 480,
                                 "Telford’s Waterloo Bridge over the Conwy, with its cast date of 1815 and inscription",
                                 "Pont Waterloo Telford dros y Gonwy, a’i dyddiad bwrw 1815 a’i harysgrif"),
})
