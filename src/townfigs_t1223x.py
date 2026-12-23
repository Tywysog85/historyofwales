# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223x): Llanarthne,
Penrhyndeudraeth and Llandybie. Each photo was checked on Geograph for its place (title, grid square and position)
and looked at before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanarthne-church": fig("llanarthne", "6874793", "Philip Halling", 640, 480,
                             "St David’s Church, Llanarthne, with its whitewashed west tower among the old gravestones",
                             "Eglwys Dewi Sant, Llanarthne, a’i thŵr gorllewinol gwyngalchog ymysg yr hen gerrig beddau"),
    "llanarthne-paxtons-tower": fig("llanarthne", "6874349", "Philip Halling", 640, 480,
                                    "Paxton’s Tower on its hilltop above Llanarthne, with its round corner turrets and the six-sided lookout",
                                    "Tŵr Paxton ar ben ei fryn uwchben Llanarthne, gyda’i dyredau crwn ar y corneli a’r gwylfa chwe ochr"),
    "llanarthne-glasshouse": fig("llanarthne", "4954128", "M J Richardson", 640, 480,
                                 "The Great Glasshouse of the National Botanic Garden of Wales, set low into its grassy hillside, seen across the planted beds",
                                 "Tŷ Gwydr Mawr Gardd Fotaneg Genedlaethol Cymru, yn isel yn ei fryn glaswelltog, dros y gwelyau o blanhigion"),
    "penrhyndeudraeth-castell": fig("penrhyndeudraeth", "7437708", "Arthur C Harris", 640, 480,
                                    "Castell Deudraeth near Penrhyndeudraeth, the house David Williams castellated in the 1840s and 1850s",
                                    "Castell Deudraeth ger Penrhyndeudraeth, y tŷ a gafodd fylchfuriau gan David Williams yn y 1840au a’r 1850au"),
    "penrhyndeudraeth-trinity": fig("penrhyndeudraeth", "4130596", "Arthur C Harris", 640, 446,
                                    "Holy Trinity Church, Penrhyndeudraeth, built in 1858, with its bellcote and slate gravestones",
                                    "Eglwys y Drindod Sanctaidd, Penrhyndeudraeth, a godwyd yn 1858, gyda’i chlochdy a’i cherrig beddau llechi"),
    "penrhyndeudraeth-briwet": fig("penrhyndeudraeth", "2108368", "Peter Trimming", 640, 426,
                                   "A train crossing the old timber bridge of Pont Briwet over the Dwyryd estuary at dusk, before the bridge was replaced",
                                   "Trên yn croesi hen bont bren Pont Briwet dros aber y Ddwyryd gyda’r hwyr, cyn codi pont newydd yn ei lle"),
    "llandybie-church": fig("llandybie", "4445330", "Jaggery", 640, 419,
                            "St Tybïe’s Church, Llandybie, with its tall embattled tower",
                            "Eglwys Santes Tybïe, Llandybïe, gyda’i thŵr tal bylchog"),
    "llandybie-limekilns": fig("llandybie", "4998753", "Chris Andrews", 480, 640,
                               "The later concrete kilns of the Cil-yr-ychen limeworks near Llandybie, their three arches half hidden by ivy",
                               "Odynau concrit diweddarach gwaith calch Cil-yr-ychen ger Llandybïe, a’u tri bwa dan eiddew"),
    "llandybie-gorsedd": fig("llandybie", "4444791", "Jaggery", 640, 368,
                             "The Gorsedd stone circle of the 1944 National Eisteddfod at Llandybie, with the flat central stone of the Gorsedd",
                             "Cylch cerrig Gorsedd Eisteddfod Genedlaethol 1944 yn Llandybïe, a charreg wastad yr Orsedd yn ei ganol"),
})
