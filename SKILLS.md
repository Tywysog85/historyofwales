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
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, moving a section, the Menu groups, the red "you are here" item (here); "Old addresses forward to the new ones".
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

### Daily check: which visited pages to measure (25 Nov 2026)
GoatCounter's `pages` list covers 30 days and Search Console's covers the week, with no per-day page split, so the daily check measures the union of both (about 480 paths; ~385 are content pages) after one build. Merge them into `{path: count}` and measure the English twin of each (/cy/ via `routes.SECTIONS`). The build takes about 25 minutes; start it while the PC fetches. Top-ups go in `src/five_gsc<ddmm><a-c>.py`, titles in the next `seo_gsc.py` batch.

### Six more of Ifan's 3D models at once, and a group for abbeys (25 Nov 2026)
- Stage `<id>.html`, `<id>-preview.jpg` and `website-embed.txt` from each `outputs` folder in one call, write each `RECONS` line first (title, card, two paragraphs in "I", sources from the embed file), then run `tools/add_recon.py` for each; it now prints how many stop fixes it made.
- His 25 Nov viewers set the stop view in other ways: `fix_stops()` also wraps the fov in `__hwStop()` (wider phone view only for stops his code leaves alone) and turns the land check off before every jump (`X.updateProjectionMatrix(),X.position.copy(`). Caerphilly pulls back on phones itself, so 2 fixes there is right.
- `group="abbey"` / `group="ancient"` in `RECONS` puts a model under "Abbeys in 3D" / "Ancient Sites in 3D" on courts.html (Ifan split them); Ifan's Dinefwr took /en/3d/dinefwr, so the older tour moved to /en/3d/dinefwr-tour (`PAGE_OF`, `pname()` and group "tour" in `src/courts.py`) . Since 25 Nov (Ifan) Wales in 3D shows only his own models in the "… in 3D" groups, and every other 3D page (Llys Rhosyr, the courts, Dolwyddelan, the older Dinefwr) under "Walk-Through Tours" at the foot (`courts_page` in build.py). Town pages show nearby models (`R3D.near_cards`, 10 km).
- Test copies: `python3 tools/recon_test_copy.py <id> <dir>` adds `window.__h` for `tools/recon_stops_test.js` (which now finds any `button[data-view]`).

### A tap-to-read map of place-names (25 Nov 2026)
- `src/namemap.py` makes `town-place-name-map.html` (/en/towns/place-name-map, /cy/trefi/map-enwau-lleoedd): the towns.html rows (`town_rows()`), word boxes from `namemeaning.words_html`, one hidden card per place shown by a small script; word buttons from `ELEMENTS` (shown when 2+ places use the word).
- Dots in an SVG must not be `<a>`: the site's click script reads `a.href.split` and SVG links break it. Use `<g tabindex="0" role="button">` with click + Enter/Space.
- Sources for word meanings: Thomas Morgan, *The Place-Names of Wales* (1912), full text on archive.org (cu31924028086621); cite chips link straight to the page (`/page/N/mode/1up`). Never quote his lines that say "Celtic".
- Local check: serve `_site` on 8765 and open the `.html` file (the plain server does not add `.html`).

### Old books for a long read straight from archive.org (24 Nov 2026)
- `https://archive.org/advancedsearch.php?q=title%3A(...)&fl[]=identifier&output=json` finds the scan; `/download/<id>/<id>_djvu.txt` gives its text from the cloud. Even rough EEBO scans (Charles Edwards, 1675) are readable enough to quote word pairs. Check every quoted line there before writing (src/losttribes.py).
- Commons `Special:FilePath/<file>` and `index.php?title=File:<file>&action=raw` (author and licence) still answer when the API gives 429.

### Equal gaps between stacked home buttons (24 Nov 2026)
- The home "ways in" (`.begin` in `src/v6.css`) uses one `--begin-gap` for the pills, the search box and the cards; change that one value to move them all.
- To measure gaps, serve `_site` over `python3 -m http.server` (file:// loses the CSS) and compare each box's `getBoundingClientRect()` top with the one above's bottom.

### Menu shows the section you are in (24 Nov 2026)
- `src/menuon.py` runs over every page before the English/Welsh split: it clears any old `class=on` marks, then turns red exactly one big-list item (the section) and one group link (the page, else its list page) plus that group heading. It works on old page names (`court-x.html`), so moves like /en/courts → /en/3d need no change.
- New kind of page: add its name or prefix to `BIG` in `src/menuon.py` (longest prefix wins).

### 360° court pictures load first time, button order (24 Nov 2026)
- Court page buttons (`src/llys.py`, `src/courts.py`): "Enter the court", then "See it as in real life (360°)", then "See it in pictures". The 360° view shows a "Loading…" pill (`.ll-load`) until its picture has loaded, then draws; never draw before `img.onload`, or the first tap shows black.

### Sweeping a phrase off the whole site (24 Nov 2026)
- To take a wording off every page (e.g. "Ifan asked", now banned in page text: his name is only in the "By Ifan" byline), `grep -rn` in `src/`, `tools/` and `src/static/`, rewrite each line in the site's own "I" voice, add the rule to `EDITORIAL.md`, build once and grep `_site` to be sure none is left. Older: "Taking a word off the whole site".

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

### "Use my location" never guesses (24 November 2026)
- All "Use my location" buttons (home, Places map, Plan a day out) go through `hwFindMe` in `src/static/site.js`; the castles map has its own in `castles.js`.
- A browser that was allowed once does not ask again, and a PC with Windows Location off answers with a rough guess from the internet connection (Ifan got Chepstow). So: a fix rougher than 3 km, or one outside Wales, fails with a plain "type your town" message; never start from a guessed town.
- Test with Playwright: `newContext({ geolocation: {latitude, longitude, accuracy}, permissions: ['geolocation'] })`, click the button, read the message.

### Castles and princes' courts in 3D, kept apart (24 November 2026)
- Wales in 3D (`courts.html`, /en/3d/) has two groups: "Castles in 3D" (Ifan's reconstructions from `src/recon3d.py`, then Dolwyddelan, Dinefwr) and "Courts in 3D" / "Llysoedd mewn 3D" (Llys Rhosyr, Sycharth, Garth Celyn, Aberffraw, Glyndyfrdwy).
- The groups are `CASTLE_IDS` in `src/courts.py` (and `MOUND_IDS`, empty now: Ifan tried "Courts on a Mound" and dropped it); `group(cid)` names a tour's group, `COURTS.games("castle"/"court")` gives each.
- A tour page's "More … in 3D" row and its ← → buttons stay inside its own group. Addresses did not change.

### Browser titles check (24 November 2026)
- A tab shows only a title's first words, so the part that tells pages apart comes first. Library chapters: `ch_title()` in `src/library.py` puts the chapter before the book ("Robin Ddu Ddewin · Cymru Fu · History of Wales"), in both languages.
- English `<title>`, `og:title` and `twitter:title` get Title Case like the h1 (`src/titlecase.py`, not Library books). Welsh pages never get an English title in brackets: repeats get the year in Welsh or a kind word (`_unique_titles` in `src/welshpages.py`).
- `seo.tidy_title` never cuts inside brackets or quotes. `src/titlecheck.py` runs at the end of the build and warns on missing, repeated or half-cut titles; fix those in `TITLES` / `TITLES_CY` (`src/seo.py`) or `src/seo_gsc.py`.
- To list every title after a build: walk `_site`, read `<title>` and `<h1>`, group by language, count repeats.

### Updating one of Ifan's 3D models when his viewer changes (24 November 2026)
- Re-run `tools/add_recon.py "<staged outputs>" <id>`; it warns if `fix_stops()` matched fewer than 3 places. Ifan's newer viewer (Harlech, 24 Nov evening) jumps straight to a stop (no flight) and widens Great gatehouse, Inner ward and Great Hall on phones itself (`landmarkFov`), so `fix_stops()` now also turns off the land check for the jump and gives the stops he leaves alone (Water Gate) the wider phone view.
- Test: copy the folder to the scratchpad, add `window.__h={t,n};` after `let R=!0,C=0,P=0;` in the copy's `app.js`, then run `tools/recon_stops_test.js` once per screen size in parallel (`VPS='[{"width":412,"height":900}]'`); software 3D is slow, about 10+ minutes each.
- The card picture is `poster.webp`; if his preview is older than his model, retake it from the Castle view at 1200×800 with everything but `#scene` hidden.

### English searchers shown the Cymraeg page (24 Nov 2026)
- Search Console "Pages" shows which address Google gave a search: "port eynon" went to /cy/trefi/port-eynon, so English searchers saw Welsh and never clicked.
- Fix: every sitemap row now lists its English/Cymraeg twins (`xhtml:link hreflang`, `seo.sitemap`), a second signal beside the page's own hreflang links; then "Request indexing" for the English page in Search Console.
- Zero-click searches: put the searcher's words and the page's best-known sights first in the title (`T3`/`D3` at the end of `src/seo_gsc.py`).
- Daily visited-pages 5-minute check: scheduled task "Daily 5-minute check of visited pages" (25–29 Nov); helper brief in project files `google-pages/five-topup-brief.md`.

### Topping up pages the five-minute files can't reach (25 Nov 2026)
- `src/five.py` covers person/event/place/town/battle/book/legend/realm/saints/trail. Topic, visit, age and Mabinogion pages take extra prose from small hooks: `ref_topics_gsd.py` (MORE_GSD), `visit_gsd.py`, `ages_gsd.py`, `mabinogi_gsd.py`; their sources sit in a `five_*.py` with `ADD = {}` so cites resolve.
- Bing reads `<meta http-equiv="content-language">` (now on every EN and CY page, `src/welshpages.py`) more than hreflang.
- Measure many searched pages at once: map `/cy/<folder>/` to its English twin with `routes.SECTIONS`, then `short_reads.words`.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Reorder the home section cards (24 Nov 2026)
The home page's section cards (and the words band) come from `MARQ` in `build.py`; the Menu's headings come from `NAV_GROUPS`.
Keep both in the same order: move the tuple in each list, then build. The list must stay an even length (dragon/daffodil rule).

### Section pages for the home cards (25 Nov 2026)
Each home card (`MARQ` in `build.py`) is named after the page it opens (Ifan, 25 Nov: rename the card, never the page); the section pages stay for the Menu's "Overview" links. Six are made by `section_pages()` in
`src/refpages.py` from the Menu's `NAV_GROUPS` (`SECTION_PAGES` maps heading to page, colour and picture), at /en/explore-topics etc.
A new Menu link shows on its section page by itself. Each Menu group starts with an "Overview" link to its section page.

### Phones: no sideways chip rows, checked by the build (25 Nov 2026)
- `src/phone_rows.py` (run at the top of build.py) reads every stylesheet and CSS string in src/ and build.py, walking the braces once (a regex over the big data files hung for minutes), and stops on a chip/filter/tab/-row selector with `nowrap`, `overflow-x: auto` or `scroll-snap-type: x`. A real exception puts `/* sideways-ok */` in the rule.
- Why the People page slipped through: its own phone rule in v6.css (`#people .chips`) still swiped after the Timeline and Search were fixed by ID. head.html now also has a catch-all: on phones `.chips` and any box holding `.chip`s wraps.
- To sweep built pages: serve `_site` on port 8765, then `node tools/phone_rows_test.js pages.txt` (390 px wide; lists anything wider than its box). Include each section's index.html: a random sample of article pages missed every filter page.
- Two-a-row chip with dates: chip `display: grid; grid-template-columns: auto 1fr auto`, dates `grid-column: 2; grid-row: 2`, count `grid-column: 3`.

### Ten-minute top-ups for the most-searched pages (25 Nov 2026)
Rank pages by Search Console impressions + 10×clicks (notes/searchconsole-latest.json; join each /cy/ page to its /en/ twin via hreflang, strip old github.io prefixes, follow `_redirects`), measure with `short_reads.words()`, top up those under 2,200 words.
Files named `src/five_ten*.py` may add to a page an earlier five_ file already topped up (five.py appends them after). Brief: /mnt/project-files/google-pages/ten-topup-brief.md.
Cite keys must be lower case (`ta10-…`): an upper-case key like `tA-` is not turned into a source mark and shows as raw `[[cite:…]]`.
In-text pictures: a line `!! <gallery id>` (same in en and cy). Weak Google titles of the top 100: `T4` in src/seo_gsc.py.
### Cysill round three (25 November 2026)
- 17,755 sentences (changed events, battles, towns, long reads), 46 fixes. `tools/cysill/fixengine.py` `run(FIX, root, apply)` applies (old, new) pairs across `src/` (never `src/library_texts/`) and names phrases split over a Python string break, to fix by hand.
- Cysill's auto-correct can change the text it shows (`gros mont` became `gros mhont`), so check a flag against the source before "fixing" it.
- More slips: `ym mlynyddoedd`, `fe’i hunwyd`, `y Ddeddf hon`, `un flynedd a deugain`, `pum troedfedd`/`phum tunnell` (pum before a noun), `dau o Duduriaid`, `y cadarnle`, `y floedd`, `y burfa`, `y wlanen`, `y dynged`, `yr wrogaeth`, `y brydyddiaeth`.
### Every card has a full thin border (25 Nov 2026)
Cards keep their coloured left strip (`border-left: 3-4px solid var(--c)`, the colour of their age or section) and also draw
`border: 1px solid var(--edge)` (soft gold, `:root` in `src/v6.css`) all round (Ifan: "put the thicker bit back and keep the borders").
`src/card_borders.py` stops the build on a strip card whose full border is the faint `var(--line)` (`/* edge-ok */` for an exception).

### Cysill round five, part one (25 November 2026)
- Welsh added 15–22 Nov had never been checked: build the site at the last main commit of 15 Nov (`git log --first-parent main --before=2026-11-16`) and at a7abd0a7, and keep sentences that are on today's site and the 22 Nov site but not the 15 Nov one: 85,947 sentences, done in parts by section. Part one, people pages: 23,750 sentences, 53 fixes.
- `fe’i` takes `h` before a vowel only when "her/it (feminine)": `fe’i haddysgwyd hi`, but `fe’i addysgwyd` (him). Round three wrongly gave `fe’i hunwyd` for Harri; put back.
- `pick.py` runs on import (writes `rhan-*.txt` and `picked.tsv`), so never `from pick import welsh` in another script without deleting those files after.

### A new home card (25 Nov 2026)
Add its line to `MARQ` in `build.py` (English, Cymraeg, page, key; keep an even number), its picture strip to `STRIPS` in
`tools/make_marquee_pictures.py` (a gallery picture and the part to keep), run that tool, and add `.mq-<key>` in `src/v6.css`.
### Cysill round five, part two (25 November 2026)
- Events added 15–22 Nov: 19,971 sentences, 29 fixes. More slips: `dau ragfur`, `dwy rigol`, `tri phaladr`, `tri phorth`, `pum ynys`, `degfed fuddugoliaeth`, `yr unig orseddau`, `y tyst`, `â phropiau`, `o ryolit`, `yn ddeddfwr`.

### Cysill round five, part three (25 November 2026)
- Battles added 15–22 Nov: 12,239 sentences, 21 fixes. Most flags are quoted Middle Welsh from the Brut (`y gwr`, `ar llu`), which stays as written. Slips: `yr oruchafiaeth`, `yr afael`, `y wasgfa`, `y wahanfa`, `y gulffordd`, `ysbail ddifesur`, `chwe ugain`, `gan lengoedd`, `ym mis Ionawr` (never `ym Ionawr`).

### Cysill round five, part four (25 November 2026)
- Long reads, towns, places and the rest added 15–22 Nov: about 30,000 sentences, 58 fixes. That finishes the whole Welsh check of everything added since 15 Nov.
- If a Cysill run stops part-way (the session ended), the logs written so far are kept: run `cyrun.py` again on the remaining `rhan-NN.txt` files only.
- Slips: `wrth astudio`/`wrth aros` (not `tra’n`), `ym mudiad`, `ei phyrth`, `a phantri`, `pum argraffiad`, `y bumed ran`, `yr argae hwnnw`, `tri chilomedr`, `y brif groesffordd`, `yr un flynedd ar ddeg`, `tra fu fyw`, `a fu fyw`.
