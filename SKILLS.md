# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 40 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours from 00:15 UK when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
- `deploy.yml` no longer runs on push: daily, and by hand.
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

### Photo-real courts in Blender (18 November 2026)
- Each court stop also has a 360° picture rendered in Blender Cycles (`src/static/court/pano/<id>-<stop>.webp`); the court page shows "See it as in real life (360°)" once every stop has one. Scripts in `tools/blender/`.
- Export: bundle `tools/blender/glb.src.js` (court path swapped in) to `_site/court-<id>.js`, then `node tools/blender/export_court.js <page url> <out> <stops>` writes `<out>.glb` + `.cams.json`; `python3 tools/blender/fix_glb.py` fixes NaN rotations. Put the normal bundle back after.
- Render: `python3 tools/blender/fetch_assets.py`, then `blender -b --python tools/blender/run_all.py -- <glb folder> <out> [ids]` (or bpy 5.3 from pip); `pano_to_still.py` cuts the stills out of the 360°. Long renders go on Ifan's PC.

### Whole poems on pages that had only a guide (18 November 2026)
- Ifan: every text page needs the guide, the whole original and an English translation. Put the original in `src/poems_full/<id>.cy` and the English in `<id>.en` (one line per line, a blank line between verses), then add a line to `WORKS` in `src/welshtexts_full.py`. The text goes at the end of the page, under "The whole poem". `mine=True` marks English that is my own, used where nothing was printed before 1925.
- When both files have the same number of verses, `poembox.full()` sets each verse beside its English. Scans are fetched on Ifan's Mini-PC through Remote Control while Actions is off. `tools/poems/clean_skene.py` gives a rough clean of Skene's OCR.
- Poets of the Princes pages: put my English in `src/poems_en/<id>.en`, exactly one line per Welsh line, blank lines between groups; `welshtexts.py` rebuilds the `gg-<id>` box and marks it "English translation my own". Latin works set `"lang": "la"` in the `.json`.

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

### Manuscript page images (18 November 2026)
- NLW: search archives.library.wales for the quoted shelfmark ("Peniarth MS 134"); the record's hdl.handle.net/10107/<pid> is the IIIF id. Manifest: https://damsssl.llgc.org.uk/iiif/2.0/<pid>/manifest.json; canvas labels are folios/pages; image = <service>/full/!2000,2000/0/default.jpg (NLW serves about 1200 px). Licence is in the manifest (mostly Public Domain Mark; some say non-commercial use only).
- Find folios in Gwenogvryn Evans, *Report on Manuscripts in the Welsh Language* (archive.org text). Old folio numbers can differ from the viewer's (Elis Gruffydd's chronicle: pencil numbers are 5 higher).
- Digital Bodleian, BL (bl.digirati.io) and Parker (purl.stanford.edu) manifests work the same way. Always look at the image to confirm the text. Results: `_research/msimages/index.json`.
- On the site: web-sized copies in `src/static/manuscripts/<id>-N.webp`, details in `src/ms_images.json`; `src/ms_images.py` adds a "The manuscript" section to the text page (not `src/manuscripts.py`, which is the manuscripts section).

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
- Phones: a bar along the bottom and a shorter Menu (17 November 2026): lines 1368–1373
- A smarter page not found (17 November 2026): lines 1374–1380
- The third site audit: On this day, in-page links, a lighter dragon and books page (17 November 2026): lines 1381–1389
- The library: the old books in full, Welsh beside English (17 November 2026): lines 1390–1405
- Historic buildings: the Welsh longhouse (17 November 2026): lines 1406–1411
- Historic buildings: the section and its guide (batch 2, 17 November 2026): lines 1412–1420
- Checking the history against the sources (18 November 2026): lines 1421–1426

**Working together**

- How Ifan works, hero and logo spacing, hero words, short opening screen on computers: lines 1427–1434

### Videos page and listing YouTube channels (18 November 2026)
- `videos.html` (/en/videos, /cy/videos) lists films from YouTube channels Ifan chose, from `src/videos.json` (`videos_page()` in `build.py`, blurbs in `VIDEO_BLURBS`). Links only, nothing embedded; stills from `i.ytimg.com`, lazy.
- YouTube is blocked from the cloud. The PC lists a channel with `yt-dlp --flat-playlist -J <channel>/videos` (yt-dlp installed with pip --user); RSS `feeds/videos.xml?channel_id=` gives exact dates for the newest 15.
- Keep only films on Welsh/British history for channels that cover other things (title keyword filter); newest first, 12 as pictures, the rest in a list, with a search box.

