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
- **New gallery id from a fetched photo (19 Dec 2026):** after `tools/fetch_photos.py`, a new GALLERY key used as `!! <id>` also needs `src/static/gallery/<id>.webp` and `<id>-s.webp`; copy them from `src/static/photos/<photo id>(-s).webp` (id from `src/photo_files.json`), or the build stops with MISSING PICTURES. Free 1953 Wales XV photo: none on Commons; the natlib.govt.nz 1950 Lions portraits (PD-NZ, "Crown Studios, Wellington") cover many of that side. Commons search works in the PC's built-in browser when the API gives 429.
- **Home flag slant (19 Dec 2026):** on PCs the castle flag is the 2D one, `drop()` in `drawStillFlag` (`src/app.js`), not the 3D; the 3D flag (`wave` in `tools/land3d.src.js`, phones) slants mostly from perspective. Test a change by editing `_site/app.js` the same way and screenshotting localhost, no rebuild needed.
- **Measure visited pages from the live site (19 Dec 2026):** `python3 /mnt/project-files/visited-pages/measure.py /en/... ` prints per EN page and its CY twin: sharp title (Y/n), read time from the contents box (`Nt`, else `~N` rough), In Brief, FAQ, pictures in the text (`figure.photo` not portrait). No build needed; queue lists go in `/mnt/project-files/visited-pages/`.
- **Measure what every page lacks (19 Dec 2026):** after one build, `python3 /mnt/project-files/every-page-complete/measure.py` (run from the repo) writes words, sharp title (`<title>` not just the h1), In Brief (`class="in-brief`), FAQ (`faq-box`) and pictures in the text (every `<figure>` except `top-dup`) for each EN content page; lists and plan beside it.
- **"Whenever I pass…" breaks the never-visited rule (19 Dec 2026):** `src/feelings_rule.py` doesn't catch "Whenever I pass an old chapel… I think of"; grep endings for `I pass\|byddaf yn mynd heibio` and write the place as a plain fact (Act of Uniformity fixed).
- **Quarter-size nights (19 Dec):** at 4 pages, run 1 writer x 4 and 1 checker, in the foreground; same writer/checker prompts. Checkers list the same slip in older files: fix those lines too in the same PR (grep the exact phrase).
- **Quick 10-minute check of shared pages (18 Dec 2026):** `curl` the live page and run `read_time.words()` (src) on it to get the real count before any build; on event pages the built count runs ~500 words above the write-up text (rows, boxes), so a woven text of ~2,100 words reaches 10+ min. Poem texts for quotes: poets.org reads from the cloud (poetryfoundation.org and library.buffalo.edu are blocked). CY-only plain titles go in a `TC<n>S` dict in `src/seo_gsc.py`.
- **Pages for a given day (18 Dec 2026):** `python3 /mnt/project-files/on-this-day-list/day_pages.py MM-DD` lists live pages for that date: On This Day rows plus every page whose text says "D Month YYYY" (git grep on origin/main, mapped to sitemap addresses, live page checked for the date). Feeds the daily 7:41 AM list for Ifan's Facebook page. Gotcha: `grep -o '.{0,90}…'` over src times out; grep plainly, cut in Python.
- **No page loses its information (18 Dec 2026):** `src/keep_info.py` (end of build.py) compares every content page in `_site/en/*/` and `_site/cy/*/` with `src/page_keep.tsv` (words, headings, quotes, poem lines Cymraeg+English, references, citation marks, pictures, credits) and stops on a loss; a deliberate one goes in `src/page_keep_ok.txt` (page + reason, removed by the build once taken). Passing builds save new counts: commit `src/page_keep.tsv` with the work; on a git conflict take main's copy and rebuild. Test: `python3 tools/keep_info_test.py`; check a built site without building: `python3 src/keep_info.py _site`.
- **Old-text guard (18 Dec 2026):** `src/texts_guard.py` (run at the end of `src/welshtexts.py`) stops the build if any /en/texts page loses its old text, "!! " verse boxes, "|| " rows, quotations, sources or reading list against `src/texts_guard_snapshot.json`; the 54 pages with no "## The whole…" heading are the risk (a woven entry replaces their whole write-up). Test: `python3 tools/texts_guard_test.py`; checker-proved fixes only: `python3 tools/texts_guard.py accept <id> "<reason>"`.
- **Firefox and the 3D land (18 Dec 2026):** browsers without `KHR_parallel_shader_compile` (Firefox, Safari) compile shaders in one go, freezing the screen (and the word strip) up to 0.3 s; `compileAsync` can't help there. `LANDONLY` in `src/app.js` keeps the still land there and on every wide screen (dragon stays 3D; `drawStillFlag` waves the flag over `hero-flag-bg-w.webp`, the land behind the flag cut from a flagless 3D render); `?land=3d` forces the 3D land for testing. The land has no mouse/scroll parallax anywhere (Ifan). Playwright can't drive Ifan's installed Firefox; use `npx playwright install firefox` in a `_work` folder on the PC.
- **GoatCounter long phone screenshot (18 Dec 2026):** a 270-px-wide list is unreadable as one picture; cut it into 6 strips and enlarge 3x with PIL (`im.crop(...).resize((w*3,h*3), Image.LANCZOS)`), then read each strip. Truncated slugs: match them with `glob(_site+u+'*.html')`.
Added 17–18 Dec (full text archive lines 3686–3694):
- Word counts: `read_time.words(html)` (src) on built pages matches the "N min" label (230 a minute; 10 min = 2,300); old-text/poem pages grow via WOVEN["text:<id>"] (job `/mnt/project-files/poems-to-ten/brief.md`); event WOVEN keys found with `tools/page_lines.py`.
- Timeline built once in build.py `_tl_controls()`, kept by app.js `tlAdopt()`: change both together.
- Home land: `wideLand(W, H)` in `src/app.js` places still and 3D; `warm()` in `tools/land3d.src.js` preloads; retake `hero-land-*.webp` when the 3D moves; word strip waits for the Gloock font.
- 3D stop fix: `fix_stops` in `tools/add_recon.py` matches `[\w$]+` (Ifan's viewers can name a variable `$`).
- 3D notes with doubt words (Strata Florida, 18 Dec): Ifan's about-box `<p>` text is fixed by `TEXT_FIXES[<id>]` (index.html only, never `app.js`); add Welsh keys for the FIXED wording, then `add_recon.py --cy <id>`; `audit_checks.viewers()` lists pieces still missing.
- Blocked sites (museum.wales, amgueddfa.cymru): read them in the PC's built-in browser. GoatCounter phone screenshots blur slugs: check the nearest real slug before calling a link broken.
Added 16–17 Dec (full text archive lines 3669–3682):
- Batches: check a helper prefix is free first (`ls src/woven_<prefix>* src/inbrief_<prefix>* src/faq_<prefix>*`). Full `CARDS=0` build ~25 min: run it in the background (timeout 2400000 ms).
- 3D: a tour off for good goes in `RETIRED` (src/courts.py) with exact 301s in `_redirects`; doubt words in Ifan's viewer notes via `TEXT_FIXES[<id>]` in `tools/add_recon.py` (his `app.js` untouched). Moving strips: animate on the compositor, not a `requestAnimationFrame` loop.
- Menu: move a link's whole tuple between `NAV_GROUPS` groups (EN and CY move together).
- Audit fixes: Cymraeg "OC 51" → "51 OC" (`OC_FIRST` in `src/cy_dates_rule.py`); "Snowdon" phrases → Eryri (placename_rule); bare compass words get a region only for Wales (`src/region_rule.py` `_BARE_SKIP`).
- Sources from the cloud: National Archives Discovery API (JSON); Welsh Journals pages as IIIF images; Cadw reports (HTML or JSON API), biography.wales with `curl -L`; Arch. Camb. djvu.txt on archive.org; officialcharts.com for chart dates; GoatCounter phone screenshots cut into slices and enlarged.
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
Added 16 Dec evening (full text archive lines 3660–3665):
- Audit fixes: Cymraeg page labels set at build end by `src/cy_labels_rule.py`. Wrong auto-links: `src/mentions.py` skips a shared name when the nearest year is outside that life, or a bardic name / "of <place>" follows.
- Redirects: pattern rules `_redirects` can't spare go in Cloudflare Redirect Rules (dashboard, Free plan 10; 3 used); the build prints CLOUDFLARE REDIRECT CAPACITY (`routes.read_redirects()`).
- Photos: `tools/split_photos.py` publishes `_site/photos` to project `historyofwales-photos` first (main deploy ~11,400 files).
- Outside audit: master prompt `/mnt/project-files/audit-prompt/master-weekly-audit-prompt-2026-12-16-final.txt`, 60 page pairs a run, skips CHECKED-PAGES.txt.
Short forms of the 15 and 16 Dec entries (full wording: archive lines 3630–3656):
- Home description: `build.py` head_tags + `HEAD_AS_WRITTEN` in `src/cymraeg_rule.py` (word for word) + `src/welshpages.py`; count pages with `cat _site/sitemap-*.xml | grep -c "<loc>"`.
- Live check resolves links against `<base href="/">` (`tools/live_check.py`).
- Commons from the cloud: `tools/photos_wanted.txt` + `PHOTO_PAUSE=2 python3 tools/fetch_photos.py`; a 330 px copy is a rate-limit: drop from `photo_files.json`, delete its webp files, retry.
- Blocked from the cloud (403): business/record.senedd.wales, futuregenerations.wales, Coflein, library.wales, ancientmonuments.uk; working: research.senedd.wales, gov.wales, api.parliament.uk, Cadw report API, archive.org djvu.txt; WebFetch reads legislation.gov.uk.
- Remedies: hub `src/remedieshub.py`, pages `src/lr_rem_<id>.py`; Myddfai § from the 1861 print; write "in Cymraeg". Full build ~13 min: run in the background.
- In-text pictures: `!! <name>` must be a GALLERY key (`src/gallery_photos.py`). Guto'r Glyn pages guarded by `_check_guto()` in `src/welshtexts_pp.py`.
- Money: every currency into £ (`src/pounds_rule.py`, rates `src/proper_money.py`: Bank of England CSV, FRED, MeasuringWorth, Maddison).
- Redirects: exact rules before `*`/`:name`; the build prints CLOUDFLARE REDIRECT CAPACITY and writes `.cache/cf_limits.txt`.
- Pictures from the site top (`routes.root_paths()`), beside their paragraph (`person_pics_sport.place()`); title keys `mabinogi-<id>.html`.
- Page sets: sport `people2sp_<key>.py`, towns `src/townfigs_<batch>.py`, laws `src/lawshub.py`, singers `src/singers_a/_b/_c.py`, castle loaders b01–b40 (raise all six). Names inside longer names: `LONGER` in `src/shared_names.py`. Menu: `NAV_GROUPS` only.
- Night pace: `/mnt/project-files/pacing/nightly-pace.md` overrides task prompts; runs slowed by schedule day groups, not prompts. 3D: `tools/recon_test_copy.py` fallback, `mb=` in `src/recon3d.py`.


Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 18 Dec evening lines 3686–3694; 17 Dec evening lines 3669–3682; 16 Dec evening lines 3660–3665; 16 Dec midday lines 3630–3656; 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
