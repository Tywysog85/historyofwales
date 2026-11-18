# To do

Open jobs for History of Wales. Tick a job off by deleting it. Keep this list short and current.

## Waiting on the owner

- **The Coelbren piece.** Waiting for the poem, by a poet older than Iolo Morganwg, that mocks the Coelbren alphabet. Any name, line or photo of a marked stone will do to start.
- **Photo check.** The photos of places, people and castles were picked by file name and have not been looked at. Any that are wrong should be swapped. The owner's own photos are welcome.

## Checking and sources

- **More photos of the inscribed stones** (`story-inscribed.html`): 53 of 213 have one. Near-misses to look at by eye: Penmachno group (PMCH1/2, PMCH1/3, PMCH2/1), Llangaffo, Llandysilio West, Llanaelhaearn Aliortus, Llanarth, Llanaber, Llanddew, Mathry, Llangan, Carmarthenshire Museum garden. Research files on the PC in `_work\inscribed` (delete when done). Welsh not yet Cysill-checked.
- **Take out the old-address forwarding** (added 17 November 2026) once fewer than 10 a day ask for the old `.html` addresses (Ifan's rule; about 9,800 a day on 17 November). Checked monthly on the 15th. How to check and how to remove it: `SKILLS.md`, "Old addresses forward to the new ones".
- **More photos.** 461 of the 516 people pages have a picture of their own (November 2026). The 55 left have no free picture on Commons that is certainly them: Ifan's own photos of their graves, plaques or places, or pictures from the National Library of Wales, would fill them.
- **Real recordings for the word buttons.** The words of the day, the phrases on `welsh.html` and the home page words use the device's own voice for now. MP3 files go in `src/static/audio/` (naming rules in `SKILLS.md`, "Welsh word of the day"). Own recordings, or free ones from Lingua Libre on Wikimedia Commons with credits.
- **Eisteddfod long read through Cysill.** The Welsh of `src/eisteddfod_cy.py` and the Welsh notes in `src/eisteddfod.py` (18 November 2026) have not been through Cysill yet.
- **Day-out planner through Cysill.** The words of `visit.html`, the 18 ready-made days (`visit-*.html`) and the lines for the great houses and museums in `src/visitplan.py` (14 November 2026) have not been through Cysill yet.

- **After the Wikipedia swap** (18 November 2026, PR #654; full list in project file `wikipedia-swap/full-list.md`):
  - A few chips still use weak or changed sites: britishlistedbuildings copies (use Cadw), Wikisource and Commons links, Grace's Guide, a BBC mirror on pages.dev, and old addresses now spam (byig-wlb.org.uk, pmsa.org.uk, wrexhamdiocese.org.uk, GTJ). Grep the chip urls and replace them.
  - Famous facts dropped for want of a page (Bassey's Banana Boat Song, Burton's Tony, Cale's Hallelujah, Samuel Griffith's High Court and others in the list): put each back as soon as a proper page is found.
  - On Ifan's PC, delete the finished work folder `_work\wikifetch` (`git worktree remove --force _work\wikifetch`, then `git worktree prune`, in `D:\Website\historyofwales.cymru`) with Ifan's OK: his PC blocked it as a delete.
  - The unused `wp()` chip definitions (about 3,250) can be deleted, then run `tools/wikipedia_left.py`.

## In progress

- **Every Welsh saint a page** (Ifan, 18 November 2026): batch 1 live (12 saints). Work queue and status: `notes/saints-master.md`; how: SKILLS.md "A page for every Welsh saint". About 400 left to check and write, in batches of 12.

## Ideas, not started

- More people, events and places for every age.
- **People still missing** (audit of 18 November 2026; the next to write, most important first): Arthur, Prince of Wales (son of Henry VII, named for Arthur); Zephaniah Williams and William Jones (the Chartist leaders beside John Frost); Gareth Jones of Barry (the journalist who told the world of the Ukrainian famine); Custennin Fendigaid (Constantine of Armorica); Paul Robeson and the Welsh miners; Dafydd Gam; Sir Thomas Picton; Gwladus Ddu; Sir John Wynn of Gwydir. Better pictures for Camber (MS Roll 1066), Edmund Tudor (his tomb) and Tudful (St Tydfil’s church) once Commons lets the cloud download them.
