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
- **3D:** courts in three.js/Blender, 360° pictures, stop pictures `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's models `tools/add_recon.py` ("Ifan's 3D reconstructions"); home dragon ("The opening screen", "Lifelike dragon fire").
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
- **Heralds' pedigrees for family questions (14 Dec 2026):** Weaver's *Visitation of Herefordshire 1569* (archive.org `visitationofhere00cookrich` djvu text) and The Genealogist n.s. XII (fmg.ac PDF, `pdftotext`) answer "who married whom" searches; a long read's own Commons pictures need an `EXTRA` line in `src/pictures.py` when used as the WIRE `c:` picture, and `PHOTO_PAUSE=30 python3 tools/fetch_photos.py` worked from the cloud after the first build stopped on them. Titles over 65 characters stop the build: put the searched names first.
- **Hillfort pages in parallel (14 Dec 2026):** writers write only their own files (`place_long_hillfort_<id>.py`, `inbrief_/faq_hf14<x>.py`) plus a wiring note; one script then wires places2/pictures/added.json/whatsnew (+ a GROUPS line, or the audit check stops). Welsh Journals pages with "no plain text" still give full OCR snippets through `/search?query=` in a device-browser tab. `fetch_photos.py` re-sorts photo_files.json: insert new entries by script instead.
- **Monuments of Wales pages (14 Dec 2026):** files `src/place_long_monuments_NN.py` (LONG, CITES `mNN-`, PLACES, PHOTOS; loaders in place_long.py, places2.py, photos.py take 01–99), hub `src/monumentshub.py` (monuments.html, add ids to GROUPS). Sources: Coflein site text and AncientMonuments.uk (Cadw record) read in the PC's built-in browser by JS `fetch` + DOMParser (Cadw's own report API 403s even there); archive.org full-text search from the cloud: `archive.org/services/search/beta/page_production/?user_query=<terms>&hits_per_page=30&page_type=search_results&service_backend=fts`. DWB article URLs now need `.html`. List and brief: `/mnt/project-files/monuments/`.
- **Cantref pages (8 Dec 2026):** hub `src/cantrefhub.py` (cards, then a `pin_map` of every cantref in `cantrefs.ALL`, then the story; unwritten cantrefi show "coming soon", kingdom cantrefi link `kings-<id>.html` via `KINGDOM`); pages `src/place_long_cantref_<file>.py` with ROWS like the university pages, loaded by `src/cantrefs.py` FILES; brief and schedule `/mnt/project-files/cantrefi/`. Lloyd 1911 vol. 1 ch. VIII is the source for every cantref. Give writers the exact place id.
- **Library chapters as text (14 Dec 2026):** dump a Library book's chapters to plain text with `python3 -c "import library"` (each chapter dict has `english`/`welsh`) and grep those files, not the 500 KB+ JSON. Myvyrian 1870 Brut G. ab Arthur main text is about pp. 476-500 (pp. 561-565 are variant readings).
- **Old Welsh books with bad OCR (14 Dec 2026):** read the page image instead: `https://iiif.archive.org/iiif/<id>$<leaf>/full/850,/0/default.jpg` (leaf = printed page + front-matter offset, e.g. +33 for blodeugerddcymr00unkngoog). Ceiriog's text is only on archive.org as a Gutenberg transcription (ceiriog03500gut, circumflexes lost); Islwyn's 1897 Gwaith has two scans to compare. Poems pages: any era other than glyndwr/tudor goes into the "later-poets" group (src/welshtexts_pp.py).
- **Renaming a Menu heading (14 Dec 2026):** `NAV_GROUPS` in `build.py` is the Menu (EN+CY); a heading with a section page is also a key in `SECTION_PAGES`, `SECTION_INTRO`, `SECTION_DESC` in `src/refpages.py`, so rename it there too or its section page (e.g. `explore-stories.html`) silently stops being built. Never touch `NAV_BIG`.
- **Cadw full reports blocked from the cloud (14 Dec 2026):** `cadwpublic-api.azurewebsites.net/reports/sam/FullReport` now answers 403 (Coflein too); write motte pages from archive.org county histories and Lloyd, and cite Cadw only for what `tools/data/sites_cadw.json` holds. Commons 429s: `index.php?title=File:<name>&action=raw` still answers when the API refuses.
- **Abbey pages (14 Dec 2026):** before rebuilding a place as a 10-min page, measure the live page (`curl -s .../en/places/<id> | python3 -c "import sys;sys.path.insert(0,'src');import short_reads as s;print(s.words(sys.stdin.read()))"`): other jobs may have grown it already (Strata Florida, Neath, Margam, Cwmhir were), so it needs only In Brief + FAQ. Old LONG/GROW/ADD blocks removed cleanly with an ast line-range script (`ast` Assign node lineno/end_lineno). If the build stops only at the shared-names check, run `shared_names.check`, `titlecheck.check` and `site_checks.cache_urls` on _site instead of a second full build.
- **Years the old journals leave out (14 Dec 2026):** Welsh Newspapers Online blocks curl (Cloudflare) but the PC's built-in browser can search it (`newspapers.library.wales/search?query=...&range[min]=1902&range[max]=1903`) and read the article with `javascript_tool`; Coflein pages read the same way (`coflein.gov.uk/en/site/<NPRN>`); Cadw report text is mirrored on ancientmonuments.uk. Night runs: writers write only their own new files plus a `<slug>-wire.txt` (What's New, picture credit, localstories line) that the lead pastes in, so three helpers never clash.
- **Listen audio removed (14 Dec 2026, Ifan):** player code gone from `build.py`, `src/eventpages.py`, `src/townpages.py`; deleted `src/listen.py`/`listen.json`/`static/listen.js`, `tools/make_listen.py` and friends, the listen workflows, `worker/src/listen.js`; GitHub releases can't be deleted from a cloud session (403): do it on the PC (`gh release delete <tag> --yes --cleanup-tag`) or on the Releases page. Welsh-word clips (`src/static/audio/`, `make_voice.py`) kept.
- **Growing a long read in place (14 Dec 2026):** keep a dict {old paragraph index: [new items]} and insert from the highest index down so earlier indices stay valid; EN and CY files must keep the same `## ` and `!! ` order. Pictures: reuse Commons files already copied (`src/photo_files.json`, credits in `src/commons_credits.json`). Bradley 1901 and Adam of Usk 1904 full text: archive.org `_djvu.txt` (curl works from the cloud).
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
- **Wrong auto-links (14 Dec):** `src/mentions.py` COMMON = shared surnames link only with a year inside the person's life; GENERIC = page links only when the story has a word from its pattern (Castell Coch needs Tongwynlais/Burges).
Short forms; full wording in the archive (see the pointer at the end).
- **Library book from Project Gutenberg (14 Dec):** `tools/library/make_wild_wales.py` splits the Gutenberg plain text (Wild Wales, #648) into chapter groups for `src/library_texts/<id>.json`; strip the Gutenberg header/footer, keep old spelling, and mark editorial cuts with an ellipsis.
- **New topic long reads (14 Dec):** a `c:` picture must be in `pictures.EXTRA` or the build stops at `PX.check()` (KeyError); Commons API is blocked from the cloud, so reuse a `g:` gallery key (list `gallery_photos.GALLERY`). Preview built pages over `python3 -m http.server` in `_site`, not `file://` (absolute CSS paths).
- **Checks moved back to GitHub (14 Dec 2026):** `live-check.yml` (09:30 UTC daily) pushes a missing-page alert to `pc-alerts` like the PC did (chat, never email); `check-links.yml` (Mon 10:04 UTC, old Sunday run dropped) puts the full report on the `link-report` branch (`git fetch origin link-report && git show FETCH_HEAD:notes/link-report.md`), issue body cut to 60,000 chars. Both via `tools/push_to_branch.sh`. Minutes: run timing in the Actions run page; public repo, so free.
**Added 14 Dec**
- **Museum objects without the museum site:** britishmuseum.org gives 403 to fetches; the British Museum’s own object texts are on Google Arts & Culture (`artsandculture.google.com/asset/...`), citable. The Commons API rate-limits the cloud: find file names with WebSearch (`allowed_domains: commons.wikimedia.org`), then WebFetch the `File:` page for author and licence (`src/lr_sutton_hoo.py`).

**Added 10–12 Dec (full text archive lines 3485–3493)**
- **Site review fixes (14 Dec):** decorative pictures: any `alt=""` left after `alt_fill.py` gets `role="presentation"`; search buttons hide with scripts off (`html:not(.js) [data-search]` in `src/extra.css`) and `<noscript>` links to the A to Z show; places map lists every place in `_places_noscript()`; long lists use `content-visibility: auto` (`#events`, `#people-grid`); journey chip hides if storage is blocked (`STORE_OK`, site.js). Same-name castles in `castles_data.json` get a community after a comma (Wikidata P131). New `proper_<name>.py` files with a `CITES` dict load by themselves.
- **Blocked sources:** TNA, Open University, Cardiff Univ., RCAHMW show bot checks to the cloud; Birkbeck eprints PDFs and Gutenberg open fine (Radcliffe's thesis covers Butetown 1871–1939 and the 1919 riots).
- **PC search box (14 Dec):** header `.search-btn` carries a hidden `.sb-ph` placeholder; `src/extra.css` widens it into a box at `min-width:1000px and hover:hover` only, so phones keep the bottom-bar Search.
- **Bulk review fixes:** one script of exact `replace` pairs asserting count 1, EN+CY together (grep mutated Welsh forms); shared captions in `src/gallery_photos.py`; never edit a source mid-build.
- **Searched-question long read:** searched words in the title, first paragraph and `sumEn`; card in `kings_page()` (`wl-card`). Lloyd vols I–II djvu text gives page numbers from running heads.
- **Plan a Day Out (11–12 Dec):** `CADW_VISIT` keys `tour`/`exterior`/`closed`/`appt` (never auto-added); closed for now in `STATUS` (`src/visit.py`); winter-shut `HOURS[id] = (summer, (opens, 0, 0))`; duplicates → `ALIASES`; wrong interest `KIND_FIX`; `DECEMBER` alternatives; focus + `#vp-say` after changes; `<noscript>` fallbacks; `python3 tools/visit_check.py`.
- **Skills check:** merges this month that left SKILLS.md and the archive untouched (`git diff --quiet $h^ $h -- SKILLS.md notes/skills-archive.md`), then grep their key words.
- **Searched pages night run (14 Dec):** writers grow pages AND write their In Brief/FAQ in one pass (`/mnt/project-files/searched-pages/writer-prompt.txt`, keys = old file names via `routes.url_for`); then fresh checkers (`checker-prompt.txt`). A new In Brief for a page that already has a box in `src/inbrief.py` is ignored (setdefault): delete the old one. Plain titles: find `X · History of Wales` with no `:` and add a `T<n>` batch.
- **Guto'r Glyn by agreement:** whole poems in `poems=[]`, notes name the edition, cites end "used by agreement". Books box line: `src/author_books.py` (5th field `key` overrides scan key).
- **"I stood" lines:** `grep -rniE "when I (stand|stood|visit)|I have stood|Pan safaf|safais" src/ --include=*.py` (skip `src/library_texts`), rewrite as plain fact.
- **Install box on every PC browser:** `src/static/site.js`; test with `?install=1` and a spoofed userAgent.


**Added 10–11 Dec (full text archive lines 3434–3441)**
- **Cut Actions use (11 Dec 2026):** release check, 04:15 deploy, weekly email, audio and monthly fetches made by-hand only (release check timed out on every PR at 15 min: GitHub builds take 17–20). The PC does publishing, anniversaries, IndexNow and the email (`last-sent.txt` stops a second send); GitHub email backup needs `confirm: SEND` or a `test_to`. Check runs with `gh api repos/Tywysog85/historyofwales/actions/runs?per_page=50` and commit statuses (`/commits/<sha>/statuses`), since a green run can hide a red "Release check result".
- **Plan a Day Out:** walk-up sites drive to `PARK_AT` (coords from Nominatim `?q=...&format=json`); hill walks from a town get `DAYLIGHT` (`src/visitplan.py`).
- **Small fixes:** cy/404 links via `WP._cy_links`; Welsh credit links `cy/picture-credits.html`; `html.cite-on` before source buttons show; `html:not(.js) .rc-go` hides 3D buttons; Welsh text editions keep their own canonical and search address (`OWN_WELSH`, `src/welshpages.py`); `CY_ANCHORS` maps section ids; quiz `alt` clues (`PIC_ALT`, `FIRST_LABEL`, hand-written `alt` in quiz_weeks.json wins); search shortcuts `PIN` in `src/static/search.js`; 3D map labels need Welsh in both `text` and `canvas`.
- **Grow a page already topped up:** new `ADD["kind:key"]` in a `src/five_ten_<name>.py` (appended after the earlier top-up); reuse global cite keys.
- **Long read from a reader's question:** own keys plus reused global keys (regex `cites.S` first), e.g. `src/lr_wales_and_the_popes.py`. 'north Wales'/'south Wales' lower case, even in quotes (Ifan); 'gogledd Cymru'.
- **Search gaps (GoatCounter):** test on the live site with Playwright (`/`, fill `.sx input`, read `.sx-list a[role=option]`, block goatcounter); add entries or aliases in `search_index()` (build.py). Living authors: a place picture from their work, said in the caption.
- **Journals:** Archaeologia Cambrensis on archive.org `archaeologiacamb<YEAR>unse` (to 1886) / `...camb`; before 1875 count the UPPER-CASE running heads; papers as text PDFs from archaeologydataservice.ac.uk (`pdftotext -layout`); check Facebook summaries against the paper; describe maps in words. Lloyd vol. II and Tout's *Edward the First* djvu text for medieval facts.

**Added 9–10 Dec (full text archive lines 3427–3431)**
- **10 minutes = 2,185+ English words** (`read_time.minutes()` rounds words/230): sort grow lists by that. Visited-page check without a build: map addresses via `/sitemap.xml` parts, `curl` each page (urllib gets 403), count with `read_time.words()`; AI-crawler 404s via `curl -w %{http_code}`. New search titles: a `T<n>` batch at the end of `src/seo_gsc.py`.
- **Full build ~25 min:** run in the background with a 40-min limit and an `exit` line in its log; finish all edits first.
- **One page's shared note (Poets of the Princes):** `PAGES[id]` replace block after the `_WF.EXTRA` loop in `src/welshtexts.py`; one-off source in `src/proper_<name>.py` CITES. NLS scans: curl the deriv.nls.uk PDF, `pdftotext -f N -l N`.

**8 Dec and older short forms** (old books and papers, village pages, people batches, In Brief/FAQ, fact-checks, build checks, pictures, sources, new pages, look and speed, running the work): archive lines 3445–3468, "SKILLS.md short forms moved 12 December 2026"; build checks (audit_checks stops, reading times, IndexNow import loop, home search summary, UK date, book pages, long reads): lines 3473–3480.

**Ifan's 3D models**
- **Swap a revised model:** `add_recon.py` deletes `poster.webp` (copy it aside, `cp` back as `poster.webp`); re-copy his HTML right before (he re-saves). After a shrink (Glyndyfrdwy) `git rm` the old hand-made `model-data.N.bin` parts and set `mb=` in `src/recon3d.py`. Strata Florida-style viewers set views in `i(w)`: `fix_stops` has that pattern. Dinefwr stops test ~20 min (background).
- **Which models changed (PC):** `md5(html text)[:10]` of his `outputs/<id>.html` vs `var V = "…"` in `src/static/recon/<id>/index.html`; different = re-import. New stop words needing Welsh: compare `text:`/`name:`/`label:` strings in `app.js` with the json keys (8 Dec 2026).
- **3D tests on the PC without Playwright:** `npm i playwright-core` in `_work`, add `_work/node_modules/playwright/index.js` that launches `channel:'chrome'` (real GPU, minutes not 20), run `NODE_PATH=_work/node_modules node tools/recon_stops_test.js …`.
- **Welsh notes:** `tools/recon_cy/<id>.json` (keys = exact English, per text piece); check every changed stop text/paragraph has a key (grab up to the closing `"`), then `add_recon.py --cy <id>`; Welsh pages add `cy` to the viewer address (`R3D.JS`); leftovers at `/recon/<id>/index.html?cy`.
- **Wrapper fixes, never his model:** `add_recon.py` adds `NARROW` (buttons wrap, notes fit 320 px) and `TEXT_FIXES` on every import. A same-size edit+restore in one second leaves a stale `.pyc`: delete `src/__pycache__/<mod>*.pyc`.
- **Place page for a 3D model:** `src/places2.py` with the same id as `place=` in `src/recon3d.py`, text `src/place_long_palace_<id>.py` (in `PALACES`, `src/place_long.py`); 3D box and "full story" button appear by themselves. Box line "Best Viewed on a PC in Full Screen" / "Gorau ar Gyfrifiadur ar Sgrin Gyfan" above "About NN MB" (`place_block`); keep `mb` current.
- **Buttons step aside for 3D:** `src/recon3d.py` sets `html.r3d-in-view` while a `.rc-stage` is on screen (hides `.toc-pill`, `.to-top`).

Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md` (newest sections at the end: 12 Dec evening lines 3485–3493, 12 Dec moves lines 3445–3480, 11 Dec lines 3434–3441, 10 Dec lines 3427–3431, 9 Dec lines 3385–3395 and 3399–3424, 8 Dec lines 3304–3334 and 3337–3382, 7 Dec evening 3290–3301, 7 Dec afternoon 3251–3286, 6 Dec 3188–3248).
- **New place id (dams, 14 Dec):** grep `"<id>"` in `src/data.py` and `src/places*.py` first (build stops "written up twice"; Dinorwig's id is the Slate Landscape, so the power station is `electric-mountain`). Dated What's New lines naming several pages need a `GROUPS["date|link"]` list. New Commons pictures: `python3 tools/fetch_photos.py` now works from the cloud. Drop cites whose page says "adapted from Wikipedia".
