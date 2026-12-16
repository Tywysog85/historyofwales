# To do: detail for some jobs

**The one list of everything still to do is `notes/master-list.md`** (Ifan, 23 November 2026). This file only holds detail that a line there points to. Delete a section when its job is done.

## Inscribed stones photos (`story-inscribed.html`)

59 of 213 have one (two Commons sweeps, 19 Nov 2026). Unsure, left out: Penmachno PMCH2/1 (Iustinus stone, which photo?), Llanddew (photo does not read WALMIE), Llangaffo group, Margam and Carmarthenshire Museum group shots. New photos need Ifan or museum open-access images.

## People pages without a picture

461 of 516 had their own (Nov 2026). The rest have no free Commons picture that is certainly them: Ifan's photos of graves, plaques or places, or National Library of Wales pictures, would fill them. Better pictures wanted for Camber (MS Roll 1066), Edmund Tudor (his tomb) and Tudful (St Tydfil's church).

## Old-address forwarding

Take out the 301s (added 17 Nov 2026) once fewer than 10 a day ask for old `.html` addresses (about 9,800 a day on 17 Nov). Checked on the 15th of each month; how: archive "Old addresses forward to the new ones".

## Welsh word buttons

Words of the day, `welsh.html` phrases and home-page words use the device's voice. MP3s go in `src/static/audio/` (naming: archive "Welsh word of the day"): own recordings or Lingua Libre files on Commons, with credits.

## After the Wikipedia swap (PR #654, 18 Nov 2026; list in project file `wikipedia-swap/full-list.md`)

- Weak chip sites to replace: britishlistedbuildings copies (use Cadw), Wikisource and Commons links, Grace's Guide, a BBC mirror on pages.dev, and dead addresses now spam (byig-wlb.org.uk, pmsa.org.uk, wrexhamdiocese.org.uk, GTJ). Grep the chip urls.
- Facts dropped for want of a page (Bassey's Banana Boat Song, Burton's Tony, Cale's Hallelujah, Samuel Griffith's High Court and others in the list): put back when a proper page is found.
- Delete the ~3,250 unused `wp()` chip definitions, then run `tools/wikipedia_left.py`.

## Site check of 23 Nov 2026, left for later

Copy the 157 pictures still loading from commons.wikimedia.org (202 pages: saints, people list, inscribed stones, some home cards) with `tools/fetch_photos.py`; split or "show more" on the longest lists (`/en/people/`, `/en/picture-credits`, `/en/onthisday`); lighter home-page pictures (about 1 MB without the 3D). The Harlech 3D viewer has no Welsh version and no site header (its labels are Ifan's, English only).

## Civil War trail

The Civil War long reads (`src/civilwar.py`) are live; the trail (Raglan, St Fagans, Pembroke, Colby Moor, Conwy, Harlech) waits for the next set of six trails. Portraits of Owen, Worcester, Williams and Carbery taken as public domain (old prints), not confirmed on Commons from the cloud.


## Money in pounds: later improvements (outside audit, 16 Dec 2026)
Not needed now (coordinator, 16 Dec): a central money-records file that holds each original sum, date, currency and rate and writes the EN and CY figures from it; a scan of the built pages (`_site`) as well as `src/`; unit tests for the pounds rule. Undated Canadian totals for Terry Matthews (Wesley Clover, Lumiere Gala) are given as ranges in pounds until a dated source is found.
