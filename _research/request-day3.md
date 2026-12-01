# Research request, day 3 (Dictionary people + Coflein sites)

Same as days 1 and 2: save plain text (HTML stripped, full article, source URL on line 1) to `_research/day3/<key>-*.txt`,
then commit `_research/day3/` to branch `claude/project-thread-3rpeen` and push. Tips: the Dictionary's A–Z browse
pages give article ids; Coflein refuses scripts (403) but the built-in browser reads it; Commons wants ~8 s between requests.
If a person has no Dictionary article of their own, write `NONE` in `<key>-dwb-en.txt` and move on.

## People: Dictionary of Welsh Biography article, English AND Welsh (`<key>-dwb-en.txt`, `<key>-dwb-cy.txt`)
- richard-clough: Sir Richard Clough, c. 1530–1570, merchant of Antwerp, Royal Exchange, Bachegraig and Plas Clough
- william-herbert-earl-1570: William Herbert, first Earl of Pembroke of the second creation, c. 1501–1570
- george-owen-henllys: George Owen of Henllys, 1552–1613, historian of Pembrokeshire
- david-powel: David Powel, c. 1540–1598, Historie of Cambria 1584
- roger-williams: Sir Roger Williams, c. 1539–1595, soldier and writer
- robert-vaughan-hengwrt: Robert Vaughan of Hengwrt, c. 1592–1667, antiquary, the Hengwrt manuscripts
- charles-edwards: Charles Edwards, 1628–c. 1691, author of Y Ffydd Ddi-ffuant
- vavasor-powell: Vavasor Powell, 1617–1670, preacher

## Sites: Coflein record (full description, NPRN) and the Cadw or official page (`<key>-coflein.txt`, `<key>-cadw.txt`)
- trefignath: Trefignath burial chamber, Holy Island, Anglesey (Cadw)
- lligwy: Lligwy burial chamber, Moelfre, Anglesey (Cadw)
- gors-fawr: Gors Fawr stone circle, Mynachlog-ddu, Pembrokeshire (Coflein + Pembrokeshire Coast National Park page if any)
- carn-menyn: Carn Menyn and Carn Goedog, the Preseli bluestone outcrops (Coflein + National Park page if any)

## Pictures
One good Wikimedia Commons photo each (12) into `_research/day3/pictures.json`:
`{"<key>": {"file": "<Commons file name>", "author": "...", "licence": "...", "what": "<one line>"}}`.
