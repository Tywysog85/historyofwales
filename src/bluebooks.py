# The Blue Books of 1847: Brad y Llyfrau Gleision: the long read on the education reports of 1847 and how Wales answered
# them (story-blue-books.html, at /en/long-reads/blue-books and /cy/erthyglau/brad-y-llyfrau-gleision: CY_NAMES in
# src/routes.py), its pictures, sources and reading list. The timeline event "The Treachery of the Blue Books" already
# had its own page (src/event_long_industrial_a.py, event_more_industrial_b.py); this long read goes further and links it.
# Ifan's draft (written with another AI tool) of 19 November 2026, with its checklist.
# Ifan's companion draft on the Welsh Not and Victorian schooling went into the Welsh Not long read that was already on the
# site (src/welshnot.py, new section "Inside the Victorian schoolroom"), not into a second page; its new sources are here.
#
# Checked against the sources, 19 November 2026, and corrected where the record differs:
#  - "The Welsh language is a vast drawback to Wales" is J. C. Symons's (report on Brecknock, Cardigan and Radnor), not
#    Lingen's, as both drafts said (wn-symons).
#  - The tour: the draft's "October 1846 to May 1847" is not in the sources. The National Library of Wales says the work
#    was finished by 3 April 1847 and Lingen handed the reports to the government on 1 July 1847; the reports were printed
#    later that year. "Presented to Parliament in July" is not used.
#  - Ieuan Gwynedd's second pamphlet is "Facts, Figures, and Statements in Illustration of the Dissent and Morality of
#    Wales" (1849), not "... the Land and Moral Condition of Wales" (Dictionary of Welsh Biography). His first,
#    "A Vindication ..." (1848), answered William Williams. Y Gymraes began in January 1850 under Lady Llanover's patronage
#    (Dictionary of National Biography).
#  - Jane Williams (Ysgafell) was born in Chelsea in 1806 and died in 1885; Artegall (Llandovery and London, 1848) is
#    confirmed (Dictionary of Welsh Biography; Jackson Bibliography).
#  - R. J. Derfel's Brad y Llyfrau Gleision (1854) was a play in verse that he published himself after Yr Amserau held it
#    back (DWB; National Library of Wales). He is called a poet, not a "playwright".
#  - Hugh Owen: born at y Foel, Llangeinwen, 14 January 1804; his Letter to the Welsh People of 26 August 1843 came BEFORE
#    the Blue Books, so the draft's "harnessed the post-1847 momentum to organize the British School movement" is
#    reworded. Aberystwyth opened on 16 October 1872 with 26 students (Aberystwyth University). Aberdare report 1881;
#    Welsh Intermediate Education Act, royal assent 12 August 1889.
#  - Thomas Phillips (mayor of Newport in 1839) wrote "Wales: the Language, Social Condition ..." (1849). He is not the
#    Thomas Phillips who founded Llandovery College (a different man).
#  - Brad y Cyllyll Hirion: Historia Brittonum ch. 46 (Hengist's feast), not "fifth-century" as a source.
#  - The draft's table of "established facts v. contested interpretations" and its "colonial conspiracy" talk are not used:
#    the long read tells what happened and names the two key books (Prys Morgan 1991, Gwyneth Tyson Roberts 1998).
#    William Williams MP is treated fairly, as a Welshman who wanted chances for the poor (Ifan's rule: nothing negative
#    about figures of Welsh history).
#  - The checklist's /eras/... address, <title> and JSON-LD are not used: the site's own long-read pages and schema do this.
#  - Welsh Not draft: the 1885 society was the Society for the Utilisation of the Welsh Language (Cymdeithas yr Iaith
#    Gymraeg); Dan Isaac Davies was born at Llandovery in 1839 and was a schoolmaster at Aberdare (DWB); Welsh was accepted
#    as a specific subject from about 1886, the Code of 1888 allowed schemes of lessons for Welsh schools, and the Code
#    of 1892-3 made it a class subject (Hansard), so the draft's "1889-1893 Whitehall codes" is told with those dates.
# Sources: the cloud could not open biography.wales, library.wales, aber.ac.uk or Hansard, so they were read through web
# search (EDITORIAL.md allows this); the site's own chips (g32-*, wn-*, g41-*) were checked earlier.

from bluebooks_en import P as _EN
from bluebooks_cy import P as _CY
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_OGL = ("OGL 3.0", "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")
_BY4 = ("CC BY 4.0", _C + "by/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "cover": _f("Addysg yng Nghymru 1847-1947 (Clawr Cyf 1 o'r Llyfrau Gleision).jpg", "Welsh Department, Ministry of Education (1948)", _OGL,
                "The cover of the first volume of the Blue Books, Reports of the Commissioners of Inquiry into the State of Education in Wales (1847), as printed in Addysg yng Nghymru 1847–1947",
                "Clawr cyfrol gyntaf y Llyfrau Gleision, Reports of the Commissioners of Inquiry into the State of Education in Wales (1847), fel y’i hargraffwyd yn Addysg yng Nghymru 1847–1947", 1574, 2482),
    "evils": _f("Blue Books prt 2, no.9, p.66 - Evils of the Welsh Language.gif", "Reports of the Commissioners, 1847", _CC0,
                "A page of the Blue Books, 1847, under the heading ‘Evils of the Welsh Language’",
                "Tudalen o’r Llyfrau Gleision, 1847, dan y pennawd ‘Evils of the Welsh Language’", 1241, 1800),
    "ieuan": _f("Evan Jones (Ieuan Gwynedd).jpg", "From Ysgrifau bywgraphiadol gan Ieuan Gwynedd", _PD,
                "Evan Jones, Ieuan Gwynedd (1820–1852), who answered the commissioners fact by fact and founded Y Gymraes",
                "Evan Jones, Ieuan Gwynedd (1820–1852), a atebodd y comisiynwyr ffaith wrth ffaith ac a sefydlodd Y Gymraes", 1144, 1495),
    "jane": _f("Portrait of Jane Williams, 'Ysgafell' (4671205).jpg", "Unknown artist, about 1870, National Library of Wales", _PD,
               "Jane Williams, Ysgafell (1806–1885), author of Artegall (1848), her reply to the commissioners",
               "Jane Williams, Ysgafell (1806–1885), awdur Artegall (1848), ei hateb i’r comisiynwyr", 1200, 2219),
    "derfel": _f("R J Derfel, 1888.jpg", "Unknown photographer, 1888", _PD,
                 "R. J. Derfel (1824–1905), who gave the reports their name in Brad y Llyfrau Gleision (1854)",
                 "R. J. Derfel (1824–1905), a roes eu henw i’r adroddiadau yn Brad y Llyfrau Gleision (1854)", 790, 842),
    "owen": _f("Statue of Sir Hugh Owen, Y Maes, Caernarfon.jpg", "Dawnswraig", _SA4,
               "The statue of Sir Hugh Owen (1804–1881) on the Maes at Caernarfon",
               "Cerflun Syr Hugh Owen (1804–1881) ar y Maes yng Nghaernarfon", 3260, 4606),
    "college": _f("Yr Hen Goleg, Prifysgol Aberystwyth.jpg", "Ray Jones", _SA2,
                  "The Old College, Aberystwyth, where the University College of Wales opened on 16 October 1872",
                  "Yr Hen Goleg, Aberystwyth, lle agorodd Coleg Prifysgol Cymru ar 16 Hydref 1872", 3999, 2519),
}
# Pictures for the three person pages (src/person_long_industrial_m.py)
PFIGS = {
    "bryntynoriad": _f("Bryntynoriad (Ieuan Gwynedd).jpg", "From Ysgrifau bywgraphiadol gan Ieuan Gwynedd", _PD,
                       "Bryn Tynoriad, near Dolgellau, where Ieuan Gwynedd was born in 1820",
                       "Bryn Tynoriad, ger Dolgellau, lle ganed Ieuan Gwynedd yn 1820", 1379, 1054),
    "groeswen": _f("Monument to Evan Jones ('Ieuan Gwynedd'), July 2020.jpg", "No Swan So Fine", _SA4,
                   "The monument over Ieuan Gwynedd’s grave at Groes-wen, raised with the pennies of the women of Wales",
                   "Y gofeb uwch bedd Ieuan Gwynedd yn y Groes-wen, a godwyd â cheiniogau merched Cymru", 1536, 2048),
    "derfel75": _f("Robert Jones Derfel (1824-1905) NLW3364553.jpg", "John Thomas, about 1875, National Library of Wales", _PD,
                   "R. J. Derfel photographed by John Thomas about 1875",
                   "R. J. Derfel, wedi’i dynnu gan John Thomas tua 1875", 353, 551),
}
# The three people's short entries (people2.py adds PEOPLE; the fuller pages are in src/person_long_industrial_m.py)
from people2a import P as _P
PEOPLE = [
 _P("ieuan-gwynedd", "industrial", "1820–1852", "Ieuan Gwynedd", "Ieuan Gwynedd", "Defender of Wales against the Blue Books", "Amddiffynnwr Cymru rhag y Llyfrau Gleision", "", "words",
    "Evan Jones of Dolgellau, Independent minister and journalist, who answered the Blue Books of 1847 fact by fact and founded Y Gymraes, a magazine for the women of Wales.",
    "Evan Jones o Ddolgellau, gweinidog gyda’r Annibynwyr a newyddiadurwr, a atebodd Lyfrau Gleision 1847 ffaith wrth ffaith ac a sefydlodd Y Gymraes, cylchgrawn i ferched Cymru.",
    ["Evan Jones was born near Dolgellau in 1820 and became minister of Saron, Tredegar, in 1845. His defence of Wales against the Blue Books was the great work of his life.",
     "In 1850 he founded Y Gymraes for the women of Wales. He died at Cardiff in 1852, aged thirty-one, and the women of Wales raised his monument at Groes-wen."],
    ["Ganed Evan Jones ger Dolgellau yn 1820 a daeth yn weinidog Saron, Tredegar, yn 1845. Ei amddiffyniad o Gymru rhag y Llyfrau Gleision oedd prif waith ei fywyd.",
     "Yn 1850 sefydlodd Y Gymraes i ferched Cymru. Bu farw yng Nghaerdydd yn 1852, yn un ar ddeg ar hugain oed, a chododd merched Cymru ei gofeb yn y Groes-wen."]),
 _P("jane-williams-ysgafell", "industrial", "1806–1885", "Jane Williams (Ysgafell)", "Jane Williams (Ysgafell)", "Historian of Wales", "Hanesydd Cymru", "", "words",
    "Historian and writer who learnt Welsh at Talgarth, answered the Blue Books in Artegall (1848), wrote down the life of Betsi Cadwaladr and wrote A History of Wales (1869).",
    "Hanesydd ac awdur a ddysgodd Gymraeg yn Nhalgarth, a atebodd y Llyfrau Gleision yn Artegall (1848), a gofnododd fywyd Betsi Cadwaladr ac a ysgrifennodd A History of Wales (1869).",
    ["Jane Williams was born in Chelsea in 1806 of a Montgomeryshire family from Ysgafell, and grew up at Neuadd Felen near Talgarth, where she learnt Welsh.",
     "She answered the Blue Books in Artegall (1848), edited Carnhuanawc’s Literary Remains, wrote down the autobiography of Betsi Cadwaladr (1857) and published A History of Wales (1869)."],
    ["Ganed Jane Williams yn Chelsea yn 1806 o deulu o Sir Drefaldwyn a hanai o Ysgafell, ac fe’i magwyd yn Neuadd Felen ger Talgarth, lle dysgodd Gymraeg.",
     "Atebodd y Llyfrau Gleision yn Artegall (1848), golygodd Literary Remains Carnhuanawc, cofnododd hunangofiant Betsi Cadwaladr (1857) a chyhoeddodd A History of Wales (1869)."]),
 _P("r-j-derfel", "industrial", "1824–1905", "R. J. Derfel", "R. J. Derfel", "Poet who named the Treachery of the Blue Books", "Y bardd a enwodd Frad y Llyfrau Gleision", "", "words",
    "Poet, preacher and bookseller from Llandderfel who made his home in Manchester, named the reports of 1847 Brad y Llyfrau Gleision (1854) and became one of the first Welsh socialists.",
    "Bardd, pregethwr a llyfrwerthwr o Landderfel a wnaeth ei gartref ym Manceinion, a enwodd adroddiadau 1847 yn Frad y Llyfrau Gleision (1854) ac a ddaeth yn un o’r sosialwyr Cymreig cyntaf.",
    ["Robert Jones was born near Llandderfel in 1824, took the name Derfel and made his life in Manchester. In 1854 he published Brad y Llyfrau Gleision, a play in verse that gave the Blue Books their Welsh name.",
     "A Baptist preacher and Welsh bookseller, he became a socialist under the influence of Robert Owen and wrote in Welsh to win his people to it. He died in Manchester in 1905."],
    ["Ganed Robert Jones ger Llandderfel yn 1824, cymerodd yr enw Derfel a gwnaeth ei fywyd ym Manceinion. Yn 1854 cyhoeddodd Brad y Llyfrau Gleision, drama fydryddol a roes eu henw Cymraeg i’r Llyfrau Gleision.",
     "Yn bregethwr gyda’r Bedyddwyr ac yn llyfrwerthwr Cymraeg, daeth yn sosialydd dan ddylanwad Robert Owen ac ysgrifennodd yn Gymraeg i ennill ei bobl ati. Bu farw ym Manceinion yn 1905."]),
]
# A second Welsh Not for the Welsh Not long read's new section (src/welshnot.py adds it to its FIGS).
WN_FIG = ("Welsh Not (Capel Pen-rhiw).png", "Amgueddfa Cymru – Museum Wales", _BY4[0], _BY4[1],
          "A Welsh Not in the collection of Amgueddfa Cymru – Museum Wales, cut with the letters W.N.",
          "Welsh Not yng nghasgliad Amgueddfa Cymru, a’r llythrennau W.N. wedi’u torri arno", 566, 259)
# The picture at the top of the page (PAGE in src/pictures.py): the cover of the first volume.
TOP = FIGS["cover"][0]

STORY = dict(id="blue-books", era="industrial", art="book", mins=10, figs=FIGS,
  people=["ieuan-gwynedd", "jane-williams-ysgafell", "r-j-derfel", "hugh-owen", "henry-richard", "lady-llanover"],
  events=["The Treachery of the Blue Books", "Newport and Rebecca", "A university for Wales"],
  links=[("story-welsh-not.html", "The Welsh Not: how they tried to wipe out our language, and how Wales fought back", "Y Welsh Not: sut y ceisiwyd difa ein hiaith, a sut yr ymladdodd Cymru’n ôl"),
         ("event-the-treachery-of-the-blue-books.html", "The Treachery of the Blue Books, on the timeline", "Brad y Llyfrau Gleision, ar y llinell amser"),
         ("story-rebecca-riots.html", "Rebecca’s Roads: Land, Tolls and Rural Revolt", "Ffyrdd Beca: Tir, Tollau a Gwrthryfel Cefn Gwlad"),
         ("battle-the-newport-rising.html", "The Newport Rising, 1839", "Gwrthryfel Casnewydd, 1839"),
         ("story-rebecca-riots.html", "Rebecca’s Roads: the Rebecca Riots", "Ffyrdd Beca: Helyntion Beca"),
         ("event-a-university-for-wales.html", "A university for Wales: Aberystwyth, 1872", "Prifysgol i Gymru: Aberystwyth, 1872"),
         ("person-ieuan-gwynedd.html", "Ieuan Gwynedd", "Ieuan Gwynedd"),
         ("person-jane-williams-ysgafell.html", "Jane Williams (Ysgafell)", "Jane Williams (Ysgafell)"),
         ("person-r-j-derfel.html", "R. J. Derfel", "R. J. Derfel"),
         ("person-hugh-owen.html", "Sir Hugh Owen", "Syr Hugh Owen"),
         ("story-language.html", "How the Welsh language survived", "Sut y goroesodd y Gymraeg")],
  en="The Blue Books of 1847: Brad y Llyfrau Gleision",
  cy="Llyfrau Gleision 1847: Brad y Llyfrau Gleision",
  sumEn="In 1847 three English barristers who spoke no Welsh judged the schools, the chapels, the language and the women of Wales, and the government printed their verdict in three blue volumes. How Ieuan Gwynedd, Jane Williams, Thomas Phillips and R. J. Derfel answered them, how the name Brad y Llyfrau Gleision was born, and how Wales proved them wrong with Y Gymraes, the British schools of Hugh Owen and the university at Aberystwyth.",
  sumCy="Yn 1847 barnodd tri bargyfreithiwr o Saeson heb air o Gymraeg ysgolion, capeli, iaith a merched Cymru, ac argraffodd y llywodraeth eu dedfryd mewn tair cyfrol las. Sut yr atebodd Ieuan Gwynedd, Jane Williams, Thomas Phillips ac R. J. Derfel hwy, sut y ganed yr enw Brad y Llyfrau Gleision, a sut y profodd Cymru eu bod yn anghywir gyda’r Gymraes, ysgolion Brutanaidd Hugh Owen a’r brifysgol yn Aberystwyth.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "blue-books": dict(dwb=["hugh-owen", "henry-richard", "ieuan-gwynedd", "jane-williams-ysgafell", "r-j-derfel"], items=[
   (_O, "Commissioners of Inquiry into the State of Education in Wales", "Reports of the Commissioners of Inquiry into the State of Education in Wales", "3 parts, London, 1847",
    "The Blue Books themselves, by Lingen, Symons and Johnson.", "Y Llyfrau Gleision eu hunain, gan Lingen, Symons a Johnson.",
    "https://archive.org/details/reportsofcommiss00greaiala"),
   (_O, "Jane Williams (Ysgafell)", "Artegall; or, Remarks on the Reports of the Commissioners of Inquiry into the State of Education in Wales", "Llandovery and London, 1848",
    "Her reply to the commissioners, standing up for the women of Wales.", "Ei hateb i’r comisiynwyr, yn sefyll dros ferched Cymru."),
   (_O, "Evan Jones (Ieuan Gwynedd)", "Facts, Figures, and Statements in Illustration of the Dissent and Morality of Wales", "1849",
    "The answer of the chapels, built on facts.", "Ateb y capeli, wedi’i seilio ar ffeithiau."),
   (_O, "Thomas Phillips", "Wales: the Language, Social Condition, Moral Character, and Religious Opinions of the People, considered in their relation to Education", "London, 1849",
    "The former mayor of Newport tests the reports against the facts.", "Cyn-faer Casnewydd yn profi’r adroddiadau yn erbyn y ffeithiau."),
   (_O, "R. J. Derfel", "Brad y Llyfrau Gleision", "1854", "The play in verse that named the reports.", "Y ddrama fydryddol a enwodd yr adroddiadau."),
   (_B, "Prys Morgan (ed.)", "Brad y Llyfrau Gleision: Ysgrifau ar Hanes Cymru", "Gwasg Gomer, 1991",
    "Essays in Welsh on the Blue Books and the stir they caused.", "Ysgrifau ar y Llyfrau Gleision a’r cynnwrf a achoswyd ganddynt."),
   (_B, "Gwyneth Tyson Roberts", "The Language of the Blue Books: The Perfect Instrument of Empire", "University of Wales Press, 1998",
    "The words the commissioners used, and the witnesses they believed.", "Y geiriau a ddefnyddiodd y comisiynwyr, a’r tystion a gredent."),
   JOHN_DAVIES,
   (_W, "National Library of Wales", "The Blue Books of 1847", "library.wales",
    "The library’s own account of the reports, with pages from them.", "Hanes y llyfrgell ei hun am yr adroddiadau, gyda thudalennau ohonynt.",
    "https://www.library.wales/discover/digital-gallery/printed-material/the-blue-books-of-1847/"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en", url_cy=None):
    d = dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)
    if url_cy:
        d["url_cy"] = url_cy
        del d["lang"]
    return key, d


_DWB = ("Dictionary of Welsh Biography", "Y Bywgraffiadur")
_NLWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")
_HAN = ("Hansard", "Hansard")
CITES = dict([
    _src("bb-nlw-dates", "National Library of Wales", "Llyfrgell Genedlaethol Cymru", "The Blue Books of 1847 (Social unrest in Wales)",
         "National Library of Wales, digital gallery", "Llyfrgell Genedlaethol Cymru, oriel ddigidol",
         "Lingen took Carmarthen, Glamorgan and Pembroke; the work was completed by 3 April 1847, and on 1 July 1847 Lingen presented the report to the government in three large volumes; the commissioners spoke no Welsh and were not educationalists.",
         "Cymerodd Lingen Gaerfyrddin, Morgannwg a Phenfro; gorffennwyd y gwaith erbyn 3 Ebrill 1847, ac ar 1 Gorffennaf 1847 cyflwynodd Lingen yr adroddiad i’r llywodraeth mewn tair cyfrol fawr; nid oedd gan y comisiynwyr Gymraeg ac nid addysgwyr mohonynt.",
         url="https://www.library.wales/discover/digital-gallery/printed-material/the-blue-books-of-1847/"),
    _src("bb-dwb-jane", *_DWB, "WILLIAMS, JANE (Ysgafell; 1806 - 1885), author", *_NLWB,
         "Born 1 February 1806 in Riley Street, Chelsea, daughter of David and Eleanor Williams; her father’s family descended from Henry Williams of Ysgafell, near Newtown; because of weak health she spent the first half of her life at Neuadd Felen near Talgarth, where she learnt Welsh; her works include Artegall (1848), the Literary Remains of Carnhuanawc (1854–5) and A History of Wales derived from Authentic Sources (1869).",
         "Ganed 1 Chwefror 1806 yn Riley Street, Chelsea, yn ferch i David ac Eleanor Williams; hanai teulu ei thad o Henry Williams o Ysgafell, ger y Drenewydd; oherwydd gwendid ei hiechyd treuliodd hanner cyntaf ei hoes yn Neuadd Felen ger Talgarth, lle dysgodd Gymraeg; ymhlith ei gweithiau mae Artegall (1848), Literary Remains Carnhuanawc (1854–5) ac A History of Wales derived from Authentic Sources (1869).",
         url="https://biography.wales/article/s-WILL-JAN-1806", url_cy="https://bywgraffiadur.cymru/article/c-WILL-JAN-1806"),
    _src("bb-jackson-jane", "Jackson Bibliography", "Jackson Bibliography", "Williams, Jane (1806–1885)", "Jackson Bibliography of Romantic Era Writing, University of Toronto Libraries", "Jackson Bibliography of Romantic Era Writing, Llyfrgelloedd Prifysgol Toronto",
         "Artegall; or Remarks on the Reports of the Commissioners of Inquiry into the State of Education in Wales (1848), a reply to the commissioners which champions the women of Wales.",
         "Artegall; or Remarks on the Reports of the Commissioners of Inquiry into the State of Education in Wales (1848), ateb i’r comisiynwyr sy’n sefyll dros ferched Cymru.",
         url="https://jacksonbibliography.library.utoronto.ca/author/details/williams-jane/15451"),
    _src("bb-dnb-ieuan", "Dictionary of National Biography", "Dictionary of National Biography", "Jones, Evan (1820–1852)", "D. Ll. T., Dictionary of National Biography, 1885–1900 (on Wikisource)", "D. Ll. T., Dictionary of National Biography, 1885–1900 (ar Wikisource)",
         "Born near Dolgellau; in 1850 he founded Y Gymraes, a monthly for women, under the patronage of Lady Llanover; he died on 23 February 1852 and was buried at Groeswen, where a monument was raised over his grave by penny subscriptions, largely given by the women of Wales.",
         "Ganed ger Dolgellau; yn 1850 sefydlodd Y Gymraes, cylchgrawn misol i ferched, dan nawdd Arglwyddes Llanofer; bu farw ar 23 Chwefror 1852 a’i gladdu yn y Groes-wen, lle codwyd cofeb uwch ei fedd drwy danysgrifiadau ceiniog, a roddwyd gan ferched Cymru gan mwyaf.",
         url="https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Jones,_Evan"),
    _src("bb-dwb-phillips", *_DWB, "PHILLIPS, Sir THOMAS (1801 - 1867), lawyer", *_NLWB,
         "Mayor of Newport in 1838–9, at the time of the Chartist rising; his masterly book, Wales, the Language, Social Condition, Moral Character, and Religious Opinions of the People considered in their relation to Education (1849), remains his chief claim to fame; he travelled through Wales to test the reports of the commissioners of 1847.",
         "Maer Casnewydd yn 1838–9, adeg gwrthryfel y Siartwyr; ei lyfr meistrolgar, Wales, the Language, Social Condition, Moral Character, and Religious Opinions of the People considered in their relation to Education (1849), yw ei brif hawl i enwogrwydd; teithiodd drwy Gymru i brofi adroddiadau comisiynwyr 1847.",
         url="https://biography.wales/article/s-PHIL-THO-1801", url_cy="https://bywgraffiadur.cymru/article/c-PHIL-THO-1801"),
    _src("bb-nlw-derfel", "National Library of Wales", "Llyfrgell Genedlaethol Cymru", "Brad y Llyfrau Gleision (R. J. Derfel, 1854)", "National Library of Wales, digital exhibitions: plays and interludes", "Llyfrgell Genedlaethol Cymru, arddangosfeydd digidol: dramâu ac anterliwtiau",
         "Derfel’s play, a direct reaction to the 1847 reports; in it he shows Wales as an extremely godly country, which makes it an intolerable destination for the demons.",
         "Drama Derfel, adwaith uniongyrchol i adroddiadau 1847; ynddi dengys Gymru’n wlad dduwiol dros ben, sy’n ei gwneud yn lle annioddefol i’r cythreuliaid.",
         url="https://www.library.wales/discover-learn/digital-exhibitions/books/plays-and-interludes/brad-y-llyfrau-gleision"),
    _src("bb-hb-46", "History of the Britons", "Historia Brittonum", "Nennius: Historia Brittonum, chapter 46 (Internet Medieval Sourcebook)", "Translated by J. A. Giles; ed. Paul Halsall, Fordham University", "Cyfieithiad J. A. Giles; gol. Paul Halsall, Prifysgol Fordham",
         "Hengist, under pretence of ratifying a treaty, invited the king, the nobles and the military officers, about three hundred, to a feast; when they were drunk he cried ‘Nimed eure saxes!’, and his men drew their knives and slew the three hundred nobles of Vortigern.",
         "Gwahoddodd Hengist, dan esgus cadarnhau cytundeb, y brenin, y pendefigion a’r swyddogion milwrol, tua thri chant, i wledd; pan oeddent yn feddw gwaeddodd ‘Nimed eure saxes!’, a thynnodd ei wŷr eu cyllyll a lladd tri chant o bendefigion Gwrtheyrn.",
         url="https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"),
    _src("bb-dwb-owen", *_DWB, "OWEN, Sir HUGH (1804 - 1881), educationist", *_NLWB,
         "Born 14 January 1804 at y Foel, Llangeinwen, Anglesey; a civil servant in London; on 26 August 1843 he addressed a Letter to the Welsh People on day schools, and that November secured an agent of the British and Foreign School Society for North Wales; he gave himself to a university for Wales and to intermediate education, which came with the Act of 1889; knighted in August 1881, he died at Mentone on 20 November 1881.",
         "Ganed 14 Ionawr 1804 yn y Foel, Llangeinwen, Môn; gwas sifil yn Llundain; ar 26 Awst 1843 cyfeiriodd Lythyr at y Cymry ar ysgolion dyddiol, a’r mis Tachwedd hwnnw sicrhaodd asiant i’r British and Foreign School Society yng Ngogledd Cymru; rhoes ei hun i brifysgol i Gymru ac i addysg ganolradd, a ddaeth gyda Deddf 1889; urddwyd ef yn farchog yn Awst 1881, a bu farw ym Mentone ar 20 Tachwedd 1881.",
         url="https://biography.wales/article/s-OWEN-HUG-1804", url_cy="https://bywgraffiadur.cymru/article/c-OWEN-HUG-1804"),
    _src("bb-aber", "Aberystwyth University", "Prifysgol Aberystwyth", "History of Aberystwyth University; How the first university in Wales was born", "Aberystwyth University", "Prifysgol Aberystwyth",
         "The University College of Wales opened on 16 October 1872 in the old Castle Hotel on the seafront, bought unfinished by the university committee, with Thomas Charles Edwards as principal, three teaching staff and 26 students; much of the money came from the gifts of ordinary people across Wales.",
         "Agorodd Coleg Prifysgol Cymru ar 16 Hydref 1872 yn hen westy’r Castle ar lan y môr, a brynwyd yn anorffenedig gan bwyllgor y brifysgol, gyda Thomas Charles Edwards yn brifathro, tri aelod o staff dysgu a 26 o fyfyrwyr; daeth llawer o’r arian o roddion pobl gyffredin ledled Cymru.",
         url="https://www.aber.ac.uk/en/about-us/history/history/"),
    _src("bb-aberdare", *_HAN, "Education (Wales): report of the departmental committee", "House of Commons debates, 7 March 1881, vol. 259 c. 422", "Dadleuon Tŷ’r Cyffredin, 7 Mawrth 1881, cyf. 259 c. 422",
         "The report of the committee under Lord Aberdare on intermediate and higher education in Wales (1881), which led to the Welsh Intermediate Education Act of 1889.",
         "Adroddiad y pwyllgor dan yr Arglwydd Aberdâr ar addysg ganolradd ac uwch yng Nghymru (1881), a arweiniodd at Ddeddf Addysg Ganolraddol Cymru 1889.",
         url="https://api.parliament.uk/historic-hansard/commons/1881/mar/07/education-wales-report-of-the"),
    _src("bb-act1889", "Welsh Intermediate Education Act 1889", "Deddf Addysg Ganolraddol Cymru 1889", "Welsh Intermediate Education Act 1889 (52 & 53 Vict. c. 40)", "Derek Gillard, Education in the UK (education-uk.org)", "Derek Gillard, Education in the UK (education-uk.org)",
         "Royal assent 12 August 1889: ‘An Act to make further provision for the intermediate and technical education of the inhabitants of Wales and the county of Monmouth’, with a joint education committee for each county and county borough.",
         "Cydsyniad brenhinol 12 Awst 1889: Deddf i wneud darpariaeth bellach ar gyfer addysg ganolradd a thechnegol trigolion Cymru a sir Fynwy, gyda chyd-bwyllgor addysg i bob sir a bwrdeistref sirol.",
         url="https://www.education-uk.org/documents/acts/1889-welsh-intermediate-education-act.html"),
    _src("bb-hansard-1889", *_HAN, "Education in Wales", "House of Commons debates, 15 July 1889, vol. 338 cc. 402–3", "Dadleuon Tŷ’r Cyffredin, 15 Gorffennaf 1889, cyf. 338 cc. 402–3",
         "The Code of 1888 allowed school managers to submit progressive schemes of lessons adapted to Welsh schools, and Welsh was already recognised as a specific subject.",
         "Caniatâi Cod 1888 i reolwyr ysgolion gyflwyno cynlluniau gwersi graddol wedi’u haddasu i ysgolion Cymru, ac roedd y Gymraeg eisoes yn cael ei chydnabod yn bwnc penodol.",
         url="https://api.parliament.uk/historic-hansard/commons/1889/jul/15/education-in-wales"),
    _src("bb-hansard-1894", *_HAN, "Questions and observations (Welsh in the Code)", "House of Lords debates, 9 February 1894, vol. 21 cc. 208–10", "Dadleuon Tŷ’r Arglwyddi, 9 Chwefror 1894, cyf. 21 cc. 208–10",
         "In the Code of 1891–2 the teaching of Welsh was made a special subject, and in the Code of 1892–3 the government made it a ‘class’ subject.",
         "Yng Nghod 1891–2 gwnaed dysgu’r Gymraeg yn bwnc arbennig, ac yng Nghod 1892–3 gwnaeth y llywodraeth hi’n bwnc ‘dosbarth’.",
         url="https://api.parliament.uk/historic-hansard/lords/1894/feb/09/questions-observations-2"),
    _src("bb-uwp-tyson", "University of Wales Press", "Gwasg Prifysgol Cymru", "The Language of the Blue Books: The Perfect Instrument of Empire", "Gwyneth Tyson Roberts, University of Wales Press, 1998", "Gwyneth Tyson Roberts, Gwasg Prifysgol Cymru, 1998",
         "A study of the language of the 1847 reports, of how the commissioners chose and used their witnesses, and of how the reports were answered in Wales.",
         "Astudiaeth o iaith adroddiadau 1847, o sut y dewisodd ac y defnyddiodd y comisiynwyr eu tystion, ac o sut yr atebwyd yr adroddiadau yng Nghymru.",
         url="https://www.uwp.co.uk/"),
])
