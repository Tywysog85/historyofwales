# Research request, day 5 (Dictionary people + Coflein sites)

Same as days 1–4: save plain text (HTML stripped, full article, source URL on line 1) to `_research/day5/<key>-*.txt`,
then commit `_research/day5/` to branch `claude/project-thread-3rpeen` and push. Tips: the Dictionary's A–Z browse
pages give article ids; Coflein refuses scripts (403) but the built-in browser reads it; Commons wants ~8 s between requests;
Cadw scheduled-monument texts can come from AncientMonuments.uk (Open Government Licence) as on day 4.
If a person has no Dictionary article of their own, write `NONE` in `<key>-dwb-en.txt`.

## People: Dictionary of Welsh Biography article, English AND Welsh (`<key>-dwb-en.txt`, `<key>-dwb-cy.txt`)
- thomas-johnes: Thomas Johnes of Hafod, 1748–1816, landowner, printer, translator
- thomas-coke: Thomas Coke, 1747–1814, of Brecon, father of Methodist missions
- john-elias: John Elias, 1774–1841, preacher
- jac-glan-y-gors: Jac Glan-y-gors (John Jones), 1766–1821, poet and radical
- gwallter-mechain: Walter Davies (Gwallter Mechain), 1761–1849, poet and scholar
- joseph-harris-gomer: Joseph Harris (Gomer), 1773–1825, founder of Seren Gomer
- dafydd-ddu-eryri: Dafydd Ddu Eryri (David Thomas), 1759–1822, poet and teacher
- robert-ap-gwilym-ddu: Robert ap Gwilym Ddu (Robert Williams), 1766–1850, poet and hymn writer

## Sites: Coflein record (full description, NPRN) and the Cadw or official page (`<key>-coflein.txt`, `<key>-cadw.txt`)
- caer-gai: Caer Gai Roman fort, Llanuwchllyn, Gwynedd
- bersham: Bersham Ironworks, Wrexham (Coflein + Wrexham Heritage / Cadw scheduled record)
- rhondda-heritage: Rhondda Heritage Park, Lewis Merthyr Colliery, Trehafod (Coflein + official page)
- pontypridd-bridge: Pontypridd Old Bridge by William Edwards, 1756 (Coflein + Cadw listed-building record)

## Pictures
One good Wikimedia Commons photo each (12) into `_research/day5/pictures.json`:
`{"<key>": {"file": "<Commons file name>", "author": "...", "licence": "...", "what": "<one line>"}}`.
