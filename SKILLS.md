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

- **Today's picture, quiz and daily edge cases** (27 Nov 2026, twelfth site check): when no anniversary falls today, `today.html` and its picture say "Coming up" / "I ddod" with a note, never "On this day" (`site_checks` stops otherwise); Copy says "Copied" only after the copy worked. `weekly.js` finishes a go with all answers saved if the page reloads before "See my score". The daily page carries 60 days of fixed puzzles and the build stops under 30; after midnight a finished old challenge shows "Start today's challenge"; a win is read out as "Solved in N guesses". `cymraeg_rule` leaves "edited/translated/printed/read/copied the Welsh" alone (a text, not the people).

- **Library pages: honest labels, search, scan links** (27 Nov 2026, twelfth site check): `library.sub_lines()` makes a part's description (Welsh-only books never say "beside the English"; book `transEn`/`transCy` say a translation is coming); book `headEn`/`coverEn` replace "in full" with a "What is here so far" box; chapter `scan` = [archive id, leaf, "pp."] links the printed page (leaf = page + 37 in Myvyrian Div. III); `titleEn` shortens a long tab title; English paragraphs in a Welsh column get `lang="en"` automatically (`_english()`). `library.search_items()` puts every book and part in search.json; `site_checks` stops on a part missing from search or a false "beside the English".
- **Mending a two-column scan** (27 Nov 2026): when OCR runs the two columns line by line ("…institutes | the conclusion of…"), fetch the page image `archive.org/download/<id>/page/n<leaf>_w1600.jpg`, crop it with PIL, read it, and rewrite the paragraphs; move part-break fragments (a proverb's last word, "Catwg Ddoeth ai Cant.") into the part they finish, keeping chapter ids.

- **A text rule must be safe to run twice** (26 Nov 2026): build.py runs `cymraeg_rule.fix_page` twice (again after the source notes), which made "Cymry (the Cymry (the Welsh))" on 1,301 pages. Now `fix_text` hides the "(Welsh)" / "(the Welsh)" it added before its rules run, and a page that already has one gets no second. `CYR.check(pages)` stops the build on a bracket inside a bracket or "in the Cymry of …" for the language. Test any new rule with `fix_page(fix_page(x)) == fix_page(x)`.
- **Daily challenge has a fixed puzzle per date** (26 Nov 2026): `src/dailyfix.py` writes `src/daily_schedule.json` (date → "year|English title"), never rewritten, and gives `daily.html` the puzzles for a few days either side of the build (`PLAY.DAY`); a saved attempt keeps its own puzzle (`st.ev`). Correction emails are made per page in the HTML (`about.fix_report_links`).
- **"Welsh" for Google beside Cymraeg** (26 Nov 2026): `src/cymraeg_rule.py` no longer turns "Welsh" into Cymraeg in `<title>` and meta descriptions (`head_text` adds "(Welsh)" to one that only says Cymraeg/the Cymry, within 66/160 characters), and `fix_html(..., first=True)` makes the first "Cymraeg" and "the Cymry" in a `<p>` inside `<main>` read "Cymraeg (Welsh)" / "the Cymry (the Welsh)". The build log line "'Welsh' for Google" gives the counts. Cymraeg pages untouched.
- **Mending garbled Library scan words safely** (27 Nov 2026, tenth site check): `python3 tools/library/mend_garbles.py [--dry]`. English column: a word with a stray bracket ("y)lace", "ha(l", "L)amascus") is tried with the usual scan swaps (y)/i) → p, (l/(i → d, (j → o, V) → B, I)/L)/J) → D, c → e) and changed only if the result is 4+ letters and printed 5+ times elsewhere in the Library's English (the corpus is the dictionary). Welsh column: only doubled words with a scan mark ("gwyrdd^vyrdd" → "gwyrdd"); old spelling never changed. One-off certain fixes go in its `HAND`, doubtful ones in `SKIP`. Keeps each JSON file's own indent. The rest keep the "uncorrected scan" note (`scan_note`).
- **Title check reads 40 KB** (27 Nov 2026): `src/titlecheck.py` warned "index.html: no title" because the home page's title comes after a long inline script; it now reads 40,000 characters, and also warns on "Ferch"/"Ap"/"Ab" with a capital in an English title. People pages' JSON-LD now takes "c. 1359–c. 1415" as plain years (`person_ld_dates` in build.py).

Add new entries here (newest at the bottom, at most 6 lines each).

### Dates on the PC, and the site checks file (27 Nov 2026)
- Windows Python has no time zone data: never call `ZoneInfo("Europe/London")` directly. Use `daily.wales_today()` (src/daily.py has its own UK summer-time rule). It stopped every publish on 27 Nov until fixed.
- If fixes "aren't live", read the PC's `_work\publish\publish.log` first: a failed build means nothing uploads.
- `src/site_checks.py`: build stops on a changed past daily puzzle, Welsh share links to English pages, `behavior: "smooth"` without the reduced-motion check, swallowed share/copy failures, sw.js copies without `waitUntil`; prints recordings whose sections differ from the page.
- Weekly quiz keeps an unfinished go in `hc-weekly.cur` (resume offer); picture questions get a text clue (`alt`) made in build.py `_pic_clue`.

### English beside an old Latin text (26 Nov 2026)
Giles's Latin (giles-documents.json) got his 1848 English (Six Old English Chronicles, archive.org sixoldenglishchr00gileuoft): parse the djvu text into paragraphs (drop running heads and all-capital lines, cut each page at its first footnote line, join paragraphs split across pages), split at the same § numbers as the Latin parts, and add `english` plus `labEn`/`labCy` to each chapter; the chapter page then shows two columns with the phone switch. Keep the book's `latinOnly` flag.

### Several long reads in one module, and checking lent books (26 Nov 2026)
Four related long reads (defenders of the old records) live in one `src/defenders.py` with `STORIES = [...]` and one `CITES`; features.py adds `+ _DEF.STORIES`, cites.py `S.update`, plus routes, related (two dicts), pictures, added.json, refs, the build.py SHELF ids and authors.py (`match` is a substring: use "John Morris (1913" so John Morris-Jones is not caught). For a lent-only archive.org book, find phrases with the full-text API first, quote only those hits, and drop any claim the search cannot find. Check word counts with a one-line `len(re.sub(r'\[\[.*?\]\]','',text).split())` before building.

### Listen audio recorded on the PC (27 Nov 2026)
- PC jobs `listencheck` (free: voice key, ffmpeg, Cloudflare sign-in, next run's cost) and `listen` (records 8 at once within `max_pounds`, copies to `_work\audio`, uploads to Pages `historyofwales-audio`, then commits `src/listen.json`). Ask with `tools/pc_jobs.json` as usual.
- `listen` refuses while `wait_for_5min` is true in `tools/listen_request.json`: set it false only when Ifan says start. Key: Windows user env `AZURE_SPEECH_KEY`, `AZURE_SPEECH_REGION`. Script copy before the change: `_work\jobs\pc-fetch-before-27nov.ps1`.

### Audio and pictures without GitHub (26 Nov 2026)
- Count pages whose Listen audio still matches: build once (writes `_listen/pages.json`), then `tools/make_listen.py` `jobs()` (hash per page). 26 Nov: 12 of 1,767 matched; full re-record ~£285 (£12.50 per million characters).
- Pictures still loaded from Commons: `grep -rhoE "Special:FilePath/[^\"'?<> ]+" _site | sort -u`. Fix with the PC `photos` job (`tools/pc_jobs.json`). The PC writes `src/photo_files.json` with Windows line endings: run `sed -i 's/\r$//' src/photo_files.json` before merging.

### Myvyrian Archaiology prose by page ranges (26 Nov 2026)
`tools/library/make_myvyrian.py`: `PROSE_PAGES` lists page ranges, `PROSE_PARTS` starts each chapter by page from p. 476 (the Bruts have no headings). Add garbled headings to `HEAD_FIX` (None drops a line). Then `vote_slips.py --freq` and build. Chunk 3 = pp. 602–750 (Chronicle of the Princes to the parishes). Chunk 4 = pp. 751–963: `HEAD_SUBS` mends words inside headings; a `HEAD_FIX` value starting "=" is not a heading but words joined back into the paragraph. Votes shift with the lexicon, so keep earlier chapters as they are on `main` and add only the new ones.

### Age pages to ten minutes, and pictures in top-ups (26 Nov 2026)
Age pages: append ROMAN_EN/ROMAN_CY-style lists in `src/ages_gsd.py` (it adds them to `ages9.<AGE>` story once, guarded); sources go in a five_ten_* file with `ADD = {}`. Age stories use `paras()`, so no `!! <id>` pictures there. On person/event/place top-ups, `!! <gallery id>` lines (same in en and cy) become in-text pictures. Use only ids from gallery_photos.py that aren't on the page yet.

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

### Sources for old books and old texts (27 Nov 2026)
- Gwenogvryn Evans's Report on Manuscripts in the Welsh Language, vol. I (archive.org `repmanuscwelsh01greauoft`, full text) lists each Mostyn and Peniarth manuscript page by page: grep its djvu text for a name to find every copy of an old text.
- Zeitschrift für celtische Philologie volumes are on archive.org as `zeitschrift_fuer_celtische_philologie_<year>_<vol>` (Quiggin's Computus 1912, vol. 8). Bede's De temporum ratione: `CompleteWorksOfVenerableBedeV06`.
- A scanned PDF with no text layer (no tesseract here): `pdftoppm -r 150 -f N -l N -png` and read the page image (Dumville's Annales Cambriae 2002 from the ASNC site).
- A text page with no companion introduction gets its own `textintro_*` file; check `grep 'INTRO\["<id>"\]' src/*.py` first.

## Older entries

Older and longer entries are in `notes/skills-archive.md` (never read it whole). Find an entry and its line numbers in `notes/skills-index.md`, then read only those lines.

### Checking old texts and in-copyright quotes on archive.org (26 Nov 2026)
A book's whole text: `archive.org/download/<id>/<id>_djvu.txt` (find the id with `advancedsearch.php?q=title:(...)&output=json`); grep it for the exact quote and page. Books archive.org only lends (Tolkien's Letters, his lecture) can still be checked word for word with the full-text search API: `archive.org/services/search/beta/page_production/?service_backend=fts&user_query=identifier:<id> AND "<phrase>"`. Quote only short passages of in-copyright books. Before citing an old book, grep it for "celt" and prefer a cleaner one with the same facts. Old Quaker dates ("5th of 1st mo. 1681") are in March. Lengthening pages and making new long reads at once: 3 git worktrees by hand, one `five_ten_*` file or story module each, cherry-picked.
A short English paper for the Library (Petrie 1917): copy the `anwyl-prolegomena` entry in `src/library.py` and write `src/library_texts/<id>.json` (`chapters` of `english` lines, `## ` headings) from the djvu text: drop page heads and footnote blocks, join page-split paragraphs, cut unkind lines to "…".

### Which searches show a Cymraeg page (26 Nov 2026)
`tools/searchconsole_stats.py` now also saves `cy_searches` (search + /cy/ page, this week) and `cy_share_by_day` (Cymraeg vs English impressions, 14 days) in notes/searchconsole-latest.json, and prints the daily share. Use it in the daily check: an English search on a /cy/ page means Google has not yet taken the English twin; hreflang, x-default and canonicals were all checked correct on 3,083 Cymraeg pages. Give Ifan those English addresses for URL Inspection → Request indexing. A `site:` search lists every indexed page in both languages; it is not an English search.

### Modern sport pages when Wikimedia and the BBC are hard to reach (27 Nov 2026)
- WebSearch refuses bbc.co.uk; use ESPN, Sky Sports, Boxing News, The Ring, FightPost and welshboxers.com instead (all fetch with `curl -A "Mozilla/5.0"`; pull `<p>` text with a tiny regex script). Never cite the Wikipedia copies (wikiwand, grokipedia).
- The Commons API rate-limits after 2–3 searches: wait 6–8 s between calls with a named User-Agent, or use a picture already in `gallery_photos.py` (`g:<id>` in `pictures.py`) for people with no free photo (Jay Harris, Liam Williams).
- A new `c:<file>` page picture needs an `EXTRA["<file>"]` credit line in `pictures.py`, or the build stops with a KeyError.
- Write each page into its own scratch part file, count words with the one-line regex, top up with a small insert-before-anchor script, then `cat` the parts onto the module.
