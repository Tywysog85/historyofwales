# Research request, day 4 (Dictionary people + Coflein sites)

Same as days 1–3: save plain text (HTML stripped, full article, source URL on line 1) to `_research/day4/<key>-*.txt`,
then commit `_research/day4/` to branch `claude/project-thread-3rpeen` and push. Tips: the Dictionary's A–Z browse
pages give article ids; Coflein refuses scripts (403) but the built-in browser reads it; Commons wants ~8 s between requests.
If a person has no Dictionary article of their own, write `NONE` in `<key>-dwb-en.txt` (or save the family article if they head it, and say so).

## People: Dictionary of Welsh Biography article, English AND Welsh (`<key>-dwb-en.txt`, `<key>-dwb-cy.txt`)
- walter-cradock: Walter Cradock, c. 1606–1659, Puritan preacher, Llanfaches
- huw-morys: Huw Morys (Eos Ceiriog), 1622–1709, poet of Pont-y-meibion
- leoline-jenkins: Sir Leoline Jenkins, 1625–1685, lawyer and statesman, benefactor of Jesus College
- lewis-evans: Lewis Evans, c. 1700–1756, surveyor and mapmaker of the American colonies
- bridget-bevan: Madam Bridget Bevan, 1698–1779, patron of the circulating schools
- richard-morris: Richard Morris, 1703–1779, founder of the Cymmrodorion
- william-morris: William Morris, 1705–1763, one of the Morris brothers of Anglesey
- peter-williams: Peter Williams, 1723–1796, Bible commentator

## Sites: Coflein record (full description, NPRN) and the Cadw or official page (`<key>-coflein.txt`, `<key>-cadw.txt`)
- druids-circle: Druids' Circle (Meini Hirion), Penmaenmawr, Conwy
- harolds-stones: Harold's Stones, Trellech, Monmouthshire
- penrhos-feilw: Penrhos Feilw standing stones, Holy Island, Anglesey (Cadw)
- castell-collen: Castell Collen Roman fort, Llandrindod Wells, Powys

## Pictures
One good Wikimedia Commons photo each (12) into `_research/day4/pictures.json`:
`{"<key>": {"file": "<Commons file name>", "author": "...", "licence": "...", "what": "<one line>"}}`.
