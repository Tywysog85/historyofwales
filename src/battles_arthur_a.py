"""Four of King Arthur's twelve battles in the History of the Britons, chapter 56 (Arthurian pages, night 6, 23 Dec 2026):
the river Glein, the four battles of the Dubglas, the river Bassas and the Celidon Wood. Write-ups in
src/battle_long_arthur_a.py. Sited as in the long read on Arthur's battles (src/arthurs_battles.py): Wilson and
Blackett's northern campaign of Arthur II, on W. F. Skene's sites of 1868.

src/ref_battles.py adds them with B(**row) for row in ROWS and VS.update(VS) (see the wire notes); src/battlepages.py
takes SEO into its SEO table. The year 500 only keeps them in order just before Badon ("c. 500" in src/ref_battles.py),
with ids that sort before "badon"; the date shown is "Before Badon". No map point: they were fought in the North.
"""

_SEE = ["person-arthur.html", "story-arthurs-battles.html", "story-arthur-ii.html", "battles.html#b-badon"]

ROWS = [
    dict(id="arth01glein", en="The River Glein", cy="Afon Glein", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn="Arthur, chosen to lead the kings of the Britons, against the Saxons", sCy="Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Saeson",
         tEn="The first of Arthur’s twelve battles in the History of the Britons was fought at the mouth of the river Glein. W. F. Skene placed it on the Glen in Ayrshire, where it runs into the Irvine, and Wilson and Blackett count it in the northern campaign of Arthur II.",
         tCy="Ymladdwyd y gyntaf o ddeuddeg brwydr Arthur yn yr Historia Brittonum yn aber afon Glein. Gosododd W. F. Skene hi ar afon Glen yn Ayrshire, lle mae’n llifo i’r Irvine, ac mae Wilson a Blackett yn ei chyfrif yn ymgyrch ogleddol Arthur II.",
         see=_SEE, win="w"),
    dict(id="arth02dubglas", en="The Four Battles of the Dubglas", cy="Pedair Brwydr y Dubglas", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn="Arthur, chosen to lead the kings of the Britons, against the Saxons", sCy="Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Saeson",
         tEn="Arthur’s second, third, fourth and fifth battles were fought on the river Dubglas in the region of Linnuis. W. F. Skene found them on the two Douglas waters that run into Loch Lomond in the Lennox, beneath Ben Arthur.",
         tCy="Ymladdwyd ail, trydedd, pedwaredd a phumed frwydr Arthur ar afon Dubglas yn ardal Linnuis. Canfu W. F. Skene hwy ar y ddwy afon Douglas sy’n llifo i Loch Lomond yn y Lennox, dan Ben Arthur.",
         see=_SEE + ["person-urien-rheged.html"], win="w"),
    dict(id="arth06bassas", en="The River Bassas", cy="Afon Bassas", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn="Arthur, chosen to lead the kings of the Britons, against the Saxons", sCy="Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Saeson",
         tEn="Arthur’s sixth battle was fought on the river Bassas. W. F. Skene found the name in Dunipais, the old form of Dunipace on the Carron, and set the battle on the Bonny Water, which flows into the Carron opposite.",
         tCy="Ymladdwyd chweched frwydr Arthur ar afon Bassas. Canfu W. F. Skene yr enw yn Dunipais, hen ffurf Dunipace ar y Carron, a gosod y frwydr ar afon Bonny, sy’n llifo i’r Carron gyferbyn.",
         see=_SEE, win="w"),
    dict(id="arth07celidon", en="Cat Coit Celidon (Coed Celyddon)", cy="Cat Coit Celidon (Coed Celyddon)", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn="Arthur, chosen to lead the kings of the Britons, against the Saxons", sCy="Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Saeson",
         tEn="Arthur’s seventh battle was fought in the wood of Celidon, which the Britons called Cat Coit Celidon. W. F. Skene found the forest in upper Tweeddale, and it is the same Coed Celyddon that the poems of Myrddin remember.",
         tCy="Ymladdwyd seithfed frwydr Arthur yng nghoed Celidon, a alwai’r Brythoniaid yn Cat Coit Celidon. Canfu W. F. Skene y goedwig ym mlaenau Dyffryn Tweed, a dyma’r un Coed Celyddon ag a gofir yng ngherddi Myrddin.",
         see=_SEE + ["person-myrddin.html", "person-gwenddolau.html", "battles.html#b-arfderydd"], win="w"),
]

VS = {r["id"]: "saxons" for r in ROWS}

# Search titles without the sorting year (src/battlepages.py SEO: title gets " · History of Wales"; desc under 155 characters)
SEO = {
    "arth01glein": dict(title="The River Glein: King Arthur’s First Battle",
                        desc="Arthur’s first battle, at the mouth of the river Glein: the History of the Britons, Skene’s Glen in Ayrshire and the northern campaign of Arthur II.",
                        about=["River Glein", "King Arthur", "Historia Brittonum", "Athrwys ap Meurig"]),
    "arth02dubglas": dict(title="The Four Battles of the Dubglas: King Arthur in the Lennox",
                          desc="Arthur’s four battles on the river Dubglas in Linnuis: the Douglas waters of Loch Lomond, Ben Arthur and the wall called Gual.",
                          about=["River Dubglas", "Linnuis", "King Arthur", "Ben Arthur", "Historia Brittonum"]),
    "arth06bassas": dict(title="The River Bassas: King Arthur’s Sixth Battle",
                         desc="Arthur’s sixth battle, on the river Bassas: Skene’s Bonny Water by Dunipace on the Carron, and Arthur’s O’on.",
                         about=["River Bassas", "King Arthur", "Dunipace", "Historia Brittonum"]),
    "arth07celidon": dict(title="Cat Coit Celidon: King Arthur’s Battle in Coed Celyddon",
                          desc="Arthur’s seventh battle, Cat Coit Celidon, in the forest of Coed Celyddon: Tweeddale, the poems of Myrddin and Arfderydd.",
                          about=["Cat Coit Celidon", "Coed Celyddon", "King Arthur", "Myrddin", "Historia Brittonum"]),
}
