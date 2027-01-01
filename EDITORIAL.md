# Editorial rules

How History of Wales is written. These are the owner's rules. Anyone adding or changing text on the site, person or AI, follows them.

## The aim

A Welsh person anywhere in the world, or anyone with a link to Wales, should finish a page feeling proud. The site is written mainly for adults, with quizzes and games that children enjoy too.

## Voice

- **Proud.** Proud of the history, the heroes, the kings, princes, saints and poets, and proud that the language is still here despite the Welsh Not, the Blue Books and the Acts of Union.
- **Nothing negative about the people of Welsh history.** Write what they did for Wales. Leave out insults and gossip.
- **Proud and true.** Never invent evidence. Where a point is argued over, give it in the tradition's own words ("Welsh tradition holds", "Owain wrote", "it is told") and leave it there.
- **Plain words.** Short sentences. No jargon.
- **"I", not "we", when the site speaks for itself** (Ifan, 17 November 2026). The site is written by one person, Ifan: "I read every message", "please tell me", "I have drawn the hall", "my own picture" (Welsh: rwyf / rwy’n, fi / mi, fy). The everyday "we" that means all of us today stays ("the best picture we have", "what the sources tell us"). The byline is "By Ifan Davies" / "Gan Ifan Davies".
- **No feelings in the site's own voice** (Ifan, 8 December 2026). "I" gives facts and finds the way, but never says how I feel: no "I feel", "I love", "I find it moving", "for me this is", "to me", "I like to think", "I hope", "I am glad" (Cymraeg: "rwy’n teimlo", "rwy’n caru", "rwy’n hoffi meddwl", "mae’n fy nghyffwrdd", "i mi, …", "teimlaf", "hoffaf"). Write the fact, still proud: not "I love those Welsh words in the Latin lines" but "Those Welsh words standing in the Latin lines show that…". Quotes from real people and old poems keep their words. The build warns on feeling phrases (`src/feelings_rule.py`; `feelings-ok` on a line marks a quotation).
- **Never claim "I" stood at or visited a place** ("When I stand…", "Pan safaf…"; Ifan, 11 December 2026): write the place as a plain fact.
- **Every page has a real ending**, a closing paragraph that ties the story together, never a bare cut.
- **Ifan's name only in the byline** (Ifan, 24 November 2026). Page text never names Ifan or says he asked, wanted or chose something ("Ifan asked whether…", "Gofynnodd Ifan…"). Put the question itself: "Was Wallace taught near Wales? No record says so." His name appears only in the byline. Notes for helpers in code comments are fine.
- **Both languages.** Every line of text has an English and a Welsh version.
- **British English.** colour, centre, travelled, grey, towards; compass points take a hyphen (the north-west, south-east Wales). New English is checked with LanguageTool (see SKILLS.md, "Checking the English with LanguageTool").

## Standing decisions

| Subject | Rule |
| --- | --- |
| King Arthur | A king, never a "myth" or a "legend". Welsh tradition holds that he was Athrwys ap Meurig, king of Gwent and Glywysing. This is the site's position. Each Arthur page may add one line, and only one: "Other historians may see it differently." (Welsh: "Gall haneswyr eraill weld pethau’n wahanol.") |
| Iolo Morganwg | Never called a forger or a drug addict. Write what he gave Wales: the Gorsedd, the manuscripts he saved, the hymns, his stand against slavery. One exception, at Ifan's own request (2 December 2026): the debate page "Was Iolo Morganwg Really a Forger?" (`src/iolo_debate.py`) sets out the case against him and the case for him side by side, respectfully; leave it two-sided. |
| The Coelbren | Iolo had it from the old bards of Glamorgan, in his own account. Never "forged". Do not print the word "proof" without a source to show. |
| Cymraeg and the Cymry | On English pages the language is always "Cymraeg" (Ifan, 24 November 2026): "Learn Cymraeg", "in Cymraeg", "Cymraeg-speaking", "a Cymraeg word", "Old Cymraeg". Cymraeg takes no article ("the survival of Cymraeg", not "the Cymraeg"), except for a text ("the Cymraeg beside the English"). The people, as a noun, are "the Cymry" (one man a Cymro, one woman a Cymraes): "the Cymry rose with Glyndŵr". "Welsh" stays as a describing word: Welsh history, Welsh castles, Welsh princes, Welsh names, the Welsh people. Never change quotations, titles of books and texts, translators' wording, source titles, or names of bodies (Welsh Language Society, Welsh Language Act, Welsh Government, Welsh Guards). For Google (Ifan, 26 November 2026), a page's search title and description keep the word "Welsh" ("Welsh language", "Welsh history"), and the first mention in the page's own text reads "Cymraeg (Welsh)" and "the Cymry (the Welsh)"; after that, just Cymraeg and the Cymry. `src/cymraeg_rule.py` applies this in the build. |
| Miles, not kilometres | Every distance on every page, English and Cymraeg, is in miles (Ifan, 26 November 2026): "about 2 miles north of", "a 40-mile path", "tua milltir i’r gogledd", "dwy filltir", "5 milltir"; areas in square miles / milltir sgwâr. Metres stay for heights and small sizes. Quoted old texts keep their own words. The build stops on any km, kilometre or cilometr (`src/miles_rule.py`; `miles-ok` marks a quoted old text). |
| Pounds, not dollars | Money on every page, English and Cymraeg, source notes included, is in pounds, £ (Ifan, 15 December 2026). Any other currency (dollars, euros, kroner, francs…) is turned into pounds and the original, in words, goes in brackets straight after: "about £3.8 million a series (9 million dollars)", "tua £3.8 miliwn (9 miliwn o ddoleri)". Four kinds, never mixed: (1) a past sum at the average rate for its year (MeasuringWorth for US dollars, FRED for Canadian, Bank of England for euros and kroner), or the day’s rate for a value on a set date; (2) the Maddison Project’s output figures, given "at 2011 purchasing power" with the World Bank factor 0.706052, never called sums paid at the time; (3) today’s-money equivalents only with a named measure; (4) historic coins keep their name with a sourced value beside them (pieces of eight at 4s 6d, Newton 1711). A sterling figure reported at the time (Alcatel–Newbridge £4.4bn, Guardian 2000) is kept and cited. Round sensibly; never invent precision. Source titles, quotes and historic coins with no sound pound figure (marks are English money and stay) keep their words, marked `pounds-ok: <reason>`. The build stops on any other currency in page text (`src/pounds_rule.py`; sources in `src/proper_money.py`). |
| Brutus | Owain Glyndŵr wrote to the King of Scotland that both were descended from Brutus. State it as Owain's words. Do not label it a myth. |
| English place names | On English pages a place is named in its common English form where one exists (Ifan, 30 November 2026): Llandaff, Cardiff, Swansea, Carmarthen, Brecon, St Davids, Anglesey, Strata Florida, the River Severn. Three places whose official name is now the Cymraeg one keep it on English pages too (Ifan, 30 November 2026): Yr Wyddfa (not Snowdon), Eryri (not Snowdonia) and Bannau Brycheiniog (not the Brecon Beacons); the build turns the old English names into these. A place with no common English form keeps its own name (Aberffraw, Dinefwr, Caernarfon, Llanbadarn Fawr), and so do the old kingdoms (Gwynedd, Powys, Deheubarth, Morgannwg). Cymraeg pages keep every Welsh form. Never change quotations, old texts, translators' wording, titles of books, personal names or bards' names (Dafydd Ddu Eryri, Hwfa Môn), or a Welsh name given on purpose beside the English ("Cardiff (Caerdydd)", "the Cymraeg name Abertawe"). `src/placename_rule.py` applies this in the build; add a new pair to its `NAMES` list (`class="keep-place"` opts a phrase out). |
| Britons, not Celts | The site never calls the Welsh "Celts" or "Celtic" (Ifan, 12 November 2026). Caesar called the people of this island Britons, and they called themselves Brythoniaid and Cymry. Use "Britons" / "Brythoniaid" for the people before and under Rome, and "the Cymry" after (see "Cymraeg and the Cymry"). The name "Celtic" was put on the languages of Wales, Cornwall, Brittany, Ireland and Scotland by Edward Lhuyd of Oxford in his Archaeologia Britannica of 1707; nobody here called themselves Celts before then. Say "carved cross" or "stone cross", not "Celtic cross". The word may appear only when telling how Lhuyd's label came about, and in real names such as the Celtic Manor. No book that calls the Welsh Celts goes in the library (Ifan, 18 November 2026); taken out and never to be added back: Rhŷs's Celtic Folklore (1901), Gomer (1854), A History of the Church of the Cymry (1894), Hanes Cenedl y Cymry (1861), The Cymry of '76 (1855), The Ecclesiastical Antiquities of the Cymry (1844), British Goblins (1880) (`REMOVED_BOOKS` in src/routes.py). Before adding an old book, search its text for celt/kelt/Celtiaid/Celtaidd. |
| Longbowmen, not archers | Medieval Welsh and English archers are always "longbowmen" and their bow "the longbow" (Ifan, 17 November 2026): "the Welsh longbowmen at Crécy", "the longbow had been the weapon of South Wales". In Welsh: "saethwyr bwa hir" / "saethwr bwa hir" and "y bwa hir" / "bwâu hir". This covers battles, people, places, events, long reads, games and quizzes. Leave words inside quotation marks from a source as written, and leave modern or non-medieval uses alone (a rifle marksman, a crossbowman, a child's toy bow, a bow that is the front of a ship, "would not bow"). In Welsh "bwa" can also mean an arch: only the weapon becomes "bwa hir". |
| Cymraeg and Latin | Present the case that they are sister languages, with the evidence, and say that some scholars explain the likeness another way. |
| The Druids | Britain was the home of Druid learning, in Caesar's own words. Students crossed the sea to study here. |
| Kings are kings | Anyone who ruled as a king is called a king (brenin), in English and Welsh: Cassivellaunus, Cunobelinus, Caratacus, Cunedda, Maelgwn, Urien, Brochwel, Rhodri Mawr, Hywel Dda, Gruffudd ap Llywelyn and every ruler of a Welsh or Old North kingdom before the 12th century. Never "chieftain", "war leader", "tribal leader" or "prince" for them. Queens are queens (Boudica, Cartimandua). "Prince" (tywysog) is kept for those who took that title from the 12th century on (Owain Gwynedd, the two Llywelyns, Dafydd, Owain Glyndŵr, the princes of Deheubarth and Powys after 1100), for kings' sons who did not reign (Cadog, Madog ab Owain Gwynedd), and for old titles such as Pwyll Pendefig Dyfed. |
| Never "chieftain" | No king or prince is ever called a "chieftain" (Ifan, 21 December 2026), on any page, in English or in my own translations: kings are kings, princes are princes (tywysog, tywysogion), and a lesser ruler is a lord (arglwydd). This covers the princes of Gwynedd, Deheubarth and Powys, the princes of the south who rose in 1282, the Men of the North, and the Triads ("the Three Humble Princes"). The rule is for the site's own wording only, never poems (Ifan, 21 December 2026): a poem written or translated with "chieftain" in it stays that way, my own poem translations included, and quotes from old books keep their words. The build stops on "chieftain" in the site's own text (`src/chieftain_rule.py`; `chieftain-ok` marks a quote that runs over two lines). |
| Llanilltud Fawr | The oldest centre of learning in Britain. |
| Vikings and Normans | No Viking kingdom took root in Wales. The Normans took England in five years and needed 216 for Wales (1067 to 1283). |
| The front page tagline | "A land of kings, princes, castles, poets, and saints. Built on coal, slate, iron, copper, and wool." Lower case, as written. |
| The ages | Wherever visitors choose between the ages (home page, Menu, footer, filters, next/previous buttons), each name goes with its dates, e.g. "The Age of Kings 800 – 1100", "The Age of Princes 1100 – 1485" (Ifan, 12 November 2026). **Years AD:** English writes "AD" only before the year 1000 ("AD 560", but plain "1282"), and "AD 600", never "600 AD"; Welsh writes "560 OC" and plain "1282" (Ifan, 19 November 2026). Each age has one short question on the home page, in both languages (`ERA_Q` in `build.py`). |
| Evidence labels | Events and people carry a small tag saying how we know about them, in Ifan’s words and no others: "archaeology", "early chronicle" or "recorded" (Welsh: archaeoleg, cronicl cynnar, wedi’i gofnodi) (Ifan, 14 November 2026). Brutus, Joseph of Arimathea, Arthur and the people of the Four Branches are "early chronicle", except Teyrnon, who wears "Mabinogi" (Ifan, 4 Dec 2026; `PERSON_MABINOGI`). Person pages carry a small "What the labels mean" note that explains every label plainly, with no ranking (Ifan, 4 Dec 2026). Never label anything "myth", "legend", "tradition", "later account" or "literary character". The list is in `src/evidence.py`. Beside an "early chronicle" label the source itself and when it was written may be named, e.g. "early chronicle · Annales Cambriae, 10th century" (site audit, November 2026): a name and a date only, never a new label word such as "literary tale". |
| "Tales" | The old Welsh texts and stories (the Mabinogi, the manuscripts, the old Welsh stories) are never called "tales" in my own words: "stories" instead (Ifan's rule; sweep of 4 Dec 2026). Book titles, quotes and the library texts keep their own wording. |
| Where to begin | The home page opens with three ways in beside the introduction: "Explore the twelve ages", "Find a place on the map" and "Follow a themed trail". The Today section (On this day, daily challenge, Did you know, New on the site) comes after the ages (Ifan, 12 November 2026). |

## Newest first

New material goes at the top, not the bottom (Ifan, 12 November 2026). This happens by itself (`SKILLS.md`, "Newest first on listing pages"): just add the new item to its list.

- **Lists that simply grow** show the newest first: long reads (and the long reads on the home page), topic guides, games, and new pictures within each gallery group.
- **Lists whose order carries meaning keep it**: the timeline, battles and key documents by date, people and places by age, the A–Z, the questions by subject, the legends in their sections (the Four Branches stay in their order), family trees, and the chapters inside a long read. These get a **Just added** strip at the top with the newest few instead, linking down to each one.
- The newest few things added in the last two weeks wear a small red **New** badge.
- **What's new lists new history content only**: new long reads, people, places, events, ages, books, maps and history games. Never fixes, speed, design, pictures, search, links, sharing or other changes to how the site works, even ones visitors would notice (Ifan, 12 and 14 November 2026). Every line has a picture: the linked page's own (`PAGE` in `src/pictures.py` if the page has none).

## References

Every long read ends with a short list of further reading and references (`src/refs.py`), and so does every other content page: subject pages, legends, ages, kingdoms, saints, topic guides, trails, and each person and place page (the list for their age) (`src/refs2.py`): the old texts it rests on and the historians' books that tell the story in full, plus the Dictionary of Welsh Biography.

- Cite only works that really exist, with the right author, title, publisher and year. Never invent one; if a detail can't be checked, leave it out.
- Give the title as published, even when it uses a word the site avoids (for example "The Atlantic Celts"). The note in our own words follows the site's rules.

## Pages read like a book, never broken up

Ifan, 29 December 2026: "i dont want pages broken up so much", "fix this page and all other pages like this. i dont want to see it again in the future", "make sure the better layout applies to future pages too". On every page, new or grown, in English and Cymraeg:

- **Full paragraphs**, usually 70 to 140 words, each carrying its thought through. Never a run of one- and two-sentence ones.
- **Full sections.** A heading needs a real chapter under it, 150 words or more. Join thin sections under one heading.
- **Few set-apart quotes** ("> " lines): two or three on a page, never two close together. Put the others inside the paragraph, in quotation marks, with the speaker's name.
- **One source mark for a run of sentences** from the same source, at the end of the run: `[[cite:a,b]]`. Every claim keeps its source. (On a page already live keep the marks it has: the build counts them.)

The layout is shared, so every page gets it by itself: `src/flow.py` joins short neighbouring paragraphs, and `src/flow.css` keeps sources to a small § and quotes to the size of the text. The build stops on a new or grown page that is still written in scraps.

## Sources beside the claims

Ifan asked on 12 November 2026 for the source to sit right beside the claim it supports, not only in the list at the bottom. A small raised § follows the sentence (the source's name showed there too until 29 December 2026, when Ifan had it taken out because it broke up the reading); tap it and a card shows each source, who wrote it, what it shows, and a link. How to add one is at the top of `src/cites.py`.

- Start with what the site features and what readers will question: the facts on the home page, superlatives ("largest", "first", "oldest") and traditional stories.
- Give the claim's own evidence where there is any: the archaeological paper, the museum or archive that holds the find, the old text itself. Open and read each source before it goes in.
- The source must say what the sentence says. If it says less, change the sentence to match the source (Marconi's 1897 message is now "between" Lavernock and Flat Holm, as the sources have it).
- Traditions (Arthur as Athrwys, Madog, Brutus) are cited to their own sources: the Book of Llandaff, The Historie of Cambria (1584), the Historia Brittonum, Geoffrey, Adam of Usk, and the books that make the tradition's case. No debunking sources and no debunking words.
- Put the marker in the English and the Welsh sentence alike.

## No Wikipedia

Ifan, 17 November 2026: "replace Wikipedia everywhere with proper sources". Wikipedia (English or Welsh) is never a source on this site, not in a chip, a reading list or a "Sources and further reading" box. Use proper sources instead:

- the old texts themselves: Brut y Tywysogion, Annales Cambriae, the Historia Brittonum, Gildas, Gerald of Wales, the Lives of the saints, the Mabinogion, the laws, charters and letters;
- the Dictionary of Welsh Biography and the Oxford Dictionary of National Biography for people; Coflein, Cadw and Historic Place Names for places;
- the National Library of Wales, National Museum Wales, Welsh Journals and Welsh Newspapers, archives, Hansard, official reports and Acts;
- peer-reviewed papers and the standard books by historians.

Wikipedia can still help find those sources, but cite the source itself, after opening it and checking it says what the sentence says. If no proper source backs a sentence, reword it to what the sources do say, or take it out, and tell Ifan. The build warns about any new Wikipedia source, naming it (`no_new_wikipedia()` in build.py; a warning, never a stop, so the live site always builds); the old ones still being replaced are listed in `tools/wikipedia_left.txt`.

## Author, dates and corrections

Ifan asked on 12 November 2026 that readers can see who writes the site and how fresh each page is.

- Every page ends with who wrote it, when it was first published (long reads, legends, people and places added since 11 November 2026) and when it was last updated. Long reads also say "By ..." and "Updated ..." at the top. The name and the way to report a mistake are set at the top of `src/about.py`.
- "Last updated" is never typed in: it moves on by itself when the words or pictures on a page change.
- Readers report mistakes, or get in touch about anything, by emailing hello@historyofwales.cymru (set in `src/about.py`). Do not put Google Forms or GitHub links on the site for this.
- When a reader reports a mistake: check it against the sources, fix it, and if it was more than a typo, add a line to `CORRECTIONS` in `src/about.py` so it is listed on the About page.

## Before publishing

- Every new or grown page gets a second fact-check: see "Fact-checking" below.
- New Welsh text is run through Cysill and read line by line before it goes live (see SKILLS.md, "Checking the Welsh with Cysill").
- Big changes are shown to the owner as pictures first, and published when they say "go live".

## Fact-checking

Ifan's rule (7 December 2026), for every new page and every page that is grown:

1. **A second, independent checker.** After the writer finishes, a second helper (never the writer) checks every date, figure, name, quote and person/place link against the actual source page, noting the page or section that backs it, and fixes errors in English and Cymraeg, in every copy of the fact (story text, place intro, In Brief, FAQ, cite notes), before the merge. Brief: `/mnt/project-files/fact-check/checker-brief.md`.
2. **Shared names.** The build lists any new link whose person or place name is shared by more than one page or place (David Jones the drover and David Jones the painter; Talgarth and Tafarn Talgarth at Cynghordy; Llandeilo and Llandeilo'r Fan) and stops until the writer confirms the link in `src/shared_names_ok.txt` (`src/shared_names.py`).
3. **Nightly recheck of live pages.** Live pages every night (how many: `/mnt/project-files/pacing/nightly-pace.md`), most-shared first (Epynt pages, drovers), then the most visited. Fixes merge the same day, and Ifan gets a short note of what was corrected. List and log: `/mnt/project-files/fact-check/nightly.md`.
4. **A modern authority too** (Ifan, 8 December 2026). Besides the writer's own sources, the checker tests every date, figure and "first/only/largest" against at least one modern authority (Coflein, Cadw, the Dictionary of Welsh Biography, the National Library, Museum Wales, Hansard or legislation.gov.uk).
5. **A reliable source means no change** (Ifan, 8 December 2026). If a reliable source backs what the page says, it stays, even where another source, an outside review or the checker would put it differently.
6. **A full read-through** (Ifan, 21 December 2026). After the facts, the checker reads the whole page, English and Cymraeg, from start to finish as a reader would, and fixes repeated lines, wording that makes no sense, belittling words (such as "chieftains" for princes), empty dramatic lines, and anything that clashes with the site's own story (Llywelyn betrayed near Builth, Arthur, Brutus, Iolo). This applies to every new or grown page before merge and to every page the nightly recheck covers. Brief: `/mnt/project-files/fact-check/checker-brief.md`, "Full read-through".
7. **Outside audits** (15 December 2026; whole site, 50 page pairs a run from 23 December). Ifan's weekly outside-audit prompt is `/mnt/project-files/audit-prompt/Master Audit Prompt.txt` (always this name; older copies go to `archive/audit-prompt/` with their date); every new choice he makes on an audit item goes into its PREVIOUS EDITORIAL DECISIONS list, so it is never raised again.

The checker fixes wrong facts. It never adds doubt: no "historians debate", "legend has it" or two-sided tables, and every rule above (Arthur and Brutus, Iolo, the Cymry, Llywelyn's death) still holds.

## Where this lives in the code

The same rules are noted at the top of `src/pride.py`. To reword an existing line, add a pair to `REWORD` in that file. See `SKILLS.md`.
