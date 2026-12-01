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

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every hour on the hour when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` and `status.json` beside it; did it go live? `tools/publish_watch.py`, "Knowing a publish went live"). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about an hour.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy: share pictures go to their own project ("Staying under 20,000 files"). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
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

GitHub switched Actions off for Ifan's account on 18 Nov 2026 after 2,300+ runs; **while it is off, ask the PC instead** ("Jobs on the Mini-PC" above). If it comes back: nothing runs on a push to a `claude/` branch (the release check only on pull requests to `main`); research and fetch workflows are manual only (push the request file, then `run_workflow` on your branch, one batched run, small `shards`); never a `push:` trigger on `claude/**`; every workflow gets `workflow_dispatch` and a `concurrency:` group; push commits in batches.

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
### Print-size pictures from Ifan's 3D models (1 Dec 2026)
The site's `poster.webp` files are only 1200 px. `tools/print_render.js` loads a model page from `src/static/recon/<id>/` (or Ifan's own `outputs/<id>.html` from his PC folder, saved as `<id>/index.html`) in headless Chromium with SwiftShader, at 900×600 so loading stays quick (about 2 minutes), then holds `requestAnimationFrame`, resizes to 7680×5120 and saves one frame with `preserveDrawingBuffer` forced on. WebGL clamps it to about 7050×4700, still over Redbubble's 5000 px. Run 3 at once at most (4 CPUs). Never render at full size while loading: each frame then takes minutes. Only use a model once Ifan says it is finished.
### Finding cards that aren't links, and cards that link to short pages (1 Dec 2026)
After a build, measure every English page with `short_reads.words` into a JSON, then walk `_site/en` with BeautifulSoup: inside `<main>`, any `article` or element whose class has `card`, `tile`, `sym`, `tale` or `feat`, with no `<a href>` inside or around it, is a dead card; for linked cards, map `/en/x/y` to `x/y.html` and look up its words (2,200 = 10 min). Result and list: `notes/cards-to-ten.md`.
Making a card clickable: swap `<article>` for `<a href>` (Symbols, Laws). If the card holds its own button (Castles' "Show on the map"), link the title with a stretched link (`::after { position: absolute; inset: 0 }` on the title link, the card `position: relative`) and lift the button with `position: relative; z-index: 1`. Only link a 10+ minute page; add the rest to the pages dicts (`SYMBOL_PAGES`, `LAW_BOOK_PAGES`, `CS.FEATURED_PAGES`) when they go live.

### Ebook fixes and the EPUB (1 Dec 2026)
- Fix facts in `src/` (the site and the book share the words), rebuild, then `python3 tools/make_ebook.py`: it now makes the PDF, the EPUB (pandoc, one file per age) and the cover JPEG together.
- Site-only sentences ("this page", "tap a pin") go in `BOOK_WORDS` in the tool with the book's wording; key dates and people lose the site's evidence labels, `#` heading links and source pop-ups (`plain()`).
- Age timelines now sort by day and month within a year (`era_page` in `build.py`), so 1282 reads Hawarden, Moel-y-don, Cilmeri.
- Proofreading lists from Ifan quote the PDF: pdftotext the book, grep each phrase in `src/` (a small script printing 250 characters around each match), and apply all fixes in one assert-once script. A sentence can also sit in other pages (hub reads, photo captions), so fix those too.
- Recent facts Ifan sends for the book (after the model's knowledge) are checked by web search before they go in; keep only what a source confirms and tell him what was left out. The book drops a ", <year>" ending from a key-date title beside the same year (`key_dates`).
- Book pictures: `clean()` must keep the `<img>` inside the book's own figures (it once deleted them all, leaving captions only). Source links, contents rows and the web address are `<a>` links, which Chromium keeps as clickable links in the PDF. Key Dates and People run on after the text (no forced page break), so no page is left nearly empty; small tables never split.
- A source for a person card in the book (cards have no site sources) goes in `PP_NOTES` in `tools/make_ebook.py`, like `KD_BOOK` for key dates. If one source spills onto a nearly empty page, tighten `.notes` line-height a little.
### Old books for Tudor gentry pages (1 Dec 2026)
Pennant's *Tours in Wales* (ed. 1883, archive.org `toursinwales02penn`/`03penn`) and Grosart's *Love's Martyr* (1878) are full text on archive.org (`<id>_djvu.txt`) and reachable from the cloud; good for the Vale of Clwyd gentry (Catrin o Ferain, Lleweni, Bachegraig). A second top-up for a page goes in its own `src/five_ten_<name>.py`; give its headings names the page doesn't already use.
### Updating one of Ifan's 3D models (1 Dec 2026)
Stage only `<id>.html` and `<id>-preview.jpg` from his outputs folder (it also holds many review `.jpg`s), run `tools/add_recon.py`, set `mb=` in `src/recon3d.py`, then test stops alone with `recon_stops_test.js` (big models take ~50 min, so give it a long timeout). Glyndyfrdwy now carries its own Cymraeg words; `tools/recon_cy/glyndyfrdwy.json` still applies on top. Full steps: archive, "Swapping in all of Ifan's edited 3D at once".

### Commons pictures when the cloud gets 429, and rewriting a pieced-together page (1 Dec 2026)
Commons `Special:FilePath` and the API answer 429 from the cloud, but `upload.wikimedia.org/wikipedia/commons/thumb/<h0>/<h0h1>/<File_name>/1280px-<File_name>` (h = md5 of the name with underscores) often works; retry later if one 429s. For a `!! id` picture in the text, save `src/static/gallery/<id>.webp` (fits 1280×1000) and `<id>-s.webp` (fits 600×800) and add a `GALLERY` line in `src/gallery_photos.py` (`src/photo_files.json` is only for Commons links on person/place photos). A page built from a base text plus GROW and five_* top-ups that reads in the wrong order (Asser) is best rewritten as one file (`src/asser_life.py`) and the old top-ups removed, keeping their cite keys.
### Guarding a look Ifan chose with a build check (1 Dec 2026)
Put the rules in their own stylesheet loaded LAST (`style += read("wide_text.css")` at the end in build.py), use `!important` so later rules cannot undo them, and add a tiny check in `src/` (like `src/wide_text_rule.py`) called near the top of build.py that stops the build if the lines are missing or the file is no longer last. Preview first by injecting the CSS with Playwright `page.addStyleTag` on the built pages and screenshotting before/after.
### Counting pages under a reading time (1 Dec 2026)
After `CARDS=0 python3 build.py`, run `T=2200 python3 /mnt/project-files/five-minute-tools/measure.py out.json` (T = English words: 2,200 = 10 min, 1,100 = 5 min, 660 = 3 min). It prints, per section, how many English pages fall under T and writes every page's word count to out.json. Use it to answer "how many pages are left" questions instead of reading pages.
### Publish alert: one message per outage (1 Dec 2026)
`tools/publish_watch.py` keys a missed publish by the stuck live commit (`"stuck-" + live[:12]`), not by the newest merge, so one outage is told once in the alert thread however many merges pile up behind it; a new message comes only when the live site moves or a different commit sticks.
### Turning Ifan's books into new pages (1 Dec 2026)
For a pile of PDFs in the project folder: read each book's contents pages only (`pdftotext -f 1 -l 20`), grep `src/` and `_site/en` for each topic to see what the site already has, then send Ifan one short list (new pages, pages to grow, books that could not be read) with a usage guess, and wait for his numbers. Books already in the Library in full feed pages from there. Some PDFs are photos of pages with no text layer or hold only a Google cover page: say so, and OCR them (Tesseract) before writing from them. Modern books give facts only, in my own words. Plan and approvals: `/mnt/project-files/book-pages/proposal-1dec.md`.
### Daily Dictionary and Coflein batch: two checks (1 Dec 2026)
Give a running Remote Control session a new job as `instructions` on another `start_remote_control` call (it can't be messaged). Reused cite keys can point at Wikipedia (`lp-llangollen-town`, `pg-edmwnd-cy`): helpers check with `cites.is_wikipedia`, and grep the built pages for "wikipedia" before merging. Earlier steps: `notes/skills-index.md`, "Daily Dictionary people and Coflein sites batch".

### Saint pages at five minutes, and saints known only by a name (1 Dec 2026)
Saint pages must pass the five-minute build check (1,100 English words), so the helper brief (`/mnt/project-files/work/saints-research/BRIEF.md`, lessons 30 Nov and 1 Dec) asks for 1,150 with sourced context: the church, parish and place-name, family from Bonedd y Saint and the kin's churches, the well, feast customs, the kingdom of the time, and neighbouring saints. A saint known only by a name (Ifan, 30 Nov) gets a section on a family or area page instead (e.g. `tyfodwg` with Tudwg), marked `shared <page id>` in `notes/saints-master.md`. Welsh quotation marks go only round real Welsh source words. Word counter: `cd src && PYTHONPATH=. python3 .../wc_saint.py saintpages_06a`.
### YesCymru News switched on (1 Dec 2026)
YesCymru agreed to their headlines (1 Dec); moved off the forum the same day to the What's New page ("From YesCymru", six) and a three-headline box before "Read next" on the Senedd and devolution pages (`NEWS_PAGES`, `news_box` in `src/forum.py`). `src/forum.py` reads both feeds at build time, `https://www.yes.cymru/latest.rss` for English pages and `https://cy.yes.cymru/latest.rss` for Welsh ones (saved copy `src/yescymru_news.json`, keys `items` and `items_cy`); headlines whose title or address says Celt/Geltaidd are dropped. `YESCYMRU_NEWS=0` hides the block.
### School trails and quizzes (1 Dec 2026)
The 12 school trails live in `src/school_trails_a.py`, `_b.py`, `_c.py` (one dict each: intro, six stops linking to real pages with a "Look for" task, talk questions, an 8-question quiz, a `refs` key from `src/refs2.py`); `src/schooltrails.py` builds the hub `school-trails.html` (/en/school-trails/, /cy/llwybrau-ysgol/) and `school-<id>.html`, takes each page picture from its first stop, and reuses the Laws quiz look (`lw-*` classes) with its own small script. A new prefix needs a line in `SECTIONS` in `src/routes.py` and, for the five-minute check, in `src/short_reads.py`. A trail with `featured=True` (the KS2 Famous People page, `_d.py`) may have more stops and questions and shows under "Start Here" on the hub. To check a stop's link before a 9-minute build, list the built pages back to their old names (`routes.SECTIONS` reversed over `_site/en`).
### New museum and person pages wired from ROWS (1 Dec 2026)
Writers put each page's short data (`ROWS`: name, map point, one-liner, picture, links, people) at the end of their own text file; `src/museums.py` reads `ROWS` from `place_long_industrial_g.py` / `place_long_modern_e.py` and `src/pictures.py` takes its `FIGS`. A place that already exists (the National Library is `library`, in `src/more.py`) gets the new text under its old id, and the old shorter `LONG` is removed (the build stops on "written up twice"). New Commons pictures need local copies before the build will use them: call `tools/fetch_photos.py`'s `main()` with `wanted` set to just the new file names (Commons `Special:FilePath` works from the cloud), and keep `src/photo_files.json`'s Windows line endings. `person_long.py` now also reads `_p` files.
### Measure from the live site, build once (1 Dec 2026)
To sort a list of pages before topping up, fetch each live page (`urllib` with a browser User-Agent) and run `short_reads.words` on it: no build needed. Helpers then count only their own added words and skip building; the thread builds once after merging, so no two builds run together (three ran out of memory).

### Does a searched topic have a page? (1 Dec 2026)
For a list of site or Bing searches, `ls _site/en/people | grep -i -E "name1|name2"` (and other sections) finds existing pages fast; measure each with `short_reads.words`, then grow only the ones under 2,200 words that are 3+ minutes. Search titles over about 65 characters get cut with "…" or fall back to the plain name, so count them first.

### Missing pictures stop the build; Commons pictures from the cloud (1 Dec 2026)
`build.py` (`missing_pictures`) stops when any page's `<img src/srcset>` points at a file not in `_site` (the Tryweryn gallery ids had a credit row but no files). A gallery id needs `src/static/gallery/<id>.webp` (fits 1280x1000) and `<id>-s.webp` (600x800). Commons `Special:FilePath/<name>?width=1280` works from the cloud with the site's User-Agent, but rate-limits (429) after a few: wait a minute between tries, a few at a time (`tools/fetch_photos.py` after a build, or the same steps for gallery ids). Library OCR: rewrite only the worst paragraphs from context (a reading of the scan's own words, no new wording); in the Hengwrt Charlemagne English "Marsh" is a scan error for "Marsli".

### GoatCounter "not found" comes and goes (1 Dec 2026)
GoatCounter sometimes answers 404 "not found" for a good stats path (total on 30 Nov, hits on 1 Dec) and works minutes later; `tools/goatcounter_stats.py` now waits and tries a 404 again up to four times.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.
