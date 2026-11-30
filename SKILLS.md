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
- **Readers and Google:** GoatCounter and Search Console numbers through PC jobs, weekly Monday report ("Reader numbers and the weekly Monday search report"); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Google Search Console warnings", "Checking page-not-found errors", "Checking every Google page's title against its searches"; videos from YouTube ("Adding a YouTube channel when watch pages are blocked").
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, the Menu groups (here); Menu, phone bottom bar and home band order ("Reordering the Menu and phone bottom bar"); moving a section, the red "you are here" item ("Move a whole section to a new address", "Menu shows the section you are in"); "Old addresses forward to the new ones".
- **Building and checking:** `CARDS=0 python3 build.py`, Windows-safe code (here); five-minute build check ("Five-minute build check"); release check ("The release check"); phone screenshots through a local server ("Phone screenshots need a local server"); repeated wording, Cysill, LanguageTool (archive).
- **Writing pages:** the checklist (here); long reads, person, event, place, battle, saint and castle pages, hillforts (here), a long read on a searched old poem ("A long read on a searched old poem"), five- and ten-minute top-ups (archive, "Moved from New skills"); sources beside claims ("Sources beside the claims"); no Wikipedia.
- **Pictures:** Commons, Geograph, old-book engravings, museum photos (here); tall pictures without black bars ("Tall pictures without black side bars"); "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page".
- **Library and old books:** archive.org text and hOCR, two-scan votes, EEBO-TCP, Bavarian State Library OCR (archive, "The library…" and the book entries).
- **3D:** princes' courts in three.js and Blender, 360° pictures, stop pictures with `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's own models with `tools/add_recon.py` ("Ifan's 3D reconstructions"); the home dragon and mountains (archive, "The opening screen"; its fire: "Lifelike dragon fire").
- **Audio:** Welsh voices and Listen ("Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"); at most once a week and only on pages of 10 minutes or more; Azure costs ("Paid services: cost first").
- **Paid services and money:** never use a paid service (Azure Speech, anything billed) before Ifan has agreed a clear cost ("Paid services: cost first"); Bookshop.org buy links (`src/bookshop.py`, affiliate 18907) and Ko-fi/Patreon/Shop (`src/support.py`, here and "Bookshop.org buy links").
- **House-rule build checks:** miles never km (`src/miles_rule.py`), phone rows wrap (`src/phone_rows.py`), Title Case headings (`src/titlecase.py`), Cymraeg/the Cymry wording (`src/cymraeg_rule.py`), card borders (`src/card_borders.py`), five-minute floor (`src/short_reads.py`), small outside-check rules (`src/site_checks.py`), broken links and findable pages (`src/routes.py`); browser test with `tools/key_pages_test.js` before every merge.
- **Old scans and OCR slips:** mend only certain scan slips, read one by one, old spelling kept ("English from an hOCR scan"); Cysill for modern Welsh ("Cysill check"), LanguageTool for English.
- **Pictures on the PC:** the picture fetcher runs every 20 min and fills pictures the cloud can't reach (here, "Jobs on the Mini-PC"; archive "More picture sources when Commons has nothing").
- **Search Console API:** a service account whose key stays on the Mini-PC; the PC job "search" fetches the numbers into `notes/searchconsole-latest.json` (`notes/searchconsole.md`).
- **Maps:** pin maps and kingdom maps (`pin_map` in `build.py`), Cadw data drawn on old OS maps ("Ley lines"), the place-name decoder in `src/placenames.py`.
- **Search, Browse everything, the Menu and links in long reads:** "Newcomer navigation", short search words and slow-phone timing ("Short search words and slow-phone timing") (search.js filters and Start here, `src/browse.py`, `NAV_BIG`, `src/mentions.py`).
- **Notes and memory:** `CLAUDE.md` under 150 lines, memory 60–80 lines, the daily 6 PM tidy moves old entries word for word to the archive ("Archiving finished notes" in the archive; "Tidying the notes and the PC folder"); usage rules in `CLAUDE.md`, "Saving usage".
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…", `CLAUDE.md`).

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every hour on the hour (00:00, 01:00, 02:00 …; every 2 hours until 28 Nov 2026, x:15 until 23 Nov) when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` and `status.json` beside it; did it go live? `tools/publish_watch.py`, "Knowing a publish went live"). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about an hour.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy: share pictures go to their own project ("Staying under 20,000 files"). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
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
### Reordering the Menu (30 Nov 2026)
The Menu's side panel (phone and computer, English and Cymraeg) is `NAV_GROUPS` in `build.py`: one list of (address, English, Cymraeg) per heading, shown in list order. Move the tuples to reorder; a link may sit under two headings. The Twelve Ages link is `index.html#chapters` and always comes before Timeline. Check the order in a built page by listing the link texts after `Dechrau Yma` in any `_site/cy/` page.

### Hub cards only for what the hub is about (30 Nov 2026)
A hub's cards list only pages of its own kind: the Royal Palaces hub (`GROUPS` in `src/palaces.py`) carries royal seats and courts, not tombs or plain hillforts, even when the story below mentions them. Before taking a card off, check the page is still linked from its own hub (`grep -rn '"<id>"' src/`), then build.
### Changing the author name everywhere (30 Nov 2026)
The byline on every page, the About page and the search-engine author details all come from `AUTHOR_EN`/`AUTHOR_CY` in `src/about.py` (now "Ifan Davies"), so one edit plus a build changes all 6,000+ pages. The ebook names him in `tools/make_ebook.py` (cover, title page, © line); `set_info()` writes Author/Title into the PDF's own details with pypdf after printing. Remake the cover preview with `pdftoppm -png -f 1 -l 1 -scale-to-x 660 -scale-to-y 990`.
### The Book of Llandaf charters from the cloud (30 Nov 2026, Arthur II)
Rees's Liber Landavensis (1840) reads free as `archive.org/download/liberlandavensi00reesgoog/liberlandavensi00reesgoog_djvu.txt`: Latin first, English from about line 19,000. Grep the English spelling (`Athrwys`, `Meurig`, `Tewdrig`) and read the lines round it; the page number is the lone number line just above. Wilson and Blackett's own words: `black-shuck.co.uk/arthur/index.html` and `history.html`. A new long read in a pair (Arthur I / Arthur II) gets the partner's `links` in `features.py`, a `-> page.html | words` button in the partner's text, and both ids in `related.py`.
### Closed places, script versions and search ranking (second 30 Nov 2026 review)
- A place closed to visitors: one line in `STATUS` in `src/visit.py` (status EN/CY, official link, date checked). The Visiting box, the museum cards and Plan a Day Out all read it; the planner leaves it out. Take it off when it reopens.
- Scripts: every `?v=` should be a fingerprint (`_fp`/`_static_fp`); a hand-set number is recorded in `src/script_versions.json` and the build stops if the file changes without a new number (`SCHK.cache_urls`). Raise it, then `RECORD_SCRIPT_VERSIONS=1`.
- Search: every Menu page is in search and Browse Everything (`menu_search_items`, lines in `HUB_LINES`). Matches only inside another word count only when nothing better is found. `node tools/search_test.js` after a build checks Museums, Forum, Shop, Royal Palaces and Welsh searches.
- Forum: each post carries its own `lang`, chosen by the writer; headings take the focus after a click. Test it offline by answering the worker with `ctx.route` in Playwright.
### Exact map pins from Cadw's own grid reference (30 Nov 2026)
Coflein blocks the cloud, but Cadw's full listed-building report (`cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N`) gives Easting and Northing. Convert with `pip install pyproj`, then `Transformer.from_crs(27700, 4326, always_xy=True).transform(e, n)`; put the result in the place's lat/lon (`src/places2.py`), which moves both the OpenStreetMap link and the interactive map pin.
Quiz sheets: `QUIZ_CLUE` in `build.py` gives a clearer clue than an event's short title without renaming the event. What's New grouped lines list their pages from `GROUPS` in `src/whatsnew.py` (key = the line's link).
### Making a PDF ebook from the site (30 Nov 2026)
`tools/make_ebook.py` (after `CARDS=0 python3 build.py`) reads the built age pages and long reads in `_site` with BeautifulSoup and prints a 6×9 inch book with Playwright's Chromium (`page.pdf`, `preferCSSPageSize`; `@page` margin boxes give page numbers). Chapters, long reads and the cover are set in `BOOK` / `COVER` at the top; `OUT=` sets the file.
- Contents page numbers: a first pass prints hidden `@@CH1@@` markers, `pdftotext` per page finds them, the second pass prints the numbers and drops the markers.
- Pictures: only licences that allow selling (public domain, CC0, CC BY, CC BY-SA, read from each caption's `rel="license"` link; never NC/ND), credited at the back; shrunk to 1100 px JPEG so the book is ~7 MB, not 49 MB.
- Citations become numbered notes per chapter; fonts EB Garamond (Google Fonts) and the site's Gloock.
### Pictures, buttons and maps on an age page (30 Nov 2026)
An age page (`era-<id>.html`) used plain paragraphs only. Give the age dict a `figs` dict (Commons tuples, as in `src/againstrome.py`) and `era_story()` in `build.py` renders its story with `prose()`: `!! key` pictures (or gallery ids), `-> page.html | words` buttons, `> quote | source`, `|| a | b` tables. `about=[...]` adds Article `about` to its JSON-LD. Roman Wales (`src/roman_wales.py`) rebuilds the story in order from the older top-up and draws its fort map in `roman_map()` from `SITES`/`ROADS` (lat/lon on the Arthur map outline).
### Hand-made search titles and pictures in the text for battle pages (30 Nov 2026)
- `SEO` in `src/battlepages.py`: `{"<battle id>": dict(title=, desc=, about=[...])}` replaces the made-up title (" · History of Wales" is added), the description (keep under 155 characters) and the JSON-LD `about` list.
- A battle write-up (`LONG[...]` in `src/battle_long*.py`) can carry `figs` and put `"!! key"` in its text; set `top="g:place-<id>"` to keep the old picture behind the title, or the first fig takes its place.
- Facts from pasted research: check each against a proper source first (DWB, inquest papers on People's Collection, town council local histories all fetch from the cloud with curl). The Rebecca material had Shoni and Dai caught at Pontarddulais: wrong (John Hughes, David Jones, John Hugh were).

### A pasted page brief for a page that already exists (30 Nov 2026)
Before making a page from a pasted AI checklist, grep `src/` for the subject: the Laws in Wales Acts long read already had the map, links both ways and Article JSON-LD (`src/seo.py` adds it to every page). Measure it with `short_reads.words()` on the built page (2,836 words is 13 min, already 10+), then only reword and retitle. A long read's search title and description go in `T`/`D` (and Welsh `TC`/`DC`) in `src/seo_gsc.py`; give it a different angle from the event page on the same subject so the two don't compete.

### Staying under 20,000 files (30 Nov 2026)
Cloudflare Pages (free) takes at most 20,000 files an upload; at 20,160 the 1 PM publish failed. The ~6,400 share pictures now build into `_cards/` and go to their own free project `historyofwales-cards` (https://historyofwales-cards.pages.dev, `CARDS_URL` in `build.py`); og:image, twitter:image and the structured data point there. `tools/pc_publish.ps1` uploads `_cards` first (makes the project if missing), then the site. The "On this day" squares stay in the site (`cards/today-*.jpg`). The build prints the file count, warns over 17,000 and stops over 19,500 (`count_files`). Next big folder to move if needed: `photos/` the same way.

### Daily Dictionary people and Coflein sites batch (30 Nov 2026)
Lists: `notes/dwb-people-todo.md`, `notes/coflein-sites-todo.md`; helper brief `/mnt/project-files/dwb-coflein/helper-brief.md`. Texts come from the PC by Remote Control into `_research/<day>/` (the Dictionary A–Z browse pages give article ids; Coflein gives scripts a 403, its built-in browser works; Commons wants ~8 s between requests). Skip anyone with no Dictionary article of their own (mark `- [~]`). Cadw sites keep the id `src/visitplan.py` already gives them; swap the `c-` stop for the new page. Launch worktree helpers from inside the repo folder (from `/home/user` they fail: "not in a git repository"). A running Remote Control session can't be sent new jobs from the thread: ask for pictures with `tools/pc_jobs.json` (`"do": ["photos"]`) and delete it before merging.


### Reading look: what Ifan liked (30 Nov 2026)
- An ivory page for the words (with a dark/ivory switch) was tried and taken off the same day: Ifan wants the site's own dark page. Show any change to the look as before/after phone pictures first, and publish only on his yes.
- Ifan said yes to a gentler dark page (end of `src/reading.css`): text #d8d4c9, paragraphs 1.5rem apart, lines at most 40rem, first capital 3.2em, thinner gold quote line.
- Contents boxes read "In this chapter" / "Yn y bennod hon" (`story_toc`, `src/contents.py`). Phone buttons 48 px with 1rem words (`src/reading.css`).

### Region beside a bare area, and lighter People and home pages (30 Nov 2026)
- `src/region_rule.py` (run by build.py on every page): the first "north-east Wales" / "gogledd-ddwyrain Cymru" in a paragraph gets "(Clwyd)", and north-west (Gwynedd), south-west (Dyfed), south-east (Gwent and Morgannwg). Skips headings, links, quotes, source titles, a "(" already there, and paragraphs that already name the region or its counties. Never put the region inside a source's own title (BBC "South East Wales" is a name).
- People page: `ssr_people_all()` writes 60 cards and the rest as plain links; `people_data()` gives it `data-people.js` (events, places and age stories emptied). 2.8 MB to 1.7 MB on a phone.
- Home: `home_data()` keeps two paragraphs of each age story; `eryri-h.webp` heights rounded to 8/56 m, blue channel empty (342 to 204 KB; `tools/bake_eryri.py`).
- Measure a page's weight: Playwright at iPhone 13, sum `response.body()` lengths, list the biggest files.

### Re-recording one page's audio (30 Nov 2026)
- Free Azure F0 key only (Ada EN, Aled CY; entry "Voice trial on free allowances" in the archive). On the branch, set `"wait_for_5min": false`, `"just": ["<id>"]` and `"only": ["<id>"]` in `tools/listen_request.json`, then push a `listen` PC job. Only that page is made.
- Master copy of the PC job script: `/mnt/project-files/pc-audio/pc-fetch.ps1`. An older copy came back on the PC on 28 Nov, so first check the PC copy reads `AZURE_F0_KEY`.

### Group B castles: map entries and photos in the castle's own file (30 Nov 2026)
- Each `src/place_long_castle_bNN.py` can hold `PLACES = [(id, en, cy, era, lat, lon, year, "castle", "", dEn, dCy)]` and `PHOTOS = {id: (file, cap en, cap cy, credit)}`; `places2.py` and `photos.py` read b01–b30, so three helpers never edit the same shared file. Brief: `/mnt/project-files/castles-plan/group-b-brief.md`; 4 castles per helper, worktrees `/home/user/wt-bNN`.

### The Twelve Ages before Timeline everywhere (30 Nov 2026)
- Ifan's order now: The Twelve Ages, then Timeline, everywhere. Four places hold it in `build.py`: `NAV_TOP`, `NAV_BIG` (Menu big list and the home words band), the phone `tabbar` in `nav()`, and the Wales in 10 end box (`w10-more`).
- Before changing an order, grep both hrefs together (`index.html#chapters` and `timeline.html`) so no row is missed.

### Reading a Search Console "Crawled - currently not indexed" export (30 Nov 2026)
- Unzip the export into its own folder; `Table.csv` is URL + last crawled (capped at 1,000 rows), `Chart.csv` the count by day. Count rows by `/en|cy/<section>` to see which kinds Google skips.
- Compare each Cymraeg page with its English twin in `_site` (share of 5-word runs on both): over 60% means Google sees two copies. Old books and poems (`library-`, `text-`) now give their Cymraeg copy a canonical to the English page, no hreflang, and leave it out of the sitemap (`src/welshpages.py` `SAME_WORDS_KINDS`, `src/seo.py`).
- Sitemap dates use `_fingerprint3` (`src/seo.py`): the page's own words only, not the Read Next / Nearby rows, byline box or book card, so a new page elsewhere no longer re-dates every page.
- "Crawled - currently not indexed" on a young site is mostly Google waiting: say so; Validate Fix only after a change has gone live.

### Logo from the 3D scene (30 Nov 2026)
Pieces of the home-page 3D are captured on their own with Playwright (swiftshader WebGL): wrap `HCL3.frame`/`HCD3.frame` to set summit, castle (`ground`) and dragon place/size/time, hide every other element, screenshot each canvas with `omitBackground`. The castle alone = difference of shots with `castle` true and false. `?sky=day&fire=1` gives the blue sky and steady fire.
Flat shapes: trace a mask with `potracer` (pip; pass the inverted bitmap). Icons and `og.png`: `tools/logo/README.md`; scripts in project files `logo-options/work/`. `tools/make_images.js` is old: don't run it.


### A new English beside a Welsh-only Library book (30 Nov 2026)
- Fill each part's `english` list in `src/library_texts/<book>.json`, one English paragraph per Welsh paragraph, `## ` headings and verse line breaks matching (check counts with python); helpers write `@@`-separated text files that a script merges.
- On the book in `src/library.py`: drop `welshOnly`, add `newEn=True` and `labEn=("A new English translation", "Cyfieithiad Saesneg newydd")`, an `("English", ...)` row in `ed`, and say so in `sumEn/Cy` and the last intro paragraph. `newEn` gives the right copyright line under the text.
- Gaps in the Welsh (`[…]`) stay as the same gaps in the English; classical names in English form, Welsh names in Welsh form.

### Cathedral pages from Cadw's full report (30 Nov 2026)
- One file per place, `src/place_long_cathedral_<name>.py`, named in `CATHEDRALS` in `src/place_long.py`; cut the old LONG/GROW/ADD for that id (keep their CITES) and add the card to `GROUPS` in `src/churches.py`.
- Best free source: Cadw's full listed-building report, `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N` (N from the old Cadw cite's url), plus Lewis's Topographical Dictionary on British History Online. Both download from the cloud; Coflein gives 403.
- Moving a long block that sits at the end of a file: slice from its comment header to the end, insert new sections before a known heading line, then write the slice into the new file.
- Catholic cathedrals (Cardiff, Wrexham, Swansea): Taking Stock (taking-stock.org.uk) gives full histories and downloads from the cloud; its sister reports (e.g. Swansea's St David's Priory) fill the early chapters. A new place needs a picture: `EXTRA` + `PAGE[...]="c:<Commons file>"` in `src/pictures.py`, file names checked by a PC `research` job (Commons gives 429 here). Commons hotlinks show as broken in the cloud browser test but work live.

### The forum and YesCymru News (30 Nov 2026)
Ifan's GitHub account is flagged, so his repo (and any GitHub Discussions/giscus forum) is hidden from the public: logged-out `raw.githubusercontent.com` gives 404. So the forum runs on the quiz Worker instead (`worker/src/forum.js`, Durable Object `Forum`, secret `FORUM_KEY`); every message waits for Ifan at `<worker>/forum/admin?key=…`. Page: `src/forum.py` + `src/static/forum.js`, address from `FORUM_URL` or `LEADERBOARD_URL`.
Test it for real: `npx wrangler dev --local` in `worker/` (needs `python3 src/weeklyquiz.py worker` and `worker/.dev.vars` with `FORUM_KEY=…`), build with `FORUM_URL=http://127.0.0.1:8787`, serve `_site` on 127.0.0.1:8000 (an allowed CORS origin).
YesCymru headlines come from their public feed `https://www.yes.cymru/latest.rss` (their pages block robots; the feed and sitemap don't) at build time, saved copy `src/yescymru_news.json`; headlines only, linking out, "Celt" ones dropped. Hidden until `YESCYMRU_NEWS=1`.
Setting a Worker secret from PowerShell: piping (`echo $k | wrangler secret put`) adds an invisible line ending to the key; use `[Console]::Out.Write($k)` piped in, or type it at the prompt. Live since 30 Nov (worker version 182e9f1e); Ifan's link is in "Forum checking link.txt" on his Desktop.

### Five-minute top-ups on every kind of page (30 Nov 2026)
- `src/five_<batch>.py` now also takes `text:<id>` (old text pages; goes in before "The Whole Poem/Text/Manuscript"), `mabinogion:<tale id>`, `battle-new:<battle id>` (a first write-up for a battle with none), and `person:<id>` for people with only a short text (it starts from that text).
- Run batches of 60–75 as 3 helpers × 20–25 pages. Copy `_site/en` and `_site/cy` to a scratch folder for the helpers' page reader, because each build wipes `_site`.
- Every merge clashes in `src/whatsnew.py`: keep both NEWS lines, then merge main again just before the PR.

### Ten-minute top-ups (30 Nov 2026, Glyndŵr and Llywelyn pages)
- Same `src/five_<batch>.py` format; name the file `five_ten<batch>.py` so it may add to a page an earlier five file already topped up.
- Target 2,250 built English words (`short_reads.words`); helpers validate with a script that reports words added against that need (+30 spare).
- 3 helpers × 9 pages a round took about 25 minutes. Check each round's list against other threads first (hillforts, castles, saints own their pages); drop a clash with `ADD.pop("<kind:key>", None)`.

### One of Ifan's models taking an old court tour's own address (30 Nov 2026, Garth Celyn)
- Give the model the old court's id (`aber`), so it takes `court-aber.html` (/en/3d/aber) and every old link still works; add the id to `RETIRED` in `src/courts.py`. No redirects needed.
- No `<id>-preview.jpg`? Use a picture from his `outputs/improvement-gallery/` (copy it as `<id>-preview.jpg` in a scratch folder with a link to the html, then run `tools/add_recon.py` on that folder).
- Welsh viewer words: list the stop names, labels, texts, aria-labels, `#hint` and `#notes` from `index.html`/`app.js`, write `tools/recon_cy/<id>.json`, then `python3 tools/add_recon.py --cy <id>`.
- A quick read of any model without opening it: decode the gzip glTF in `<script id="model-data">` and list node names ("Building / material").

### A batch of new people pages, and old books that answer the cloud (30 Nov 2026, Zephaniah Williams, Dafydd Gam)
New people copy `src/fivepeople.py`: entries, FIGS and TOP in `src/eightpeople.py` (added to `ALL` in `people2.py`, pictures in `pictures.py`), the ten-minute text in `src/person_long_eight.py` (listed in `person_long.py`), cross-links in `SEE` in `src/constantine.py`. Check an id is free first (`gwladys` is the saint). Reuse cite keys already in the site (`bt3-gam-dwb`, `mm-nicolas`, `g76-dwb-zephaniah`). archive.org `_djvu.txt` downloads work from the cloud for big books: Gurney's Newport trials `trialjohnfrostf00gurngoog`, Theophilus Jones's Brecknock (Glanusk, 1909) `historyofcountyo01jone`/`02jone`, Nicolas's Agincourt `historyofbattl00nico`. The ADB and the Companion to Tasmanian History block the cloud.
For many people at once: give each helper one self-contained module (`src/eight_a.py`: PEOPLE, FIGS, TOP, CITES, LONG) with picture names found first in the PC's browser; every TOP picture must also be in FIGS (or the build stops with a KeyError), and a new person's page must replace any On This Day link to an older page (the build stops otherwise).

### A new museum page and the Museums hub (30 Nov 2026)
Museum place pages go in `src/museums.py` (map entry, links, people, gallery picture in `PAGE_PICS`; places3.py and pictures.py read it), the text in a `src/place_long_<era>_*.py` file. The hub `src/museumshub.py` (museums.html) lists them in `GROUPS`; museums already on the site under other ids (stfagans, bigpit, margam, waterfront-museum, wool-museum) are only linked. Pictures: use a `g:<gallery id>` from `src/gallery_photos.py` when one fits, so no Commons fetch is needed. Find reusable source chips with `cites.S` (all chips, by key): grep their titles and urls before researching afresh.

### A new event long read on its own file (30 Nov 2026)
For a new event (e.g. Edward II's capture, 1326): add its tuple to `EVENTS_MORE` in `src/more.py` (title = page key, slug `event-<title>.html`, "MM-DD" puts it on On This Day), write `src/event_long_<name>.py` (LONG + CITES, `fig()` pictures, `-> page | label` links) and add it to `FILES` in `src/event_long.py`. Old chronicles with full notes are on archive.org as `_djvu.txt` (Baker ed. Thompson 1889, `chronicongalfrid00bakeuoft`; Murimuth, `admurimuthconti00robegoog`); Thompson's notes quote the Annales Paulini, Knighton and the Brut. Read a plaque's words from its Commons photo (Special:FilePath download works from the cloud).

### Old Welsh genealogies and Roman histories from the cloud (30 Nov 2026, Andragathius and the Two Arthurs)
Phillimore's editions read free as archive.org `_djvu.txt`: Harleian 3859 genealogies `ycymmrodor09cymmuoft`, Jesus College 20 `ycymmrodor08cymmuoft` (OCR splits columns: grep a name, then read the lines around it). Bartrum's Welsh Classical Dictionary `_djvu.txt` gives each name's sources (HG, JC numbers). Rees's Cambro-British Saints `livesofthecambro00reesuoft`. Zosimus at tertullian.org, Socrates/Sozomen at newadvent.org, Orosius Latin at thelatinlibrary.com. Giles's Historia Brittonum numbers Arthur's battles §50 (fordham `nennius-full.asp`), not 56.

### A group of saint pages that share sources (30 Nov 2026)
- Put the shared `CITES`, `_c()`/`_p()` helpers and the reading list `REFS` in the first file (`src/saintpages_04la.py`); the others `from saintpages_04la import _p, REFS`. Each file still needs `PEOPLE`, `PICS`, `REGION`, `LL`, `LONG`.
- Every name in `REGION[...]["places"]` must be a key of `saints.LL`: add new ones in the file's own `LL` (lat, lon, English name, False). Delete any old joint `S(...)` entry in `src/saints.py` the new pages replace.
- A Welsh translation by a helper is checked item by item: same count, same `##`/`||`/`>`/`!!`/`->` prefixes, same `[[cite:]]` markers.
- Cloud can't reach Coflein or the Commons API; read them in the PC's built-in browser (`get_page_text`, or `fetch()` to the Commons API in `javascript_tool`).
### Excavation detail from Springer chapter abstracts (30 Nov 2026)
For a site with a published dig monograph, `api.crossref.org/works?query=<site>` lists every chapter DOI. Each `link.springer.com/chapter/<DOI>` page opens from the cloud and its Abstract section gives the dig's findings chapter by chapter; cite each chapter as its own source. Open-access articles (`link.springer.com/article/...`) give full text. Used for Castell Henllys (Mytum 2013; Mytum and Meek 2020).

### Reading old Archaeologia Cambrensis digs from the cloud (30 Nov 2026)
Welsh Journals (journals.library.wales) blocks the cloud and its page text will not load by script, but its **search results** show the OCR text of each matching page. In the built-in browser on Ifan's PC, search the report's title plus a few words you need (e.g. `"Dinas Emrys" Chi-Rho amphora`, year range set), and read the snippets with `get_page_text`. Cite the report (author, volume, year) with the search link. Used for Savory's Dinas Emrys (1960) and the Tre'r Ceiri digs of 1903 and 1906.

### Site search: misspellings and famous names (30 Nov 2026)
- `src/static/search.js`: `ALIAS` puts old or wrong spellings right ("cultch" → Culhwch, "eisteddford"); a word with no hits takes the nearest site word (2 letters off from 6 letters up).
- `PIN` sends a well-known name that isn't in a page's title to that page first ("Llewelyn the Last", "ein Llyw Olaf" → Llywelyn ap Gruffudd); keys are the plain words after `ALIAS`, without "the"/"of".
- Test against a built site: serve `_site`, open the search box with Playwright, type, read `.sx-list a` (copy `src/static/search.js` over `_site/search.js` to try a change without a rebuild).

### Tidying the notes so threads read less (30 Nov 2026)
Every thread reads `CLAUDE.md` and often `SKILLS.md`, `TODO.md`, `notes/master-list.md`: keep them short. Move old "New skills" entries word for word to the end of `notes/skills-archive.md` with a Python script that also appends `- <heading>: lines A–B` to `notes/skills-index.md` (check with `sed -n A,Bp`). One open-jobs list (`notes/master-list.md`); `TODO.md` holds only detail the list points to. Never drop a rule: shorten wording or point to `EDITORIAL.md`.

### Small checks from the 29 Nov outside review (30 Nov 2026)
- Event pages' "battles of the time" (`src/eventpages.py`): a battle matched by name counts only within 25 years of the event and as a whole word (`re.search(r"\b…\b")`), so Cardiff 1883 no longer offers Cardiff 1404.
- What's New page lists for old batches: add `"<page>.html": [ids…]` to the page-lists dict in `src/whatsnew.py`.

### Coflein and Commons from the cloud, through the PC's built-in browser (30 Nov 2026)
Coflein and Wikimedia Commons answer the cloud with 403/429, but the Claude desktop app's built-in browser on Ifan's PC reads them (no approval prompt needed). Coflein: navigate to `https://coflein.gov.uk/en/site/<NPRN>/` and read the page text. Commons: on any commons.wikimedia.org page, run a JS `fetch` of the API (`generator=search&prop=imageinfo&iiprop=extmetadata|size&iiextmetadatafilter=Artist|LicenseShortName&origin=*`) to list file, author, licence and size in one go; use them as `"c:<file>"` with an `EXTRA` line in `src/pictures.py` (the PC fetcher keeps a copy later). New hub pages copy `src/palaces.py` (cards on top, story below; own `rp-` cites gathered by `src/place_long.py`).

### Hillfort pages, and reading Coflein and Commons when the cloud is blocked (30 Nov 2026)
A ten-minute hillfort page is a place page: `_p(...)` in `src/places2.py` plus `src/place_long_hillfort_<id>.py`, listed in `HILLFORTS` in `src/place_long.py` (Mynydd y Gaer first). Coflein and the Commons API refuse the cloud; with Ifan's PC linked, open them in the built-in browser (`Claude_Browser__navigate` then `get_page_text`). Coflein search: `coflein.gov.uk/en/search?term=<name>`. Commons pictures near a fort: run `fetch('https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=geosearch&ggscoord=<lat>|<lon>&ggsradius=2500&ggsnamespace=6&prop=imageinfo|coordinates&iiprop=extmetadata|size')` with `javascript_tool` and check each file's coordinates (several hills share a name). A "c:<file>" picture needs its credit in `EXTRA` in `src/pictures.py`.

### Ko-fi, Patreon and the Shop page (30 Nov 2026)
- Links and wording live in `src/support.py` (KOFI, PATREON): end card on every long read, line under the long-read byline, footer box, Shop page `shop.html` (/en/shop, /cy/siop, items "coming soon").
- A top-level page can have its own Welsh address via `CY_TOP` in `src/routes.py`.
- `short_reads.py` stops counting words at the support card, so it never props up a short page.

### Checking a historical fact across the whole site (30 Nov 2026)
For one fact (e.g. Edward II made Prince of Wales in Feb 1301, aged 16, not as a baby), grep `src/` in English and Cymraeg for the subject plus the wrong idea (`infant|baby|baban|fab bach`, the quote ‘never a word of English’), read each hit, and fix only the wording that is wrong; Welsh text is often split across string lines, so grep half-phrases too.

### One main page per search (30 Nov 2026)
When several pages compete for one search (four Tonypandy pages for "Tonypandy riots"), keep the event page's title for that search and give the others a different angle in a new `T<n>/D<n>` batch at the end of `src/seo_gsc.py` (the battle page became "Churchill, the Troops and the Rhondda Valley"). Then ask Ifan to Request indexing on the main page only.

### Check a new src file name is free in main first (30 Nov 2026)
Before writing a new `src/place_long_<era>_<x>.py`, run `git ls-tree --name-only origin/main src/ | grep place_long_<era>` after a fetch: another thread may have taken the suffix since your branch began (I nearly overwrote the museums' `place_long_modern_d.py`). Dams now use `_g` and `_h`; `place_long.py` only loads `""`, `_b` … `_h`, so add a suffix there when those run out.

### Commons and Hansard through a web-fetch helper (30 Nov 2026)
When the PC's picture job is slow, a web-fetch helper can read the Commons API from the cloud (`generator=search&gsrnamespace=6&prop=imageinfo&iiprop=extmetadata|size`): file, author, licence and size in one go; `Special:FilePath/<file>?width=500` then gives a thumbnail to look at (space the requests ~8 s apart or it returns 429). Old Commons debates: `api.parliament.uk/historic-hansard/sittings/<yyyy>/<mon>/<dd>` lists the day; a long debate runs on under the next heading. Geoff Charles's NLW photographs (CC BY-SA 4.0) cover most of Wales 1940s–70s.

### Sweeping What's New for a banned topic (30 Nov 2026)
To take a topic out of every What's New line (Google, searches, visits), grep `src/whatsnew.py` for the English and Cymraeg words (`google|searched|most-visited|popular|poblogaidd|chwilio amdan|chwilir`), then swap each phrase in a short Python script that asserts each old phrase occurs exactly once, so nothing else changes.

### Short old poems to ten minutes (30 Nov 2026)
A poem page under 3 minutes can still reach ten when Ifan asks: give it a companion introduction (`src/textintro_*.py`, INTRO[id]) of about 2,000 words, on the poet, the patron, the form and the manuscripts, leaving the poem and translation untouched. Run at most two helper builds at once: three together ran out of memory.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.
