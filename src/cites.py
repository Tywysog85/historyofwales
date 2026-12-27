"""Sources beside the claims: a small link next to a sentence that opens the evidence for it.

Every content page already ends with a reading list (refs.py, refs2.py). This adds the source right beside the
claim it supports, starting with the facts the site features, the superlatives ("largest", "first", "oldest") and
the stories that rest on tradition. Asked for by Ifan, 12 November 2026.

HOW TO CITE A SENTENCE
  Put a marker straight after the full stop, with no space:   "...anywhere in the world.[[cite:orme-antiquity,orme-gsl]]"
  Put the same marker in the Welsh sentence too. One marker can name several sources, most important first.
  The build turns the marker into a small chip with the first source's short name ("Antiquity, 2019 +2").
  Tap or click it and a little card opens with every source, who wrote it and what it shows, each linked.
  Without JavaScript the chip is a plain link to the first source.
  In places a chip cannot go (page titles, descriptions, search, feeds, the weekly email, inside a link) the marker
  is quietly removed, so a marker can never show up as text.

RULES (see EDITORIAL.md, "Sources beside the claims")
  - Only real sources, each one opened and read before it goes in. Give the claim's own evidence where there is
    any: the archaeological paper, the museum that holds the find, the old text itself.
  - The source must say what the sentence says. If it says less, change the sentence to match the source.
  - On traditional stories (Arthur as Athrwys, Madog, Brutus) cite the tradition's own sources: the old texts and
    the books that make its case. No debunking sources and no debunking words.
  - Keep "short" to a few words; it is what the chip shows.

Entry: key -> dict(short=(en, cy), t=title, by=(en, cy) who and where, note=(en, cy), url=link or None, url_cy=Welsh page,
                   lang="en" when the source itself is only in English (the Welsh card says so))
"""
import html as _html
import re

S = {
    # ---------- the Great Orme ----------
    "orme-antiquity": dict(
        short=("Antiquity, 2019", "Antiquity, 2019"),
        t="Boom and bust in Bronze Age Britain: major copper production from the Great Orme mine and European trade, c. 1600–1400 BC",
        by=("R. Alan Williams and Cécile Le Carlier de Veslud, Antiquity 93 (2019), pp. 1178–1196", "R. Alan Williams a Cécile Le Carlier de Veslud, Antiquity 93 (2019), tt. 1178–1196"),
        note=("The archaeological study of the mine: radiocarbon dates, several miles of workings, and Orme copper traced in metalwork across Europe. It calls the mine one of Europe’s largest.",
              "Astudiaeth archaeolegol o’r mwynglawdd: dyddiadau radiocarbon, sawl milltir o weithfeydd, a chopr y Gogarth wedi’i olrhain mewn gwaith metel ar draws Ewrop. Mae’n galw’r mwynglawdd yn un o’r mwyaf yn Ewrop."),
        url="https://doi.org/10.15184/aqy.2019.130", lang="en"),
    "orme-gsl": dict(
        short=("Geological Society", "Cymdeithas Ddaearegol"),
        t="Great Orme Bronze Age Mine", by=("The Geological Society of London, Geosites", "Cymdeithas Ddaearegol Llundain, Geosites"),
        note=("“In extent the Great Orme mines are among the largest prehistoric mines in Europe and perhaps the world.”",
              "“O ran eu maint, mae mwyngloddiau’r Gogarth ymhlith mwyngloddiau cynhanesyddol mwyaf Ewrop ac efallai’r byd.”"),
        url="https://geolsoc.org.uk/GeositesGreatOrme", lang="en"),
    "orme-guinness": dict(
        short=("Guinness World Records", "Guinness World Records"),
        t="Largest Bronze Age copper mine", by=("Guinness World Records, 2003", "Guinness World Records, 2003"),
        note=("The record: the Great Orme Mines, with at least 5 miles of accessible tunnels, mined from about 1800 BC.",
              "Y record: Mwyngloddiau’r Gogarth, ag o leiaf 5 milltir o dwneli hygyrch, a gloddiwyd o tua 1800 CC."),
        url="https://www.guinnessworldrecords.com/world-records/79151-largest-bronze-age-copper-mine", lang="en"),

    # ---------- the facts on the home page ----------
    "dwb-recorde": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Recorde, Robert (c. 1512–1558)", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Born at Tenby; his algebra book The Whetstone of Witte (1557) brought in the sign =, “because no two things can be more equal”.",
              "Ganed yn Ninbych-y-pysgod; yn ei lyfr algebra The Whetstone of Witte (1557) daeth yr arwydd =, “am na all dau beth fod yn fwy hafal”."),
        url="https://biography.wales/article/s11-RECO-ROB-1558", url_cy="https://bywgraffiadur.cymru/article/s11-RECO-ROB-1558"),
    "dwb-wjones": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Jones, William (1675?–1749), mathematician", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Born in Llanfihangel Tre’r Beirdd, Môn. The symbol π first appeared in his Synopsis Palmariorum Matheseos, 1706.",
              "Ganed yn Llanfihangel Tre’r Beirdd, Môn. Ymddangosodd y symbol π gyntaf yn ei Synopsis Palmariorum Matheseos, 1706."),
        url="https://biography.wales/article/s-JONE-WIL-1675", url_cy="https://bywgraffiadur.cymru/article/s-JONE-WIL-1675"),
    "tfw-mumbles": dict(
        short=("Transport for Wales", "Trafnidiaeth Cymru"),
        t="Swansea, Oystermouth and Mumbles Railway", by=("Transport for Wales, Railway 200", "Trafnidiaeth Cymru, Rheilffordd 200"),
        note=("“In March 1807, the very first fare paying rail passenger journey took place”, with carriages pulled by horses.",
              "Ym mis Mawrth 1807 y cafwyd y daith reilffordd gyntaf erioed i deithwyr oedd yn talu, a cheffylau’n tynnu’r cerbydau."),
        url="https://tfw.wales/railway-200/swansea-oystermouth-mumbles-railway",
        url_cy="https://trc.cymru/rheilffordd-200/rheilffordd-abertawe-ystumllwynarth-mwmbwls"),
    "bluestones-antiquity": dict(
        short=("Antiquity, 2015", "Antiquity, 2015"),
        t="Craig Rhos-y-felin: a Welsh bluestone megalith quarry for Stonehenge",
        by=("Mike Parker Pearson and others, Antiquity 89 (2015), pp. 1331–1352", "Mike Parker Pearson ac eraill, Antiquity 89 (2015), tt. 1331–1352"),
        note=("The excavation of the bluestone quarry in the Preseli hills, with radiocarbon dates for the stones being taken out in the fourth millennium BC, and the route to Stonehenge.",
              "Cloddio’r chwarel cerrig gleision ym mynyddoedd y Preseli, gyda dyddiadau radiocarbon i’r meini gael eu tynnu yn y pedwerydd mileniwm CC, a’r llwybr i Gôr y Cewri."),
        url="https://doi.org/10.15184/aqy.2015.177", lang="en"),
    "stdavids-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="St Davids", by=("Wikipedia, from the 2021 census", "Wikipedia, o gyfrifiad 2021"),
        note=("St Davids is the United Kingdom’s smallest city by population: 1,751 people in 2021.",
              "Tyddewi yw dinas leiaf y Deyrnas Unedig o ran poblogaeth: 1,751 o bobl yn 2021."),
        url="https://en.wikipedia.org/wiki/St_Davids", url_cy="https://cy.wikipedia.org/wiki/Tyddewi"),
    "marconi-veterans": dict(
        short=("Marconi Veterans", "Marconi Veterans"),
        t="Marconi in South Wales", by=("The Marconi Veterans’ Association newsletter, 2021", "Cylchlythyr Cymdeithas Cyn-weithwyr Marconi, 2021"),
        note=("On 13 May 1897 “Marconi sent the first ever wireless communication over open sea”, across the Bristol Channel between Flat Holm and Lavernock Point. The message: “Are you ready”.",
              "Ar 13 Mai 1897 anfonodd Marconi y neges ddiwifr gyntaf erioed dros fôr agored, ar draws Môr Hafren rhwng Ynys Echni a Thrwyn Larnog. Y neges: “Are you ready”."),
        url="https://www.marconi-veterans.org/index.php/newsletters/2021-newsletter/88-21a10-marconi-in-south-wales", lang="en"),
    "alphabet-parallel": dict(
        short=("Parallel.cymru", "Parallel.cymru"),
        t="Ask Dr Gramadeg: the alphabet", by=("Parallel.cymru, the bilingual Welsh magazine", "Parallel.cymru, y cylchgrawn Cymraeg dwyieithog"),
        note=("The Welsh alphabet letter by letter: “ch, dd, ff, ng, ll, ph, rh and th count as one letter each”.",
              "Yr wyddor Gymraeg fesul llythyren: mae ch, dd, ff, ng, ll, ph, rh a th yn cyfrif fel un llythyren yr un."),
        url="https://parallel.cymru/ask-dr-gramadeg-the-alphabet/"),
    "pryce-storipowys": dict(
        short=("Stori Powys", "Stori Powys"),
        t="Pryce Jones and Britain’s First Mail Order Company", by=("Stori Powys, Powys County Council’s heritage site", "Stori Powys, gwefan dreftadaeth Cyngor Sir Powys"),
        note=("In 1861 Pryce Jones used the new national post to begin “the first ever mail order business”. His customers included Queen Victoria and Florence Nightingale.",
              "Yn 1861 defnyddiodd Pryce Jones y post cenedlaethol newydd i ddechrau’r busnes archebu drwy’r post cyntaf erioed. Ymhlith ei gwsmeriaid roedd y Frenhines Fictoria a Florence Nightingale."),
        url="https://www.storipowys.org.uk/merged-treasures/pryce-jones-and-britains-first-mail-order-company", lang="en"),
    "dwb-pryce": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Pryce-Jones, Sir Pryce (1834–1920), pioneer of mail order business", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Newtown flannel sent by post across the world, to more than 300,000 customers, Queen Victoria among them.",
              "Gwlanen y Drenewydd yn cael ei hanfon drwy’r post ar draws y byd, i fwy na 300,000 o gwsmeriaid, y Frenhines Fictoria yn eu plith."),
        url="https://biography.wales/article/s3-PRYC-PRY-1834", url_cy="https://bywgraffiadur.cymru/article/s3-PRYC-PRY-1834"),
    "llanfair-nasa": dict(
        short=("NASA Earth Observatory", "NASA Earth Observatory"),
        t="A Little Town with a Long Name", by=("NASA Earth Observatory", "NASA Earth Observatory"),
        note=("A local man pushed for the longer name in the 1860s, to bring in tourists and give the station the longest name in Britain.",
              "Fe wthiodd gŵr lleol am yr enw hir yn y 1860au, i ddenu twristiaid a rhoi i’r orsaf yr enw hiraf ym Mhrydain."),
        url="https://science.nasa.gov/earth/earth-observatory/a-little-town-with-a-long-name", lang="en"),
    "menai-graces": dict(
        short=("Grace’s Guide", "Grace’s Guide"),
        t="Menai Bridge", by=("Grace’s Guide to British Industrial History", "Grace’s Guide, hanes diwydiannol Prydain"),
        note=("Opened on 30 January 1826; when it was completed “it was the largest suspension bridge in the world”.",
              "Agorwyd ar 30 Ionawr 1826; pan orffennwyd hi, hi oedd y bont grog fwyaf yn y byd."),
        url="https://www.gracesguide.co.uk/Menai_Bridge", lang="en"),
    "menai-ice": dict(
        short=("Institution of Civil Engineers", "Sefydliad y Peirianwyr Sifil"),
        t="Menai crossings", by=("Institution of Civil Engineers", "Sefydliad y Peirianwyr Sifil"),
        note=("Telford’s chains carry a main span of 577 feet (176 m); work began in 1819.",
              "Mae cadwyni Telford yn cario prif rychwant o 577 troedfedd (176 m); dechreuwyd y gwaith yn 1819."),
        url="https://www.ice.org.uk/what-is-civil-engineering/what-do-civil-engineers-do/menai-crossings", lang="en"),
    "everest-pyg": dict(
        short=("Mark Horrell", "Mark Horrell"),
        t="Snowdon’s Pen-y-Gwryd Hotel: a little piece of Everest history", by=("Mark Horrell, mountaineer and writer, 2015", "Mark Horrell, dringwr ac awdur, 2015"),
        note=("In 1953 the hotel “was home to the British Everest team as they trained and tested equipment”; the signed ceiling is still there.",
              "Yn 1953 y gwesty oedd cartref tîm Everest Prydain wrth iddynt ymarfer a phrofi eu hoffer; mae’r nenfwd â’u llofnodion yno o hyd."),
        url="https://www.markhorrell.com/blog/2015/snowdons-pen-y-gwryd-hotel-a-little-piece-of-everest-history/", lang="en"),
    "slate-unesco": dict(
        short=("UNESCO", "UNESCO"),
        t="The Slate Landscape of Northwest Wales", by=("UNESCO World Heritage List, inscribed 2021", "Rhestr Treftadaeth y Byd UNESCO, 2021"),
        note=("“By the late 19th century, the region produced about a third of the world output of roofing slates.”",
              "Erbyn diwedd y bedwaredd ganrif ar bymtheg, roedd yr ardal yn cynhyrchu tua thraean o lechi to’r byd."),
        url="https://whc.unesco.org/en/list/1633", lang="en"),
    "hywel-jenkins": dict(
        short=("Dafydd Jenkins, 1986", "Dafydd Jenkins, 1986"),
        t="The Law of Hywel Dda: Law Texts from Mediaeval Wales", by=("Dafydd Jenkins (trans. and ed.), Gomer, 1986, pp. 310–311", "Dafydd Jenkins (cyf. a gol.), Gomer, 1986, tt. 310–311"),
        note=("The law of women: if a marriage broke up after seven years, the wife was entitled to half of all they held in common.",
              "Cyfraith y gwragedd: os torrai priodas ar ôl saith mlynedd, roedd hawl gan y wraig i hanner popeth oedd ganddynt yn gyffredin."),
        url=None, lang="en"),
    "hywel-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Cyfraith Hywel", by=("Wikipedia, citing Dafydd Jenkins", "Wikipedia, yn dyfynnu Dafydd Jenkins"),
        note=("“If the marriage broke up after the end of 7 years, the woman was entitled to half the common pool.”",
              "Os torrai’r briodas ar ôl saith mlynedd, roedd hawl gan y wraig i hanner y cyfan oedd ganddynt yn gyffredin."),
        url="https://en.wikipedia.org/wiki/Cyfraith_Hywel", lang="en"),
    "dahl-visitwales": dict(
        short=("Visit Wales", "Croeso Cymru"),
        t="Roald Dahl’s Wales", by=("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
        note=("Born in 1916 at Villa Marie, Fairwater Road, Llandaff, to a family from Norway, and christened at the Norwegian Church in Cardiff Bay.",
              "Ganed yn 1916 yn Villa Marie, Fairwater Road, Llandaf, i deulu o Norwy, a’i fedyddio yn yr Eglwys Norwyaidd ym Mae Caerdydd."),
        url="https://www.visitwales.com/things-do/culture/cultural-activities/roald-dahls-wales", lang="en"),
    "patagonia-wales": dict(
        short=("Wales.com", "Wales.com"),
        t="The history of the Welsh people in Patagonia", by=("Wales.com, Welsh Government", "Wales.com, Llywodraeth Cymru"),
        note=("The Mimosa brought the settlers in 1865; Welsh is still taught and spoken, and Trelew hosts the annual Eisteddfod.",
              "Daeth y Mimosa â’r ymfudwyr yn 1865; mae’r Gymraeg yn dal i gael ei dysgu a’i siarad, a Threlew sy’n cynnal yr Eisteddfod flynyddol."),
        url="https://www.wales.com/about/language/history-welsh-people-patagonia", lang="en"),
    "grove-aps": dict(
        short=("American Physical Society", "American Physical Society"),
        t="October 1842: William Grove’s letter to Faraday describing a fuel cell", by=("APS News, American Physical Society, 2019", "APS News, American Physical Society, 2019"),
        note=("“Science historians generally deem his invention to be the first bona fide fuel cell.”",
              "Mae haneswyr gwyddoniaeth yn gyffredinol yn ystyried ei ddyfais yn gell danwydd go iawn gyntaf."),
        url="https://aps.org/publications/apsnews/201909/history.cfm", lang="en"),
    "dwb-grove": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Grove, Sir William Robert (1811–1896)", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Born in Swansea on 11 July 1811: judge and man of science.", "Ganed yn Abertawe ar 11 Gorffennaf 1811: barnwr a gwyddonydd."),
        url="https://biography.wales/article/s-GROV-ROB-1811", url_cy="https://bywgraffiadur.cymru/article/s-GROV-ROB-1811"),
    "caerphilly-cadw": dict(
        short=("Cadw", "Cadw"),
        t="Caerphilly Castle", by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
        note=("“The biggest castle in Wales, second only to Windsor in the whole of Britain”, with a leaning tower “even wonkier than that of Pisa”.",
              "Y castell mwyaf yng Nghymru, yn ail i Windsor yn unig ym Mhrydain gyfan, gyda thŵr sy’n gwyro’n fwy na thŵr Pisa."),
        url="https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle", url_cy="https://cadw.gov.wales/visit/places-to-visit/caerphilly-castle?lang=cy"),
    "paviland-museum": dict(
        short=("Amgueddfa Cymru", "Amgueddfa Cymru"),
        t="Origins: in search of Early Wales", by=("Amgueddfa Cymru – Museum Wales, 2007", "Amgueddfa Cymru, 2007"),
        note=("The new dating of the Red Lady, “the oldest known ceremonial burial in western Europe”, a young man covered in red ochre.",
              "Dyddio newydd ar Ddynes Goch Paviland, y gladdedigaeth seremonïol hynaf y gwyddys amdani yng ngorllewin Ewrop, sef gŵr ifanc wedi’i orchuddio ag ocr coch."),
        url="https://museum.wales/news/404/Origins-in-search-of-Early-Wales/", lang="en"),
    "cardiff-coal-exchange-2014": dict(
        short=("Cardiff Council", "Cyngor Caerdydd"), t="Saving the Coal Exchange",
        by=("Cardiff Council, Cabinet papers, 29 January 2014, p. 17", "Cyngor Caerdydd, papurau’r Cabinet, 29 Ionawr 2014, t. 17"),
        note=("The council’s report on the Coal Exchange and its story of the first million-pound cheque.", "Adroddiad y cyngor ar y Gyfnewidfa Lo a’i stori am y siec filiwn punt gyntaf."),
        url="https://cardiff.moderngov.co.uk/Data/Cabinet/20140129/Agenda/Saving%20the%20Coal%20Exchange%20%288.48M%29.pdf#page=17", lang="en"),
    "cadw-caerleon-amph": dict(
        short=("Cadw", "Cadw"), t="Caerleon Roman Amphitheatre",
        by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
        note=("The amphitheatre was built around AD 90 for the legion at Isca.", "Codwyd yr amffitheatr tua 90 OC i’r lleng yn Isca."),
        url="https://cadw.gov.wales/visit/places-to-visit/caerleon-roman-amphitheatre", lang="en"),
    "ukparl-school-dates": dict(
        short=("UK Parliament", "Senedd y DU"), t="Schools and education: key dates",
        by=("UK Parliament, Living Heritage", "Senedd y DU, Living Heritage"),
        note=("1870: the Elementary Education Act sets up school boards where there are too few places; 1880: attendance compulsory for children aged five to ten.", "1870: Deddf Addysg Elfennol yn sefydlu byrddau ysgol lle nad oes digon o leoedd; 1880: presenoldeb yn orfodol i blant pump i ddeg oed."),
        url="https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/school/keydates/", lang="en"),
    "paviland-oumnh": dict(
        short=("Oxford Museum of Natural History", "Amgueddfa Hanes Natur Rhydychen"),
        t="The ‘Red Lady’ of Paviland", by=("Oxford University Museum of Natural History, which holds the bones", "Amgueddfa Hanes Natur Prifysgol Rhydychen, sy’n cadw’r esgyrn"),
        note=("“The remains of a young man”; “the bones are around 33–34,000 years old.”",
              "Gweddillion gŵr ifanc; mae’r esgyrn tua 33–34,000 o flynyddoedd oed."),
        url="https://oumnh.ox.ac.uk/node/328621", lang="en"),
    "bethlehem-radio": dict(
        short=("Vatican Radio, 2012", "Radio’r Fatican, 2012"),
        t="Thousands flock to post a Christmas card from Bethlehem", by=("Vatican Radio, 18 December 2012", "Radio’r Fatican, 18 Rhagfyr 2012"),
        note=("People come from all over the UK and abroad, from America and Australia too, to the post office at Bethlehem, Carmarthenshire, for its Christmas handstamp of an angel and a harp with greetings in English and Welsh; about 30,000 letters were expected that year; the postmaster, Mike Williams, said ‘This is a very busy time for our Bethlehem branch’; Royal Mail says thousands use it.",
              "Daw pobl o bob rhan o’r Deyrnas Unedig a thramor, o America ac Awstralia hefyd, i swyddfa bost Bethlehem, Sir Gâr, am ei stamp Nadolig ag angel a thelyn a chyfarchion yn Saesneg ac yn Gymraeg; disgwylid tua 30,000 o lythyrau’r flwyddyn honno; dywedodd y postfeistr, Mike Williams, fod hwn yn gyfnod prysur iawn i’r gangen; mae’r Post Brenhinol yn dweud bod miloedd yn ei ddefnyddio."),
        url="https://www.archivioradiovaticana.va/storico/2012/12/18/thousands_flock_to_post_a_christmas_card_from_bethlehem/in2-648766", lang="en"),

    # ---------- the traditions: their own sources ----------
    "llandav-text": dict(
        short=("Book of Llandaff", "Llyfr Llandaf"),
        t="The Text of the Book of Llan Dâv", by=("J. Gwenogvryn Evans with John Rhŷs (eds), Oxford, 1893", "J. Gwenogvryn Evans gyda John Rhŷs (gol.), Rhydychen, 1893"),
        note=("The full text of Liber Landavensis, the charters of the kings of Gwent and Glywysing, in which Athrwys son of Meurig is named. Free to read online.",
              "Testun llawn Liber Landavensis, siarteri brenhinoedd Gwent a Glywysing, lle’r enwir Athrwys fab Meurig. Am ddim i’w ddarllen ar-lein."),
        url="https://archive.org/details/cu31924028051559"),
    "llandav-nlw": dict(
        short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
        t="The Book of Llandaff", by=("National Library of Wales, which keeps the manuscript (NLW MS 17110E)", "Llyfrgell Genedlaethol Cymru, sy’n cadw’r llawysgrif (LlGC llsgr. 17110E)"),
        note=("The manuscript itself, written at Llandaff between about 1120 and 1140.",
              "Y llawysgrif ei hun, a ysgrifennwyd yn Llandaf rhwng tua 1120 ac 1140."),
        url="https://www.library.wales/discover-learn/digital-exhibitions/manuscripts/the-middle-ages/the-book-of-llandaff/", lang="en"),
    "holy-kingdom": dict(
        short=("The Holy Kingdom", "The Holy Kingdom"),
        t="The Holy Kingdom", by=("Adrian Gilbert, Alan Wilson and Baram Blackett, Bantam Press, 1998", "Adrian Gilbert, Alan Wilson a Baram Blackett, Bantam Press, 1998"),
        note=("The case for Arthur as Athrwys ap Meurig, king of Gwent and Glamorgan, set out at length.",
              "Yr achos dros Arthur fel Athrwys ap Meurig, brenin Gwent a Morgannwg, wedi’i osod allan yn llawn."),
        url=None, lang="en"),
    "thomas-1894": dict(
        short=("Cyrus Thomas, 1894", "Cyrus Thomas, 1894"),
        t="Report on the Mound Explorations of the Bureau of Ethnology", by=("Cyrus Thomas, Twelfth Annual Report of the Bureau of Ethnology, Smithsonian Institution, Washington, 1894", "Cyrus Thomas, Twelfth Annual Report of the Bureau of Ethnology, Sefydliad Smithsonian, Washington, 1894"),
        note=("The official report of the finding of the Bat Creek stone in a mound in Loudon County, Tennessee, in 1889.",
              "Yr adroddiad swyddogol am ddarganfod maen Bat Creek mewn twmpath yn Loudon County, Tennessee, yn 1889."),
        url=None, lang="en"),
    # ---------- the Coelbren (src/coelbren.py) ----------
    "barddas-1862": dict(
        short=("Barddas, 1862", "Barddas, 1862"),
        t="Barddas; or, a Collection of Original Documents, Illustrative of the Theology, Wisdom, and Usages of the Bardo-Druidic System of the Isle of Britain, vol. I",
        by=("Iolo Morganwg’s papers, edited and translated by John Williams ab Ithel, Welsh Manuscripts Society, Llandovery, 1862", "Papurau Iolo Morganwg, wedi’u golygu a’u cyfieithu gan John Williams ab Ithel, Cymdeithas Llawysgrifau Cymreig, Llanymddyfri, 1862"),
        note=("Iolo’s account of the Coelbren and the peithynen. The footnotes on “The Origin of Letters” quote the poets, Cynddelw and Dafydd ap Gwilym among them, on cutting verse in wood.",
              "Hanes Iolo am y Goelbren a’r beithynen. Mae’r troednodiadau ar “Darddiad Llythrennau” yn dyfynnu’r beirdd, Cynddelw a Dafydd ap Gwilym yn eu plith, am dorri cerdd mewn pren."),
        url="https://sacred-texts.com/neu/celt/bim1/bim1018.htm", lang="en"),
    "dg-poem24": dict(
        short=("Gwaith Dafydd ap Gwilym", "Gwaith Dafydd ap Gwilym"),
        t="Cywydd Ymryson Cyntaf Dafydd ap Gwilym (poem 24), lines 43–48",
        by=("Dafydd Johnston and others (eds), Gwaith Dafydd ap Gwilym, Swansea University, 2007", "Dafydd Johnston ac eraill (gol.), Gwaith Dafydd ap Gwilym, Prifysgol Abertawe, 2007"),
        note=("The modern edition of all 171 of Dafydd’s poems, from the manuscripts, with an English translation. Poem 24 has the couplets on wood and the carpenter; the two other lines Barddas gives to Dafydd are not among the poems.",
              "Yr argraffiad modern o bob un o 171 o gerddi Dafydd, o’r llawysgrifau, gyda chyfieithiad Saesneg. Yng ngherdd 24 mae’r cwpledi am bren a’r saer; nid yw’r ddwy linell arall a roddir i Ddafydd yn Barddas ymhlith y cerddi."),
        url="https://www.dafyddapgwilym.net/"),
    "gpc-coelbren": dict(
        short=("Geiriadur Prifysgol Cymru", "Geiriadur Prifysgol Cymru"),
        t="coelbren",
        by=("Geiriadur Prifysgol Cymru, the University of Wales Dictionary of the Welsh Language", "Geiriadur Prifysgol Cymru"),
        note=("The dictionary entry, with dated examples: a lot cast or drawn, from the 13th century; a share or fate; an inscribed piece of wood used in a vote; and the alphabet of the bards, first in print in 1794.",
              "Cofnod y geiriadur, gydag enghreifftiau wedi’u dyddio: coelbren a fwrid neu a dynnid, o’r 13eg ganrif; cyfran neu ffawd; darn o bren ag arysgrif a ddefnyddid mewn pleidlais; a gwyddor y beirdd, mewn print gyntaf yn 1794."),
        url="https://geiriadur.ac.uk/gpc/gpc.html?coelbren"),
    "museum-peithynen": dict(
        short=("Amgueddfa Cymru", "Amgueddfa Cymru"),
        t="Peithynen (27.185)",
        by=("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein"),
        note=("A peithynen, a wooden book of turning staves cut with the alphabet of the bards, in the national collection.",
              "Peithynen, llyfr pren o ffyn sy’n troi wedi’u torri â gwyddor y beirdd, yn y casgliad cenedlaethol."),
        url="https://museum.wales/collections/online/object/1f587cf0-e3a7-3e63-b6cd-4364b01bd65c", lang="en"),
    "corpus-stones": dict(
        short=("Corpus of inscribed stones", "Corpws y meini arysgrifedig"),
        t="A Corpus of Early Medieval Inscribed Stones and Stone Sculpture in Wales",
        by=("Mark Redknap, John M. Lewis and Nancy Edwards, University of Wales Press, three volumes, 2007–13", "Mark Redknap, John M. Lewis a Nancy Edwards, Gwasg Prifysgol Cymru, tair cyfrol, 2007–13"),
        note=("The standard catalogue of the early inscribed stones of Wales, the ogham stones among them, Vortipor’s stone and the Sagranus stone included.",
              "Y catalog safonol o feini arysgrifedig cynnar Cymru, gan gynnwys y meini ogam, maen Gwrthefyr a maen Sagranus."),
        url="https://www.uwp.co.uk/book/a-corpus-of-early-medieval-inscribed-stones-and-stone-sculpture-in-wales/", lang="en"),
    "pcw-peithynen-1858": dict(
        short=("People’s Collection Wales", "Casgliad y Werin Cymru"),
        t="A peithynen poem in memory of Iolo Morganwg, Llangollen Eisteddfod, 1858",
        by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
        note=("A poem cut in the Coelbren on a peithynen, in memory of Iolo, from the Llangollen eisteddfod of 1858.",
              "Cerdd wedi’i thorri yn y Goelbren ar beithynen, er cof am Iolo, o eisteddfod Llangollen 1858."),
        url="https://www.peoplescollection.wales/items/24324"),
    "powel-1584": dict(
        short=("Historie of Cambria, 1584", "Historie of Cambria, 1584"),
        t="The Historie of Cambria, now called Wales", by=("Humphrey Llwyd, finished and printed by David Powel, London, 1584", "Humphrey Llwyd, wedi’i orffen a’i argraffu gan David Powel, Llundain, 1584"),
        note=("The first telling of Madog’s voyage in print: he “sought adventures by seas, sailing west … that he came to a land unknown”. Free to read online.",
              "Yr hanes cyntaf mewn print am fordaith Madog: aeth i chwilio am anturiaethau ar y môr, gan hwylio tua’r gorllewin nes dod i wlad anhysbys. Am ddim i’w ddarllen ar-lein."),
        url="https://ota.bodleian.ox.ac.uk/repository/xmlui/handle/20.500.12024/A17946", lang="en"),
    "dwb-powel": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Powel, David (c. 1540–1598), cleric and historian", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("How Powel prepared Humphrey Llwyd’s translation of the Welsh chronicle and printed it in 1584.",
              "Sut y paratôdd Powel gyfieithiad Humphrey Llwyd o’r cronicl Cymraeg a’i argraffu yn 1584."),
        url="https://biography.wales/article/s-POWE-DAV-1540", url_cy="https://bywgraffiadur.cymru/article/s-POWE-DAV-1540"),
    "gwaith-maredudd": dict(
        short=("Gwaith Maredudd ap Rhys, 2003", "Gwaith Maredudd ap Rhys, 2003"),
        t="Gwaith Maredudd ap Rhys a’i Gyfoedion", by=("edited by Enid Roberts, Centre for Advanced Welsh and Celtic Studies, Aberystwyth, 2003", "golygwyd gan Enid Roberts, Canolfan Uwchefrydiau Cymreig a Cheltaidd, Aberystwyth, 2003"),
        note=("Maredudd’s cywydd thanking Ifan ap Tudur for a fishing net, with the four lines on Madog, and the editor’s note on the manuscripts and on Willem’s lost Madoc. Free to read online.",
              "Cywydd Maredudd i ddiolch i Ifan ap Tudur am rwyd bysgota, gyda’r pedair llinell am Fadog, a nodyn y golygydd ar y llawysgrifau ac ar Fadoc coll Willem. Am ddim i’w ddarllen ar-lein."),
        url="https://repository.uwtsd.ac.uk/id/eprint/2610/", lang="cy"),
    "dwb-llwyd": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Llwyd, Humphrey (c. 1527–1568), antiquary and map-maker", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("His Cronica Walliae, finished in 1559 with material of his own added, the basis of Powel’s Historie of Cambria of 1584.",
              "Ei Cronica Walliae, a orffennwyd yn 1559 gyda deunydd o’i waith ei hun wedi’i ychwanegu, sail Historie of Cambria Powel yn 1584."),
        url="https://biography.wales/article/s12-LLWY-HUM-1527", url_cy="https://bywgraffiadur.cymru/article/s12-LLWY-HUM-1527"),
    "dwb-llwyd-empire": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Llwyd, Humphrey (c. 1527–1568), antiquary and map-maker", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Llwyd’s Commentarioli Britannicae descriptionis fragmentum (Cologne, 1572) was published in English by Thomas Twyne as The breviary of Britayne (1573); Llwyd is now credited with inventing the term British Empire.",
              "Cyhoeddwyd Commentarioli Britannicae descriptionis fragmentum Llwyd (Cwlen, 1572) yn Saesneg gan Thomas Twyne fel The breviary of Britayne (1573); mae Llwyd bellach yn cael y clod am ddyfeisio’r term British Empire."),
        url="https://biography.wales/article/s12-LLWY-HUM-1527", url_cy="https://bywgraffiadur.cymru/article/s12-LLWY-HUM-1527"),
    "richmond-dee": dict(
        short=("Richmond upon Thames local history", "Hanes lleol Richmond upon Thames"),
        t="Elizabeth I and Dr John Dee", by=("London Borough of Richmond upon Thames, Local Studies", "Bwrdeistref Richmond upon Thames, Astudiaethau Lleol"),
        note=("How on 3 October 1580 Dee went to the queen at Richmond to set out the lands in the west she could call her own.",
              "Sut yr aeth Dee at y frenhines yn Richmond ar 3 Hydref 1580 i osod allan y tiroedd yn y gorllewin y gallai eu galw’n eiddo iddi."),
        url="https://www.richmond.gov.uk/elizabeth_i_and_dr_john_dee", lang="en"),
    "historia-brittonum": dict(
        short=("Historia Brittonum", "Historia Brittonum"),
        t="History of the Britons (Historia Brittonum)", by=("translated by J. A. Giles, Project Gutenberg", "cyfieithiad Saesneg J. A. Giles, Project Gutenberg"),
        note=("The History of the Britons, gathered in Gwynedd about 829, which tells of Brutus and how Britain took its name from him.",
              "Hanes y Brythoniaid, a gasglwyd yng Ngwynedd tua 829, sy’n adrodd am Brutus a sut y cafodd Prydain ei henw ganddo."),
        url="https://www.gutenberg.org/ebooks/1972", lang="en"),
    "geoffrey-evans": dict(
        short=("Geoffrey of Monmouth", "Sieffre o Fynwy"),
        t="Histories of the Kings of Britain, by Geoffrey of Monmouth", by=("translated by Sebastian Evans, J. M. Dent, 1904", "cyfieithiad Saesneg Sebastian Evans, J. M. Dent, 1904"),
        note=("Geoffrey’s History of the Kings of Britain, about 1136, in the translation quoted here. Free to read online.",
              "Hanes Brenhinoedd Prydain gan Sieffre, tua 1136, yn y cyfieithiad a ddyfynnir yma. Am ddim i’w ddarllen ar-lein."),
        url="https://archive.org/details/geoffreyofmonmou00geofuoft", lang="en"),
    "adam-usk": dict(
        short=("Adam of Usk", "Adda o Frynbuga"),
        t="Chronicon Adae de Usk, A.D. 1377–1421", by=("Edward Maunde Thompson (ed. and trans.), London, 1904", "Edward Maunde Thompson (gol. a chyf.), Llundain, 1904"),
        note=("Adam of Usk copied Owain Glyndŵr’s letter of 1401 to Robert III, King of Scots, into his chronicle. Free to read online.",
              "Copïodd Adda o Frynbuga lythyr Owain Glyndŵr at Robert III, brenin yr Alban, yn 1401 i’w gronicl. Am ddim i’w ddarllen ar-lein."),
        url="https://archive.org/details/chroniconadaedeu00adamuoft", lang="en"),
    # ---------- the Britons in Brittany (story-brittany.html) ----------
    "gildas-giles": dict(
        short=("Gildas", "Gildas"),
        t="On the Ruin of Britain (De Excidio Britanniae), by Gildas", by=("translated by J. A. Giles, Project Gutenberg", "cyfieithiad Saesneg J. A. Giles, Project Gutenberg"),
        note=("Gildas, a pupil of Illtud, writing in the sixth century: chapter 14 on the men who went with Maximus and never returned, chapter 25 on the Britons who sailed beyond the seas.",
              "Gildas, disgybl Illtud, yn ysgrifennu yn y chweched ganrif: pennod 14 am y gwŷr a aeth gyda Maximus ac na ddaethant yn ôl, pennod 25 am y Brythoniaid a hwyliodd dros y moroedd."),
        url="https://www.gutenberg.org/ebooks/1949", lang="en"),
    "jordanes-mierow": dict(
        short=("Jordanes", "Jordanes"),
        t="The Origin and Deeds of the Goths (Getica), by Jordanes, sections 237–238", by=("translated by Charles C. Mierow, 1915; text at the Celtic Literature Collective", "cyfieithiad Saesneg Charles C. Mierow, 1915"),
        note=("Written about 551: Riotimus, king of the Brittones, came with twelve thousand men by way of the Ocean to help the emperor Anthemius against Euric.",
              "Ysgrifennwyd tua 551: daeth Riotimus, brenin y Brythoniaid, â deuddeng mil o wŷr ar hyd y Cefnfor i gynorthwyo’r ymerawdwr Anthemius yn erbyn Euric."),
        url="https://maryjones.us/ctexts/jordanes.html", lang="en"),
    "tours-461": dict(
        short=("Council of Tours, 461", "Cyngor Tours, 461"),
        t="Council of Tours", by=("Wikipedia, from the acts of the council", "Wikipedia, o weithredoedd y cyngor"),
        note=("The last of the eight bishops to sign the canons of 461 was Mansuetus, episcopus Britannorum, bishop of the Britons.",
              "Yr olaf o’r wyth esgob i lofnodi canonau 461 oedd Mansuetus, episcopus Britannorum, esgob y Brythoniaid."),
        url="https://en.wikipedia.org/wiki/Council_of_Tours", lang="en"),
    "riothamus-wiki": dict(
        short=("Riothamus", "Riothamus"),
        t="Riothamus", by=("Wikipedia, with the texts of Jordanes, Sidonius Apollinaris (Letters III.9) and Gregory of Tours (Histories II.18)", "Wikipedia, gyda thestunau Jordanes, Sidonius Apollinaris (Llythyrau III.9) a Gregori o Tours (Hanesion II.18)"),
        note=("The letter of Sidonius to Riothamus, the twelve thousand men, and the Britons driven from Bourges with many killed at Déols.",
              "Llythyr Sidonius at Riothamus, y deuddeng mil o wŷr, a’r Brythoniaid a yrrwyd o Bourges a llawer wedi’u lladd yn Déols."),
        url="https://en.wikipedia.org/wiki/Riothamus", lang="en"),
    "samson-life": dict(
        short=("Life of Samson", "Buchedd Samson"),
        t="Samson of Dol", by=("Wikipedia, from the Life of Samson (written between about 610 and 820)", "Wikipedia, o Fuchedd Samson (a ysgrifennwyd rhwng tua 610 ac 820)"),
        note=("His parents Amon of Dyfed and Anna of Gwent, Illtud’s school, the abbacy of Caldey, Cornwall, Dol, his plea to Childebert for Iudual, and the council in Paris.",
              "Ei rieni, Amon o Ddyfed ac Anna o Went, ysgol Illtud, abadaeth Ynys Bŷr, Cernyw, Dol, ei ble at Childebert dros Iudual, a’r cyngor ym Mharis."),
        url="https://en.wikipedia.org/wiki/Samson_of_Dol", lang="en"),
    # ---------- the Aberfan disaster (story-aberfan.html) ----------
    "aberfan-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Aberfan disaster", by=("Wikipedia, drawing on the Tribunal report (1967) and McLean and Johnes (2000)", "Wikipedia, ar sail adroddiad y Tribiwnlys (1967) a McLean a Johnes (2000)"),
        note=("The tip, the morning of 21 October 1966, the rescue, the earlier slides and the council’s letters about the “Danger from Coal Slurry being tipped at the rear of the Pantglas Schools”, and the Tribunal’s 76 days and 136 witnesses.",
              "Y domen, bore 21 Hydref 1966, yr achub, y llithriadau cynharach a llythyrau’r cyngor am y perygl o’r slyri glo a domennid y tu cefn i ysgolion Pantglas, a 76 diwrnod a 136 tyst y Tribiwnlys."),
        url="https://en.wikipedia.org/wiki/Aberfan_disaster", url_cy="https://cy.wikipedia.org/wiki/Trychineb_Aberfan"),
    "aberfan-bar": dict(
        short=("British Academy Review", "British Academy Review"),
        t="Lessons from the Aberfan disaster and its aftermath", by=("Iain McLean, British Academy Review", "Iain McLean, British Academy Review"),
        note=("By the historian of the disaster: 109 children and five teachers died in the school, 144 in all; the Tribunal found the Coal Board wholly at fault; the fund reached £1.75m; the Charity Commission’s demands; the £150,000 taken for the tips, returned in 1997, and £1.5m in 2007.",
              "Gan hanesydd y trychineb: bu farw 109 o blant a phump o athrawon yn yr ysgol, 144 i gyd; canfu’r Tribiwnlys mai’r Bwrdd Glo oedd yn llwyr ar fai; cyrhaeddodd y gronfa £1.75m; gofynion y Comisiwn Elusennau; y £150,000 a gymerwyd at y tomenni, a roddwyd yn ôl yn 1997, a £1.5m yn 2007."),
        url="https://www.thebritishacademy.ac.uk/publishing/review/12/lessons-aberfan-disaster-and-its-aftermath/", lang="en"),
    "aberfan-gov": dict(
        short=("Tribunal report, 1967", "Adroddiad y Tribiwnlys, 1967"),
        t="The Aberfan Disaster, 21 October 1966", by=("UK Government, from the Report of the Tribunal (HMSO, 1967)", "Llywodraeth y DU, o Adroddiad y Tribiwnlys (HMSO, 1967)"),
        note=("Quotes the report: “a terrifying tale of bungling ineptitude”, and “Not villains but decent men, led astray by foolishness or by ignorance or by both in combination”.",
              "Yn dyfynnu’r adroddiad: “hanes brawychus am anallu trwsgl”, a “Nid dihirod ond dynion gweddus, wedi’u camarwain gan ffolineb neu gan anwybodaeth neu gan y ddau ynghyd”."),
        url="https://assets.publishing.service.gov.uk/media/5a790a75e5274a2acd18bbf6/InquiriesIncidentTheAberfanDisaster21October1966.pdf", lang="en"),
    "aberfan-1967": dict(
        short=("Commons debate, 1967", "Dadl Tŷ’r Cyffredin, 1967"),
        t="1967 speech on the Aberfan Inquiry", by=("David Gibson-Watt MP, House of Commons", "David Gibson-Watt AS, Tŷ’r Cyffredin"),
        note=("Tells of the 1963 letters from Mr Jones, the Borough Engineer, and quotes the Tribunal’s first finding: “Blame for the disaster rests upon the National Coal Board.”",
              "Yn sôn am lythyrau 1963 gan Mr Jones, Peiriannydd y Fwrdeistref, ac yn dyfynnu canfyddiad cyntaf y Tribiwnlys: ar y Bwrdd Glo Cenedlaethol y mae’r bai am y trychineb."),
        url="https://www.ukpol.co.uk/?p=49575", lang="en"),
    "aberfan-hansard-1997": dict(
        short=("Hansard, 1997", "Hansard, 1997"),
        t="Aberfan: written answers, 31 July 1997", by=("Hansard, House of Commons: Ted Rowlands asks, Ron Davies answers", "Hansard, Tŷ’r Cyffredin: Ted Rowlands yn gofyn, Ron Davies yn ateb"),
        note=("“I shall be making available a grant of £150,000 to repay the sum originally contributed.”",
              "“Byddaf yn rhoi grant o £150,000 i ad-dalu’r swm a gyfrannwyd yn wreiddiol.”"),
        url="https://api.parliament.uk/historic-hansard/written-answers/1997/jul/31/aberfan", lang="en"),
    "aberfan-oxford-2007": dict(
        short=("University of Oxford, 2007", "Prifysgol Rhydychen, 2007"),
        t="Iain McLean, campaigner for Aberfan community, welcomes funding announcement", by=("Department of Politics and International Relations, University of Oxford, 2 February 2007", "Adran Gwleidyddiaeth a Chysylltiadau Rhyngwladol, Prifysgol Rhydychen, 2 Chwefror 2007"),
        note=("£2m from the National Assembly for Wales: £1.5m for the Aberfan Memorial Charity and £500,000 for the Aberfan Education Charity.",
              "£2m gan Gynulliad Cenedlaethol Cymru: £1.5m i Elusen Goffa Aberfan a £500,000 i Elusen Addysg Aberfan."),
        url="https://politics.ox.ac.uk/news/iain-mclean-campaigner-aberfan-community-welcomes-funding-announcment", lang="en"),
    "aberfan-cadw": dict(
        short=("Cadw", "Cadw"),
        t="Aberfan: Cemetery, Garden of Remembrance and Former Tip and Slide Area", by=("Cadw, Register of Parks and Gardens of Special Historic Interest in Wales, grade II*", "Cadw, Cofrestr Parciau a Gerddi o Ddiddordeb Hanesyddol Arbennig yng Nghymru, gradd II*"),
        note=("Low walls of water-worn stone trace the plan of the school in the garden; in the cemetery two long rows of linked white arches mark the graves of 106 of the 144.",
              "Mae waliau isel o gerrig afon yn dilyn cynllun yr ysgol yn yr ardd; yn y fynwent mae dwy res hir o fwâu gwyn ynghlwm yn nodi beddau 106 o’r 144."),
        url="https://cadwpublic-api.azurewebsites.net/reports/parkgarden/FullReport?id=256", lang="en"),
    "aberfan-merthyr-60": dict(
        short=("Merthyr Tydfil council", "Cyngor Merthyr Tudful"),
        t="60th anniversary of the Aberfan disaster: commemorative events", by=("Merthyr Tydfil County Borough Council, 2026", "Cyngor Bwrdeistref Sirol Merthyr Tudful, 2026"),
        note=("The annual memorial service at Aberfan Cemetery at 9.15 on 21 October 2026, and the commemoration at the Memorial Garden.",
              "Y gwasanaeth coffa blynyddol ym Mynwent Aberfan am 9.15 ar 21 Hydref 2026, a’r coffâd yn yr Ardd Goffa."),
        url="https://www.merthyr.gov.uk/resident/60th-anniversary-of-the-aberfan-disaster/commemorative-events/", lang="en"),
    "aberfan-pa-60": dict(
        short=("PA report, 2026", "Adroddiad PA, 2026"),
        t="‘Aberfan will always be in our hearts’, King tells survivors and families", by=("Press Association, in the Irish News, 21 October 2026", "Press Association, yn yr Irish News, 21 Hydref 2026"),
        note=("The King, the Queen and the Prince of Wales at the memorial garden; “We have heard stories of heartbreak, but also of heroism”; the Memorial Tree at Ynysowen school with its clock at 9.13.",
              "Y Brenin, y Frenhines a Thywysog Cymru yn yr ardd goffa; “Rydym wedi clywed straeon am dorcalon, ond hefyd am arwriaeth”; y Goeden Goffa yn ysgol Ynysowen a’i chloc ar 9.13."),
        url="https://www.irishnews.com/news/uk/aberfan-will-always-be-in-our-hearts-king-tells-survivors-and-families-YXIEXH22O5NHFHVJZ5OHF3N77M/", lang="en"),
    # ---------- MAC and the Free Wales Army (story-mac.html, story-fwa.html, src/mac.py) ----------
    "mac-wiki": dict(
        short=("Wikipedia: MAC", "Wikipedia: MAC"),
        t="Mudiad Amddiffyn Cymru",
        by=("Wikipedia, drawing on John Humphries, Freedom Fighters (2008), and Wyn Thomas’s interviews", "Wikipedia, ar sail Freedom Fighters John Humphries (2008) a chyfweliadau Wyn Thomas"),
        note=("MAC’s campaign date by date: Tryweryn and Gellilydan in 1963, Clywedog, the pipelines, the investiture targets, Abergele, the arrests and the trial at Mold.",
              "Ymgyrch MAC fesul dyddiad: Tryweryn a Gellilydan yn 1963, Clywedog, y pibellau, targedau’r Arwisgo, Abergele, yr arestio a’r achos yn yr Wyddgrug."),
        url="https://en.wikipedia.org/wiki/Mudiad_Amddiffyn_Cymru", lang="en"),
    "jenkins-wiki": dict(
        short=("Wikipedia: John Jenkins", "Wikipedia: John Jenkins"),
        t="John Barnard Jenkins",
        by=("Wikipedia, drawing mainly on Wyn Thomas, John Jenkins: The Reluctant Revolutionary? (Y Lolfa, 2019)", "Wikipedia, ar sail John Jenkins: The Reluctant Revolutionary? gan Wyn Thomas (Y Lolfa, 2019) yn bennaf"),
        note=("His life from Cardiff and Penybryn to the army, his reasons, the campaign, the trial, prison and his death in 2020, with his own words to the police and to Wyn Thomas.",
              "Ei fywyd o Gaerdydd a Phen-y-bryn i’r fyddin, ei resymau, yr ymgyrch, yr achos, y carchar a’i farw yn 2020, gyda’i eiriau ei hun wrth yr heddlu ac wrth Wyn Thomas."),
        url="https://en.wikipedia.org/wiki/John_Barnard_Jenkins", lang="en"),
    "temple-wcia": dict(
        short=("WCIA", "WCIA"),
        t="The Bombing of Wales’ Temple of Peace, November 1967",
        by=("Welsh Centre for International Affairs, Cardiff", "Canolfan Materion Rhyngwladol Cymru, Caerdydd"),
        note=("The bomb in the early hours of 17 November 1967, on the day civil servants were to meet there to plan the investiture, and the appeal that restored the building.",
              "Y bom yn oriau mân 17 Tachwedd 1967, ar y diwrnod yr oedd gweision sifil i gwrdd yno i gynllunio’r Arwisgo, a’r apêl a adferodd yr adeilad."),
        url="https://www.wcia.org.uk/?p=45986", lang="en"),
    "post-abergele": dict(
        short=("Daily Post, 2017", "Daily Post, 2017"),
        t="The ‘Abergele Martyrs’ killed in bomb explosion",
        by=("Daily Post, north Wales", "Daily Post, gogledd Cymru"),
        note=("Alwyn Jones, 22, a labourer, and George Taylor, 37, a painter, both council workers; the inquest verdict of accidental death; George Taylor’s family’s doubts.",
              "Alwyn Jones, 22, labrwr, a George Taylor, 37, paentiwr, y ddau’n gweithio i’r cyngor; dyfarniad y cwest mai damwain oedd hi; amheuon teulu George Taylor."),
        url="https://www.dailypost.co.uk/news/north-wales-news/abergele-martyrs-killed-bomb-explosion-14852293", lang="en"),
    "post-plots": dict(
        short=("Daily Post, 2019", "Daily Post, 2019"),
        t="The bizarre plots to stop Prince Charles’s investiture",
        by=("Daily Post, north Wales, for the fiftieth anniversary", "Daily Post, gogledd Cymru, ar yr hanner canmlwyddiant"),
        note=("MAC’s bombs on investiture day, Ian Cox, John Jenkins’s words that the bombs were ‘never planted or timed to hurt people’, and the Free Wales Army’s publicity, march at Machynlleth and 53-day trial.",
              "Bomiau MAC ar ddydd yr Arwisgo, Ian Cox, geiriau John Jenkins na chafodd y bomiau ‘erioed eu gosod na’u hamseru i niweidio pobl’, a chyhoeddusrwydd Byddin Rhyddid Cymru, ei gorymdaith ym Machynlleth a’i hachos 53 diwrnod."),
        url="https://dailypost.co.uk/news/north-wales-news/bizarre-plots-stop-prince-charles-16497777", lang="en"),
    "post-parade-2009": dict(
        short=("Daily Post, 2009", "Daily Post, 2009"),
        t="Parade to commemorate Abergele Martyrs",
        by=("Daily Post, north Wales", "Daily Post, gogledd Cymru"),
        note=("The parade on the fortieth anniversary, and the yearly gatherings at Abergele from 1970 to 1999.",
              "Yr orymdaith ar y deugeinfed pen-blwydd, a’r cynulliadau blynyddol yn Abergele o 1970 hyd 1999."),
        url="https://www.dailypost.co.uk/news/north-wales-news/parade-commemorate-abergele-martyrs-2787304", lang="en"),
    "vittle-review": dict(
        short=("Arwel Vittle, 2023", "Arwel Vittle, 2023"),
        t="Charles and the Welsh Revolt",
        by=("Arwel Vittle, Y Lolfa, 2023; the link is Nation.Cymru’s review", "Arwel Vittle, Y Lolfa, 2023; adolygiad Nation.Cymru yw’r ddolen"),
        note=("The protests against the investiture, peaceful and violent: John Jenkins’s campaign, Ian Cox, the Free Wales Army’s trial, and the police unit set up at Shrewsbury.",
              "Y protestiadau yn erbyn yr Arwisgo, heddychlon a threisgar: ymgyrch John Jenkins, Ian Cox, achos Byddin Rhyddid Cymru, a’r uned heddlu a sefydlwyd yn Amwythig."),
        url="https://nation.cymru/culture/monday-review-charles-and-the-welsh-revolt-by-arwel-vittle", lang="en"),
    "investiture-wiki": dict(
        short=("Wikipedia: the investiture", "Wikipedia: yr Arwisgo"),
        t="Investiture of Charles, Prince of Wales",
        by=("Wikipedia", "Wikipedia"),
        note=("The ceremony of 1 July 1969, its television audience of about 19 million in Britain, and the protests against it, Dafydd Iwan’s Carlo among them.",
              "Seremoni 1 Gorffennaf 1969, ei chynulleidfa deledu o tua 19 miliwn ym Mhrydain, a’r protestiadau yn ei herbyn, gan gynnwys Carlo Dafydd Iwan."),
        url="https://en.wikipedia.org/wiki/Investiture_of_Charles,_Prince_of_Wales", lang="en"),
    "cayo-dwb": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
        t="Cayo-Evans, William Edward Julian (1937–1995), political activist",
        by=("Lyn Ebenezer, Dictionary of Welsh Biography, 2016", "Lyn Ebenezer, Y Bywgraffiadur Cymreig, 2016"),
        note=("His life from Glandenys to Silian: Malaya, the horses, the Free Wales Army from Llyn Celyn in 1965 to the trial of 1969, the government papers of 1999, and how he is remembered.",
              "Ei fywyd o Landenys i Silian: Malaya, y ceffylau, Byddin Rhyddid Cymru o Lyn Celyn yn 1965 hyd achos 1969, papurau’r llywodraeth yn 1999, a sut y’i cofir."),
        url="https://biography.wales/article/s10-CAYO-JUL-1937", url_cy="https://bywgraffiadur.cymru/article/s10-CAYO-JUL-1937"),
    "fwa-wiki": dict(
        short=("Wikipedia: the FWA", "Wikipedia: y FWA"),
        t="Free Wales Army",
        by=("Wikipedia, drawing on Humphries (2008), Wyn Thomas (2019, 2022) and Vittle (2023)", "Wikipedia, ar sail Humphries (2008), Wyn Thomas (2019, 2022) a Vittle (2023)"),
        note=("The badge and uniforms, Dublin in 1966, the arms found near Tregaron, the arrests of 26 February 1969, the trial: six convicted and three cleared, and the pub named after Cayo.",
              "Y bathodyn a’r lifrai, Dulyn yn 1966, yr arfau a gafwyd ger Tregaron, arestio 26 Chwefror 1969, yr achos: chwech yn euog a thri’n rhydd, a’r dafarn a enwyd ar ôl Cayo."),
        url="https://en.wikipedia.org/wiki/Free_Wales_Army", lang="en"),
    "coslett-wiki": dict(
        short=("Wikipedia: Dennis Coslett", "Wikipedia: Dennis Coslett"),
        t="Dennis Coslett",
        by=("Wikipedia, drawing on obituaries in The Independent, The Daily Telegraph and The Times, 2004", "Wikipedia, ar sail ysgrifau coffa yn The Independent, The Daily Telegraph a The Times, 2004"),
        note=("His life from Carmarthen and Llangennech to the Free Wales Army, the trial, his books and his funeral.",
              "Ei fywyd o Gaerfyrddin a Llangennech i Fyddin Rhyddid Cymru, yr achos, ei lyfrau a’i angladd."),
        url="https://en.wikipedia.org/wiki/Dennis_Coslett", lang="en"),

    # ---------- Tryweryn and Capel Celyn (story-tryweryn.html) ----------
    "hansard-tryweryn": dict(
        short=("Hansard, 1957", "Hansard, 1957"),
        t="Liverpool Corporation Bill [Lords] (By Order), House of Commons, 3 July 1957", by=("Hansard, Parliamentary Debates, volume 572", "Hansard, Dadleuon Seneddol, cyfrol 572"),
        note=("T. W. Jones, member for Merioneth, moves that the House “declines to give a Second Reading to a Bill which proposes to uproot an entire community”, and says the people of Wales have never felt so intense on any subject this century.",
              "Mae T. W. Jones, aelod Meirionnydd, yn cynnig bod y Tŷ yn gwrthod rhoi Ail Ddarlleniad i fesur sy’n bwriadu diwreiddio cymuned gyfan, ac yn dweud na fu pobl Cymru erioed yn teimlo mor gryf am unrhyw bwnc yn y ganrif hon."),
        url="https://api.parliament.uk/historic-hansard/commons/1957/jul/03/liverpool-corporation-bill-lords-by-order", lang="en"),
    "hansard-tryweryn-debate": dict(
        short=("Hansard, 3 July 1957", "Hansard, 3 Gorffennaf 1957"),
        t="Liverpool Corporation Bill [Lords]: the second reading debate, House of Commons, 3 July 1957", by=("Hansard, Parliamentary Debates, volume 572, columns 1174–1223", "Hansard, Dadleuon Seneddol, cyfrol 572, colofnau 1174–1223"),
        note=("Goronwy Roberts (Caernarvon) seconds the amendment: sixteen farms would be drowned or made useless, more than 800 acres of farm land flooded, and some seventy people live in the valley; Cledwyn Hughes, Eirene White, Clement Davies, Raymond Gower, James Griffiths, S. O. Davies and Idwal Jones speak for Wales, and Tudor Watkins winds up; Henry Brooke, Minister of Housing and Minister for Welsh Affairs, speaks for the bill; Division No. 161: Ayes 166, Noes 117.",
              "Mae Goronwy Roberts (Caernarfon) yn eilio’r gwelliant: byddai un fferm ar bymtheg yn cael eu boddi neu eu gwneud yn ddiwerth, mwy nag 800 erw o dir fferm dan ddŵr, a rhyw saith deg o bobl yn byw yn y cwm; mae Cledwyn Hughes, Eirene White, Clement Davies, Raymond Gower, James Griffiths, S. O. Davies ac Idwal Jones yn siarad dros Gymru, a Tudor Watkins yn cloi; mae Henry Brooke, y Gweinidog Tai a’r Gweinidog dros Faterion Cymreig, yn siarad o blaid y mesur; Rhaniad Rhif 161: O blaid 166, Yn erbyn 117."),
        url="https://api.parliament.uk/historic-hansard/commons/1957/jul/03/mode-of-operation", lang="en"),
    "nlw-tryweryn": dict(
        short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
        t="Tryweryn: learning resource", by=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
        note=("The Library’s timeline of the drowning: the Liverpool Daily Post of 22 December 1955, the march through Liverpool on 21 November 1956 and the council’s vote of 95 to 1, the third reading on 31 July 1957 by a majority of 96, the work begun on 2 August 1960, the chapel taken down in June 1964, the opening on 21 October 1965, and the vote of 1997.",
              "Llinell amser y Llyfrgell o’r boddi: Liverpool Daily Post 22 Rhagfyr 1955, yr orymdaith drwy Lerpwl ar 21 Tachwedd 1956 a phleidlais y cyngor o 95 i 1, y trydydd darlleniad ar 31 Gorffennaf 1957 o fwyafrif o 96, dechrau’r gwaith ar 2 Awst 1960, tynnu’r capel i lawr ym Mehefin 1964, yr agoriad ar 21 Hydref 1965, a phleidlais 1997."),
        url="https://www.library.wales/discover-learn/education/learning-resources/tryweryn", lang="en"),
    "dwb-watkin-jones": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Jones (Mrowiec), Elizabeth May Watkin (1907–1965), teacher and campaigner", by=("Ffion Mair Jones, Dictionary of Welsh Biography, 2022", "Ffion Mair Jones, Y Bywgraffiadur Cymreig, 2022"),
        note=("Teacher at Capel Celyn school and secretary of the Capel Celyn Defence Committee, formed on 23 March 1956 with Dafydd Roberts as chairman; her letters, meetings and television appearances; the march through Liverpool led by Gwynfor Evans on 21 November 1956; her death on 21 June 1965.",
              "Athrawes yn ysgol Capel Celyn ac ysgrifennydd Pwyllgor Amddiffyn Capel Celyn, a ffurfiwyd ar 23 Mawrth 1956 gyda Dafydd Roberts yn gadeirydd; ei llythyrau, ei chyfarfodydd a’i hymddangosiadau ar y teledu; yr orymdaith drwy Lerpwl dan arweiniad Gwynfor Evans ar 21 Tachwedd 1956; ei marw ar 21 Mehefin 1965."),
        url="https://biography.wales/article/s14-JONE-WAT-1907", url_cy="https://bywgraffiadur.cymru/article/s14-JONE-WAT-1907"),
    "dwb-dafydd-roberts": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Roberts, Dafydd (1892–1965), chairman of Capel Celyn Defence Committee", by=("John Lewis Jones, Dictionary of Welsh Biography, 2001", "John Lewis Jones, Y Bywgraffiadur Cymreig, 2001"),
        note=("Born at Weirglodd-ddu, later farmed Cae Fadog; a postman for more than forty years and a chapel elder; chairman of the Defence Committee to the end; died 11 October 1965, shortly before the opening of the reservoir, and buried at Llanycil.",
              "Ganed yn Weirglodd-ddu, ffermiodd Gae Fadog yn ddiweddarach; postmon am fwy na deugain mlynedd a blaenor; cadeirydd y Pwyllgor Amddiffyn hyd y diwedd; bu farw 11 Hydref 1965, ychydig cyn agor y gronfa, a’i gladdu yn Llanycil."),
        url="https://biography.wales/article/s2-ROBE-DAF-1892", url_cy="https://bywgraffiadur.cymru/article/s2-ROBE-DAF-1892"),
    "bbc-tryweryn-2005": dict(
        short=("BBC News, 2005", "BBC News, 2005"),
        t="Official apology over Tryweryn", by=("BBC News, 19 October 2005", "BBC News, 19 Hydref 2005"),
        note=("Liverpool City Council votes unanimously for the apology, quoted in full; the First Minister Rhodri Morgan welcomes it, and Elfyn Llwyd says it should be accepted in the way it is offered.",
              "Mae Cyngor Dinas Lerpwl yn pleidleisio’n unfrydol dros yr ymddiheuriad, a ddyfynnir yn llawn; mae’r Prif Weinidog Rhodri Morgan yn ei groesawu, a dywed Elfyn Llwyd y dylid ei dderbyn yn y ffordd y’i cynigir."),
        url="https://news.bbc.co.uk/2/hi/uk_news/wales/4354256.stm", lang="en"),
    "bbc-tryweryn-roderick": dict(
        short=("BBC News, 2005", "BBC News, 2005"),
        t="City’s apology for drowned valley", by=("BBC News, 11 October 2005, with Vaughan Roderick", "BBC News, 11 Hydref 2005, gyda Vaughan Roderick"),
        note=("Mike Storey: “What happened to the people in the valleys was wrong and I think now is the right time to say sorry.” Vaughan Roderick: “It would not be an exaggeration to say that the road to the National Assembly for Wales began in Tryweryn.”",
              "Mike Storey: roedd yr hyn a ddigwyddodd i bobl y cymoedd yn anghywir, a nawr yw’r amser i ddweud sori. Vaughan Roderick: ni fyddai’n gor-ddweud mai yn Nhryweryn y dechreuodd y ffordd i Gynulliad Cenedlaethol Cymru."),
        url="https://news.bbc.co.uk/2/hi/uk_news/wales/4331812.stm", lang="en"),
    "pcw-cofiwch": dict(
        short=("People’s Collection Wales", "Casgliad y Werin"),
        t="Cofiwch Dryweryn: one hundred and counting!", by=("People’s Collection Wales", "Casgliad y Werin Cymru"),
        note=("Meic Stephens painted the first Cofiwch Dryweryn at Llanrhystud; after the wall was attacked in 2019, more than a hundred new murals were painted across Wales.",
              "Meic Stephens a baentiodd y Cofiwch Dryweryn cyntaf yn Llanrhystud; wedi i’r wal gael ei difrodi yn 2019, paentiwyd mwy na chant o furluniau newydd ledled Cymru."),
        url="https://www.peoplescollection.wales/blogs/cofiwch-dryweryn-%E2%80%93-one-hundred-and-counting", lang="en"),

    # ---------- How Wales moved the world: the industrial revolution (src/industry.py) ----------
    "unesco-blaenavon": dict(
        short=('UNESCO', 'UNESCO'),
        t='Blaenavon Industrial Landscape', by=('UNESCO World Heritage List, inscribed 2000', 'Rhestr Treftadaeth y Byd UNESCO, 2000'),
        note=('It shows “the pre-eminence of South Wales as the world’s major producer of iron and coal in the 19th century”.',
              'Mae’n dangos mai de Cymru oedd prif gynhyrchydd haearn a glo y byd yn y 19eg ganrif.'),
        url='https://whc.unesco.org/en/list/984', lang='en'),
    "guinness-loco": dict(
        short=('Guinness World Records', 'Guinness World Records'),
        t='First steam locomotive to run on rails', by=('Guinness World Records', 'Guinness World Records'),
        note=('The first steam locomotive to run on rails was Richard Trevithick’s, built at the Penydarren ironworks, Merthyr Tydfil; it first ran on 21 February 1804.',
              'Injan Richard Trevithick, a adeiladwyd yng ngwaith haearn Penydarren, Merthyr Tudful, oedd yr injan stêm gyntaf i redeg ar gledrau; rhedodd gyntaf ar 21 Chwefror 1804.'),
        url='https://www.guinnessworldrecords.com/world-records/454107-first-steam-locomotive-to-run-on-rails', lang='en'),
    "graces-penydarren": dict(
        short=('Grace’s Guide', 'Grace’s Guide'),
        t='Richard Trevithick: Merthyr Tramroad Trial', by=('Grace’s Guide to British Industrial History', 'Grace’s Guide, hanes diwydiannol Prydain'),
        note=('Homfray bet Crawshay 500 guineas; on 21 February 1804 the engine took 10 tons of iron in five wagons and 70 men the 9¾ miles from Penydarren to Abercynon in 4 hours 5 minutes.',
              'Rhoddodd Homfray fet o 500 gini â Crawshay; ar 21 Chwefror 1804 cariodd yr injan 10 tunnell o haearn mewn pum wagen a 70 o ddynion y 9¾ milltir o Benydarren i Abercynon mewn 4 awr a 5 munud.'),
        url='https://www.gracesguide.co.uk/Richard_Trevithick:_Merthyr_Tramroad_Trial', lang='en'),
    "tfw-trevithick": dict(
        short=('Transport for Wales', 'Trafnidiaeth Cymru'),
        t='Richard Trevithick', by=('Transport for Wales, Railway 200', 'Trafnidiaeth Cymru, Rheilffordd 200'),
        note=('Trevithick’s locomotive, built for Samuel Homfray, hauled 10 tonnes of iron the nine miles from Penydarren to Abercynon on 21 February 1804.',
              'Tynnodd injan Trevithick, a adeiladwyd i Samuel Homfray, 10 tunnell o haearn y naw milltir o Benydarren i Abercynon ar 21 Chwefror 1804.'),
        url='https://tfw.wales/railway-200/richard-trevithick', lang='en'),
    "guinness-mumbles": dict(
        short=('Guinness World Records', 'Guinness World Records'),
        t='First regular passenger railway service', by=('Guinness World Records', 'Guinness World Records'),
        note=('The first regular passenger railway service began on the Oystermouth Railway, Swansea, on 25 March 1807, run by Benjamin French for £20 a year.',
              'Dechreuodd y gwasanaeth teithwyr rheolaidd cyntaf ar reilffordd ar Reilffordd Ystumllwynarth, Abertawe, ar 25 Mawrth 1807, dan ofal Benjamin French am £20 y flwyddyn.'),
        url='https://www.guinnessworldrecords.com/world-records/114288-first-regular-passenger-railway-service', lang='en'),
    "cadw-dowlais": dict(
        short=('Cadw landscape survey', 'Arolwg tirwedd Cadw'),
        t='Merthyr Tydfil historic landscape: Dowlais', by=('Historic landscape characterisation for Cadw (Glamorgan-Gwent Archaeological Trust, now Heneb)', 'Nodweddu tirwedd hanesyddol i Cadw (Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, Heneb bellach)'),
        note=('Dowlais became “the largest ironworks in the world” in the 19th century; the rails for the Stockton and Darlington Railway were made there in 1821.',
              'Daeth Dowlais yn waith haearn mwyaf y byd yn y bedwaredd ganrif ar bymtheg; yno y gwnaed cledrau Rheilffordd Stockton a Darlington yn 1821.'),
        url='https://heneb.org.uk/archive/ggat/cadw/historic_landscape/Merthyr_Tydfil/English/Merthyr_008.htm', lang='en'),
    "graces-dowlais": dict(
        short=('Grace’s Guide', 'Grace’s Guide'),
        t='Dowlais Ironworks', by=('Grace’s Guide to British Industrial History', 'Grace’s Guide, hanes diwydiannol Prydain'),
        note=('In 1845 the works had 18 furnaces and 7,300 workers and made about 89,000 tons of iron a year; Lady Charlotte Guest helped run it.',
              'Yn 1845 roedd gan y gwaith 18 ffwrnais a 7,300 o weithwyr a gwnâi tua 89,000 tunnell o haearn y flwyddyn; helpodd yr Arglwyddes Charlotte Guest i’w redeg.'),
        url='https://www.gracesguide.co.uk/Dowlais_Ironworks', lang='en'),
    "wiki-dowlais": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Dowlais Ironworks', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('Foreign orders in 1835–36 included rails for the Berlin and Leipzig Railway and the St Petersburg line; Dowlais was the first to license the Bessemer process and made steel from 1865.',
              'Roedd archebion tramor 1835–36 yn cynnwys cledrau i Reilffordd Berlin a Leipzig a lein St Petersburg; Dowlais oedd y cyntaf i gymryd trwydded proses Bessemer a gwnâi ddur o 1865.'),
        url='https://en.wikipedia.org/wiki/Dowlais_Ironworks', lang='en'),
    "wiki-cyfarthfa": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Cyfarthfa Ironworks', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('Cyfarthfa made cannon for the Board of Ordnance; Nelson visited in 1802, and its iron rails drew a representative from the Tsar of Russia.',
              'Gwnâi Cyfarthfa ynnau mawr i’r Bwrdd Ordnans; ymwelodd Nelson yn 1802, a denodd ei gledrau haearn gynrychiolydd Tsar Rwsia.'),
        url='https://en.wikipedia.org/wiki/Cyfarthfa_Ironworks', lang='en'),
    "wiki-gilchrist": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Sidney Gilchrist Thomas', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('His cousin Percy Gilchrist, chemist at Blaenavon, proved the method; it was announced in 1878 and was “especially valuable on the continent of Europe”.',
              'Profodd ei gefnder Percy Gilchrist, cemegydd ym Mlaenafon, y dull; fe’i cyhoeddwyd yn 1878 ac roedd yn arbennig o werthfawr ar gyfandir Ewrop.'),
        url='https://en.wikipedia.org/wiki/Sidney_Gilchrist_Thomas', lang='en'),
    "wiki-glamcanal": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Glamorganshire Canal', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('Opened to Cardiff on 10 February 1794, about 25 miles with some 50 locks; the sea lock opened in June 1798 with a naval procession and ships’ guns.',
              'Agorodd i Gaerdydd ar 10 Chwefror 1794, tua 25 milltir gyda rhyw 50 o lociau; agorodd y loc môr ym mis Mehefin 1798 gyda gorymdaith lyngesol a gynnau llongau.'),
        url='https://en.wikipedia.org/wiki/Glamorganshire_Canal', lang='en'),
    "unesco-pontcysyllte": dict(
        short=('UNESCO', 'UNESCO'),
        t='Pontcysyllte Aqueduct and Canal', by=('UNESCO World Heritage List, inscribed 2009', 'Rhestr Treftadaeth y Byd UNESCO, 2009'),
        note=('Telford’s aqueduct is “a pioneering masterpiece of engineering”.',
              'Mae traphont ddŵr Telford yn gampwaith peirianneg arloesol.'),
        url='https://whc.unesco.org/en/list/1303', lang='en'),
    "museum-cardiff": dict(
        short=('Amgueddfa Cymru', 'Amgueddfa Cymru'),
        t='Cardiff: Coal and Shipping Metropolis of the World', by=('Amgueddfa Cymru, National Museum Wales', 'Amgueddfa Cymru'),
        note=('Cardiff exported about 2 million tons of coal in 1862 and 10.7 million in 1913; before 1914 its cargo tonnage “outstripped that of either London or Liverpool”; about 250 tramp steamers were owned there in 1910.',
              'Allforiodd Caerdydd tua 2 filiwn tunnell o lo yn 1862 a 10.7 miliwn yn 1913; cyn 1914 roedd ei thunelledd cargo yn fwy na Llundain neu Lerpwl; roedd tua 250 o longau tramp yn eiddo iddi yn 1910.'),
        url='https://museum.wales/articles/1034/Cardiff--Coal-and-Shipping-Metropolis-of-the-World', lang='en'),
    "agor-coal": dict(
        short=('AGOR timeline', 'Llinell amser AGOR'),
        t='South Wales Coalfield timeline', by=('AGOR, the South Wales Coalfield collection', 'AGOR, casgliad Maes Glo De Cymru'),
        note=('1840: the first cargo of coal shipped abroad, Cardiff to Nantes. 1851: an Admiralty report finds south Wales steam coal most suitable for the Royal Navy. 1855: the first train of Rhondda steam coal reaches Cardiff.',
              '1840: y llwyth glo cyntaf i fynd dramor, Caerdydd i Nantes. 1851: adroddiad i’r Morlys yn barnu mai glo ager de Cymru yw’r mwyaf addas i’r Llynges Frenhinol. 1855: y trên cyntaf o lo ager y Rhondda yn cyrraedd Caerdydd.'),
        url='https://www.agor.org.uk/cwm/timeline.asp', lang='en'),
    "vicsoc-exchange": dict(
        short=('Victorian Society', 'Y Gymdeithas Fictoraidd'),
        t='Cardiff Coal Exchange', by=('The Victorian Society, Top Ten Endangered Buildings', 'Y Gymdeithas Fictoraidd, y deg adeilad mwyaf mewn perygl'),
        note=('Built in 1884–86 by Seward and Thomas, Grade II* listed; the world’s coal prices were set there, and the first £1 million cheque was signed there in 1904.',
              'Codwyd yn 1884–86 gan Seward a Thomas, rhestredig Gradd II*; yno y pennid prisiau glo’r byd, ac yno y llofnodwyd y siec £1 miliwn gyntaf yn 1904.'),
        url='https://www.victoriansociety.org.uk/endangered-buildings/cardiff-coal-exchange-on-victorian-societys-top-ten-endangered-buildings-list-for-the-second-time/', lang='en'),
    "pcw-cheque": dict(
        short=('People’s Collection Wales', 'Casgliad y Werin'),
        t='The Coal Exchange, Cardiff', by=('People’s Collection Wales', 'Casgliad y Werin Cymru'),
        note=('Records the world’s first recorded £1m cheque, written at the Coal Exchange in 1904 to sign a deal.',
              'Yn cofnodi siec £1m gyntaf y byd i’w chofnodi, a ysgrifennwyd yn y Gyfnewidfa Lo yn 1904 i selio bargen.'),
        url='https://www.peoplescollection.wales/items/546926', lang='en'),
    "cbh-cheque": dict(
        short=('Cardiff Bay Heritage', 'Treftadaeth Bae Caerdydd'),
        t='Commerce', by=('Cardiff Bay Heritage', 'Treftadaeth Bae Caerdydd'),
        note=('The Coal Exchange, “the hub for trade in coal”, opened in 1888; the first £1m cheque “was written here in 1904”.',
              'Agorodd y Gyfnewidfa Lo, canolbwynt y fasnach lo, yn 1888; ysgrifennwyd y siec £1m gyntaf yma yn 1904.'),
        url='https://cardiffbayheritage.org.uk/en/commerce', lang='en'),
    "wiki-exchange": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Coal Exchange', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('“At one time the price of the world’s coal was determined here”; up to 200 men on the floor at the midday peak and some 10,000 people a day; the first £1,000,000 deal was agreed here in 1904.',
              'Ar un adeg pennid pris glo’r byd yma; hyd at 200 o ddynion ar y llawr yn yr awr brysuraf a rhyw 10,000 o bobl y dydd; cytunwyd y fargen £1,000,000 gyntaf yma yn 1904.'),
        url='https://en.wikipedia.org/wiki/Coal_Exchange', lang='en'),
    "bbc-exchange": dict(
        short=('BBC Wales History', 'Hanes Cymru y BBC'),
        t='Cardiff Coal Exchange: economic centre to entertainment venue', by=('Phil Carradice, BBC Wales History blog, 2012', 'Phil Carradice, blog Hanes Cymru y BBC, 2012'),
        note=('Opened on 1 February 1886; this telling dates the first £1 million deal to 1901.',
              'Agorwyd ar 1 Chwefror 1886; mae’r fersiwn hwn yn dyddio’r fargen £1 miliwn gyntaf i 1901.'),
        url='https://www.bbc.co.uk/blogs/waleshistory/2012/01/cardiff_coal_exchange_economic_centre_entertainment_venue.html', lang='en'),
    "wiki-barry": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Barry Docks', by=('Wikipedia, citing W. Minchinton (2013) and others', 'Wikipedia, yn dyfynnu W. Minchinton (2013) ac eraill'),
        note=('Water first admitted 29 June 1889, opened 18 July 1889, promoted by David Davies and John Cory; in 1913 Barry exported 11.05 million tons and was the busiest coal port in the world, ahead of Cardiff’s 10.6 million.',
              'Daeth y dŵr i mewn gyntaf 29 Mehefin 1889, agorwyd 18 Gorffennaf 1889, dan arweiniad David Davies a John Cory; yn 1913 allforiodd y Barri 11.05 miliwn tunnell a hi oedd porthladd glo prysuraf y byd, o flaen 10.6 miliwn Caerdydd.'),
        url='https://en.wikipedia.org/wiki/Barry_Docks', lang='en'),
    "port-fuelling": dict(
        short=('University of Portsmouth', 'Prifysgol Portsmouth'),
        t='Fuelling mobility: coal and Britain’s naval power, c. 1870–1914', by=('Research paper, University of Portsmouth', 'Papur ymchwil, Prifysgol Portsmouth'),
        note=('Welsh steam coal was “universally agreed to be of the highest quality for steam engines”; the Admiralty kept a list of approved collieries from the 1840s, with a naval captain at Cardiff; in 1889 the First Lord called Welsh coal the only home fuel fit for the navy; Welsh merchants traded with foreign navies in peacetime.',
              'Cytunid yn gyffredinol mai glo ager Cymru oedd o’r ansawdd gorau i injans stêm; cadwai’r Morlys restr o lofeydd o’r 1840au, gyda chapten llynges yng Nghaerdydd; yn 1889 galwodd yr Arglwydd Cyntaf lo Cymru yr unig danwydd cartref addas i’r llynges; masnachai masnachwyr Cymru â llyngesau tramor adeg heddwch.'),
        url='https://pure.port.ac.uk/ws/portalfiles/portal/7282023/Fuelling_mobility.pdf', lang='en'),
    "museum-maritime": dict(
        short=('Amgueddfa Cymru', 'Amgueddfa Cymru'),
        t='Wales, a modern maritime nation', by=('Amgueddfa Cymru, National Museum Wales', 'Amgueddfa Cymru'),
        note=('South Wales steam coal had the place oil has today; ships that burned it no longer depended on the wind and arrived sooner and more reliably.',
              'Roedd gan lo ager y de y lle sydd gan olew heddiw; nid oedd llongau a’i llosgai yn dibynnu ar y gwynt mwyach, a chyrhaeddent yn gynt ac yn fwy dibynadwy.'),
        url='https://museum.wales/blog/1063/Wales--a-modern-maritime-nation/', lang='en'),
    "museum-antarctic": dict(
        short=('Amgueddfa Cymru', 'Amgueddfa Cymru'),
        t='Fuelling Antarctic exploration: The Crown Patent Fuel Company in Cardiff', by=('Amgueddfa Cymru, National Museum Wales', 'Amgueddfa Cymru'),
        note=('Scott made Cardiff the Terra Nova’s home port; the Crown Patent Fuel Company gave 300 tons of fuel blocks and south Wales coal companies 100 tons of steam coal.',
              'Gwnaeth Scott Gaerdydd yn borthladd cartref y Terra Nova; rhoddodd Cwmni Crown Patent Fuel 300 tunnell o flociau tanwydd a chwmnïau glo’r de 100 tunnell o lo ager.'),
        url='https://museum.wales/articles/1133/Fuelling-Antarctic-exploration-The-Crown-Patent-Fuel-Company-in-Cardiff', lang='en'),
    "swansea-copper": dict(
        short=('Swansea Council', 'Cyngor Abertawe'),
        t='Lower Swansea Valley', by=('City and County of Swansea', 'Dinas a Sir Abertawe'),
        note=('In the 19th century Swansea was the world’s leading centre for smelting copper ore, and smelted about 90% of the UK’s copper.',
              'Yn y bedwaredd ganrif ar bymtheg Abertawe oedd prif ganolfan toddi mwyn copr y byd, a thoddai tua 90% o gopr y Deyrnas Unedig.'),
        url='https://www.swansea.gov.uk/lowerswanseavalley', lang='en'),
    "ref-copperopolis": dict(
        short=('Swansea University', 'Prifysgol Abertawe'),
        t='Copperopolis: Regenerating and Transforming an Industrial Landscape in the Lower Swansea Valley', by=('Swansea University, REF impact case study', 'Prifysgol Abertawe, astudiaeth achos REF'),
        note=('The Lower Swansea Valley was a world centre for copper smelting by the end of the 1700s, and Swansea led the world until the 1870s; the Hafod works was built in 1810.',
              'Roedd Cwm Tawe Isaf yn ganolfan toddi copr byd-eang erbyn diwedd y 1700au, ac Abertawe ar flaen y byd hyd y 1870au; codwyd gwaith yr Hafod yn 1810.'),
        url='https://impact.ref.ac.uk/casestudies/CaseStudy.aspx?Id=5913', lang='en'),
    "vsb-hafod": dict(
        short=('Visit Swansea Bay', 'Croeso Bae Abertawe'),
        t='Hafod Copperworks', by=('Visit Swansea Bay', 'Croeso Bae Abertawe'),
        note=('The Hafod works, run by the Vivians from 1810 to 1924, was perhaps the largest and most up-to-date copperworks in the world; ore came from Cornwall, then Chile and Australia, and Captain David Morgan brought ore from Chile.',
              'Gwaith yr Hafod, dan y Vivianiaid o 1810 hyd 1924, oedd efallai’r gwaith copr mwyaf a mwyaf modern yn y byd; deuai mwyn o Gernyw, yna Chile ac Awstralia.'),
        url='https://www.visitswanseabay.com/blog/post/discover-with-jo-hafod-copperworks/', lang='en'),
    "wiki-slate": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Slate industry in Wales', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('Output peaked at over half a million tons in 1898 with about 17,000 men; Penrhyn and Dinorwig were the two largest slate quarries in the world and the Oakeley the largest slate mine; Germany became a market after the Hamburg fire of 1842; Porthmadog built 201 ships between 1836 and 1880.',
              'Cyrhaeddodd y cynnyrch dros hanner miliwn tunnell yn 1898 gyda thua 17,000 o ddynion; Penrhyn a Dinorwig oedd dwy chwarel lechi fwyaf y byd a’r Oakeley y gloddfa lechi fwyaf; daeth yr Almaen yn farchnad wedi tân Hamburg yn 1842; adeiladodd Porthmadog 201 o longau rhwng 1836 a 1880.'),
        url='https://en.wikipedia.org/wiki/Slate_industry_in_Wales', lang='en'),
    "festrail-history": dict(
        short=('Ffestiniog Railway', 'Rheilffordd Ffestiniog'),
        t='History of the Ffestiniog Railway', by=('Ffestiniog and Welsh Highland Railways', 'Rheilffyrdd Ffestiniog ac Eryri'),
        note=('Incorporated 1832 and worked by gravity and horses; Princess and Mountaineer entered service in October 1863; passenger trains from 1864, the first on a narrow gauge in Britain; Little Wonder was shown in 1870 before engineers including the Imperial Russian Commission.',
              'Corfforwyd yn 1832 a gweithiai gyda disgyrchiant a cheffylau; daeth Princess a Mountaineer i wasanaeth ym mis Hydref 1863; trenau teithwyr o 1864, y cyntaf ar gledrau cul ym Mhrydain; dangoswyd Little Wonder yn 1870 o flaen peirianwyr gan gynnwys Comisiwn Ymerodrol Rwsia.'),
        url='https://www.festrail.co.uk/?p=14945', lang='en'),
    "wiki-littlewonder": dict(
        short=('Wikipedia', 'Wikipedia'),
        t='Festiniog Railway Little Wonder', by=('Wikipedia, with its sources', 'Wikipedia, gyda’i ffynonellau'),
        note=('In the 1870 trials, watched by the Imperial Russian Commissioners and the Commissioners of the Indian Government, Little Wonder hauled 112 wagons (206 tons) at an average of 12.5 mph.',
              'Yn nhreialon 1870, o flaen Comisiynwyr Ymerodrol Rwsia a Chomisiynwyr Llywodraeth India, tynnodd Little Wonder 112 o wagenni (206 tunnell) ar gyfartaledd o 12.5 milltir yr awr.'),
        url='https://en.wikipedia.org/wiki/Festiniog_Railway_Little_Wonder', lang='en'),
    # ---------- the Welsh Not long read (src/welshnot.py), each source opened and read November 2026 ----------
    "wn-hop": dict(
        short=("History of Parliament", "Hanes y Senedd"),
        t="St David’s Day: Parliament and the Welsh Language (Part One)", by=("The History of Parliament Trust, 1 March 2018", "Ymddiriedolaeth Hanes y Senedd, 1 Mawrth 2018"),
        note=("The 1535 Act said the Welsh “daily use a speech nothing like nor consonant to the natural mother tongue used within this realm”, imposed English in the courts and barred those who spoke only Welsh from public office.",
              "Dywedai Deddf 1535 fod y Cymry’n arfer “iaith nad yw’n debyg nac yn gydnaws â’r famiaith naturiol”, gosododd y Saesneg yn y llysoedd a gwahardd y rhai a siaradai Gymraeg yn unig rhag swyddi cyhoeddus."),
        url="https://historyofparliament.com/2018/03/01/st-davids-day-parliament-and-the-welsh-language-part-one/", lang="en"),
    "wn-act1536": dict(
        short=("legislation.gov.uk", "legislation.gov.uk"),
        t="Laws in Wales Act 1535 (27 Hen. 8 c. 26)", by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
        note=("The Act’s record: repealed on 21 December 1993 by the Welsh Language Act 1993.",
              "Cofnod y Ddeddf: fe’i diddymwyd ar 21 Rhagfyr 1993 gan Ddeddf yr Iaith Gymraeg 1993."),
        url="https://www.legislation.gov.uk/aep/Hen8/27/26/contents", lang="en"),
    "wn-courts1942": dict(
        short=("Welsh Courts Act 1942", "Deddf Llysoedd Cymru 1942"),
        t="Welsh Courts Act 1942, section 1", by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
        note=("“Section seventeen of the statute 27 Hen. 8. c. 26 … is hereby repealed”, and Welsh “may be used in any court in Wales by any party or witness who considers that he would otherwise be at any disadvantage”.",
              "Diddymwyd adran 17 o Ddeddf 27 Harri VIII p. 26, a chaniatawyd defnyddio’r Gymraeg “mewn unrhyw lys yng Nghymru” gan unrhyw un a fyddai fel arall dan anfantais."),
        url="https://www.legislation.gov.uk/ukpga/Geo6/5-6/40/section/1/enacted", lang="en"),
    "wn-symons": dict(
        short=("Blue Books, 1847", "Y Llyfrau Gleision, 1847"),
        t="Reports of the Commissioners of Inquiry into the State of Education in Wales (1847)", by=("The Blue Books Reports, National Library of Wales", "Adroddiadau’r Llyfrau Gleision, Llyfrgell Genedlaethol Cymru"),
        note=("Symons’s own words: “The Welsh language is a vast drawback to Wales, and a manifold barrier to the moral progress and commercial prosperity of the people. It is not easy to over-estimate its evil effects.”",
              "Geiriau Symons ei hun: “The Welsh language is a vast drawback to Wales…” (yr anfantais enfawr), a “Nid hawdd gorbwysleisio ei heffeithiau drwg.”"),
        url="https://www.library.wales/discover-learn/digital-exhibitions/books/the-blue-books-reports", lang="en"),
    "wn-nlw-bluebooks": dict(
        short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
        t="The Blue Books of 1847", by=("National Library of Wales, digital gallery", "Llyfrgell Genedlaethol Cymru, oriel ddigidol"),
        note=("The three commissioners, Lingen, Symons and Johnson, Anglicans who spoke no Welsh; the furore that named the reports Brad y Llyfrau Gleision; and Kenneth O. Morgan’s words, “the Glencoe and the Amritsar of Welsh history”.",
              "Y tri chomisiynydd, Lingen, Symons a Johnson, Anglicaniaid di-Gymraeg; y cynnwrf a roddodd yr enw Brad y Llyfrau Gleision; a geiriau Kenneth O. Morgan, “Glencoe ac Amritsar hanes Cymru”."),
        url="https://www.library.wales/discover/digital-gallery/printed-material/the-blue-books-of-1847/", lang="en"),
    "wn-welshnot": dict(
        short=("Welsh Not, Wikipedia", "Welsh Not, Wikipedia"),
        t="Welsh Not", by=("Wikipedia, drawing on Martin Johnes, Welsh Not (University of Wales Press, 2024)", "Wikipedia, ar sail Martin Johnes, Welsh Not (Gwasg Prifysgol Cymru, 2024)"),
        note=("Its many names; used from the 1790s to about 1900, most of all in the first half of the 1800s; brought in by teachers, not by any government; and Johnes’s finding that schools which shut Welsh out were poor at teaching English.",
              "Ei enwau niferus; fe’i defnyddiwyd o’r 1790au hyd tua 1900, yn bennaf yn hanner cyntaf y 1800au; athrawon a’i cyflwynodd, nid llywodraeth; a chanfyddiad Johnes fod ysgolion a gaeai’r Gymraeg allan yn wael am ddysgu Saesneg."),
        url="https://en.wikipedia.org/wiki/Welsh_Not", url_cy="https://cy.wikipedia.org/wiki/Welsh_Not"),
    "wn-trysorfa": dict(
        short=("Trysorfa y Plant, 1879", "Trysorfa y Plant, 1879"),
        t="“Y Welsh Note”, Trysorfa y Plant, October 1879", by=("Scan on Wikimedia Commons", "Sgan ar Wikimedia Commons"),
        note=("The page itself, with its picture: “forty or fifty years ago the children of the day schools of Wales knew well what the Welsh Note was.”",
              "Y dudalen ei hun, a’i llun: “ddeugain a hanner can’ mlynedd yn ol, gwyddai plant ysgolion dyddiol Cymru yn dda beth oedd Welsh Note.”"),
        url="https://commons.wikimedia.org/wiki/File:%22Y_Welsh_Note%22._Trysorfa_y_Plant.png"),
    "wn-did": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Davies, Dan Isaac (1839–1887), a pioneer of the teaching of Welsh in schools", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("The society founded at the Aberdare National Eisteddfod in 1885; Tair Miliwn o Gymry Dwyieithawg; Welsh made a grant-earning subject in 1886; his evidence to the royal commission, which took up his ideas in 1888.",
              "Y gymdeithas a sefydlwyd yn Eisteddfod Genedlaethol Aberdâr yn 1885; Tair Miliwn o Gymry Dwyieithawg; y Gymraeg yn bwnc a enillai grant yn 1886; ei dystiolaeth i’r comisiwn brenhinol, a fabwysiadodd ei syniadau yn 1888."),
        url="https://biography.wales/article/s-DAVI-ISA-1839", url_cy="https://bywgraffiadur.cymru/article/s-DAVI-ISA-1839"),
    "wn-beasley": dict(
        short=("IWA, 2012", "IWA, 2012"),
        t="The Rosa Parks of the Welsh language movement", by=("Institute of Welsh Affairs, Agenda, October 2012", "Sefydliad Materion Cymreig, Agenda, Hydref 2012"),
        note=("Trefor and Eileen Beasley of Llangennech refused English-only rate demands from 1952 to 1960; bailiffs took their furniture, piano and food; Saunders Lewis praised them in Tynged yr Iaith.",
              "Gwrthododd Trefor ac Eileen Beasley o Langennech filiau trethi uniaith Saesneg o 1952 hyd 1960; aeth y beilïaid â’u dodrefn, eu piano a’u bwyd; canmolodd Saunders Lewis hwy yn Tynged yr Iaith."),
        url="https://www.iwa.wales/agenda/2012/10/the-rosa-parks-of-the-welsh-language-movement/", lang="en"),
    "wn-tynged": dict(
        short=("Tynged yr Iaith", "Tynged yr Iaith"),
        t="Tynged yr Iaith", by=("Wikipedia", "Wikipedia"),
        note=("Broadcast on 13 February 1962; Welsh would end as a living language “about the beginning of the twenty-first century” if the trend went on; the Beasleys held up as the model.",
              "Fe’i darlledwyd ar 13 Chwefror 1962; byddai’r Gymraeg yn darfod fel iaith fyw “tua dechrau’r unfed ganrif ar hugain” pe parhâi’r duedd; y Beasleys yn batrwm."),
        url="https://en.wikipedia.org/wiki/Tynged_yr_Iaith", url_cy="https://cy.wikipedia.org/wiki/Tynged_yr_Iaith"),
    "wn-cymdeithas": dict(
        short=("Cymdeithas yr Iaith", "Cymdeithas yr Iaith"),
        t="Welsh Language Society", by=("Wikipedia", "Wikipedia"),
        note=("Founded at Pontarddulais on 4 August 1962; the first protest on Trefechan Bridge, where about seventy people stopped the traffic for half an hour; over a thousand in court for its campaigns; S4C and the 2011 Measure.",
              "Fe’i sefydlwyd ym Mhontarddulais ar 4 Awst 1962; y brotest gyntaf ar Bont Trefechan, lle ataliodd tua saith deg o bobl y drafnidiaeth am hanner awr; dros fil yn y llys dros ei hymgyrchoedd; S4C a Mesur 2011."),
        url="https://en.wikipedia.org/wiki/Welsh_Language_Society", url_cy="https://cy.wikipedia.org/wiki/Cymdeithas_yr_Iaith_Gymraeg"),
    "wn-act1967": dict(
        short=("Welsh Language Act 1967", "Deddf yr Iaith 1967"),
        t="Welsh Language Act 1967", by=("Wikipedia", "Wikipedia"),
        note=("Royal Assent on 27 July 1967; Welsh in the courts and on official forms; the 1746 rule that ‘England’ included Wales repealed; partly based on the Hughes Parry report of 1965.",
              "Cydsyniad Brenhinol ar 27 Gorffennaf 1967; y Gymraeg yn y llysoedd ac ar ffurflenni swyddogol; diddymu rheol 1746 fod ‘England’ yn cynnwys Cymru; yn rhannol ar sail adroddiad Hughes Parry yn 1965."),
        url="https://en.wikipedia.org/wiki/Welsh_Language_Act_1967", lang="en"),
    "wn-measure": dict(
        short=("Welsh Language Measure 2011", "Mesur y Gymraeg 2011"),
        t="Welsh Language (Wales) Measure 2011, section 1", by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
        note=("“(1) The Welsh language has official status in Wales.”", "“(1) Mae statws swyddogol i’r Gymraeg yng Nghymru.”"),
        url="https://www.legislation.gov.uk/mwa/2011/1/section/1", lang="en"),
    # ---------- Yma o Hyd: how the Welsh language came back (src/welshrevival.py), each source opened and read November 2026 ----------
    "wr-census2021": dict(
        short=("Census 2021", "Cyfrifiad 2021"),
        t="Welsh language, Wales: Census 2021", by=("Office for National Statistics, 6 December 2022", "Y Swyddfa Ystadegau Gwladol, 6 Rhagfyr 2022"),
        note=("An estimated 538,000 usual residents aged three and over (17.8%) could speak Welsh; 562,000 (19.0%) in 2011.",
              "Amcangyfrif o 538,000 o breswylwyr arferol tair oed a hŷn (17.8%) a allai siarad Cymraeg; 562,000 (19.0%) yn 2011."),
        url="https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/language/bulletins/welshlanguagewales/census2021", lang="en"),
    "wr-census2001": dict(
        short=("Amgueddfa Cymru", "Amgueddfa Cymru"),
        t="The Welsh language today", by=("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
        note=("2001: “for the first time in over a century” the number and share of speakers rose, from 508,000 (18.7%) in 1991 to 582,000 (20.8%), thanks to Welsh-medium schools and adult learners; more young speakers for the third census running.",
              "2001: “am y tro cyntaf ers dros ganrif” cododd nifer a chyfran y siaradwyr, o 508,000 (18.7%) yn 1991 i 582,000 (20.8%), diolch i ysgolion Cymraeg a dysgwyr sy’n oedolion; mwy o siaradwyr ifanc am y trydydd cyfrifiad yn olynol."),
        url="https://museum.wales/articles/1223/Y-Gymraeg-heddiw"),
    "wr-aps": dict(
        short=("Annual Population Survey", "Arolwg Blynyddol o’r Boblogaeth"),
        t="Welsh language data from the Annual Population Survey: July 2025 to June 2026", by=("Welsh Government", "Llywodraeth Cymru"),
        note=("27.4% of people aged three and over said they could speak Welsh, about 845,200; children aged 3 to 15 were the most likely, at 48.3%. The Government says the survey should not be compared directly with the census.",
              "Dywedodd 27.4% o bobl tair oed a hŷn eu bod yn gallu siarad Cymraeg, tua 845,200; plant 3 i 15 oed oedd fwyaf tebygol, 48.3%. Dywed y Llywodraeth na ddylid cymharu’r arolwg yn uniongyrchol â’r cyfrifiad."),
        url="https://www.gov.wales/node/79526"),
    "wr-ifan-dwb": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Edwards, Sir Ifan ab Owen (1895–1970), founder of Urdd Gobaith Cymru", by=("Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig"),
        note=("His letter in Cymru’r Plant, January 1922, led to the Urdd; first camp at Llanuwchllyn 1928, Llangrannog 1932, the Urdd eisteddfod 1929, and the Welsh school at Aberystwyth opened through his efforts in 1939.",
              "Ei lythyr yn Cymru’r Plant, Ionawr 1922, a arweiniodd at yr Urdd; y gwersyll cyntaf yn Llanuwchllyn 1928, Llangrannog 1932, eisteddfod yr Urdd 1929, a’r ysgol Gymraeg yn Aberystwyth a agorwyd drwy ei ymdrech yn 1939."),
        url="https://biography.wales/article/s2-EDWA-OWE-1895", url_cy="https://bywgraffiadur.cymru/article/c2-EDWA-OWE-1895"),
    "wr-urdd": dict(
        short=("Wales.com", "Wales.com"),
        t="The Urdd: a Welsh, welcoming youth movement", by=("Wales.com, Welsh Government", "Wales.com, Llywodraeth Cymru"),
        note=("Founded 1922; 5,000 members within five years and more than 55,000 today; Gwilym Davies’s Message of Peace and Goodwill, sent every 18 May since 1922.",
              "Sefydlwyd 1922; 5,000 o aelodau o fewn pum mlynedd a dros 55,000 heddiw; Neges Heddwch ac Ewyllys Da Gwilym Davies, a anfonir bob 18 Mai er 1922."),
        url="https://wales.com/about/culture/urdd-welsh-welcoming-youth-movement", lang="en"),
    "wr-ysgolgymraeg": dict(
        short=("Ysgol Gymraeg Aberystwyth", "Ysgol Gymraeg Aberystwyth"),
        t="Ysgol Gymraeg Aberystwyth", by=("Wikipedia", "Wikipedia"),
        note=("Set up as a private school in 1939 by Sir Ifan ab Owen Edwards with seven pupils; its first head was Norah Isaac.",
              "Fe’i sefydlwyd yn ysgol breifat yn 1939 gan Syr Ifan ab Owen Edwards gyda saith o ddisgyblion; ei phrifathrawes gyntaf oedd Norah Isaac."),
        url="https://en.wikipedia.org/wiki/Ysgol_Gymraeg_Aberystwyth", url_cy="https://cy.wikipedia.org/wiki/Ysgol_Gymraeg_Aberystwyth"),
    "wr-dewisant": dict(
        short=("Ysgol Dewi Sant", "Ysgol Dewi Sant"),
        t="Ysgol Gymraeg Dewi Sant, Llanelli", by=("Wikipedia", "Wikipedia"),
        note=("Opened on 1 March 1947, the first Welsh-medium school to be run by a local authority.",
              "Agorwyd ar 1 Mawrth 1947, yr ysgol Gymraeg gyntaf i’w rhedeg gan awdurdod lleol."),
        url="https://en.wikipedia.org/wiki/Ysgol_Gymraeg_Dewi_Sant,_Llanelli", lang="en"),
    "wr-glanclwyd": dict(
        short=("Ysgol Glan Clwyd", "Ysgol Glan Clwyd"),
        t="Ysgol Glan Clwyd", by=("Wikipedia", "Wikipedia"),
        note=("Opened in 1956 in Rhyl, the first Welsh-medium secondary school in Wales; moved to St Asaph in 1969.",
              "Agorwyd yn 1956 yn y Rhyl, yr ysgol uwchradd Gymraeg gyntaf yng Nghymru; symudodd i Lanelwy yn 1969."),
        url="https://en.wikipedia.org/wiki/Ysgol_Glan_Clwyd", url_cy="https://cy.wikipedia.org/wiki/Ysgol_Glan_Clwyd"),
    "wr-meithrin": dict(
        short=("Mudiad Meithrin", "Mudiad Meithrin"),
        t="Mudiad Meithrin", by=("Wikipedia", "Wikipedia"),
        note=("Formed in 1971 as Mudiad Ysgolion Meithrin to develop Welsh-medium nursery education; over 650 groups by 1996.",
              "Ffurfiwyd yn 1971 fel Mudiad Ysgolion Meithrin i ddatblygu addysg feithrin Gymraeg; dros 650 o gylchoedd erbyn 1996."),
        url="https://en.wikipedia.org/wiki/Mudiad_Meithrin", url_cy="https://cy.wikipedia.org/wiki/Mudiad_Meithrin"),
    "wr-act1993": dict(
        short=("Welsh Language Act 1993", "Deddf yr Iaith 1993"),
        t="Welsh Language Act 1993 (c. 38), long title", by=("The National Archives, legislation.gov.uk", "Yr Archifau Cenedlaethol, legislation.gov.uk"),
        note=("“An Act to establish a Board having the function of promoting and facilitating the use of the Welsh language”, giving effect to the principle that “the English and Welsh languages should be treated on a basis of equality”.",
              "Deddf i sefydlu Bwrdd i hybu a hwyluso defnyddio’r Gymraeg, ar yr egwyddor y dylid trin y Saesneg a’r Gymraeg ar y sail eu bod yn gyfartal."),
        url="https://www.legislation.gov.uk/ukpga/1993/38/contents", lang="en"),
    "wr-act2025": dict(
        short=("Welsh Language and Education Act 2025", "Deddf y Gymraeg ac Addysg 2025"),
        t="Welsh Language and Education (Wales) Act 2025", by=("Welsh Government", "Llywodraeth Cymru"),
        note=("Passed by the Senedd on 13 May 2025, Royal Assent 7 July 2025; a target of at least a million Welsh speakers by 2050 in the strategy; aims for all pupils to leave school as independent Welsh users; a ‘National Institute for Learning Welsh’ (Part 5, in force 1 August 2027).",
              "Pasiwyd gan y Senedd ar 13 Mai 2025, Cydsyniad Brenhinol 7 Gorffennaf 2025; targed o o leiaf filiwn o siaradwyr Cymraeg erbyn 2050 yn y strategaeth; nod i bob disgybl adael yr ysgol yn ddefnyddiwr Cymraeg annibynnol; Athrofa Dysgu Cymraeg Genedlaethol (Rhan 5, mewn grym o 1 Awst 2027)."),
        url="https://www.gov.wales/welsh-language-and-education-wales-act-2025", url_cy="https://www.legislation.gov.uk/asc/2025/2/contents/welsh"),
    "wr-2050": dict(
        short=("Cymraeg 2050", "Cymraeg 2050"),
        t="Ambitious plans to almost double the number of Welsh speakers launched", by=("Welsh Government, 11 July 2017", "Llywodraeth Cymru, 11 Gorffennaf 2017"),
        note=("A million speakers by 2050; daily use from 10% to 20%; Welsh-medium education from 22% of each year group to 30% by 2031 and 40% by 2050; 150 more Welsh nursery groups in ten years.",
              "Miliwn o siaradwyr erbyn 2050; defnydd dyddiol o 10% i 20%; addysg Gymraeg o 22% o bob grŵp blwyddyn i 30% erbyn 2031 a 40% erbyn 2050; 150 yn rhagor o gylchoedd meithrin mewn deng mlynedd."),
        url="https://www.gov.wales/ambitious-plans-almost-double-number-welsh-speakers-launched"),
    "wr-radiocymru": dict(
        short=("BBC Radio Cymru", "BBC Radio Cymru"),
        t="BBC Radio Cymru", by=("Wikipedia", "Wikipedia"),
        note=("Began broadcasting on 3 January 1977, the first programme an extended news bulletin; Radio Cymru 2 launched for good in 2018.",
              "Dechreuodd ddarlledu ar 3 Ionawr 1977, a’r rhaglen gyntaf yn fwletin newyddion estynedig; lansiwyd Radio Cymru 2 yn barhaol yn 2018."),
        url="https://en.wikipedia.org/wiki/BBC_Radio_Cymru", url_cy="https://cy.wikipedia.org/wiki/BBC_Radio_Cymru"),
    "wr-s4c": dict(
        short=("Timeline of S4C", "Llinell amser S4C"),
        t="Timeline of S4C", by=("Wikipedia", "Wikipedia"),
        note=("1979: both parties promise a Welsh fourth channel, then the new government decides against; licence refusals and sit-ins follow. October 1980: the government reverses after opposition including Gwynfor Evans’s threat of a hunger strike. 1 November 1982, 6pm: S4C launches with Newyddion and Pobol y Cwm.",
              "1979: y ddwy blaid yn addo pedwaredd sianel Gymraeg, yna’r llywodraeth newydd yn penderfynu yn ei herbyn; gwrthod trwyddedau ac eistedd i mewn yn dilyn. Hydref 1980: y llywodraeth yn newid ei meddwl wedi gwrthwynebiad gan gynnwys bygythiad Gwynfor Evans i ymprydio. 1 Tachwedd 1982, 6 yr hwyr: lansio S4C gyda Newyddion a Pobol y Cwm."),
        url="https://en.wikipedia.org/wiki/Timeline_of_S4C", lang="en"),
    "wr-s4c-launch": dict(
        short=("S4C", "S4C"),
        t="S4C", by=("Wikipedia", "Wikipedia"),
        note=("Launched on 1 November 1982; the first programme was a bilingual preview fronted by Owen Edwards, with the first episode of SuperTed.",
              "Lansiwyd ar 1 Tachwedd 1982; y rhaglen gyntaf oedd rhagflas dwyieithog gydag Owen Edwards, a phennod gyntaf SuperTed."),
        url="https://en.wikipedia.org/wiki/S4C", url_cy="https://cy.wikipedia.org/wiki/S4C"),
    "wr-sain": dict(
        short=("Sain", "Sain"),
        t="Sain (record label)", by=("Wikipedia", "Wikipedia"),
        note=("Founded in Cardiff in 1969 by Dafydd Iwan, Huw Jones and Brian Morgan Edwards; first studio opened near Llandwrog in 1975.",
              "Sefydlwyd yng Nghaerdydd yn 1969 gan Dafydd Iwan, Huw Jones a Brian Morgan Edwards; agorwyd y stiwdio gyntaf ger Llandwrog yn 1975."),
        url="https://en.wikipedia.org/wiki/Sain_(record_label)", url_cy="https://cy.wikipedia.org/wiki/Sain"),
    "wr-iwan": dict(
        short=("Dafydd Iwan", "Dafydd Iwan"),
        t="Dafydd Iwan", by=("Wikipedia", "Wikipedia"),
        note=("Imprisoned in 1970 for refusing to pay fines for painting English-only road signs; Yma o Hyd (1983, with Ar Log) reached number one in the UK iTunes chart in January 2020; he sang it at Cardiff City Stadium before the 2022 World Cup play-offs, and Wales qualified for their first World Cup since 1958.",
              "Carcharwyd yn 1970 am wrthod talu dirwyon am beintio arwyddion ffyrdd uniaith Saesneg; aeth Yma o Hyd (1983, gydag Ar Log) i rif un yn siart iTunes y DU ym mis Ionawr 2020; canodd hi yn Stadiwm Dinas Caerdydd cyn gemau ail gyfle Cwpan y Byd 2022, ac aeth Cymru i’w Chwpan y Byd cyntaf ers 1958."),
        url="https://en.wikipedia.org/wiki/Dafydd_Iwan", url_cy="https://cy.wikipedia.org/wiki/Dafydd_Iwan"),
    "wr-mwng": dict(
        short=("Mwng", "Mwng"),
        t="Mwng", by=("Wikipedia", "Wikipedia"),
        note=("Super Furry Animals’ Welsh-language album, released 15 May 2000; it reached number 11, the first Welsh-language album to reach the UK top 20.",
              "Albwm Cymraeg y Super Furry Animals, a ryddhawyd 15 Mai 2000; cyrhaeddodd rif 11, yr albwm Cymraeg cyntaf yn ugain uchaf y DU."),
        url="https://en.wikipedia.org/wiki/Mwng", url_cy="https://cy.wikipedia.org/wiki/Mwng"),
    "wr-nant": dict(
        short=("Nant Gwrtheyrn", "Nant Gwrtheyrn"),
        t="Dr Carl Clowes", by=("Nant Gwrtheyrn, National Welsh Language and Heritage Centre", "Nant Gwrtheyrn, Canolfan Iaith a Threftadaeth Genedlaethol"),
        note=("Founder and first chairman of the trust, whose vision was to revive the abandoned village as a national centre for the Welsh language.",
              "Sylfaenydd a chadeirydd cyntaf yr ymddiriedolaeth, a’i weledigaeth oedd adfywio’r pentref gwag yn ganolfan genedlaethol i’r Gymraeg."),
        url="https://nantgwrtheyrn.org/dr-carl-clowes/"),
    "wr-wicipedia": dict(
        short=("National Library of Wales", "Llyfrgell Genedlaethol Cymru"),
        t="Welsh Wikipedia reaches 100,000 articles", by=("National Library of Wales, 28 March 2018", "Llyfrgell Genedlaethol Cymru, 28 Mawrth 2018"),
        note=("Established in 2003, it passed 100,000 articles in March 2018 and is the most widely used Welsh-language website.",
              "Fe’i sefydlwyd yn 2003, pasiodd 100,000 o erthyglau ym mis Mawrth 2018, a hi yw’r wefan Gymraeg a ddefnyddir fwyaf."),
        url="https://www.library.wales/about-nlw/press-and-news/press-releases/2018-press-releases/welsh-wikipedia-reaches-100000-articles"),
    "wr-domain": dict(
        short=("Nominet", "Nominet"),
        t="First .cymru and .wales websites go live in digital milestone for Wales", by=("Nominet, September 2014", "Nominet, Medi 2014"),
        note=("The first .cymru and .wales sites went live at the launch at the Senedd on 30 September 2014; wider public registration followed in 2015.",
              "Aeth y gwefannau .cymru a .wales cyntaf yn fyw yn y lansiad yn y Senedd ar 30 Medi 2014; daeth cofrestru ehangach i’r cyhoedd yn 2015."),
        url="https://nominet.uk/first-cymru-and-wales-websites-go-live-in-digital-milestone-for-wales/", lang="en"),
    # ---------- the full pages behind the home page facts (src/factplaces.py) ----------
    "orme-visitwales": dict(
        short=("Visit Wales", "Croeso Cymru"),
        t="Great Orme Mines", by=("Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru"),
        note=("The Great Cavern, “the largest prehistoric underground excavation in the world”, in “the oldest metal mine open to the public anywhere in the world”; open mid-March to the end of October.",
              "Yr Ogof Fawr, y cloddiad tanddaearol cynhanesyddol mwyaf yn y byd, yn y mwynglawdd metel hynaf ar agor i’r cyhoedd yn unman yn y byd; ar agor o ganol Mawrth hyd ddiwedd Hydref."),
        url="https://www.visitwales.com/attraction/historic-site/great-orme-mines-527987", lang="en"),
    "orme-liverpool": dict(
        short=("University of Liverpool", "Prifysgol Lerpwl"),
        t="Britain’s earliest mining boom revealed", by=("University of Liverpool news, 15 October 2019", "Newyddion Prifysgol Lerpwl, 15 Hydref 2019"),
        note=("The Orme gave “enough copper to dominate Britain’s metal supply for about two centuries”, with a golden age about 1600–1400 BC.",
              "Rhoddodd y Gogarth ddigon o gopr i reoli cyflenwad metel Prydain am tua dwy ganrif, gydag oes aur tua 1600–1400 CC."),
        url="https://news.liverpool.ac.uk/2019/10/15/britains-earliest-mining-boom-revealed/", lang="en"),
    "orme-subbrit": dict(
        short=("Subterranea Britannica", "Subterranea Britannica"),
        t="Great Orme Mines", by=("Subterranea Britannica, the society for underground sites", "Subterranea Britannica, y gymdeithas safleoedd tanddaearol"),
        note=("“Discovered in 1987 during a landscaping project”; a self-guided tour of a 200 m underground section.",
              "Fe’i darganfuwyd yn 1987 yn ystod cynllun tirlunio; taith hunandywys drwy ran danddaearol 200 m."),
        url="https://www.subbrit.org.uk/sites/great-orme-mines/", lang="en"),
    "llanfair-bangor": dict(
        short=("Bangor University", "Prifysgol Bangor"),
        t="Archive of the month: the Women’s Institute", by=("Bangor University Archives", "Archifau Prifysgol Bangor"),
        note=("“The First British WI was started in Llanfair PG, Anglesey on September 16th, 1915.”",
              "Dechreuwyd Sefydliad y Merched cyntaf Prydain yn Llanfair PG, Ynys Môn, ar 16 Medi 1915."),
        url="https://bangor.ac.uk/news/archive/archive-of-the-month-17963", lang="en"),
    "llanfair-coflein": dict(
        short=("Coflein", "Coflein"),
        t="Llanfair PG Women’s Institute Hall", by=("Coflein, Royal Commission on the Ancient and Historical Monuments of Wales", "Coflein, Comisiwn Brenhinol Henebion Cymru"),
        note=("“Established in September 1915, the branch of the Women’s Institute in Llanfairpwllgwyngyll is the oldest in Britain.” It met first in a cottage, then in the iron hall by the tollhouse.",
              "Sefydlwyd y gangen ym mis Medi 1915, a hi yw’r hynaf ym Mhrydain. Cyfarfu gyntaf mewn bwthyn, yna yn y neuadd haearn wrth y tollty."),
        url="https://coflein.gov.uk/en/site/420753"),
    "pyg-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Pen-y-Gwryd", by=("Wikipedia", "Wikipedia"),
        note=("The farmhouse of 1811 and the inn; Henry and Ann Owen; the Climbers’ Club founded here in May 1898; the 1953 Everest and 1955 Kangchenjunga signatures on the ceiling; the Roman marching camp.",
              "Ffermdy 1811 a’r dafarn; Henry ac Ann Owen; sefydlu’r Climbers’ Club yma ym mis Mai 1898; llofnodion Everest 1953 a Kangchenjunga 1955 ar y nenfwd; y gwersyll ymdaith Rhufeinig."),
        url="https://en.wikipedia.org/wiki/Pen-y-Gwryd", lang="en"),
    "lavernock-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Lavernock", by=("Wikipedia, drawing on George Kemp’s diary", "Wikipedia, ar sail dyddiadur George Kemp"),
        note=("Day by day, 10 to 13 May 1897: Preece’s apparatus on Flat Holm, Marconi’s at Lavernock, the longer aerial, and the messages ‘Are you ready?’, ‘Can you hear me?’, ‘Yes, loud and clear.’",
              "Ddydd wrth ddydd, 10 i 13 Mai 1897: offer Preece ar Ynys Echni, offer Marconi yn Larnog, yr erial hirach, a’r negeseuon ‘Are you ready?’, ‘Can you hear me?’, ‘Yes, loud and clear.’"),
        url="https://en.wikipedia.org/wiki/Lavernock", lang="en"),
    "marconi-urban75": dict(
        short=("urban75", "urban75"),
        t="St Lawrence Church, Lavernock: Marconi and the birth of radio", by=("urban75", "urban75"),
        note=("The church and the bronze plaque put up by the Cardiff Rotary Club in 1948, with photographs.",
              "Yr eglwys a’r plac efydd a godwyd gan Glwb Rotari Caerdydd yn 1948, gyda lluniau."),
        url="https://www.urban75.org/blog/st-lawrence-church-lavernock-south-wales-marconi-and-the-birth-of-radio/", lang="en"),
    "dwb-preece": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Preece, Sir William Henry (1834–1913), electrical engineer", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("Born at Caernarfon; engineer-in-chief of the Post Office from 1892; in 1892 he sent messages through the air across the Bristol Channel between Penarth and Flat Holm.",
              "Ganed yng Nghaernarfon; prif beiriannydd y Swyddfa Bost o 1892; yn 1892 anfonodd negeseuon drwy’r awyr ar draws Môr Hafren rhwng Penarth ac Ynys Echni."),
        url="https://biography.wales/article/s-PREE-HEN-1834", url_cy="https://bywgraffiadur.cymru/article/s-PREE-HEN-1834"),
    "preece-wiki": dict(
        short=("Wikipedia", "Wikipedia"),
        t="William Henry Preece", by=("Wikipedia", "Wikipedia"),
        note=("“Preece became one of Marconi’s most ardent supporters” and gained help from the Post Office for his work.",
              "Daeth Preece yn un o gefnogwyr mwyaf brwd Marconi ac ennill cymorth y Swyddfa Bost i’w waith."),
        url="https://en.wikipedia.org/wiki/William_Henry_Preece", lang="en"),

    # ---------- World firsts badges on person pages ----------
    "dwb-parryjones": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Jones, Thomas Parry (1935–2013), inventor", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("In 1974 his company produced the first breathalyser with an electrochemical sensor.",
              "Yn 1974 cynhyrchodd ei gwmni’r anadliedydd cyntaf â synhwyrydd electrocemegol."),
        url="https://biography.wales/article/s12-JONE-PAR-1935", url_cy="https://bywgraffiadur.cymru/article/s12-JONE-PAR-1935"),
    "dwb-wallace": dict(
        short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
        t="Wallace, Alfred Russel (1823–1913), naturalist", by=("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
        note=("His theory of natural selection was “identical with that being developed by Darwin but independent of him”; their papers were read together at the Linnean Society on 1 July 1858.",
              "Roedd ei ddamcaniaeth am ddethol naturiol yr un fath ag un Darwin ond yn annibynnol arni; darllenwyd eu papurau gyda’i gilydd yng Nghymdeithas Linnaeus ar 1 Gorffennaf 1858."),
        url="https://biography.wales/article/s6-WALL-RUS-1823", url_cy="https://bywgraffiadur.cymru/article/s6-WALL-RUS-1823"),
    "wiki-dillwyn": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Mary Dillwyn", by=("Wikipedia", "Wikipedia"),
        note=("“She is also credited with taking the first known photograph of a snowman, circa 1853.”",
              "Hi sy’n cael y clod am dynnu’r ffotograff cyntaf y gwyddys amdano o ddyn eira, tua 1853."),
        url="https://en.wikipedia.org/wiki/Mary_Dillwyn", lang="en"),
    "wiki-iroberts": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Isaac Roberts", by=("Wikipedia", "Wikipedia"),
        note=("His photograph of the Great Nebula in Andromeda, taken on 29 December 1888, “revealed that the nebula had a spiral structure, which was quite unexpected at the time.”",
              "Dangosodd ei ffotograff o Nifwl Mawr Andromeda, a dynnwyd ar 29 Rhagfyr 1888, fod gan y nifwl siâp troellog, peth annisgwyl iawn ar y pryd."),
        url="https://en.wikipedia.org/wiki/Isaac_Roberts", lang="en"),
    "wiki-josephson": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Brian Josephson", by=("Wikipedia", "Wikipedia"),
        note=("As a PhD student in 1962 he did the research that led to the Josephson effect; Nobel Prize in Physics 1973.",
              "Fel myfyriwr PhD yn 1962 gwnaeth yr ymchwil a arweiniodd at effaith Josephson; Gwobr Nobel mewn Ffiseg 1973."),
        url="https://en.wikipedia.org/wiki/Brian_Josephson", lang="en"),
    "wiki-cooke": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Nicole Cooke", by=("Wikipedia", "Wikipedia"),
        note=("In 2008 she became the first cyclist, man or woman, to be road race World Champion and Olympic gold medallist in the same year.",
              "Yn 2008 hi oedd y beiciwr cyntaf, yn ddyn neu’n fenyw, i fod yn Bencampwr y Byd yn y ras ffordd ac yn enillydd medal aur Olympaidd yn yr un flwyddyn."),
        url="https://en.wikipedia.org/wiki/Nicole_Cooke", lang="en"),
    "wiki-awjones": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Alun Wyn Jones", by=("Wikipedia", "Wikipedia"),
        note=("“He is the world’s most-capped rugby union player, with 158 caps for Wales and 12 for the British & Irish Lions.”",
              "Ef yw’r chwaraewr rygbi’r undeb â’r mwyaf o gapiau yn y byd: 158 i Gymru a 12 i’r Llewod."),
        url="https://en.wikipedia.org/wiki/Alun_Wyn_Jones", lang="en"),
    "wiki-wilde": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Jimmy Wilde", by=("Wikipedia", "Wikipedia"),
        note=("“He was the first official world flyweight champion”, holding the title from 1916 to 1923.",
              "Ef oedd pencampwr pwysau pry swyddogol cyntaf y byd, a daliodd y teitl o 1916 hyd 1923."),
        url="https://en.wikipedia.org/wiki/Jimmy_Wilde", lang="en"),
    "wiki-cjackson": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Colin Jackson", by=("Wikipedia", "Wikipedia"),
        note=("He set the 110 metres hurdles world record, 12.91 s, on 20 August 1993; it stood for nearly thirteen years, until 11 July 2006.",
              "Gosododd record y byd yn y 110 metr dros y clwydi, 12.91 eiliad, ar 20 Awst 1993; safodd am bron i dair blynedd ar ddeg, tan 11 Gorffennaf 2006."),
        url="https://en.wikipedia.org/wiki/Colin_Jackson", lang="en"),
    "wiki-rprice": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Richard Price", by=("Wikipedia", "Wikipedia"),
        note=("“He edited Bayes’s major work An Essay Towards Solving a Problem in the Doctrine of Chances (1763).”",
              "Ef a olygodd brif waith Bayes, An Essay Towards Solving a Problem in the Doctrine of Chances (1763)."),
        url="https://en.wikipedia.org/wiki/Richard_Price", lang="en"),
    "wiki-ejwilliams": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Evan James Williams", by=("Wikipedia", "Wikipedia"),
        note=("“Williams was the first person who experimentally detected muon decay and managed to photograph it”, working with a cloud chamber at Aberystwyth.",
              "Williams oedd y cyntaf i ganfod dadfeiliad mwon mewn arbrawf a llwyddo i’w ffotograffu, gyda siambr gwmwl yn Aberystwyth."),
        url="https://en.wikipedia.org/wiki/Evan_James_Williams", lang="en"),
    "wiki-thomas-splint": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Thomas splint", by=("Wikipedia", "Wikipedia"),
        note=("Introduced by Hugh Owen Thomas; with it “the mortality rate dropped from 80% to 15.6%” for broken thigh bones.",
              "Hugh Owen Thomas a’i cyflwynodd; gydag ef gostyngodd y gyfradd marwolaethau o 80% i 15.6% am glun wedi torri."),
        url="https://en.wikipedia.org/wiki/Thomas_splint", lang="en"),
    "wiki-rjones-surgeon": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Robert Jones (surgeon)", by=("Wikipedia", "Wikipedia"),
        note=("In 1896 he took an X-ray of a boy’s wrist to find a bullet; published in The Lancet in February 1896, “the first published clinical radiograph”.",
              "Yn 1896 tynnodd belydr-X o arddwrn bachgen i ddod o hyd i fwled; cyhoeddwyd yn The Lancet ym mis Chwefror 1896, y radiograff clinigol cyntaf i’w gyhoeddi."),
        url="https://en.wikipedia.org/wiki/Robert_Jones_(surgeon)", lang="en"),
    "wiki-ernestjones": dict(
        short=("Wikipedia", "Wikipedia"),
        t="Ernest Jones", by=("Wikipedia", "Wikipedia"),
        note=("“Jones was the first English-speaking practitioner of psychoanalysis”; he first met Freud in 1908.",
              "Jones oedd y seicdreiddiwr cyntaf yn y byd Saesneg ei iaith; cyfarfu â Freud gyntaf yn 1908."),
        url="https://en.wikipedia.org/wiki/Ernest_Jones_(psychoanalyst)", lang="en"),
}

# person id -> sources for the World first / Welsh first badge on that person's page
FIRST_CITES = {
    "robert-recorde": "dwb-recorde", "william-jones": "dwb-wjones",
    "pryce-pryce-jones": "pryce-storipowys,dwb-pryce", "william-grove": "grove-aps,dwb-grove",
    "william-preece": "g08-bbc-marconi,g21-bbc-marconi-kemp,pi-wpr-dwb", "red-lady-of-paviland": "paviland-museum,paviland-oumnh",
    "madog": "powel-1584", "tom-parry-jones": "dwb-parryjones", "alfred-russel-wallace": "dwb-wallace",
    "mary-dillwyn": "g48-nlw-dillwyn-album,g48-bohata-dillwyn", "isaac-roberts": "g48-bbc-iroberts,g48-jonesbryn-iroberts", "brian-josephson": "g58-cam-josephson,g58-nobel-josephson-facts",
    "nicole-cooke": "g67-ncoo-site", "alun-wyn-jones": "g18-bbc-awj-retire", "jimmy-wilde": "g52-wshof-wilde,g52-bbc-wilde",
    "colin-jackson": "g60-wshof-jackson", "richard-price": "g61-mactutor-price,pv-price-dwb", "evan-james-williams": "g54-aber-ejw,pm-ejw-dwb",
    "hugh-owen-thomas": "g49-rcs-jones,g48-walesonline-hot,pi-hot-dwb", "robert-jones-surgeon": "g49-rcs-jones,g49-pmc-jones",
    "ernest-jones": "g51-bpas-jones,pm-ejon-dwb",
}

from princes import CITES as _PRINCES  # noqa: E402  (the kings and princes of Wales, src/princes.py)
S.update(_PRINCES)
from writers import CITES as _WRITERS  # noqa: E402  (the writers who recorded early Wales, src/writers.py)
S.update(_WRITERS)
from bruts import CITES as _BRUTS  # noqa: E402  (the Bruts, src/bruts.py)
S.update(_BRUTS)
from oldbooks import CITES as _OLDBOOKS  # noqa: E402  (the old books of Wales, src/oldbooks.py)
S.update(_OLDBOOKS)
from onthisday import CITES as _OTD  # noqa: E402  (the sources of On this day, src/onthisday.py)
S.update(_OTD)
from epynt import CITES as _EPYNT  # noqa: E402  (the clearing of Epynt, src/epynt.py)
from placenames_news import CITES as _PNNEWS  # noqa: E402  (place-names, src/placenames_news.py)
S.update(_PNNEWS)
from namemap import CITES as _NAMEMAP  # noqa: E402  (the place-name map, src/namemap.py)
S.update(_NAMEMAP)
S.update(_EPYNT)
from hen_ogledd import CITES as _HENOGLEDD  # noqa: E402  (the Old North, src/hen_ogledd.py)
S.update(_HENOGLEDD)
from wallace import CITES as _WALLACE  # noqa: E402  (William Wallace and the Britons, src/wallace.py)
S.update(_WALLACE)
from losttribes import CITES as _LOSTT  # noqa: E402  (the Cymry and the lost tribes, src/losttribes.py)
S.update(_LOSTT)
from druids import CITES as _DRUIDS  # noqa: E402  (the Druids, src/druids.py)
S.update(_DRUIDS)
from stones import CITES as _STONES  # noqa: E402  (the standing stones of Wales, src/stones.py)
S.update(_STONES)
from inscribed import CITES as _INSC  # noqa: E402  (the inscribed stones of Wales, src/inscribed.py)
S.update(_INSC)
from leylines import CITES as _LEYS  # noqa: E402  (the ley lines and cairns of Wales, src/leylines.py)
S.update(_LEYS)
from merthyr import CITES as _MRC  # noqa: E402  (Merthyr and the Rising of 1831, src/merthyr.py)
S.update(_MRC)
from penrhyn_dispute import CITES as _PENRHYN  # noqa: E402  (the Penrhyn dispute long read, src/penrhyn_dispute.py)
S.update(_PENRHYN)
from slate import CITES as _SLATE  # noqa: E402  (How Welsh Slate Roofed the World, src/slate.py)
S.update(_SLATE)
from silver import CITES as _SILVER  # noqa: E402  (Silver in the hills, src/silver.py)
S.update(_SILVER)
from constantine import CITES as _CONSTANTINE  # noqa: E402  (Constantine, Helena and the Croes Naid, src/constantine.py)
S.update(_CONSTANTINE)
from treasures import CITES as _TREASURES  # noqa: E402  (The Thirteen Treasures, src/treasures.py)
S.update(_TREASURES)
from copper import CITES as _COPPER  # noqa: E402  (The Copper Kingdom, src/copper.py)
S.update(_COPPER)
from copperopolis import CITES as _COPPEROPOLIS  # noqa: E402  (Copperopolis, src/copperopolis.py)
from drowned import CITES as _DROWNED  # noqa: E402  (Water and the drowned valleys, src/drowned.py)
from llanwddyn import CITES as _LLANWDDYN  # noqa: E402  (The Drowning of Llanwddyn, src/llanwddyn.py)
from cadgoddeu import CITES as _CADGODDEU  # noqa: E402  (Cad Goddeu, src/cadgoddeu.py)
S.update(_LLANWDDYN)
S.update(_CADGODDEU)
from andragathius import CITES as _ANDR  # noqa: E402  (Andragathius, Arthur I, src/andragathius.py)
from two_arthurs import CITES as _TWOA  # noqa: E402  (The Two King Arthurs, src/two_arthurs.py)
S.update(_ANDR)
S.update(_TWOA)
from arthur_ii import CITES as _ART2  # noqa: E402  (Arthur II, src/arthur_ii.py)
S.update(_ART2)
from earlier_madoc import CITES as _EMAD  # noqa: E402  (The Earlier Madoc, src/earlier_madoc.py)
S.update(_EMAD)
from arthurs_battles import CITES as _ABAT  # noqa: E402  (Arthur's battles, src/arthurs_battles.py)
S.update(_ABAT)
S.update(_COPPEROPOLIS)
from rebecca import CITES as _REBECCA  # noqa: E402  (Rebecca’s Roads, src/rebecca.py)
S.update(_REBECCA)
from eisteddfod import CITES as _EISTEDDFOD  # noqa: E402  (The Eisteddfod, src/eisteddfod.py)
S.update(_EISTEDDFOD)
S.update(_DROWNED)
from wool import CITES as _WOOLC  # noqa: E402  (Wool, flannel and the looms of Wales, src/wool.py)
S.update(_WOOLC)
from ww2 import CITES as _WW2C  # noqa: E402  (Wales at War and The Blitz on Wales, src/ww2.py)
S.update(_WW2C)
from iron import CITES as _IRONC  # noqa: E402  (Iron and tinplate, src/iron.py)
S.update(_IRONC)
from bluebooks import CITES as _BBC  # noqa: E402  (The Blue Books of 1847 and the Welsh Not's schoolroom section, src/bluebooks.py)
S.update(_BBC)
from pride2 import CITES as _PRIDE2C  # noqa: E402  (the long reads in src/pride2.py: longbow, learning, unconquered, firsts)
S.update(_PRIDE2C)
from lawsacts import CITES as _LWAC  # noqa: E402  (Law and union: the Laws in Wales Acts, src/lawsacts.py)
S.update(_LWAC)
from civilwar import CITES as _CWC  # noqa: E402  (The Civil War in Wales, src/civilwar.py)
S.update(_CWC)
from christianity import CITES as _CHRC  # noqa: E402  (the long reads in src/christianity.py and src/patrick.py)
S.update(_CHRC)
from peace import CITES as _PEACEC  # noqa: E402  (The voice of Wales for peace, src/peace.py)
S.update(_PEACEC)
from petitionguide import CITES as _PGUIDEC  # noqa: E402  (Find the women behind the peace petition, src/petitionguide.py)
S.update(_PGUIDEC)
from sunstones import CITES as _SUNSC  # noqa: E402  (Built to the sun, src/sunstones.py)
S.update(_SUNSC)
from againstrome import CITES as _AGRC  # noqa: E402  (Wales against Rome, src/againstrome.py)
S.update(_AGRC)
from firstbritons import CITES as _FBRC  # noqa: E402  (Where the first Britons came from, src/firstbritons.py)
S.update(_FBRC)
from pytheas import CITES as _PYTC  # noqa: E402  (Did Pytheas call the Britons Celts?, src/pytheas.py)
S.update(_PYTC)
from firsthome import CITES as _FHC  # noqa: E402  (The first home of the faith, src/firsthome.py)
S.update(_FHC)
from firstchurch import CITES as _FCHC  # noqa: E402  (Among the first churches in the world, src/firstchurch.py)
S.update(_FCHC)
from letters import CITES as _LTRSC  # noqa: E402  (The lost letters of Welsh, src/letters.py)
S.update(_LTRSC)
from crymychfort import CITES as _CRYFC  # noqa: E402  (The Roman fort near Crymych, src/crymychfort.py)
S.update(_CRYFC)
from dictionaries import CITES as _WDICTC  # noqa: E402  (The great Welsh dictionaries, src/dictionaries.py)
S.update(_WDICTC)
from readers import CITES as _RDRC  # noqa: E402  (A nation of readers: the Welsh Bible and literacy, src/readers.py)
S.update(_RDRC)
from glyndwrwar import CITES as _GWARC  # noqa: E402  (Glyndŵr’s War of Independence and the Pennal Letter, src/glyndwrwar.py)
S.update(_GWARC)
from hillforts import CITES as _HFC  # noqa: E402  (The hill forts of Wales, src/hillforts.py)
S.update(_HFC)
from dustveil import CITES as _DUSTVC  # noqa: E402  (The dust veil and the Yellow Plague, src/dustveil.py)
S.update(_DUSTVC)
from blackox import CITES as _BOXC  # noqa: E402  (The Black Ox Bank, src/blackox.py)
S.update(_BOXC)
from drovers import CITES as _DROVC  # noqa: E402  (The drovers, src/drovers.py)
S.update(_DROVC)
from coins import CITES as _COINS  # noqa: E402  (Coins found in Wales, src/coins.py)
S.update(_COINS)
from longhouse import CITES as _LONGHOUSE  # noqa: E402  (The Welsh longhouse, src/longhouse.py)
S.update(_LONGHOUSE)
from hallhouse import CITES as _HALLHOUSE  # noqa: E402  (The medieval hall-houses, src/hallhouse.py)
S.update(_HALLHOUSE)
from cottages import CITES as _COTTAGES  # noqa: E402  (The cottages of Wales, src/cottages.py)
S.update(_COTTAGES)
from chapels import CITES as _CHAPELS  # noqa: E402  (The chapels of Wales, src/chapels.py)
S.update(_CHAPELS)
from terraces import CITES as _TERRACES  # noqa: E402  (The ironworkers' terraces, src/terraces.py)
S.update(_TERRACES)
from gentry import CITES as _GENTRY  # noqa: E402  (The great houses of the Welsh gentry, src/gentry.py)
S.update(_GENTRY)
from oldchurches import CITES as _OLDCHURCHES  # noqa: E402  (The old churches of Wales, src/oldchurches.py)
S.update(_OLDCHURCHES)
from ages12 import CITES as _AGES12  # noqa: E402  (the places of the Age of Revival, src/ages12.py)
S.update(_AGES12)
from courts import CITES as _COURTS  # noqa: E402  (the courts in 3D, src/courts.py)
S.update(_COURTS)
from family import CITES as _FAMILY  # noqa: E402  (family history, src/family.py)
S.update(_FAMILY)
from event_long import CITES as _EVLONG  # noqa: E402  (the fuller event pages, src/event_long_*.py)
S.update(_EVLONG)
from person_long import CITES as _PRLONG  # noqa: E402  (the fuller person pages, src/person_long_*.py)
S.update(_PRLONG)
from place_long import CITES as _PLLONG  # noqa: E402  (the fuller place pages, src/place_long_*.py)
S.update(_PLLONG)
from town_long import CITES as _TWLONG  # noqa: E402  (the fuller town pages, src/town_rich_*.py)
S.update(_TWLONG)
from legend_rich import CITES as _LGRICH  # noqa: E402  (the fuller legend pages, src/legend_rich.py)
S.update(_LGRICH)
from realm_rich import CITES as _RMRICH  # noqa: E402  (the fuller kingdom pages, src/realm_rich.py)
S.update(_RMRICH)
from saints_rich import CITES as _SARICH  # noqa: E402  (the fuller saints' region pages, src/saints_rich.py)
S.update(_SARICH)
from trail_rich import CITES as _TRRICH  # noqa: E402  (more for the trail pages, src/trail_more_3min.py)
S.update(_TRRICH)
from welshtexts import CITES as _WTEXTS  # noqa: E402  (the old Welsh texts, src/welshtexts_*.py)
S.update(_WTEXTS)
from battle_long import CITES as _BTLONG  # noqa: E402  (the full battle pages, src/battle_long_*.py)
S.update(_BTLONG)
from celts import CITES as _CELTS  # noqa: E402  (Britons, not Celts, src/celts.py)
S.update(_CELTS)
from presidents import CITES as _USPC  # noqa: E402  (the presidents with Welsh roots, src/presidents.py)
S.update(_USPC)
from cromwell import CITES as _OCWC  # noqa: E402  (Oliver Cromwell's Welsh roots, src/cromwell.py)
S.update(_OCWC)
from tolkien import CITES as _TOLKC  # noqa: E402  (Tolkien and Cymraeg, src/tolkien.py)
S.update(_TOLKC)
from petrie import CITES as _PETRC  # noqa: E402  (Petrie, Neglected British History, src/petrie.py)
S.update(_PETRC)
from penguin import CITES as _PNGC  # noqa: E402  (Pen gwyn, src/penguin.py)
S.update(_PNGC)
from welsh_surnames import CITES as _WSURC  # noqa: E402  (The History of Welsh Surnames, src/welsh_surnames.py)
S.update(_WSURC)
from iolo_debate import CITES as _IODC  # noqa: E402  (Was Iolo Morganwg Really a Forger?, src/iolo_debate.py)
S.update(_IODC)
from llandovery_college import CITES as _LLCC  # noqa: E402  (Llandovery College, src/llandovery_college.py)
S.update(_LLCC)
from samwell import CITES as _SAMWC  # noqa: E402  (David Samwell, src/samwell.py)
S.update(_SAMWC)
from defenders import CITES as _DEFC  # noqa: E402  (defenders of the old records, src/defenders.py)
from kings_before_rome import CITES as _KBRC  # noqa: E402  (the kings of the Britons before Rome, src/kings_before_rome.py)
S.update(_KBRC)
from story_ten import CITES as _STENC  # noqa: E402  (long reads grown to ten minutes, src/story_ten.py)
S.update(_STENC)
S.update(_DEFC)
from wilson_blackett import CITES as _WILSONB  # noqa: E402  (Alan Wilson and Baram Blackett, src/wilson_blackett.py)
S.update(_WILSONB)
from coelbren import CITES as _COELBREN  # noqa: E402  (Coelbren y Beirdd, src/coelbren.py)
S.update(_COELBREN)
from archives import CITES as _ARCHIVES  # noqa: E402  (Archives and Sources hub, src/archives.py)
assert not set(_ARCHIVES) & set(S), "archives.py reuses source keys"
S.update(_ARCHIVES)
from medieval_realms import CITES as _MREALMS  # noqa: E402  (the twelve additions of 27 December 2026, src/medieval_realms.py)
S.update(_MREALMS)


def _proper():
    """The proper sources that replaced the old Wikipedia chips: src/proper_<group>.py, each with its own CITES."""
    import glob as _glob, importlib as _il, os as _os
    for f in sorted(_glob.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "proper_*.py"))):
        new = _il.import_module(_os.path.basename(f)[:-3]).CITES
        clash = sorted(set(new) & set(S))
        if clash:
            raise SystemExit(f"cites: {_os.path.basename(f)} reuses source keys already taken: {clash[:10]}")
        S.update(new)


def _five():
    """The sources of the five-minute top-ups (src/five_*.py, loaded by src/five.py)."""
    import five as _f
    clash = sorted(set(_f.CITES) & set(S))
    if clash:
        raise SystemExit(f"cites: src/five_*.py reuses source keys already taken: {clash[:10]}")
    S.update(_f.CITES)


_proper()
_five()

MARK = re.compile(r"\[\[cite:([a-z0-9,\- ]+)\]\]")

# ---------- no Wikipedia (Ifan, 17 November 2026: "replace Wikipedia everywhere with proper sources") ----------
# Wikipedia is never a source on this site. The chips still citing it are being replaced batch by batch; their keys are
# listed in tools/wikipedia_left.txt. build.py warns, naming it, if any OTHER source points at Wikipedia: a new page
# must never cite it. When you replace one, take its key off that list too (python3 tools/wikipedia_left.py rewrites it).
def is_wikipedia(s):
    """True when a source entry points at Wikipedia (any language) or calls itself Wikipedia/Wicipedia."""
    blob = " ".join(str(s.get(f)) for f in ("url", "url_cy", "short", "by", "t")).lower()
    return "wikipedia.org" in blob or "wikipedia" in str(s.get("short")).lower() or "wicipedia" in blob


WIKIPEDIA = sorted(k for k, s in S.items() if is_wikipedia(s))  # at import; modules such as places3 add more later (build.py counts again)



# where a chip can never go: raw text elements, and inside anything that is itself a link or a control
_TOKEN = re.compile(r"(<(script|style|title|textarea|template)\b.*?</\2\s*>|<!--.*?-->|<[^>]*>)", re.S | re.I)
_OPEN = re.compile(r"<(a|button|summary|option|select|label)[\s>]", re.I)
_CLOSE = re.compile(r"</(a|button|summary|option|select|label)\s*>", re.I)

_n = [0]


def keys(marker_body):
    out = [k.strip() for k in marker_body.split(",")]
    if "" in out:   # "a,,b" or a comma at the end (Ifan's list, 22 Dec 2026, item 32)
        raise KeyError(f"cites.py: a source name is missing in [[cite:{marker_body}]]")
    missing = [k for k in out if k not in S]
    if missing:
        raise KeyError(f"cites.py: unknown source {missing} in a [[cite:...]] marker")
    return out


def strip(text):
    """Remove every marker (for titles, descriptions, search, feeds, JSON...)."""
    return MARK.sub("", text) if "[[cite:" in text else text


def chip(ks, cy=False, prefix="cite", seen=None):
    """The chip and its card, in one language. Safe to put inside a <p>.
    seen (a dict, from render()): a card already on this page is not written again; the chip points at the first one,
    which site.js moves beside the chip that opened it. Repeating the same card dozens of times made up to three
    quarters of a page's words repeats, which search engines read as padding (Google drop, 28 Nov 2026)."""
    e = lambda s: _html.escape(s, quote=True)
    # two keys for the same document (two claim notes from one PDF) make one source in the chip and its card, with both
    # notes under the one title (outside recheck, 8 Dec 2026: "WJEC +1" opened the same WJEC PDF twice)
    groups, by_url = [], {}
    for k in ks:
        u = S[k].get("url")
        if u and u in by_url:
            groups[by_url[u]].append(k)
        else:
            if u:
                by_url[u] = len(groups)
            groups.append([k])
    srcs = [S[gk[0]] for gk in groups]
    first = srcs[0]
    i = 0 if not cy else 1
    label = first["short"][i] + (f" +{len(srcs) - 1}" if len(srcs) > 1 else "")
    word = ("Ffynhonnell" if len(srcs) == 1 else "Ffynonellau") if cy else ("Source" if len(srcs) == 1 else "Sources")
    aria = f"{word}: " + "; ".join(s["short"][i] for s in srcs)
    key = tuple(ks)
    # without scripts the button does nothing, so each source with an address also gets a plain link (audit, 29 Nov 2026);
    # the button is hidden then (html has no "js" class), and readers with scripts see only the button and its card;
    # outside audit, 11 Dec 2026: the button now waits for site.js itself (html.cite-on), so if scripts run but site.js
    # never loads, the plain links still show and no button sits there doing nothing
    # a source with no address (a page that has gone, kept as a reference) shows its name and title as plain text instead,
    # so readers without scripts still see it (audit 21 Dec 2026)
    nj = [f'<a class="cite-nj" href="{e((s.get("url_cy") or s["url"]) if cy else s["url"])}" rel="noopener">{e(s["short"][i])} ↗</a>' if s.get("url")
          else f'<span class="cite-nj cite-nt">{e(s["short"][i])}: <i>{e(s["t"])}</i></span>' for s in srcs]
    nj, njc = (f'<span class="cite-njw">{" ".join(nj)}</span>', " has-nj") if nj else ("", "")
    if seen is not None and key in seen:
        return (f'<span class="cite-w"><button type="button" class="cite{njc}" aria-expanded="false" aria-controls="{seen[key]}" aria-label="{e(aria)}" data-cite>{e(label)}</button>{nj}</span>')
    _n[0] += 1
    pid = f"{prefix}-{_n[0]}"
    if seen is not None:
        seen[key] = pid
    items = ""
    for gk, s in zip(groups, srcs):
        k = gk[0]
        url = (s.get("url_cy") or s["url"]) if cy else s["url"]
        title = f'<a href="{e(url)}" target="_blank" rel="noopener">{e(s["t"])} ↗</a>' if url else f'<i>{e(s["t"])}</i>'
        eng = " (Saesneg)" if cy and s.get("lang") == "en" else ""
        # a source's long note is written once per page too; site.js copies it into later cards when they open
        note = ""
        for kk in gk:
            if not (seen is not None and ("src", kk) in seen):
                note += f'<span class="cite-n" data-n="{e(kk)}">{e(S[kk]["note"][i])}</span>'
            if seen is not None:
                seen[("src", kk)] = 1
        items += (f'<span class="cite-i" data-k="{e(k)}"{f' data-ks="{e(" ".join(gk))}"' if len(gk) > 1 else ""}><span class="cite-t">{title}</span><span class="cite-by">{e(s["by"][i] if isinstance(s["by"], tuple) else s["by"])}{eng}</span>'
                  f'{note}</span>')
    # a real button (it opens the card; the card holds the links), so Space and Enter both work and screen readers hear "button, collapsed"
    return (f'<span class="cite-w"><button type="button" class="cite{njc}" aria-expanded="false" aria-controls="{pid}" aria-label="{e(aria)}" data-cite>{e(label)}</button>{nj}'
            f'<span class="cite-pop" id="{pid}" role="note" hidden><span class="cite-h">{e(word)}</span>{items}'
            f'<button type="button" class="cite-x" aria-label="{"Cau" if cy else "Close"}">×</button></span></span>')


def html_text(text, cy=False):
    """Escape a plain sentence and turn its markers into chips (for HTML that scripts put on the page)."""
    out, pos = [], 0
    for m in MARK.finditer(text):
        out.append(_html.escape(text[pos:m.start()], quote=False))
        out.append(chip(keys(m.group(1)), cy, "citej"))
        pos = m.end()
    out.append(_html.escape(text[pos:], quote=False))
    return "".join(out)


def linked(text, href, cy=False, js=False):
    """A sentence as a link to its full page, with its source chips after the link (a chip can't sit inside a link).
    js=True: chips already turned into HTML, for text a script puts on the page; otherwise the markers are kept for render()."""
    words = _html.escape(strip(text), quote=False)
    marks = "".join(m.group(0) for m in MARK.finditer(text))
    if js:
        marks = "".join(chip(keys(m.group(1)), cy, "citej") for m in MARK.finditer(text))
    return f'<a class="fact-a" href="{_html.escape(href)}">{words}</a>{marks}'


def render(doc, cy=False):
    """Turn markers in a finished page into chips; remove the ones that sit where a chip cannot go."""
    if "[[cite:" not in doc:
        return doc
    _n[0] = 0
    seen = {}
    out, pos, depth = [], 0, 0

    def text(t):
        if "[[cite:" not in t:
            return t
        return MARK.sub("", t) if depth else MARK.sub(lambda m: chip(keys(m.group(1)), cy, seen=seen), t)

    for m in _TOKEN.finditer(doc):
        out.append(text(doc[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("<") and not tok.startswith("</") and _OPEN.match(tok) and not tok.endswith("/>"):
            depth += 1
        elif _CLOSE.match(tok):
            depth = max(0, depth - 1)
        out.append(strip(tok))
        pos = m.end()
    out.append(text(doc[pos:]))
    return "".join(out)


CSS = """
.cite-w { position: relative; display: inline; white-space: normal }  /* side-by-side source chips wrap at every width (audit 21 Dec 2026: four chips made the page 1,223 px wide at 768 px) */
.cite { display: inline-block; margin-left: .3em; padding: .05em .5em .1em; border: 1px solid var(--line); border-radius: 999px;
  font-family: var(--f-mono); font-size: .62rem; font-weight: 500; line-height: 1.5; letter-spacing: .02em; vertical-align: .2em;
  color: var(--muted); background: rgba(255,255,255,.03); text-decoration: none; white-space: nowrap; cursor: pointer; -webkit-appearance: none; appearance: none; font-style: normal; text-transform: none;
  display: inline-flex; align-items: center; min-height: 24px; min-width: 24px; box-sizing: border-box; white-space: normal; max-width: 100%; text-align: left }  /* 24 px, the smallest tap target (site check, 27 Nov 2026) */
.cite::before { content: "§"; margin-right: .3em; color: var(--dragon) }
.cite:hover, .cite[aria-expanded="true"] { color: var(--ink); border-color: var(--dragon) }
.cite:focus-visible { outline: 2px solid var(--dragon); outline-offset: 2px }
.cite-pop { position: absolute; z-index: 60; left: 0; top: calc(100% + .45rem); width: min(22rem, calc(100vw - 2rem)); white-space: normal;
  display: grid; gap: .7rem; padding: .9rem 2.2rem .95rem 1rem; text-align: left;
  background: var(--slate-2); border: 1px solid var(--line); border-radius: 12px; box-shadow: 0 14px 40px rgba(0,0,0,.45);
  font-family: var(--f-body); font-size: .86rem; line-height: 1.45; font-weight: 400; letter-spacing: 0; word-spacing: 0; color: var(--ink) }
.cite-pop[hidden] { display: none }
html:not(.cite-on) .cite.has-nj, html.cite-on .cite-njw { display: none }
.cite-nj { font-size: .78em; white-space: nowrap }
.cite-nj.cite-nt { white-space: normal }
.cite-h { font-family: var(--f-mono); font-size: .75rem; text-transform: uppercase; letter-spacing: .1em; color: var(--muted) }
.cite-i { display: grid; gap: .2rem }
.cite-i + .cite-i { padding-top: .7rem; border-top: 1px solid var(--line) }
.cite-t { font-weight: 600 }
.cite-t a { color: var(--ink); text-decoration: underline; text-decoration-color: var(--dragon); text-underline-offset: 3px }
.cite-by { color: var(--muted); font-size: .8rem }
.cite-n { font-size: .84rem }
.cite-x { position: absolute; top: .35rem; right: .4rem; width: 2rem; height: 2rem; border: 0; border-radius: 8px; background: none;
  color: var(--muted); font-size: 1.25rem; line-height: 1; cursor: pointer }
.cite-x:hover { color: var(--ink); background: rgba(255,255,255,.06) }
@media (max-width: 640px) {
  .cite { font-size: .75rem; padding: .28em .7em .32em; vertical-align: .1em; max-width: 100%; white-space: normal }  /* a long source name wraps, never pushes the page sideways */
  .cite-pop { position: fixed; left: .75rem; right: .75rem; top: auto; bottom: .75rem; width: auto; max-height: 70vh; overflow: auto }
}
@media print { .cite-pop { display: none !important } .cite { border: 0; padding: 0 }
  /* on paper every source is named, not just "BBC News +1" (review list 7, no. 134) */
  html.cite-on .cite.has-nj { display: none !important } html.cite-on .cite-njw { display: inline !important } }
"""
from laws import CITES as _LAWS  # noqa: E402  (the Laws of Hywel Dda page, src/laws.py)
S.update(_LAWS)
