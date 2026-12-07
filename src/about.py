"""Who writes the site, when each page last changed, and how to report a mistake.

  * about.html: what the site is, who writes it, how it is written, and how to report a mistake (#corrections).
  * At the foot of every page (inside <main>): "Written by ... · First published ... · Last updated ..." and a
    "Spotted a mistake?" link that fills in the page for you.
  * At the top of every long read: "By ..." beside the reading time.

The settings below are the only things that ever need changing by hand.

"Last updated" is not typed in anywhere. The build compares what each page says with what the live site said
(src/seo.py keeps a fingerprint of every page in seo-lastmod.json) and the date moves on only when the words or
pictures on that page really change. Menus, styles, the "New" badges and this author line do not count.
"""
import re
import urllib.parse

# ---------- settings ----------
# The name shown as the author on every page, in English and in Welsh ("By Ifan Davies" / "Gan Ifan Davies").
AUTHOR_EN = "Ifan Davies"   # Ifan's choice (12 November 2026; full name "Ifan Davies" 30 November 2026); while empty the byline says "History of Wales"
AUTHOR_CY = "Ifan Davies"
# A line or two about the author for the About page (English, Welsh). Leave empty for none.
BIO_EN = ""
BIO_CY = ""
# How the site is researched (Ifan's words, 12 November 2026), shown under "Who writes it".
METHOD_EN = "It is researched with the help of AI and checked against real sources. These are the ones the site leans on the most:"
METHOD_CY = "Caiff ei hymchwilio gyda chymorth deallusrwydd artiffisial (AI) a’i gwirio yn erbyn ffynonellau go iawn. Dyma’r rhai y mae’r wefan yn pwyso arnynt fwyaf:"
# The sources named under METHOD (Ifan asked for more of them, 13 November 2026). Only sources the site really uses.
# (heading EN, heading CY, list EN, list CY); a list may hold HTML links.
SOURCES = [   # Ifan asked for a fuller list (17 November 2026). Only sources the site really cites (src/cites.py, src/refs.py, src/refs2.py).
    ("The old chronicles and histories", "Yr hen groniclau a’r hanesion",
     "Gildas’s Ruin of Britain, the Historia Brittonum of Nennius, the Welsh Annals (Annales Cambriae), Brut y Tywysogion (the Chronicle of the Princes) and Brut y Brenhinedd, Geoffrey of Monmouth’s History of the Kings of Britain, Gerald of Wales’s Journey through Wales and Description of Wales, the Life of Gruffudd ap Cynan, the chronicle of Adam of Usk, the old Welsh genealogies, and the letters and charters of the Welsh princes, down to Owain Glyndŵr’s Pennal Letter of 1406.",
     "Dinistr Prydain gan Gildas, Historia Brittonum Nennius, Annales Cambriae, Brut y Tywysogion a Brut y Brenhinedd, Hanes Brenhinoedd Prydain gan Sieffre o Fynwy, Taith drwy Gymru a Disgrifiad o Gymru gan Gerallt Gymro, Buchedd Gruffudd ap Cynan, cronicl Adda o Frynbuga, yr hen achau Cymreig, a llythyrau a siarteri tywysogion Cymru, hyd at Lythyr Pennal Owain Glyndŵr yn 1406."),
    ("The great manuscripts, poems and stories", "Y llawysgrifau mawr, y cerddi a’r chwedlau",
     "The Black Book of Carmarthen, the Book of Aneirin (Y Gododdin), the Book of Taliesin (with Armes Prydein), the White Book of Rhydderch, the Red Book of Hergest, the Hendregadredd Manuscript and the Peniarth manuscripts; the Mabinogion, from the Four Branches to Culhwch and Olwen; the Welsh Triads; the Poets of the Princes; and Dafydd ap Gwilym, Iolo Goch, Lewys Glyn Cothi, Guto’r Glyn, Gutun Owain and the other great cywydd poets. Every one has its own page among <a href=\"texts.html\">the old Welsh texts</a> and <a href=\"manuscripts.html\">the manuscripts</a>.",
     "Llyfr Du Caerfyrddin, Llyfr Aneirin (Y Gododdin), Llyfr Taliesin (gydag Armes Prydein), Llyfr Gwyn Rhydderch, Llyfr Coch Hergest, Llawysgrif Hendregadredd a llawysgrifau Peniarth; y Mabinogion, o’r Pedair Cainc i Culhwch ac Olwen; Trioedd Ynys Prydain; Beirdd y Tywysogion; a Dafydd ap Gwilym, Iolo Goch, Lewys Glyn Cothi, Guto’r Glyn, Gutun Owain a’r cywyddwyr mawr eraill. Mae gan bob un ei dudalen ei hun ymhlith <a href=\"texts.html\">yr hen destunau Cymraeg</a> a <a href=\"manuscripts.html\">y llawysgrifau</a>."),
    ("Laws, saints and the Bible", "Cyfraith, seintiau a’r Beibl",
     "<a href=\"laws.html\">The Laws of Hywel Dda</a> in their three versions (Llyfr Iorwerth, Llyfr Blegywryd and Llyfr Cyfnerth), the Book of Llandaf and its charters, Rhigyfarch’s Life of St David, the Life of St Samson of Dol, the Lives of Gildas, Cadog, Illtud and the other saints of Wales, and William Morgan’s Welsh Bible of 1588.",
     "<a href=\"laws.html\">Cyfraith Hywel Dda</a> yn ei thri dull (Llyfr Iorwerth, Llyfr Blegywryd a Llyfr Cyfnerth), Llyfr Llandaf a’i siarteri, Buchedd Dewi gan Rygyfarch, Buchedd Samson o Dol, bucheddau Gildas, Cadog, Illtud a seintiau eraill Cymru, a Beibl Cymraeg William Morgan yn 1588."),
    ("Welsh scholars and writers since the Tudors", "Ysgolheigion ac awduron Cymru er oes y Tuduriaid",
     "Sir John Price, Humphrey Llwyd and David Powel’s Historie of Cambria (1584), Edward Lhuyd’s Archaeologia Britannica (1707), Theophilus Evans’s Drych y Prif Oesoedd, Iolo Morganwg’s own poems, letters and the Iolo Manuscripts, the Myvyrian Archaiology of Wales, Lady Charlotte Guest’s Mabinogion, Jane Williams (Ysgafell), O. M. Edwards, John Rhŷs, and Saunders Lewis’s Tynged yr Iaith.",
     "Syr John Prys, Historie of Cambria Humphrey Llwyd a David Powel (1584), Archaeologia Britannica Edward Lhuyd (1707), Drych y Prif Oesoedd Theophilus Evans, cerddi a llythyrau Iolo Morganwg ei hun a Llawysgrifau Iolo, y Myvyrian Archaiology of Wales, Mabinogion yr Arglwyddes Charlotte Guest, Jane Williams (Ysgafell), O. M. Edwards, John Rhŷs, a Thynged yr Iaith Saunders Lewis."),
    ("Writers from beyond Wales", "Awduron o’r tu hwnt i Gymru",
     "Julius Caesar, Strabo, Diodorus of Sicily, Pomponius Mela, Pliny the Elder, Lucan, Tacitus, Cassius Dio, Ammianus Marcellinus and the other classical writers on the Britons and the druids (seventeen of them in <a href=\"story-druids.html\">the druids long read</a>); Jordanes, Sidonius Apollinaris and Gregory of Tours on the Britons who went to Brittany; and Bede, Asser’s Life of King Alfred, the Anglo-Saxon Chronicle and Domesday Book.",
     "Iŵl Cesar, Strabon, Diodorus o Sisili, Pomponius Mela, Plinius yr Hynaf, Lucan, Tacitus, Cassius Dio, Ammianus Marcellinus a’r awduron clasurol eraill ar y Brythoniaid a’r derwyddon (dau ar bymtheg ohonynt yn <a href=\"story-druids.html\">yr erthygl ar y derwyddon</a>); Jordanes, Sidonius Apollinaris a Gregori o Tours ar y Brythoniaid a aeth i Lydaw; a Beda, Buchedd y Brenin Alffred gan Aser, Cronicl yr Eingl-Sacsoniaid a Llyfr Domesday."),
    ("Records of modern Wales", "Cofnodion y Gymru fodern",
     "The Acts of Union of 1535 and 1542, the 1847 Reports on education in Wales, Hansard and the debates of Parliament and the Senedd, the census, the Report of the Aberfan Tribunal, the laws of the Senedd (from the Welsh Language Measure 2011 to the Well-being of Future Generations Act 2015), the Penrhyn quarry papers at Bangor University, and the old Welsh newspapers.",
     "Deddfau Uno 1535 a 1542, Adroddiadau 1847 ar addysg yng Nghymru, Hansard a dadleuon y Senedd yn Llundain a Senedd Cymru, y cyfrifiad, Adroddiad Tribiwnlys Aberfan, deddfau Senedd Cymru (o Fesur y Gymraeg 2011 i Ddeddf Llesiant Cenedlaethau’r Dyfodol 2015), papurau chwarel y Penrhyn ym Mhrifysgol Bangor, a’r hen bapurau newydd Cymreig."),
    ("Archaeology", "Archaeoleg",
     "The excavation reports and papers behind the finds: Antiquity, Archaeologia Cambrensis, Nature, the Proceedings of the Prehistoric Society, Internet Archaeology and the Journal of Quaternary Science, with the Roman Inscriptions of Britain, the Atlas of Hillforts of Britain and Ireland, and the Gatehouse record of castles.",
     "Yr adroddiadau cloddio a’r papurau y tu ôl i’r darganfyddiadau: Antiquity, Archaeologia Cambrensis, Nature, Proceedings of the Prehistoric Society, Internet Archaeology a’r Journal of Quaternary Science, gydag arysgrifau Rhufeinig Prydain (Roman Inscriptions of Britain), Atlas Bryngaerau Prydain ac Iwerddon, a chofnod Gatehouse o’r cestyll."),
    ("Libraries, museums and records", "Llyfrgelloedd, amgueddfeydd a chofnodion",
     "The Dictionary of Welsh Biography and the National Library of Wales (its manuscripts, archives, Welsh Journals and Welsh Newspapers Online), Amgueddfa Cymru – Museum Wales, Cadw, Coflein and the Royal Commission on the Ancient and Historical Monuments of Wales, Heneb: the Trust for Welsh Archaeology, People’s Collection Wales, Bangor University Archives, Gwynedd Archives, the National Archives, the Bodleian Library, the British Library, the National Trust, UNESCO and the Senedd.",
     "Y Bywgraffiadur Cymreig a Llyfrgell Genedlaethol Cymru (ei llawysgrifau, ei harchifau, Cylchgronau Cymru a Phapurau Newydd Cymru Arlein), Amgueddfa Cymru, Cadw, Coflein a Chomisiwn Brenhinol Henebion Cymru, Heneb: Ymddiriedolaeth Archaeoleg Cymru, Casgliad y Werin Cymru, Archifau Prifysgol Bangor, Archifau Gwynedd, yr Archifau Gwladol, Llyfrgell Bodley, y Llyfrgell Brydeinig, yr Ymddiriedolaeth Genedlaethol, UNESCO a’r Senedd."),
    ("Old texts online", "Hen destunau ar-lein",
     "Mary Jones’s library of old texts (maryjones.us), Welsh Wikisource, the Corpus of Electronic Texts at University College Cork, the Internet Medieval Sourcebook at Fordham University, Project Gutenberg, the Dafydd ap Gwilym site at Swansea University (dafyddapgwilym.net) and the saints of Wales site (saints.wales).",
     "Llyfrgell hen destunau Mary Jones (maryjones.us), Wicidestun, Corpws y Testunau Electronig yng Ngholeg Prifysgol Corc, yr Internet Medieval Sourcebook ym Mhrifysgol Fordham, Project Gutenberg, gwefan Dafydd ap Gwilym Prifysgol Abertawe (dafyddapgwilym.net) a gwefan seintiau Cymru (saints.wales)."),
    ("Historians of Wales", "Haneswyr Cymru",
     "John Davies, R. R. Davies, Gwynfor Evans, Gwyn A. Williams, J. E. Lloyd, Geraint H. Jenkins, Kenneth O. Morgan, T. M. Charles-Edwards, Wendy Davies, Glanmor Williams, J. Beverley Smith, Roger Turvey, Kari Maund, Huw Pryce, Martin Johnes, Janet Davies, Hywel Francis, Rachel Bromwich, Ifor Williams, Thomas Parry, A. O. H. Jarman, Brynley F. Roberts, Marged Haycock, Daniel Huws, Dafydd Johnston, Sioned Davies, Dafydd Jenkins, Morfydd E. Owen, Thomas Jones, P. C. Bartrum, Elissa R. Henken, Frances Lynch, Stephen Aldhouse-Green, Alan Wilson and Baram Blackett, Adrian Gilbert, and many more on the <a href=\"books-and-authors.html\">Books and authors</a> page.",
     "John Davies, R. R. Davies, Gwynfor Evans, Gwyn A. Williams, J. E. Lloyd, Geraint H. Jenkins, Kenneth O. Morgan, T. M. Charles-Edwards, Wendy Davies, Glanmor Williams, J. Beverley Smith, Roger Turvey, Kari Maund, Huw Pryce, Martin Johnes, Janet Davies, Hywel Francis, Rachel Bromwich, Ifor Williams, Thomas Parry, A. O. H. Jarman, Brynley F. Roberts, Marged Haycock, Daniel Huws, Dafydd Johnston, Sioned Davies, Dafydd Jenkins, Morfydd E. Owen, Thomas Jones, P. C. Bartrum, Elissa R. Henken, Frances Lynch, Stephen Aldhouse-Green, Alan Wilson a Baram Blackett, Adrian Gilbert, a llawer mwy ar y dudalen <a href=\"books-and-authors.html\">Llyfrau ac awduron</a>."),
    ("Reference works", "Gweithiau cyfeirio",
     "The Welsh Academy Encyclopaedia of Wales, Hywel Wyn Owen and Richard Morgan’s Dictionary of the Place-Names of Wales, Encyclopaedia Britannica, the BBC, and Wikipedia in English and in Welsh.",
     "Gwyddoniadur Cymru yr Academi Gymreig, Dictionary of the Place-Names of Wales gan Hywel Wyn Owen a Richard Morgan, Encyclopaedia Britannica, y BBC, a Wicipedia yn Saesneg ac yn Gymraeg."),
]
# How people report a mistake. Set ONE of these:
CORRECTIONS_EMAIL = "hello@historyofwales.cymru"  # Ifan's choice (13 November 2026): forwarded by ImprovMX to Ifan's own inbox
CORRECTIONS_FORM = ""   # or the link to an online form (used only when CORRECTIONS_EMAIL is empty)
# Corrections worth telling readers about, newest first: ("YYYY-MM-DD", page, what changed EN, what changed CY)
CORRECTIONS = [
    ("2026-11-20", "story-coal.html", "Coal: the £24 fine after Senghenydd was the manager’s; the owners were fined £10",
     "Glo: y rheolwr gafodd ddirwy o £24 wedi Senghennydd; dirwywyd y perchnogion £10"),
]

g = {}   # build.py's helpers (bi, e, hero, section, page ...), filled in by setup()

# Markers around the author and date lines. src/seo.py leaves whatever is between them out of a page's fingerprint,
# so adding or changing them never makes every page look "updated".
OPEN, CLOSE = "<!--pi-->", "<!--/pi-->"
# Filled in by build.py once it knows when each page last changed.
LM_ISO, LM_EN, LM_CY = "@@LM@@", "@@LM_EN@@", "@@LM_CY@@"

CSS = """
.pinfo { padding-block: 2.2rem 2.6rem !important; border-top: 1px solid var(--line) }
.pinfo .wrap { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: .8rem 2rem }
.pinfo p { margin: 0; font: 500 .8rem/1.6 var(--f-mono); letter-spacing: .03em; color: var(--muted) }
.pinfo .pi-who b { color: var(--ink); font-weight: 600 }
.pinfo .pi-sep { opacity: .5; margin-inline: .2rem }
.pinfo .pi-links { display: flex; flex-wrap: wrap; gap: .5rem 1.2rem }
.pinfo a { color: var(--ink); text-decoration: underline; text-decoration-color: color-mix(in srgb, var(--red) 70%, transparent); text-underline-offset: 3px }
.pinfo a:hover { color: var(--gold) }
.about-sec h2 { margin-top: 0 }
.ab-text p { margin: 0; font-size: 1.06rem; line-height: 1.7 } .ab-text p + p { margin-top: 1rem }
.about-facts { display: grid; grid-template-columns: repeat(auto-fill, minmax(9.5rem, 1fr)); gap: .8rem; margin: 1.6rem 0 0; padding: 0; list-style: none }
.about-facts li { background: var(--slate); border: 1px solid var(--line); border-radius: 14px; padding: .9rem 1rem }
.about-facts b { display: block; font-size: 1.5rem; color: var(--gold); line-height: 1.1 }
.about-facts span { font-size: .85rem; color: var(--muted) }
.about-how { margin: 1.2rem 0 0; padding-left: 1.2rem }
.about-how li { margin: .55rem 0 }
.fix-box { background: var(--slate); border: 1px solid var(--edge); border-left: 4px solid var(--red); border-radius: 14px; padding: 1.3rem 1.4rem; margin-top: 1.4rem }
.fix-box ol { margin: .6rem 0 0; padding-left: 1.2rem } .fix-box li { margin: .35rem 0 }
.fix-box .btn { margin-top: 1rem }
.fix-log { list-style: none; padding: 0; margin: 1rem 0 0 } .fix-log li { padding: .7rem 0; border-top: 1px solid var(--line) }
.fix-log time { display: block; font: 500 .78rem var(--f-mono); color: var(--muted) }
@media print { .pinfo .pi-links { display: none } }
"""


def setup(build_globals):
    g.update(build_globals)


def bi(en, cy, *a, **k):
    return g["bi"](en, cy, *a, **k)


def e(s):
    return g["e"](s)


def rbi(en, cy):
    """Like bi(), for text that already holds HTML (links, <em>): not escaped again."""
    return f'<span class="l-en" lang="en">{en}</span><span class="l-cy" lang="cy">{cy}</span>'


def author():
    """(English, Welsh) name shown as the author."""
    if AUTHOR_EN:
        return AUTHOR_EN, AUTHOR_CY or AUTHOR_EN
    return "History of Wales", "Hanes Cymru"


def mail_link():
    """The site's email address as a link (hello@...), for "get in touch" lines."""
    return f'<a href="mailto:{e(CORRECTIONS_EMAIL)}">{e(CORRECTIONS_EMAIL)}</a>'


def has_contact():
    return bool(CORRECTIONS_EMAIL or CORRECTIONS_FORM)


def report_href(path="", title=""):
    """A link that opens an email (or the form) with the page already filled in."""
    # the page's real address (/en/visit), not its old file name (visit.html): outside review, 19 Nov 2026.
    # site.js swaps in the address the reader is really on (Welsh page, filters, a planned day) when the link is pressed.
    import routes
    url = g["BASE_URL"].rstrip("/") + routes.url_for(path) if path.endswith(".html") else g["BASE_URL"] + path
    if CORRECTIONS_EMAIL:
        subj = "Correction: " + (title or "History of Wales")
        body = f"Page: {url}\n\nWhat is wrong:\n\n\nWhere I read the right answer (a book, a source or a link), if you have one:\n\n"
        return "mailto:" + CORRECTIONS_EMAIL + "?" + urllib.parse.urlencode({"subject": subj, "body": body}, quote_via=urllib.parse.quote)
    if CORRECTIONS_FORM:
        return CORRECTIONS_FORM
    return "about.html#corrections"


def cite_box(path, title):
    """'Cite this page' (third outside review, 20 Nov 2026): a ready-made reference for a school essay or a book, with a
    copy button. site.js puts in the page's own address, its title in the page's language and today's date."""
    import routes
    en, cy = author()
    url = g["BASE_URL"].rstrip("/") + routes.url_for(path) if path.endswith(".html") else g["BASE_URL"] + path
    t = e(title)
    txt_en = f'{e(en)}, “<span class="ct-t">{t}</span>”, <i>History of Wales</i>, last updated {LM_EN}, <span class="ct-u">{e(url)}</span><span class="ct-a"></span>.'
    txt_cy = f'{e(cy)}, ‘<span class="ct-t">{t}</span>’, <i>Hanes Cymru</i>, diweddarwyd {LM_CY}, <span class="ct-u">{e(url)}</span><span class="ct-a"></span>.'
    return (f'<details class="pi-cite"><summary>{bi("Cite this page", "Dyfynnu’r dudalen hon")}</summary>'
            f'<div class="ct-box"><p class="ct-txt"><span class="l-en" lang="en">{txt_en}</span><span class="l-cy" lang="cy">{txt_cy}</span></p>'
            f'<button type="button" class="btn ct-copy" data-done-en="Copied" data-done-cy="Wedi copïo">{bi("Copy", "Copïo")}</button></div></details>')


def page_info(path, title, first=None, cite=False):
    """The author, dates and 'Spotted a mistake?' strip at the foot of a page. first: ISO date first published, or None.
    cite: add 'Cite this page' (pages that are articles)."""
    en, cy = author()
    t = title.replace(" · History of Wales", "")
    sep = ' <span class="pi-sep" aria-hidden="true">·</span> '
    who = f'{bi("By", "Gan")} <b>{bi(en, cy)}</b>'
    pub = ""
    if first:
        pub = sep + bi("First published", "Cyhoeddwyd gyntaf") + f' <time datetime="{first}">{bi(g["_news_date"](first), g["_news_date"](first, True))}</time>'
    upd = sep + bi("Last updated", "Diweddarwyd ddiwethaf") + f' <time datetime="{LM_ISO}">{bi(LM_EN, LM_CY)}</time>'
    links = ((f'<a class="pi-report" href="{e(report_href(path, t))}" rel="nofollow">{bi("Spotted a mistake? Tell me", "Wedi gweld camgymeriad? Rhowch wybod")}</a>' if has_contact() else "")
             + f'<a href="about.html">{bi("About this site", "Am y wefan hon")}</a>')
    citebox = cite_box(path, t) if cite and path != "about.html" else ""
    if path == "about.html":
        links = ""
    return (f'{OPEN}<section class="pinfo"><div class="wrap"><p class="pi-who">{who}{pub}{upd}</p>'
            f'<p class="pi-links">{links}</p>{citebox}</div></section>{CLOSE}')


def fill_dates(doc, iso):
    """Put the page's real 'last updated' date in place of the markers."""
    nd = g["_news_date"]
    return doc.replace(LM_ISO, iso).replace(LM_EN, nd(iso)).replace(LM_CY, nd(iso, True))


# ---------- the About page ----------
def _raw_paras(en_list, cy_list, cls):
    """Like build.py paras(), but the paragraphs may hold links (our own trusted HTML)."""
    return (f'<div class="{cls} l-en" lang="en">' + "".join(f"<p>{a}</p>" for a in en_list) + "</div>"
            f'<div class="{cls} l-cy" lang="cy">' + "".join(f"<p>{a}</p>" for a in cy_list) + "</div>")


def about_page():
    D, F = g["D"], g["F"]
    en, cy = author()
    site = g["SITE"]
    facts = [(f"{len(D.EVENTS):,}", "events on the timeline", "o ddigwyddiadau ar y llinell amser"),
             (f"{len(D.PEOPLE):,}", "people", "o bobl"), (f"{len(D.PLACES):,}", "historic places", "o leoedd hanesyddol"),
             (f"{len(F.STORIES):,}", "long reads", "o erthyglau"), (f"{len(F.LEGENDS):,}", "legends", "o chwedlau"),
             ("2", "languages: English and Cymraeg", "iaith: Cymraeg a Saesneg")]
    facts_html = '<ul class="about-facts">' + "".join(f'<li><b>{n}</b><span>{bi(a, b)}</span></li>' for n, a, b in facts) + "</ul>"

    what = g["paras"](
        ["History of Wales (Hanes Cymru) tells the story of Wales from the first people living in caves 230,000 years ago, to the present day. It is written in both English and in Cymraeg.",
         "It is written for anyone who wants to know the history of Wales. The site is free to read and carries no adverts."],
        ["Mae Hanes Cymru yn adrodd stori Cymru o’r bobl gyntaf a fu’n byw mewn ogofâu 230,000 o flynyddoedd yn ôl, hyd heddiw. Mae wedi’i hysgrifennu yn Gymraeg ac yn Saesneg.",
         "Fe’i hysgrifennwyd ar gyfer unrhyw un sydd am wybod hanes Cymru. Mae’r wefan am ddim i’w darllen ac nid oes hysbysebion arni."], "ab-text")

    who_en = [f"History of Wales is written and looked after by {en}."] if AUTHOR_EN else ["History of Wales is written and looked after by one person, for love of Wales."]
    who_cy = [f"{cy} sy’n ysgrifennu ac yn gofalu am Hanes Cymru."] if AUTHOR_EN else ["Un person sy’n ysgrifennu ac yn gofalu am Hanes Cymru, o gariad at Gymru."]
    if BIO_EN:
        who_en.append(BIO_EN)
        who_cy.append(BIO_CY or BIO_EN)
    if METHOD_EN:
        who_en.append(METHOD_EN)
        who_cy.append(METHOD_CY or METHOD_EN)
    who = g["paras"](who_en, who_cy, "ab-text")
    if SOURCES:
        who += ('<ul class="about-how about-src">' + "".join(
            f"<li>{rbi(f'<b>{e(he)}:</b> {le}', f'<b>{e(hc)}:</b> {lc}')}</li>" for he, hc, le, lc in SOURCES) + "</ul>")
    if CORRECTIONS_EMAIL:
        mail = mail_link()
        who += (f'<div class="ab-text" style="margin-top:1rem"><p>' + rbi(f"To get in touch about anything, email {mail}. I read every message.",
                f"I gysylltu am unrhyw beth, anfonwch e-bost at {mail}. Rwy’n darllen pob neges.") + "</p></div>")

    how = [("Every page is built on published sources: the Welsh chronicles (Brut y Tywysogion and the Welsh Annals), the Dictionary of Welsh Biography, Coflein and Cadw for places and monuments, and the standard histories of Wales. Many pages end with <em>Read further</em> links to these, so you can check for yourself.",
            "Mae pob tudalen wedi’i seilio ar ffynonellau cyhoeddedig: cronicl Cymru (Brut y Tywysogion ac Annales Cambriae), y Bywgraffiadur Cymreig, Coflein a Cadw ar gyfer lleoedd a henebion, a’r prif lyfrau ar hanes Cymru. Mae llawer o dudalennau’n gorffen â dolenni <em>Darllen ymhellach</em> i’r rhain, er mwyn i chi wirio drosoch eich hun."),
           ("Where Welsh tradition tells us something that the written record cannot prove, I say so plainly: “Welsh tradition holds…”. Those traditions are part of the history of Wales, and I give them their place.",
            "Lle mae traddodiad Cymru yn dweud rhywbeth na all y cofnod ysgrifenedig ei brofi, rwy’n dweud hynny’n blaen: “Yn ôl traddodiad Cymru…”. Mae’r traddodiadau hynny’n rhan o hanes Cymru, ac rwy’n rhoi eu lle iddynt."),
           ("Dates marked c. (circa) are approximate. The early chronicles do not always agree; where they differ, I give the date most historians use.",
            "Dyddiadau bras yw’r rhai a nodir c. (circa). Nid yw’r hen gronicl bob amser yn cytuno; lle maent yn wahanol, rwy’n rhoi’r dyddiad y mae’r rhan fwyaf o haneswyr yn ei ddefnyddio."),
           ("Photographs come from Wikimedia Commons and are credited, with their licences, on the page where they appear.",
            "Daw’r ffotograffau o Wikimedia Commons, a rhoddir cydnabyddiaeth iddynt, gyda’u trwyddedau, ar y dudalen lle maent yn ymddangos."),
           ("Every page shows the date it was last updated. That date moves on only when the words or pictures on the page change.",
            "Mae pob tudalen yn dangos y dyddiad y’i diweddarwyd ddiwethaf. Dim ond pan fydd y geiriau neu’r lluniau ar y dudalen yn newid y bydd y dyddiad hwnnw’n symud.")]
    how_html = '<ul class="about-how">' + "".join(f"<li>{rbi(a, b)}</li>" for a, b in how) + "</ul>"

    # A tour of the site and how every page is checked (4 December 2026: the About page grown to a 10-minute read).
    tour = _raw_paras(
        ["The history of Wales is long, and the site is built so that you can come at it from any side. If you are new to it, <a href=\"wales-in-10.html\">Start Here</a> tells the whole story in ten minutes and then shows you where to go next. From there the story is told in twelve ages, from the hunters of the Ice Age and the builders of the great stone tombs, through the Britons, the Romans and the age of the saints, the kings and princes of Gwynedd, Powys and Deheubarth, the rising of Owain Glyndŵr, the Tudors, the age of coal, iron and slate, and on to the Senedd and Wales today.",
         "The <a href=\"timeline.html\">Timeline</a> sets every event in its year, and each event has a page of its own. The <a href=\"people.html\">People</a> pages tell the lives of kings and queens, saints, poets, preachers, scholars, miners, singers and sporting heroes. The <a href=\"explore-places.html\">Places</a> pages cover towns and villages, castles and courts, hillforts, churches, chapels and abbeys, with maps and ideas for a day out, and a few of the old courts of the princes can be walked through in 3D.",
         "The <a href=\"stories.html\">Long Reads</a> take the big questions one at a time and follow them all the way through. The <a href=\"library.html\">Library</a> holds the old books of Wales in full, from the chronicles and the laws to the poems of the princes’ bards, each with a guide to what it says and why it matters. The <a href=\"legends.html\">Legends</a> pages tell the stories of Arthur, the Mabinogi and the heroes the Cymry have told of for a thousand years and more.",
         "There is more for those who want it: first words of Cymraeg for learners, trails and worksheets for schools, quizzes and games, a weekly email, and a forum where readers can share what they know. The site is available in English and Cymraeg, and the button at the top of each page switches between them. Library texts are shown in their available original languages and translations, with availability stated on each page."],
        ["Mae hanes Cymru yn hir, ac mae’r wefan wedi’i llunio fel y gallwch ddod ato o unrhyw ochr. Os ydych yn newydd iddo, mae <a href=\"wales-in-10.html\">Dechrau Yma</a> yn adrodd yr hanes cyfan mewn deng munud ac yna’n dangos i chi ble i fynd nesaf. Oddi yno adroddir yr hanes mewn deuddeg oes, o helwyr Oes yr Iâ ac adeiladwyr y beddrodau cerrig mawr, drwy’r Brythoniaid, y Rhufeiniaid ac oes y seintiau, brenhinoedd a thywysogion Gwynedd, Powys a Deheubarth, gwrthryfel Owain Glyndŵr, y Tuduriaid, oes y glo, yr haearn a’r llechi, ac ymlaen at y Senedd a Chymru heddiw.",
         "Mae’r <a href=\"timeline.html\">Llinell amser</a> yn gosod pob digwyddiad yn ei flwyddyn, ac mae gan bob digwyddiad ei dudalen ei hun. Mae tudalennau <a href=\"people.html\">Pobl</a> yn adrodd bywydau brenhinoedd a breninesau, seintiau, beirdd, pregethwyr, ysgolheigion, glowyr, cantorion ac arwyr y byd chwaraeon. Mae tudalennau <a href=\"explore-places.html\">Lleoedd</a> yn sôn am drefi a phentrefi, cestyll a llysoedd, bryngaerau, eglwysi, capeli ac abatai, gyda mapiau a syniadau am ddiwrnod allan, a gellir cerdded drwy rai o hen lysoedd y tywysogion mewn 3D.",
         "Mae’r <a href=\"stories.html\">Erthyglau</a> yn cymryd y cwestiynau mawr un ar y tro ac yn eu dilyn hyd y diwedd. Mae’r <a href=\"library.html\">Llyfrgell</a> yn cadw hen lyfrau Cymru yn llawn, o’r croniclau a’r cyfreithiau i gerddi beirdd y tywysogion, pob un â chanllaw i’r hyn a ddywed a pham y mae’n bwysig. Mae tudalennau <a href=\"legends.html\">Chwedlau</a> yn adrodd straeon Arthur, y Mabinogi a’r arwyr y bu’r Cymry yn sôn amdanynt ers mil o flynyddoedd a mwy.",
         "Mae rhagor i’r rhai sydd am ei gael: geiriau cyntaf Cymraeg i ddysgwyr, llwybrau a thaflenni gwaith i ysgolion, cwisiau a gemau, e-bost wythnosol, a fforwm lle gall darllenwyr rannu’r hyn a wyddant. Mae’r wefan ar gael yn Gymraeg ac yn Saesneg, ac mae’r botwm ar frig pob tudalen yn newid rhyngddynt. Dangosir testunau’r Llyfrgell yn yr ieithoedd gwreiddiol a’r cyfieithiadau sydd ar gael, a nodir hynny ar bob tudalen."], "ab-text")
    checks = _raw_paras(
        ["A history is only as good as the care that goes into it, so every page passes a set of checks before it goes up. Every claim of weight has its source beside it, a small mark you can tap to see the book, chronicle or record it comes from, and every page that tells history ends with a list of those sources in full. I do not use Wikipedia as a source: I go to the chronicles, the laws, the poems, the Dictionary of Welsh Biography, the records of Cadw and Coflein, and the histories written by the scholars of Wales.",
         "Every page has a real picture, of the place, the person, the manuscript or the object it tells of, credited to the person who made it. Every page must be easy to find: it is linked from its own section and from the pages that belong with it, and the site will not build if a page has been left on its own. Every link on the site is checked each time it is built, and the links to other websites are checked every week, so that a broken link is found and mended quickly.",
         "Every page is meant to be worth your time. A page that tells history is at least a five-minute read, and the main pages are being grown, one by one, into full ten-minute reads, so that each one tells its story properly from beginning to end, the way a good book does. The reading time shown near the top of a page is worked out from the words of the page itself.",
         "And every page is written from the side of Wales. The history of Wales has too often been told by others, as a footnote to the history of England. Here it is told as the story of a nation in its own right, with its own kings and laws, its own saints and poets, its own language and its own long memory, by someone who loves it."],
        ["Nid yw hanes yn well na’r gofal a roddir iddo, felly mae pob tudalen yn mynd drwy gyfres o wiriadau cyn mynd i fyny. Mae ffynhonnell pob honiad o bwys wrth ei ochr, nod bach y gallwch ei dapio i weld y llyfr, y cronicl neu’r cofnod y daw ohono, ac mae pob tudalen sy’n adrodd hanes yn gorffen â rhestr o’r ffynonellau hynny’n llawn. Nid wyf yn defnyddio Wicipedia fel ffynhonnell: af at y croniclau, y cyfreithiau, y cerddi, y Bywgraffiadur Cymreig, cofnodion Cadw a Coflein, a’r hanesion a ysgrifennwyd gan ysgolheigion Cymru.",
         "Mae llun go iawn ar bob tudalen, o’r lle, y person, y llawysgrif neu’r gwrthrych y mae’n sôn amdano, gyda chydnabyddiaeth i’r sawl a’i gwnaeth. Rhaid i bob tudalen fod yn hawdd i’w chanfod: mae dolen ati o’i hadran ei hun ac o’r tudalennau sy’n perthyn iddi, ac ni fydd y wefan yn cael ei hadeiladu os gadawyd tudalen ar ei phen ei hun. Caiff pob dolen ar y wefan ei gwirio bob tro y’i hadeiladir, a chaiff y dolenni i wefannau eraill eu gwirio bob wythnos, fel y canfyddir ac y trwsir dolen doredig yn gyflym.",
         "Bwriad pob tudalen yw bod yn werth eich amser. Mae tudalen sy’n adrodd hanes yn bum munud o ddarllen o leiaf, ac mae’r prif dudalennau’n cael eu tyfu, fesul un, yn ddeg munud llawn o ddarllen, fel bod pob un yn adrodd ei stori’n iawn o’r dechrau i’r diwedd, fel y gwna llyfr da. Caiff yr amser darllen a ddangosir ger brig tudalen ei gyfrif o eiriau’r dudalen ei hun.",
         "Ac mae pob tudalen wedi’i hysgrifennu o ochr Cymru. Yn rhy aml adroddwyd hanes Cymru gan eraill, fel troednodyn i hanes Lloegr. Yma fe’i hadroddir fel stori cenedl yn ei hawl ei hun, gyda’i brenhinoedd a’i chyfreithiau ei hun, ei seintiau a’i beirdd ei hun, ei hiaith ei hun a’i chof hir ei hun, gan rywun sy’n ei charu."], "ab-text")

    if CORRECTIONS_EMAIL:
        tell_en = f'Email <a href="{e(report_href())}">{e(CORRECTIONS_EMAIL)}</a>. Every page also has a <em>Spotted a mistake?</em> link at the bottom that starts the email for you, with the page already filled in.'
        tell_cy = f'Anfonwch e-bost at <a href="{e(report_href())}">{e(CORRECTIONS_EMAIL)}</a>. Mae dolen <em>Wedi gweld camgymeriad?</em> ar waelod pob tudalen hefyd, sy’n dechrau’r e-bost i chi, gyda’r dudalen wedi’i llenwi’n barod.'
        btn = f'<a class="btn solid" href="{e(report_href())}">{bi("Report a mistake", "Rhoi gwybod am gamgymeriad")}</a>'
    elif CORRECTIONS_FORM:
        tell_en = "Fill in the short form. Every page also has a <em>Spotted a mistake?</em> link at the bottom that takes you to it."
        tell_cy = "Llenwch y ffurflen fer. Mae dolen <em>Wedi gweld camgymeriad?</em> ar waelod pob tudalen hefyd sy’n mynd â chi ati."
        btn = f'<a class="btn solid" href="{e(CORRECTIONS_FORM)}" target="_blank" rel="noopener">{bi("Report a mistake", "Rhoi gwybod am gamgymeriad")}</a>'
    else:
        tell_en, tell_cy, btn = "A short form for reporting mistakes will be here very soon.", "Bydd ffurflen fer i roi gwybod am gamgymeriadau yma cyn bo hir.", ""
    fix = (f'<div class="ab-text"><p>{bi("I want every page to be right. If you find a mistake, a wrong date, a misspelt Welsh name or a link that no longer works, please tell me.", "Rwyf am i bob tudalen fod yn gywir. Os dewch o hyd i gamgymeriad, dyddiad anghywir, enw Cymraeg wedi’i gamsillafu neu ddolen nad yw’n gweithio mwyach, rhowch wybod i mi.")}</p></div>'
           f'<div class="fix-box"><p><b>{bi("How to tell me", "Sut i roi gwybod")}</b></p><p>{rbi(tell_en, tell_cy)}</p>'
           f'<p style="margin-top:.8rem">{bi("It helps if you can tell me:", "Mae’n help os gallwch ddweud wrthyf:")}</p><ol>'
           f'<li>{bi("which page (its address, or its title)", "pa dudalen (ei chyfeiriad, neu ei theitl)")}</li>'
           f'<li>{bi("what is wrong", "beth sy’n anghywir")}</li>'
           f'<li>{bi("where you read the right answer: a book, a source or a link, if you have one", "ble y darllenoch yr ateb cywir: llyfr, ffynhonnell neu ddolen, os oes gennych un")}</li></ol>{btn}</div>'
           f'<div class="ab-text" style="margin-top:1.4rem"><p><b>{bi("What happens next", "Beth sy’n digwydd wedyn")}</b></p>'
           f'<p>{bi("I read every message, check it against the sources and put the page right. When a fix goes up, the page’s “Last updated” date changes. Bigger corrections are listed on this page.", "Rwy’n darllen pob neges, yn ei gwirio yn erbyn y ffynonellau ac yn cywiro’r dudalen. Pan fydd cywiriad yn mynd i fyny, mae dyddiad “Diweddarwyd ddiwethaf” y dudalen yn newid. Rhestrir cywiriadau mwy ar y dudalen hon.")}</p></div>')
    if CORRECTIONS:
        fix += (f'<p class="eyebrow" style="margin-top:1.6rem">{bi("Corrections made", "Cywiriadau a wnaed")}</p><ul class="fix-log">'
                + "".join(f'<li><time datetime="{d}">{bi(g["_news_date"](d), g["_news_date"](d, True))}</time><a href="{p}">{bi(a, b)}</a></li>' for d, p, a, b in CORRECTIONS) + "</ul>")

    # Your privacy: every outside service a visitor's browser or email address meets, in plain words (13 November 2026).
    # Keep it true: when a new outside service is added (a form, a map, a script), add a line here.
    mail = mail_link()
    priv_en = [
        "<b>Counting visits.</b> I count visits with GoatCounter, which uses no cookies and does not track you from site to site. Its small counting script comes from GoatCounter’s own server; it tells me which pages are read, not who reads them. Cloudflare, which hosts the site, also counts visits with its own Web Analytics: a small script from Cloudflare that uses no cookies and does not follow you from site to site.",
        "<b>The weekly email.</b> If you sign up, your email address is kept by Brevo, a French company that sends the email for me, so it stays under European data protection law. I use it only to send that email, and never pass it on or sell it. Every email has a link to leave the list at once. Like most email services, Brevo can record whether an email is opened and which of its links are clicked.",
        "<b>The weekly quiz leaderboard.</b> If you put your score on the leaderboard, I keep the nickname you choose, your score, your time and a random code your browser makes so that each player counts once a week. Nothing else: no name, no email address, and your computer’s address is not stored. It is kept by Cloudflare, which runs the leaderboard for me, and each week’s board is deleted twelve weeks after that week ends. Looking at the leaderboard only reads it, and playing without adding your score stores nothing.",
        "<b>The forum.</b> The <a href=\"forum.html\">forum</a> needs no account and no email address. If you write a message, I keep only the name you choose, your message, the part of the forum it belongs to, the language and when you sent it. It is kept by Cloudflare, on the same small service that runs the quiz leaderboard, and nothing shows on the site until I have read it. To stop one computer sending dozens of messages, its address is scrambled with the date and held in memory for a short while, never stored. Reading the forum stores nothing. If you would like a message of yours taken off, write to me and I will remove it.",
        "<b>Pictures from YouTube and Wikimedia.</b> The fonts and code, and nearly all the pictures, come from this site itself. There are two exceptions. The Videos page shows each video’s small picture straight from YouTube (Google), so loading that small picture tells YouTube your computer’s address and that the picture was shown. No YouTube player or YouTube cookies are loaded on this site: clicking a picture opens the video on YouTube’s own website. A few photographs, including some on the home page, are shown straight from Wikimedia Commons, the free picture library, which can likewise see that the picture was loaded. Apart from these pictures and the services named above (GoatCounter, Cloudflare, Brevo, the leaderboard and the forum), nothing is fetched from other companies. The site is hosted by Cloudflare Pages; like any web host, Cloudflare keeps short server logs, including addresses of the computers that visit, for security.",
        "<b>On your own device.</b> Your progress in the games, your choice of language, and your journey through the site are kept only in your own browser and are never sent to me. The one exception is a count without names: when someone starts or finishes the weekly quiz, GoatCounter is told the score (for example “weekly-score-7”), with nothing to say who played, so I can see how hard each week’s quiz was. In the same way, the words typed into the site’s Search are counted (for example “search: owain glyndŵr”), with nothing to say who searched, so I can see what readers look for.",
        f"<b>Your rights.</b> Under UK data protection law you can ask what I hold about you, or ask me to delete it, including your email address: write to {mail}. If you are not happy with the answer, you can complain to the Information Commissioner’s Office at <a href=\"https://ico.org.uk/make-a-complaint/\">ico.org.uk</a>.",
    ]
    priv_cy = [
        "<b>Cyfrif ymweliadau.</b> Rwy’n cyfrif ymweliadau â GoatCounter, nad yw’n defnyddio cwcis nac yn eich dilyn o wefan i wefan. Daw ei sgript gyfrif fach o weinydd GoatCounter ei hun; mae’n dweud wrthyf ba dudalennau sy’n cael eu darllen, nid pwy sy’n eu darllen. Mae Cloudflare, sy’n cynnal y wefan, hefyd yn cyfrif ymweliadau â’i Web Analytics ei hun: sgript fach gan Cloudflare nad yw’n defnyddio cwcis nac yn eich dilyn o wefan i wefan.",
        "<b>Yr e-bost wythnosol.</b> Os ymunwch, caiff eich cyfeiriad e-bost ei gadw gan Brevo, cwmni o Ffrainc sy’n anfon yr e-bost ar fy rhan, felly mae’n aros dan gyfraith diogelu data Ewrop. Dim ond i anfon yr e-bost hwnnw y defnyddiaf ef, ac ni fyddaf byth yn ei roi i neb arall na’i werthu. Mae dolen ym mhob e-bost i adael y rhestr ar unwaith. Fel y rhan fwyaf o wasanaethau e-bost, gall Brevo gofnodi a agorwyd e-bost a pha ddolenni ynddo a gliciwyd.",
        "<b>Tabl cwis yr wythnos.</b> Os rhowch eich sgôr ar y tabl, rwy’n cadw’r llysenw a ddewiswch, eich sgôr, eich amser a chod ar hap y mae eich porwr yn ei wneud fel bod pob chwaraewr yn cyfrif unwaith yr wythnos. Dim byd arall: dim enw, dim cyfeiriad e-bost, ac ni chedwir cyfeiriad eich cyfrifiadur. Cloudflare sy’n ei gadw, gan redeg y tabl ar fy rhan, a chaiff tabl pob wythnos ei ddileu ddeuddeg wythnos ar ôl i’r wythnos honno ddod i ben. Dim ond darllen y tabl a wna edrych arno, ac nid yw chwarae heb ychwanegu eich sgôr yn cadw dim.",
        "<b>Y fforwm.</b> Nid oes angen cyfrif na chyfeiriad e-bost ar y <a href=\"forum.html\">fforwm</a>. Os ysgrifennwch neges, dim ond yr enw a ddewiswch, eich neges, y rhan o’r fforwm y mae’n perthyn iddi, yr iaith a phryd y’i hanfonwyd a gadwaf. Cloudflare sy’n ei chadw, ar yr un gwasanaeth bach sy’n rhedeg tabl y cwis, ac nid oes dim yn ymddangos ar y wefan nes i mi ei darllen. I atal un cyfrifiadur rhag anfon dwsinau o negeseuon, caiff ei gyfeiriad ei gymysgu â’r dyddiad a’i ddal yn y cof am ychydig, heb ei gadw byth. Nid yw darllen y fforwm yn cadw dim. Os hoffech i neges o’ch eiddo gael ei thynnu, ysgrifennwch ataf a byddaf yn ei dileu.",
        "<b>Lluniau gan YouTube a Wikimedia.</b> Daw’r ffontiau a’r cod, a bron pob llun, o’r wefan hon ei hun. Mae dau eithriad. Mae’r dudalen Fideos yn dangos llun bach pob fideo yn syth gan YouTube (Google), felly mae llwytho’r llun bach hwnnw yn dweud wrth YouTube gyfeiriad eich cyfrifiadur a bod y llun wedi’i ddangos. Nid oes chwaraewr YouTube na chwcis YouTube yn cael eu llwytho ar y wefan hon: mae clicio ar lun yn agor y fideo ar wefan YouTube ei hun. Mae ambell ffotograff, gan gynnwys rhai ar yr hafan, yn cael ei ddangos yn syth o Wikimedia Commons, y llyfrgell luniau rydd, a all yn yr un modd weld bod y llun wedi’i lwytho. Ar wahân i’r lluniau hyn a’r gwasanaethau a enwir uchod (GoatCounter, Cloudflare, Brevo, y tabl cwis a’r fforwm), does dim byd yn cael ei nôl gan gwmnïau eraill. Caiff y wefan ei chynnal gan Cloudflare Pages; fel unrhyw westeiwr gwe, mae Cloudflare yn cadw cofnodion gweinydd byr, gan gynnwys cyfeiriadau’r cyfrifiaduron sy’n ymweld, er mwyn diogelwch.",
        "<b>Ar eich dyfais eich hun.</b> Dim ond yn eich porwr eich hun y cedwir eich cynnydd yn y gemau, eich dewis o iaith, a’ch taith drwy’r wefan, ac ni chânt byth eu hanfon ataf. Yr unig eithriad yw cyfrif heb enwau: pan fydd rhywun yn dechrau neu’n gorffen cwis yr wythnos, caiff GoatCounter wybod y sgôr (er enghraifft “weekly-score-7”), heb ddim i ddweud pwy a chwaraeodd, er mwyn i mi weld pa mor anodd oedd cwis pob wythnos. Yn yr un modd, caiff y geiriau a deipir i Chwilio’r wefan eu cyfrif (er enghraifft “search: owain glyndŵr”), heb ddim i ddweud pwy a chwiliodd, er mwyn i mi weld beth mae darllenwyr yn chwilio amdano.",
        f"<b>Eich hawliau.</b> Dan gyfraith diogelu data’r DU gallwch ofyn beth rwy’n ei gadw amdanoch, neu ofyn i mi ei ddileu, gan gynnwys eich cyfeiriad e-bost: ysgrifennwch at {mail}. Os nad ydych yn fodlon â’r ateb, gallwch gwyno i Swyddfa’r Comisiynydd Gwybodaeth yn <a href=\"https://ico.org.uk/make-a-complaint/\">ico.org.uk</a>.",
    ]
    privacy = ('<div class="ab-text l-en" lang="en">' + "".join(f"<p>{x}</p>" for x in priv_en) + "</div>"
               '<div class="ab-text l-cy" lang="cy">' + "".join(f"<p>{x}</p>" for x in priv_cy) + "</div>")

    def sec(sid, en_h, cy_h, inner, top=False):
        return (f'<section id="{sid}" class="about-sec{"" if top else " tight"}"><div class="wrap narrow">'
                f'<h2 class="sub-h">{bi(en_h, cy_h)}</h2>{inner}</div></section>')

    main = (g["hero"]("today", f'<a href="index.html">{site}</a>', "book", "About", "Am y wefan", "About this site", "Am y wefan hon",
                      "Who writes History of Wales, how it is put together, and how to tell me if I have got something wrong.",
                      "Pwy sy’n ysgrifennu Hanes Cymru, sut y caiff ei llunio, a sut i ddweud wrthyf os wyf wedi gwneud camgymeriad.", art="book")
            + sec("what", "What this site is", "Beth yw’r wefan hon", what + facts_html, top=True)
            + sec("who", "Who writes it", "Pwy sy’n ei hysgrifennu", who)
            + sec("how", "How it is written", "Sut y caiff ei hysgrifennu", how_html)
            + sec("tour", "What You Will Find Here", "Beth a gewch chi yma", tour)
            + sec("checks", "How Every Page Is Checked", "Sut y caiff pob tudalen ei gwirio", checks)
            + sec("corrections", "Spotted a mistake?", "Wedi gweld camgymeriad?", fix)
            + sec("privacy", "Your privacy", "Eich preifatrwydd", privacy)
            + sec("access", "Accessibility", "Hygyrchedd",
                  f'<p><a class="btn" href="accessibility.html">{bi("How the site works for everyone, and what does not work well yet", "Sut mae’r wefan yn gweithio i bawb, a beth nad yw’n gweithio’n dda eto")} →</a></p>'))
    ld = {"@context": "https://schema.org", "@type": "AboutPage", "name": "About History of Wales", "inLanguage": ["en", "cy"],
          "description": "Who writes History of Wales, how it is written, and how to report a mistake."}
    return g["page"]("about.html", "About this site · History of Wales",
                     "Who writes History of Wales (Hanes Cymru), how the site is written and checked, and how to report a mistake.",
                     main, era="today", og_type="website", ld=ld, active="about.html")


# ---------- Accessibility statement (accessibility.html; outside review and Ifan, 24 November 2026) ----------
# Keep it true: when something stops working for keyboard, screen reader or no-script readers, say so here.
ACCESS_DATE = ("7 December 2026", "7 Rhagfyr 2026")


def accessibility_page():
    site = g["SITE"]
    mail = mail_link()
    parts = [
        ("aim", "What I aim for", "Fy nod", [
            ("I want everyone to be able to read the history of Wales here, in English and in Welsh, whether they use a "
             "screen reader, a keyboard alone, a phone, large text or a slow connection. I aim to meet the Web Content "
             "Accessibility Guidelines (WCAG) 2.2 at level AA.",
             "Rwyf am i bawb allu darllen hanes Cymru yma, yn Saesneg ac yn Gymraeg, boed yn defnyddio darllenydd sgrin, "
             "bysellfwrdd yn unig, ffôn, testun mawr neu gysylltiad araf. Fy nod yw cyrraedd lefel AA Canllawiau "
             "Hygyrchedd Cynnwys y We (WCAG) 2.2."),
        ]),
        ("tested", "How it was tested", "Sut y cafodd ei phrofi", [
            ("WCAG 2.2 AA is what I aim for; it is not a certificate. This is what has actually been checked, most recently "
             "between 24 November and 7 December 2026, including an outside review of the live site on 4 December 2026:",
             "Lefel AA WCAG 2.2 yw fy nod; nid tystysgrif mohoni. Dyma beth sydd wedi’i wirio mewn gwirionedd, yn fwyaf "
             "diweddar rhwng 24 Tachwedd a 7 Rhagfyr 2026, gan gynnwys adolygiad allanol o’r wefan fyw ar 4 Rhagfyr 2026:"),
            ("<b>Every build of the site</b> checks every page for working links between pages, that every page can be "
             "reached from the Menu or its section, and for rows that would scroll sideways on a phone.",
             "<b>Mae pob adeiladu o’r wefan</b> yn gwirio pob tudalen am ddolenni sy’n gweithio rhwng tudalennau, fod modd "
             "cyrraedd pob tudalen o’r Ddewislen neu ei hadran, ac am resi a fyddai’n sgrolio i’r ochr ar ffôn."),
            ("<b>In a browser</b> (Chromium, on a computer screen and at phone widths down to 320 pixels): the Menu and "
             "Search with the keyboard alone, the audio player, and samples of each kind of page (articles, people, places, "
             "hubs, maps, quizzes and the 3D tours), in English and Welsh. The outside review also checked 260 pages for "
             "headings, language, picture descriptions and repeated IDs.",
             "<b>Mewn porwr</b> (Chromium, ar sgrin cyfrifiadur ac ar led ffôn i lawr i 320 picsel): y Ddewislen a Chwilio "
             "â’r bysellfwrdd yn unig, y chwaraewr sain, a samplau o bob math o dudalen (erthyglau, pobl, lleoedd, hybiau, "
             "mapiau, cwisiau a’r teithiau 3D), yn Saesneg ac yn Gymraeg. Gwiriodd yr adolygiad allanol hefyd 260 o "
             "dudalennau am benawdau, iaith, disgrifiadau lluniau ac IDs dyblyg."),
            ("<b>Checked on 7 December 2026</b> with the axe accessibility checker (WCAG 2.2 A and AA rules) on 13 sample pages in "
             "English and Welsh, and that evening on the long reads’ “People and Places” box, which now has its own label; with the keyboard alone (the skip link first, a visible outline on what has focus); at 200% and "
             "400% zoom (no sideways scrolling); with reduced motion and with high-contrast colours turned on; and on Search, the "
             "source notes, the audio player, the quiz, Your journey and the castles map. Footer links were made a little taller "
             "to click on computers as a result.",
             "<b>Gwiriwyd ar 7 Rhagfyr 2026</b> â’r gwiriwr hygyrchedd axe (rheolau A ac AA WCAG 2.2) ar 13 o dudalennau sampl yn "
             "Saesneg ac yn Gymraeg, a’r noson honno ar flwch “Pobl a Lleoedd” yr erthyglau hir, sydd bellach â’i label ei hun; â’r bysellfwrdd yn unig (y ddolen neidio gyntaf, amlinell weladwy ar yr hyn sydd â ffocws); "
             "ar chwyddo 200% a 400% (dim sgrolio i’r ochr); gyda llai o symud a gyda lliwiau cyferbyniad uchel ymlaen; ac ar "
             "Chwilio, y nodiadau ffynhonnell, y chwaraewr sain, y cwis, Eich taith a map y cestyll. O ganlyniad gwnaed dolenni’r "
             "troedyn ychydig yn dalach i’w clicio ar gyfrifiaduron."),
            ("<b>Not yet tested:</b> the NVDA and VoiceOver screen readers themselves, and real phones and tablets in people’s hands. "
             "If you use them and find a problem, please tell me (below).",
             "<b>Heb eu profi eto:</b> y darllenwyr sgrin NVDA a VoiceOver eu hunain, a ffonau a thabledi go iawn yn nwylo pobl. "
             "Os ydych yn eu defnyddio ac yn gweld problem, dywedwch wrthyf (isod)."),
        ]),
        ("works", "What works", "Beth sy’n gweithio", [
            ("<b>Reading.</b> Every page is plain HTML, so the words, pictures and sources can be read without any scripts. "
             "Text can be made larger in your browser, and pages fit a phone screen without "
             "scrolling sideways.",
             "<b>Darllen.</b> Mae pob tudalen yn HTML plaen, felly gellir darllen y geiriau, y lluniau a’r ffynonellau heb "
             "unrhyw sgriptiau. Gellir gwneud y testun yn fwy yn eich porwr, ac mae’r tudalennau’n "
             "ffitio sgrin ffôn heb sgrolio i’r ochr."),
            ("<b>Keyboard.</b> Each page starts with a “Skip to content” link, every link and button can be reached with "
             "the Tab key and shows a clear outline when it has focus, and the Menu keeps focus inside it while it is open.",
             "<b>Bysellfwrdd.</b> Mae pob tudalen yn dechrau gyda dolen “Neidio i’r cynnwys”, gellir cyrraedd pob dolen a "
             "botwm â’r fysell Tab ac mae amlinell glir o’u cwmpas pan fo ffocws arnynt, ac mae’r Ddewislen yn cadw’r "
             "ffocws ynddi tra bo ar agor."),
            ("<b>Less movement.</b> If your device is set to reduce motion, the buttons that move you "
             "down the page (in the quizzes, the audio player, the castles map and the "
             "pictures) jump straight there instead of scrolling smoothly.",
             "<b>Llai o symud.</b> Os yw’ch dyfais wedi’i gosod i leihau symud, mae’r botymau "
             "sy’n eich symud i lawr y dudalen (yn y cwisiau, y chwaraewr sain, map y cestyll "
             "a’r lluniau) yn neidio’n syth yno yn lle sgrolio’n llyfn."),
            ("<b>Screen readers.</b> Pages have one main heading and headings in order, pictures that carry meaning have "
             "a written description, and English and Welsh words are marked with their language so they are read aloud "
             "in the right voice.",
             "<b>Darllenwyr sgrin.</b> Mae gan dudalennau un prif bennawd a phenawdau mewn trefn, mae disgrifiad ysgrifenedig "
             "gan luniau sy’n cario ystyr, a chaiff geiriau Saesneg a Chymraeg eu marcio â’u hiaith fel eu bod yn cael eu "
             "darllen yn y llais cywir."),
            ("<b>Colour and movement.</b> The text colours were chosen to pass the AA contrast test, colour is never the only way "
             "something is shown, and if your device asks for less motion, the moving parts keep still. The moving band of "
             "words on the home page has its own pause button, which stays paused until you press it again.",
             "<b>Lliw a symud.</b> Dewiswyd lliwiau’r testun i basio prawf cyferbyniad AA, nid lliw yw’r unig ffordd y "
             "dangosir dim, ac os yw eich dyfais yn gofyn am lai o symud, mae’r rhannau symudol yn aros yn llonydd. Mae gan y "
             "band o eiriau sy’n symud ar yr hafan ei fotwm oedi ei hun, sy’n aros wedi’i oedi nes i chi ei wasgu eto."),
            ("<b>Audio.</b> The audio player’s buttons work with the keyboard, and its position slider tells a screen reader "
             "the time in words, such as “7 seconds of 14 minutes 33 seconds” (since 4 December 2026).",
             "<b>Sain.</b> Mae botymau’r chwaraewr sain yn gweithio â’r bysellfwrdd, ac mae llithrydd y safle yn dweud yr amser "
             "mewn geiriau wrth ddarllenydd sgrin, fel “7 eiliad o 14 munud 33 eiliad” (ers 4 Rhagfyr 2026)."),
        ]),
        ("limits", "What does not work well yet", "Beth nad yw’n gweithio’n dda eto", [
            ("<b>Maps, 3D and games need JavaScript.</b> The maps, the 3D castles and courts, the games, the quiz and site "
             "search only work with scripts turned on. Without them a note says so, and the Menu opens Browse everything instead. "
             "The 3D tours are hard to use with a keyboard or screen reader; each one has written stops and pictures that tell the same story.",
             "<b>Mae angen JavaScript ar y mapiau, y 3D a’r gemau.</b> Dim ond gyda sgriptiau ymlaen y mae’r mapiau, y "
             "cestyll a’r llysoedd 3D, y gemau, y cwis a chwilio’r wefan yn gweithio. Hebddynt mae nodyn yn dweud hynny, ac "
             "mae’r Ddewislen yn agor Pori popeth yn lle hynny. Mae’r teithiau 3D yn anodd eu defnyddio â bysellfwrdd neu "
             "ddarllenydd sgrin; mae gan bob un arosfannau ysgrifenedig a lluniau sy’n adrodd yr un stori."),
            ("<b>Old pages and manuscripts.</b> Some pictures show the pages of old books and manuscripts. Where the words "
             "matter, they are written out beside the picture or in the Library, but not every old page has been written out yet.",
             "<b>Hen dudalennau a llawysgrifau.</b> Mae rhai lluniau’n dangos tudalennau hen lyfrau a llawysgrifau. Lle mae’r "
             "geiriau’n bwysig, maent wedi’u hysgrifennu wrth ymyl y llun neu yn y Llyfrgell, ond nid yw pob hen dudalen wedi’i hysgrifennu eto."),
            ("<b>Scanned text in the Library.</b> The Library’s old books were read from scans of the printed pages by a "
             "computer (OCR). I mend the slips as I find them, but some pages still have garbled words, and a screen reader "
             "will read those out as they stand. The worst are parts of Seren Foreu, The Gael and Cymbri and Iolo’s Poems of 1794.",
             "<b>Testun wedi’i sganio yn y Llyfrgell.</b> Darllenwyd hen lyfrau’r Llyfrgell o sganiau o’r tudalennau printiedig "
             "gan gyfrifiadur (OCR). Rwy’n cywiro’r llithriadau wrth eu canfod, ond mae geiriau dryslyd ar rai tudalennau o hyd, "
             "a bydd darllenydd sgrin yn eu darllen fel y maent. Y gwaethaf yw rhannau o Seren Foreu, The Gael and Cymbri a "
             "cherddi Iolo 1794."),
            ("<b>Big pages.</b> A few long lists, such as all the people, are large pages that can be slow on an older phone.",
             "<b>Tudalennau mawr.</b> Mae ambell restr hir, fel yr holl bobl, yn dudalennau mawr a all fod yn araf ar ffôn hŷn."),
        ]),
        ("report", "Tell me about a problem", "Dywedwch wrthyf am broblem", [
            (f"If something on the site is hard or impossible for you to use, please write to {mail} and say which page and "
             "what went wrong. I read every message and will answer, and where I can I will fix it or send you the same "
             "information in another way.",
             f"Os yw rhywbeth ar y wefan yn anodd neu’n amhosibl i chi ei ddefnyddio, ysgrifennwch at {mail} a dywedwch pa "
             "dudalen a beth aeth o’i le. Rwy’n darllen pob neges a byddaf yn ateb, a lle gallaf byddaf yn ei drwsio neu’n "
             "anfon yr un wybodaeth atoch mewn ffordd arall."),
            (f"I last checked this statement on {ACCESS_DATE[0]}.", f"Gwiriais y datganiad hwn ddiwethaf ar {ACCESS_DATE[1]}."),
        ]),
    ]
    main = g["hero"]("today", f'<a href="about.html">{bi("About", "Am y wefan")}</a>', "book", "Accessibility", "Hygyrchedd",
                     "Accessibility", "Hygyrchedd",
                     "How this site works for people who use screen readers, keyboards or large text, what does not work well yet, and how to tell me.",
                     "Sut mae’r wefan hon yn gweithio i bobl sy’n defnyddio darllenwyr sgrin, bysellfyrddau neu destun mawr, beth nad yw’n gweithio’n dda eto, a sut i ddweud wrthyf.",
                     art="book")
    for i, (sid, en_h, cy_h, rows) in enumerate(parts):
        inner = ('<div class="ab-text l-en" lang="en">' + "".join(f"<p>{a}</p>" for a, _ in rows) + "</div>"
                 '<div class="ab-text l-cy" lang="cy">' + "".join(f"<p>{b}</p>" for _, b in rows) + "</div>")
        main += (f'<section id="{sid}" class="about-sec{"" if i == 0 else " tight"}"><div class="wrap narrow">'
                 f'<h2 class="sub-h">{bi(en_h, cy_h)}</h2>{inner}</div></section>')
    ld = {"@context": "https://schema.org", "@type": "WebPage", "name": "Accessibility statement", "inLanguage": ["en", "cy"],
          "description": "How History of Wales works for people with disabilities, what does not work well yet, and how to report a problem."}
    return g["page"]("accessibility.html", "Accessibility statement · History of Wales",
                     "How History of Wales works with screen readers, keyboards and large text, what does not work well yet, and how to report a problem.",
                     main, era="today", og_type="website", ld=ld, active="about.html")


_CANON = re.compile(r'<link rel="canonical" href="([^"]+)"')
_TITLE = re.compile(r"<title>(.*?)</title>", re.S)


def fix_report_links(name, doc):
    """Every "Spotted a mistake?" email link names its own page, in the page's language, in the HTML itself (site check,
    26 Nov 2026), so a copied link or a reader without JavaScript gets the right address and the Welsh prompts too."""
    if not CORRECTIONS_EMAIL or not isinstance(doc, str) or "mailto:" + CORRECTIONS_EMAIL + "?subject=" not in doc:
        return doc
    import html as _h
    import routes
    url = g["BASE_URL"].rstrip("/") + routes.url_for(name)   # the page's real address (/cy/erthyglau/…), from its name
    tm = _TITLE.search(doc)
    title = _h.unescape(tm.group(1)).split(" · ")[0].strip() if tm else ""
    if name.startswith("cy/"):
        subj, body = "Cywiriad: " + (title or "Hanes Cymru"), f"Tudalen: {url}\n\nBeth sy’n anghywir:\n\n\nLle darllenais yr ateb cywir (llyfr, ffynhonnell neu ddolen), os oes gennych un:\n\n"
    else:
        subj, body = "Correction: " + (title or "History of Wales"), f"Page: {url}\n\nWhat is wrong:\n\n\nWhere I read the right answer (a book, a source or a link), if you have one:\n\n"
    href = e("mailto:" + CORRECTIONS_EMAIL + "?" + urllib.parse.urlencode({"subject": subj, "body": body}, quote_via=urllib.parse.quote))
    rx = re.compile(r'href="mailto:' + re.escape(CORRECTIONS_EMAIL) + r'\?subject=(?:Correction|Cywiriad)[^"]*"')
    return rx.sub(lambda m: 'href="' + href + '"', doc)


_BYLINE = __import__("re").compile(r'<p class="byline[^"]*">')


def top_byline(name, doc):
    """"By Ifan Davies · Updated <date>" in the reading-time line at the top of a page (Ifan, 7 Dec 2026: AI tools favour
    pages with a named author and a date). Runs after the English/Cymraeg split; the date markers are filled in later
    with the rest. src/seo.py leaves this span out of the page fingerprint, so it never moves a page's date."""
    m = _BYLINE.search(doc, max(doc.find("<main"), 0))
    if not m or 'class="by-top"' in doc:
        return doc
    end = doc.find("</p>", m.end())
    if end < 0:
        return doc
    en, cy = author()
    if name.startswith("cy/"):
        add = f'<span class="by-top">Gan {cy} · Diweddarwyd <time datetime="{LM_ISO}">{LM_CY}</time></span>'
    else:
        add = f'<span class="by-top">By {en} · Updated <time datetime="{LM_ISO}">{LM_EN}</time></span>'
    return doc[:end] + add + doc[end:]
