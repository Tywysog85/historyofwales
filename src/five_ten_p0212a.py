"""Ten-minute top-ups, batch p0212a (2 December 2026): Rhodri Mawr (the learned court of Merfyn, the Black Foreigners
and the annals, Anarawd at the court of Alfred) and Dewi Sant (the bishops of his see in the Viking age, kings at his
shrine, the shrine and the lost relics). Read from J. E. Lloyd's History of Wales vols I and II (1911), the Dictionary
of Welsh Biography, the University of Notre Dame's manuscript studies pages and St Davids Cathedral."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYD2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LT1 = "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I"
_LT2 = "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II"
_LLOYDBY = ("Sir John Edward Lloyd, Longmans, Green and Co., 1911", "Syr John Edward Lloyd, Longmans, Green and Co., 1911")
_SDC = ("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi")

# ---------------------------------------------------------------- Rhodri Mawr
_c("p0212a-nd-cryptogram", ("Theuerkauf, 2019", "Theuerkauf, 2019"),
   "Riddles, Reindeer, and Irish Prostitutes, Part 2 (Manuscript Studies, University of Notre Dame)",
   ("Marie-Luise Theuerkauf, University of Notre Dame Medieval Institute, 29 April 2019",
    "Marie-Luise Theuerkauf, Sefydliad Canoloesol Prifysgol Notre Dame, 29 Ebrill 2019"),
   ("The Bamberg cryptogram is named from a late-tenth-century codex in the Staatsbibliothek Bamberg (f. 109v, the key "
    "on f. 109r); it is a substitution cipher based on the Greek alphabet, and its answer is given in a Latin verse letter "
    "from Suadbar to his master Colgu; it goes back to the Irish scholar Dubthach mac Máel Tuile, whose death is recorded "
    "in 869 and who was skilled in computus and cryptography; Irish scholars arriving at the court of Merfyn Frych, king "
    "of Gwynedd (died 844), were tested with Dubthach’s cipher; Suadbar travelled with three companions and wrote so that "
    "his countrymen would not be embarrassed in front of the king; the solution reads ‘MERMEN. REX. CONCHN. SALUTEM’, "
    "‘Merfyn the king salutes Conchenn’, that is Cyngen, king of Powys and brother of Merfyn’s wife Nest.",
    "Enwir cryptogram Bamberg ar ôl llawysgrif o ddiwedd y ddegfed ganrif yn y Staatsbibliothek yn Bamberg (f. 109v, a’r "
    "allwedd ar f. 109r); seiffr amnewid ar sail yr wyddor Roeg ydyw, a rhoddir yr ateb mewn llythyr mydryddol Lladin gan "
    "Suadbar at ei athro Colgu; mae’n tarddu o’r ysgolhaig Gwyddelig Dubthach mac Máel Tuile, y cofnodir ei farw yn 869, "
    "gŵr hyddysg mewn cyfrif amser a seiffrau; profid ysgolheigion Gwyddelig a gyrhaeddai lys Merfyn Frych, brenin Gwynedd "
    "(bu farw 844), â seiffr Dubthach; teithiai Suadbar gyda thri chydymaith ac ysgrifennodd rhag i’w gydwladwyr gael eu "
    "cywilyddio gerbron y brenin; darllena’r ateb ‘MERMEN. REX. CONCHN. SALUTEM’, ‘Merfyn y brenin yn cyfarch Conchenn’, "
    "sef Cyngen, brenin Powys a brawd Nest, gwraig Merfyn."),
   "https://sites.nd.edu/manuscript-studies/tag/teacher")

_c("p0212a-dwb-merfyn", ("Pierce, 1959", "Pierce, 1959"), "MERFYN FRYCH (died 844), king of Gwynedd",
   ("Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales",
    "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Merfyn was the son of Gwriad, probably a Manx chieftain and a reputed descendant of Llywarch Hen, by Ethyllt, a "
    "princess of Gwynedd; on the death in 825 of Hywel ap Rhodri Molwynog, his mother’s uncle, he became king in Anglesey, "
    "and later, on the death of Hywel ap Caradog, appears to have acquired the kingship of the adjacent mainland cantrefs; "
    "thus were united the inheritances of the last direct descendants in Gwynedd of the line of Cunedda Wledig; he "
    "married Nest, daughter of Cadell ap Brochwel of Powys, and Rhodri Mawr was their son.",
    "Roedd Merfyn yn fab i Wriad, pennaeth o Fanaw yn ôl pob tebyg a disgynnydd honedig i Lywarch Hen, ac i Ethyllt, "
    "tywysoges o Wynedd; ar farwolaeth Hywel ap Rhodri Molwynog, ewythr ei fam, yn 825, daeth yn frenin ym Môn, ac yn "
    "ddiweddarach, ar farwolaeth Hywel ap Caradog, ymddengys iddo gael brenhiniaeth y cantrefi cyfagos ar y tir mawr; felly "
    "yr unwyd etifeddiaethau disgynyddion uniongyrchol olaf llinach Cunedda Wledig yng Ngwynedd; priododd Nest, merch "
    "Cadell ap Brochwel o Bowys, a Rhodri Mawr oedd eu mab."),
   "https://biography.wales/article/s-MERF-FRY-0844")

_c("p0212a-lloyd-hb", ("Lloyd, 1911", "Lloyd, 1911"), _LT1 + ", chapter VII, note 145, pp. 224–225", _LLOYDBY,
   ("The reference in the Historia Brittonum (c. 16) to ‘annum quartum Mermini regis’, the fourth year of King Merfyn, "
    "is not in the Chartres manuscript or the Irish version and so belongs to a later edition of the text; the year is "
    "no doubt that given in many manuscripts as 831, which may easily be an error for 829, the precise year required if "
    "Merfyn succeeded in 825 on the death of Hywel ap Rhodri, the last male representative of the line of Cunedda.",
    "Nid yw’r cyfeiriad yn yr Historia Brittonum (pen. 16) at ‘annum quartum Mermini regis’, pedwaredd flwyddyn y Brenin "
    "Merfyn, yn llawysgrif Chartres nac yn y fersiwn Gwyddeleg, ac felly perthyn i olygiad diweddarach o’r testun; heb os "
    "yr un flwyddyn yw hi ag a roddir mewn llawer llawysgrif fel 831, a allai’n hawdd fod yn wall am 829, yr union "
    "flwyddyn sydd ei hangen os olynodd Merfyn yn 825 ar farwolaeth Hywel ap Rhodri, cynrychiolydd gwrywaidd olaf llinach "
    "Cunedda."),
   _LLOYD1)

_c("p0212a-lloyd-death", ("Lloyd, 1911", "Lloyd, 1911"), _LT1 + ", chapter X, pp. 325–326 and notes 17, 22–25", _LLOYDBY,
   ("Anglesey was ravaged in 853 (or 854) by the Dubhgaill or ‘black’ Danes, who had newly appeared in Irish waters and "
    "attacked the earlier settlers of Norse origin; in 856 Rhodri avenged himself by killing their leader Horm, yet he "
    "is still found fighting the ‘black gentiles’ at the close of his life; the Harleian chronicle (Harl. MS. 3859) has "
    "‘Gueith diu sul in mon’; from about 850 that chronicle is one year behind the true reckoning, so that the death of "
    "Cyngen in Rome is set under 854; its entry for Rhodri’s death reads ‘Rotri et filius eius guriat a saxonibus "
    "iugulatur’, though other copies and the Brut call Gwriad his brother; the Annals of Ulster also say Rhodri was slain "
    "by the English; the manner of his death is unknown, but the loss was fiercely resented.",
    "Anrheithiwyd Môn yn 853 (neu 854) gan y Dubhgaill neu’r Daniaid ‘duon’, a oedd newydd ymddangos ym moroedd Iwerddon "
    "ac yn ymosod ar y gwladychwyr Llychlynnaidd cynharach; yn 856 dialodd Rhodri drwy ladd eu harweinydd Horm, ond fe’i "
    "ceir yn dal i ymladd y ‘cenhedloedd duon’ ar ddiwedd ei oes; mae gan gronicl Harley (Harl. MS. 3859) ‘Gueith diu sul "
    "in mon’; o tua 850 mae’r cronicl hwnnw flwyddyn ar ei hôl hi, fel y rhoddir marwolaeth Cyngen yn Rhufain dan 854; "
    "darllena’i gofnod am farw Rhodri ‘Rotri et filius eius guriat a saxonibus iugulatur’, er bod copïau eraill a’r Brut "
    "yn galw Gwriad yn frawd iddo; dywed Annales Ulster hefyd i Rodri gael ei ladd gan y Saeson; ni wyddys sut y bu farw, "
    "ond digiwyd yn ffyrnig at y golled."),
   _LLOYD1)

_c("p0212a-lloyd-anarawd", ("Lloyd, 1911", "Lloyd, 1911"), _LT1 + ", chapter X, pp. 328–329", _LLOYDBY,
   ("A raid upon Eryri led by Æthelred of Mercia in 881 was stopped by Anarawd at the mouth of the Conwy, and the victory "
    "of Cymryd, the day of divine vengeance for Rhodri, was won with great slaughter of the foe; to guard against Mercia "
    "Anarawd allied himself with the Danish king of York, whose realm reached to the Mersey; the Danes proved indifferent "
    "allies, and Anarawd made his peace with Alfred, paying him a ceremonious visit at his court, ‘the first of the kind "
    "on record paid by a Welsh to an English king’; he was received as befitted his rank and treated with marked "
    "generosity, and Gwynedd under Anarawd was recognised as standing in the same relation to Wessex as Mercia under "
    "Æthelred; Wynne gives a detailed narrative of the Conwy battle, possibly from the records of the see of Bangor.",
    "Ataliwyd cyrch ar Eryri dan arweiniad Æthelred o Fersia yn 881 gan Anarawd wrth aber Conwy, ac enillwyd buddugoliaeth "
    "Cymryd, dydd dial Duw am Rodri, gyda lladdfa fawr ar y gelyn; i’w ddiogelu ei hun rhag Mersia gwnaeth Anarawd "
    "gynghrair â brenin Danaidd Efrog, y cyrhaeddai ei deyrnas hyd afon Merswy; cynghreiriaid llugoer fu’r Daniaid, a "
    "gwnaeth Anarawd heddwch ag Alfred, gan dalu ymweliad ffurfiol â’i lys, y cyntaf o’i fath a gofnodwyd gan frenin o "
    "Gymro at frenin Seisnig; fe’i derbyniwyd fel y gweddai i’w safle a’i drin yn hael iawn, a chydnabuwyd Gwynedd dan "
    "Anarawd yn yr un berthynas â Wessex ag yr oedd Mersia dan Æthelred; mae Wynne yn rhoi hanes manwl o frwydr Conwy, "
    "o gofnodion esgobaeth Bangor efallai."),
   _LLOYD1)

ADD["person:rhodri-mawr"] = dict(
    en=[
        "## A Court of Learning in Gwynedd",
        "The kingdom Rhodri inherited in AD 844 had been put together by his father piece by piece. According to the "
        "Dictionary of Welsh Biography, Merfyn Frych first became king in Anglesey when Hywel ap Rhodri Molwynog, his "
        "mother’s uncle, died in AD 825, and only later, on the death of Hywel ap Caradog, did he gain the cantrefs of the "
        "mainland beside it. In this way the inheritances of the last descendants of Cunedda in Gwynedd were joined "
        "together, and it was that united Gwynedd, island and mainland together, which passed to Rhodri. [[cite:p0212a-dwb-merfyn]]",
        "It was also a court where books were written and read. One edition of the Historia Brittonum, the History of the "
        "Britons, dates itself by ‘the fourth year of King Merfyn’, and Lloyd worked out that this must mean about AD 829, "
        "just four years after Merfyn came to the throne. [[cite:p0212a-lloyd-hb]] The young Rhodri grew up in a household "
        "where the story of the Britons was being gathered and copied.",
        "A small and delightful piece of evidence shows how far that court’s name had spread. In a manuscript now at "
        "Bamberg in Bavaria there is a puzzle known as the Bamberg cryptogram, a line of Latin hidden in a cipher built on "
        "the Greek alphabet. It goes back to an Irish scholar named Dubthach, a master of the reckoning of time and of "
        "secret writing, and Irish scholars who came to Merfyn’s court were given his cipher to solve, as a test of their "
        "learning. One of them, Suadbar, who travelled with three companions, wrote home to his teacher Colgu with the key, "
        "so that other Irishmen would not be embarrassed when they could not read it in front of the king. When it is "
        "solved, the line reads ‘Mermen rex Conchn salutem’: Merfyn the king greets Cyngen, the king of Powys and the "
        "brother of Rhodri’s mother Nest. [[cite:p0212a-nd-cryptogram]]",
        "So the cipher speaks of the two kingdoms that would one day be Rhodri’s, and of the friendship between them. The "
        "scholars of Ireland knew the way to Aberffraw, and Rhodri’s court kept that link alive: when he himself had to "
        "seek refuge across the sea in AD 877, it was to Ireland that he went.",
        "## The Black Foreigners and the Count of the Years",
        "The Vikings Rhodri fought were not all of one kind. Lloyd explains that the raiders who ravaged Anglesey in AD 853 "
        "or 854 were the Dubhgaill, the ‘black’ foreigners, newcomers to the Irish Sea who were attacking even the earlier "
        "Norse settlers there. It was their leader Horm whom Rhodri killed in AD 856, and it was the same ‘black gentiles’ "
        "who still troubled Môn at the close of his life, when the Sunday battle was fought on the island. [[cite:p0212a-lloyd-death]]",
        "Reading the dates of Rhodri’s life needs a little care, and Lloyd showed why. From about AD 850 the oldest Welsh "
        "chronicle, kept in Harleian MS 3859, runs one year behind the true count, so that the death of King Cyngen in "
        "Rome, which it sets under AD 854, really belongs to AD 855, the year in which Powys came to Rhodri. The same "
        "chronicle gives Rhodri’s own end in a single Latin line: ‘Rotri et filius eius Guriat a Saxonibus iugulatur’, "
        "Rhodri and his son Gwriad were slain by the Saxons. Some later copies, and the Brut, call Gwriad his brother "
        "instead, and the Annals of Ulster agree that Rhodri died at the hands of the English. How he fell no one recorded, "
        "but Lloyd judged from what followed that the loss was fiercely felt across his lands. [[cite:p0212a-lloyd-death]]",
        "## Anarawd at the Court of Alfred",
        "What followed was the work of Rhodri’s eldest son. In AD 881 Æthelred of Mercia led a raid towards Eryri, and "
        "Anarawd stopped it at the mouth of the Conwy. Lloyd calls it the victory of Cymryd, the day of divine vengeance "
        "for Rhodri, won with great slaughter of the enemy, and he notes that a fuller account of the battle, perhaps drawn "
        "from the records of the church of Bangor, was still known in later centuries. [[cite:p0212a-lloyd-anarawd]]",
        "To keep Mercia at bay, Anarawd first made an alliance with the Danish king of York, whose kingdom reached as far "
        "as the Mersey. But the Danes proved half-hearted friends, and Anarawd, like the kings of the south before him, "
        "turned to Alfred of Wessex. He went in person to Alfred’s court, the first visit of its kind on record by a Welsh "
        "king to an English one, and Alfred received him as befitted his rank and treated him with great generosity. Gwynedd "
        "under Anarawd stood beside Wessex as Mercia did, and the kingdom Rhodri had built was kept safe for his sons in a "
        "Britain that the Vikings had turned upside down. [[cite:p0212a-lloyd-anarawd]]",
    ],
    cy=[
        "## Llys Dysg yng Ngwynedd",
        "Roedd y deyrnas a etifeddodd Rhodri yn 844 OC wedi ei chasglu ynghyd gan ei dad fesul darn. Yn ôl y Bywgraffiadur "
        "Cymreig, daeth Merfyn Frych yn frenin ym Môn gyntaf pan fu farw Hywel ap Rhodri Molwynog, ewythr ei fam, yn 825 OC, "
        "a dim ond yn ddiweddarach, ar farwolaeth Hywel ap Caradog, y cafodd gantrefi’r tir mawr gerllaw. Felly yr unwyd "
        "etifeddiaethau disgynyddion olaf Cunedda yng Ngwynedd, a’r Wynedd unedig honno, yr ynys a’r tir mawr ynghyd, a "
        "ddaeth i Rodri. [[cite:p0212a-dwb-merfyn]]",
        "Roedd hefyd yn llys lle’r ysgrifennid ac y darllenid llyfrau. Mae un golygiad o’r Historia Brittonum, Hanes y "
        "Brytaniaid, yn ei ddyddio’i hun wrth ‘bedwaredd flwyddyn y Brenin Merfyn’, a chyfrifodd Lloyd fod hyn yn golygu tua "
        "829 OC, bedair blynedd yn unig wedi i Ferfyn ddod i’r orsedd. [[cite:p0212a-lloyd-hb]] Fe dyfodd y Rhodri ifanc mewn "
        "aelwyd lle’r oedd hanes y Brytaniaid yn cael ei gasglu a’i gopïo.",
        "Mae darn bach hyfryd o dystiolaeth yn dangos pa mor bell yr oedd enw’r llys hwnnw wedi lledu. Mewn llawysgrif sydd "
        "bellach yn Bamberg ym Mafaria mae pos a elwir yn gryptogram Bamberg, llinell o Ladin wedi ei chuddio mewn seiffr ar "
        "sail yr wyddor Roeg. Mae’n tarddu o ysgolhaig Gwyddelig o’r enw Dubthach, meistr ar gyfrif amser ac ar ysgrifen "
        "gudd, a rhoddid ei seiffr i ysgolheigion Gwyddelig a ddeuai i lys Merfyn i’w ddatrys, yn brawf ar eu dysg. "
        "Ysgrifennodd un ohonynt, Suadbar, a deithiai gyda thri chydymaith, adref at ei athro Colgu gyda’r allwedd, rhag i "
        "Wyddelod eraill gael eu cywilyddio pan na allent ei ddarllen gerbron y brenin. O’i ddatrys, darllena’r llinell "
        "‘Mermen rex Conchn salutem’: Merfyn y brenin yn cyfarch Cyngen, brenin Powys a brawd Nest, mam Rhodri. [[cite:p0212a-nd-cryptogram]]",
        "Felly mae’r seiffr yn sôn am y ddwy deyrnas a fyddai un dydd yn eiddo i Rodri, ac am y cyfeillgarwch rhyngddynt. "
        "Roedd ysgolheigion Iwerddon yn gwybod y ffordd i Aberffraw, a chadwodd llys Rhodri’r cysylltiad hwnnw’n fyw: pan fu "
        "raid iddo yntau geisio lloches dros y môr yn 877 OC, i Iwerddon yr aeth.",
        "## Y Llychlynwyr Duon a Chyfrif y Blynyddoedd",
        "Nid o’r un math oedd yr holl Lychlynwyr a ymladdodd Rhodri. Esbonia Lloyd mai’r Dubhgaill, yr estroniaid ‘duon’, "
        "oedd yr ysbeilwyr a anrheithiodd Fôn yn 853 neu 854 OC, newydd-ddyfodiaid i Fôr Iwerddon a oedd yn ymosod hyd yn "
        "oed ar y gwladychwyr Llychlynnaidd cynharach yno. Eu harweinydd hwy, Horm, a laddodd Rhodri yn 856 OC, a’r un "
        "‘cenhedloedd duon’ a oedd yn dal i flino Môn ar ddiwedd ei oes, pan ymladdwyd brwydr y Sul ar yr ynys. [[cite:p0212a-lloyd-death]]",
        "Mae angen ychydig o ofal wrth ddarllen dyddiadau bywyd Rhodri, a dangosodd Lloyd pam. O tua 850 OC mae’r cronicl "
        "Cymreig hynaf, a gedwir yn llawysgrif Harley 3859, flwyddyn ar ei hôl hi, fel bod marwolaeth y Brenin Cyngen yn "
        "Rhufain, a roddir ganddo dan 854 OC, yn perthyn mewn gwirionedd i 855 OC, y flwyddyn y daeth Powys i Rodri. Mae’r un "
        "cronicl yn rhoi diwedd Rhodri ei hun mewn un llinell Ladin: ‘Rotri et filius eius Guriat a Saxonibus iugulatur’, "
        "lladdwyd Rhodri a’i fab Gwriad gan y Saeson. Mae rhai copïau diweddarach, a’r Brut, yn galw Gwriad yn frawd iddo yn "
        "hytrach, ac mae Annales Ulster yn cytuno i Rodri farw dan law’r Saeson. Ni chofnododd neb sut y syrthiodd, ond "
        "barnodd Lloyd oddi wrth yr hyn a ddilynodd fod y golled wedi ei theimlo’n ffyrnig drwy ei diroedd. [[cite:p0212a-lloyd-death]]",
        "## Anarawd yn Llys Alfred",
        "Gwaith mab hynaf Rhodri oedd yr hyn a ddilynodd. Yn 881 OC arweiniodd Æthelred o Fersia gyrch tua Eryri, ac "
        "ataliodd Anarawd ef wrth aber Conwy. Geilw Lloyd hi’n fuddugoliaeth Cymryd, dydd dial Duw am Rodri, a enillwyd "
        "gyda lladdfa fawr ar y gelyn, a noda fod hanes llawnach o’r frwydr, wedi ei dynnu efallai o gofnodion eglwys "
        "Bangor, yn dal yn hysbys mewn canrifoedd diweddarach. [[cite:p0212a-lloyd-anarawd]]",
        "I gadw Mersia draw, gwnaeth Anarawd yn gyntaf gynghrair â brenin Danaidd Efrog, y cyrhaeddai ei deyrnas hyd afon "
        "Merswy. Ond cyfeillion llugoer fu’r Daniaid, a throes Anarawd, fel brenhinoedd y de o’i flaen, at Alfred o Wessex. "
        "Aeth yn bersonol i lys Alfred, yr ymweliad cyntaf o’i fath a gofnodwyd gan frenin o Gymro at frenin Seisnig, a "
        "derbyniodd Alfred ef fel y gweddai i’w safle a’i drin yn hael iawn. Safai Gwynedd dan Anarawd ochr yn ochr â Wessex "
        "fel y gwnâi Mersia, a chadwyd y deyrnas a adeiladodd Rhodri yn ddiogel i’w feibion mewn Prydain a droswyd wyneb "
        "i waered gan y Llychlynwyr. [[cite:p0212a-lloyd-anarawd]]",
    ],
)

# ---------------------------------------------------------------- Dewi Sant
_c("p0212a-lloyd-morgeneu", ("Lloyd, 1911", "Lloyd, 1911"), _LT1 + ", chapter X, pp. 351–353, and chapter XI, p. 354", _LLOYDBY,
   ("The raiders of the tenth century were chiefly drawn by the plunder of the monasteries; Mynyw (St David’s) was "
    "raided in 982, 988 and 999, and in 988 a whole series of sanctuaries, including Llanbadarn Fawr, Llandudoch, "
    "Llanilltud and Llancarfan; much of the plunder took the form of captives for the slave trade; in 999 St David’s was "
    "pillaged and its Bishop Morgeneu slain; he had been the first of all the long line of successors of Dewi to break "
    "the custom of the see and eat meat, and on the night of his death a bishop in Ireland was said to have met his "
    "ghost, crying ‘I ate flesh and am become carrion’; the chronicle in Harleian MS. 3859 is based upon the annals kept "
    "throughout this period at St David’s.",
    "Denid ysbeilwyr y ddegfed ganrif yn bennaf gan ysbail y mynachlogydd; ymosodwyd ar Fynyw (Tyddewi) yn 982, 988 a "
    "999, ac yn 988 ar gyfres gyfan o noddfeydd, gan gynnwys Llanbadarn Fawr, Llandudoch, Llanilltud a Llancarfan; caethion "
    "ar gyfer y fasnach gaethweision oedd llawer o’r ysbail; yn 999 ysbeiliwyd Tyddewi a lladdwyd ei hesgob Morgeneu; ef "
    "oedd y cyntaf o holl olynwyr hir Dewi i dorri arfer yr esgobaeth a bwyta cig, a dywedid i esgob yn Iwerddon, ar noson "
    "ei farw, gyfarfod â’i ysbryd yn llefain ‘Bwyteais gig ac euthum yn ysglyfaeth’; seiliwyd y cronicl yn llawysgrif "
    "Harley 3859 ar yr anodiadau a gedwid drwy’r cyfnod hwn yn Nhyddewi."),
   _LLOYD1)

_c("p0212a-lloyd-william", ("Lloyd, 1911", "Lloyd, 1911"), _LT2 + ", chapter XI, pp. 393–394", _LLOYDBY,
   ("In 1081, the year of Mynydd Carn, William the Conqueror paid his one visit to Wales, which he penetrated as far as "
    "St David’s; according to the monks of St David’s the journey was a pilgrimage, ‘causa orationis’, made out of "
    "respect for the memory of their saint; according to the English chronicle it was made at the head of an armed force "
    "and resulted in the freeing of many hundred men; he did not omit to pay reverence to the shrine of the great Dewi, "
    "and most likely met there the new ruler of Deheubarth, Rhys ap Tewdwr, and made a peace that lasted for William’s "
    "lifetime.",
    "Yn 1081, blwyddyn Mynydd Carn, talodd Gwilym Goncwerwr ei unig ymweliad â Chymru, gan dreiddio hyd Dyddewi; yn ôl "
    "mynaich Tyddewi pererindod oedd y daith, ‘causa orationis’, o barch i goffadwriaeth eu sant; yn ôl y cronicl Saesneg "
    "fe’i gwnaed ar ben llu arfog a rhyddhawyd cannoedd o wŷr; ni esgeulusodd dalu gwrogaeth i greirfa’r Dewi mawr, ac yn ôl "
    "pob tebyg cyfarfu yno â rheolwr newydd Deheubarth, Rhys ap Tewdwr, a gwneud heddwch a barhaodd drwy oes Gwilym."),
   _LLOYD2)

_c("p0212a-lloyd-henry", ("Lloyd, 1911", "Lloyd, 1911"), _LT2 + ", chapter XV, pp. 541–542 and notes 24–25", _LLOYDBY,
   ("In 1171, waiting at Pembroke for a wind to Ireland, Henry II paid on Michaelmas Day a state visit to the shrine of "
    "St David, somewhat to the embarrassment of Bishop David fitz Gerald, whose resources were not quite equal to the "
    "occasion; the king made a suitable offering at the cathedral altar, limited the bishop’s guests to 300 men, and "
    "returned to Pembroke the same night; the day was wet and many, for lack of room at the tables, dined standing; the "
    "men of Dyfed of all races were flattered at the honour shown to their patron saint, whom Normans and Flemings called "
    "to their aid in their Irish warfare as ‘Sein Daui’ (the Song of Dermot); at Pembroke Henry confirmed the rights of "
    "St David’s.",
    "Yn 1171, wrth aros ym Mhenfro am wynt i Iwerddon, talodd Harri II ar ddydd Gŵyl Fihangel ymweliad gwladol â chreirfa "
    "Dewi, braidd er embaras i’r Esgob Dafydd fitz Gerald, nad oedd ei adnoddau’n ddigon at yr achlysur; gwnaeth y brenin "
    "offrwm teilwng ar allor yr eglwys gadeiriol, cyfyngodd westeion yr esgob i 300 o wŷr, a dychwelodd i Benfro’r un "
    "noson; roedd y dydd yn wlyb a bu raid i lawer, o ddiffyg lle wrth y byrddau, giniawa ar eu traed; roedd gwŷr Dyfed o "
    "bob hil yn falch o’r parch a ddangoswyd i’w nawddsant, y galwai Normaniaid a Fflemingiaid arno i’w cynorthwyo yn eu "
    "rhyfela yn Iwerddon fel ‘Sein Daui’ (Cân Dermot); ym Mhenfro cadarnhaodd Harri hawliau Tyddewi."),
   _LLOYD2)

_c("p0212a-sdc-cult", ("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"), "The Medieval Cult of St David", _SDC,
   ("St David was buried in his monastery, exactly where is not known; his body and belongings were kept as relics in a "
    "reliquary, and 400 years later Rhys ap Tewdwr and Gruffudd ap Cynan swore an oath of loyalty upon them before the "
    "battle of Mynydd Carn, not far from St Davids; a new shrine was built in 1275 by Bishop Richard de Carew after the "
    "early shrine was lost in the Viking raid of 1089, painted with St David, St Patrick and a third saint; it first held "
    "a body believed to be St David’s; at the Reformation Bishop Barlow described seizing ‘two heads of silver plate "
    "enclosing two rotten skulls, two arm bones and a worm-eaten book covered with silver plate’; bones found behind the "
    "high altar were radiocarbon dated in the 1990s to the twelfth and fourteenth centuries, so cannot be St David’s, "
    "though some could be St Caradog’s (died 1124); there were chapels of St Justinian, St Non and St Patrick within two "
    "miles; Henry II visited in 1171, and Edward I and Queen Eleanor of Castile in 1284.",
    "Claddwyd Dewi yn ei fynachlog, ond ni wyddys yn union ble; cadwyd ei gorff a’i eiddo’n greiriau mewn creirfa, a 400 "
    "mlynedd yn ddiweddarach tyngodd Rhys ap Tewdwr a Gruffudd ap Cynan lw o deyrngarwch arnynt cyn brwydr Mynydd Carn, "
    "heb fod ymhell o Dyddewi; codwyd creirfa newydd yn 1275 gan yr Esgob Richard de Carew wedi colli’r greirfa gynnar yng "
    "nghyrch y Llychlynwyr yn 1089, wedi ei phaentio â Dewi, Padrig a thrydydd sant; ar y dechrau daliai gorff y credid "
    "mai eiddo Dewi ydoedd; adeg y Diwygiad disgrifiodd yr Esgob Barlow gipio ‘dau ben o blât arian yn amgáu dau benglog "
    "pwdr, dau asgwrn braich a llyfr pryfedog dan orchudd o blât arian’; dyddiwyd esgyrn a gafwyd y tu ôl i’r brif allor "
    "drwy radiocarbon yn y 1990au i’r ddeuddegfed a’r bedwaredd ganrif ar ddeg, felly ni allant fod yn eiddo Dewi, er y "
    "gallai rhai fod yn eiddo Caradog Sant (bu farw 1124); roedd capeli Stinan, Non a Phadrig o fewn dwy filltir; ymwelodd "
    "Harri II yn 1171, ac Edward I a’r Frenhines Eleanor o Gastîl yn 1284."),
   "https://www.stdavidscathedral.org.uk/node/123")

_c("p0212a-sdc-shrine", ("St Davids Cathedral", "Eglwys Gadeiriol Tyddewi"), "St David’s Shrine", _SDC,
   ("The medieval shrine stood in the presbytery close to the High Altar; its destruction at the Reformation caused a "
    "steep decline in pilgrimage, though pilgrims continued to come; the restored shrine was unveiled and re-dedicated "
    "by Bishop Wyn Evans at a Choral Eucharist on St David’s Day 2012; Sarah Crisp painted and gilded five icons in egg "
    "tempera on lime-wood panels for its niches, St Patrick, St David and St Andrew at the front, St Non and St "
    "Justinian at the rear; a painted oak canopy, decorated with gold stars, copies an original thirteenth-century "
    "construction, with a scallop shell, the pilgrim’s shell, at its centre.",
    "Safai’r greirfa ganoloesol yn y presbyteri yn ymyl y Brif Allor; achosodd ei dinistrio adeg y Diwygiad ddirywiad "
    "serth mewn pererindota, er i bererinion barhau i ddod; dadorchuddiwyd ac ailgysegrwyd y greirfa a adferwyd gan yr "
    "Esgob Wyn Evans mewn Cymun Corawl ar Ddydd Gŵyl Dewi 2012; paentiodd ac euroddodd Sarah Crisp bum eicon mewn tempera "
    "wy ar baneli pisgwydd i’w chilfachau, Padrig, Dewi ac Andreas ar y blaen, Non a Stinan yn y cefn; mae canopi derw "
    "wedi ei baentio, ag addurn o sêr aur, yn efelychu gwaith gwreiddiol o’r drydedd ganrif ar ddeg, gyda chragen "
    "fylchog, cragen y pererin, yn ei ganol."),
   "https://stdavidscathedral.org.uk/st-davids-shrine")

ADD["person:dewi-sant"] = dict(
    en=[
        "## The Bishops of Dewi’s Chair",
        "Dewi’s church did not end with Dewi. For five hundred years after his death a line of bishops sat in his chair at "
        "Mynyw, and the community there kept the memory of the Britons as well as of their saint. Lloyd showed that the "
        "oldest Welsh chronicle that survives, the one copied into Harleian MS 3859 in the reign of Owain ap Hywel Dda, is "
        "built on the annals that were kept year by year at St Davids. Much of what is known of early Wales, the death of "
        "Rhodri Mawr and the battles of the kings among it, was first written down in the valley of the Alun. [[cite:p0212a-lloyd-morgeneu]]",
        "!! holy-st-davids-bishops",
        "The men of that house lived by Dewi’s rule long after his death, and nothing shows it more clearly than the story "
        "of Bishop Morgeneu. In the tenth century the Viking fleets came back to the coasts of Wales, and they came above "
        "all for the wealth of the great churches. Mynyw was plundered in AD 982, in AD 988, when Llanbadarn Fawr, "
        "Llandudoch, Llanilltud and Llancarfan were struck in the same year, and again in AD 999, when Bishop Morgeneu was "
        "killed. The day was long remembered for a strange reason. Morgeneu, the story ran, had been the first of all the "
        "long line of Dewi’s successors to break the custom of the see and eat meat, and on the night he died a bishop in "
        "Ireland was said to have met his ghost, showing its wounds and crying: ‘I ate flesh, and I have become carrion.’ "
        "[[cite:p0212a-lloyd-morgeneu]] Four centuries after Dewi the Water-Drinker, his people still held that his plain "
        "table was the rule of his house.",
        "## Kings at the Shrine",
        "By then Dewi’s relics had become the most sacred things in the south-west of Wales. St Davids Cathedral records "
        "that he was buried in his monastery, though no one now knows exactly where, and that his body and belongings were "
        "kept in a reliquary. In 1081 two Welsh princes, Rhys ap Tewdwr of Deheubarth and Gruffudd ap Cynan of Gwynedd, "
        "swore an oath of loyalty to one another upon those relics before they marched out to fight at Mynydd Carn, not far "
        "from St Davids. Their victory there made both of them secure in their kingdoms for the rest of their lives. [[cite:p0212a-sdc-cult]]",
        "In the same year a very different visitor came. William the Conqueror made his only journey into Wales and rode "
        "all the way to St Davids. The monks of Mynyw wrote that he came ‘causa orationis’, to pray, out of reverence for "
        "their saint; the English chronicle remembered that he came with an army. Lloyd thought both were true. William did "
        "not fail to honour the shrine of the great Dewi, and it was most likely there that he met Rhys ap Tewdwr and made "
        "a peace with him that held for the rest of his reign. [[cite:p0212a-lloyd-william]]",
        "Ninety years later Henry II came the same way. In 1171, waiting at Pembroke for a wind to carry his fleet to "
        "Ireland, he rode out on Michaelmas Day to the shrine of St David. Lloyd tells the scene with some warmth. Bishop "
        "David fitz Gerald, Gerald of Wales’s uncle, was hard pressed to feed so great a company, but the king was gracious: "
        "he made his offering at the altar, limited the bishop’s guests to three hundred men, and rode back to Pembroke the "
        "same night. The day was wet, and for lack of room at the tables many dined standing. The men of Dyfed were proud "
        "to see their saint honoured, and Lloyd notes that even the Normans and Flemings who sailed for Ireland called on "
        "‘Sein Daui’ in battle as if he were their own. [[cite:p0212a-lloyd-henry]] In 1284 King Edward I and Queen "
        "Eleanor of Castile came on pilgrimage too, and by then St Davids was a place of pilgrimage known across Europe. [[cite:p0212a-sdc-cult]]",
        "## The Shrine and the Lost Relics",
        "The relics themselves had a troubled history. The early shrine was lost when the Vikings raided St Davids in "
        "1089, and in 1275 Bishop Richard de Carew built a new shrine on the north side of the presbytery, painted with "
        "figures of Dewi, of Patrick and of a third saint. It first held a body believed to be Dewi’s own. At the "
        "Reformation the shrine was stripped, and Bishop William Barlow described what he had taken from it: ‘two heads of "
        "silver plate enclosing two rotten skulls, two arm bones and a worm-eaten book covered with silver plate’. After that "
        "the relics disappear from the record. [[cite:p0212a-sdc-cult]]",
        "In the nineteenth century bones were found hidden behind the high altar, and for a long time many hoped they might "
        "be Dewi’s. In the 1990s Wyn Evans, later bishop of St Davids, had them radiocarbon dated, and they proved to belong "
        "to the twelfth and fourteenth centuries. They cannot be the saint’s, but some of them may be the bones of Caradog, "
        "the holy hermit of Dyfed who died in 1124 and was buried in the cathedral, as he had wished. [[cite:p0212a-sdc-cult]]",
        "The shrine itself has come back to life. On St David’s Day 2012 the restored shrine was dedicated again by Bishop "
        "Wyn Evans. Five new icons, painted and gilded by Sarah Crisp in egg tempera on panels of lime wood, now fill its "
        "niches: Patrick, Dewi and Andrew at the front, and at the back Non, Dewi’s mother, and Justinian, who lived at the "
        "same time as Dewi. Above them a painted oak canopy, scattered with gold stars, copies the thirteenth-century one, "
        "with a scallop shell, the sign of the pilgrim, at its heart. [[cite:p0212a-sdc-shrine]] Fifteen hundred years "
        "after the monk of Glyn Rhosyn told his people to do the little things, pilgrims still walk the road west to stand "
        "before his shrine.",
    ],
    cy=[
        "## Esgobion Cadair Dewi",
        "Ni ddaeth eglwys Dewi i ben gyda Dewi. Am bum can mlynedd wedi ei farw eisteddai llinach o esgobion yn ei gadair ym "
        "Mynyw, a chadwai’r gymuned yno gof y Brytaniaid yn ogystal â chof eu sant. Dangosodd Lloyd fod y cronicl Cymreig "
        "hynaf sydd ar glawr, yr un a gopïwyd i lawysgrif Harley 3859 yn nheyrnasiad Owain ap Hywel Dda, wedi ei seilio ar yr "
        "anodiadau a gedwid flwyddyn wrth flwyddyn yn Nhyddewi. Ysgrifennwyd llawer o’r hyn a wyddys am Gymru gynnar, gan "
        "gynnwys marw Rhodri Mawr a brwydrau’r brenhinoedd, am y tro cyntaf yn nyffryn Alun. [[cite:p0212a-lloyd-morgeneu]]",
        "!! holy-st-davids-bishops",
        "Roedd gwŷr y tŷ hwnnw’n byw yn ôl rheol Dewi ymhell wedi ei farw, ac nid oes dim yn dangos hynny’n gliriach na stori’r "
        "Esgob Morgeneu. Yn y ddegfed ganrif daeth llongau’r Llychlynwyr yn ôl i lannau Cymru, a deuent yn anad dim am "
        "gyfoeth yr eglwysi mawr. Ysbeiliwyd Mynyw yn 982 OC, yn 988 OC, pan drawyd Llanbadarn Fawr, Llandudoch, Llanilltud a "
        "Llancarfan yn yr un flwyddyn, ac eto yn 999 OC, pan laddwyd yr Esgob Morgeneu. Cofiwyd y dydd yn hir am reswm rhyfedd. "
        "Morgeneu, meddai’r stori, oedd y cyntaf o holl olynwyr hir Dewi i dorri arfer yr esgobaeth a bwyta cig, ac ar y noson "
        "y bu farw dywedid i esgob yn Iwerddon gyfarfod â’i ysbryd, yn dangos ei glwyfau ac yn llefain: ‘Bwyteais gig, ac "
        "euthum yn ysglyfaeth.’ [[cite:p0212a-lloyd-morgeneu]] Bedair canrif wedi Dewi Ddyfrwr, credai ei bobl o hyd mai ei "
        "fwrdd syml ef oedd rheol ei dŷ.",
        "## Brenhinoedd wrth y Greirfa",
        "Erbyn hynny creiriau Dewi oedd y pethau mwyaf cysegredig yn ne-orllewin Cymru. Mae Eglwys Gadeiriol Tyddewi yn "
        "cofnodi iddo gael ei gladdu yn ei fynachlog, er na ŵyr neb bellach ble yn union, ac i’w gorff a’i eiddo gael eu "
        "cadw mewn creirfa. Yn 1081 tyngodd dau dywysog o Gymro, Rhys ap Tewdwr o Ddeheubarth a Gruffudd ap Cynan o Wynedd, "
        "lw o deyrngarwch i’w gilydd ar y creiriau hynny cyn iddynt fynd allan i ymladd ym Mynydd Carn, heb fod ymhell o "
        "Dyddewi. Gwnaeth eu buddugoliaeth yno’r ddau’n ddiogel yn eu teyrnasoedd am weddill eu hoes. [[cite:p0212a-sdc-cult]]",
        "Yn yr un flwyddyn daeth ymwelydd tra gwahanol. Gwnaeth Gwilym Goncwerwr ei unig daith i Gymru a marchogaeth yr holl "
        "ffordd i Dyddewi. Ysgrifennodd mynaich Mynyw iddo ddod ‘causa orationis’, i weddïo, o barch at eu sant; cofiai’r "
        "cronicl Saesneg iddo ddod gyda byddin. Credai Lloyd fod y ddau’n wir. Ni fethodd Gwilym anrhydeddu creirfa’r Dewi "
        "mawr, ac yno, yn ôl pob tebyg, y cyfarfu â Rhys ap Tewdwr a gwneud heddwch ag ef a ddaliodd am weddill ei "
        "deyrnasiad. [[cite:p0212a-lloyd-william]]",
        "Naw deg mlynedd yn ddiweddarach daeth Harri II yr un ffordd. Yn 1171, wrth aros ym Mhenfro am wynt i gludo’i lynges "
        "i Iwerddon, marchogodd allan ar ddydd Gŵyl Fihangel at greirfa Dewi. Mae Lloyd yn adrodd yr olygfa yn bur gynnes. "
        "Roedd yr Esgob Dafydd fitz Gerald, ewythr Gerallt Gymro, dan bwysau i fwydo cwmni mor fawr, ond roedd y brenin yn "
        "rasol: gwnaeth ei offrwm wrth yr allor, cyfyngodd westeion yr esgob i dri chant o wŷr, a marchogodd yn ôl i Benfro’r "
        "un noson. Roedd y dydd yn wlyb, ac o ddiffyg lle wrth y byrddau bu raid i lawer giniawa ar eu traed. Roedd gwŷr "
        "Dyfed yn falch o weld anrhydeddu eu sant, a noda Lloyd fod hyd yn oed y Normaniaid a’r Fflemingiaid a hwyliai am "
        "Iwerddon yn galw ar ‘Sein Daui’ mewn brwydr fel petai’n eiddo iddynt hwy. [[cite:p0212a-lloyd-henry]] Yn 1284 daeth "
        "y Brenin Edward I a’r Frenhines Eleanor o Gastîl ar bererindod hefyd, ac erbyn hynny roedd Tyddewi yn gyrchfan "
        "pererinion a adwaenid ledled Ewrop. [[cite:p0212a-sdc-cult]]",
        "## Y Greirfa a’r Creiriau Coll",
        "Bu hanes helbulus i’r creiriau eu hunain. Collwyd y greirfa gynnar pan ysbeiliodd y Llychlynwyr Dyddewi yn 1089, ac "
        "yn 1275 cododd yr Esgob Richard de Carew greirfa newydd ar ochr ogleddol y presbyteri, wedi ei phaentio â lluniau o "
        "Ddewi, o Badrig ac o drydydd sant. Ar y dechrau daliai gorff y credid mai corff Dewi ei hun ydoedd. Adeg y Diwygiad "
        "diosgwyd y greirfa, a disgrifiodd yr Esgob William Barlow yr hyn a gymerodd ohoni: ‘dau ben o blât arian yn amgáu dau "
        "benglog pwdr, dau asgwrn braich a llyfr pryfedog dan orchudd o blât arian’. Wedi hynny diflanna’r creiriau o’r "
        "cofnodion. [[cite:p0212a-sdc-cult]]",
        "Yn y bedwaredd ganrif ar bymtheg cafwyd esgyrn wedi eu cuddio y tu ôl i’r brif allor, ac am amser hir gobeithiai "
        "llawer mai esgyrn Dewi oeddent. Yn y 1990au trefnodd Wyn Evans, esgob Tyddewi yn ddiweddarach, eu dyddio drwy "
        "radiocarbon, a chafwyd eu bod yn perthyn i’r ddeuddegfed a’r bedwaredd ganrif ar ddeg. Ni allant fod yn eiddo’r "
        "sant, ond gall rhai ohonynt fod yn esgyrn Caradog, meudwy sanctaidd Dyfed a fu farw yn 1124 ac a gladdwyd yn yr "
        "eglwys gadeiriol, fel y dymunodd. [[cite:p0212a-sdc-cult]]",
        "Mae’r greirfa ei hun wedi dod yn ôl yn fyw. Ar Ddydd Gŵyl Dewi 2012 ailgysegrwyd y greirfa a adferwyd gan yr Esgob "
        "Wyn Evans. Mae pum eicon newydd, wedi eu paentio a’u goreuro gan Sarah Crisp mewn tempera wy ar baneli o bren "
        "pisgwydd, yn llenwi ei chilfachau bellach: Padrig, Dewi ac Andreas ar y blaen, ac yn y cefn Non, mam Dewi, a "
        "Stinan, a oedd yn byw yr un pryd â Dewi. Uwch eu pennau mae canopi derw wedi ei baentio, yn frith o sêr aur, yn "
        "efelychu’r un o’r drydedd ganrif ar ddeg, gyda chragen fylchog, arwydd y pererin, yn ei galon. [[cite:p0212a-sdc-shrine]] "
        "Bymtheg can mlynedd wedi i fynach Glyn Rhosyn ddweud wrth ei bobl am wneud y pethau bychain, mae pererinion yn dal "
        "i gerdded y ffordd tua’r gorllewin i sefyll gerbron ei greirfa.",
    ],
)
