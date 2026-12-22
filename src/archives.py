"""Archives and Sources, Archifau a Ffynonellau: the hub of the places that keep the sources of Welsh history
(Ifan, 3 December 2026: he pasted an outside draft, "Welsh Historical Resources & Archives Directory", with a checklist).
Hub rule: the cards at the top, with chips to narrow them ("All" first, then Manuscripts, Records, Museums, Abroad), and
a flowing story below. The page is archives.html (/en/archives, /cy/archives), in the Menu under Books and Sources and in
the footer. Its "methodological caveat" table was dropped. Facts checked against the archives' own pages on 3 December
2026; what was corrected in the draft is in SKILLS.md ("Archives hub").

A card: (id, kinds, picture page, name EN, name CY, where EN, where CY, held EN, held CY, [(outside url, EN, CY)],
         [our pages]). Our pages are the build's old names (event-..., place-...), checked to exist when it was written.
"""
from person_long_common import src

g = {}
CITES = {}


def setup(glob):
    g.update(glob)


KINDS = [("mss", "Manuscripts", "Llawysgrifau"), ("rec", "Records", "Cofnodion"), ("mus", "Museums and Sites", "Amgueddfeydd a Safleoedd"),
         ("abr", "Outside Wales", "Y Tu Allan i Gymru")]   # Kew, the Bodleian, the British Library and Paris (review list 8, no. 178)

CARDS = [
    ("nlw", "mss rec", "place-library.html", "The National Library of Wales", "Llyfrgell Genedlaethol Cymru",
     "Aberystwyth", "Aberystwyth",
     "The greatest gathering of Welsh manuscripts in the world: the Hengwrt and Peniarth books, among them the Black Book of "
     "Carmarthen (Peniarth MS 1), the Book of Taliesin (Peniarth MS 2), the White Book of Rhydderch (Peniarth MSS 4–5), the Chronicle "
     "of the Princes (Peniarth MS 20) and the Latin laws of Hywel (Peniarth MS 28); William Morgan’s Bible of 1588; most of the records "
     "of the Court of Great Sessions (1542–1830); and Welsh Newspapers Online, free to search.",
     "Y casgliad mwyaf o lawysgrifau Cymraeg yn y byd: llyfrau Hengwrt a Pheniarth, yn eu plith Llyfr Du Caerfyrddin (Peniarth 1), "
     "Llyfr Taliesin (Peniarth 2), Llyfr Gwyn Rhydderch (Peniarth 4–5), Brut y Tywysogion (Peniarth 20) a chyfreithiau Lladin Hywel "
     "(Peniarth 28); Beibl William Morgan 1588; y rhan fwyaf o gofnodion Llys y Sesiwn Fawr (1542–1830); a Papurau Newydd Cymru Arlein, "
     "am ddim i chwilio ynddynt.",
     [("https://www.library.wales/", "The National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
      ("https://newspapers.library.wales/", "Welsh Newspapers Online", "Papurau Newydd Cymru Arlein")],
     ["place-library.html", "book-peniarth.html", "event-the-black-book-of-carmarthen.html", "event-the-book-of-taliesin.html",
      "event-the-white-book-of-rhydderch.html", "book-peniarth-28.html", "event-the-welsh-bible.html"]),
    ("aneirin", "mss", "event-the-book-of-aneirin.html", "Cardiff’s Book of Aneirin", "Llyfr Aneirin Caerdydd",
     "Owned by Cardiff, kept at Aberystwyth", "Eiddo Caerdydd, yn Aberystwyth",
     "Llyfr Aneirin, the oldest copy of Y Gododdin, written about 1250–1300. Cardiff Free Library bought it in 1896; the city still "
     "owns it, and since 2011 it has been kept on long deposit at the National Library, where every page can be seen online.",
     "Llyfr Aneirin, y copi hynaf o’r Gododdin, a ysgrifennwyd tua 1250–1300. Prynodd Llyfrgell Rydd Caerdydd ef yn 1896; mae’n dal "
     "yn eiddo i’r ddinas, ac er 2011 fe’i cedwir ar adnau hir yn y Llyfrgell Genedlaethol, lle gellir gweld pob tudalen ar-lein.",
     [("https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/book-of-aneirin", "The Book of Aneirin online", "Llyfr Aneirin ar-lein")],
     ["event-the-book-of-aneirin.html"]),
    ("bodleian", "mss abr", "event-the-red-book-of-hergest.html", "The Bodleian Library and Jesus College", "Llyfrgell Bodley a Choleg Iesu",
     "Oxford", "Rhydychen",
     "Llyfr Coch Hergest, the Red Book of Hergest (Jesus College MS 111), the largest of the old Welsh books, written about 1382 to "
     "1410: the Mabinogion, the poets of the princes, the chronicles and the Brut, every page free to read on Digital Bodleian.",
     "Llyfr Coch Hergest (Coleg Iesu MS 111), y mwyaf o’r hen lyfrau Cymraeg, a ysgrifennwyd tua 1382 i 1410: y Mabinogion, beirdd y "
     "tywysogion, y croniclau a’r Brut, pob tudalen am ddim i’w darllen ar Digital Bodleian.",
     [("https://digital.bodleian.ox.ac.uk/partners/jesus/", "Jesus College books on Digital Bodleian", "Llyfrau Coleg Iesu ar Digital Bodleian")],
     ["event-the-red-book-of-hergest.html", "mabinogion.html"]),
    ("bl", "mss abr", "person-john-dee.html", "The British Library", "Y Llyfrgell Brydeinig",
     "London", "Llundain",
     "Copies of the Welsh laws and chronicles among the great Cotton and Harley collections, and the Tudor writings of Dr John Dee, "
     "the Welshman who was an early champion of a “British Empire”.",
     "Copïau o gyfreithiau a chroniclau Cymru yng nghasgliadau mawr Cotton a Harley, ac ysgrifau Tuduraidd Dr John Dee, y Cymro a "
     "fu’n un o hyrwyddwyr cynnar “Ymerodraeth Brydeinig”.",
     [("https://www.bl.uk/", "The British Library", "Y Llyfrgell Brydeinig")],
     ["laws.html", "event-the-laws-of-hywel-dda.html", "person-john-dee.html", "manuscripts.html"]),
    ("paris", "mss abr", "event-the-pennal-letter.html", "The Archives nationales of France", "Archifau Cenedlaethol Ffrainc",
     "Paris", "Paris",
     "The Pennal Letter, written by Owain Glyndŵr, Prince of Wales, to King Charles VI of France on 31 March 1406, with his plan for "
     "a Welsh Church and two universities. It came home to Wales once, for the year 2000.",
     "Llythyr Pennal, a ysgrifennodd Owain Glyndŵr, Tywysog Cymru, at Frenin Siarl VI o Ffrainc ar 31 Mawrth 1406, gyda’i gynllun am "
     "Eglwys Gymreig a dwy brifysgol. Daeth adref i Gymru unwaith, ar gyfer y flwyddyn 2000.",
     [("https://www.archives-nationales.culture.gouv.fr/", "The Archives nationales", "Yr Archives nationales")],
     ["event-the-pennal-letter.html", "story-pennal-letter.html", "story-glyndwr.html"]),
    ("tna", "rec abr", "story-llywelyn-and-the-conquest.html", "The National Archives", "Yr Archifau Gwladol",
     "Kew, London", "Kew, Llundain",
     "The records of the English Crown: the copies of the treaties made with the princes, such as Montgomery (1267) and Aberconwy "
     "(1277), the castle-building accounts of Edward I, and the Home Office papers on the Newport Rising and the Rebecca Riots.",
     "Cofnodion Coron Lloegr: copïau o’r cytundebau a wnaed â’r tywysogion, megis Trefaldwyn (1267) ac Aberconwy (1277), cyfrifon "
     "codi cestyll Edward I, a phapurau’r Swyddfa Gartref am Wrthryfel Casnewydd a Helyntion Beca.",
     [("https://discovery.nationalarchives.gov.uk/", "Search The National Archives", "Chwilio’r Archifau Gwladol")],
     ["event-treaty-of-montgomery.html", "event-treaty-of-aberconwy.html", "story-llywelyn-and-the-conquest.html",
      "battle-the-newport-rising.html", "battle-the-rebecca-riots.html"]),
    ("archwales", "rec", "event-the-welsh-not.html", "Archives Wales", "Archifau Cymru",
     "Every county of Wales", "Pob sir yng Nghymru",
     "One search across the county and university record offices of Wales, from Gwynedd and Glamorgan to Gwent and West Glamorgan: "
     "parish and chapel registers, school logbooks, estate deeds, Quarter Sessions and the papers of the works and the mines.",
     "Un chwiliad ar draws archifdai sirol a phrifysgol Cymru, o Wynedd a Morgannwg i Went a Gorllewin Morgannwg: cofrestrau plwyf a "
     "chapel, llyfrau log ysgolion, gweithredoedd stadau, y Sesiwn Chwarter a phapurau’r gweithfeydd a’r pyllau.",
     [("https://archives.wales/", "Archives Wales", "Archifau Cymru")],
     ["family-history.html", "event-the-welsh-not.html", "story-welsh-not.html"]),
    ("acts", "rec", "event-the-laws-in-wales-acts.html", "Acts and Debates of Parliament", "Deddfau a Dadleuon y Senedd",
     "legislation.gov.uk and Historic Hansard", "legislation.gov.uk a Historic Hansard",
     "The words of the Acts that shaped Wales, from the Laws in Wales Acts of 1535 and 1542 to the Liverpool Corporation Act of 1957 "
     "that drowned Capel Celyn and the Welsh Language Act of 1993, and every word spoken on them in Parliament from 1803 to 2005.",
     "Geiriau’r Deddfau a luniodd Gymru, o Ddeddfau Cyfreithiau yng Nghymru 1535 a 1542 i Ddeddf Corfforaeth Lerpwl 1957 a foddodd "
     "Gapel Celyn a Deddf yr Iaith Gymraeg 1993, a phob gair a lefarwyd amdanynt yn y Senedd o 1803 hyd 2005.",
     [("https://www.legislation.gov.uk/", "legislation.gov.uk", "legislation.gov.uk"),
      ("https://api.parliament.uk/historic-hansard/index.html", "Historic Hansard", "Historic Hansard")],
     ["event-the-laws-in-wales-acts.html", "event-the-tryweryn-act.html", "story-tryweryn.html", "story-blue-books.html"]),
    ("cyfraith", "rec", "book-peniarth-28.html", "The Cyfraith Hywel Website", "Gwefan Cyfraith Hywel",
     "Online", "Ar-lein",
     "A scholars’ guide to the law of Hywel Dda: every manuscript of the Welsh laws with its contents, a full list of writings on "
     "the laws, and the texts of the Ancient Laws first printed in 1841.",
     "Canllaw ysgolheigion i gyfraith Hywel Dda: pob llawysgrif o gyfreithiau Cymru a’i chynnwys, rhestr lawn o’r hyn a "
     "ysgrifennwyd am y cyfreithiau, a thestunau’r Ancient Laws a argraffwyd gyntaf yn 1841.",
     [("https://www.cyfraith-hywel.org.uk/", "Cyfraith Hywel", "Cyfraith Hywel")],
     ["laws.html", "event-the-laws-of-hywel-dda.html", "book-peniarth-28.html"]),
    ("museum", "mus", "place-stfagans.html", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
     "Seven national museums", "Saith amgueddfa genedlaethol",
     "St Fagans with its old buildings raised again, the National Roman Legion Museum at Caerleon, Big Pit, the National Slate Museum "
     "and three more, all free, with a Welsh Not of 1852 from Pontgarreg School, Llangrannog, and the carved stones of the Romans and the saints.",
     "Sain Ffagan a’i hen adeiladau wedi’u hailgodi, Amgueddfa Lleng Rufeinig Cymru yng Nghaerllion, y Pwll Mawr, Amgueddfa Lechi "
     "Cymru a thair arall, i gyd am ddim, gyda Welsh Not o 1852 o Ysgol Pontgarreg, Llangrannog, a meini cerfiedig y Rhufeiniaid a’r saint.",
     [("https://museum.wales/", "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru")],
     ["museums.html", "place-stfagans.html", "place-roman-legion-museum.html", "place-bigpit.html", "place-slate-museum.html"]),
    ("cadw", "mus", "place-caerwent.html", "Cadw", "Cadw",
     "132 places in its care", "132 o leoedd yn ei ofal",
     "The Welsh Government’s heritage service, caring for 132 monuments open to all: the castles of the princes and of Edward I, the "
     "Roman town of Caerwent (Venta Silurum), the abbeys of Strata Florida and Tintern, and many more.",
     "Gwasanaeth treftadaeth Llywodraeth Cymru, yn gofalu am 132 o henebion sy’n agored i bawb: cestyll y tywysogion ac Edward I, tref "
     "Rufeinig Caer-went (Venta Silurum), abatai Ystrad Fflur a Thyndyrn, a llawer mwy.",
     [("https://cadw.gov.wales/", "Cadw", "Cadw")],
     ["castles.html", "place-caerwent.html", "place-strataflorida.html", "era-roman.html"]),
    ("coflein", "mus rec", "place-strataflorida.html", "Coflein and the Royal Commission", "Coflein a’r Comisiwn Brenhinol",
     "Aberystwyth and online", "Aberystwyth ac ar-lein",
     "The National Monuments Record of Wales, kept by the Royal Commission on the Ancient and Historical Monuments of Wales: "
     "surveys, plans and air photographs of hillforts, castles, chapels and mines, searchable on the Coflein map.",
     "Cofnod Henebion Cenedlaethol Cymru, a gedwir gan Gomisiwn Brenhinol Henebion Cymru: arolygon, cynlluniau a lluniau o’r awyr o "
     "fryngaerau, cestyll, capeli a phyllau, i’w chwilio ar fap Coflein.",
     [("https://coflein.gov.uk/", "Coflein", "Coflein"), ("https://rcahmw.gov.uk/", "The Royal Commission", "Y Comisiwn Brenhinol")],
     ["sites.html", "maps.html", "place-strataflorida.html"]),
    ("pennsylvania", "abr rec", "event-the-welsh-tract.html", "The Quaker Libraries of Pennsylvania", "Llyfrgelloedd y Crynwyr ym Mhensylfania",
     "Haverford and Swarthmore colleges", "Colegau Haverford a Swarthmore",
     "The minute books of the Quaker meetings of the Welsh Tract west of Philadelphia, Haverford, Merion and Radnor, kept between "
     "Haverford College and the Friends Historical Library of Swarthmore College, with the papers of the Welsh Society of Philadelphia.",
     "Llyfrau cofnodion cyfarfodydd y Crynwyr yn y Rhandir Cymreig i’r gorllewin o Philadelphia, Haverford, Merion a Radnor, a gedwir "
     "rhwng Coleg Haverford a Llyfrgell Hanes y Cyfeillion yng Ngholeg Swarthmore, gyda phapurau Cymdeithas Gymreig Philadelphia.",
     [("https://www.swarthmore.edu/friends-historical-library/quaker-meetings-meeting-records", "Quaker meeting records", "Cofnodion cyfarfodydd y Crynwyr")],
     ["event-the-welsh-tract.html", "welsh-overseas.html"]),
    ("patagonia", "abr rec", "event-y-wladfa.html", "Y Wladfa: the Records of Patagonia", "Y Wladfa: Cofnodion Patagonia",
     "Chubut, Argentina, and Aberystwyth", "Chubut, yr Ariannin, ac Aberystwyth",
     "Y Drafod, the Welsh newspaper of the colony, begun by Lewis Jones in 1891 and still printed, with its early years on Welsh "
     "Newspapers Online; and the Regional Historical Museum at Gaiman, in the old railway station of the valley since 1961.",
     "Y Drafod, papur newydd Cymraeg y Wladfa, a ddechreuwyd gan Lewis Jones yn 1891 ac sy’n dal i gael ei argraffu, gyda’i flynyddoedd "
     "cynnar ar Bapurau Newydd Cymru Arlein; ac Amgueddfa Hanes y Rhanbarth yn y Gaiman, yn hen orsaf reilffordd y dyffryn er 1961.",
     [("https://newspapers.library.wales/browse/4021860", "Y Drafod on Welsh Newspapers Online", "Y Drafod ar Bapurau Newydd Cymru Arlein")],
     ["event-y-wladfa.html", "welsh-overseas.html"]),
]


# ---------- the new sources (each opened and read, 3 December 2026) ----------
CITES["ar-cadw-132"] = src("Cadw", "Cadw", "Who we are", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Cadw’s Properties in Care team maintains, conserves and manages Cadw’s 132 properties in care.",
    "Mae tîm Eiddo yn ein Gofal Cadw yn cynnal, yn gwarchod ac yn rheoli 132 eiddo yng ngofal Cadw.",
    url="https://cadw.gov.wales/about/what-we-do/who-we-are", lang=None)
CITES["ar-nlw-aneirin"] = src("NLW", "LlGC", "The Book of Aneirin (Cardiff MS 2.81)", "National Library of Wales, Digital Gallery",
    "Llyfrgell Genedlaethol Cymru, yr Oriel Ddigidol",
    "Bought by Cardiff Free Library in 1896; owned by Cardiff Council and, since 2011, deposited at the National Library of Wales, "
    "where it is shown in full online.",
    "Prynwyd gan Lyfrgell Rydd Caerdydd yn 1896; yn eiddo i Gyngor Caerdydd ac, er 2011, ar adnau yn Llyfrgell Genedlaethol Cymru, "
    "lle y’i dangosir yn llawn ar-lein.",
    url="https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/book-of-aneirin", lang=None)
CITES["ar-nlw-pennal"] = src("NLW", "LlGC", "The Pennal Letter", "National Library of Wales, Digital Gallery", "Llyfrgell Genedlaethol Cymru, yr Oriel Ddigidol",
    "The original is in the Archives nationales, Paris; it was last seen in Wales at the Library’s Owain Glyndŵr exhibition in 2000; "
    "in 2009 the Library made facsimiles, with the seal recreated from moulds of the original, and six went to places in Wales.",
    "Mae’r gwreiddiol yn yr Archives nationales, Paris; fe’i gwelwyd ddiwethaf yng Nghymru yn arddangosfa Owain Glyndŵr y Llyfrgell yn "
    "2000; yn 2009 gwnaeth y Llyfrgell gopïau, gyda’r sêl wedi’i hail-greu o fowldiau o’r gwreiddiol, ac aeth chwech i leoedd yng Nghymru.",
    url="https://www.library.wales/discover/digital-gallery/manuscripts/the-middle-ages/pennal-letter", lang=None)
CITES["ar-nlw-sessions"] = src("NLW", "LlGC", "Court of Great Sessions in Wales (fonds GB 0210 CGREATS)", "National Library of Wales archives catalogue",
    "Catalog archifau Llyfrgell Genedlaethol Cymru",
    "The records of the Court of Great Sessions, set up under the Act of 1542 and abolished in 1830, about 80 cubic metres of them, "
    "at the National Library: civil, criminal and equity records.",
    "Cofnodion Llys y Sesiwn Fawr, a sefydlwyd dan Ddeddf 1542 ac a ddiddymwyd yn 1830, tua 80 metr ciwbig ohonynt, yn y Llyfrgell "
    "Genedlaethol: cofnodion sifil, troseddol ac ecwiti.",
    url="https://archives.library.wales/index.php/court-of-great-sessions-in-wales", lang=None)
CITES["ar-bod-jesus"] = src("Digital Bodleian", "Digital Bodleian", "Jesus College on Digital Bodleian", "Bodleian Libraries, University of Oxford",
    "Llyfrgelloedd Bodley, Prifysgol Rhydychen",
    "The Jesus College manuscripts made free to view online, among them the Red Book of Hergest (MS 111), a vast anthology of Middle "
    "Welsh literature with the Mabinogion and the history of the Kings of Britain.",
    "Llawysgrifau Coleg Iesu ar gael am ddim ar-lein, yn eu plith Llyfr Coch Hergest (MS 111), blodeugerdd enfawr o lenyddiaeth "
    "Cymraeg Canol gyda’r Mabinogion a hanes Brenhinoedd Prydain.",
    url="https://digital.bodleian.ox.ac.uk/partners/jesus/")
CITES["ar-bod-red"] = src("Bodleian catalogue", "Catalog Bodley", "Jesus College MS. 111 (the Red Book of Hergest)",
    "A catalogue of Western manuscripts at the Bodleian Libraries and selected Oxford colleges", "Catalog llawysgrifau’r Gorllewin yn Llyfrgelloedd Bodley",
    "The catalogue record of the Red Book: a Middle Welsh parchment book, with a link to the full colour facsimile on Digital Bodleian.",
    "Cofnod catalog y Llyfr Coch: llyfr memrwn Cymraeg Canol, gyda dolen i’r copi lliw llawn ar Digital Bodleian.",
    url="https://medieval.bodleian.ox.ac.uk/catalog/manuscript_10635")
CITES["ar-mw-welshnot"] = src("Amgueddfa Cymru", "Amgueddfa Cymru", "Welsh not (item 25.288)", "Amgueddfa Cymru – Museum Wales, Collections Online",
    "Amgueddfa Cymru, Casgliadau Ar-lein",
    "A Welsh Not of 1852, used at Pontgarreg School, Llangrannog; given to the museum in 1925 and shown at St Fagans.",
    "Welsh Not o 1852 a ddefnyddiwyd yn Ysgol Pontgarreg, Llangrannog; fe’i rhoddwyd i’r amgueddfa yn 1925 ac fe’i dangosir yn Sain Ffagan.",
    url="https://museum.wales/collections/online/object/211599a3-909e-3ea5-8d27-6ecabfc4fbcd", lang=None)
CITES["ar-quaker"] = src("Swarthmore College", "Coleg Swarthmore", "Quaker Meetings and Meeting Records", "Friends Historical Library of Swarthmore College",
    "Llyfrgell Hanes y Cyfeillion, Coleg Swarthmore",
    "Haverford and Swarthmore share one Quaker Meeting Catalog of the records of the meetings; a meeting’s records may be divided "
    "between the two libraries.",
    "Mae Haverford a Swarthmore yn rhannu un catalog o gofnodion cyfarfodydd y Crynwyr; gall cofnodion un cyfarfod fod wedi’u rhannu "
    "rhwng y ddwy lyfrgell.",
    url="https://www.swarthmore.edu/friends-historical-library/quaker-meetings-meeting-records")
CITES["ar-haverford-mm"] = src("Haverford College", "Coleg Haverford", "Haverford Monthly Meeting records", "Quaker Meeting Records, Haverford College Quaker and Special Collections",
    "Cofnodion Cyfarfodydd y Crynwyr, Coleg Haverford",
    "The catalogue of the records of Haverford Monthly Meeting, one of the meetings of the Welsh settlers west of Philadelphia, "
    "kept at Haverford College and the Friends Historical Library of Swarthmore College.",
    "Catalog cofnodion Cyfarfod Misol Haverford, un o gyfarfodydd y gwladychwyr Cymreig i’r gorllewin o Philadelphia, a gedwir yng "
    "Ngholeg Haverford a Llyfrgell Hanes y Cyfeillion yng Ngholeg Swarthmore.",
    url="https://findingaids.library.upenn.edu/records/QuakMeet_QM.PH.H368")
CITES["ar-drafod"] = src("NLW", "LlGC", "Y Drafod", "National Library of Wales, Welsh Newspapers Online", "Llyfrgell Genedlaethol Cymru, Papurau Newydd Cymru Arlein",
    "Y Drafod, the Welsh-language newspaper of the Welsh settlement in Patagonia, established by Lewis Jones, who edited it until "
    "1893, when his daughter Eluned Morgan took over.",
    "Y Drafod, papur newydd Cymraeg y Wladfa ym Mhatagonia, a sefydlwyd gan Lewis Jones, a’i golygodd hyd 1893, pan gymerodd ei "
    "ferch Eluned Morgan yr awenau.",
    url="https://newspapers.library.wales/browse/4021860", lang=None)
CITES["ar-gaiman"] = src("InterPatagonia", "InterPatagonia", "Regional Historical Museum of Gaiman", "InterPatagonia travel guide",
    "Canllaw teithio InterPatagonia",
    "The museum building was the Gaiman station of the Chubut Central Railway; when the line closed in 1961 the old station became "
    "a historical museum, supported by the Welsh cultural association.",
    "Gorsaf y Gaiman ar Reilffordd Ganolog Chubut oedd adeilad yr amgueddfa; pan gaeodd y lein yn 1961 daeth yr hen orsaf yn "
    "amgueddfa hanes, gyda chefnogaeth y gymdeithas ddiwylliannol Gymreig.",
    url="https://www.interpatagonia.com/gaiman/gaiman-regional-historical-museum.html")


STORY_EN = [
    "## Where the Sources Are Kept",
    "The history of Wales was written on vellum by the monks of Strata Florida, sealed in wax by her princes, rolled up in the "
    "courts and printed in the newspapers of the chapels and the towns. On this page I gather the libraries, archives, museums "
    "and monuments that keep those sources today, in Wales and far beyond, with the pages on this site that tell their stories. "
    "Below the cards I tell how the old books of Wales came through the centuries to where they are now.",
    "## The Collector of Hengwrt",
    "In the seventeenth century Robert Vaughan of Hengwrt, near Dolgellau, gathered the finest collection of Welsh manuscripts "
    "ever made by one person.[[cite:mu2-dwb-vaughan]] Among his books was the Black Book of Carmarthen, the oldest surviving "
    "manuscript written wholly in Cymraeg, the work of one scribe before and about 1250, which Sir John Price had found a century "
    "earlier with the treasurer of St Davids.[[cite:nlw-black,gsi-nlw-black]] Beside it stood the Book of Taliesin, copied by one "
    "scribe in the first half of the fourteenth century,[[cite:nlw-taliesin]] and the White Book of Rhydderch, written in the "
    "middle of that century, probably at Strata Florida, for the scholar Rhydderch ab Ieuan Llwyd.[[cite:nlw-white]]",
    "Vaughan’s library stayed at Hengwrt until 1859, when it passed by will to W. W. E. Wynne of Peniarth, and from then on the "
    "books took the name of the Peniarth manuscripts.[[cite:mu2-dwb-vaughan]] Among them is Peniarth 20, the fuller of the two "
    "main versions of Brut y Tywysogion, the Chronicle of the Princes, which was probably first kept at Strata Florida.[[cite:nlw-chronicle]]",
    "## A Library for the Nation",
    "The campaign for a national library began in 1873, when a committee started to gather Welsh books at the University College "
    "in Aberystwyth.[[cite:g33-nlw-about]] On 19 March 1907 King Edward VII granted royal charters to the National Library of Wales "
    "at Aberystwyth and to the National Museum at Cardiff.[[cite:nmc-open,nmc-art]] Sir John Williams, the physician from Gwynfe, "
    "had promised his own great collection if the library came to Aberystwyth, and in 1909 the Hengwrt and Peniarth manuscripts "
    "came to the new library as his gift.[[cite:g33-nlw-about,bk-manuscripts-gac]] So the Black Book, the Book of Taliesin and the "
    "White Book came home together to a library built for them, where they can now be seen online, page by page.",
    "The Library keeps much more than the medieval books. It holds William Morgan’s Bible of 1588, translated from the Hebrew and "
    "the Greek, the book that gave Cymraeg its standard written form.[[cite:tu-1588-nlw]] It keeps most of the records of the Court "
    "of Great Sessions, the courts of Wales from 1542 until 1830.[[cite:ar-nlw-sessions]] And it has put more than a million pages "
    "of the old newspapers of Wales, in Cymraeg and English, from 1804 to 1919, free on Welsh Newspapers Online.[[cite:fam-wno]]",
    "## Two Great Books Outside the Library",
    "The Red Book of Hergest, the largest of the old Welsh books, was written in the last quarter of the fourteenth century and "
    "the first quarter of the fifteenth, and holds a very great part of the Welsh literature that existed about 1400.[[cite:bk3b-evans-red]] "
    "It belongs to Jesus College, Oxford, and is kept in the Bodleian Library, and every page of it, with the Mabinogion and the "
    "history of the Kings of Britain, can be read free on Digital Bodleian.[[cite:ar-bod-jesus,ar-bod-red]]",
    "Llyfr Aneirin, the oldest copy of Y Gododdin, was written by two scribes about 1250–1300 and was bought by Cardiff Free "
    "Library in 1896.[[cite:nlw-aneirin]] Cardiff still owns it, but since 2011 it has been kept at the National Library, where it "
    "is shown in full online.[[cite:ar-nlw-aneirin]]",
    "## A Prince’s Letter in Paris",
    "On 31 March 1406, at a synod of the Welsh Church at Pennal, Owain Glyndŵr, Prince of Wales, sealed a letter to King Charles VI "
    "of France.[[cite:g1a-ogs-pennal]] The letter is still in the Archives nationales in Paris. It came home to Wales once, for the "
    "Library’s Owain Glyndŵr exhibition in the year 2000, and in 2009 the Library made copies of it, with his seal made again from "
    "moulds of the original, and gave six of them to places in Wales.[[cite:ar-nlw-pennal]]",
    "## The Records of the Courts and the Crown",
    "The Crown’s own records, the copies of the treaties made with the princes, the accounts of the castles of Edward I and the "
    "Home Office papers on the risings of the nineteenth century, are at The National Archives at Kew. The records closer to home, "
    "the parish and chapel registers, the school logbooks and the papers of the estates and the works, are kept by the county and "
    "university record offices of Wales, and Archives Wales brings them together in one search.[[cite:rg-archives-wales]]",
    "The words of the Acts that shaped Wales can be read free on legislation.gov.uk, among them the Laws in Wales Act of "
    "1535,[[cite:wn-act1536]] and the speeches made on them in Parliament are in Historic Hansard, from the South Wales Turnpike "
    "Trusts Act of 1844 that followed the Rebecca Riots[[cite:dr-hansard-act]] to the debate of 1957 on the Liverpool Corporation "
    "Bill that drowned Capel Celyn.[[cite:hansard-tryweryn-debate]]",
    "## The Treasures of the Nation",
    "Amgueddfa Cymru is a family of seven national museums across Wales, and all of them are free to enter.[[cite:mw-seven]] Among "
    "the things they keep is a Welsh Not of 1852 from Pontgarreg School at Llangrannog, given to the museum in 1925 and shown at St "
    "Fagans, a small piece of wood that tells a large story.[[cite:ar-mw-welshnot]] Cadw cares for 132 places across Wales, from "
    "the courts and castles of the princes to the Roman town of Caerwent,[[cite:ar-cadw-132]] and the Royal Commission keeps the "
    "National Monuments Record of Wales, searchable on its Coflein map.[[cite:pn-rcahmw-maps]]",
    "## Wales Across the Sea",
    "The Cymry carried their records with them. The minute books of the Quaker meetings of the Welsh settlers west of "
    "Philadelphia are kept by Haverford College and the Friends Historical Library of Swarthmore College, in one shared "
    "catalogue.[[cite:ar-haverford-mm,ar-quaker]] In Patagonia, Lewis Jones began Y Drafod, the Welsh newspaper of the colony, "
    "and his daughter Eluned Morgan edited it after him.[[cite:ar-drafod]] At Gaiman the old railway station of the valley has "
    "been a museum of the Welsh settlers since the line closed in 1961.[[cite:ar-gaiman]]",
    "## The Books on This Site",
    "Many of these sources are told in full on this site. The great manuscripts each have their own page, the old texts are printed "
    "in full in the Library, and the treaties, letters and Acts are gathered in Sources and Key Documents. As I add each new page "
    "on an archive or a book, it joins the cards at the top of this page.",
    "-> manuscripts.html | Every medieval Welsh manuscript",
    "-> library.html | The old books in full",
    "-> documents.html | Sources and key documents",
    "-> online-sources.html | The best websites on Welsh history",
]

STORY_CY = [
    "## Ble Cedwir y Ffynonellau",
    "Ysgrifennwyd hanes Cymru ar femrwn gan fynachod Ystrad Fflur, fe’i seliwyd mewn cwyr gan ei thywysogion, fe’i rholiwyd yn y "
    "llysoedd ac fe’i hargraffwyd ym mhapurau newydd y capeli a’r trefi. Ar y dudalen hon rwy’n casglu’r llyfrgelloedd, yr archifau, "
    "yr amgueddfeydd a’r henebion sy’n cadw’r ffynonellau hynny heddiw, yng Nghymru a thu hwnt, gyda’r tudalennau ar y wefan hon sy’n "
    "adrodd eu hanes. O dan y cardiau rwy’n adrodd sut y daeth hen lyfrau Cymru drwy’r canrifoedd i’r man lle maent heddiw.",
    "## Casglwr Hengwrt",
    "Yn yr ail ganrif ar bymtheg casglodd Robert Vaughan o Hengwrt, ger Dolgellau, y casgliad gorau o lawysgrifau Cymraeg a wnaed "
    "erioed gan un person.[[cite:mu2-dwb-vaughan]] Ymhlith ei lyfrau roedd Llyfr Du Caerfyrddin, y llawysgrif hynaf sydd wedi goroesi "
    "a ysgrifennwyd yn gyfan gwbl yn Gymraeg, gwaith un copïydd cyn tua 1250 ac o’i gwmpas, a ddarganfu Syr John Prys ganrif ynghynt "
    "gyda thrysorydd Tyddewi.[[cite:nlw-black,gsi-nlw-black]] Wrth ei ochr safai Llyfr Taliesin, a gopïwyd gan un copïydd yn hanner "
    "cyntaf y bedwaredd ganrif ar ddeg,[[cite:nlw-taliesin]] a Llyfr Gwyn Rhydderch, a ysgrifennwyd yng nghanol y ganrif honno, yn "
    "Ystrad Fflur yn ôl pob tebyg, i’r ysgolhaig Rhydderch ab Ieuan Llwyd.[[cite:nlw-white]]",
    "Arhosodd llyfrgell Vaughan yn Hengwrt hyd 1859, pan aeth trwy ewyllys i W. W. E. Wynne o Beniarth, ac o hynny ymlaen cafodd y "
    "llyfrau enw llawysgrifau Peniarth.[[cite:mu2-dwb-vaughan]] Yn eu plith mae Peniarth 20, y llawnaf o ddau brif fersiwn Brut y "
    "Tywysogion, a gadwyd gyntaf yn Ystrad Fflur yn ôl pob tebyg.[[cite:nlw-chronicle]]",
    "## Llyfrgell i’r Genedl",
    "Dechreuodd yr ymgyrch am lyfrgell genedlaethol yn 1873, pan ddechreuodd pwyllgor gasglu llyfrau Cymraeg yng Ngholeg y Brifysgol "
    "yn Aberystwyth.[[cite:g33-nlw-about]] Ar 19 Mawrth 1907 rhoddodd y Brenin Edward VII siarteri brenhinol i Lyfrgell Genedlaethol "
    "Cymru yn Aberystwyth ac i’r Amgueddfa Genedlaethol yng Nghaerdydd.[[cite:nmc-open,nmc-art]] Roedd Syr John Williams, y meddyg o "
    "Wynfe, wedi addo ei gasgliad mawr ei hun pe deuai’r llyfrgell i Aberystwyth, ac yn 1909 daeth llawysgrifau Hengwrt a Pheniarth "
    "i’r llyfrgell newydd yn rhodd ganddo.[[cite:g33-nlw-about,bk-manuscripts-gac]] Felly daeth y Llyfr Du, Llyfr Taliesin a’r Llyfr "
    "Gwyn adref gyda’i gilydd i lyfrgell a godwyd ar eu cyfer, lle gellir eu gweld ar-lein heddiw, fesul tudalen.",
    "Mae’r Llyfrgell yn cadw llawer mwy na’r llyfrau canoloesol. Mae ganddi Feibl William Morgan 1588, a gyfieithwyd o’r Hebraeg a’r "
    "Groeg, y llyfr a roddodd i’r Gymraeg ei ffurf ysgrifenedig safonol.[[cite:tu-1588-nlw]] Mae’n cadw’r rhan fwyaf o gofnodion Llys "
    "y Sesiwn Fawr, llysoedd Cymru o 1542 hyd 1830.[[cite:ar-nlw-sessions]] Ac mae wedi rhoi mwy na miliwn o dudalennau o hen bapurau "
    "newydd Cymru, yn Gymraeg ac yn Saesneg, o 1804 hyd 1919, am ddim ar Bapurau Newydd Cymru Arlein.[[cite:fam-wno]]",
    "## Dau Lyfr Mawr y Tu Allan i’r Llyfrgell",
    "Ysgrifennwyd Llyfr Coch Hergest, y mwyaf o’r hen lyfrau Cymraeg, yn chwarter olaf y bedwaredd ganrif ar ddeg a chwarter cyntaf "
    "y bymthegfed, ac mae’n dal rhan fawr iawn o’r llenyddiaeth Gymraeg a oedd yn bod tua 1400.[[cite:bk3b-evans-red]] Mae’n eiddo i "
    "Goleg Iesu, Rhydychen, ac fe’i cedwir yn Llyfrgell Bodley, a gellir darllen pob tudalen ohono, gyda’r Mabinogion a hanes "
    "Brenhinoedd Prydain, am ddim ar Digital Bodleian.[[cite:ar-bod-jesus,ar-bod-red]]",
    "Ysgrifennwyd Llyfr Aneirin, y copi hynaf o’r Gododdin, gan ddau gopïydd tua 1250–1300, a phrynwyd ef gan Lyfrgell Rydd Caerdydd "
    "yn 1896.[[cite:nlw-aneirin]] Mae’n dal yn eiddo i Gaerdydd, ond er 2011 fe’i cedwir yn y Llyfrgell Genedlaethol, lle y’i dangosir "
    "yn llawn ar-lein.[[cite:ar-nlw-aneirin]]",
    "## Llythyr Tywysog ym Mharis",
    "Ar 31 Mawrth 1406, mewn synod o Eglwys Cymru ym Mhennal, seliodd Owain Glyndŵr, Tywysog Cymru, lythyr at Frenin Siarl VI o "
    "Ffrainc.[[cite:g1a-ogs-pennal]] Mae’r llythyr yn dal yn yr Archives nationales ym Mharis. Daeth adref i Gymru unwaith, ar gyfer "
    "arddangosfa Owain Glyndŵr y Llyfrgell yn y flwyddyn 2000, ac yn 2009 gwnaeth y Llyfrgell gopïau ohono, gyda’i sêl wedi’i "
    "hail-wneud o fowldiau o’r gwreiddiol, a rhoi chwech ohonynt i leoedd yng Nghymru.[[cite:ar-nlw-pennal]]",
    "## Cofnodion y Llysoedd a’r Goron",
    "Mae cofnodion y Goron ei hun, copïau o’r cytundebau a wnaed â’r tywysogion, cyfrifon cestyll Edward I a phapurau’r Swyddfa Gartref "
    "am wrthryfeloedd y bedwaredd ganrif ar bymtheg, yn yr Archifau Gwladol yn Kew. Cedwir y cofnodion sy’n nes at adref, cofrestrau’r "
    "plwyfi a’r capeli, llyfrau log yr ysgolion a phapurau’r stadau a’r gweithfeydd, gan archifdai sirol a phrifysgol Cymru, ac mae "
    "Archifau Cymru yn dod â nhw ynghyd mewn un chwiliad.[[cite:rg-archives-wales]]",
    "Gellir darllen geiriau’r Deddfau a luniodd Gymru am ddim ar legislation.gov.uk, yn eu plith Deddf Cyfreithiau yng Nghymru "
    "1535,[[cite:wn-act1536]] ac mae’r areithiau a wnaed arnynt yn y Senedd yn Historic Hansard, o Ddeddf Ymddiriedolaethau "
    "Tyrpeg De Cymru 1844 a ddilynodd Helyntion Beca[[cite:dr-hansard-act]] i ddadl 1957 ar Fesur Corfforaeth Lerpwl a foddodd "
    "Gapel Celyn.[[cite:hansard-tryweryn-debate]]",
    "## Trysorau’r Genedl",
    "Mae Amgueddfa Cymru yn deulu o saith amgueddfa genedlaethol ledled Cymru, ac mae pob un am ddim.[[cite:mw-seven]] Ymhlith y "
    "pethau a gadwant mae Welsh Not o 1852 o Ysgol Pontgarreg yn Llangrannog, a roddwyd i’r amgueddfa yn 1925 ac a ddangosir yn Sain "
    "Ffagan, darn bach o bren sy’n adrodd stori fawr.[[cite:ar-mw-welshnot]] Mae Cadw yn gofalu am 132 o leoedd ledled Cymru, o lysoedd "
    "a chestyll y tywysogion i dref Rufeinig Caer-went,[[cite:ar-cadw-132]] ac mae’r Comisiwn Brenhinol yn cadw Cofnod Henebion "
    "Cenedlaethol Cymru, i’w chwilio ar ei fap Coflein.[[cite:pn-rcahmw-maps]]",
    "## Cymru Dros y Môr",
    "Aeth y Cymry â’u cofnodion gyda nhw. Cedwir llyfrau cofnodion cyfarfodydd Crynwyr y gwladychwyr Cymreig i’r gorllewin o "
    "Philadelphia gan Goleg Haverford a Llyfrgell Hanes y Cyfeillion yng Ngholeg Swarthmore, mewn un catalog ar y cyd.[[cite:ar-haverford-mm,ar-quaker]] "
    "Ym Mhatagonia dechreuodd Lewis Jones Y Drafod, papur newydd Cymraeg y Wladfa, a golygodd ei ferch Eluned Morgan ef ar ei ôl.[[cite:ar-drafod]] "
    "Yn y Gaiman mae hen orsaf reilffordd y dyffryn wedi bod yn amgueddfa i’r gwladychwyr Cymreig ers i’r lein gau yn 1961.[[cite:ar-gaiman]]",
    "## Y Llyfrau ar y Wefan Hon",
    "Adroddir llawer o’r ffynonellau hyn yn llawn ar y wefan hon. Mae gan bob un o’r llawysgrifau mawr ei thudalen ei hun, mae’r hen "
    "destunau wedi’u hargraffu’n llawn yn y Llyfrgell, ac mae’r cytundebau, y llythyrau a’r Deddfau wedi’u casglu yn Ffynonellau a "
    "Dogfennau Allweddol. Wrth i mi ychwanegu pob tudalen newydd am archif neu lyfr, mae’n ymuno â’r cardiau ar frig y dudalen hon.",
    "-> manuscripts.html | Pob llawysgrif Gymraeg ganoloesol",
    "-> library.html | Yr hen lyfrau yn llawn",
    "-> documents.html | Ffynonellau a dogfennau allweddol",
    "-> online-sources.html | Y gwefannau gorau ar hanes Cymru",
]

CSS = """<style>
.ar-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1.2rem}
.ar-card{display:flex;flex-direction:column}
.ar-card .txt{display:flex;flex-direction:column;gap:.35rem}
.ar-card .ar-where{font-family:var(--f-mono);font-size:.78rem;letter-spacing:.04em;text-transform:uppercase;color:var(--muted);margin:0}
.ar-card .ar-out{margin:.3rem 0 0;display:flex;flex-wrap:wrap;gap:.4rem .9rem}
.ar-card .ar-out a{font-weight:600}
.ar-card .ar-ours{margin:.2rem 0 0;font-size:.92rem}
.ar-card .ar-ours b{display:block;font-family:var(--f-mono);font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:500}
.ar-card[hidden]{display:none}
.ar-card .txt p{display:block;-webkit-line-clamp:unset;line-clamp:unset;overflow:visible;max-height:none}
.ar-card .txt p.ar-out{display:flex}
</style>"""

JS = """<script>(function(){var r=document.querySelector(".ar-chips");if(!r)return;var cs=document.querySelectorAll(".ar-card");
r.addEventListener("click",function(ev){var b=ev.target.closest(".chip");if(!b)return;var v=b.getAttribute("data-v");
r.querySelectorAll(".chip").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false")});
cs.forEach(function(c){c.hidden=!(v==="all"||(" "+c.getAttribute("data-k")+" ").indexOf(" "+v+" ")>=0)})})})()</script>"""

NAMES = {
    "place-library.html": ("The National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
    "book-peniarth.html": ("The Peniarth manuscripts", "Llawysgrifau Peniarth"),
    "event-the-black-book-of-carmarthen.html": ("The Black Book of Carmarthen", "Llyfr Du Caerfyrddin"),
    "event-the-book-of-taliesin.html": ("The Book of Taliesin", "Llyfr Taliesin"),
    "event-the-white-book-of-rhydderch.html": ("The White Book of Rhydderch", "Llyfr Gwyn Rhydderch"),
    "book-peniarth-28.html": ("Peniarth 28, the Latin laws", "Peniarth 28, y cyfreithiau Lladin"),
    "event-the-welsh-bible.html": ("The Welsh Bible of 1588", "Beibl Cymraeg 1588"),
    "event-the-book-of-aneirin.html": ("The Book of Aneirin", "Llyfr Aneirin"),
    "event-the-red-book-of-hergest.html": ("The Red Book of Hergest", "Llyfr Coch Hergest"),
    "mabinogion.html": ("The Mabinogion", "Y Mabinogion"),
    "laws.html": ("The Laws of Hywel Dda", "Cyfreithiau Hywel Dda"),
    "event-the-laws-of-hywel-dda.html": ("Hywel Dda gives Wales its laws", "Hywel Dda yn rhoi ei chyfreithiau i Gymru"),
    "person-john-dee.html": ("John Dee", "John Dee"),
    "manuscripts.html": ("Medieval manuscripts", "Llawysgrifau canoloesol"),
    "event-the-pennal-letter.html": ("The Pennal Letter, 1406", "Llythyr Pennal, 1406"),
    "story-pennal-letter.html": ("The Pennal Letter, the long read", "Llythyr Pennal, yr erthygl"),
    "story-glyndwr.html": ("Owain Glyndŵr", "Owain Glyndŵr"),
    "event-treaty-of-montgomery.html": ("The Treaty of Montgomery, 1267", "Cytundeb Trefaldwyn, 1267"),
    "event-treaty-of-aberconwy.html": ("The Treaty of Aberconwy, 1277", "Cytundeb Aberconwy, 1277"),
    "story-llywelyn-and-the-conquest.html": ("Llywelyn and the Conquest", "Llywelyn a’r Goresgyniad"),
    "battle-the-newport-rising.html": ("The Newport Rising, 1839", "Gwrthryfel Casnewydd, 1839"),
    "battle-the-rebecca-riots.html": ("The Rebecca Riots", "Helyntion Beca"),
    "family-history.html": ("Your Welsh family", "Eich teulu Cymreig"),
    "event-the-welsh-not.html": ("The Welsh Not", "Y Welsh Not"),
    "story-welsh-not.html": ("The Welsh Not, the long read", "Y Welsh Not, yr erthygl"),
    "event-the-laws-in-wales-acts.html": ("The Laws in Wales Acts", "Y Deddfau Uno"),
    "event-the-tryweryn-act.html": ("The Tryweryn Act, 1957", "Deddf Tryweryn, 1957"),
    "story-tryweryn.html": ("Tryweryn", "Tryweryn"),
    "story-blue-books.html": ("The Treachery of the Blue Books", "Brad y Llyfrau Gleision"),
    "museums.html": ("The Museums of Wales", "Amgueddfeydd Cymru"),
    "place-stfagans.html": ("St Fagans", "Sain Ffagan"),
    "place-roman-legion-museum.html": ("The Roman Legion Museum", "Amgueddfa’r Lleng Rufeinig"),
    "place-bigpit.html": ("Big Pit", "Y Pwll Mawr"),
    "place-slate-museum.html": ("The National Slate Museum", "Amgueddfa Lechi Cymru"),
    "castles.html": ("Castles of Wales", "Cestyll Cymru"),
    "place-caerwent.html": ("Caerwent", "Caer-went"),
    "place-strataflorida.html": ("Strata Florida", "Ystrad Fflur"),
    "era-roman.html": ("Roman Wales", "Cymru Rufeinig"),
    "sites.html": ("Scheduled Monuments Map", "Map Henebion Cofrestredig"),
    "maps.html": ("Maps through time", "Mapiau drwy’r oesoedd"),
    "event-the-welsh-tract.html": ("The Welsh Tract", "Y Rhandir Cymreig"),
    "welsh-overseas.html": ("The Welsh overseas", "Y Cymry tramor"),
    "event-y-wladfa.html": ("Y Wladfa", "Y Wladfa"),
}


def _title(href):
    """Our page's own title, (EN, CY), from the build's page list."""
    if href not in NAMES:
        raise SystemExit(f"archives.py: no page {href} on the site")
    return NAMES[href]


def _card(c):
    bi, e, PX = g["bi"], g["e"], g["PX"]
    cid, kinds, pic, nen, ncy, wen, wcy, hen, hcy, outs, ours = c
    # a site with a Welsh address of its own opens it on Cymraeg pages (the pairs in data.py ONLINE; review list 8, no. 167)
    cyu = {x["u"]: x["uCy"] for x in g["D"].ONLINE if x.get("uCy")}
    out = "".join((f'<a class="l-en" lang="en" href="{e(u)}" target="_blank" rel="noopener">{e(a)} ↗</a>'
                   f'<a class="l-cy" lang="cy" href="{e(cyu[u])}" target="_blank" rel="noopener">{e(b)} ↗</a>') if u in cyu
                  else f'<a href="{e(u)}" target="_blank" rel="noopener">{bi(a, b)} ↗</a>' for u, a, b in outs)
    mine = ", ".join(f'<a href="{h}">{bi(*_title(h))}</a>' for h in ours)
    return (f'<article class="s-card ar-card" id="{cid}" data-k="{kinds}"><span class="art">{PX.card_img(pic) or ""}</span>'
            f'<div class="txt"><h3>{bi(nen, ncy)}</h3><p class="ar-where">{bi(wen, wcy)}</p><p>{bi(hen, hcy)}</p>'
            f'<p class="ar-out">{out}</p><p class="ar-ours"><b>{bi("On this site", "Ar y wefan hon")}</b>{mine}</p></div></article>')


def page():
    bi, section = g["bi"], g["section"]
    main = g["hero"]("medieval", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-books.html">{bi("Books and Sources", "Llyfrau a Ffynonellau")}</a>', "book",
                     "Books and Sources", "Llyfrau a Ffynonellau", "Archives and Sources", "Archifau a Ffynonellau",
                     "Where the sources of Welsh history are kept: the National Library and its manuscripts, the record offices, the museums, "
                     "Cadw and Coflein, and the archives of Oxford, London, Paris, Pennsylvania and Patagonia, each linked to its story on this site.",
                     "Ble cedwir ffynonellau hanes Cymru: y Llyfrgell Genedlaethol a’i llawysgrifau, yr archifdai, yr amgueddfeydd, Cadw a "
                     "Coflein, ac archifau Rhydychen, Llundain, Paris, Pensylfania a Phatagonia, pob un â dolen i’w hanes ar y wefan hon.", art="book")
    chips = (f'<div class="chips ar-chips" role="group" aria-label="Show‖Dangos"><button type="button" class="chip" data-v="all" aria-pressed="true">{bi("All", "Y Cyfan")}</button>'
             + "".join(f'<button type="button" class="chip" data-v="{k}" aria-pressed="false">{bi(en, cy)}</button>' for k, en, cy in KINDS) + "</div>")
    main += CSS + section(chips + f'<div class="s-grid">{"".join(_card(c) for c in CARDS)}</div>', "The Archives", "Yr Archifau", top=True)
    main += section(f'<div class="hub-read" id="read">{g["prose_bi"](STORY_EN, STORY_CY, "story prose")}</div>', "The Story", "Yr Hanes")
    return g["page"]("archives.html", "Welsh Archives and Sources: Where the History of Wales Is Kept · History of Wales",
                     "Primary sources for Welsh history: National Library of Wales manuscripts, record offices, Acts and Hansard, museums, Cadw, Coflein and archives abroad.",
                     main, era="medieval", og_type="website",
                     ld=g["RP"].ld_article("Archives and Sources", "Where the sources of Welsh history are kept: libraries, archives, museums and monuments"),
                     track="page:archives", extra=JS,
                     cy=("Archifau a Ffynonellau Hanes Cymru · Hanes Cymru",
                         "Ffynonellau hanes Cymru: llawysgrifau’r Llyfrgell Genedlaethol, archifdai, Deddfau a Hansard, amgueddfeydd, Cadw, Coflein ac archifau dramor."))


SKIP_BACK = {"sites.html", "maps.html", "castles.html", "family-history.html", "museums.html"}   # tools and other hubs: their own layout


def backlinks(pages):
    """A small "Explore all the archives" box near the end of every page the cards link to (Ifan's checklist, 3 Dec 2026).
    Runs before the English and Welsh pages are split, so bi() works."""
    bi = g["bi"]
    box = (f'<section class="tight ar-back"><div class="wrap"><p class="l-links"><a class="btn" href="archives.html">'
           f'{bi("Explore all the archives and sources of Welsh history", "Archwiliwch holl archifau a ffynonellau hanes Cymru")} →</a></p></div></section>')
    done = 0
    for href in sorted({h for c in CARDS for h in c[10]} - SKIP_BACK):
        t = pages.get(href)
        if isinstance(t, str) and t.count("</main>") == 1 and "ar-back" not in t:
            pages[href] = t.replace("</main>", box + "</main>")
            done += 1
    print(f"Archives hub: link back added to {done} pages")
    return pages
