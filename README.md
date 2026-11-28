# History of Wales (Hanes Cymru)

A proud, bilingual (English and Cymraeg) history of Wales, live at [historyofwales.cymru](https://historyofwales.cymru).

## What is on it

- **Twelve ages**, from the first people in the caves to Wales today, each with its own page.
- **A timeline** of 453 events, each with its own full page, sources and pictures.
- **A map** of 143 historic places, and a Kingdoms view showing Wales at 13 moments in time.
- **539 people**, from the Red Lady of Paviland to today, each with a field (kings, poets, scientists, sport and more), and a **Welsh world firsts** page (`firsts.html`).
- **Kings and princes**: every royal line, kingdom by kingdom (12 kingdoms of Wales and 5 of the Old North), and the kings and princes of all Wales.
- **Saints of Wales**: 68 saints in ten regions, with the 130 llannau and holy places named after them on a map, a llan name decoder and a saints’ calendar.
- **47 long reads**, 21 legends in five sections, a Mabinogion page with all eleven tales, symbols and traditions.
- **On this day in Welsh history**: 523 entries covering every day of the year, on the home page and on `onthisday.html`.
- **Games**: a daily challenge, a quiz, a map game, Welsh names, word pairs and more, plus **Ride with Glyndŵr, 1400** (a story where you choose) and a walk through **Llys Rhosyr in 3D**.
- **For teachers**: twelve teacher packs for the Curriculum for Wales, one per age.
- **Books and authors**: every book in the reading lists, with notes on the authors.
- Every page in **English and Cymraeg**; at tidy addresses by language and kind (`/en/people/…`, `/cy/pobl/…`; see SKILLS.md, `src/routes.py`).

## The other notes in this folder

- `EDITORIAL.md`: the rules for how the site is written. Read this before changing any text.
- `STYLE.md`: how the site looks: colours, fonts, cards, spacing, pictures and movement.
- `SOURCES.md`: which sources to trust first, and how to check and cite them.
- `TODO.md`: the open jobs.
- `CLAUDE.md`: start here: the key rules on one page, and how to save usage.
- `SKILLS.md`: how things are done, step by step, added to each time something new is learnt. Older, longer notes are in `notes/skills-archive.md` (read only the part you need, found through `notes/skills-index.md`).

## How it is built

Everything is plain HTML, CSS and JavaScript. There is no framework and nothing to install. `build.py` reads the files in `src/` and writes the finished site to `_site/`.

| To change | Edit |
| --- | --- |
| Events, people, places | `src/data.py`, `src/more.py`, `src/places2.py` (extra items are merged in and sorted by year) |
| The people added in November 2026, every person’s field, and the Welsh firsts | `src/people2a.py` onwards (`people2b.py`, `people2c.py` …), gathered by `src/people2.py`; the fuller person pages are in `src/person_long_<age>.py`, gathered by `src/person_long.py` |
| The reference pages: Look it up, the A–Z, quick answers, towns, battles, key documents, topic guides, maps through time and the historic sites map | `src/refpages.py` lays them out; the words are in `src/ref_az.py`, `src/ref_faq.py`, `src/ref_towns.py`, `src/ref_battles.py`, `src/ref_docs.py`, `src/ref_topics.py`, `src/ref_maps.py` and `src/ref_sites.py` (data from `tools/sites_fetch.py`) |
| A history page for every town (`town-<slug>.html`) | `src/townpages.py` lays them out; the stories are in `src/town_long_north.py`, `src/town_long_mid.py` and `src/town_long_south.py`, the photos in `src/town_pics.py`, the extra towns in `src/towns_more.py` |
| The weekly quiz and its leaderboard | `src/weeklyquiz.py` writes the weeks into `src/quiz_weeks.json`; `src/static/weekly.js` runs the page; `worker/` is the leaderboard (Cloudflare); hide a nickname in `src/quiz_hidden.json` |
| Longer histories of people and places, trails, teacher notes | `src/long.py`, `src/trails.py` (the newer trails) |
| The twelve ages | `src/ages.py`, `src/ages9.py`, `src/ages12.py` (the last word: it moves everything into the right age) |
| Long reads, legends, symbols, facts | `src/features.py`, `src/legends2.py`, `src/mabinogion.py`, `src/pride.py`, `src/pride2.py`, `src/pride3.py`, `src/hywel.py`, `src/iolo.py`, `src/christianity.py` |
| The Kingdoms map | `src/kingdoms.py` |
| A page for every timeline event, and its full story | `src/eventpages.py` and `src/events_more.py`; the full stories are in `src/event_long_<age>.py`, gathered by `src/event_long.py` |
| The castles map | `src/castles.py`, `src/castles_data.json`, `src/static/castles.js` |
| Plan a day out (`visit.html`) and the 18 ready-made days out (`visit-*.html`) | `src/visitplan.py`; the planner in the browser is `src/static/visitplan.js` (check the two agree with `python3 tools/visit_check.py`) |
| Teacher packs (`pack-*.html`) | `src/teachpacks.py` |
| Family history: surnames, ap and ferch, finding your ancestors (`family-history.html`) | `src/family.py` |
| Ride with Glyndŵr (`ride-glyndwr.html`) and Llys Rhosyr in 3D (`llys-rhosyr.html`) | `src/ride.py`, `src/llys.py` (3D code in `tools/llys3d.src.js`) |
| The Welsh pages under `cy/` | `src/welshpages.py` (made by itself from every page) |
| On this day (`onthisday.html` and the home page panel) | `src/onthisday.py`, `src/onthisday.css` |
| Kings and princes of each kingdom (`kings.html`, `kings-*.html`) | `src/royal.py` |
| Saints of Wales (`saints.html`, `saints-*.html`) | `src/saints.py`; map and decoder in `src/static/saints.js` |
| Photos and their credits | `src/photos.py`, `src/photos2.py` |
| Photo gallery: categories, and its 258 pictures with credits | `src/gallery.py`, `src/gallery_photos.py`, `src/static/gallery/` |
| Drawn pictures | `src/art.py` |
| The home page and opening screen | `src/head.html`, `src/body.html`, `src/app.js`, `src/extra.css`, `src/v6.css`; the 3D dragon, mountains and castle in `tools/*.src.js`, built into `src/static/hero3d.js` |
| Games, menu, badges, search | `src/static/play.js`, `src/static/site.js`, `src/static/search.js` |
| Menu and footer shared by every page | `nav()` and `footer()` in `build.py` |
| Icons and the share picture | `src/static/`, made by `tools/make_images.js` |
| The small line drawings (castle, crown, pin …), published as `sprite.svg` | the `<symbol>`s in `src/head.html` |
| The About page, the author’s name, the “Last updated” lines and how to report a mistake | `src/about.py` |
| When each item was added (newest first, the Just added strips, the New badges) | `src/added.py`, `src/added.json` (filled in by the build: commit it) |

To build and look at it on your own computer:

```
python3 build.py
python3 -m http.server -d _site 8000   # then open http://localhost:8000
```

## Publishing

Changes are made on a branch and published by merging a pull request into `main`. Ifan's Mini-PC builds `main` and publishes it to Cloudflare Pages every hour on the hour when `main` has changed, so merged work goes live within about an hour (see SKILLS.md, "Publishing"). `deploy.yml` runs daily and by hand, not on every push.

GitHub Actions emails are switched off in Ifan's settings. Only three real problems reach him, as a GitHub issue assigned to him (`tools/tell_ifan.sh`): the website did not go live, a page is missing from the live site, or the weekly email did not go out. Every other workflow always ends as passed (see SKILLS.md, "Emails from GitHub: only real problems").

## Visitor statistics

Visitors are counted with [GoatCounter](https://www.goatcounter.com), which uses no cookies and needs no cookie banner. The dashboard is at [historyofwales.goatcounter.com](https://historyofwales.goatcounter.com).

## Adding photos

Photos are linked from Wikimedia Commons in `src/photos.py`. The gallery's pictures are stored on the site itself (`src/static/gallery/`), with the photographer and licence of each in `src/gallery_photos.py`; when a place or person has a gallery picture, their page uses it. Pages without a photo show a picture drawn in code by `src/art.py`. Use only photos you own or that carry a free licence, and credit the photographer and licence on the page.

Wikimedia, Geograph and archive.org are blocked from Claude's cloud computer, so pictures are fetched by Ifan's PC: see "Jobs on the Mini-PC" and "More picture sources when Commons has nothing" in `SKILLS.md` (`tools/book_pictures.py` cuts engravings out of the library's old books).

## Credits for artwork

- **Dragon of the flag** (castle flag, and the stand-in sky dragon): vector artwork from the [flag-icons](https://github.com/lipis/flag-icons) project, MIT licence, copyright (c) 2013 Panayiotis Lipiridis.
- **Lifelike dragon** (`src/static/draig.glb`): the site's own, built from nothing in code by `tools/dragon/make_dragon.py` (Blender) from a picture Ifan gave of the dragon wanted, with scale and wing-skin pictures drawn by `tools/dragon/textures.py`. Nothing in it is borrowed. The red and white dragon pictures (`dragon-red.webp`, `dragon-white.webp`) are renders of it.
- **People in the 3D courts** (`src/static/court/folk/people.glb`): bodies, skin textures, eyes, eyebrows, eyelashes, beards and hair from [MakeHuman](http://www.makehumancommunity.org) (base mesh, targets and proxies; MakeHuman shares all its core assets under CC0, see [its licence page](https://static.makehumancommunity.org/about/license.html), though the old file headers in the npm copy still name the AGPL), read from the `makehuman-data` npm package; the clothes, skeleton and movements are made in `tools/folk/make_people.py`. Animals (`animals.glb`) are made from scratch in `tools/folk/make_animals.py`.
- **Buildings in the 3D courts** (`src/static/court/tex/stone*`, `daub*`, `lime*`, `thatch*`, `slate*`, `oak*`, `boards*`, `bark*`): photographed materials "Stone Wall", "White Plaster 02", "Thatch Roof Angled", "Roof Slates 02", "Rough Wood", "Old Planks 02", "Bark Brown 01" (the palisade logs) and "White Plaster Rough 01" (limewash, laid over "Stone Wall") from [Poly Haven](https://polyhaven.com), CC0; recoloured and resized by `tools/fetch_court_textures.py`.
- **Soft shadows in the 3D courts**: [N8AO](https://github.com/N8python/n8ao) by N8python, CC0 (`tools/vendor/n8ao`).
- **Fire sound in the 3D courts** (`src/static/court/fire.mp3`): "Fireplace" by inchadney on [Freesound](https://freesound.org/people/inchadney/sounds/132534/), CC0, as tidied for the MoodyRain project.
- **three.js** (inside `src/static/hero3d.js` and `src/static/llys3d.js`): MIT licence, copyright three.js authors.
- **Castle walls and crag** (`stone.webp`, `rock.webp`, `detail.webp` and their `-n` relief maps in `src/static/`): photographs "Castle Wall Slates" and "Aerial Rocks 02" from [Poly Haven](https://polyhaven.com), CC0 (free for any use, no credit required).
- **The mountains** (`eryri-h.webp`, `eryri-c.webp`, `eryri-n.webp`): made from Mapzen Terrain Tiles on AWS (terrarium format), whose height data for Wales comes from open survey sources such as SRTM and EU-DEM. Attribution asked for: "Mapzen, and the terrain data sources".

## Other things worth knowing

- **Search**: `build.py` writes `search.json`; `src/static/search.js` runs the magnifier button and the `/` shortcut.
- **History near you**: the town list is in `src/towns.py`.
- **Learn Welsh** (`welsh.html`) and the word of the day on the home page: words and phrases are in `src/cymraeg.py`.
- **Pronunciation**: MP3s go in `src/static/audio/` (see the README there). Without them, the play buttons use the device's own voice.
- **Your journey** (`journey.html`) shows what a visitor has read and the badges they have earned. It is stored only in their browser.
- **The twelve ages**: see "Adding or splitting an age" in `SKILLS.md`.
- **Accuracy**: checking facts against sources is an open job in `TODO.md`.
