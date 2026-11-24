# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule, Ifan 10 and 24 Nov 2026): always, in every thread,** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 20 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

## Every skill by topic (where to find it)

One line per topic: **here** means a section of this file; anything else is an archive entry name (find its lines in `notes/skills-index.md`).

- **Domain, DNS, email address:** DNS at Cloudflare, 123-reg is only the registrar (here, Publishing); "Custom domain", "Email address" (ImprovMX in, Brevo out, one SPF line).
- **Publishing:** the PC publishes `main` every 2 h on the hour; publish at once with `schtasks /run`; IndexNow; stuck "git pull refused" (here, Publishing). Older: "Cloudflare Pages", "Publishing without GitHub Actions", "GitHub Pages via GitHub Actions", "Moving to a new repository".
- **The Mini-PC:** PC copy and its 6 PM update (here); jobs pushed from the cloud with `tools/pc_jobs.json` (here); scheduled tasks need a PowerShell line from Ifan (here, New skills); Remote Control for git and long runs; reading blocked sites through its built-in browser ("Reading blocked sources through the PC's built-in browser").
- **GitHub Actions and emails:** Actions off since 18 Nov; manual workflows only; `tools/tell_ifan.sh` for one issue on a real failure (here).
- **Readers and Google:** GoatCounter and Search Console numbers through PC jobs, weekly Monday report (here, New skills); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Google Search Console warnings", "Checking page-not-found errors".
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, moving a section, the Menu groups, the red "you are here" item (here); "Old addresses forward to the new ones".
- **Building and checking:** `CARDS=0 python3 build.py`, Windows-safe code (here); five-minute build check ("Five-minute build check"); release check ("The release check"); phone screenshots through a local server ("Phone screenshots need a local server"); repeated wording, Cysill, LanguageTool (archive).
- **Writing pages:** the checklist (here); long reads, person, event, place, battle, saint and castle pages, five- and ten-minute top-ups (archive, "Moved from New skills"); sources beside claims ("Sources beside the claims"); no Wikipedia.
- **Pictures:** Commons, Geograph, old-book engravings, museum photos (here); tall pictures without black bars (here); "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page".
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

### The mega menu and the new home opening (23 November 2026)
- Menu headings live in `NAV_GROUPS` (build.py): the twelve ages, then nine (Ifan 24 Nov 2026): Start Here, People, Topics, Stories and Legends, Places and Maps, In 3D and Pictures, Books and Sources, Language and Learning, Play; 5 to 8 links each. Overlaps share one link (library holds texts, documents links the sources, quiz links the weekly quiz); Books and authors periods live on its own page (a 4th item `"sub"` still sets a link in, smaller). Phones: headings start folded (site.js).
- Home ways in (`src/head.html`): two pill buttons, search box, three slim cards. The intro has no dark box, just a soft text-shadow.
- Phones: the words band (`.marquee`) and timeline age chips are grids two a row, never a sideways strip.
- The words band glides by a GPU transform on `.track` (app.js), never by scrollLeft: scrolling snaps to whole pixels and repaints the picture-painted words, which stuttered (Ifan, 23 Nov).
- Night grade: castle stone `color` cooled (0.8, 0.85, 1.0), crag and moor colours cooled, moonlight on the castle 2.3 at night, and a third finer rock grain (/115) on the mountain crags for crispness.
- Castle hill blended into the land: `RIDGE_A` and the long skirt in the crag part of `tools/land3d.src.js`; rebuild hero3d.js (`npx esbuild`, three 0.160), raise `hero3d.js?v=`, retake `hero-land-*.webp`.
- "Read next on this subject" on every subject page (Ifan, 23 Nov 2026): `read_next()` in `build.py`, called from `page()` for article, profile and place pages. Picks the 3 long reads sharing the most rare names with the page (+ any it links to), then the age card. Skip a page with `_RN_SKIP`; long reads keep their own list (`src/related.py`).

### Move a whole section to a new address (24 Nov 2026)
- Change the folder names in `SECTIONS` in `src/routes.py` (e.g. `"court": ("3d", "3d", "courts")`); every page and link follows.
- Add 301s for the old folder in `redirects()` there: `/en/old` , `/en/old/` and `/en/old/* /en/new/:splat` (Cloudflare splat), same for Welsh.
- Update `SITEMAP_GROUPS` in `src/seo.py`. Build once; check `_site/_redirects` and that the old folder is gone.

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
- `src/menuon.py` runs over every page before the English/Welsh split: it clears any old `class=on` marks, then turns red exactly one big-list item (the section) and one group link (the page, else its list page) plus that group heading. It works on old page names (`court-x.html`), so moves like /en/courts → /en/3d need no change.
- New kind of page: add its name or prefix to `BIG` in `src/menuon.py` (longest prefix wins).

### Scheduled tasks on the PC: Ifan runs one line (23 Nov 2026)
- The PC refuses to let Claude make or change Windows scheduled tasks (even by Remote Control). Write one PowerShell line, e.g. `Set-ScheduledTask -TaskName "History of Wales publish" -Trigger (New-ScheduledTaskTrigger -Daily -At 00:00)` (plus a repeat every 2 h), and give Ifan click-by-click steps: Start, type PowerShell, open it, paste, Enter.
- Running an existing task is allowed: `schtasks /run /tn "<task name>"`. Check with `schtasks /query /tn "<task name>" /v /fo list`.

### Reader numbers and the weekly Monday search report (23 Nov 2026)
- The cloud can't reach goatcounter.com or Google's API, so ask the PC: push `tools/pc_jobs.json` with `"do": ["stats", "search"]`. Within ~20 min it pushes `notes/goatcounter-latest.json` and `notes/searchconsole-latest.json` to your branch (keys live only on the PC: `notes/goatcounter.md`, `notes/searchconsole.md`).
- `python3 tools/search_report.py --out report.md [--prev last-week.json]` turns both into a short plain-words report for Ifan (Mondays ~10 AM): clicks, searches, pages to improve. Google runs ~2 days behind.

### Section pages: the big title is the section's name (23 Nov 2026)
- In `hero(...)` in `build.py` the small line above comes first, the big white title second: a section page passes e.g. `"Legends of Wales", "Chwedlau Cymru", "Legends", "Chwedlau"`. Keep the big title the section's own name, as the Menu says it.

### 360° court pictures load first time, button order (24 Nov 2026)
- Court page buttons (`src/llys.py`, `src/courts.py`): "Enter the court", then "See it as in real life (360°)", then "See it in pictures". The 360° view shows a "Loading…" pill (`.ll-load`) until its picture has loaded, then draws; never draw before `img.onload`, or the first tap shows black.

### Sweeping a phrase off the whole site (24 Nov 2026)
- To take a wording off every page (e.g. "Ifan asked", now banned in page text: his name is only in the "By Ifan" byline), `grep -rn` in `src/`, `tools/` and `src/static/`, rewrite each line in the site's own "I" voice, add the rule to `EDITORIAL.md`, build once and grep `_site` to be sure none is left. Older: "Taking a word off the whole site".

### One master list of open jobs (23 Nov 2026)
- `notes/master-list.md` holds everything still to do, by date, linked from `TODO.md` and `CLAUDE.md`. When a job is done, delete its line; when Ifan asks for something new that waits, add it there.

### Feeds, grouped news and long lists (24 Nov 2026)
- Feed ids: `news_ids()` in build.py gives each NEWS line date+link, and -2, -3 for repeats counted from the oldest, so old ids never change; the build stops on a clash. Welsh feed is `feed-cy.xml` (`feed_xml(cy=True)`); Welsh pages point to it.
- A grouped NEWS line ("Thirty more pages…") lists its pages in `GROUPS` in src/whatsnew.py (addresses like `events/x`); What's new shows them under the line. Page lists for a five-minute batch: the lines that batch's commit removed from `src/short_reads_known.txt`.
- Both Menu controls are links to `browse.html`; site.js turns them into the menu. Picture credits: letter groups (#pc-a) and a filter box.

### Cymraeg and the Cymry on every English page (24 Nov 2026)
`src/cymraeg_rule.py` runs in build.py after the split, before Title Case: on English pages and the data files (data.js, search.json…) it turns the language into "Cymraeg" and "the Welsh" (people) into "the Cymry", with rules that fire only when the words around make the meaning sure (verb + Welsh, in Welsh + punctuation, Welsh word/spelling…). It skips lang="cy", quotes, <i>/<cite>/<blockquote>, source titles and the Library books' own words, like titlecase.py.
The build log gives counts and lists leftover language uses ("Still says 'Welsh'…"): reword those in the source. To try a change fast without a rebuild, run the rules over `_site/en` (fix_page on each file) and diff.

### Finding and closing empty gaps on a page (24 November 2026)
- Measure, don't guess: a short Playwright script prints each block's top and bottom (`getBoundingClientRect` + `scrollY`); a gap is where one block ends well before the next starts.
- Map pages (`/en/sites`, `/en/castles`, `src/castles.css`): the side panel beside the map was taller than the map, so a big gap opened under the map. Now the search and filters run across the top, the side card fills exactly the map's height (absolute inside a stretched `.cm-side`, scrolls inside), and the intro sits in `.cm-intro` straight under the map, full width.
- Phones: tools, map, intro, then the side card, one column. Sections add 112px padding top and bottom on PC, so a page's last section before Further Reading can take `padding-bottom:2rem`.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Fourth site check: scans, long lists, picture overflow (24 November 2026)
- Plain scan mistakes in the Library's English (tbe/tlie, IVIay, "may he he", "in in", "some- what"): `python3 tools/library/fix_scan_errors.py --dry` to see, then without `--dry`. It never touches the translators' wording or the Welsh/Latin columns. Parts with 10+ garbled words show an "uncorrected scan" note by themselves (`scan_note` in `src/library.py`).
- A picture with an inline `style="max-width:795px"` beats a stylesheet `max-width:100%`: use `!important` in narrow columns (`.lit-side`), or the page scrolls sideways.
- Long lists: /en/people/ shows 60 at a time ("Show 60 more", `pStep` in `src/app.js`), On this day opens only this month (other months behind a button; #d-MM-DD links open theirs), picture credits show 20 a letter; searches still find everything.
- Ifan's 3D models each get a site page `court-<id>.html` = /en/3d/<id>, /cy/3d/<id> (`recon_page` in build.py); the bare viewer /recon/<id>/ is noindex.

### Title Case on every English heading (24 November 2026)
- `src/titlecase.py`, run in build.py just after the English/Welsh split, on English pages only: h1–h4, `summary.eyebrow` (Menu group names), the Menu's big links, card titles (`st-t`, `cc-t`, `ct-t`).
- It only capitalises words that start small, so names stay as written; small words (a, the, of, and, in…) stay small unless first, last or after a colon or dash; Welsh name words (ap, ferch, y, yr) stay small.
- Left alone: anything in `lang="cy"`, quotes ‘…’ “…”, `<i>`/`<em>`/`<cite>`, `<small>`, `class="keep-case"`, and Library book text (headings above "Where these words come from").
- To test one heading: `cd src && python3 -c 'import titlecase as T; print(T.title_case_html("Read next on this subject"))'`.

### Stop buttons in Ifan's 3D always land on the same view (24 November 2026)
- Bug: his viewer's "keep the camera over the land" check put camera AND aim point back to the last spot if either was off the land; the Harlech gatehouse aim point sits over a gap in the land, so Great gatehouse / Inner ward landed wherever the reader had last been (worst on phones, where the Castle view starts off the land).
- Fix: `fix_stops()` in `tools/add_recon.py` (runs on every re-add; warns if it matches fewer than 3 places): only the camera is checked, never during a stop's flight, and only once the camera has been on the land. Ifan's model is untouched. On upright phones it also widens the view (to match a 5:4 PC screen, max 100°) so a stop's subject isn't cut off, except stops his code already pulls back.
- Test: serve a copy, expose camera with `window.__h={t,n}`, click each stop from every other stop and from a random view with Playwright (swiftshader); the end position must be identical. Change `V` in index.html when app.js changes (cache).

### Cysill rounds run on the PC itself (24 November 2026)
- Running in a session on the Mini-PC, no branch hand-off is needed: build the site at an older commit in a clone, extract both with `tools/cysill/ext.py` and keep only the new Welsh (`pick.py`, `round.py`), then `cyrun.py` over `rhan-NN.txt`. 8,322 sentences gave 1,756 flags in 11 minutes; `triage.py` cut them to ~740 to read; 45 real fixes.
- Make fixes in a fresh clone with `git config core.autocrlf false` set *before* checkout (`git clone --no-checkout`, set it, then `git checkout`), or every file shows as changed; `sed -i 's/\r$//'` the files if it happens.
- A source string can be split over two lines in `src/*.py` (`"…ei "\n "fod yn…"`), so an exact find-and-replace can miss it: search with Python across the joined text and fix those by hand.
- New real slips: `yn lochesau`/`y lochesau` (plurals and `ll` after `yn` never mutate), `y mur Rufeinig` (mur is masculine), `eglwys blwyf`, `y ddysg`, `y ddarfodedigaeth`, `y teyrnasiad hwnnw`, `ei phonciau` (a quarry), `pedwar porth`/`pedwar aradr`, `un droedfedd`, `a fu fyw`, `â Pharaguay`, `yn Nhrelew`, `o Wersyllt`, `i Feuno`. Keep: newspaper `Y Drafod`, `Fforest y Ddena`, `liw nos`, English place names after `i`/`o` (`i Birmingham`).

### Security rules, hidden notes and the language switch (24 Nov 2026)
- **Content-Security-Policy** lives in `src/static/_headers`. Before changing it, serve `_site` locally with the header added (a tiny Python server) and open home, a 3D tour (press its button), maps and the quiz in Playwright, listening for `securitypolicyviolation`; first prove the test catches a bad rule (`script-src 'self'` alone must report the inline scripts). The 3D models need `'wasm-unsafe-eval'` and `worker-src blob:`. `! Access-Control-Allow-Origin` drops Cloudflare's default `*`.
- **Our `<!-- notes -->` never reach the public page:** `strip_notes()` in `build.py` `write()` removes comments that start with a space; markers with no space (`<!--read-next-->`, `<!--pi-->`) stay because later checks read them.
- **Numbers in body.html come from the data** (`__NEVENTS__`, `__NPEOPLE__`…), never typed by hand, so they never fall behind.
- **Language switch** shows English / Cymraeg at 800–1119 px and from 1260 px, EN / CY elsewhere (`.ln-s` / `.ln-l` in `v6.css`, `_switch()` in `src/welshpages.py`); checked with a Playwright width sweep that the bar never overflows.

### Lighter CSS and JS, contents lists, tap targets (24 Nov 2026)
- `src/cssmin.py`: site.css loses rules whose class no page or script uses, then comments and spaces (365 → 302 KB). Pages stay identical: check by screenshotting a few pages before and after and diffing the pixels (PIL `ImageChops.difference`).
- `src/jsmin.py`: comments and spaces out of every script under 300 KB (line breaks kept, so nothing changes). Proved safe by `esbuild --minify` giving the same output for the old and new file.
- `src/contents.py`: any page with 4+ of its own `<h2>` sections gets an "On this page / Ar y dudalen hon" box (long-read look), after the Welsh split.
- `src/a11y.css` (loaded last): 44 px tap targets on phones; `:root :is(...)` so it beats page rules. The Cymru heading's letters are `aria-hidden`, one hidden line names it.

### Truer "Last updated" dates, folded events, triad links (24 Nov 2026)
- `src/seo.py` `_fingerprint2`: the date moves on only when the words (case ignored) or pictures in `<main>` change, not for markup, Title Case or the credits strip. Rows carry a third item `2`; older rows are compared the old way once (`OLD_DOC_FIXES` puts back markup changed in the same build).
- If the live `seo-lastmod.json` can't be read, the build uses the last `_site` copy (`remember_local`) instead of dating every page today. Keep the file public: the build reads it.
- Y Wladfa dates have no page of their own: `FOLD_AT` in `src/overseas.py` sends each to its heading's id on the story (`EP.href`, `D.EVA` in app.js).
- Search items can carry `#id` (triads: `triads.html#tri-N`). Welsh dates: `date_cy` now turns "the 11th century" into "yr 11eg ganrif" (yr before 8 and 11).
- `http://www.` 404 is a Cloudflare setting (Always Use HTTPS / redirect rule), not the repo.
- Accessibility statement: `accessibility_page()` in `src/about.py` (/en/accessibility, /cy/accessibility), footer "Accessibility" link and About section. Keep its "what does not work" list true when features change.

### Cysill round two (24 November 2026)
- 15,160 sentences (new and changed people and places pages) gave 3,000+ flags; reading only flags with a grammar note, plus close misspellings, left ~1,500 lines and 80 fixes. Clone the fix copy with `git clone --no-checkout`, set `core.autocrlf false`, then check out: no line-ending noise.
- A global find-and-replace must skip `src/library_texts/` (old books such as Cymru Fu keep their own spelling, e.g. `y darfodedigaeth`).
- More slips: `o Orseinon`, `y ddarfodedigaeth`, `gyda thua`, `ym mhob`/`ym mhlwyf` (not `yn mhob`), `ym Mehefin`, `eu hiarll`, `y drydedd Gamp Lawn`, `pedwaredd fuddugoliaeth`, `dim gwrthwynebiad` (no mutation after `dim`), `tri phorthcwlis`, `tri llys`, `yn fyrdwn`, `y ddringfa`.

### Castles, mound courts and princes' courts in 3D, kept apart (24 November 2026)
- Wales in 3D (`courts.html`, /en/3d/) has three groups, in this order: "Castles in 3D" (Ifan's reconstructions from `src/recon3d.py`, then Dolwyddelan, Dinefwr), "Courts on a Mound" / "Llysoedd ar Domen" (Sycharth, Glyndyfrdwy), "The princes’ courts in 3D" (Llys Rhosyr, Garth Celyn, Aberffraw).
- The groups are `CASTLE_IDS` and `MOUND_IDS` in `src/courts.py`; `group(cid)` names a tour's group and `COURTS.games("castle"/"mound"/"court")` gives each.
- A tour page's "More … in 3D" row and its ← → buttons stay inside its own group. Addresses did not change.
