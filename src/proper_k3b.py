"""Sources for the ten-minute Bethlehem (Carmarthenshire) page (Ifan, 23 November 2026). Each was opened before it went in.
Prefix k3b-. Loaded by src/cites.py with the other proper_*.py files."""
CITES = {}


def _c(key, short, t, by, en, cy, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=(en, cy), url=url, lang=lang)


_c("k3b-coflein-chapel", ("Coflein", "Coflein"), "Bethlehem Welsh Independent Chapel, Dyffryn Ceidrych (NPRN 6500)",
   ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein, 2009", "Comisiwn Brenhinol Henebion Cymru, Coflein, 2009"),
   "Bethlehem Welsh Independent chapel, in the community of Llangadog, was built in 1800 and rebuilt in 1834, in 1872 and again in 1911; the present chapel, dated 1911, is in the simple round-headed style of the gable-entry type.",
   "Codwyd capel Annibynwyr Cymraeg Bethlehem, yng nghymuned Llangadog, yn 1800 a’i ailgodi yn 1834, yn 1872 ac eto yn 1911; mae’r capel presennol, a ddyddiwyd 1911, yn yr arddull syml â phen crwn, o’r math â mynedfa yn y talcen.",
   "https://coflein.gov.uk/en/site/6500/")
_c("k3b-countryfile", ("Countryfile, 2020", "Countryfile, 2020"), "Day out: Bethlehem, Carmarthenshire",
   ("Julie Brominicks, Countryfile.com, 10 November 2020", "Julie Brominicks, Countryfile.com, 10 Tachwedd 2020"),
   "The village was first known as Dyffryn Ceidrich and took the name Bethlehem soon after its Independent chapel was given that name in 1800, in the wave of religious enthusiasm that swept nonconformist Wales; Garn Goch is a coarse sandstone hill topped with an Iron Age hillfort; the village borders the national park, in the dairy pastures of the Tywi valley, and the Beacons Way leads on to Trichrug.",
   "Dyffryn Ceidrich oedd enw cyntaf y pentref, a chymerodd yr enw Bethlehem yn fuan wedi i’w gapel Annibynnol gael yr enw hwnnw yn 1800, yn y don o frwdfrydedd crefyddol a ysgubodd dros Gymru anghydffurfiol; bryn o dywodfaen bras yw Garn Goch â bryngaer o Oes yr Haearn ar ei ben; mae’r pentref ar ffin y parc cenedlaethol, ym mhorfeydd llaeth Dyffryn Tywi, ac mae Ffordd y Bannau yn arwain ymlaen i Drichrug.",
   "https://www.countryfile.com/go-outdoors/days-out/bethlehem-carmarthenshire-wales")
_c("k3b-hall", ("Bethlehem Community Hall", "Neuadd Gymuned Bethlehem"), "Yr Hen Ysgol, Bethlehem: the Old School Hall",
   ("Bethlehem Community Association", "Cymdeithas Gymunedol Bethlehem"),
   "The Old School was built in 1864 and closed in 2000; at its peak in the 1880s it had 76 children in two classrooms, and by the end only 6; a community association was formed in 2000, bought the building from the council in 2004 and refurbished it as Yr Hen Ysgol with a Big Lottery grant in 2008–9; the village, once Dyffryn Ceidrich, became known by the name of its chapel.",
   "Codwyd yr Hen Ysgol yn 1864 a’i chau yn 2000; ar ei hanterth yn yr 1880au roedd ganddi 76 o blant mewn dwy ystafell, ac erbyn y diwedd dim ond 6; ffurfiwyd cymdeithas gymunedol yn 2000, prynodd yr adeilad gan y cyngor yn 2004 a’i adnewyddu’n Yr Hen Ysgol â grant y Loteri Fawr yn 2008–9; daeth y pentref, Dyffryn Ceidrich gynt, i’w adnabod wrth enw ei gapel.",
   "https://bethlehemhall.wales/")
_c("k3b-bb-beaconsway", ("Bannau Brycheiniog", "Bannau Brycheiniog"), "Carreg Cennen Castle to Bethlehem (Beacons Way, day 8)",
   ("Bannau Brycheiniog National Park Authority", "Awdurdod Parc Cenedlaethol Bannau Brycheiniog"),
   "A 10-mile stage of the Beacons Way, about 4 hours with some 280 m of ascent, from Carreg Cennen Castle over Garn Goch, ‘an iron age hill fort with magnificent views over the Towy Valley’, whose ruined walls of about 300 BC it passes through, then past Y Gaer Fach and through Bethlehem to Llangadog; the village is known for its Post Office, now a private house, and a part-time Post Office in the former village school is busy before Christmas, when people want their cards to carry the village postmark; the lanes around Bethlehem are very narrow.",
   "Cymal 10 milltir o Ffordd y Bannau, tua 4 awr â rhyw 280 m o ddringo, o Gastell Carreg Cennen dros Garn Goch, bryngaer o Oes yr Haearn â golygfeydd gwych dros Ddyffryn Tywi, y mae’n mynd drwy ei muriau adfeiliedig o tua 300 CC, yna heibio i’r Gaer Fach a thrwy Fethlehem i Langadog; mae’r pentref yn adnabyddus am ei Swyddfa Bost, sydd bellach yn dŷ preifat, ac mae Swyddfa Bost ran-amser yn yr hen ysgol yn brysur cyn y Nadolig, pan fydd pobl am i’w cardiau gario stamp post y pentref; mae’r lonydd o gwmpas Bethlehem yn gul iawn.",
   "https://bannaubrycheiniog.org/walks/carreg-cennen-castle-to-bethlehem-beacons-way-day-8/")
_c("k3b-bb-garngoch", ("Bannau Brycheiniog", "Bannau Brycheiniog"), "Y Garn Goch (heritage hotspots)",
   ("Bannau Brycheiniog National Park Authority", "Awdurdod Parc Cenedlaethol Bannau Brycheiniog"),
   "A major Iron Age settlement near Llandeilo, a busy hilltop place about 2,500 years ago; the ramparts, now a great rubble bank, once stood as stone-faced walls about 10 m high and 5 m thick; Y Gaer Fach, about 1.5 ha, seems unfinished, perhaps left during rebuilding; Y Gaer Fawr, about 11.2 ha, one of the largest hillforts in Wales, has at least six entrances; no one is sure what the forts were for, whether defence, settlement, trade, religion or ritual; the views are superb, the landscape much as Iron Age people would have seen it.",
   "Safle anheddu mawr o Oes yr Haearn ger Llandeilo, lle prysur ar ben bryn tua 2,500 o flynyddoedd yn ôl; roedd y rhagfuriau, sy’n glawdd mawr o rwbel bellach, unwaith yn furiau ag wyneb carreg tua 10 m o uchder a 5 m o drwch; ymddengys fod Y Gaer Fach, tua 1.5 ha, heb ei gorffen, wedi’i gadael efallai yn ystod ailadeiladu; mae gan Y Gaer Fawr, tua 11.2 ha, un o fryngaerau mwyaf Cymru, o leiaf chwe mynedfa; nid oes neb yn siŵr i beth y defnyddid y caerau, ai amddiffyn, anheddu, masnach, crefydd neu ddefod; mae’r golygfeydd yn wych, a’r tirlun yn debyg i’r hyn a welai pobl Oes yr Haearn.",
   "https://beacons-npa.gov.uk/planning/heritage2/heritage-hotspots/garn-goch/")
_c("k3b-imperial-llangadock", ("Imperial Gazetteer, 1870–72", "Imperial Gazetteer, 1870–72"), "Llangadock (Imperial Gazetteer of England and Wales)",
   ("John Marius Wilson, Imperial Gazetteer of England and Wales, 1870–72; A Vision of Britain through Time", "John Marius Wilson, Imperial Gazetteer of England and Wales, 1870–72; A Vision of Britain through Time"),
   "Llangadock, a small town and parish about 5½ miles south-west of Llandovery, an ancient place whose castle was taken in 1204, with a college founded in 1283 by Bishop Bec, and whose church was plundered and turned into a stable by English soldiers under Edward I; it had a weekly market on Thursdays and fairs, three dissenting chapels and a British school, and coal and limestone were worked; the parish covered 15,642 acres with 2,789 people; ‘a Roman camp, in regular parallelogramic form and of remarkable character’ stands on the summit of a detached hill called Carn-Goch, near the ridge of Trichrug, about 3 miles south-west of the town.",
   "Llangadog, tref fach a phlwyf tua 5½ milltir i’r de-orllewin o Lanymddyfri, lle hynafol y cipiwyd ei gastell yn 1204, a sefydlwyd coleg yno yn 1283 gan yr Esgob Bec, ac yr ysbeiliwyd ei eglwys a’i throi’n stabl gan filwyr Seisnig dan Edward I; roedd ganddi farchnad bob dydd Iau a ffeiriau, tri chapel anghydffurfiol ac ysgol Frutanaidd, a gweithid glo a chalchfaen; roedd y plwyf yn 15,642 erw â 2,789 o bobl; saif ‘gwersyll Rhufeinig, ar ffurf paralelogram rheolaidd ac o gymeriad hynod’ ar gopa bryn ar wahân o’r enw Carn-Goch, ger crib Trichrug, tua 3 milltir i’r de-orllewin o’r dref.",
   "https://www.visionofbritain.org.uk/descriptions/734000")
