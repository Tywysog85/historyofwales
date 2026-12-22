# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222c): Six Bells, Carew and
Llantwit Major. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "six-bells-hotel": fig("six-bells", "2272173", "Jaggery", 640, 536,
                           "The Six Bells Hotel on Victoria Road, Six Bells, the inn whose name the village shares",
                           "Gwesty’r Six Bells ar Ffordd Victoria, Six Bells, y dafarn y mae’r pentref yn rhannu ei henw"),
    "six-bells-memorial": fig("six-bells", "2274154", "Jaggery", 640, 480,
                              "The first memorial in Six Bells to the men who died in the disaster of 28 June 1960",
                              "Y gofeb gyntaf yn Six Bells i’r dynion a fu farw yn nhrychineb 28 Mehefin 1960"),
    "six-bells-guardian": fig("six-bells", "7474030", "M J Roscoe", 640, 426,
                              "The Guardian on its plinth in Parc Arael Griffin, Six Bells",
                              "Y Gwarcheidwad ar ei blinth ym Mharc Arael Griffin, Six Bells"),
    "carew-castle-pond": fig("carew", "2607546", "Philip Halling", 640, 425,
                             "Carew Castle seen across the millpond from the dam by the tidal mill",
                             "Castell Caeriw dros y pwll melin o’r argae ger y felin lanw"),
    "carew-st-mary": fig("carew", "8021000", "M J Roscoe", 640, 427,
                         "The Church of St Mary, Carew Cheriton, with its tower of about 1500",
                         "Eglwys y Santes Fair, Caeriw Cheriton, a’i thŵr o tua 1500"),
    "carew-control-tower": fig("carew", "2736533", "Scott Lewis", 640, 480,
                               "The restored Second World War control tower of the Carew Cheriton airfield",
                               "Tŵr rheoli adferedig o’r Ail Ryfel Byd ar faes awyr Caeriw Cheriton"),
    "llantwit-major-st-illtud": fig("llantwit-major", "7035313", "Eirian Evans", 640, 480,
                                    "St Illtud’s Church, Llantwit Major, with its tower between the west and east churches",
                                    "Eglwys Sant Illtud, Llanilltud Fawr, a’i thŵr rhwng yr eglwys orllewinol a’r eglwys ddwyreiniol"),
    "llantwit-major-dovecote": fig("llantwit-major", "6879486", "Philip Halling", 480, 640,
                                   "The round dovecote of the 1200s that served Tewkesbury Abbey’s grange at Llantwit Major",
                                   "Colomendy crwn o’r 1200au a wasanaethai faenor Abaty Tewkesbury yn Llanilltud Fawr"),
    "llantwit-major-old-place": fig("llantwit-major", "3038409", "John Lord", 640, 480,
                                    "The ruin of Old Place, the Elizabethan manor house of 1596 in Llantwit Major",
                                    "Adfail yr Old Place, maenordy Elisabethaidd 1596 yn Llanilltud Fawr"),
})
