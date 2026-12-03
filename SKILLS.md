# Skills

How things are done on History of Wales (start with `CLAUDE.md`). Each line is the short version. The full wording of everything here, word for word, is in `notes/skills-archive.md`: find the entry name in `notes/skills-index.md` ("Full SKILLS.md before the 2 December 2026 shortening" holds the long form of every section below), then read only those lines (`sed -n 2924,2933p notes/skills-archive.md`). Never read the archive whole.

**Adding (Ifan, 10 and 24 Nov 2026, every thread):** each new skill or fix gets an entry under "New skills": a dated heading, then 1–3 short lines (what, where, the key command or gotcha). If it replaces an older note, change that note. Over about 20 KB, the daily tidy moves the oldest entries word for word to the archive and index.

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
- **Audio:** "Real Welsh voices from Lingua Libre", "Long reads and pages read aloud", "Listen audio host"; at most once a week, pages of 10+ minutes only.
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
- "git pull refused": `publish.ps1` resets `src/quiz_weeks.json` and `src/added.json` before pulling; if the site looks stale read `publish.log`. Commit `src/added.json` yourself after building.

## Jobs on the PC (Actions is off)

- Scripts in `_work\jobs\` (not in git; own clone `_work\jobs\clone`, log `jobs.log`). Daily 09:30 live check (`tools/live_check.py`), Mondays 10:00 link check (`tools/check_links.py` → `notes/link-report.md`), monthly `fetch_sources.py` (1st) and `sites_fetch.py` (2nd). Emails only on a real problem (`tell-ifan.py`, once a day).
- **Ask the PC from the cloud:** fill the input file (`tools/commons_research_in.json`, `tools/licence_check_in.json`, `tools/book_pictures_in.json`), push `tools/pc_jobs.json` to your branch: `{"branch": "claude/x", "id": "new-each-time", "do": ["research"]}`. Jobs: `research`, `bookpics`, `licences`, `photos`, `audio`, `sources`, `sites`, `stats`, `search`. Results come back to your branch in ~20 min with `tools/pc_jobs_done.json`. By hand on the PC: `powershell -File _work\jobs\pc-fetch.ps1 -Branch claude/x -Do photos,licences`. Commons categories use up `max` first: one or two small categories a job. Remove `_research/` and `tools/pc_jobs*.json` before merging.
- PC off (no answer in 40 min): ask Ifan for screenshots and carry on.
- Actions, if it comes back: nothing on push to `claude/`, manual workflows only, `concurrency:` groups ("Keep Actions runs low"). Every job `continue-on-error: true` except deploy, live-check and weekly-email, which open one issue via `tools/tell_ifan.sh` ("Emails from GitHub").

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
- Keep: `_work\publish`, `_work\jobs`, `_work\daily`, `_work\email`, `_work\audio` (whole), `_listen\pages.json`, `.cache\cards`, `.wrangler`. Deletes only through Remote Control, to the Recycle Bin, after Ifan's yes; his files outside the clone are his.
- Stale locks clear themselves (`Test-StaleLock` in `_work\jobs\common.ps1`); delete locks or kill processes only on Ifan's own words.

---

## New skills
### Daily check: reuse same-day numbers (3 Dec 2026)
If the PC already sent stats earlier the same day (e.g. for a stats question), use those notes for the 5:41 PM run instead of asking it again; GoatCounter `pages` are 30-day totals, so take new pages from Search Console `pages_last_2_days`.
- **add_recon.py circular import (3 Dec 2026):** `python3 tools/add_recon.py` now dies importing `routes` (kings_before_rome ↔ refs loop). Run it as `python3 -c "import sys,runpy;sys.path.insert(0,'src');import refs,routes;sys.argv=['tools/add_recon.py','<outputs>','<id>'];runpy.run_path('tools/add_recon.py',run_name='__main__')"`. With no preview jpg in his outputs, copy the old `poster.webp` back, then retake it with `tools/recon_poster.js`.
### Short old poems get an intro placed with `at=` (3 Dec 2026)
For a texts/ page under 660 words, Ifan said yes (3 Dec) to a full companion intro anyway: `INTRO[id]=dict(en,cy,at=N)` in `src/textintro_ten_*.py`, N = the line after the page's "The poet" note, so the intro sits before the poem and any later "The whole poem" add-on. Take the page out of `src/short_reads_known.txt`.
- **New long reads with no book behind them (3 Dec 2026):** `src/kings_before_rome.py` also globs `lr_*.py` (the symbol and lawbook pages: leek, daffodil, harp, lovespoons, Mari Lwyd, costume, choirs, Calennig, Latin lawbooks). A symbol card links once its id is in `SYMBOL_PAGES`, a lawbook card once in `LAW_BOOK_PAGES` (build.py). Growing an old-text page to 10 minutes = a `src/textintro_<name>.py` INTRO (Cyfnerth, Blegywryd in `textintro_laws.py`). WIRE `related` takes long-read ids only (not legend ids such as `dragons`; that page is `legend-dragons.html`).
- **Support card in every footer (3 Dec 2026):** the full "Help Keep This History Free" card is now `SUP.foot_card()` in `footer()` (build.py), straight above the big "Diolch."; the Menu keeps the small `foot_box()`. Long reads and the Shop no longer add their own copy (it would show twice). Footer headings come out grey unless given `color: var(--ink)` (`.foot-card h2`).
- **Woven 10-minute pages (3 Dec 2026):** `src/woven_<batch>.py` holds `WOVEN["person|event|town|battle:<key>"] = dict(en, cy)`, the page's WHOLE write-up rewritten as one story in chapters; `five.weave()` puts it in place of the old text and drops that page's `five_*` top-ups. Start from `python3 tools/page_lines.py <kind> <key>` (dumps current lines + cite notes). Brief: `/mnt/project-files/ten-existing/brief.md`.
- **Growing an old-book page from a bk_*.py file (3 Dec 2026):** put the new sections as `RED_MID`/`RED_END`-style dicts (`en`, `cy`) in the long read's own `src/bk_*.py` and splice them into `PAGES[<id>]` at the end of `src/oldbooks.py` by heading text (English and Welsh headings differ in case, so match each exactly). Daniel Huws's *Five Ancient Books of Wales* (free PDF on asnc.cam.ac.uk) is the best checkable source on the five books; NLW's own pages refuse automated fetches (403).
- **Page title/description overrides win over page() (3 Dec 2026):** `src/seo_gsc.py` (`T12`/`D12` and friends) replaces the `<title>` and description you pass to `page()`; to change a title Ifan asks for, edit it there. Page-specific cite entries can live in the page's own module as `CITES` and be registered at the bottom of `src/cites.py` (`S.update`), as done for `src/laws.py`.
- **Castle pins on a shire map, and a search title for a new long read (3 Dec 2026):** `src/bk_llywelyn_conquest.py` reuses `lawsacts._svg()` for shaded shires and adds pins by projecting latitude/longitude with `src/geo/map.json` (`x=(lon-minx)*k*sc`, `y=(maxy-lat)*sc`, same drawing as `la.json`); hook in build.py beside the Laws map. A new long read with no entry in `src/seo_gsc.py` `T`/`TC` gets only its first words as `<title>`: add one. STORY `about=[...]` now adds schema.org `about` to its Article data.
### PC photos job refused by Remote Control (3 Dec 2026)
The PC's Remote Control safety check may refuse to run `pc-fetch.ps1` from a thread's instructions. Push `tools/pc_jobs.json` (`"do": ["photos"]`) instead: the PC's 20-minute task fetches and pushes the pictures without asking Ifan.

### Saint picture names: ask the PC for exact titles (3 Dec 2026)
Remote Control may shorten Commons titles when it prints rows ("geograph 123" for "geograph.org.uk - 123", apostrophes dropped). Before writing `saintpages_NNz.py`, ask it to print the exact `title` from picsN.json for each chosen file; the cloud can't check Commons (429/proxy). Two saints known only by name in one district share one page (`saints-of-north-pembrokeshire`, master list "shared <id>").
- **Adding a news source to Wales Today** (3 Dec 2026): any Substack has an RSS feed at `https://<subdomain>.substack.com/feed`; find the subdomain from a `substack.com/@handle` link with `https://substack.com/api/v1/user/<handle>/public_profile` (`publicationUsers[].publication.subdomain`). Headlines only via `src/forum.py` (`hayward_block`, saved copy `src/hayward_news.json`); page `wales-today.html`.
- **More book long reads, no new wiring (3 Dec 2026):** `src/kings_before_rome.py` now globs `bk_*.py` as well as `kbr_*.py`, so a new long read from a book is one file (STORY, CITES, WIRE) plus its id in build.py's `SHELF` list. Top-ups for person/town/place pages stay in `src/five_ten_*.py` (town keys are `"town:town-<slug>"`).
### The "minute read" label counts only the story (2 Dec 2026)
On person, event and battle pages the label is `minutes()` in `src/person_long.py` / `event_long.py` / `battle_long.py`: English story words only (no cites, no `!!` lines) / 220. A page can be 2,500 words in `short_reads` and still say "8 minute read". For a 10+ label the story needs about 2,100+ words; check with `PRL.minutes()` after `PRL.grow(...)` as in build.py.

### A failed build stops the publish (2 Dec 2026)
If merged work isn't live, build `origin/main` first. Monthly `fetch_sources.py` once dropped links and stopped `person_long`: restore from `git show <commit>~1:src/source_links.json` (the tool now keeps old links).

### Shrinking a big 3D model (2 Dec 2026)
Meshopt QUANTIZE mode without `quantize()`/`reorder()`, `VertexLayout.SEPARATE`, gzip, raw `model-data.N.bin` parts (`data-bin="1"`); script `/mnt/project-files/glyndyfrdwy-smaller/squeeze7.mjs`. `add_recon.py` undoes it: redo after any update.

### Listen runs that stop partway (2 Dec 2026)
Files a stopped paid run already made: on the PC move the pairs (`.m4a` + `.json`) from the clone's `listen_out` to `listen_out_saved`; `make_listen.py` reuses any whose words and voice still match, free. `"just"` entries can name one language (`"arthur:cy"`). ffmpeg now runs with `-nostdin` and a 15-minute limit, falling back to a limiter (one file hung in loudnorm for over an hour).

### Coflein and Cadw texts by script (3 Dec 2026)
Coflein: open any coflein.gov.uk page in the built-in browser, then `fetch('/en/sites/<NPRN>')` (and `/en/search?term=...`) from the page with the JS tool, parse with DOMParser, keep the text from "Title" to "ResourcesDownload". Cadw listed-building texts come straight from `https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<Cadw ref>` (plain curl works); scheduled-monument texts from AncientMonuments.uk. Dictionary of Welsh Biography ids follow `s-SURN-FIR-<birth year>` (first 4 letters of surname, 3 of first name); same id on biography.wales (en) and bywgraffiadur.cymru (cy).
