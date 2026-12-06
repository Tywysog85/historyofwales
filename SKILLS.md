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
- **Words on the old OS six-inch maps (6 Dec 2026):** the GB1900 list (every word on the 1888–1913 six-inch maps, with OS grid place) answers from the cloud as WFS: `https://geoserver.nls.uk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typename=nls:gb1900_21_December&outputFormat=application/json&CQL_FILTER=nation='Wales' AND final_text_lower LIKE '%tumul%'` (maps.nls.uk itself is behind a captcha). Six-inch tiles: `mapseries-tilesets.s3.amazonaws.com/os/6inchsecond/{z}/{x}/{y}.png`. A GB1900 point is the start of the printed word, not the monument: open the tile and measure from the symbol (up to 150 m off). Ley lines now take old-map points as `(key, en, cy, easting, northing, kind)` in `LINES` (`src/leylines.py`, kinds "Old Map Stone" etc. in `KIND`).
- **Cadw listing text from the cloud (6 Dec 2026):** `curl cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<number>` works (the number is the one in a britishlistedbuildings.co.uk address, e.g. 300084378 → 84378). Check a new ask against existing long reads first: Parc Farm was already in `lr_builth_longhouses.py` as Jones and Smith's "Parc, Penbuallt", so the page was grown, not duplicated.
- **Royal palaces hub cards (6 Dec 2026):** a royal seat that already has a place page gets a card by adding `place-<id>.html` to its kingdom in `GROUPS` (`src/palaces.py`); EN and CY both follow. To screenshot built pages, serve `_site` with `python3 -m http.server` (file:// loses the CSS) and wait ~1.5 s for the fade-in. Missing courts list: shared `royal-homes/missing-6dec.md`.
- **3D viewer wrapper fixes (audit 6 Dec 2026):** never edit Ifan's model; `tools/add_recon.py` adds the site's `NARROW` style (buttons wrap, notes box fits 320 px) and `TEXT_FIXES` (word fixes in the notes, Welsh twin in `tools/recon_cy/<id>.json`) on every import; refresh all with `add_recon.py --cy <id>`. Same-size edit + restore in one second leaves a stale `.pyc`: delete `src/__pycache__/<mod>*.pyc`.
- **Checks from the 6 Dec audit:** `src/audit_checks.py` 9 (death years in 3D notes) and 10 (Welsh text names buttons by their Welsh label); `tools/key_pages_test.js` now tests timeline `#ev-` links and every 3D viewer at 320/360/390 px, EN + `?cy`, alone and in the place-page box (model files blocked, so it stays quick).
- **Place page for one of Ifan's 3D models (Glyndyfrdwy, 6 Dec 2026):** add the place to `src/places2.py` with the same id as `place=` in `src/recon3d.py`, text in `src/place_long_palace_<id>.py` (listed in `PALACES`, `src/place_long.py`); the 3D box on the place page and the "full story" button on `/en/3d/<id>` then appear by themselves. A single Commons photo the cloud can't download (429): add an `EXTRA` line + `c:` PAGE line; the page hotlinks Commons until the PC picture job keeps a copy.
- **Home search summary:** set in `build.py` (head_tags) and listed in `HEAD_AS_WRITTEN` (`src/cymraeg_rule.py`); under 160 characters or the build cuts it.
- **`/en/` old flat names:** `routes.redirects()` adds `/en/<pre>-:slug.html` for every section (76 of Cloudflare's 100 placeholder rules used).
- **Welsh Journals (blocked from the cloud, 403):** built-in browser on the PC: `journals.library.wales/search?query=...` + `get_page_text` for snippets (title, volume, page), `find` for the `/view/...` link; full article via IIIF manifest `iiif.llyfrgell.cymru/manifests/2.0/<issue>/manifest.json`, then `/iiif/<image id>/pct:12,9,76,43/1400,/0/default.jpg` (and `pct:12,50,76,44`) screenshots. Plain Text tab often empty; quote only what you saw. DWB articles and archive.org `_djvu.txt` curl fine.
- **OCR a scanned PDF:** `pdftoppm -r 200 -gray -png`, then `OMP_THREAD_LIMIT=1 xargs -P4 tesseract` (without the limit ~20x slower); OCR text stays in the scratchpad.
- **Long read from the site's own sources (`src/lr_golden_age.py`):** cite only keys in `cites.S` (`CITES = {}`, `_c("key", ...)`), skip `wiki` keys, check none missing before building; `related=` takes long-read ids only. Growing a long read: regex `cites.S` notes for unused facts; some stories keep text in `<mod>_en.py`/`_cy.py`; reuse another page's picture by adding it to FIGS with the same file name.
- **One story on many pages:** `git reset --hard origin/main`, then `grep -rln` its key words in `src/` (EN and CY strings in each file); edit with one script asserting each old text occurs once; reuse cite keys.
- **Fact-checking before Ifan shares:** `curl` the live page + tag strip; people via biography.wales, sites via Coflein/CPAT (403 to WebFetch: use the search snippet). Local-society "first"/"secretary to the king" claims are the usual slips.
- **New person page:** `P(...)` in a new `src/people2<x>.py` (register in `people2.py`), text in `person_long_<age>_<letter>.py` (only suffixes `_b`…`_p` load; other names are silently ignored and the page reads ~100 words), `PAGE`+`EXTRA` in `src/pictures.py`, `constantine.SEE` for links. Cite prefixes are global (`grep -rn '"<prefix>-' src`). Before merging, `git ls-tree --name-only origin/main src/` and `git mv` any letter clash. Write "the Cymraeg article", not "the Welsh text".
- **Pictures in a plain town page:** `!! <gallery id>` lines work via `prose_bi` (`src/townpages.py`); gallery picture = `GALLERY` line + `src/static/gallery/<id>.webp` (1280×1000) and `<id>-s.webp` (600×800).
- **Card alt text:** `src/alt_fill.py` fills empty card `alt` from the same picture elsewhere; town headings wrap the Welsh name in `keep-place`.
- **Slow-phone check:** Playwright + CDP `Network.emulateNetworkConditions` (150 ms, 1.6 Mbit/s) + `setCPUThrottlingRate` 4, `PerformanceObserver` LCP `e.element`; an entrance animation from `opacity: 0` delays LCP (`h-in` now starts at `.01`).
- **Gallery viewer:** `.g-fail` on error (Try again adds `?r=`), `.g-live` announces "Photo n of N", Welsh alt from `data-wcy`, thumbnails `alt="en‖cy"`; Browse `.bz-clear` resets filters.
- **Evening site check:** search files share one release mark (`search-core.json` `{"v","r"}`, `search-text.json?v=<mark>`); big map data via `EXTRA_ASSETS` in `build.py` (+ `DATA_FILES` in `src/cymraeg_rule.py`, `_headers`); `content-visibility: auto` for long lists; words band pause `.mq-pause`.
- **Ifan's revised model swap:** `add_recon.py` deletes `poster.webp`: copy it aside and `cp` it back as `poster.webp`. Re-copy his HTML right before the swap (he re-saves). Check every stop text is a key in `tools/recon_cy/<id>.json` (grab up to the closing `"`, apostrophes cut quote grabs), add Welsh, `add_recon.py --cy <id>`. Strata Florida's viewer sets views in `i(w)`: `fix_stops` has that pattern. Dinefwr stops test ~20 min (background).
- **Welsh notes in 3D viewers:** `tools/recon_cy/<id>.json` (keys = exact English); Welsh pages add `cy` to the viewer address (`R3D.JS`); find leftovers at `/recon/<id>/index.html?cy`.
- **Daily run at high usage:** reuse that day's Search Console export; 2 helpers × 3 pages.

Full wording: archive, "New skills as of 5 December 2026, evening" (lines 3134–3183), "New skills of 4 December 2026" (lines 3088–3131), "Moved from SKILLS.md, 4 December 2026 evening tidy" (lines 3056–3086, older 2–3 Dec entries) and "New skills as of 3 December 2026, evening".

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
- **3D box line:** "Best Viewed on a PC in Full Screen" / "Gorau ar Gyfrifiadur ar Sgrin Gyfan" above "About NN MB" in `place_block` (`src/recon3d.py`); keep `mb` current.
- **Menu big list:** `NAV_BIG` in `build.py`, same 12 on PC and phone.
- **Afternoon site check:** phone overflow finder (Playwright 375 px, `getBoundingClientRect().right > clientWidth`); `@media print` at the end of `src/v6.css`.
- **Ifan's viewer captions changed in a new save (5 Dec 2026):** after `add_recon.py`, check each stop text is a key in `tools/recon_cy/<id>.json`; pull the full text from the HTML up to the closing `"` (an apostrophe like "Bauzan's" cuts a quote-based grab short), add the Welsh, rerun `--cy`. Stops test on Dinefwr needs ~20 min (run it in the background).
- **Ifan's viewer of 5 Dec 2026 (Strata Florida) sets a stop's view in a helper `i(w)` before the jump:** `fix_stops` now has a pattern for it (land-check off + near plane + phone widening). Without it, stops landed at different heights depending on the stop before (`recon_stops_test.js` showed DIFF in height only). When swapping, `cp` the saved poster back as `poster.webp`, not into the folder under its old name (the build stops on the missing picture).
- **A–Z sorts by the name shown (audit 5 Dec 2026):** `src/browse.py` runs `placename_rule.fix_text` + `cymraeg_rule.fix_text` on English titles before sorting, since the build swaps Abertawe→Swansea after the list is made. What's New is sorted by date in `src/whatsnew.py` (stable sort). Find untranslated 3D viewer notes: compare each `>text<` in `src/static/recon/<id>/index.html` with the keys of `tools/recon_cy/<id>.json`.
- **Audit build checks (5 Dec 2026):** `src/audit_checks.py`, run by build.py after the five-minute check, stops on: A–Z letter ≠ name shown, What's New out of date order, gallery ‹ › hidden in CSS, Welsh 3D notes missing a key (per text piece, not per `<p>`), quiz weeks with >4 or no opening anniversary question, 'Name, who died in N' / 'Name (died N)' ≠ PEOPLE dates (cite titles skipped; shared names in `SAME_NAME`), new long reads under 10 min (`src/long_reads_short_known.txt` only warns), English pages without an `hreflang="cy"` pair. Internal 404 links were already checked.
- **Long read built on another long read's sources (Gomer to Khumry, 5 Dec 2026):** `src/lr_gomer_khumry.py` cites the lost-tribes `lt-*`, Turner `st-*`, Pughe `pv-*` keys directly; its `_c()` prefixes only its own keys (`_MINE`). Picture sizes for reused Commons files are in `src/photo_files.json` (Commons API is blocked from the cloud). Old scans: `archive.org/advancedsearch.php?q=title:(...)&output=json`, then `/download/<id>/<id>_djvu.txt`.
