# History of Wales: start here

A proud, bilingual (English and Cymraeg) history of Wales, live at https://historyofwales.cymru. Owner: Ifan (GitHub `Tywysog85`), who is not technical: give him plain words and click-by-click steps.

## Which note to open (only the one you need)

| For | Read |
| --- | --- |
| Any change to the words on the site | `EDITORIAL.md` (always, before writing text) |
| How the site looks | `STYLE.md` |
| Which sources to trust, how to cite | `SOURCES.md` |
| How things are done, step by step | `SKILLS.md`; older entries via `notes/skills-index.md` |
| Which file holds what | the table in `README.md` |
| Open jobs | `notes/master-list.md` (the one list; `TODO.md` holds detail it points to) |

**Never read whole:** `notes/skills-archive.md` (about 900 KB; find the entry in `notes/skills-index.md`, read only those lines) and `notes/link-report.md` (420 KB; the newest is on the `link-report` branch; grep it). **Only when a job needs it:** `notes/archive/` (finished notes) and the batch lists `notes/*-todo.md`.

## Saving usage (Ifan, 18 Nov 2026 and since)

- **At most 3 helpers at once** across the whole job; none when the job is small. Medium effort unless Ifan asks for more.
- **Nightly pace:** every night run follows `/mnt/project-files/pacing/nightly-pace.md`; it overrides any bigger number in a prompt or brief. Never widen a schedule back.
- Read only what the job needs: grep, then a few lines. Never the whole site or every page to check one change.
- One build (`CARDS=0 python3 build.py`), then test, open and fact-check only the pages the job touched. For checks across many pages, a sample. No whole-site audits unless Ifan asks.
- One branch and one pull request per job, commits pushed in batches. Small night runs share one session, one build, one PR.
- GitHub Actions: nothing runs on a push; never add a `push:` trigger on `claude/**`; research workflows by hand, once a batch (`SKILLS.md`).
- Briefs are one page, on disk in `/mnt/project-files/<job>/`, and stay one page: never copy a brief forward adding to it each night. A new session reads the brief, not the thread history.
- Pictures, photos, research fetches and stats go to the PC's job queue (`tools/pc_jobs.json`, `SKILLS.md`, "Jobs on the PC").
- Every scheduled task prompt carries the SAVING line from `SKILLS.md`, "Five savings".
- **Close (resolve) every thread the moment its work is live.**
- **Size limits:** `CLAUDE.md` under 150 lines, `SKILLS.md` about 20 KB, project memory `MEMORY.md` 60 to 80 short lines. Detail goes to side files and the archive.
- **Unused files** (Ifan, 1 and 8 Dec): pictures and files no job needs are deleted from the shared folder by the 6 PM tidy (never .md notes, uploads, Ifan's own photos or books without asking); the PC's 6 PM task bins `_work` scratch older than 7 days (never git files, worktrees, `daily`, `jobs`, `publish`).

## Going live

- **Go live straight away:** merge finished work into `main` without asking, then tell Ifan, with the addresses of new pages. His PC publishes `main` every hour on the hour (`SKILLS.md`, Publishing).
- **Never say "live"** until `https://historyofwales.cymru/version.txt` holds your merge. If a publish doesn't go live, tell Ifan in the thread, never by email (`tools/publish_watch.py` watches).
- **Test in a browser before every merge:** build, `node tools/key_pages_test.js <pages you changed>`, open those pages yourself. Never merge on a failed build or test. After merging `main` in, `git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)'` and fix any hit before pushing.
- **Look at every picture before it is sent or merged** (22 Dec): page fully loaded and faded in (scroll there, wait 2–3 seconds), each "after" picture opened full size, checked for anything blank, faded, cut off or out of place.
- **Second fact-check before every merge** (7 Dec): a second helper, never the writer, checks every date, figure, name, quote and link of every new or grown page against its real sources, then reads the whole page EN+CY. Wrong facts only, never added doubt. Brief `/mnt/project-files/fact-check/checker-brief.md`; `EDITORIAL.md`, "Fact-checking".
- **No page ever loses its information** (18 Dec): the build stops on any loss of words (over a tenth), poem lines, quotes, references, citations, sources, pictures or credits against `src/page_keep.tsv` and `src/page_keep_ids.tsv`. Only an exact line in `src/page_keep_ok.txt` (`page | citations 328->320 | date | why`) allows a deliberate change. Commit both `.tsv` files with every job.
- No emails Ifan doesn't need: every workflow job has `continue-on-error: true` except the three that open one issue on a real failure (`SKILLS.md`).
- **Log every new skill in `SKILLS.md`** ("New skills", 1–3 lines), in the same pull request, before the thread closes.

## Every page

- Easy to find: linked from its section page, related pages, the Menu and the footer (the build checks).
- New history goes at the top of `NEWS` in `src/whatsnew.py`, with a picture. **What's New is history only: never Google, searches, visits or visitor numbers**, in either language.
- **At least a 5-minute read** (1,100 English words; the build stops new or shrunk pages below it). **Growing to 10 minutes:** only pages already 3 minutes or more; never hubs, lists, tools or the home page.
- **In Brief box + FAQ (EN and CY) on every page grown to 10 minutes:** `src/inbrief_<batch>.py`, `src/faq_<batch>.py`; brief `/mnt/project-files/ai-citing/helper-brief.md`.
- Never cite Wikipedia. Sources beside claims, a reference list, and a real picture on every content page. **Pictures in the text sit beside the paragraph about their subject** (`STYLE.md`).
- **Never broken up** (29 Dec): full joined-up paragraphs and sections, few set-apart quotes, sources only as a small §; `EDITORIAL.md`, "Pages read like a book". The build stops on scraps.
- **Every page has a real ending**, a closing paragraph that ties the story together.
- **Outside audits:** master prompt `/mnt/project-files/audit-prompt/Master Audit Prompt.txt` (always this name; older copies go to `archive/audit-prompt/` with their date); Ifan's choices go into its PREVIOUS EDITORIAL DECISIONS; refresh `NIGHTLY-FACT-CHECKED.txt` beside it from `/mnt/project-files/fact-check/done.txt` first.

## Words (full rules in `EDITORIAL.md`; the build checks most)

- Nothing negative about figures of Welsh history. Never call the Welsh "Celts". King Arthur is never myth or legend. Evidence labels only "early chronicle", "archaeology", "recorded".
- The site speaks as "I", never "we". **No feelings** ("I feel", "I love", "for me"; "rwy’n teimlo", "i mi") and **never "I" stood at or visited a place**. Write the fact, still proud. Quotes keep their words.
- **Never "chieftain"** for a king or prince ("penaethiaid" → "tywysogion"): kings are kings, princes princes, lesser rulers lords. Poems, their translations and quotes keep theirs.
- English pages: the language is **"Cymraeg"**, the people **"the Cymry"**; "Welsh" stays as a describing word and in search titles; first mention "Cymraeg (Welsh)" / "the Cymry (the Welsh)".
- **English place names on English pages**, except Yr Wyddfa, Eryri and Bannau Brycheiniog. Cymraeg pages keep every Welsh form.
- **Miles, never kilometres** (metres only for heights and small sizes). **Pounds, never other currencies**, the original in words in brackets after.
- English headings in Title Case; Welsh pages, quoted old titles and the Library books' own headings keep their case (`class="keep-case"`).
- **No Listen audio**; never add it back unless Ifan asks. The Welsh-word play buttons stay.

## Look and 3D

- **PC reading text widens with the browser** to the menu-bar width, on every reading page. Never narrow it (`src/wide_text.css`, last to load; the build stops).
- **Phones: go down the page, not across.** Cards, chips and filters wrap, two a row, "All" first; never `nowrap` or `overflow-x: auto` (the build stops; `node tools/phone_rows_test.js`).
- **Ifan's own 3D models** go on with `tools/add_recon.py`; test every stop button from several starting views with `tools/recon_stops_test.js`. **A new 3D replaces the old one:** retire the older tour (`RETIRED` in `src/courts.py`) and forward its addresses (`src/static/_redirects`).
- When a 3D court tour changes, retake its stop pictures with `tools/court_stills.js` (the build stops otherwise).

## The daily 6 PM tidy

Follows "Saving usage", checks only what changed since its last PR, keeps the size limits above, moves old `SKILLS.md` entries word for word to `notes/skills-archive.md` (listed in `notes/skills-index.md`) and finished briefs, plans and lists to `notes/archive/` (shared folder: `archive/`). It never deletes the archive or any editorial rule.
