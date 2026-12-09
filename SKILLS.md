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
- **Home page speed (8 Dec):** measure with Lighthouse in the cloud: `npm i lighthouse@12` in /tmp, `CHROME_PATH=/opt/pw-browsers/chromium lighthouse <url> [--preset=desktop] --only-categories=performance --chrome-flags="--headless --no-sandbox"`; scores swing 10 points run to run (the moving sky), so compare several runs, and find the cause with a CDP CPU profile (Profiler.start, 4x CPU throttle). Gotchas found: `void el.offsetWidth` at start-up forces a whole-page layout (welsh.js); make Intl.DateTimeFormat once; the hero still picture is preloaded by an inline script in src/head.html that must pick the same file as app.js.
- **Daily In Brief pick (9 Dec 2026):** `/mnt/project-files/ai-citing/daily-run/pick.py` (run from the repo after a build) makes six lists of 25 10+ pages missing In Brief/FAQ: AI-most-read first (ten-existing/ai-most-read-inbrief-first.txt), then people N–Z, long reads, events…; marks BRIEF+FAQ / BRIEF only / FAQ only. The Arthur doubt line "Other historians may see it differently." is allowed (EDITORIAL.md): fixers must not strip it.
- **Old local books via Welsh Newspapers (8 Dec):** NLW newspapers/journals give 403 to cloud curl and WebFetch; open them in the PC's built-in browser, then fetch article pages with `javascript_tool` (`fetch(url)` + DOMParser) to read OCR text in bulk. Reviews and notices of the 1880s–90s give a lost book's title, dates, pages, printer and contents (Enoch Rees, Hanes Brynaman, on the Brynamman page). Cite as `src(..., lang="cy")` with newspapers.library.wales/view/ URLs.
- **Finding a small village's facts and pictures (Cwmgwili, 8 Dec):** Geograph text search `api.geograph.org.uk/syndicator.php?text=<name>&format=JSON` works when `q=` says "unable to identify a unique location" (two places share the name); full photo details and the original image path from `api.geograph.org.uk/api/photo/<id>/?output=json`. The ward of a spot: `api.postcodes.io/postcodes?lat=..&lon=..` (Cwmgwili is in Saron ward, Llandybie). NMRS pages read with WebFetch (curl blocked); GENUKI and welshcoalmines read with curl + browser user agent (WebFetch blocked). Town `see` chips to other town pages are dropped by the build (HAVE is filled before town pages), so towns link each other through "Towns nearby".
- **No-feelings sweep (8 Dec):** `python3 src/feelings_rule.py` lists lines where "I" says how I feel (EN+CY); it masks ‘…’/“…” quotes so real people's "I love" is skipped, and the build only warns. Gotcha: removing "For me,"/"I mi," at a sentence start needs a capital and Welsh `ac`→`a`/`a ch-` before consonants ("ac i mi cofeb" → "a chofeb"). Mark genuine quotes with `# feelings-ok`.
- **Cloudflare AI agents checks (8 Dec):** Content Signals = `Content-Signal:` line in each robots.txt group (`seo.CONTENT_SIGNAL`; ai-train=yes, Ifan 8 Dec). Markdown for Agents is Pro only, so free way: build writes `/index.md` (copy of llms.txt, `_headers` gives text/markdown) and a dashboard URL Rewrite Rule sends `/` with `Accept: text/markdown` to `/index.md`. No .md copy of every page: Pages Free allows 20,000 files and the site has ~16,100. Test: `curl -sI -H 'Accept: text/markdown' https://historyofwales.cymru/`. AI Search (Search for Agents): Free = 500 pages/day crawl, 5M tokens; billed from 1 Dec 2026, left off.
- **Capital-letter addresses (8 Dec):** the 404 page's JS (`NOT_FOUND_JS` in build.py) now sends any address with capitals to its lowercase form; Cloudflare `_redirects` can't lowercase. Local 404 test: `/tmp`-style tiny http server that serves 404.html for missing paths, then Playwright.
- **Evening stats sweep (8 Dec):** Bing CSV is cumulative, so `diff <(sort old) <(sort new) | grep '^>'` shows only new keywords; Cloudflare AI paths CSV: sum `requests` for HTML `/en/x/y` paths, drop ones already in `/mnt/project-files/ten-existing/*`, measure live with `live.py`; small castle pages skipped (short-castle rule).
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
Short forms; full wording in the archive (see the pointer at the end).

**Added 7–8 Dec (short forms)**
- **Second fact-check (Ifan's rule, 7 Dec):** a checker helper (never the writer) follows `/mnt/project-files/fact-check/checker-brief.md` before every merge of a new/grown page; in a batch, check after the writers (worktree with their branches merged, or edit `src/` in place), then grep that batch's `inbrief_*`/`faq_*` for changed facts. Coflein "rubbing stone" asides = added doubt. Nightly recheck 1:21 AM, queue `fact-check/nightly.md`. Outside review lists: one writer per list, another helper checks; new cite keys `rv<N>-`.
- **Shared names:** `src/shared_names.py` stops on a NEW link to a name another page shares or inside a longer name (`LONGER`); confirm in `src/shared_names_ok.txt`; old ones in `_known.txt` (`SHARED_NAMES_BASELINE=1`). `src/mentions.py` skips place+’r, `_NAME_HEADS` (Tafarn, Capel…), callings the page lacks (`CALLINGS`). Fix the rule, not the page. "Meet a person" card: list the right id in `people=`.
- **Naming rules that bend history:** test `python3 -c "import cymraeg_rule as c; print(c.fix_text('...'))"`. Write "the Welsh text of …" (`WRONG_LANG` stops "the Cymry" for text); reword "Welsh title/championship". `placename_rule` `KEEP_BEFORE`/`KEEP_AFTER` keep titles, bards, constituencies (Lord of Snowdon, Lewys Môn, Caerdydd Penarth); "known in Cymraeg as Maesyfed"; Cymraeg rule runs first (`GLOSS_BEFORE`). Laws in Wales Acts 1535/1542 (`src/acts_date_rule.py`).
- **Build checks (7 Dec evening):** no `<img>` from wikimedia.org (`tools/photos_wanted.txt` → `tools/fetch_photos.py`, `PHOTO_PAUSE=30`); new titles ≤65, descriptions ≥50 (`src/seo_lengths_known.txt`). Files the build rewrites are written with `newline="\n"` (CRLF breaks the PC pull). Never wrap the ~20 min build in `timeout 900`.
- **In Brief gotchas:** `events` = list of `(name, "YYYY[-MM-DD]", place)`, `homeLocation` a list; `inbrief.py` keeps the FIRST entry for a page. Write each cite key in full in `[[cite:a,b]]`.
- **Pictures when Commons says 429:** `fetch_photos.py` also tries `width=500`/`330`; else take the Geograph original (`s0.geograph.org.uk/...jpg`, API `syndicator.php?q=<place>&format=JSON`, drop `_120x120`) or have the PC download `Special:FilePath/<name>?width=1280` and stage it; save both webp sizes under `fetch_photos.pid(name)` + `src/photo_files.json`. Saints: grows at night, new saints after the 9 AM picture round. Ifan's own photo: new file name (30-day cache), 1200 + 600 `-s`, `git rm` the old pair, keep "Picture: my own".
- **One fact on many pages:** `grep -l -i <word> src/*.py` (long read, `five_*`, `event_*`, cite notes, `town_long_*`, In Brief/FAQ), fix all together with a Python script (ugrep `-o` fails on UTF-8). Firm dates win; never invent a step. Printed totals: multiply out, round in the text, explain in the note.
- **Sources:** Cadw full report by `curl` (strip tags); Brycheiniog PDFs 2007+ `pdftotext -layout`; scans without text: Read tool `pages`; Statutes of the Realm: link the Act's own archive.org volume; Llangammarch History Society person pages; GENUKI for the 1851 chapel census; Coflein/DWB search blocked even on the PC. Capital-letter addresses 404: add a 301.
- **New town page in its own file:** `src/town_<name>.py` (LONG, PEOPLE, PICS, ALSO, CITES, FIGS) in both loader tuples of `src/town_long.py` + `T(...)` in `src/villages.py`; `src()` takes `by` as two strings.
- **What's New:** `GROUPS` keyed `date|link` (two lines one day need different links); Atom feeds list the pages (`news_titles()`), times from `TIMES`.
- **Plan a Day Out hours:** `HOURS` + `hours()` in `src/visitplan.py`, `sim()`/`fit()` in `visitplan.js`; closed Cadw sites `CLOSED_SITES` (`src/refpages.py`). Same-URL cite keys show as one source.
- **Keyboard:** after `innerHTML` rebuilds a card, focus the new button by id and `history.replaceState`; dimmed pins `tabindex="-1" aria-hidden`. Search `sync()` keeps `aria-expanded` true only while `#sx-res` exists. Timeline challenge tradition dates: `EVENT_TRADITION` (`src/evidence.py`).
- **Small bits:** GoatCounter phone screenshots: crop in thirds, upscale ×3. Measure a live page with `short_reads.words` on `curl` output. FAQ labels run the Cymraeg rule; llms-full gives whole descriptions. Site-wide "tells that" swaps: watch strings split across lines. PC scratch tidy: `_work\daily\tidy-scratch.ps1` (6 PM, `-DryRun` first, results in `daily.log`).

**Added 7 Dec, evening (short forms)**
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
- **Philology books into the Library (9 Dec):** `python3 tools/library/make_english_books2.py <scans dir>` (hOCR `<id>_chocr.html.gz`, reuses make_english2's reader). Books full of Welsh/Irish/Sanskrit forms: no spell-mending (it made *faeder* "feeder"); unreadable Devanagari/Greek words become "[…]" by odd signs, mid-word capitals and letter pairs no English/Welsh word has. A Cornell scan with no chocr: use another scan of the same edition.
- **Running the work:** PC alerts branch `pc-alerts`; `/en/<pre>-:slug.html` redirects; Welsh-page-for-English-search → `TC`/`DC` in `src/seo_gsc.py`; Request indexing ~10 a day; IndexNow; Cloudflare AI policy; Heritage Fund grants; weekly discoveries check Mondays ~9 AM.

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md` (newest sections at the end: 8 Dec lines 3304–3334 and 3337–3382, 7 Dec evening 3290–3301, 7 Dec afternoon 3251–3286, 6 Dec 3188–3248).
