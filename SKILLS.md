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
- Max 20,000 files a deploy (11,416 on 16 Dec 2026); share pictures and photos (`historyofwales-photos`, see New skills) have their own projects ("Staying under 20,000 files").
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
- **Moving things in Firefox (22 Dec 2026):** Firefox glides a transform animation on its own only if (1) no box around it has a `mask-image` or `clip-path`, and (2) the moving element is under 4,096 screen pixels wide (count the display's 150% scaling). Otherwise it runs on the page's thread and freezes whenever a script is busy (the home words froze as the dragon started). So fade edges with strips of the background colour, and move several smaller pieces on one clock (`.mq-g` in `src/app.js`). Rules: `ShouldPrerenderTransformedContent` in Firefox's `nsDisplayList.cpp`. To check, block the page for 500 ms with a busy loop and record the real screen; page-side positions look smooth even when it is not. Test with `serviceWorkers: "block"`.

- **Older In Brief/FAQ boxes win (22 Dec 2026):** inbrief_*.py and faq_*.py load in file-name order and keep the FIRST box for a page, so a regrown page's new box never shows while an older file (inbrief_top1, d211, d22a…) holds the key. Drop the old key with a small AST script (find the dict key, delete its lines from key to value end) and commit that file too.
- **Build killed with no error (22 Dec 2026):** `build.py` peaks near 13.5 GB of the container's 15 GB, so running helpers or a second heavy job at the same time gets it OOM-killed silently (log just stops; `dmesg | tail` shows `oom-kill`). Run the build alone; start helpers after. A What's New title that starts with a number word ("Six Bells: …") trips `COUNT_TITLE` in the audit check: reword it ("The Village of Six Bells: …").
- 3D viewer wrapper refresh (22 Dec 2026): `python3 tools/add_recon.py --cy <id>` rewrites only the tool-managed parts of a viewer (Welsh switch, `#hw-gate` Try again, `hw-inert`), never Ifan's model code; run it for every viewer when those parts change.
- One-sided links in two languages (22 Dec 2026): for an outside site with a Welsh address, write two anchors `class="l-en"`/`class="l-cy"` (pairs in `data.py ONLINE`, uCy); `welshpages.split()` keeps the right one. Same trick for an alt title (`span.l-en lang="cy"` + `span.l-cy lang="en"`).
- Library dictionary entries (22 Dec 2026): books in `library.DICTIONARIES` give each `## ` entry `id="e-<slug>"`; `entry_anchor()` points a page's Read button at its entry when the page's slug words appear together in one heading.
- Grid rows on phones: use `minmax(0,1fr)`, never bare `1fr`, beside a `nowrap` cell, or one long label widens the whole list (manuscripts, library contents; key_pages_test caught it).
- Language switch keeps the section (22 Dec 2026): `alt_ids()` in `src/welshpages.py` (run late in build.py, after ids are final; at split time they are not) pairs EN/CY heading ids in order and writes `window.HCalt`; the switch translates `#id` through it. `data-copy` links are rewritten like `href`. Menu red marks: `src/menuon.py` `BIG` keys must be hrefs in `NAV_BIG` (Places = explore-places.html); the page itself gets `aria-current=page`, its section `aria-current=true`.
- Writing new pages while a build runs (22 Dec 2026): helpers write into `/tmp/mon/bN/` (run checks with `PYTHONPATH=src`) and the files are copied into `src/` after the second check, so a 45-minute build never picks up half-written pages. Old sources for north Wales monuments: RCAHMW Merioneth Inventory 1921 (`inventoryofanci06roya`), Baynes, Megalithic Remains of Anglesey 1911 (`cu31924029933011`); Archaeologia Cambrensis scans on archive.org stop at 1905.
- **page_keep.tsv doubled rows (22 Dec 2026):** `merge=union` keeps both branches' rows for a page; `src/keep_info.py` now merges them (lower count per field) and rewrites the file with one row each after a passing build, so a leftover doubled row can't stop a publish (the 5 PM miss)
- Already-built In Brief/FAQ win (22 Dec 2026): `src/inbrief_*.py`/`faq_*.py` load in name order with `setdefault`, so an older file (e.g. `inbrief_d13s.py`) beats a new entry for the same page; when growing a page that already has them, check the old entry still agrees and fix it there, never add a second. What's New titles starting with a year ("1301: …") trip `audit_checks.news_lists` (needs a GROUPS list): start with the name instead.
- **New battle pages from a side file** (22 Dec 2026): rows in `src/battles_arthur_a.py` (ROWS, VS, SEO) join via three lines in `ref_battles.py`, `battlepages.py` and `battle_long.py` (`FILES.append`); pages land at `/en/battles/<slug>`, not `battle-<slug>.html`. `chieftain_rule` also scans comments and docstrings, so never write the word even in a writer's note.
- Audit fixes on English pages (22 Dec 2026): the build rewrites text (`placename_rule` turns Llanilltud Fawr into Llantwit Major, `cymraeg_rule` turns "the Welsh" into "the Cymry"), so grep `src/` for the source wording, not the live wording. Check a sourced date is possible (baronetcies began 1611, so Cadw's "baronet in 1608" for Vaynol can't stand).
- Reference-page filters (22 Dec 2026): `FILTER_JS` in `src/refpages.py` exposes `window.HCrefFilter()` and fires `hc-ref-filtered`; other scripts (battle "Against" buttons, Open all) hook in rather than filter on their own. Letter/topic/county links and map dots to hidden entries get `.ref-off`. People filters live in `?q=&era=&field=` (`peopleUrl()` in `app.js`).
- **Screenshots that come out blank (22 Dec 2026):** the home hero and scroll-reveal sections fade in, so a Playwright shot taken straight after `goto` or `scrollIntoView` looks blank or faded. Wait for `networkidle`, scroll to the part, `waitForTimeout(2500)`, then shoot; open every after picture and before/after pair at full size before sending or merging (CLAUDE.md rule). Some pages don't scroll with `window.scrollTo`; scroll the element itself or shoot the element.
- Welsh A–Y order and fold-on-phones (22 Dec 2026): `cy_sort_key()` / `cy_letters()` in `src/refpages.py` sort by the Welsh alphabet (Ch, Dd, Ll… as one letter, Y/Yr left off); a page can show two orders by wrapping each list in `<div class="l-en">` / `<div class="l-cy">` (welshpages.py drops the other). `window.HCfoldOnPhones(els, query)` in `site.js` folds Menu/footer groups on phones and reopens them when the phone turns sideways.
- **photo_files.json after fetch_photos (22 Dec 2026):** the file is not fully sorted, so re-sorting it rewrites hundreds of lines; instead load `git show HEAD:src/photo_files.json`, and append only the new keys before the closing `}` (diff then shows +5 lines per photo). Wikimedia 429s clear if you wait 60–90 s and run `tools/fetch_photos.py` again.
- **Leftover conflict lines (22 Dec 2026):** after `git merge main` into a branch, `git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)'` must print nothing; committed markers in `src/added.json` crashed `build.py` at `import added` and stopped the 11 AM publish (PR 1773)
- Wikimedia 429 from the cloud (22 Dec 2026): open the Commons file page in the PC built-in browser, `fetch()` the upload.wikimedia.org file there, return it as base64, then save the two webp sizes with `pid()` from `tools/fetch_photos.py`; rewrite `src/photo_files.json` as `json.dumps(sorted, indent=0)` with `\r\n` so the diff is only the new lines. Welsh Newspapers Online also opens only from the PC browser. One file per browser call (results over ~190 KB are cut off); for big files fetch a standard thumbnail (`/thumb/x/xy/Name/960px-Name`, or 500px; other widths give 400).
- Two people with one name (22 Dec 2026): give the new one an id like `steve-jones-runner`; stop wrong automatic links with a `NOT_IF` regex in `src/mentions.py`, and confirm the People list links in `src/shared_names_ok.txt`.
- Bartrum's Welsh Classical Dictionary in full (22 Dec 2026): the archive.org item `a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000` has a `_djvu.txt`; grep headwords in capitals (`^GWYAR`). Best source for story people of Arthur's circle; new circle pages go in `person_long_saints_<letter>.py` (auto-loaded) and `arthur_circle.GROUPS`.
- **Blocked sites with a browser header (22 Dec):** uskcivicsociety.org.uk refuses plain curl (ModSecurity) but loads with a full Chrome user-agent plus `Accept: text/html`.

- **Coflein blocked from the cloud (22 Dec 2026):** coflein.gov.uk answers 403 to cloud fetches, so writers must not rest new facts on a search summary of a Coflein record; checkers cut what they cannot read, and anything left on Coflein alone goes on the PC job queue to confirm. Cadw's `cadwpublic-api.azurewebsites.net/reports/.../FullReport?id=N` pages do load and carry most of the same detail.
- Cambridge repository (Apollo) PDFs: the cloud gets 503 on item pages, but `https://www.repository.cam.ac.uk/bitstreams/<uuid>/download` downloads with curl; find the uuid by opening the handle page in the PC's built-in browser and listing links with `/bitstreams/`. Lloyd vol. II p. 415 note: Ab Ithel's Brut dates from 1102 run three years behind (1102 = 1105).
- **Doubled rows in `src/page_keep.tsv`** (22 Dec 2026): it merges with `merge=union`, so two threads changing one page leave both rows and the last (often stale) one wins, stopping the build with a false "lost citations". Fix: for each doubled key keep the row that matches a page built from the merged branch (never a build from before the merge: that kept a stale row for Gwynog), then `python3 src/keep_info.py _site --save`; script in the titles-sweep PRs (#1792, #1798).
Added 21–22 Dec (full text archive lines 3759–3775):
- Pages: new battles from a side file (`src/battles_arthur_a.py`, `FILES.append` in three loaders; `chieftain_rule` scans comments too); two people with one name get ids like `steve-jones-runner` plus `NOT_IF` in `src/mentions.py`; Facebook pictures `src/place_pics_fb22.py` / `src/person_pics_fb22.py`.
- Audit fixes: grep `src/` for the source wording (the build rewrites place names and "the Welsh"); check a sourced date is possible. Reference filters: `FILTER_JS` / `window.HCrefFilter()` in `src/refpages.py`; Welsh A–Y order `cy_sort_key()`. Taken-over sites: `src/bad_domains.py` (build stops). Router check: `routes.check_shim()`.
- Git: after `git merge main`, `git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)'` must print nothing (markers in `src/added.json` stopped a publish). `src/photo_files.json`: append new keys only, never re-sort.
- Screenshots: wait for `networkidle`, scroll, `waitForTimeout(2500)` (the hero fades in). Word counts: `short_reads.words()`; `ls _site/en/*/ | grep <word>` before saying "no page".
- Sources: Coflein 403 (never rest facts on a search summary; PC queue to confirm); Wikimedia 429 → fetch in the PC browser; Apollo PDFs via `/bitstreams/<uuid>/download`; Bartrum's Welsh Classical Dictionary djvu.txt on archive.org; some sites need a full Chrome user-agent.
Added 21 Dec (full text archive lines 3719–3740):
- Audit fixes: car-park walks `PARK_AT`/`PARK_NAME`, uplands `BARRIERS` (`src/visitplan.py`, `via()` in visitplan.js); battle location `WHERE` and `NEAR` (~5 miles) in `src/battlepages.py`; "north/south Wales" lower case by `_lower_ns` (`src/region_rule.py`).
- Wording sweeps: skip quotes with an open-quote counter and skip `src/library_texts/`, `poems_full/`, `famous_poems/`, `*_text.py`; grep a sentence across `src/` (rewoven pages repeat old source text) and fix every copy EN+CY; keep "the Welsh" phrases via `KEEP_TITLES` (`src/cymraeg_rule.py`); book titles via `KEEP_BEFORE` (`src/placename_rule.py`).
- Build checks: allow-lists compare paths with `.replace(os.sep, "/")` so the Windows PC build matches. Before merging a night job, check duplicate `inbrief_`/`faq_` keys and "woven twice".
- 3D swap with unchanged captions: diff old/new `app.js` caption strings; none new = only `mb=` in `src/recon3d.py`.
- Pages: English-language poems `olang="en"` in `src/poets_poems/pp_*.py`; new person `src/people2<x>.py` + import in `src/people2.py`; held pages wait in `/mnt/project-files/<job>/held-<date>/` (strip links to unpublished partners); Facebook picks split by file suffix (brief `/mnt/project-files/facebook-ready/brief-21dec.md`).
- Disk: each worktree ~2 GB; `rm -rf /home/user/wt-*; git worktree prune` after merge.
- Commons when busy (429): `list=categorymembers` / `prop=imageinfo` via WebFetch, search from a PC browser tab, direct `upload.wikimedia.org` md5 paths, credits from the plain file page.
- Sources: 403 sites in the PC's built-in browser; Estyn PDFs for pupil totals; Monastic Wales pages; British Listed Buildings ids 3000+Cadw id; National Archives Discovery API and London Gazette PDFs; Myddfai 1861 index. Stats screenshots: crop into ~1,000 px strips; a MISSING slug is often a misread.
Added 18–19 Dec (full text archive lines 3698–3709):
- No page loses its information: `src/keep_info.py` checks pages against `src/page_keep.tsv` (commit it with every job; deliberate losses in `src/page_keep_ok.txt`; on a conflict take main's copy and rebuild). Old texts: `src/texts_guard.py` against `src/texts_guard_snapshot.json` (`tools/texts_guard.py accept <id> "<reason>"`).
- Measuring: `/mnt/project-files/visited-pages/measure.py` (live pages, no build), `/mnt/project-files/every-page-complete/measure.py` (after a build); live word count with `read_time.words()` on a curl'd page; pages for a date `/mnt/project-files/on-this-day-list/day_pages.py MM-DD`.
- Google snippet: to stop Google quoting stitched page text, add `data-nosnippet`, which Google only honours on `span`, `div` and `section` (not `main` or `p`). Home: each `<section>` in `src/body.html` and `<div class="sub">` in `src/head.html` (20 Dec 2026). It hides text from snippets; it doesn't force the meta description.
- Gallery: a new `!! <id>` also needs `src/static/gallery/<id>.webp` and `-s.webp` (copy from `src/static/photos/`).
- Home: PC flag is 2D (`drawStillFlag` in `src/app.js`); `LANDONLY` keeps the still land on Firefox/Safari and wide screens (`?land=3d` to test); no parallax (Ifan).
- Voice: "Whenever I pass…" slips past `src/feelings_rule.py`; grep `I pass\|byddaf yn mynd heibio`. Quarter-size nights: 1 writer x 4 and 1 checker.
- GoatCounter long phone screenshot: cut into strips, enlarge 3x with PIL. Poem quotes: poets.org works from the cloud. CY-only titles: `TC<n>S` in `src/seo_gsc.py`.
Added 17–18 Dec (full text archive lines 3686–3694):
- Word counts: `read_time.words(html)` (src) on built pages matches the "N min" label (230 a minute; 10 min = 2,300); old-text/poem pages grow via WOVEN["text:<id>"] (job `/mnt/project-files/poems-to-ten/brief.md`); event WOVEN keys found with `tools/page_lines.py`.
- Timeline built once in build.py `_tl_controls()`, kept by app.js `tlAdopt()`: change both together.
- Home land: `wideLand(W, H)` in `src/app.js` places still and 3D; `warm()` in `tools/land3d.src.js` preloads; retake `hero-land-*.webp` when the 3D moves; word strip waits for the Gloock font.
- 3D stop fix: `fix_stops` in `tools/add_recon.py` matches `[\w$]+` (Ifan's viewers can name a variable `$`).
- 3D notes with doubt words (Strata Florida, 18 Dec): Ifan's about-box `<p>` text is fixed by `TEXT_FIXES[<id>]` (index.html only, never `app.js`); add Welsh keys for the FIXED wording, then `add_recon.py --cy <id>`; `audit_checks.viewers()` lists pieces still missing.
- Blocked sites (museum.wales, amgueddfa.cymru): read them in the PC's built-in browser. GoatCounter phone screenshots blur slugs: check the nearest real slug before calling a link broken.
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
- 16–17 Dec short forms (helper prefixes, 25-min build, retiring 3D tours, Menu moves, Cymraeg labels and dates, cloud sources, Cloudflare Redirect Rules, photos project, audit prompt): archive lines 3779–3789.
- 15–16 Dec short forms (home description, live check, Commons, blocked sites, remedies, in-text pictures, money, redirects, page sets, night pace): archive lines 3744–3755.
- 19–20 Dec (archive lines 3713–3715): woven EN/CY pairs `WOVEN[...] = _w([(en, cy), ...])` (`src/woven_ct19.py`); GoatCounter 404 spellings get exact 301 pairs; Facebook-ready check: curl live page, `read_time.words()`, `ib-txt` = In Brief, `FAQPage` = Q&A; a third top-up goes in `src/five_ten_*.py`.


Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 16–17 Dec short forms lines 3779–3789; 22 Dec evening lines 3759–3775; 15–16 Dec short forms lines 3744–3755; 21 Dec evening lines 3719–3740; 20 Dec evening lines 3713–3715; 19 Dec evening lines 3698–3709; 18 Dec evening lines 3686–3694; 17 Dec evening lines 3669–3682; 16 Dec evening lines 3660–3665; 16 Dec midday lines 3630–3656; 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
