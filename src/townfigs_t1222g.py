# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222g): Gresford, Penmynydd and
Treharris. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "gresford-church": fig("gresford", "5928545", "Richard Hoare", 640, 400,
                           "All Saints’ Church, Gresford, with its tower crowned by pinnacles and figures",
                           "Eglwys yr Holl Saint, Gresffordd, a’i thŵr â phinaclau a delwau ar ei ben"),
    "gresford-strode": fig("gresford", "5928522", "Richard Hoare", 640, 427,
                           "Strode House, built in 1725 as a school and named after Dame Margaret Strode, and the almshouses beside it, Gresford",
                           "Tŷ Strode, a godwyd yn 1725 yn ysgol ac a enwyd ar ôl y Fonesig Margaret Strode, a’r elusendai wrth ei ymyl, Gresffordd"),
    "gresford-wheel": fig("gresford", "5801642", "Richard Hoare", 640, 427,
                          "The Gresford disaster memorial, made from a winding wheel of the colliery",
                          "Cofeb trychineb Gresffordd, a wnaed o un o olwynion weindio’r lofa"),
    "penmynydd-church": fig("penmynydd", "520441", "Eric Jones", 640, 361,
                            "The church of St Gredifael, Penmynydd, the church of the Tudors",
                            "Eglwys Sant Gredifael, Penmynydd, eglwys y Tuduriaid"),
    "penmynydd-plas": fig("penmynydd", "515527", "Eric Jones", 640, 480,
                          "The gateway to Plas Penmynydd, the home of the Tudors of Penmynydd, among its trees",
                          "Y fynedfa i Blas Penmynydd, cartref Tuduriaid Penmynydd, ymhlith ei goed"),
    "penmynydd-almshouses": fig("penmynydd", "4176580", "Chris Andrews", 640, 480,
                                "Tai Lewis Rogers, the old almshouses of Penmynydd, in a long row beside the road",
                                "Tai Lewis Rogers, hen elusendai Penmynydd, mewn rhes hir ger y ffordd"),
    "treharris-colliery": fig("treharris", "1728328", "Tom Jolliffe", 640, 421,
                              "The entrance to Deep Navigation Colliery, Treharris, with its headframe behind, in the days of the National Coal Board",
                              "Y fynedfa i Lofa’r Deep Navigation, Treharris, a’i ffrâm ben y tu ôl, yn nyddiau’r Bwrdd Glo Cenedlaethol"),
    "treharris-coaltrain": fig("treharris", "841423", "roger geach", 640, 429,
                               "A train of coal from Deep Navigation Colliery heading down the valley, with the colliery headframes behind",
                               "Trên o lo o Lofa’r Deep Navigation yn mynd i lawr y cwm, a fframiau pen y lofa y tu ôl"),
    "treharris-park": fig("treharris", "3045941", "Robin Drayton", 640, 480,
                          "Taff Bargoed Community Park, with houses of Treharris on the right",
                          "Parc Cymunedol Taf Bargoed, a thai Treharris ar y dde"),
})
