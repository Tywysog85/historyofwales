# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222p): Llanddewi Brefi, Denbigh
and Loughor. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "llanddewi-brefi-church": fig("llanddewi-brefi", "5797903", "Peter Wood", 640, 480,
                                  "St David’s Church, Llanddewi Brefi, from the south-east, its great tower above the chancel and the churchyard",
                                  "Eglwys Dewi Sant, Llanddewi Brefi, o’r de-ddwyrain, a’i thŵr mawr uwchben y gangell a’r fynwent"),
    "llanddewi-brefi-tower-south": fig("llanddewi-brefi", "6910501", "Philip Halling", 480, 640,
                                       "The south side of the tower at Llanddewi Brefi, where the arch of the lost south transept is filled with a door",
                                       "Ochr ddeheuol y tŵr yn Llanddewi Brefi, lle mae drws yn llenwi bwa’r adain ddeheuol a gollwyd"),
    "llanddewi-brefi-drove-road": fig("llanddewi-brefi", "1420690", "Roger D Kidd", 640, 477,
                                      "The old drove road from Abergwesyn and Soar-y-Mynydd coming into the centre of Llanddewi Brefi",
                                      "Yr hen ffordd borthmyn o Abergwesyn a Soar-y-Mynydd yn dod i ganol Llanddewi Brefi"),
    "denbigh-burgess-gate": fig("denbigh", "7372427", "Colin Park", 640, 360,
                                "The Burgess Gate, the main way into the walled town of Denbigh",
                                "Porth y Bwrdeisiaid, y brif fynedfa i dref gaerog Dinbych"),
    "denbigh-leicester-church": fig("denbigh", "3635004", "Philip Halling", 640, 425,
                                    "The ruined walls of Leicester’s Church on the castle hill at Denbigh, begun in 1578 and never finished",
                                    "Muriau adfeiliedig Eglwys Leicester ar fryn y castell yn Ninbych, a ddechreuwyd yn 1578 ac na orffennwyd erioed"),
    "denbigh-friary": fig("denbigh", "707808", "Eirian Evans", 480, 640,
                          "The church of the Carmelite friary, the White Friars, below the hill at Denbigh, with its great east window",
                          "Eglwys brodordy’r Carmeliaid, y Brodyr Gwynion, islaw’r bryn yn Ninbych, a’i ffenestr ddwyreiniol fawr"),
    "loughor-castle-tower": fig("loughor", "6874221", "Philip Halling", 640, 480,
                                "The ruined tower of Loughor Castle on its mound above the estuary",
                                "Tŵr adfeiliedig Castell Casllwchwr ar ei domen uwchben yr aber"),
    "loughor-old-town-hall": fig("loughor", "4924565", "Jaggery", 640, 442,
                                 "The Old Town Hall of the borough of Loughor on Castle Street, built in 1867, with its outside stair to the old council room",
                                 "Hen Neuadd y Dref bwrdeistref Casllwchwr ar Stryd y Castell, a godwyd yn 1867, a’i grisiau allanol i hen ystafell y cyngor"),
    "loughor-moriah": fig("loughor", "4878943", "Jaggery", 640, 398,
                          "Moriah, Loughor: on the left the chapel of 1842, later the schoolroom, on the right the chapel of 1898, and Evan Roberts’s memorial between them",
                          "Moriah, Casllwchwr: ar y chwith capel 1842, yr ysgoldy wedyn, ar y dde capel 1898, a chofeb Evan Roberts rhyngddynt"),
})
