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
- **Pictures in the text on any kind of page** (25 Dec 2026): `src/page_pics.py` PICS[page] = (English phrase, Cymraeg phrase, `fig(...)`) puts each picture straight after the paragraph holding its phrase, on long reads, towns, ages, battles, places and people alike, without touching the page's own file; the build stops if a phrase is missing or stands twice. A 429 from upload.wikimedia.org carries `retry-after: 600`: wait the full ten minutes, since asking again sooner only brings 330 px copies.
- **Bartrum's WCD as one text file** (24 Dec 2026): archive.org serves A Welsh Classical Dictionary as a single ~2.6 MB djvu.txt; download once and `grep '^NAME'` for entries (cite keys can add `#from=` anchors). maryjones.us now shows a bot check and canmore.org.uk is blocked from the cloud.
- **Welsh recipes and food history** (24 Dec 2026): museum.wales blocks the cloud, but the same Welsh Fare recipes by Minwel Tibbott are open on People's Collection Wales (`/story/513776`, one item a recipe, `/items/<id>`). Recipe pages: `src/lr_welsh_recipes.py` (amounts as `||` rows, method in our own words, never the source's sentences or photos); allergens and oven heats are part of the second fact-check.
- **Reading a long phone screenshot** (24 Dec 2026): a 270×7235 GoatCounter capture is unreadable whole; cut it into 900-px strips with PIL and upscale each 3× (`crop`, `resize(LANCZOS)`), then read the strips one by one.
- **Check a site search without a build** (24 Dec 2026): serve `_site` on a port, open any page in Playwright, wait for `window.HCsearch`, then `await HCsearch.find('words')` returns the ranked results (`t`, `u`) exactly as the search box shows them.
- **Monument page age (24 Dec 2026):** a page's age in the breadcrumb comes from the era in its PLACES row (`src/ages12.py` place_era): prehistoric monuments "ancient", early medieval stones and crosses "saints", later crosses "medieval"; "ancient" with no BC year falls into Bronze and Iron Age Britons. The loaders in place_long.py, photos.py and places2.py now read monuments files 01–399.
- **Red Book prose pages, full text** (24 Dec 2026): pages with no printed text (red-*) can be grown from the Welsh Prose 1300–1425 transcriptions, `rhyddiaithganoloesol.caerdydd.ac.uk/en/ms-page.php?ms=Jesus111&page=<folio>` (folio, column and hand of every piece in `tei-header.php?ms=Jesus111`), and Rhys and Evans's Red Book texts (1887 Mabinogion, 1890 Bruts, archive.org) marked by column.
- **Daily Facebook-subject pages** (24 Dec 2026): three writers (2–3 pages each), then two separate checkers, then one wiring script. Wikimedia answers "429" unless the width is a listed size (330, 500, 960, 1280): ask again a few minutes later, and never keep the 330/500 copy. Old mounted prints: crop the photograph out of its white card before saving.
- **Batch file names** (24 Dec 2026): two threads can pick the same faq_/inbrief_ name on one day (fb24a). Use your own prefix (daily Facebook subjects: `fbs<day>`).
- **Welsh “a’r”, “i’r”, “o’r” in English headings stay small** (24 Dec 2026): `src/titlecase.py` NAME_SMALL now holds them, so “Buwch a’r Llo” no longer becomes “Buwch A’r Llo”. Add any other apostrophe Welsh small word there.
- **Writers outside the build** (22–24 Dec 2026, In Brief/grow nightly): helpers write in their own detached worktree (`/home/user/wt-<batch>`) or a staging folder, never in the main repo's `src/`, because a running build imports every `inbrief_*`/`faq_*`/`woven_*` file it finds; copy the checked files in just before the build. On a `src/page_keep.tsv` merge conflict take main's copy (`git show FETCH_HEAD:src/page_keep.tsv`). `tools/page_lines.py` now takes about 3 minutes a call: run it in the background. library.wales refuses automated fetches (403); use Gwenogvryn Evans's Report on archive.org instead.
- **short_reads_known.txt on a merge conflict** (23 Dec 2026): keep main's list and drop only the pages your own build took off (lines in main but not in your branch's built copy); never take a page off by hand. Two Benfras pages taken off by hand stopped main's build (PR 1915). Script: /tmp/resolve.py pattern (intersection of MERGE_HEAD and HEAD).
- **Cite keys: hyphens only** (24 Dec 2026): `[[cite:x]]` names may hold only small letters, figures and hyphens (`src/source_checks.py` GOOD regex); a key like `poa_cadw-light` makes the build stop with "BROKEN SOURCE MARKERS". Tell writer helpers so.
- **Top-ups on woven pages** (24 Dec 2026, saints): a page in `five.WOVEN` shows only its woven text, so a paragraph added to the base LONG never appears. Test with `python3 -c "import five; print('person:<id>' in five.WOVEN)"` and add to the `woven_*.py` file that holds `WOVEN["person:<id>"]` instead.
- **Commons pictures when the cloud gets 429s** (23 Dec 2026, monuments): in the PC browser on commons.wikimedia.org, fetch each `imageinfo` thumburl (iiurlwidth=1000), draw it on a canvas, keep `toDataURL('image/jpeg',0.8)` as `name\tdataurl` lines in `window._all`, then return `'CHUNKn|'+window._all.slice(...)` in 240,000-character pieces (pad the last with `~` so it is saved to a file too); join the saved pieces in order, base64-decode, then make the webp pair. On a `src/whatsnew.py` merge conflict, rebuild it from `origin/main` and re-insert this job's entries; on a `src/photo_files.json` conflict, take the union of `git show :2:` and `:3:`.
- **Latin death notices, year by year** (23 Dec 2026): the Welsh Chronicles Research Group's Annales Cambriae texts (E text PDF at `croniclau.bangor.ac.uk/documents/`; B text as archive.org item `ac-b-first-edition`) give the first-hand entry for princes' wives and daughters whom the Brut leaves out (`src/person_long_gr.py`).
- **Search: family-tree words and unfinished names** (23 Dec 2026): `src/static/search.js` reads verch, vch, verz… as "ferch" (`FERCH`), ap and ab as one word (`AP`), and matches a slip in a half-typed name to title words (`begun()`). Add a new spelling there and a case in `tools/search_test.js`.
- **Own hero caption on a shared photo** (23 Dec 2026): a PAGE "c:" hero takes its caption from `EXTRA[file]`, so a reused photo shows the first page's caption (Jim Sullivan showed Steve Robinson's). Give the new page its own `EXTRA` under the other spelling already in `src/photo_files.json` (e.g. `Cardiff_Arms_Park_(25551339775).jpg`) and point PAGE at that.
- **Geograph search without a key (23 Dec 2026):** `syndicator.php` now answers "API Key Required. Grace Quota Exhausted"; use `https://api.geograph.org.uk/api-facetql.php?select=id,title,realname,wgs84_lat,wgs84_long&match=<place>` (lat/long come back in radians), then `api/photo/<id>/?output=json` for details. The Geograph web pages show a security check to curl from the cloud, so check photos by eye.

Added 23 Dec (cartoons pages):
- Writing a page as (English, Cymraeg) pairs, `_T = [(en, cy), …]` then `P_EN`/`P_CY` from it, keeps the two languages level (`src/lr_jerry_the_tyke.py`).
- Wikimedia answers the cloud with 429 and `tools/fetch_photos.py` then keeps a 330 px copy: send photos to the PC (`tools/pc_jobs.json`, `photos`, with `git add -f tools/photos_wanted.txt`) and check the sizes that come back.
- The PC `photos` job builds the site first, so a new `c:` page-top picture needs its `EXTRA` entry in `src/pictures.py` before you push the request; `FETCHING_PHOTOS=1` in the cloud lets a trial build finish while the pictures are still coming, but do not commit its `src/page_keep*.tsv`: they hold the pictures’ temporary Commons names, and the real build then stops on "picture gone".

- **Sycharth swap, 23 Dec evening** (138 MB, 7 parts): `recon_test_copy.py` and `recon_poster.js` now work on his viewer unaided. Before a swap, list his `name/label/text` strings and map words against `tools/recon_cy/<id>.json`; open the test copy with `?cy#cy` to read the Welsh notes, map and gate button.

- **Glyndyfrdwy swap, 23 Dec evening** (223 MB, 12 parts): doubt words in his notes go in `TEXT_FIXES` (`tools/add_recon.py`) with the Welsh under the corrected English; a hidden view can open from the address (`#lodge-hearth`, inside the lodge), so look at it too.

- **Checker cut a line, build says "source X gone"** (23 Dec 2026): when a second check removes the only sentence citing an old key, add that key to another sentence the same source backs (e.g. `b3b-wcd-cyngen` on Nest marrying Merfyn) instead of an approval line.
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
- **Five savings (8 Dec 2026, Ifan, standing):** the SAVING line, pasted into every scheduled task prompt (and into every send_later a run books for itself): "SAVING (Ifan 8 Dec): one build, then test, open and fact-check only the pages this run changed (no whole-site checks); briefs one page, on disk in /mnt/project-files/<job>/; pictures, photos, audio, research fetches and stats go to the PC job queue (tools/pc_jobs.json); one PR; resolve the thread when the work is live." Combined night run: Library, Welsh Journals and Epynt stories share the Epynt task at 1:25 AM (same order, one build/PR). The PC has no build job: builds stay one per job in the cloud.
- 16–17 Dec short forms (helper prefixes, 25-min build, retiring 3D tours, Menu moves, Cymraeg labels and dates, cloud sources, Cloudflare Redirect Rules, photos project, audit prompt): archive lines 3779–3789.
- 15–16 Dec short forms (home description, live check, Commons, blocked sites, remedies, in-text pictures, money, redirects, page sets, night pace): archive lines 3744–3755.
- 17–20 Dec short forms (keep_info and texts guard, measuring scripts, gallery ids, home flag and land, word counts, Timeline, 3D stop fix, woven EN/CY pairs, Facebook-ready check): archive lines 3862–3877.


Full wording of every entry: `notes/skills-archive.md`, found through `notes/skills-index.md`. Newest sections at the end: 17–20 Dec short forms lines 3862–3877; 23 Dec evening lines 3793–3858; 16–17 Dec short forms lines 3779–3789; 22 Dec evening lines 3759–3775; 15–16 Dec short forms lines 3744–3755; 21 Dec evening lines 3719–3740; 20 Dec evening lines 3713–3715; 19 Dec evening lines 3698–3709; 18 Dec evening lines 3686–3694; 17 Dec evening lines 3669–3682; 16 Dec evening lines 3660–3665; 16 Dec midday lines 3630–3656; 15 Dec evening lines 3601–3625; short forms moved 15 Dec (14 Dec evening, 13–14 Dec, 10–12 Dec, 9–10 Dec, 8 Dec and older, Ifan's 3D models, old "Commons from the cloud") lines 3541–3598; 14 Dec late 3535–3537; 14 Dec 3498–3532; 12 Dec evening 3485–3493; 12 Dec moves 3445–3480; 11 Dec 3434–3441; 10 Dec 3427–3431; 9 Dec 3385–3424; 8 Dec 3304–3382; 7 Dec 3251–3301; 6 Dec 3188–3248.
