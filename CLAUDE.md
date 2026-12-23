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

**Don't read unless a job needs it:** `notes/archive/` (finished briefs and plans, kept for history), `notes/link-report.md` (big; now on the `link-report` branch from the Monday GitHub link check; grep it), and the daily-batch lists `notes/saints-master.md`, `notes/dwb-people-todo.md`, `notes/coflein-sites-todo.md` (only for those batches). Finished notes are moved to `notes/archive/`, never deleted (SKILLS.md archive, "Archiving finished notes").

## Saving usage (Ifan's rule, 18 November 2026)

Every thread costs Ifan usage, so work lean:

- **At most 3 helpers (subagents, workflow agents) running at once**, across the whole job. Use none when the job is small enough to do yourself.
- Use Medium effort unless Ifan asks for more.
- **Nightly pace (Ifan, 15 Dec 2026):** every night run follows the counts and nights in `/mnt/project-files/pacing/nightly-pace.md` (A runs Mon/Wed/Fri, B runs Tue/Thu/Sat, a few every night); it overrides any bigger number in a task prompt or brief. Never widen a task's schedule back.
- Read only what the job needs: grep for the part you want, read a few lines, not whole files. Never read the whole site or every page to check one change.
- Build once with `CARDS=0 python3 build.py` and look only at the pages you changed. The build already checks every link and that every page can be found.
- For checks across many pages, check a sample (a few of each kind), not every page, unless Ifan asks for a full check.
- Group the work: one branch and one pull request per job, commits pushed in batches.
- Keep GitHub Actions runs low (Actions was switched off on 18 Nov 2026 after 2,300+ runs): nothing runs on a push to a `claude/` branch, research workflows are started by hand once per batch, never add a `push:` trigger on `claude/**`. See `SKILLS.md`, "Keep Actions runs low".
- **Size limits (Ifan, 23 November 2026, always):** `CLAUDE.md` stays under 150 lines; project memory (`MEMORY.md`) stays at 60 to 80 short lines. Move detail to side files (`SKILLS.md`, `notes/`), read only when needed.
- Keep these notes short; detail no longer needed goes to the archive, not into this file.
- **Five savings (Ifan, 8 Dec 2026, every job and every future scheduled task):**
  1. Close finished threads every day (the coordinator does it; every thread resolves itself the moment its work is live).
  2. Small runs share one session: night streams that fit together run as one scheduled task, in their old order, with one build and one PR (`SKILLS.md`, "Five savings").
  3. Check only changed pages: one build, then test, open and fact-check only the pages the job touched; no whole-site audits unless Ifan asks.
  4. Short briefs on disk: one page at most, in `/mnt/project-files/<job>/`; a new session reads the brief, not the thread history.
  5. PC for long jobs: pictures, photos, research fetches and stats go to the PC's job queue (`tools/pc_jobs.json`, `SKILLS.md`, "Jobs on the PC"), never repeated in the cloud.
  Every new scheduled task prompt carries the SAVING line from `SKILLS.md`, "Five savings".
- **Delete unused files (Ifan, 1 and 8 Dec 2026):** pictures and files no job needs any more are deleted from the shared project folder by the 6 PM tidy (never .md notes, uploads, Ifan's own photos or books without asking), and the PC's 6 PM task moves `_work` scratch older than 7 days to the Recycle Bin (`_work\daily\tidy-scratch.ps1`; never git files, worktrees or `daily`, `jobs`, `publish`).

## Standing rules

- **Go live straight away:** merge finished work into `main` without asking, then tell Ifan, with the addresses of any new pages. Ifan's PC publishes `main` to Cloudflare every hour on the hour, photos to their own project first (SKILLS.md, Publishing).
- Work on a `claude/` branch; one pull request per job.
- Every page must be easy to find: linked from its section page and related pages, and its section in the Menu and footer (the build checks).
- New history content that goes live gets a line at the top of `NEWS` in `src/whatsnew.py` (history only, with a picture). **What's New never mentions Google, searches, visits or visitor numbers** (Ifan, 30 Nov 2026), in English or Cymraeg.
- **Always add every new skill or technique learnt to `SKILLS.md`** (Ifan, 10 and 24 Nov 2026): in every thread, before it closes, a short entry under "New skills" (1–3 lines: what, where, the key command or gotcha), in the same pull request as the work.
- **In Brief box + FAQ on every page grown to 10 minutes** (Ifan, 7 Dec 2026, EN and CY): `src/inbrief_<batch>.py` and `src/faq_<batch>.py` (SKILLS.md, New skills; writers' brief `/mnt/project-files/ai-citing/helper-brief.md`).
- **Every page at least a 5-minute read** (Ifan, 23 Nov 2026): the build stops on any new or shrunk page under 1,100 English words; older short pages in `src/short_reads_known.txt` only warn (`SKILLS.md`, "Five-minute build check").
- **Which pages get lengthened to 10 minutes** (Ifan, 29 Nov 2026): only pages that are already 3-minute reads or more (about 660 words). Hubs, lists and tools (the Library, Plan a Day Out, the A–Z, search pages) and the home page are never made 10-minute reads.
- **Pictures in the text sit beside the paragraph about their subject** (Ifan, 15 Dec 2026); the build warns "picture not tied" otherwise (`STYLE.md`, Pictures).
- **Outside audits:** master prompt `/mnt/project-files/audit-prompt/master-weekly-audit-prompt-2026-12-23-late-am.txt` (whole site, 50 page pairs and up to 60 findings a run, CHECKED-PAGES.txt register; refresh `NIGHTLY-FACT-CHECKED.txt` beside it from `/mnt/project-files/fact-check/done.txt` before each audit). Ifan's choices go into its PREVIOUS EDITORIAL DECISIONS (EDITORIAL.md, Fact-checking).
- Never cite Wikipedia. Real picture on every page. Sources beside claims and a reference list on every content page.
- **No feelings in the site's voice** (Ifan, 8 Dec 2026): pages never say how "I" feel ("I feel", "I love", "I find it moving", "for me", "I like to think"; Cymraeg "rwy’n teimlo", "i mi"); write the fact, still proud. Quotes keep their words. The build warns (`src/feelings_rule.py`); EDITORIAL.md, Voice. **Never claim "I" stood at or visited a place** ("When I stand…", "Pan safaf…"; Ifan, 11 Dec 2026): write the place as a plain fact. **Every page has a real ending**, a closing paragraph that ties the story together, never a bare cut.
- **No page ever loses its information** (Ifan, 18 Dec 2026): the build stops if any English or Cymraeg content page loses words (over a tenth), poem lines or translations, quotes, references, citations, cited claims, sources, pictures or credits against `src/page_keep.tsv`, or any of its source keys or own pictures (`src/page_keep_ids.tsv`); every saved row of a page is checked, and only a deliberate change with an exact approval line in `src/page_keep_ok.txt` (`page | citations 328->320 | date | why`) passes. Commit `src/page_keep.tsv` and `src/page_keep_ids.tsv` with every job (`src/keep_info.py`, SKILLS.md).
- **Second fact-check before every merge** (Ifan, 7 Dec 2026): every new or grown page is checked by a SECOND helper (never the writer) against its real sources: every date, figure, name, quote, link; errors fixed in EN and CY before merge, wrong facts only, never added doubt; then a full read-through of the whole page EN+CY for repeats, nonsense wording and clashes with the site's own story (Ifan, 21 Dec 2026). Brief `/mnt/project-files/fact-check/checker-brief.md`. The build stops on new links to shared names (`src/shared_names.py`; writer confirms in `src/shared_names_ok.txt`). Nightly recheck of ~20 live pages from 1:15 AM (`/mnt/project-files/fact-check/nightly.md`). EDITORIAL.md, "Fact-checking".
- **Never "chieftain"** (Ifan, 21 Dec 2026): no king or prince is ever called a chieftain, English or Cymraeg ("penaethiaid" → "tywysogion" for princes); kings are kings, princes princes, lesser rulers lords. Site's own words only: poems (and their translations) and quotes keep "chieftain". The build stops (`src/chieftain_rule.py`; EDITORIAL.md, "Never chieftain").
- Editorial rules are in `EDITORIAL.md` and must always be kept, including: nothing negative about figures of Welsh history; never call the Welsh "Celts"; King Arthur is never called myth or legend; evidence labels are only "early chronicle", "archaeology", "recorded"; the site speaks as "I", not "we".
- No emails Ifan doesn't need: every workflow job has `continue-on-error: true`, except the three that open one issue for him on a real failure (`SKILLS.md`, "Emails from GitHub").
- **Ifan's own 3D models** go on with `tools/add_recon.py`, which also makes every stop button land on the same view from anywhere (Ifan, 24 Nov 2026); test each button from several starting views with `tools/recon_stops_test.js` (SKILLS.md).
- Whenever a 3D court tour changes, retake its stop pictures with `tools/court_stills.js` (the build stops otherwise).
- **No Listen audio** (Ifan, 10 and 13 Dec 2026): the read-aloud players and recordings were removed and deleted (PR for "Take audio off the site"); never add audio back unless Ifan asks. The Welsh-word play buttons (`src/static/audio/`) stay.
- **Every English heading in Title Case** (Ifan, 24 Nov 2026): h1–h4, card titles, Menu names; the build does it (`src/titlecase.py`). Welsh pages, quoted old-text titles and the Library books' own headings keep their case (`class="keep-case"`).
- **The language is "Cymraeg", the people "the Cymry"** (Ifan, 24 and 26 Nov 2026) on English pages; "Welsh" stays as a describing word; search titles and descriptions keep "Welsh", and the first mention in the text reads "Cymraeg (Welsh)" / "the Cymry (the Welsh)". Quotes, titles and organisation names stay as written. The build does it (`src/cymraeg_rule.py`); full rule in `EDITORIAL.md`.
- **English place names on English pages** (Ifan, 30 Nov 2026): Llandaff, Cardiff, Swansea wherever a common English form exists, except Yr Wyddfa, Eryri and Bannau Brycheiniog; Cymraeg pages keep every Welsh form; quotes and personal or bardic names stay as written. The build does it (`src/placename_rule.py`, new pairs in `NAMES`, `class="keep-place"` opts out); full rule in `EDITORIAL.md`.
- **Miles, never kilometres** (Ifan, 26 Nov 2026, English and Cymraeg "milltir"): square miles for areas, metres only for heights and small sizes. The build stops on any km/kilometre/cilometr in `src/` (`src/miles_rule.py`; `miles-ok` marks a quoted old text).
- **Pounds, never other currencies** (Ifan, 15 Dec 2026, English and Cymraeg, source notes too): money in £, the original (dollars, euros, kroner…) in words in brackets straight after. The build stops on any other currency in page text (`src/pounds_rule.py`, rates in `src/proper_money.py`; `pounds-ok: <reason>` for source titles and historic coins); EDITORIAL.md, "Pounds, not dollars".
- **PC reading text widens with the browser** (Ifan, 1 Dec 2026, every reading page): on computers everything on a page, footer and Menu included, fills the column up to the menu-bar width. No audit, review or tidy may narrow it again; the build stops if `src/wide_text.css` is changed or not loaded last (`src/wide_text_rule.py`).
- **Phones: go down the page, not across** (Ifan, 23 and 25 Nov 2026, every page): card, chip and filter rows wrap down the page (two a row like the Timeline's filters, "All" first), never scroll sideways. The build stops on `nowrap` or `overflow-x: auto` in such rows (`src/phone_rows.py`); `node tools/phone_rows_test.js` checks at phone width.
- **A new 3D replaces the old one** (Ifan, 27 Nov 2026): when Ifan's own model of a place goes on, take the older tour of it off the site (`RETIRED` in `src/courts.py`) and forward its old addresses to the new page in `src/static/_redirects`.
- **Test in a browser before every merge** (Ifan, 27 Nov 2026): build, run `node tools/key_pages_test.js <pages you changed>` and open those pages yourself. Never merge on a failed build or test. After merging `main` into a branch, run `git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)'` and fix any hit before pushing (leftover conflict lines broke the 11 AM publish, 22 Dec 2026).
- **Check every picture before it is sent or merged** (Ifan, 22 Dec 2026): wait until the page has fully loaded and finished fading in (scroll to the part, then wait 2–3 seconds) before taking a screenshot, then open and look at every "after" picture (and every before-and-after pair) at full size for anything blank, faded, cut off or out of place. Retake any bad one; never send or merge on a picture you have not looked at (`SKILLS.md`, New skills).
- **Tell Ifan whenever a publish doesn't go live** (Ifan, 28 Nov 2026), in the thread, never by email. Never say "live" until `https://historyofwales.cymru/version.txt` holds your merge (after the next hourly publish). `tools/publish_watch.py` (xx:50, 7:50 AM to 11:50 PM) reports misses in the "Alert me when a publish fails" thread.
- Close (resolve) every thread as soon as its work is finished.

## The daily 6 PM tidy

Follows "Saving usage": at most 3 helpers, checks only what changed since its last PR, keeps `CLAUDE.md` to one page and `SKILLS.md` under about 20 KB (short entries; old entries moved word for word to `notes/skills-archive.md` and listed in `notes/skills-index.md`), moves finished briefs, plans and to-do lists to `notes/archive/` (shared folder: `archive/`), and never deletes the archive or any editorial rule.
