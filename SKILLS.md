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
- **Commons 429 on small pictures (8 Dec 2026):** when a Commons original is under 1280/960 px, `Special:FilePath?width=` hands back the unscaled original, which is rate-limited (429). `tools/fetch_photos.py` now also tries `width=500` and `330`, ready-made thumbnails that load.
- **In Brief `about` gotchas (8 Dec 2026):** `events` must be a list of 3-tuples `(name, "YYYY-MM-DD" or "YYYY", place)` and `homeLocation` a list, never a bare string; a bare event name stops the build in `inbrief.ld` ("too many values to unpack"). In cite marks, `"[[cite:" + K + "a,b]]"` prefixes only the first key: write each key in full.
- **Commons 429 on new pictures (8 Dec 2026):** when `tools/fetch_photos.py` gets "Too many requests", fetch the Geograph original (`curl geograph.org.uk/photo/<n>`, grep `s0.geograph.org.uk/photos/...jpg`) and save it under the same id with `fetch_photos.pid(name)`, writing both webp sizes and the `src/photo_files.json` line.
- **Second fact-check, in practice (7 Dec 2026):** give the checker its own worktree with the writers' branches merged; it fixes the new `five_ten_*`/`textintro_*` files, then grep `inbrief_*`/`faq_*` of the same batch for the facts it changed (In Brief/FAQ are written before the check). `inbrief.py` keeps the FIRST entry (setdefault): a page already in `inbrief_top1.py` ignores a later batch file.
Short forms; full wording in the archive (see the pointer at the end).

**Added 7 Dec, evening (short forms)**
- **Build rules that bend history (fact-check, 7 Dec):** `src/placename_rule.py` now keeps "Lord of Snowdon" (a title) and the river Rhaeadr; `src/cymraeg_rule.py`'s "-ed verb" pattern skipped "red" (was "the Cymry red kite"); `src/region_rule.py` leaves compass words in view paragraphs. Test with `python3 -c "import cymraeg_rule as c; print(c.fix_text('...'))"`. Scanned PDFs with no text: read pages with the Read tool's `pages` option (no tesseract here). Quiz (`src/static/app.js`): blanks only years near the answer, skips "early chronicle" events. 8 Dec: the Cymraeg rule runs before the place-name rule, so a quoted Welsh name follows "Cymraeg (Welsh) as" (GLOSS_BEFORE allows it); KEEP_BEFORE keeps bards' names (Lewys Môn); "the Rhaeadr"/"Afon Rhaeadr" stay the river.
- **Second fact-check + shared names (Ifan's rule, 7 Dec 22:16):** a checker helper (never the writer) follows `/mnt/project-files/fact-check/checker-brief.md` before every merge of a new/grown page. `src/shared_names.py` (run after `AUDIT.check` in build.py) stops on a NEW link to a person/place/town page whose name another page shares, or whose neighbour words make a longer name (`LONGER`: Tafarn Talgarth, Llandeilo'r Fan); confirm with a line `<built page> <address>` in `src/shared_names_ok.txt`. Old links sit in `src/shared_names_known.txt` (warn only; remake with `SHARED_NAMES_BASELINE=1`). Nightly recheck: scheduled task 1:21 AM, queue `/mnt/project-files/fact-check/nightly.md`.
- **New town page in its own file (Brynamman, 7 Dec):** `src/town_<name>.py` with LONG (rich), PEOPLE, PICS, ALSO, CITES, FIGS, listed in both loader tuples of `src/town_long.py`; one-line `T(...)` in `src/villages.py`. In-text Geograph pictures: download `https://s0.geograph.org.uk/geophotos/..._<hash>.jpg` (the API `syndicator.php?q=<place>&format=JSON` gives `thumb`; drop `_120x120`), save webp in `static/photos/`, ready-made `<figure>` HTML in FIGS (`!! key`, credit links to Geograph). Coflein and DWB search pages are Cloudflare-blocked even in the PC browser; GENUKI parish pages give the 1851 chapel census. Cite helper `src()` takes `by` as two strings: unpack tuples with `*`.
- **What's New lists shared by two lines (7 Dec):** `GROUPS` in `src/whatsnew.py` is keyed `date|link`, so two lines on one day with the same link (`local-stories.html`) show the same list. Give each its own link (e.g. the first story page) and its own key. Also: `src/placename_rule.py` turns Maesyfed into Radnor; write "known in Cymraeg as Maesyfed" so the gloss rule keeps it.
- **Statutes of the Realm by volume (7 Dec):** link the Act's own volume on archive.org, not the general set: vol. 4 part 1 (1547–1585) is `statutes-of-the-realm-volume-4-part-1-1547-1-edward-6-to-1584-5-27-elizabeth`; find others with `archive.org/advancedsearch.php?q=title:(statutes of the realm)`. Its OCR text is incomplete, so don't rely on it for page numbers.
- **"Meet a person" card picks the story's own people first (7 Dec):** `story_person()` in build.py now prefers ids in the long read's `people=[...]` and skips a namesake whose name starts theirs (the painter David Jones on the drovers' pages). List the right person in `people=` to fix a wrong card.
- **Checking a printed table's sum (7 Dec):** when an old survey gives a total (Walter Davies 1810, Anglesey cattle), multiply the lines out; if they disagree, round in the text ("around £76,000") and explain the gap in the source note.
- **Fact-checking one story across the site (Epynt review, 7 Dec):** a story lives in many files (long read, `five_ten_*`, `five_b*`, `event_more_*`, `event_long_*`, `proper_g*` cite notes, `faq_*`); find them with `grep -l -i epynt src/*.py`, then search phrases with a small Python script (ugrep's `-o` with long `.{0,120}` context fails on UTF-8). When sources disagree on dates, keep the firm ones and say so in the pop-up notes; never invent a step.
- **People-and-places links that hit the wrong page (Epynt reviews, 7 Dec):** `src/mentions.py` now skips a place name followed by ’r (Llandeilo’r Fan is not Llandeilo), one after `_NAME_HEADS` (Tafarn, Capel, Plas…: Tafarn Talgarth is not Talgarth), and a shared name beside a calling the person's page lacks (`CALLINGS` now has drover). Fix the rule, not the one page.
- **PC publish stopped by line endings (7 Dec):** files the build rewrites and git tracks must be written with `newline="\n"` (dailyfix, added, weeklyquiz), or Windows CRLF makes the PC's `git pull` refuse; build-only reports (`tools/photos_wanted.txt`, `tools/seo_lengths_found.txt`) are in `.gitignore`.
- **Outside fact-check of one page (7 Dec, Llangammarch):** grep every copy of a fact (story file, `town_long_*` intro, cite notes, In Brief/FAQ) and fix all together. Old-style dates: an MP "elected 1627" (DWB) sat in the Parliament of 1628–29. The Llangammarch History Society has direct person pages at `llangammarchhistory.co.uk/local-people-of-interest/<name>.html`; cite those, not the index. PMC (pmc.ncbi.nlm.nih.gov) has old *The Hospital* spa articles as scans only.
- **Checking a page against Cadw and Brycheiniog (Builth longhouses review, 7 Dec):** Cadw's full report reads with plain `curl` (`cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N`, strip tags); Brycheiniog PDFs from 2007 on have text (`pdftotext -layout`), the 1963 Jones & Smith scan has none. Welsh Journals (journals.library.wales) sits behind a Cloudflare check that blocks curl and headless Chromium, so link its home page. Capital-letter addresses 404 on Cloudflare: add a 301 in `src/static/_redirects`.
- **Evening site check (7 Dec):** three build checks. `src/acts_date_rule.py` stops on 1536/1543 beside the Laws in Wales Acts (site uses 1535/1542; `acts-date-ok` in a comment for the one note). `site_checks.stop` stops on any `<img>`/`<source>` from wikimedia.org and writes `tools/photos_wanted.txt`, which `tools/fetch_photos.py` reads (Wikimedia answers 429 from the cloud: `PHOTO_PAUSE=30`). `site_checks.seo_lengths` stops on a new title over 65 or description under 50; older ones sit in `src/seo_lengths_known.txt`.
- FAQ labels for Google (`faqs.ld`, `refpages`) run the Cymraeg rule so they match the page. Short Cymraeg descriptions fall back to the first paragraph (`welshpages.py`). llms-full gives whole descriptions (`llms._whole`). OCR slips: `/tmp`-style dict of exact token → word per chapter, `json.dump(indent=1, ensure_ascii=False)` keeps the file's layout.
- **Text vs people in the naming rules (grammar review, 7 Dec):** "the Welsh of Peniarth MS 17", "English beside the Welsh" had become "the Cymry"; `src/cymraeg_rule.py` now gives "the Cymraeg" and `WRONG_LANG` stops the build on those forms; in source write "the Welsh text of …". `placename_rule.KEEP_BEFORE` keeps "Llanfair Dyffryn Clwyd". Site-wide "tells that" swapped by script: records (Life, Brut, Book…), says (poem, story, tradition), writes (named author); watch strings split across lines ("Lewis "\n"tells that").
- **Swapping a page picture for Ifan's own photo:** resize to the old file's sizes (1200 wide + 600 `-s`, PIL `save(..., quality=80, method=6)` webp) under a NEW file name (pictures are cached 30 days), `git rm` the old pair and `sed` the path in the page's figure snippet; keep his caption and "Picture: my own".
- **In Brief + FAQ (Ifan's rule, every page grown to 10 min):** `src/inbrief_<batch>.py` `BRIEF = {"person-x.html": dict(en=60–90 words, cy=…, about=dict(...))}` and `src/faq_<batch>.py` `FAQ = {"story-x.html": [(q_en, a_en, q_cy, a_cy), …]}` (4–5 questions from the page's own text); both load by themselves; one file per batch. Keys are old page names (`routes.SECTIONS` folder → prefix; check with `routes.url_for`). New long reads: question `## ` headings, own `inbrief_<name>.py`/`faq_<name>.py`. Writers' brief `/mnt/project-files/ai-citing/helper-brief.md`.
- **AI citing:** `/llms.txt` (`src/llms.py`), `seo.AI_BOTS`, top byline `about.top_byline`, WebPage author + dateModified (`seo.page_ld`).
- **Afternoon review checks:** `src/mentions.py` treats "X ap Y" as shared names and skips a place ending a longer name; `src/audit_checks.py` 11 `WRONG_LINKS`, 12 count lines in What's New need a list (`WOVEN_BATCHES`), 13 place name twice in a row (`drop_twice()` in `src/placename_rule.py`); "New Stone Age" places go to the Stone Age (`ages12.place_era`). `src/release_checks.py` (search marks, ld+json, `#section` targets, castle map years: `YEAR_FIX` in `tools/castles_from_wikidata.py`); browser `AXE=<axe.min.js> node tools/a11y_check.js`.
- **Search on phones:** `search.js` `load()` uses the `sw.js` cached titles at once; `get(u, how, ms)` aborts hung downloads ("Try again"). Long-read "Next on this subject" = `pg-next` (dark card, gold strip in `src/v6.css`; never `btn solid`).
- **Laws:** legislation.gov.uk `curl -sL .../enacted` + tag strip; PDFs WebFetch can't read: `pdftotext` the saved file. Bookshop.org blocks the cloud (check in the PC browser).
- **Link check false alarms:** the PC's VPN DNS fails, so "no such website" may be false; mend only real 404s in `src/linkfix.py` (MOVED / DWB_CY / GONE).
- **Poet in copyright (Guto'r Glyn):** `pp_` page with `poems=[]`, quote ≤4 lines with own English, link gutorglyn.net; whole poems only after the Centre's written yes.
- **Top searched + visited list:** `/mnt/project-files/stats/top-100-pages-7dec.md` (Search Console Pages.csv + GoatCounter + Bing, old addresses mapped through `_site/_redirects` and `routes.url_for`).

**Ifan's 3D models**
- **Swap a revised model:** `add_recon.py` deletes `poster.webp` (copy it aside, `cp` back as `poster.webp`); re-copy his HTML right before (he re-saves). After a shrink (Glyndyfrdwy) `git rm` the old hand-made `model-data.N.bin` parts and set `mb=` in `src/recon3d.py`. Strata Florida-style viewers set views in `i(w)`: `fix_stops` has that pattern. Dinefwr stops test ~20 min (background).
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

**New pages and long reads**
- **Long read `src/lr_<name>.py`:** auto-loaded (also `kbr_*`, `bk_*`); STORY, CITES, WIRE; must NOT `import refs`; copy `src/lr_calennig.py`; add `pictures.py` EXTRA, `src/localstories.py`, town `see`, What's New. `related=` takes long-read ids only. From the site's own sources: cite `cites.S` keys (`CITES = {}`; `_c()` prefixes only own keys, `_MINE`), skip `wiki` keys; regex `cites.S` notes to grow one. Some stories keep text in `<mod>_en.py`/`_cy.py`. Reuse a picture by adding the same file name to FIGS; sizes in `src/photo_files.json`.
- **Person page:** `P(...)` in a new `src/people2<x>.py` (register in `people2.py`), text in `person_long_<age>_<letter>.py` (loaders run `_b`…`_z`; others silently ignored), `PAGE`+`EXTRA` in `src/pictures.py`, `constantine.SEE`. Cite prefixes are global (`grep -rn '"<prefix>-' src`); `git ls-tree --name-only origin/main src/` and `git mv` letter clashes before merging. Write "the Cymraeg article".
- **Places:** village `T(...)` in `src/villages.py` + `ADD["town:town-<slug>"]` in a `five_ten_*.py`; hill/site `dict(id=...)` in `src/more.py` + `LONG[id]`. Town `!! <gallery id>` lines work via `prose_bi` (`src/townpages.py`); gallery picture = `GALLERY` line + `<id>.webp` (1280×1000) and `<id>-s.webp` (600×800). Town headings wrap Welsh names in `keep-place`.
- **Hubs:** Symbols (`SYMBOLS` in `src/features.py`, `SYMBOL_PAGES` + `sym_pic` in `build.py`, `!! <key>` in `src/gallery_photos.py`); Local Stories (`src/localstories.py` `STORIES`, Powys first, class `locs-back`); universities (`src/unis.py` + `place_long_uni_<id>.py`, hub `src/unishub.py`; full build >10 min); royal palaces (`place-<id>.html` in `GROUPS`, `src/palaces.py`); archives (`src/archives.py`, never glaniad.com); second People group (`EXTRA` in `src/people2.py`, key in `FIELDS`).
- **One story on many pages:** after `git reset --hard origin/main`, `grep -rln` its key words in `src/` (EN+CY in each file), edit with one script asserting each old text occurs once; reuse cite keys. Check a new ask against existing long reads first (Parc Farm was already in `lr_builth_longhouses.py`).
- **Pasted draft:** reweave in `src/woven_<name>.py` (`WOVEN["event:<title>"]`). Old pages from research news: figs in `LONG` `figs`; `tools/page_lines.py` finds the last paragraph. News-led page: confirm the date in two outlets.
- **Saints to ten:** `/mnt/project-files/work/saints-research/grow-to-ten.md`; one helper per batch file; check `five_b*.py` for repeats.
- **Weaving any kind:** `src/woven_*.py` WOVEN takes event, place, legend, realm, book, mabinogion, text keys; `tools/page_lines.py <kind> <key>` prints the weavable part (it overwrites `/tmp/page_*` once woven: keep originals); target = part + (2,420 − built words).
- **Top-ups:** `five.adds()` drops ADD for WOVEN keys (add to the woven list); a `story_ten_*` entry takes no second ADD; same-key `five_*` files append. Keys: battles by id (`battle_long.LONG`, e.g. `cetill844`), events by exact English title.
- **Royal court page:** `src/place_long_palace_<id>.py`, id in `PALACES`, `_p(...)` in `src/places2.py`, card in `palaces.py` GROUPS, `pictures.py` PAGE+EXTRA; helpers follow shared `royal-homes/helper-brief.md`; thin courts share one page; scan helper text for "we".
- **Poets' poems:** `src/poets_poems/pp_<id>.py` (loaded by `src/welshtexts_pp.py`); in-copyright poet = `poems=[]` + facts/notes, quotes ≤4 lines; Guto'r Glyn quotes use the edition's own English, credited (PR 1425). Free editions: archive.
- **Old-map pictures:** stitch `6inchsecond` tiles at z17, crop 760 px, WebP, `<figure class="ley-os">` in `figs` (`src/lr_lost_monuments.py`); ley `LINES` take old-map points.
- **Dictionary batches:** 3 helpers × 6 people in ~25 min; new `people2<x>.py` needs a line in `people2.py` (past z: `people2zb`); worktree helpers need the shell `cd`'d into the repo.
- **What's New batch lists:** `GROUPS["YYYY-MM-DD|link"]` in `src/whatsnew.py`; find a batch with `git log -S"<title>" -- src/whatsnew.py`.
- **Auto links:** `src/mentions.py` `COMMON` surnames link only with a year of their life in the paragraph; `GENERIC` towns only when their area is named. Quiz: `_opts()` in `src/weeklyquiz.py` drops look-alike answers (EN and CY).

**Sources from the cloud**
- **Blocked (403/429):** journals.library.wales, library.wales, rcahmw.gov.uk, Coflein, Commons `api.php`: use the PC's built-in browser (Welsh Journals: `/search?query=...`; IIIF manifest `iiif.llyfrgell.cymru/manifests/2.0/<issue>/manifest.json`, crops below). `Special:FilePath/<file>?width=600` curls fine; leftovers to the PC `photos` job. Post-1900 articles: facts in own words, credit the author.
- **IIIF crops that fit one screenshot (7 Dec 2026):** request `/iiif/<image>/pct:8,<top>,84,38/790,/0/default.jpg` (a 38% band at 790 px fits the 800x600 browser shot whole); view page N of a search hit = manifest canvas N.
- **When Welsh Journals and the PC browser are both out (8 Dec 2026):** most pre-1920 county journals and histories are on the Internet Archive: find the id with `archive.org/advancedsearch.php?q=title:(...)&fl[]=identifier&output=json`, then fetch `archive.org/download/<id>/<id>_djvu.txt` and grep it (Montgomeryshire Collections = `montycollections<NN>powyuoft`). NLW ballads are there too (`wg35-2-NNNN`). Pictures in an event top-up need a `figs` dict on the event's LONG entry (or a gallery key); `five_*.py` ADD cannot carry figs.
- **OCR:** `pdftoppm -r 200 -gray -png`, then `OMP_THREAD_LIMIT=1 xargs -P4 tesseract`; text stays in the scratchpad.
- **Fact-check before Ifan shares:** `curl` the live page; people via biography.wales, sites via Coflein/CPAT; local-society "firsts" are the usual slips.
- **Wales Today:** `WT_SOURCES` in `src/forum.py` (Nation.Cymru feed, Golwg360 `/ffrwd`, Senedd cards via urllib); copies `src/wales_today_news.json`.
- **Commons:** `api.php` blocked; use `Special:MediaSearch` or `index.php?search=..&ns6=1&fulltext=1` and the `File:` page (licence `licensetpl&#95;short`). `tools/fetch_photos.py` 429s: run twice; narrow originals need a smaller width.
- **Cadw:** listed `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N` (id = Wikidata P1459); monuments `.../reports/sam/FullReport?lang=en&id=<RecordNumber>` (`tools/data/sites_cadw.json`). DWB `biography.wales/article/<slug>`; Bangor `calmview.bangor.ac.uk/CalmView/rdf/catalog/<ref>`.
- **archive.org:** full text `services/search/beta/page_production/?user_query="phrase"&hits_per_page=100&service_backend=fts`; whole book `download/<id>/<id>_djvu.txt` (grep locally); page picture `download/<id>/page/n<leaf>_w900.jpg`; proofread books go in `library.PROOFREAD`.
- **Old OS map words (GB1900):** WFS `geoserver.nls.uk/geoserver/wfs`, typename `nls:gb1900_21_December`, `CQL_FILTER=nation='Wales' AND final_text_lower LIKE '%..%'`; a point is the word's start (up to 150 m off).
- **Wikipedia behind cite keys:** check `'wikipedia' in cites.S[key].get('url','')` before citing. Grep Cymraeg text with Python `re` (ugrep chokes).

**Look and speed**
- **Phones:** Filter button `sf_toggle()` + `SF_FOLD_JS` (`build.py`, `src/browse.css`); overflow finder at 375 px (`getBoundingClientRect().right > clientWidth`). Slow-phone check: CDP `emulateNetworkConditions` + `setCPUThrottlingRate` 4, LCP `e.element`; fade-ins start at `.01`, not 0.
- **Lighter pages:** `data-home-more.js` (`loadMore`); search `search-core.json` + `search-text.json?v=<mark>` (one release mark); big data via `EXTRA_ASSETS` (+ `DATA_FILES`, `_headers`); `content-visibility: auto`; `sw.js` 3D cache 250 MB; split long lists (`onthisday_pages()`, `whatsnew_pages()`, `PCR.pages()`).
- **Gallery viewer:** `.g-fail` + Try again `?r=`, `.g-live`, Welsh alt `data-wcy`; card alt filled by `src/alt_fill.py`. Share box `story_end_box()` after `<!--read-next-->` (not class `share-row`). Print: `@media print` end of `src/v6.css`. Menu `NAV_BIG`. Welsh 404 `not_found_cy()`. Shop `secs` in `src/support.py` (`buy=(url, price)`).
- **Screenshots of built pages:** serve `_site` with `python3 -m http.server`, wait ~1.5 s for the fade-in.
- **Home 3D and speed score:** `src/app.js` starts `hero3d.js` 4 s after load or at first input; Lighthouse locally: `CHROME_PATH=/opt/pw-browsers/chromium lighthouse <url> --only-categories=performance --chrome-flags="--headless=new --no-sandbox"`.
- **Weekly email dark mode:** `bg()` in `tools/weekly_email.py` needs BOTH HTML `background=` (Outlook) and a CSS gradient (Gmail). Browse chips with 0 results are `disabled`.

**Running the work**
- **PC alert to chat:** branch `pc-alerts`, read with `git show FETCH_HEAD:<file>` (`tools/pc_alerts.py`). **Redirects:** `/en/<pre>-:slug.html` from `routes.redirects()` (76 of 100 Cloudflare rules). **Search titles:** Welsh page ranking for English searches → `TC`/`DC` in `src/seo_gsc.py`. **Word sweeps:** skip hyphen/underscore neighbours, quotes, code strings; `py_compile` then build. **High usage day:** reuse the day's Search Console export, 2 helpers × 3 pages.
- **Google and Bing:** Search Console "Inspect any URL" > Request indexing (~10 a day, new top pages); IndexNow `api.indexnow.org/indexnow?url=<page>&key=<INDEXNOW_KEY>`; titles in the T dict of `src/seo_gsc.py` (curly ’); Cloudflare AI policy: Security > Settings > Bot traffic. "Crawled - not indexed" is Google's choice, not a fault.
- **Grants:** Heritage Fund Wales enquiry by email (wales@heritagefund.org.uk); a community group needs a constitution, 3 unrelated officers, a group bank account; PAVO (01597 822191) helps. List: shared `grants.md`.
- **Weekly discoveries check:** Mondays ~9 AM, museum.wales, Cadw news, nation.cymru, heritagedaily; blocked sites via the PC browser; log shared `discoveries/log.md`; Ifan approves first.
- **Wikimedia 429 on photos:** after ~30 fetches in a day Commons refuses even upload.wikimedia.org for a while; wait 30–60 min and rerun `PHOTO_PAUSE=10 python3 tools/fetch_photos.py`. newportship.org and museum.wales collection records fetch fine from the cloud; ITV Wales and Cardiff University news give 403/503.

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md` (newest sections at the end: 7 Dec evening lines 3290–3301, 7 Dec afternoon 3251–3286, 6 Dec 3188–3248).
