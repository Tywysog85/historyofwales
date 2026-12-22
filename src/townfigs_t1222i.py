# -*- coding: utf-8 -*-
"""In-text Geograph photos for three town pages grown on 22 December 2026 (batch t1222i): Amlwch, Penmachno and
Rhosllannerchrugog. Each photo was checked on Geograph for its place (title, grid square and position) and looked at."""
FIGS = {}  # set first: townfigs imports this file back while it loads
from townfigs import fig  # noqa: E402

FIGS.update({
    "amlwch-st-eleth": fig("amlwch", "3996984", "Eirian Evans", 640, 470,
                           "St Eleth’s Church, Amlwch, built in 1800, with its tower and pinnacles above Market Street",
                           "Eglwys Sant Eleth, Amlwch, a godwyd yn 1800, a’i thŵr a’i phinaclau uwchben Stryd y Farchnad"),
    "amlwch-port-harbour": fig("amlwch", "4637733", "Meg Hoare", 640, 480,
                               "The narrow harbour of Amlwch Port, cut into the rock, looking out to sea",
                               "Harbwr cul Porth Amlwch, wedi’i naddu i’r graig, yn edrych allan i’r môr"),
    "amlwch-parys-windmill": fig("amlwch", "8153486", "Eirian Evans", 480, 640,
                                 "The tower of the five-sailed windmill of 1878 on the top of Parys Mountain",
                                 "Tŵr melin wynt bum hwyl 1878 ar gopa Mynydd Parys"),
    "penmachno-carausius-stone": fig("penmachno", "1839339", "Richard Hoare", 480, 640,
                                     "The Carausius stone in St Tudclud’s Church, Penmachno, with the chi-rho cut above its Latin words",
                                     "Carreg Carausius yn Eglwys Sant Tudclud, Penmachno, a’r chi-rho wedi’i dorri uwchben ei geiriau Lladin"),
    "penmachno-tudclud-church": fig("penmachno", "7483225", "Richard Hoare", 640, 427,
                                    "St Tudclud’s Church, Penmachno, rebuilt about 1857, seen across its churchyard",
                                    "Eglwys Sant Tudclud, Penmachno, a ailgodwyd tua 1857, ar draws ei mynwent"),
    "penmachno-from-bridge": fig("penmachno", "5424149", "Richard Hoare", 640, 480,
                                 "Cottages of Penmachno seen from the bridge, with the wooded hills of the valley behind",
                                 "Bythynnod Penmachno o’r bont, a bryniau coediog y dyffryn y tu ôl iddynt"),
    "rhos-mynydd-seion": fig("rhosllannerchrugog", "830456", "Peter Craine", 630, 420,
                             "Mynydd Seion, the Independent chapel at Ponciau in Rhos, where Caradog Roberts was organist from 1894",
                             "Mynydd Seion, capel yr Annibynwyr yn y Ponciau, Rhos, lle bu Caradog Roberts yn organydd o 1894"),
    "rhos-penuel": fig("rhosllannerchrugog", "830205", "Peter Craine", 630, 420,
                       "Penuel, the Baptist chapel of Rhos, with its red front on the corner of Campbell Street",
                       "Penuel, capel y Bedyddwyr yn Rhos, a’i ffrynt coch ar gornel Stryd Campbell"),
    "rhos-stiwt-front": fig("rhosllannerchrugog", "729944", "Eirian Evans", 480, 640,
                            "The Stiwt, with its clock cupola and the words Plas Mwynwyr Rhos above the columns",
                            "Y Stiwt, a’i gwpola cloc a’r geiriau Plas Mwynwyr Rhos uwchben y colofnau"),
})
