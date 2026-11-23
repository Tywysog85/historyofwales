# To do

Open jobs for History of Wales. Tick a job off by deleting it. Keep this list short and current.

**The whole list of everything still to do, by date, is `notes/master-list.md`** (Ifan, 23 November 2026). Start there.

## Waiting on the owner

- **Photo check.** The photos of places, people and castles were picked by file name and have not been looked at. Any that are wrong should be swapped. The owner's own photos are welcome.

## Checking and sources

- **Record the coal long read again** (EN and CY) at the next weekly Listen recording (Mon 23 Nov or later): on 20 Nov 2026 the Senghenydd line was corrected to "the manager was fined £24 and the owners £10", and the old audio still says the owners were fined £24.
- **More photos of the inscribed stones** (`story-inscribed.html`): 59 of 213 have one (19 November 2026: two Commons sweeps of every Welsh stone category found 6 more). Still unsure, left out: Penmachno PMCH2/1 (Iustinus stone, which photo?), Llanddew (photo inscription does not read WALMIE), Llangaffo group, Margam and Carmarthenshire Museum group shots. Commons has little more: new photos would need Ifan or museum open-access images. Research files on the PC in `_work\inscribed` and `_work\stonepics` (delete when done). Welsh not yet Cysill-checked.
- **Take out the old-address forwarding** (added 17 November 2026) once fewer than 10 a day ask for the old `.html` addresses (Ifan's rule; about 9,800 a day on 17 November). Checked monthly on the 15th. How to check and how to remove it: `SKILLS.md`, "Old addresses forward to the new ones".
- **More photos.** 461 of the 516 people pages have a picture of their own (November 2026). The 55 left have no free picture on Commons that is certainly them: Ifan's own photos of their graves, plaques or places, or pictures from the National Library of Wales, would fill them.
- **Real recordings for the word buttons.** The words of the day, the phrases on `welsh.html` and the home page words use the device's own voice for now. MP3 files go in `src/static/audio/` (naming rules in `SKILLS.md`, "Welsh word of the day"). Own recordings, or free ones from Lingua Libre on Wikimedia Commons with credits.
- **Eisteddfod long read through Cysill.** The Welsh of `src/eisteddfod_cy.py` and the Welsh notes in `src/eisteddfod.py` (18 November 2026) have not been through Cysill yet.
- **Wales for peace long read through Cysill.** The Welsh of `src/peace_cy.py` and the Welsh notes in `src/peace.py` (19 November 2026) have not been through Cysill yet. Also welcome: person pages for Gwilym Davies (1879–1955) and Lord Davies (1880–1944), and timeline events for 1873 (arbitration motion) and 1938 (Temple of Peace opens).
- **Changed the world long read through Cysill.** The Welsh of `src/worldchangers_cy.py` and the captions in `src/worldchangers.py` (19 November 2026) have not been through Cysill yet. Offered to Ifan: person pages for Thomas Jones (1810–1849), who first wrote down the Khasi language, and William Morgan (1750–1833), Richard Price’s nephew, the actuary he trained.
- **Day-out planner through Cysill.** The words of `visit.html`, the 18 ready-made days (`visit-*.html`) and the lines for the great houses and museums in `src/visitplan.py` (14 November 2026) have not been through Cysill yet.
- **After the Wikipedia swap** (18 November 2026, PR #654; full list in project file `wikipedia-swap/full-list.md`):
  - A few chips still use weak or changed sites: britishlistedbuildings copies (use Cadw), Wikisource and Commons links, Grace's Guide, a BBC mirror on pages.dev, and old addresses now spam (byig-wlb.org.uk, pmsa.org.uk, wrexhamdiocese.org.uk, GTJ). Grep the chip urls and replace them.
  - Famous facts dropped for want of a page (Bassey's Banana Boat Song, Burton's Tony, Cale's Hallelujah, Samuel Griffith's High Court and others in the list): put each back as soon as a proper page is found.
  - On Ifan's PC, delete the finished work folder `_work\wikifetch` (`git worktree remove --force _work\wikifetch`, then `git worktree prune`, in `D:\Website\historyofwales.cymru`) with Ifan's OK: his PC blocked it as a delete.
  - The unused `wp()` chip definitions (about 3,250) can be deleted, then run `tools/wikipedia_left.py`.

- **Left for later from the site check of 23 November 2026:** copy the 157 pictures that still load from commons.wikimedia.org (202 pages: saints, the people list, the inscribed stones, some home cards) onto the site with `tools/fetch_photos.py`; split or add "show more" to the longest lists (`/en/people/`, `/en/picture-credits`, `/en/onthisday`); trim the home page's picture weight (about 1 MB without the 3D: smaller thumbnails, fewer at first on phones). Also the Harlech 3D viewer has no Welsh version and no site header (its labels are Ifan's, English only).

## In progress

- **Every Welsh saint a page** (Ifan, 18 and 19 November 2026; all by 1 December): batches 1–3 live (77 saints; batch 3 of 53 on 23 Nov). Daily run at 10 AM, 23–30 Nov, about 44 a run. Work queue and status: `notes/saints-master.md` (307 "to write" left on 23 Nov, some still to mark "not Welsh"); how: SKILLS.md "A page for every Welsh saint".
- **Dictionary of Welsh Biography people** (Ifan, 20 November 2026): 367 important people without a page, ranked in `notes/dwb-people-todo.md`. Daily from Mon 23 Nov 10 AM: 8 a day to 30 Nov, then 20 a day.
- **Coflein historic sites** (Ifan, 20 November 2026): 190 sites people visit without a page, ranked in `notes/coflein-sites-todo.md`. Same daily run: 4 a day to 30 Nov, then 10 a day.

## Ideas, not started

- More people, events and places for every age.
- **Civil War trail** (19 November 2026): the Civil War long reads (`src/civilwar.py`) are live; a trail (Raglan, St Fagans, Pembroke, Colby Moor, Conwy, Harlech) waits for the Monday trails batch, as trails go in sixes. Welsh of `src/civilwar_cy.py` and the new Civil War person, place and event pages not yet Cysill-checked. Portrait licences of Owen, Worcester, Williams and Carbery taken as public domain (old prints); the Commons pages could not be opened from the cloud to confirm.
- **People still missing** (audit of 18 November 2026; the next to write, most important first): Arthur, Prince of Wales (son of Henry VII, named for Arthur); Zephaniah Williams and William Jones (the Chartist leaders beside John Frost); Gareth Jones of Barry (the journalist who told the world of the Ukrainian famine); Custennin Fendigaid (Constantine of Armorica); Paul Robeson and the Welsh miners; Dafydd Gam; Sir Thomas Picton; Gwladus Ddu; Sir John Wynn of Gwydir. Better pictures for Camber (MS Roll 1066), Edmund Tudor (his tomb) and Tudful (St Tydfil’s church) once Commons lets the cloud download them.
