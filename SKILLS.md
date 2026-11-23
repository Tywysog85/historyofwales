# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 40 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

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
- **Pictures, licences, sources from the cloud: ask the PC.** Fill the job's input file as before (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), then push `tools/pc_jobs.json` to your `claude/` branch: `{"branch": "claude/your-branch", "id": "new-text-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`. Within ~20 min (PC on) the results are pushed to your branch with `tools/pc_jobs_done.json` (ok/FAILED per job); pull to see them. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`.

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

`D:\Website\historyofwales.cymru` is a real Git clone that updates itself daily at 19:15 UK (scheduled task, `_work\daily\update-historyofwales.ps1`, log `_work\daily\daily.log`). Work folders on the PC go in `_work\` inside it (git-excluded) and are deleted when finished. Git work on the PC needs a Remote Control session. Archive: "Keeping the PC copy updated and tidy".

---

## New skills

Add new entries here (newest at the bottom, at most 6 lines each).

### Famous old poems, one file per poem (23 November 2026)
- `src/welshtexts_fp.py` loads `src/famous_poems/fp_<id>.py` (dict `P`: titles, book, Skene number, `guideEn`/`guideCy` with `"!!POEM"` where the poem goes, `welsh`, `english`). Page = /en/texts/<id>.
- Welsh text: Skene 1868 vol. 2, mended by voting five archive.org OCR scans line by line (fuzzy alignment, pick the reading most scans share; Google scans write w as 6, ( or O). Check lost drop caps by hand (Evans 1908 for Aneirin).
- Then point the item in `src/welshtexts_poems.py` at `T("<id>")`.

### Ifan's 3D reconstructions (23 November 2026)
- Ifan makes them on his PC in `C:\Users\ifan_\Documents\ChatGPT\Interactive 3D Reconstructions\<name>\outputs` (one offline `<id>.html` with the model packed inside, plus `<id>-preview.jpg`). Only add one when he says it is finished.
- Stage `<id>.html` and `<id>-preview.jpg`, then `python3 tools/add_recon.py "<staged outputs folder>" <id>`: it splits the file into pieces under 20 MB (Cloudflare takes no file over 25 MiB) in `src/static/recon/<id>/`, keeps his code word for word in `app.js`, and makes `poster.webp`.
- Add its line to `RECONS` in `src/recon3d.py` (place id, title, card line, two paragraphs in "I", sources from his `website-embed.txt`). It then shows as an "In 3D" box on the place page (loads only on a tap) and a card on courts.html under Map. Add a NEWS line. To update one, run the tool again.

### Five-minute build check (23 November 2026)
- `src/short_reads.py` `check()` runs at the end of the build: an English content page under 1,100 words (`short_reads.words`) stops the build, unless it is on `src/short_reads_known.txt` (the 2,083 pages short on 23 Nov), which only warn.
- The build takes a page off that list by itself once it reaches 1,100 words: commit the changed list. Never add pages to it.
- Pages Ifan allows to be shorter (the ~100 shorter castle pages) go in `SHORT_OK` as "section/page"; they must still be 551+ words (3 min).

### Keeping an author off the Books and authors shelf (23 November 2026)
The shelf (books-and-authors*.html) gathers every page's reference list. To keep an author's books off it but still on their own person page, add the name exactly as written in the refs to `OFF_SHELF` in build.py (now: Rowland Jones, who called the Welsh Celts).

### Fixing faults in a 3D court from screenshots (Llys Rhosyr, 23 November 2026)
- Shoot views straight from the 3D: serve `_site`, Playwright with swiftshader, `LLYS3D.view(x, y, z, lookX, lookY, lookZ, fov)` (the first view after start is lost to the opening fly-in: shoot a dummy first). `LLYS3D.pick(nx, ny)` names the material under a point; to find a stray piece, list the vertices of each scene mesh inside a box.
- Flicker (z-fighting) comes from two faces in the same place: the voussoir ring and the wall over an arched door, a footing's end and a doorway's side, a zero-height box over a full-height gap. Move one 1 to 3 cm, or don't make it.
- Curved faces of an extruded arch: set their texture by angle times radius (and depth), or the stones stretch. Furniture: `chair()` and `trestle()` build real joinery; metal with high `metalness` and no reflections draws black, keep iron near .35.
- A light at the height of a table top leaves the top black: raise it. Retake the stop pictures with `tools/court_stills.js ... llys` afterwards.

### Ten-minute castle sets, one file per castle (23 November 2026)
- Each big castle's pages live in `src/{place,event,battle,person}_long_castle_<castle>.py`, loaded by name from the `CASTLES` list in `place_long.py`, `event_long.py`, `battle_long.py` and `person_long.py`. Helpers each take one castle, so no two edit one file; old `LONG`/`GROW`/`ADD` entries are cut whole (CITES kept).
- Brief for helpers: `/mnt/project-files/castles-plan/helper-brief.md`; plan and counts: `castles-plan.md` beside it. Several castles had place pages under other ids (`cricieth`, `ybere`, `caerffili`): grep data.py, places2.py, places3.py first. New castles go in `places2.py` MORE_PLACES with a `photos.py` PLACE_PHOTOS line and a link in the `castles.py` entry.
- Merging helper branches: `whatsnew.py` NEWS and `person_grow_medieval.py`'s empty-GROW tuple conflict often; keep both NEWS lines, and drop every rewritten person from the tuple.

### Deep-link sub-headings and link buttons in long text (23 November 2026)
`prose()` (build.py) now takes `"### Heading {#anchor}"` (an h3 with a fixed id, same id in EN and CY, not in "On this page") and `"-> page.html#anchor | words"` (one link button inside the text). listen.py skips the link lines. Used for the Newport Rising "What the records tell us" section and its cross-links from A nation of protest and the Westgate. Hansard 1839 is at api.parliament.uk/historic-hansard (take slugs from the sitting index); Gwent Archives' Chartist guide PDF and People's Collection Wales "Newport Chartists vol./p." pages hold the trial papers.

### A printable form inside a long read; sites that block robots; phone overflow (23 November 2026)
- Ready-made HTML at `!! key` in a long read: set `x["figs"]["key"]` in `story_page()` (build.py), never in FIGS (pictures.py expects tuples). Print button: `data-print="1"`; `break-before: page` in `@media print` puts it on its own sheet (peace petition record, src/peace.py).
- library.wales and peacepetition.library.wales give 403 to curl: confirm their help text from search-result snippets, and say so in the source file's notes.
- Long reads wider than a phone: `.prose` grid needs `grid-template-columns: minmax(0, 1fr)`, and long source chips wrap on phones (`.cite` in src/cites.py).

### Home hero and words band tidy (23 November 2026)
The words band is MARQ in build.py (one row now; the gold MARQ2 row is gone): six Menu headings, each with a picture class `.mq-<key>` in v6.css that reuses a `src/static/mq/*.webp`. Hero gap under "Cymru" and intro size are the last block of v6.css. To check CSS only, append the changed rules to `_site/site.css` and screenshot, no rebuild.

### Listing a YouTube channel from the cloud, and English/Welsh pairs (Cadw videos, 23 November 2026)
YouTube now answers from the cloud: `pip install --user yt-dlp`, then `yt-dlp --flat-playlist -J <channel>/videos` gives ids, titles and lengths. Asking for many videos one by one (`-j`) soon hits "Sign in to confirm you're not a bot"; instead take each date from the watch page's `"dateText":{"simpleText":"Feb 19, 2026"}`, one a second. In `src/videos.json` a video can carry `cyId` (its Welsh version, shown on the Welsh page), `tCy` and `lenCy`; `item()` in `videos_page()` writes an `l-en` and an `l-cy` link.

### Renaming an event, a ground with no place page, and events that link as a set (23 November 2026)
- Rename an event by replacing its English and Welsh title in every `src/` file (`grep -rl`), rename its keys in `src/listen.json` and `src/source_links.json`, and add 301s for `/en/events/<old>` and `/cy/digwyddiadau/<old>` to `src/static/_redirects` (or keep the old address with `KEEP_SLUG` in `src/eventpages.py`). A title with its year in it is not given "(year)" again in the page title.
- `VENUE` in `src/eventpages.py`: a ground with no place page (e.g. Cardiff Arms Park) shown under "Where it happened" with the towns and map around it. `SET_OF`: events that all link to each other (Wales's wins over the All Blacks).
- One-off event write-ups can have their own `src/event_long_<name>.py` (e.g. `event_long_nz2026.py`), added to `FILES` in `src/event_long.py`.
- To rewrite an event as one 10-minute story (e.g. `event_long_wladfa.py`), move its `LONG` entry out of the age file and delete its `ADD` in `event_more_<age>.py` (keep their `CITES`): an event written up twice stops the build. Its old Listen audio hides itself until re-recorded.

### Mending broken outside links (23 November 2026)
Add the address to `src/linkfix.py`: MOVED (new page, or a web.archive.org copy; find one with `https://archive.org/wayback/available?url=...`), GONE (link taken off, source words kept). The build applies it to every page. Welsh Dictionary of Welsh Biography ids differ from English (s2- → c4-, s1- → c3-, s- → c1-): try c/c1–c15 prefixes on bywgraffiadur.cymru and add to DWB_CY. "No such website" can be the PC's name look-up hiccuping: test from the cloud before changing; the checker now asks twice.

### Two long reads in one file, and the Pennal Letter's full text (23 November 2026)
`src/glyndwrwar.py` holds two long reads as `STORIES` (like `civilwar.py`), with words in `_en.py`/`_cy.py` and its own CITES and REFS. A long read that lists event names in `events` is linked from those event pages automatically. The whole Pennal Letter, English and Welsh (translation of 1910), is on Canolfan Owain Glyndŵr's old site via `https://web.archive.org/web/2020/http://www.canolfanglyndwr.org/pennal-2.php` (add `?lang=cy&` for Welsh). Bradley's 1901 life of Owain is on archive.org as `owenglyndwrlasts00brad` (djvu.txt download works when Gutenberg is down).

### "Use my location" that finds the real place (23 November 2026)
- One helper, `hwFindMe(towns, ok, fail)` in `src/static/site.js`, serves the home map, the Map page and the day planner: it watches for up to 8 seconds with `enableHighAccuracy: true, maximumAge: 0` and keeps the closest fix (a quick cached call on a PC often gets an internet-connection guess miles out).
- Fix rougher than 2 km: still used, with a plain note to type a town instead. Nearest Welsh town over 35 km away: if the fix is rough (over 5 km) it is an internet-connection guess, so it asks for a town instead; if precise, it starts from that town and says so. Refused, off or too slow: a message saying how to turn Location on.
- Test with Playwright `newContext({ geolocation: {latitude, longitude, accuracy}, permissions: ['geolocation'] })`; no permissions = refused.

### Naming the Welsh region beside a bare area (23 November 2026)
- "South-east Wales" / "y de-ddwyrain" etc. get the region once per paragraph: (Gwent and Morgannwg / Gwent a Morgannwg), (Dyfed), (Gwynedd), (Clwyd). Welsh mutations count: ne-, dde-, ngogledd-, ogledd-.
- Skip it when the paragraph already names a place or kingdom there, in directions (to the, from the, a wall or corner), headings, quotes, source titles, and when it means Britain, Cornwall/Devon or the Old North.
- Script used: regex scan of `src/**/*.py` with those filters, then a hand check of every bare "the south-east" before writing (218 added on 23 Nov).

### Phone-only rows in the Menu, numbers without gaps (23 November 2026)
To hide a Menu row on phones only, give its `<li>` class `m-desk` (set in `big_one()` in `nav()`, build.py); v6.css hides `.menu-big .m-desk` up to 760 px. The row numbers on phones come from a CSS counter (`counter(mb, decimal-leading-zero)`), so hidden rows leave no gap. Bottom bar (`tabbar` in `nav()`) is Search, Ages (`index.html#chapters`, `AGES_SVG`), Timeline, Menu; the Menu list starts Home, Ages, Timeline (`FIRST` in `nav()`), then A to Z (23 Nov 2026).

### Ages bar above the timeline; a swipe row that widened the phone page (23 November 2026)
`<nav class="tl-ages">` in `src/timeline_section.html`, filled by `renderAgesBar()` in app.js ("Timeline: ages bar") from `ERAS`, so it follows ages12.py. Each tile links to `#era-<id>`; `agesJump()` clears a filter that hides that age, then scrolls; `agesMark()` (called from `setActive`) lights the age you are reading. The coloured strip in the year box (`#dial-bar`) jumps too. CSS in `src/browse.css`. Lesson: a `.vh` (position absolute) span inside an `overflow-x: auto` row escapes the row unless the row is `position: relative`, and on phones that silently zooms the whole page out (check `innerWidth` stays 390 on an iPhone 13). Later that day the old age filter and its "Choose an age" button were removed (`#tl-filter` stays, hidden, for app.js), and on phones the ages bar and subject buttons (`#tl-topic`) became two-a-row grids (rule: phones go down, not across).

### A landing page outside the Menu, and timeline dates with no short page (Welsh overseas, 23 November 2026)
- `src/overseas.py` builds `welsh-overseas.html` (/en/welsh-overseas): a top-level page needs no SECTIONS entry; findable() is met by links from the topic guide, A to Z and quick answers (titles in `refpages._GENERAL`). Its reading list is `refs2.PAGES["welsh-overseas"]`.
- `eventpages.FOLD` {event title: slug}: a dated timeline event that is told in full elsewhere gets no short page; its links open that event page (every new page 10 minutes).
- Person pages written by helpers in parallel each go in their own file (`person_long_overseas_a/b/c.py`, loaded by name in person_long.py), so no two edit one file.

### Sport pages in their own file, and checking facts when news sites are blocked (Calzaghe, Johnny Owen, 23 November 2026)
- Boxers' ten-minute pages live in `src/person_long_boxers.py` (loaded in `person_long.py` FILES); add Monday's boxers there. A person's old write-up and top-ups are removed when the page is rewritten, keeping their CITES for reuse.
- BBC, WalesOnline, Guardian and biography.wales can't be opened or used as WebSearch `allowed_domains`; plain WebSearch (blocking wikipedia and its mirrors) still summarises them, and ESPN, Sky, Boxing 247, johnnyowen.com and martinjohnes.com come through. Commons API answers from the cloud only with a `-A` User-Agent; image downloads are blocked, so figures load from Commons.
- More boxers go in `person_long_boxers_b/c/d.py` (one file per batch, listed in FILES). To drop an old LONG/ADD entry, cut the whole `LONG["id"] = dict(...)` by matching brackets in a short Python script, never by line numbers. With `curl -A Mozilla` welshboxers.com, welsh-sports-hall-of-fame.wales, The Ring, Olympedia, Boxing News, Nation.Cymru and FanSided open from the cloud. BoxRec gives 403, so it is cited by URL only. People's Collection Wales holds Gareth Harris's Freddie Welsh book as a full PDF. Commons search gives 429 errors when called quickly, so space the calls out and reuse files already in `photo_files.json` (a town picture can serve as a person's lead picture).

### Ten-minute rewrite of an event page from an old book's own text (Welsh Tract, 23 November 2026)
- `curl -sL https://archive.org/download/<id>/<id>_djvu.txt` worked straight from the cloud (Glenn's Merion in the Welsh Tract, 1896); grep the joined text for dates, letters and council records, and cite the book with a note saying exactly what it shows.
- To make a page read like a book, rewrite `LONG[title]` whole in `event_long_<age>.py` and delete its `ADD[title]` top-up in `event_more_<age>.py` (keep the CITES). A `!! key` repeating the `top=` picture is skipped, so don't use it.
- New cites for one page can sit in their own `src/proper_<prefix>.py` (`cites.py` loads every `proper_*.py`): here `proper_wt.py`, prefix wt-.

### Third-review fixes: progress labels, Cite, per-language structured data (23 November 2026)
- Reading progress: site.js keeps `hc-read` (address -> % read, both languages) on pages with `.prose`; cards get a `.rp` label (Visited / Continue · n% / Finished) inside `.txt`, never on top; a "Carry on reading" button sits above the contents. Badge pop-ups wait for the end of a long text; `hc-quiet` (× on a pop-up, or the journey page) turns them off.
- Cite this page: `cite_box()` in src/about.py, on `og_type="article"` pages; site.js fills in the address, the h1 and today's date.
- Structured data: `_ld_lang()` in src/welshpages.py sets inLanguage en-GB / cy and the Welsh headline and description on Welsh pages.
- Search: results inside a bigger page carry `w` (that page's name), shown instead of "Page" (search_index in build.py).
- The top bar's "Search" word shows from 470px (from 420px it pushed the page sideways).

### Google titles and descriptions (23 November 2026)
- `src/seo.py`: `TITLES`/`DESCS` hand-write an English page's search title and description (by page name, e.g. `town-port-eynon.html`); `TITLES_CY` does the Welsh title. Pick pages from `notes/searchconsole-latest.json` (most impressions, few clicks).
- `page(..., cy=(Welsh title, Welsh description))` gives the cy/ twin its own; without it the Welsh page takes its h1 and first real paragraph (`_lede_cy` in welshpages.py skips crumbs and picture credits).
- `SEO.with_role(name, tagline, suffix)` makes people's titles "Name: what they were known for". `tidy_desc` now ends on a whole sentence when one of 90+ characters fits.

### Google pages to ten minutes; companion intros for old texts (23 November 2026)
- Pick pages from `notes/searchconsole-latest.json` (`pages`, most impressions first); measure each English page's built words with `short_reads.words` (target 2,230+). Queue: project file `google-pages/queue.md`.
- Helpers: 5 pages each, no build (one build per batch by the thread); they fold `ADD`/`GROW`/`five_b1*` add-ons into the main text. Check `git log origin/main` first: the castles thread may already have done a page.
- Old texts (`/en/texts/`): never change the translation; add a companion intro in a new `src/textintro_<batch>.py` as `INTRO["<id>"] = dict(en=[...], cy=[...], at=None)` with its own `CITES`. `src/textintro.py` loads them and `welshtexts.py` inserts them after the opening `|| ` rows (`at=n`: after n lines).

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
- Menu headings live in `NAV_GROUPS` (build.py): the twelve ages, then Ifan's six (People and history, Places and maps, Books and sources, Family and language, Play and learning, Media and site), every section page under one. A 4th item `"sub"` sets a link in under the one above, smaller (the Books and authors topics, `BA_TOPICS`). Wide screens: three columns; phones: headings start folded (site.js).
- Home ways in (`src/head.html`): two pill buttons, search box, three slim cards. The intro has no dark box, just a soft text-shadow.
- Phones: the words band (`.marquee`) and timeline age chips are grids two a row, never a sideways strip.
- The words band glides by a GPU transform on `.track` (app.js), never by scrollLeft: scrolling snaps to whole pixels and repaints the picture-painted words, which stuttered (Ifan, 23 Nov).
- Night grade: castle stone `color` cooled (0.8, 0.85, 1.0), crag and moor colours cooled, moonlight on the castle 2.3 at night, and a third finer rock grain (/115) on the mountain crags for crispness.
- Castle hill blended into the land: `RIDGE_A` and the long skirt in the crag part of `tools/land3d.src.js`; rebuild hero3d.js (`npx esbuild`, three 0.160), raise `hero3d.js?v=`, retake `hero-land-*.webp`.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Phone screenshots need a local server (23 Nov 2026)
- Pages start with `<base href="/">`, so opening `_site/*.html` as `file://` loads no CSS (the page lays out 1,400px wide and every size looks wrong). Always serve `_site` with `python3 -m http.server` and screenshot `http://localhost:<port>/`.
- Home intro text sizes live at the end of `src/v6.css` (`.hero .sub p.intro`): phones .88rem, computers 1.12rem/1.2rem. Change the size only; the words are Ifan's.

### Sweeping archive.org for Library books (23 November 2026)
- Search: `https://archive.org/advancedsearch.php` with `q=(title:(cymry) OR title:("ancient britons")) AND mediatype:texts AND date:[1500-01-01 TO 1899-12-31]`, `fl[]=identifier,title,creator,date`, `rows=200`, `output=json` (works straight from the cloud). Drop ids the repo already has (grep `archive.org/details/` in src).
- No-Celts check: `python3 -I tools/library/celt_check.py <dir> <id> ...` uses the metadata API to find each `_djvu.txt` (the `bim_` scans have other file names), then prints the Celt/Kelt hits with their context. Read the context: Celts meaning only the Gauls, or a rebuttal (Roberts, Pughe, Morgan), passes.
- Shortlist of 23 Nov: /mnt/project-files/library-sweep/cymry-books-shortlist-23nov.md.

### Old books from the Bavarian State Library's own OCR (Peter Roberts 1803, 23 November 2026)
- archive.org copies named `<number>bsb` come from the Bayerische Staatsbibliothek. Its own OCR, one hOCR page per leaf at `https://api.digitale-sammlungen.de/ocr/bsb<number>/<leaf>` (the leaf count is in the IIIF manifest `.../iiif/presentation/v2/bsb<number>/manifest`), reads far better than archive.org's. It works straight from the cloud.
- `tools/library/make_roberts.py` reads it line by line. It drops the running head, catchword, signature and footnotes (below a wide gap, set closer), finds paragraphs by indent, follows the printer's running quote marks, mends scan slips with make_english2's Mender, puts in the printed errata, and leaves out unkind words with `CUTS`.
