# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule, Ifan 10 and 24 Nov 2026): always, in every thread,** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 20 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

## Every skill by topic (where to find it)

One line per topic: **here** means a section of this file; anything else is an archive entry name (find its lines in `notes/skills-index.md`).

- **Domain, DNS, email address:** DNS at Cloudflare, 123-reg is only the registrar (here, Publishing); "Custom domain", "Email address" (ImprovMX in, Brevo out, one SPF line).
- **Publishing:** the PC publishes `main` every 2 h on the hour; publish at once with `schtasks /run`; IndexNow; stuck "git pull refused" (here, Publishing). Older: "Cloudflare Pages", "Publishing without GitHub Actions", "GitHub Pages via GitHub Actions", "Moving to a new repository".
- **The Mini-PC:** PC copy and its 6 PM update (here); jobs pushed from the cloud with `tools/pc_jobs.json` (here); scheduled tasks need a PowerShell line from Ifan ("Scheduled tasks on the PC: Ifan runs one line"); Remote Control for git and long runs; reading blocked sites through its built-in browser ("Reading blocked sources through the PC's built-in browser").
- **GitHub Actions and emails:** Actions off since 18 Nov; manual workflows only; `tools/tell_ifan.sh` for one issue on a real failure (here).
- **Readers and Google:** GoatCounter and Search Console numbers through PC jobs, weekly Monday report ("Reader numbers and the weekly Monday search report"); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Google Search Console warnings", "Checking page-not-found errors".
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, the Menu groups (here); moving a section, the red "you are here" item ("Move a whole section to a new address", "Menu shows the section you are in"); "Old addresses forward to the new ones".
- **Building and checking:** `CARDS=0 python3 build.py`, Windows-safe code (here); five-minute build check ("Five-minute build check"); release check ("The release check"); phone screenshots through a local server ("Phone screenshots need a local server"); repeated wording, Cysill, LanguageTool (archive).
- **Writing pages:** the checklist (here); long reads, person, event, place, battle, saint and castle pages, five- and ten-minute top-ups (archive, "Moved from New skills"); sources beside claims ("Sources beside the claims"); no Wikipedia.
- **Pictures:** Commons, Geograph, old-book engravings, museum photos (here); tall pictures without black bars ("Tall pictures without black side bars"); "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page".
- **Library and old books:** archive.org text and hOCR, two-scan votes, EEBO-TCP, Bavarian State Library OCR (archive, "The library…" and the book entries).
- **3D:** princes' courts in three.js and Blender, 360° pictures, stop pictures with `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's own models with `tools/add_recon.py` ("Ifan's 3D reconstructions"); the home dragon and mountains (archive, "The opening screen").
- **Audio:** Welsh voices and Listen ("Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"); at most once a week.
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…", `CLAUDE.md`).

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours on the hour from midnight UK (00:00, 02:00, 04:00 …; was x:15 until 23 Nov 2026) when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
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
- **Pictures, licences, sources from the cloud: ask the PC.** Fill the job's input file as before (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), then push `tools/pc_jobs.json` to your `claude/` branch: `{"branch": "claude/your-branch", "id": "new-text-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats` (GoatCounter), `search` (Search Console). Within ~20 min (PC on) the results are pushed to your branch with `tools/pc_jobs_done.json` (ok/FAILED per job); pull to see them. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. **Commons research: categories use up `max` first** (300 files), so the searches never run: put at most one or two small categories in a job, or a separate job for searches (five people, 23 Nov 2026).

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

### Archiving finished notes (27 Nov 2026)
A brief, plan or to-do list whose work is done (or copied into `notes/master-list.md`) moves with `git mv` to `notes/archive/` in the repo, or to `archive/` in the project shared folder; never delete it. `CLAUDE.md` says not to read either unless a job needs it. Keep live: EDITORIAL, STYLE, SOURCES, SKILLS, README, TODO, master-list, skills-index, and the daily-batch lists until those batches end. The 6 PM tidy does this daily for files changed since its last run.

### Dates on the PC, and the site checks file (27 Nov 2026)
- Windows Python has no time zone data: never call `ZoneInfo("Europe/London")` directly. Use `daily.wales_today()` (src/daily.py has its own UK summer-time rule). It stopped every publish on 27 Nov until fixed.
- If fixes "aren't live", read the PC's `_work\publish\publish.log` first: a failed build means nothing uploads.
- `src/site_checks.py`: build stops on a changed past daily puzzle, Welsh share links to English pages, `behavior: "smooth"` without the reduced-motion check, swallowed share/copy failures, sw.js copies without `waitUntil`; prints recordings whose sections differ from the page.
- Weekly quiz keeps an unfinished go in `hc-weekly.cur` (resume offer); picture questions get a text clue (`alt`) made in build.py `_pic_clue`.

### Listen audio recorded on the PC (27 Nov 2026)
- PC jobs `listencheck` (free: voice key, ffmpeg, Cloudflare sign-in, next run's cost) and `listen` (records 8 at once within `max_pounds`, copies to `_work\audio`, uploads to Pages `historyofwales-audio`, then commits `src/listen.json`). Ask with `tools/pc_jobs.json` as usual.
- Weekly from 30 Nov (Ifan): only pages with `min_words` 2,200+ and a `!! ` picture line (`ready()` in make_listen.py), up to `max_pounds` 20; long reads always first.
- `listen` refuses while `wait_for_5min` is true in `tools/listen_request.json`: set it false only when Ifan says start. Key: Windows user env `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`. Script copy before the change: `_work\jobs\pc-fetch-before-27nov.ps1`.

### Sources for old books and old texts (27 Nov 2026)
- Gwenogvryn Evans's Report on Manuscripts in the Welsh Language, vol. I (archive.org `repmanuscwelsh01greauoft`, full text) lists each Mostyn and Peniarth manuscript page by page: grep its djvu text for a name to find every copy of an old text.
- Zeitschrift für celtische Philologie volumes are on archive.org as `zeitschrift_fuer_celtische_philologie_<year>_<vol>` (Quiggin's Computus 1912, vol. 8). Bede's De temporum ratione: `CompleteWorksOfVenerableBedeV06`.
- A scanned PDF with no text layer (no tesseract here): `pdftoppm -r 150 -f N -l N -png` and read the page image (Dumville's Annales Cambriae 2002 from the ASNC site).
- A text page with no companion introduction gets its own `textintro_*` file; check `grep 'INTRO\["<id>"\]' src/*.py` first.

### Full Lists on the age pages (27 Nov 2026)
`age_lists()` in build.py (above `era_page`) puts a "Full Lists" card grid at the top of every age page: the age's own
timeline (`timeline.html#era-<id>`) and people (`people.html?era=<id>`, read in app.js), then every whole list, with
the age's most useful lists first (`AGE_LIST_FIRST`). Add a list to `AGE_LIST_ALL`; style is `.age-lists` in browse.css.
The topic guides and each whole-list page get the same box from `page()` (`full_lists_box`, under the first `</header>`); people.html via `app_page`.

### Daily check: Search Console's 24-hour pages, and when the PC is silent (27 Nov 2026)
`tools/searchconsole_stats.py` also saves `pages_last_2_days` (the pages behind Search Console's "24 hours" view) beside `cy_searches` and `english_twins_in_google`. If the PC doesn't answer a pc_jobs request in 40 minutes, ask Ifan for screenshots of Performance → 24 hours → Top pages (tap > for each page of ten) and work from those; a Remote Control session sent to start the job can hang on a PC prompt, so stop it after 15 quiet minutes. Topic guides take ten-minute lines by extending `MORE_GSD[id]` in `src/ref_topics_gsd.py`, with the CITES in a five_ten file.

### One of Ifan's 3D models where there is no place page (Glyndyfrdwy, 27 Nov 2026)
- Glyndyfrdwy has no `place-` page, so its line in `RECONS` (`src/recon3d.py`) carries its own `lat`/`lon` (for "Nearby, in 3D" on town pages) and `story=(page, EN, CY)`: `recon_page` in `build.py` links that page instead of `place-<id>.html`.
- When his model takes an address an older court tour had (`/en/3d/<id>`), move the old tour with `PAGE_OF` in `src/courts.py` (`court-<id>-tour.html`), rename its card "…: a Walk-Through Tour", and move its `src/pictures.py` key to the new name.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.


**Pages with no scripts (27 Nov 2026).** A `#` comment typed into the middle of a Python line in `app_page` (build.py) swallowed the footer and every script of the timeline, quiz, People and map pages (EN+CY) for an evening. Quick test on the built site: `grep -L 'site.js?v=' $(grep -rl '<main' _site --include=*.html)`. The build now stops on it (`src/site_checks.py`: no site.js/search.js, no footer, or no app.js on those four pages). When editing a long expression, put the comment on its own line above.

**Day-out planner (27 Nov 2026).** An estuary in `BARRIERS` (src/visitplan.py) can be several short pieces with the same bridges, so a crooked shore (Menai at Beaumaris) is on the right side. `CLOSES` gives a latest leaving time per stop; a ready-made day runs the other way round if that gets there in time. Days with more than 3 stops get morning and afternoon Google Maps links (phones take only 3 waypoints).

**Browser test before merge (27 Nov 2026).** `node tools/key_pages_test.js [pages…]` serves `_site` itself and, at 375 px, checks People filter (EN+CY), timeline search 1282, the Search button, quiz buttons and map Kingdoms, then that sampled pages (or `--all`) don't scroll sideways. The daily PC live check (`tools/live_check.py`) also flags a live page with no site.js/footer. Picture caps are `max-width:min(100%,Npx)` (src/sharp.py); `mend_garbles.py` also mends "IVI"→M and "6"→w in the Myvyrian/Red Book, and the build stops until it has been run.

**Planner editor and day order (27 Nov 2026, evening).** `visitplan.js` `mapLinks()` gives the same morning/afternoon Google Maps split as the ready-made days. A lunch taken before a long visit (`("lunch", t, "pre")` in `timeline()`) is shown after the drive. A last stop at the start itself has no drive back ("Finish in …"), in both the Python and the JS. The Welsh quiz takes people's dates from `DATA.PDCY`.
### Counting what a topic already has (27 Nov 2026)
Before a "put every X on the site" job, count cheaply: grep `src/` for the names (`grep -rhoiE "name1|name2" src --include=*.py | sort | uniq -c`), then list the real page ids with `python3 -c "import data; ..."` from `src/` and grep the town ids (`town-<name>`). Mentions are not pages: only ids count. Write the to-add list as a `notes/<topic>-todo.md` with tick boxes and point to it from `notes/master-list.md`.

### English medieval records from the cloud (28 Nov 2026, Gwenllian)
British History Online answers plain `curl` from the cloud (Wikipedia does not). The Victoria County History volumes there (e.g. `british-history.ac.uk/vch/lincs/vol2/pp179-187`, the priory of Sempringham) give exact records of Welsh royal prisoners in English houses, with footnotes to the Patent Rolls: strip the tags with a short Python one-liner and grep for the name (English clerks' spellings, e.g. "Wencilian", "Gladys, daughter of David"). When a person page has both a `LONG` text and a `GROW` text, fold GROW into LONG and leave `GROW[id] = dict(en=[], cy=[])`, so the page reads as one story.

### English from an hOCR scan: footnotes out by type size (28 Nov 2026, Giles's Bede and Richard)
The djvu text mixes footnotes into the page; the archive.org `<id>_hocr.html` gives every line its type size (`x_fsize`). `tools/library/hocr_paras.py` keeps the body size, drops running heads and smaller-type footnotes, joins split paragraphs and broken words; a 5th argument keeps only pages whose head matches (Hugh Williams's Lives of Gildas: Latin left, English right). Verse is in small type too, so look for paragraphs ending "verse: —" or ":" and put the lines back from the djvu text. Then list odd words against the Library's English vocabulary and fix by hand (italic h read "Ji", "vv" for w, margin line numbers 5, 10, 15 in Williams).

### Many long reads from helpers: one WIRE dict (28 Nov 2026, 18 defenders)
Each helper writes its own `src/defenders_<x>.py` (STORIES, CITES and a `WIRE` entry per page: cy_slug, picture, related, subjects, dwb, refs, author card) in its own git worktree; `src/defenders.py` gathers them, and routes, pictures, related, refs, authors and build.py's Bookshelf read `defenders.WIRE` in a few lines each, so no shared file is edited by two helpers. A refs author name must contain the author card's `match` text, or the build warns "no books on the shelf".


### Welsh words in a 3D viewer, winter days, book scan habits (28 Nov 2026)
- **3D viewer in Cymraeg:** put the model's Welsh in `tools/recon_cy/<id>.json` (`text`: exact English → Welsh, for stop names and words the viewer writes in; `attr`: aria-labels; `html`: element id → whole Welsh inner HTML, for notes and help), then `python3 tools/add_recon.py --cy <id>`. It shows when the viewer is opened from a /cy/ page or with `?cy`.
- **Winter weekday day out:** `WINTER` in `src/visitplan.py` gives an area a second day (stops open Mon–Thu in winter, each once), with its own times and map links; `CLOSES` keeps early-closing stops in time.
- **One book's scan habit:** `BOOK` in `tools/library/mend_garbles.py` (e.g. "(" for the old ỽ in Cyfraith Hywel); check every change in its line first.
