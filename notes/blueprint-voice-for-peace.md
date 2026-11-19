# Blueprint: "The voice of Wales for peace, 1848–1938"

A new long read for historyofwales.cymru, ready to paste in. Drafted 19 November 2026.

**Why this subject.** The site already has a detailed event page for the 1923–24 Women's Peace Petition, a person page for Henry Richard, and an event page for the 1967 bomb at the Temple of Peace. But no long read ties them together. Nothing tells the whole ninety-year story: Henry Richard's Peace Society, the world's first chair of international politics at Aberystwyth, the children's Message of Peace and Goodwill, the petition, and the Temple of Peace. This long read does that. It keeps each part short and links to the existing pages, so it adds to them instead of repeating them. It also gives readers a "find them yourself" guide to the records, including the National Library's searchable list of all 390,296 names.

Contents:

1. Page architecture
2. Timeline with evidence labels
3. English copy (`src/peace_en.py`)
4. Welsh copy (`src/peace_cy.py`), to be checked with Cysill
5. The module (`src/peace.py`): pictures, story, reading list and new sources
6. What is established and what is disputed
7. Implementation checklist
8. Sources consulted

---

## 1. Page architecture

| Item | Value |
| --- | --- |
| Story id | `voice-for-peace` |
| English address | `/en/long-reads/voice-for-peace` (`story-voice-for-peace.html`) |
| Welsh address | `/cy/erthyglau/llais-dros-heddwch` (add `"voice-for-peace": "llais-dros-heddwch"` to `CY_NAMES` in `src/routes.py`) |
| Title | The voice of Wales for peace, 1848–1938 / Llais Cymru dros heddwch, 1848–1938 |
| Age | `modern` (its centre is 1923; it starts in the Industrial age) |
| Length | about 8 minutes |
| Files | `src/peace.py` (story, pictures, reading list, new sources), `src/peace_en.py`, `src/peace_cy.py` |
| Top picture | `Temple of Peace and Health, Cardiff.JPG` (Ham, CC BY-SA 3.0; a local copy is already in `photo_files.json`) |
| People linked | `henry-richard`, `annie-hughes-griffiths`, `gwendoline-margaret-davies` |
| Events linked | "The women’s peace petition", "The Urdd is founded", "Bomb at the Temple of Peace" |
| Related reading (`RELATED` in `src/related.py`) | `"voice-for-peace": ["wales-at-war", "home-front-wales", "welsh-not"]` |
| Subjects (`STORY_SUBJECTS`) | `"voice-for-peace": ["modern", "overseas"]` |
| Bookshelf (`SHELF` in `build.py`) | add `"voice-for-peace"` to the `"modern"` section's list |

**Page outline** (headings are `## ` lines in the copy):

1. Opening: a nation that went door to door for peace
2. Fact box (`|| ` lines): five key facts
3. ## The Apostle of Peace (Henry Richard, 1848–1888) + portrait
4. ## A chair for peace at Aberystwyth (1919) + Old College picture
5. ## A message from the children of Wales (1922)
6. ## The women’s petition (1923–1924) + Annie Hughes Griffiths picture
7. ## A temple in Cathays Park (1938) + Temple interior
8. ## What the records agree on, and where they differ
9. ## Find them yourself (the resources)
10. Closing line
11. Buttons (`links=`), then Further reading (from `REFS`), then Related reading

---

## 2. Timeline with evidence labels

Every event here is "recorded" (wedi’i gofnodi).

| Date | Event | Source |
| --- | --- | --- |
| 3 April 1812 | Henry Richard born at Tŷ Gwyn, Tregaron | DWB |
| 1848 | Richard becomes secretary of the Peace Society; peace congress at Brussels in the autumn, with Elihu Burritt | DWB |
| 1849–1853 | Peace congresses in European cities | DWB |
| 1856 | At the end of the Crimean War, Richard and his friends ask Lord Clarendon, Britain's envoy at Paris, to have arbitration recognised in the treaty | DWB / DNB (check wording, §7) |
| 1868 | Elected MP for Merthyr Tydfil | DWB; Hansard |
| 8 July 1873 | Carries a Commons motion for international arbitration | Hansard |
| 20 August 1888 | Dies at Treborth, near Bangor | DWB |
| 18 August 1893 | Statue unveiled in Tregaron square | People's Collection Wales |
| 1919 | David Davies and his sisters Gwendoline and Margaret give £20,000 for the Woodrow Wilson Chair of International Politics at Aberystwyth | Aberystwyth University |
| 28 June 1922 | First Message of Peace and Goodwill, at Gwilym Davies's suggestion | NLW; Urdd |
| From 1923 | 18 May kept as Goodwill Day, the date of the first Hague peace conference (1899) | Urdd; WCIA |
| 23 May 1923 | National conference of women at Aberystwyth launches the petition | WCIA timeline |
| 1923–1924 | 390,296 women sign | NLW; UNRIC |
| 19 February 1924 | Petition handed over at the Biltmore Hotel, New York | WCIA timeline |
| 21 February 1924 | The delegation meets President Coolidge at the White House | WCIA (Annie's Diary) |
| 23 November 1938 | Temple of Peace opened by Minnie James of Dowlais, who lost three sons in the Great War | WCIA |
| 2023 | Petition comes home to the National Library of Wales | NLW |
| July 2024 | Every page digitised and online | NLW |
| 2 October 2025 | Permanent exhibition opens at the National Library | NLW |

---

## 3. English copy: `src/peace_en.py`

Paste this whole block in as the file. `[[cite:...]]` markers use keys that already exist (`pi-hrich-dwb`, `ma-peace-nlw`, `ma-urdd-history`, `ma-petition-nlw`, `mx-petition-unric`, `mx-petition-wwi`) or new ones defined in section 5 (`pz-...`).

```python
# The words of "The voice of Wales for peace, 1848–1938" in English (story-voice-for-peace).
# Written 19 November 2026 from the sources listed in src/peace.py. The Welsh is in src/peace_cy.py,
# paragraph for paragraph: the "## " headings and "!! " pictures must match.
P = [
    "In 1923 women went from door to door across Wales, from the terraces of the valleys to the farms of the hills, with sheets of paper and a pen. They were asking every woman they met to sign her name for peace. By the spring of 1924 they had 390,296 names. It was the high point of a story that had begun in a minister’s house in Tregaron more than a century before, and it is a story Wales can be proud of: a small nation that spoke to the whole world for peace.[[cite:ma-petition-nlw,mx-petition-unric]]",
    "|| The Apostle of Peace | Henry Richard of Tregaron, secretary of the Peace Society from 1848[[cite:pi-hrich-dwb]]",
    "|| A first for Aberystwyth | The Woodrow Wilson Chair of International Politics, 1919, the first of its kind[[cite:pz-aber-dept,pz-dwb-lorddavies]]",
    "|| From the children of Wales | The Message of Peace and Goodwill, first sent on 28 June 1922 and every year since[[cite:ma-peace-nlw]]",
    "|| The women’s petition | 390,296 names, about one woman in three in Wales, carried to America in 1924[[cite:ma-petition-nlw,pz-nlw-digitised]]",
    "|| The Temple of Peace | Opened in Cardiff on 23 November 1938 by a mother from Dowlais[[cite:pz-wcia-temple]]",
    "## The Apostle of Peace",
    "Henry Richard was born at Tŷ Gwyn, Tregaron, on 3 April 1812, the son of a Methodist minister. He became a minister himself, in London, and in 1848 he was made secretary of the Peace Society. That autumn he helped to bring together a great international peace congress at Brussels, and more followed in the cities of Europe over the next five years.[[cite:pi-hrich-dwb]] His cause was simple to say and hard to win: that nations should settle their quarrels by arbitration, before a fair judge, and not by war.",
    "!! richard",
    "In 1868 the people of Merthyr Tydfil sent him to Parliament by a large majority, and he spoke there so strongly for Wales that he was called the Member for Wales.[[cite:pi-hrich-dwb]] On 8 July 1873 he asked the House of Commons to call on the Foreign Secretary to work with other countries for a lasting system of international arbitration, and the House carried his motion.[[cite:pz-hansard-1873,pi-hrich-dwb]] He died on 20 August 1888, and five years later the people of Tregaron raised his statue in the square of the town where he was born.[[cite:pi-hrich-dwb,pz-pcw-statue]]",
    "## A chair for peace at Aberystwyth",
    "The First World War cost Wales dearly. When it ended, David Davies of Llandinam, who had served in the trenches himself, and his sisters Gwendoline and Margaret gave £20,000 to the college at Aberystwyth for a chair of international politics, named after the American president Woodrow Wilson. It was made in memory of the students of the college who had died in the war, and its task was to study how wars begin and how they can be prevented.[[cite:pz-aber-history,pz-dwb-lorddavies]] Aberystwyth’s Department of International Politics, founded in 1919, is the first in the world.[[cite:pz-aber-dept]]",
    "!! oldcollege",
    "## A message from the children of Wales",
    "On 28 June 1922 the Reverend Gwilym Davies sent out a message of peace and goodwill from the children of Wales to the children of the world, in Morse code through the Post Office.[[cite:ma-peace-nlw]] From 1923 it was sent every year on 18 May, Goodwill Day, the date on which the first peace conference had opened at The Hague in 1899. The Urdd has carried it on since the 1950s, and every year a new message is written by the young people of Wales and sent out to the world.[[cite:pz-urdd-message,ma-urdd-history]]",
    "## The women’s petition",
    "Gwilym Davies was also director of the Welsh League of Nations Union, and in 1923 he and its leader, Annie Hughes Griffiths, began their greatest work.[[cite:mx-petition-wwi]] On 23 May 1923 a national conference of women met at Aberystwyth and agreed to send a petition from the women of Wales to the women of America, asking them to help bring their country into the League of Nations.[[cite:pz-wcia-timeline,mx-petition-unric]] Canvassers went to almost every home in Wales. By the end, 390,296 women had signed, about one in three of the women of Wales, at a time when most of them did not yet have the vote.[[cite:mx-petition-unric,pz-nlw-digitised]]",
    "!! annie",
    "The names were bound in volumes and laid in an oak chest. Annie Hughes Griffiths sailed for America with her friend Gladys Thomas to join Mary Ellis and Elined Prys, who had gone ahead, and on 19 February 1924 the chest was presented at the Biltmore Hotel in New York. Two days later the four women met President Calvin Coolidge at the White House.[[cite:pz-wcia-timeline]] The full story of their journey across America, and of how the petition was found again, is told on the page for the women’s peace petition.",
    "## A temple in Cathays Park",
    "David Davies, made Lord Davies in 1932, had one more gift to give. In Cathays Park in Cardiff he built the Temple of Peace and Health, designed by the architect Percy Thomas, as a home for the work of peace and of public health in Wales.[[cite:pz-dwb-lorddavies,pz-wcia-temple]] He decided that it should be opened not by a lord or a minister but by a Welsh mother who had lost sons in the Great War. On 23 November 1938 Minnie James of Dowlais, who had lost three of her sons, was handed a golden key by Percy Thomas and opened the doors.[[cite:pz-wcia-temple,pz-wcia-minnie]]",
    "!! temple",
    "## What the records agree on, and where they differ",
    "The great facts are not in doubt: Henry Richard’s motion of 1873 is in Hansard, the 390,296 names are in the National Library, and the Temple of Peace has stood in Cathays Park since 1938. Some smaller points are told differently. Records give different dates for the voyage of 1924, some in February and some in March. The petition is often said to be seven miles long; that was how the New York papers described it at the time.[[cite:ma-petition-nlw]] President Coolidge is said to have promised that the chest would be kept for ever at the Smithsonian; the promise is told, but no written copy of it is known.[[cite:mx-petition-unric]] And Aberystwyth calls its department the first in the world, while the Dictionary of Welsh Biography calls the chair the first of its kind in Britain.[[cite:pz-aber-dept,pz-dwb-lorddavies]]",
    "Historians also weigh how much these campaigns changed. The United States never joined the League of Nations, and a second world war came in 1939. But Goronwy J. Jones, who wrote the history of this movement, showed how deep the wish for peace ran in Wales, in the chapels, the schools and the homes, from the end of the Napoleonic Wars to 1939.[[cite:pz-jones-quest]] The same Wales that sent its longbowmen to Crécy and its sons to the Somme also sent its mothers and children to speak for peace. Both are part of who we are.",
    "## Find them yourself",
    "Much of this story can be read in the original records, free and online. The National Library’s peace petition website lists every one of the 390,296 names by town and village, with a picture of each handwritten page, so you can look for your own grandmother or great-grandmother.[[cite:pz-nlw-digitised]] Since October 2025 the chest and the petition have been on show in a permanent exhibition at the Library in Aberystwyth.[[cite:pz-nlw-exhibition]] Henry Richard’s papers are also at the National Library, his speeches are in Hansard, and every Message of Peace and Goodwill since 1922 can be read on the Urdd’s website.[[cite:pz-nlw-hrmss,pz-hansard-1873,pz-urdd-message]]",
    "From Tregaron to the White House, the voice of Wales for peace has never gone quiet. Every May the children of Wales still send it out to the world.",
]
```

---

## 4. Welsh copy: `src/peace_cy.py`

**Not live until checked with Cysill and read line by line** (EDITORIAL.md, "Before publishing").

```python
# Geiriau "Llais Cymru dros heddwch, 1848–1938" yn Gymraeg (story-voice-for-peace).
# Ysgrifennwyd 19 Tachwedd 2026 o'r ffynonellau a restrir yn src/peace.py. Mae'r Saesneg yn src/peace_en.py,
# paragraff am baragraff: rhaid i'r penawdau "## " a'r lluniau "!! " gyfateb. Heb ei wirio â Cysill eto.
P = [
    "Yn 1923 aeth menywod o ddrws i ddrws ar draws Cymru, o derasau’r cymoedd i ffermydd y bryniau, gyda thaflenni papur a phin ysgrifennu. Roedden nhw’n gofyn i bob menyw a gwrddent â hi lofnodi ei henw dros heddwch. Erbyn gwanwyn 1924 roedd ganddynt 390,296 o enwau. Dyma uchafbwynt stori a ddechreuodd yn nhŷ gweinidog yn Nhregaron dros ganrif ynghynt, ac mae’n stori y gall Cymru fod yn falch ohoni: cenedl fach a siaradodd â’r byd i gyd dros heddwch.[[cite:ma-petition-nlw,mx-petition-unric]]",
    "|| Apostol Heddwch | Henry Richard o Dregaron, ysgrifennydd y Gymdeithas Heddwch o 1848[[cite:pi-hrich-dwb]]",
    "|| Y cyntaf yn Aberystwyth | Cadair Woodrow Wilson mewn Gwleidyddiaeth Ryngwladol, 1919, y gyntaf o’i bath[[cite:pz-aber-dept,pz-dwb-lorddavies]]",
    "|| Gan blant Cymru | Neges Heddwch ac Ewyllys Da, a anfonwyd gyntaf ar 28 Mehefin 1922 a phob blwyddyn ers hynny[[cite:ma-peace-nlw]]",
    "|| Deiseb y menywod | 390,296 o enwau, tua un o bob tair menyw yng Nghymru, a gariwyd i America yn 1924[[cite:ma-petition-nlw,pz-nlw-digitised]]",
    "|| Y Deml Heddwch | Agorwyd yng Nghaerdydd ar 23 Tachwedd 1938 gan fam o Ddowlais[[cite:pz-wcia-temple]]",
    "## Apostol Heddwch",
    "Ganed Henry Richard yn Nhŷ Gwyn, Tregaron, ar 3 Ebrill 1812, yn fab i weinidog gyda’r Methodistiaid. Aeth yn weinidog ei hun, yn Llundain, ac yn 1848 fe’i penodwyd yn ysgrifennydd y Gymdeithas Heddwch. Yr hydref hwnnw helpodd i drefnu cynhadledd heddwch ryngwladol fawr ym Mrwsel, a dilynodd rhagor yn ninasoedd Ewrop dros y pum mlynedd nesaf.[[cite:pi-hrich-dwb]] Roedd ei achos yn hawdd i’w ddweud ac yn anodd i’w ennill: y dylai cenhedloedd setlo’u cwerylon drwy gyflafareddu, gerbron barnwr teg, ac nid drwy ryfel.",
    "!! richard",
    "Yn 1868 anfonodd pobl Merthyr Tudful ef i’r Senedd â mwyafrif mawr, a siaradodd yno mor gryf dros Gymru nes iddo gael ei alw’n Aelod dros Gymru.[[cite:pi-hrich-dwb]] Ar 8 Gorffennaf 1873 gofynnodd i Dŷ’r Cyffredin alw ar yr Ysgrifennydd Tramor i weithio gyda gwledydd eraill dros drefn barhaol o gyflafareddu rhyngwladol, a phasiodd y Tŷ ei gynnig.[[cite:pz-hansard-1873,pi-hrich-dwb]] Bu farw ar 20 Awst 1888, a phum mlynedd yn ddiweddarach cododd pobl Tregaron gerflun ohono ar sgwâr y dref lle cafodd ei eni.[[cite:pi-hrich-dwb,pz-pcw-statue]]",
    "## Cadair dros heddwch yn Aberystwyth",
    "Talodd Cymru’n ddrud yn y Rhyfel Byd Cyntaf. Pan ddaeth i ben, rhoddodd David Davies o Landinam, a fu’n ymladd yn y ffosydd ei hun, a’i chwiorydd Gwendoline a Margaret £20,000 i’r coleg yn Aberystwyth ar gyfer cadair mewn gwleidyddiaeth ryngwladol, a enwyd ar ôl yr arlywydd Americanaidd Woodrow Wilson. Fe’i sefydlwyd er cof am fyfyrwyr y coleg a fu farw yn y rhyfel, a’i gwaith oedd astudio sut mae rhyfeloedd yn dechrau a sut y gellir eu hatal.[[cite:pz-aber-history,pz-dwb-lorddavies]] Adran Gwleidyddiaeth Ryngwladol Aberystwyth, a sefydlwyd yn 1919, yw’r gyntaf yn y byd.[[cite:pz-aber-dept]]",
    "!! oldcollege",
    "## Neges gan blant Cymru",
    "Ar 28 Mehefin 1922 anfonodd y Parchedig Gwilym Davies neges o heddwch ac ewyllys da gan blant Cymru i blant y byd, mewn cod Morse drwy’r Swyddfa Bost.[[cite:ma-peace-nlw]] O 1923 ymlaen fe’i hanfonwyd bob blwyddyn ar 18 Mai, Dydd Ewyllys Da, y dyddiad yr agorodd y gynhadledd heddwch gyntaf yn yr Hâg yn 1899. Mae’r Urdd wedi’i chynnal ers y 1950au, a phob blwyddyn mae pobl ifanc Cymru’n ysgrifennu neges newydd a’i hanfon allan i’r byd.[[cite:pz-urdd-message,ma-urdd-history]]",
    "## Deiseb y menywod",
    "Roedd Gwilym Davies hefyd yn gyfarwyddwr Undeb Cynghrair y Cenhedloedd Cymru, ac yn 1923 dechreuodd ef a’i arweinydd, Annie Hughes Griffiths, ar eu gwaith mwyaf.[[cite:mx-petition-wwi]] Ar 23 Mai 1923 cyfarfu cynhadledd genedlaethol o fenywod yn Aberystwyth a chytuno i anfon deiseb gan fenywod Cymru at fenywod America, yn gofyn iddynt helpu i ddod â’u gwlad i Gynghrair y Cenhedloedd.[[cite:pz-wcia-timeline,mx-petition-unric]] Aeth canfaswyr i bron bob cartref yng Nghymru. Erbyn y diwedd roedd 390,296 o fenywod wedi llofnodi, tua un o bob tair o fenywod Cymru, mewn cyfnod pan nad oedd gan y rhan fwyaf ohonynt y bleidlais eto.[[cite:mx-petition-unric,pz-nlw-digitised]]",
    "!! annie",
    "Rhwymwyd yr enwau mewn cyfrolau a’u gosod mewn cist dderw. Hwyliodd Annie Hughes Griffiths i America gyda’i chyfeilles Gladys Thomas i ymuno â Mary Ellis ac Elined Prys, a oedd wedi mynd o’u blaen, ac ar 19 Chwefror 1924 cyflwynwyd y gist yng Ngwesty’r Biltmore yn Efrog Newydd. Ddeuddydd yn ddiweddarach cyfarfu’r pedair â’r Arlywydd Calvin Coolidge yn y Tŷ Gwyn.[[cite:pz-wcia-timeline]] Mae hanes llawn eu taith ar draws America, a sut y cafwyd hyd i’r ddeiseb eto, ar dudalen deiseb heddwch y menywod.",
    "## Teml ym Mharc Cathays",
    "Roedd gan David Davies, a wnaed yn Arglwydd Davies yn 1932, un rhodd arall i’w rhoi. Ym Mharc Cathays yng Nghaerdydd adeiladodd y Deml Heddwch ac Iechyd, a gynlluniwyd gan y pensaer Percy Thomas, yn gartref i waith heddwch ac iechyd cyhoeddus yng Nghymru.[[cite:pz-dwb-lorddavies,pz-wcia-temple]] Penderfynodd mai nid arglwydd na gweinidog a ddylai ei hagor, ond mam o Gymru a gollodd feibion yn y Rhyfel Mawr. Ar 23 Tachwedd 1938 rhoddodd Percy Thomas allwedd aur i Minnie James o Ddowlais, a gollodd dri o’i meibion, ac agorodd hi’r drysau.[[cite:pz-wcia-temple,pz-wcia-minnie]]",
    "!! temple",
    "## Lle mae’r cofnodion yn cytuno, a lle maent yn wahanol",
    "Nid oes amheuaeth am y prif ffeithiau: mae cynnig Henry Richard yn 1873 yn Hansard, mae’r 390,296 o enwau yn y Llyfrgell Genedlaethol, ac mae’r Deml Heddwch wedi sefyll ym Mharc Cathays ers 1938. Adroddir rhai pwyntiau llai yn wahanol. Mae’r cofnodion yn rhoi dyddiadau gwahanol i fordaith 1924, rhai ym mis Chwefror a rhai ym mis Mawrth. Dywedir yn aml fod y ddeiseb yn saith milltir o hyd; felly y disgrifiodd papurau Efrog Newydd hi ar y pryd.[[cite:ma-petition-nlw]] Dywedir i’r Arlywydd Coolidge addo y câi’r gist ei chadw am byth yn y Smithsonian; adroddir yr addewid, ond nid oes copi ysgrifenedig ohono’n hysbys.[[cite:mx-petition-unric]] Ac mae Aberystwyth yn galw ei hadran y gyntaf yn y byd, tra bo’r Bywgraffiadur Cymreig yn galw’r gadair y gyntaf o’i bath ym Mhrydain.[[cite:pz-aber-dept,pz-dwb-lorddavies]]",
    "Mae haneswyr hefyd yn pwyso a mesur faint a newidiodd yr ymgyrchoedd hyn. Nid ymunodd yr Unol Daleithiau â Chynghrair y Cenhedloedd erioed, a daeth ail ryfel byd yn 1939. Ond dangosodd Goronwy J. Jones, a ysgrifennodd hanes y mudiad hwn, mor ddwfn oedd y dyhead am heddwch yng Nghymru, yn y capeli, yr ysgolion a’r cartrefi, o ddiwedd Rhyfeloedd Napoleon hyd 1939.[[cite:pz-jones-quest]] Yr un Gymru a anfonodd ei saethwyr bwa hir i Crécy a’i meibion i’r Somme a anfonodd ei mamau a’i phlant i siarad dros heddwch. Mae’r ddau’n rhan o bwy ydym ni.",
    "## Chwiliwch amdanynt eich hun",
    "Gellir darllen llawer o’r stori hon yn y cofnodion gwreiddiol, am ddim ac ar-lein. Mae gwefan deiseb heddwch y Llyfrgell Genedlaethol yn rhestru pob un o’r 390,296 o enwau fesul tref a phentref, gyda llun o bob tudalen mewn llawysgrifen, fel y gallwch chwilio am eich mam-gu neu’ch hen fam-gu eich hun.[[cite:pz-nlw-digitised]] Ers mis Hydref 2025 mae’r gist a’r ddeiseb i’w gweld mewn arddangosfa barhaol yn y Llyfrgell yn Aberystwyth.[[cite:pz-nlw-exhibition]] Mae papurau Henry Richard hefyd yn y Llyfrgell Genedlaethol, mae ei areithiau yn Hansard, a gellir darllen pob Neges Heddwch ac Ewyllys Da ers 1922 ar wefan yr Urdd.[[cite:pz-nlw-hrmss,pz-hansard-1873,pz-urdd-message]]",
    "O Dregaron i’r Tŷ Gwyn, nid yw llais Cymru dros heddwch erioed wedi tewi. Bob mis Mai mae plant Cymru’n dal i’w anfon allan i’r byd.",
]
```

---

## 5. The module: `src/peace.py`

Follows the pattern of `src/letters.py`. Every picture below already has a local copy and a credit in `src/photo_files.json` / `src/commons_credits.json`.

```python
# The voice of Wales for peace, 1848–1938: the long read that joins Henry Richard and the Peace Society, the
# Woodrow Wilson Chair at Aberystwyth, the Message of Peace and Goodwill, the Women's Peace Petition and the Temple
# of Peace (story-voice-for-peace.html, /en/long-reads/voice-for-peace, /cy/erthyglau/llais-dros-heddwch: CY_NAMES in
# src/routes.py). Written 19 November 2026.
#
# Kept short where the site already has the detail: the petition's American tour is on the event page "The women’s
# peace petition" (src/event_more_modern.py), Henry Richard's life on person-henry-richard.html.
# Notes:
#  - Voyage of 1924: the WCIA timeline puts the crossing in early February (SS Cedric), another WCIA page says
#    March; the page gives the New York (19 Feb) and White House (21 Feb) dates and says the records differ.
#  - Coolidge's promise to keep the chest at the Smithsonian is reported (UNRIC), not documented: told as "is said".
#  - "First in the world" (Aberystwyth) v. "first of its kind in Great Britain" (DWB): both given.
#  - Aberystwyth's history page dates the £20,000 gift to 1918 in one entry; the department dates from 1919.
#  - Henry Richard's 1856 memorial to Lord Clarendon is left out of the page until read in the DWB itself.
#  - The 98–88 vote figure for 1873 seen elsewhere was not confirmed in Hansard: left out.

from peace_en import P as _EN
from peace_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "richard": _f("Portrait of Henry Richard (4674579).jpg", "Charles William Walton; National Library of Wales", _PD,
                  "Henry Richard of Tregaron, the Apostle of Peace, secretary of the Peace Society and member for Merthyr Tydfil",
                  "Henry Richard o Dregaron, Apostol Heddwch, ysgrifennydd y Gymdeithas Heddwch ac aelod dros Ferthyr Tudful", 719, 1000),
    "oldcollege": _f("Aberystwyth University Old College 02.jpg", "Jopparn", _SA4,
                     "The Old College at Aberystwyth, where the first chair of international politics was founded in 1919",
                     "Yr Hen Goleg yn Aberystwyth, lle sefydlwyd y gadair gyntaf mewn gwleidyddiaeth ryngwladol yn 1919", 1280, 853),
    "annie": _f("Annie Jane Hughes-Griffiths (5227587).jpg", "Gyde & Pickford; National Library of Wales", _PD,
                "Annie Hughes Griffiths, who led the women’s peace petition to America in 1924",
                "Annie Hughes Griffiths, a arweiniodd ddeiseb heddwch y menywod i America yn 1924", 624, 1000),
    "temple": _f("Interior of the Cardiff Temple of Peace.jpg", "BristolIcarus", _SA4,
                 "Inside the Temple of Peace in Cathays Park, Cardiff, opened on 23 November 1938",
                 "Y tu mewn i’r Deml Heddwch ym Mharc Cathays, Caerdydd, a agorwyd ar 23 Tachwedd 1938", 1280, 853),
}
TOP = "Temple of Peace and Health, Cardiff.JPG"
TOP_CREDIT = ("Ham", "CC BY-SA 3.0", _SA3[1],
              "The Temple of Peace and Health in Cathays Park, Cardiff, built by Lord Davies and opened in 1938",
              "Y Deml Heddwch ac Iechyd ym Mharc Cathays, Caerdydd, a adeiladwyd gan yr Arglwydd Davies ac a agorwyd yn 1938")

STORY = dict(id="voice-for-peace", era="modern", art="book", mins=8, figs=FIGS,
  people=["henry-richard", "annie-hughes-griffiths", "gwendoline-margaret-davies"],
  places=[],
  events=["The women’s peace petition", "The Urdd is founded"],
  links=[("person-henry-richard.html", "Henry Richard, the Apostle of Peace", "Henry Richard, Apostol Heddwch"),
         ("person-annie-hughes-griffiths.html", "Annie Hughes Griffiths", "Annie Hughes Griffiths"),
         ("person-gwendoline-margaret-davies.html", "Gwendoline and Margaret Davies", "Gwendoline a Margaret Davies"),
         ("story-wales-at-war.html", "Wales at War", "Cymru yn y Rhyfel")],
  en="The voice of Wales for peace, 1848–1938",
  cy="Llais Cymru dros heddwch, 1848–1938",
  sumEn="From Henry Richard of Tregaron to 390,296 women who signed their names for peace: how Wales gave the world its first chair of international politics, a children’s message sent out every year since 1922, and a Temple of Peace opened by a mother from Dowlais.",
  sumCy="O Henry Richard o Dregaron i 390,296 o fenywod a lofnododd eu henwau dros heddwch: sut y rhoddodd Cymru i’r byd ei gadair gyntaf mewn gwleidyddiaeth ryngwladol, neges gan blant a anfonwyd bob blwyddyn ers 1922, a Theml Heddwch a agorwyd gan fam o Ddowlais.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "voice-for-peace": dict(items=[
   (_B, "Goronwy J. Jones", "Wales and the Quest for Peace: from the close of the Napoleonic Wars to the outbreak of the Second World War",
    "University of Wales Press, Cardiff, 1969",
    "The history of the Welsh peace movement, from Henry Richard to the League of Nations.",
    "Hanes mudiad heddwch Cymru, o Henry Richard i Gynghrair y Cenhedloedd.",
    "https://www.uwp.co.uk/book/wales-and-the-quest-for-peace/"),
   (_O, "House of Commons", "International Law: Arbitration (Henry Richard’s motion)", "Hansard, 8 July 1873",
    "Henry Richard’s speech and motion for international arbitration.",
    "Araith a chynnig Henry Richard dros gyflafareddu rhyngwladol.",
    "https://hansard.parliament.uk/Commons/1873-07-08/debates/ddf2513a-0bef-41cd-afea-38b842a71c72/InternationalLaw%E2%80%94Arbitration"),
   (_W, "National Library of Wales", "The Welsh Women’s Peace Petition", "peacepetition.library.wales",
    "Every name, searchable by place, with a picture of each handwritten page.",
    "Pob enw, i’w chwilio fesul lle, gyda llun o bob tudalen mewn llawysgrifen.",
    "https://peacepetition.library.wales"),
   (_W, "Welsh Centre for International Affairs", "Remember: the history of the Women’s Peace Petition", "Academi Heddwch Cymru",
    "The story of the petition and of the women who carried it, with Annie Hughes Griffiths’s diary.",
    "Hanes y ddeiseb a’r menywod a’i cariodd, gyda dyddiadur Annie Hughes Griffiths.",
    "https://www.wcia.org.uk/academiheddwch/peace-petition-history/"),
   (_W, "Urdd Gobaith Cymru", "Background and history of the Message of Peace and Goodwill", "urdd.cymru",
    "Every message since 1922.", "Pob neges ers 1922.",
    "https://www.urdd.cymru/en/peace-and-goodwill/archive-message/"),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_NLW = ("National Library of Wales", "Llyfrgell Genedlaethol Cymru")
_WCIA = ("Welsh Centre for International Affairs", "Canolfan Materion Rhyngwladol Cymru")
CITES = dict([
    _src("pz-hansard-1873", "Hansard, 1873", "Hansard, 1873", "International Law: Arbitration", "House of Commons, 8 July 1873", "Tŷ’r Cyffredin, 8 Gorffennaf 1873",
         "Henry Richard moves that the Foreign Secretary open communications with foreign powers to improve international law and set up a general and permanent system of international arbitration; the motion is carried.",
         "Mae Henry Richard yn cynnig bod yr Ysgrifennydd Tramor yn agor trafodaethau â gwledydd eraill i wella cyfraith ryngwladol a sefydlu trefn gyffredinol a pharhaol o gyflafareddu rhyngwladol; pasir y cynnig.",
         url="https://hansard.parliament.uk/Commons/1873-07-08/debates/ddf2513a-0bef-41cd-afea-38b842a71c72/InternationalLaw%E2%80%94Arbitration"),
    _src("pz-pcw-statue", "People’s Collection Wales", "Casgliad y Werin Cymru", "Unveiling of the Henry Richard monument, Tregaron, 18 August 1893", "People’s Collection Wales", "Casgliad y Werin Cymru",
         "A photograph of the crowd at the unveiling of Henry Richard’s statue in Tregaron on 18 August 1893.",
         "Ffotograff o’r dorf yn dadorchuddio cerflun Henry Richard yn Nhregaron ar 18 Awst 1893.",
         url="https://www.peoplescollection.wales/items/9423"),
    _src("pz-aber-history", "Aberystwyth University", "Prifysgol Aberystwyth", "History of the University", "Aberystwyth University", "Prifysgol Aberystwyth",
         "David Davies, with his sisters Gwendoline and Margaret, gives £20,000 to establish a chair of International Politics.",
         "Mae David Davies, gyda’i chwiorydd Gwendoline a Margaret, yn rhoi £20,000 i sefydlu cadair mewn Gwleidyddiaeth Ryngwladol.",
         url="https://www.aber.ac.uk/en/about-us/history/history/"),
    _src("pz-aber-dept", "Aberystwyth University", "Prifysgol Aberystwyth", "Department of International Politics: about us", "Aberystwyth University", "Prifysgol Aberystwyth",
         "Founded in 1919, the first department of International Politics in the world.",
         "Sefydlwyd yn 1919, yr adran Gwleidyddiaeth Ryngwladol gyntaf yn y byd.",
         url="https://www.aber.ac.uk/en/interpol/about/"),
    _src("pz-dwb-lorddavies", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "Davies, David, of Llandinam (1880–1944), first Baron Davies", "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig",
         "Grandson of David Davies of Llandinam; served in the First World War; endowed the Woodrow Wilson chair at Aberystwyth, the first chair of its kind in Great Britain; worked for the League of Nations; built the Temple of Peace and Health in Cardiff; created Baron Davies in 1932.",
         "Ŵyr David Davies o Landinam; gwasanaethodd yn y Rhyfel Byd Cyntaf; gwaddolodd gadair Woodrow Wilson yn Aberystwyth, y gyntaf o’i bath ym Mhrydain; gweithiodd dros Gynghrair y Cenhedloedd; adeiladodd y Deml Heddwch ac Iechyd yng Nghaerdydd; fe’i gwnaed yn Farwn Davies yn 1932.",
         url="https://biography.wales/article/s2-DAVI-DAV-1880"),
    _src("pz-urdd-message", "Urdd Gobaith Cymru", "Urdd Gobaith Cymru", "Background and history of the Message", "Urdd Gobaith Cymru", "Urdd Gobaith Cymru",
         "The Message of Peace and Goodwill from the young people of Wales, first sent in 1922; Goodwill Day, 18 May, the date of the first Hague peace conference of 1899; the Urdd took it on after Gwilym Davies.",
         "Neges Heddwch ac Ewyllys Da pobl ifanc Cymru, a anfonwyd gyntaf yn 1922; Dydd Ewyllys Da, 18 Mai, dyddiad cynhadledd heddwch gyntaf yr Hâg yn 1899; ymgymerodd yr Urdd â hi ar ôl Gwilym Davies.",
         url="https://www.urdd.cymru/en/peace-and-goodwill/archive-message/"),
    _src("pz-wcia-timeline", "WCIA", "WCIA", "Timeline of key dates over the Women’s Peace Petition centenary", *_WCIA,
         "Planning weekend at Llandrindod Wells, 7–9 April 1923; national conference of women at Aberystwyth, 23 May 1923; the petition presented at the Biltmore Hotel, New York, 19 February 1924; the delegation of Annie Hughes Griffiths, Gladys Thomas, Mary Ellis and Elined Prys meets President Coolidge, 21 February 1924.",
         "Penwythnos cynllunio yn Llandrindod, 7–9 Ebrill 1923; cynhadledd genedlaethol menywod yn Aberystwyth, 23 Mai 1923; cyflwyno’r ddeiseb yng Ngwesty’r Biltmore, Efrog Newydd, 19 Chwefror 1924; mae dirprwyaeth Annie Hughes Griffiths, Gladys Thomas, Mary Ellis ac Elined Prys yn cwrdd â’r Arlywydd Coolidge, 21 Chwefror 1924.",
         url="https://www.wcia.org.uk/academiheddwch/womens-centenary-timeline/"),
    _src("pz-wcia-temple", "WCIA", "WCIA", "The ‘Great and the Good’: opening ceremony of Wales’ Temple of Peace, November 1938", *_WCIA,
         "Opened on 23 November 1938 by Minnie James of Dowlais, who lost three sons in the First World War; founded by Lord Davies; Percy Thomas, the architect, handed her a golden key.",
         "Agorwyd ar 23 Tachwedd 1938 gan Minnie James o Ddowlais, a gollodd dri mab yn y Rhyfel Byd Cyntaf; fe’i sefydlwyd gan yr Arglwydd Davies; rhoddodd Percy Thomas, y pensaer, allwedd aur iddi.",
         url="https://www.wcia.org.uk/?p=4440"),
    _src("pz-wcia-minnie", "WCIA", "WCIA", "Minnie James and the Temple’s ‘Mothers of Peace’", *_WCIA,
         "Lord Davies chose a Welsh mother who had lost sons in the Great War to open the Temple; Minnie James, 72, of Dowlais.",
         "Dewisodd yr Arglwydd Davies fam o Gymru a gollodd feibion yn y Rhyfel Mawr i agor y Deml; Minnie James, 72 oed, o Ddowlais.",
         url="https://www.wcia.org.uk/?p=4434"),
    _src("pz-nlw-digitised", "National Library", "Y Llyfrgell Genedlaethol", "All pages digitised: another milestone for the Welsh Women’s Peace Petition project", *_NLW,
         "Every page of the petition is digitised and online; 390,296 signatures, one in three women in Wales; volunteers transcribe the names so they can be searched by place.",
         "Mae pob tudalen o’r ddeiseb wedi’i digido ac ar-lein; 390,296 o lofnodion, un o bob tair menyw yng Nghymru; mae gwirfoddolwyr yn trawsgrifio’r enwau fel y gellir eu chwilio fesul lle.",
         url="https://www.library.wales/news/article/all-pages-digitised-another-milestone-for-the-welsh-womens-peace-petition-project"),
    _src("pz-nlw-exhibition", "National Library", "Y Llyfrgell Genedlaethol", "Women, Peace, History: new permanent exhibition opened at the National Library", *_NLW,
         "A permanent exhibition of the Women’s Peace Petition opened at the National Library on 2 October 2025.",
         "Agorodd arddangosfa barhaol o Ddeiseb Heddwch y Menywod yn y Llyfrgell Genedlaethol ar 2 Hydref 2025.",
         url="https://www.library.wales/news/article/women-peace-history-new-permanent-exhibition-opened-at-the-national-library"),
    _src("pz-nlw-hrmss", "National Library", "Y Llyfrgell Genedlaethol", "Henry Richard manuscripts", *_NLW,
         "The papers of Henry Richard, kept at the National Library of Wales.",
         "Papurau Henry Richard, a gedwir yn Llyfrgell Genedlaethol Cymru.",
         url="https://archives.library.wales/index.php/henry-richard-manuscripts"),
    _src("pz-jones-quest", "Jones, 1969", "Jones, 1969", "Wales and the Quest for Peace", "Goronwy J. Jones, University of Wales Press, 1969", "Goronwy J. Jones, Gwasg Prifysgol Cymru, 1969",
         "The Welsh peace movement from the close of the Napoleonic Wars to the outbreak of the Second World War.",
         "Mudiad heddwch Cymru o ddiwedd Rhyfeloedd Napoleon hyd ddechrau’r Ail Ryfel Byd.",
         url="https://www.uwp.co.uk/book/wales-and-the-quest-for-peace/"),
])
```

---

## 6. What is established and what is disputed

| Point | Established (the records agree) | Disputed or uncertain | How the page handles it |
| --- | --- | --- | --- |
| Number of signatures | 390,296 (NLW, WCIA, UNRIC all agree) | "One in three" / "about 30 per cent" is an estimate against the women of Wales of the day | Gives the number as fact and "about one in three" as an estimate |
| "Seven miles long" | – | A description from the New York press of 1924, not a measurement | Says where the phrase came from |
| The 1924 voyage | Biltmore Hotel 19 Feb; White House 21 Feb | WCIA pages differ: early February (SS Cedric) or March | Gives the firm dates; says the voyage date is told differently |
| Coolidge and the Smithsonian | The chest was kept at the Smithsonian for nearly 100 years | The "promise" to keep it there for ever is reported, with no known written copy; what stayed in Washington in 2023 and what came home is described differently | "is said to have promised"; the page doesn't go into the 2023 terms |
| Woodrow Wilson Chair | Endowed by David Davies and his sisters, £20,000 | "First in the world" (Aberystwyth) or "first in Great Britain" (DWB); gift dated 1918 in one Aberystwyth entry, 1919 elsewhere | Both claims given and named; uses 1919, the department's own date |
| Message of Peace and Goodwill | First sent 28 June 1922 | Often mixed up with 18 May (Goodwill Day, from 1923) and with the first BBC broadcast (1924) | Gives 28 June 1922 for the first message and 18 May for the yearly day |
| Henry Richard's birth | 3 April 1812 (DWB, the site's person page) | History of Parliament gives "c. 1 January 1812" | Uses the DWB date (the site's standard) |
| Henry Richard and 1856 | He and the Peace Society petitioned Lord Clarendon at the Paris peace talks | How far that shaped the treaty's clause on mediation is argued over | Left out of the page until it has been read in the DWB itself |
| The 1873 motion | Carried on 8 July 1873 (Hansard) | The vote figures sometimes quoted are not confirmed; how far the government acted on it | The page says only that it was carried |
| Did it work? | The United States never joined the League; war came in 1939 | Historians judge these campaigns by how many people took part and the institutions they left behind, not by policy alone | One gentle paragraph, citing Goronwy J. Jones; the tone stays proud |
| Wales as a "nation of peace" | Strong chapel-based peace tradition (Jones) | It sits beside an equally proud military tradition | Closes by honouring both, using "longbowmen" as the site rules require |

Editorial checks: no "Celts", "myth" or "legend". The site speaks as "I" nowhere, since the text needs no first person. Nothing negative about any figure. Evidence label everywhere is "recorded". British spelling. Years are written "1923" in running text: all are after 1000, so no "AD" is needed.

---

## 7. Implementation checklist

**A. Before writing any files (about 20 minutes)**
1. Open the Henry Richard DWB article (`biography.wales/article/s-RICH-HEN-1812`) and confirm it says what `pi-hrich-dwb` is cited for: the Brussels congress of 1848, the large majority in 1868, the 1873 motion and "the Member for Wales". (The site's person page already uses it this way.)
2. Open `biography.wales/article/s2-DAVI-DAV-1880` and check the `pz-dwb-lorddavies` note line by line. In particular, check that it mentions the Temple and his war service. Trim the note if it says less.
3. Open the two WCIA pages (`?p=4440`, `?p=4434`) and the timeline page. Confirm the dates 23 May 1923, 19 Feb 1924 and 21 Feb 1924, and the golden key.
4. Open Hansard for 8 July 1873. Confirm that the motion was carried and check the wording of the `pz-hansard-1873` note.
5. Check the Urdd page for "Goodwill Day, 18 May … Hague 1899" and "the 1950s". If it says 1955, put 1955 in the text. Also check that David Davies "served in the trenches" (WCIA, "David Davies 75" page); if it can't be confirmed, take those words out of both languages.

**B. Add the files**
6. Create `src/peace.py`, `src/peace_en.py` and `src/peace_cy.py` from sections 3–5.
7. In `src/features.py`, add the story to the end of `STORIES` (as for `letters.STORY`).
8. Add `peace.CITES` to `src/cites.py` and `peace.REFS` to `refs.REFS`, the same way `letters` does (grep `letters.` in `cites.py` and `build.py` and copy the line).
9. In `src/pictures.py`, add `TOP` / `TOP_CREDIT` to `PAGE` and `EXTRA`, as for `letters`.
10. In `src/routes.py`, add `"voice-for-peace": "llais-dros-heddwch"` to `CY_NAMES`.
11. In `src/related.py`, add `RELATED["voice-for-peace"] = ["wales-at-war", "home-front-wales", "welsh-not"]` and `STORY_SUBJECTS["voice-for-peace"] = ["modern", "overseas"]`.
12. In `build.py`, add `"voice-for-peace"` to the `"modern"` section of `SHELF`.

**C. Join it to the rest of the site (findability)**
13. On the event page "The women’s peace petition" (`src/event_more_modern.py`), add one closing line linking to `story-voice-for-peace.html`. The story's `events=` list gives the timeline link automatically.
14. On the Henry Richard person page, `people=["henry-richard", ...]` adds the "full story" card automatically. No edit is needed.
15. Optional: add the long read to the War topic or the Women topic (`reads=` in `src/ref_topics.py`).

**D. Build and check**
16. Run `CARDS=0 python3 build.py`. It must finish with no unknown cite keys and no "Wikipedia" warning.
17. Open only `_site/story-voice-for-peace.html` and `_site/cy/…/llais-dros-heddwch`. Check that the 4 pictures show, the fact box is there, the chips open and the reading list is at the foot.
18. Run `python3 tools/check_repeats.py` on the new card summary.
19. Run `grep -l "Celt\|myth\|legend" _site/story-voice-for-peace.html`. It should find nothing.

**E. Language checks (on Ifan's PC)**
20. LanguageTool on `peace_en.py`.
21. Cysill on `peace_cy.py`, then read it line by line. Add "Welsh of voice-for-peace not yet Cysill-checked" to `TODO.md` if it can't be done the same day.

**F. Go live**
22. Add a line at the top of `NEWS` in `src/whatsnew.py` with the Temple of Peace picture, for example: "New long read: The voice of Wales for peace, 1848–1938" / "Erthygl newydd: Llais Cymru dros heddwch, 1848–1938".
23. Add a short skill entry to `SKILLS.md` (at most 6 lines) if anything new was learnt.
24. Make one commit on the `claude/` branch, open one pull request, merge it into `main`, and tell Ifan the two new addresses.

**G. Later (nice to have)**
25. A photograph of the oak chest in the National Library exhibition. Ask the NLW for an open-licence image, or use Ifan's own photo. Put it as `!! chest` after the petition paragraphs.
26. New timeline events for 1873 (the arbitration motion, Industrial age) and 1938 (the Temple opens, Modern age), each "recorded".
27. A person page for Gwilym Davies (1879–1955) and one for Lord Davies (1880–1944). Neither has one yet.

---

## 8. Sources consulted (all opened or searched on 19 November 2026)

- [Dictionary of Welsh Biography: Richard, Henry](https://biography.wales/article/s-RICH-HEN-1812)
- [Dictionary of Welsh Biography: Davies, David, first Baron Davies](https://biography.wales/article/s2-DAVI-DAV-1880.html)
- [Hansard, 8 July 1873: International Law, Arbitration](https://hansard.parliament.uk/Commons/1873-07-08/debates/ddf2513a-0bef-41cd-afea-38b842a71c72/InternationalLaw%E2%80%94Arbitration)
- [People's Collection Wales: unveiling of the Henry Richard monument, 1893](https://www.peoplescollection.wales/items/9423)
- [Aberystwyth University: history](https://www.aber.ac.uk/en/about-us/history/history/) and [Department of International Politics](https://www.aber.ac.uk/en/interpol/about/)
- [National Library of Wales: 100 years since the first Peace and Goodwill Message broadcast](https://www.library.wales/news/article/100-years-since-the-first-peace-and-goodwill-message-radio-broadcast)
- [Urdd: background and history of the Message](https://www.urdd.cymru/en/peace-and-goodwill/archive-message/)
- [WCIA: Timeline of key dates](https://www.wcia.org.uk/academiheddwch/womens-centenary-timeline/) and [History of the Women's Peace Petition](https://www.wcia.org.uk/academiheddwch/peace-petition-history/)
- [WCIA: Opening of the Temple of Peace, 1938](https://www.wcia.org.uk/?p=4440) and [Minnie James](https://www.wcia.org.uk/?p=4434)
- [NLW: peace petition arrives home (2023)](https://www.library.wales/about-nlw/press-and-news/press-releases/2023-press-releases/welsh-peace-petition-arrives-home-as-funding-announced-to-bring-its-story-to-life)
- [NLW: all pages digitised (2024)](https://www.library.wales/news/article/all-pages-digitised-another-milestone-for-the-welsh-womens-peace-petition-project)
- [NLW: Women, Peace, History exhibition (2025)](https://www.library.wales/news/article/women-peace-history-new-permanent-exhibition-opened-at-the-national-library)
- [UNRIC: Welsh women's peace appeal uncovered 100 years on](https://unric.org/en/welsh-womens-peace-appeal-uncovered-100-years-on/)
- [University of Wales Press: Wales and the Quest for Peace](https://www.uwp.co.uk/book/wales-and-the-quest-for-peace/)
- [NLW Archives: Henry Richard manuscripts](https://archives.library.wales/index.php/henry-richard-manuscripts)
