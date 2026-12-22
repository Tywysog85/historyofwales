# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222n): Clynnog Fawr,
Llanfairfechan and Presteigne. Each photo was checked on Geograph for its place (title, grid square and position)
and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "clynnog-fawr-bachwen-cromlech": fig("clynnog-fawr", "8225311", "Bill Harrison", 640, 427,
                                         "The Bachwen burial chamber at Clynnog Fawr, its capstone on upright stones above the sea",
                                         "Siambr gladdu Bachwen yng Nghlynnog Fawr, a’i maen capan ar feini unionsyth uwchben y môr"),
    "clynnog-fawr-church-chapel": fig("clynnog-fawr", "5559152", "Gordon Hatton", 640, 480,
                                      "St Beuno’s Church, Clynnog Fawr, from the south, with its west tower and, on the left, St Beuno’s Chapel",
                                      "Eglwys Beuno, Clynnog Fawr, o’r de, gyda’i thŵr gorllewinol ac, ar y chwith, Capel Beuno"),
    "clynnog-fawr-beuno-well": fig("clynnog-fawr", "8367472", "Mat Fascione", 517, 640,
                                   "Ffynnon Beuno, St Beuno’s Well, at Clynnog Fawr, with its stone steps and walls",
                                   "Ffynnon Beuno yng Nghlynnog Fawr, gyda’i grisiau a’i muriau carreg"),
    "llanfairfechan-st-mary-church": fig("llanfairfechan", "2729282", "Meirion", 640, 480,
                                         "Eglwys y Santes Fair, St Mary’s Church, Llanfairfechan, consecrated in 1849",
                                         "Eglwys y Santes Fair, Llanfairfechan, a gysegrwyd yn 1849"),
    "llanfairfechan-christ-church": fig("llanfairfechan", "6111093", "Eirian Evans", 640, 480,
                                        "Christ Church, Llanfairfechan, now St Mary and Christ Church, with its tall spire",
                                        "Christ Church, Llanfairfechan, sydd bellach yn Eglwys y Santes Fair a Christ Church, gyda’i meindwr uchel"),
    "llanfairfechan-the-close": fig("llanfairfechan", "1303996", "sion roberts", 640, 426,
                                    "The Close, Llanfairfechan, the lane of white houses by Herbert Luck North",
                                    "The Close, Llanfairfechan, y lôn o dai gwyn gan Herbert Luck North"),
    "presteigne-st-andrew-church": fig("presteigne", "7578620", "Adrian Taylor", 640, 480,
                                       "St Andrew’s Church, Presteigne, the church that gave the town its name Llanandras",
                                       "Eglwys Sant Andreas, Llanandras, yr eglwys a roddodd i’r dref ei henw"),
    "presteigne-judges-lodging": fig("presteigne", "5477419", "Stephen McKay", 426, 640,
                                     "The columned front of the Judge’s Lodging, Llety’r Barnwr, in Presteigne",
                                     "Blaen colofnog Llety’r Barnwr yn Llanandras"),
    "presteigne-radnorshire-arms": fig("presteigne", "5477235", "Stephen McKay", 426, 640,
                                       "The timber-framed porch of the Radnorshire Arms, Presteigne, dated 1616",
                                       "Porth ffrâm bren y Radnorshire Arms, Llanandras, â’r dyddiad 1616 arno"),
})
