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
- **1 Jan, castles b39:** Cadw's scheduled list names some mounds with other spellings (Twyn Tudor, Twyn y Cregen): search tools/data/sites_cadw.json loosely before saying a site is unscheduled. Arch. Camb. after about 1920 is not readable from the cloud (journals.library.wales has a Cloudflare challenge); a page that rests on one such report waits for the PC.

### Saint churches and windows from Cadw and the NLW (1 Jan 2027)
Cadw's listed-building FullReport pages and the National Library's stained-glass catalogue (images.saints.wales) both load with plain `curl` from the cloud, unlike Coflein (403): good sources for a saint's church and windows. A "When was X founded?" search is best answered by one plain opening line in the page's In Brief plus the same question first in its FAQ (daytime batch d01, PR for 1 Jan).

### Checking the forum for new posts (1 Jan 2027)
`curl -s https://historyofwales-quiz.historyofwales.workers.dev/forum/count` gives how many messages wait, are on the forum and were taken off, and when the newest came; no key needed. Words are read only on Ifan's checking page. After a `worker/` change, run the Action "Build and deploy to Cloudflare Pages" on `main` with worker_only ticked.
- 1 Jan 2027, English lengths: after the checks, `/mnt/project-files/ai-citing/daily-run/n26-partial/prompts-and-sources/feet-n01.py <files>` turns "N metres" (not heights) into feet on English text; never run it on athletics pages (jump and throw marks stay metric). The death-year audit stops on "Name (d. YYYY)" when a namesake has other dates: word it "Name, dated YYYY".
- 1 Jan 2027, priority-first claims: `grow-done.txt` keys come in three forms (`people/x`, `en/people/x`, `en/events/x.html`); strip `en/` and `.html` before matching or done pages look unclaimed. `FETCH_HEAD` is per worktree: move a worktree to new main with the sha, not FETCH_HEAD.
- **1 Jan, person pictures by phrase and by hook:** a sport person's picture the matcher misses gets an `AT[(id, Commons file)] = 'phrase'` line in `src/person_pics_sport.py`; a woven person's own FIGS need a hook inside `grow()` in `src/person_long.py` (before `person_pics_sport`). If a new In Brief/FAQ key is already in an older file, delete it from the new one (older loads first and wins).
- **1 Jan, Coflein lists:** Coflein opens only in the PC browser: search `/en/search?term=X&size=100&pg=N` (not `page`), rows from `a[href^="/en/sites/"] > div > div`; it answers 429 fast, so crawl about one page every 3 s with backoff. `/mnt/project-files/monuments/tools/coflein_list.py` turns rows into `coflein/candidates.tsv` (pins within 250 m dropped, doubtful ones flagged); also grep names, as district pages keep one pin. Check each grid reference against the parish named (the Love Stone is at St Twynnells, not by Amroth).
- **1 Jan, ordinary people of the Vale of Clwyd, 1282–1334** (archive.org full texts): `courtrollsoflord00ruth` (Ruthin court rolls 1294–96, people caught up in the war), `surveyofhonourof00denb` (Survey of Denbigh 1334: who lost land, trefgordd by trefgordd; Latin "mortuorum contra pacem"), `12028989bsb` (Patent Rolls 1292–1301). New battle: ROWS/VS/SEO in its own `src/battle_long_<id>.py`, joined in `ref_battles.py`, `battlepages.py` (`KEEP_SLUG`), `battle_long.py`.
- **1 Jan, pictures too small:** if `tools/fetch_photos.py` falls back to a 330-wide copy (Commons 429), delete its key lines in `src/photo_files.json` and its two `.webp` files, wait a minute, and run a temp copy with `for w in ("", "500")` to get the original or 500 wide. Heneb (heneb.org.uk/archive/cpat/...) holds CPAT's old Hiraethog pages and opens from the cloud.
- **1 Jan, Cadw ids when British Listed Buildings 403s:** the DataMapWales WFS finds them (`inspire-wg:Cadw_SAM` by `SAMNumber`, `inspire-wg:Cadw_ListedBuildings` by `Name`); then the Cadw report API. New abbey/priory files load only if named in `CATHEDRALS` in `src/place_long.py`.
- **1 Jan, castles b37–b38:** assemble fragments by renaming each `PLACE =`/`PHOTO =` to `_PLACE_n`/`_PHOTO_n`, then `PLACES = [...]`, `PHOTOS = {**...}`; a later file may cite keys from an earlier bNN file (cites are global). When Cadw and Lloyd place one event at two mounds (Faerdre/Rhodwydd 1149), tell the site's story and state Cadw's record in one calm line, never as a debate. Samuel Lewis puts Monmouthshire places in his England dictionary.
- **Two writers in one worktree** (1 Jan 2027): on a night with 5 book pages, give each writer its own file names and In Brief/FAQ suffix (`_bki01`, `_bki01b`) and tell each which files are the other's; one build covers both. Start each checker as soon as its writer reports.
- **Laws of Hywel and medieval Welsh medicine sources** (1 Jan 2027): archive.org `ancientlawsinsti0001vari` is Aneurin Owen's 1841 Ancient Laws (all three codes, the page numbers Pughe cites); Diana Luft, Medieval Welsh Medical Texts (2020) is open access at iiif.wellcomecollection.org/file/b32277842_0001.pdf. Check OCR Welsh against the scan page images.
- **31 Dec, build** (full text archive lines 4084–4088): a place whose text lives only in `src/factplaces.py` can now be woven (`place_long.WOVEN_WHOLE`, keeping every old fact and cite); several event pages share one woven file through `FIGS_BY_PAGE` and a loop in `src/event_long.py`; monuments hub groups in `src/monumentshub.py`; a picture used only by `src/thennow.py` is not in `src/photo_files.json`, so check there first.
- **31 Dec, searched-not-clicked pages:** rework, not growth: answer in the first lines, a quick-facts table with an "as of" date, FAQs worded as the searches, one new title in `src/seo_gsc.py`, then leave it to measure. Sources: Gwydir Family, Evans's Wales and the Wars of the Roses, Powys Fadog and snooker.org's Score Centre; web.archive.org and Springer need the PC browser.
- **29–30 Dec, flow** (full text archive lines 4061–4072): pages read like a book (EDITORIAL.md): paragraphs of 70+ words (aim 120–220), sections of 150+, quotes woven in; `src/flow.py` stops a new or grown page in scraps (old ones in `src/flow_todo.tsv`); regroup thin sections with `python3 src/joined.py event "<key>"` and a `JOIN`/`MOVE`/`FIX` plan (big batches: one `src/joined_b*.py` file a writer, `QUOTE` puts set-apart quotes inside their paragraph); if only `page_keep_ok.txt` lines were missing, add them and run `python3 src/keep_info.py _site --save`, no new build; give each parallel writer its own cite-key prefix.
- 28–30 Dec short forms (build, audits, names, sources): archive lines 4076–4080 and 4092–4095.

The full wording of everything below: archive from line 3938 to its end ("New skills section as of 26 December 2026"), and older sections through `notes/skills-index.md`.


- **1 Jan, pictures in the text:** "File.jpg" can be a photo of an information board: open every picture on a contact sheet before use (the Dolforwyn "22.jpg" was one). When Commons search is "too busy", WebFetch the `Category:` page for file names, then one `titles=` call for the details.
- **30 Dec, pictures in the text:** one Commons API call with `titles=File:A|File:B…` (up to 50) gives size, maker and licence when searches answer 429 (archive lines 4061–4072).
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
