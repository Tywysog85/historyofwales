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

- Scripts in `_work\jobs\` (not in git; own clone `_work\jobs\clone`, log `jobs.log`). Daily 09:30 live check (`tools/live_check.py`), Mondays 10:00 link check (`tools/check_links.py` → `notes/link-report.md`), monthly `fetch_sources.py` (1st) and `sites_fetch.py` (2nd). Emails only on a real problem (`tell-ifan.py`, once a day), except the live check, which since 4 Dec 2026 pushes `alerts/live-check.txt` to the `pc-alerts` branch instead (`-Test` fakes one) for the hourly cloud check to tell Ifan in chat (`tools/pc_alerts.py`).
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

Full wording of the 4 Dec entries: archive, "New skills as of 4 December 2026, evening (word for word)".

### Rules from Ifan (3–4 Dec 2026)
- Every 3D box: "Best Viewed on Full Screen" / "Gorau ar y Sgrin Gyfan" above "About NN MB to load" (`place_block`, `src/recon3d.py`, class `rc-full`); keep `mb` in RECONS current.
- Menu big list `NAV_BIG` (`build.py`): Home + 11, same on PC and phone, subtitles in both languages. Never link glaniad.com.

### New pages and hubs (4 Dec 2026)
- Long read in `src/lr_<name>.py` (auto-loaded with `kbr_*`/`bk_*`; copy `src/lr_calennig.py`, never `import refs`); then `pictures.py` EXTRA, `src/localstories.py` `STORIES`, the town `see` list, What's New. Symbol card: `SYMBOLS` (`features.py`), `SYMBOL_PAGES`, `sym_pic`, "lit" Menu group.
- News-led long read: model `src/llandovery_college.py`; confirm dates in two outlets. Local Stories hub `src/localstories.py` (class `locs-back`, not `ls-back`). Universities: `src/unis.py` + `place_long_uni_<id>.py`, hub `src/unishub.py`. Archives hub `src/archives.py` (static chips with `data-v`).
- Searched place with no page: village `T(...)` in `src/villages.py` + `five_ten_*` ADD; hill or site `dict(id=...)` in `src/more.py` + `place_long_<era>_<x>.py`.
- Pasted draft into an event page: reweave in `src/woven_<name>.py`; anchors from headings (`head_ids`). Research finds: add a fig to `LONG` `figs`, `!! key` in ADD text.
- Extra People group: `EXTRA` in `src/people2.py` (key also in `FIELDS`). Shop cards: `secs` in `shop_main()` (`src/support.py`), `buy=(url, price)`; only things Ifan sells.
- Splitting long lists: `onthisday_pages()` (`otd_href`/`otdHref`), `whatsnew_pages()` (`WN_LATEST`), `PCR.pages()`; new pages need a PAGE picture and `1px solid var(--edge)` with a coloured strip.

### Site behaviour (4 Dec 2026)
- Reading-time labels: `src/read_time.py` (`RT.fix`) recounts every "N min" at 230 wpm; `mins=` no longer matters.
- UK date in the browser: `ukYMD()`/`ukKey()`; test `node tools/review_checks_test.js`. Welsh 404 `cy/404.html` (`not_found_cy()`). `first_published()` matches What's New within 3 days.
- Phone Filter button `sf_toggle()`/`SF_FOLD_JS` (`src/browse.css`). Share box `story_end_box()` after `<!--read-next-->`, `.fb-share` (not `share-row`). Print: `@media print` in `src/v6.css`.
- Lighter home: `data-home-more.js` via `loadMore(cb)`; search loads `search-core.json` then `search-text.json`. Offline cache: `src/static/sw.js` (3D parts own cache, 250 MB max; "waitUntil" check).
- IndexNow import loop fixed (`getattr(_KBRF, "WIRE", {})`); `build.py` stops if `import seo, routes` fails.
- Wales Today: Golwg360 RSS `https://golwg.360.cymru/ffrwd`, Senedd "Latest" cards by urllib, add to `WT_SOURCES` (`src/forum.py`), copy in `src/wales_today_news.json`.

### Research and pictures (4 Dec 2026)
- Commons 429 from the cloud: run `api.php` queries in the PC's built-in browser, or retry with 30 s waits; `Special:FilePath/<file>?width=600` still downloads; `tools/fetch_photos.py` runs from the cloud (re-run after 429).
- Built-in browser on the PC for journals.library.wales, rcahmw.gov.uk, library.wales, Coflein; ideas list `book-pages/welsh-journals-ideas-4dec.md`.
- Old books: archive.org `advancedsearch.php` then `_djvu.txt` before any OCR; scanned Acts: `pdftoppm -r 130`. Word sweeps: skip slugs, quotes, `word=` args, "never" lines; `py_compile` after.
- Welsh page showing to English searchers: a `TC`/`DC` title in `src/seo_gsc.py`. Phone overflow finder: Playwright at 375 px, elements past `clientWidth`.
- Saints to ten minutes: list `work/saints-research/grow-to-ten.md`, one helper per batch file, check `five_b*.py` for repeats.
- PC alert to chat: PC force-pushes a file to branch `pc-alerts`; the hourly check reads it with `git show FETCH_HEAD:<file>`. Builds past midnight fail the today.html check: build again.

Full wording of the entries below: archive, "New skills as of 3 December 2026, evening (word for word)".

### Ifan's CGI: upload, replace, review (3 Dec 2026)
- Upload/replace: fetch his newest copy from the PC, run `add_recon.py` (now via `python3 -c "import sys,runpy;sys.path.insert(0,'src');import refs,routes;sys.argv=['tools/add_recon.py','<outputs>','<id>'];runpy.run_path('tools/add_recon.py',run_name='__main__')"`, circular import), entry in `src/recon3d.py`, test every stop with `tools/recon_stops_test.js` on phone, poster via `tools/recon_poster.js` (or keep the old `poster.webp`), What's New line, old tour `RETIRED`; say "live" only once `version.txt` has the merge. Welsh viewer words: `tools/recon_cy/<id>.json`, `add_recon.py --cy <id>`; never touch his app.js.
- Review: picture every stop, mark problems on the screenshots, save numbered JPGs plus `review.md` (right / fix / stories to add / sources: Cadw, Coflein) in `/mnt/project-files/<place>-review/` (re-checks in `second-check/` etc., real photos in `reference/`). Never change his files.

### Ebook rebuild after proof edits (3 Dec 2026)
Book-only date labels in `KD_YEAR` (`tools/make_ebook.py`); text in `src/data.py`. If the site moved on, build from the proofed commit plus only the approved edits (`git worktree add --detach`, `git apply`, `OUT=... python3 tools/make_ebook.py`). Check credit splits with `pdftotext -layout` first.

### Site fixes of 3 Dec (3 Dec 2026)
What's New key `"YYYY-MM-DD|link"` splits one day's line; poem contents for library parts with 5+ poems (`poem_toc`, `#poem-47`, `#poem-47-en`); closed places `STATUS` in `src/visit.py`; quiz feedback `.lw-fb` in `src/schooltrails.py`.

### Pages and long reads (3 Dec 2026)
- Short texts/ page: `INTRO[id]=dict(en,cy,at=N)` in `src/textintro_ten_*.py`, then remove it from `src/short_reads_known.txt`. Symbol/lawbook reads `lr_*.py` (`SYMBOL_PAGES`/`LAW_BOOK_PAGES`); book reads `bk_*.py` plus id in `SHELF`; old-book sections spliced in `src/oldbooks.py` by exact heading.
- Woven pages: `src/woven_<batch>.py` `WOVEN["kind:key"]`, start with `python3 tools/page_lines.py <kind> <key>`. Town top-up keys `"town:town-<slug>"`.
- Titles: `src/seo_gsc.py` overrides `page()`. Footer support card `SUP.foot_card()`. Shire maps with pins: `src/bk_llywelyn_conquest.py`.
- "Minute read" label counts story words only (`minutes()` in `person_long`/`event_long`/`battle_long`): 10+ needs ~2,100 story words.
- Pasted draft on a page that exists (Bruts, 3 Dec): grow the old long read, don't duplicate. `src/seo_gsc.py` already holds keys for many pages: grep first and edit that key, as a new key higher in the same dict is silently overridden.

### PC jobs and research (2–3 Dec 2026)
- Remote Control may refuse `pc-fetch.ps1`: push `tools/pc_jobs.json` (`"do": ["photos"]`) instead. It may also shorten Commons titles: ask for exact `title`s from picsN.json.
- Reuse same-day PC stats; GoatCounter `pages` are 30-day totals, new pages from Search Console `pages_last_2_days`.
- Coflein: built-in browser, `fetch('/en/sites/<NPRN>')`, DOMParser. Cadw: `cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=<ref>` (curl). DWB ids `s-SURN-FIR-<year>`.
- Substack feeds: `https://<sub>.substack.com/feed` (subdomain from `substack.com/api/v1/user/<handle>/public_profile`); Wales Today headlines in `src/forum.py` (`hayward_block`).
- Shared saint page for two name-only saints of one district (master list "shared <id>").

### Publishing, 3D size and audio (2 Dec 2026)
- Not live? Build `origin/main`: a failed build stops the upload (restore `src/source_links.json` from `git show <commit>~1:...`).
- Shrink a big model: meshopt QUANTIZE without `quantize()`/`reorder()`, `.bin` parts (`data-bin="1"`), script `/mnt/project-files/glyndyfrdwy-smaller/squeeze7.mjs`; redo after `add_recon.py`.
- Stopped Listen run: move `.m4a`+`.json` pairs to `listen_out_saved` (reused free); `"just": ["arthur:cy"]`; ffmpeg `-nostdin`, 15-minute limit.
