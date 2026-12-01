# History of Wales: start here

A proud, bilingual (English and Cymraeg) history of Wales, live at https://historyofwales.cymru. Owner: Ifan (GitHub `Tywysog85`), who is not technical: give him plain words and click-by-click steps.

## Which note to open (only the one you need)

| For | Read |
| --- | --- |
| Any change to the words on the site | `EDITORIAL.md` (always, before writing text) |
| How the site looks | `STYLE.md` |
| Which sources to trust, how to cite | `SOURCES.md` |
| How things are done, step by step | `SKILLS.md` (current how-tos); older entries via `notes/skills-index.md` |
| Which file holds what | the table in `README.md` |
| Open jobs | `notes/master-list.md` (the one list; `TODO.md` holds detail it points to) |

`notes/skills-archive.md` is about 510 KB. **Never read it whole**: find the entry in `notes/skills-index.md` and read only those lines.

**Don't read unless a job needs it:** `notes/archive/` (finished briefs and plans, kept for history), `notes/link-report.md` (630 KB, the PC link check writes it; grep it), and the daily-batch lists `notes/saints-master.md`, `notes/dwb-people-todo.md`, `notes/coflein-sites-todo.md` (only for those batches). Finished notes are moved to `notes/archive/`, never deleted (SKILLS.md archive, "Archiving finished notes").

## Saving usage (Ifan's rule, 18 November 2026)

Every thread costs Ifan usage, so work lean:

- **At most 3 helpers (subagents, workflow agents) running at once**, across the whole job. Use none when the job is small enough to do yourself.
- Use Medium effort unless Ifan asks for more.
- Read only what the job needs: grep for the part you want, read a few lines, not whole files. Never read the whole site or every page to check one change.
- Build once with `CARDS=0 python3 build.py` and look only at the pages you changed. The build already checks every link and that every page can be found.
- For checks across many pages, check a sample (a few of each kind), not every page, unless Ifan asks for a full check.
- Group the work: one branch and one pull request per job, commits pushed in batches.
- Keep GitHub Actions runs low (Actions was switched off on 18 Nov 2026 after 2,300+ runs): nothing runs on a push to a `claude/` branch, research workflows are started by hand once per batch, never add a `push:` trigger on `claude/**`. See `SKILLS.md`, "Keep Actions runs low".
- **Size limits (Ifan, 23 November 2026, always):** `CLAUDE.md` stays under 150 lines; project memory (`MEMORY.md`) stays at 60 to 80 short lines. Move detail to side files (`SKILLS.md`, `notes/`), read only when needed.
- Keep these notes short; detail no longer needed goes to the archive, not into this file.

## Standing rules

- **Go live straight away:** merge finished work into `main` without asking, then tell Ifan, with the addresses of any new pages. Ifan's PC publishes `main` to Cloudflare every hour on the hour (SKILLS.md, Publishing).
- Work on a `claude/` branch; one pull request per job.
- Every page must be easy to find: linked from its section page and related pages, and its section in the Menu and footer (the build checks).
- New history content that goes live gets a line at the top of `NEWS` in `src/whatsnew.py` (history only, with a picture). **What's New never mentions Google, searches, visits or visitor numbers** (Ifan, 30 Nov 2026), in English or Cymraeg.
- **Always add every new skill or technique learnt to `SKILLS.md`** (Ifan, 10 and 24 Nov 2026): in every thread, before it closes, a short entry under "New skills" (at most 6 lines), in the same pull request as the work.
- **Every page at least a 5-minute read** (Ifan, 23 Nov 2026): the build stops on any new or shrunk page under 1,100 English words; older short pages in `src/short_reads_known.txt` only warn (`SKILLS.md`, "Five-minute build check").
- **Which pages get lengthened to 10 minutes** (Ifan, 29 Nov 2026): only pages that are already 3-minute reads or more (about 660 words). Hubs, lists and tools (the Library, Plan a Day Out, the A–Z, search pages) and the home page are never made 10-minute reads.
- Never cite Wikipedia. Real picture on every page. Sources beside claims and a reference list on every content page.
- Editorial rules are in `EDITORIAL.md` and must always be kept, including: nothing negative about figures of Welsh history; never call the Welsh "Celts"; King Arthur is never called myth or legend; evidence labels are only "early chronicle", "archaeology", "recorded"; the site speaks as "I", not "we".
- No emails Ifan doesn't need: every workflow job has `continue-on-error: true`, except the three that open one issue for him on a real failure (`SKILLS.md`, "Emails from GitHub").
- **Ifan's own 3D models** go on with `tools/add_recon.py`, which also makes every stop button land on the same view from anywhere (Ifan, 24 Nov 2026); test each button from several starting views with `tools/recon_stops_test.js` (SKILLS.md).
- Whenever a 3D court tour changes, retake its stop pictures with `tools/court_stills.js` (the build stops otherwise).
- Listen audio is recorded at most once a week.
- **Every English heading in Title Case** (Ifan, 24 Nov 2026): h1–h4, card titles, Menu names. The build does it (`src/titlecase.py`); write new headings in Title Case anyway. Welsh pages keep Welsh capitalisation; quoted or italic titles of old texts and the Library books' own headings are left as written (`class="keep-case"` opts a heading out).
- **The language is "Cymraeg", the people "the Cymry"** (Ifan, 24 Nov 2026), on English pages ("Learn Cymraeg", "the Cymry rose"); "Welsh" stays as a describing word (Welsh history, Welsh castles). Quotes, titles, translators' words and organisation names stay as written. **For Google** (26 Nov): search titles and descriptions keep "Welsh"; the first mention in a page's text reads "Cymraeg (Welsh)" / "the Cymry (the Welsh)". The build does it (`src/cymraeg_rule.py`); full rule in `EDITORIAL.md`.
- **English place names on English pages** (Ifan, 30 Nov 2026): Llandaff not Llandaf, Cardiff not Caerdydd, Swansea not Abertawe, wherever a common English form exists, except Yr Wyddfa, Eryri and Bannau Brycheiniog, which keep their official Cymraeg names; places with none keep their own name, and Cymraeg pages keep every Welsh form. Quotes, old texts, translators' wording, personal and bardic names stay as written. The build does it (`src/placename_rule.py`, add new pairs to `NAMES`; `class="keep-place"` opts a bit out); full rule in `EDITORIAL.md`.
- **Miles, never kilometres** (Ifan, 26 Nov 2026, every page, English and Cymraeg "milltir"): distances in miles, areas in square miles; metres only for heights and small sizes. The build stops on any km/kilometre/cilometr in `src/` (`src/miles_rule.py`; `miles-ok` on a line for a quoted old text).
- **PC reading text widens with the browser** (Ifan, 1 Dec 2026, every reading page): on computers everything on a page (text, headings, tables, pictures, captions, boxes) fills the page column up to the menu-bar width, including the footer and the Menu ("Keep up with the site", "Support the Site", "Diolch"). No audit, review or tidy may narrow or cap them again; the build stops if `src/wide_text.css` is changed or not loaded last (`src/wide_text_rule.py`).
- **Phones: go down the page, not across** (Ifan, 23 and 25 Nov 2026, every page): card rows, chip and filter rows and similar lists wrap down the page (a two-a-row grid like the Timeline's filters, "All" first), never a row that scrolls sideways. The build stops on any chip/filter/tab row given `nowrap` or `overflow-x: auto` (`src/phone_rows.py`); `node tools/phone_rows_test.js` checks built pages at phone width.
- **A new 3D replaces the old one** (Ifan, 27 Nov 2026): when Ifan's own model of a place goes on, take the older tour of it off the site (`RETIRED` in `src/courts.py`) and forward its old addresses to the new page in `src/static/_redirects`.
- **Test in a browser before every merge** (Ifan, 27 Nov 2026, after the timeline, quiz, People and map pages went live with no scripts): build, then `node tools/key_pages_test.js <pages you changed>` (key pages work, nothing scrolls sideways at phone width) and open the changed pages yourself. Never merge on a failed build or test.
- **Tell Ifan whenever a publish doesn't go live** (Ifan, 28 Nov 2026), in the thread, never by email. Never say work is "live" until it is: after the next hourly publish, check `https://historyofwales.cymru/version.txt` (the live commit) holds your merge, and say so plainly if not. The hourly check `tools/publish_watch.py` (scheduled, xx:50, 7:50 AM to 11:50 PM) reports misses in the "Alert me when a publish fails" thread (SKILLS.md, Publishing).
- Close (resolve) every thread as soon as its work is finished.

## The daily 6 PM tidy

The daily tidy of these notes and unused files follows the "Saving usage" rules too: no helpers or at most 3, it checks only what changed since the last tidy (`git log` since its last PR), keeps `CLAUDE.md` to one page and `SKILLS.md` under about 20 KB by moving old entries word for word to the end of `notes/skills-archive.md` (adding them to `notes/skills-index.md`), moves finished briefs, plans and to-do lists to `notes/archive/` (and in the project shared folder to `archive/`), and never deletes the archive or any editorial rule.
