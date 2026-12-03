"""Ko-fi and Patreon support, and the Shop page (Ifan, 29 Nov 2026: yes to the end-of-read card, the footer line,
the line under the byline, Patreon beside Ko-fi, and a Shop page in the Menu with items "coming soon").
Change the links here; build.py calls foot_card() (every page's footer), byline_link(), foot_box() (Menu) and shop_main()."""
KOFI = "https://ko-fi.com/historyofwales"
PATREON = "https://www.patreon.com/cw/historyofwales"
TWELVE_AGES_EBOOK = "https://ko-fi.com/s/264a3537ae"   # Ifan's Ko-fi Shop product (2 Dec 2026)


def _bi(en, cy):
    return f'<span class="l-en" lang="en">{en}</span><span class="l-cy" lang="cy">{cy}</span>'


def _btns(shop=False):
    return (f'<div class="sup-row"><a class="btn solid" href="{KOFI}" target="_blank" rel="noopener">☕ {_bi("Buy Me a Cup of Tea (Ko-fi)", "Prynwch baned i mi (Ko-fi)")} →</a>'
            f'<a class="btn" href="{PATREON}" target="_blank" rel="noopener"><span class="sup-heart">♥</span> {_bi("Support Monthly (Patreon)", "Cefnogi bob mis (Patreon)")} →</a>'
            + (f'<a class="btn" href="shop.html">{_bi("Shop", "Siop")} →</a>' if shop else '') + '</div>')


def end_card(hid="sup-h", foot=False):
    """The "Help Keep This History Free" card. Since 3 Dec 2026 (Ifan: "put Diolch below the Help Keep This History Free,
    on every page") it sits in the footer of every page, straight above the big "Diolch.", with a Shop button added."""
    return (f'<aside class="sup-card{" foot-card" if foot else ""}" aria-labelledby="{hid}">'
            f'<p class="eyebrow">{_bi("Keep It Free", "Am ddim i bawb")}</p>'
            f'<h2 id="{hid}">{_bi("Help Keep This History Free", "Helpwch i gadw’r hanes hwn am ddim")}</h2>'
            f'<p>{_bi("I write every page of this site myself, from the old records, and it is free for everyone to read. If it has helped you, you can help keep it going for the price of a cup of tea. Monthly supporters on Patreon help me add new pages, 3D castles and recordings.", "Rwy’n ysgrifennu pob tudalen ar y wefan hon fy hun, o’r hen gofnodion, ac mae am ddim i bawb ei darllen. Os yw wedi bod o help i chi, gallwch helpu i’w chadw i fynd am bris paned o de. Mae cefnogwyr misol ar Patreon yn fy helpu i ychwanegu tudalennau newydd, cestyll 3D a recordiadau.")}</p>'
            + _btns(shop=foot) +
            f'<p class="sup-small">{_bi("The site stays free for everyone, whether you give or not. Diolch.", "Mae’r wefan yn aros am ddim i bawb, p’un a ydych yn rhoi neu beidio. Diolch.")}</p></aside>')


def byline_link():
    return (f'<a class="sup-by" href="{KOFI}" target="_blank" rel="noopener">♥ '
            f'{_bi("Free to read, kept going by readers: support the site", "Am ddim i’w darllen, diolch i’r darllenwyr: cefnogi’r wefan")}</a>')


def foot_card():
    """The footer of every page: the full support card (Diolch follows it in build.py)."""
    return end_card("sup-foot-h", foot=True)


def foot_box():
    """The small box, kept for the Menu only."""
    return (f'<div class="foot-sup"><b>{_bi("Support the Site", "Cefnogi’r wefan")}</b>'
            f'<span>{_bi("Every page is free. A cup of tea’s worth helps me add more.", "Mae pob tudalen am ddim. Mae pris paned yn fy helpu i ychwanegu mwy.")}</span>'
            f'<a class="btn solid" href="{KOFI}" target="_blank" rel="noopener">☕ Ko-fi</a> '
            f'<a class="btn" href="{PATREON}" target="_blank" rel="noopener">♥ Patreon</a> '
            f'<a class="btn" href="shop.html">{_bi("Shop", "Siop")} →</a></div>')


def shop_main(card_img):
    """The Shop page's sections below its hero. card_img(path) gives a page's picture (src/pictures.py)."""
    soon = _bi("Coming soon", "Yn dod yn fuan")

    def card(img, en, cy, pen, pcy, era, buy=None):
        """buy=(url, price): a real Buy button; otherwise "Coming soon"."""
        end = (f'<p class="shop-buy"><b>{buy[1]}</b> <a class="btn solid" href="{buy[0]}" target="_blank" rel="noopener">{_bi("Buy on Ko-fi", "Prynu ar Ko-fi")} →</a></p>'
               if buy else f'<p class="shop-soon">{soon}</p>')
        return (f'<div class="p-card shop-card" data-era="{era}"><span class="p-pic">{img}</span><div class="p-txt">'
                f'<h3>{_bi(en, cy)}</h3><p>{_bi(pen, pcy)}</p>{end}</div></div>')

    def recon(cid):
        return f'<img class="scene photo" src="t/recon-{cid}-poster-400.webp" alt="" width="400" height="266" loading="lazy" decoding="async" style="object-fit:cover">'

    cover = '<img class="scene photo" src="shop/twelve-ages-cover.webp" alt="" width="600" height="900" loading="lazy" decoding="async" style="object-fit:cover">'
    secs = [
        (("The Twelve Ages of Wales: the Ebook", "Deuddeg oes Cymru: yr e-lyfr"),
         ("My book of the whole history of Wales, age by age, 344 pages. You get a PDF to read or print and an EPUB for Kindle, Apple Books, Kobo or any e-reader.",
          "Fy llyfr ar holl hanes Cymru, oes wrth oes, 344 tudalen, yn Saesneg. Cewch PDF i’w ddarllen neu ei argraffu ac EPUB i Kindle, Apple Books, Kobo neu unrhyw e-ddarllenydd."),
         [(cover, "The Twelve Ages of Wales", "The Twelve Ages of Wales", "From the Neanderthals of Pontnewydd Cave to Wales today, by Ifan Davies.", "O Neanderthaliaid Ogof Bontnewydd i Gymru heddiw, gan Ifan Davies (yn Saesneg).", "medieval", (TWELVE_AGES_EBOOK, "£4.99"))]),
        (("Prints of the 3D Castles", "Printiau o’r cestyll 3D"),
         ("Big prints of my 3D castles, on heavy art paper, printed and posted from a print shop in Britain.", "Printiau mawr o’m cestyll 3D, ar bapur celf trwm, wedi’u hargraffu a’u postio o siop argraffu ym Mhrydain."),
         [(recon("harlech"), "Harlech Castle in About 1325", "Castell Harlech tua 1325", "Harlech high on its rock above the sea.", "Harlech yn uchel ar ei graig uwch y môr.", "medieval"),
          (recon("conwy"), "Conwy Castle and Its Walls", "Castell Conwy a’i furiau", "The castle and the town walls, rebuilt in 3D.", "Y castell a muriau’r dref, wedi’u hailgodi mewn 3D.", "medieval"),
          (recon("dinefwr"), "Dinefwr, Seat of the Lord Rhys", "Dinefwr, llys yr Arglwydd Rhys", "The court of Deheubarth above the Tywi.", "Llys Deheubarth uwchben afon Tywi.", "kings")]),
        (("Old Maps of Wales", "Hen fapiau Cymru"),
         ("Fine copies of the old printed maps of Wales.", "Copïau cain o hen fapiau printiedig Cymru."),
         [(card_img("event-the-first-map-of-wales.html") or "", "The First Printed Map of Wales", "Y map printiedig cyntaf o Gymru", "Humphrey Llwyd’s Cambriae Typus, 1573.", "Cambriae Typus Humphrey Llwyd, 1573.", "tudor")]),
        (("Long Reads as Ebooks", "Erthyglau hir fel e-lyfrau"),
         ("The long reads to keep, for a phone, a Kindle or any e-reader, with the pictures and the full reference list.", "Yr erthyglau hir i’w cadw, i ffôn, Kindle neu unrhyw e-ddarllenydd, gyda’r lluniau a’r rhestr gyfeiriadau lawn."),
         [(card_img("story-bruts.html") or "", "The Bruts: the Chronicles of Wales", "Y Brutiau: cronicl Cymru", "The long read, with the passages from the Brut.", "Yr erthygl hir, gyda darnau o’r Brut.", "medieval"),
          (card_img("story-hywel.html") or "", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda", "The laws of the old Cymry and the king who gathered them.", "Cyfreithiau’r hen Gymry a’r brenin a’u casglodd.", "kings")]),
    ]
    out = ""
    for (hen, hcy), (nen, ncy), items in secs:
        out += (f'<section class="tight"><div class="wrap"><h2 class="sub-h">{_bi(hen, hcy)}</h2><p class="shop-note">{_bi(nen, ncy)}</p>'
                f'<div class="play-grid">{"".join(card(*it) for it in items)}</div></div></section>')
    return out
