# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 24 December 2026 (batch t1224g): Penmaenmawr, Flint and
Tonypandy. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "penmaenmawr-druidscircle": fig("penmaenmawr", "3266406", "Chris Andrews", 640, 480,
                                    "Standing stones of the Druids’ Circle, Meini Hirion, on the hills above Penmaenmawr, with the sea beyond",
                                    "Meini Cylch y Derwyddon, Meini Hirion, ar y bryniau uwchben Penmaenmawr, a’r môr y tu hwnt"),
    "penmaenmawr-stseiriol": fig("penmaenmawr", "2161010", "Meirion", 640, 480,
                                 "The tower of St Seiriol’s Church, Penmaenmawr, added in 1885",
                                 "Tŵr Eglwys Sant Seiriol, Penmaenmawr, a ychwanegwyd yn 1885"),
    "penmaenmawr-gladstone": fig("penmaenmawr", "6888113", "Gerald England", 640, 510,
                                 "The Gladstone Memorial of 1899 at the crossroads in Penmaenmawr, with the bronze bust of 1991 that replaced the stolen original",
                                 "Cofeb Gladstone o 1899 wrth y groesffordd ym Mhenmaenmawr, a’r penddelw efydd o 1991 a ddaeth yn lle’r gwreiddiol a ladratawyd"),
    "flint-greattower": fig("flint", "4161983", "Philip Halling", 640, 425,
                            "The Great Tower, the Donjon, of Flint Castle, with the Dee estuary behind",
                            "Y Tŵr Mawr, y Donjon, yng Nghastell y Fflint, ac aber Dyfrdwy y tu ôl iddo"),
    "flint-netower": fig("flint", "7808718", "David Smith", 640, 480,
                         "The ruined north-east tower of Flint Castle above the saltmarsh of the Dee",
                         "Tŵr gogledd-ddwyreiniol adfeiliedig Castell y Fflint uwchben morfa heli Dyfrdwy"),
    "flint-townhall": fig("flint", "1736659", "John S Turner", 640, 480,
                          "Flint Town Hall, built in 1840 to the design of John Welch",
                          "Neuadd y Dref y Fflint, a godwyd yn 1840 i gynllun John Welch"),
    "tonypandy-hoodstatue": fig("tonypandy", "2676072", "Jaggery", 640, 441,
                                "The statue of Archibald Hood above Llwynypia Road, Llwynypia",
                                "Cerflun Archibald Hood uwchben Ffordd Llwynypia, Llwynypia"),
    "tonypandy-ladylamp": fig("tonypandy", "2674225", "Jaggery", 480, 640,
                              "The Lady with the Lamp, first raised in Tonypandy square in 1909 and set up again in De Winton Street in 2010",
                              "Y Lady with the Lamp, a godwyd gyntaf yn sgwâr Tonypandy yn 1909 ac a godwyd eto yn Stryd De Winton yn 2010"),
    "tonypandy-ebenezer": fig("tonypandy", "2668758", "Jaggery", 640, 480,
                              "Ebenezer Welsh Independent Chapel, Dunraven Street, Tonypandy",
                              "Capel Annibynnol Cymraeg Ebeneser, Stryd Dunraven, Tonypandy"),
})
