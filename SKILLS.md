# Skills

How things are done on History of Wales (start with `CLAUDE.md`). Each line is the short version. The full wording of everything here, word for word, is in `notes/skills-archive.md`: find the entry name in `notes/skills-index.md` ("Full SKILLS.md before the 2 December 2026 shortening" holds the long form of every section below), then read only those lines (`sed -n 2924,2933p notes/skills-archive.md`). Never read the archive whole.

**Adding (Ifan, 10 and 24 Nov 2026, every thread):** each new skill or fix gets an entry under "New skills": a dated heading, then 1–3 short lines (what, where, the key command or gotcha). If it replaces an older note, change that note. Over about 20 KB, the daily tidy moves the oldest entries word for word to the archive and index.
- **Sticky red buttons on phones** (7 Dec 2026): a phone keeps `:hover` on whatever a finger last touched, so `.btn:hover` red stuck on. Hover colours now sit inside `@media (hover: hover)` (src/head.html, v6.css); library buttons are red always (`.btn.lib-go`). Person-page top order in build.py `person_page` (In Brief at `<i class="ib-at">`, links row `.p-go`); smaller gaps under every page head: `.era-hero ~ section` in v6.css.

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
- **Self-repair (8 Dec 2026, Ifan: "make sure that the locks are cleared"):** each run clears `publish.lock` if its process is gone or it is over 45 min old, removes a stale `.git\index.lock` when no git is running, and resets a half-updated PC copy (changed tracked files, or a refused pull) to `origin/main`, logging "Repairing…". The task runs `conhost.exe --headless powershell.exe … publish.ps1` (Ifan, 8 Dec 2026): the 15:00/16:00 runs had died 0xC000013A, closed from outside with the hidden window. So never work in the main PC folder: use a copy under `_work`. Repo copy `tools/pc_publish.ps1` = live `_work\publish\publish.ps1`.
- "git pull refused": `publish.ps1` resets `src/quiz_weeks.json` and `src/added.json` before pulling; if the site looks stale read `publish.log`. Commit `src/added.json` yourself after building.

## Jobs on the PC (Actions is off)

- Scripts in `_work\jobs\` (not in git; own clone `_work\jobs\clone`, log `jobs.log`). Daily 09:30 live check (`tools/live_check.py`), Mondays 10:00 link check (`tools/check_links.py` → `notes/link-report.md`), monthly `fetch_sources.py` (1st) and `sites_fetch.py` (2nd). Emails only on a real problem (`tell-ifan.py`, once a day), except the live check, which since 4 Dec 2026 pushes `alerts/live-check.txt` to the `pc-alerts` branch instead (`-Test` fakes one) for the hourly cloud check to tell Ifan in chat (`tools/pc_alerts.py`).
- **Ask the PC from the cloud:** fill the input file (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), push `tools/pc_jobs.json` to your branch: `{"branch": "claude/x", "id": "new-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats`, `search`. Results come back to your branch in ~20 min with `tools/pc_jobs_done.json`. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. Commons categories use up `max` first: one or two small categories a job. Remove `_research/` and `tools/pc_jobs*.json` before merging.
- PC off (no answer in 40 min): ask Ifan for screenshots and carry on.
- Actions (back since 9 Dec): every workflow is by hand only except the Sunday link check (11 Dec 2026, Ifan): no `pull_request`, `push` or new `schedule:` triggers without asking him; `concurrency:` groups ("Keep Actions runs low"). Every job `continue-on-error: true` except deploy, live-check and weekly-email, which open one issue via `tools/tell_ifan.sh` ("Emails from GitHub").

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
- **Plan a Day Out: closed, by-appointment, winter-closed and duplicate stops** (audit, 12 Dec 2026): `CADW_VISIT` entry keys `closed` and `appt` (like `tour`) are never added by the planner but still show, flagged, in an old shared link; a whole place closed for now goes in `STATUS` (`src/visit.py`). A season a place is shut: `HOURS[id] = (summer, (opens, 0, 0))`. One id per place: drop the copy and map its old id in `ALIASES` (sent to the page as `D.X`, so old links still work). Wrong interest: `KIND_FIX` / `CADW_KIND_FIX`. Ready-made days check winter hours (`day_late`, `in_time`) and shorten a last visit to closing time (`winter_cut`). `python3 tools/visit_check.py` now also runs the audit's test towns (each place once, interests, nothing closed added, winter overruns). museum.wales blocks curl and WebFetch (403): check its hours by search.
- **Install box on every PC browser** (12 Dec 2026): `src/static/site.js` "add to home screen" shows the box on all computers; Chrome gets the one-click Add it button, Firefox on Windows gets "Add to taskbar" (Firefox 143+ web apps), Safari on Mac "File, Add to Dock", Edge favourites, others bookmarks (Ctrl+D). Test any browser with `?install=1` and a spoofed userAgent in Playwright (only Chromium is installed in the cloud).
- **Plan a Day Out: tour-only and outside-only Cadw sites; keyboard focus** (audit, 11 Dec 2026): `CADW_VISIT` in `src/visitplan.py` gives a Cadw site with no place page its own entry key (`tour` = never auto-added; `exterior`), minutes and note; a ready-made day's alternative goes in `DECEMBER` (any dated alternative day). After Show me another / Remove, `visitplan.js` focuses the new or next stop's h3 and speaks the change in `#vp-say`. Scripts-off fallbacks: put the list in `<noscript>` with the anchor id (map.html `#kingdoms`, `_kingdoms_noscript()` in build.py); test with Playwright `javaScriptEnabled:false`.
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
Short forms; full wording in the archive (see the pointer at the end).

**Added 10–11 Dec (full text archive lines 3434–3441)**
- **Cut Actions use (11 Dec 2026):** release check, 04:15 deploy, weekly email, audio and monthly fetches made by-hand only (release check timed out on every PR at 15 min: GitHub builds take 17–20). The PC does publishing, anniversaries, IndexNow and the email (`last-sent.txt` stops a second send); GitHub email backup needs `confirm: SEND` or a `test_to`. Check runs with `gh api repos/Tywysog85/historyofwales/actions/runs?per_page=50` and commit statuses (`/commits/<sha>/statuses`), since a green run can hide a red "Release check result".
- **Plan a Day Out:** walk-up sites drive to `PARK_AT` (coords from Nominatim `?q=...&format=json`); hill walks from a town get `DAYLIGHT` (`src/visitplan.py`).
- **Small fixes:** cy/404 links via `WP._cy_links`; Welsh credit links `cy/picture-credits.html`; `html.cite-on` before source buttons show; `html:not(.js) .rc-go` hides 3D buttons; Welsh text editions keep their own canonical and search address (`OWN_WELSH`, `src/welshpages.py`); `CY_ANCHORS` maps section ids; quiz `alt` clues (`PIC_ALT`, `FIRST_LABEL`, hand-written `alt` in quiz_weeks.json wins); search shortcuts `PIN` in `src/static/search.js`; 3D map labels need Welsh in both `text` and `canvas`.
- **Grow a page already topped up:** new `ADD["kind:key"]` in a `src/five_ten_<name>.py` (appended after the earlier top-up); reuse global cite keys.
- **Long read from a reader's question:** own keys plus reused global keys (regex `cites.S` first), e.g. `src/lr_wales_and_the_popes.py`. 'north Wales'/'south Wales' lower case, even in quotes (Ifan); 'gogledd Cymru'.
- **Search gaps (GoatCounter):** test on the live site with Playwright (`/`, fill `.sx input`, read `.sx-list a[role=option]`, block goatcounter); add entries or aliases in `search_index()` (build.py). Living authors: a place picture from their work, said in the caption.
- **Journals:** Archaeologia Cambrensis on archive.org `archaeologiacamb<YEAR>unse` (to 1886) / `...camb`; before 1875 count the UPPER-CASE running heads; papers as text PDFs from archaeologydataservice.ac.uk (`pdftotext -layout`); check Facebook summaries against the paper; describe maps in words. Lloyd vol. II and Tout's *Edward the First* djvu text for medieval facts.

**Added 9–10 Dec (full text archive lines 3427–3431)**
- **10 minutes = 2,185+ English words** (`read_time.minutes()` rounds words/230): sort grow lists by that. Visited-page check without a build: map addresses via `/sitemap.xml` parts, `curl` each page (urllib gets 403), count with `read_time.words()`; AI-crawler 404s via `curl -w %{http_code}`. New search titles: a `T<n>` batch at the end of `src/seo_gsc.py`.
- **Full build ~25 min:** run in the background with a 40-min limit and an `exit` line in its log; finish all edits first.
- **One page's shared note (Poets of the Princes):** `PAGES[id]` replace block after the `_WF.EXTRA` loop in `src/welshtexts.py`; one-off source in `src/proper_<name>.py` CITES. NLS scans: curl the deriv.nls.uk PDF, `pdftotext -f N -l N`.

**Added 8–9 Dec (short forms; full text archive lines 3385–3395)**
- **Old books and papers:** archive.org `/download/<id>/<id>_djvu.txt` + grep; NLW newspapers/journals: PC built-in browser, `javascript_tool` `fetch(url)` + DOMParser for OCR text in bulk (reviews give lost books' details); cite `src(..., lang="cy")`. No DWB article: DNB 1896 on Wikisource via the PC. Library philology books: `tools/library/make_english_books2.py <scans dir>`, no spell-mending, odd scripts become "[…]".
- **Small village pages (Cwmgwili):** Geograph `syndicator.php?text=<name>&format=JSON` when `q=` is ambiguous, `api/photo/<id>/?output=json` for details; ward via `api.postcodes.io/postcodes?lat=&lon=`; GENUKI/welshcoalmines curl with a browser user agent. Towns link each other only through "Towns nearby".
- **Daily people batch:** a person with an `src/onthisday.py` row needs its link there; run `FETCHING_PHOTOS=1 CARDS=0 python3 build.py` before queuing PC photos.
- **Daily In Brief pick:** `/mnt/project-files/ai-citing/daily-run/pick.py` (after a build) lists pages missing In Brief/FAQ, AI-most-read first. The Arthur line "Other historians may see it differently." stays.
- **No feelings in page text:** `python3 src/feelings_rule.py` (EN+CY, quotes masked, build warns); Welsh `ac`→`a`/`a ch-` when removing "I mi,"; `# feelings-ok` for real quotes.
- **Home speed:** Lighthouse in the cloud (`npm i lighthouse@12`, `CHROME_PATH=/opt/pw-browsers/chromium`, `--chrome-flags="--headless --no-sandbox"`), scores swing ~10 points, compare runs; CDP CPU profile for causes. Avoid start-up forced layouts; `src/head.html` preload must pick the same hero picture as app.js.
- **AI agents (Cloudflare):** `Content-Signal:` in robots.txt (`seo.CONTENT_SIGNAL`, ai-train=yes, Ifan 8 Dec); `/index.md` + a URL Rewrite for `Accept: text/markdown`; no per-page .md (20,000-file limit, ~16,100 used); AI Search left off (billed).
- **Capital-letter addresses:** `NOT_FOUND_JS` in build.py lowercases them (`_redirects` can't).
- **Evening stats:** Bing CSV is cumulative (diff sorted copies); Cloudflare AI paths CSV: sum requests per HTML path, skip ones already in `ten-existing/`.

**7–8 Dec, pointers (full short forms: archive lines 3399–3424)**
- **In Brief + FAQ:** `src/inbrief_<batch>.py` BRIEF (en/cy 60–90 words, `about` with `events` as 3-tuples, `homeLocation` a list; first entry wins) and `src/faq_<batch>.py` FAQ (4–5 Q&A); keys are old page names (`routes.url_for`); brief `/mnt/project-files/ai-citing/helper-brief.md`. AI: `src/llms.py`, `seo.AI_BOTS`, `about.top_byline`, `seo.page_ld`.
- **Fact-checks:** second checker per batch (`fact-check/checker-brief.md`), nightly queue `fact-check/nightly.md`; `src/shared_names.py` (+ `_ok.txt`, `_known.txt`); `src/mentions.py` rules (ap names, `_NAME_HEADS`, `CALLINGS`); one fact on many pages: `grep -l -i` then one script; fix the rule, not the page.
- **Build checks:** `src/audit_checks.py` 11–13, `src/release_checks.py`, `src/acts_date_rule.py` (1535/1542), no wikimedia `<img>` (`tools/photos_wanted.txt`), title ≤65 / description ≥50, `newline="\n"` for rewritten files, never `timeout` the build; `AXE=<axe.min.js> node tools/a11y_check.js`. Naming-rule tests: `python3 -c "import cymraeg_rule as c; print(c.fix_text('...'))"`; `KEEP_BEFORE`/`KEEP_AFTER`, `WRONG_LANG`.
- **Pictures:** Commons 429 → `fetch_photos.py` widths 500/330, Geograph originals, or PC download + `fetch_photos.pid(name)` + `src/photo_files.json`; Ifan's own photo under a new name, "Picture: my own".
- **Sources:** legislation.gov.uk `curl .../enacted`; Cadw report by curl; Brycheiniog 2007+ `pdftotext -layout`; Statutes of the Realm by volume on archive.org; Bookshop.org via the PC; link-check "no such website" may be the PC's VPN DNS (`src/linkfix.py`).
- **Pages and UI:** town file `src/town_<name>.py` (both tuples in `src/town_long.py`); What's New `GROUPS` `date|link`, `TIMES`; Plan a Day Out `HOURS` (`src/visitplan.py`), `CLOSED_SITES`; focus after `innerHTML` rebuilds; search `sync()` aria; `pg-next` card; Guto'r Glyn ≤4 lines until the Centre says yes.

**Ifan's 3D models**
- **Swap a revised model:** `add_recon.py` deletes `poster.webp` (copy it aside, `cp` back as `poster.webp`); re-copy his HTML right before (he re-saves). After a shrink (Glyndyfrdwy) `git rm` the old hand-made `model-data.N.bin` parts and set `mb=` in `src/recon3d.py`. Strata Florida-style viewers set views in `i(w)`: `fix_stops` has that pattern. Dinefwr stops test ~20 min (background).
- **Which models changed (PC):** `md5(html text)[:10]` of his `outputs/<id>.html` vs `var V = "…"` in `src/static/recon/<id>/index.html`; different = re-import. New stop words needing Welsh: compare `text:`/`name:`/`label:` strings in `app.js` with the json keys (8 Dec 2026).
- **3D tests on the PC without Playwright:** `npm i playwright-core` in `_work`, add `_work/node_modules/playwright/index.js` that launches `channel:'chrome'` (real GPU, minutes not 20), run `NODE_PATH=_work/node_modules node tools/recon_stops_test.js …`.
- **Welsh notes:** `tools/recon_cy/<id>.json` (keys = exact English, per text piece); check every changed stop text/paragraph has a key (grab up to the closing `"`), then `add_recon.py --cy <id>`; Welsh pages add `cy` to the viewer address (`R3D.JS`); leftovers at `/recon/<id>/index.html?cy`.
- **Wrapper fixes, never his model:** `add_recon.py` adds `NARROW` (buttons wrap, notes fit 320 px) and `TEXT_FIXES` on every import. A same-size edit+restore in one second leaves a stale `.pyc`: delete `src/__pycache__/<mod>*.pyc`.
- **Place page for a 3D model:** `src/places2.py` with the same id as `place=` in `src/recon3d.py`, text `src/place_long_palace_<id>.py` (in `PALACES`, `src/place_long.py`); 3D box and "full story" button appear by themselves. Box line "Best Viewed on a PC in Full Screen" / "Gorau ar Gyfrifiadur ar Sgrin Gyfan" above "About NN MB" (`place_block`); keep `mb` current.
- **Buttons step aside for 3D:** `src/recon3d.py` sets `html.r3d-in-view` while a `.rc-stage` is on screen (hides `.toc-pill`, `.to-top`).

**Build checks**
- **`src/audit_checks.py`** (after the five-minute check) stops on: A–Z letter ≠ name shown (`src/browse.py` sorts after the place-name and Cymraeg rules), What's New out of date order, gallery ‹ › hidden, missing Welsh 3D note keys, quiz weeks, 'died N' ≠ PEOPLE dates (`SAME_NAME`), death years in 3D notes, Welsh buttons by Welsh label, new long reads under 10 min (`src/long_reads_short_known.txt` warns), no `hreflang="cy"`. `tools/key_pages_test.js` also tests timeline `#ev-` links and every 3D viewer at 320/360/390 px.
- **Reading times:** `src/read_time.py` (`RT.fix(out)`) counts article text at 230 wpm and rewrites every "N min" label; source chips hide long notes (a plain count is 2–3× too high).
- **IndexNow import loop:** `refs.py` uses `getattr(_KBRF, "WIRE", {})`; `build.py` stops if `python -c "import seo, routes"` fails in `src/`.
- **Home search summary:** `build.py` head_tags + `HEAD_AS_WRITTEN` (`src/cymraeg_rule.py`), under 160 characters.
- **UK date:** `ukYMD()`/`ukKey()` (`Europe/London`), `node tools/review_checks_test.js`; a build past midnight fails today.html: build again.
- **Book pages:** a `c:` picture must be a key in `pictures.EXTRA` (prefer `g:`); "in the Cymry" trips cymraeg_rule; build in a separate `git worktree` (symlink `_listen`) while helpers still write `bk_*.py`.
- **Long reads** need `subjects` from `SUBJECTS` in `src/related.py`. Never `git stash pop` before a build (a conflict breaks it 10 min in).

**Older short forms (full text: archive lines 3337–3382, "SKILLS.md short forms moved 8 December 2026")**
- **New pages:** long read `src/lr_<name>.py` (auto-loaded, no `import refs`, copy `src/lr_calennig.py`, `related=` long-read ids only, cite `cites.S` keys); person `src/people2<x>.py` + `person_long_<age>_<letter>.py` (`_b`…`_z`), `PAGE`+`EXTRA` in `src/pictures.py`, cite prefixes global; village `T(...)` `src/villages.py` + `five_ten_*.py`; royal court `src/place_long_palace_<id>.py` (`PALACES`); poets `src/poets_poems/pp_<id>.py`; weaving `src/woven_*.py` WOVEN (top-ups: `five.adds()` skips WOVEN keys); hubs: `SYMBOLS` (`src/features.py`), `src/localstories.py`, `src/unis.py`, `src/palaces.py` GROUPS, `src/archives.py`, People `EXTRA`. Dictionary batches 3 helpers × 6. Saints list `work/saints-research/grow-to-ten.md`.
- **Sources from the cloud:** blocked (403/429): Welsh Journals, library.wales, RCAHMW, Coflein, Commons `api.php` → PC built-in browser or IIIF crops (`pct:8,<top>,84,38/790,`); Commons `Special:MediaSearch` / `Special:FilePath`; Cadw `cadwpublic-api.azurewebsites.net/reports/...`; archive.org full text `services/search/beta/page_production/`; GB1900 WFS `geoserver.nls.uk`; OCR `OMP_THREAD_LIMIT=1 xargs -P4 tesseract`; check `cites.S[k]['url']` for Wikipedia. Wikimedia refuses after ~30 photos a day: wait 30–60 min.
- **Look and speed:** phone Filter `sf_toggle()`; overflow finder at 375 px; `data-home-more.js`; search `search-core.json` + `search-text.json` (one release mark); `EXTRA_ASSETS`; gallery `.g-fail`/`.g-live`; `src/alt_fill.py`; screenshots via `python3 -m http.server` on `_site`; home 3D starts 4 s after load; weekly email dark mode needs both `background=` and CSS.
- **Running the work:** PC alerts branch `pc-alerts`; `/en/<pre>-:slug.html` redirects; Welsh-page-for-English-search → `TC`/`DC` in `src/seo_gsc.py`; Request indexing ~10 a day; IndexNow; Cloudflare AI policy; Heritage Fund grants; weekly discoveries check Mondays ~9 AM.

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md` (newest sections at the end: 11 Dec lines 3434–3441, 10 Dec lines 3427–3431, 9 Dec lines 3385–3395 and 3399–3424, 8 Dec lines 3304–3334 and 3337–3382, 7 Dec evening 3290–3301, 7 Dec afternoon 3251–3286, 6 Dec 3188–3248).
