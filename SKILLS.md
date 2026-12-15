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
- **3D:** courts in three.js/Blender, 360° pictures, stop pictures `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's models `tools/add_recon.py` ("Ifan's 3D reconstructions"; swap, Welsh notes, stop tests: archive lines 3541–3598); home dragon ("The opening screen", "Lifelike dragon fire").
- **Audio:** "Real Welsh voices from Lingua Libre" (Welsh-word play buttons, kept). The Listen read-aloud audio was removed 14 Dec 2026 (old entries "Long reads and pages read aloud", "Listen audio host" are history only).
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

- Scripts in `_work\jobs\` (not in git; own clone `_work\jobs\clone`, log `jobs.log`). Monthly `fetch_sources.py` (1st) and `sites_fetch.py` (2nd). Emails only on a real problem (`tell-ifan.py`, once a day), except the live check (on GitHub since 14 Dec 2026, `live-check.yml`), which pushes `alerts/live-check.txt` to the `pc-alerts` branch instead (`-Test` fakes one) for the hourly cloud check to tell Ifan in chat (`tools/pc_alerts.py`).
- **Ask the PC from the cloud:** fill the input file (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), push `tools/pc_jobs.json` to your branch: `{"branch": "claude/x", "id": "new-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats`, `search`. Results come back to your branch in ~20 min with `tools/pc_jobs_done.json`. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. Commons categories use up `max` first: one or two small categories a job. Remove `_research/` and `tools/pc_jobs*.json` before merging.
- PC off (no answer in 40 min): ask Ifan for screenshots and carry on.
- Actions (back since 9 Dec): every workflow is by hand only except the daily 09:30 live check and Monday 10:04 link check (moved back from the PC 14 Dec 2026, Ifan): no `pull_request`, `push` or new `schedule:` triggers without asking him; `concurrency:` groups ("Keep Actions runs low"). Every job `continue-on-error: true` except deploy, live-check and weekly-email, which open one issue via `tools/tell_ifan.sh` ("Emails from GitHub").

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
- Keep: `_work\publish`, `_work\jobs`, `_work\daily`, `_work\email`, `.cache\cards`, `.wrangler`. Deletes only through Remote Control, to the Recycle Bin, after Ifan's yes; his files outside the clone are his.
- Stale locks clear themselves (`Test-StaleLock` in `_work\jobs\common.ps1`); delete locks or kill processes only on Ifan's own words.

---

## New skills
- **Dollars into pounds** (15 Dec 2026): yearly dollar–pound rates from MeasuringWorth (`curl 'https://www.measuringworth.com/datasets/exchangepound/result.php?year_source=1791&year_result=2023'`, parse `<td>YEAR</td><td>$RATE`); 2011 PPP rate for Maddison figures from `api.worldbank.org/v2/country/GBR/indicator/PA.NUS.PPP?date=2011&format=json` (0.706). Cite `money-mw` / `money-wbppp` (`src/proper_money.py`). The build stops on `$` + number (`src/pounds_rule.py`); source notes keep dollars in words, titles carry `# pounds-ok`.
- **Picture paths from the top of the site** (15 Dec 2026): some crawlers ignore `<base href="/">` and asked for `/en/long-reads/gallery/x.webp`. `routes.root_paths()` writes every `src`/`srcset`/`poster` outside scripts as `/gallery/x.webp` (same for browsers); `routes.redirects()` forwards the addresses crawlers already noted (`/en/:section/gallery/*`, `/t/*`, root pictures, `/events/*` without `/en/`). Pattern rules are now 94 of Cloudflare's 100: check `wrangler pages dev` output before adding more.
- **`_redirects`: exact rules first** (15 Dec 2026): Cloudflare counts every rule after the first one with `*` or `:name` as dynamic and skips all past 100, so two hand-written `*` lines (9 Dec) silently dropped 567 old-address forwards. `build.py` now reorders the file (`routes.order_redirects()`) and stops if over 100. Test: `npx wrangler@4.150.0 pages dev _site` prints "Parsed N valid redirect rules" and any skipped lines.
- **Pictures in the text go beside the paragraph they show** (15 Dec 2026): `src/person_pics_sport.place()` matches each caption's words to the story's paragraphs (rarer words count more); a picture that ties to nothing is printed by the build as `WARNING ... picture not tied`; fix it with an `AT[(person id, Commons file)] = 'phrase from the English text'` line in that batch's file.
- **Live check: honour `<base href="/">`** (15 Dec 2026): every page has `<base href="/">`, so a relative address like `share/today-en.jpg` on /en/today means `/share/today-en.jpg`. `tools/live_check.py` `today_pictures()` must join against the base, not the page URL (it flagged the daily pictures "missing" when they were fine).

- **Weekly outside audit (15 Dec 2026):** the master prompt is `/mnt/project-files/audit-prompt/master-weekly-audit-prompt-2026-12-15.txt` (short copy `weekly-audit-prompt-2026-12-15.txt`). After each audit, add Ifan's new choices (kept, middle way, skipped) to its PREVIOUS EDITORIAL DECISIONS list so the next audit doesn't raise them again.
- **3D reviews (15 Dec 2026):** the Conwy model review (Llywelyn's hall) found it accurate, nothing to change; screenshots stay in `/mnt/project-files/3d-reviews/<place>-<date>/`.
### Slowing the night runs without editing prompts (15 Dec 2026)
A scheduled task's prompt can only be changed from its own thread; its schedule (cron, run_once_at, enabled) can be changed from anywhere. So: set crons to day groups (`* * 1,3,5` / `2,4,6`), move one-shots with run_once_at, and put a `> PACE` line at the top of each stream's brief/list (runs read those first) plus `/mnt/project-files/pacing/nightly-pace.md`. Tasks that start a new thread each run can't be changed at all (only switched off): pace them through their brief.
- **Commons photos from the cloud (15 Dec 2026):** `Special:FilePath` downloads worked again from the cloud on 15 Dec, so when the PC `photos` job answers "FAILED, nothing", list the files in `tools/photos_wanted.txt`, build once, then run `PHOTO_PAUSE=3 python3 tools/fetch_photos.py` in the cloud and commit `src/static/photos` + `src/photo_files.json`. Geograph files of 640 px come out 500 wide: pick a bigger Commons file for the page-top picture when there is one.
- **Sport pages, one file set per person (15 Dec):** writers make `people2sp_<key>.py`, `person_long_sport_<key>.py`, `inbrief_sp_<key>.py`, `faq_sp_<key>.py` (no shared-file edits, so 3 can work at once); I wire `people2.py`, the `person_long.py` loop, `photos2.py`, `pictures.py` (EXTRA credit + PAGE), `constantine.py` SEE, `whatsnew.py`, and the hub `src/sporthub.py` GROUPS. Cite keys allow only `a-z0-9-` (no underscores). `tools/fetch_photos.py` now runs from the cloud. A born-date On This Day line needs its person link once the page exists (`src/onthisday.py`). Brief `/mnt/project-files/sports/writer-brief.md`.
- **Town photos in the text (every-town job, 15 Dec):** `src/townfigs_<batch>.py` holds `FIGS` built with `townfigs.fig(town, id, by, w, h, en, cy)`; start the file with `FIGS = {}` before `from townfigs import fig` (circular import); the story places one with `!! key`. Geograph: `api.geograph.org.uk/syndicator.php?q=<Town>,+Wales&format=JSON`, image = imgserver+image from `/api/photo/<id>/?output=json`, saved 640 px WebP in `src/static/photos/<town>-geograph-<id>.webp`. Grow + In Brief/FAQ with the searched-pages writer/checker prompts (`/mnt/project-files/every-town/night-brief.md`).
- **Laws hub (15 Dec 2026):** `src/lawshub.py` (laws-of-wales.html, Menu under Topics, footer "read" list) cards any page by its build name (event-*.html, story-*.html) with a year; add a card only when the page is 10+. Night runs: /mnt/project-files/laws/list.md. A helper's half-written long read whose new Commons picture is not yet in photo_files.json breaks `pictures.check()` for everyone (page_lines too): fetch the picture first.
- **A person name inside a longer name** (15 Dec 2026): "David Jones" in "John David Jones" was auto-linked to the artist. Add the full name to `LONGER` in `src/shared_names.py`; `mentions._sub` now skips person names inside a LONGER name too (before: places only).
- **Castle loaders import b01–b40 (15 Dec 2026):** `range(1, 41)` in `src/place_long.py`, `battle_long.py`, `event_long.py`, `person_long.py`, `places2.py`, `photos.py`; from b41 raise all six together. Commons files stored as structured data show only a template in `action=raw`: get the author from the API's extmetadata (retry after 40 s on 429).
- **Remedies section (15 Dec):** hub `src/remedieshub.py` (CURES list, newest first; Menu under Topics in NAV_GROUPS); pages `src/lr_rem_<id>.py`. The Myddfai text `src/library_texts/meddygon-myddfai.json` numbers sections differently from the 1861 print in places (Red Book after about §75, later book from about §475): quote by heading or say which numbering. Search titles over 65 characters go in `src/seo_gsc.py` (T, TC).
- **New pictures need two builds (15 Dec 2026):** `tools/fetch_photos.py` only finds Commons pictures already in `_site`, so build, run it (it saves them under `src/static/photos/`), then build again; a Wikimedia 429 leaves one unfetched: wait a minute and rerun it before the second build.
- **Modern singers' pages (14 Dec):** six people in `src/singers_a/_b/_c.py` (maredudd_rg shape), wired in the `people2.py`/`pictures.py`/`person_long.py` loops; Commons API answers 429 when 3 helpers query at once (WebFetch of `File:` pages works); officialcharts.com `/songs/<artist>-<title>/` gives peaks and dates by curl; Companies House birth years are not proof of identity (drop them).
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
Short forms; full wording in the archive (see the pointer at the end).
- **Blocked from the cloud (15 Dec):** Coflein, library.wales and ancientmonuments.uk give 403 (web.archive.org fetches get refused too); Cadw full reports (cadwpublic-api…/reports/sam|listedbuilding/FullReport?id=N) and BHO pages fetch fine. Use Cadw first.
- **Menu groups (14 Dec):** the Menu headings are `NAV_GROUPS` in build.py (never `NAV_BIG`, the 12 home cards). The overview pages (explore-*.html) are built from those groups in `src/refpages.py` `section_pages`; when a heading is split or removed, map it in `_section_groups()` or its overview page vanishes.
- **Skene text + maryjones.us (14 Dec):** Skene's Four Ancient Books greps well from archive.org/download/fourancientbooks0{1,2}skenuoft/fourancientbooks0{1,2}skenuoft_djvu.txt; maryjones.us pages are Latin-1 (pipe through `iconv -f latin1 -t utf-8`).

- **Pictures inside person stories (14 Dec, sports pages):** `src/person_pics_sport.py` PICS[id] = fig tuples; `place(LONG)` (end of `person_long.grow()`, after weaving) puts one after the first paragraph of evenly spaced chapters, EN and CY alike. Reuse for any page group with only a top picture. Find pages with none: count `lr-fig|in-text` in the built page.
- **Pictures in the text, nightly batches (15 Dec):** `src/person_pics_n<NN>.py` imports `fig`/`place` from `person_pics_sport` and calls `place(LONG, PICS, src, tag)`; hook it after `_pps.place(LONG)` in `person_long.grow()`. Three finder helpers (brief `/mnt/project-files/pictures-in-text/helper-brief.md`) + one caption checker; Commons API 429s at once, so helpers use WebFetch on api.php. Files already on the site may be keyed with underscores in `photo_files.json`: use that spelling.
- **Commons small fallback (dams, 15 Dec):** `fetch_photos.py` drops to a 330 px copy when Commons rate-limits; delete the entry from `src/photo_files.json` and its webp files, wait, re-run. Cadw listing reports read from the cloud at `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<n>&lang=en`.

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
