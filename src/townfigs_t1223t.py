# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 23 December 2026 (batch t1223t): Raglan, Mynachlog-ddu and
Llandrindod Wells. Each photo was checked on Geograph for its place (title, grid square and position) and looked at
before use."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "raglan-castle-south": fig("raglan", "4099345", "Rob Farrow", 640, 480,
                               "Raglan Castle from the lawns to the south, with the Great Tower at the centre",
                               "Castell Rhaglan o’r lawntiau i’r de, gyda’r Tŵr Mawr yn y canol"),
    "raglan-moat-walk": fig("raglan", "6077680", "M J Roscoe", 640, 426,
                            "The moat walk round the Great Tower at Raglan Castle, with recesses in the wall that once held statues",
                            "Llwybr y ffos o amgylch y Tŵr Mawr yng Nghastell Rhaglan, gyda chilfachau yn y mur a fu unwaith yn dal cerfluniau"),
    "raglan-st-cadoc": fig("raglan", "7119327", "Eirian Evans", 640, 480,
                           "St Cadoc’s Church, Raglan, by the crossroads in the village",
                           "Eglwys Sant Cadog, Rhaglan, wrth y groesffordd yn y pentref"),
    "mynachlog-ddu-st-dogfael": fig("mynachlog-ddu", "1456191", "Natasha Ceridwen de Chroustchoff", 640, 480,
                                    "St Dogfael’s Church, Mynachlog-ddu, with its two naves side by side and its bellcote",
                                    "Eglwys Sant Dogfael, Mynachlog-ddu, gyda’i dau gorff ochr yn ochr a’i chlochdy"),
    "mynachlog-ddu-bethel": fig("mynachlog-ddu", "2589423", "Bill Boaden", 640, 428,
                                "Bethel Baptist Chapel, Mynachlog-ddu, with its graveyard",
                                "Capel Bethel y Bedyddwyr, Mynachlog-ddu, gyda’i fynwent"),
    "mynachlog-ddu-waldo-stone": fig("mynachlog-ddu", "2589396", "Bill Boaden", 640, 428,
                                     "The bluestone pillar on Rhos-fach common, the memorial to Waldo Williams, below the Preseli hills",
                                     "Y golofn o garreg las ar gomin Rhos-fach, y gofeb i Waldo Williams, islaw bryniau’r Preselau"),
    "llandrindod-wells-chalybeate": fig("llandrindod-wells", "4911140", "David Dixon", 640, 481,
                                        "The free chalybeate spring in Rock Park, Llandrindod Wells, its basin stained red by the iron in the water",
                                        "Y ffynnon haearn rydd yn Rock Park, Llandrindod, a’i basn wedi’i staenio’n goch gan yr haearn yn y dŵr"),
    "llandrindod-wells-lake": fig("llandrindod-wells", "4911107", "David Dixon", 640, 481,
                                  "Llandrindod Wells lake, made as a boating lake in 1872–73",
                                  "Llyn Llandrindod, a wnaed yn llyn cychod yn 1872–73"),
    "llandrindod-wells-spa-rock-park": fig("llandrindod-wells", "3572236", "Jaggery", 640, 532,
                                           "The old pump room of the spa in Rock Park, Llandrindod Wells",
                                           "Hen ystafell bwmp y sba yn Rock Park, Llandrindod"),
})
