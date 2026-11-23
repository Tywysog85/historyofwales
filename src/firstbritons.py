# Where the first Britons came from: the evidence of the ground and the story of Brutus (story-first-britons.html,
# /en/long-reads/first-britons, /cy/erthyglau/y-brythoniaid-cyntaf: CY_NAMES in src/routes.py).
# Ifan asked, 19 November 2026, for a page on the DNA evidence (farmers from Anatolia about 4000 BC, the Beaker people
# about 2500 BC, the migration from France about 1000 BC) and the Bronze Age tin trade, and said: "I want the page to
# back up the Brutus history though, not contradict it." So the page tells Brutus as Welsh tradition holds it (like
# the Arthur pages), sets the evidence beside it as fitting the tradition, and has the one allowed line that other
# historians may see it differently. No evidence is invented: every scientific claim is from the papers below.
#
# New sources, checked by web search 19 November 2026 (abstracts and the publishers' / universities' own pages):
#  - Brace et al., Nature Ecology & Evolution 3 (2019): 67 Neolithic genomes; farming came with incoming farmers,
#    mostly descended from Aegean farmers who came by the Mediterranean route (closest to Iberian Neolithic people).
#  - Olalde et al., Nature 555 (2018): 400 genomes, 226 Beaker; high steppe ancestry; ~90% of Britain's gene pool
#    replaced within a few hundred years.
#  - Patterson et al., Nature 601 (2022): 793 genomes; EEF ancestry rose in southern Britain (England and Wales) but
#    not Scotland between 1000 and 875 BC, from migrants then and in previous centuries, closest to people of France;
#    about half the ancestry of Iron Age England and Wales; "a plausible vector" for the language (the paper's word
#    for it is not used here: house rule, never "Celtic").
#  - Berger et al., PLOS ONE 14 (2019): tin ingots off Haifa, 13th–12th centuries BC, most likely from Cornwall/Devon.
#  - Diodorus V.22 and Bede I.1: told in my own words, not quoted (their texts could not be fetched from here to
#    check a translation word for word). Probert's triad wording checked against the Wikisource copy of his 1823 book.
# Already on the site (cites.S): Historia Brittonum (Giles), Geoffrey (Evans), Paviland, Goldcliff, Tinkinswood,
# Tŷ Newydd, the bluestones, the Mold cape, the Great Orme (Williams and Le Carlier de Veslud, Antiquity 2019).
# 20 November 2026 (Ifan): added "Iron at Llyn Fawr, about 650 BC": Wilson and Blackett's Trojan War of 650 BC (Trafford
# 2009), the Llyn Fawr hoard (Museum Wales collection pages, Fox 1939), and Ifan's view that the Trojans were a smaller
# company of incomers; the DNA (Patterson 2022) shows no second great wave then. Hallstatt = a continental style.
# Left out on purpose: Alan Wilson's lost tribes and Mesopotamia claims (the coordinator's brief).
# House rules (EDITORIAL.md): Britons and the Cymry, never "Celts"; "AD" only before 1000; "I" voice.

from firstbritons_en import P as _EN
from firstbritons_cy import P as _CY
from refs import P as _P, B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_CC0 = ("CC0", _C + "publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "brutus": _f("Brutus of troy.jpg", "Guillaume Rouillé, Promptuarii Iconum Insigniorum (1553)", _PD,
                 "Brutus of Troy, first king of the Britons, as a printer of Lyon pictured him in 1553",
                 "Brutus o Gaerdroea, brenin cyntaf y Brythoniaid, fel y darluniodd argraffydd o Lyon ef yn 1553", 400, 400),
    "tinkinswood": _f("Tinkinswood burial chamber (geograph 2426675).jpg", "Jeremy Bolwell", _SA2,
                      "Tinkinswood in the Vale of Glamorgan, built by the first farmers of Wales about 4000 BC",
                      "Tinkinswood ym Mro Morgannwg, a godwyd gan ffermwyr cyntaf Cymru tua 4000 CC", 640, 480),
    "carnmenyn": _f("Carn Menyn - geograph.org.uk - 1917437.jpg", "Rudi Winter", _SA2,
                    "Carn Menyn on Mynydd Preseli, where the bluestones were found that were carried to Stonehenge",
                    "Carn Menyn ar Fynydd Preseli, lle ceir y meini gleision a gariwyd i Gôr y Cewri", 1024, 768),
    "moldcape": _f("Mold cape 2.jpg", "David Monniaux", _SA3,
                   "The gold cape found at Mold, made some 3,900 years ago, in the age of the Beaker people and their children",
                   "Mantell aur yr Wyddgrug, a wnaed tua 3,900 o flynyddoedd yn ôl, yn oes pobl y Bicer a’u plant", 1263, 779),
    "orme": _f("Great Orme Copper Mines - geograph.org.uk - 2427624.jpg", "David Dixon", _SA2,
               "The Bronze Age copper mines on the Great Orme, Y Gogarth, whose copper went from Brittany to the Baltic",
               "Mwyngloddiau copr Oes yr Efydd ar y Gogarth, yr aeth eu copr o Lydaw hyd at y Baltig", 1280, 960),
    "brutusstone": _f("BrutusStoneTotnes.JPG", "Wikimedia Commons contributor", _SA3,
                      "The Brutus Stone in Fore Street, Totnes, where tradition says Brutus first stepped ashore",
                      "Carreg Brutus yn Fore Street, Totnes, lle camodd Brutus i’r lan gyntaf yn ôl y traddodiad", 750, 1000),
    "brut": _f("Brut y Brenhinedd, folio 1v (4781276).jpg", "National Library of Wales", _CC0,
               "A page of Brut y Brenhinedd, the Welsh Chronicle of the Kings that begins with Brutus",
               "Tudalen o Brut y Brenhinedd, y cronicl Cymraeg sy’n dechrau gyda Brutus", 707, 883),
    "llynfawr": _f("Amgueddfa Cymru - bronze & iron tools and weapons - 38626.jpeg", "Amgueddfa Cymru – Museum Wales", _SA4,
                   "Bronze and iron things from the Llyn Fawr hoard, buried about 2,700 years ago: harness discs, axes, sickles and, on the right, the new iron weapons",
                   "Pethau efydd a haearn o gelc Llyn Fawr, a gladdwyd tua 2,700 o flynyddoedd yn ôl: disgiau harnais, bwyeill, crymanau ac, ar y dde, yr arfau haearn newydd", 4000, 3191),
}
TOP = "Bryn Celli Ddu Burial Chamber 20171019 west side with replica of pattern stone.jpg"
TOP_CREDIT = ("Otter", "CC BY-SA 4.0", _SA4[1],
              "Bryn Celli Ddu on Ynys Môn, raised by the farming people of the New Stone Age",
              "Bryn Celli Ddu ar Ynys Môn, a godwyd gan bobl ffermio Oes Newydd y Cerrig")

STORY = dict(id="first-britons", era="ancient", art="ship", mins=13, figs=FIGS,
  people=["geoffrey-of-monmouth", "iolo-morganwg"],
  places=["tinkinswood", "pentreifan", "brynceliddu", "barclodiad", "orme", "paviland"],
  events=["Brutus comes to the Island of Britain"],
  links=[("story-brutus.html", "Brutus of Troy, father of the Britons", "Brutus o Gaerdroea, tad y Brythoniaid"),
         ("story-celts.html", "Britons, not Celts", "Brythoniaid, nid Celtiaid"),
         ("story-copper-kingdom.html", "The copper kingdom", "Teyrnas y copr"),
         ("story-stones.html", "The standing stones of Wales", "Meini hirion Cymru"),
         ("story-hillforts.html", "The hill forts of Wales", "Bryngaerau Cymru"),
         ("story-bruts.html", "The Welsh Bruts", "Y Brutiau Cymraeg"),
         ("story-wilson-blackett.html", "Alan Wilson and Baram Blackett", "Alan Wilson a Baram Blackett")],
  en="Where the first Britons came from: the evidence of the ground and the story of Brutus",
  cy="O ble y daeth y Brythoniaid cyntaf: tystiolaeth y tir a stori Brutus",
  sumEn="Welsh tradition holds that the Britons came from Troy, by way of Gaul, in the days of Brutus. Ancient DNA tells of farmers from Anatolia, the Beaker people from beyond the Black Sea, and a great crossing from Gaul around 1000 BC, while British tin reached the Mediterranean in the age of Troy, and the first iron in Britain, found at Llyn Fawr in the Rhondda, came from the continent around 650 BC. How the evidence fits the story.",
  sumCy="Mae traddodiad Cymru yn dal i’r Brythoniaid ddod o Gaerdroea, drwy Âl, yn nyddiau Brutus. Mae DNA hynafol yn sôn am ffermwyr o Anatolia, pobl y Bicer o’r tu hwnt i’r Môr Du, a chroesiad mawr o Âl tua 1000 CC, tra cyrhaeddodd tun Prydain Fôr y Canoldir yn oes Caerdroea, a daeth yr haearn cyntaf ym Mhrydain, a gafwyd yn Llyn Fawr yn y Rhondda, o’r cyfandir tua 650 CC. Sut mae’r dystiolaeth yn cyd-fynd â’r stori.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "first-britons": dict(items=[
   (_P, "Nennius (attributed)", "History of the Britons (Historia Brittonum)", "about AD 829; translated by J. A. Giles, 1848",
    "The oldest written account of Brutus and the naming of Britain.",
    "Yr hanes ysgrifenedig hynaf am Frutus ac enwi Prydain.",
    "https://www.gutenberg.org/ebooks/1972"),
   (_P, "Geoffrey of Monmouth", "Histories of the Kings of Britain", "about 1136; translated by Sebastian Evans, J. M. Dent, 1904",
    "Book I tells the voyage of Brutus from Greece through Gaul to Totnes.",
    "Mae Llyfr I yn adrodd mordaith Brutus o Wlad Groeg drwy Âl i Totnes.",
    "https://archive.org/details/geoffreyofmonmou00geofuoft"),
   (_P, "Bede", "Ecclesiastical History of England", "731; translated by A. M. Sellar, George Bell, 1907",
    "Book I, chapter 1: the Britons came to the island from Armorica.",
    "Llyfr I, pennod 1: daeth y Brythoniaid i’r ynys o Armorica.",
    "https://www.gutenberg.org/ebooks/38326"),
   (_B, "Barry Cunliffe", "Britain Begins", "Oxford University Press, 2012",
    "The story of the peoples of Britain and Ireland from the Ice Age to the Normans, told with the sea routes at its heart.",
    "Hanes pobloedd Prydain ac Iwerddon o Oes yr Iâ hyd at y Normaniaid, gyda llwybrau’r môr yn ganolog iddo."),
   (_W, "Nick Patterson, David Reich and others", "Large-scale migration into Britain during the Middle to Late Bronze Age", "Nature 601 (2022)",
    "The great crossing from France around 1000 BC.",
    "Y croesiad mawr o Ffrainc tua 1000 CC.",
    "https://doi.org/10.1038/s41586-021-04287-4"),
   (_W, "Selina Brace, Ian Barnes and others", "Ancient genomes indicate population replacement in Early Neolithic Britain", "Nature Ecology & Evolution 3 (2019)",
    "The first farmers of Britain and their Aegean forebears.",
    "Ffermwyr cyntaf Prydain a’u hynafiaid o Fôr Aegea.",
    "https://doi.org/10.1038/s41559-019-0871-9"),
   (_W, "Daniel Berger and others", "Isotope systematics and chemical composition of tin ingots from Mochlos (Crete) and other Late Bronze Age sites in the eastern Mediterranean Sea", "PLOS ONE 14 (2019)",
    "British tin in the eastern Mediterranean in the 1200s and 1100s BC. Free to read.",
    "Tun Prydain yn nwyrain Môr y Canoldir yn y 1200au a’r 1100au CC. Am ddim i’w ddarllen.",
    "https://doi.org/10.1371/journal.pone.0218326"),
   (_B, "Alan Wilson and Baram Blackett", "The Trojan War of 650 BC: Fractured History", "Trafford Publishing, 2009",
    "Their case for dating the war at Troy to about 650 BC.",
    "Eu hachos dros ddyddio rhyfel Caerdroea i tua 650 CC."),
   (_W, "Amgueddfa Cymru – Museum Wales", "Early Iron Age iron sword, Llyn Fawr", "Collections Online",
    "One of the first iron swords made in Britain, from the Llyn Fawr hoard.",
    "Un o’r cleddyfau haearn cyntaf a wnaed ym Mhrydain, o gelc Llyn Fawr.",
    "https://museum.wales/collections/online/object/a6a923f6-c921-3668-bd34-24410e281f55"),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("fb-brace", "Brace and others, 2019", "Brace ac eraill, 2019",
         "Ancient genomes indicate population replacement in Early Neolithic Britain",
         "Selina Brace, Ian Barnes and others, Nature Ecology & Evolution 3 (2019), pp. 765–771",
         "Selina Brace, Ian Barnes ac eraill, Nature Ecology & Evolution 3 (2019), tt. 765–771",
         "Genome-wide data from 6 Mesolithic and 67 Neolithic people of Britain: farming reached Britain mainly with incoming continental farmers, about 4000 BC; the early Neolithic people of Britain were mostly descended from Aegean farmers who followed the Mediterranean route, as their closeness to the Neolithic people of Iberia shows.",
         "Data genomig o 6 o bobl Oes Ganol y Cerrig a 67 o bobl Oes Newydd y Cerrig ym Mhrydain: cyrhaeddodd ffermio Brydain yn bennaf gyda ffermwyr a ddaeth o’r cyfandir, tua 4000 CC; roedd pobl gynnar Oes Newydd y Cerrig ym Mhrydain yn disgyn yn bennaf o ffermwyr Môr Aegea a ddilynodd lwybr Môr y Canoldir, fel y dengys eu hagosrwydd at bobl Oes Newydd y Cerrig yn Iberia.",
         url="https://doi.org/10.1038/s41559-019-0871-9"),
    _src("fb-olalde", "Olalde and others, 2018", "Olalde ac eraill, 2018",
         "The Beaker phenomenon and the genomic transformation of northwest Europe",
         "Iñigo Olalde, David Reich and others, Nature 555 (2018), pp. 190–196",
         "Iñigo Olalde, David Reich ac eraill, Nature 555 (2018), tt. 190–196",
         "Genome-wide data from 400 people of the Neolithic, Copper Age and Bronze Age, 226 of them with Beaker goods: the Beaker spread brought high levels of steppe-related ancestry to Britain and went with the replacement of about 90 per cent of Britain’s gene pool within a few hundred years.",
         "Data genomig o 400 o bobl Oes Newydd y Cerrig, Oes y Copr ac Oes yr Efydd, 226 ohonynt gyda nwyddau Bicer: daeth lledaeniad y Bicer â llawer o linach o’r paith i Brydain, ac aeth law yn llaw â newid tua 90 y cant o linach pobl Prydain o fewn ychydig gannoedd o flynyddoedd.",
         url="https://doi.org/10.1038/nature25738"),
    _src("fb-patterson", "Patterson and others, 2022", "Patterson ac eraill, 2022",
         "Large-scale migration into Britain during the Middle to Late Bronze Age",
         "Nick Patterson, David Reich and others, Nature 601 (2022), pp. 588–594",
         "Nick Patterson, David Reich ac eraill, Nature 601 (2022), tt. 588–594",
         "Genome-wide data from 793 people: between 1000 and 875 BC the ancestry of southern Britain (England and Wales), but not Scotland, changed, through migrants who arrived then and over the previous centuries and who were most like ancient people of France; they gave about half the ancestry of the Iron Age people of England and Wales, a plausible way for the language of the Britons to have come into the island.",
         "Data genomig o 793 o bobl: rhwng 1000 ac 875 CC newidiodd llinach de Prydain (Cymru a Lloegr), ond nid yr Alban, drwy fudwyr a gyrhaeddodd bryd hynny ac yn y canrifoedd cyn hynny, ac a oedd debycaf i hen bobl Ffrainc; rhoesant tua hanner llinach pobl Oes yr Haearn yng Nghymru a Lloegr, ffordd gredadwy i iaith y Brythoniaid fod wedi dod i’r ynys.",
         url="https://doi.org/10.1038/s41586-021-04287-4"),
    _src("fb-berger", "Berger and others, 2019", "Berger ac eraill, 2019",
         "Isotope systematics and chemical composition of tin ingots from Mochlos (Crete) and other Late Bronze Age sites in the eastern Mediterranean Sea",
         "Daniel Berger, Ernst Pernicka and others, PLOS ONE 14 (2019); Heidelberg University, “The enigma of Bronze Age tin”",
         "Daniel Berger, Ernst Pernicka ac eraill, PLOS ONE 14 (2019); Prifysgol Heidelberg, “The enigma of Bronze Age tin”",
         "Twenty-seven tin ingots from the eastern Mediterranean were tested; the tin was not from Central Asia, as had been thought, and the ingots of the 13th–12th centuries BC from the sites off Haifa in Israel most likely came from the mines of Cornwall and Devon.",
         "Profwyd saith ar hugain o farrau tun o ddwyrain Môr y Canoldir; nid o Ganolbarth Asia y daeth y tun, fel y tybid, ac roedd barrau’r 13eg a’r 12fed ganrif CC o’r safleoedd oddi ar Haifa yn Israel yn dod o fwyngloddiau Cernyw a Dyfnaint yn fwyaf tebygol.",
         url="https://doi.org/10.1371/journal.pone.0218326"),
    _src("fb-diodorus", "Diodorus of Sicily, V.22", "Diodorus o Sisili, V.22",
         "The Library of History, book V, chapter 22", "Diodorus of Sicily, about 30 BC; translated by C. H. Oldfather, Loeb Classical Library",
         "Diodorus o Sisili, tua 30 CC; cyfieithiad C. H. Oldfather, Loeb Classical Library",
         "The people near the cape of Belerion are especially hospitable to strangers and civilised in their way of life through their dealings with merchants of other peoples; they work the tin, carry it to the island of Ictis, reached on foot at low tide, and merchants buy it there and carry it across to Gaul.",
         "Mae’r bobl ger penrhyn Belerion yn arbennig o groesawgar i ddieithriaid ac yn wâr eu ffordd o fyw drwy ddelio â masnachwyr pobloedd eraill; maent yn gweithio’r tun, yn ei gario i ynys Ictis, y gellir cerdded iddi ar drai, ac yno mae masnachwyr yn ei brynu a’i gario drosodd i Âl.",
         url="https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Diodorus_Siculus/5B*.html"),
    _src("fb-bede", "Bede, I.1", "Beda, I.1", "Ecclesiastical History of England, book I, chapter 1",
         "Bede, 731; translated by A. M. Sellar, 1907", "Beda, 731; cyfieithiad A. M. Sellar, 1907",
         "At first the island had no other people but the Britons, who gave it its name and who are said to have come over into Britain from Armorica and taken the southern parts of it.",
         "Ar y dechrau nid oedd pobl eraill ar yr ynys ond y Brythoniaid, a roddodd ei henw iddi ac y dywedir iddynt ddod drosodd i Brydain o Armorica a meddiannu ei rhannau deheuol.",
         url="https://www.gutenberg.org/ebooks/38326"),
    _src("fb-probert", "Probert, The Triads of Britain, 1823", "Probert, Trioedd Ynys Prydain, 1823",
         "The Triads of Britain (the third series, from the Myvyrian Archaiology of Wales)",
         "translated by William Probert, 1823", "cyfieithiad William Probert, 1823",
         "The first of the three pillars of the nation of the Isle of Britain: Hu the Mighty, who brought the nation of the Cambrians first to the Isle of Britain, from the Summer Country called Defrobani, where Constantinople now stands.",
         "Y cyntaf o dair colofn cenedl Ynys Prydain: Hu Gadarn, a ddaeth â chenedl y Cymry gyntaf i Ynys Prydain, o Wlad yr Haf a elwir Deffrobani, lle saif Caergystennin heddiw."),
    _src("fb-wilson", "Wilson and Blackett, 2009", "Wilson a Blackett, 2009",
         "The Trojan War of 650 BC: Fractured History",
         "Alan Wilson and Baram Blackett, Trafford Publishing, 2009", "Alan Wilson a Baram Blackett, Trafford Publishing, 2009",
         "The two historians set the war at Troy around 650 BC rather than around 1200 BC, which brings the Trojans’ road west, and the coming of Brutus, into the centuries after it.",
         "Mae’r ddau hanesydd yn gosod rhyfel Caerdroea tua 650 CC yn hytrach na thua 1200 CC, sy’n dod â thaith y Troiaid tua’r gorllewin, a dyfodiad Brutus, i’r canrifoedd ar ei ôl."),
    _src("fb-llynfawr-sword", "Amgueddfa Cymru: Llyn Fawr iron sword", "Amgueddfa Cymru: cleddyf haearn Llyn Fawr",
         "Early Iron Age iron sword, Llyn Fawr, Rhigos", "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Made about 2,700 years ago at the very beginning of the Iron Age, by a smith still trying out the new metal, who hammered the iron so that it would look as if it had been cast in bronze; part of the Llyn Fawr hoard, Hallstatt C.",
         "Wedi’i wneud tua 2,700 o flynyddoedd yn ôl ar ddechrau cyntaf Oes yr Haearn, gan of a oedd yn dal i roi cynnig ar y metel newydd, ac a forthwyliodd yr haearn fel y byddai’n edrych fel petai wedi’i fwrw mewn efydd; rhan o gelc Llyn Fawr, Hallstatt C.",
         url="https://museum.wales/collections/online/object/a6a923f6-c921-3668-bd34-24410e281f55"),
    _src("fb-llynfawr-cauldron", "Amgueddfa Cymru: Llyn Fawr cauldron", "Amgueddfa Cymru: pair Llyn Fawr",
         "Early Iron Age bronze cauldron, Llyn Fawr", "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "A bronze cauldron of the Early Iron Age from the hoard buried in the peat of Llyn Fawr, kept by the National Museum in Cardiff.",
         "Pair efydd o Oes gynnar yr Haearn o’r celc a gladdwyd ym mawn Llyn Fawr, yng ngofal yr Amgueddfa Genedlaethol yng Nghaerdydd.",
         url="https://museum.wales/collections/online/object/67fac2d9-634f-3388-8ca9-58edb2373764"),
    _src("fb-fox-llynfawr", "Fox, 1939", "Fox, 1939",
         "A second cauldron and an iron sword from the Llyn Fawr hoard, Rigos, Glamorganshire",
         "Cyril Fox, The Antiquaries Journal 19 (1939)", "Cyril Fox, The Antiquaries Journal 19 (1939)",
         "The report of the second cauldron and the iron sword found at Llyn Fawr, and their place in the hoard.",
         "Yr adroddiad ar yr ail bair a’r cleddyf haearn a gafwyd yn Llyn Fawr, a’u lle yn y celc.",
         url="https://www.cambridge.org/core/journals/antiquaries-journal/article/abs/second-cauldron-and-an-iron-sword-from-the-llyn-fawr-hoard-rhigos-glamorganshire/3884F8913F372DE489F49D79AE792AB2"),
])
