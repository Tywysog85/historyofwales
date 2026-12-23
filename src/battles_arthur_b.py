"""Four more of King Arthur's twelve battles in the History of the Britons, chapter 56 (Arthurian pages, night 7, 23 Dec
2026): Castellum Guinnion, the City of the Legion, the shore of the river Tribruit and the mountain Agned. Write-ups in
src/battle_long_arthur_b.py. Sited as in the long read on Arthur's battles (src/arthurs_battles.py): Wilson and
Blackett's northern campaign of Arthur II, on W. F. Skene's sites of 1868 (Stow in Wedale, Dumbarton, the Forth at
Stirling, Edinburgh).

Same pattern as src/battles_arthur_a.py: src/ref_battles.py adds them with B(**row) for row in ROWS and VS.update(VS);
src/battlepages.py takes SEO into its SEO table. Year 500 keeps them in order just before Badon, ids sort before
"badon" and after the night-6 ids; the date shown is "Before Badon". No map point: they were fought in the North.
"""

_SEE = ["person-arthur.html", "story-arthurs-battles.html", "story-arthur-ii.html", "battles.html#b-badon"]
_S_EN = "Arthur, chosen to lead the kings of the Britons, against the Saxons"
_S_CY = "Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Saeson"

ROWS = [
    dict(id="arth08guinnion", en="Castellum Guinnion", cy="Castell Guinnion", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn=_S_EN, sCy=_S_CY,
         tEn="Arthur’s eighth battle was fought at Castellum Guinnion, the White Fort, where he carried the image of Saint Mary on his shoulders and the enemy fled all day. W. F. Skene found it at Stow in Wedale, the ‘dale of woe’, whose church of St Mary kept fragments of the image through the Middle Ages.",
         tCy="Ymladdwyd wythfed frwydr Arthur yng Nghastell Guinnion, y Gaer Wen, lle cariodd ddelw’r Santes Fair ar ei ysgwyddau a ffodd y gelyn drwy’r dydd. Canfu W. F. Skene hi yn Stow yn Wedale, ‘cwm y gwae’, a chadwodd ei heglwys i Fair ddarnau’r ddelw drwy’r Oesoedd Canol.",
         see=_SEE, win="w"),
    dict(id="arth09legion", en="The City of the Legion", cy="Dinas y Lleng", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn=_S_EN, sCy=_S_CY,
         tEn="Arthur’s ninth battle was fought in the City of the Legion, Kairlium in the British tongue. W. F. Skene found it at Dumbarton, Alclud, the Rock of the Clyde and fortress of the Britons of Strathclyde, which a record of David II in 1367 calls ‘Castrum Arthuri’.",
         tCy="Ymladdwyd nawfed frwydr Arthur yn Ninas y Lleng, Kairlium yn iaith y Brythoniaid. Canfu W. F. Skene hi yn Dumbarton, Alclud, Craig y Clud a chaer Brythoniaid Ystrad Clud, a elwir ‘Castrum Arthuri’ mewn cofnod gan Dafydd II yn 1367.",
         see=_SEE + ["story-hen-ogledd.html"], win="w"),
    dict(id="arth10tribruit", en="The Shore of the River Tribruit", cy="Glan Afon Tribruit", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn=_S_EN, sCy=_S_CY,
         tEn="Arthur’s tenth battle was fought on the shore of the river Tribruit, Tryfrwyd, where the Black Book poem Pa gur sets Bedwyr cutting down the enemy by the hundred. W. F. Skene found the river in Werid, the British name of the Forth, and the battle on the shore below Stirling.",
         tCy="Ymladdwyd degfed frwydr Arthur ar lan afon Tribruit, Tryfrwyd, lle mae cerdd Pa gur yn y Llyfr Du yn gosod Bedwyr yn torri’r gelyn i lawr wrth y cant. Canfu W. F. Skene yr afon yn Werid, enw Brythonig afon Forth, a’r frwydr ar y traeth islaw Stirling.",
         see=_SEE + ["event-the-black-book-of-carmarthen.html"], win="w"),
    dict(id="arth11agned", en="Mount Agned", cy="Mynydd Agned", year=500, dEn="Before Badon", dCy="Cyn Baddon", geo=None, era="saints",
         sEn="Arthur, chosen to lead the kings of the Britons, against the Picts, the Cat Bregion", sCy="Arthur, a ddewiswyd i arwain brenhinoedd y Brythoniaid, yn erbyn y Pictiaid, y Cat Bregion",
         tEn="Arthur’s eleventh battle was fought on the mountain called Agned, Breguoin in some copies. W. F. Skene found Mynydd Agned at Edinburgh, Din Eidyn of the Gododdin, where Arthur’s Seat keeps the name, and the Black Book poem Pa gur sets Arthur fighting in Mynydd Eiddyn.",
         tCy="Ymladdwyd unfed frwydr ar ddeg Arthur ar y mynydd a elwir Agned, Breguoin mewn rhai copïau. Canfu W. F. Skene Fynydd Agned yng Nghaeredin, Din Eidyn y Gododdin, lle mae Arthur’s Seat yn cadw’r enw, ac mae cerdd Pa gur yn y Llyfr Du yn gosod Arthur yn ymladd ym Mynydd Eiddyn.",
         see=_SEE + ["story-hen-ogledd.html", "text-y-gododdin.html", "story-efrog.html"], win="w"),
]

VS = {r["id"]: "saxons" for r in ROWS}
VS["arth11agned"] = "picts"

# Search titles without the sorting year (src/battlepages.py SEO: title gets " · History of Wales"; desc under 155 characters)
SEO = {
    "arth08guinnion": dict(title="Castellum Guinnion: King Arthur’s Battle Under Mary’s Image",
                           desc="Arthur’s eighth battle, at Castellum Guinnion, where he carried the image of St Mary: Skene’s Stow in Wedale, the dale of woe.",
                           about=["Castellum Guinnion", "King Arthur", "Stow of Wedale", "Historia Brittonum"]),
    "arth09legion": dict(title="The City of the Legion: King Arthur’s Ninth Battle at Dumbarton",
                         desc="Arthur’s ninth battle, in the City of the Legion: Skene’s Dumbarton, Alclud, the Rock of the Clyde, called Castrum Arthuri in 1367.",
                         about=["City of the Legion", "King Arthur", "Dumbarton Rock", "Alt Clut", "Historia Brittonum"]),
    "arth10tribruit": dict(title="The Shore of the River Tribruit: King Arthur’s Tenth Battle",
                           desc="Arthur’s tenth battle, on the shore of the Tribruit, Tryfrwyd in the Welsh poem Pa gur: Bedwyr, Manawydan and the Forth at Stirling.",
                           about=["Tribruit", "Tryfrwyd", "Pa gur", "King Arthur", "Bedwyr"]),
    "arth11agned": dict(title="Mount Agned: King Arthur’s Eleventh Battle at Edinburgh",
                        desc="Arthur’s eleventh battle, on Mount Agned or Breguoin: Skene’s Edinburgh, Din Eidyn of the Gododdin, Arthur’s Seat and Cat Bregion.",
                        about=["Mount Agned", "Breguoin", "King Arthur", "Edinburgh", "Arthur’s Seat"]),
}
