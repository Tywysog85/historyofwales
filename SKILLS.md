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
- **Fixing an outside audit's shared items (16 Dec 2026):** Cymraeg page labels ("At a Glance", "Public domain", reading-list edition notes, picture `data-alt-cy`) are put into Cymraeg at the end of the build by `src/cy_labels_rule.py`; a place that is not a town gets `V("local"|"dcww", …, "check")` in `src/visit.py`, never "town"/"open"; seasonal closures go in `HOURS` (winter `(opens, 0, 0)`), `WINTER_SHUT` or `WEEK_SHUT` in `src/visitplan.py`, `STATUS` only for a real long closure.
- **Wrong auto-links (16 Dec 2026):** `src/mentions.py` now skips a shared name when the year nearest it in its own sentence is outside that person's life, or when it is followed by a bardic name or "of <place>" not on that person's page; towns with namesakes (Bethesda, Clydach, Llanelli) need a context word in `GENERIC`. A battle at a spot with no place page goes in `SITE` in `src/battlepages.py`. A renamed long-read heading keeps its old anchor via `KEEP_HEAD_IDS` in `build.py`. Put a Welsh title in ‘…’ quotes to keep `cymraeg_rule.py` from adding "(Welsh)" inside it.
- **Home page description: three places to change** (16 Dec 2026): the English text is in `build.py` (`head_tags(...)` for index.html) and must match `HEAD_AS_WRITTEN` in `src/cymraeg_rule.py` word for word; the Cymraeg text is in `src/welshpages.py` (`name == "index.html"`). Check a page-count claim with `cat _site/sitemap-*.xml | grep -c "<loc>"` (8,034 on 16 Dec).
- **Live check: compare where links lead, not how they are written** (16 Dec 2026): `tools/live_check.py` `today_pictures()` now resolves the picture and its download link against `<base href="/">` before matching, so `/share/x.jpg` and `share/x.jpg` count as the same file (a false "missing daily picture" alert on 16 Dec).
- **New Commons pictures without the PC (16 Dec 2026):** list the files in `tools/photos_wanted.txt` and run `PHOTO_PAUSE=2 python3 tools/fetch_photos.py` before any build: it works from the cloud even when the Commons API gives 429. A 330 px result is a rate-limit copy: drop it from `photo_files.json`, delete its two webp files, wait 20 s, fetch again.
- **Senedd and legislation sources from the cloud (16 Dec 2026):** business.senedd.wales, record.senedd.wales and futuregenerations.wales give 403; research.senedd.wales, gov.wales, llyw.cymru, api.parliament.uk (historic Hansard) and bills-api.parliament.uk work; when legislation.gov.uk refuses curl, the WebFetch tool still reads it.
- **Remedies pages (16 Dec):** hub `src/remedieshub.py` (CURES, newest first), pages `src/lr_rem_<id>.py`. Myddfai § numbers: use the 1861 print (archive.org `physiciansofmydd00llan_djvu.txt`), not the Library JSON, which drifts. `src/cymraeg_rule.py` turns "in the Welsh of…" into "the Cymry": write "in Cymraeg". A full build takes ~13 min: run it in the background.
- **Nightly pace file (16 Dec 2026):** before any night run, read `/mnt/project-files/pacing/nightly-pace.md` (Ifan 15 Dec): it sets pages a night and which nights (castles 3, Mon/Wed/Fri) and overrides the numbers in older task prompts.
- **In-text pictures in long reads** (16 Dec 2026): a `!! <name>` line must name a gallery key (`src/gallery_photos.py` GALLERY), not a `c:` Commons file, or the build stops with "unknown gallery picture". Cadw listing reports fetch from the cloud at `https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=<n>` (Coflein gives 403).
- **Guto’r Glyn pages check (16 Dec 2026):** `src/welshtexts_pp.py` `_check_guto()` stops the build if the three Guto pages lose a whole poem, a Welsh/English line pair, the permission note (GG-2026-12-10) or bring back the old "short quotes only" wording. `_poem(..., full=False, author=...)` for poems only quoted (20, 126 by Gutun Owain).
- **Every currency into pounds** (16 Dec 2026): `src/pounds_rule.py` now catches written currencies, codes and symbols (EN and CY) unless in brackets right after a £ figure; rates: Bank of England CSV (`_iadb-fromshowcolumns.asp?csv.x=yes&SeriesCodes=XUDLNKS…`, XUALERS for euros), FRED `fredgraph.csv?id=AEXCAUS` for Canadian dollars, Maddison `mpd2020.xlsx` from rug.nl.
Added 15 Dec (full text archive lines 3601–3625):
- Money: dollars into pounds at MeasuringWorth's yearly rate (`src/proper_money.py`, build rule `src/pounds_rule.py`).
- Pictures: paths written from the site top (`routes.root_paths()`); pictures placed beside their paragraph (`person_pics_sport.place()`, nightly `src/person_pics_n<NN>.py`); new Commons pictures need build, `tools/fetch_photos.py`, build again; Commons rate-limit gives 330 px copies (delete from `photo_files.json`, re-run); `Special:FilePath` works from the cloud again.
- `_redirects`: exact rules before any `*`/`:name` rule (Cloudflare skips dynamic rules past 100). Live check honours `<base href="/">`.
- Night runs slowed by changing schedules (day groups 1,3,5 / 2,4,6), not prompts. Weekly audit master prompt in `/mnt/project-files/audit-prompt/`; 3D reviews in `/mnt/project-files/3d-reviews/<place>-<date>/`.
- Page sets: sport pages one file set per person (`people2sp_<key>.py` etc.); town photos `src/townfigs_<batch>.py`; laws hub `src/lawshub.py`; remedies hub `src/remedieshub.py` + `src/lr_rem_<id>.py`; singers `src/singers_a/_b/_c.py`; castle loaders import b01–b40 (raise all six files together).
- Notes tidy: memory MEMORY.md keeps pointers only, full wording in topic files (`usage-pacing`, `plan-streams`, `plan-streams-2`, `standing-rules-detail`); finished shared-folder job folders move whole to `/mnt/project-files/archive/` (check the repo for the job's files first, e.g. `ls src | grep <name>`).
- Names: a person name inside a longer name goes in `LONGER` in `src/shared_names.py`. Menu headings are `NAV_GROUPS`, never `NAV_BIG`.
- Sources: Coflein, library.wales, ancientmonuments.uk blocked (403) from the cloud; Skene's Four Ancient Books text from archive.org djvu.txt.
- 3D (Dolbadarn swap, 15 Dec evening): `tools/recon_test_copy.py` now falls back to the nearest `function x(y){` before the camera move when the stop function has no `let{p:`; set `mb=` in `src/recon3d.py` from add_recon's total; Gatehouse, Coflein, Cadw API block the cloud, but castlewales.com and Geograph photos (api.geograph.org.uk oembed) work for checking a ruin's layout.

- **Redirect space (16 Dec):** the build reads the whole final `_site/_redirects` (`routes.read_redirects()`), prints "CLOUDFLARE REDIRECT CAPACITY", warns at 80/90/96 pattern and 1,600/1,800/1,900 exact rules, stops on duplicates, bad lines or over the limits. Count without a build: stage `D:\Website\historyofwales.cymru\_site\_redirects` from the PC. Old addresses of deleted files: `gh api repos/.../contents/<path>?ref=<parent sha> -H "Accept: application/vnd.github.raw"` (repo is shallow). `wrangler pages dev`: exact rules don't match a trailing slash (`*` does); the 404 page now drops it. Moving rules to Cloudflare Redirect Rules: `/mnt/project-files/redirects/cloudflare-steps.md`. Every build also writes `.cache/cf_limits.txt` (files, `_cards`, largest file, redirects); the Monday 1:53 AM scheduled task reads it from the PC copy and logs to `/mnt/project-files/redirects/limits-log.md`.

- **Photos on their own site (16 Dec):** the PC publish runs `tools/split_photos.py` after the build: `_site/photos` → `_photos/photos`, every photo address → `https://historyofwales-photos.pages.dev/photos/…`, `/photos/*` 301s there; uploaded to project `historyofwales-photos` first (a failed upload stops the publish). Cloud builds keep photos in `_site`. Test locally: `PHOTOS_URL=http://127.0.0.1:8797 python3 tools/split_photos.py <copy> <out>` + `python3 -m http.server 8797 --directory <out>`; wrangler drops an `http://` redirect target as invalid (https only). Update the PC's `_work\publish\publish.ps1` from `tools/pc_publish.ps1` with the folder tools.

- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
Short forms; full wording in the archive (see the pointer at the end).
- **Title keys (16 Dec):** Mabinogion pages are keyed `mabinogi-<id>.html` in seo_gsc T dicts (not mabinogion-); check a new key against an existing use (`grep -o '"[a-z]*-<id>.html"' src/*.py`) before the build.

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
