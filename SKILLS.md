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
- **Camelot in the old books** (27 Dec 2026): Caxton’s 1485 preface to Malory (Gutenberg 1251) puts “the town of Camelot” in Wales, so never write that it was never found. The old French poems in English are free to quote: Comfort’s Chrétien (Gutenberg 831), Mason’s Wace (10472) and Marie de France (11417). Long-read `era` ids have no "princes": 1100–1485 is `medieval` or `glyndwr`. A full build can pass 10 minutes: run it in the background.
- **Checkers catch a wrong cite as well as a wrong fact** (27 Dec): a quote or claim cited to a source that doesn't hold it gets the right cite (e.g. the Rhuddlan quote to Cadw), and a page photo reused as an in-text picture is dropped, so no FIGS hook is needed.
- **Page ideas from a Substack** (27 Dec 2026): `<site>/sitemap.xml` lists every post; `<site>/api/v1/posts/<slug>` gives each one's date, `audience` (paid or free) and full text, no sign-in. The `archive` address now refuses `offset`. Rank by Welsh names, then check each idea against the live sitemaps and `src/`. Leads only, never a source.
- **True facts that read as negative go to Ifan first** (27 Dec 2026): e.g. DWB's four enslaved people in Goronwy Owen's estate; Ifan said add it, one plain sourced line EN+CY, no comment.
- **"3.5 m square" in Cymraeg** (27 Dec 2026, audit J09): write "3.5 metr wrth 3.5 metr"; "3.5 metr sgwâr" means an area of 3.5 square metres. About 190 fixed across the site; before "y gwaelod" use "yn", not a third "wrth".
- **A namesake in a long read** (27 Dec 2026): `STORY` in `src/mentions.py` stops the link in the text, but the Read next person card needs its own line in `_NOT_THIS_PERSON` (`build.py`).
- **Writers stop early when told a time limit** (27 Dec 2026): a writer told "finish in 45 minutes, fewer pages fully" finished 1 of 4; give 2 pages a writer with the full time and say "use the time", and run its checker beside the next writer (2 helpers).
- **Sport page lead picture used once** (27 Dec 2026): the photos2.py picture shows as the top picture AND in the picture block below it, so never also put the same file in the story FIGS (it showed three times on Charvis/Thomas); pick a different file for the story.
- **A place name with "Welsh" in it** (Welshman’s Gully, New Zealand) is changed to "Cymro’s" by the Cymraeg rule: add it to `KEEP_TITLES` in `src/cymraeg_rule.py`.
- **Long-read top picture caption (27 Dec 2026):** a `c:` file that already has a row in `src/pictures.py` shows THAT row's caption as the page's top picture, not the page's own FIGS caption (the Fuller VC page showed a Cwmbrwyn caption). Pick a picture with a neutral caption (e.g. `q:laugharne-castle`) or a file not in pictures.py. A new Commons file stops the build ("picture loads from Wikimedia") until `python3 tools/fetch_photos.py` keeps a copy; commit `src/photo_files.json` and the two webp files.
- **Pages a writer can't fill to 10 minutes** (27 Dec 2026): when blocked sources (NYT, Met archive, museum.wales) leave a page short, merge it at its true length and say so; never pad. maryjones.us now bot-checks scripts: read Guest's Mabinogion in Project Gutenberg 5160 instead; Bartrum's WCD full text loads from the archive.org djvu.txt address.
- **Monument helpers use the standing brief** (27 Dec 2026): give writers `/mnt/project-files/monuments/writer-brief.md` as it is and put the night's pages, file numbers, ids and area names in each helper's task; fold any new lesson into that brief's rules (no numbered briefs).

The full wording of everything below: archive from line 3938 to its end ("New skills section as of 26 December 2026"), and older sections through `notes/skills-index.md`.

- **Finishing a stopped growth batch (27 Dec 2026):** a writer's untracked `src/woven_<batch>.py` survives `git checkout --detach origin/main` in its worktree, so move the worktree to the newest main, then give a new writer the old prompt plus a RESUME NOTE: check the file against the saved page_lines JSON (2,350+ words, old cites and lines kept), fix only what fails, then write the In Brief, FAQ, What's New and sources files. Yesterday's file was 40 to 540 words short on every page, so always recount.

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
- **Commons 429 from the cloud:** after the first 429 switch: the PC browser (imageinfo thumburl, canvas, toDataURL JPEG, 240,000-character pieces), Geograph `api-facetql.php`, or one file every 15 s.
- **Plan a Day Out closing dates:** `SHUT_DATES` in `src/visitplan.py`, one-off spells refreshed each autumn, then `python3 tools/visit_check.py`; day lengths `dayLen()`.
- **Titles and searches:** check the live title before acting on Bing's keyword file (it is cumulative); find weak titles by listing every built `<title>` and flagging templates. Search without a build: serve `_site`, `HCsearch.find('words')`.
- **Sources that open from the cloud:** Cadw full reports (`cadwpublic-api…/reports/sam/FullReport?lang=en&id=<n>`), legislation.gov.uk `…/enacted/data.xml`, archive.org `_djvu.txt` (the royal Calendars of Patent Rolls, `calendarofpatent01grea`–`03grea` for Edward I, and of Inquisitions Miscellaneous: squeeze double spaces, try every spelling of a name; Arch. Camb., Montgomeryshire Collections, Trefor Owen, Bartrum WCD), Welsh Fare recipes on People's Collection Wales, rhyddiaithganoloesol, croniclau.bangor.ac.uk, British History Online by WebFetch, ORCA through OpenAlex. Museum.wales and Coflein: the PC's built-in browser. Never get round a human check.
- **Screens:** hover colours only inside `@media (hover: hover)` (phones keep `:hover` stuck on); phone grids `minmax(0,1fr)`; titles `clamp()`; Escape with stacked windows checks `e.defaultPrevented`; language switch keeps the section (`alt_ids()`); Firefox smooth moves need no mask/clip and under 4,096 px; person page order `person_page` in `build.py`. Fault tests: `node tools/site_faults_test.js`. Long phone screenshots in 900-px strips.
- **Quiz and dates:** weekly quiz fix `src/quiz_weeks.json` + `python3 src/weeklyquiz.py keys`; event year or title fixes keep `src/daily_published.json`; monument page age from `src/ages12.py` place_era.
- **Cymraeg button on the PC models** (26 Dec, noted from that thread's report): in `D:\Interactive 3D Reconstructions`, `shared/cymraeg/add.mjs` adds the button as a model is packed; its wording is each model's `source/cymraeg.json`, built from `tools/recon_cy/<id>.json` plus the newer captions. A Welsh slip is mended in both files, then `python3 tools/add_recon.py --cy <id>` here.
- **A model with its own Cymraeg button** (Cwmhir, 27 Dec): `add_recon.py` sees the button and gives it the site's words (`own_button`) instead of the site's one-way switch; it opens in the language of the page it came from. Put the model's new help lines, `canvas` words and no `html` part in `tools/recon_cy/<id>.json`. A window or wall is moved in the finished model with a small script that shifts only its points (`source/aisle-window.mjs` in the Cwmhir folder).
- **3D:** newest viewers set a stop's view in `o(G)` after the jump (`fix_stops` handles it, 4 changes = all); `add_recon.py --cy <id>` refreshes wrappers only; quick stop test: archive "Cwmhir swap". Lost landscapes from laser surveys and old maps: `/mnt/project-files/3d-reviews/epynt-1940/plan-25dec/how/`.
