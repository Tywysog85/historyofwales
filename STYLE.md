# Style

How History of Wales looks. Follow this when adding or changing a page, so the site stays one piece. How each part is built is in `SKILLS.md`; what the words say is in `EDITORIAL.md`.

## Colours

Set once in `:root` at the top of `src/head.html`. Use the names, never a new hex value.

| Name | Colour | Used for |
| --- | --- | --- |
| `--night` | #0e1118 | Page background (the site is dark) |
| `--slate`, `--slate-2` | #171c27, #202736 | Cards and panels |
| `--line` | #2e3647 | Borders and rules |
| `--ink` | #ece9e1 | Main text |
| `--muted` | #9ba2b0 | Small print, labels |
| `--dragon`, `--dragon-deep` | #f26a62, #c02c25 | The red of the dragon: highlights, New badges |

Each of the twelve ages has its own colour, `--e-<age>` (ancient red ochre, britons bronze green, roman pink, saints violet, kings gold, medieval dragon red, glyndwr poets' purple, tudor teal, revival chapel-window blue, industrial slate blue, modern hill green, today orange). An age's pages, cards and timeline dots use its colour and nothing else.

## Fonts

Three fonts, kept on the site in `src/static/fonts/`:

- **Gloock** (`--f-display`) for headings, the logo and big numbers, with `word-spacing: .1em` so short phrases read clearly.
- **Figtree** (`--f-body`) for all running text and buttons.
- **JetBrains Mono** (`--f-mono`) only for small upper-case labels (`.eyebrow`).

English headings are in Title Case ("Where These Words Come From"), done by the build in `src/titlecase.py`; Welsh headings keep Welsh capitalisation. Headings in sibling cards or list rows must all have the same size and font: no bigger style for "key" items. A drop cap only catches a page's first paragraph (`.story > p:first-child`).

## Cards and links

- **Whole cards are links.** Every card and list row is one big link (`wl-card` with an `a.wl` inside). Never add "Read more", "Read →", "The full story" or "Source ↗" to a card. Other buttons inside a card stay clickable on their own.
- **No repeated wording.** Cards next to each other each say something of their own, even when they are about the same person (a long read and a person page, say). Check with `tools/check_repeats.py`.
- Tap areas on phones are at least 44 × 44 px, without changing the look (see "Touch targets" in `SKILLS.md`).
- **Phones go down the page, not across** (Ifan, 23 Nov 2026): rows of cards, chips and filters wrap into a grid (two a row is usual) on phones; never a row that scrolls sideways. Older swipe rows (map, long reads, home strips) get changed when next touched.
- Every `<img>` has a width and height, so the page does not jump while pictures load.

## Spacing

- **Reading pages on a computer (Ifan, 1 Dec 2026, standing rule):** everything on the page (text, headings, tables, pictures, captions, boxes) widens with the browser, filling the page column up to the menu-bar width. Never put a narrower cap on them (no 40rem / 64ch line limits) in any audit or tidy. Kept in `src/wide_text.css`, guarded by `src/wide_text_rule.py`.

The gap between home page sections is one setting, `--home-gap` near the end of `src/v6.css` (about 56 px on a phone, 112 px on a wide screen). Ifan wants the gaps tight and even: change that value, not single sections.

## Reading text (Ifan, 29 December 2026, standing rule)

- **Never broken up.** Beside a sentence a source is only a small raised § (its name and link open with a tap; paper names it in full); a quotation is italic and the size of the text; short neighbouring paragraphs become one. `src/flow.css`, `src/flow.py`; the build stops if they are taken out. Never bring back the named source labels in the text or the large quotes.

## Pictures

- **Real pictures on every page**: a photograph or old artwork at the top, with its details (what it shows, who made it) straight under it: under the framed picture on a computer, at the foot of the picture band on a phone and on full-width pictures (Ifan, 22 Dec 2026; `src/pictures.py` `dress()`). Only freely licensed pictures (CC0, public domain, CC BY, CC BY-SA), each credited.
- **Never draw dragons by hand.** The flag dragon is the real flag artwork (`DSVG` in `src/app.js`), and the red and white dragons elsewhere are pictures of the 3D dragon. Hand-drawn dragons were rejected as fake.
- **When Commons has nothing**: a Geograph photo (through its copy on Commons, credit the photographer, CC BY-SA 2.0) or an engraving cut from one of the library's pre-1900 books (public domain, credit the book and year). How: SKILLS.md, "More picture sources when Commons has nothing".
- **Pictures in the text sit beside the paragraph about their subject** (Ifan, 15 December 2026): a photo of a stadium goes by the paragraph about that match, never in a random chapter. The build places each one by its caption (`src/person_pics_sport.place()`) and warns "picture not tied" when it can't; fix with an `AT` phrase (SKILLS.md).
- Drawn scenes from `src/art.py` are only a stand-in where no picture exists yet.
- **A picture on every card** (Ifan, 13 November 2026). A card shows the picture of the page it opens (`card_pic()` in `build.py`), never the stand-in picture of an age. People cards: the picture across the top (down the left side on phones); with no likeness, the age's picture dimmed behind their initials. Tiles: the photo where the drawing was. List rows: a small square at the side. Use the small copies (`src/thumbs.py`), `loading="lazy"` and `alt=""`. See SKILLS.md, "A picture on every card".
- **Picture backgrounds on plain panels** (Ifan, 13 November 2026): a fitting real picture under a dark veil (`src/panels.py`), never so light that the words get hard to read. Side-by-side panels take turns from a set of pictures, never the same one repeated.

## Movement

- The opening screen is a moving 3D scene: sky, mountains, castle and dragon (see "The opening screen" in `SKILLS.md`).
- **No Pause button** (Ifan, 13 November 2026). Old phones and slow connections get a still picture instead, and visitors who ask their device for reduced motion get no animation.
- Content must never depend on a script or an animation: anything that fades in is shown anyway if the script has not started.
- **Every 3D box** says "Best Viewed on a PC in Full Screen" (Cymraeg: "Gorau ar Gyfrifiadur ar Sgrin Gyfan") above the size line (Ifan, 3 and 5 December 2026; `src/recon3d.py`).

## Both languages

Every page exists in English and in Welsh (`cy/`), with the same layout. Welsh dates use CC and OC.

Money is always shown in pounds (£) in both languages, never dollars (Ifan, 15 Dec 2026): "about £3.8 million (9 million dollars)" / "tua £3.8 miliwn (9 miliwn o ddoleri)"; full rule in `EDITORIAL.md`, "Pounds, not dollars".
