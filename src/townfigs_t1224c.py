# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224c): Porthmadog, Llancarfan
and Llandudno. Each photo was checked on Geograph for its place (title, grid square and position) and looked at
before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "porthmadog-peniel": fig("porthmadog", "7857102", "Arthur C Harris", 640, 480,
                             "Capel Peniel, Tremadog, built in 1808–9, with its classical columns and pediment on the gable front",
                             "Capel Peniel, Tremadog, a godwyd yn 1808–9, gyda’i golofnau clasurol a’i bediment ar y talcen blaen"),
    "porthmadog-st-mary": fig("porthmadog", "369446", "Alan Fryer", 640, 428,
                              "St Mary’s Church, Tremadog, built for William Madocks in 1811, with its tall spire",
                              "Eglwys y Santes Fair, Tremadog, a godwyd i William Madocks yn 1811, gyda’i meindwr uchel"),
    "porthmadog-harbour": fig("porthmadog", "4607809", "Jeff Buck", 640, 427,
                              "Boats in Porthmadog harbour, the port built in the nineteenth century to ship the slate of Ffestiniog",
                              "Cychod yn harbwr Porthmadog, y porthladd a godwyd yn y bedwaredd ganrif ar bymtheg i allforio llechi Ffestiniog"),
    "llancarfan-st-cadog": fig("llancarfan", "7024466", "Colin Cheesman", 640, 480,
                               "St Cadog’s Church, Llancarfan, with its west tower, on the site of Cadog’s monastery",
                               "Eglwys Sant Cadog, Llancarfan, a’i thŵr gorllewinol, ar safle mynachlog Cadog"),
    "llancarfan-south-chapel": fig("llancarfan", "544640", "John Salmon", 464, 640,
                                   "Inside St Cadog’s, Llancarfan: the east window and altar of the south chapel",
                                   "Y tu mewn i Eglwys Sant Cadog, Llancarfan: ffenestr y dwyrain ac allor y capel deheuol"),
    "llancarfan-ford": fig("llancarfan", "373589", "Peter Wasp", 640, 480,
                           "The ford across the Carfan stream in the village of Llancarfan",
                           "Y rhyd dros nant Carfan ym mhentref Llancarfan"),
    "llandudno-st-tudno": fig("llandudno", "627446", "Eirian Evans", 640, 480,
                              "St Tudno’s Church on the northern slope of the Great Orme, above the sea",
                              "Eglwys Sant Tudno ar lethr ogleddol y Gogarth, uwchben y môr"),
    "llandudno-holy-trinity": fig("llandudno", "1718728", "David Dixon", 640, 480,
                                  "Holy Trinity Church, Mostyn Street, Llandudno, begun in 1865 for the growing resort",
                                  "Eglwys y Drindod Sanctaidd, Stryd Mostyn, Llandudno, a ddechreuwyd yn 1865 i’r dref wyliau a dyfai"),
    "llandudno-pier": fig("llandudno", "341447", "Eirian Evans", 640, 480,
                          "Llandudno Pier reaching out into the bay",
                          "Pier Llandudno yn ymestyn i’r bae"),
})
