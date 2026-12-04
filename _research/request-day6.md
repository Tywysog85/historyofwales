# Research request, day 6 (Dictionary people + Coflein sites)

Same as days 1–5: save plain text (HTML stripped, full article, source URL on line 1) to `_research/day6/<key>-*.txt`,
then commit `_research/day6/` to branch `claude/project-thread-3rpeen` and push. Tips: the Dictionary's A–Z browse
pages give article ids; Coflein refuses scripts (403) but the built-in browser reads it; Commons wants ~8 s between requests;
Cadw texts can come from AncientMonuments.uk (Open Government Licence). No photos job is needed from you today.
If a person has no Dictionary article of their own, write `NONE` in `<key>-dwb-en.txt`.

## People: Dictionary of Welsh Biography article, English AND Welsh (`<key>-dwb-en.txt`, `<key>-dwb-cy.txt`)
- dewi-wyn: Dewi Wyn o Eifion (David Owen), 1784–1841, poet
- eben-fardd: Eben Fardd (Ebenezer Thomas), 1802–1863, poet
- ieuan-glan-geirionydd: Ieuan Glan Geirionydd (Evan Evans), 1795–1855, poet and hymn writer
- gwilym-hiraethog: Gwilym Hiraethog (William Rees), 1802–1883, writer and editor
- taliesin-ab-iolo: Taliesin ab Iolo (Taliesin Williams), 1787–1847, poet, son of Iolo Morganwg
- maria-jane-williams: Maria Jane Williams (Llinos), 1795–1873, singer and folk-song collector

## Sites: Coflein record (full description, NPRN) and the Cadw, National Trust or official page (`<key>-coflein.txt`, `<key>-cadw.txt`)
- aberdulais: Aberdulais Tin Works and falls, Neath (Coflein + National Trust page)
- nant-gwrtheyrn: Nant Gwrtheyrn quarry village, Llŷn (Coflein + the centre's own history page)
- plas-newydd-llangollen: Plas Newydd, Llangollen, house of the Ladies of Llangollen (Coflein + Cadw listed record / Denbighshire page)

## Pictures
One good Wikimedia Commons photo each (9) into `_research/day6/pictures.json`:
`{"<key>": {"file": "<Commons file name>", "author": "...", "licence": "...", "what": "<one line>"}}`.
