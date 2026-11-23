# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 40 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours from 00:15 UK when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- **The weekly email is sent from the Mini-PC too** (20 Nov 2026): task "History of Wales weekly email", Mondays 07:00 UK, runs `_work\email\weekly-email.ps1` (pull, `CARDS=0` build, `tools/weekly_email.py` to Brevo list 3 from `hello@historyofwales.cymru`; log `email.log`). Key: Windows user env var `BREVO_API_KEY` (restricted key "Mini-PC weekly email": Email campaigns All, Contacts Read; expires 20 Nov 2027 or after 90 days unused). Sends only on a Monday, once (`last-sent.txt`). Test to one address: `powershell -File _work\email\weekly-email.ps1 -TestTo you@example.com`. PC must be on and logged in. Python code must avoid Linux-only `strftime` codes like `%-d`.
- **IndexNow (Bing etc.) runs from the PC publish** (20 Nov 2026): after each upload `publish.ps1` runs `tools/indexnow.py <site> --state _work\publish\indexnow-sent.json`, which sends only pages whose fingerprint changed since the last good send (lists of up to 10,000; no state file = every page). Delete that file to resend everything. Result is in `publish.log` ("IndexNow: ..."). Key file `<key>.txt` at the site root (`INDEXNOW_KEY` in `src/seo.py`).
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

### Keeping an author off the Books and authors shelf (23 November 2026)
The shelf (books-and-authors*.html) gathers every page's reference list. To keep an author's books off it but still on their own person page, add the name exactly as written in the refs to `OFF_SHELF` in build.py (now: Rowland Jones, who called the Welsh Celts).

### Fixing faults in a 3D court from screenshots (Llys Rhosyr, 23 November 2026)
- Shoot views straight from the 3D: serve `_site`, Playwright with swiftshader, `LLYS3D.view(x, y, z, lookX, lookY, lookZ, fov)` (the first view after start is lost to the opening fly-in: shoot a dummy first). `LLYS3D.pick(nx, ny)` names the material under a point; to find a stray piece, list the vertices of each scene mesh inside a box.
- Flicker (z-fighting) comes from two faces in the same place: the voussoir ring and the wall over an arched door, a footing's end and a doorway's side, a zero-height box over a full-height gap. Move one 1 to 3 cm, or don't make it.
- Curved faces of an extruded arch: set their texture by angle times radius (and depth), or the stones stretch. Furniture: `chair()` and `trestle()` build real joinery; metal with high `metalness` and no reflections draws black, keep iron near .35.
- A light at the height of a table top leaves the top black: raise it. Retake the stop pictures with `tools/court_stills.js ... llys` afterwards.

### Deep-link sub-headings and link buttons in long text (23 November 2026)
`prose()` (build.py) now takes `"### Heading {#anchor}"` (an h3 with a fixed id, same id in EN and CY, not in "On this page") and `"-> page.html#anchor | words"` (one link button inside the text). listen.py skips the link lines. Used for the Newport Rising "What the records tell us" section and its cross-links from A nation of protest and the Westgate. Hansard 1839 is at api.parliament.uk/historic-hansard (take slugs from the sitting index); Gwent Archives' Chartist guide PDF and People's Collection Wales "Newport Chartists vol./p." pages hold the trial papers.

### A printable form inside a long read; sites that block robots; phone overflow (23 November 2026)
- Ready-made HTML at `!! key` in a long read: set `x["figs"]["key"]` in `story_page()` (build.py), never in FIGS (pictures.py expects tuples). Print button: `data-print="1"`; `break-before: page` in `@media print` puts it on its own sheet (peace petition record, src/peace.py).
- library.wales and peacepetition.library.wales give 403 to curl: confirm their help text from search-result snippets, and say so in the source file's notes.
- Long reads wider than a phone: `.prose` grid needs `grid-template-columns: minmax(0, 1fr)`, and long source chips wrap on phones (`.cite` in src/cites.py).

### Home hero and words band tidy (23 November 2026)
The words band is MARQ in build.py (one row now; the gold MARQ2 row is gone): six Menu headings, each with a picture class `.mq-<key>` in v6.css that reuses a `src/static/mq/*.webp`. Hero gap under "Cymru" and intro size are the last block of v6.css. To check CSS only, append the changed rules to `_site/site.css` and screenshot, no rebuild.

### Top bar in A to Z order, per language; finding pages missing from Menu (20 November 2026)
`NAV_TOP` in build.py is the top bar (English A to Z); `NAV_TOP_CY` gives the Welsh order (Welsh alphabet: ch after c, ll after l). Each item is an `<li class="l-en">` or `l-cy`, so each language page keeps only its own row. To find section pages not reachable from home, top bar or Menu: list `_site/en/*.html` and check which are not linked from `_site/index.html` (the Menu is on every page). Check the bar at 1120 px in both languages (no wrap).

### Offline page, Welsh map labels, page-specific mistake link (20 November 2026)
`sw.js` `offlinePage()` builds a small bilingual "not saved for offline reading" page (retry button, home, the last 40 saved pages) instead of showing the home page. Attribute labels take `English‖Cymraeg` (split per language by `welshpages.attr_lang`); SVG `<text>` uses two elements with class `l-en` / `l-cy`. The footer's "Report a mistake on this page" is a mailto with `data-report`, so `site.js` fills in the reader's real address.

### Telling real review problems from text-extraction artefacts (20 November 2026)
Outside reviews often read the page as plain text, so "54.4%54.4%", "C y m r u" and run-together links appear. Fetch the live page (`curl -s https://historyofwales.cymru/`), drop the `l-cy` spans, strip tags, and grep for the quoted words; then look at the markup itself (aria-label, role="img", `<title>`). Only change what is wrong in the markup or the words. A stale date or old wording the reviewer quotes usually means they saw an old cached copy: compare with the live `data-md` date first.

### Third outside review: ids, titles, offline, planner (20 November 2026)
- `build.py` `unique_ids()` makes repeated ids on a page unique (name-2…) and prints how many pages had them; `unique_titles_en()` gives clashing English titles their h1, ", saint" or ": the text".
- `welshpages._cy_bread()` puts Welsh addresses and names in a Welsh page's breadcrumb data. Welsh "Spotted a mistake?" emails get Welsh subject and prompts in `site.js`.
- `sw.js`: offline home-page fallback only for pages, data fails plainly; page cache capped at 300. Newsletter says "couldn't confirm" when Brevo's answer can't be read.
- Planner: a long visit across lunchtime gets lunch first (`visitplan.py` and `visitplan.js` together).

### Checking old books for "Celt" through the PC, and a long read of witnesses (20 November 2026)
- archive.org is refused from the cloud: write a search-and-count script (`advancedsearch.php`, each hit's `_djvu.txt`, regex `celt|kelt…` with 90-character samples into `summary.json`), put it in `_work\<job>\` with `device_commit_files`, and have Remote Control run it and push the texts you need to a throwaway `claude/<job>-research` branch.
- Read the samples, not the counts: OCR hits like "Celtrensis" (Chester) or "celtbrem" are not Celts. A book that calls the Britons or their church Celtic is named as a source with its scan link, never put in the library; clean ones too big for a text go on the `SCANS` shelf (src/library.py).
- Haddan and Stubbs vol. I (1869) and Giles's Historical Documents (in the library) hold every early witness to the British church in its own Latin or Greek: check a church-father claim there (`src/firstchurch.py`).

### Five-minute top-ups for pages found on Google (20 November 2026)
- Five minutes = 1,100+ words by `short_reads.words` on the built EN page (`round()` rounds 4.5 down). Measure a sample: `python3 -c "import sys; sys.path.insert(0,'src'); import short_reads as s; print(s.words(open('_site/en/towns/x.html').read()))"`.
- New top-up files the loaders already list: `town_more_5min.py`, `event_more_5min{,_b}.py`, `person_more_3min_e.py`, `realm_more_3min_c.py` (cite prefixes t5-, e5-, j10-, p5-, r5-). A place may be grown once only: append with `GROW[id]["en"] += [...]` at the end of its file.
- A `person_more_*.py` ADD entry can now carry `figs={...}` (same tuple as person_long) and use `!! key` lines; the loader merges them into the page (Owain Myfyr, `person_more_revival_b.py`, 20 Nov).
- WebSearch with `allowed_domains` (coflein, cadw, rnli, peoplescollection, british-history, biography.wales, library.wales, council sites) gave checkable facts; bbc.co.uk is refused as a domain.

### A library book from a flat scan text, and a scan button on a person page (R. W. Morgan, 20 November 2026)
- When the folder tools are refused, have Remote Control push the PC's downloads to a throwaway `claude/<job>-assets` branch under `_research/`, then `git fetch origin <branch>` and `git archive FETCH_HEAD _research/<job> | tar -x`; never merge it.
- `tools/library/make_kymry.py <djvu.txt>`: one Google scan, no hOCR: blank-line blocks are paragraphs, page furniture dropped, page-split paragraphs joined, `make_english2.Mender` mends, a capital R misread as E/B/H is put back from the other books' words (delete the book's own JSON first, or the Mender learns its slips). One chapter per era.
- A book that argues the Welsh are NOT Celts passes the library rule (Betham, Morgan). A person whose own book is only on the scans shelf gets the "Read it in full" button from `SCAN_TOP` (build.py person_page calls `scan_btn`).

### Every author's books on their own page (20 November 2026)
- `src/author_books.py`: `W[person slug]` = (date, title as published, note EN, note CY, link). Link: `library-<id>.html`, `book-<id>.html`, `text-<id>.html`, `ia:<archive.org id>` or `https://…`; none and 1850 or later gets Buy links.
- `author_books()` in build.py draws the "Books and writings" box after the main part of each person page, oldest first, and adds reading-list books whose author line is the person's exact name (`NOT_AUTO` skips namesakes).
- A book calling the Welsh Celtic may be named there, never put in the library. To add a writer, add one line to `W`; the build warns on a slug with no page.

### Pages for authors from a research run, and a sixteenth person_long file (20 November 2026)
- One fetch script (archive.org `advancedsearch` + `_djvu.txt` with "Celt" and "Cimbri/Cymry" samples, Commons `generator=search` with thumbs) went to `_work\cymryauthors\` by `device_commit_files`; Remote Control ran it and pushed the results to a throwaway `claude/cymryauthors-research` branch (`git archive FETCH_HEAD _research/... | tar -x`). Copy is `/mnt/project-files/cymry-authors/fetch_cymry_authors.py`.
- `src/person_long.py` now reads person files up to the `_o` suffix (Betham and Turner in `person_long_industrial_o.py`, James and Collis in `person_long_today_o.py`). A modern author with no free photo can take a picture of the book their work is about (Collis: Lhuyd's Archaeologia Britannica).
- Read the "Celt" samples before shelving: Turner's Vindication speaks of "the Celtic population of Gaul and Britain" (scans shelf + `SCAN_TOP`), Pughe's 1803 grammar has no "Celt" at all (dictionary shelf).

### Real-reader stats from GoatCounter (20 November 2026)
- `tools/goatcounter_stats.py` reads the GoatCounter API (pages, referrers, countries, events) with the read-only key in the PC's user env var `GOATCOUNTER_TOKEN` (never in git).
- The cloud is blocked from goatcounter.com: ask the PC with `tools/pc_jobs.json` job `stats` (returns `notes/goatcounter-latest.json`), or run the tool by Remote Control. Details: `notes/goatcounter.md`.

### Reading blocked sources through the PC's built-in browser, and a long read that answers an article (20 November 2026)
- When the cloud cannot reach a site (Perseus, LacusCurtius, arXiv, university portals), open it in the built-in browser on Ifan's PC (`Claude_Browser` tools) and pull the text with `javascript_tool` (`document.body.innerText`, slice around a key word). arXiv papers have a readable `arxiv.org/html/<id>` page.
- Wiley and some university file stores sit behind a robot check: never try to pass it. Take the abstract, licence, pages and reference list from `api.crossref.org/works/<doi>`, and say on the page that the case is given from the author's own summary.
- Pattern (story-pytheas, `src/pytheas.py`): the claim told fairly in the author's own words, then the ancient text quoted in Greek/Latin with a translation, point-by-point answer, the one allowed "Other historians may see it differently."

### Search Console numbers from the PC (21 November 2026)
- `tools/searchconsole_stats.py` reads Google Search Console (impressions, clicks, place, searches, pages) with a read-only service-account key kept only on the Mini-PC (`%USERPROFILE%\.secrets\historyofwales-searchconsole.json`). It signs Google's token itself, so no pip installs.
- From the cloud: `tools/pc_jobs.json` job `search` (PC `_work\jobs\pc-fetch.ps1`) returns `notes/searchconsole-latest.json`. Setup and new keys: `notes/searchconsole.md`.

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
- Fix rougher than 2 km: still used, with a plain note to type a town instead. Nearest Welsh town over 35 km away: starts from that town and says so. Refused, off or too slow: a message saying how to turn Location on.
- Test with Playwright `newContext({ geolocation: {latitude, longitude, accuracy}, permissions: ['geolocation'] })`; no permissions = refused.

### Naming the Welsh region beside a bare area (23 November 2026)
- "South-east Wales" / "y de-ddwyrain" etc. get the region once per paragraph: (Gwent and Morgannwg / Gwent a Morgannwg), (Dyfed), (Gwynedd), (Clwyd). Welsh mutations count: ne-, dde-, ngogledd-, ogledd-.
- Skip it when the paragraph already names a place or kingdom there, in directions (to the, from the, a wall or corner), headings, quotes, source titles, and when it means Britain, Cornwall/Devon or the Old North.
- Script used: regex scan of `src/**/*.py` with those filters, then a hand check of every bare "the south-east" before writing (218 added on 23 Nov).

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

**Moved from New skills (19 November 2026)**

- Site search: what you typed comes first (18 November 2026): lines 1435–1437
- "Read the poem in full" and phone button spacing (18 November 2026): lines 1439–1442
- Checking sources the cloud can't open (18 November 2026): lines 1444–1447
- Scanning slips in the library's English (18 November 2026): lines 1449–1453
- Leaner notes files (18 November 2026): lines 1455–1456
- Realistic 3D courts: the Dinefwr trial (18 November 2026): lines 1458–1462
- Court 3D kit pieces (18 November 2026): lines 1464–1466
- Photo-real courts in Blender (18 November 2026): lines 1468–1471
- Whole poems on pages that had only a guide (18 November 2026): lines 1473–1479
- Chip rows that stack on phones (18 November 2026): lines 1481–1482
- Y Seint Greal in the library (18 November 2026): lines 1484–1487
- Hengwrt MSS. vol. II in the library (18 November 2026): lines 1489–1492
- Filling gaps in the People section (18 November 2026): lines 1494–1498
- The Four Ancient Books (Skene 1868) in the library (18 November 2026): lines 1500–1503
- The Iolo Manuscripts (1848) in the library (18 November 2026): lines 1505–1508
- Manuscript page images (18 November 2026): lines 1510–1514
- Drowned valleys: a draft long read, Commons pictures without downloads (18 November 2026): lines 1516–1519
- Person pages that point to each other (18 November 2026): lines 1521–1524
- Every page a three-minute read (18 November 2026): lines 1526–1531
- Reading blocked sources in full through the PC (18 November 2026): lines 1533–1534
- Finding a proper source for a famous fact (18 November 2026): lines 1536–1537
- Finding battles the list is missing, from the Brut (18 November 2026): lines 1539–1542
- A year-by-year table and a pin map in a long read: the Eisteddfod (18 November 2026): lines 1544–1547
- A page for every Welsh saint (18 November 2026): lines 1549–1553
- English-only books in the library (18 November 2026): lines 1555–1559
- Clean early printed books from EEBO-TCP (18 November 2026): lines 1561–1565
- Iolo's Barddas, Cyfrinach y Beirdd and Dagrau yr Awen (18 November 2026): lines 1567–1571
- Enwogion Cymru: a dictionary from two scans (18 November 2026): lines 1573–1576
- Cymru Fu (1862) in the library (18 November 2026): lines 1578–1580

**Working together**

- How Ifan works, hero and logo spacing, hero words, short opening screen on computers: lines 1427–1434

**Moved from New skills on 20 November 2026**

- 3D tour pictures always match the 3D (19 November 2026): lines 1582–1585
- Listen audio host (19 November 2026): lines 1587–1591
- Gaps between buttons that wrap (19 November 2026): lines 1593–1595
- Buttons readers can't miss; "All" chip first (19 November 2026): lines 1597–1599
- Book lists grouped by kind, oldest first (19 November 2026): lines 1601–1604
- Reader-journey checks from the outside review (19 November 2026): lines 1606–1610
- Books kept as scans get a "Read it in full" button too: the Welsh dictionaries (19 November 2026): lines 1612–1615
- A long read when the sources' own sites are blocked: the sun stones (19 November 2026): lines 1617–1620
- A long read that answers Ifan's question with the evidence: Wales against Rome (19 November 2026): lines 1622–1624
- A science long read that backs up a Welsh tradition: where the first Britons came from (19 November 2026): lines 1626–1629
- Google Search Console warnings (19 November 2026): lines 1631–1634
- Big "Read it in full" button under the title (19 November 2026): lines 1636–1639
- Two pasted drafts, one new long read and one expanded: the Blue Books and the Welsh Not (19 November 2026): lines 1641–1643
- Wales at War: a draft "topic hub" built as a long read (19 November 2026): lines 1645–1648
- Lost letters: sources the cloud can't reach, without staging (19 November 2026): lines 1650–1653
- Checking Ifan's drafts: the drovers (19 November 2026): lines 1655–1659
- Black Ox Bank: journals without text, and research files pushed from the PC (19 November 2026): lines 1661–1663
- Two pasted drafts made one long read, with a before-and-after map: the Laws in Wales Acts (19 November 2026): lines 1665–1668
- Iron and tinplate: checking a draft's map pins and "places to visit" (19 November 2026): lines 1670–1673
- Wool and flannel: a pasted draft long read with its own pages (19 November 2026): lines 1675–1678
- Two scans of one verse book: Barddoniaeth Dafydd ab Gwilym (1789) (18 November 2026): lines 1680–1683
- Welsh books from the hOCR letter boxes: Hanes Cenedl y Cymry (1861), Seren Foreu (1867) (18 November 2026): lines 1685–1688
- Transcribing a chapbook from page images (18 November 2026): lines 1690–1692
- Sources and a picture through the PC when the cloud is blocked (18 November 2026): lines 1694–1697
- English books read from the page layout (hOCR) (18 November 2026): lines 1699–1701
- Giles's Documents (Latin), Giles's History and Betham in the library (18 November 2026): lines 1703–1706
- A long read where each picture has its markings table: coins (18 November 2026): lines 1708–1712
- Every early inscribed stone: CISP mirror and stone-by-stone photos (18 November 2026): lines 1714–1718
- Videos page and listing YouTube channels (18 November 2026): lines 1720–1723
- Checking old poems quoted in Barddas (18 November 2026): lines 1725–1727
- Technical audit fixes (19 November 2026): lines 1729–1733
- A person's own book as the source (19 November 2026): lines 1735–1736
- A multi-page section from Ifan's drafts (Civil War, 19 November 2026): lines 1738–1742
- A long read built from sources the site already has (Welsh people who changed the world, 19 November 2026): lines 1744–1746
- Researching when the cloud can't open web pages (hill forts, 19 November 2026): lines 1748–1751
- Checking Commons file names and sources when the cloud is blocked (19 November 2026): lines 1753–1755
- 1700s books from two kinds of archive.org scan, and research files through the PC (19 November 2026): lines 1757–1760
- Fact-checking a news article the cloud cannot open (Crymych fort, 19 November 2026): lines 1762–1765

### Phone-only rows in the Menu, numbers without gaps (23 November 2026)
To hide a Menu row on phones only, give its `<li>` class `m-desk` (set in `big_one()` in `nav()`, build.py); v6.css hides `.menu-big .m-desk` up to 760 px. The row numbers on phones come from a CSS counter (`counter(mb, decimal-leading-zero)`), so hidden rows leave no gap. Bottom bar (`tabbar` in `nav()`) is now Search, Timeline, Ages (`index.html#chapters`, `AGES_SVG`), Menu.

### Ages bar above the timeline; a swipe row that widened the phone page (23 November 2026)
`<nav class="tl-ages">` in `src/timeline_section.html`, filled by `renderAgesBar()` in app.js ("Timeline: ages bar") from `ERAS`, so it follows ages12.py. Each tile links to `#era-<id>`; `agesJump()` clears a filter that hides that age, then scrolls; `agesMark()` (called from `setActive`) lights the age you are reading. The coloured strip in the year box (`#dial-bar`) jumps too. CSS in `src/browse.css`. Lesson: a `.vh` (position absolute) span inside an `overflow-x: auto` row escapes the row unless the row is `position: relative`, and on phones that silently zooms the whole page out (check `innerWidth` stays 390 on an iPhone 13). Since then the old age filter row folds behind one "Choose an age" button (`tlPick`) on every screen, not just phones.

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

### Bringing long reads to ten minutes with helpers (23 November 2026)
- Measure with `short_reads.words` on the built page (it counts chip labels too, about 300–500 words over the bare text); aim for 2,300 built words and set `mins` = round(words/220). Old `mins` were set by hand and often wrong.
- Helpers in their own worktrees, grouped so no two edit one file; each merges the thread branch first (worktrees start on an old base). A module with no `CITES` needs one plus an import in `src/cites.py`, or put keys in a new `src/proper_<name>.py` (loaded automatically).
- Grep existing cite notes first: most claims already have a key. Rewrite in place so the read flows; fold add-on blocks (e.g. `event_more_*` ADD) into the main text.
- Revert `src/quiz_weeks.json` after a build. Only one build at a time (memory).
