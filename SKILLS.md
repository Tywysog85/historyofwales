# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 20 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours from 00:15 UK when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- **The weekly email is sent from the Mini-PC too** (20 Nov 2026): task "History of Wales weekly email", Mondays 07:00 UK, runs `_work\email\weekly-email.ps1` (pull, `CARDS=0` build, `tools/weekly_email.py` to Brevo list 3 from `hello@historyofwales.cymru`; log `email.log`). Key: Windows user env var `BREVO_API_KEY` (restricted key "Mini-PC weekly email": Email campaigns All, Contacts Read; expires 20 Nov 2027 or after 90 days unused). Sends only on a Monday, once (`last-sent.txt`). Test to one address: `powershell -File _work\email\weekly-email.ps1 -TestTo you@example.com`. PC must be on and logged in. Python code must avoid Linux-only `strftime` codes like `%-d`.
- **IndexNow (Bing etc.) runs from the PC publish** (20 Nov 2026): after each upload `publish.ps1` runs `tools/indexnow.py <site> --state _work\publish\indexnow-sent.json`, which sends only pages whose fingerprint changed since the last good send (lists of up to 10,000; no state file = every page). Delete that file to resend everything. Result is in `publish.log` ("IndexNow: ..."). Key file `<key>.txt` at the site root (`INDEXNOW_KEY` in `src/seo.py`).
- **Publish stuck on "git pull refused"** (23 Nov 2026): the build writes `src/quiz_weeks.json` and `src/added.json` on the PC, and when main changes the same file the pull stops and nothing goes live. `publish.ps1` and `weekly-email.ps1` now run `git checkout -- src/quiz_weeks.json src/added.json` before pulling (commit those files to main as usual). If the site looks stale, read `_work\publish\publish.log` first.
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
- `deploy.yml` no longer runs on push: daily, and by hand. Since 18 Nov 2026 it publishes to Cloudflare only (the GitHub Pages copy, kept two days while the .cymru nameserver change spread, is gone, with `CNAME` and `.nojekyll`); IndexNow runs in the build job, after the upload (or on its own on the daily run).
- DNS records are edited at Cloudflare (dash.cloudflare.com → historyofwales.cymru → DNS); 123-reg is only the registrar. One SPF line only: `v=spf1 include:spf.improvmx.com include:spf.brevo.com ~all`. Archive: "Email address", "Custom domain".
- Changes are made on a `claude/` branch and published by merging a pull request into `main` (go-live rule: merge finished work straight away, then tell Ifan).

## Jobs on the Mini-PC instead of Actions (20 November 2026)

Scripts in `_work\jobs\` on the PC (not in git; `register-tasks.ps1` makes the tasks, log `jobs.log`). Each works in its own clone `_work\jobs\clone`, never in the PC copy. Only emails Ifan (Brevo test-send, `tell-ifan.py`) on a real problem, at most once a day per problem.
- **Daily 09:30 live check** (`live-check.ps1`): publish uploaded in the last 26 h, every page of the last published commit opens live (`tools/live_check.py`), and on Mondays that the weekly email went. Silent when all is fine.
- **Mondays 10:00 link check** (`link-check.ps1`): `tools/check_links.py`, commits `notes/link-report.md` to `main` when the broken list changes (replaces the GitHub issue). **Monthly**: `fetch_sources.py` on the 1st, `sites_fetch.py` on the 2nd, committed to `main` (`monthly.ps1`; retries the next 2 days).
- **Pictures, licences, sources from the cloud: ask the PC.** Fill the job's input file as before (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), then push `tools/pc_jobs.json` to your `claude/` branch: `{"branch": "claude/your-branch", "id": "new-text-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`. Within ~20 min (PC on) the results are pushed to your branch with `tools/pc_jobs_done.json` (ok/FAILED per job); pull to see them. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. **Commons research: categories use up `max` first** (300 files), so the searches never run: put at most one or two small categories in a job, or a separate job for searches (five people, 23 Nov 2026).

## More picture sources when Commons has nothing (20 November 2026, Ifan agreed)

- **Geograph** (geograph.org.uk, CC BY-SA 2.0, credit the photographer): geograph.org.uk answers scripts with a Cloudflare challenge, so use its copies on Commons: a `research` search like `hastemplate:Geograph Harlech castle` (file names end `- geograph.org.uk - <id>.jpg`; author and licence come back as usual). Then use it like any Commons file.
- **Engravings from the library's old books** (pre-1900, public domain; credit "<book>, <year>"): `tools/book_pictures.py` (job `bookpics`). First ask for `"sheets": [{"ia": "<archive.org id>", "from": 0, "to": 59}]` (contact sheets, 20 pages each, labelled `n<leaf>`), look at them, then ask for `"cut": [{"ia", "page": <leaf>, "box": [left, top, right, bottom as 0-1 fractions], "name"}]`. `found.json` holds each cut's book, author, year and archive.org link. Turn a cut into site copies like a gallery picture.
- **Museum objects** (20 Nov 2026, Llyn Fawr): museum.wales is blocked from the cloud, but Amgueddfa Cymru gave many of its own object photos to Commons (CC BY-SA 4.0, file names `Amgueddfa Cymru - <what> - <number>.jpeg`). A `research` job on the site's Commons category (e.g. `Category:Llyn Fawr`) finds them; credit "Amgueddfa Cymru – Museum Wales". Remove `_research/` and `tools/pc_jobs*.json` before merging.

## Keep Actions runs low (18 November 2026)

GitHub switched Actions off for Ifan's account on 18 Nov 2026 after 2,300+ runs. Rules:

- Nothing runs on a push to a `claude/` branch. The release check runs only on pull requests to `main` (and by hand).
- **While Actions is off (since 18 Nov 2026) none of this runs: ask the PC instead** ("Jobs on the Mini-PC" above).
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

`D:\Website\historyofwales.cymru` is a real Git clone that updates itself daily at 6 PM UK (18:00) (scheduled task, `_work\daily\update-historyofwales.ps1`, log `_work\daily\daily.log`). Work folders on the PC go in `_work\` inside it (git-excluded) and are deleted when finished. Git work on the PC needs a Remote Control session. Git worktrees go in `_work\` too, never beside the clone; the tidy removes any leftover `D:\Website\_wt-*` worktree whose branch is merged and has no unsaved work (`git worktree remove <path>`, then `git worktree prune`). Archive: "Keeping the PC copy updated and tidy".

---

## New skills

Add new entries here (newest at the bottom, at most 6 lines each).

### Bringing long reads to ten minutes with helpers (23 November 2026)
- Measure with `short_reads.words` on the built page (it counts chip labels too, about 300–500 words over the bare text); aim for 2,300 built words and set `mins` = round(words/220). Old `mins` were set by hand and often wrong.
- Helpers in their own worktrees, grouped so no two edit one file; each merges the thread branch first (worktrees start on an old base). A module with no `CITES` needs one plus an import in `src/cites.py`, or put keys in a new `src/proper_<name>.py` (loaded automatically).
- Grep existing cite notes first: most claims already have a key. Rewrite in place so the read flows; fold add-on blocks (e.g. `event_more_*` ADD) into the main text.
- Revert `src/quiz_weeks.json` after a build. Only one build at a time (memory).

### Dictionary of Welsh Biography and Coflein texts from the PC (23 November 2026)
- biography.wales, coflein.gov.uk, cadw.gov.wales and archive.org can all be blocked from a cloud session (curl and WebFetch alike). Write the list of people and sites into `_research/request-<name>.md` on your branch, push, and start Remote Control on `D:\Website` asking it to clone the branch into `_work\<name>`, save each article as plain text (URL on line 1) in `_research/<name>/`, push, and delete the folder. 12 items took about 15 minutes.
- The Dictionary's search page doesn't answer scripts, but its A–Z browse pages do (the PC found article ids there). Each article has an English and a Welsh version: fetch both, and write the Welsh page from the Welsh one. Cite the article with `src()` and its own URL (`dwb()` needs a `source_links.json` entry).
- Daily lists: `notes/dwb-people-todo.md`, `notes/coflein-sites-todo.md` (castles there are left to the castles plan).

### The five-minute floor: one top-up file per helper (23 November 2026)
- `src/five_<batch>.py` holds `ADD["<kind>:<key>"] = dict(en, cy)` + `CITES`; `src/five.py` loads them all and each page type's loader appends them (kinds: person, event (English title), place, town (town-<slug>), battle (id), book, legend, realm (/kings/), saints (region), trail). Cites are registered by `_five()` in cites.py.
- One file per helper means helpers never touch the same file. Target 1,200 built words (`short_reads.words`); measure every page with it after one build.
### Checking every kind of page on phones (23 November 2026)
- Serve `_site` (`python3 -m http.server` inside it) and run a Playwright script at 320 and 360px over every top-level page plus one page from each folder, EN and CY (~150 pages, about a minute). Flag: page wider than the screen, elements past the right edge, any box with `overflow-x: auto` that is wider than itself (a sideways row), and buttons/links under 30px tall.
- Rule (Ifan): chip and card rows wrap down the page on phones, never one swiping row. Fixes live at the end of `src/v6.css` and `src/browse.css`; very long words break via `overflow-wrap`. Before/after pictures: screenshot the live site first, then the local build.
### Mending scan slips in library poems by asking other scans (23 November 2026)
- `tools/library/vote_slips.py <book> <welsh|english> <mode> <other scans' djvu.txt...>`: each word is found in the other scans of the SAME edition by its two neighbours each side; only that scan's reading of the same printed word can replace it (never new wording). `--dry --log x.tsv` first, read the log in context, put wrong votes in `HAND`.
- English: needs a word list (dwyl `words_alpha.txt`, fetched to scratch); long s (f) mended where only the s word is English; line-break hyphens joined. Welsh: two or more other scans must agree; Skene's special w (d, C, O, G, 6) and c/e swaps are left alone; `--nu` for books already made by voting.
- Other scans: archive.org advancedsearch by title (Google copies `...skengoog`, ECCO `bim_eighteenth-century_...`). Check a doubtful vote on the page picture: `BookReader/BookReaderImages.php?zip=...&file=..._NNNN.jp2&scale=2`, page found by `fulltext/inside.php?item_id=..&q=word`.
- Re-run it after any make_*.py rebuild of four-ancient-books, iolo-poems-1794 or barddoniaeth-dafydd-ab-gwilym.
### A chart page drawn from data already on the site (Who ruled Wales when?, 23 November 2026)
- `chart_page()` in `build.py` reads `src/royal.py` only (REALMS, MOST, PRINCES): no ruler is typed twice. Page `kings-chart.html` = /en/kings/chart.
- Bars: CSS only, `left`/`width` as % of AD 400 to 1420; an overlay box (`.rc-ov`) starts where the track starts, so a band (1055–1063) lines up on PC and phone.
- Centuries go down the page, kingdoms are cards in a grid (two a row on phones). Names link to a person page if one has that name, else the ruler's anchor on the kingdom page (`ruler_anchor`).
- Filter chips hide cards with `hidden`; `.chip` sets `display`, so add `.chip[hidden] { display: none }`.

### Poems from a modern (copyright) edition, with permission (23 November 2026)
- The Centre (CAWCS, Angharad Elias) agreed, 23 Nov 2026, that the site may give the Welsh text of the cywyddau Ifan asked about, if the Welsh editions' authorship is acknowledged.
- Whole poem = three files in `src/poems_full/` (see `src/welshtexts_full.py`); the `.json` `note` is an [en, cy] pair that names the edition, the editor and the Centre, and `where` names the text's source and the edition.
- Welsh fetched from cy.wikisource with `index.php?title=...&action=render` (the raw page only transcludes djvu pages), a few seconds apart: the API rate-limits fast (429).
- maryjones.us has no texts of the cywyddwyr; web.archive.org is blocked from the cloud.
### Filter buttons that visibly do something (timeline subjects, 23 November 2026)
- A filter whose results sit far below the buttons looks broken on a phone: after a tap, scroll to the first result (`goTo($("#events li"))` in `topicChips()`, `src/app.js`), and make other counts on screen (the age cards) follow the filter.
- Order: "All" first, then any special button, then A to Z in the page's language (`localeCompare(.., lang)`, skipping "The"/"Y"/"Yr"; in Welsh "Ch" sorts after "Cy"). One chosen at a time; tapping the chosen one again does nothing.
- Quick check without a 4-minute rebuild: `git diff src/app.js | patch _site/app.js`, then Playwright on `python3 -m http.server`.

### The mega menu and the new home opening (23 November 2026)
- Menu headings live in `NAV_GROUPS` (build.py): the twelve ages, then nine (Ifan 24 Nov 2026): Start Here, People, Topics, Stories and Legends, Places and Maps, In 3D and Pictures, Books and Sources, Language and Learning, Play; 5 to 8 links each. Overlaps share one link (library holds texts, documents links the sources, quiz links the weekly quiz); Books and authors periods live on its own page (a 4th item `"sub"` still sets a link in, smaller). Phones: headings start folded (site.js).
- Home ways in (`src/head.html`): two pill buttons, search box, three slim cards. The intro has no dark box, just a soft text-shadow.
- Phones: the words band (`.marquee`) and timeline age chips are grids two a row, never a sideways strip.
- The words band glides by a GPU transform on `.track` (app.js), never by scrollLeft: scrolling snaps to whole pixels and repaints the picture-painted words, which stuttered (Ifan, 23 Nov).
- Night grade: castle stone `color` cooled (0.8, 0.85, 1.0), crag and moor colours cooled, moonlight on the castle 2.3 at night, and a third finer rock grain (/115) on the mountain crags for crispness.
- Castle hill blended into the land: `RIDGE_A` and the long skirt in the crag part of `tools/land3d.src.js`; rebuild hero3d.js (`npx esbuild`, three 0.160), raise `hero3d.js?v=`, retake `hero-land-*.webp`.
- "Read next on this subject" on every subject page (Ifan, 23 Nov 2026): `read_next()` in `build.py`, called from `page()` for article, profile and place pages. Picks the 3 long reads sharing the most rare names with the page (+ any it links to), then the age card. Skip a page with `_RN_SKIP`; long reads keep their own list (`src/related.py`).

### Outside audit fixes (23 November 2026)
- The build now checks the site's own full addresses (`https://historyofwales.cymru/...`) in source notes too (`check()` in `src/routes.py`); a wrong spelling stops the build. Old wrong addresses get a 301 line in `src/static/_redirects`.
- No-script fallbacks: put `<noscript>` with `l-en`/`l-cy` spans (not `data-cy`, which only takes plain text). The phone bar's Menu is a link to the A to Z; `site.js` stops the link and opens the menu.
- Top bar labels longer than 16 letters get `li.two` and fold onto two lines (`src/v6.css`); check 1120, 1280 and 1600 px in both languages, since the bar row is about 1185 px at most.
- Phone dragon height: `drawDragon()` in `src/app.js` (narrow `sy0`/`ey` and the wingtip clearance).
- **Weekly Monday search report** (23 Nov 2026): scheduled task "Weekly Monday search report" (Mon 9:35 UK) pushes `tools/pc_jobs.json` `"do": ["stats", "search"]` to a `claude/weekly-search-*` branch, waits for the PC, then `python3 tools/search_report.py --out /mnt/project-files/search-reports/<date>.md --prev <last file in search-reports/data/>`. Plain report: seen/clicks/place vs last week, GoatCounter readers, top searches and pages, biggest changes, pages seen but not clicked or at places 11-20, 3 suggestions. Branch deleted, never merged.

- **Clickable Google titles from Search Console** (23 Nov 2026): `src/seo_gsc.py` holds hand-written titles/descriptions (T, D English; TC, DC Welsh, keyed by the old page name e.g. `town-x.html`) for pages Google shows; seo.py merges them over TITLES/DESCS and welshpages reads DESCS_CY. Name people search first, then the hook; under ~60/160 characters. Batch 1 = pages seen 5+ times; batch 2 (T2, TC2) = the rest Google showed.

### Second site check fixes (23 November 2026)
- Welsh "Cite this page": `_cite_cy()` in `src/welshpages.py` puts the Welsh heading and `/cy/` address into the box when the Welsh twin is made.
- Ifan's 3D viewers wait for a tap when opened on their own: `tools/add_recon.py` adds a poster screen (`GATE`) and a canonical; inside the place-page box, or with `#go`, they start at once. His model and code are untouched.
- Year-long cache: add a file to the bottom of `src/static/_headers` only if EVERY link to it carries a `?v=` fingerprint.
- Search titles that clash: give each its own words in `TITLES` / `TITLES_CY` in `src/seo.py`.

## Naming the Welsh region for compass areas (23 Nov 2026)
- Bare "south-east Wales" / "de-ddwyrain Cymru" gets the region in brackets: south-east (Gwent and Morgannwg), south-west (Dyfed; Dyfed and Morgannwg round Swansea), north-west (Gwynedd), north-east (Clwyd).
- Sweep with a script: match the phrase, skip it if a region name is within 250 characters, and skip URLs, `t=` titles, book titles and official names (UNESCO "Tirwedd Llechi Gogledd-orllewin Cymru"). "The south-east" alone needs a hand-picked list (often Britain or a castle corner).

## Move a whole section to a new address (24 Nov 2026)
- Change the folder names in `SECTIONS` in `src/routes.py` (e.g. `"court": ("3d", "3d", "courts")`); every page and link follows.
- Add 301s for the old folder in `redirects()` there: `/en/old` , `/en/old/` and `/en/old/* /en/new/:splat` (Cloudflare splat), same for Welsh.
- Update `SITEMAP_GROUPS` in `src/seo.py`. Build once; check `_site/_redirects` and that the old folder is gone.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### The Myvyrian Archaiology (1870) in the library (23 November 2026)
- archive.org opened straight from the cloud this time (metadata, djvu.txt and the 144 MB hOCR), so no PC fetch was needed: try `curl https://archive.org/metadata/<id>` first.
- `tools/library/make_myvyrian.py <myvyrianarchaiol00joneuoft_hocr.html>` makes Division I (poetry, pp. 1–382, `PARTS` by printed page). Page numbers from the running heads (leaf = page + 37); notes are smaller type (x_size < 42); the right column starts near 0.44 W; a wider gap is a new stanza; a line in small letters ends the line before.
- Then `vote_slips.py myvyrian-archaiology welsh poem <jone_djvu.txt> <jone00_djvu.txt> --freq`: the three scans share slips, so `--freq` keeps a vote only where the book and the library's Welsh back the new word. Small-caps titles and "ai cant" lines are mended by hand (`HEAD_WORDS`, `HEAD_FIX`, `PARA_FIX`).
- Still to do: Division II (Triads, Bonedd y Saint, the Bruts, pp. 383–750) and III (wisdom, proverbs, laws, music, pp. 751–1270); Brut Tysilio is already its own book.

### A long read with a new Commons picture, from the cloud (24 November 2026)
- Commons answered from the cloud this time: add an `EXTRA` line and a `PAGE` line in `src/pictures.py` ("c:<file>"), build, then `python3 tools/fetch_photos.py` saves the WebP copies; commit them with `src/photo_files.json`. If it gets 429, use the GitHub route.
- A timeline event in a long read's `EVENTS` makes its own event page, which must pass the five-minute check too: leave `EVENTS` empty unless the event has a long text (src/wallace.py).

### Tall pictures without black side bars (24 Nov 2026)
- Article pictures use `width: auto; max-width: 100%; height: auto; max-height: …; margin: 0 auto` so a tall photo keeps its own shape, centred. Never `width: 100%` + `object-fit: contain` + dark background: that draws black bars beside tall photos.
- When the Commons API answers 429 from the cloud, read it through the built-in browser on Ifan's PC (`api.php?action=query&list=categorymembers…`); `Special:FilePath` downloads and `tools/fetch_photos.py` still work from the cloud.

### Old books for a long read straight from archive.org (24 Nov 2026)
- `https://archive.org/advancedsearch.php?q=title%3A(...)&fl[]=identifier&output=json` finds the scan; `/download/<id>/<id>_djvu.txt` gives its text from the cloud. Even rough EEBO scans (Charles Edwards, 1675) are readable enough to quote word pairs. Check every quoted line there before writing (src/losttribes.py).
- Commons `Special:FilePath/<file>` and `index.php?title=File:<file>&action=raw` (author and licence) still answer when the API gives 429.

### Equal gaps between stacked home buttons (24 Nov 2026)
- The home "ways in" (`.begin` in `src/v6.css`) uses one `--begin-gap` for the pills, the search box and the cards; change that one value to move them all.
- To measure gaps, serve `_site` over `python3 -m http.server` (file:// loses the CSS) and compare each box's `getBoundingClientRect()` top with the one above's bottom.

### Menu shows the section you are in (24 Nov 2026)
- `src/menuon.py` runs over every page before the English/Welsh split and turns the Menu item red (`class=on`) for the page's section, its own link and its group heading. It works on old page names (`court-x.html`), so moves like /en/courts → /en/3d need no change.
- New kind of page: add its name or prefix to `BIG` in `src/menuon.py` (longest prefix wins).
