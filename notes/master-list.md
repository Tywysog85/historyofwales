# Master list: everything still to do

Ifan's one list of everything still to do or add to the site (made 23 November 2026, evening). Take a line off when it goes live; add new asks here. Detail for single jobs stays in `TODO.md` and the notes each line names. Usage rule: stay under 90% of the week by Saturday.

## 1. Still open from Monday 23 November

- Weekly search report from Search Console, every Monday at 10 AM from 30 November.
- "South-east" check: every "south-east" (and other bare areas) names its Welsh region (for example north-east = Clwyd).

## 1b. Writers who defended the old records: DONE 28 Nov 2026

All 22 done: Roberts, Griscom, Morris, Cooper (26 Nov); 12 new long reads in src/defenders_a/b/c.py and six person pages grown to 10 minutes (Price, Llwyd, Theophilus Evans, Ieuan Fardd, Sharon Turner, Ifor Williams), 28 Nov. Still open: Library full texts of the pre-1900 books (Kelton, Powel, Lewis, Rowlands, John Williams, Probert, Rice Rees, Evan Evans, Drych y Prif Oesoedd) if Ifan wants them.

## 1d. Outside navigation review (28 Nov 2026): DONE

Items 1–17 live 28 Nov (PRs 1041–1044): simpler Menu, home starting points, one Browse by Topic page, search Start here and filters, start boxes, Read Next reasons, names in long reads linked, orphan audit (none). Item 18, testing with people new to the site, is for Ifan.

## 1e. Every cathedral, abbey and church (Ifan 27 Nov; from Mon 30 Nov 10 AM, paced to usage)

Cathedrals first, then abbeys and priories, then the most historic churches. St Davids Cathedral done 28 Nov (10 min, EN + CY). List and progress: `notes/cathedrals-abbeys-todo.md`.

## 1c. English for every Library book (Ifan 26 Nov; from next week, after 1b and the rest of Giles)

Done 26 Nov: Giles's 1848 English beside the Latin of Gildas (whole, Ifan chose) and Nennius (PR 993). Done 28 Nov: Bede (Giles 1847), Richard of Cirencester (Giles 1848; its "Celt" lines are only about Gaul and the Belgae) and the two Lives of Gildas (Hugh Williams 1901). The Greek and Latin writers have no single old translation, so ask Ifan first. Then the six Cymraeg-only books (Ifan said yes): Dagrau yr Awen (1 part), the Red Book histories of Troy and the Saxons (5), Dafydd ap Gwilym 1789 (7), Seren Foreu (16), Cymru Fu (20), the Myvyrian Archaiology (39). Use an old published English where one exists, word for word (to check first: Skene 1868 for some Myvyrian poems, Arthur Johnes 1834 for Dafydd ap Gwilym, any old English of Rhys Prichard); otherwise a new, faithful English, labelled "A new English translation" on the column, the Cymraeg untouched. Chunks: about 3,000 to 5,000 words a sitting, one part per commit, smallest books first.

## 2. Every day this week

- Every page to at least 5 minutes, reading like a book (941 done by 27 Nov evening, ~586 left). Ifan 27 Nov: restarts Mon 30 Nov 1:30 AM, batches back to back until every page is at least 5 minutes; then the ~195 Owain Glyndŵr and Llywelyn the Last pages to 10 minutes (EN+CY, list in the project folder ten-princes/list.txt); the week after, every page to 8 minutes.
- Automatic on Ifan's PC: publish every 2 hours on the hour (midnight, 2 AM, 4 AM …), 9:30 AM live-site check, picture fetcher every 20 minutes, 6 PM tidy (PC and cloud notes). Monday 7 AM weekly email, Monday 10 AM broken-link check.

## 3. Booked in, by date

- **Mon 30 Nov: daily batches start again**: Welsh saints (about 45 a day, all by 1 Dec; `notes/saints-master.md`), Dictionary of Welsh Biography people (8 a day, then 20 a day from 1 Dec; `notes/dwb-people-todo.md`), Coflein sites (4 a day, then 10 a day from 1 Dec; `notes/coflein-sites-todo.md`).
- **Mon 30 Nov: the other castle pages**: the rest of the 84 one-page castles (group B; 4 done: Chirk, Powis, Castell Coch, Holt; next Laugharne, Carew, Llansteffan, Manorbier), then the ~100 shorter 3 to 5 minute castle pages.
- **Mon 30 Nov: Listen recording**: re-record the coal long read (Senghenydd fine corrected). Audio at most once a week.
- **Mon 30 Nov after 10 AM: Dams and reservoirs of Wales** (Ifan 27 Nov 23:47; runs alongside the 5-minute pages that start at 1:30 AM): Llyn Brianne and every other big or historic dam and reservoir, 34 new pages at 10 minutes, EN+CY. 3 are on the site already (Vyrnwy, Elan, Celyn). List and rules: `notes/dams-reservoirs-todo.md`.
- **Tue 1 Dec: School trails and quizzes**: ready-made walks through the site for pupils, by age or topic, each ending in a short quiz.
- **Tue 1 Dec: GitHub support ticket 5022655** (Actions): send a nudge.
- **Tue 15 Dec (and the 15th of each month)**: check whether the old-address forwarding can be taken out (under 10 a day).

## 4. Later, in batches
- Tenth site check (27 Nov), still to do: home page lighter on phones (the 3D land's height map eryri-h.webp, 342 KB, is lossless and needs a re-bake at a smaller size for phones); the timeline's ~1 s of start-up script at phone speed; about 1,100 garbled scan words in old Library texts that need a proofreader (28 Nov: 262 mended in Cyfraith Hywel, Meddygon Myddfai, Seren Foreu, Campeu Charlymaen, Purdan Padric; the rest are words too garbled to read with certainty without a clean copy of the book: Campeu and Purdan: 233 more mended 28 Nov by reading the pages again with Tesseract (tools/library/reocr_garbles.py), about 150 left in each, mostly words the second reading could not place, Seren Foreu ~80, Meddygon ~60, Myvyrian ~140, Iolo Poems 1794 ~100, Cyfraith Hywel "P[...]" editor marks), the pages carry the "uncorrected scan" note.
- Eighth site check (26 Nov), still to do: People page (~900 KB) and its data file (~980 KB), picture credits (~940 KB) and What's New (~590 KB) lighter, in parts; search index (~2 MB) smaller first load; search "Show more" past 40 results; save an unfinished weekly quiz and offer to resume; daily/weekly games notice the new day in a tab left open; re-record the 18 long reads whose audio no longer matches (EN+CY, only when Ifan says); a phone and browser test of citation pop-ups, tables, sticky bar, audio mini-player.

Pages:
- Every page to 8 minutes, then 10 minutes or more.
- The pages from Ifan's stats to 10 minutes (English and Welsh): Joseph of Arimathea (title "c. AD 63"), Printing comes to Wales, Port Eynon, Talley, Y Felinheli, Milford Haven, Bridgend, Aberdare, Overton-on-Dee, Book of Aneirin, Black Death, Rising of Rhys ap Maredudd, Welsh for every child, Strata Florida, Council at Aberdyfi, Phil Bennett, Waldo Williams, Owain Gwynedd, Gododdin, Tonypandy, Coins, Coal, Gwenffrewi.
- Every page Google shows (about 314) to 10 minutes, biggest first; with better search titles and descriptions for the pages nearest the top 10 (Tonypandy riots, Welsh Tract, Welsh bow, Britannia Bridge, Owain Gwynedd, Chirk Castle).
- Physicians of Myddfai companion, with remedies, herbs and pictures (old translation left untouched).
- Hen Wlad Fy Nhadau (the anthem), Mark Williams, Iestyn ap Gwrgant: 10 minutes each. King Lucius and the Brut kings: 5 minutes.
- Museums (all in Wales).
- Musicians and choirs: Katherine Jenkins, Bronwen Lewis, Tom Jones, Shirley Bassey, Bonnie Tyler, Charlotte Church, Bryn Terfel, Shakin' Stevens, Stereophonics, Manic Street Preachers, Duffy, Dafydd Iwan, Max Boyce.
- Sport bodies and sports people.
- People still missing: Arthur, Prince of Wales (son of Henry VII); Zephaniah Williams and William Jones (Chartists); Gareth Jones of Barry; Custennin Fendigaid; Paul Robeson and the Welsh miners; Dafydd Gam; Sir Thomas Picton; Gwladus Ddu; Sir John Wynn of Gwydir.
- Peace timeline events: 1873 arbitration motion, 1938 Temple of Peace opens.
- Old texts (393), the ~20 permitted poems (editions credited), a check of every poem, the archive.org book hunt, the 3D render.
- Civil War trail (Raglan, St Fagans, Pembroke, Colby Moor, Conwy, Harlech), with the next set of six trails.

Finding things and look of the site:
- Twelve ages above the timeline, tap to jump (check if fully done).
- Long pages: "In this chapter" contents and a short summary at the top.
- Calmer reading surface (dark header, warm ivory page), dark mode optional.
- Cadw's YouTube videos on the Videos page (English and Welsh).
- Move the home page daily block (On this day, Did you know?, New on the site, Daily challenge) down to just above Play.
- Bigger phone buttons, and a font preview (pictures only, for Ifan to choose).
- Set up IndexNow so Bing finds every page (the site is not in Bing yet).
- Llys Rhosyr 3D fixes; bug fixes left from the third review.
- Fix the broken outside links (124 at the 21 Nov count; the weekly PC check fixes them in batches).
- Ifan's own 3D reconstructions, each one only when he says it is finished.
- From the 23 Nov outside review, if Ifan wants: split the People and Picture Credits pages; the census table.
- From the second 23 Nov site check: copy the 157 Wikimedia pictures onto the site (`tools/fetch_photos.py`); split or "show more" on the longest lists (People, Picture credits, On this day); lighter home page pictures (smaller thumbnails, fewer at first on phones). Detail in `TODO.md`.

Checks and tidying:
- Cysill checks of the Welsh: Eisteddfod, Wales for peace, Changed the world, the day-out planner, the Civil War pages, the inscribed stones.
- More photos: inscribed stones (59 of 213), the 55 people pages without their own picture, better pictures for Camber, Edmund Tudor, Tudful. Photo check of place, people and castle photos.
- Real recordings for the Welsh word buttons.
- After the Wikipedia swap: replace weak chip links, put back dropped famous facts when a proper page is found, delete the ~3,250 unused `wp()` chip definitions, and delete `_work\wikifetch` on the PC (with Ifan's OK).

## 5. Last

- The Listen audio, once every page is at least 10 minutes (Azure budget $260).
- Then visit audio guides, days out, Ask a historian, and zoomable maps.

## 6. Waiting on Ifan

- The Myvyrian Archaiology: fetch it via the PC?
- A Geraint H. Jenkins page?
- Pages for Thomas Jones of the Khasi Hills, William Morgan (actuary), Gwilym Davies, Lord Davies?
- The Treasures of Britain: show as the full thirteen?
- A new home-page 3D model (ruin, realistic mountains)?
- Photos: Ifan's own photos of graves, plaques and places for the people pages without a picture.
