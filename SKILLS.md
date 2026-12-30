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
- **Two people with one name** (30 Dec 2026): give the second a slug like `gruffudd-llwyd-poet`, a title with "(poet)" / "(bardd)", one plain line saying who he is not, and confirm new links in `src/shared_names_ok.txt`.
- **Hanmer and Sycharth sources** (30 Dec 2026): Lord Hanmer's Memorial of the Parish and Family of Hanmer (1877, `amemorialparish00hanmgoog`) and Gweithiau Iolo Goch (Ashton, 1896, `gweithiauiologoc00iolouoft`) are full text on archive.org. Wikimedia Commons refuses the cloud with "too many requests": reuse photos already credited on the site.
- **30 Dec, joining thin sections:** `python3 src/joined.py event "<key>"` lists a page's sections by number; a plan in `src/joined.py` (`JOIN`, `MOVE`, `FIX`) regroups them under fewer headings, English and Cymraeg at once, with no text rewritten; the build stops if a section is missed.
- **30 Dec, shared names:** the shared-names stop is the last check before `keep_save()`, so a stop there means a full rebuild; when a new page links a shared name (e.g. `/en/people/caratacus`), add both the `en/places/...` and `cy/lleoedd/...` lines to `src/shared_names_ok.txt` before the first build (the check may flag only one language).
- **Event pages take woven pictures through a hook in src/event_long.py** (30 Dec): five.weave carries no figs for events either; after the `_five.weave` line add `LONG["<Event title>"]["figs"] = dict(... **_wvXX.FIGS)`, as battle_long.py and person_long.py do. tertullian.org shows a check page; the same ANF translations load from ccel.org.
- **Correcting a shared wrong fact** (30 Dec 2026, dams): when a checker finds a source wrong (e.g. Port Talbot Blast Furnace 4 "late 1950s"; Tata says completed January 1954), `grep -rn` the phrase in `src/` and fix every page and cite note in the same PR, adding the better cite key.
- **Pounds rule reads docstrings too** (30 Dec 2026): `src/pounds_rule.py` stops on any `$` sum or "N dollars to the pound" anywhere in a src file, a module docstring included; write sums as "about £10 (fifty dollars)". Test before building with `python3 -c "import sys;sys.path.insert(0,'src');import pounds_rule;print(pounds_rule.find('.'))"`.
- **New long reads and src/flow.py** (30 Dec 2026): write paragraphs of 70+ words and sections of 150+ words, no set-apart quotes; the build line "Pages that read broken up … 0 of them new" confirms a new page passes.
- **29 Dec, flow** (full text archive lines 4036–4048): pages read like a book: paragraphs of 120–220 words, quotes woven in, one cite at each paragraph end; `src/flow.py` joins short paragraphs and stops a new or grown page still in scraps (old ones listed in `src/flow_todo.tsv`).
- **"Read like a book" for castle pages, and unique cite keys across writers** (30 Dec 2026): tell each writer to read EDITORIAL.md "Pages read like a book" (full joined-up paragraphs, few pull quotes; the build stops on broken-up new pages from 31 Dec). When writers draft fragments in parallel, check for duplicate keys before assembling: `grep -o '_s("cbNN-[a-z0-9-]*"' file | sort | uniq -d` (two writers both made `cb36-cadw-tomen`; a duplicate silently overwrites the first source).
- **29 Dec, build:** a name told inside another page gets a search entry in `search_index()` (`build.py`); a hacked website is cited by name with `url=None` or switched off in `OFF_SITES` (`src/linkfix.py`); before a sport cite prefix, `grep -rl '"sp-<prefix>-' src/`; shared `ENTRY` texts (`src/visit.py`) and picture captions (`CAPTION`, `src/pictures.py`) need their own key; Edmund Mortimer namesakes via `wrong_mortimer()`.
- **28–29 Dec, audits and names:** `python3 tools/audit_apply.py REPORT.txt <id>` (dry run, then `--write`); Cymraeg names kept on English pages by `KEEP_BEFORE`/`KEEP_AFTER` (`src/placename_rule.py`); "Read next" skips long reads already under "The full story".
- **29 Dec, editing notes:** an audit's "[Delete this paragraph.]" is an instruction, never new words; `src/leftover_rule.py` stops the build on one.
- **29 Dec, namesakes:** names link by themselves, so after a new town or place page check who else has the name; fix in `STORY` in `src/mentions.py`.
- **29 Dec, sources:** wst.tv text sits in the HTML (curl), CueTracker via WebFetch, snooker.org scores by season; BBC Wales Music and Classic FM open with curl; WRU community pages via wp-json; Bartrum's Welsh Classical Dictionary and Glyndŵr's war sources (Wylie, Devon, Ellis, Dugdale) in full on archive.org.
- 27–28 Dec short forms (rules, pictures, helpers, tools, sources, writers): archive lines 4052–4057.

The full wording of everything below: archive from line 3938 to its end ("New skills section as of 26 December 2026"), and older sections through `notes/skills-index.md`.


- **30 Dec, pictures in the text:** one Commons API call with `titles=File:A|File:B…` (up to 50) gives size, maker, licence and date and works when searches answer 429 or "too busy"; then `generator=categorymembers`. A 330-wide fetched copy: remove its line from `src/photo_files.json` and fetch again. Test `AT` phrases on `person_long.LONG` after `grow()`, not before.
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
- **Commons 429 from the cloud:** switch to the PC browser, Geograph or one file every 15 s (archive lines 4002–4026).
- **Plan a Day Out closing dates:** `SHUT_DATES` in `src/visitplan.py`, one-off spells refreshed each autumn, then `python3 tools/visit_check.py`; day lengths `dayLen()`.
- **Titles and searches:** check the live title before acting on Bing's keyword file (it is cumulative); find weak titles by listing every built `<title>` and flagging templates. Search without a build: serve `_site`, `HCsearch.find('words')`.
- **Sources that open from the cloud:** Cadw full reports (`cadwpublic-api…/reports/sam/FullReport?lang=en&id=<n>`), legislation.gov.uk `…/enacted/data.xml`, archive.org `_djvu.txt` (the royal Calendars of Patent Rolls, `calendarofpatent01grea`–`03grea` for Edward I, and of Inquisitions Miscellaneous: squeeze double spaces, try every spelling of a name; Arch. Camb., Montgomeryshire Collections, Trefor Owen, Bartrum WCD), Welsh Fare recipes on People's Collection Wales, rhyddiaithganoloesol, croniclau.bangor.ac.uk, British History Online by WebFetch, ORCA through OpenAlex. Museum.wales and Coflein: the PC's built-in browser. Never get round a human check.
- **Screens:** hover colours only inside `@media (hover: hover)` (phones keep `:hover` stuck on); phone grids `minmax(0,1fr)`; titles `clamp()`; Escape with stacked windows checks `e.defaultPrevented`; language switch keeps the section (`alt_ids()`); Firefox smooth moves need no mask/clip and under 4,096 px; person page order `person_page` in `build.py`. Fault tests: `node tools/site_faults_test.js`. Long phone screenshots in 900-px strips.
- **Quiz and dates:** weekly quiz fix `src/quiz_weeks.json` + `python3 src/weeklyquiz.py keys`; event year or title fixes keep `src/daily_published.json`; monument page age from `src/ages12.py` place_era.
- **Cymraeg buttons in 3D (26–27 Dec):** the PC adds a model's own button when packing (`shared/cymraeg/add.mjs`, each model's `source/cymraeg.json`); `add_recon.py` then gives that button the site's words (`own_button`).
- **3D:** newest viewers set a stop's view in `o(G)` after the jump (`fix_stops` handles it, 4 changes = all); `add_recon.py --cy <id>` refreshes wrappers only; quick stop test: archive "Cwmhir swap". Lost landscapes from laser surveys and old maps: `/mnt/project-files/3d-reviews/epynt-1940/plan-25dec/how/`.
- **Links to battle pages and death years (27–28 Dec):** use the page address, not the `LONG[...]` key, and check `src/page_keep.tsv`; a death date goes beside its own person (archive lines 4002–4026).
