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
- **3D:** courts in three.js/Blender, 360° pictures, stop pictures `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's models `tools/add_recon.py` ("Ifan's 3D reconstructions"; swap, Welsh notes, stop tests: archive lines 3541–3598); home dragon ("The opening screen", "Lifelike dragon fire").
- **Audio:** "Real Welsh voices from Lingua Libre" (Welsh-word play buttons, kept). The Listen read-aloud audio is gone for good.
- **Money:** never a paid service before Ifan agrees a cost ("Paid services: cost first"); Bookshop.org links `src/bookshop.py` (affiliate 18907, "Bookshop.org buy links"); Ko-fi/Patreon/Shop `src/support.py`.
- **Welsh checks:** Cysill on Ifan's PC ("Checking the Welsh with Cysill"); Mondays at noon `tools/spellcheck/check_welsh.py` ("Weekly Welsh spell check").
- **Maps:** `pin_map` in `build.py`; Cadw data on old OS maps ("Ley lines"); place-name decoder `src/placenames.py`.
- **Search and Browse:** "Newcomer navigation" (search.js filters, Start here, `src/browse.py`, `NAV_BIG`, `src/mentions.py`), "Short search words and slow-phone timing".
- **Notes and memory:** `CLAUDE.md` under 150 lines, memory 60–80 lines, daily 6 PM tidy ("Archiving finished notes", "Tidying the notes and the PC folder").
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…").

## Publishing

- The Mini-PC publishes `main` to Cloudflare Pages (project `historyofwales`) every hour on the hour when `main` changed, and after midnight: task "History of Wales publish", `_work\publish\publish.ps1`, log `publish.log`, `status.json`. Live yet? `tools/publish_watch.py` ("Knowing a publish went live"). Publish at once: Remote Control, `schtasks /run /tn "History of Wales publish"`. GitHub can't connect to Cloudflare (account flagged 18 Nov).
- Max 20,000 files a deploy (11,416 on 16 Dec 2026); share pictures and photos (`historyofwales-photos`, see New skills) have their own projects ("Staying under 20,000 files").
- IndexNow runs after each upload (`tools/indexnow.py`, state `_work\publish\indexnow-sent.json`, delete to resend all; key `INDEXNOW_KEY` in `src/seo.py`).
- Weekly email: Mondays 07:00 from the PC, `_work\email\weekly-email.ps1` → `tools/weekly_email.py`, Brevo list 3, key in env var `BREVO_API_KEY`; test `-TestTo you@example.com`; log `email.log`.
- **Self-repair (8 Dec 2026, safe reset 23 Dec 2026, Ifan's item 41):** a Windows mutex allows one run at a time and is freed by itself; a stale `.git\index.lock` is removed when no git is running. Before each publish `Reset-ToMain` puts the PC copy exactly on `origin/main`, copying what differs first, next to the script: `saved-changes-…-generated.patch` (the build's own lists, newest 20), `saved-changes-…-by-hand.patch` (never deleted; put back with `git apply`), `saved-files-…\`, branch `saved-…`. If a change by hand can't be copied, nothing is reset or published and status.json says so. A new file the build writes itself goes in `$Generated`. Tests: `PWSH=pwsh python3 tools/test_pc_publish.py`. The task runs `conhost.exe --headless powershell.exe … publish.ps1` (a visible window got closed, 0xC000013A). Never work in the main PC folder: use a copy under `_work`. Repo copy `tools/pc_publish.ps1` = live `_work\publish\publish.ps1`: **a merge does not install it**, copy it across (the 21 Dec changes sat uninstalled until 23 Dec).
- Site looks stale? Read `publish.log`. Commit `src/added.json` yourself after building.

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
- **Weekly link check, what counts as broken** (28 Dec 2026): `tools/check_links.py` calls a website gone only when two look-ups both say "no such name"; the workflow passes last week's report (`--previous`), and a failed issue update now shows in the run's summary. Try workflow shell steps offline with a stub `gh` on the PATH. Tests `python3 tools/check_links_test.py`.
- **Old .html names with two hops** (28 Dec 2026): add the exact rule to `src/static/_redirects` and the address to `RETIRED_HTML` in `src/routes.py`; the build then proves it takes one hop. Count hops with `curl -sIL`.
- **Applying a long audit report safely** (28 Dec 2026, J15–J77): put each finding's current and replacement text in one script that writes nothing until every "current" text is found in `src/`; passages with `[[cite]]` marks inside need hand edits. Then grep the other pages for the same old claim: the pilgrimage fault stood on three more.
- **Wrong namesake card or link** (28 Dec 2026): inline links in `STORY` (`src/mentions.py`), the person card in `_NOT_THIS_PERSON` (`build.py`). Share and citation lines per language are set in `src/welshpages.py` (`_share_cy`, `_cite_en`; `data-keep` stops `site.js` overwriting).
- **Live site compared with the exact version published** (28 Dec 2026): `tools/live_check.py` (daily 9:30, `live-check.yml`) builds the commit in `/version.txt` and compares words, photos, links, source links, titles, share pictures and structured data; tests `python3 tools/live_check_test.py`. By hand: build a worktree of that commit with the workflow's settings, then `LIVE_COMMIT=<commit> python3 tools/live_check.py <worktree>/_site`.
- **Two private registers, in the shared folder because this repository is public** (28 Dec 2026): `python3 tools/corrections.py update|find|add` (what a page said, says now, source, date, PR; made from the fact-check reports, so keep their "page — said — now — source" lines) and `python3 tools/source_register.py update|find` (every page resting on a source; run `update` after a build). When a source proves wrong, `find` it and correct all its pages. Tests `python3 tools/test_registers.py`.
- **Medieval people in the royal rolls** (28 Dec 2026, Mared ferch Gruffudd): full texts on archive.org are Welsh Rolls `cu31924026113880`; Close Rolls 1272–79 `calendarofcloser01grea`, 1279–88 `cu31924096297969`, 1296–1302 `cu31924081297990`; Patent Rolls 1247–58 `patentrollsreig00unkngoog`, 1292–1301 `calendarofpatent03grea`. Check sums on the page image (OCR read 15l. as "lo/.") and turn feast days into dates from Easter. National Archives catalogue pages answer 403/503.
- **Gallery pictures past the first** (28 Dec 2026): the monuments screenshot script shoots only the top picture and the first gallery figure; shoot the rest with Playwright by `img[src*="<gallery id>"]` → its `figure`, scrolled into view, 2.5 s wait, before merging.
- **London Gazette text from the cloud** (28 Dec 2026, dams): Gazette `data.pdf` pages have a text layer, so `pdftotext` reads them (two columns interleave; render with `pdftoppm -r 150 -png` to check).

- **Scans held only on Wikimedia Commons (28 Dec 2026).** Cerddi’r Bugail (1918) is on archive.org only as a modern lending reprint; the free 1918 scan is a Commons .djvu with a proofread cy.wikisource transcription. Cite and link the Commons scan (not Wikipedia), read the text from the transcription, and check doubtful lines on the scan. Ymadawiad Arthur (1910) is not online at all: describe it, quote short lines from other old books. Wikisource rate-limits the cloud (429): one `index.php?title=<composite text>&action=render` fetch gets a whole proofread book.
- **Night writers and a busy machine (28 Dec 2026).** With 15 helpers' page_lines runs at once a run takes 8–9 min and writers stop short; give each writer at most 3 living-source pages, or resume the same writer to finish. BBC, Guardian and web.archive.org can be blocked to WebFetch while plain curl reaches BBC.
- **ancientmonuments.uk blocks the cloud** (28 Dec 2026): Cadw record pages there answer 403 from cloud sessions; use the Cadw API report URL (`cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id=<n>`) or leave the check for the PC browser.
- **"the Welsh" meaning a text** (28 Dec 2026): on English pages write "the Cymraeg text", never "the Welsh adds/gives": `src/cymraeg_rule.py` turns a bare "the Welsh" into "the Cymry". Test a paragraph with `cymraeg_rule.fix_text()` before the build.

- **Brut years vs Lloyd, and a picture when Commons is down** (28 Dec 2026): the 1860 Rolls Brut y Tywysogion often files events a year early (1136 for 1137, 1150 for 1151, 1207 for 1208); follow Lloyd/Cadw and check by a datable event in the same entry. When the Commons search API returns nothing (blocked all night), use a fitting picture already in `src/photo_files.json` (grep its keys by place name) and copy the credit from the src file that already uses it.
- **Short site-name titles are not weak (27 Dec 2026).** `src/seo.py` `tidy_title` adds " · History of Wales" and drops it only past 60 characters, so a short sharp title keeps the ending by design. When auditing titles, count only bare names as weak; a list of visited pages with real gaps is in `/mnt/project-files/searched-pages/visited-gaps.txt`.
- **Woven page lost old sources** (27 Dec): a grown page must carry every fact of its old `five_*.py` `ADD["place:<id>"]` top-up (grep `src/five_*.py` first), or keep-info stops the build ("source f26c-… gone"); weave those lines in EN+CY (Clynnog, PR to follow), never allow-list them
- **Fan sites can be Wikipedia copies** (27 Dec): a checker found historicaltenors.net word for word from Wikipedia; facts resting only on such a page are dropped. Check an enthusiast site against Wikipedia's text before citing it.
- **Resume a short writer instead of a new one** (27 Dec): when a writer stops under its word targets, SendMessage the same agent with the gaps and the sources it already listed; it tops up in ~20 minutes without re-reading everything.
- **Old chronicles and Welsh Journals, word for word** (27 Dec 2026): the Cymraeg of Brut y Tywysogion in Peniarth 20 is typed out page by page at `rhyddiaithganoloesol.caerdydd.ac.uk/en/ms-page.php?ms=Pen20&page=292` (curl works). Welsh Journals blocks the cloud: in the PC browser fetch `/search?query=…` and read the snippets, then `iiif.llyfrgell.cymru/manifests/2.0/<issue>/manifest.json` for the page picture.
- **Home page Google summary** (Ifan, 27 Dec 2026): every word on the EN and CY home pages sits inside a `data-nosnippet` block (only on div/span/section, which Google honours), so Google can only show the meta description. `src/home_snippet_rule.py` stops the build on any loose text; run `python3 src/home_snippet_rule.py <folder>` on a saved copy to list it.
- **Camelot in the old books** (27 Dec 2026): Caxton’s 1485 preface to Malory (Gutenberg 1251) puts “the town of Camelot” in Wales, so never write that it was never found. The old French poems in English are free to quote: Comfort’s Chrétien (Gutenberg 831), Mason’s Wace (10472) and Marie de France (11417). Long-read `era` ids have no "princes": 1100–1485 is `medieval` or `glyndwr`. A full build can pass 10 minutes: run it in the background.
- **27 Dec** (full text archive lines 3985–3998): true facts that read as negative go to Ifan first; Cymraeg "3.5 metr wrth 3.5 metr", never "3.5 metr sgwâr" for a square; a namesake needs `STORY` (`src/mentions.py`) and `_NOT_THIS_PERSON` (`build.py`); place names with "Welsh" go in `KEEP_TITLES`; never pad a page that blocked sources leave short.
- **27 Dec, pictures:** a sport page's photos2.py lead picture shows twice already, so never put it in FIGS too; a `c:` file with a row in `src/pictures.py` shows that row's caption, so pick another picture or give it its own row; checkers drop an in-text copy of the page photo.
- **27 Dec, helpers:** 2 pages per writer with the full time ("use the time"), checker beside the next writer; monument writers get `/mnt/project-files/monuments/writer-brief.md` unchanged plus the night's pages; resume a stopped batch from the worktree's untracked `src/woven_<batch>.py` with a RESUME NOTE. Substack ideas: `/sitemap.xml` and `/api/v1/posts/<slug>`.

The full wording of everything below: archive from line 3938 to its end ("New skills section as of 26 December 2026"), and older sections through `notes/skills-index.md`.


- **Fetch pictures before the build** (26 Dec 2026): list Commons file names one a line in `tools/photos_wanted.txt` (not in git) and run `python3 tools/fetch_photos.py` against the last `_site`, so the first build passes; on a 429 wait 2 minutes and retry one file. If a build stops only at the last step (shared names), check with `cd src && python3 -c "import shared_names as S; S.check('../_site')"`, but rebuild before merging: `keep_save()` runs after it.

**Standing: Five savings (Ifan, 8 Dec 2026).** The SAVING line, pasted into every scheduled task prompt and every send_later a run books for itself: "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Builds stay in the cloud, one per job.

- **Briefs that grow every night** (26 Dec): the monuments writer brief had reached 27 KB because each batch copied the last one and added its lessons. Keep one standing brief, fold a new lesson into its rule, and put the night's own pages in the helper's task.
- **What's New:** a title starting with a number word needs a page list in `GROUPS`/`WOVEN_BATCHES` (`src/audit_checks.py`), so start with another word; future lines wait (`WAITING`).
- **Woven pages:** a woven page shows only its woven text, so weave top-ups in (`src/five.py woven …`, `src/woven_topups.tsv`; test with `five`). Find the key first, both quote styles: `grep -lE "[\"']place:<id>[\"']" src/woven_*.py`; it can differ from the address (`KEEP_SLUG`). Places from `src/factplaces.py` can't be woven yet (Orme text waits in `src/woven_n26h.py`). Shared saint pages (`woven_v15c/v18c/v23j.py`): compare `person_long.LONG[id]` with `five.WOVEN["person:"+id]` for missing paragraphs.
- **Writers beside a build:** `git worktree add --detach /home/user/hw-write origin/main`, or a staging folder with `PYTHONPATH=…:src`; never main `src/`; name the path in the checker's prompt too. Build peak ~9.4 GB: no heavy helper jobs alongside (silent OOM, `dmesg | tail`).
- **Merge conflicts:** `src/added.json` is nested: join section by section (never `{**a, **b}`), `indent=1`; `photo_files.json` union, `indent=0`, `sort_keys`; `short_reads_known.txt` and `page_keep.tsv` take main's.
- **Wiring:** new `import people2X` pairs go straight after the latest one; cite keys only small letters, figures, hyphens; `tools/page_lines.py <kind> <id>` for mixed-kind grows; `-> page.html | Title` makes a button, each with its own label (`src/link_labels.py`); battle, person and rulers' extras: FIGS dicts in `src/person_long.py`, `STAY_PRINCES` in `src/ages12.py`; discovery long reads `src/lrkit.py`.
- **In Brief/FAQ:** files load in name order and the OLDER one wins (`setdefault`): remove a page's old box when regrowing. Places need `src/place_country.tsv`. A searched question goes first in the FAQ.
- **Town grows:** claim the slug in `/mnt/project-files/every-town/done.txt` before writing.
- **Names and links:** wrong namesake links are stopped in `src/mentions.py` (`STORY`/`PARA`/`ALSO`/`NOT_AFTER`); shared names confirmed in `src/shared_names_ok.txt` (`<page> <address> x2`); `src/house_names.py`; `KEEP_BEFORE` in `src/placename_rule.py`; small Welsh words `NAME_SMALL` in `src/titlecase.py`.
- **Guards:** one source name = one source (`src/source_checks.py`); event addresses fixed (`src/event_addresses.tsv`); `VOLUMES` in `src/booklinks.py`; "source gone" can be the same URL under another key (reuse the old key); when a checker cuts the only sentence citing a key, cite it elsewhere. Old texts: a verse box Ifan approved himself is re-saved with `python3 tools/texts_guard.py owner-fig <page> <fig> "<reason + message id>"`; other guarded text, ask him. Tests: `tools/test_source_checks.py`, `tools/test_publish_checks.py`.
- **Text traps:** the audit "deaths" check trips on "<Name>, a fu farw yn N" in cite notes; "chieftain" in old translations prints "[lord]"; name rules can spoil set phrases, so read the built words; `short_reads.words()` misses poem boxes; never write that a text was "not printed" without its source.
- **Dates:** parish registers from 1 January to 24 March before 1752 are Old Style: write the next year. A birthday only Wikipedia prints: give the year, no On This Day line.
- **Pictures:** `src/page_pics.py` places one after the paragraph holding its phrase; a reused or `c:` picture needs its caption in `EXTRA` first; wide frames crop tall photos to the middle; look at the whole frame at full size for old adverts (crop, credit "(cropped)"). Wikimedia widths: 330, 500, 960….
- **Commons 429 from the cloud:** after the first 429 switch: the PC browser (imageinfo thumburl, canvas, toDataURL JPEG, 240,000-character pieces), Geograph `api-facetql.php`, or one file every 15 s. A `?width=` bigger than the original picture also answers 429 (“use thumbnail images in sizes listed”): ask for 500 when the original is 640 wide (28 Dec 2026).
- **Plan a Day Out closing dates:** `SHUT_DATES` in `src/visitplan.py`, one-off spells refreshed each autumn, then `python3 tools/visit_check.py`; day lengths `dayLen()`.
- **Titles and searches:** check the live title before acting on Bing's keyword file (it is cumulative); find weak titles by listing every built `<title>` and flagging templates. Search without a build: serve `_site`, `HCsearch.find('words')`.
- **Sources that open from the cloud:** Cadw full reports (`cadwpublic-api…/reports/sam/FullReport?lang=en&id=<n>`), legislation.gov.uk `…/enacted/data.xml`, archive.org `_djvu.txt` (the royal Calendars of Patent Rolls, `calendarofpatent01grea`–`03grea` for Edward I, and of Inquisitions Miscellaneous: squeeze double spaces, try every spelling of a name; Arch. Camb., Montgomeryshire Collections, Trefor Owen, Bartrum WCD), Welsh Fare recipes on People's Collection Wales, rhyddiaithganoloesol, croniclau.bangor.ac.uk, British History Online by WebFetch, ORCA through OpenAlex. Museum.wales and Coflein: the PC's built-in browser. Never get round a human check.
- **Screens:** hover colours only inside `@media (hover: hover)` (phones keep `:hover` stuck on); phone grids `minmax(0,1fr)`; titles `clamp()`; Escape with stacked windows checks `e.defaultPrevented`; language switch keeps the section (`alt_ids()`); Firefox smooth moves need no mask/clip and under 4,096 px; person page order `person_page` in `build.py`. Fault tests: `node tools/site_faults_test.js`. Long phone screenshots in 900-px strips.
- **Quiz and dates:** weekly quiz fix `src/quiz_weeks.json` + `python3 src/weeklyquiz.py keys`; event year or title fixes keep `src/daily_published.json`; monument page age from `src/ages12.py` place_era.
- **Cymraeg buttons in 3D (26–27 Dec):** the PC adds a model's own button when packing (`shared/cymraeg/add.mjs`, each model's `source/cymraeg.json`); `add_recon.py` then gives that button the site's words (`own_button`).
- **3D:** newest viewers set a stop's view in `o(G)` after the jump (`fix_stops` handles it, 4 changes = all); `add_recon.py --cy <id>` refreshes wrappers only; quick stop test: archive "Cwmhir swap". Lost landscapes from laser surveys and old maps: `/mnt/project-files/3d-reviews/epynt-1940/plan-25dec/how/`.
- **Links to battle pages** (27 Dec): use the page address (`battle-shrewsbury-1403.html`), not the `LONG[...]` key; before a build, look for each new link in the first column of `src/page_keep.tsv` (written `en/battles/shrewsbury-1403`), which saves a failed 25-minute build.
- Death-year audit (28 Dec): "Gwladys, daughter of Dafydd Gam, who died in 1454" stops the build (`src/audit_checks.py` reads the death as Dafydd Gam's); put the date beside the person it belongs to.
