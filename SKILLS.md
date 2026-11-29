# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule, Ifan 10 and 24 Nov 2026): always, in every thread,** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 20 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

## Every skill by topic (where to find it)

One line per topic: **here** means a section of this file; anything else is an archive entry name (find its lines in `notes/skills-index.md`).

- **Domain, DNS, email address:** DNS at Cloudflare, 123-reg is only the registrar (here, Publishing); "Custom domain", "Email address" (ImprovMX in, Brevo out, one SPF line).
- **Publishing:** the PC publishes `main` every hour on the hour; publish at once with `schtasks /run`; IndexNow; stuck "git pull refused" (here, Publishing). Older: "Cloudflare Pages", "Publishing without GitHub Actions", "GitHub Pages via GitHub Actions", "Moving to a new repository".
- **The Mini-PC:** PC copy and its 6 PM update (here); jobs pushed from the cloud with `tools/pc_jobs.json` (here); scheduled tasks need a PowerShell line from Ifan ("Scheduled tasks on the PC: Ifan runs one line"); Remote Control for git and long runs; reading blocked sites through its built-in browser ("Reading blocked sources through the PC's built-in browser").
- **GitHub Actions and emails:** Actions off since 18 Nov; manual workflows only; `tools/tell_ifan.sh` for one issue on a real failure (here).
- **Readers and Google:** GoatCounter and Search Console numbers through PC jobs, weekly Monday report ("Reader numbers and the weekly Monday search report"); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Google Search Console warnings", "Checking page-not-found errors".
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, the Menu groups (here); moving a section, the red "you are here" item ("Move a whole section to a new address", "Menu shows the section you are in"); "Old addresses forward to the new ones".
- **Building and checking:** `CARDS=0 python3 build.py`, Windows-safe code (here); five-minute build check ("Five-minute build check"); release check ("The release check"); phone screenshots through a local server ("Phone screenshots need a local server"); repeated wording, Cysill, LanguageTool (archive).
- **Writing pages:** the checklist (here); long reads, person, event, place, battle, saint and castle pages, five- and ten-minute top-ups (archive, "Moved from New skills"); sources beside claims ("Sources beside the claims"); no Wikipedia.
- **Pictures:** Commons, Geograph, old-book engravings, museum photos (here); tall pictures without black bars ("Tall pictures without black side bars"); "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page".
- **Library and old books:** archive.org text and hOCR, two-scan votes, EEBO-TCP, Bavarian State Library OCR (archive, "The library…" and the book entries).
- **3D:** princes' courts in three.js and Blender, 360° pictures, stop pictures with `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's own models with `tools/add_recon.py` ("Ifan's 3D reconstructions"); the home dragon and mountains (archive, "The opening screen").
- **Audio:** Welsh voices and Listen ("Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"); at most once a week and only on pages of 10 minutes or more; Azure costs (here, "Paid services").
- **Paid services and money:** never use a paid service (Azure Speech, anything billed) before Ifan has agreed a clear cost (here, "Paid services: cost first").
- **House-rule build checks:** miles never km (`src/miles_rule.py`), phone rows wrap (`src/phone_rows.py`), Title Case headings (`src/titlecase.py`), Cymraeg/the Cymry wording (`src/cymraeg_rule.py`), card borders (`src/card_borders.py`), five-minute floor (`src/short_reads.py`), small outside-check rules (`src/site_checks.py`), broken links and findable pages (`src/routes.py`); browser test with `tools/key_pages_test.js` before every merge.
- **Old scans and OCR slips:** mend only certain scan slips, read one by one, old spelling kept ("English from an hOCR scan"); Cysill for modern Welsh ("Cysill check"), LanguageTool for English.
- **Pictures on the PC:** the picture fetcher runs every 20 min and fills pictures the cloud can't reach (here, "Jobs on the Mini-PC"; archive "More picture sources when Commons has nothing").
- **Search Console API:** a service account whose key stays on the Mini-PC; the PC job "search" fetches the numbers into `notes/searchconsole-latest.json` (`notes/searchconsole.md`).
- **Maps:** pin maps and kingdom maps (`pin_map` in `build.py`), Cadw data drawn on old OS maps ("Ley lines"), the place-name decoder in `src/placenames.py`.
- **Search, Browse everything, the Menu and links in long reads:** "Newcomer navigation" (search.js filters and Start here, `src/browse.py`, `NAV_BIG`, `src/mentions.py`).
- **Notes and memory:** `CLAUDE.md` under 150 lines, memory 60–80 lines, the daily 6 PM tidy moves old entries word for word to the archive ("Archiving finished notes" in the archive; here, "Tidying the notes and the PC folder"); usage rules in `CLAUDE.md`, "Saving usage".
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…", `CLAUDE.md`).

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every hour on the hour (00:00, 01:00, 02:00 …; every 2 hours until 28 Nov 2026, x:15 until 23 Nov) when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` and `status.json` beside it; did it go live? `tools/publish_watch.py`, "Knowing a publish went live"). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about an hour.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- **The weekly email is sent from the Mini-PC too** (20 Nov 2026): task "History of Wales weekly email", Mondays 07:00 UK, runs `_work\email\weekly-email.ps1` (pull, `CARDS=0` build, `tools/weekly_email.py` to Brevo list 3 from `hello@historyofwales.cymru`; log `email.log`). Key: Windows user env var `BREVO_API_KEY` (restricted key "Mini-PC weekly email": Email campaigns All, Contacts Read; expires 20 Nov 2027 or after 90 days unused). Sends only on a Monday, once (`last-sent.txt`). Test to one address: `powershell -File _work\email\weekly-email.ps1 -TestTo you@example.com`. PC must be on and logged in. Python code must avoid Linux-only `strftime` codes like `%-d`.
- **IndexNow (Bing etc.) runs from the PC publish** (20 Nov 2026): after each upload `publish.ps1` runs `tools/indexnow.py <site> --state _work\publish\indexnow-sent.json`, which sends only pages whose fingerprint changed since the last good send (lists of up to 10,000; no state file = every page). Delete that file to resend everything. Result is in `publish.log` ("IndexNow: ..."). Key file `<key>.txt` at the site root (`INDEXNOW_KEY` in `src/seo.py`).
- **Publish stuck on "git pull refused"** (23 Nov 2026): the build writes `src/quiz_weeks.json` and `src/added.json` on the PC, and when main changes the same file the pull stops and nothing goes live. `publish.ps1` and `weekly-email.ps1` now run `git checkout -- src/quiz_weeks.json src/added.json` before pulling (commit those files to main as usual). If the site looks stale, read `_work\publish\publish.log` first.
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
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

Every workflow job has `continue-on-error: true`, except the three (`deploy.yml`, `live-check.yml`, `weekly-email.yml`) that open ONE issue for Ifan with `tools/tell_ifan.sh` on a real failure. On the PC, `_work\jobs\tell-ifan.py` does the same, at most once a day per problem. Release check result: the "Release check result" commit status. Archive: "Emails from GitHub", "The release check".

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

**What the PC folder holds (28 Nov 2026), keep all of it:** `_work\publish` (publish task, `site` copy, IndexNow state), `_work\jobs` (jobs, `clone`, logs), `_work\daily`, `_work\email`, `_work\audio` (the whole folder is uploaded to the audio site, so never remove a part of it), `_listen\pages.json` (Listen), `.cache\cards` (share pictures), `.wrangler` (Cloudflare sign-in). Folder tools can list the PC but not delete: deletes go through Remote Control, to the Recycle Bin, after Ifan's yes. Ifan's own files in `D:\Website` outside the clone are his: leave them.

---

## New skills

### Never .capitalize() visitor text (29 Nov 2026)
- Python `.capitalize()` lowercases everything after the first letter ("river Taf" became "river taf" in search). Use `s[:1].upper() + s[1:]`.
- Topic "Start With These" links only show if the page is in `TITLES`; event pages go in `_GENERAL` in `src/refpages.py`.

### Archive links never wrapped twice (29 Nov 2026)
- `src/linkfix.py` MOVED now runs as one regex pass, longest address first, skipping any address already inside a `web.archive.org/web/<digits>/` copy. Replacing one by one wrapped the UCL stone links (database/ prefix) inside a second archive copy.
- Check: `grep -c "/web/[0-9]*/https://web.archive" _site/en/places/stilltud-church.html` gives 0.

### Print one plan, keyboard games (29 Nov 2026)
- A print button with `data-print="day"` prints only its own `<section>`: the click handler in build.py adds `print-me` to the section and `print-one` to body until `afterprint`; print CSS hides other sections and shows its hidden `h2.vh` as the heading (Conwy day plans).
- Games in `src/static/play.js`: a `role="status"` line outside `root` (it survives re-renders) reads out results; Word Pairs puts focus back on the card just played; Where in Wales reads the marker's grid square (A–F, 1–7).
- No harp emoji exists (🪕 is a banjo): the telyn card uses a small inline SVG harp.
- On This Day: a feast row linking `person-<id>.html` also stands in for that saint's plain entry (no duplicate).

### Site-search words in GoatCounter (29 Nov 2026)
- `src/static/search.js` `logQ()` sends `search: <words>` as a GoatCounter event (lower-cased, trimmed, max 60 letters) 1.5 s after typing stops, on Enter or on a result click; once per term per page view, nothing about who.
- See them: GoatCounter dashboard, type "search" in Filter paths. Privacy line on /en/about and /cy/about.

### Audit fixes of 29 Nov 2026: four small tools
- Census in the family-history finder: `data-every="10"` on a record makes only its exact years match; other years show it under "nearby" with "Nearest: 1901 and 1911" (`src/family.py`).
- A battle linked from a place where it wasn't fought: add it to `CONNECTED` in `src/battlepages.py` (own label, "Events connected with this place").
- A second special-dates plan on a day out: `DECEMBER` in `src/visitplan.py` (same shape as `WINTER`).
- Source chips work without scripts: `cites.chip()` adds a `<noscript>` link per source; quiz-sheet tradition notes are `QUIZ_TRAD` in `build.py`.

### Bookshop.org buy links (29 Nov 2026)
- In-print books get a "Buy the books behind this page" card above the reference list: add a line (author part, exact refs title, ISBN-13) to `BOOKS` in `src/bookshop.py`.
- Links are `https://uk.bookshop.org/a/18907/<ISBN>` (18907 = Ifan's affiliate ID); `rel="sponsored"`; the card says the site earns a small amount.
- Bookshop.org blocks the cloud (403), so check new ISBNs some other way (ISBN-13 check digit at least).

### Ten-minute top-ups: check which person an id means (29 Nov 2026)
- Some ids are not who the name suggests: `person:gwalchmai` is Arthur's nephew Gwalchmai ap Gwyar; the poet is `gwalchmai-ap-meilyr` (see `src/people2k.py`). Read the built page (`page.py people/<id>`) before briefing helpers.
- Event keys are the exact title in `src/events2.py`/`data.py` (`event:Urien besieges Lindisfarne`, lower-case b), not the Title-Cased h1.
- Battle titles in `src/seo_gsc.py` use the page's slug (`battle-korea.html`), not the battle id (`korea1951`).

### Checking every Google page's title against its searches (29 Nov 2026)
- Union of all Search Console pages: `notes/searchconsole-latest.json` plus the weekly copies in the project folder `search-reports/data/` (the site began showing ~16 Nov). Build once, read each page's `<title>` and description from `_site`, flag: no sentence end (Google cuts "…"), under 80 characters, bare "Name · History of Wales", and searches whose words are not in any title.
- Searches in Cymraeg for English pages (Cas-gwent, Aberdaugleddau): put the Welsh name in brackets in the English title. Leave good titles alone (core update: no churn). New batch at the end of `src/seo_gsc.py` (T12/D12/TC12/DC12).

### Reordering the Menu and phone bottom bar (29 Nov 2026)
- Phone bottom bar: `tabbar` in `nav()` in `build.py` (the `tab(...)` calls, left to right). Menu big list and the home words band: `NAV_BIG` order; old top-bar order: `NAV_TOP`.
- Swap all three together so phone and PC agree (Timeline now before The Twelve Ages). Home cards (`index` cards) are Ifan's own order: leave them unless he asks.

### Finding why Google traffic fell (28 Nov 2026)
- First rule out faults: `curl -A Googlebot` a page (200, canonical, no noindex), robots.txt, sitemap.xml; in the built-in browser search `site:historyofwales.cymru` and an exact quoted sentence (indexed if it comes up).
- Then search "Google core update <month> <year>": the Nov 2026 core update (10–24 Nov) explained the 20–24 Nov drop.
- Measure repeated text Google reads: strip tags, count lines that appear more than once (script in the thread; Waldo Williams was 77% repeats).
- `cites.render()` now writes each source card once per page; later chips point at it and `site.js` moves the card beside the chip that opened it.

### Knowing a publish went live (28 Nov 2026)
- Each PC upload carries `/version.txt` (commit, time); `publish.ps1` writes `_work\publish\status.json` (result ok/nothing-new/failed/skipped, plain message, last good upload). Repo copy of the script: `tools/pc_publish.ps1` (copy changes to the PC with the folder tools).
- A lock older than 50 minutes, or whose run has gone, is cleared by the next run (a stuck run is stopped). 28 Nov: a run killed at 7:13 PM blocked 8 and 10 PM.
- `python3 tools/publish_watch.py` says if anything merged before the last xx:00 is not live, or nothing uploaded for 26 h. A scheduled task (trig_01By5ftLdTQxQhTPTBF79zi5, xx:50 UK, 7:50 AM to 11:50 PM) runs it in the "Alert me when a publish fails" thread, which tells Ifan once per problem, and again when fixed.

### Changing how often the PC publishes (28 Nov 2026)
- The timing lives only in the Windows Task Scheduler task "History of Wales publish" (Triggers, Edit, "Repeat task every"); `publish.ps1` has no hour rules, so nothing in the repo needs changing. Now every 1 hour from 00:00.
- Ifan can change it himself in Task Scheduler; from the cloud it needs Remote Control (`schtasks /change /tn "History of Wales publish" /ri 60`). The PC jobs route can't run arbitrary commands.

### Second audit of 28 Nov: year finder, hill walks, 3D in Browse (28 Nov 2026)
- Family-history finder: slider in single years plus a number box; records covering the year first, near ones (±10) under their own label (`src/family.py` JS).
- Hilltops you walk up: `PARK_AT` in `src/visitplan.py` sends the drive and Directions to the car park; the stop's note (src/visit.py) names the path and time.
- A ready-made day still late after `CLOSES`: every order of its stops is tried; the in-time one keeping most of the planned start wins.
- Ifan's 3D models go into the search index (`R3D.ready()` in `search_index()`), so Search and Browse Everything list them.
- Family trees: never fade other names with opacity (fails 4.5:1); light the chosen line with gold borders and thicker joining lines.
- A new cathedral page: text in `src/place_long_cathedral_<x>.py` (add to `CATHEDRALS` in place_long.py), map entry in places3.py, card in `GROUPS` (churches.py), `V(...)` in visit.py, picture in photos.py + pictures.py `PAGE`. Cadw's full listing report (cadwpublic-api …/FullReport?id=N) loads from the cloud; Coflein does not.

### Audit of 28 Nov: lost scan lines, winter endings, map search (28 Nov 2026)
- Lost lines in a Library text: diff its words against the scan's `_djvu.txt` (difflib on 5-letter word stems) and put back only the runs the scan has and the page lacks; fix glued words by hand (Richard of Cirencester got 884 words back).
- A ready-made day's winter version can have its own heading: a 4th item in `WINTER` (src/visitplan.py). Check each stop's winter hours on the operator's own page; a stop that opens late (Carew, 11 AM) must not be first.
- One-place entry wording: add a key to `ENTRY` in both src/visit.py and src/visitplan.py (e.g. "estate" for Chirk). A part's own note above its text: `PART_NOTES` in src/library.py.
- castles.js serves both maps: the search box is a combobox, "no match" is a separate status line. Never reuse a name (`pick`) for a var and a function in one scope.

### Moving strips: never move on a mouse press (28 Nov 2026, home words band)
Clicking a link focuses it; the band's `focusin` slid that word to the left, so the click landed on another word. Only bring a word into view when it `:focus-visible` (Tab key). Test: hover a moving word, press, measure its box before and after (`mouse.down()`), it must not move and the click must open that word. The band's words come from `NAV_BIG` (Home first), so it always matches the Menu.

### Newcomer review fixes (28 Nov 2026)
- Same-name places: a town's `geo` in `src/ref_towns.py` beats `src/towns_geo.json` (GeoNames gives the first "Newport" it meets); name boxes for a qualified name go in `PARTS` (`src/namemeaning.py`). Name matching in `townpages.py` and `mentions.py` skips a name followed by a capital word ("Clydach" in "Clydach Vale").
- Search: whole words score most; 3-letter words inside names score little ("glo" vs Glodrydd); subject words have aliases (`mining` → coal); when fewer than 12 pages have every word, pages missing one word follow.
- Library language tags come from the parts (`lang_tags()`): each original language, then "English translation" or "English beside N of M parts". Starters are checked against both archive.org scans (`_djvu.txt`), keeping old spellings.
- Topic guides: "Start With These" sits before any long MORE story, Key Moments link to event pages (`EP.href`), jump chips to People/Key Moments/Places. Browse everything keeps `?q=` in the address.
- Phone header: `em` media queries (`max-width: 24em`) so a bigger text setting counts; test it with CDP `Page.setFontSizes` in Playwright. Every multi-page What's New line needs a `GROUPS` entry in `src/whatsnew.py`.

### Paid services: cost first (28 Nov 2026, Azure Speech)
Azure billed £222.94 for November Speech (about £84 covered by credit; the 14–16 Nov recording was not), £138.62 charged on 28 Nov. Before any paid run, work out the cost from the characters to be read (Neural voices are billed per million characters) and get Ifan's yes to that sum; `max_pounds` in `tools/listen_request.json` caps a PC run. Safer: Azure's free F0 tier (500,000 characters a month), and a budget alert (Azure portal, Cost Management, Budgets, £20, email). A refund is asked for in the portal under Help + support. All recording is off until Ifan says (`wait_for_5min` true, Monday task off).

### Tidying the notes and the PC folder (28 Nov 2026)
Move old "New skills" entries word for word to the end of `notes/skills-archive.md` with a script (never by retyping), then add index lines with their new line numbers. In `TODO.md` drop jobs already done (check memory and `notes/master-list.md`) and work folders that no longer exist on the PC (`device_list_dir` on `_work`; a recursive listing of `_work` is too big, list one folder at a time).

### Topic guides to ten minutes (28 Nov 2026)
- Topic guides (/en/topics/<id>) are not a `five.py` kind. Add `src/ref_topics_ten<date>.py` with `MORE_TEN["<id>"] = dict(en, cy)`; `src/ref_topics.py` loads every such file after `MORE_GSD`. New sources go in the CITES of a `five_ten*` file.
- Old-text companion intros: a new `src/textintro_ten<date>.py` (INTRO[id], at=N). Fix a clashing generic note with a per-id replace in `src/welshtexts.py` (as for Gwalchmai, Evan Evans 1764).

### Welsh words in a 3D viewer, winter days, book scan habits (28 Nov 2026)
- **3D viewer in Cymraeg:** put the model's Welsh in `tools/recon_cy/<id>.json` (`text`: exact English → Welsh, for stop names and words the viewer writes in; `attr`: aria-labels; `html`: element id → whole Welsh inner HTML, for notes and help), then `python3 tools/add_recon.py --cy <id>`. It shows when the viewer is opened from a /cy/ page or with `?cy`.
- **Winter weekday day out:** `WINTER` in `src/visitplan.py` gives an area a second day (stops open Mon–Thu in winter, each once), with its own times and map links; `CLOSES` keeps early-closing stops in time.
- **One book's scan habit:** `BOOK` in `tools/library/mend_garbles.py` (e.g. "(" for the old ỽ in Cyfraith Hywel); check every change in its line first.

### Updating all of Ifan's 3D at once, and testing on the PC (28 Nov 2026)
- Which changed: md5 of each `outputs\<id>.html` (first 10 hex) against `var V = "…"` in `src/static/recon/<id>/index.html`; then `python tools/add_recon.py <outputs> <id>` for each. No `<id>-preview.jpg`? Stage the html with the best stop picture renamed to it (Cwmhir: precinct).
- Viewers that work out a stop's fov first and set it later (Strata Florida, Cwmhir) get the phone widening from a new fallback in `fix_stops`; aim for 4 changes (Caerphilly stays at 2).
- On the PC, Node has no Playwright: a shim `module.exports=require('<Python312>/Lib/site-packages/playwright/driver/package')` in `nm/playwright/index.js` with `NODE_PATH=nm` runs `recon_stops_test.js` with the browsers already in ms-playwright.
- On Windows a `_work` clone can get CRLF files from the system Git config: set `core.autocrlf false`, then rewrite only the `w/crlf` files from HEAD (`git ls-files --eol`) before editing, or the build's 3D fingerprint check stops. `add_recon.py` now always writes LF.

### Second OCR for a book with only one scan (28 Nov 2026)
`tools/library/reocr_garbles.py <book> <archive.org id>` finds each bracket-garbled word ("])lace") on its page by the scan's `_hocr_searchtext.txt.gz` + `_hocr_pageindex.json.gz`, reads that page image (`/download/<id>/page/n<N>.jpg`) again with Tesseract (`apt-get install tesseract-ocr tesseract-ocr-cym`; eng or cym) and takes the new word only when 2+ neighbours match on each side and it is a known word (Welsh: already in the Library's Welsh). Check the log by hand: about 1 in 20 lines up wrong (SKIP/HAND in the script).
Gotchas: set `OMP_THREAD_LIMIT=1` (two Tesseracts at once took 30 min a page, not 5 s); archive.org's `_hocr` is the same old ABBYY reading as `_djvu.txt`, not a second one. Tesseract's medieval Welsh is too rough to print whole pages from (Purdan pp. 334–335 left out).

### Voice trial on free allowances (28 Nov 2026)
- `tools/voice_trial.py` reads `tools/voice_trial_en.txt`/`_cy.txt` (full of Welsh names) with ElevenLabs, Azure F0, Google and Polly, each only if its key is in the PC's user env (PC job `voicetrial` -> `_research/voice-trial`). ElevenLabs is skipped if its free characters run short. Polly uses its own `POLLY_*` key names, so it never picks up another AWS key.
- Free voices in the cloud: `pip install kokoro-onnx piper-tts` (Python 3.13 can't install `kokoro`). Models come from the kokoro-onnx GitHub release and rhasspy/piper-voices (Bangor's `cy_GB-bu_tts`).
- Chosen (Ifan, 28 Nov): English `azure:en-GB-AdaMultilingualNeural+cy2` (Welsh names marked Cymraeg), Cymraeg `azure:cy-GB-AledNeural`, on the FREE F0 key only: `make_listen.py` reads `AZURE_F0_KEY`/`AZURE_F0_REGION`, never the paid key. F0 = 500,000 characters a month, 20 requests a minute, so ONE shard; `"max_chars": 85000` a weekly run (SSML is ~1.28x). Recording stays locked (`wait_for_5min`) until Ifan says go.
- Never print a service's raw error text into a report that gets pushed: AWS errors can quote the key (Polly, 28 Nov). Print the error code only.
- Lesson (16 Nov): never say a run was free from the credit alone; check Azure Cost analysis first. The "covered" recording cost £138.62.

### A new dam or reservoir page (28 Nov 2026)
Add its map entry, links, people and picture to `src/dams.py` (places3.py and pictures.py read it), its fuller text to a `src/place_long_<era>_*.py` file (the era must match the map entry), and a `V(...)` line in `src/visit.py`. Pictures: the cloud gets 429 from Commons, so put the searches in `tools/commons_research_in.json` and a `research` job in `tools/pc_jobs.json`, then pull the PC's results. Tick the place in `notes/dams-reservoirs-todo.md`.

### A hub page in the Menu (28 Nov 2026)
Copy `src/damshub.py` (setup(globals()) + page(), cards at the top with `see_pic`, story below with `prose_bi`): import and `setup` it in build.py beside `overseas`, add `pages["x.html"] = M.page()`, put the link in `NAV_GROUPS` and the footer `explore` list, its section prefix in `src/menuon.py` BIG, a line in `SECTION_LINES` (src/refpages.py) and a picture in `src/pictures.py`. A new dam page joins the hub by adding its id to `damshub.PLACES`.

### Old voyages and travel books as sources (28 Nov 2026, pen gwyn and David Samwell)
Hakluyt's Principal Navigations (MacLehose reprint, 1903–05) is on the Internet Archive with full text: `principalnavigat08hakl` (Newfoundland, Gilbert 1583), `principalnavigat11hakl` (Cavendish, Drake); fetch `https://archive.org/download/<id>/<id>_djvu.txt` and grep, then find the voyage's heading a few hundred lines up. Herbert's travels: `bub_gb_hNn7DbdAKVAC` (1638), `b30322996` (1677). Commons' API often answers 429 to plain curl: send a User-Agent naming the site and retry later; `Special:FilePath/<name>` (302 = the file exists) checks a name without the API. `python3 tools/fetch_photos.py` after a build worked from the cloud on 28 Nov (3 photos, no Actions run needed). Before writing about a person, grep `src/people*.py` for `P("slug"`: Hugh Myddelton turned out to have a full page already.

### A new long read from facts the site already holds (28 Nov 2026)
For a place the site already covers (e.g. Llanwddyn), grep `src/` for its cite keys (place, town and event pages) and reuse them, so only the new facts need fresh sources. Wire a story module like `src/llanwddyn.py`: STORY into `src/features.py` STORIES, REFS into build.py `REF.REFS`, CITES into `src/cites.py`, a Welsh slug in `routes.CY_NAMES`, its id in a build.py long-read group, and both lists in `src/related.py`.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Town pages: a twin-named town does not take the other town's people (28 Nov 2026)
- `_names()` in `src/townpages.py` no longer uses an English name with a county in brackets ("Newport (Pembrokeshire)"): the bare "Newport" had pulled W. H. Davies, Michael Sheen and the Chartists onto Trefdraeth. Add any real extra names to `TL.ALSO`.
- Samuel Lewis's 1849 Wales dictionary has no Monmouthshire: for Rhymney, Bedwellty, Tredegar and the rest use his Topographical Dictionary of England (1848) on British History Online (`topographical-dict/england/pp…`).
