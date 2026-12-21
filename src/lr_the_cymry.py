"""The Cymry: Wales and the Welsh, Who They Are and Their Name. A ten-minute long read, English and Cymraeg
(story-the-cymry.html, /en/long-reads/the-cymry, /cy/erthyglau/y-cymry).
Asked for by Ifan on 20 December 2026: one page on who the Cymry are, for readers who look for "Cymry", for
"Wales and the Welsh" and for "the people of Wales". src/kings_before_rome.py reads lr_*.py.

Read for this page (21 December 2026, no Wikipedia): J. E. Lloyd, A History of Wales, vol. I (1911), pp. 163-164
(Combroges, the name in Cumberland, kinship with Devon, Cornwall and Brittany), 191-192 (note on the name Cymry:
Cambria the Latinised form of Cymru), 197 note 14 (the "Wealas" of the Anglo-Saxon Chronicle), 337 note 82 (the laws
call Hywel "brenhin Kymry oll"); Gerald of Wales, Description of Wales, book I, ch. 7; ONS, Population and household
estimates, Wales: Census 2021; Welsh Government, Ethnic group, national identity, language and religion in Wales
(Census 2021); Senedd Cymru, History of devolution. The rest rests on sources the site already cites and has read
(lr-country-*, lr-gomer-khumry-*, lt-gpc, g10-mj-armes, wr-census2021, g15-hansard-flag1959, sa-dewi-dwb and others).
House rules (EDITORIAL.md): proud, voice "I", no feelings; the Cymry are Britons, never Celts; Brutus never myth.
The phrase "Wales and the Welsh" stays as written on English pages: it is in KEEP_TITLES in src/cymraeg_rule.py.
"""
_B, _W = "b", "w"  # same as refs.B, W (no import: refs imports this module)

_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_K = "lr-the-cymry-"
_C = "https://creativecommons.org/"


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return _K + key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_LBY = ("J. E. Lloyd, London: Longmans, Green, 1911 (in my own words)", "J. E. Lloyd, Llundain: Longmans, Green, 1911 (yn fy ngeiriau fy hun)")

CITES = dict([
    _src("lloyd-kin", "Lloyd, History of Wales, pp. 163–164", "Lloyd, Hanes Cymru, tt. 163–164",
         "A History of Wales, vol. I, pp. 163–164: the name Combroges, fellow-countrymen", *_LBY,
         "Until the seventh century the people between the Severn and the Forth were Britons, Brython; facing the English advance they took the common name Combroges, ‘fellow-countrymen’, fighting for freedom under one gwledig; the name reached the North, where Cumberland still keeps it as ‘the land of the Cymry’; it did not reach the Britons of Devon, Cornwall and Brittany, who were their kin; the leaders of the Cymry in that long struggle were the men known to tradition as Gwŷr y Gogledd, the Men of the North.",
         "Hyd y seithfed ganrif Brythoniaid, Brython, oedd y bobl rhwng Hafren a Forth; yn wyneb y Saeson cymerasant yr enw cyffredin Combroges, ‘cyd-wladwyr’, yn ymladd dros ryddid dan un gwledig; cyrhaeddodd yr enw’r Gogledd, lle mae Cumberland yn ei gadw o hyd fel ‘gwlad y Cymry’; ni chyrhaeddodd Frythoniaid Dyfnaint, Cernyw a Llydaw, a oedd yn geraint iddynt; arweinwyr y Cymry yn y frwydr hir honno oedd y gwŷr a elwir yn y traddodiad yn Wŷr y Gogledd.",
         _LLOYD1),
    _src("lloyd-cambria", "Lloyd, History of Wales, pp. 191–192", "Lloyd, Hanes Cymru, tt. 191–192",
         "A History of Wales, vol. I, pp. 191–192: note on the name ‘Cymry’", *_LBY,
         "Zeuss first proposed the Combroges derivation in 1853, and it has been generally adopted; Cambria is the Latinised form of Cymru; Geoffrey of Monmouth gave it Camber son of Brutus, and Theophilus Evans in 1715 derived Cymry from Gomer son of Japheth.",
         "Zeuss a gynigiodd darddiad Combroges gyntaf yn 1853, ac fe’i derbyniwyd yn gyffredinol; Cambria yw ffurf Ladin Cymru; rhoddodd Sieffre o Fynwy Gamber fab Brutus iddo, a tharddodd Theophilus Evans yn 1715 Cymry o Gomer fab Jaffeth.",
         _LLOYD1),
    _src("lloyd-wealas", "Lloyd, History of Wales, p. 197", "Lloyd, Hanes Cymru, t. 197",
         "A History of Wales, vol. I, p. 197, note 14: the ‘Wealas’ of the Anglo-Saxon Chronicle", *_LBY,
         "The Anglo-Saxon Chronicle, under the year 743, calls the Britons ‘Wealas’; in that part of the Chronicle the name means the West Welsh, the men of Cornwall and Devon.",
         "Mae Cronicl yr Eingl-Sacsoniaid, dan y flwyddyn 743, yn galw’r Brythoniaid yn ‘Wealas’; yn y rhan honno o’r Cronicl golyga’r enw Gymry’r Gorllewin, gwŷr Cernyw a Dyfnaint.",
         _LLOYD1),
    _src("lloyd-hywel", "Lloyd, History of Wales, p. 337", "Lloyd, Hanes Cymru, t. 337",
         "A History of Wales, vol. I, p. 337 and note 82: Hywel ‘ruler of all Wales’", *_LBY,
         "Hywel reached the height of his power after 942 and became, as the law books call him, ‘by the grace of God ruler of all Wales’; the Cymraeg text of the laws has ‘O rat Duw … brenhin Kymry oll’, by the grace of God king of all the Cymry; all the texts of the laws stress in their prefaces how far his rule reached.",
         "Cyrhaeddodd Hywel benllanw ei rym wedi 942 a daeth, fel y geilw’r llyfrau cyfraith ef, ‘trwy ras Duw yn llywodraethwr Cymru gyfan’; mae testun Cymraeg y cyfreithiau’n dweud ‘O rat Duw … brenhin Kymry oll’; mae holl destunau’r cyfreithiau yn pwysleisio yn eu rhagymadroddion mor bell yr ymestynnai ei reolaeth.",
         _LLOYD1),
    _src("devolution", "Senedd Cymru, History of devolution", "Senedd Cymru, Hanes datganoli",
         "History of devolution", "Senedd Cymru / Welsh Parliament, online", "Senedd Cymru, ar-lein",
         "‘In the 10th century, Hywel Dda (Hywel the Good) is believed to have codified and re-ordered Welsh law’; ‘The Welsh Language Act 1967 repealed part of the Wales and Berwick Act and expanded the use of Welsh in public life’; ‘The Welsh Language Act 1993 gave Welsh equal legal status with English and repealed the 16th-century Laws in Wales Acts’; a referendum in 1997 passed by 6,721 votes and led to the National Assembly for Wales, established in 1999; in 2020 the Assembly became Senedd Cymru / Welsh Parliament.",
         "Credir i Hywel Dda yn y ddegfed ganrif gasglu ac aildrefnu cyfraith Cymru; ehangodd Deddf yr Iaith Gymraeg 1967 y defnydd o’r Gymraeg mewn bywyd cyhoeddus; rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfreithiol cyfartal i’r Gymraeg â’r Saesneg a diddymu Deddfau Cyfreithiau Cymru’r unfed ganrif ar bymtheg; pasiodd refferendwm yn 1997 o 6,721 o bleidleisiau gan arwain at Gynulliad Cenedlaethol Cymru, a sefydlwyd yn 1999; yn 2020 daeth y Cynulliad yn Senedd Cymru.",
         "https://senedd.wales/how-we-work/history-of-devolution/"),
    _src("ons-pop", "ONS, Census 2021: Wales", "SYG, Cyfrifiad 2021: Cymru",
         "Population and household estimates, Wales: Census 2021", "Office for National Statistics, 2022", "Swyddfa Ystadegau Gwladol, 2022",
         "On Census Day, 21 March 2021, the usual resident population of Wales was 3,107,500; it had grown by 44,000 (1.4%) since the census of 2011, when it was 3,063,456.",
         "Ar Ddiwrnod y Cyfrifiad, 21 Mawrth 2021, poblogaeth breswyl arferol Cymru oedd 3,107,500; roedd wedi tyfu 44,000 (1.4%) ers cyfrifiad 2011, pan oedd yn 3,063,456.",
         "https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/populationandhouseholdestimateswales/census2021"),
    _src("identity", "Welsh Government, Census 2021", "Llywodraeth Cymru, Cyfrifiad 2021",
         "Ethnic group, national identity, language and religion in Wales (Census 2021)", "Welsh Government, 29 November 2022", "Llywodraeth Cymru, 29 Tachwedd 2022",
         "55.2% of the population of Wales (1.7 million people) chose a ‘Welsh’ only national identity in 2021, against 57.5% (1.8 million) in 2011; 8.1% (251,000) chose both ‘Welsh’ and ‘British’, up from 7.1% (218,000) in 2011.",
         "Dewisodd 55.2% o boblogaeth Cymru (1.7 miliwn o bobl) hunaniaeth genedlaethol ‘Cymreig’ yn unig yn 2021, o’i gymharu â 57.5% (1.8 miliwn) yn 2011; dewisodd 8.1% (251,000) hunaniaeth ‘Gymreig’ a ‘Phrydeinig’, i fyny o 7.1% (218,000) yn 2011.",
         "https://www.gov.wales/ethnic-group-national-identity-language-and-religion-wales-census-2021-html"),
])

TITLE = "The Cymry: Wales and the Welsh, Who They Are and Their Name"
TITLE_CY = "Y Cymry: Cymru a’r Cymry, Pwy Ydyn Nhw a’u Henw"
_MINE = {k[len(_K):] for k in CITES}


def _c(*keys):
    return "[[cite:" + ",".join(_K + k if k in _MINE else k for k in keys) + "]]"


def _fig(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], _C + lic[1], en, cy, w, h)


_SA4, _BY2 = ("CC BY-SA 4.0", "licenses/by-sa/4.0/"), ("CC BY 2.0", "licenses/by/2.0/")
_PD, _CC0 = ("Public domain", "publicdomain/mark/1.0/"), ("CC0", "publicdomain/zero/1.0/")

FIGS = {
    "flag": _fig("Y Ddraig Goch ar y Fenai - National banner of Wales (Y Ddraig Goch) on the Fenai, Cymru (Wales) 02.jpg", "Llywelyn2000", _SA4,
                 "Y Ddraig Goch, the red dragon on green and white, the flag of Wales, flying over the Menai Strait",
                 "Y Ddraig Goch, y ddraig goch ar wyrdd a gwyn, baner Cymru, yn chwifio uwchben y Fenai", 1280, 903),
    "armes": _fig("Armes Prydein Vawr, f. 1.jpg", "Scribe X72; National Library of Wales", _PD,
                  "The opening of Armes Prydein in the Book of Taliesin, a poem of about AD 930 in which the name Cymry rings out again and again",
                  "Dechrau Armes Prydein yn Llyfr Taliesin, cerdd o tua 930 OC lle mae’r enw Cymry yn atseinio dro ar ôl tro", 684, 1000),
    "hywel": _fig("Cyfraith Hywel Dda, folio 1v (4783982).jpg", "National Library of Wales", _CC0,
                  "A page of the Law of Hywel Dda, the law that called its king ‘brenhin Kymry oll’, king of all the Cymry",
                  "Tudalen o Gyfraith Hywel Dda, y gyfraith a alwai ei brenin yn ‘brenhin Kymry oll’", 701, 883),
    "anthem": _fig("Cofeb Evan James a James James, Pontypridd.jpg", "Metro Centric", _BY2,
                   "The memorial to Evan James and James James, who gave Wales Hen Wlad Fy Nhadau, in Ynysangharad Park, Pontypridd",
                   "Y gofeb i Evan James a James James, a roddodd Hen Wlad Fy Nhadau i Gymru, ym Mharc Ynysangharad, Pontypridd", 1280, 853),
    "mimosa": _fig("Catherine Davies and her children, who emigrated to Patagonia on the 'Mimosa'.jpg", "Unknown photographer; People’s Collection Wales", _PD,
                   "Catherine Davies and her children, who sailed to Patagonia on the Mimosa in 1865",
                   "Catherine Davies a’i phlant, a hwyliodd i Batagonia ar y Mimosa yn 1865", 523, 750),
    "senedd": _fig("The Senedd, Cardiff Bay, South Wales. Frontage.jpg", "Rosser1954", _SA4,
                   "The Senedd in Cardiff Bay, the parliament of Wales, opened on St David’s Day 2006",
                   "Y Senedd ym Mae Caerdydd, senedd Cymru, a agorwyd ar Ddydd Gŵyl Dewi 2006", 1280, 719),
}

P_EN = [
    "Who are the Cymry? They are the people of Wales: the Cymry (the Welsh), who have called themselves by that one name for more than thirteen hundred years, and who speak Cymraeg (Welsh), the oldest living language of the island of Britain. Anyone looking for Wales and the Welsh is looking for the Cymry, and the Cymry have always known exactly who they are." + _c("lr-country-name", "lt-gpc"),
    "In this long read I set out who the Cymry are and where their name comes from, why the English call them by another, and what makes Wales and the Welsh a nation: the land and its border, the law of Hywel Dda, the princes, the language that outlived every attempt to silence it, the flag, the saint and the song, the Senedd, the Cymry overseas, and the people of Wales today.",
    "|| The people | The Cymry; one man a Cymro, one woman a Cymraes",
    "|| The land | Cymru, called Wales in English and Cambria in Latin",
    "|| The language | Cymraeg, from Brittonic, the old language of the Britons",
    "|| The name | From Brittonic combrogi, ‘fellow countrymen’",
    "|| Today | 3,107,500 people in Wales in 2021; about 538,000 speak Cymraeg",
    "|| How we know | Recorded: the old poems and laws, J. E. Lloyd, and the Census of 2021",
    "## Who Are the Cymry?",
    "The Cymry are the Britons of the island of Britain who held their ground in the west. Before Rome came, and long after it left, the people between the Severn and the Forth were Britons, Brython in their own tongue. When the English pressed in from the east, the Britons of the west and the north stood together, and they came to call themselves by a new name, Cymry, the fellow countrymen. J. E. Lloyd, the great historian of early Wales, held that this long struggle, which ran to the middle of the seventh century, made the name." + _c("lloyd-kin", "lr-country-name"),
    "Their language is Cymraeg. It grew from Brittonic, the speech of the Britons, which was spoken over most of the island before Rome, and it is still the everyday language of hundreds of thousands. Its closest sisters are Breton and Cornish: bara, bread, is bara in Breton and Cornish too, and caer, a fort, is kêr in Breton." + _c("lt-gpc"),
    "Where the Cymry first came from is a question their own writers have asked for a thousand years. The History of the Britons, gathered in Gwynedd about AD 829, says that Britain takes its name from Brutus of the line of Troy. Theophilus Evans, in Drych y Prif Oesoedd, traced the Cymry to Gomer son of Japheth, and Sharon Turner and Peter Roberts followed them back to the Cimmerians. That whole search, writer by writer, has its own long read, From Gomer to the Khumry." + _c("lr-gomer-khumry-hb", "x5-drych-1740", "st-as", "lr-gomer-khumry-rob"),
    "One thing the Cymry never called themselves is Celts. Nobody in Wales used that word of themselves until Edward Lhuyd put the name ‘Celtic’ on the languages of Wales, Cornwall, Brittany, Ireland and Scotland in his Archaeologia Britannica of 1707. The Cymry were, and are, Britons, the oldest people of the island, as the long reads on the first Britons and on Britons, not Celts, set out." + _c("rv-lhuyd-dwb"),
    "-> story-gomer-to-khumry.html | From Gomer to the Khumry: where did the Cymry come from?",
    "-> story-celts.html | Britons, not Celts",
    "-> story-first-britons.html | Where the first Britons came from",
    "## The Name: Cymry, Cymru, Cambria and Wales",
    "The name Cymry comes from the old Brittonic word combrogi, made of com-, ‘together’, and brog-, ‘land, region, border’. A Cymro is one who shares the land with you: a fellow countryman. The German scholar Zeuss first set out that meaning in 1853, and it has been held ever since." + _c("lt-gpc", "lr-the-cymry-lloyd-cambria"),
    "The name belongs to the age of the great wars for the island. In 633 Cadwallon ap Cadfan, king of Gwynedd, with Penda of Mercia as his ally, defeated and killed Edwin of Northumbria, the strongest English king of his day. A praise poem to Cadwallon survives, Moliant Cadwallon, which the scholar Ifor Williams held could date from Cadwallon’s own lifetime, about 634." + _c("g64-wcd-cadwallon", "b3a-wcd-moliant"),
    "By about AD 930 the name rang out across a whole poem. Armes Prydein, the Prophecy of Britain, kept in the Book of Taliesin, calls on the Cymry again and again to rise and win back the island, with their friends beside them: ‘A chymot Kymry a gwyr Dulyn’, the reconciling of the Cymry and the men of Dublin, with the Irish, the men of Cornwall and the men of Strathclyde, and an ally from Brittany." + _c("g10-mj-armes", "g50-mj-armes"),
    "!! armes",
    "For centuries one word served for the people and for the land. Kymry or Cymry meant the Cymry and Wales alike, and only later were the two spellings, Cymry for the people and Cymru for the country, settled apart. In Latin the land was Cambria, the Latin form of Cymru, and its people Cambrenses. Gerald of Wales, writing in the 1190s, gave the name as Wales had long told it: Cambria, the land of Camber son of Brutus, ‘hence the country is properly and truly called Cambria’." + _c("lt-gpc", "lr-the-cymry-lloyd-cambria", "p3-gerald-cambria"),
    "Wales and Welsh are English words, and they come from the English side of the border. The Anglo-Saxon Chronicle calls the Britons Wealas, a word the English used for the old peoples of the island, even for the Britons of Cornwall and Devon; from it come Wales and Welsh. Gerald of Wales wrote the same: the name Wales came from the Saxons, who gave it to every people not their own. The Cymry have kept their own name all along. A Cymro living in Cardiff or in Patagonia today calls himself by the name Cadwallon’s war band would have known." + _c("lr-the-cymry-lloyd-wealas", "p3-gerald-cambria"),
    "## Kin in the North, in Cornwall and in Brittany",
    "The first Cymry were not only in what is now Wales. In the sixth and seventh centuries Britons held the whole west of the island, up into what is now southern Scotland. The History of the Britons names the poets of that northern world, Neirin and Taliesin among them, and the kings who fought for it, Urien, Rhydderch, Gwallawg and Morgan. Aneirin’s Y Gododdin, a poem of that northern world, mourns the war band that went to Catraeth, of whom ‘none escaped but three’. Lloyd held that the leaders of the Cymry in the long war for the island were these men, remembered as Gwŷr y Gogledd, the Men of the North." + _c("ho-hb", "lr-the-cymry-lloyd-kin", "g43-gododdin-xxi"),
    "That northern land, Yr Hen Ogledd, the Old North, still keeps the name of the Cymry. Cumberland and Cumbria are ‘the land of the Cymry’, and the British speech of Strathclyde, Cumbric, was a language closely related to Cymraeg; Glasgow itself is the green hollow, and Lanark the clearing, llannerch." + _c("g29-lloyd-cymry", "g43-glasgowstory"),
    "To the south-west, the Britons of Cornwall and Devon, and the Britons who crossed the sea to Armorica and made it Brittany, Llydaw, were kin of the Cymry too. Gildas, writing in the sixth century, told of Britons who sailed beyond the seas. Their speech grew into Cornish and Breton, the two sisters of Cymraeg. The name Cymry itself, Lloyd noted, never reached them: it was the name of the Britons who stood together in the west and the north, while the Cornish and the Bretons kept their kinship under names of their own." + _c("lr-the-cymry-lloyd-kin", "gildas-giles", "lt-gpc"),
    "-> story-hen-ogledd.html | Yr Hen Ogledd: the Old North of the Cymry",
    "-> story-brittany.html | Brittany and the Britons who crossed the sea",
    "## Wales and the Welsh",
    "Wales is the country on the western side of the island of Britain, with the sea on three sides and England to the east. Its old border with England is still called by the name of the great earthwork that marks it. Asser, the Welsh scholar at the court of King Alfred, wrote that a king named Offa, who ruled Mercia in the eighth century, had a great dyke made between Wales and Mercia from sea to sea. In Cymraeg, England is still ‘y tu draw i Glawdd Offa’, the other side of Offa’s Dyke." + _c("lr-country-offa"),
    "!! place-offasdyke",
    "Within that land stood the old kingdoms: Gwynedd, Powys, Deheubarth, Morgannwg and Gwent among them. Rhodri Mawr brought the greater part of Wales together in the ninth century, and set a goal for every prince after him. His grandson Hywel Dda went further. Hywel called men from every part of Wales to his hunting lodge at Whitland, and there, probably about 945, the customs of the whole country were gathered into one law." + _c("lr-country-rhodri", "lr-country-hywel", "k3-hywel-dwb"),
    "That law made one people under one law. Its books call Hywel ‘brenhin Kymry oll’, king of all the Cymry, and in it the word Cymro meant a man with his own place in the land, set apart from the landless stranger. The Dictionary of Welsh Biography holds that Hywel’s law helped build a sense of national unity among the Cymry of the Middle Ages." + _c("lr-the-cymry-lloyd-hywel", "lr-country-name", "k3-hywel-dwb"),
    "!! hywel",
    "The princes made Wales a principality. Llywelyn ap Gruffudd took the title Prince of Wales in 1258, and on 29 September 1267, at the ford of Montgomery, the king of England recognised that title by the Treaty of Montgomery, for Llywelyn and his heirs. In 1282, when the archbishop of Canterbury urged the people of Eryri to give way, they answered that they would do homage to no stranger ‘of whose language, customs and laws they are utterly ignorant’." + _c("lr-country-title", "lr-country-montgomery", "senedd-peckham-1282"),
    "Two more princes set their mark on the nation. Gruffudd ap Llywelyn overcame his rival in the south, Gruffudd ap Rhydderch, in 1055 and ruled from sea to sea, king of Gwynedd, Powys, Deheubarth and Morgannwg together. And in 1406 Owain Glyndŵr, Prince of Wales, wrote from Pennal to the king of France asking for an archbishopric at St Davids, clergy who knew Cymraeg, and two universities, one in north Wales and one in south Wales." + _c("lr-country-gruffudd", "lr-country-pennal"),
    "Later laws were made for Wales from outside. The Laws in Wales Acts of 1535 and 1542 divided the whole country into shires, with justices of the peace and members of Parliament; in 1542, twenty-seven members from Wales were elected to the House of Commons. Those Acts were repealed at last by the Welsh Language Act 1993. How Wales grew into a country, step by step, has its own long read." + _c("lw-wjec-acts", "wn-act1536", "lr-the-cymry-devolution"),
    "-> story-when-did-wales-become-a-country.html | When Did Wales Become a Country?",
    "-> wales-in-10.html | The history of Wales in 10 minutes",
    "## A Language That Lived",
    "The language is the heart of the Cymry. An Act of 1563 ordered that the Bible and the Book of Common Prayer should be put into Cymraeg by St David’s Day 1567, and in 1588 William Morgan gave the Cymry the whole Bible in their own tongue, translated from the Hebrew and the Greek. The National Library of Wales calls it the foundation stone on which modern Welsh literature has been built: Morgan shaped the classical language of the poets into the written Cymraeg used to this day." + _c("tu-1588-nlw", "lt-nlw-1588"),
    "!! trea-bible-1588",
    "Every Sunday for three hundred years, in church and chapel, that Bible kept the language strong. In the twentieth century the law began to stand behind it. The Welsh Language Act 1967 widened the use of Cymraeg in public life; the Welsh Language Act 1993 gave it equal standing with English, on the principle that the two languages ‘should be treated on a basis of equality’; and the Welsh Language (Wales) Measure 2011 laid down in one plain line: ‘The Welsh language has official status in Wales.’" + _c("lr-the-cymry-devolution", "wr-act1993", "wn-measure"),
    "At the Census of 2021, about 538,000 people in Wales aged three and over, 17.8 per cent, could speak Cymraeg. In the capital the language is growing: in Cardiff the share who speak it rose from 11.1 per cent in 2011 to 12.2 per cent in 2021, about 6,000 more people. The nation has set itself the aim of a million speakers by 2050." + _c("wr-census2021", "g08-gov-census2021", "wr-2050"),
    "-> story-language.html | How the language survived",
    "## Flag, Saint and Song",
    "The flag of Wales is Y Ddraig Goch, the red dragon. The red dragon is old in Welsh story: in the History of the Britons, the boy Emrys shows King Gwrtheyrn two dragons beneath the ground, one white and one red, and the red one drives out the white. In February 1959 the Queen directed that only the Red Dragon on a green and white flag should fly on government buildings in Wales." + _c("g25-hb-dragons", "g15-hansard-flag1959"),
    "!! flag",
    "The saint of the Cymry is Dewi Sant, Saint David, the son of Sant, king of Ceredigion, and of Non. His feast on 1 March was already in the Irish Martyrology of Oengus about 800, and Dydd Gŵyl Dewi, St David’s Day, is the national day of Wales." + _c("sa-dewi-dwb"),
    "The song of the Cymry is Hen Wlad Fy Nhadau, The Old Land of My Fathers. In January 1856 James James, a harpist of Pontypridd, made the tune, which he called Glan Rhondda, and his father Evan James, a weaver, wrote the words. It was sung within a week in the vestry of Tabor Chapel at Maesteg, and it went on from the valleys to the whole nation, which sings it as its anthem to this day." + _c("g08-bbc-anthem", "pi-ejames-dwb"),
    "!! anthem",
    "-> symbols.html | The symbols of Wales",
    "## The Senedd and the Cymry Overseas",
    "Wales has its own parliament again. In 1997 the people of Wales voted, by 6,721 votes, for a National Assembly, which began its work in 1999. Its home, the Senedd in Cardiff Bay, was opened on St David’s Day 2006; in 2011 a referendum gave it full powers to make laws in its own fields; and on 6 May 2020 it took the name Senedd Cymru, the Welsh Parliament. At the Senedd election of 2021, sixteen- and seventeen-year-olds voted for the first time, and the Senedd Cymru (Members and Elections) Act 2024 brought a new voting system from the election of 2026." + _c("lr-country-senedd", "lr-the-cymry-devolution", "lr-country-laws"),
    "!! senedd",
    "The Cymry have also carried their name across the world. On 28 May 1865 the Mimosa sailed from Liverpool for Patagonia with about 150 people, families from Aberdare, Mountain Ash and the north, and after two months at sea they came ashore where Puerto Madryn stands. They made Y Wladfa, the Welsh settlement in Chubut, where Cymraeg is still taught and spoken and Trelew holds its own eisteddfod." + _c("wl-howat", "patagonia-wales"),
    "!! mimosa",
    "-> welsh-overseas.html | The Cymry overseas",
    "## The People of Wales Today",
    "Who are the people of Wales today? On Census Day, 21 March 2021, Wales was the home of 3,107,500 people, 44,000 more than in 2011. More than half of them, 55.2 per cent, about 1.7 million, gave their national identity as Welsh alone, and another 8.1 per cent as Welsh and British." + _c("lr-the-cymry-ons-pop", "lr-the-cymry-identity"),
    "So the Cymry are a people and a nation at once: everyone who makes Wales their home, and who shares the land, the very thing the old word combrogi meant. Some carry the name from a line that goes back to Cadwallon and Hywel; some came yesterday and learnt Cymraeg in a night class. The name has always been wide enough for all of them." + _c("lt-gpc"),
    "-> wales-today.html | Wales today",
    "From the wars of the seventh century to the Census of 2021, one name has carried the people of Wales through every age: Cymry, the fellow countrymen. It rang out in Armes Prydein, it stood in the law of Hywel Dda and in the title of Llywelyn, it was printed in William Morgan’s Bible, and it is sung every time a crowd sings Hen Wlad Fy Nhadau. Wales and the Welsh are the English words; the Cymry is what the people of Wales have always called themselves, and still do.",
]

P_CY = [
    "Pwy yw’r Cymry? Pobl Cymru ydyn nhw: y Cymry, sydd wedi galw eu hunain wrth yr un enw hwnnw ers mwy na thair canrif ar ddeg, ac sy’n siarad y Gymraeg, iaith fyw hynaf ynys Prydain. Mae pwy bynnag sy’n chwilio am Gymru a’r Cymry, ‘Wales and the Welsh’ yn Saesneg, yn chwilio am y Cymry, ac mae’r Cymry wedi gwybod erioed yn union pwy ydyn nhw." + _c("lr-country-name", "lt-gpc"),
    "Yn yr erthygl hon dangosaf pwy yw’r Cymry ac o ble daw eu henw, pam y mae’r Saeson yn eu galw wrth enw arall, a beth sy’n gwneud Cymru a’r Cymry yn genedl: y wlad a’i ffin, cyfraith Hywel Dda, y tywysogion, yr iaith a oroesodd bob ymgais i’w thawelu, y faner, y sant a’r gân, y Senedd, y Cymry ar wasgar, a phobl Cymru heddiw.",
    "|| Y bobl | Y Cymry; un dyn yn Gymro, un wraig yn Gymraes",
    "|| Y wlad | Cymru, Wales yn Saesneg a Cambria yn Lladin",
    "|| Yr iaith | Y Gymraeg, o’r Frythoneg, hen iaith y Brythoniaid",
    "|| Yr enw | O’r Frythoneg combrogi, ‘cyd-wladwyr’",
    "|| Heddiw | 3,107,500 o bobl yng Nghymru yn 2021; tua 538,000 yn siarad Cymraeg",
    "|| Sut y gwyddom | Wedi’i gofnodi: yr hen gerddi a’r cyfreithiau, J. E. Lloyd, a Chyfrifiad 2021",
    "## Pwy Yw’r Cymry?",
    "Y Cymry yw Brythoniaid ynys Prydain a ddaliodd eu tir yn y gorllewin. Cyn i Rufain ddod, a hir wedi iddi fynd, Brythoniaid, Brython yn eu hiaith eu hunain, oedd y bobl rhwng Hafren a Forth. Pan bwysodd y Saeson i mewn o’r dwyrain, safodd Brythoniaid y gorllewin a’r gogledd gyda’i gilydd, a daethant i alw eu hunain wrth enw newydd, Cymry, y cyd-wladwyr. Daliai J. E. Lloyd, hanesydd mawr Cymru gynnar, mai’r frwydr hir honno, a barhaodd hyd ganol y seithfed ganrif, a greodd yr enw." + _c("lloyd-kin", "lr-country-name"),
    "Eu hiaith yw’r Gymraeg. Tyfodd o’r Frythoneg, iaith y Brythoniaid, a siaredid dros y rhan fwyaf o’r ynys cyn Rhufain, ac mae’n iaith bob dydd i gannoedd o filoedd o hyd. Ei chwiorydd agosaf yw’r Llydaweg a’r Gernyweg: bara yw bara yn Llydaweg a Chernyweg hefyd, a kêr yw caer yn Llydaweg." + _c("lt-gpc"),
    "Mae o ble y daeth y Cymry gyntaf yn gwestiwn a holodd eu hawduron eu hunain ers mil o flynyddoedd. Dywed Hanes y Brythoniaid, a gasglwyd yng Ngwynedd tua 829 OC, mai gan Frutus o linach Caerdroea y cafodd Prydain ei henw. Olrheiniodd Theophilus Evans, yn Drych y Prif Oesoedd, y Cymry i Gomer fab Jaffeth, a dilynodd Sharon Turner a Peter Roberts hwy yn ôl at y Cimeriaid. Mae gan yr holl chwilio hwnnw, awdur wrth awdur, ei erthygl hir ei hun, O Gomer i’r Khumry." + _c("lr-gomer-khumry-hb", "x5-drych-1740", "st-as", "lr-gomer-khumry-rob"),
    "Un peth na alwodd y Cymry eu hunain erioed yw Celtiaid. Ni ddefnyddiodd neb yng Nghymru’r gair hwnnw amdanynt eu hunain nes i Edward Lhuyd roi’r enw ‘Celtaidd’ ar ieithoedd Cymru, Cernyw, Llydaw, Iwerddon a’r Alban yn ei Archaeologia Britannica yn 1707. Brythoniaid oedd y Cymry, ac ydyn nhw o hyd, pobl hynaf yr ynys, fel y dengys yr erthyglau ar y Brythoniaid cyntaf ac ar Frythoniaid, nid Celtiaid." + _c("rv-lhuyd-dwb"),
    "-> story-gomer-to-khumry.html | O Gomer i’r Khumry: o ble daeth y Cymry?",
    "-> story-celts.html | Brythoniaid, nid Celtiaid",
    "-> story-first-britons.html | O ble y daeth y Brythoniaid cyntaf",
    "## Yr Enw: Cymry, Cymru, Cambria a Wales",
    "Daw’r enw Cymry o’r hen air Brythoneg combrogi, o com-, ‘ynghyd’, a brog-, ‘bro, ardal, ffin’. Cymro yw un sy’n rhannu’r wlad â chi: cyd-wladwr. Yr ysgolhaig Almaenig Zeuss a osododd yr ystyr honno allan gyntaf yn 1853, ac fe’i derbyniwyd byth oddi ar hynny." + _c("lt-gpc", "lr-the-cymry-lloyd-cambria"),
    "Perthyn yr enw i oes y rhyfeloedd mawr am yr ynys. Yn 633 trechodd a lladdodd Cadwallon ap Cadfan, brenin Gwynedd, gyda Penda o Fersia’n gynghreiriad, Edwin o Northumbria, brenin Seisnig cryfaf ei ddydd. Mae cerdd foliant i Gadwallon wedi goroesi, Moliant Cadwallon, y daliai’r ysgolhaig Ifor Williams y gallai ddyddio o oes Cadwallon ei hun, tua 634." + _c("g64-wcd-cadwallon", "b3a-wcd-moliant"),
    "Erbyn tua 930 OC roedd yr enw’n atseinio drwy gerdd gyfan. Mae Armes Prydein, a gedwir yn Llyfr Taliesin, yn galw ar y Cymry dro ar ôl tro i godi ac ennill yr ynys yn ôl, a’u cyfeillion wrth eu hochr: ‘A chymot Kymry a gwyr Dulyn’, gyda Gwyddyl Iwerddon, gwŷr Cernyw a gwŷr Ystrad Clud, a chynghreiriad o Lydaw." + _c("g10-mj-armes", "g50-mj-armes"),
    "!! armes",
    "Am ganrifoedd roedd un gair yn gwasanaethu’r bobl a’r wlad. Golygai Kymry neu Cymry y Cymry a Chymru fel ei gilydd, a dim ond yn ddiweddarach y gosodwyd y ddau sillafiad ar wahân, Cymry am y bobl a Cymru am y wlad. Yn Lladin Cambria oedd y wlad, ffurf Ladin Cymru, a Cambrenses ei phobl. Rhoddodd Gerallt Gymro, yn ysgrifennu yn y 1190au, yr enw fel yr adroddai Cymru ef ers tro: Cambria, gwlad Camber fab Brutus, ac felly, meddai, y gelwir y wlad yn briodol ac yn gywir yn Cambria." + _c("lt-gpc", "lr-the-cymry-lloyd-cambria", "p3-gerald-cambria"),
    "Geiriau Saesneg yw Wales a Welsh, ac maent yn dod o ochr Seisnig y ffin. Mae Cronicl yr Eingl-Sacsoniaid yn galw’r Brythoniaid yn Wealas, gair a ddefnyddiai’r Saeson am hen bobloedd yr ynys, hyd yn oed am Frythoniaid Cernyw a Dyfnaint; ohono daw Wales a Welsh. Dywedodd Gerallt Gymro yr un peth: o’r Saeson y daeth yr enw Wales, a’i rhoddai i bob pobl nad oedd yn eiddo iddynt hwy. Mae’r Cymry wedi cadw eu henw eu hunain ar hyd yr amser. Mae Cymro sy’n byw yng Nghaerdydd neu ym Mhatagonia heddiw yn galw ei hun wrth yr enw y byddai gosgordd Cadwallon wedi’i adnabod." + _c("lr-the-cymry-lloyd-wealas", "p3-gerald-cambria"),
    "## Ceraint yn y Gogledd, yng Nghernyw ac yn Llydaw",
    "Nid yn yr hyn sydd heddiw’n Gymru yn unig yr oedd y Cymry cyntaf. Yn y chweched a’r seithfed ganrif daliai Brythoniaid holl orllewin yr ynys, i fyny i’r hyn sydd heddiw’n dde’r Alban. Mae Hanes y Brythoniaid yn enwi beirdd y byd gogleddol hwnnw, Neirin a Thaliesin yn eu plith, a’r brenhinoedd a ymladdodd drosto, Urien, Rhydderch, Gwallawg a Morgan. Mae Y Gododdin Aneirin, cerdd o’r byd gogleddol hwnnw, yn galaru am yr osgordd a aeth i Gatraeth, lle ‘ny diengis namyn tri’, ni ddihangodd ond tri. Daliai Lloyd mai’r rhain, a gofir fel Gwŷr y Gogledd, oedd arweinwyr y Cymry yn y rhyfel hir am yr ynys." + _c("ho-hb", "lr-the-cymry-lloyd-kin", "g43-gododdin-xxi"),
    "Mae’r wlad ogleddol honno, yr Hen Ogledd, yn cadw enw’r Cymry o hyd. Cumberland a Cumbria yw gwlad y Cymry, ac roedd iaith Frythonig Ystrad Clud, y Gymbrieg, yn perthyn yn agos i’r Gymraeg; ystyr Glasgow ei hun yw’r pant gwyrdd, a Lanark yw’r llannerch." + _c("g29-lloyd-cymry", "g43-glasgowstory"),
    "I’r de-orllewin, roedd Brythoniaid Cernyw a Dyfnaint, a’r Brythoniaid a groesodd y môr i Armorica a’i gwneud yn Llydaw, yn geraint i’r Cymry hefyd. Soniodd Gildas, yn ysgrifennu yn y chweched ganrif, am Frythoniaid a hwyliodd dros y moroedd. Tyfodd eu hiaith yn Gernyweg ac yn Llydaweg, dwy chwaer y Gymraeg. Ni chyrhaeddodd yr enw Cymry ei hun hwy, fel y nododd Lloyd: enw’r Brythoniaid a safodd gyda’i gilydd yn y gorllewin a’r gogledd ydoedd, tra cadwodd y Cernywiaid a’r Llydawiaid eu carennydd dan enwau eu hunain." + _c("lr-the-cymry-lloyd-kin", "gildas-giles", "lt-gpc"),
    "-> story-hen-ogledd.html | Yr Hen Ogledd: hen ogledd y Cymry",
    "-> story-brittany.html | Llydaw a’r Brythoniaid a groesodd y môr",
    "## Cymru a’r Cymry",
    "Cymru yw’r wlad ar ochr orllewinol ynys Prydain, gyda’r môr ar dair ochr a Lloegr i’r dwyrain. Gelwir ei hen ffin â Lloegr o hyd wrth enw’r clawdd pridd mawr sy’n ei nodi. Ysgrifennodd Asser, yr ysgolhaig o Gymro yn llys y Brenin Alffred, i frenin o’r enw Offa, a deyrnasai ar Fersia yn yr wythfed ganrif, beri codi clawdd mawr rhwng Cymru a Mersia o fôr i fôr. Yn Gymraeg, mae Lloegr o hyd ‘y tu draw i Glawdd Offa’." + _c("lr-country-offa"),
    "!! place-offasdyke",
    "O fewn y wlad honno safai’r hen deyrnasoedd: Gwynedd, Powys, Deheubarth, Morgannwg a Gwent yn eu plith. Unodd Rhodri Mawr y rhan fwyaf o Gymru yn y nawfed ganrif, a gosod nod i bob tywysog ar ei ôl. Aeth ei ŵyr Hywel Dda ymhellach. Galwodd Hywel wŷr o bob rhan o Gymru i’w helfdy yn Hendy-gwyn ar Daf, ac yno, tua 945 yn ôl pob tebyg, casglwyd arferion y wlad gyfan yn un gyfraith." + _c("lr-country-rhodri", "lr-country-hywel", "k3-hywel-dwb"),
    "Gwnaeth y gyfraith honno un bobl dan un gyfraith. Mae ei llyfrau’n galw Hywel yn ‘brenhin Kymry oll’, ac ynddi golygai’r gair Cymro ŵr â’i le ei hun yn y tir, ar wahân i’r alltud heb dir. Mae’r Bywgraffiadur Cymreig yn dal i gyfraith Hywel helpu i greu ymdeimlad o undod cenedlaethol ymhlith Cymry’r Oesoedd Canol." + _c("lr-the-cymry-lloyd-hywel", "lr-country-name", "k3-hywel-dwb"),
    "!! hywel",
    "Gwnaeth y tywysogion Gymru’n dywysogaeth. Cymerodd Llywelyn ap Gruffudd y teitl Tywysog Cymru yn 1258, ac ar 29 Medi 1267, yn Rhyd Chwima ger Trefaldwyn, cydnabu brenin Lloegr y teitl hwnnw drwy Gytundeb Trefaldwyn, i Lywelyn a’i etifeddion. Yn 1282, pan anogodd archesgob Caergaint bobl Eryri i ildio, atebasant na wnaent wrogaeth i unrhyw estron nad oeddent yn gwybod dim am ei iaith, ei arferion na’i gyfreithiau." + _c("lr-country-title", "lr-country-montgomery", "senedd-peckham-1282"),
    "Gadawodd dau dywysog arall eu hôl ar y genedl. Trechodd Gruffudd ap Llywelyn ei wrthwynebydd yn y de, Gruffudd ap Rhydderch, yn 1055 a rheoli o fôr i fôr, yn frenin Gwynedd, Powys, Deheubarth a Morgannwg gyda’i gilydd. Ac yn 1406 ysgrifennodd Owain Glyndŵr, Tywysog Cymru, o Bennal at frenin Ffrainc yn gofyn am archesgobaeth yn Nhyddewi, clerigwyr a fedrai’r Gymraeg, a dwy brifysgol, un yng ngogledd Cymru ac un yn ne Cymru." + _c("lr-country-gruffudd", "lr-country-pennal"),
    "Gwnaed cyfreithiau diweddarach i Gymru o’r tu allan. Rhannodd Deddfau Cyfreithiau Cymru 1535 a 1542 y wlad gyfan yn siroedd, gydag ynadon heddwch ac aelodau seneddol; yn 1542 etholwyd saith ar hugain o aelodau o Gymru i Dŷ’r Cyffredin. Diddymwyd y Deddfau hynny o’r diwedd gan Ddeddf yr Iaith Gymraeg 1993. Mae gan y modd y tyfodd Cymru’n wlad, gam wrth gam, ei erthygl hir ei hun." + _c("lw-wjec-acts", "wn-act1536", "lr-the-cymry-devolution"),
    "-> story-when-did-wales-become-a-country.html | Pryd Daeth Cymru’n Wlad?",
    "-> wales-in-10.html | Hanes Cymru mewn 10 munud",
    "## Iaith a Oroesodd",
    "Yr iaith yw calon y Cymry. Gorchmynnodd Deddf yn 1563 droi’r Beibl a’r Llyfr Gweddi Gyffredin i’r Gymraeg erbyn Dydd Gŵyl Dewi 1567, ac yn 1588 rhoddodd William Morgan y Beibl cyfan i’r Cymry yn eu hiaith eu hunain, wedi’i gyfieithu o’r Hebraeg a’r Roeg. Geilw Llyfrgell Genedlaethol Cymru ef yn garreg sylfaen llenyddiaeth Gymraeg fodern: lluniodd Morgan iaith glasurol y beirdd yn Gymraeg ysgrifenedig a ddefnyddir hyd heddiw." + _c("tu-1588-nlw", "lt-nlw-1588"),
    "!! trea-bible-1588",
    "Bob Sul am dri chan mlynedd, mewn eglwys a chapel, cadwodd y Beibl hwnnw’r iaith yn gryf. Yn yr ugeinfed ganrif dechreuodd y gyfraith sefyll y tu ôl iddi. Ehangodd Deddf yr Iaith Gymraeg 1967 y defnydd o’r Gymraeg mewn bywyd cyhoeddus; rhoddodd Deddf yr Iaith Gymraeg 1993 statws cyfartal iddi â’r Saesneg, ar yr egwyddor y dylid trin y ddwy iaith ar sail cydraddoldeb; a gosododd Mesur y Gymraeg (Cymru) 2011 i lawr mewn un llinell blaen: ‘Mae statws swyddogol i’r Gymraeg yng Nghymru.’" + _c("lr-the-cymry-devolution", "wr-act1993", "wn-measure"),
    "Yng Nghyfrifiad 2021, gallai tua 538,000 o bobl yng Nghymru dair oed a throsodd, 17.8 y cant, siarad Cymraeg. Yn y brifddinas mae’r iaith yn tyfu: yng Nghaerdydd cododd cyfran y siaradwyr o 11.1 y cant yn 2011 i 12.2 y cant yn 2021, tua 6,000 yn fwy o bobl. Mae’r genedl wedi gosod nod iddi ei hun o filiwn o siaradwyr erbyn 2050." + _c("wr-census2021", "g08-gov-census2021", "wr-2050"),
    "-> story-language.html | Sut y goroesodd yr iaith",
    "## Baner, Sant a Chân",
    "Baner Cymru yw’r Ddraig Goch. Mae’r ddraig goch yn hen yn stori Cymru: yn Hanes y Brythoniaid, mae’r bachgen Emrys yn dangos i’r Brenin Gwrtheyrn ddwy ddraig dan y ddaear, un wen ac un goch, ac mae’r goch yn gyrru’r wen allan. Ym mis Chwefror 1959 gorchmynnodd y Frenhines mai dim ond y Ddraig Goch ar faner werdd a gwyn a gâi chwifio ar adeiladau’r llywodraeth yng Nghymru." + _c("g25-hb-dragons", "g15-hansard-flag1959"),
    "!! flag",
    "Sant y Cymry yw Dewi Sant, mab Sant, brenin Ceredigion, a Non. Roedd ei ŵyl ar 1 Mawrth eisoes ym Merthyrologiwm Oengus o Iwerddon tua 800, a Dydd Gŵyl Dewi yw diwrnod cenedlaethol Cymru." + _c("sa-dewi-dwb"),
    "Cân y Cymry yw Hen Wlad Fy Nhadau. Ym mis Ionawr 1856 lluniodd James James, telynor o Bontypridd, y dôn, a alwodd yn Glan Rhondda, ac ysgrifennodd ei dad Evan James, gwehydd, y geiriau. Fe’i canwyd o fewn wythnos yn festri Capel Tabor ym Maesteg, ac aeth ymlaen o’r cymoedd i’r genedl gyfan, sy’n ei chanu’n anthem hyd heddiw." + _c("g08-bbc-anthem", "pi-ejames-dwb"),
    "!! anthem",
    "-> symbols.html | Symbolau Cymru",
    "## Y Senedd a’r Cymry ar Wasgar",
    "Mae gan Gymru ei senedd ei hun unwaith eto. Yn 1997 pleidleisiodd pobl Cymru, o 6,721 o bleidleisiau, dros Gynulliad Cenedlaethol, a ddechreuodd ar ei waith yn 1999. Agorwyd ei gartref, y Senedd ym Mae Caerdydd, ar Ddydd Gŵyl Dewi 2006; yn 2011 rhoddodd refferendwm bwerau llawn iddo i wneud deddfau yn ei feysydd ei hun; ac ar 6 Mai 2020 cymerodd yr enw Senedd Cymru. Yn etholiad y Senedd yn 2021 pleidleisiodd pobl ifanc un ar bymtheg a dwy ar bymtheg oed am y tro cyntaf, a daeth Deddf Senedd Cymru (Aelodau ac Etholiadau) 2024 â threfn bleidleisio newydd o etholiad 2026." + _c("lr-country-senedd", "lr-the-cymry-devolution", "lr-country-laws"),
    "!! senedd",
    "Mae’r Cymry hefyd wedi cario eu henw ar draws y byd. Ar 28 Mai 1865 hwyliodd y Mimosa o Lerpwl am Batagonia gyda thua 150 o bobl, teuluoedd o Aberdâr, Aberpennar a’r gogledd, ac wedi deufis ar y môr daethant i’r lan lle saif Porth Madryn. Gwnaethant y Wladfa yn Chubut, lle mae’r Gymraeg yn cael ei dysgu a’i siarad o hyd a lle mae Trelew yn cynnal ei heisteddfod ei hun." + _c("wl-howat", "patagonia-wales"),
    "!! mimosa",
    "-> welsh-overseas.html | Y Cymry ar wasgar",
    "## Pobl Cymru Heddiw",
    "Pwy yw pobl Cymru heddiw? Ar Ddiwrnod y Cyfrifiad, 21 Mawrth 2021, roedd Cymru’n gartref i 3,107,500 o bobl, 44,000 yn fwy nag yn 2011. Rhoddodd mwy na hanner ohonynt, 55.2 y cant, tua 1.7 miliwn, eu hunaniaeth genedlaethol fel Cymreig yn unig, ac 8.1 y cant arall fel Cymreig a Phrydeinig." + _c("lr-the-cymry-ons-pop", "lr-the-cymry-identity"),
    "Felly mae’r Cymry yn bobl ac yn genedl yr un pryd: pawb sy’n gwneud Cymru’n gartref, ac sy’n rhannu’r wlad, yr union beth a olygai’r hen air combrogi. Mae rhai yn cario’r enw o linach sy’n mynd yn ôl at Gadwallon a Hywel; daeth rhai ddoe a dysgu Cymraeg mewn dosbarth nos. Bu’r enw erioed yn ddigon llydan i bob un ohonynt." + _c("lt-gpc"),
    "-> wales-today.html | Cymru heddiw",
    "O ryfeloedd y seithfed ganrif hyd at Gyfrifiad 2021, mae un enw wedi cario pobl Cymru drwy bob oes: Cymry, y cyd-wladwyr. Atseiniodd yn Armes Prydein, safodd yng nghyfraith Hywel Dda ac yn nheitl Llywelyn, fe’i hargraffwyd ym Meibl William Morgan, ac fe’i cenir bob tro y bydd tyrfa’n canu Hen Wlad Fy Nhadau. Geiriau Saesneg yw Wales a Welsh; Cymry yw’r hyn y mae pobl Cymru wedi galw eu hunain erioed, ac felly o hyd.",
]

STORY = dict(id="the-cymry", era="today", art="book", mins=12, figs=FIGS,
  people=["cadwallon", "hywel-dda", "llywelyn-ap-gruffudd", "william-morgan", "dewi-sant"],
  places=["offasdyke", "senedd"],
  links=[("story-gomer-to-khumry.html", "From Gomer to the Khumry: where did the Cymry come from?", "O Gomer i’r Khumry: o ble daeth y Cymry?"),
         ("story-celts.html", "Britons, not Celts", "Brythoniaid, nid Celtiaid"),
         ("story-first-britons.html", "Where the first Britons came from", "O ble y daeth y Brythoniaid cyntaf"),
         ("story-when-did-wales-become-a-country.html", "When Did Wales Become a Country?", "Pryd Daeth Cymru’n Wlad?"),
         ("wales-in-10.html", "The history of Wales in 10 minutes", "Hanes Cymru mewn 10 munud"),
         ("symbols.html", "The symbols of Wales", "Symbolau Cymru"),
         ("wales-today.html", "Wales today", "Cymru heddiw"),
         ("welsh-overseas.html", "The Cymry overseas", "Y Cymry ar wasgar"),
         ("story-hen-ogledd.html", "Yr Hen Ogledd", "Yr Hen Ogledd"),
         ("story-language.html", "How the language survived", "Sut y goroesodd yr iaith")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Who are the Cymry? The people of Wales and the Welsh: their name from combrogi, fellow countrymen, the Cymry of the Old North, Cornwall and Brittany, Offa’s Dyke, the law of Hywel Dda, Llywelyn and the Treaty of Montgomery, the language and the 1588 Bible, the red dragon, St David and Hen Wlad Fy Nhadau, the Senedd, Patagonia, and the people of Wales in the Census of 2021.",
  sumCy="Pwy yw’r Cymry? Pobl Cymru: eu henw o combrogi, cyd-wladwyr, Cymry’r Hen Ogledd, Cernyw a Llydaw, Clawdd Offa, cyfraith Hywel Dda, Llywelyn a Chytundeb Trefaldwyn, yr iaith a Beibl 1588, y Ddraig Goch, Dewi Sant a Hen Wlad Fy Nhadau, y Senedd, Patagonia, a phobl Cymru yng Nghyfrifiad 2021.",
  pEn=P_EN, pCy=P_CY)

WIRE = {
    "the-cymry": dict(cy_slug="y-cymry", picture="c:Y Ddraig Goch ar y Fenai - National banner of Wales (Y Ddraig Goch) on the Fenai, Cymru (Wales) 02.jpg",
        related=["gomer-to-khumry", "celts", "first-britons", "when-did-wales-become-a-country"],
        subjects=["britons", "language", "modern"], dwb=["hywel-dda", "william-morgan"],
        refs=[(_B, "J. E. Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I", "Longmans, Green, London, 1911",
               "The name Cymry, the Men of the North, Offa’s Dyke and Hywel Dda, told in full.",
               "Yr enw Cymry, Gwŷr y Gogledd, Clawdd Offa a Hywel Dda, yn llawn.", "https://archive.org/details/historyofwalesfr01lloyuoft"),
              (_B, "Gerald of Wales", "The Description of Wales", "1194; Everyman translation, 1908",
               "Book I, chapter 7: the names Cambria and Wales. Free to read.",
               "Llyfr I, pennod 7: yr enwau Cambria a Wales. I’w ddarllen am ddim.", "https://archive.org/details/itinerarythroug00girauoft"),
              (_W, "Geiriadur Prifysgol Cymru", "Cymro", "University of Wales Dictionary",
               "The word Cymro, Cymry, from Brittonic combrogi.", "Y gair Cymro, Cymry, o’r Frythoneg combrogi.", "https://geiriadur.ac.uk/gpc/gpc.html?Cymro"),
              (_W, "Mary Jones", "Armes Prydein Vawr", "Celtic Literature Collective, online",
               "The poem of about AD 930, in English.", "Cerdd tua 930 OC, yn Saesneg.", "https://www.maryjones.us/ctexts/t06.html"),
              (_W, "National Library of Wales", "The 1588 Welsh Bible", "online",
               "William Morgan’s Bible, the foundation stone of modern Welsh literature.",
               "Beibl William Morgan, carreg sylfaen llenyddiaeth Gymraeg fodern.", "https://www.library.wales/discover/digital-gallery/printed-material/1588-welsh-bible/"),
              (_W, "Senedd Cymru", "History of devolution", "online",
               "From Hywel Dda’s law to the Senedd of 2020.", "O gyfraith Hywel Dda hyd at Senedd 2020.", "https://senedd.wales/how-we-work/history-of-devolution/"),
              (_W, "Office for National Statistics", "Population and household estimates, Wales: Census 2021", "2022",
               "The people of Wales on Census Day 2021.", "Pobl Cymru ar Ddiwrnod y Cyfrifiad 2021.",
               "https://www.ons.gov.uk/peoplepopulationandcommunity/populationandmigration/populationestimates/bulletins/populationandhouseholdestimateswales/census2021"),
              (_W, "Office for National Statistics", "Welsh language, Wales: Census 2021", "2022",
               "How many speak Cymraeg in Wales today.", "Faint sy’n siarad Cymraeg yng Nghymru heddiw.",
               "https://www.ons.gov.uk/peoplepopulationandcommunity/culturalidentity/language/bulletins/welshlanguagewales/census2021"),
              (_W, "Welsh Government", "Ethnic group, national identity, language and religion in Wales (Census 2021)", "29 November 2022",
               "National identity in Wales in 2021.", "Hunaniaeth genedlaethol yng Nghymru yn 2021.",
               "https://www.gov.wales/ethnic-group-national-identity-language-and-religion-wales-census-2021-html")]),
}
