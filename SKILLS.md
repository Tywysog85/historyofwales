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
- **Holiday closing dates in Plan a Day Out** (26 Dec 2026): `SHUT_DATES` in `src/visitplan.py` ("MM-DD" every year, or "YYYY-MM-DD..YYYY-MM-DD" once); refresh the one-off spells each autumn. Cadw pages read with plain curl ("Closed 24, 25, 26 December and 1 January"); National Trust pages hold a day-by-day calendar in the page code (`"2026-12-26":{"status":...`), sometimes after a retry. Then `python3 tools/visit_check.py`.
- **Bing keyword CSV is cumulative; check a WOVEN key before naming it** (26 Dec 2026): Bing's keyword file adds up showings over time, so a big "shown, no clicks" row may be from before a title fix; check the live title first. A page's WOVEN key can differ from its address (Cefn Digoll is `battle:cefndigoll`, set by `KEEP_SLUG`); grep the old page's key before writing.
- **Old Style dates in parish registers** (26 Dec 2026): a register date from 1 January to 24 March before 1752 (e.g. "14 Feb. 1702") is Old Style; write it as the next year (14 February 1703), as the site already does for births and Oxford entries. British History Online blocks plain curl from the cloud, but WebFetch reads it.
- **Commons pictures when the cloud is rate-limited** (26 Dec 2026): upload.wikimedia.org gave 4 pictures then 429s (originals and thumbs alike); the rest came through the PC browser (imageinfo thumburl, drawn to a canvas, toDataURL JPEG, read out in 240,000-character pieces). Try the cloud first, switch after the first 429.
- **Shared saint pages can be woven too** (26 Dec 2026): saints-of-brycheiniog, -gower-and-glamorgan, -north-pembrokeshire, -dyffryn-clwyd and -llandeilo-fawr show only `woven_v15c/v18c/v23j.py`, so top-ups in `saintpages_*.py` showed only in the summary. Find any base paragraph missing from its woven page: compare `person_long.LONG[id]["en"]` with `five.WOVEN["person:"+id]["en"]` (first 70 characters), then copy the (en, cy) pair into the woven list (three list formats: tuple lines, double-quoted tuples, separate EN and CY lists).
- **Owner-approved word in a verse box** (25 Dec 2026): the old-text guard never takes a verse-box change through `accept`; for one Ifan approved himself, `python3 tools/texts_guard.py owner-fig <page> <fig> "<reason + his message id>"` re-saves only that box and refuses if anything else changed.
- **Local food and custom pages** (26 Dec 2026, goose blood tart): the museum's Welsh Fare recipes are each a People's Collection Wales item (readable from the cloud); museum.wales itself only opens in the PC's built-in browser. Montgomeryshire Collections are on archive.org as plain text (`_djvu.txt`): grep them for parish customs, tithes and leases.
- **Rebuilding a lost landscape for a 3D model** (25 Dec 2026, Epynt 1940): 1 m Welsh Government laser survey (OGL) + NLS six-inch maps laid on it; smooth later roads and platforms out with a Laplace fill; hand over 16-bit height PNG (value / 100 = m), buildings CSV, lines JSON. 1930s ploughed land: Land Utilisation Survey (non-commercial only). Scripts `/mnt/project-files/3d-reviews/epynt-1940/plan-25dec/how/`.
Added 23–25 Dec (full text archive lines 3881–3918):
- Wiring: new `import people2X` pairs go straight after the latest one, not at the end of `src/people2.py`; cite keys only small letters, figures, hyphens; a woven page shows only its woven text (test with `five`); daily Facebook-subject batches use their own prefix (`fbs<day>`); mixed-kind grows use `tools/page_lines.py <kind> <id>` and WOVEN `<kind>:<id>`; pages as `(en, cy)` pairs (`src/lr_jerry_the_tyke.py`).
- Pictures: `src/page_pics.py` places a picture after the paragraph holding its phrase on any page; a reused hero photo needs its own caption in `EXTRA`; a new `c:` picture needs `EXTRA` before the PC `photos` job; Commons 429 → PC browser canvas or Geograph `api-facetql.php`; Wikimedia widths must be listed sizes (330, 500, 960…).
- Town grows: claim slugs in `/mnt/project-files/every-town/done.txt` before writing (other streams grow towns too). In Brief/FAQ loaders merge files in sorted order with setdefault, so an OLDER file's entry for a page wins: drop the duplicate from the new file or fix the old one. Wide-frame figures crop tall photos to the middle: never caption what sits at the top. The audit "deaths" check trips on "<Name>, a fu farw yn N" in cite notes; reword.
- Text: `-> page.html | Title` line in a LONG list makes a button; check built words (name rules can spoil set phrases); Welsh "a’r/i’r/o’r" stay small (`NAME_SMALL` in `src/titlecase.py`); old translations saying "chieftain" print "[lord]"; `short_reads.words()` misses poem boxes; monument age from `src/ages12.py` place_era.
- Builds and merges: writers in their own worktree or staging folder, never main `src/`; on a `short_reads_known.txt` conflict keep main's list; when a checker cuts the only sentence citing a key, cite it elsewhere. Search check without a build: serve `_site`, `HCsearch.find('words')`; `search.js` reads verch/ap forms.
- Titles: list every built `<title>`, flag templates, then read the rest. 3D swaps (Sycharth, Glyndyfrdwy): list his strings first; doubt words via `TEXT_FIXES`.
- Sources from the cloud: Cadw SAM/listed full reports (`cadwpublic-api…/reports/sam/FullReport?lang=en&id=<n>`); legislation.gov.uk `…/enacted/data.xml`; Bartrum WCD djvu.txt; Welsh Fare recipes on People's Collection Wales; Red Book prose transcriptions (rhyddiaithganoloesol); Annales Cambriae texts (croniclau.bangor.ac.uk); Arch. Camb. on archive.org; Myddfai 1861 § numbers; long phone screenshots in 900-px strips.
- **Cwmhir swap, 25 Dec** (375 MB, 19 parts): his newest viewer sets a stop's view in `o(G)` after the jump, so `fix_stops` has a new pattern (4 changes = all). Quick stop test: in the test copy drop `await m0(r,e,t),` and put `0&&` before `r.setAnimationLoop(`; all stops, three screens, in 2 minutes.
Added 22–23 Dec (full text archive lines 3793–3858):
- Guards (`python3 tools/test_source_checks.py`, `tools/test_publish_checks.py`): one source name = one source (`src/source_checks.py`); event addresses fixed in `src/event_addresses.tsv`; a top-up for a woven page must be woven in (`src/five.py woven …`, `src/woven_topups.tsv`); In Brief places need `src/place_country.tsv`; multi-volume books `VOLUMES` (`src/booklinks.py`); future What's New lines wait (`WAITING`).
- Keep-info: checks every saved row in `src/page_keep.tsv`; a "source gone" can be the same URL under another key (reuse the old cite key); a right cut needs an exact line in `src/page_keep_ok.txt`. Guarded old texts: compare dumps and ask Ifan before changing.
- Build: peak ~9.4 GB after the `src/mentions.py` fix, still never run helpers' heavy jobs alongside (silent OOM; `dmesg | tail`); helpers write outside the repo (`/home/user/bN/`, `PYTHONPATH=…:src`) or in a detached worktree, and checker prompts name that path; a second worktree can build in parallel. New page date only when words/sources change (`_fingerprint4`, `LINK_SECTIONS` in `src/seo.py`).
- In Brief/FAQ: older files win (`setdefault`, name order), so remove an old box when regrowing; a searched question goes as the FIRST FAQ entry of the page that answers it.
- Pages: woven person FIGS share loops in `src/person_long.py`; woven battle pages need a FIGS dict + hook after `_five.weave`; a person file without an age suffix needs its own load line; rulers "died YYYY" after 1253 in `STAY_PRINCES` (`src/ages12.py`); discovery long reads use `src/lrkit.py`; event year/title fixes keep `src/daily_published.json`; weekly quiz fix: `src/quiz_weeks.json` + `python3 src/weeklyquiz.py keys`.
- Names and links: `STORY`/`PARA`/`ALSO`/`NOT_AFTER` in `src/mentions.py`; shared-name lines `<page> <address> x2`; `src/link_labels.py` for same-named buttons; `src/house_names.py` house style in notes; `KEEP_BEFORE` (`src/placename_rule.py`) for Welsh titles; Title Case slip after a date range (test `titlecase.title_case_html`).
- UI: Menu moves can drop an Overview card (`_sect` line); castles map kinds in `?kinds=`; Escape with stacked windows (`e.defaultPrevented`); reading progress by 20 bands (`site.js`); `x-cy` in JSON-LD; planner `dayLen()`; titles `clamp()` and `--word` for long words; language switch keeps the section (`alt_ids()`); one-sided bilingual links `l-en`/`l-cy`; phone grids `minmax(0,1fr)`; Firefox smooth moves need no mask/clip and under 4,096 px; try layout on live pages with Playwright first. Fault tests: `node tools/site_faults_test.js`.
- 3D: `add_recon.py --cy <id>` refreshes wrappers only; Sycharth 22 Dec viewer needs `window.__h` by hand for `recon_test_copy.py`; show suggested additions in a scratch copy of Ifan's model.
- Sources: Wikimedia 429 → category members, Geograph originals, one file every 15 s; Trefor Owen's *Welsh Folk Customs* on archive.org; ORCA papers via OpenAlex (never get round the human check); never write that a text was "not printed" (`PRINTED` in `src/ms_images.py` only with its source read); Facebook page ideas read in the PC browser with Go to date.
- New photo with an old shop sign or advert in it: look at the whole frame at full size before use; an offensive advert is cropped out (CC BY-SA allows it) and the credit says "(cropped)". A birthday only Wikipedia prints: give the year, no On This Day line.
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
- 21–22 Dec short forms (battle side files, audit-fix greps, refpages filters, conflict-marker check, photo_files.json, car parks and barriers, quote-safe word sweeps, Windows allow-lists, worktree disk use, Commons when busy, cloud sources): archive lines 3922–3936.
- 16–17 Dec short forms (helper prefixes, 25-min build, retiring 3D tours, Menu moves, Cymraeg labels and dates, cloud sources, Cloudflare Redirect Rules, photos project, audit prompt): archive lines 3779–3789.
- 15–16 Dec short forms (home description, live check, Commons, blocked sites, remedies, in-text pictures, money, redirects, page sets, night pace): archive lines 3744–3755.
- 17–20 Dec short forms (keep_info and texts guard, measuring scripts, gallery ids, home flag and land, word counts, Timeline, 3D stop fix, woven EN/CY pairs, Facebook-ready check): archive lines 3862–3877.


Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 21–22 Dec short forms lines 3922–3936; 23–25 Dec lines 3881–3918; 17–20 Dec short forms lines 3862–3877; 23 Dec evening lines 3793–3858; 16–17 Dec short forms lines 3779–3789; 22 Dec evening lines 3759–3775; 15–16 Dec short forms lines 3744–3755; 21 Dec evening lines 3719–3740; 20 Dec evening lines 3713–3715; 19 Dec evening lines 3698–3709; 18 Dec evening lines 3686–3694; 17 Dec evening lines 3669–3682; 16 Dec evening lines 3660–3665; 16 Dec midday lines 3630–3656; 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
