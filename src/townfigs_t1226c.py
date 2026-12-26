# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 26 December 2026 (batch t1226c): Llanwrtyd Wells, Ruthin and
Abercarn. Each photo was checked on Geograph for its place (title, description and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanwrtyd-wells-pont-rhyd-y-fferau": fig("llanwrtyd-wells", "3163966", "Jaggery", 640, 404,
        "Pont Rhyd-y-fferau carries the road over the Irfon in the centre of Llanwrtyd Wells",
        "Pont Rhyd-y-fferau’n cario’r ffordd dros yr Irfon yng nghanol Llanwrtyd"),
    "llanwrtyd-wells-old-church": fig("llanwrtyd-wells", "2611319", "Mike Faherty", 640, 480,
        "St David’s, the old parish church of Llanwrtyd, in its churchyard",
        "Eglwys Dewi Sant, hen eglwys blwyf Llanwrtyd, yn ei mynwent"),
    "llanwrtyd-wells-station": fig("llanwrtyd-wells", "3157223", "Jaggery", 640, 423,
        "The old station building at Llanwrtyd, on the Heart of Wales line",
        "Hen adeilad yr orsaf yn Llanwrtyd, ar Reilffordd Calon Cymru"),
    "ruthin-castle-ruins": fig("ruthin", "4690154", "Jeff Buck", 640, 427,
        "Ruins of Ruthin Castle, red sandstone among the grey stone of its walls",
        "Adfeilion castell Rhuthun, tywodfaen coch ymysg cerrig llwyd ei furiau"),
    "ruthin-old-courthouse": fig("ruthin", "302172", "Eirian Evans", 640, 480,
        "The timber-framed Old Courthouse on St Peter’s Square, Ruthin, which became a bank in 1926",
        "Yr Hen Lys ffrâm bren ar Sgwâr San Pedr, Rhuthun, a drowyd yn fanc yn 1926"),
    "ruthin-nantclwyd-house": fig("ruthin", "295771", "Eirian Evans", 640, 480,
        "Nantclwyd y Dre, the large timber-framed house of several periods in Ruthin",
        "Nantclwyd y Dre, y tŷ ffrâm bren mawr o sawl cyfnod yn Rhuthun"),
    "abercarn-ebbw": fig("abercarn", "5230565", "Jaggery", 640, 626,
        "The Ebbw at Abercarn, below the wooded hillside",
        "Afon Ebwy yn Abercarn, dan y llethr coediog"),
    "abercarn-welsh-church": fig("abercarn", "2243266", "Jaggery", 480, 640,
        "The Welsh Church at Abercarn, built by Sir Benjamin and Lady Hall in 1853",
        "Yr Eglwys Gymraeg yn Abercarn, a godwyd gan Syr Benjamin a’r Arglwyddes Hall yn 1853"),
    "abercarn-1878-memorial": fig("abercarn", "2800323", "Jeremy Bolwell", 640, 480,
        "The memorial in Abercarn cemetery to the Prince of Wales Colliery disaster of 1878, carved with the names of the dead",
        "Y gofeb ym mynwent Abercarn i drychineb Glofa Tywysog Cymru 1878, ag enwau’r meirw arni"),
})
