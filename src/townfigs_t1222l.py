# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222l): Ogmore-by-Sea, Laugharne
and Treherbert. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "ogmore-by-sea-beach-sands": fig("ogmore-by-sea", "7038737", "Eirian Evans", 640, 480,
                                     "The sands and rocky ledges of the beach at Ogmore-by-Sea, looking out to sea",
                                     "Tywod a silffoedd creigiog traeth Aberogwr, yn edrych allan i’r môr"),
    "ogmore-by-sea-castle-stones": fig("ogmore-by-sea", "6879542", "Philip Halling", 640, 480,
                                       "Ogmore Castle beside the river, with the stepping stones crossing the water",
                                       "Castell Ogwr wrth yr afon, gyda’r cerrig sarn yn croesi’r dŵr"),
    "ogmore-by-sea-coast-path": fig("ogmore-by-sea", "184282", "Linda Bailey", 640, 480,
                                    "The coast path on the grass above the shore, with the houses of Ogmore-by-Sea beyond",
                                    "Llwybr yr arfordir ar y glaswellt uwchben y traeth, gyda thai Aberogwr y tu hwnt"),
    "laugharne-castle-towers": fig("laugharne", "3274241", "Lynn Matthews", 640, 478,
                                   "The great round tower and walls of Laugharne Castle",
                                   "Tŵr crwn mawr a muriau Castell Talacharn"),
    "laugharne-town-hall-tower": fig("laugharne", "6412341", "Jonathan Thacker", 640, 480,
                                     "The Town Hall of Laugharne, of 1747, with its white clock tower",
                                     "Neuadd y Dref Talacharn, o 1747, gyda’i thŵr cloc gwyn"),
    "laugharne-boathouse-taf": fig("laugharne", "6787419", "Stephen McKay", 640, 422,
                                   "The Boathouse, home of Dylan Thomas from 1949 to 1953, above the Taf estuary",
                                   "Y Boathouse, cartref Dylan Thomas o 1949 hyd 1953, uwchben aber afon Taf"),
    "treherbert-valley-penpych": fig("treherbert", "1004395", "Kev Griffin", 640, 480,
                                     "Tynewydd and Treherbert in the Rhondda Fawr, seen from above the Penpych woodland",
                                     "Tynewydd a Threherbert yn y Rhondda Fawr, o’r uchelder uwchben coedwig Pen-pych"),
    "treherbert-station-line": fig("treherbert", "4028128", "Nigel Thompson", 640, 480,
                                   "Treherbert railway station, where the first passengers arrived in 1863",
                                   "Gorsaf reilffordd Treherbert, lle cyrhaeddodd y teithwyr cyntaf yn 1863"),
    "treherbert-bethany-chapel": fig("treherbert", "2785210", "Jaggery", 640, 480,
                                     "Bethany Baptist Chapel, Treherbert, with its pillared porch",
                                     "Capel y Bedyddwyr Bethany, Treherbert, gyda’i gyntedd colofnog"),
})
