# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule, Ifan 10 and 24 Nov 2026): always, in every thread,** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 20 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

## Every skill by topic (where to find it)

One line per topic: **here** means a section of this file; anything else is an archive entry name (find its lines in `notes/skills-index.md`).

- **Domain, DNS, email address:** DNS at Cloudflare, 123-reg is only the registrar (here, Publishing); "Custom domain", "Email address" (ImprovMX in, Brevo out, one SPF line).
- **Publishing:** the PC publishes `main` every 2 h on the hour; publish at once with `schtasks /run`; IndexNow; stuck "git pull refused" (here, Publishing). Older: "Cloudflare Pages", "Publishing without GitHub Actions", "GitHub Pages via GitHub Actions", "Moving to a new repository".
- **The Mini-PC:** PC copy and its 6 PM update (here); jobs pushed from the cloud with `tools/pc_jobs.json` (here); scheduled tasks need a PowerShell line from Ifan ("Scheduled tasks on the PC: Ifan runs one line"); Remote Control for git and long runs; reading blocked sites through its built-in browser ("Reading blocked sources through the PC's built-in browser").
- **GitHub Actions and emails:** Actions off since 18 Nov; manual workflows only; `tools/tell_ifan.sh` for one issue on a real failure (here).
- **Readers and Google:** GoatCounter and Search Console numbers through PC jobs, weekly Monday report ("Reader numbers and the weekly Monday search report"); "Google Search Console", "Showing up in Google and Bing", "Google titles and descriptions", "Google Search Console warnings", "Checking page-not-found errors".
- **Addresses and the Menu:** `src/routes.py`, 301s, findable pages, the Menu groups (here); moving a section, the red "you are here" item ("Move a whole section to a new address", "Menu shows the section you are in"); "Old addresses forward to the new ones".
- **Building and checking:** `CARDS=0 python3 build.py`, Windows-safe code (here); five-minute build check ("Five-minute build check"); release check ("The release check"); phone screenshots through a local server ("Phone screenshots need a local server"); repeated wording, Cysill, LanguageTool (archive).
- **Writing pages:** the checklist (here); long reads, person, event, place, battle, saint and castle pages, five- and ten-minute top-ups (archive, "Moved from New skills"); sources beside claims ("Sources beside the claims"); no Wikipedia.
- **Pictures:** Commons, Geograph, old-book engravings, museum photos (here); tall pictures without black bars ("Tall pictures without black side bars"); "Photos from Wikimedia Commons", "Sharp pictures", "Copyright check and picture credits on every page".
- **Library and old books:** archive.org text and hOCR, two-scan votes, EEBO-TCP, Bavarian State Library OCR (archive, "The library…" and the book entries).
- **3D:** princes' courts in three.js and Blender, 360° pictures, stop pictures with `tools/court_stills.js` ("Llys Rhosyr in 3D", "More courts in 3D", "Photo-real courts in Blender", "3D tour pictures always match the 3D"); Ifan's own models with `tools/add_recon.py` ("Ifan's 3D reconstructions"); the home dragon and mountains (archive, "The opening screen").
- **Audio:** Welsh voices and Listen ("Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"); at most once a week.
- **Working with Ifan:** plain words, click-by-click steps, at most 3 helpers, one branch and PR per job, go live at once ("How Ifan works…", `CLAUDE.md`).

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours on the hour from midnight UK (00:00, 02:00, 04:00 …; was x:15 until 23 Nov 2026) when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- **The weekly email is sent from the Mini-PC too** (20 Nov 2026): task "History of Wales weekly email", Mondays 07:00 UK, runs `_work\email\weekly-email.ps1` (pull, `CARDS=0` build, `tools/weekly_email.py` to Brevo list 3 from `hello@historyofwales.cymru`; log `email.log`). Key: Windows user env var `BREVO_API_KEY` (restricted key "Mini-PC weekly email": Email campaigns All, Contacts Read; expires 20 Nov 2027 or after 90 days unused). Sends only on a Monday, once (`last-sent.txt`). Test to one address: `powershell -File _work\email\weekly-email.ps1 -TestTo you@example.com`. PC must be on and logged in. Python code must avoid Linux-only `strftime` codes like `%-d`.
- **IndexNow (Bing etc.) runs from the PC publish** (20 Nov 2026): after each upload `publish.ps1` runs `tools/indexnow.py <site> --state _work\publish\indexnow-sent.json`, which sends only pages whose fingerprint changed since the last good send (lists of up to 10,000; no state file = every page). Delete that file to resend everything. Result is in `publish.log` ("IndexNow: ..."). Key file `<key>.txt` at the site root (`INDEXNOW_KEY` in `src/seo.py`).
- **Publish stuck on "git pull refused"** (23 Nov 2026): the build writes `src/quiz_weeks.json` and `src/added.json` on the PC, and when main changes the same file the pull stops and nothing goes live. `publish.ps1` and `weekly-email.ps1` now run `git checkout -- src/quiz_weeks.json src/added.json` before pulling (commit those files to main as usual). If the site looks stale, read `_work\publish\publish.log` first.
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
- `deploy.yml` no longer runs on push: daily, and by hand. Since 18 Nov 2026 it publishes to Cloudflare only (the GitHub Pages copy, kept two days while the .cymru nameserver change spread, is gone, with `CNAME` and `.nojekyll`); IndexNow runs in the build job, after the upload (or on its own on the daily run).
- DNS records are edited at Cloudflare (dash.cloudflare.com → historyofwales.cymru → DNS); 123-reg is only the registrar. One SPF line only: `v=spf1 include:spf.improvmx.com include:spf.brevo.com ~all`. Archive: "Email address", "Custom domain".
- Changes are made on a `claude/` branch and published by merging a pull request into `main` (go-live rule: merge finished work straight away, then tell Ifan).

## Jobs on the Mini-PC instead of Actions (20 November 2026)

Scripts in `_work\jobs\` on the PC (not in git; `register-tasks.ps1` makes the tasks, log `jobs.log`). Each works in its own clone `_work\jobs\clone`, never in the PC copy. Only emails Ifan (Brevo test-send, `tell-ifan.py`) on a real problem, at most once a day per problem.
- **Daily 09:30 live check** (`live-check.ps1`): publish uploaded in the last 26 h, every page of the last published commit opens live (`tools/live_check.py`), and on Mondays that the weekly email went. Silent when all is fine.
- **Mondays 10:00 link check** (`link-check.ps1`): `tools/check_links.py`, commits `notes/link-report.md` to `main` when the broken list changes (replaces the GitHub issue). **Monthly**: `fetch_sources.py` on the 1st, `sites_fetch.py` on the 2nd, committed to `main` (`monthly.ps1`; retries the next 2 days).
- **Pictures, licences, sources from the cloud: ask the PC.** Fill the job's input file as before (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), then push `tools/pc_jobs.json` to your `claude/` branch: `{"branch": "claude/your-branch", "id": "new-text-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats` (GoatCounter), `search` (Search Console). Within ~20 min (PC on) the results are pushed to your branch with `tools/pc_jobs_done.json` (ok/FAILED per job); pull to see them. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. **Commons research: categories use up `max` first** (300 files), so the searches never run: put at most one or two small categories in a job, or a separate job for searches (five people, 23 Nov 2026).

## More picture sources when Commons has nothing (20 November 2026, Ifan agreed)

- **Geograph** (geograph.org.uk, CC BY-SA 2.0, credit the photographer): geograph.org.uk answers scripts with a Cloudflare challenge, so use its copies on Commons: a `research` search like `hastemplate:Geograph Harlech castle` (file names end `- geograph.org.uk - <id>.jpg`; author and licence come back as usual). Then use it like any Commons file.
- **Engravings from the library's old books** (pre-1900, public domain; credit "<book>, <year>"): `tools/book_pictures.py` (job `bookpics`). First ask for `"sheets": [{"ia": "<archive.org id>", "from": 0, "to": 59}]` (contact sheets, 20 pages each, labelled `n<leaf>`), look at them, then ask for `"cut": [{"ia", "page": <leaf>, "box": [left, top, right, bottom as 0-1 fractions], "name"}]`. `found.json` holds each cut's book, author, year and archive.org link. Turn a cut into site copies like a gallery picture.
- **Museum objects** (20 Nov 2026, Llyn Fawr): museum.wales is blocked from the cloud, but Amgueddfa Cymru gave many of its own object photos to Commons (CC BY-SA 4.0, file names `Amgueddfa Cymru - <what> - <number>.jpeg`). A `research` job on the site's Commons category (e.g. `Category:Llyn Fawr`) finds them; credit "Amgueddfa Cymru – Museum Wales". Remove `_research/` and `tools/pc_jobs*.json` before merging.

## Keep Actions runs low (18 November 2026)

GitHub switched Actions off for Ifan's account on 18 Nov 2026 after 2,300+ runs. Rules:

- Nothing runs on a push to a `claude/` branch. The release check runs only on pull requests to `main` (and by hand).
- **While Actions is off (since 18 Nov 2026) none of this runs: ask the PC instead** ("Jobs on the Mini-PC" above).
- Research and fetch workflows are **manual only**: push the request file (`tools/*_in.json`, `tools/*_request.json`), then start the workflow on your branch (GitHub tool `actions_run_trigger`, `method: run_workflow`, `workflow_id: <file>.yml`, `ref: <your branch>`). Batch the research into one run; keep `shards` small.
- Never add a `push:` trigger on `claude/**`. Every new workflow gets `workflow_dispatch` and a `concurrency:` group.
- Push commits in batches, not one at a time.

## Emails from GitHub: only real problems (17 November 2026)

- Ifan switched off Actions emails. Only `deploy.yml`, `live-check.yml` and `weekly-email.yml` tell him about a real failure, by opening ONE GitHub issue assigned to him with `tools/tell_ifan.sh "Title" "Plain words" [log]` (needs `issues: write` and `GH_TOKEN`). Whoever fixes the problem closes the issue.
- Every other workflow has `continue-on-error: true` on every job, so look at the jobs or the log, not the run's colour. New workflows follow the same rule.
- The release check never ends as failed. Its real result is the **"Release check result"** commit status on the commit or PR; the daily tidy's auto-merge must check that. Run it locally: `CARDS=0 python3 build.py`, then `node tools/release_check.js _site release-shots`. Archive: "The release check".

## Building

- Plain HTML, CSS and JS, no framework. `python3 build.py` reads `src/` and writes `_site/`. `CARDS=0` skips the share pictures (much faster). `SEO_OFFLINE=1` skips the live look-up. The README table says which file holds what.
- **Build what you changed, not the whole site over and over.** One build plus a look at the pages you changed is enough; the build itself checks every link and that every page can be found.
- Bilingual: `bi()` in `build.py` writes `.l-en` and `.l-cy` spans; Welsh dates use CC/OC.
- `build.py` must also run on Windows (Ifan's PC copy builds itself): no `fork`, no `%-d` in `strftime`. Builds must give the same page every time: use `zlib.crc32`, never `hash()`.

## Page addresses and finding pages

- Pages are named `person-x.html` inside the build; `src/routes.py` (`relocate()`) moves them to `/en/people/x`, `/cy/pobl/x` etc. at the end and rewrites every link. In scripts use `hcRoute("event-x.html")`. A Welsh slug goes in `CY_NAMES`. Never put an old `.html` address inside the site.
- Old addresses get server-side 301s from `redirects()` in `src/routes.py` (the `fwd` lines in `build.py`). Check monthly on the 15th; remove when fewer than 10 a day ask for old addresses (Ifan's rule). Archive: "Old addresses forward to the new ones".
- **Every page must be easy to find** (Ifan's rule). `findable()` stops the build if a page has no link in from its own language, is more than 4 clicks from home, or a section's list page is missing from the Menu (`NAV_GROUPS`) or footer (`explore = [` in `build.py`). Link every new page from its section page and a related page or two.

## Adding content: the checklist

- Read `EDITORIAL.md` before writing any text, and `STYLE.md` before changing the look.
- New history content that goes live gets a line at the top of `NEWS` in `src/whatsnew.py` (history only, with a picture).
- Sources beside the claims (`[[cite:key]]`, `src/cites.py`) and a reference list on every content page. **Never cite Wikipedia**: the build prints a WARNING for any new Wikipedia source; fix it before merging. Archive: "No Wikipedia sources".
- A real picture on every page (`src/pictures.py`); a new person needs a `PERSON_PHOTOS_MORE` line in `src/photos2.py`. Photos from Wikimedia Commons with credits.
- A new long read goes in `STORIES` (`src/features.py` or its own file), and needs a `STORY_SUBJECTS` line in `src/related.py`. Archive: "Where a new long read shows up".
- Whole cards are links: class `wl-card` on the card, `wl` on its link, and no "Read more", "Read →" or "Source ↗". Archive: "Whole cards are links".
- No repeated wording on cards: `python3 tools/check_repeats.py`.
- The twelve ages: `src/ages12.py` is the last word.
- Welsh text is checked with Cysill on Ifan's PC (archive: "Checking the Welsh with Cysill").

## Ifan's PC copy

`D:\Website\historyofwales.cymru` is a real Git clone that updates itself daily at 6 PM UK (18:00) (scheduled task, `_work\daily\update-historyofwales.ps1`, log `_work\daily\daily.log`). Work folders on the PC go in `_work\` inside it (git-excluded) and are deleted when finished. Git work on the PC needs a Remote Control session. Git worktrees go in `_work\` too, never beside the clone; the tidy removes any leftover `D:\Website\_wt-*` worktree whose branch is merged and has no unsaved work (`git worktree remove <path>`, then `git worktree prune`). Archive: "Keeping the PC copy updated and tidy".

---

## New skills

- **"Welsh" for Google beside Cymraeg** (26 Nov 2026): `src/cymraeg_rule.py` no longer turns "Welsh" into Cymraeg in `<title>` and meta descriptions (`head_text` adds "(Welsh)" to one that only says Cymraeg/the Cymry, within 66/160 characters), and `fix_html(..., first=True)` makes the first "Cymraeg" and "the Cymry" in a `<p>` inside `<main>` read "Cymraeg (Welsh)" / "the Cymry (the Welsh)". The build log line "'Welsh' for Google" gives the counts. Cymraeg pages untouched.

Add new entries here (newest at the bottom, at most 6 lines each).

### Age pages to ten minutes, and pictures in top-ups (26 Nov 2026)
Age pages: append ROMAN_EN/ROMAN_CY-style lists in `src/ages_gsd.py` (it adds them to `ages9.<AGE>` story once, guarded); sources go in a five_ten_* file with `ADD = {}`. Age stories use `paras()`, so no `!! <id>` pictures there. On person/event/place top-ups, `!! <gallery id>` lines (same in en and cy) become in-text pictures. Use only ids from gallery_photos.py that aren't on the page yet.

### Daily check: which visited pages to measure (25 Nov 2026)
GoatCounter's `pages` list covers 30 days and Search Console's covers the week, with no per-day page split, so the daily check measures the union of both (about 480 paths; ~385 are content pages) after one build. Merge them into `{path: count}` and measure the English twin of each (/cy/ via `routes.SECTIONS`). The build takes about 25 minutes; start it while the PC fetches. Top-ups go in `src/five_gsc<ddmm><a-c>.py`, titles in the next `seo_gsc.py` batch.

### Six more of Ifan's 3D models at once, and a group for abbeys (25 Nov 2026)
- Stage `<id>.html`, `<id>-preview.jpg` and `website-embed.txt` from each `outputs` folder in one call, write each `RECONS` line first (title, card, two paragraphs in "I", sources from the embed file), then run `tools/add_recon.py` for each; it now prints how many stop fixes it made.
- His 25 Nov viewers set the stop view in other ways: `fix_stops()` also wraps the fov in `__hwStop()` (wider phone view only for stops his code leaves alone) and turns the land check off before every jump (`X.updateProjectionMatrix(),X.position.copy(`). Caerphilly pulls back on phones itself, so 2 fixes there is right.
- `group="abbey"` / `group="ancient"` in `RECONS` puts a model under "Abbeys in 3D" / "Ancient Sites in 3D" on courts.html (Ifan split them); Ifan's Dinefwr took /en/3d/dinefwr, so the older tour moved to /en/3d/dinefwr-tour (`PAGE_OF`, `pname()` and group "tour" in `src/courts.py`) . Since 25 Nov (Ifan) Wales in 3D shows only his own models in the "… in 3D" groups, and every other 3D page (Llys Rhosyr, the courts, Dolwyddelan, the older Dinefwr) under "Walk-Through Tours" at the foot (`courts_page` in build.py). Town pages show nearby models (`R3D.near_cards`, 10 km).
- Sycharth (25 Nov evening) is `group="court"` ("Courts in 3D", just under the castles); the older Sycharth tour moved to /en/3d/sycharth-tour the same way as Dinefwr (`PAGE_OF`). His Sycharth had no `website-embed.txt`: the sources are the links in the viewer's own notes.
- Test copies: `python3 tools/recon_test_copy.py <id> <dir>` adds `window.__h` for `tools/recon_stops_test.js` (which now finds any `button[data-view]`).

### A tap-to-read map of place-names (25 Nov 2026)
- `src/namemap.py` makes `town-place-name-map.html` (/en/towns/place-name-map, /cy/trefi/map-enwau-lleoedd): the towns.html rows (`town_rows()`), word boxes from `namemeaning.words_html`, one hidden card per place shown by a small script; word buttons from `ELEMENTS` (shown when 2+ places use the word).
- Dots in an SVG must not be `<a>`: the site's click script reads `a.href.split` and SVG links break it. Use `<g tabindex="0" role="button">` with click + Enter/Space.
- Sources for word meanings: Thomas Morgan, *The Place-Names of Wales* (1912), full text on archive.org (cu31924028086621); cite chips link straight to the page (`/page/N/mode/1up`). Never quote his lines that say "Celtic".
- Local check: serve `_site` on 8765 and open the `.html` file (the plain server does not add `.html`).

### English searchers shown the Cymraeg page (24 Nov 2026)
- Search Console "Pages" shows which address Google gave a search: "port eynon" went to /cy/trefi/port-eynon, so English searchers saw Welsh and never clicked.
- Fix: every sitemap row now lists its English/Cymraeg twins (`xhtml:link hreflang`, `seo.sitemap`), a second signal beside the page's own hreflang links; then "Request indexing" for the English page in Search Console.
- Zero-click searches: put the searcher's words and the page's best-known sights first in the title (`T3`/`D3` at the end of `src/seo_gsc.py`).
- Daily visited-pages 5-minute check: scheduled task "Daily 5-minute check of visited pages" (25–29 Nov); helper brief in project files `google-pages/five-topup-brief.md`.

### Topping up pages the five-minute files can't reach (25 Nov 2026)
- `src/five.py` covers person/event/place/town/battle/book/legend/realm/saints/trail. Topic, visit, age and Mabinogion pages take extra prose from small hooks: `ref_topics_gsd.py` (MORE_GSD), `visit_gsd.py`, `ages_gsd.py`, `mabinogi_gsd.py`; their sources sit in a `five_*.py` with `ADD = {}` so cites resolve.
- Bing reads `<meta http-equiv="content-language">` (now on every EN and CY page, `src/welshpages.py`) more than hreflang.
- Measure many searched pages at once: map `/cy/<folder>/` to its English twin with `routes.SECTIONS`, then `short_reads.words`.

### Dates in `<time>`, and "Cymraeg" never as "Cymraeg-language" (25 Nov 2026)
A bare `<time>` must hold only a machine date, so `src/timetag.py` (run in `write()`) turns each into `<time datetime="1282">` for a plain AD year, else `<span class="tm">`; `fix_css` makes every `time` selector also match `.tm`, so nothing looks different. Write `<time>` as before.
`src/cymraeg_rule.py`: "Welsh-language X" → "Cymraeg X", "Welsh-medium education" → "education in Cymraeg", "Welsh-medium school" → "Cymraeg school"; the build log lists any "Cymraeg-language"/"Cymraeg-medium" left. Put a publication's exact title in `<cite>` so the rule leaves it alone.
The home page language redirect only runs on the bare home address and goes to /cy/ (never string edits on other addresses, which made /cy/cy/).

### Seventh site check fixes (25 Nov 2026)
- CSS a script draws (word of the day in `src/welsh.js`) was cut by the unused-CSS shrinker: list such scripts in `late` in `build.py` `shared_assets()`.
- `titlecase.name_words()` keeps ferch/ap/ab small in every `<title>` (run in `seo.tidy_title`), hand-written ones too.
- Card pictures: `TH.thumb(rel, 400)` makes a 600 x 400 copy at build; `PX.card_img(..., small=True)` gives only the 600 px copy.
- 3D viewers: `tools/add_recon.py` adds `CY_JS`: Welsh buttons when opened from a `/cy/` page (or `#cy`).
- Library scan note (`scan_note`) now shows on parts with 4+ garbled words.

### Welsh names for castle sites (25 Nov 2026)
Sites in `src/castles_data.json` with only an English name get a hand-made `cy`: the standard Welsh place name where one exists (Rumney → Tredelerch, Bishopston → Llandeilo Ferwallt, St Lythans → Llwyneliddon), with the kind of site in Welsh (motte/mound → tomen, ringwork → cylchfur, moat → ffos, tump → twmpath, manor → maenor, tower house → tŵr-dŷ). Proper names with no Welsh form stay as they are. `tools/castles_from_wikidata.py` keeps these when it makes the list again.

### Five-minute batches back to back (26 Nov 2026)
- Queue: `queue5` rows minus done batches, filtered by `src/short_reads_known.txt`, skipping pages other threads hold (their lists in project files). 45 pages a batch, 3 helpers × 15.
- Agent `isolation: worktree` fails when the shell sits outside the repo: make `git worktree add -B five-bN<x> ../wt-bN<x> origin/main` by hand and point each helper at its folder. Helpers start from main and merge nothing.
- Each batch's What's new line needs a link no other line uses, plus a `GROUPS[link]` list of its pages (`src/whatsnew.py`), so What's new shows them.
- Measure with `short_reads.words()` after one build; commit the trimmed `short_reads_known.txt` (on a merge conflict take main's copy, rebuild).
- About 1M tokens (~2% of Ifan's weekly usage) per 45-page batch.

### Lloyd's History of Wales as a full text, and order of ten-minute files (26 Nov 2026)
- The cloud can fetch Lloyd vol. II whole: `curl -sL -o lloyd2.txt https://archive.org/download/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt` (scratch folder). `grep -n "^6[0-9][0-9]  HISTORY"` gives page lines; read only those pages. Cite with a page range and a note in Lloyd's own words.
- `five_ten_*.py` files load in name order and each adds after the last: name a later top-up so it sorts after the earlier one (`five_ten_e…` after `five_ten_d…`), or insert paragraphs into the earlier file before its closing line.
- Cymraeg runs about 7% fewer words than the English: aim the Welsh at 2,250+ so the `/cy/` page passes 10 minutes too.

### Books and Authors: shelves, extra books, Cymroglyphics box (26 Nov 2026)
- The main page shows each period shelf as a card (`shelf_cards()` in build.py); the books themselves are on `books-and-authors-<shelf>.html`.
- Add a book with no page yet to `SHELF_EXTRA["<shelf>"]` at the end of `src/refs2.py`; an author note goes in `src/authors.py` (`shelf=`).
- The Cymroglyphics box lists every shelf book sold in that store (`SHOP` in `src/cymroglyphics.py`; a value can be a full URL when the product number is unknown).

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Ten-minute top-ups for single pages (26 Nov 2026)
- Write the new chapters in a scratch text file split by `=== kind:key` lines, EN and CY with the same number of lines, then turn it into `src/five_ten_<batch>.py`; five_ten files add to the end of a page another file already topped up.
- Measure with `short_reads.words(open(built_page).read())` (it takes the HTML, not a path); 2,200 English words = 10 minutes.

### Site-wide wording sweep (26 Nov 2026)
- To make one fact read the same everywhere (e.g. "Cymraeg grew from Brittonic, the language of the ancient Britons"), grep `src/` for the old phrasing in EN and CY, list each sentence first, then replace with a short script that asserts each old string occurs once.
- Leave historians' words inside quote marks as written; change only paraphrase. Ask Ifan before changing a second, related fact (he kept the Cymry wording as it was).

### Ten-minute stories below hub pages (26 Nov 2026)
- A section or list page (cards at the top) gets a flowing story BELOW its cards: add `READS["page.html"] = dict(en=[...], cy=[...])` to `src/hub_reads.py` (same `## `, `!! gallery-id`, `[[cite:key]]` lines as top-ups); `hub_read(name)` in build.py adds it. Wired for the `explore-*` section pages (src/refpages.py) and `onthisday.html`.
- Reuse existing source keys: `python3 -c` over `cites.S` (search titles and notes, skip `-wiki` and `-cy`, which are Wikipedia/Wicipedia) and read each note before citing.
- The home page is never made a ten-minute read (Ifan, 26 Nov 2026).
### Long reads (story pages) to ten minutes (26 Nov 2026)
`five.adds()` has no "story" kind, so a long read (story-*.html) is lengthened in its own module (`src/tryweryn.py`, `src/mac.py`): insert the new paragraphs into `pEn` and `pCy` at the same index (the two lists run in step), new sources in a `five_ten_*` file with `ADD = {}`. Set the story's hand-written `mins=` to the real count (words ÷ 220). Measure with `short_reads.words()` on the built page. DWB and Daily Post pages can be fetched from the cloud with curl; Commons cannot, so pictures must be gallery ids already in `gallery_photos.py`.

### Check one page's read time fast (26 Nov 2026)
After a build, `python3 -c "import sys;sys.path.insert(0,'src');import short_reads as s;print(s.words(open('_site/en/long-reads/epynt.html').read()))"` gives the counted words (÷220 = minutes; 2,200 = 10 min). Long-read Google titles go in `src/seo_gsc.py` T/TC as `"story-<id>.html"`; keep under about 60 characters or Google cuts them.

### The Myvyrian Archaiology prose, chunk by chunk (26 November 2026)
- `make_myvyrian.py` (see `notes/skills-archive.md` via the index): `blocks_prose` reads the prose; a line set in from its neighbours opens a paragraph, notes are smaller than the page's commonest type size, English paragraphs skip the Welsh Mender (`EN_FIX` instead). Add page ranges to `PROSE_PAGES` and parts to `PROSE_PARTS`, then rerun `vote_slips.py ... --freq`. Done: pp. 383–431 (Triads, Bonedd y Saint).

### Local history society pages as sources (26 Nov 2026)
Village history societies often put their whole printed guide online (e.g. llangammarchhistory.co.uk, from *Llangammarch Wells Past and Present*, 2000): rich, first-hand memories, fetchable from the cloud with `curl -A "Mozilla/5.0"` and a `<p>`-stripping one-liner. Cite the chapter's author and the book. Check old cite URLs while there: a lapsed local domain can be taken over by spam (llangammarch.wales was); point the cite at a `web.archive.org/web/2024/<url>` copy.

### Kilometres to miles across the whole site (26 Nov 2026)
A script turned about 500 written-as-numbers distances into miles (km × 0.621371; under 10 miles to the nearest half, else whole), choosing "miles" or "milltir" by the words of the string around it ("1 filltir", "2 filltir"); "X km (Y miles)" kept Y only; km² went to square miles. About 180 written in words ("tua dau gilometr" → "tua milltir", "dri chilometr" → "ddwy filltir") went through a hand-made table that keeps the Cymraeg mutations.
Distance buttons (History Near You in `app.js`, castle map, town pages `_km`, ley lines, the map game) now show miles. `src/miles_rule.py` stops the build on any km left in `src/`.

### Add a new town page (26 Nov 2026)
Four places: a `T(...)` line in `src/ref_towns.py` (with geo), a short `LONG["town-<slug>"]` entry and a PEOPLE line in `src/town_long_mid.py`, a picture in `src/town_pics.py` (`'p:<person>'` reuses a person's picture). Then a `five_ten_*.py` top-up `ADD["town:town-<slug>"]` brings it to 10 minutes; the build stops if the top-up comes before the LONG entry exists.

### Old books as sources (26 Nov 2026)
archive.org gives the plain text of public-domain books: `https://archive.org/download/<id>/<id>_djvu.txt`. Grep it for the facts and quotes you need, cite the book's archive.org page, and quote old spelling exactly as printed.
- Myvyrian chunk 2 (26 Nov): Brut G. ab Arthur, pp. 476–554, 7 parts. A prose part with no titles begins by page (`brut-*` ids); long paragraphs parted with make_tysilio's `split_long`. The notes on the Bruts (pp. 555–601) are all small type and are left out.

### A number counted at build time on the home page (26 Nov 2026)
The home page's page count (`__NPAGES__`/`__NPAGES_FMT__` in `src/head.html`) is filled in `build.py` straight after `WP.split`, when both languages exist: every `.html` page with `<main`, not 404, not noindex (the Google/Yandex check files are static copies, never counted). The build prints "Pages on the site: N". To check the split by hand, count `_site` html files under `cy/` and outside it. Home layout for the computer view on phones (641–1099 px) lives at the end of `src/v6.css`; measure with Playwright at 980x1650 (Ifan's phone in desktop view) as well as 1920x1080.

### Commons file names and licences from the cloud, through Ifan's PC browser (26 Nov 2026)
Commons blocks the cloud, but the built-in browser on Ifan's linked PC reads its API: navigate to `https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&format=json&srprop=&srsearch=<words>` to find files, then `...&prop=imageinfo&iiprop=size|extmetadata&titles=File:A|File:B` for size, artist and licence, and read it with `get_page_text`. Put the checked names in a long read's `figs` (hotlinked through Special:FilePath until the PC fetcher copies them). Cromwelliana (olivercromwell.org PDFs) and archive.org `_djvu.txt` texts fetch fine with curl.
