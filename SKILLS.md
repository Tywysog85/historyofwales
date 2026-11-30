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
- **Audio:** Welsh voices and Listen ("Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"); at most once a week and only on pages of 10 minutes or more; Azure costs ("Paid services: cost first").
- **Paid services and money:** never use a paid service (Azure Speech, anything billed) before Ifan has agreed a clear cost ("Paid services: cost first").
- **House-rule build checks:** miles never km (`src/miles_rule.py`), phone rows wrap (`src/phone_rows.py`), Title Case headings (`src/titlecase.py`), Cymraeg/the Cymry wording (`src/cymraeg_rule.py`), card borders (`src/card_borders.py`), five-minute floor (`src/short_reads.py`), small outside-check rules (`src/site_checks.py`), broken links and findable pages (`src/routes.py`); browser test with `tools/key_pages_test.js` before every merge.
- **Old scans and OCR slips:** mend only certain scan slips, read one by one, old spelling kept ("English from an hOCR scan"); Cysill for modern Welsh ("Cysill check"), LanguageTool for English.
- **Pictures on the PC:** the picture fetcher runs every 20 min and fills pictures the cloud can't reach (here, "Jobs on the Mini-PC"; archive "More picture sources when Commons has nothing").
- **Search Console API:** a service account whose key stays on the Mini-PC; the PC job "search" fetches the numbers into `notes/searchconsole-latest.json` (`notes/searchconsole.md`).
- **Maps:** pin maps and kingdom maps (`pin_map` in `build.py`), Cadw data drawn on old OS maps ("Ley lines"), the place-name decoder in `src/placenames.py`.
- **Search, Browse everything, the Menu and links in long reads:** "Newcomer navigation" (search.js filters and Start here, `src/browse.py`, `NAV_BIG`, `src/mentions.py`).
- **Notes and memory:** `CLAUDE.md` under 150 lines, memory 60–80 lines, the daily 6 PM tidy moves old entries word for word to the archive ("Archiving finished notes" in the archive; "Tidying the notes and the PC folder"); usage rules in `CLAUDE.md`, "Saving usage".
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

### Coflein and Commons from the cloud, through the PC's built-in browser (30 Nov 2026)
Coflein and Wikimedia Commons answer the cloud with 403/429, but the Claude desktop app's built-in browser on Ifan's PC reads them (no approval prompt needed). Coflein: navigate to `https://coflein.gov.uk/en/site/<NPRN>/` and read the page text. Commons: on any commons.wikimedia.org page, run a JS `fetch` of the API (`generator=search&prop=imageinfo&iiprop=extmetadata|size&iiextmetadatafilter=Artist|LicenseShortName&origin=*`) to list file, author, licence and size in one go; use them as `"c:<file>"` with an `EXTRA` line in `src/pictures.py` (the PC fetcher keeps a copy later). New hub pages copy `src/palaces.py` (cards on top, story below; own `rp-` cites gathered by `src/place_long.py`).
### Hillfort pages, and reading Coflein and Commons when the cloud is blocked (30 Nov 2026)
A ten-minute hillfort page is a place page: `_p(...)` in `src/places2.py` plus `src/place_long_hillfort_<id>.py`, listed in `HILLFORTS` in `src/place_long.py` (Mynydd y Gaer first). Coflein and the Commons API refuse the cloud; with Ifan's PC linked, open them in the built-in browser (`Claude_Browser__navigate` then `get_page_text`). Coflein search: `coflein.gov.uk/en/search?term=<name>`. Commons pictures near a fort: run `fetch('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=geosearch&ggscoord=<lat>|<lon>&ggsradius=2500&ggsnamespace=6&prop=imageinfo|coordinates&iiprop=extmetadata|size')` with `javascript_tool` and check each file's coordinates (several hills share a name). A "c:<file>" picture needs its credit in `EXTRA` in `src/pictures.py`.

### Short search words and slow-phone timing (30 Nov 2026)
- `src/static/search.js` `wb()`: a 1–3 letter word matches a description only as a whole word (3) or a short word starting with it (0.5); mid-word hits are dropped. Welsh "glo": 168 results to 112, coal pages first.
- Slow-phone check: Playwright + CDP `Network.emulateNetworkConditions` (1.6 Mbps, 150 ms) and `Emulation.setCPUThrottlingRate` 4, gzip served; read first-contentful-paint. Big directories (picture credits 950 KB, cy/pobl 900 KB) painted in 1.8–2.5 s, like an ordinary page, so left as they are.

### A long read on a searched old poem, from sources the cloud can reach (30 Nov 2026, Cad Goddeu)
When a site search has no page of its own, give it a long read titled with the searched words first (`src/cadgoddeu.py`: CITES, FIGS, P_EN/P_CY paired line by line, STORY, REFS) and link it from the poem's Library page and its book. archive.org `_djvu.txt` works for Skene (`fourancientbooks01skenuoft`, `02`), Edward Davies 1809 (`mythologyritesof00davirich`), Nash 1858; university repositories (e.g. repository.uwtsd.ac.uk) give whole theses as PDF (`pdftotext -layout`). Commons is 429 from the cloud, so take pictures already in `src/photo_files.json` (local copies) as FIGS tuples.

### Lifelike dragon fire (30 Nov 2026)
- `flames()` in `src/app.js` paints the home dragon's fire on its small canvas (320x128, handed to `hero3d.js` as a glowing sheet; no bundle rebuild needed). It is ~64 soft "puffs" that fly out, grow and cool white→yellow→orange→red (pre-drawn gradient pictures, stamped with `drawImage` and `lighter` blending), a ragged two-pass core tongue (wide soft + narrow bright, so the edge looks soft without a blur filter) and ~22 sparks that drift up.
- Turbulence is `wob()` (three sines at unrelated speeds); keep every puff inside ±31 units or it is cut off at the canvas edge. The firelight on the dragon flickers via `fireGlow()` passed as `fire` to `HCD3.frame`.
- Try changes fast without the 3D: draw `flames()` on a plain page with Playwright (no WebGL), then check the real page with `?sky=night&fire=1` under swiftshader. Cost ~0.25 ms a frame, only while it breathes.

### Ko-fi, Patreon and the Shop page (30 Nov 2026)
- Links and wording live in `src/support.py` (KOFI, PATREON): end card on every long read, line under the long-read byline, footer box, Shop page `shop.html` (/en/shop, /cy/siop, items "coming soon").
- A top-level page can have its own Welsh address via `CY_TOP` in `src/routes.py`.
- `short_reads.py` stops counting words at the support card, so it never props up a short page.

### Checking a historical fact across the whole site (30 Nov 2026)
For one fact (e.g. Edward II made Prince of Wales in Feb 1301, aged 16, not as a baby), grep `src/` in English and Cymraeg for the subject plus the wrong idea (`infant|baby|baban|fab bach`, the quote ‘never a word of English’), read each hit, and fix only the wording that is wrong; Welsh text is often split across string lines, so grep half-phrases too.

### Adding a YouTube channel when watch pages are blocked (29 Nov 2026)
`yt-dlp --flat-playlist -J <channel>/videos` still lists ids, titles and lengths, but watch pages now answer the cloud with Google's "sorry" page, so dates come only from the RSS feed (`feeds/videos.xml?channel_id=`, newest 15); older videos go in with no `date` (the page then shows only the length). Leave out non-history videos, add the blurb to `VIDEO_BLURBS`, and change "five/six channels" wording in `videos_page()`.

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

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.
