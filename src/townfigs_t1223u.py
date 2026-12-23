# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223u): Llanthony, Llanberis and
Tregynon. Each photo was checked on Geograph for its place (title, grid square and position) and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanthony-stdavid": fig("llanthony", "7128929", "Ian Capper", 640, 427,
                             "The little church of St David at Llanthony, with Church Cottage and a tower of the priory behind",
                             "Eglwys fach Dewi Sant yn Llanddewi Nant Hodni, gyda Church Cottage a thŵr y priordy y tu ôl"),
    "llanthony-nave": fig("llanthony", "7456536", "Mat Fascione", 639, 640,
                          "The arches of the nave of Llanthony Priory, built of red sandstone in the early 1200s",
                          "Bwâu corff eglwys Priordy Llanddewi Nant Hodni, a godwyd o dywodfaen coch ddechrau’r 1200au"),
    "llanthony-hotel": fig("llanthony", "7456555", "Mat Fascione", 640, 368,
                           "The Abbey Hotel at Llanthony, the old prior’s lodging, built into the priory’s south-west tower",
                           "Gwesty’r Abaty yn Llanddewi Nant Hodni, hen lety’r prior, wedi’i adeiladu i mewn i dŵr de-orllewinol y priordy"),
    "llanberis-stperis": fig("llanberis", "5705110", "Meirion", 640, 480,
                             "The old church of St Peris at Nant Peris, above Llyn Peris",
                             "Hen eglwys Sant Peris yn Nant Peris, uwchben Llyn Peris"),
    "llanberis-dolbadarn": fig("llanberis", "6623604", "Brian Deegan", 640, 439,
                               "The round keep of Dolbadarn Castle, built by Llywelyn the Great, with the mountains of the Llanberis Pass behind",
                               "Gorthwr crwn Castell Dolbadarn, a godwyd gan Lywelyn Fawr, gyda mynyddoedd Bwlch Llanberis y tu ôl"),
    "llanberis-hospital": fig("llanberis", "6060585", "Arthur C Harris", 640, 427,
                              "The former Dinorwig Quarry Hospital above Llyn Padarn, now a museum",
                              "Hen Ysbyty Chwarel Dinorwig uwchben Llyn Padarn, amgueddfa bellach"),
    "tregynon-church": fig("tregynon", "5017822", "Christine Johnstone", 640, 480,
                           "St Cynon’s church and churchyard, Tregynon",
                           "Eglwys Sant Cynon a’i mynwent, Tregynon"),
    "tregynon-gregynog": fig("tregynon", "3288243", "Penny Mayes", 640, 480,
                             "Gregynog Hall, its brick walls clad in concrete moulded and painted black and white",
                             "Neuadd Gregynog, a’i muriau brics dan goncrit wedi’i fowldio a’i baentio’n ddu a gwyn"),
    "tregynon-press": fig("tregynon", "6009894", "Penny Mayes", 480, 640,
                          "An iron hand printing press on show at Gregynog, home of the Gregynog Press",
                          "Gwasg argraffu haearn â llaw i’w gweld yng Ngregynog, cartref Gwasg Gregynog"),
})
