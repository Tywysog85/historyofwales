# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222b): Llangeitho, Llanddowror and
Pontardawe. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llangeitho-gwynfil-graves": fig("llangeitho", "6360870", "Robin Drayton", 640, 360,
                                     "The graveyard of Capel Gwynfil, with the houses of Llangeitho beyond",
                                     "Mynwent Capel Gwynfil, a thai Llangeitho y tu hwnt iddi"),
    "llangeitho-st-ceitho": fig("llangeitho", "5502975", "Peter Mackenzie", 640, 360,
                                "The parish church of St Ceitho, outside the village of Llangeitho",
                                "Eglwys blwyf Sant Ceitho, y tu allan i bentref Llangeitho"),
    "llangeitho-village-1992": fig("llangeitho", "4440596", "Ben Brooksbank", 640, 396,
                                   "The centre of Llangeitho in 1992",
                                   "Canol Llangeitho yn 1992"),
    "llanddowror-cross-stones": fig("llanddowror", "4588594", "welshbabe", 640, 480,
                                    "The two cross-carved stones in the field behind St Teilo’s Church, Llanddowror",
                                    "Y ddau faen â chroesau yn y cae y tu ôl i Eglwys Teilo, Llanddowror"),
    "llanddowror-gjones-portrait": fig("llanddowror", "7923881", "welshbabe", 479, 640,
                                       "A framed portrait and notices about Griffith Jones inside St Teilo’s Church, Llanddowror",
                                       "Portread mewn ffrâm a nodiadau am Griffith Jones yn Eglwys Teilo, Llanddowror"),
    "llanddowror-church-inside": fig("llanddowror", "7923873", "welshbabe", 479, 640,
                                     "Inside St Teilo’s Church, Llanddowror, looking towards the tower door, with the font among the pews",
                                     "Y tu mewn i Eglwys Teilo, Llanddowror, yn edrych tua drws y tŵr, a’r bedyddfaen ymysg y seddau"),
    "pontardawe-three-bridges": fig("pontardawe", "347810", "John Phoenix", 640, 480,
                                    "The old stone bridge over the Tawe at Pontardawe, between two modern bridges",
                                    "Yr hen bont garreg dros afon Tawe ym Mhontardawe, rhwng dwy bont fodern"),
    "pontardawe-st-peters": fig("pontardawe", "3871804", "Jaggery", 600, 640,
                                "St Peter’s Church, Pontardawe, and its tall spire, from High Street",
                                "Eglwys San Pedr, Pontardawe, a’i meindwr uchel, o’r Stryd Fawr"),
    "pontardawe-canal": fig("pontardawe", "133637", "Kevin Flynn", 640, 480,
                            "The Swansea Canal, still in water, at Pontardawe",
                            "Camlas Abertawe, a dŵr ynddi o hyd, ym Mhontardawe"),
})
