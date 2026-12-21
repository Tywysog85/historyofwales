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
- **Audit fixes, 21 Dec evening (E01–E60):** a walk from a car park: add the stop to `PARK_AT` + `PARK_NAME` in `src/visitplan.py` (planner and place-page Directions say "Directions to <car park>"); an upland with no road over it goes in `BARRIERS` (Black Mountains ridge added). "north/south Wales" lower case is done in the build (`_lower_ns` in `src/region_rule.py`; names followed by a capital word, "New South Wales" and "X of South Wales" stay). Encoded `&#39;s` in headings no longer becomes "'S" (`src/titlecase.py`). Old-text guard: renaming a heading or commentary after the old-text heading changes the `[tail]` and can never be accepted; revert those lines, accept the rest with Ifan's yes.
- **Stats check from phone screenshots (21 Dec 2026):** long GoatCounter/Search Console screenshots are too small to read whole; crop them into ~1,000 px strips with PIL and read each strip. Tiny-text slugs misread easily ("tathaearn" was talhaearn, "penarth" peniarth): a MISSING from `visited-pages/measure.py` means check the slug, not a dead page. Its "~N" minutes count the whole page, so use `every-page-complete/measure-19dec.tsv` words for those.
- **Allow-lists must match on Windows too (21 Dec 2026):** a build check that compares `os.path.relpath(...)` with `src/x.py` lines in an allow-list must `.replace(os.sep, "/")`, or the PC (Windows) build stops where the cloud build passes (the 2 PM chieftain stop)
- **Word sweep that skips quotes (21 Dec 2026):** to replace a word site-wide but keep quotes, test each hit with a ‘/“ open-quote counter on its line (a ’ followed by a letter is an apostrophe), skip `src/library_texts/`, `poems_full/`, `famous_poems/`, `*_text.py` and permission translations (Guto'r Glyn); quotes that run over two string lines need a manual look. Used for `src/chieftain_rule.py`.
- **Same text in two source files (21 Dec 2026):** a rewoven page (`src/woven_*.py`) often repeats paragraphs still in its old source (`src/event_more_*.py`); grep the sentence across `src/` and fix every copy, EN and CY. Spelling "Camber" in the site's own words; quotes keep "Kamber"; Geoffrey's "Kambria" in translated quotes stays.
- **3D model swap, captions unchanged (21 Dec 2026):** before a re-import list the old and new `app.js` caption strings (`re.findall(r'(?:text|title|name|label)\s*:\s*"(.{15,}?)"')`) and diff the sets; none new = no Welsh keys or `--cy` needed, only `mb=` in `src/recon3d.py` (the import's "NN MB in all" line). Ifan's newer viewers stream the base64 parts (loader in `app.js`), so a part count change (4 to 5) needs nothing else.
- **21 Dec 2026 audit fixes:** battle pages: `WHERE` in `src/battlepages.py` gives the location row in words; a linked place counts as the battlefield (Visiting box, directions, planner) only within ~5 miles (`NEAR`), else it is a "Related place" card. Planner uplands: a `BARRIERS` entry may carry a mountain-road factor and extra minutes (`_via` in visitplan.py, `via()` in visitplan.js; Elan/Claerwen round by Rhayader); new visit entries `permissive`/`plaque` plan like `open`/`outside` (`LIKE`). SVG map `<title data-cy="…">` gets the Welsh on cy/ pages (`_swap_data_cy`). Fact rows "Welsh name | …" keep their Welsh form (`KV_CY_ROWS` in build.py). cymraeg_rule leaves "Welsh" just before a quoted word ("the Welsh ‘Bantams’"). Re-saving the old-text guard for a verse-box change is blocked by auto mode: ask Ifan first.
- **Facebook picks, several pages at once (21 Dec 2026):** split writers by file suffix (`five_ten_fb21a.py`/`fb21b.py`, same for `inbrief_`/`faq_`), titles and NEWS lines sent to the lead in a text file, so helpers never edit the same file; brief `/mnt/project-files/facebook-ready/brief-21dec.md`. Posts go to Ifan one per code block. Gotcha: `grep` here is ugrep, long `.{0,N}` patterns fail; the live site needs a User-Agent (403 otherwise).
- **Keeping "the Welsh" in a phrase (21 Dec 2026):** page text is HTML-escaped, so a `<span class="keep-case">` shows as raw text; add the phrase (e.g. "Wales and the Welsh") to `KEEP_TITLES` in `src/cymraeg_rule.py` instead. Before merging a night job, list duplicate keys across `inbrief_*.py`/`faq_*.py` and `woven twice` errors (another run may have done the same page) and `del` yours at the end of your file.
- **Poems written in English (21 Dec 2026):** in `src/poets_poems/pp_*.py` a poem dict with `olang="en"`, `english=[]`, `labels=[["English","Saesneg"],["",""]]` and its own `key` prints the poet’s English in one column; the fact box then counts "lines in English" (src/welshtexts_pp.py).
- **Worktrees fill the disk (21 Dec):** each `git worktree add` of the repo is about 2 GB (3D recon data), so delete each night's `/home/user/wt-*` once its PR is merged (`rm -rf /home/user/wt-*; git worktree prune`); 25 old ones had filled the disk.
- **Outside discovery lists (21 Dec 2026):** check every link with a curl loop (403 = cloud block, not dead); glamorgan.epexio.com record pages give each item's title in plain HTML; Cambridge Core full texts open; Wiley, NLW, ORCA and People's Collection 403. New person: `src/people2<x>.py` P() + `import` line in `src/people2.py` + `person_long_<era>_<x>.py` (auto-loaded) + `PERSON_PHOTOS_MORE` in `src/photos2.py`.
- **Commons when search is busy (21 Dec):** `generator=search` gives "cirrussearch-too-busy" and curl gets 429; `list=categorymembers` and `prop=imageinfo&titles=A|B|…` (up to ~20 titles, with `iiextmetadatafilter=Artist|LicenseShortName|DateTimeOriginal|ImageDescription`) through WebFetch still work. A 500 px copy from `fetch_photos.py` is a rate limit too: drop it from `photo_files.json` (keep `indent=0`, sorted), delete its webp files, wait a minute, retry with `PHOTO_PAUSE=5`.
- **Name-only titles, counted (21 Dec 2026):** a built page still has only its name as title when `<title>` minus the site ending equals its h1 and has no colon or dash; built path → key by reversing `routes.SECTIONS` (folder → prefix) and `CY_NAMES`. Page ledes are the 3D/event pages' own summary text, so a checker must read the lede, not only the body.
- **Commons credits when the API 429s (21 Dec 2026):** the plain file page `commons.wikimedia.org/w/index.php?title=File:<name>` still loads; strip tags (`sed 's/<[^>]*>/ /g'`) and grep `Author` / `licensed` to read the photographer and licence of structured-data Geograph files.
- Place-name rule and book titles (21 Dec): a title like "A Journey to Snowdon" is kept by adding `\bJourney to ` to KEEP_BEFORE in `src/placename_rule.py`; for a one-off, reword so a gloss word comes just before the name ("The names Snowdon…", "its Welsh name Caerdydd").
- **Held pages under a nightly cap** (21 Dec 2026): pages written beyond a night's quota wait unchecked in `/mnt/project-files/<job>/held-<date>/` with a README; before publishing one alone, strip `related`/links to its unpublished partner (and its In Brief/FAQ entries) or the link check stops the build.
- **Myddfai print index (21 Dec):** the 1861 djvu text (archive.org physiciansofmydd00llan) ends with its own subject index by page: the quickest way to every section on one ailment; split the text on "§ N." for print numbering (the Library JSON numbers drift).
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
- Outside audit: master prompt `/mnt/project-files/audit-prompt/master-weekly-audit-prompt-2026-12-21-eve.txt`, 60 page pairs a run, skips CHECKED-PAGES.txt.
Short forms of the 15 and 16 Dec entries (full wording: archive lines 3630–3656):
- Home description: `build.py` head_tags + `HEAD_AS_WRITTEN` in `src/cymraeg_rule.py` (word for word) + `src/welshpages.py`; count pages with `cat _site/sitemap-*.xml | grep -c "<loc>"`.
- Live check resolves links against `<base href="/">` (`tools/live_check.py`).
- Commons from the cloud: `tools/photos_wanted.txt` + `PHOTO_PAUSE=2 python3 tools/fetch_photos.py`; a 330 px copy is a rate-limit: drop from `photo_files.json`, delete its webp files, retry.
- Commons search 429s from the cloud (21 Dec 2026): run the `/w/api.php?list=search&srnamespace=6` fetch from a commons.wikimedia.org tab in the PC browser. A file fetch_photos.py can't get: curl `upload.wikimedia.org/wikipedia/commons/<md5[0]>/<md5[:2]>/<name_with_underscores>`, save both WebPs as `pid(name)` and add it to `src/photo_files.json`.
- Blocked from the cloud (403): business/record.senedd.wales, futuregenerations.wales, Coflein, library.wales, ancientmonuments.uk; working: research.senedd.wales, gov.wales, api.parliament.uk, Cadw report API, archive.org djvu.txt; WebFetch reads legislation.gov.uk.
- Remedies: hub `src/remedieshub.py`, pages `src/lr_rem_<id>.py`; Myddfai § from the 1861 print; write "in Cymraeg". Full build ~13 min: run in the background.
- In-text pictures: `!! <name>` must be a GALLERY key (`src/gallery_photos.py`). Guto'r Glyn pages guarded by `_check_guto()` in `src/welshtexts_pp.py`.
- Money: every currency into £ (`src/pounds_rule.py`, rates `src/proper_money.py`: Bank of England CSV, FRED, MeasuringWorth, Maddison).
- Redirects: exact rules before `*`/`:name`; the build prints CLOUDFLARE REDIRECT CAPACITY and writes `.cache/cf_limits.txt`.
- Pictures from the site top (`routes.root_paths()`), beside their paragraph (`person_pics_sport.place()`); title keys `mabinogi-<id>.html`.
- Page sets: sport `people2sp_<key>.py`, towns `src/townfigs_<batch>.py`, laws `src/lawshub.py`, singers `src/singers_a/_b/_c.py`, castle loaders b01–b40 (raise all six). Names inside longer names: `LONGER` in `src/shared_names.py`. Menu: `NAV_GROUPS` only.
- Night pace: `/mnt/project-files/pacing/nightly-pace.md` overrides task prompts; runs slowed by schedule day groups, not prompts. 3D: `tools/recon_test_copy.py` fallback, `mb=` in `src/recon3d.py`.
- 19–20 Dec (archive lines 3713–3715): woven EN/CY pairs `WOVEN[...] = _w([(en, cy), ...])` (`src/woven_ct19.py`); GoatCounter 404 spellings get exact 301 pairs; Facebook-ready check: curl live page, `read_time.words()`, `ib-txt` = In Brief, `FAQPage` = Q&A; a third top-up goes in `src/five_ten_*.py`.
- 21 Dec (ChatGPT findings): sites that 403 the container (museum.wales, coflein.gov.uk, journals.library.wales, cadwpublic-api) open in the PC's built-in browser (`Claude_Browser__navigate` + `get_page_text`). Estyn report PDFs give dated pupil totals ("Number of pupils on roll"; `curl -A Mozilla` + `pdftotext`); StatsWales has no school-level counts; `estyn.gov.wales/provider/<school no.>` redirects to the school's page. The old-text guard never accepts a `tail` change: to fix one wrong sentence after a poem's heading, prove only that sentence changed (reverse it and match the saved print) before re-saving the snapshot, and log it in `src/texts_guard_log.txt`. `tools/pc_publish.ps1`: photos are copied with `robocopy /E` before the site upload and trimmed with `/MIR` only after it succeeds.


Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 20 Dec evening lines 3713–3715; 19 Dec evening lines 3698–3709; 18 Dec evening lines 3686–3694; 17 Dec evening lines 3669–3682; 16 Dec evening lines 3660–3665; 16 Dec midday lines 3630–3656; 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
- Monastic history from the cloud (21 Dec): Monastic Wales `/site/N` and `/event/N` pages load and give dated detail (closures, Valor sums); British Listed Buildings shows Cadw ids as 3000+id (300005932 = Cadw 5932) for the Cadw report API when Coflein is blocked.
- **National Archives Discovery API (dams, 21 Dec):** works from the cloud: `curl -H 'Accept: application/json' 'https://discovery.nationalarchives.gov.uk/API/search/records?sps.searchQuery=<q>'`, record `/API/records/v1/details/<id>`; finds local Acts, railway agreements, school files. London Gazette page PDFs (`/London/issue/<n>/page/<p>/data.pdf`) read with pdftotext.
