# Skills

How things are done on History of Wales (start with `CLAUDE.md`). Each line is the short version. The full wording of everything here, word for word, is in `notes/skills-archive.md`: find the entry name in `notes/skills-index.md` ("Full SKILLS.md before the 2 December 2026 shortening" holds the long form of every section below), then read only those lines (`sed -n 2924,2933p notes/skills-archive.md`). Never read the archive whole.

**Adding (Ifan, 10 and 24 Nov 2026, every thread):** each new skill or fix gets an entry under "New skills": a dated heading, then 1–3 short lines (what, where, the key command or gotcha). If it replaces an older note, change that note. Over about 20 KB, the daily tidy moves the oldest entries word for word to the archive and index.

## Every skill by topic

Names in quotes are archive entries (look them up in `notes/skills-index.md`).

- **Domain, DNS, email:** DNS at Cloudflare (123-reg only the registrar); one SPF line `v=spf1 include:spf.improvmx.com include:spf.brevo.com ~all`; "Custom domain", "Email address".
- **Publishing:** see below; older: "Cloudflare Pages", "Publishing without GitHub Actions", "Moving to a new repository".
- **The Mini-PC:** see "Jobs on the PC" and "PC copy" below; scheduled tasks need a PowerShell line from Ifan ("Scheduled tasks on the PC: Ifan runs one line"); Remote Control for git and long runs; blocked sites through its built-in browser ("Reading blocked sources through the PC's built-in browser").
- **Readers and Google:** GoatCounter and Search Console through PC jobs `stats`/`search` (`notes/searchconsole.md`, key stays on the PC), Monday report ("Reader numbers and the weekly Monday search report"); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Checking page-not-found errors", "Checking every Google page's title against its searches"; YouTube ("Adding a YouTube channel when watch pages are blocked").
- **Addresses and Menu:** below; "Reordering the Menu and phone bottom bar", "Move a whole section to a new address", "Menu shows the section you are in", "Old addresses forward to the new ones".
- **Building and checking:** below; "Five-minute build check", "The release check", "Phone screenshots need a local server"; repeated wording, Cysill, LanguageTool (archive).
- **House-rule build checks:** `src/miles_rule.py`, `src/phone_rows.py`, `src/titlecase.py`, `src/cymraeg_rule.py`, `src/placename_rule.py`, `src/wide_text_rule.py`, `src/card_borders.py`, `src/short_reads.py` (five-minute floor), `src/site_checks.py`, `src/routes.py` (links, findable); `node tools/key_pages_test.js <pages>` before every merge.
- **Writing pages:** checklist below; long reads, person, event, place, battle, saint, castle, hillfort pages, top-ups ("Moved from New skills" sections of the index); "A long read on a searched old poem", "Sources beside the claims".
- **Pictures:** below; "Tall pictures without black side bars", "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page". A replaced picture needs a new file name (cached 30 days, `src/static/_headers`).
- **Library and old books:** archive.org text and hOCR, two-scan votes, EEBO-TCP, Bavarian State Library OCR ("The library…" and book entries); mend only certain scan slips, old spelling kept ("English from an hOCR scan").
- **3D:** courts in three.js/Blender, 360° pictures, stop pictures `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's models `tools/add_recon.py` ("Ifan's 3D reconstructions"); home dragon ("The opening screen", "Lifelike dragon fire").
- **Audio:** "Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"; at most once a week, pages of 10+ minutes only.
- **Money:** never a paid service before Ifan agrees a cost ("Paid services: cost first"); Bookshop.org links `src/bookshop.py` (affiliate 18907, "Bookshop.org buy links"); Ko-fi/Patreon/Shop `src/support.py`.
- **Welsh checks:** Cysill on Ifan's PC ("Checking the Welsh with Cysill"); Mondays at noon `tools/spellcheck/check_welsh.py` ("Weekly Welsh spell check").
- **Maps:** `pin_map` in `build.py`; Cadw data on old OS maps ("Ley lines"); place-name decoder `src/placenames.py`.
- **Search and Browse:** "Newcomer navigation" (search.js filters, Start here, `src/browse.py`, `NAV_BIG`, `src/mentions.py`), "Short search words and slow-phone timing".
- **Notes and memory:** `CLAUDE.md` under 150 lines, memory 60–80 lines, daily 6 PM tidy ("Archiving finished notes", "Tidying the notes and the PC folder").
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…").

## Publishing

- The Mini-PC publishes `main` to Cloudflare Pages (project `historyofwales`) every hour on the hour when `main` changed, and after midnight: task "History of Wales publish", `_work\publish\publish.ps1`, log `publish.log`, `status.json`. Live yet? `tools/publish_watch.py` ("Knowing a publish went live"). Publish at once: Remote Control, `schtasks /run /tn "History of Wales publish"`. GitHub can't connect to Cloudflare (account flagged 18 Nov).
- Max 20,000 files a deploy; share pictures have their own project ("Staying under 20,000 files").
- IndexNow runs after each upload (`tools/indexnow.py`, state `_work\publish\indexnow-sent.json`, delete to resend all; key `INDEXNOW_KEY` in `src/seo.py`).
- Weekly email: Mondays 07:00 from the PC, `_work\email\weekly-email.ps1` → `tools/weekly_email.py`, Brevo list 3, key in env var `BREVO_API_KEY`; test `-TestTo you@example.com`; log `email.log`.
- "git pull refused": `publish.ps1` resets `src/quiz_weeks.json` and `src/added.json` before pulling; if the site looks stale read `publish.log`. Commit `src/added.json` yourself after building.

## Jobs on the PC (Actions is off)

- Scripts in `_work\jobs\` (not in git; own clone `_work\jobs\clone`, log `jobs.log`). Daily 09:30 live check (`tools/live_check.py`), Mondays 10:00 link check (`tools/check_links.py` → `notes/link-report.md`), monthly `fetch_sources.py` (1st) and `sites_fetch.py` (2nd). Emails only on a real problem (`tell-ifan.py`, once a day), except the live check, which since 4 Dec 2026 pushes `alerts/live-check.txt` to the `pc-alerts` branch instead (`-Test` fakes one) for the hourly cloud check to tell Ifan in chat (`tools/pc_alerts.py`).
- **Ask the PC from the cloud:** fill the input file (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), push `tools/pc_jobs.json` to your branch: `{"branch": "claude/x", "id": "new-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats`, `search`. Results come back to your branch in ~20 min with `tools/pc_jobs_done.json`. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. Commons categories use up `max` first: one or two small categories a job. Remove `_research/` and `tools/pc_jobs*.json` before merging.
- PC off (no answer in 40 min): ask Ifan for screenshots and carry on.
- Actions, if it comes back: nothing on push to `claude/`, manual workflows only, `concurrency:` groups ("Keep Actions runs low"). Every job `continue-on-error: true` except deploy, live-check and weekly-email, which open one issue via `tools/tell_ifan.sh` ("Emails from GitHub").

## Pictures when Commons has nothing

- Geograph: use its Commons copies (`hastemplate:Geograph <place>` in a `research` job), CC BY-SA 2.0, credit the photographer.
- Old-book engravings: `tools/book_pictures.py` (job `bookpics`): ask for contact `sheets` first, then `cut` boxes; credit "<book>, <year>".
- Museum objects: Amgueddfa Cymru's own Commons photos (`Category:<site>`), credit "Amgueddfa Cymru – Museum Wales".

## Building

- `python3 build.py` reads `src/`, writes `_site/`; `CARDS=0` skips share pictures, `SEO_OFFLINE=1` skips the live look-up. One build, then look at the pages you changed.
- Bilingual with `bi()` (`.l-en`/`.l-cy`); Welsh dates CC/OC.
- Must run on Windows: no `fork`, no `%-d`; same output every time (`zlib.crc32`, never `hash()`).

## Addresses and finding pages

- Build names like `person-x.html`; `relocate()` in `src/routes.py` moves them to `/en/people/x`, `/cy/pobl/x` and rewrites links (`hcRoute()` in scripts, Welsh slugs in `CY_NAMES`). Old addresses get 301s from `redirects()`; check on the 15th, remove under 10 a day.
- `findable()` stops the build on a page with no link in, over 4 clicks deep, or a section missing from the Menu (`NAV_GROUPS`) or footer (`explore = [`).

## Adding content: the checklist

- `EDITORIAL.md` before any text, `STYLE.md` before any look change.
- New history → top of `NEWS` in `src/whatsnew.py`, with a picture.
- Sources beside claims (`[[cite:key]]`, `src/cites.py`, keys with hyphens), a reference list, never Wikipedia (the build warns).
- A real picture (`src/pictures.py`); a new person needs `PERSON_PHOTOS_MORE` in `src/photos2.py`.
- New long read in `STORIES` plus a `STORY_SUBJECTS` line in `src/related.py` ("Where a new long read shows up").
- Whole cards are links (`wl-card`, `wl`, no "Read more"); `python3 tools/check_repeats.py`; ages from `src/ages12.py`.
- Grow a page by weaving new parts into the story in date order and removing its `src/five_*.py` ADD entry (model: Rhys ap Maredudd, `person_long_glyndwr_c.py`).

## PC copy

- `D:\Website\historyofwales.cymru` is a Git clone that pulls itself daily at 6 PM (`_work\daily\update-historyofwales.ps1`, `daily.log`). Work folders and worktrees go in `_work\`, deleted when done.
- Keep: `_work\publish`, `_work\jobs`, `_work\daily`, `_work\email`, `_work\audio` (whole), `_listen\pages.json`, `.cache\cards`, `.wrangler`. Deletes only through Remote Control, to the Recycle Bin, after Ifan's yes; his files outside the clone are his.
- Stale locks clear themselves (`Test-StaleLock` in `_work\jobs\common.ps1`); delete locks or kill processes only on Ifan's own words.

---

## New skills
- **OCR a scanned book PDF (4 Dec 2026):** when `pdftotext` gives almost nothing (NLW Welsh Journals scans), `apt-get install -y tesseract-ocr`, `pdftoppm -r 200 -gray -png`, then `OMP_THREAD_LIMIT=1 xargs -P4 tesseract` (without the limit, 4 jobs fight for threads and run ~20x slower). Keep the OCR text in the scratchpad, not the repo. Used for the Builth longhouses page (`src/lr_builth_longhouses.py`).
- **Welsh Journals Online (4 Dec 2026):** journals.library.wales blocks curl (Cloudflare check); use the built-in browser on Ifan's PC. Search address: `https://journals.library.wales/search?query=<words>` (quotes for a phrase); results give journal, volume, year, page. Most post-1900 articles are in copyright: facts in own words, credit the author. Ideas list: shared folder `book-pages/welsh-journals-ideas-4dec.md`.
- **Reading-time labels (4 Dec 2026):** `src/read_time.py` (`RT.fix(out)` near the end of `build.py`) counts each built page's article text at 230 wpm (poem in full counts; source-chip notes, captions, `<aside>`, buttons don't) and rewrites every "N min" label: byline, contents list, long-read cards and `data-time`, Browse, trail stops. Hand-typed `mins=` no longer matters. Gotcha: source chips hide long notes in the page, so a plain text count of a page is often 2–3× the real read.
### A new card on the Symbols hub (4 Dec 2026)
New symbol = one tuple in `SYMBOLS` (`src/features.py`), its page in `SYMBOL_PAGES` and card picture in `sym_pic` (`build.py`, `symbols_page`), the slug in the "lit" Menu group list, and the page itself as `src/lr_<name>.py` (auto-loaded). `!! <key>` pictures must be keys in `src/gallery_photos.py` (the build stops otherwise); a literal `/|\` in a Python string needs `\\`.
### Afternoon site check fixes (4 Dec 2026)
`tools/fetch_photos.py` runs from the cloud now (Commons thumbnails), but Wikimedia answers 429 after ~8 pictures: re-run after a minute or two, it skips ones done. Phone overflow finder: Playwright at 375 px, scroll the page, list elements whose `getBoundingClientRect().right` passes `clientWidth` (fact tables: `overflow-wrap: anywhere` on `table.kv td`). Print: `@media print` block at the end of `src/v6.css` sets reading text dark on white. Home daily challenge rechecks the UK date on `visibilitychange` and once a minute (`dailyRecheck` in `src/app.js`).
- **IndexNow import loop (4 Dec 2026):** `tools/indexnow.py` imports `seo` then `routes` (not `refs` first like `build.py`), so a `bk_*`/`lr_*` long read that loads a module importing `refs` (e.g. `lawsacts`) left `kings_before_rome` half-loaded: IndexNow failed after every publish while the build passed. `refs.py` now uses `getattr(_KBRF, "WIRE", {})` and `kings_before_rome.py` adds its lists to `refs.REFS` itself; `build.py` stops if `python -c "import seo, routes"` fails in `src/`. The next good send catches up every missed page (`--state indexnow-sent.json`).
- **Wales Today sources without a feed** (4 Dec 2026): Golwg360’s RSS is `https://golwg.360.cymru/ffrwd` (strip its `?mtm_` codes); the Senedd has no RSS and blocks headless browsers, so `src/forum.py` reads the “Latest” cards (`grid-item__title-link` + `aria-label`) from senedd.wales / senedd.cymru news pages with urllib. Add a source to `WT_SOURCES`; saved copies `src/wales_today_news.json`. Per-source colour needs `.yn-list.wt-x a` (YN_CSS repeats per block).
- **A long read in `src/lr_<name>.py` (4 Dec 2026):** `src/kings_before_rome.py` auto-loads every `kbr_*`, `bk_*` and `lr_*` file, so such a file holds STORY (`figs={}`), CITES and WIRE (cy_slug, picture, related, subjects, refs) and must NOT `import refs` (circular); copy `src/lr_calennig.py`. Then only `pictures.py` EXTRA, `src/localstories.py`, the town `see` list (`src/ref_towns.py`) and What's New need adding by hand.
- **Phone Filter button (4 Dec 2026):** long reads and Browse A to Z filters (`.sf`) fold behind one Filter button on phones: `sf_toggle()` + `SF_FOLD_JS` in `build.py` (browse uses `g[...]`), CSS in `src/browse.css`. The script sits straight after the filters so they never flash open; a coloured left strip needs `border: 1px solid var(--edge)` too (card_borders check).
### A person in a second People group (4 Dec 2026)
`EXTRA` in `src/people2.py` (group key → slugs, key also in `FIELDS`) puts people in an extra filter chip and badge without moving their own field; app.js reads `D.PEXTRA`. First use: "Heroes of the Mabinogi" (`?field=mabinogi`).
### A news-led long read: Llandovery College (4 Dec 2026)
`src/llandovery_college.py` (STORY + CITES, wired in `features.py`, `cites.py`, `routes.py` CY_NAMES, `related.py`, `pictures.py` EXTRA/PAGE). For current news, confirm the date in two outlets that agree (Nation.Cymru, Herald.Wales) and note any that differ in the file's comments. Commons category listing from the cloud is rate-limited: run the `api.php?generator=categorymembers&prop=imageinfo` fetch in the built-in browser on commons.wikimedia.org instead; `Special:FilePath/<file>?width=600` still downloads from the cloud.
- **Local Stories hub (4 Dec 2026):** `src/localstories.py`; a new local long read needs one line in `STORIES` (id, county key from `COUNTIES`, all 22 counties, Powys first); empty counties show "Coming soon". Welsh address via `CY_TOP` in `src/routes.py` (`/cy/straeon-lleol`). Gotcha: class `ls-back` is the Listen player's back button, so the hub's link-back box uses `locs-back`.
- **A hub of new place pages from per-page files (4 Dec 2026, universities):** `src/unis.py` imports `place_long_uni_<id>.py` files (each with `CITES`, `LONG`, `ROWS`) and turns ROWS into places3 entries, links, people and Commons pictures; `src/place_long.py` adds `unis.MODS` to its FILES. The hub `src/unishub.py` mixes place cards with existing event pages (`OTHER` dict of titles/lines/era). Helper brief: `/mnt/project-files/universities/helper-brief.md`. The full build takes over 10 minutes: run it with a 40-minute background timeout.
### Searched places with no page, straight to 10 min (4 Dec 2026)
- Village: `T(...)` row in `src/villages.py`, one-line LONG in `village_long_*.py`, picture in `town_pics.py`, then `ADD["town:town-<slug>"]` in a `five_ten_*.py` (`src/five_ten_gsc0412.py`). A hill or site: a `dict(id=...)` in `src/more.py` PLACES plus `LONG[id]` in a new `place_long_<era>_<x>.py` (`place_long_ancient_g.py`), picture in `pictures.py` PAGE + EXTRA.
- Commons API is 429 from the cloud: run the `api.php?action=query&list=search&srsearch=intitle:<place>&srnamespace=6&format=json` and `prop=imageinfo&iiprop=extmetadata` queries in the PC's built-in browser for filenames, authors and licences.
- **Share and read-on box after long reads (4 Dec 2026):** `story_end_box()` in `build.py` goes straight after the last paragraph (before the sources) with `<!--read-next-->` in front so the cards never count as words; `share_row()` gives a Facebook sharer link (`.fb-share`, site.js swaps in the canonical address so Cymraeg pages share the Cymraeg one) beside the site's own `data-share` button. Don't reuse class `share-row`: the hero's Share button already has it.
- **Commons picture names when the API says "too many requests" (4 Dec 2026):** retry `api.php?action=query&list=categorymembers&cmtitle=Category:<Castle>&cmtype=file` (or `list=search&srnamespace=6`) with a 30-second wait between tries; read author/licence from `File:<name>?action=raw`. geograph.org.uk shows a security check from the cloud. Files that still 429 on download go to the PC `photos` job.
- **Welsh page showing to English searchers** (4 Dec): Google may rank the `/cy/` twin for an English query (Port Eynon, position 5, 0 clicks). hreflang was already right; fix is a `TC`/`DC` title in `src/seo_gsc.py` that leads with the name people type and a hook. Read Search Console Pages.csv for `/cy/` rows with many showings.
### PC alert to chat (4 Dec 2026)
A PC job reaches Ifan in chat with no email: force-push a text file to its own branch (`pc-alerts`, never main); the hourly cloud check reads it with `git fetch origin pc-alerts` and `git show FETCH_HEAD:<file>`, with a state file so each alert is told once.
### Growing saint pages to ten minutes (4 Dec 2026)
List: `/mnt/project-files/work/saints-research/grow-to-ten.md` (LBS 800+ words). One helper per batch file (two helpers in one file clash). Count running words from `person_long.LONG[id]["en"]` without `||` rows or cites: other files (`five_b*.py`) add paragraphs to the same page, so check them first to avoid repeats.

- **Word sweeps across the site (4 Dec 2026, "tales" to "stories"):** a script over `src/*.py`, `build.py`, `src/refs*.py` replacing the lowercase whole word, skipping hyphen/underscore neighbours (cite keys, slugs, module names), words inside ‘…’/“…” quotes, `"word"` code strings, `word=` keyword args and lines saying "never"; then `py_compile` every changed file and build.
- **UK date in the browser (4 Dec 2026):** daily challenge, home card and weekly quiz use `ukYMD()`/`ukKey()` (`Intl.DateTimeFormat` with `timeZone: "Europe/London"`, `formatToParts`), never the visitor's own date; the home card reads the game's fixed puzzles from `DATA.DAY` (`home_data()` in `build.py`). Test with `node tools/review_checks_test.js` (other time zones, punctuation search, Welsh 404).
- **Welsh 404 (4 Dec 2026):** Cloudflare Pages serves the nearest `404.html`, so `cy/404.html` (`not_found_cy()` in `build.py`) gives missing `/cy/` addresses a Welsh page with `lang="cy"` in the HTML itself.
- **One publish date (4 Dec 2026):** `first_published()` uses the What's New date when What's New links the page within 3 days of its first build, and the UK calendar day otherwise, so page, structured data and What's New agree.
- **Pasted draft into an existing event page (4 Dec 2026):** reweave the whole page in one `src/woven_<name>.py` (`WOVEN["event:<English title>"]`), new chapter in date order; its anchor comes from the English heading (`head_ids`: "Who Paid for Care Before the NHS?" → `#who-paid-for-care-before-the-nhs`), so link that. Scanned Acts on legislation.gov.uk have no text layer: `pypdf` page split + `pdftoppm -r 130` and read the image. lordslibrary.parliament.uk blocks curl (Cloudflare); cite the Act/Hansard/TNA instead.
- **Research-news finds into old pages (4 Dec 2026):** rcahmw.gov.uk, library.wales and Commons' API (rate-limited from the cloud) open in the PC's built-in browser (`Claude_Browser__navigate` + `get_page_text`/`javascript_tool`). Add a fig to the page's `LONG` `figs` (ADD entries carry no figs) and put `!! key` in the ADD text; `python3 tools/page_lines.py` shows which file holds a page's last paragraph.
- **Splitting a long list page (4 Dec 2026, site review 14):** `onthisday_pages()` (year page + `onthisday-<month>.html`; link a day with `otd_href(md)` in Python, `otdHref(md)` in app.js), `whatsnew_pages()` (newest `WN_LATEST` lines + a page per week, `_wn_part(d)`), `PCR.pages()` in `src/piccredits.py` (a page per letter). New pages need a picture in `src/pictures.py` PAGE and a card border `1px solid var(--edge)` with any coloured left strip (build stops otherwise). Old `onthisday.html#d-MM-DD` links forward by script.
- **Lighter home data and two-step search (4 Dec 2026, items 12–13):** `home_data()` returns data-home.js plus `data-home-more.js` (age pop-up words, all Did you know? facts but the next few days'); app.js `loadMore(cb)` fetches it after load or when first wanted. Search fetches `search-core.json` (titles) then `search-text.json` (descriptions, same order) in `load()`; `search.json` still holds everything.
- **Offline cache by size (4 Dec 2026, item 22):** `src/static/sw.js` keeps 3D model parts (`recon/*/model-data.N.txt`, .glb, .gz, .bin, any file over 2 MB) in their own cache, at most 250 MB, oldest out first, none over 60 MB, nothing new once storage is half full. `src/site_checks.py` wants "waitUntil" on any line that stores a copy.
- **Text of old scanned books (4 Dec 2026):** before OCR, look for the book on archive.org (`advancedsearch.php?q=title:(...)&output=json`, then `/metadata/<id>/files` for a `_djvu.txt`). Cambria Triumphans (b30458213) and Jones's Relicks (musicalandpoeti00jonegoog, musicalpoeticalr00jone) came this way; copies in the project's `book-pages/ocr/`.
- **Shop page items (4 Dec 2026):** cards live in `secs` in `shop_main()` in `src/support.py`; a card with `buy=(url, price)` gets a Ko-fi Buy button, without it "Coming soon". Only list things Ifan really sells or is making (castle prints for Redbubble); the hero line and description are in `build.py` (`pages["shop.html"]`). A build that runs past midnight fails the today.html check: just build again.
- **Reading old Latin books on archive.org for word pairs (4 Dec 2026):** `curl -sL https://archive.org/download/<id>/<id>_djvu.txt` gives the OCR text; grep `Hebr`/`Heb.` to find the comparisons, and for column tables (Rowlands’s Comparative Table) look for the row pattern *word | word | Br. | meaning*. Page: `src/lr_welsh_hebrew.py`; long reads add cross-links in `src/features.py` (loop on `_KBR.IDS`).
- **Archives hub, filter chips on a static hub (3 Dec 2026):** `src/archives.py` (archives.html): cards with several links each are `<article class="s-card ar-card" data-k="mss abr">`, chips are buttons with `data-v`, a 6-line inline script hides cards; `.s-card .txt p` is line-clamped, so unclamp in the page's own CSS. Its own `CITES` load in `src/cites.py`; `backlinks()` adds an "Explore all the archives" button to every linked page before the language split. Draft fixes: the Book of Aneirin is owned by Cardiff but kept at the NLW since 2011; Great Sessions records are mostly at the NLW; Cadw cares for 132 places (cadw.gov.wales "Who we are"). glaniad.com is now a gambling site: never link it.
- **3D box line (Ifan, 3 Dec 2026, every model incl. future ones):** "Best Viewed on Full Screen" / "Gorau ar y Sgrin Gyfan" sits above "About NN MB to load" in `place_block` in `src/recon3d.py` (class `rc-full`); keep `mb` in RECONS up to date when a model grows.
- **Menu big list (Ifan, 4 Dec 2026):** `NAV_BIG` in `build.py` feeds the Menu's big list on PC and phone alike (Home + 11, so 12); no row is hidden on phones any more (the old `.m-desk` class that hid Play is gone). Subtitles live in the same tuples, both languages.

Full wording of the entries below: archive, "New skills as of 3 December 2026, evening (word for word)".

### Ifan's CGI: upload, replace, review (3 Dec 2026)
- Upload/replace: fetch his newest copy from the PC, run `add_recon.py` (now via `python3 -c "import sys,runpy;sys.path.insert(0,'src');import refs,routes;sys.argv=['tools/add_recon.py','<outputs>','<id>'];runpy.run_path('tools/add_recon.py',run_name='__main__')"`, circular import), entry in `src/recon3d.py`, test every stop with `tools/recon_stops_test.js` on phone, poster via `tools/recon_poster.js` (or keep the old `poster.webp`), What's New line, old tour `RETIRED`; say "live" only once `version.txt` has the merge. Welsh viewer words: `tools/recon_cy/<id>.json`, `add_recon.py --cy <id>`; never touch his app.js.
- Review: picture every stop, mark problems on the screenshots, save numbered JPGs plus `review.md` (right / fix / stories to add / sources: Cadw, Coflein) in `/mnt/project-files/<place>-review/` (re-checks in `second-check/` etc., real photos in `reference/`). Never change his files.

### Ebook rebuild after proof edits (3 Dec 2026)
Book-only date labels in `KD_YEAR` (`tools/make_ebook.py`); text in `src/data.py`. If the site moved on, build from the proofed commit plus only the approved edits (`git worktree add --detach`, `git apply`, `OUT=... python3 tools/make_ebook.py`). Check credit splits with `pdftotext -layout` first.

### Site fixes of 3 Dec (3 Dec 2026)
What's New key `"YYYY-MM-DD|link"` splits one day's line; poem contents for library parts with 5+ poems (`poem_toc`, `#poem-47`, `#poem-47-en`); closed places `STATUS` in `src/visit.py`; quiz feedback `.lw-fb` in `src/schooltrails.py`.

### Pages and long reads (3 Dec 2026)
- Short texts/ page: `INTRO[id]=dict(en,cy,at=N)` in `src/textintro_ten_*.py`, then remove it from `src/short_reads_known.txt`. Symbol/lawbook reads `lr_*.py` (`SYMBOL_PAGES`/`LAW_BOOK_PAGES`); book reads `bk_*.py` plus id in `SHELF`; old-book sections spliced in `src/oldbooks.py` by exact heading.
- Woven pages: `src/woven_<batch>.py` `WOVEN["kind:key"]`, start with `python3 tools/page_lines.py <kind> <key>`. Town top-up keys `"town:town-<slug>"`.
- Titles: `src/seo_gsc.py` overrides `page()`. Footer support card `SUP.foot_card()`. Shire maps with pins: `src/bk_llywelyn_conquest.py`.
- "Minute read" label counts story words only (`minutes()` in `person_long`/`event_long`/`battle_long`): 10+ needs ~2,100 story words.
- Pasted draft on a page that exists (Bruts, 3 Dec): grow the old long read, don't duplicate. `src/seo_gsc.py` already holds keys for many pages: grep first and edit that key, as a new key higher in the same dict is silently overridden.

### PC jobs and research (2–3 Dec 2026)
- Remote Control may refuse `pc-fetch.ps1`: push `tools/pc_jobs.json` (`"do": ["photos"]`) instead. It may also shorten Commons titles: ask for exact `title`s from picsN.json.
- Reuse same-day PC stats; GoatCounter `pages` are 30-day totals, new pages from Search Console `pages_last_2_days`.
- Coflein: built-in browser, `fetch('/en/sites/<NPRN>')`, DOMParser. Cadw: `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<ref>` (curl). DWB ids `s-SURN-FIR-<year>`.
- Substack feeds: `https://<sub>.substack.com/feed` (subdomain from `substack.com/api/v1/user/<handle>/public_profile`); Wales Today headlines in `src/forum.py` (`hayward_block`).
- Shared saint page for two name-only saints of one district (master list "shared <id>").

### Publishing, 3D size and audio (2 Dec 2026)
- Not live? Build `origin/main`: a failed build stops the upload (restore `src/source_links.json` from `git show <commit>~1:...`).
- Shrink a big model: meshopt QUANTIZE without `quantize()`/`reorder()`, `.bin` parts (`data-bin="1"`), script `/mnt/project-files/glyndyfrdwy-smaller/squeeze7.mjs`; redo after `add_recon.py`.
- Stopped Listen run: move `.m4a`+`.json` pairs to `listen_out_saved` (reused free); `"just": ["arthur:cy"]`; ffmpeg `-nostdin`, 15-minute limit.
