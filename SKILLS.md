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
- **Slow-phone speed check (5 Dec 2026, outside audit):** Playwright + CDP `Network.emulateNetworkConditions` (150 ms, 1.6 Mbit/s) and `Emulation.setCPUThrottlingRate` 4, serve `_site` gzipped, read LCP/long tasks with `PerformanceObserver` and log `e.element` to see *what* the LCP is. CDP throttling does not change `navigator.connection.effectiveType`, so the 3D still loads. An entrance animation from `opacity: 0` delays LCP until it ends (home intro, 4.1 s); `@keyframes h-in` now starts at `.01`, which looks the same.
- **Gallery viewer extras (5 Dec 2026):** `img.onerror` shows `.g-fail` (Try again adds `?r=` to dodge the cache; Commons link from `data-file`); `.g-live` (class `vh`, `aria-live`) says "Photo n of N: name"; Welsh alt comes from `data-wcy`; thumbnails use `alt="en‖cy"`. Browse `.bz-clear` resets kind, age and words; Places pins say "You" only when `at.mine`.
- **Changing one story told on many pages (5 Dec 2026, who lured Llywelyn to Builth):** grep its key words (`promises\|Bradwyr\|Aberedw`) in `src/` *after* `git reset --hard origin/main` (a stale checkout missed the Llangammarch page); the same story sat in 4 files, each with EN and CY strings (Llangammarch town page, long read, Llywelyn person page, Builth Castle). Edit with one Python script that asserts each old text occurs exactly once.
- **New person page in a hurry (4 Dec 2026, Theophilus Jones):** `P(...)` in a new `src/people2<x>.py` (register in `people2.py`), text in the next free `src/person_long_<age>_<letter>.py` (picked up by itself), portrait in `PERSON_PHOTOS_MORE`, cross-links by adding to `constantine.SEE` from the new file. Cite keys are global: `grep -rn '"<prefix>-' src` before choosing a prefix (`tj-` was Thomas Jones of Khasia). Internet Archive `_djvu.txt` of the 1905 *Theophilus Jones, Historian* and the 1909 *History of Brecknock* gives quotable text in seconds.
- **Pictures inside a plain town page (4 Dec 2026):** `!! <gallery id>` lines in a town `ADD` only draw pictures when the page goes through `prose_bi`; `src/townpages.py` now does that for any town with a `!!` line, and lends it the ready-made Epynt picture boxes (`!! ep-pony-photos`, `src/epynt.py` FIGS). A new gallery picture = a `GALLERY` line plus `src/static/gallery/<id>.webp` (1280×1000 fit) and `<id>-s.webp` (600×800). Wikimedia often refuses cloud downloads (429); try again later or use the PC.
- **Reading a Welsh Journals article in full (4 Dec 2026):** the site's Plain Text tab is often empty. In the built-in browser, the issue manifest `https://iiif.llyfrgell.cymru/manifests/2.0/<issue>/manifest.json` lists canvases (image ids, page labels); open `https://iiif.llyfrgell.cymru/iiif/<image id>/pct:12,9,76,43/1400,/0/default.jpg` (then `pct:12,50,76,44`) and screenshot: two readable halves per page. The image server refuses curl from the container. Used for `src/lr_epynt_last_week.py`.
- **Fact-checking a page before Ifan shares it (4 Dec 2026):** pull the live text with `curl` + a regex tag strip (no build needed to read it), check people against biography.wales, sites against Coflein/CPAT; Coflein and Cardiff blogs refuse WebFetch (403), so use the search snippet and cite the page. Local-society claims (e.g. "first woman doctor from a Welsh university", "secretary to the king") are the usual slips.
- **One story across several pages (4 Dec 2026):** before adding a story (e.g. Builth refusing Llywelyn), `grep -rln` its key words in `src/`: the Builth Castle page (`place_long_castle_b12.py`) already had it, so only the long read (`bk_llywelyn_conquest.py`) and person page (`person_long_castle_dolbadarn.py`) needed it. Reuse the existing cite keys (`cbb-tjones-builth`).
- **Card picture alt text and lighter home data (4 Dec 2026):** `src/alt_fill.py` gives every `scene photo` card picture with `alt=""` the description that picture has elsewhere on the site (same file, any size) and curls apostrophes in captions; `home_data()` in build.py moves timeline event words into `data-home-more.js` (app.js `loadMore()` puts them back). Town headings wrap the Welsh name in `keep-place`, or the place-name rule turns "Cei Connah" back into English.
- **Swapping in a revised model of Ifan's (4 Dec 2026):** `add_recon.py` deletes `poster.webp`; copy it aside first. `recon_test_copy.py` can fail on his newer viewers ("could not find the stop function") but still leaves a usable copy for `recon_poster.js`. Wait for his "finished" and re-copy the HTML right before the swap (he often saves again within minutes).
- **Welsh notes in Ifan's 3D viewers (4 Dec 2026):** all 12 have `tools/recon_cy/<id>.json` (text / attr / canvas, keys = exact English); refresh with `python3 tools/add_recon.py --cy <id>`. Welsh pages add `cy` to the viewer address (`R3D.JS`), so embedded and full-screen both switch. When Ifan sends a new model, re-check for changed English captions (find leftovers: open `/recon/<id>/index.html?cy`, abort `model-data*`, list text nodes with English words). Hint wording differs per model (castle/tomb/abbey/court).
- **OCR a scanned book PDF (4 Dec 2026):** when `pdftotext` gives almost nothing (NLW Welsh Journals scans), `apt-get install -y tesseract-ocr`, `pdftoppm -r 200 -gray -png`, then `OMP_THREAD_LIMIT=1 xargs -P4 tesseract` (without the limit, 4 jobs fight for threads and run ~20x slower). Keep the OCR text in the scratchpad, not the repo. Used for the Builth longhouses page (`src/lr_builth_longhouses.py`).
- **Welsh Journals Online (4 Dec 2026):** journals.library.wales blocks curl (Cloudflare check); use the built-in browser on Ifan's PC. Search address: `https://journals.library.wales/search?query=<words>` (quotes for a phrase); results give journal, volume, year, page. Most post-1900 articles are in copyright: facts in own words, credit the author. Ideas list: shared folder `book-pages/welsh-journals-ideas-4dec.md`.
- **Daily run when usage is high** (4 Dec): reuse that day’s Search Console export instead of a PC stats job, and send 2 helpers with 3 pages each (about 6 pages) instead of 3 helpers.
- **Reading-time labels (4 Dec 2026):** `src/read_time.py` (`RT.fix(out)` near the end of `build.py`) counts each built page's article text at 230 wpm (poem in full counts; source-chip notes, captions, `<aside>`, buttons don't) and rewrites every "N min" label: byline, contents list, long-read cards and `data-time`, Browse, trail stops. Hand-typed `mins=` no longer matters. Gotcha: source chips hide long notes in the page, so a plain text count of a page is often 2–3× the real read.
### A new card on the Symbols hub (4 Dec 2026)
New symbol = one tuple in `SYMBOLS` (`src/features.py`), its page in `SYMBOL_PAGES` and card picture in `sym_pic` (`build.py`, `symbols_page`), the slug in the "lit" Menu group list, and the page itself as `src/lr_<name>.py` (auto-loaded). `!! <key>` pictures must be keys in `src/gallery_photos.py` (the build stops otherwise); a literal `/|\` in a Python string needs `\\`.
### Evening site check fixes (4 Dec 2026)
Search files carry one release mark: `search-core.json` = `{"v","r"}` (asked `no-cache`), `search-text.json` = `{"v","b"}` asked as `?v=<mark>` (kept a year in `_headers`); `search.js` joins them only when marks match, retries, rechecks after 20 min. Big map data goes in its own fingerprinted file via `EXTRA_ASSETS` in `build.py` (`castles-data.js`, `sites-data.js`; add new ones to `DATA_FILES` in `src/cymraeg_rule.py` and `_headers`). Long lists: `content-visibility: auto` in `src/people2.css`. Audio slider: `aria-valuetext` from `said()` in `listen.js`. Words band pause button `.mq-pause` (`app.js`, localStorage `hc-mq-paused`).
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

Full wording: archive, "New skills of 4 December 2026" (lines 3088–3131) and "Moved from SKILLS.md, 4 December 2026 evening tidy" (lines 3056–3086, older 2–3 Dec entries: CGI upload/review, ebook rebuild, 3 Dec fixes, pages and long reads, PC jobs, publishing/3D size/audio), and "New skills as of 3 December 2026, evening".

- **Reading-time labels:** `src/read_time.py` (`RT.fix(out)` in `build.py`) counts each built page's article text at 230 wpm and rewrites every "N min" label; hand-typed `mins=` no longer matters. Source chips hide long notes, so a plain text count is 2–3× the real read.
- **IndexNow import loop:** `tools/indexnow.py` imports `seo` then `routes`; a long read importing `refs` left `kings_before_rome` half-loaded, so IndexNow failed after every publish. Fixed in `refs.py` (`getattr(_KBRF, "WIRE", {})`); `build.py` stops if `python -c "import seo, routes"` fails in `src/`.
- **Long read in `src/lr_<name>.py`:** auto-loaded by `src/kings_before_rome.py` (also `kbr_*`, `bk_*`); holds STORY, CITES, WIRE; must NOT `import refs`. Copy `src/lr_calennig.py`; add `pictures.py` EXTRA, `src/localstories.py`, town `see` list, What's New by hand.
- **Symbols hub card:** tuple in `SYMBOLS` (`src/features.py`), `SYMBOL_PAGES` + `sym_pic` (`build.py`), slug in the "lit" Menu group, page `src/lr_<name>.py`; `!! <key>` must be in `src/gallery_photos.py`.
- **Local Stories hub:** `src/localstories.py` `STORIES` (id, county from `COUNTIES`, Powys first); `/cy/straeon-lleol` via `CY_TOP`; class `ls-back` is taken (use `locs-back`).
- **Universities hub:** `src/unis.py` loads `place_long_uni_<id>.py` (CITES, LONG, ROWS); hub `src/unishub.py` (`OTHER` for event pages). Full build over 10 min: 40-minute background timeout. Brief `/mnt/project-files/universities/helper-brief.md`.
- **News-led long read (Llandovery College):** `src/llandovery_college.py`; confirm current news in two agreeing outlets (Nation.Cymru, Herald.Wales).
- **Searched places with no page:** village `T(...)` in `src/villages.py` + `ADD["town:town-<slug>"]` in a `five_ten_*.py`; hill/site `dict(id=...)` in `src/more.py` + `LONG[id]` in `place_long_<era>_<x>.py`.
- **Welsh page showing for English searches:** fix with a `TC`/`DC` title in `src/seo_gsc.py` leading with the typed name (hreflang already right).
- **Commons from the cloud is rate-limited (429):** run `api.php` queries (categorymembers, search `srnamespace=6`, imageinfo extmetadata) in the PC's built-in browser, or retry with 30 s waits; `Special:FilePath/<file>?width=600` still downloads; `tools/fetch_photos.py` skips done ones on re-run; leftovers to the PC `photos` job. geograph.org.uk shows a security check.
- **Blocked sites via the PC's built-in browser:** journals.library.wales (`/search?query=<words>`), rcahmw.gov.uk, library.wales, lordslibrary (cite the Act/Hansard instead). Post-1900 articles: facts in own words, credit the author. Ideas: `book-pages/welsh-journals-ideas-4dec.md`.
- **Wales Today feeds (`src/forum.py` `WT_SOURCES`):** Nation.Cymru `https://nation.cymru/feed/`, Golwg360 `https://golwg.360.cymru/ffrwd` (strip `?mtm_`), Senedd has no RSS (read `grid-item__title-link` cards with urllib); saved copies `src/wales_today_news.json`.
- **Phone Filter button:** `sf_toggle()` + `SF_FOLD_JS` in `build.py`, CSS `src/browse.css`; script straight after the filters; coloured strip needs `border: 1px solid var(--edge)`.
- **Share and read-on box:** `story_end_box()` in `build.py` after the last paragraph with `<!--read-next-->` so cards don't count as words; `.fb-share` link; don't reuse class `share-row`.
- **Second People group:** `EXTRA` in `src/people2.py` (key also in `FIELDS`); first use `?field=mabinogi`.
- **PC alert to chat:** PC force-pushes a text file to branch `pc-alerts`; the hourly cloud check reads `git show FETCH_HEAD:<file>` (`tools/pc_alerts.py`), each alert told once.
- **Saints to ten minutes:** list `/mnt/project-files/work/saints-research/grow-to-ten.md`; one helper per batch file; count words from `person_long.LONG[id]["en"]` and check `five_b*.py` for repeats.
- **Word sweeps across the site:** script over `src/*.py`, `build.py`; skip hyphen/underscore neighbours, quoted words, code strings, `word=` args, "never" lines; `py_compile` then build.
- **UK date in the browser:** `ukYMD()`/`ukKey()` (`Intl.DateTimeFormat`, `Europe/London`); test `node tools/review_checks_test.js`. A build past midnight fails the today.html check: build again.
- **Welsh 404:** `cy/404.html` (`not_found_cy()` in `build.py`). **One publish date:** `first_published()` uses the What's New date if linked within 3 days.
- **Pasted draft into an event page:** reweave in `src/woven_<name>.py` (`WOVEN["event:<title>"]`); anchors from `head_ids`. Scanned Acts: `pypdf` split + `pdftoppm -r 130`.
- **Old pages from research news:** figs go in `LONG` `figs` (ADD can't), `!! key` in the ADD text; `python3 tools/page_lines.py` finds a page's last paragraph.
- **Splitting long list pages:** `onthisday_pages()` (`otd_href`/`otdHref`), `whatsnew_pages()` (`WN_LATEST`, `_wn_part`), `PCR.pages()` in `src/piccredits.py`; new pages need a picture in `pictures.py` PAGE.
- **Lighter home and search:** `data-home-more.js` via `loadMore(cb)`; search loads `search-core.json` then `search-text.json`.
- **Offline cache by size:** `src/static/sw.js` 3D cache max 250 MB, none over 60 MB; `site_checks.py` wants "waitUntil".
- **Old scanned books:** look on archive.org first (`advancedsearch.php?...&output=json`, `/download/<id>/<id>_djvu.txt`); copies in `book-pages/ocr/`. Latin word pairs: grep `Hebr`; page `src/lr_welsh_hebrew.py`.
- **Shop items:** `secs` in `shop_main()` (`src/support.py`); `buy=(url, price)` gives a Ko-fi button; list only what Ifan sells.
- **Archives hub (3 Dec):** `src/archives.py`, filter chips with `data-v`, `backlinks()`; never link glaniad.com.
- **3D box line:** "Best Viewed on Full Screen" above "About NN MB" in `place_block` (`src/recon3d.py`); keep `mb` current.
- **Menu big list:** `NAV_BIG` in `build.py`, same 12 on PC and phone.
- **Afternoon site check:** phone overflow finder (Playwright 375 px, `getBoundingClientRect().right > clientWidth`); `@media print` at the end of `src/v6.css`.
