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
- **Getting AI tools to cite the site (7 Dec 2026):** `/llms.txt` (main sections + every long read) and `/llms-full.txt` (every English page by section) are made at build from each page's title and description (`src/llms.py`); `robots.txt` names the AI crawlers in `seo.AI_BOTS` and allows them. Bing (which ChatGPT and Copilot search) shows ~28,700 pages; test IndexNow with `curl "https://api.indexnow.org/indexnow?url=<page>&key=<INDEXNOW_KEY>"` (200 = OK). "In Brief" boxes + hidden labels (abstract, events, citation list in the JSON-LD) live in `src/inbrief.py` `BRIEF`; Owain Glyndŵr only until Ifan approves more. Cloudflare's "Block AI bots" works by bot IP, so a faked user agent can't test it: check the dashboard (Security > Bots).
- **Bigger Dictionary batches (7 Dec 2026, day 8):** 3 helpers comfortably write 6 people each (or 4 sites) in ~25 min from PC texts; new `people2<x>.py` still needs a line in `people2.py` (letters past z: `people2zb`). The agent tool's worktree mode needs the shell cwd inside the repo (`cd` first) or it says "not in a git repository".
- **Shared names and generic places in long-read links (7 Dec 2026, review item 1–2):** `src/mentions.py` links a person whose name ends in a common Welsh surname (`COMMON`) only when the same paragraph names a year inside their life (search index "y"); Bridgend/Newtown (`GENERIC`) link only when the story names their area. Add a surname or town there when a wrong link turns up.
- **What's New batch lists (7 Dec 2026):** a batch line's page list is `GROUPS["YYYY-MM-DD|link"]` in `src/whatsnew.py` (addresses like `events/x`); a plain-link key serves every line with that link, which once gave Roald Dahl's line another day's 60 pages. To find a batch's pages: `git log -S"<title>" -- src/whatsnew.py`, then the `WOVEN[...]`/`ADD[...]` keys or `src/added.json` lines in that commit.
- **Proofreading a Library scan (7 Dec 2026):** page pictures at `https://archive.org/download/<id>/page/n<leaf>_w900.jpg` (leaf = printed page + offset; Anwyl: p. 51 = n70); list odd words by checking the text's words against every word in `src/*.py`; mark the book in `library.PROOFREAD` for the reader note.
- **Book pages gotchas** (7 Dec): a `c:` main picture must be a key in `pictures.EXTRA` (else KeyError in the build): prefer `g:` keys. English text must not read "admired in the Cymry" (cymraeg_rule flags "in the Cymry"). Build in a separate worktree (`git worktree add`, symlink `_listen`) while helpers are still writing `bk_*.py`, since the glob picks up half-written files. Public-domain texts: `https://archive.org/download/<id>/<id>_djvu.txt`.

- **Weaving more kinds of page** (7 Dec): `src/woven_*.py` WOVEN now takes place, legend, realm, book, mabinogion and text keys too (`five.woven(kind)`, replaced at the end of place_long, legend_rich (hEn only), realm_rich (ADD only), oldbooks, mabinogi_tales, welshtexts (companion part before the old text only)). `tools/page_lines.py <kind> <key>` prints each kind's weavable part; target words = part + (2,420 − built page words).
- **archive.org full-text search (7 Dec 2026):** `https://archive.org/services/search/beta/page_production/?user_query="phrase"&hits_per_page=100&service_backend=fts` finds a poem inside old books (found Ann Griffiths in Pigion o Hymnau, Utica 1808).
- **Research from the cloud (7 Dec 2026, college pages):** Commons search via the HTML page `/w/index.php?search=...&ns6=1&fulltext=1` (author/licence from `File:..?action=raw`) when the API says 429; Cadw listing text from `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N`; DWB at `biography.wales/article/<slug>`; Bangor archives at `calmview.bangor.ac.uk/CalmView/rdf/catalog/<ref>`. Coflein, People's Collection, Archives Hub and NLW archives give 403.
- **Top-ups on woven or already-grown pages** (7 Dec): `five.adds()` drops ADD for keys in `five.WOVEN`: set new paragraphs into the woven list instead (Gerald's journey, woven_g2a.py). A long read already grown in a `story_ten_*.py` can't take a second ADD key: add lines to that entry's lists (story_ten_bkf.py). Several `five_*` files with the same plain key append, not overwrite.
- **Finding Commons pictures from the cloud** (7 Dec 2026): `api.php` is blocked but `commons.wikimedia.org/w/index.php?search=<words>&title=Special:MediaSearch&type=image` and the `File:` page curl fine; read the licence from `licensetpl&#95;short`, the author from the `>Author<` row, size from `Original file`. `tools/fetch_photos.py` 429s in bursts: run it twice (it skips done files).
- **Weekly discoveries check** (7 Dec 2026, Mondays ~9 AM UK, scheduled task): museum.wales/news, cadw.gov.wales/about-us/news, nation.cymru, heritagedaily.com, Daily Post, university news; rcahmw.gov.uk, heneb.org.uk, library.wales and bbc.co.uk block fetches (use search snippets or the PC browser). Grep `src/` with Python `re` (ugrep chokes on `.{0,N}` with Cymraeg text). Log items in shared `discoveries/log.md`; Ifan approves before writing.
- **Poet still in copyright (7 Dec 2026, Guto'r Glyn):** a `pp_` page with `poems=[]` plus factEn/factCy and noteEn/noteCy; quote ≤4 lines a poem with my own English and link the poem (`gutorglyn.net/gutorglyn/poem/?poem-selection=NNN`). Add whole poems only after the Centre's written yes.
- **Email colours in phone dark mode (7 Dec 2026):** Outlook's app repaints plain backgrounds grey and drops CSS gradients; Gmail's app goes white with a CSS `url()` background. `bg()` in `tools/weekly_email.py` needs BOTH: HTML `background="…/email/<tile>.png"` (Outlook) and CSS `linear-gradient` (Gmail). Never drop either. Check: strip gradients and repaint colours in the preview HTML; panels must stay night blue.

- **"Crawled - currently not indexed" check (7 Dec 2026):** compare the Search Console export (Pages → that reason → Export) against `_site` for repeated-paragraph share and inbound links (scripts in the 7 Dec search-run notes, /mnt/project-files/stats/crawled-not-indexed-7dec.md). On 7 Dec the left-out pages (86% Cymraeg twins) were no thinner, no more repeated and no less linked than indexed ones: it is Google's choice on a new domain, not a site fault.
- **Cadw reports when Cadw/Coflein are blocked** (7 Dec): full listed-building reports load from `https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=N`. Note: `tools/page_lines.py` overwrites `/tmp/page_<kind>_*.json` with the woven text once a WOVEN entry exists, so keep the originals before weaving.
- **Cadw report ids (7 Dec 2026):** the scheduled-monument report (`.../reports/sam/FullReport?lang=en&id=`) wants the numeric RecordNumber (from `tools/data/sites_cadw.json`), not the SAM code (500 error); listed-building ids are on Wikidata as P1459. **Small Commons originals:** fetch_photos asks width 1280/960, which 429s forever on files narrower than that; check `iiprop=size` and fetch with a smaller width (e.g. 500) by patching `F.get`.
- **Long-page loaders stop at a fixed letter (7 Dec 2026, Dictionary day 7):** `src/person_long.py` and `src/place_long.py` only import suffixes in their tuple; both now run to `_z`. A new `person_long_<age>_<x>.py` past that list is silently ignored.
- **Searched-page keys for woven pages (7 Dec 2026):** battle pages are keyed by id in `battle_long.LONG` (e.g. /en/battles/cetill = `cetill844`), events by exact English title (match the address slug after stripping accents with `unicodedata`). Old archive.org books come whole as `_djvu.txt` via curl: grep locally, cheaper than WebFetch.
- **Poets' poems pages (7 Dec 2026):** one file per page `src/poets_poems/pp_<id>.py` (4–5 whole poems of one poet + guide with `!!POEM1`…), loaded by `src/welshtexts_pp.py` into the cywyddwyr list on texts.html; brief and format in its docstring. Free old editions: Ashton's Iolo Goch 1896 (cleaner scan `gweithiauiologo00ashtgoog`), Lewis Glyn Cothi 1837, Gorchestion Beirdd Cymru 1773 (image = page+29 to p.249, +31 after), Ceinion 1876 (page = image−21). Guto'r Glyn has no full printing before 1939.
- **Court pages by helpers (7 Dec 2026):** brief `royal-homes/helper-brief.md` (shared folder); each helper writes only `src/place_long_palace_<id>.py` and replies with map line, picture, What's New text; the lead wires. Courts too thin for 10 min go on one shared page (`gwynedd-commote-courts`, `southern-royal-seats`). Commons API rate-limits: WebFetch `Special:MediaSearch` and the `File:` page instead. Scan helper text for "we" (site voice is "I").
- **Monday early run** (7 Dec): approved titles go in one T dict in `src/seo_gsc.py` keyed by old page names (place-<slug>.html, battle-<slug>.html, town-<slug>.html, symbols.html, timeline.html); hub titles there win over `TITLES` in src/seo.py.
- **Wikipedia hides behind cite keys (7 Dec 2026):** a cite key without `wiki` in its name can still point at Wikipedia (e.g. `pxn-swe-ll`, `wr-meithrin`); before citing one check `'wikipedia' in cites.S[key].get('url','')` and use a Cadw/Coflein/DWB key for the same fact instead.
- **A new royal court page (6 Dec 2026, Llys Nefyn):** `src/place_long_palace_<id>.py` (LONG + CITES), add the id to `PALACES` in `src/place_long.py`, a `_p(...)` line in `src/places2.py`, a card in `palaces.py` GROUPS, hero in `pictures.py` PAGE + EXTRA. Coflein and the GAT PDFs refuse cloud fetches (403); Lloyd's History of Wales `_djvu.txt` on archive.org greps well for commote courts. Never `git stash pop` before a build: a conflict breaks it 10 minutes in.
- **Apostrophes in search titles** (6 Dec): use a curly ’ in `src/seo_gsc.py` titles; a straight ' gets title-cased to "Wales&#x27;S".
- **Words on the old OS six-inch maps (6 Dec 2026):** the GB1900 list (every word on the 1888–1913 six-inch maps, with OS grid place) answers from the cloud as WFS: `https://geoserver.nls.uk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typename=nls:gb1900_21_December&outputFormat=application/json&CQL_FILTER=nation='Wales' AND final_text_lower LIKE '%tumul%'` (maps.nls.uk itself is behind a captcha). Six-inch tiles: `mapseries-tilesets.s3.amazonaws.com/os/6inchsecond/{z}/{x}/{y}.png`. A GB1900 point is the start of the printed word, not the monument: open the tile and measure from the symbol (up to 150 m off). Ley lines now take old-map points as `(key, en, cy, easting, northing, kind)` in `LINES` (`src/leylines.py`, kinds "Old Map Stone" etc. in `KIND`).
- **Lost monuments from the old maps (6 Dec 2026):** count GB1900 words matching `\((site|remains) of\)` with `nation='Wales'`, leaving out chapel/mill/house/inn/works/well words (401 in Wales). Map pictures for a long read: stitch `6inchsecond` tiles at z17 round the point, crop 760 px, save WebP in `src/static/<folder>/`, and put ready-made `<figure class="ley-os">` HTML in the story's `figs` (prose inserts any fig that starts with `<`; alt as "English‖Cymraeg"). Example: `src/lr_lost_monuments.py`. A new long read needs `subjects` from `SUBJECTS` in `src/related.py`, else the build stops.
- **Floating buttons step aside for 3D (6 Dec 2026):** `src/recon3d.py` JS watches every `.rc-stage` with an IntersectionObserver and sets `html.r3d-in-view` while one is on screen; CSS there hides `.toc-pill` and `.to-top`. The 3D notes sit inside the iframe, so this covers them. Browse chips with 0 results are `disabled` (a chosen one stays clickable), with `#bz-agenote` for towns (`src/browse.py`). Weekly quiz score lives in `.wq-sn` (aria-live) and is set in `answer()`.
Short forms; full wording in the archive (see the pointer at the end).

**Ifan's 3D models**
- **Swap a revised model:** `add_recon.py` deletes `poster.webp` (copy it aside, `cp` back as `poster.webp`); re-copy his HTML right before (he re-saves). After a shrink (Glyndyfrdwy) `git rm` the old hand-made `model-data.N.bin` parts and set `mb=` in `src/recon3d.py`. Strata Florida-style viewers set views in `i(w)`: `fix_stops` has that pattern. Dinefwr stops test ~20 min (background).
- **Welsh notes:** `tools/recon_cy/<id>.json` (keys = exact English, per text piece); check every changed stop text/paragraph has a key (grab up to the closing `"`), then `add_recon.py --cy <id>`; Welsh pages add `cy` to the viewer address (`R3D.JS`); leftovers at `/recon/<id>/index.html?cy`.
- **Wrapper fixes, never his model:** `add_recon.py` adds `NARROW` (buttons wrap, notes fit 320 px) and `TEXT_FIXES` on every import. A same-size edit+restore in one second leaves a stale `.pyc`: delete `src/__pycache__/<mod>*.pyc`.
- **Place page for a 3D model:** `src/places2.py` with the same id as `place=` in `src/recon3d.py`, text `src/place_long_palace_<id>.py` (in `PALACES`, `src/place_long.py`); 3D box and "full story" button appear by themselves. Box line "Best Viewed on a PC in Full Screen" / "Gorau ar Gyfrifiadur ar Sgrin Gyfan" above "About NN MB" (`place_block`); keep `mb` current.

**Build checks**
- **`src/audit_checks.py`** (after the five-minute check) stops on: A–Z letter ≠ name shown (`src/browse.py` sorts after the place-name and Cymraeg rules), What's New out of date order, gallery ‹ › hidden, missing Welsh 3D note keys, quiz weeks, 'died N' ≠ PEOPLE dates (`SAME_NAME`), death years in 3D notes, Welsh buttons by Welsh label, new long reads under 10 min (`src/long_reads_short_known.txt` warns), no `hreflang="cy"`. `tools/key_pages_test.js` also tests timeline `#ev-` links and every 3D viewer at 320/360/390 px.
- **Reading times:** `src/read_time.py` (`RT.fix(out)`) counts article text at 230 wpm and rewrites every "N min" label; source chips hide long notes (a plain count is 2–3× too high).
- **IndexNow import loop:** `refs.py` uses `getattr(_KBRF, "WIRE", {})`; `build.py` stops if `python -c "import seo, routes"` fails in `src/`.
- **Home search summary:** `build.py` head_tags + `HEAD_AS_WRITTEN` (`src/cymraeg_rule.py`), under 160 characters.
- **UK date:** `ukYMD()`/`ukKey()` (`Europe/London`), `node tools/review_checks_test.js`; a build past midnight fails today.html: build again.

**New pages and long reads**
- **Long read `src/lr_<name>.py`:** auto-loaded (also `kbr_*`, `bk_*`); STORY, CITES, WIRE; must NOT `import refs`; copy `src/lr_calennig.py`; add `pictures.py` EXTRA, `src/localstories.py`, town `see`, What's New. `related=` takes long-read ids only. From the site's own sources: cite `cites.S` keys (`CITES = {}`; `_c()` prefixes only own keys, `_MINE`), skip `wiki` keys; regex `cites.S` notes to grow one. Some stories keep text in `<mod>_en.py`/`_cy.py`. Reuse a picture by adding the same file name to FIGS; sizes in `src/photo_files.json`.
- **Person page:** `P(...)` in a new `src/people2<x>.py` (register in `people2.py`), text in `person_long_<age>_<letter>.py` (only `_b`…`_p` load; others silently ignored), `PAGE`+`EXTRA` in `src/pictures.py`, `constantine.SEE`. Cite prefixes are global (`grep -rn '"<prefix>-' src`); `git ls-tree --name-only origin/main src/` and `git mv` letter clashes before merging. Write "the Cymraeg article".
- **Places:** village `T(...)` in `src/villages.py` + `ADD["town:town-<slug>"]` in a `five_ten_*.py`; hill/site `dict(id=...)` in `src/more.py` + `LONG[id]`. Town `!! <gallery id>` lines work via `prose_bi` (`src/townpages.py`); gallery picture = `GALLERY` line + `<id>.webp` (1280×1000) and `<id>-s.webp` (600×800). Town headings wrap Welsh names in `keep-place`.
- **Hubs:** Symbols (`SYMBOLS` in `src/features.py`, `SYMBOL_PAGES` + `sym_pic` in `build.py`, `!! <key>` in `src/gallery_photos.py`); Local Stories (`src/localstories.py` `STORIES`, Powys first, class `locs-back`); universities (`src/unis.py` + `place_long_uni_<id>.py`, hub `src/unishub.py`; full build >10 min); royal palaces (`place-<id>.html` in `GROUPS`, `src/palaces.py`); archives (`src/archives.py`, never glaniad.com); second People group (`EXTRA` in `src/people2.py`, key in `FIELDS`).
- **One story on many pages:** after `git reset --hard origin/main`, `grep -rln` its key words in `src/` (EN+CY in each file), edit with one script asserting each old text occurs once; reuse cite keys. Check a new ask against existing long reads first (Parc Farm was already in `lr_builth_longhouses.py`).
- **Pasted draft:** reweave in `src/woven_<name>.py` (`WOVEN["event:<title>"]`). Old pages from research news: figs in `LONG` `figs`; `tools/page_lines.py` finds the last paragraph. News-led page: confirm the date in two outlets.
- **Saints to ten:** `/mnt/project-files/work/saints-research/grow-to-ten.md`; one helper per batch file; check `five_b*.py` for repeats.

**Sources from the cloud**
- **Blocked (403/429):** journals.library.wales, library.wales, rcahmw.gov.uk, Coflein, Commons `api.php`: use the PC's built-in browser (`journals.library.wales/search?query=...`; IIIF `iiif.llyfrgell.cymru/manifests/2.0/<issue>/manifest.json` then `/iiif/<image>/pct:12,9,76,43/1400,/0/default.jpg` screenshots). `Special:FilePath/<file>?width=600`, biography.wales and archive.org `_djvu.txt` curl fine; Cadw listings: `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<n>`. `tools/fetch_photos.py` skips done ones; leftovers to the PC `photos` job. Post-1900 articles: facts in own words, credit the author.
- **OCR:** `pdftoppm -r 200 -gray -png`, then `OMP_THREAD_LIMIT=1 xargs -P4 tesseract`; text stays in the scratchpad.
- **Fact-check before Ifan shares:** `curl` the live page; people via biography.wales, sites via Coflein/CPAT; local-society "firsts" are the usual slips.
- **Wales Today:** `WT_SOURCES` in `src/forum.py` (Nation.Cymru feed, Golwg360 `/ffrwd`, Senedd cards via urllib); copies `src/wales_today_news.json`.

**Look and speed**
- **Phones:** Filter button `sf_toggle()` + `SF_FOLD_JS` (`build.py`, `src/browse.css`); overflow finder at 375 px (`getBoundingClientRect().right > clientWidth`). Slow-phone check: CDP `emulateNetworkConditions` + `setCPUThrottlingRate` 4, LCP `e.element`; fade-ins start at `.01`, not 0.
- **Lighter pages:** `data-home-more.js` (`loadMore`); search `search-core.json` + `search-text.json?v=<mark>` (one release mark); big data via `EXTRA_ASSETS` (+ `DATA_FILES`, `_headers`); `content-visibility: auto`; `sw.js` 3D cache 250 MB; split long lists (`onthisday_pages()`, `whatsnew_pages()`, `PCR.pages()`).
- **Gallery viewer:** `.g-fail` + Try again `?r=`, `.g-live`, Welsh alt `data-wcy`; card alt filled by `src/alt_fill.py`. Share box `story_end_box()` after `<!--read-next-->` (not class `share-row`). Print: `@media print` end of `src/v6.css`. Menu `NAV_BIG`. Welsh 404 `not_found_cy()`. Shop `secs` in `src/support.py` (`buy=(url, price)`).
- **Screenshots of built pages:** serve `_site` with `python3 -m http.server`, wait ~1.5 s for the fade-in.

**Running the work**
- **PC alert to chat:** branch `pc-alerts`, read with `git show FETCH_HEAD:<file>` (`tools/pc_alerts.py`). **Redirects:** `/en/<pre>-:slug.html` from `routes.redirects()` (76 of 100 Cloudflare rules). **Search titles:** Welsh page ranking for English searches → `TC`/`DC` in `src/seo_gsc.py`. **Word sweeps:** skip hyphen/underscore neighbours, quotes, code strings; `py_compile` then build. **High usage day:** reuse the day's Search Console export, 2 helpers × 3 pages.

Full wording: archive, "New skills as of 6 December 2026, evening" (lines 3188–3248, everything above as it stood), "New skills as of 5 December 2026, evening" (lines 3134–3183), "New skills of 4 December 2026" (3088–3131), "Moved from SKILLS.md, 4 December 2026 evening tidy" (3056–3086) and "New skills as of 3 December 2026, evening".
