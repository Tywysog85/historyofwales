# Skills

How things are done on History of Wales. Start with `CLAUDE.md`. This file has the techniques every thread needs, kept current, then an index of the older, longer notes in `notes/skills-archive.md`.

**Using this file:** read the part you need, not the whole thing. For anything in the index, read only those lines of the archive (`sed -n 26,34p notes/skills-archive.md`). Never read the whole archive.

**Adding to it (standing rule):** every new skill or technique gets a short entry under "New skills" below: a heading with the date, then at most 6 lines saying what and how, plus any gotcha. If a new entry replaces an older note, change the older note here or say in the new entry which archive entry is out of date. When this file goes over about 40 KB, move the oldest "New skills" entries word for word to the end of the archive and add them to the index.

---

## Publishing (as of 18 November 2026)

- **Ifan's Mini-PC publishes the live site** to Cloudflare Pages (project `historyofwales`) every 2 hours from 00:15 UK when `main` changed, and always after midnight: scheduled task "History of Wales publish" (`_work\publish\publish.ps1` in the PC copy, log `publish.log` beside it). GitHub Actions is off and GitHub won't let Cloudflare connect (account flagged, 18 Nov 2026). **Merged work goes live within about 2 hours.** To publish at once: Remote Control on the PC, `schtasks /run /tn "History of Wales publish"`. 20,000 files per deploy (about 15,900 now). Archive: "Publishing without GitHub Actions", "Cloudflare Pages".
- **The weekly email is sent from the Mini-PC too** (20 Nov 2026): task "History of Wales weekly email", Mondays 07:00 UK, runs `_work\email\weekly-email.ps1` (pull, `CARDS=0` build, `tools/weekly_email.py` to Brevo list 3 from `hello@historyofwales.cymru`; log `email.log`). Key: Windows user env var `BREVO_API_KEY` (restricted key "Mini-PC weekly email": Email campaigns All, Contacts Read; expires 20 Nov 2027 or after 90 days unused). Sends only on a Monday, once (`last-sent.txt`). Test to one address: `powershell -File _work\email\weekly-email.ps1 -TestTo you@example.com`. PC must be on and logged in. Python code must avoid Linux-only `strftime` codes like `%-d`.
- Nothing commits back after a build now, so **commit `src/added.json` yourself** after building (the build log says "commit it").
- Pictures are cached 30 days (`src/static/_headers`): **a replaced picture needs a new file name.**
- `deploy.yml` no longer runs on push: daily, and by hand. Since 18 Nov 2026 it publishes to Cloudflare only (the GitHub Pages copy, kept two days while the .cymru nameserver change spread, is gone, with `CNAME` and `.nojekyll`); IndexNow runs in the build job, after the upload (or on its own on the daily run).
- DNS records are edited at Cloudflare (dash.cloudflare.com → historyofwales.cymru → DNS); 123-reg is only the registrar. One SPF line only: `v=spf1 include:spf.improvmx.com include:spf.brevo.com ~all`. Archive: "Email address", "Custom domain".
- Changes are made on a `claude/` branch and published by merging a pull request into `main` (go-live rule: merge finished work straight away, then tell Ifan).

## Jobs on the Mini-PC instead of Actions (20 November 2026)

Scripts in `_work\jobs\` on the PC (not in git; `register-tasks.ps1` makes the tasks, log `jobs.log`). Each works in its own clone `_work\jobs\clone`, never in the PC copy. Only emails Ifan (Brevo test-send, `tell-ifan.py`) on a real problem, at most once a day per problem.
- **Daily 09:30 live check** (`live-check.ps1`): publish uploaded in the last 26 h, every page of the last published commit opens live (`tools/live_check.py`), and on Mondays that the weekly email went. Silent when all is fine.
- **Mondays 10:00 link check** (`link-check.ps1`): `tools/check_links.py`, commits `notes/link-report.md` to `main` when the broken list changes (replaces the GitHub issue). **Monthly**: `fetch_sources.py` on the 1st, `sites_fetch.py` on the 2nd, committed to `main` (`monthly.ps1`; retries the next 2 days).
- **Pictures, licences, sources from the cloud: ask the PC.** Fill the job's input file as before (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), then push `tools/pc_jobs.json` to your `claude/` branch: `{"branch": "claude/your-branch", "id": "new-text-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`. Within ~20 min (PC on) the results are pushed to your branch with `tools/pc_jobs_done.json` (ok/FAILED per job); pull to see them. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`.

## More picture sources when Commons has nothing (20 November 2026, Ifan agreed)

- **Geograph** (geograph.org.uk, CC BY-SA 2.0, credit the photographer): geograph.org.uk answers scripts with a Cloudflare challenge, so use its copies on Commons: a `research` search like `hastemplate:Geograph Harlech castle` (file names end `- geograph.org.uk - <id>.jpg`; author and licence come back as usual). Then use it like any Commons file.
- **Engravings from the library's old books** (pre-1900, public domain; credit "<book>, <year>"): `tools/book_pictures.py` (job `bookpics`). First ask for `"sheets": [{"ia": "<archive.org id>", "from": 0, "to": 59}]` (contact sheets, 20 pages each, labelled `n<leaf>`), look at them, then ask for `"cut": [{"ia", "page": <leaf>, "box": [left, top, right, bottom as 0-1 fractions], "name"}]`. `found.json` holds each cut's book, author, year and archive.org link. Turn a cut into site copies like a gallery picture.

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

`D:\Website\historyofwales.cymru` is a real Git clone that updates itself daily at 19:15 UK (scheduled task, `_work\daily\update-historyofwales.ps1`, log `_work\daily\daily.log`). Work folders on the PC go in `_work\` inside it (git-excluded) and are deleted when finished. Git work on the PC needs a Remote Control session. Archive: "Keeping the PC copy updated and tidy".

---

## New skills

Add new entries here (newest at the bottom, at most 6 lines each).

### Offline page, Welsh map labels, page-specific mistake link (20 November 2026)
`sw.js` `offlinePage()` builds a small bilingual "not saved for offline reading" page (retry button, home, the last 40 saved pages) instead of showing the home page. Attribute labels take `English‖Cymraeg` (split per language by `welshpages.attr_lang`); SVG `<text>` uses two elements with class `l-en` / `l-cy`. The footer's "Report a mistake on this page" is a mailto with `data-report`, so `site.js` fills in the reader's real address.

### Telling real review problems from text-extraction artefacts (20 November 2026)
Outside reviews often read the page as plain text, so "54.4%54.4%", "C y m r u" and run-together links appear. Fetch the live page (`curl -s https://historyofwales.cymru/`), drop the `l-cy` spans, strip tags, and grep for the quoted words; then look at the markup itself (aria-label, role="img", `<title>`). Only change what is wrong in the markup or the words. A stale date or old wording the reviewer quotes usually means they saw an old cached copy: compare with the live `data-md` date first.

### Third outside review: ids, titles, offline, planner (20 November 2026)
- `build.py` `unique_ids()` makes repeated ids on a page unique (name-2…) and prints how many pages had them; `unique_titles_en()` gives clashing English titles their h1, ", saint" or ": the text".
- `welshpages._cy_bread()` puts Welsh addresses and names in a Welsh page's breadcrumb data. Welsh "Spotted a mistake?" emails get Welsh subject and prompts in `site.js`.
- `sw.js`: offline home-page fallback only for pages, data fails plainly; page cache capped at 300. Newsletter says "couldn't confirm" when Brevo's answer can't be read.
- Planner: a long visit across lunchtime gets lunch first (`visitplan.py` and `visitplan.js` together).

### 3D tour pictures always match the 3D (19 November 2026)
- Ifan's rule: whenever a court's 3D changes, retake its stop pictures. Build once, serve `_site` (`python3 -m http.server 8765 -d _site`), then `node tools/court_stills.js http://localhost:8765 <ids>` (aber aberffraw dinefwr dolwyddelan glyndyfrdwy sycharth llys; none = all). It shoots every stop from the live 3D, writes the webp files and records the 3D's fingerprint in `tools/court_stills.json`.
- `build.py` stops at the end if a court's bundle (`src/static/court-<id>.js`, `llys3d.js`) no longer matches that record. About 2 minutes a stop on the cloud computer (software 3D): run it in the background. Llys Rhosyr's `JS_V` is raised by the script.
- Pictures made in Blender instead: `node tools/court_stills.js --stamp <ids>`. Posters (aerial overviews) are kept.

### Listen audio host (19 November 2026)
- Since GitHub flagged the account (18 Nov) the repo and its releases are hidden from the public, so the Worker route broke ("the sound could not be loaded" everywhere). Audio now lives in Cloudflare Pages project `historyofwales-audio` as `<release>/<file>`; `src/listen.py` AUDIO_HOST (https://audio.historyofwales.cymru, custom domain: the pages.dev address ignores Range, which iPhones need) is the default LISTEN_URL. The player asks for a `.mp4` twin of each `.m4a` (audio_host.py makes them): .m4a isn't cached by Cloudflare, and only a cached file answers Range.
- Upload from the PC: `python tools/audio_host.py _work/audio` (downloads only new files, using Git's sign-in; releases are found by tag, as the release list comes back empty) then `npx wrangler pages deploy _work/audio --project-name historyofwales-audio --branch main`. Do this after every recording run. (Creating the project needed `wrangler pages project create historyofwales-audio --production-branch main --force` once: wrangler 4.150 otherwise makes a Workers project.)
- If a sound file still fails, listen.js hides the Listen box and buttons instead of showing an error.
- Weekly recording is now Mondays 10 AM UK (listen.yml) and waits while `wait_for_5min` is true in tools/listen_request.json (Ifan: no new audio until every page is a 5-minute read). Actions is off while the account is flagged, so it may need to run on the PC instead.

### Gaps between buttons that wrap (19 November 2026)
- Two `.btn` links side by side in a plain `<p>` touched when they wrapped on phones. `src/head.html` now has `:where(p:has(> .btn ~ .btn))` as a wrapping flex row with a .6rem gap. `:where` keeps it weak, so rows with their own class (`.l-links`, `.more-row` …) keep their own gap.
- Check: measure the space between every pair of `.btn` at 360 and 390 px wide with Playwright on a sample of EN and CY pages; anything under 4px is touching.

### Buttons readers can't miss; "All" chip first (19 November 2026)
- Map page: "Plan a day out" is a filled red bar (`.near-plan`, src/map_section.html, v6.css) right under the town search. `nearPlan()` in src/app.js sets its link to `visit.html?from=<town>` (or `?from=@lat,lon` for Use my location); Clear resets it.
- Chip sets that start with everything on (sites and castles maps, the day-out planner's kinds) start with a lit "All"/"Y cyfan" chip and every kind unlit (Ifan: like the timeline's ages). Tap a kind to see only it, more to add, All to reset (`.cm-allchip` in castles.js, `.vp-kall` in visitplan.js). Never a Clear all button.

### Book lists grouped by kind, oldest first (19 November 2026)
- `src/bookorder.py`: `year_of(date line)` reads the first year or century ("c. 1250", "13th century", "1470s"); `oldest_first(list, key)` sorts by it.
- Library: each book sits in a group in `SHELVES` (src/library.py); a book not named there goes in "Later books". `YEAR` fixes a book whose date line has no usable year. Prev/next follow the same order.
- The old books of Wales, Books and authors (each kind) and Further reading are sorted oldest first by the date shown.

### Reader-journey checks from the outside review (19 November 2026)
- `node tools/journey_check.js [address]` (site served on port 8765 by default) checks: a filter and a planned day survive EN/CY, the menu keeps Tab inside and Esc returns focus, no header overflow at 320 px, teacher pack print colours, "Spotted a mistake?" names the real address, Where in Wales? by keyboard, People search, the timeline's "Choose an age". Run it after changing any of these.
- EN/CY carry `?…` and `#…` across (SWITCH_JS in `src/welshpages.py`); features that keep choices in the address get this free. The mistake email gets `location.href` when pressed (`site.js`).
- Print: `PRINT_CSS` in `build.py` takes off shadows and darkens the hero; teacher packs sit in `.pk-page` with their own print rules (`src/teachpacks.py`); answer keys open for printing.
- Phones load 1024 px mountain textures (`eryri-c-m`, `eryri-n-m`, made by `tools/bake_eryri.py`); hero3d.js was patched by hand to match `tools/land3d.src.js` (v=11).

### Books kept as scans get a "Read it in full" button too: the Welsh dictionaries (19 November 2026)
- Dictionaries are too big for the library's page-by-page text, so they sit on the shelf as Internet Archive scans (`DICTS` in `src/library.py`). A page about one gets the solid button under its title from `SCAN_TOP` in `src/library.py` (page → archive.org id, or a page of the site such as `library.html#dictionaries`); `top_btn` uses it when no full-text book matches.
- archive.org and Commons are blocked from the cloud: find scan ids with WebSearch `allowed_domains=["archive.org"]`, and DWB facts with `allowed_domains=["biography.wales","bywgraffiadur.cymru"]`. Long read: `src/dictionaries.py` (+ `_en`, `_cy`).
- Keep `||` fact-table rows short (a few words each side): long values pushed the page sideways on phones.

### A long read when the sources' own sites are blocked: the sun stones (19 November 2026)
- Cadw, Coflein, the National Park and Gutenberg are blocked from the cloud computer. First search the site's own sources (`cites.S`) for the subject: they were checked when added, and their notes hold the facts. Check anything new by web search, and leave out what can't be confirmed (Maeshowe here).
- Pictures: look in `src/photo_files.json` (local copies) with credits from `src/commons_credits.json` before going to Commons, which answers 429 from here.
- Theories (Waun Mawn, Gors Fawr, Thom, star lines) go in clearly as theories, with who put them forward and who answered. Files: `src/sunstones.py`, `_en`, `_cy`.

### A long read that answers Ifan's question with the evidence: Wales against Rome (19 November 2026)
- For a "was it really so?" question, search `cites.S` notes first (Tacitus, Lloyd 1911, Cadw, Coflein, Heneb were all there); add only the few new sources (`rr-*` in `src/againstrome.py`) after a web search. End with an honest section (what goes against the idea) and a "What the evidence says" answer to each question.
- Two threads writing linked long reads: each puts the other's `story-….html` in `links=` straight away; the build hides it until the other page exists.

### A science long read that backs up a Welsh tradition: where the first Britons came from (19 November 2026)
- Tell the tradition first in its own voice (Brutus, as on the Arthur pages), then each line of evidence in its own section with the paper's own numbers, then a "How the evidence fits the tradition" section that sets claim beside claim, ending with the one allowed line "Other historians may see it differently."
- Papers: cite the journal DOI (`fb-*` in `src/firstbritons.py`), checked by web search of the abstract and the university's news page. Where the paper uses "Celtic", write "the language of the Britons".
- Gutenberg, LacusCurtius and Fordham are blocked from the cloud: tell an old author's words in your own words with the chapter, and quote only what is already on the site or checked word for word.

### Checking old books for "Celt" through the PC, and a long read of witnesses (20 November 2026)
- archive.org is refused from the cloud: write a search-and-count script (`advancedsearch.php`, each hit's `_djvu.txt`, regex `celt|kelt…` with 90-character samples into `summary.json`), put it in `_work\<job>\` with `device_commit_files`, and have Remote Control run it and push the texts you need to a throwaway `claude/<job>-research` branch.
- Read the samples, not the counts: OCR hits like "Celtrensis" (Chester) or "celtbrem" are not Celts. A book that calls the Britons or their church Celtic is named as a source with its scan link, never put in the library; clean ones too big for a text go on the `SCANS` shelf (src/library.py).
- Haddan and Stubbs vol. I (1869) and Giles's Historical Documents (in the library) hold every early witness to the British church in its own Latin or Greek: check a church-father claim there (`src/firstchurch.py`).

### Five-minute top-ups for pages found on Google (20 November 2026)
- Five minutes = 1,100+ words by `short_reads.words` on the built EN page (`round()` rounds 4.5 down). Measure a sample: `python3 -c "import sys; sys.path.insert(0,'src'); import short_reads as s; print(s.words(open('_site/en/towns/x.html').read()))"`.
- New top-up files the loaders already list: `town_more_5min.py`, `event_more_5min{,_b}.py`, `person_more_3min_e.py`, `realm_more_3min_c.py` (cite prefixes t5-, e5-, j10-, p5-, r5-). A place may be grown once only: append with `GROW[id]["en"] += [...]` at the end of its file.
- A `person_more_*.py` ADD entry can now carry `figs={...}` (same tuple as person_long) and use `!! key` lines; the loader merges them into the page (Owain Myfyr, `person_more_revival_b.py`, 20 Nov).
- WebSearch with `allowed_domains` (coflein, cadw, rnli, peoplescollection, british-history, biography.wales, library.wales, council sites) gave checkable facts; bbc.co.uk is refused as a domain.

### Google Search Console warnings (19 November 2026)
- Never mark a past happening as schema.org `Event`, even nested in `about`: Google treats Events as things to attend and asks for startDate, organizer etc. Battle pages now use `about: Thing` plus `contentLocation` (src/battlepages.py).
- To check the sitemap: pull every `<loc>` from the live sitemap-*.xml files and `curl -I` them with `xargs -P 16`; all should be 200. Do the same for the 301 targets in `_site/_redirects` (skip `:slug` lines).
- "Page with redirect" for old addresses and `.html` addresses is expected; "Not found" for pages removed on purpose is too. Ifan presses "Validate fix" in Search Console afterwards.

### Big "Read it in full" button under the title (19 November 2026)
- Any page that tells of a book in the library gets the solid button in its title block, under the summary line: `page()` in build.py calls `library.top_btn(path)`; old texts, people, Mabinogion tales and library pages skip it (they have their own).
- Which page goes to which book: `library.FOR_PAGE` (book/chapter `about`/`also`), plus `TOP_MORE` (adds) and `TOP_FIRST` (overrides) in src/library.py. Add a page there, nothing else.
- To find candidates: count mentions of each book's name in the built `_site/en` pages (main text only, refs stripped), then pick pages *about* the text, not ones that only cite it.

### Two pasted drafts, one new long read and one expanded: the Blue Books and the Welsh Not (19 November 2026)
- When a pasted draft covers a page the site already has (the Welsh Not, 18 minutes), add a section to that long read instead of a second page; keep the new sources and the corrections list in the new long read's file (`src/bluebooks.py`) and import a shared picture from there (`WN_FIG`).
- Commons API answers from the cloud (with a User-Agent and retries, 1.5 s apart); use it to check a picture's licence and size before using it. An NLW scan reprinted by the Ministry of Education (1948) is OGL 3.0.

### Wales at War: a draft "topic hub" built as a long read (19 November 2026)
- Ifan's AI blueprint asked for a hub at /en/topics/second-world-war; topic guides here are gathered automatically (`src/ref_topics.py`), so the hub is a long read (`src/ww2.py`, `ww2_en.py`, `ww2_cy.py`, two stories in one file, corrections at the top) and the War topic links it (`reads=` plus one intro line).
- Facts from bbc.co.uk, coflein, swansea.gov.uk, llandaffcathedral.org.uk can't be fetched from the cloud, but WebSearch with `allowed_domains` reads them; figures found only on Wikipedia-type pages were left out.
- A story id in `RELATED` must be a real long read (there is no "modern" story).

### Lost letters: sources the cloud can't reach, without staging (19 November 2026)
- Long read `src/letters.py` (+ `_en`, `_cy`), sources listed at the top. library.wales now sits behind a bot check: the PC session opened the pages in its in-app browser and saved the text.
- When `device_stage_files` is blocked, the PC session puts the `.txt` files on the thread's `claude/` branch from a temporary `git worktree` (never touching the main checkout), and the cloud fetches the branch; delete the `_research/` folder before merging.
- Old Welsh letters can be typed in Unicode: Ỻ ỻ (Middle Welsh ll), Ỽ ỽ (Middle Welsh v), đ.

### Checking Ifan's drafts: the drovers (19 November 2026)
- Ifan's pasted drafts become pages in the site's own format (STORY dicts, `|| ` facts, `## `, `!! `), never the draft's URLs; one fact list per draft, checked one by one, and the wrong ones listed in the module's header note (`src/drovers.py`).
- Archwilio records open directly: `https://www.archwilio.org.uk/arch/query/page.php?dbname=cpat&tbname=core&watprn=CPAT140752`. Historic England and Archives Hub refuse the cloud: read them through the PC's in-app browser.
- Old statutes and books: Dalton's Country Justice (Archives of Maryland reprint), Walter Davies 1810 and Pennant on archive.org; London Gazette pages for 19th-century orders.
- Several long reads in one module: `STORIES` list, `REFS` per id, `TOPS` for the top pictures (pictures.py loops over them).

### Black Ox Bank: journals without text, and research files pushed from the PC (19 November 2026)
- Welsh Journals pages with no text layer: the PC reads the page images through the National Library's IIIF service (`iiif.llyfrgell.cymru/manifests/2.0/<issue id>/manifest.json`, then `iiif.llyfrgell.cymru/iiif/<image id>/full/1500,/0/default.jpg`). Archives Hub, the British Museum and the Wayback Machine block scripts on the PC but open in its in-app browser.
- When this thread can't stage PC files, the PC pushes them from a throwaway clone in `_work\` to `_research/<job>/` on the `claude/` branch (main copy untouched); remove before merging. Long read `src/blackox.py`; person page `person_long_industrial_l.py`.

### Two pasted drafts made one long read, with a before-and-after map: the Laws in Wales Acts (19 November 2026)
- Ifan sent two drafts on one subject (the Tudor Acts; Cyfraith Hywel to the Acts): one long read (`src/lawsacts.py`, `_en`, `_cy`, corrections at the top), its lead-in kept short and linked to `laws.html` and `story-hywel.html` instead of repeating them.
- A map in a long read without build.py helpers: `lawsacts.maps(bi, e)` draws SVG from `src/geo/la.json` + `shires.json` (council areas grouped like `src/kingdoms.py`), hooked at `!! maps` in `story_page()`, its CSS added with `style += LWA.CSS`. Weight label centroids by absolute ring area (some outlines run the other way).
- legislation.gov.uk, biography.wales and historyofparliamentonline.org don't resolve from the cloud: read them through WebSearch.

### Iron and tinplate: checking a draft's map pins and "places to visit" (19 November 2026)
- Same pattern as wool (`src/iron.py`, `iron_en.py`, `iron_cy.py`, corrections at the top; new pages in `person_long_industrial_k.py`, `place_long_industrial_f.py`, `event_long_industrial_g.py`).
- Check a draft's coordinates with WebSearch ("<site> latitude longitude"; Cadw listings give exact points): two of four pins were 0.5–1 km off. Check every "place to visit" is open now (Kidwelly museum closed in 2017).
- Story subjects in `src/related.py` must be keys of `SUBJECTS` (the build stops otherwise); Welsh URLs take mutations (`haearn-a-thunplat`).

### Wool and flannel: a pasted draft long read with its own pages (19 November 2026)
- Same pattern as the drowned valleys (`src/wool.py`, `wool_en.py`, `wool_cy.py`, corrections listed at the top). New person/place/event write-ups went in new files the loaders already look for: `person_long_industrial_j.py`, `place_long_industrial_e.py`, and `event_long_industrial_f.py` (added to `FILES` in `src/event_long.py`). Person files stop at suffix `_n`, place files at `_h`.
- `figs={...}` ("!! key" pictures) work on person pages only; place and event pages take just the page-top picture (`PAGE` in `src/pictures.py`).
- Commons answered 429 all afternoon: look in `src/photo_files.json` / `src/commons_credits.json` first, as many photos already have a local copy. A story `art=` must be a key of `MOTIF` in `src/art.py`.

### Two scans of one verse book: Barddoniaeth Dafydd ab Gwilym (1789) (18 November 2026)
- `tools/library/make_dafydd.py <barddoniaethdafy00dafy_djvu.txt> <bim_…_1789_djvu.txt>` rebuilds `barddoniaeth-dafydd-ab-gwilym.json` (7 parts, "## XII. Title", "## Ychwanegiad I. Title"). The 1789 scan (ECCO, ſ often read f, some pages twice) leads; the 1873 reprint only votes (it adds and reorders poems).
- Lines are paired by exact anchors, a fuzzy DP in the gaps, then a trigram search for out-of-order poems (`repair`); words vote (`Voter.choose`: f→s, lost drop capital, B's word if known). Poem count is checked against B's own numbers read in rising order; misread titles in `TITLES`.
- Then `tools/library/link_dafydd.py` adds a line under each poem: `@@modern N|url_en|url_cy` (from `dafydd_modern.tsv`, matched by first line with difflib on a spelling-folded skeleton, ≥0.75 plus a few by hand) or `@@notmodern`; `library._paras` draws them. The Swansea list came from the PC (cloud blocked).

### Welsh books from the hOCR letter boxes: Hanes Cenedl y Cymry (1861), Seren Foreu (1867) (18 November 2026)
- `tools/library/chocr_lines.py` reads an ABBYY `_chocr.html.gz` into lines (page, box, type size, text) and drops note marks printed high (a letter whose foot stands above the line's base), leaving a space where one was.
- `make_hanescenedl.py <…_chocr.html.gz>`: one "## " per darlith, long ones cut evenly (`pieces`), short ones joined; footnotes = a gap then a marked/leading-space line; `BookMender` adds tb→th, I→ll etc. to `CF.Mender`. `make_seren.py`: poem heads by roman number (`number()` mends misread numerals), black-letter titles from the index in `HEADS`, `HEADFIX`/`TEXTFIX` for heads and lines, stanza numbers dropped, two columns split at the widest x gap per page.
- Both keep a `CUTS` list (regex → … or None) asserted to match; `welshIn=` sets the "in its own Welsh" words on the read-in-full button.

### Transcribing a chapbook from page images (18 November 2026)
- When the OCR is useless (small 1700s chapbooks), read the archive.org page JPGs with the Read tool, one page at a time (1400 px is enough; crop a line with Pillow to tell long s from f by the crossbar). Make a contact sheet of thumbnails first to see where the book starts and ends in a bound volume.
- Keep the Welsh as printed in a hand file (`tools/library/tairsir_cy.txt`: "## " heads, blank line between stanzas, long s → s, margin Bible refs left out, catchwords/page heads/stanza numbers dropped) and my English in a twin file with the same lines; `tools/library/make_tairsir.py` checks they line up and cuts parts at named heads (`PARTS`). Book label `labEn=("My own English translation", ...)`.

### Sources and a picture through the PC when the cloud is blocked (18 November 2026)
- biography.wales, archive.org and Commons are blocked from the cloud. Start Remote Control on `D:\Website` with a short brief: save the pages as text and the Commons original into `_work\<job>\`, then stop it and stage the files with the folder tools.
- Turn the photo into site copies in the cloud with `pid()` and the two `thumbnail()` sizes from `tools/fetch_photos.py`, and add its line to `src/photo_files.json`. Example: Llywelyn Siôn (Laleston church).
- Faster (19 Nov 2026, Thirteen Treasures): write the fetch script in the cloud, put it in `_work\<job>\` with `device_commit_files`, and have Remote Control just run it (texts, archive.org `_djvu.txt` hits, Commons `generator=search` + `imageinfo` thumbs). If the folder tools are refused, Remote Control pushes the files to a throwaway `claude/<job>-assets` branch under `_research/`; read it with `git archive`, never merge it. NLW IIIF manifests answer 403 to scripts from the PC.

### English books read from the page layout (hOCR) (18 November 2026)
- `tools/library/make_english2.py <fulltext dir>` rebuilds cymry-of-76, church-of-the-cymry, ecclesiastical-antiquities and gomer from each scan's `_chocr.html.gz` (ABBYY or Tesseract), not the flat `_djvu.txt`: every line has a type size and position, so page heads (page number, or small caps line), footnotes (the bottom run of smaller lines below a gap) and verse (indented, smaller) are dropped or kept by layout. Body size is set per book in `BOOKS`.
- Chapters: `CH_*` tables (page, opening words → title EN/CY), `HEADS` the book's own "Chapter I." titles; parts of 7k–12k words. Mending: `Mender` (run-together words, en_spell on lower case only, vocab = the other library English books, so runs are the same); `FIX`, `LIE`, `CUTS` (first … last words, or ¶) are all asserted to still match. The script re-runs itself with PYTHONHASHSEED=0 so the speller's ties never change between runs.

### Giles's Documents (Latin), Giles's History and Betham in the library (18 November 2026)
- `tools/library/make_giles_betham.py <fulltext dir>` reuses make_english2 for three books, two scans voting: `giles-ancient-britons` and `gael-and-cymbri` (englishOnly; a word both scans read alike is never "mended", which keeps Betham's Gaelic), and `giles-documents`, the first `latinOnly=True` book (one column, `lang="la"` per part, "in Latin" buttons and titles in `src/library.py`).
- Latin: `latin()` puts back the æ the scans lost (Britanniz → Britanniæ, que → quæ); a Greek paragraph under 3 in 4 clean Greek words becomes "[Greek text: see the scan]"; the 118 extracts are numbered in sequence where the scan misreads the numeral.
- Giles's "Celt" sentences about the Britons and the west are cut (`# celt` in `CUTS`); Betham keeps every "Celt" (he argues the Welsh are not Celts).

### A long read where each picture has its markings table: coins (18 November 2026)
- `src/coins.py` (+ `_en`/`_cy`): after each `!! picture`, `|| Front | …`, `|| Back | …` rows read the coin, so no build hook is needed.
- Coin photos: Commons PAS uploads (`FindID` in the name; search `intitle:FindID` + county). Credit the recorder, never the "Celtic Coin Index" name in the page's own words.
- Give a legend only where the record or source gives it; otherwise describe the design.
- Brut chips: `battle_long_chron1.brut(chapter, years, en, cy)`.

### Every early inscribed stone: CISP mirror and stone-by-stone photos (18 November 2026)
- UCL's CISP pages now answer 404; a full copy is at `linkedopenogham.github.io/cisp-recovery/cisp/database/stone/<id>.html` (id = cisp_id lower case, "/" → "_"). Blocked from the cloud: read it on the PC by Remote Control.
- The gallery (`src/inscribed.py`, `story-inscribed.html`) reads `src/inscribed_stones.tsv` (one line a stone: reading, date, where now, Commons file). Add a photo by filling the Commons columns; only a file whose title, description or category names that stone.
- Getting a long table off the PC when the folder tools are blocked: have the Remote Control session send it back as message text in chunks under 40,000 characters, then check the line count per group.
- More photos (19 Nov 2026): the PC ran a per-stone Commons search, then a walk of the Welsh stone categories (Penmachno has its own, "Carved stones of Penmachno"); the results came back by a Remote Control push of JSON + 300 px thumbs to the branch under `_research/` (deleted before merge). Match by the words legible on the stone or a church label in the photo.

### Videos page and listing YouTube channels (18 November 2026)
- `videos.html` (/en/videos, /cy/videos) lists films from YouTube channels Ifan chose, from `src/videos.json` (`videos_page()` in `build.py`, blurbs in `VIDEO_BLURBS`). Links only, nothing embedded; stills from `i.ytimg.com`, lazy.
- YouTube is blocked from the cloud. The PC lists a channel with `yt-dlp --flat-playlist -J <channel>/videos` (yt-dlp installed with pip --user); RSS `feeds/videos.xml?channel_id=` gives exact dates for the newest 15.
- Keep only films on Welsh/British history for channels that cover other things (title keyword filter); newest first, 12 as pictures, the rest in a list, with a search box.

### Checking old poems quoted in Barddas (18 November 2026)
- sacred-texts.com is blocked for the cloud and Cloudflare-blocks PowerShell on the PC: in the Remote Control session, read it in the in-app browser. Barddas now lives at sacred-texts.com/book/the-barddas-of-iolo-morganwg-vol-i/...
- To check a Dafydd ap Gwilym line, download all 171 poems from dafyddapgwilym.net and grep (allow for modern spelling); quote Swansea's own translation, not Barddas's. GPC (geiriadur.ac.uk) gives dated first uses of a word. Used for `src/coelbren.py`.

### Technical audit fixes (19 November 2026)
- `<meta charset>` is moved first in `<head>` by `routes.charset_first()` (must be in the first 1,024 bytes). Welsh pages use `manifest-cy.webmanifest`; sw.js keeps "/" and "/cy/" for offline (raise `PAGES` when the precache changes).
- `seo.tidy_title()` cuts any title over 65 characters at a break, else at a word with "…". The timeline lists every event in its HTML (`_tl_ssr()` in build.py); app.js replaces it.
- Years before 1000 read "AD 560" in English, later years plain "1282" (`year_label`, app.js `yearLabel`), "560 OC" in Welsh. Ifan tried AD on every year (PR #719) and changed his mind the same evening. Top bar: "Learn Welsh" / "Dysgu Cymraeg".
- Security headers in `src/static/_headers` (HSTS without includeSubDomains, frame-ancestors 'self', Permissions-Policy with geolocation=(self) for the "near me" buttons). Page-top photos get their caption as alt text (`pictures._alt`).

### A person's own book as the source (19 November 2026)
- When the cloud can't reach biography.wales or other sites, a person's own words may already be on the site: grep `src/library_texts/<book>.json` (e.g. `iolo-poems-1794.json`, the preface with Iolo's life story) and cite the book with `src()` and its archive.org scan. Used to bring Iolo Morganwg's page to 6 minutes (`src/person_grow_revival.py`, cite prefix `p5-`).

### A multi-page section from Ifan's drafts (Civil War, 19 November 2026)
- One module (`src/civilwar.py`) holds STORIES (texts in `civilwar_en.py`/`civilwar_cy.py`, line for line), PEOPLE, PHOTOS, PLACES, EVENTS, REFS, CITES; fuller pages go in the next free `person_long_<age>_<x>.py`, `place_long_<age>_<x>.py`, `event_long_<age>_<x>.py` (add the last to FILES in event_long.py).
- Hooks: cites, data, features (+links in), people2, photos2, pictures (EXTRA + PAGE for every new page), places3, related (RELATED + STORY_SUBJECTS), build.py REFS, routes CY_NAMES, ref_topics reads, ref_battles `see`.
- A draft's "hub" becomes a long read; visiting guide folds into a "Where to see it" section; trails wait for a multiple of 6. Every correction to the draft is listed in the module's header.
- Story `art` must be a key of art.MOTIF (there is no "crown").

### A long read built from sources the site already has (Welsh people who changed the world, 19 November 2026)
- For a long read about people who already have pages, reuse their cite keys: list a person's keys from their `person_long_*.py` entry, then print the notes (`python3 -c "import sys; sys.path.insert(0,'src'); import cites; print(cites.S['pv-price-dwb']['note'][0])"`) and write only what the notes say. No new CITES needed (`src/worldchangers.py`).
- Pictures the same way: when Commons answers 429, take the file name from `PERSON_PHOTOS_MORE` (`src/photos2.py`) or `src/photos.py`, its size from `src/photo_files.json` and its credit from `src/commons_credits.json`.

### Researching when the cloud can't open web pages (hill forts, 19 November 2026)
- WebFetch and curl could not reach Coflein, Museum Wales or Gerald's text, but `WebSearch` reads them: ask for the facts of one record per search, and block wikipedia.org.
- First list the site's checked cite keys on the subject (loop over `cites.S`, match the place names in `t` and `note`) and reuse them; new keys only for what is missing (`src/hillforts.py`).
- Commons file names for pictures: `WebSearch` with `allowed_domains=["commons.wikimedia.org"]` gives the exact file, maker, licence and size; a file not kept on the site is shown from Commons and drops out quietly if the name is wrong.

### A library book from a flat scan text, and a scan button on a person page (R. W. Morgan, 20 November 2026)
- When the folder tools are refused, have Remote Control push the PC's downloads to a throwaway `claude/<job>-assets` branch under `_research/`, then `git fetch origin <branch>` and `git archive FETCH_HEAD _research/<job> | tar -x`; never merge it.
- `tools/library/make_kymry.py <djvu.txt>`: one Google scan, no hOCR: blank-line blocks are paragraphs, page furniture dropped, page-split paragraphs joined, `make_english2.Mender` mends, a capital R misread as E/B/H is put back from the other books' words (delete the book's own JSON first, or the Mender learns its slips). One chapter per era.
- A book that argues the Welsh are NOT Celts passes the library rule (Betham, Morgan). A person whose own book is only on the scans shelf gets the "Read it in full" button from `SCAN_TOP` (build.py person_page calls `scan_btn`).

### Every author's books on their own page (20 November 2026)
- `src/author_books.py`: `W[person slug]` = (date, title as published, note EN, note CY, link). Link: `library-<id>.html`, `book-<id>.html`, `text-<id>.html`, `ia:<archive.org id>` or `https://…`; none and 1850 or later gets Buy links.
- `author_books()` in build.py draws the "Books and writings" box after the main part of each person page, oldest first, and adds reading-list books whose author line is the person's exact name (`NOT_AUTO` skips namesakes).
- A book calling the Welsh Celtic may be named there, never put in the library. To add a writer, add one line to `W`; the build warns on a slug with no page.

### Pages for authors from a research run, and a sixteenth person_long file (20 November 2026)
- One fetch script (archive.org `advancedsearch` + `_djvu.txt` with "Celt" and "Cimbri/Cymry" samples, Commons `generator=search` with thumbs) went to `_work\cymryauthors\` by `device_commit_files`; Remote Control ran it and pushed the results to a throwaway `claude/cymryauthors-research` branch (`git archive FETCH_HEAD _research/... | tar -x`). Copy is `/mnt/project-files/cymry-authors/fetch_cymry_authors.py`.
- `src/person_long.py` now reads person files up to the `_o` suffix (Betham and Turner in `person_long_industrial_o.py`, James and Collis in `person_long_today_o.py`). A modern author with no free photo can take a picture of the book their work is about (Collis: Lhuyd's Archaeologia Britannica).
- Read the "Celt" samples before shelving: Turner's Vindication speaks of "the Celtic population of Gaul and Britain" (scans shelf + `SCAN_TOP`), Pughe's 1803 grammar has no "Celt" at all (dictionary shelf).

### Real-reader stats from GoatCounter (20 November 2026)
- `tools/goatcounter_stats.py` reads the GoatCounter API (pages, referrers, countries, events) with the read-only key in the PC's user env var `GOATCOUNTER_TOKEN` (never in git).
- The cloud is blocked from goatcounter.com: ask the PC with `tools/pc_jobs.json` job `stats` (returns `notes/goatcounter-latest.json`), or run the tool by Remote Control. Details: `notes/goatcounter.md`.

## Index of the archive (`notes/skills-archive.md`)

Line numbers are fixed: the archive does not change except for entries added at its end.

**Publishing and hosting**

- GitHub Pages via GitHub Actions: lines 8–13
- Emails from GitHub: only real problems (17 November 2026): lines 14–25
- Cloudflare Pages (16 November 2026): lines 26–34
- Publishing without GitHub Actions (18 November 2026): lines 35–47
- Moving to a new repository: lines 48–51
- Custom domain (historyofwales.cymru at 123-reg): lines 52–61
- Keep Actions runs low (18 November 2026): lines 62–70
- Email address (hello@historyofwales.cymru, November 2026): lines 71–81
- Google Search Console: lines 82–86
- Showing up in Google and Bing (November 2026): lines 87–102
- Checking page-not-found errors (17 November 2026): lines 103–109
- Old addresses forward to the new ones (17 November 2026): lines 110–116
- Visitor statistics (GoatCounter): lines 117–122
- Keeping the PC copy updated and tidy: lines 123–132

**Building the site**

- Static site, no framework: lines 133–136
- Bilingual pages (English / Cymraeg): lines 137–141
- Page addresses (16 November 2026): lines 142–148
- Every page easy to find (16 November 2026): lines 149–157
- Photos from Wikimedia Commons: lines 158–162
- Gallery pictures from Wikimedia Commons (November 2026): lines 163–171
- Shared files keep pages small (November 2026): lines 172–180
- A shorter front page on phones (November 2026): lines 181–185
- Collectable cards and sets (November 2026): lines 186–191
- No Wikipedia sources (17 November 2026): lines 192–198
- Sources and further reading: better sources than Wikipedia (November 2026): lines 199–204
- Today's picture to share (November 2026): lines 205–209
- Real Welsh voices from Lingua Libre (November 2026): lines 210–215
- A Welsh voice for every play button (November 2026): lines 216–221
- A fuller timeline (November 2026): lines 222–227
- Wales in 10 minutes (November 2026): lines 228–236
- The page for addresses that do not exist (November 2026): lines 237–239
- Install invitation and the journey hint (November 2026): lines 240–244
- What's new, the news feed and the weekly email (November 2026): lines 245–264
- Share pictures and the Share button (November 2026): lines 265–274
- Photos kept on the site (November 2026): lines 275–278
- Search: lines 279–286
- The reference pages: Look it up, the A–Z and quick answers (November 2026): lines 287–303
- Offline support: lines 304–311

**Design and polish**

- Stopping things jumping on load (layout shift): lines 312–315
- Word spacing in display fonts: lines 316–318
- Sticky bars under the top bar: lines 319–322
- Letter animations: lines 323–325
- Checking quality: lines 326–335

**The redesign (November 2026)**

- Illustrations drawn in code: lines 336–340
- New kinds of content: lines 341–345
- One menu and footer for every page: lines 346–349
- Fade-in on scroll, safely: lines 350–354
- Page-to-page transitions: lines 355–357
- Hover accordion (the ages): lines 358–361
- Games and "Your journey": lines 362–367
- Checking a big change: lines 368–371
- The changing map and adding places (November 2026): lines 372–381
- The proud voice, and adding a long read (November 2026): lines 382–391
- Pull quotes, fact tables and "read the full story" links (November 2026): lines 392–400
- A long read in its own file, a new picture, and a sweep for banned words (November 2026): lines 401–409
- A long person page with headings, and a map of places (November 2026): lines 410–420
- Kings and princes pages (November 2026): lines 421–429
- Royal family trees (November 2026): lines 430–438
- Welsh word of the day and Learn Welsh page (November 2026): lines 439–445
- Saints of Wales pages (November 2026): lines 446–452
- Adding a legend, and the sections of the Legends page (November 2026): lines 453–460
- More famous people and Welsh world firsts (November 2026): lines 461–468
- The notes in the top folder (November 2026): lines 469–472
- On this day in Welsh history (November 2026): lines 473–487
- The copyright notice and the licence (CC BY-NC 4.0): lines 488–495
- Welsh literature, the great books and the Triads (November 2026): lines 496–506
- The castles map (November 2026): lines 507–519

**The opening screen (November 2026)**

- How the opening screen is layered: lines 520–524
- Lining up the top of the home page on one edge (17 November 2026): lines 525–530
- A sky that follows the real time of day (November 2026): lines 531–540
- The site name above "Cymru" on the home page (November 2026): lines 541–544
- The lifelike dragon in the sky: lines 545–555
- The 3D mountains and castle: lines 556–575
- The site's own dragon (tools/dragon, November 2026): lines 576–586
- Dragon pictures for the legend pages: lines 587–593
- Keeping the front page light (November 2026): lines 594–604
- The scrolling words band: pictures in the letters, two rows (14 November 2026): lines 605–615

**More pages and techniques (November 2026)**

- Photographs for the legend pictures: lines 616–622
- Looking up Commons pictures from GitHub (November 2026): lines 623–630
- The Laws of Hywel Dda page (November 2026): lines 631–636
- A site-wide title sweep (November 2026): lines 637–645
- Taking a word off the whole site (November 2026): lines 646–653
- Where a new long read shows up (November 2026): lines 654–661
- A family of long reads in one file (November 2026): lines 662–669
- Buttons at the end of a long read: lines 670–675
- Checking quotations from old books when the usual sites are blocked (November 2026): lines 676–681
- Newest first on listing pages (November 2026): lines 682–689
- Reference lists on long reads (November 2026): lines 690–699
- A home page that shows the main things, and content that shows without JavaScript (November 2026): lines 700–710
- Author lines, "Last updated" dates and the About page (November 2026): lines 711–720
- A page for every timeline event (November 2026): lines 721–726
- Welsh pages with their own address (November 2026): lines 727–739
- Teacher packs (November 2026): lines 740–744
- Stories where you choose (November 2026): lines 745–750
- Llys Rhosyr in 3D (November 2026, rebuilt 14 November): lines 751–765
- More courts in 3D: Sycharth and the rest (November 2026): lines 766–818
- Checking the Welsh with Cysill (November 2026): lines 819–835
- Checking the English with LanguageTool (November 2026): lines 836–843
- Adding people in batches, and checking quotations when a source site is blocked (November 2026): lines 844–849
- A circle of linked people pages: Arthur's circle (November 2026): lines 850–857
- Books from one publisher, checked when their site is blocked: Y Lolfa (November 2026): lines 858–864
- Helping a first-time visitor choose where to begin (November 2026): lines 865–871
- A real picture on every page (November 2026): lines 872–879
- Sources beside the claims (November 2026): lines 880–889
- Place pages people can visit: the Visiting box (November 2026): lines 890–899
- A photograph inside a long read (November 2026): lines 900–907
- Full-length pages for the kings and princes, with sources beside the claims (November 2026): lines 908–912
- Pictures inside a long read, and a Commons photo for the top of the page (November 2026): lines 913–917
- A slider that is easy to drag, with a mouse or a finger (November 2026): lines 918–923
- Themed trails (November 2026): lines 924–933
- The Mabinogi tale guides (November 2026): lines 934–941
- Whole cards are links (November 2026): lines 942–951
- A picture on every card (November 2026): lines 952–958
- Picture backgrounds for plain panels (November 2026): lines 959–966
- A set of linked writers' pages, and checking an old book when its site is blocked (November 2026): lines 967–973
- A page for every old book, from the cards that already exist (November 2026): lines 974–980
- The home page On this day panel, Daily challenge card and game cards (November 2026): lines 981–990
- Touch targets and a shorter phone home page (November 2026): lines 991–1001
- A link for every book in the reading lists (November 2026): lines 1002–1007
- Speed, accessibility and privacy round (13 November 2026): lines 1008–1019
- Fixing the audit's broken bits: Welsh home page, dead links, titles (November 2026): lines 1020–1028
- The medieval manuscripts of Wales (November 2026): lines 1029–1036
- Books from Ifan's shelves and Buy links (November 2026): lines 1037–1045
- A long read on a place that already has a page: Epynt (November 2026): lines 1046–1052
- A map beyond Wales, and replacing a long read at the same address (November 2026): lines 1053–1059
- A map beyond Wales, and the Men of the North (November 2026): lines 1060–1067
- Adding or splitting an age (November 2026): lines 1068–1076
- A chart card that opens a long read, and the chart inside the long read (November 2026): lines 1077–1083
- The place-name decoder (November 2026): lines 1084–1089
- What the name means, on every page (16 November 2026): lines 1090–1095
- No repeated wording (13 November 2026): lines 1096–1102
- Reading the classical writers, and a long read on an age page (13 November 2026): lines 1103–1109
- A home page that changes every day (14 November 2026): lines 1110–1114
- A map that works on phones: find first, swipe the ages, tap near a pin (14 November 2026): lines 1115–1121
- Evidence labels: how we know (14 November 2026): lines 1122–1130
- Contents, section links and related reading on long reads (14 November 2026): lines 1131–1137
- Finding your way on the timeline and the long reads (14 November 2026): lines 1138–1145
- A history page for every town (14 November 2026): lines 1146–1155
- Plan a day out: a route planner with no map service (14 November 2026): lines 1156–1166
- Then and now sliders (14 November 2026): lines 1167–1174
- Stylesheet braces are checked at build time: lines 1175–1177
- Mountains close behind the castle: lines 1178–1180
- The weekly quiz and its leaderboard (14 November 2026): lines 1181–1189
- A guide page with its own module, and a finder that filters by year (14 November 2026): lines 1190–1196
- Fuller event pages (14 November 2026): lines 1197–1205
- Fuller person pages (15 November 2026): lines 1206–1213
- Reading up on GitHub (15 November 2026): lines 1214–1218
- Long reads and pages read aloud (14 and 15 November 2026): lines 1219–1234
- Ogham drawn as SVG, and a "write your name in ogham" box (15 November 2026): lines 1235–1237
- Straight lines measured on the map, drawn on old OS maps (16 November 2026): lines 1238–1244
- A town map in a long read, and pictures on person pages (16 November 2026): lines 1245–1251
- The site audit fixes (16 November 2026): lines 1252–1268
- The second site audit: a lighter home page, steadier reading, a release check (16 November 2026): lines 1269–1277
- The release check (16 November 2026): lines 1278–1286
- Sharp pictures (16 November 2026): lines 1287–1294
- The old Welsh texts: one list of them all, and a page for each one that had none (16 November 2026): lines 1295–1303
- Poems and cynghanedd on the page (16 November 2026): lines 1304–1310
- Search you can't miss (17 November 2026): lines 1311–1317
- Stepping through time: earlier and later events, who lived at the same time (17 November 2026): lines 1318–1322
- Silver in the hills: a long read written by Ifan (17 November 2026): lines 1323–1328
- The Copper Kingdom: a second long read written by Ifan (17 November 2026): lines 1329–1335
- Copyright check and picture credits on every page (17 November 2026): lines 1336–1342
- Joining places up, and Welsh dates (17 November 2026): lines 1343–1348
- A page for every battle (17 November 2026): lines 1349–1359
- Browse everything, A to Z (17 November 2026): lines 1360–1367
- Phones: a bar along the bottom and a shorter Menu (17 November 2026): lines 1368–1373 (since 19 Nov every Menu group starts open on phones too; the `mg-keep` folding was removed)
- A smarter page not found (17 November 2026): lines 1374–1380
- The third site audit: On this day, in-page links, a lighter dragon and books page (17 November 2026): lines 1381–1389
- The library: the old books in full, Welsh beside English (17 November 2026): lines 1390–1405
- Historic buildings: the Welsh longhouse (17 November 2026): lines 1406–1411
- Historic buildings: the section and its guide (batch 2, 17 November 2026): lines 1412–1420
- Checking the history against the sources (18 November 2026): lines 1421–1426

**Moved from New skills (19 November 2026)**

- Site search: what you typed comes first (18 November 2026): lines 1435–1437
- "Read the poem in full" and phone button spacing (18 November 2026): lines 1439–1442
- Checking sources the cloud can't open (18 November 2026): lines 1444–1447
- Scanning slips in the library's English (18 November 2026): lines 1449–1453
- Leaner notes files (18 November 2026): lines 1455–1456
- Realistic 3D courts: the Dinefwr trial (18 November 2026): lines 1458–1462
- Court 3D kit pieces (18 November 2026): lines 1464–1466
- Photo-real courts in Blender (18 November 2026): lines 1468–1471
- Whole poems on pages that had only a guide (18 November 2026): lines 1473–1479
- Chip rows that stack on phones (18 November 2026): lines 1481–1482
- Y Seint Greal in the library (18 November 2026): lines 1484–1487
- Hengwrt MSS. vol. II in the library (18 November 2026): lines 1489–1492
- Filling gaps in the People section (18 November 2026): lines 1494–1498
- The Four Ancient Books (Skene 1868) in the library (18 November 2026): lines 1500–1503
- The Iolo Manuscripts (1848) in the library (18 November 2026): lines 1505–1508
- Manuscript page images (18 November 2026): lines 1510–1514
- Drowned valleys: a draft long read, Commons pictures without downloads (18 November 2026): lines 1516–1519
- Person pages that point to each other (18 November 2026): lines 1521–1524
- Every page a three-minute read (18 November 2026): lines 1526–1531
- Reading blocked sources in full through the PC (18 November 2026): lines 1533–1534
- Finding a proper source for a famous fact (18 November 2026): lines 1536–1537
- Finding battles the list is missing, from the Brut (18 November 2026): lines 1539–1542
- A year-by-year table and a pin map in a long read: the Eisteddfod (18 November 2026): lines 1544–1547
- A page for every Welsh saint (18 November 2026): lines 1549–1553
- English-only books in the library (18 November 2026): lines 1555–1559
- Clean early printed books from EEBO-TCP (18 November 2026): lines 1561–1565
- Iolo's Barddas, Cyfrinach y Beirdd and Dagrau yr Awen (18 November 2026): lines 1567–1571
- Enwogion Cymru: a dictionary from two scans (18 November 2026): lines 1573–1576
- Cymru Fu (1862) in the library (18 November 2026): lines 1578–1580

**Working together**

- How Ifan works, hero and logo spacing, hero words, short opening screen on computers: lines 1427–1434

### Checking Commons file names and sources when the cloud is blocked (19 November 2026)
- From the cloud, `curl` to Commons gives 429 and archive.org, CELT and most journals are refused. A `web-fetch` helper can still read the Commons API (`list=search`, then `prop=imageinfo&iiprop=size|extmetadata`) and return exact file names, makers, licences and sizes; Commons files go in a long read's `FIGS` and are shown from `Special:FilePath`.
- A `general-purpose` helper with web search checked the facts for the dust veil long read (`src/dustveil.py`) and caught three slips in the brief (Edix Hill not Edington, Ilopango now dated 431, the 536 glass is McCormick's). List such corrections in the module header.

### 1700s books from two kinds of archive.org scan, and research files through the PC (19 November 2026)
- archive.org, Gutenberg and biography.wales are blocked from the cloud: Remote Control on the PC searched archive.org (`advancedsearch.php`), saved each scan's `_djvu.txt`/`_chocr.html.gz`, title pages, Commons photos with `credits.json` and the DWB text, and pushed them to the branch under `_research/<job>/` (one commit, deleted before merge).
- ECCO scans (`bim_eighteenth-century_…`) read the long s as ſ (just make it s) but can lose lines on damaged pages; Google scans (`…goog`) keep every line but read ſ as f and have no chocr. `tools/library/make_rowland.py` lets the Google text lead (paragraphs from short lines), mends the long s with `make_english_books.Mender`, lets the ECCO scan vote only where the stretch is the same length (`strict_vote`), then tries the usual slips on unknown words (`fix_word`: ft→ct, fl→ss, rn→m …).
- Pictures from the PC: make site copies with `pid()` and the two `thumbnail()` sizes, add lines to `src/photo_files.json` and `src/commons_credits.json` (keep `indent=0`, never re-sort `src/source_links.json`).
### Fact-checking a news article the cloud cannot open (Crymych fort, 19 November 2026)
- The Conversation, Nation.Cymru, the Irish Times and most news sites are refused from the cloud and by `web-fetch` helpers. `WebSearch` (mode "extended") still returns the key sentences; grep `src/` for the article's URL too, as an earlier thread may have cited it with its facts in the note.
- The Mabinogion full text in `src/library_texts/mabinogion.json` is the quickest way to quote Guest's exact words.
- Tale guide pages (`mabinogi-*.html`) now take `links=[(href, en, cy)]` in their `T(...)` entry for extra buttons, like legend pages.
