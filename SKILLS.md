# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 40 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours from 00:15 UK when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
- `deploy.yml` no longer runs on push: daily, and by hand. Since 18 Nov 2026 it publishes to Cloudflare only (the GitHub Pages copy, kept two days while the .cymru nameserver change spread, is gone, with `CNAME` and `.nojekyll`); IndexNow runs in the build job, after the upload (or on its own on the daily run).
- DNS records are edited at Cloudflare (dash.cloudflare.com → historyofwales.cymru → DNS); 123-reg is only the registrar. One SPF line only: `v=spf1 include:spf.improvmx.com include:spf.brevo.com ~all`. Archive: "Email address", "Custom domain".
- Changes are made on a `claude/` branch and published by merging a pull request into `main` (go-live rule: merge finished work straight away, then tell Ifan).

## Keep Actions runs low (18 November 2026)

GitHub switched Actions off for Ifan's account on 18 Nov 2026 after 2,300+ runs. Rules:

- Nothing runs on a push to a `claude/` branch. The release check runs only on pull requests to `main` (and by hand).
- Research and fetch workflows are **manual only**: push the request file (`tools/*_in.json`, `tools/*_request.json`), then start the workflow on your branch (GitHub tool `actions_run_trigger`, `method: run_workflow`, `workflow_id: <file>.yml`, `ref: <your branch>`). Batch the research into one run; keep `shards` small.
- Never add a `push:` trigger on `claude/**`. Every new workflow gets `workflow_dispatch` and a `concurrency:` group.
- Push commits in batches, not one at a time.

## Emails from GitHub: only real problems (17 November 2026)

- Ifan switched off Actions emails. Only `deploy.yml`, `live-check.yml` and `weekly-email.yml` tell him about a real failure, by opening ONE GitHub issue assigned to him with `tools/tell_ifan.sh "Title" "Plain words" [log]` (needs `issues: write` and `GH_TOKEN`). Whoever fixes the problem closes the issue.
- Every other workflow has `continue-on-error: true` on every job, so look at the jobs or the log, not the run's colour. New workflows follow the same rule.
- The release check never ends as failed. Its real result is the **"Release check result"** commit status on the commit or PR; the daily tidy's auto-merge must check that. Run it locally: `CARDS=0 python3 build.py`, then `node tools/release_check.js _site release-shots`. Archive: "The release check".

## Building

- Plain HTML, CSS and JS, no framework. `python3 build.py` reads `src/` and writes `_site/`. `CARDS=0` skips the share pictures (much faster). `SEO_OFFLINE=1` skips the live look-up. The README table says which file holds what.
- **Build what you changed, not the whole site over and over.** One build plus a look at the pages you changed is enough; the build itself checks every link and that every page can be found.
- Bilingual: `bi()` in `build.py` writes `.l-en` and `.l-cy` spans; Welsh dates use CC/OC.
- `build.py` must also run on Windows (Ifan's PC copy builds itself): no `fork`, no `%-d` in `strftime`. Builds must give the same page every time: use `zlib.crc32`, never `hash()`.

## Page addresses and finding pages

- Pages are named `person-x.html` inside the build; `src/routes.py` (`relocate()`) moves them to `/en/people/x`, `/cy/pobl/x` etc. at the end and rewrites every link. In scripts use `hcRoute("event-x.html")`. A Welsh slug goes in `CY_NAMES`. Never put an old `.html` address inside the site.
- Old addresses get server-side 301s from `redirects()` in `src/routes.py` (the `fwd` lines in `build.py`). Check monthly on the 15th; remove when fewer than 10 a day ask for old addresses (Ifan's rule). Archive: "Old addresses forward to the new ones".
- **Every page must be easy to find** (Ifan's rule). `findable()` stops the build if a page has no link in from its own language, is more than 4 clicks from home, or a section's list page is missing from the Menu (`NAV_GROUPS`) or footer (`explore = [` in `build.py`). Link every new page from its section page and a related page or two.

## Adding content: the checklist

- Read `EDITORIAL.md` before writing any text, and `STYLE.md` before changing the look.
- New history content that goes live gets a line at the top of `NEWS` in `src/whatsnew.py` (history only, with a picture).
- Sources beside the claims (`[[cite:key]]`, `src/cites.py`) and a reference list on every content page. **Never cite Wikipedia**: the build prints a WARNING for any new Wikipedia source; fix it before merging. Archive: "No Wikipedia sources".
- A real picture on every page (`src/pictures.py`); a new person needs a `PERSON_PHOTOS_MORE` line in `src/photos2.py`. Photos from Wikimedia Commons with credits.
- A new long read goes in `STORIES` (`src/features.py` or its own file), and needs a `STORY_SUBJECTS` line in `src/related.py`. Archive: "Where a new long read shows up".
- Whole cards are links: class `wl-card` on the card, `wl` on its link, and no "Read more", "Read →" or "Source ↗". Archive: "Whole cards are links".
- No repeated wording on cards: `python3 tools/check_repeats.py`.
- The twelve ages: `src/ages12.py` is the last word.
- Welsh text is checked with Cysill on Ifan's PC (archive: "Checking the Welsh with Cysill").

## Ifan's PC copy

`D:\Website\historyofwales.cymru` is a real Git clone that updates itself daily at 19:15 UK (scheduled task, `_work\daily\update-historyofwales.ps1`, log `_work\daily\daily.log`). Work folders on the PC go in `_work\` inside it (git-excluded) and are deleted when finished. Git work on the PC needs a Remote Control session. Archive: "Keeping the PC copy updated and tidy".

---

## New skills

Add new entries here (newest at the bottom, at most 6 lines each).

### Gaps between buttons that wrap (19 November 2026)
- Two `.btn` links side by side in a plain `<p>` touched when they wrapped on phones. `src/head.html` now has `:where(p:has(> .btn ~ .btn))` as a wrapping flex row with a .6rem gap. `:where` keeps it weak, so rows with their own class (`.l-links`, `.more-row` …) keep their own gap.
- Check: measure the space between every pair of `.btn` at 360 and 390 px wide with Playwright on a sample of EN and CY pages; anything under 4px is touching.

### Buttons readers can't miss; "All" chip first (19 November 2026)
- Map page: "Plan a day out" is a filled red bar (`.near-plan`, src/map_section.html, v6.css) right under the town search. `nearPlan()` in src/app.js sets its link to `visit.html?from=<town>` (or `?from=@lat,lon` for Use my location); Clear resets it.
- Chip sets that start with everything on (sites and castles maps, the day-out planner's kinds) start with a lit "All"/"Y cyfan" chip and every kind unlit (Ifan: like the timeline's ages). Tap a kind to see only it, more to add, All to reset (`.cm-allchip` in castles.js, `.vp-kall` in visitplan.js). Never a Clear all button.

### Book lists grouped by kind, oldest first (19 November 2026)
- `src/bookorder.py`: `year_of(date line)` reads the first year or century ("c. 1250", "13th century", "1470s"); `oldest_first(list, key)` sorts by it.
- Library: each book sits in a group in `SHELVES` (src/library.py); a book not named there goes in "Later books". `YEAR` fixes a book whose date line has no usable year. Prev/next follow the same order.
- The old books of Wales, Books and authors (each kind) and Further reading are sorted oldest first by the date shown.

### Reader-journey checks from the outside review (19 November 2026)
- `node tools/journey_check.js [address]` (site served on port 8765 by default) checks: a filter and a planned day survive EN/CY, the menu keeps Tab inside and Esc returns focus, no header overflow at 320 px, teacher pack print colours, "Spotted a mistake?" names the real address, Where in Wales? by keyboard, People search, the timeline's "Choose an age". Run it after changing any of these.
- EN/CY carry `?…` and `#…` across (SWITCH_JS in `src/welshpages.py`); features that keep choices in the address get this free. The mistake email gets `location.href` when pressed (`site.js`).
- Print: `PRINT_CSS` in `build.py` takes off shadows and darkens the hero; teacher packs sit in `.pk-page` with their own print rules (`src/teachpacks.py`); answer keys open for printing.
- Phones load 1024 px mountain textures (`eryri-c-m`, `eryri-n-m`, made by `tools/bake_eryri.py`); hero3d.js was patched by hand to match `tools/land3d.src.js` (v=11).

### Google Search Console warnings (19 November 2026)
- Never mark a past happening as schema.org `Event`, even nested in `about`: Google treats Events as things to attend and asks for startDate, organizer etc. Battle pages now use `about: Thing` plus `contentLocation` (src/battlepages.py).
- To check the sitemap: pull every `<loc>` from the live sitemap-*.xml files and `curl -I` them with `xargs -P 16`; all should be 200. Do the same for the 301 targets in `_site/_redirects` (skip `:slug` lines).
- "Page with redirect" for old addresses and `.html` addresses is expected; "Not found" for pages removed on purpose is too. Ifan presses "Validate fix" in Search Console afterwards.

### Site search: what you typed comes first (18 November 2026)
- `src/static/search.js` `titleBonus()` adds to the word score when the English or Welsh title is the query (+60), starts with it (+40), holds it as a phrase (+25) or holds the words in order (+8). Also tried: the alias/corrected spelling, the query without "the"/"of", and a mutated first word undone ("Lywelyn", "Fangor").
- Test without a browser: build once, then run search.js in Node with stub `document`/`fetch` reading `_site/search.json` and call `window.HCsearch.find(q)`. About 3 ms a query.

### Big "Read it in full" button under the title (19 November 2026)
- Any page that tells of a book in the library gets the solid button in its title block, under the summary line: `page()` in build.py calls `library.top_btn(path)`; old texts, people, Mabinogion tales and library pages skip it (they have their own).
- Which page goes to which book: `library.FOR_PAGE` (book/chapter `about`/`also`), plus `TOP_MORE` (adds) and `TOP_FIRST` (overrides) in src/library.py. Add a page there, nothing else.
- To find candidates: count mentions of each book's name in the built `_site/en` pages (main text only, refs stripped), then pick pages *about* the text, not ones that only cite it.

### "Read the poem in full" and phone button spacing (18 November 2026)
- Old-text pages get a solid button under the facts line: to the whole text on the page (`#in-full` / `#yn-llawn`) and/or the library (`library.full_ref`, poem when most paragraphs are verse). Set in `text_page` in build.py; nothing per page.
- Skene's Welsh OCR read "h" as "b": cb→ch, tb→th, pb→ph, ngb→ngh are never Welsh, so they were fixed in bulk (keep Llongborth).
- Phone overlap check: a Playwright script at 390 px flags buttons whose boxes touch (<4 px); spacing rules sit at the end of `src/v6.css` (later rules win over extra.css).

### Checking sources the cloud can't open (18 November 2026)
- Most Welsh official sites (rcahmw.gov.uk, gov.wales, eryri.gov.wales, beacons-npa.gov.uk, cymdeithasenwaulleoedd.cymru, arxiv.org) are blocked from the cloud. Start Remote Control on the PC with a numbered list of URLs and ask for verbatim quotes, dates and "NOT FOUND"; copies go in `_work\placenames` (or a job folder) and are deleted after.
- Eryri's PDFs are blocked even on the PC's scripts: ask Ifan to download the PDF into `_work`, then have the PC session extract it with pypdf.
- Cysill the new Welsh the same way: push a temporary `_cysill/*.txt` on the branch, the PC reads it with `git show origin/<branch>:<file>` (no checkout, so `main` stays put for publishing), then remove the folder before merging. Place-name long reads: `src/placenames_news.py`.

### Scanning slips in the library's English (18 November 2026)
- `tools/library/fix_slips.py` mends slips left in the library books' English by hand-checked tables (one per book) plus the common ones (Avas→was, tlie→the, arid→and, a footnote number read as ' after a word). Run it after any `make_*.py` rebuild; it can run any number of times.
- Check doubtful words against the page image: Ifan's PC fetches `archive.org/download/<id>/page/nN_w1500.jpg` (Remote Control), and the hOCR word boxes let you crop just the line. Image nN is hOCR `page_00(N+1)`.
- Keep the translator's own wording, spelling and headings ("Book the First", "chace", "prophecied"). Roberts's double quotes are his own marks for words supplied from another copy: keep them.
- Not yet done: the Laws (`cyfraith-hywel`) English has scrambled tables, and the Hengwrt books are known to be poor (see above).

### Leaner notes files (18 November 2026)
- Every thread reads the notes, so long notes cost usage every time. `CLAUDE.md` (read automatically) holds the key rules on one page; this file holds the current how-tos; the old 370 KB SKILLS.md lives word for word in `notes/skills-archive.md`, found through the index below and read a few lines at a time.

### Realistic 3D courts: the Dinefwr trial (18 November 2026)
- Holes in the hills, floating trees, striped grass, blocky rocks, photographed skies, braces, wells, carts, bridges and gates: every fix and the rules for the other courts are in the archive, "More courts in 3D", Round 8. Check views with `__court.view([...])`.
- All six engine courts now use it: in `start()` add `mid` (a middle piece of land), `cliffs: true` where there are crags, `sky: { name, az }` (get a sky with `tools/fetch_court_sky.py`, az = its printed bearing) and `K.rocks(list)` for stones.
- Far trees: their pictures are baked from fuller trees with a second "normal" picture, so they light like round crowns. Leaf pictures need colour in their see-through pixels (else dark outlines); a changed picture needs a new file name (cached 30 days).
- Never put a `//` comment in the middle of a line with sed: it hides the rest of the line and esbuild fails. Bundle with `--log-level=error` and read the errors.

### Court 3D kit pieces (18 November 2026)
- `tools/court3d.src.js` gives every court `K.well`, `K.cart`, `K.doorLeaves` (hung on a face, arched or square, open 0–1), `K.river` (flowing water, wet banks, stones, reeds) and `K.armsHanging` (true arms on a folded cloth: `gwynedd`, `deheubarth`, `powys` = Powys Fadog, argent a lion sable). Use these, not flat panels.
- A hanging's `ry` must face into the room: if its folds show as thin stripes it faces the wall. Check doors and leaves stand on the ground with `shoot.js`-style views before going live.

### 3D tour pictures always match the 3D (19 November 2026)
- Ifan's rule: whenever a court's 3D changes, retake its stop pictures. Build once, serve `_site` (`python3 -m http.server 8765 -d _site`), then `node tools/court_stills.js http://localhost:8765 <ids>` (aber aberffraw dinefwr dolwyddelan glyndyfrdwy sycharth llys; none = all). It shoots every stop from the live 3D, writes the webp files and records the 3D's fingerprint in `tools/court_stills.json`.
- `build.py` stops at the end if a court's bundle (`src/static/court-<id>.js`, `llys3d.js`) no longer matches that record. About 2 minutes a stop on the cloud computer (software 3D): run it in the background. Llys Rhosyr's `JS_V` is raised by the script.
- Pictures made in Blender instead: `node tools/court_stills.js --stamp <ids>`. Posters (aerial overviews) are kept.

### Photo-real courts in Blender (18 November 2026)
- Each court stop also has a 360° picture rendered in Blender Cycles (`src/static/court/pano/<id>-<stop>.webp`); the court page shows "See it as in real life (360°)" once every stop has one. Scripts in `tools/blender/`.
- Export: bundle `tools/blender/glb.src.js` (court path swapped in) to `_site/court-<id>.js`, then `node tools/blender/export_court.js <page url> <out> <stops>` writes `<out>.glb` + `.cams.json`; `python3 tools/blender/fix_glb.py` fixes NaN rotations. Put the normal bundle back after.
- Render: `python3 tools/blender/fetch_assets.py`, then `blender -b --python tools/blender/run_all.py -- <glb folder> <out> [ids]` (or bpy 5.3 from pip); `pano_to_still.py` cuts the stills out of the 360°. Long renders go on Ifan's PC.

### Whole poems on pages that had only a guide (18 November 2026)
- Ifan: every text page needs the guide, the whole original and an English translation. Put the original in `src/poems_full/<id>.cy` and the English in `<id>.en` (one line per line, a blank line between verses), then add a line to `WORKS` in `src/welshtexts_full.py`. The text goes at the end of the page, under "The whole poem". `mine=True` marks English that is my own, used where nothing was printed before 1925.
- When both files have the same number of verses, `poembox.full()` sets each verse beside its English. Scans are fetched on Ifan's Mini-PC through Remote Control while Actions is off. `tools/poems/clean_skene.py` gives a rough clean of Skene's OCR.
- Poets of the Princes pages: put my English in `src/poems_en/<id>.en`, exactly one line per Welsh line, blank lines between groups; `welshtexts.py` rebuilds the `gg-<id>` box and marks it "English translation my own". Latin works set `"lang": "la"` in the `.json`.
- A poet's page shows "Read his poems" near the top (`src/poet_poems.py`, Ifan 19 Nov 2026): add the poet's slug to `POETS` with the `WT.POEMS`/`WT.GROUPS` list(s) that hold his poems (a word from the English title picks him out of a shared list) and any library book or chapters.

---

### Chip rows that stack on phones (18 November 2026)
The timeline's age chips (`#tl-filter`) stack down the page under 600 px: a one-column grid in the last block of `src/browse.css`, each chip a full-width flex row with the dates pushed right (`margin-left: auto`). Wider screens keep the swipe row. Use the same block for any other chip row Ifan wants stacked.

### Y Seint Greal in the library (18 November 2026)
- `tools/library/make_greal.py <selectionsfromhe02willuoft_djvu.txt>` rebuilds `src/library_texts/seint-greal.json` (18 pages, `PAGES`). The id says 02 but it is vol. I (1876); 01 is vol. II. Williams prints all the Welsh, then all his English, both in the same 255 numbered chapters ("IV. —"), so they pair by number; misread heads (XXXVIL, OCX, GUI) are read loosely but must run in order.
- The djvu text puts two spaces between words and one inside a word the scan split ("y  my wn"): `close_gaps` joins those when the book knows the word. Then `sure_cy`/`sure_en` (fF, argIwyd, \v for w, running heads), `mend_rare` (beb→heb, rn→m) and `CY_FIX`/`EN_FIX`.
- Page 21 of the Welsh is cut in half in the scan (a note stands there); chapter CXLVII is a lost leaf of the manuscript.

### Hengwrt MSS. vol. II in the library (18 November 2026)
- `tools/library/make_hengwrt2.py <selectionsfromhe01willuoft_djvu.txt>` (01 is vol. II, 1892) rebuilds six books: `campeu-charlymaen` (5 pages), `bown-o-hamtwn` (3), `purdan-padric` (5: Purdan Padric and fifteen short holy pieces), `seith-doethion` (1), `lucidar` (4), `ymborth-yr-enaid` (1). Every piece has its English in the volume.
- Each piece is cut by scan line numbers (`PIECES`, Welsh and English start/end; `DROP` for editors' notes and footnotes), then paired by chapter number. Chapter heads are read loosely (`head_value`: Y→V, T/l→I, n/H→II, O→C, LIL→LII); running heads go by capitals or likeness to `HEADS`. Purdan's English pp. 565–568 are scanned twice (the second copy is used); Welsh pp. 334–335 are unreadable (a note stands there).
- English mending (`mend_word_en`) tries every c/o→e choice and make_tysilio's slips against the other library books' English (never against these books' own output); `en_spell.py` then mends words the library never uses by the usual scan slips, one small change, or parting two run-together words. The scan's English is poor (2–4% slips left; Lucidar and Ymborth 5–10%), so `lucidar` and `ymborth-yr-enaid` are held back (their JSON is not committed) until a cleaner scan of the English is found.

### Filling gaps in the People section (18 November 2026)
- List everyone on the site (`import data` in `src/`), compare with the major figures of each age, and put new people in their own file (`src/figures.py`, `P(...)`), fuller pages in `src/person_long_figures.py` (added to `FILES` in `src/person_long.py`) and new source chips in a `src/proper_<name>.py` (cites.py loads them all).
- Sources the cloud cannot reach (biography.wales, archive.org, Fordham) are often already fetched on the No Wikipedia branch: `git show origin/claude/project-thread-j63wma:_research/need/<file>` (Welsh Classical Dictionary, Historia Brittonum, Geoffrey, Lives of the British Saints, H. T. Evans).
- A person page picture must be in `src/photo_files.json` (kept on the site) or the build stops. The Commons API answers from the cloud between 429s; downloads mostly 429, so use a picture already on the site and swap later.
- Evidence label: a person dated by tradition in an "ancient" age needs `PERSON_CHRONICLE` in `src/evidence.py`; one recorded in their own century, `PERSON_RECORDED`.

### The Four Ancient Books (Skene 1868) in the library (18 November 2026)
- `tools/library/make_skene.py <fourancientbooks01skenuoft_djvu.txt> <fourancientbooks02skenuoft_djvu.txt>` rebuilds `src/library_texts/four-ancient-books.json` (8 pages, `PARTS`). Vol. II has the Welsh, each poem headed by its number in its book; vol. I the English in Skene's own order, headed "BLACK BOOK OF CAERMARTHEN XIX." (one English can carry two heads), so they pair by (book, number). Heads the scan lost are in `FORCE_HEAD`; the Gododin's four companions are cut at their rubrics (`ANEIRIN_CUTS`).
- A line opening with a capital word or a mangled drop capital opens a stanza; a line in small letters is joined to the one before. Skene's w in Taliesin and the Red Book is read as O, C, 6, d: `mend_w` plus `mend_rare` (from make_greal) with d/O/C→w pairs. The lost first letters are put back by `FIRST_CY`/`FIRST_EN` (Black Book from the first-line index in Evans 1906) and `REFRAIN` (repeated stanza openings).
- Left: many Gododin stanzas still open with a damaged first word; five Black Book poems have no English (Skene gave none).

### The Iolo Manuscripts (1848) in the library (18 November 2026)
- `tools/library/make_iolomss.py <iolomanuscriptss00will_djvu.txt>` rebuilds `src/library_texts/iolo-manuscripts.json` (15 pages, `PARTS`). All the Welsh (pp. 3–328), then Taliesin Williams's English (331–708) under the same titles: each piece is found by the scan line of its title in both halves (`PIECES`), so they pair piece by piece.
- Footnotes: per printed page, a block opening with a note mark (*, 1, f, i) and all below it go; a note cut off at the page foot goes on at the foot of the next page (its first block in small letters, or after a double blank line). Section first pages have no running head, so pages are also parted at piece titles. Short-line blocks that open with capitals are verse.
- Rhys Goch's songs, the Crowned Babe and some saints' poems have only a short English summary in the book; footnotes and Taliesin's notes are left out.

### Manuscript page images (18 November 2026)
- NLW: search archives.library.wales for the quoted shelfmark ("Peniarth MS 134"); the record's hdl.handle.net/10107/<pid> is the IIIF id. Manifest: https://damsssl.llgc.org.uk/iiif/2.0/<pid>/manifest.json; canvas labels are folios/pages; image = <service>/full/!2000,2000/0/default.jpg (NLW serves about 1200 px). Licence is in the manifest (mostly Public Domain Mark; some say non-commercial use only).
- Find folios in Gwenogvryn Evans, *Report on Manuscripts in the Welsh Language* (archive.org text). Old folio numbers can differ from the viewer's (Elis Gruffydd's chronicle: pencil numbers are 5 higher).
- Digital Bodleian, BL (bl.digirati.io) and Parker (purl.stanford.edu) manifests work the same way. Always look at the image to confirm the text. Results: `_research/msimages/index.json`.
- On the site: web-sized copies in `src/static/manuscripts/<id>-N.webp`, details in `src/ms_images.json`; `src/ms_images.py` adds a "The manuscript" section to the text page (not `src/manuscripts.py`, which is the manuscripts section).

### Wales at War: a draft "topic hub" built as a long read (19 November 2026)
- Ifan's AI blueprint asked for a hub at /en/topics/second-world-war; topic guides here are gathered automatically (`src/ref_topics.py`), so the hub is a long read (`src/ww2.py`, `ww2_en.py`, `ww2_cy.py`, two stories in one file, corrections at the top) and the War topic links it (`reads=` plus one intro line).
- Facts from bbc.co.uk, coflein, swansea.gov.uk, llandaffcathedral.org.uk can't be fetched from the cloud, but WebSearch with `allowed_domains` reads them; figures found only on Wikipedia-type pages were left out.
- A story id in `RELATED` must be a real long read (there is no "modern" story).

### Lost letters: sources the cloud can't reach, without staging (19 November 2026)
- Long read `src/letters.py` (+ `_en`, `_cy`), sources listed at the top. library.wales now sits behind a bot check: the PC session opened the pages in its in-app browser and saved the text.
- When `device_stage_files` is blocked, the PC session puts the `.txt` files on the thread's `claude/` branch from a temporary `git worktree` (never touching the main checkout), and the cloud fetches the branch; delete the `_research/` folder before merging.
- Old Welsh letters can be typed in Unicode: Ỻ ỻ (Middle Welsh ll), Ỽ ỽ (Middle Welsh v), đ.

### Checking Ifan's drafts: the drovers (19 November 2026)
- Ifan's pasted drafts become pages in the site's own format (STORY dicts, `|| ` facts, `## `, `!! `), never the draft's URLs; one fact list per draft, checked one by one, and the wrong ones listed in the module's header note (`src/drovers.py`).
- Archwilio records open directly: `https://www.archwilio.org.uk/arch/query/page.php?dbname=cpat&tbname=core&watprn=CPAT140752`. Historic England and Archives Hub refuse the cloud: read them through the PC's in-app browser.
- Old statutes and books: Dalton's Country Justice (Archives of Maryland reprint), Walter Davies 1810 and Pennant on archive.org; London Gazette pages for 19th-century orders.
- Several long reads in one module: `STORIES` list, `REFS` per id, `TOPS` for the top pictures (pictures.py loops over them).

### Black Ox Bank: journals without text, and research files pushed from the PC (19 November 2026)
- Welsh Journals pages with no text layer: the PC reads the page images through the National Library's IIIF service (`iiif.llyfrgell.cymru/manifests/2.0/<issue id>/manifest.json`, then `iiif.llyfrgell.cymru/iiif/<image id>/full/1500,/0/default.jpg`). Archives Hub, the British Museum and the Wayback Machine block scripts on the PC but open in its in-app browser.
- When this thread can't stage PC files, the PC pushes them from a throwaway clone in `_work\` to `_research/<job>/` on the `claude/` branch (main copy untouched); remove before merging. Long read `src/blackox.py`; person page `person_long_industrial_l.py`.
### Two pasted drafts made one long read, with a before-and-after map: the Laws in Wales Acts (19 November 2026)
- Ifan sent two drafts on one subject (the Tudor Acts; Cyfraith Hywel to the Acts): one long read (`src/lawsacts.py`, `_en`, `_cy`, corrections at the top), its lead-in kept short and linked to `laws.html` and `story-hywel.html` instead of repeating them.
- A map in a long read without build.py helpers: `lawsacts.maps(bi, e)` draws SVG from `src/geo/la.json` + `shires.json` (council areas grouped like `src/kingdoms.py`), hooked at `!! maps` in `story_page()`, its CSS added with `style += LWA.CSS`. Weight label centroids by absolute ring area (some outlines run the other way).
- legislation.gov.uk, biography.wales and historyofparliamentonline.org don't resolve from the cloud: read them through WebSearch.

### Iron and tinplate: checking a draft's map pins and "places to visit" (19 November 2026)
- Same pattern as wool (`src/iron.py`, `iron_en.py`, `iron_cy.py`, corrections at the top; new pages in `person_long_industrial_k.py`, `place_long_industrial_f.py`, `event_long_industrial_g.py`).
- Check a draft's coordinates with WebSearch ("<site> latitude longitude"; Cadw listings give exact points): two of four pins were 0.5–1 km off. Check every "place to visit" is open now (Kidwelly museum closed in 2017).
- Story subjects in `src/related.py` must be keys of `SUBJECTS` (the build stops otherwise); Welsh URLs take mutations (`haearn-a-thunplat`).

### Wool and flannel: a pasted draft long read with its own pages (19 November 2026)
- Same pattern as the drowned valleys (`src/wool.py`, `wool_en.py`, `wool_cy.py`, corrections listed at the top). New person/place/event write-ups went in new files the loaders already look for: `person_long_industrial_j.py`, `place_long_industrial_e.py`, and `event_long_industrial_f.py` (added to `FILES` in `src/event_long.py`). Person files stop at suffix `_n`, place files at `_h`.
- `figs={...}` ("!! key" pictures) work on person pages only; place and event pages take just the page-top picture (`PAGE` in `src/pictures.py`).
- Commons answered 429 all afternoon: look in `src/photo_files.json` / `src/commons_credits.json` first, as many photos already have a local copy. A story `art=` must be a key of `MOTIF` in `src/art.py`.

### Drowned valleys: a draft long read, Commons pictures without downloads (18 November 2026)
- A draft from another AI tool goes in like Ifan's own long reads (`src/drowned.py`, `drowned_en.py`, `drowned_cy.py`), with every correction listed at the top of `drowned.py`; check the draft against pages the site already has (here Tryweryn, MAC, FWA) and link to them instead of repeating them.
- Commons downloads 429 from the cloud, but the Commons API search and imageinfo calls work if paced (retry after a few seconds). A page-top picture can be `"c:<Commons file>"` with an `EXTRA` credit in `src/pictures.py`: it shows from Commons until "Fetch photos" keeps a copy, and it also clears the "no picture of their own" stop for new places, people and events.
- A `GROW` person page (`person_grow_*.py`) can now carry `figs={...}` for `"!! key"` pictures, like `LONG` pages.

### Person pages that point to each other (18 November 2026)
To link person pages to one another (and to a long read) under the dates, add them to `SEE` / `SEE_STORY` in `src/constantine.py`; `see_links()` in build.py shows them. A second long read can have its own `SEE_STORY` (`src/treasures.py`); `see_links()` shows one line per long read.
The old Welsh texts can be read on the site itself when the cloud can't reach maryjones.us or sacred-texts: `src/library_texts/mabinogion.json` has the Welsh and Guest's English of every Mabinogion text (used to check Rhonabwy and Culhwch for the Thirteen Treasures).
When the cloud can't open a source site (archive.org, library.wales, newadvent, stgeorges-windsor.org were all blocked), WebSearch still reads them: search with `site:` and cite the page itself.

### Every page a three-minute read (18 November 2026)
- Ifan's rule: every content page at least 3 minutes, i.e. 551+ words a reader actually reads. `src/short_reads.py` counts them on the built English pages (the write-up only, not menus, captions or source cards) and the build prints a WARNING naming the short pages per section (`SHORT_READS=all` lists every one).
- People: add text in `src/person_more_3min*.py` (ADD[id], cite prefix p3-); person reading time (`person_long.minutes()`) now leaves out source markers, so the badge matches the check.
- The cloud cannot reach biography.wales or archive.org: use the research copies on branch `claude/project-thread-j63wma` (`git archive FETCH_HEAD _research | tar x`), `_research/need/` only (`_research/src/` is Wikipedia, never cite it).
- Towns: `src/town_more_3min*.py` ADD["town-<slug>"] appended to the rich story. Battles with no write-up: whole LONG entries in `src/battle_long_3min_<a..m>.py` (same format as `battle_long_chron3.py`). For sources the cloud can't reach, a PC Remote Control round can web-search and push text copies to `_research/<job>/` on the branch; never commit them to main.
- Helper files still being written can break a build: build in a `git worktree` of HEAD with only the finished files copied in.

### Reading blocked sources in full through the PC (18 November 2026)
For a long read whose sources the cloud can't reach (museum.wales, Hansard, biography.wales, library.wales, Spectator Archive), start one Remote Control session on the PC with the list of URLs: it saves each page as `NN.html` + `NN.txt` in `_work\<job>\` and an `index.txt`. Stop the session, then `device_stage_files` the `.txt` files into the cloud and read them. One round for the whole job. Used for the Rebecca Riots long read (`src/rebecca.py`).

### Finding a proper source for a famous fact (18 November 2026)
When a fact has no proper source, list `slug | fact` lines in a file on the branch and start one Remote Control session on the PC: it web-searches one proper page per fact (never Wikipedia, britishlistedbuildings or genealogy sites), saves each as text with `URL:` on the first line, and pushes. Then cite only what each page really says. 77 of 84 found for the Wikipedia swap (PR #654).

### Finding battles the list is missing, from the Brut (18 November 2026)
- Dump the English of `src/library_texts/brut-tywysogion.json` year by year, grep each year for battle, fought, besieg, castle taken/burned, and check every hit against the ids, names and stories in `src/ref_battles.py`. Before 1100 the list was already complete; the gaps are castle fights from 1144 on.
- New battles go in as `R(...)` lines in `src/ref_battles.py` (block "Battles found by reading Brut y Tywysogion") and write-ups in `src/battle_long_chron<N>.py` (added to `FILES`). Use the true year with the Brut's year beside it ("1146 (1145 in the Brut)": its years run one behind in the 1140s–1160s).
- With archive.org and biography.wales blocked, cite the Brut by its library chapter (`brut()` in `battle_long_chron1.py`, quotes read in the JSON) and reuse the DWB cite keys already in `src/cites.py`; leave out any place fact no source in hand gives.

### A year-by-year table and a pin map in a long read: the Eisteddfod (18 November 2026)
- `src/eisteddfod.py` keeps `YEARS` (year, as the source lists it EN/CY, place key) and `PLACES` (key: names, lat/lon, town page id); `figs()` builds the pin map (`pin_map`, one pin a place with its years; lat None = listed, no pin) and a decade-by-decade table, hooked in `story_page()` at `!! map` / `!! table`.
- Town page ids and map positions: `refpages.town_rows()` (set `g["SRC"]` and `g["CS"]=castles` to call it outside the build); every town has a `town-<slug>.html`.
- Reuse the cite keys of the site's event pages on the same subject (dump `LONG[...]`/`ADD[...]` of `event_long_*`/`event_more_*`), and read new sources through the PC in one Remote Control round (eisteddfod.wales and museum.wales are blocked in the cloud).

### A page for every Welsh saint (18 November 2026)
- Work queue: `notes/saints-master.md` (every Lives of the British Saints headword with Welsh churches, its vol:line in the OCR text, status). OCR of all four volumes and Rees: `/mnt/project-files/work/saints-research/` (fetched on the PC: archive.org `livesofbritishsa0Nbariuoft`); brief for helpers there too (`BRIEF.md`).
- Each batch is `src/saintpages_<n><x>.py` (PEOPLE, LONG, CITES, REGION, LL) plus `src/saintpages_<n>z.py` (PICS: a church or well from Commons, shown as `c:`). `src/saintpages.py` loads them into people2, person_long, pictures and the saints' region lists (linking any saint already listed there).
- Commons search is 429 from the cloud: one Remote Control round per batch runs `_work\saints\pics.py` on the PC (Commons API, list of `id | search`), then stage `pics<n>.json` and pick by eye.
- Coordinates only from `wales-places.json` (GeoNames 500+, read from the geonamescache wheel) or `LL`; a llan with no coordinate is named in the text only.

### English-only books in the library (18 November 2026)
- A book written in English carries `englishOnly=True` (like `welshOnly`): one column, "in English" on its buttons and titles, the English part name first; `labEn` names the author, `aboutBookLab` the "About" button. Chapters have only `"english"`.
- `tools/library/make_english_books.py <books dir> <iolo vol1 djvu> <vol2 djvu>` rebuilds British Goblins (Sikes 1880), Celtic Folklore (Rhys 1901, both Gutenberg), Anwyl's Prolegomena (Cymmrodorion 1904) and Iolo's Poems, Lyric and Pastoral (1794). Parts of 7–12k words: `SIKES` names the groups; Rhys's long chapters are cut at his numbered sections (`cut_long`).
- Long s (1794): `Mender` turns f into s only to a word the library's clean English uses (with prefixes/suffixes, and neighbouring words to choose); f before h/p/c/k/m/n/w/q is always s. Iolo's poems are found by the numbered contents entries (`TITLE_ALIAS` where the page title differs); footnotes (`* CYRIC.]`) and their run-on (by the catchword) go after the poem.
- Words unkind to the Welsh or a Welsh figure are cut by `CUTS` (first and last words), leaving "…".

### Clean early printed books from EEBO-TCP (18 November 2026)
- The Text Creation Partnership's hand-typed TEI XML (`raw.githubusercontent.com/textcreationpartnership/<id>/master/<id>.xml`, free of rights) needs no mending: `tools/library/make_tcp_histories.py <A17946.xml> <A33602.xml>` rebuilds The Historie of Cambria (Powel 1584) and Wynne's History of Wales (1697).
- Walk `<div>`s: `<head>` → "## ", `<p>`/`<item>`/`<l>`; drop `<note>`, `<pb>`, `<figure>`; `<g ref="char:EOLhyphen">` → "", long s → s; `<gap>` → "…". Powel's prince headings sit in `<head><figure><head>`. Wynne's margin years (`<label>`) become "[A.D. 1124]".
- `PARTS_*` group the princes by hand into 7–12k-word parts; `(unit, from, to)` takes a share of a long reign, cut at a heading near that point. `CUTS` (None = whole paragraph) must all match (the script asserts it).
- `sibling="<book id>"` in BOOKS gives a book page an "Also in the library" button to a companion book.

### Iolo's Barddas, Cyfrinach y Beirdd and Dagrau yr Awen (18 November 2026)
- `tools/library/make_iolo_books.py <research books dir>` rebuilds `barddas.json`, `cyfrinach-beirdd.json`, `dagrau-yr-awen.json`. Barddas English: the sacred-texts typed copy (archive.org `barddas-two-volumes-in-one`), English only: drop "Footnotes" to the next capital heading and "p.16 p.17"; its q is read as g ("guestion"): put back by the library's English vocabulary and a stem list.
- Barddas vol. II Welsh: scan `barddasoracolle00willgoog`; each block sorted Welsh/English by its small words (`lang`), parts cut at the same heading or triad number (`CY_START`). Vol. I Welsh is still wanted: fetch a scan of vol. I (1862) and pair it the same way.
- Cyfrinach (1829, Welsh only): one poor Google scan; stray accents dropped unless the library's Welsh has them, rules (`sure_1829`), `mend_rare`, then `en_spell.speller` with the library's Welsh words; headings mended by hand (`HEAD_CYF`). About 1 word in 7 is still unknown: a second scan would help.
- Dagrau yr Awen (1772) is too torn to mend by rule: kept by hand in `tools/library/dagrau_yr_awen_cy.txt`, with […] where words are lost.

### Enwogion Cymru: a dictionary from two scans (18 November 2026)
- `tools/library/make_enwogion.py <enwogioncymrubio00willuoft_djvu.txt> <enwogioncymruab00willgoog_djvu.txt>` rebuilds `enwogion-cymru.json` (35 parts, a letter or run of letters each, big letters cut at a name; ~2,000 "## Name" entries). Running heads (with or without the dash, "DAVIS. Ill") are dropped; an entry opens at a capital headword (blank line, or a line after a full stop) that does not run back in the alphabet.
- The two scans' entries are paired by headword and words (`same_entry`, then a search nearby for runs of JONES/EVANS); `vote` takes the other scan's reading where it has fewer bad tokens (unknown words, specks, stray figures), and lost lines from a torn margin. Then `scrub`, `table`, run-together words (`segment`), en_spell (lower case only, never names).
- Hostile sentences: `HOSTILE` only lists candidates (`--cands`); the ones read and left out are `CUT` (first words) or `REPL` (a phrase → …). `LINKS` maps site person pages to entries; `add_links` puts them in the part's `also` unless another book already gives the page a button (158 linked).

### Cymru Fu (1862) in the library (18 November 2026)
- `tools/library/make_cymrufu.py <cymrufuyncynwysh00foul_djvu.txt>` rebuilds `cymru-fu.json` (Welsh only, 20 parts, `PARTS` by first piece; Llewelyn cut in two). One scan: every capital line is a page head and dropped unless `HEADS` (scan line → title, piece or sub-heading) or `KEEP` names it; `LINE_FIX` for "Gan Glasynys." lines; `TABLE` for the Môn fines.
- Poems: a run of 3+ short lines (< 52) each opening with a capital. Mending: `sure()` (ẃ→ŵ, à→â, U/ü→ll, j→y, Eh→Rh, cli→ch, tli→th), then `Mender` (variants against the book's own counts and the library's Welsh, ext capped at 20 so medieval spellings don't win; `KEEPW` guards real 1862 words such as tynu, gweli, clud). About 4% of words are still slips.

### Two scans of one verse book: Barddoniaeth Dafydd ab Gwilym (1789) (18 November 2026)
- `tools/library/make_dafydd.py <barddoniaethdafy00dafy_djvu.txt> <bim_…_1789_djvu.txt>` rebuilds `barddoniaeth-dafydd-ab-gwilym.json` (7 parts, "## XII. Title", "## Ychwanegiad I. Title"). The 1789 scan (ECCO, ſ often read f, some pages twice) leads; the 1873 reprint only votes (it adds and reorders poems).
- Lines are paired by exact anchors, a fuzzy DP in the gaps, then a trigram search for out-of-order poems (`repair`); words vote (`Voter.choose`: f→s, lost drop capital, B's word if known). Poem count is checked against B's own numbers read in rising order; misread titles in `TITLES`.
- Then `tools/library/link_dafydd.py` adds a line under each poem: `@@modern N|url_en|url_cy` (from `dafydd_modern.tsv`, matched by first line with difflib on a spelling-folded skeleton, ≥0.75 plus a few by hand) or `@@notmodern`; `library._paras` draws them. The Swansea list came from the PC (cloud blocked).

### Welsh books from the hOCR letter boxes: Hanes Cenedl y Cymry (1861), Seren Foreu (1867) (18 November 2026)
- `tools/library/chocr_lines.py` reads an ABBYY `_chocr.html.gz` into lines (page, box, type size, text) and drops note marks printed high (a letter whose foot stands above the line's base), leaving a space where one was.
- `make_hanescenedl.py <…_chocr.html.gz>`: one "## " per darlith, long ones cut evenly (`pieces`), short ones joined; footnotes = a gap then a marked/leading-space line; `BookMender` adds tb→th, I→ll etc. to `CF.Mender`. `make_seren.py`: poem heads by roman number (`number()` mends misread numerals), black-letter titles from the index in `HEADS`, `HEADFIX`/`TEXTFIX` for heads and lines, stanza numbers dropped, two columns split at the widest x gap per page.
- Both keep a `CUTS` list (regex → … or None) asserted to match; `welshIn=` sets the "in its own Welsh" words on the read-in-full button.

### Transcribing a chapbook from page images (18 November 2026)
- When the OCR is useless (small 1700s chapbooks), read the archive.org page JPGs with the Read tool, one page at a time (1400 px is enough; crop a line with Pillow to tell long s from f by the crossbar). Make a contact sheet of thumbnails first to see where the book starts and ends in a bound volume.
- Keep the Welsh as printed in a hand file (`tools/library/tairsir_cy.txt`: "## " heads, blank line between stanzas, long s → s, margin Bible refs left out, catchwords/page heads/stanza numbers dropped) and my English in a twin file with the same lines; `tools/library/make_tairsir.py` checks they line up and cuts parts at named heads (`PARTS`). Book label `labEn=("My own English translation", ...)`.

### Sources and a picture through the PC when the cloud is blocked (18 November 2026)
- biography.wales, archive.org and Commons are blocked from the cloud. Start Remote Control on `D:\Website` with a short brief: save the pages as text and the Commons original into `_work\<job>\`, then stop it and stage the files with the folder tools.
- Turn the photo into site copies in the cloud with `pid()` and the two `thumbnail()` sizes from `tools/fetch_photos.py`, and add its line to `src/photo_files.json`. Example: Llywelyn Siôn (Laleston church).
- Faster (19 Nov 2026, Thirteen Treasures): write the fetch script in the cloud, put it in `_work\<job>\` with `device_commit_files`, and have Remote Control just run it (texts, archive.org `_djvu.txt` hits, Commons `generator=search` + `imageinfo` thumbs). If the folder tools are refused, Remote Control pushes the files to a throwaway `claude/<job>-assets` branch under `_research/`; read it with `git archive`, never merge it. NLW IIIF manifests answer 403 to scripts from the PC.

### English books read from the page layout (hOCR) (18 November 2026)
- `tools/library/make_english2.py <fulltext dir>` rebuilds cymry-of-76, church-of-the-cymry, ecclesiastical-antiquities and gomer from each scan's `_chocr.html.gz` (ABBYY or Tesseract), not the flat `_djvu.txt`: every line has a type size and position, so page heads (page number, or small caps line), footnotes (the bottom run of smaller lines below a gap) and verse (indented, smaller) are dropped or kept by layout. Body size is set per book in `BOOKS`.
- Chapters: `CH_*` tables (page, opening words → title EN/CY), `HEADS` the book's own "Chapter I." titles; parts of 7k–12k words. Mending: `Mender` (run-together words, en_spell on lower case only, vocab = the other library English books, so runs are the same); `FIX`, `LIE`, `CUTS` (first … last words, or ¶) are all asserted to still match. The script re-runs itself with PYTHONHASHSEED=0 so the speller's ties never change between runs.

### Giles's Documents (Latin), Giles's History and Betham in the library (18 November 2026)
- `tools/library/make_giles_betham.py <fulltext dir>` reuses make_english2 for three books, two scans voting: `giles-ancient-britons` and `gael-and-cymbri` (englishOnly; a word both scans read alike is never "mended", which keeps Betham's Gaelic), and `giles-documents`, the first `latinOnly=True` book (one column, `lang="la"` per part, "in Latin" buttons and titles in `src/library.py`).
- Latin: `latin()` puts back the æ the scans lost (Britanniz → Britanniæ, que → quæ); a Greek paragraph under 3 in 4 clean Greek words becomes "[Greek text: see the scan]"; the 118 extracts are numbered in sequence where the scan misreads the numeral.
- Giles's "Celt" sentences about the Britons and the west are cut (`# celt` in `CUTS`); Betham keeps every "Celt" (he argues the Welsh are not Celts).

### A long read where each picture has its markings table: coins (18 November 2026)
- `src/coins.py` (+ `_en`/`_cy`): after each `!! picture`, `|| Front | …`, `|| Back | …` rows read the coin, so no build hook is needed.
- Coin photos: Commons PAS uploads (`FindID` in the name; search `intitle:FindID` + county). Credit the recorder, never the "Celtic Coin Index" name in the page's own words.
- Give a legend only where the record or source gives it; otherwise describe the design.
- Brut chips: `battle_long_chron1.brut(chapter, years, en, cy)`.

## Index of the archive (`notes/skills-archive.md`)

Line numbers are fixed: the archive does not change except for entries added at its end.

**Publishing and hosting**

- GitHub Pages via GitHub Actions: lines 8–13
- Emails from GitHub: only real problems (17 November 2026): lines 14–25
- Cloudflare Pages (16 November 2026): lines 26–34
- Publishing without GitHub Actions (18 November 2026): lines 35–47
- Moving to a new repository: lines 48–51
- Custom domain (historyofwales.cymru at 123-reg): lines 52–61
- Keep Actions runs low (18 November 2026): lines 62–70
- Email address (hello@historyofwales.cymru, November 2026): lines 71–81
- Google Search Console: lines 82–86
- Showing up in Google and Bing (November 2026): lines 87–102
- Checking page-not-found errors (17 November 2026): lines 103–109
- Old addresses forward to the new ones (17 November 2026): lines 110–116
- Visitor statistics (GoatCounter): lines 117–122
- Keeping the PC copy updated and tidy: lines 123–132

**Building the site**

- Static site, no framework: lines 133–136
- Bilingual pages (English / Cymraeg): lines 137–141
- Page addresses (16 November 2026): lines 142–148
- Every page easy to find (16 November 2026): lines 149–157
- Photos from Wikimedia Commons: lines 158–162
- Gallery pictures from Wikimedia Commons (November 2026): lines 163–171
- Shared files keep pages small (November 2026): lines 172–180
- A shorter front page on phones (November 2026): lines 181–185
- Collectable cards and sets (November 2026): lines 186–191
- No Wikipedia sources (17 November 2026): lines 192–198
- Sources and further reading: better sources than Wikipedia (November 2026): lines 199–204
- Today's picture to share (November 2026): lines 205–209
- Real Welsh voices from Lingua Libre (November 2026): lines 210–215
- A Welsh voice for every play button (November 2026): lines 216–221
- A fuller timeline (November 2026): lines 222–227
- Wales in 10 minutes (November 2026): lines 228–236
- The page for addresses that do not exist (November 2026): lines 237–239
- Install invitation and the journey hint (November 2026): lines 240–244
- What's new, the news feed and the weekly email (November 2026): lines 245–264
- Share pictures and the Share button (November 2026): lines 265–274
- Photos kept on the site (November 2026): lines 275–278
- Search: lines 279–286
- The reference pages: Look it up, the A–Z and quick answers (November 2026): lines 287–303
- Offline support: lines 304–311

**Design and polish**

- Stopping things jumping on load (layout shift): lines 312–315
- Word spacing in display fonts: lines 316–318
- Sticky bars under the top bar: lines 319–322
- Letter animations: lines 323–325
- Checking quality: lines 326–335

**The redesign (November 2026)**

- Illustrations drawn in code: lines 336–340
- New kinds of content: lines 341–345
- One menu and footer for every page: lines 346–349
- Fade-in on scroll, safely: lines 350–354
- Page-to-page transitions: lines 355–357
- Hover accordion (the ages): lines 358–361
- Games and "Your journey": lines 362–367
- Checking a big change: lines 368–371
- The changing map and adding places (November 2026): lines 372–381
- The proud voice, and adding a long read (November 2026): lines 382–391
- Pull quotes, fact tables and "read the full story" links (November 2026): lines 392–400
- A long read in its own file, a new picture, and a sweep for banned words (November 2026): lines 401–409
- A long person page with headings, and a map of places (November 2026): lines 410–420
- Kings and princes pages (November 2026): lines 421–429
- Royal family trees (November 2026): lines 430–438
- Welsh word of the day and Learn Welsh page (November 2026): lines 439–445
- Saints of Wales pages (November 2026): lines 446–452
- Adding a legend, and the sections of the Legends page (November 2026): lines 453–460
- More famous people and Welsh world firsts (November 2026): lines 461–468
- The notes in the top folder (November 2026): lines 469–472
- On this day in Welsh history (November 2026): lines 473–487
- The copyright notice and the licence (CC BY-NC 4.0): lines 488–495
- Welsh literature, the great books and the Triads (November 2026): lines 496–506
- The castles map (November 2026): lines 507–519

**The opening screen (November 2026)**

- How the opening screen is layered: lines 520–524
- Lining up the top of the home page on one edge (17 November 2026): lines 525–530
- A sky that follows the real time of day (November 2026): lines 531–540
- The site name above "Cymru" on the home page (November 2026): lines 541–544
- The lifelike dragon in the sky: lines 545–555
- The 3D mountains and castle: lines 556–575
- The site's own dragon (tools/dragon, November 2026): lines 576–586
- Dragon pictures for the legend pages: lines 587–593
- Keeping the front page light (November 2026): lines 594–604
- The scrolling words band: pictures in the letters, two rows (14 November 2026): lines 605–615

**More pages and techniques (November 2026)**

- Photographs for the legend pictures: lines 616–622
- Looking up Commons pictures from GitHub (November 2026): lines 623–630
- The Laws of Hywel Dda page (November 2026): lines 631–636
- A site-wide title sweep (November 2026): lines 637–645
- Taking a word off the whole site (November 2026): lines 646–653
- Where a new long read shows up (November 2026): lines 654–661
- A family of long reads in one file (November 2026): lines 662–669
- Buttons at the end of a long read: lines 670–675
- Checking quotations from old books when the usual sites are blocked (November 2026): lines 676–681
- Newest first on listing pages (November 2026): lines 682–689
- Reference lists on long reads (November 2026): lines 690–699
- A home page that shows the main things, and content that shows without JavaScript (November 2026): lines 700–710
- Author lines, "Last updated" dates and the About page (November 2026): lines 711–720
- A page for every timeline event (November 2026): lines 721–726
- Welsh pages with their own address (November 2026): lines 727–739
- Teacher packs (November 2026): lines 740–744
- Stories where you choose (November 2026): lines 745–750
- Llys Rhosyr in 3D (November 2026, rebuilt 14 November): lines 751–765
- More courts in 3D: Sycharth and the rest (November 2026): lines 766–818
- Checking the Welsh with Cysill (November 2026): lines 819–835
- Checking the English with LanguageTool (November 2026): lines 836–843
- Adding people in batches, and checking quotations when a source site is blocked (November 2026): lines 844–849
- A circle of linked people pages: Arthur's circle (November 2026): lines 850–857
- Books from one publisher, checked when their site is blocked: Y Lolfa (November 2026): lines 858–864
- Helping a first-time visitor choose where to begin (November 2026): lines 865–871
- A real picture on every page (November 2026): lines 872–879
- Sources beside the claims (November 2026): lines 880–889
- Place pages people can visit: the Visiting box (November 2026): lines 890–899
- A photograph inside a long read (November 2026): lines 900–907
- Full-length pages for the kings and princes, with sources beside the claims (November 2026): lines 908–912
- Pictures inside a long read, and a Commons photo for the top of the page (November 2026): lines 913–917
- A slider that is easy to drag, with a mouse or a finger (November 2026): lines 918–923
- Themed trails (November 2026): lines 924–933
- The Mabinogi tale guides (November 2026): lines 934–941
- Whole cards are links (November 2026): lines 942–951
- A picture on every card (November 2026): lines 952–958
- Picture backgrounds for plain panels (November 2026): lines 959–966
- A set of linked writers' pages, and checking an old book when its site is blocked (November 2026): lines 967–973
- A page for every old book, from the cards that already exist (November 2026): lines 974–980
- The home page On this day panel, Daily challenge card and game cards (November 2026): lines 981–990
- Touch targets and a shorter phone home page (November 2026): lines 991–1001
- A link for every book in the reading lists (November 2026): lines 1002–1007
- Speed, accessibility and privacy round (13 November 2026): lines 1008–1019
- Fixing the audit's broken bits: Welsh home page, dead links, titles (November 2026): lines 1020–1028
- The medieval manuscripts of Wales (November 2026): lines 1029–1036
- Books from Ifan's shelves and Buy links (November 2026): lines 1037–1045
- A long read on a place that already has a page: Epynt (November 2026): lines 1046–1052
- A map beyond Wales, and replacing a long read at the same address (November 2026): lines 1053–1059
- A map beyond Wales, and the Men of the North (November 2026): lines 1060–1067
- Adding or splitting an age (November 2026): lines 1068–1076
- A chart card that opens a long read, and the chart inside the long read (November 2026): lines 1077–1083
- The place-name decoder (November 2026): lines 1084–1089
- What the name means, on every page (16 November 2026): lines 1090–1095
- No repeated wording (13 November 2026): lines 1096–1102
- Reading the classical writers, and a long read on an age page (13 November 2026): lines 1103–1109
- A home page that changes every day (14 November 2026): lines 1110–1114
- A map that works on phones: find first, swipe the ages, tap near a pin (14 November 2026): lines 1115–1121
- Evidence labels: how we know (14 November 2026): lines 1122–1130
- Contents, section links and related reading on long reads (14 November 2026): lines 1131–1137
- Finding your way on the timeline and the long reads (14 November 2026): lines 1138–1145
- A history page for every town (14 November 2026): lines 1146–1155
- Plan a day out: a route planner with no map service (14 November 2026): lines 1156–1166
- Then and now sliders (14 November 2026): lines 1167–1174
- Stylesheet braces are checked at build time: lines 1175–1177
- Mountains close behind the castle: lines 1178–1180
- The weekly quiz and its leaderboard (14 November 2026): lines 1181–1189
- A guide page with its own module, and a finder that filters by year (14 November 2026): lines 1190–1196
- Fuller event pages (14 November 2026): lines 1197–1205
- Fuller person pages (15 November 2026): lines 1206–1213
- Reading up on GitHub (15 November 2026): lines 1214–1218
- Long reads and pages read aloud (14 and 15 November 2026): lines 1219–1234
- Ogham drawn as SVG, and a "write your name in ogham" box (15 November 2026): lines 1235–1237
- Straight lines measured on the map, drawn on old OS maps (16 November 2026): lines 1238–1244
- A town map in a long read, and pictures on person pages (16 November 2026): lines 1245–1251
- The site audit fixes (16 November 2026): lines 1252–1268
- The second site audit: a lighter home page, steadier reading, a release check (16 November 2026): lines 1269–1277
- The release check (16 November 2026): lines 1278–1286
- Sharp pictures (16 November 2026): lines 1287–1294
- The old Welsh texts: one list of them all, and a page for each one that had none (16 November 2026): lines 1295–1303
- Poems and cynghanedd on the page (16 November 2026): lines 1304–1310
- Search you can't miss (17 November 2026): lines 1311–1317
- Stepping through time: earlier and later events, who lived at the same time (17 November 2026): lines 1318–1322
- Silver in the hills: a long read written by Ifan (17 November 2026): lines 1323–1328
- The Copper Kingdom: a second long read written by Ifan (17 November 2026): lines 1329–1335
- Copyright check and picture credits on every page (17 November 2026): lines 1336–1342
- Joining places up, and Welsh dates (17 November 2026): lines 1343–1348
- A page for every battle (17 November 2026): lines 1349–1359
- Browse everything, A to Z (17 November 2026): lines 1360–1367
- Phones: a bar along the bottom and a shorter Menu (17 November 2026): lines 1368–1373 (since 19 Nov every Menu group starts open on phones too; the `mg-keep` folding was removed)
- A smarter page not found (17 November 2026): lines 1374–1380
- The third site audit: On this day, in-page links, a lighter dragon and books page (17 November 2026): lines 1381–1389
- The library: the old books in full, Welsh beside English (17 November 2026): lines 1390–1405
- Historic buildings: the Welsh longhouse (17 November 2026): lines 1406–1411
- Historic buildings: the section and its guide (batch 2, 17 November 2026): lines 1412–1420
- Checking the history against the sources (18 November 2026): lines 1421–1426

**Working together**

- How Ifan works, hero and logo spacing, hero words, short opening screen on computers: lines 1427–1434

### Every early inscribed stone: CISP mirror and stone-by-stone photos (18 November 2026)
- UCL's CISP pages now answer 404; a full copy is at `linkedopenogham.github.io/cisp-recovery/cisp/database/stone/<id>.html` (id = cisp_id lower case, "/" → "_"). Blocked from the cloud: read it on the PC by Remote Control.
- The gallery (`src/inscribed.py`, `story-inscribed.html`) reads `src/inscribed_stones.tsv` (one line a stone: reading, date, where now, Commons file). Add a photo by filling the Commons columns; only a file whose title, description or category names that stone.
- Getting a long table off the PC when the folder tools are blocked: have the Remote Control session send it back as message text in chunks under 40,000 characters, then check the line count per group.
- More photos (19 Nov 2026): the PC ran a per-stone Commons search, then a walk of the Welsh stone categories (Penmachno has its own, "Carved stones of Penmachno"); the results came back by a Remote Control push of JSON + 300 px thumbs to the branch under `_research/` (deleted before merge). Match by the words legible on the stone or a church label in the photo.

### Videos page and listing YouTube channels (18 November 2026)
- `videos.html` (/en/videos, /cy/videos) lists films from YouTube channels Ifan chose, from `src/videos.json` (`videos_page()` in `build.py`, blurbs in `VIDEO_BLURBS`). Links only, nothing embedded; stills from `i.ytimg.com`, lazy.
- YouTube is blocked from the cloud. The PC lists a channel with `yt-dlp --flat-playlist -J <channel>/videos` (yt-dlp installed with pip --user); RSS `feeds/videos.xml?channel_id=` gives exact dates for the newest 15.
- Keep only films on Welsh/British history for channels that cover other things (title keyword filter); newest first, 12 as pictures, the rest in a list, with a search box.


### Checking old poems quoted in Barddas (18 November 2026)
- sacred-texts.com is blocked for the cloud and Cloudflare-blocks PowerShell on the PC: in the Remote Control session, read it in the in-app browser. Barddas now lives at sacred-texts.com/book/the-barddas-of-iolo-morganwg-vol-i/...
- To check a Dafydd ap Gwilym line, download all 171 poems from dafyddapgwilym.net and grep (allow for modern spelling); quote Swansea's own translation, not Barddas's. GPC (geiriadur.ac.uk) gives dated first uses of a word. Used for `src/coelbren.py`.

### Technical audit fixes (19 November 2026)
- `<meta charset>` is moved first in `<head>` by `routes.charset_first()` (must be in the first 1,024 bytes). Welsh pages use `manifest-cy.webmanifest`; sw.js keeps "/" and "/cy/" for offline (raise `PAGES` when the precache changes).
- `seo.tidy_title()` cuts any title over 65 characters at a break, else at a word with "…". The timeline lists every event in its HTML (`_tl_ssr()` in build.py); app.js replaces it.
- Every English year label reads "AD 560", "AD 1282" (`year_label`, app.js `yearLabel` and the year dial, quiz options in `weeklyquiz.py`, age spans at the end of `src/data.py`); Welsh: "560 OC", plain "1282". Top bar: "Learn Welsh" / "Dysgu Cymraeg".
- Security headers in `src/static/_headers` (HSTS without includeSubDomains, frame-ancestors 'self', Permissions-Policy with geolocation=(self) for the "near me" buttons). Page-top photos get their caption as alt text (`pictures._alt`).

### A person's own book as the source (19 November 2026)
- When the cloud can't reach biography.wales or other sites, a person's own words may already be on the site: grep `src/library_texts/<book>.json` (e.g. `iolo-poems-1794.json`, the preface with Iolo's life story) and cite the book with `src()` and its archive.org scan. Used to bring Iolo Morganwg's page to 6 minutes (`src/person_grow_revival.py`, cite prefix `p5-`).
