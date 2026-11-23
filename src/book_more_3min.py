"""More for the old-book pages still under a three-minute read (Ifan, 18 November 2026: "all pages are meant to be at
least a 3 minute read"). Same ADD/CITES shape as src/book_rich.py; placed by the loader at the end of src/oldbooks.py,
before a closing "Read more" section if there is one. The other twenty books are in src/book_more_3min_b.py.
EDITORIAL.md applies. Cite keys start bk3-."""

CITES = {}
ADD = {}

_LLOYD1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_LLOYD2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_LLOYD_BY = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911",
             "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, Longmans, Green and Co., 1911")
_WCD = ("https://archive.org/download/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000/"
        "A%20Welsh%20Classical%20Dictionary%3B%20People%20in%20History%20and%20Legend%20up%20to%20about%20A.D.%201000_djvu.txt")
_WCD_BY = ("Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, National Library of Wales, 1993",
           "Peter C. Bartrum, A Welsh Classical Dictionary: People in History and Legend up to about A.D. 1000, Llyfrgell Genedlaethol Cymru, 1993")
_EVANS = "https://archive.org/stream/repmanuscwelsh02greauoft/repmanuscwelsh02greauoft_djvu.txt"
_DWB_BY = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

CITES["bk3-lloyd-easter"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter VII, ‘The Early Welsh Church’ (pp. 202–204)", by=_LLOYD_BY,
    note=("In 768, says the only authentic record, ‘Easter was altered among the Britons’, the work of Elfoddw (Elbodugus), ‘the man of God’; Lloyd sees it as a change from within, the victory of a scholar; Elfoddw lived more than forty years after it and died in 809 as ‘chief bishop in the land of Gwynedd’; Nennius called himself his disciple and shows that his master was a student of the works of Bede.",
          "Yn 768, medd yr unig gofnod dilys, ‘newidiwyd y Pasg ymhlith y Brythoniaid’, gwaith Elfoddw (Elbodugus), ‘gŵr Duw’; gwêl Lloyd y newid yn dod o’r tu mewn, buddugoliaeth ysgolhaig; bu Elfoddw fyw dros ddeugain mlynedd wedyn a bu farw yn 809 yn ‘archesgob gwlad Gwynedd’; galwai Nennius ei hun yn ddisgybl iddo, a dengys fod ei athro’n astudio gwaith Beda."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-glosses"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter VII (p. 223 and note 140)", by=_LLOYD_BY,
    note=("Learning did not wholly die in the monasteries of Wales: manuscripts of Ovid, of the poet Juvencus and of Martianus Capella, with many words explained in Old Welsh of the ninth century, show that the monks’ studies were not confined to the Scriptures but ‘ranged over a fairly wide field’; for the glosses see Bradshaw’s Collected Papers.",
          "Ni bu farw dysg yn llwyr ym mynachlogydd Cymru: dengys llawysgrifau o Ofydd, o’r bardd Juvencus ac o Martianus Capella, a llawer o’u geiriau wedi’u hesbonio mewn Hen Gymraeg o’r nawfed ganrif, nad oedd astudiaethau’r mynaich wedi’u cyfyngu i’r Ysgrythur ond eu bod yn ‘crwydro dros faes go eang’; am y glosau gweler Collected Papers Bradshaw."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-tref"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter IX, note 58", by=_LLOYD_BY,
    note=("The word tref occurs in the sense of ‘house’ in the ninth-century glosses of Martianus Capella; this is also the meaning which explains adref, athref and gartref, and very many of the trefs of local place-names.",
          "Mae’r gair tref yn digwydd yn yr ystyr ‘tŷ’ yng nglosau Martianus Capella o’r nawfed ganrif; dyma hefyd yr ystyr sy’n esbonio adref, athref a gartref, a llawer iawn o’r ‘trefi’ mewn enwau lleoedd."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-laws"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter X, ‘Hywel the Good’ (pp. 339–342)", by=_LLOYD_BY,
    note=("Hywel summoned six men from each cantref to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland, for the six weeks of Lent; in the Dimetian (Dyfed) copies Blegywryd ab Einon is the ‘master’ who acts as clerk to the twelve lay commissioners; old Latin hexameters seem to have been written at the end of a copy transcribed by Blegywryd for Hywel’s court and its judge, Gwrnerth Llwyd, and call him teacher of law to Hywel’s household; the Book of Llandaf names ‘that most famous man, Blegywryd son of Einon’ in 955; Lloyd thinks him a layman of Gwent; the Dimetian code best preserves the original law in substance and arrangement, though enlarged, with an enactment of the Lord Rhys (d. 1197); the Venedotian code has the advantage of age in its oldest manuscript, the Black Book of Chirk, while no copy of the other two is older than the fall of Llywelyn ap Gruffudd.",
          "Galwodd Hywel chwe gŵr o bob cantref i’w hendref hela, Y Tŷ Gwyn ar Daf, Hendy-gwyn heddiw, am chwe wythnos y Grawys; yng nghopïau Dyfed Blegywryd ab Einon yw’r ‘athro’ sy’n glerc i’r deuddeg lleygwr; mae’n debyg i hen hecsametrau Lladin gael eu hysgrifennu ar ddiwedd copi a ysgrifennodd Blegywryd i lys Hywel a’i ynad, Gwrnerth Llwyd, ac fe’i galwant yn athro cyfraith i deulu Hywel; enwa Llyfr Llandaf ‘y gŵr enwocaf hwnnw, Blegywryd fab Einon’ yn 955; tybia Lloyd mai lleygwr o Went ydoedd; cyfraith Dyfed a gadwodd orau gyfraith wreiddiol Hywel o ran sylwedd a threfn, er ei hehangu, gyda deddf gan yr Arglwydd Rhys (m. 1197); mae gan gyfraith Gwynedd fantais oed ei chopi hynaf, Llyfr Du’r Waun, a dim copi o’r ddwy arall yn hŷn na chwymp Llywelyn ap Gruffudd."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-latin"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter X, note B, ‘The Welsh Laws’ (pp. 342, 355–356)", by=_LLOYD_BY,
    note=("Three Latin versions of the laws are printed in the second volume of Aneurin Owen’s edition; the first (Latin A) is from Peniarth MS 28, dated by Dr Evans to 1175–1200 and so older than any Welsh text; it has the section on the ‘bishop-houses’ of Dyfed, with Llawhaden added, and perhaps belonged to a bishop of St Davids; the Latin versions were made for churchmen, landowners and judges who did not know Welsh, and leave words and clauses untranslated: for penteulu Latin A has ‘penteylu’, Latin B ‘princeps militie’, Latin C ‘paterfamilias’; they rest on Welsh texts older than any that survive, and what they share is the nearest approach to the code that Hywel proclaimed.",
          "Argraffwyd tair fersiwn Ladin o’r cyfreithiau yn ail gyfrol argraffiad Aneurin Owen; daw’r gyntaf (Lladin A) o Peniarth 28, a ddyddiwyd gan Dr Evans i 1175–1200, ac felly’n hŷn nag unrhyw destun Cymraeg; mae ynddi’r adran ar ‘esgobdai’ Dyfed, gyda Llawhaden wedi’i ychwanegu, ac efallai iddi berthyn i un o esgobion Tyddewi; gwnaed y fersiynau Lladin i wŷr eglwysig, tirfeddianwyr a barnwyr heb Gymraeg, a gadewir geiriau a chymalau heb eu cyfieithu: am penteulu mae gan Ladin A ‘penteylu’, Lladin B ‘princeps militie’, Lladin C ‘paterfamilias’; maent yn seiliedig ar destunau Cymraeg hŷn nag unrhyw un sydd wedi goroesi, a’r hyn sy’n gyffredin iddynt yw’r agosaf y down at y gyfraith a gyhoeddodd Hywel."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-cantrefs"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter VIII note 243 and Appendix, ‘The cantrefs and commotes’", by=_LLOYD_BY,
    note=("A third list of the cantrefs and commotes of Wales is in Hengwrt MS 34 = Peniarth MS 50 (Y Cwta Cyfarwydd), pp. 133–8, written about 1450 and printed in Y Cymmrodor ix, 326–31; for Brycheiniog the Cotton list (Domitian viii) is followed by Pen. 163 and substantially by Pen. 50, though Lloyd prefers the Red Book’s account.",
          "Mae trydedd rhestr o gantrefi a chymydau Cymru yn Hengwrt 34 = Peniarth 50 (Y Cwta Cyfarwydd), tt. 133–8, a ysgrifennwyd tua 1450 ac a argraffwyd yn Y Cymmrodor ix, 326–31; i Frycheiniog dilynir rhestr Cotton (Domitian viii) gan Pen. 163 ac, yn ei hanfod, gan Pen. 50, er bod yn well gan Lloyd gyfrif y Llyfr Coch."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-brychan"] = dict(
    short=("Lloyd, History of Wales", "Lloyd, History of Wales"),
    t="A History of Wales, vol. I, chapter VIII (p. 270, notes 237) and chapter X (notes 12–15)", by=_LLOYD_BY,
    note=("The tract De Situ Brecheniauc in Cotton MS Vespasian A. xiv (ff. 106–116), written about 1200, holds the earliest account of Brychan’s origin and descendants and was probably copied from an older source; for Brychan’s twelve sons and twenty-four daughters Lloyd follows the figures of Jesus College MS 20; for the parents of Merfyn Frych, who came ‘from the land of Manaw’, the account of Jesus College MS 20, agreeing with Harleian MS 3859, is to be preferred to the common one.",
          "Mae’r traethawd De Situ Brecheniauc yn llawysgrif Cotton Vespasian A. xiv (ff. 106–116), a ysgrifennwyd tua 1200, yn cadw’r hanes cynharaf am dras a disgynyddion Brychan, a chopïwyd ef o ffynhonnell hŷn mae’n debyg; am ddeuddeg mab a phedair merch ar hugain Brychan dilyna Lloyd ffigurau llawysgrif Coleg yr Iesu 20; am rieni Merfyn Frych, a ddaeth ‘o dir Manaw’, mae cyfrif Coleg yr Iesu 20, sy’n cytuno â llawysgrif Harley 3859, i’w ddewis o flaen yr un arferol."),
    url=_LLOYD1, lang="en")
CITES["bk3-lloyd-sulien"] = dict(
    short=("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
    t="A History of Wales, vol. II, note to chapter XII § 4, ‘Bishop Sulien and his Family’ (pp. 459–461)", by=_LLOYD_BY,
    note=("Sulien, native of Llanbadarn Fawr, sailed for Ireland but was driven by contrary winds to Scotland, studied there five years, then in Ireland some thirteen years; home in Ceredigion he won renown as a teacher and made the education of his four sons, Rhygyfarch, Arthen, Daniel and John (Ieuan), his special care; Ieuan wrote his poem between 1085 and 1091 on the fly-leaves of the De Trinitate he was copying at his father’s request (Corpus Christi College, Cambridge, MS 199), valuable as evidence of the scope of Sulien’s school and as a specimen of old Welsh handwriting just before Norman influence; from the same school the Psalter at Trinity College, Dublin, scribe apparently Ithael, illuminated by Ieuan; the Life of St David in Vespasian A. xiv purports to be the work of Rhygyfarch and is a product of the school of Sulien; Ieuan died 30 March 1137, called archpresbyter of Llanbadarn and ‘wisest of the wise’.",
          "Hwyliodd Sulien, brodor o Lanbadarn Fawr, am Iwerddon ond gyrrwyd ef gan wyntoedd croes i’r Alban, lle bu’n astudio bum mlynedd, ac yna yn Iwerddon tua thair blynedd ar ddeg; gartref yng Ngheredigion enillodd fri fel athro, a rhoddodd ofal arbennig i addysg ei bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan; ysgrifennodd Ieuan ei gerdd rhwng 1085 a 1091 ar ddail rhydd y De Trinitate yr oedd yn ei gopïo ar gais ei dad (Coleg Corpus Christi, Caergrawnt, MS 199), yn werthfawr fel tystiolaeth i ehangder ysgol Sulien ac fel enghraifft o hen lawysgrifen Gymreig cyn dylanwad y Normaniaid; o’r un ysgol y Sallwyr yng Ngholeg y Drindod, Dulyn, a ysgrifennwyd gan un Ithael, mae’n debyg, ac a addurnwyd gan Ieuan; honna Buchedd Dewi yn Vespasian A. xiv mai gwaith Rhygyfarch yw, ac mae’n ffrwyth ysgol Sulien; bu farw Ieuan 30 Mawrth 1137, a’i alw’n archoffeiriad Llanbadarn ac yn ‘ddoethaf o’r doethion’."),
    url=_LLOYD2, lang="en")
CITES["bk3-lloyd-gruffudd"] = dict(
    short=("Lloyd, History of Wales II", "Lloyd, History of Wales II"),
    t="A History of Wales, vol. II, chapter XII § 2 (pp. 379–380)", by=_LLOYD_BY,
    note=("Gruffudd ap Cynan has the unique distinction among Welsh princes of being the subject of a biography; not the work of a contemporary, for it was composed in the reign of his son Owain, but near enough his time to be a valuable historical authority, and its evidence is used ‘without hesitation’; his father Cynan found refuge in the Danish kingdom of Dublin and married Ragnhildr, a granddaughter of King Sitric of the Silken Beard; Gruffudd was born in Dublin in 1054 or 1055 and fostered at Swords; no member of his house had ruled north Wales since his grandfather Iago ab Idwal was killed in 1039, and at first he was styled ‘grandson of Iago’.",
          "Mae gan Ruffudd ap Cynan yr anrhydedd unigryw ymhlith tywysogion Cymru o fod yn wrthrych cofiant; nid gwaith cyfoeswr, oherwydd fe’i lluniwyd yn nheyrnasiad ei fab Owain, ond yn ddigon agos i’w gyfnod i fod yn awdurdod hanesyddol gwerthfawr, a defnyddir ei dystiolaeth ‘yn ddibetrus’; cafodd ei dad Cynan noddfa yn nheyrnas Ddanaidd Dulyn a phriodi Ragnhildr, wyres i’r brenin Sitric Farf Sidan; ganwyd Gruffudd yn Nulyn yn 1054 neu 1055 a’i fagu ar faeth yn Swords; ni bu neb o’i dylwyth yn rheoli’r gogledd ers lladd ei daid Iago ab Idwal yn 1039, a’i alw ar y dechrau’n ‘ŵyr Iago’."),
    url=_LLOYD2, lang="en")
CITES["bk3-huws-five"] = dict(
    short=("Huws, Five Ancient Books", "Huws, Five Ancient Books"),
    t="Five Ancient Books of Wales (H. M. Chadwick Memorial Lectures 6), pp. 5–7",
    by=("Daniel Huws, University of Cambridge, 1995", "Daniel Huws, Prifysgol Caergrawnt, 1995"),
    note=("The earliest written Welsh is probably the marginal Welsh in the Lichfield Gospels, about 800; the earliest Welsh poetry in manuscript is the two series of englynion added to the Cambridge Juvencus (MS Ff.4.42) in the late ninth or early tenth century; for over three hundred years after, manuscripts offer nothing more substantial, and Welsh prose survives only in brief fragmentary texts and glosses; around the middle of the thirteenth century books in Welsh ‘crowd in’, over fifty surviving from about 1250 to 1350, better made than most later ones; older books must have existed, shown by old spellings and misreadings of Insular script; excellent Insular script was still written at Llanbadarn Fawr about 1100; in Wales there was neither continuity of libraries (unless at St Davids, where most books seem to have been destroyed soon after the Reformation) nor of script; early poetry is primary text in the Red Book of Talgarth and Jesus College MS 20, and added text in the Black Book of Chirk.",
          "Y Gymraeg ysgrifenedig gynharaf, mae’n debyg, yw’r Gymraeg ar ymylon Efengylau Caerlwytgoed, tua 800; y farddoniaeth Gymraeg gynharaf mewn llawysgrif yw’r ddwy gyfres o englynion a ychwanegwyd at Juvencus Caergrawnt (MS Ff.4.42) ar ddiwedd y nawfed ganrif neu ddechrau’r ddegfed; am dros dri chan mlynedd wedyn nid oes dim mwy sylweddol, ac nid erys o’r rhyddiaith Gymraeg ond testunau byr, darniog a glosau; tua chanol y drydedd ganrif ar ddeg mae llyfrau Cymraeg yn ‘tyrru i mewn’, dros hanner cant wedi goroesi o tua 1250 i 1350, yn well eu gwneuthuriad na’r rhan fwyaf o rai diweddarach; rhaid bod llyfrau hŷn, fel y dengys hen sillafiadau a chamddarllen llythrennau Ynysig; roedd llaw Ynysig ragorol yn dal i gael ei hysgrifennu yn Llanbadarn Fawr tua 1100; yng Nghymru ni chafwyd na pharhad llyfrgelloedd (oni bai yn Nhyddewi, lle dinistriwyd y rhan fwyaf o’r llyfrau yn fuan wedi’r Diwygiad, mae’n debyg) na pharhad llaw; mae hen farddoniaeth yn brif destun yn Llyfr Coch Talgarth a Choleg yr Iesu 20, ac wedi’i hychwanegu yn Llyfr Du’r Waun."),
    url="https://www.asnc.cam.ac.uk/publications/Chadwick/HMC%20Vol%206%201995%20Huws.pdf", lang="en")
CITES["bk3-ifor-dwb"] = dict(
    short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="Williams, Sir Ifor (1881–1965), Welsh scholar", by=("Thomas Parry, " + _DWB_BY[0], "Thomas Parry, " + _DWB_BY[1]),
    note=("To know the Welsh of the early centuries he studied closely the glosses in old Latin manuscripts and so greatly extended knowledge of Old Welsh; the best example of his perceptive approach is his discussion of the ‘Computus Fragment’, a short treatise on the use of two astronomical tables (BBCS, iii), which needed both wide knowledge of the language and an understanding of its background; he edited Breuddwyd Maxen (1908) and Pedeir Keinc y Mabinogi (1930); he interpreted the englynion in the Juvencus manuscript at Cambridge; in his John Rhŷs Memorial Lecture of 1933 he set out his theory that the saga englynion are the remnants of sagas partly in verse and partly in prose, kept orally.",
          "I adnabod Cymraeg y canrifoedd cynnar astudiodd yn fanwl y glosau mewn hen lawysgrifau Lladin, a thrwy hynny ehangodd yn fawr ein gwybodaeth o’r Hen Gymraeg; yr enghraifft orau o’i graffter yw ei drafodaeth ar y ‘Computus’, traethawd byr ar ddefnyddio dwy dabl seryddol (BBCS, iii), a ofynnai am wybodaeth eang o’r iaith ac am ddeall ei gefndir; golygodd Breuddwyd Maxen (1908) a Pedeir Keinc y Mabinogi (1930); dehonglodd yr englynion yn llawysgrif Juvencus yng Nghaergrawnt; yn Narlith Goffa John Rhŷs yn 1933 cyflwynodd ei ddamcaniaeth mai olion sagâu, rhan ar gân a rhan ar ryddiaith, a gadwyd ar lafar yw englynion y sagâu."),
    url="https://biography.wales/article/s2-WILL-IFO-1881", lang="en")
CITES["bk3-owen-laws"] = dict(
    short=("Owen, Ancient Laws", "Owen, Ancient Laws"),
    t="Ancient Laws and Institutes of Wales, preface, ‘The Manuscripts’",
    by=("Aneurin Owen (ed.), Record Commission, London, 1841", "Aneurin Owen (gol.), y Comisiwn Cofnodion, Llundain, 1841"),
    note=("Manuscript A of the Venedotian Code was used as the text because it was the most ancient manuscript in Welsh the editor had seen; a second hand takes up the pen near the beginning; the part on the amendments of Bleddyn ap Cynfyn is lost; it was perhaps written at Bangor, for it has laws peculiar to Arfon; it is in the Hengwrt collection, endorsed by Robert Vaughan ‘Llyvr du o Waen’, the Black Book of Chirk, probably from being procured from there, and was transcribed by William Morris of Llansilin in 1680; on blank spaces an elegy upon Llywelyn ab Iorwerth by the poet Bleddyn was added, apparently at the time, in 1241; D designates excerpts from the White Book of Hergest.",
          "Defnyddiwyd llawysgrif A o gyfraith Gwynedd yn destun am mai hi oedd y llawysgrif Gymraeg hynaf a welsai’r golygydd; mae ail law yn cymryd y pin yn agos i’r dechrau; collwyd y rhan am welliannau Bleddyn ap Cynfyn; efallai iddi gael ei hysgrifennu ym Mangor, gan fod ynddi gyfreithiau sy’n perthyn i Arfon; mae yng nghasgliad Hengwrt, a Robert Vaughan wedi ysgrifennu arni ‘Llyvr du o Waen’, Llyfr Du’r Waun, am iddi ddod oddi yno mae’n debyg, a chopïwyd hi gan William Morris o Lansilin yn 1680; ar fannau gwag ychwanegwyd marwnad i Lywelyn ab Iorwerth gan y bardd Bleddyn, yn ei hamser ei hun mae’n debyg, yn 1241; D yw’r detholion o Lyfr Gwyn Hergest."),
    url="https://archive.org/stream/bub_gb_4_qi_6p1ZucC/bub_gb_4_qi_6p1ZucC_djvu.txt", lang="en")
CITES["bk3-vaughan-dwb"] = dict(
    short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="Vaughan, Robert (1592?–1667), antiquary, collector of the famous Hengwrt library", by=("Evan David Jones, " + _DWB_BY[0], "Evan David Jones, " + _DWB_BY[1]),
    note=("He corresponded with Dr John Davies of Mallwyd, William Maurice of Cefn-y-braich, the Wynns of Gwydir, John Selden, James Ussher and others; the library of manuscripts he collected at Hengwrt is the finest collection of Welsh manuscripts ever assembled by an individual; it stayed at Hengwrt until 1859, when it passed by the will of Sir Robert Williames Vaughan to W. W. E. Wynne of Peniarth; Sir John Williams’s purchase of the reversion of the Hengwrt-Peniarth library for Aberystwyth in 1905 was one of the deciding factors in setting up the National Library of Wales there; his catalogue survives (NLW MS 9095B); he transcribed many texts, translated Brut y Tywysogion into English, and in British Antiquities Revived (1662) argued against the claim that the princes of Deheubarth had superiority over those of Gwynedd.",
          "Gohebai â Dr John Davies o Fallwyd, William Maurice o Gefn-y-braich, teulu Wynn Gwydir, John Selden, James Ussher ac eraill; y llyfrgell o lawysgrifau a gasglodd yn Hengwrt yw’r casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan unigolyn; arhosodd yn Hengwrt hyd 1859, pan aeth trwy ewyllys Syr Robert Williames Vaughan i W. W. E. Wynne o Beniarth; roedd pryniant Syr John Williams yn 1905 o’r hawl i lyfrgell Hengwrt-Peniarth i Aberystwyth yn un o’r ffactorau a benderfynodd sefydlu Llyfrgell Genedlaethol Cymru yno; mae ei gatalog wedi goroesi (LlGC 9095B); copïodd lawer o destunau, cyfieithodd Brut y Tywysogion i’r Saesneg, ac yn British Antiquities Revived (1662) dadleuodd yn erbyn yr honiad fod gan dywysogion Deheubarth uchafiaeth ar rai Gwynedd."),
    url="https://biography.wales/article/s-VAUG-ROB-1592", lang="en")
CITES["bk3-wynne-dwb"] = dict(
    short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="Wynne family, of Peniarth, Meirionnydd", by=("William Llewelyn Davies, " + _DWB_BY[0], "William Llewelyn Davies, " + _DWB_BY[1]),
    note=("W. W. E. Wynne (1801–1880), antiquary and genealogist, is remembered as the careful custodian, searcher and cataloguer of the Hengwrt manuscripts, which became his by bequest of Sir Robert Williames Vaughan in 1859; he contributed to Archaeologia Cambrensis a catalogue of his manuscripts (1861–71) and was generous in giving trusted scholars access to them.",
          "Cofir W. W. E. Wynne (1801–1880), hynafiaethydd ac achydd, fel ceidwad gofalus llawysgrifau Hengwrt, a’u chwiliwr a’u catalogydd; daethant yn eiddo iddo trwy gymynrodd Syr Robert Williames Vaughan yn 1859; cyfrannodd i Archaeologia Cambrensis gatalog o’i lawysgrifau (1861–71) a bu’n hael yn agor y llawysgrifau i ysgolheigion dibynadwy."),
    url="https://biography.wales/article/s-WYNN-PEN-1275", lang="en")
CITES["bk3-parker-stryw"] = dict(
    short=("Will Parker, mabinogi.net", "Will Parker, mabinogi.net"),
    t="The Four Branches of the Mabinogi, notes to the Second Branch (note 55)", by=("Will Parker, The Four Branches of the Mabinogi, mabinogi.net", "Will Parker, The Four Branches of the Mabinogi, mabinogi.net"),
    note=("Ystryw, ‘plan’, ‘ruse’: in the Peniarth 6 fragment of the Mabinogi, which predates the White Book version, the archaic spelling stryw is found; it used to be taken (Ifor Williams, Pedeir Keinc y Mabinogi) as a sign of the pre-Norman origins of the Four Branches; later scholars note that such archaic spellings persist for several reasons.",
          "Ystryw, ‘cynllun’, ‘dichell’: yn nryll Peniarth 6 o’r Mabinogi, sy’n hŷn na fersiwn y Llyfr Gwyn, ceir yr hen sillafiad stryw; arferid ei gymryd (Ifor Williams, Pedeir Keinc y Mabinogi) yn arwydd fod y Pedair Cainc yn hŷn na dyfodiad y Normaniaid; noda ysgolheigion diweddarach fod hen sillafiadau’n parhau am sawl rheswm."),
    url="https://www.mabinogi.net/pwyll.htm", lang="en")
CITES["bk3-wcd-pen50"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary, entries Ceindrech ferch Eliffer, Cynfarch Oer, Joseph of Arimathea and Ursula", by=_WCD_BY,
    note=("The Peniarth 50 version of the triads differs from the others: in TYP no. 70 Ceindrech Benasgell and her brothers Gwrgi and Peredur form one of the ‘Three Fair Womb-Burdens’, and Nyfain bore twins to Cynfarch, Urien and Efrddyl; in TYP no. 81 it names the Lineage of Joseph of Arimathea among the ‘Three Saintly Lineages’; in TYP no. 35 it refers to Ursula daughter of Dunod and her eleven thousand virgins, martyrs at Cologne, which shows knowledge of a version earlier than Geoffrey’s.",
          "Mae fersiwn Peniarth 50 o’r trioedd yn wahanol i’r lleill: yn TYP rhif 70 mae Ceindrech Benasgell a’i brodyr Gwrgi a Peredur yn un o ‘Dri Gwyndorllwyth’, a Nyfain yn esgor ar efeilliaid i Gynfarch, Urien ac Efrddyl; yn TYP rhif 81 enwa Lwyth Joseff o Arimathea ymhlith y ‘Tri Santaidd Lwyth’; yn TYP rhif 35 sonia am Ursula ferch Dunod a’i hunmil ar ddeg o forynion, merthyron yng Nghwlen, sy’n dangos gwybodaeth am fersiwn hŷn na Sieffre."),
    url=_WCD, lang="en")
CITES["bk3-wcd-elen"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary, entry Elen ferch Eudaf, Elen Luyddog", by=_WCD_BY,
    note=("In ‘The Dream of Macsen Wledig’ the emperor sees her in a dream, ‘to look at her excelling beauty was no easier than to look at the sun when it is brightest’; his messengers find her at Caer Aber Saint (Caernarfon); Macsen comes to Arfon and makes her his wife; she has roads made from one stronghold to another, Ffyrdd Elen Luyddog; the romance is woven about the tradition that Maximus married Elen daughter of Eudaf, a prince of Arfon, and there is no reason to doubt this tradition; in Bonedd y Saint she is the mother of St Peblig by Macsen; ‘The Twenty-four Mightiest Kings’ gives Macsen three sons by Elen, Peblig, Custennin and Owain Finddu; there was a Capel Elen at Caernarfon and a Ffynnon Elen near by; Roman roads and old tracks are still called Sarn Elen, Ffordd Elen or Llwybr Elen.",
          "Yn ‘Breuddwyd Macsen Wledig’ gwêl yr ymerawdwr hi mewn breuddwyd, ‘nid haws edrych ar yr haul pan fo egluraf nag edrych arni hi’; mae ei negeswyr yn ei chael yng Nghaer Aber Saint (Caernarfon); daw Macsen i Arfon a’i gwneud yn wraig iddo; gwna hi ffyrdd o un gaer i’r llall, Ffyrdd Elen Luyddog; mae’r rhamant wedi’i gweu am y traddodiad i Facsimus briodi Elen ferch Eudaf, tywysog yn Arfon, ac nid oes reswm i amau’r traddodiad; ym Monedd y Saint hi yw mam Sant Peblig i Facsen; rhydd ‘Y Pedwar Brenin ar Hugain Cadarnaf’ dri mab i Facsen o Elen, Peblig, Custennin ac Owain Finddu; roedd Capel Elen yng Nghaernarfon a Ffynnon Elen gerllaw; gelwir ffyrdd Rhufeinig a hen lwybrau o hyd yn Sarn Elen, Ffordd Elen neu Lwybr Elen."),
    url=_WCD, lang="en")
CITES["bk3-wcd-jc20"] = dict(
    short=("Bartrum, Welsh Classical Dictionary", "Bartrum, Welsh Classical Dictionary"),
    t="A Welsh Classical Dictionary, citations of ‘JC’ (Jesus College MS 20), e.g. entries Elise ap Rhodri Mawr and Dyfnwal", by=_WCD_BY,
    note=("The genealogies of Jesus College MS 20 (abbreviated JC) are cited throughout the dictionary from Bartrum’s edition in Early Welsh Genealogical Tracts (EWGT), e.g. Elise, son of Rhodri Mawr ‘by a different mother’ (JC 20 in EWGT p. 47), and Dyfnwal in Jesus College MS 20 (§37 in EWGT p. 48).",
          "Dyfynnir achau llawysgrif Coleg yr Iesu 20 (JC) drwy’r geiriadur o argraffiad Bartrum yn Early Welsh Genealogical Tracts (EWGT), e.e. Elise, mab Rhodri Mawr ‘o fam arall’ (JC 20 yn EWGT t. 47), a Dyfnwal yn llawysgrif Coleg yr Iesu 20 (§37 yn EWGT t. 48)."),
    url=_WCD, lang="en")
CITES["bk3-hywelcentre"] = dict(
    short=("Hywel Dda Centre, Whitland", "Canolfan Hywel Dda, Hendy-gwyn"),
    t="History of the Centre: the Interpretive Centre", by=("Canolfan Hywel Dda / Hywel Dda Centre, Whitland", "Canolfan Hywel Dda, Hendy-gwyn ar Daf"),
    note=("The building, designed by Peter Lord and the architect Dafydd Thomas, has the Prologue to the manuscripts etched into its front windows with a reproduction of some of the Peniarth MS 28 pictures; it holds a permanent exhibition on Hywel Dda and the law by Malcolm and Cyril Jones and a facsimile of the fourteenth-century ‘Boston Manuscript’, returned to Wales after two centuries in America, given by the National Library of Wales.",
          "Mae gan yr adeilad, a gynlluniwyd gan Peter Lord a’r pensaer Dafydd Thomas, Brolog y llawysgrifau wedi’i ysgythru ar y ffenestri blaen gydag atgynhyrchiad o rai o luniau Peniarth 28; ynddo mae arddangosfa barhaol ar Hywel Dda a’r gyfraith gan Malcolm a Cyril Jones, a ffacsimili o ‘Lawysgrif Boston’ o’r bedwaredd ganrif ar ddeg, a ddaeth yn ôl i Gymru wedi dwy ganrif yn America, rhodd gan Lyfrgell Genedlaethol Cymru."),
    url="https://hywel-dda.co.uk/history-of-the-centre.htm", lang="en")
CITES["bk3-rees-1853"] = dict(
    short=("Rees, Cambro-British Saints", "Rees, Cambro-British Saints"),
    t="Lives of the Cambro British Saints, preface and Vita Sancti Bernaci", by=("W. J. Rees (ed.), Welsh Manuscripts Society, Llandovery, 1853", "W. J. Rees (gol.), Cymdeithas Llawysgrifau Cymreig, Llanymddyfri, 1853"),
    note=("The Lives, with English translations, were transcribed from original manuscripts in the British Museum and elsewhere; they were partly prepared for the press by the late Revd Thomas Price, Carnhuanawc, then re-copied and collated with the originals by the editor; the Life of Brynach is printed ‘ex MS. Cott. … Vespasian A. xiv’.",
          "Copïwyd y Bucheddau, gyda chyfieithiadau Saesneg, o lawysgrifau gwreiddiol yn yr Amgueddfa Brydeinig ac mewn mannau eraill; paratowyd hwy’n rhannol i’r wasg gan y diweddar Barchedig Thomas Price, Carnhuanawc, ac yna’u hailgopïo a’u cymharu â’r rhai gwreiddiol gan y golygydd; argraffwyd Buchedd Brynach ‘ex MS. Cott. … Vespasian A. xiv’."),
    url="https://archive.org/stream/livesofthecambro00reesuoft/livesofthecambro00reesuoft_djvu.txt", lang="en")
CITES["bk3-lbs-vesp"] = dict(
    short=("Lives of the British Saints", "Lives of the British Saints"),
    t="The Lives of the British Saints, vol. I (S. Brynach) and vol. III (S. Illtyd)",
    by=("S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1907–1911", "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1907–1911"),
    note=("The authorities for St Brynach are a Life in Cotton MS Vespasian A. xiv, possibly drawn up in the tenth or eleventh century, and an epitome in Capgrave’s Nova Legenda; the Life of Illtud in Vespasian A. xiv, ff. 43–52, printed in Cambro-British Saints, is ‘the sole Life that we have’ of him.",
          "Yr awdurdodau ar Sant Brynach yw Buchedd yn llawysgrif Cotton Vespasian A. xiv, a luniwyd efallai yn y ddegfed neu’r unfed ganrif ar ddeg, a chrynodeb yn Nova Legenda Capgrave; Buchedd Illtud yn Vespasian A. xiv, ff. 43–52, a argraffwyd yn Cambro-British Saints, yw ‘yr unig Fuchedd sydd gennym’ ohono."),
    url="https://archive.org/stream/livesofbritishsa03bariuoft/livesofbritishsa03bariuoft_djvu.txt", lang="en")
CITES["bk3-dwb-padarn"] = dict(
    short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="Padarn (Paternus), saint", by=("Emrys George Bowen, " + _DWB_BY[0], "Emrys George Bowen, " + _DWB_BY[1]),
    note=("A reputed contemporary of David and Teilo; his solitary Life is found in the collection known as B.M. MS Vespasian A. xiv, and in it he is said to have come from Brittany; Canon G. H. Doble favoured seeking a Welsh ‘Llydaw’ in south-east Wales (Gwent and Morgannwg); the fame of his clas at Llanbadarn Fawr lived on into Norman times.",
          "Cyfoeswr honedig i Ddewi a Theilo; mae ei unig Fuchedd yn y casgliad a elwir B.M. MS Vespasian A. xiv, a dywedir ynddi iddo ddod o Lydaw; ffafriai’r Canon G. H. Doble chwilio am ‘Lydaw’ Gymreig yn ne-ddwyrain Cymru (Gwent a Morgannwg); parhaodd bri ei glas yn Llanbadarn Fawr hyd gyfnod y Normaniaid."),
    url="https://biography.wales/article/s-PADA-SAN-0560", lang="en")
CITES["bk3-lbs-peblig"] = dict(
    short=("Lives of the British Saints", "Lives of the British Saints"),
    t="The Lives of the British Saints, vol. IV, ‘S. Peblig, Priest, Confessor’",
    by=("S. Baring-Gould and John Fisher, Honourable Society of Cymmrodorion, 1913", "S. Baring-Gould a John Fisher, Anrhydeddus Gymdeithas y Cymmrodorion, 1913"),
    note=("Peblig was the son of Maxen Wledig and Elen Luyddog, brother of Owain, Cystennin and others; he is esteemed the founder of Llanbeblig near Carnarvon; he founded his church among the remains of Segontium; the name comes from the Latin Publicius; his festival, 3 July, is in the Welsh calendars of Peniarth MSS 27, 186 and 219, Jesus College MS 141, Mostyn MS 88 and others, and the Prymers of 1546, 1618 and 1633; Speed’s plan of Carnarvon, 1610, names the road to Llanbeblig ‘Lone Peblike’.",
          "Mab Macsen Wledig ac Elen Luyddog oedd Peblig, brawd Owain, Cystennin ac eraill; fe’i hystyrir yn sylfaenydd Llanbeblig ger Caernarfon; sefydlodd ei eglwys ymysg olion Segontium; daw’r enw o’r Lladin Publicius; mae ei ŵyl, 3 Gorffennaf, yng nghalendrau Cymraeg Peniarth 27, 186 a 219, Coleg yr Iesu 141, Mostyn 88 ac eraill, ac ym Mhrymerau 1546, 1618 a 1633; ar gynllun Speed o Gaernarfon, 1610, gelwir y ffordd i Lanbeblig yn ‘Lone Peblike’."),
    url="https://archive.org/stream/livesofbritishsa04bariuoft/livesofbritishsa04bariuoft_djvu.txt", lang="en")
CITES["bk3-lewis-caernarfon"] = dict(
    short=("Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary"),
    t="A Topographical Dictionary of Wales, ‘Carnarvon’ and ‘Carnarvonshire’", by=("Samuel Lewis, London (British History Online)", "Samuel Lewis, Llundain (British History Online)"),
    note=("Carnarvon is in the parish of Llanbeblig; the site of the Roman station of Segontium is crossed by the road from Carnarvon to the parish church of Llanbeblig; among the most interesting churches of the county is the parish church of Llanbeblig, ‘containing a fine altar-tomb’.",
          "Mae Caernarfon ym mhlwyf Llanbeblig; croesir safle caer Rufeinig Segontium gan y ffordd o Gaernarfon i eglwys blwyf Llanbeblig; ymhlith eglwysi mwyaf diddorol y sir mae eglwys blwyf Llanbeblig, ‘ac ynddi gist-fedd allor gain’."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp202-228", lang="en")
CITES["bk3-evans-jesus"] = dict(
    short=("Evans, Report on Manuscripts", "Evans, Report on Manuscripts"),
    t="Report on Manuscripts in the Welsh Language, vol. II, part I: Jesus College, Oxford (MSS 2, 3 and 7 = Jesus 119, 20 and 22)",
    by=("J. Gwenogvryn Evans, Historical Manuscripts Commission, London, 1902", "J. Gwenogvryn Evans, y Comisiwn Llawysgrifau Hanesyddol, Llundain, 1902"),
    note=("Jesus 119, Llyvyr Agkyr Llandewivrevi: vellum, 6 by 4 inches, 144 folios, written in 1346 at Llanddewi Brefi for Gruffudd ap Phylip ap Trahaearn of Cantref Mawr, bound in calf; its texts include the Elucidarium, Melito on how Mary went to heaven, Kyssegyrlan Uuchedd, Breuddwyd Pawl, the virtues of the Sunday Mass, Gabriel’s message to Mary, St John’s Gospel explained, and the land of Prester John, its end wanting. Jesus 20: poetry, the Romance of Owein and Lunet, theology, genealogies and the Seven Wise Men of Rome; vellum, 5½ by 3½ inches, 70 folios, some rubbed and hard to read, with gaps in the middle; first half of the fifteenth century; strongly bound in oak boards; transcripts in Peniarth MS 120; it opens with englynion paralleled in the Red Book (the Gorwynion, the Gnodau, the Bidiau) and englynion y clyweit, and has a description of the appearance of the Son. Jesus 22: a calendar and a medical treatise, part of whose text agrees closely with the Medygon Myddfai of the Red Book of Hergest (cols. 911–947); vellum, late fifteenth century; it begins with the roll of the physicians of Myddfai, Rhiwallon and his sons Cadwgan, Gruffudd and Einion, which every physician should know and keep well.",
          "Coleg yr Iesu 119, Llyvyr Agkyr Llandewivrevi: memrwn, 6 wrth 4 modfedd, 144 o ddail, a ysgrifennwyd yn 1346 yn Llanddewibrefi i Ruffudd ap Phylip ap Trahaearn o’r Cantref Mawr, mewn rhwymiad llo; ymhlith ei destunau mae’r Lucidarius, Melito ar y modd yr aeth Mair i’r nef, Kyssegyrlan Fuchedd, Breuddwyd Pawl, rhinweddau offeren y Sul, rhybudd Gabriel at Fair, Efengyl Ieuan wedi’i hesbonio, a gwlad Ieuan Fendigaid, heb ei diwedd. Coleg yr Iesu 20: barddoniaeth, Rhamant Owain a Luned, diwinyddiaeth, achau a Saith Doethion Rhufain; memrwn, 5½ wrth 3½ modfedd, 70 o ddail, rhai wedi’u rhwbio ac yn anodd eu darllen, gyda bylchau yn y canol; hanner cyntaf y bymthegfed ganrif; rhwymiad cadarn o fyrddau derw; copïau yn Peniarth 120; mae’n agor ag englynion sydd hefyd yn y Llyfr Coch (y Gorwynion, y Gnodau, y Bidiau) ac englynion y clywed, ac mae ynddi ddisgrifiad o bryd y Mab. Coleg yr Iesu 22: calendr a thraethawd meddygol, a rhan o’i destun yn cytuno’n agos â Meddygon Myddfai yn Llyfr Coch Hergest (colofnau 911–947); memrwn, diwedd y bymthegfed ganrif; mae’n dechrau â rhôl meddygon Myddfai, Rhiwallon a’i feibion Cadwgan, Gruffudd ac Einion, y dylai pob meddyg ei hadnabod a’i chadw’n dda."),
    url=_EVANS, lang="en")
CITES["bk3-ancr-1894"] = dict(
    short=("Morris-Jones and Rhŷs, 1894", "Morris-Jones a Rhŷs, 1894"),
    t="The Elucidarium and other tracts in Welsh from Llyvyr agkyr Llandewivrevi A.D. 1346 (Jesus College MS 119), introduction and contents",
    by=("J. Morris Jones and John Rhŷs (eds), Anecdota Oxoniensia, Clarendon Press, Oxford, 1894", "J. Morris Jones a John Rhŷs (gol.), Anecdota Oxoniensia, Gwasg Clarendon, Rhydychen, 1894"),
    note=("The scribe’s note (p. 4b): ‘Gruffudd ap Llywelyn ap Phylip ap Trahaearn, of Cantref Mawr, caused this book to be written by the hand of a friend of his, to wit, the man who was Anchorite at that time at Llanddewibrefi … A.D. 1346’; if a later cywydd heading can be trusted, the patron was an uncle of Ifor Hael, the patron of Dafydd ap Gwilym; a small vellum quarto bound in calf; Thomas Wilkins had it new bound in 1684 and gave it to Jesus College; a memorandum of 26 July 1806 records that Owen Jones and William Owen bought it with other books from Griffith Roberts, physician, of Dolgellau, in 1800, and knowing from Wilkins’s hand that it was the college’s property, restored it; bound in London, July 1806; seventeen Welsh texts, among them Hystoria o Uuched Dewi and Hystoria o Uuched Beuno, Credo Seint Athanasius and Rinwedeu Gwaranndaw Offeren; six leaves are missing.",
          "Nodyn y copïydd (t. 4b): ‘Gruffudd ap Llywelyn ap Phylip ap Trahaearn o’r Cantref Mawr a barodd ysgrifennu’r llyfr hwn â llaw cyfaill iddo, sef y gŵr a oedd yn Ancr ar y pryd yn Llanddewibrefi … O.C. 1346’; os gellir ymddiried ym mhennawd cywydd diweddarach, ewythr i Ifor Hael, noddwr Dafydd ap Gwilym, oedd y noddwr; cwarto bach o femrwn mewn rhwymiad llo; rhoddodd Thomas Wilkins rwymiad newydd iddo yn 1684 a’i roi i Goleg yr Iesu; cofnoda nodyn 26 Gorffennaf 1806 i Owen Jones a William Owen ei brynu gyda llyfrau eraill gan Griffith Roberts, meddyg, o Ddolgellau, yn 1800, a chan wybod oddi wrth law Wilkins mai eiddo’r coleg ydoedd, ei roi’n ôl; rhwymwyd yn Llundain, Gorffennaf 1806; dau destun ar bymtheg yn Gymraeg, yn eu plith Hystoria o Uuched Dewi a Hystoria o Uuched Beuno, Credo Seint Athanasius a Rinwedeu Gwaranndaw Offeren; mae chwe dalen ar goll."),
    url="https://archive.org/stream/elucidariumother00joneuoft/elucidariumother00joneuoft_djvu.txt", lang="en")
CITES["bk3-talgarth-tei"] = dict(
    short=("Welsh Prose 1300–1425", "Rhyddiaith Gymraeg 1300–1425"),
    t="TEI Header for NLW MS Llanstephan 27 (The Red Book of Talgarth)",
    by=("Peter Wynn Thomas (principal investigator), D. Mark Smith and Diana Luft, Welsh Prose 1300–1425, Cardiff University, 2013", "Peter Wynn Thomas (prif ymchwilydd), D. Mark Smith a Diana Luft, Rhyddiaith Gymraeg 1300–1425, Prifysgol Caerdydd, 2013"),
    note=("Three quires became separated: two of Ystoria Lucidar now in Peniarth 12, and one, with the end of Gwyrthiau Mair and Bonedd y Saint, at the end of Cardiff 3.242; contents include Buchedd Dewi, Buchedd Beuno, Mabinogi Iesu Grist, Efengyl Nicodemus, Purdan Padrig, Deall Breuddwydion and Cynghorau Catwn; a single column of 25 to 27 lines; the late fourteenth-century rounded textura of Hywel Fychan, who also wrote Peniarth 11 (Ystoriau Saint Greal), Philadelphia 8680 (Ystoria Dared and Brut y Brenhinedd), Jesus College 57 (Llyfr Blegywryd) and parts of the Red Book of Hergest; his colophon in Philadelphia 8680 names him son of Hywel Goch of Buellt, writing at the command of his master Hopcyn son of Tomas son of Einion; D. Simon Evans (1959) suggested both Talgarth and Hergest were written for Hopcyn, the religious contents of the one complementing the other; Latin prayers name ‘rys uab thomas’, perhaps Hopcyn’s brother; collected by Samuel and Moses Williams; at Moses’s death in 1742 sold to the mathematician William Jones, who left them in 1749 to his pupil the second earl of Macclesfield; at Shirburn Castle (Shirburn E 58) until 1899, when Sir John Williams bought it; given by him to the National Library in 1909.",
          "Gwahanwyd tri chasgliad: dau o Ystoria Lucidar sydd bellach yn Peniarth 12, ac un, gyda diwedd Gwyrthiau Mair a Bonedd y Saint, ar ddiwedd Caerdydd 3.242; ymhlith y cynnwys mae Buchedd Dewi, Buchedd Beuno, Mabinogi Iesu Grist, Efengyl Nicodemus, Purdan Padrig, Deall Breuddwydion a Chynghorau Catwn; un golofn o 25 i 27 llinell; llaw textura gron Hywel Fychan o ddiwedd y bedwaredd ganrif ar ddeg, a ysgrifennodd hefyd Peniarth 11 (Ystoriau Saint Greal), Philadelphia 8680 (Ystoria Dared a Brut y Brenhinedd), Coleg yr Iesu 57 (Llyfr Blegywryd) a rhannau o Lyfr Coch Hergest; yn ei goloffon yn Philadelphia 8680 enwa’i hun yn fab Hywel Goch o Fuellt, yn ysgrifennu ar orchymyn ei feistr Hopcyn fab Tomas fab Einion; awgrymodd D. Simon Evans (1959) i Dalgarth a Hergest ill dau gael eu hysgrifennu i Hopcyn, cynnwys crefyddol y naill yn cyflenwi’r llall; enwa gweddïau Lladin ‘rys uab thomas’, brawd Hopcyn efallai; casglwyd gan Samuel a Moses Williams; wedi marw Moses yn 1742 gwerthwyd i’r mathemategydd William Jones, a’u gadawodd yn 1749 i’w ddisgybl, ail iarll Macclesfield; yng nghastell Shirburn (Shirburn E 58) hyd 1899, pan brynodd Syr John Williams ef; fe’i rhoddwyd ganddo i’r Llyfrgell Genedlaethol yn 1909."),
    url="https://www.rhyddiaithganoloesol.caerdydd.ac.uk/en/tei-header.php?ms=Llst27", lang="en")
CITES["bk3-johnston-dg"] = dict(
    short=("Johnston, Dafydd ap Gwilym", "Johnston, Dafydd ap Gwilym"),
    t="The Manuscript Tradition (Dafydd ap Gwilym.net), ‘The White Book of Hergest’",
    by=("Dafydd Johnston, dafyddapgwilym.net, Swansea University", "Dafydd Johnston, dafyddapgwilym.net, Prifysgol Abertawe"),
    note=("The main activity in copying Dafydd’s poems in the second half of the fifteenth century was in the south-east (Gwent and Morgannwg), to which the lost White Book of Hergest belonged; it was destroyed with several other Wynnstay manuscripts in a fire at a bookbinder’s shop in London in 1810; a substantial vellum manuscript with a varied collection of poetry and prose; Lewys Glyn Cothi wrote four of his poems in it, including ones to Tomas Fychan of Hergest and his son Watcyn Fychan datable after 1469; probably Watcyn commissioned the collection of Dafydd’s poems written in it in the 1470s or 80s; John Davies copied 27 texts in Peniarth 49 and noted variants against 11 more; 23 were copied in Wy 2 in the seventeenth century; the collection numbered 38 poems.",
          "Yn y de-ddwyrain y bu’r prif waith o gopïo cerddi Dafydd yn ail hanner y bymthegfed ganrif, a pherthynai Llyfr Gwyn Hergest coll i’r ardal honno; dinistriwyd ef gyda sawl llawysgrif arall o Wynnstay mewn tân yn siop rhwymwr llyfrau yn Llundain yn 1810; llawysgrif femrwn sylweddol ac ynddi gasgliad amrywiol o farddoniaeth a rhyddiaith; ysgrifennodd Lewys Glyn Cothi bedair o’i gerddi ynddi, gan gynnwys rhai i Domas Fychan o Hergest a’i fab Watcyn Fychan y gellir eu dyddio wedi 1469; Watcyn, mae’n debyg, a gomisiynodd y casgliad o gerddi Dafydd a ysgrifennwyd ynddi yn y 1470au neu’r 80au; copïodd John Davies 27 testun yn Peniarth 49 a nodi amrywiadau yn erbyn 11 arall; copïwyd 23 yn Wy 2 yn yr ail ganrif ar bymtheg; roedd 38 o gerddi yn y casgliad."),
    url="https://dafyddapgwilym.net/docs/The%20Manuscript%20Tradition.pdf", lang="en")
CITES["bk3-drych-1902"] = dict(
    short=("Drych y Prif Oesoedd, 1902", "Drych y Prif Oesoedd, 1902"),
    t="Drych y Prif Oesoedd, reprinted from the revised second edition of 1740: preface and introduction",
    by=("Samuel J. Evans (ed.), Guild of Graduates of the University of Wales, Bangor, Jarvis and Foster, 1902", "Samuel J. Evans (gol.), Urdd y Graddedigion, Prifysgol Cymru, Bangor, Jarvis a Foster, 1902"),
    note=("No. 2 of a series of reprints of Welsh prose works of the sixteenth to eighteenth centuries for the Guild of Graduates, reprinted letter for letter from the 1740 edition; the second edition has many alterations and additions by the author, and its second part deals with the preaching of the Gospel and the early Church in Britain, its government and sacraments; five editions and reprints appeared in the eighteenth century and fourteen more in the nineteenth (Shrewsbury 1716 and 1740, Thomas Durston; Oswestry 1794, 1795, 1799; Merthyr, Carmarthen, Trefriw, Llanidloes, Caernarfon); in 1834 an English translation by the Revd George Roberts appeared in America as A View of the Primitive Ages; Evans gives his authorities with scrupulous care, deals in details, quotes the words of the chief actors in the national drama, and his style fascinates the reader; his countrymen have proclaimed it without a peer among Welsh writers.",
          "Rhif 2 mewn cyfres o adargraffiadau o weithiau rhyddiaith Gymraeg yr unfed ganrif ar bymtheg i’r ddeunawfed i Urdd y Graddedigion, wedi’i adargraffu lythyren am lythyren o argraffiad 1740; mae llawer o newidiadau ac ychwanegiadau gan yr awdur yn yr ail argraffiad, ac mae ei ail ran yn trafod pregethu’r Efengyl a’r Eglwys fore ym Mhrydain, ei llywodraeth a’i sacramentau; ymddangosodd pump argraffiad ac adargraffiad yn y ddeunawfed ganrif a phedwar ar ddeg arall yn y bedwaredd ganrif ar bymtheg (Amwythig 1716 a 1740, Thomas Durston; Croesoswallt 1794, 1795, 1799; Merthyr, Caerfyrddin, Trefriw, Llanidloes, Caernarfon); yn 1834 cyhoeddwyd cyfieithiad Saesneg gan y Parchedig George Roberts yn America, A View of the Primitive Ages; rhydd Evans ei awdurdodau â gofal manwl, ymdrinia â manylion, dyfynna eiriau prif actorion y ddrama genedlaethol, ac mae ei arddull yn swyno’r darllenydd; cyhoeddodd ei gydwladwyr nad oes ei debyg ymhlith llenorion Cymru."),
    url="https://archive.org/stream/drychyprifoesoed00evan/drychyprifoesoed00evan_djvu.txt", lang="en")
CITES["bk3-bowen-statutes"] = dict(
    short=("Bowen, Statutes of Wales", "Bowen, Statutes of Wales"),
    t="The Statutes of Wales, introduction, on 5 Elizabeth c. 28 (pp. lxxxv–lxxxvii)",
    by=("Ivor Bowen (ed.), T. Fisher Unwin, London, 1908", "Ivor Bowen (gol.), T. Fisher Unwin, Llundain, 1908"),
    note=("The Act for the translation of the Bible and the Divine Service into the Welsh tongue was the most interesting and important result of the legislation of 1562 relating to Wales; its preamble says that English ‘is not understanded of the most and greatest number’ of the queen’s subjects in Wales; the bishops of Hereford, St Davids, St Asaph, Bangor and Llandaff were to see that the whole Bible was translated into ‘the British or Welsh tongue’; parishioners were to pay half the cost of the books and the parson the other half, with a fine on any bishop who neglected it; until the translation, the Articles of the faith, the Ten Commandments and the Litany were to be read in Welsh at least once a week; English Bibles were also to be placed in every church; the real Reformation in Wales began with this Act; in 1567 Salesbury and Davies published the first Welsh New Testament and Prayer Book, and Morgan’s Bible of 1588 gave a new stimulus to the continuance of the Welsh language.",
          "Y Ddeddf i gyfieithu’r Beibl a’r Gwasanaeth Dwyfol i’r iaith Gymraeg oedd canlyniad mwyaf diddorol a phwysig deddfwriaeth 1562 ynglŷn â Chymru; dywed ei rhaglith nad yw’r rhan fwyaf o ddeiliaid y frenhines yng Nghymru yn deall Saesneg; roedd esgobion Henffordd, Tyddewi, Llanelwy, Bangor a Llandaf i sicrhau cyfieithu’r Beibl cyfan i’r ‘iaith Frytaneg neu Gymraeg’; roedd y plwyfolion i dalu hanner cost y llyfrau a’r offeiriad yr hanner arall, gyda dirwy ar unrhyw esgob a’i hesgeulusai; hyd y cyfieithiad, roedd Erthyglau’r ffydd, y Deg Gorchymyn a’r Litani i’w darllen yn Gymraeg o leiaf unwaith yr wythnos; roedd Beiblau Saesneg hefyd i’w gosod ym mhob eglwys; gyda’r Ddeddf hon y dechreuodd y Diwygiad go iawn yng Nghymru; yn 1567 cyhoeddodd Salesbury a Davies y Testament Newydd a’r Llyfr Gweddi cyntaf yn Gymraeg, a rhoddodd Beibl Morgan yn 1588 hwb newydd i barhad yr iaith Gymraeg."),
    url="https://archive.org/stream/statuteswales01bowegoog/statuteswales01bowegoog_djvu.txt", lang="en")
CITES["bk3-taylor-salesbury"] = dict(
    short=("Taylor Editions, Oxford", "Taylor Editions, Rhydychen"),
    t="A Dictionary in English and Welsh (1547): a digital edition, introduction",
    by=("Taylor Editions, Taylor Institution, University of Oxford", "Taylor Editions, Sefydliad Taylor, Prifysgol Rhydychen"),
    note=("The apogee of William Salesbury’s career was undoubtedly the translation of the New Testament into Welsh for the first time (Y Testament Newydd, 1567), but he never ceased to display an avid love for language and languages, part of his determination to bring cultural prosperity to Wales in a new Europe.",
          "Uchafbwynt gyrfa William Salesbury yn ddiau oedd cyfieithu’r Testament Newydd i’r Gymraeg am y tro cyntaf (Y Testament Newydd, 1567), ond ni pheidiodd â dangos cariad angerddol at iaith ac ieithoedd, yn rhan o’i benderfyniad i ddwyn ffyniant diwylliannol i Gymru mewn Ewrop newydd."),
    url="https://editions.mml.ox.ac.uk/editions/dictengwel/", lang="en")
CITES["bk3-pughe-1861"] = dict(
    short=("Wellcome Collection", "Wellcome Collection"),
    t="The physicians of Myddvai: Meddygon Myddvai (1861), catalogue record",
    by=("Wellcome Collection, London (copy from the Royal College of Physicians of Edinburgh)", "Wellcome Collection, Llundain (copi o Goleg Brenhinol Meddygon Caeredin)"),
    note=("The physicians of Myddvai: Meddygon Myddvai, or, the medical practice of the celebrated Rhiwallon and his sons, of Myddvai, physicians to Rhys Gryg, about the middle of the thirteenth century, from ancient manuscripts in the libraries of Jesus College, Oxford, Llanover and Tonn, with an English translation and the legend of the lady of Llyn y Fan; Llandovery, D. J. Roderic, 1861; xxviii, 470 pages; contributors the Welsh Manuscripts Society, John Williams ab Ithel and John Pughe.",
          "The physicians of Myddvai: Meddygon Myddvai, sef meddyginiaeth yr enwog Rhiwallon a’i feibion o Fyddfai, meddygon i Rys Gryg, tua chanol y drydedd ganrif ar ddeg, o hen lawysgrifau yn llyfrgelloedd Coleg yr Iesu, Rhydychen, Llanofer a’r Ton, gyda chyfieithiad Saesneg a hanes y wraig o Lyn y Fan; Llanymddyfri, D. J. Roderic, 1861; xxviii, 470 tudalen; cyfranwyr Cymdeithas y Llawysgrifau Cymreig, John Williams ab Ithel a John Pughe."),
    url="https://wellcomecollection.org/works/tpxu92k3", lang="en")

# ---------------------------------------------------------------- the pages, shortest first

ADD["computus"] = dict(en=[
    "## Easter in Wales",
    "Working out the date of Easter was more than sums: it decided when the whole Church fasted and when it feasted. For generations the Britons of Wales kept their own old reckoning, until in 768, in the words of the only true record of it, ‘Easter was altered among the Britons’, by the work of Elfoddw, ‘the man of God’.[[cite:bk3-lloyd-easter]]",
    "J. E. Lloyd saw this as a change made from within Wales, the victory of a scholar rather than of a ruler. Elfoddw lived more than forty years after it and died in 809 as chief bishop in the land of Gwynedd. Nennius, who proudly called himself Elfoddw’s disciple, lets us see that his master studied the works of Bede: the same Bede whose chapter on the moon this leaf explains.[[cite:bk3-lloyd-easter,owgueleri]]",
    "## A rare survivor",
    "Daniel Huws, the great authority on Welsh manuscripts, set out how little written Welsh survives from these early centuries. The earliest is probably the Welsh written in the margins of the Lichfield Gospels about the year 800, and the earliest Welsh poetry is the englynion added to the Juvencus manuscript at Cambridge. For more than three hundred years after that, he wrote, Welsh prose survives only in brief, fragmentary texts and in glosses.[[cite:bk3-huws-five]]",
    "That is what makes this leaf so precious. It is one of those few early texts, and it holds not single words between the lines but whole sentences of Welsh explanation, written in Wales in the tenth century, probably before 930.[[cite:bk3-huws-five,gneuss-computus]]",
    "## How Ifor Williams read it",
    "Sir Ifor Williams described it as a short treatise on the use of two astronomical tables. To make sense of it he needed more than a deep knowledge of Old Welsh: he had to understand the science behind it, which its writer took for granted. His entry in the Dictionary of Welsh Biography names this study as the best example of his sharp eye for the early language, and through work like it, on the glosses and the Computus, he greatly widened what we know of Old Welsh.[[cite:bk3-ifor-dwb]]",
    "## The learning of the Welsh monasteries",
    "The leaf belongs with other witnesses to the learning of Wales in the same age. Copies of Ovid, of the poet Juvencus and of Martianus Capella, with many of their words explained in the Welsh of the ninth century, show, as Lloyd wrote, that the studies of the monks were not confined to the Scriptures but ranged over a wide field. The Computus Fragment adds the science of time to that field.[[cite:bk3-lloyd-glosses,gneuss-computus]]",
], cy=[
    "## Y Pasg yng Nghymru",
    "Roedd pennu dyddiad y Pasg yn fwy na rhifyddeg: penderfynai pryd yr ymprydiai’r Eglwys gyfan a phryd y gwleddai. Am genedlaethau cadwodd Brythoniaid Cymru eu hen gyfrif eu hunain, nes yn 768, yng ngeiriau’r unig gofnod dilys ohono, ‘newidiwyd y Pasg ymhlith y Brythoniaid’, trwy waith Elfoddw, ‘gŵr Duw’.[[cite:bk3-lloyd-easter]]",
    "Gwelai J. E. Lloyd hyn fel newid a wnaed o’r tu mewn i Gymru, buddugoliaeth ysgolhaig yn hytrach na llywodraethwr. Bu Elfoddw fyw dros ddeugain mlynedd wedyn, a bu farw yn 809 yn archesgob gwlad Gwynedd. Mae Nennius, a alwai’i hun yn falch yn ddisgybl i Elfoddw, yn dangos i ni fod ei athro’n astudio gwaith Beda: yr un Beda y mae’r ddalen hon yn esbonio’i bennod ar y lleuad.[[cite:bk3-lloyd-easter,owgueleri]]",
    "## Un o’r ychydig a oroesodd",
    "Dangosodd Daniel Huws, yr awdurdod mawr ar lawysgrifau Cymraeg, cyn lleied o Gymraeg ysgrifenedig sydd wedi goroesi o’r canrifoedd cynnar hyn. Y cynharaf, mae’n debyg, yw’r Gymraeg a ysgrifennwyd ar ymylon Efengylau Caerlwytgoed tua’r flwyddyn 800, a’r farddoniaeth Gymraeg gynharaf yw’r englynion a ychwanegwyd at lawysgrif Juvencus yng Nghaergrawnt. Am fwy na thri chan mlynedd wedyn, meddai, nid erys o’r rhyddiaith Gymraeg ond testunau byr, darniog, a glosau.[[cite:bk3-huws-five]]",
    "Dyna sy’n gwneud y ddalen hon mor werthfawr. Mae’n un o’r ychydig destunau cynnar hynny, ac ynddi nid geiriau unigol rhwng y llinellau ond brawddegau cyfan o esboniad Cymraeg, a ysgrifennwyd yng Nghymru yn y ddegfed ganrif, cyn 930 mae’n debyg.[[cite:bk3-huws-five,gneuss-computus]]",
    "## Sut y darllenodd Ifor Williams hi",
    "Disgrifiodd Syr Ifor Williams hi fel traethawd byr ar ddefnyddio dwy dabl seryddol. I wneud synnwyr ohoni roedd angen mwy na gwybodaeth ddofn o’r Hen Gymraeg: rhaid oedd deall y wyddoniaeth y tu ôl iddi, a gymerai’r awdur yn ganiataol. Mae ei gofnod yn y Bywgraffiadur yn enwi’r astudiaeth hon fel yr enghraifft orau o’i graffter gyda’r iaith gynnar, a thrwy waith fel hwn, ar y glosau a’r Computus, ehangodd yn fawr yr hyn a wyddom am yr Hen Gymraeg.[[cite:bk3-ifor-dwb]]",
    "## Dysg mynachlogydd Cymru",
    "Mae’r ddalen yn perthyn i dystion eraill i ddysg Cymru yn yr un oes. Dengys copïau o Ofydd, o’r bardd Juvencus ac o Martianus Capella, a llawer o’u geiriau wedi’u hesbonio yng Nghymraeg y nawfed ganrif, fel yr ysgrifennodd Lloyd, nad oedd astudiaethau’r mynaich wedi’u cyfyngu i’r Ysgrythur ond eu bod yn crwydro dros faes eang. Mae’r Computus yn ychwanegu gwyddor amser at y maes hwnnw.[[cite:bk3-lloyd-glosses,gneuss-computus]]",
])

ADD["peniarth-6"] = dict(en=[
    "## When the Welsh books appear",
    "Daniel Huws showed how suddenly, around the middle of the thirteenth century, books written in Welsh ‘crowd in’. More than fifty survive from the hundred years or so between the mid-thirteenth and the mid-fourteenth century. In those years most of the treasures of early Welsh literature were written down, in books better made than most of those that followed in the later Middle Ages.[[cite:bk3-huws-five]]",
    "Peniarth 6 is among the first of them. Huws was sure that older books in Welsh had existed: their traces are hidden in the texts of the thirteenth and fourteenth centuries, in old spellings and in slips that can only come from misreading the older Insular script. In Wales, he wrote, neither the old libraries nor the old script carried on, and so the earlier books were lost.[[cite:bk3-huws-five]]",
    "## An old spelling",
    "These leaves keep traces of that older writing. Where the later text of Branwen has ystryw, ‘a plan’ or ‘a ruse’, Peniarth 6 has the older spelling stryw. Sir Ifor Williams, who edited the Four Branches in 1930 as Pedeir Keinc y Mabinogi, took such spellings as a sign that the Four Branches went back to the days before the Normans came; later scholars have noted that old spellings can last for many reasons.[[cite:bk3-parker-stryw,bk3-ifor-dwb]]",
    "## From Hengwrt to Aberystwyth",
    "Like so many of the oldest Welsh books, these leaves were once in the library of Robert Vaughan at Hengwrt, near Dolgellau, the finest collection of Welsh manuscripts ever gathered by one person. The library stayed at Hengwrt until 1859, when Sir Robert Williames Vaughan left it by his will to W. W. E. Wynne of Peniarth. In 1905 Sir John Williams bought the right to it for Aberystwyth, and that was one of the deciding reasons why the National Library of Wales was set up there.[[cite:bk3-vaughan-dwb,nlw-pen6]]",
    "W. W. E. Wynne cared for the books as a scholar. He published a catalogue of them in Archaeologia Cambrensis between 1861 and 1871, and he opened them generously to trusted scholars from all over Britain.[[cite:bk3-wynne-dwb]]",
], cy=[
    "## Pan ddaw’r llyfrau Cymraeg",
    "Dangosodd Daniel Huws mor sydyn, tua chanol y drydedd ganrif ar ddeg, y mae llyfrau Cymraeg yn ‘tyrru i mewn’. Mae dros hanner cant wedi goroesi o’r can mlynedd, fwy neu lai, rhwng canol y drydedd ganrif ar ddeg a chanol y bedwaredd ar ddeg. Yn y blynyddoedd hynny yr ysgrifennwyd y rhan fwyaf o drysorau’r hen lenyddiaeth Gymraeg, mewn llyfrau gwell eu gwneuthuriad na’r rhan fwyaf o’r rhai a ddilynodd yn yr Oesoedd Canol diweddar.[[cite:bk3-huws-five]]",
    "Mae Peniarth 6 ymhlith y cyntaf ohonynt. Roedd Huws yn sicr fod llyfrau Cymraeg hŷn wedi bod: mae eu holion yn guddiedig yn nhestunau’r drydedd a’r bedwaredd ganrif ar ddeg, mewn hen sillafiadau ac mewn llithriadau na allant ddod ond o gamddarllen yr hen lythrennau Ynysig. Yng Nghymru, meddai, ni pharhaodd na’r hen lyfrgelloedd na’r hen lawysgrifen, ac felly collwyd y llyfrau cynharach.[[cite:bk3-huws-five]]",
    "## Hen sillafiad",
    "Mae’r dail hyn yn cadw olion yr hen ysgrifennu hwnnw. Lle mae gan destun diweddarach Branwen ystryw, ‘cynllun’ neu ‘ddichell’, mae gan Peniarth 6 yr hen sillafiad stryw. Cymerodd Syr Ifor Williams, a olygodd y Pedair Cainc yn 1930 fel Pedeir Keinc y Mabinogi, sillafiadau fel hyn yn arwydd fod y Pedair Cainc yn mynd yn ôl i’r dyddiau cyn i’r Normaniaid ddod; nododd ysgolheigion diweddarach y gall hen sillafiadau barhau am lawer rheswm.[[cite:bk3-parker-stryw,bk3-ifor-dwb]]",
    "## O Hengwrt i Aberystwyth",
    "Fel cymaint o’r llyfrau Cymraeg hynaf, bu’r dail hyn unwaith yn llyfrgell Robert Vaughan yn Hengwrt, ger Dolgellau, y casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person. Arhosodd y llyfrgell yn Hengwrt hyd 1859, pan adawodd Syr Robert Williames Vaughan hi yn ei ewyllys i W. W. E. Wynne o Beniarth. Yn 1905 prynodd Syr John Williams yr hawl iddi i Aberystwyth, a dyna un o’r rhesymau a benderfynodd mai yno y sefydlid Llyfrgell Genedlaethol Cymru.[[cite:bk3-vaughan-dwb,nlw-pen6]]",
    "Gofalodd W. W. E. Wynne am y llyfrau fel ysgolhaig. Cyhoeddodd gatalog ohonynt yn Archaeologia Cambrensis rhwng 1861 a 1871, a’u hagor yn hael i ysgolheigion dibynadwy o bob rhan o Brydain.[[cite:bk3-wynne-dwb]]",
])

ADD["cwta-cyfarwydd"] = dict(en=[
    "## Its own triads",
    "Y Cwta Cyfarwydd keeps its own version of the Triads of the Island of Britain, and Peter Bartrum’s Welsh Classical Dictionary turns to it again and again where it differs from the other copies. In its triad of the Three Fair Womb-Burdens, Nyfain bore twins to Cynfarch, Urien of Rheged and his sister Efrddyl, and Ceindrech Benasgell and her brothers Gwrgi and Peredur were another.[[cite:bk3-wcd-pen50]]",
    "Where other copies name the Children of Caw among the Three Saintly Lineages of the Island of Britain, this book names the Lineage of Joseph of Arimathea. And in the triad of the Three Levies that went from this island and never came back, it remembers Ursula, daughter of Dunod, and her eleven thousand virgins, martyrs at Cologne: a sign, Bartrum wrote, that its maker knew a version of the story older than Geoffrey of Monmouth’s.[[cite:bk3-wcd-pen50]]",
    "## A map of old Wales",
    "On its pages 133 to 138 is a list of the cantrefs and commotes of Wales, the ancient divisions of the land, written about 1450 and printed in Y Cymmrodor. J. E. Lloyd used it as one of the four old lists that tell how the kingdoms were divided. For Brycheiniog it follows, in substance, the account in a Cotton manuscript in London rather than the one in the Red Book of Hergest.[[cite:bk3-lloyd-cantrefs]]",
    "## A time of prophecy",
    "The book was made for a nation that listened to its prophecies. In 1403, when Owain Glyndŵr was at Carmarthen, he sent for Hopcyn ap Tomas of Ynysdawy, a great patron of poets and a collector of Welsh books, who was known as the ‘Maister of Brut’, to tell him what the old prophecies said of his fortune.[[cite:bk-hopcyn-dwb]]",
    "## At Hengwrt",
    "At Hengwrt it was manuscript 34. Its owner Robert Vaughan wrote to the leading scholars of his age, among them John Davies of Mallwyd and William Maurice of Cefn-y-braich, and to the Wynns of Gwydir. He copied many old texts himself and turned Brut y Tywysogion, the Chronicle of the Princes, into English, and the catalogue he made of his library still survives in the National Library.[[cite:nlw-pen50,bk3-vaughan-dwb]]",
], cy=[
    "## Ei thrioedd ei hun",
    "Mae’r Cwta Cyfarwydd yn cadw ei fersiwn ei hun o Drioedd Ynys Prydain, ac mae Welsh Classical Dictionary Peter Bartrum yn troi ato dro ar ôl tro lle mae’n wahanol i’r copïau eraill. Yn ei driawd am y Tri Gwyndorllwyth, esgorodd Nyfain ar efeilliaid i Gynfarch, Urien Rheged a’i chwaer Efrddyl, ac roedd Ceindrech Benasgell a’i brodyr Gwrgi a Peredur yn un arall.[[cite:bk3-wcd-pen50]]",
    "Lle mae copïau eraill yn enwi Plant Caw ymhlith Tri Santaidd Lwyth Ynys Prydain, mae’r llyfr hwn yn enwi Llwyth Joseff o Arimathea. Ac yn y triawd am y Tri Llu a aeth o’r ynys hon ac na ddaethant yn ôl, mae’n cofio Ursula ferch Dunod a’i hunmil ar ddeg o forynion, merthyron yng Nghwlen: arwydd, meddai Bartrum, fod ei luniwr yn gwybod am fersiwn o’r stori sy’n hŷn nag un Sieffre o Fynwy.[[cite:bk3-wcd-pen50]]",
    "## Map o’r hen Gymru",
    "Ar ei dudalennau 133 i 138 mae rhestr o gantrefi a chymydau Cymru, hen raniadau’r wlad, a ysgrifennwyd tua 1450 ac a argraffwyd yn Y Cymmrodor. Defnyddiodd J. E. Lloyd hi yn un o’r pedair hen restr sy’n dangos sut y rhannwyd y teyrnasoedd. I Frycheiniog mae’n dilyn, yn ei hanfod, y cyfrif mewn llawysgrif Cotton yn Llundain yn hytrach na’r un yn Llyfr Coch Hergest.[[cite:bk3-lloyd-cantrefs]]",
    "## Cyfnod y daroganau",
    "Gwnaed y llyfr i genedl a wrandawai ar ei daroganau. Yn 1403, pan oedd Owain Glyndŵr yng Nghaerfyrddin, anfonodd am Hopcyn ap Tomas o Ynysdawy, noddwr mawr i’r beirdd a chasglwr llyfrau Cymraeg, a elwid yn ‘Maister of Brut’, i ddweud wrtho beth a ddywedai’r hen ddaroganau am ei ffawd.[[cite:bk-hopcyn-dwb]]",
    "## Yn Hengwrt",
    "Yn Hengwrt llawysgrif 34 ydoedd. Gohebai ei pherchennog Robert Vaughan ag ysgolheigion blaenaf ei oes, yn eu plith John Davies o Fallwyd a William Maurice o Gefn-y-braich, ac â theulu Wynn Gwydir. Copïodd lawer o hen destunau ei hun a throi Brut y Tywysogion i’r Saesneg, ac mae’r catalog a wnaeth o’i lyfrgell yn dal ar gael yn y Llyfrgell Genedlaethol.[[cite:nlw-pen50,bk3-vaughan-dwb]]",
])

ADD["boston"] = dict(en=[
    "## The book of Blegywryd",
    "The lawbooks of Dyfed give a leading part in the making of the law to Blegywryd ab Einon. In them he is the ‘master’ who acts as clerk to the twelve laymen chosen at Whitland. Old Latin verses, found at the end of a few later copies, seem first to have been written at the end of a lawbook that Blegywryd wrote out for the court of Hywel and its judge, Gwrnerth Llwyd, and they call him the teacher of law to Hywel’s household.[[cite:bk3-lloyd-laws]]",
    "The Book of Llandaf speaks of ‘that most famous man, Blegywryd son of Einon’, stepping in to defend the law of sanctuary in 955. J. E. Lloyd thought he was a layman, a lawyer of Gwent who gave his skill, so highly prized in his day, to the king of Deheubarth in the great work of his reign.[[cite:bk3-lloyd-laws]]",
    "## The law of Dyfed",
    "Of the three Welsh versions of the law, Lloyd judged that the law of Dyfed had kept best the original law of Hywel, in substance and in order, though it had grown much larger over time and mentions a law made by the Lord Rhys, who died in 1197. Its preface tells how Hywel called six men from every cantref to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland, where they spent the whole six weeks of Lent on the work.[[cite:bk3-lloyd-laws]]",
    "## The scholar who copied it",
    "Moses Williams, who copied the Boston Manuscript about 1721, was a scholar from Cellan in Ceredigion and a Fellow of the Royal Society. He travelled Wales copying manuscripts in the houses of the gentry, and in 1730 he helped to bring the laws of Hywel Dda into print.[[cite:bk-moses-dwb,nlw-boston-cat]]",
    "## Seen at Whitland",
    "Today the Hywel Dda Centre at Whitland keeps a facsimile of the Boston Manuscript beside its exhibition on Hywel and his law. It was a gift from the National Library of Wales, after the little book came home from its two centuries in America.[[cite:bk3-hywelcentre]]",
], cy=[
    "## Llyfr Blegywryd",
    "Mae llyfrau cyfraith Dyfed yn rhoi rhan flaenllaw yn llunio’r gyfraith i Flegywryd ab Einon. Ynddynt ef yw’r ‘athro’ sy’n glerc i’r deuddeg lleygwr a ddewiswyd yn Hendy-gwyn. Mae’n debyg i hen benillion Lladin, a geir ar ddiwedd ambell gopi diweddarach, gael eu hysgrifennu gyntaf ar ddiwedd llyfr cyfraith a ysgrifennodd Blegywryd i lys Hywel a’i ynad, Gwrnerth Llwyd, ac fe’i galwant yn athro cyfraith i deulu Hywel.[[cite:bk3-lloyd-laws]]",
    "Mae Llyfr Llandaf yn sôn am ‘y gŵr enwocaf hwnnw, Blegywryd fab Einon’, yn camu i’r adwy i amddiffyn cyfraith nawdd yn 955. Tybiai J. E. Lloyd mai lleygwr ydoedd, cyfreithiwr o Went a roddodd ei ddawn, a brisid mor uchel yn ei ddydd, i frenin Deheubarth yng ngwaith mawr ei deyrnasiad.[[cite:bk3-lloyd-laws]]",
    "## Cyfraith Dyfed",
    "O’r tair fersiwn Gymraeg o’r gyfraith, barnai Lloyd mai cyfraith Dyfed a gadwodd orau gyfraith wreiddiol Hywel, o ran sylwedd a threfn, er iddi dyfu’n llawer mwy gydag amser a sôn am ddeddf a wnaeth yr Arglwydd Rhys, a fu farw yn 1197. Mae ei rhagymadrodd yn adrodd sut y galwodd Hywel chwe gŵr o bob cantref i’w hendref hela, Y Tŷ Gwyn ar Daf, Hendy-gwyn heddiw, lle buont wrth y gwaith am chwe wythnos gyfan y Grawys.[[cite:bk3-lloyd-laws]]",
    "## Yr ysgolhaig a’i copïodd",
    "Roedd Moses Williams, a gopïodd Lawysgrif Boston tua 1721, yn ysgolhaig o Gellan yng Ngheredigion ac yn Gymrawd o’r Gymdeithas Frenhinol. Teithiodd Gymru yn copïo llawysgrifau yn nhai’r boneddigion, ac yn 1730 helpodd i ddwyn cyfreithiau Hywel Dda i brint.[[cite:bk-moses-dwb,nlw-boston-cat]]",
    "## I’w gweld yn Hendy-gwyn",
    "Heddiw mae Canolfan Hywel Dda yn Hendy-gwyn yn cadw ffacsimili o Lawysgrif Boston ochr yn ochr â’i harddangosfa ar Hywel a’i gyfraith. Rhodd gan Lyfrgell Genedlaethol Cymru ydoedd, wedi i’r llyfr bach ddod adref o’i ddwy ganrif yn America.[[cite:bk3-hywelcentre]]",
])

ADD["peniarth-28"] = dict(en=[
    "## Older than the Welsh",
    "When Aneurin Owen printed the laws of Wales, he gave three Latin versions in his second volume, and the first of them, Latin A, was taken from this book. J. Gwenogvryn Evans dated it to between 1175 and 1200, which made it, as J. E. Lloyd wrote, older than any Welsh text of the law.[[cite:bk3-lloyd-latin,bk3-owen-laws]]",
    "## A book for the churchmen of Dyfed",
    "Its law is the law of Dyfed. It has the section on the ‘bishop-houses’ of Dyfed, the chief churches of the land, with Llawhaden added to the list, and Lloyd thought it may once have belonged to a bishop of St Davids.[[cite:bk3-lloyd-latin]]",
    "The Latin versions, Lloyd believed, were made for churchmen who held land and sat as judges but did not know Welsh. Their makers could not always find the Latin for a Welsh idea, and whole clauses are left in Welsh. For the penteulu, the captain of the king’s war band, the second Latin text writes princeps militie and the third paterfamilias, but this book keeps the Welsh word itself: penteylu.[[cite:bk3-lloyd-latin]]",
    "Because the Latin texts were made from Welsh lawbooks older than any that survive, Lloyd held that what they share is the nearest we are ever likely to come to the law that Hywel proclaimed.[[cite:bk3-lloyd-latin]]",
    "## The pictures in glass",
    "Its pictures have gone out into the world. At the Hywel Dda Centre in Whitland, the town where Hywel’s assembly met, the prologue of the law is etched into the front windows, with copies of some of the Peniarth 28 drawings.[[cite:bk3-hywelcentre,bk3-lloyd-laws]]",
], cy=[
    "## Yn hŷn na’r Gymraeg",
    "Pan argraffodd Aneurin Owen gyfreithiau Cymru, rhoddodd dair fersiwn Ladin yn ei ail gyfrol, a daeth y gyntaf ohonynt, Lladin A, o’r llyfr hwn. Dyddiodd J. Gwenogvryn Evans ef i rhwng 1175 a 1200, a’i gwnâi, fel yr ysgrifennodd J. E. Lloyd, yn hŷn nag unrhyw destun Cymraeg o’r gyfraith.[[cite:bk3-lloyd-latin,bk3-owen-laws]]",
    "## Llyfr i wŷr eglwysig Dyfed",
    "Cyfraith Dyfed yw ei gyfraith. Mae ynddo’r adran ar ‘esgobdai’ Dyfed, prif eglwysi’r wlad, gyda Llawhaden wedi’i ychwanegu at y rhestr, a thybiai Lloyd iddo efallai berthyn unwaith i un o esgobion Tyddewi.[[cite:bk3-lloyd-latin]]",
    "Credai Lloyd i’r fersiynau Lladin gael eu gwneud i wŷr eglwysig a ddaliai dir ac a eisteddai’n farnwyr ond nad oedd ganddynt Gymraeg. Ni allai eu lluniwyr bob amser gael y Lladin am syniad Cymraeg, a gadewir cymalau cyfan yn Gymraeg. Am y penteulu, capten gosgordd y brenin, mae’r ail destun Lladin yn ysgrifennu princeps militie a’r trydydd paterfamilias, ond mae’r llyfr hwn yn cadw’r gair Cymraeg ei hun: penteylu.[[cite:bk3-lloyd-latin]]",
    "Gan i’r testunau Lladin gael eu gwneud o lyfrau cyfraith Cymraeg hŷn nag unrhyw un sydd wedi goroesi, daliai Lloyd mai’r hyn sy’n gyffredin iddynt yw’r agosaf y down byth at y gyfraith a gyhoeddodd Hywel.[[cite:bk3-lloyd-latin]]",
    "## Y lluniau mewn gwydr",
    "Mae ei luniau wedi mynd allan i’r byd. Yng Nghanolfan Hywel Dda yn Hendy-gwyn, y dref lle cyfarfu cynulliad Hywel, mae brolog y gyfraith wedi’i ysgythru ar y ffenestri blaen, gyda chopïau o rai o ddarluniau Peniarth 28.[[cite:bk3-hywelcentre,bk3-lloyd-laws]]",
])

ADD["vespasian"] = dict(en=[
    "## First in print",
    "The lives in this book were first printed in 1853, for the Welsh Manuscripts Society, in Lives of the Cambro British Saints, edited with English translations by the Revd W. J. Rees and printed at Llandovery. They were copied from the manuscripts in the British Museum. Thomas Price, Carnhuanawc, had begun preparing them for the press before his death, and Rees copied them again and checked them against the originals.[[cite:bk3-rees-1853]]",
    "## The only witness",
    "For several saints this book is the only witness. Baring-Gould and Fisher called its Life of Illtud ‘the sole Life that we have’ of the great teacher of Llanilltud Fawr, and they thought its Life of Brynach may first have been drawn up in the tenth or eleventh century.[[cite:bk3-lbs-vesp]]",
    "The Life of Padarn, the founder of Llanbadarn Fawr, also survives only here, as E. G. Bowen wrote in the Dictionary of Welsh Biography, and the fame of Padarn’s community at Llanbadarn lived on into Norman times.[[cite:bk3-dwb-padarn]]",
    "## Brychan and his children",
    "The account of the founding of Brycheiniog, De Situ Brecheniauc, fills leaves 106 to 116. J. E. Lloyd dated it to about 1200 and called it the earliest account of the origin and descendants of Brychan, the king who gave his name to Brycheiniog, probably copied from a source older still.[[cite:bk3-lloyd-brychan]]",
    "## The school of Llanbadarn",
    "Its Life of Dewi is the one that bears the name of Rhygyfarch, and Lloyd counted it among the works of the school that Bishop Sulien founded at Llanbadarn Fawr in the eleventh century, though this copy was made later.[[cite:bk3-lloyd-sulien]]",
], cy=[
    "## Y tro cyntaf mewn print",
    "Argraffwyd y bucheddau yn y llyfr hwn gyntaf yn 1853, i Gymdeithas y Llawysgrifau Cymreig, yn Lives of the Cambro British Saints, wedi’u golygu gyda chyfieithiadau Saesneg gan y Parchedig W. J. Rees a’u hargraffu yn Llanymddyfri. Fe’u copïwyd o’r llawysgrifau yn yr Amgueddfa Brydeinig. Roedd Thomas Price, Carnhuanawc, wedi dechrau eu paratoi i’r wasg cyn ei farw, a chopïodd Rees hwy eto a’u gwirio yn erbyn y rhai gwreiddiol.[[cite:bk3-rees-1853]]",
    "## Yr unig dyst",
    "I sawl sant y llyfr hwn yw’r unig dyst. Galwodd Baring-Gould a Fisher ei Fuchedd Illtud yn ‘yr unig Fuchedd sydd gennym’ o athro mawr Llanilltud Fawr, a thybient i’w Fuchedd Brynach gael ei llunio gyntaf efallai yn y ddegfed neu’r unfed ganrif ar ddeg.[[cite:bk3-lbs-vesp]]",
    "Yma yn unig hefyd y goroesodd Buchedd Padarn, sylfaenydd Llanbadarn Fawr, fel yr ysgrifennodd E. G. Bowen yn y Bywgraffiadur, a pharhaodd bri cymuned Padarn yn Llanbadarn hyd gyfnod y Normaniaid.[[cite:bk3-dwb-padarn]]",
    "## Brychan a’i blant",
    "Mae’r hanes am sefydlu Brycheiniog, De Situ Brecheniauc, yn llenwi dail 106 i 116. Dyddiodd J. E. Lloyd ef i tua 1200 a’i alw’n hanes cynharaf tras a disgynyddion Brychan, y brenin a roddodd ei enw i Frycheiniog, wedi’i gopïo, mae’n debyg, o ffynhonnell hŷn fyth.[[cite:bk3-lloyd-brychan]]",
    "## Ysgol Llanbadarn",
    "Ei Fuchedd Dewi yw’r un sy’n dwyn enw Rhygyfarch, a chyfrifai Lloyd hi ymhlith gweithiau’r ysgol a sefydlodd yr Esgob Sulien yn Llanbadarn Fawr yn yr unfed ganrif ar ddeg, er mai’n ddiweddarach y gwnaed y copi hwn.[[cite:bk3-lloyd-sulien]]",
])

ADD["martianus"] = dict(en=[
    "## The Welsh words in it",
    "The Welsh notes in this book are a treasure for the history of our words. In them the word tref already means ‘house’ or ‘home’, the meaning that lives on in adref, ‘homewards’, and gartref, ‘at home’, and in very many of the trefs of the place-names of Wales, as J. E. Lloyd pointed out.[[cite:bk3-lloyd-tref]]",
    "## A wide learning",
    "Lloyd counted this book among the proofs that learning did not die in the monasteries of Wales. Copies of Ovid, of Juvencus and of Martianus Capella, with many of their words explained in the Welsh of the ninth century, show that the monks of Wales studied far more than the Scriptures: their learning ranged over a wide field.[[cite:bk3-lloyd-glosses]]",
    "## Reading the glosses",
    "Sir Ifor Williams made notes like these one of the foundations of his life’s work. To understand the oldest Welsh poetry he had to know the Welsh of the early centuries, and that meant the closest study of the glosses written into old Latin books. By following that trail he greatly widened what is known of Old Welsh.[[cite:bk3-ifor-dwb]]",
    "## Why it survived in England",
    "Daniel Huws explained why so many early books written in Wales are now kept in English libraries. In England, old books lay safe through the Middle Ages in great church libraries. In Wales there was no such unbroken library, unless perhaps at St Davids, where most of the books seem to have been destroyed soon after the Reformation, and the old Insular script itself went out of use.[[cite:bk3-huws-five]]",
    "This book had gone to England by the 930s and came at last to the library of Archbishop Parker, and so it was kept safe for more than a thousand years, with its Welsh words still in its margins.[[cite:parker-153]]",
], cy=[
    "## Y geiriau Cymraeg ynddo",
    "Mae’r nodiadau Cymraeg yn y llyfr hwn yn drysor i hanes ein geiriau. Ynddynt mae’r gair tref eisoes yn golygu ‘tŷ’ neu ‘gartref’, yr ystyr sy’n fyw o hyd yn adref a gartref, ac mewn llawer iawn o ‘drefi’ enwau lleoedd Cymru, fel y nododd J. E. Lloyd.[[cite:bk3-lloyd-tref]]",
    "## Dysg eang",
    "Cyfrifai Lloyd y llyfr hwn ymhlith y profion na bu farw dysg ym mynachlogydd Cymru. Dengys copïau o Ofydd, o Juvencus ac o Martianus Capella, a llawer o’u geiriau wedi’u hesbonio yng Nghymraeg y nawfed ganrif, fod mynaich Cymru’n astudio llawer mwy na’r Ysgrythur: crwydrai eu dysg dros faes eang.[[cite:bk3-lloyd-glosses]]",
    "## Darllen y glosau",
    "Gwnaeth Syr Ifor Williams nodiadau fel y rhain yn un o seiliau gwaith ei fywyd. I ddeall yr hen farddoniaeth Gymraeg roedd rhaid iddo adnabod Cymraeg y canrifoedd cynnar, a golygai hynny astudio’n fanwl iawn y glosau a ysgrifennwyd mewn hen lyfrau Lladin. Trwy ddilyn y trywydd hwnnw ehangodd yn fawr yr hyn a wyddys am yr Hen Gymraeg.[[cite:bk3-ifor-dwb]]",
    "## Pam y goroesodd yn Lloegr",
    "Esboniodd Daniel Huws pam fod cymaint o lyfrau cynnar a ysgrifennwyd yng Nghymru bellach mewn llyfrgelloedd yn Lloegr. Yn Lloegr gorweddai hen lyfrau’n ddiogel trwy’r Oesoedd Canol mewn llyfrgelloedd eglwysig mawr. Yng Nghymru nid oedd llyfrgell ddi-dor felly, oni bai yn Nhyddewi efallai, lle dinistriwyd y rhan fwyaf o’r llyfrau yn fuan wedi’r Diwygiad, mae’n debyg, ac aeth yr hen lawysgrifen Ynysig ei hun allan o arfer.[[cite:bk3-huws-five]]",
    "Roedd y llyfr hwn wedi mynd i Loegr erbyn y 930au a daeth o’r diwedd i lyfrgell yr Archesgob Parker, ac felly fe’i cadwyd yn ddiogel am fwy na mil o flynyddoedd, a’i eiriau Cymraeg yn dal ar ei ymylon.[[cite:parker-153]]",
])

ADD["chirk"] = dict(en=[
    "## The text of the printed law",
    "When Aneurin Owen made his great edition of the laws of Wales, Ancient Laws and Institutes of Wales, he chose this book as his text of the law of Gwynedd and marked it A, because it was the oldest manuscript in Welsh that he had seen. A second hand takes up the pen for a sentence near the beginning, and Owen thought the book might have been written at Bangor, for it holds laws that belong to Arfon.[[cite:bk3-owen-laws]]",
    "J. E. Lloyd noted that the law of Gwynedd has an advantage over the other two Welsh versions in the age of its oldest copy, this book: no copy of either of the others is older than the fall of Llywelyn ap Gruffudd in 1282.[[cite:bk3-lloyd-laws]]",
    "## A poem for Llywelyn Fawr",
    "On blank spaces in some of its leaves someone wrote an elegy on Llywelyn ab Iorwerth, Llywelyn Fawr, by the poet Bleddyn. Owen judged from its spelling and its look that it was written in at the time, in 1241, very soon after the great prince’s death. Daniel Huws counted the Black Book of Chirk among the few early books into which early Welsh poetry was added in this way.[[cite:bk3-owen-laws,bk3-huws-five]]",
    "## Its name and its copyist",
    "The name is Robert Vaughan’s. He wrote on it Llyvr du o Waen, ‘the Black Book of Chirk’, most likely, Owen thought, because it had come to him from there. In 1680 it was copied by William Morris of Llansilin.[[cite:bk3-owen-laws]]",
    "Vaughan’s library at Hengwrt was the finest collection of Welsh manuscripts ever gathered by one person, and in 1905 Sir John Williams bought the right to it for Aberystwyth, one of the deciding reasons why the National Library of Wales stands there.[[cite:bk3-vaughan-dwb]]",
], cy=[
    "## Testun y gyfraith brintiedig",
    "Pan wnaeth Aneurin Owen ei argraffiad mawr o gyfreithiau Cymru, Ancient Laws and Institutes of Wales, dewisodd y llyfr hwn yn destun i gyfraith Gwynedd a’i farcio’n A, am mai hon oedd y llawysgrif Gymraeg hynaf a welsai. Mae ail law yn cymryd y pin am frawddeg yn agos i’r dechrau, a thybiai Owen efallai i’r llyfr gael ei ysgrifennu ym Mangor, gan fod ynddo gyfreithiau sy’n perthyn i Arfon.[[cite:bk3-owen-laws]]",
    "Nododd J. E. Lloyd fod gan gyfraith Gwynedd fantais ar y ddwy fersiwn Gymraeg arall yn oed ei chopi hynaf, y llyfr hwn: nid oes copi o’r un o’r lleill yn hŷn na chwymp Llywelyn ap Gruffudd yn 1282.[[cite:bk3-lloyd-laws]]",
    "## Cerdd i Lywelyn Fawr",
    "Ar fannau gwag ar rai o’i ddail ysgrifennodd rhywun farwnad i Lywelyn ab Iorwerth, Llywelyn Fawr, gan y bardd Bleddyn. Barnai Owen oddi wrth ei sillafu a’i golwg iddi gael ei hysgrifennu ar y pryd, yn 1241, yn fuan iawn wedi marw’r tywysog mawr. Cyfrifai Daniel Huws Lyfr Du’r Waun ymhlith yr ychydig lyfrau cynnar yr ychwanegwyd hen farddoniaeth Gymraeg atynt fel hyn.[[cite:bk3-owen-laws,bk3-huws-five]]",
    "## Ei enw a’i gopïydd",
    "Robert Vaughan biau’r enw. Ysgrifennodd arno Llyvr du o Waen, ‘Llyfr Du’r Waun’, am iddo ddod ato oddi yno, mae’n debyg, meddai Owen. Yn 1680 fe’i copïwyd gan William Morris o Lansilin.[[cite:bk3-owen-laws]]",
    "Llyfrgell Vaughan yn Hengwrt oedd y casgliad gorau o lawysgrifau Cymraeg a gasglwyd erioed gan un person, ac yn 1905 prynodd Syr John Williams yr hawl iddi i Aberystwyth, un o’r rhesymau a benderfynodd mai yno y saif Llyfrgell Genedlaethol Cymru.[[cite:bk3-vaughan-dwb]]",
])

ADD["bardd-cwsc"] = dict(en=[
    "## The house at Lasynys",
    "Y Lasynys Fawr, where Ellis Wynne was born and lived, is a listed building. Its main range, shaped like an L, is probably of the early seventeenth century, with a block added early in the eighteenth. It is built of local stone against an outcrop of rock, with the main rooms on the first floor.[[cite:k7-lasynys-cadw]]",
    "The first-floor parlour has panelling, fluted pilasters and an arched recess painted with winged angel heads, and an oak cupboard of the early eighteenth century hides a bed that folds away. A slate plaque by the door marks an earlier restoration and the opening of the house in 1922.[[cite:k7-lasynys-cadw]]",
    "## A clergyman of Ardudwy",
    "Local tradition says that he studied law before his kinsman Humphrey Humphreys, bishop of Bangor, persuaded him to take holy orders. He married first, in 1698, Lowry Wynne of Moel-y-glo, who died the next year, and then Lowry Lloyd of Hafod Lwyfog, near Beddgelert, who bore him nine children.[[cite:pt-wynne-dwb]]",
    "He cared for his people and their town. In November 1706 he wrote that his parishioners and he were ‘extreamly desirous of a Chappell again at Harlech’.[[cite:pt-wynne-dwb]]",
    "## Hymns and the Prayer Book",
    "In 1710 he brought out an edition of the Welsh Book of Common Prayer, and in it appeared his best-known hymn, ‘Myfi yw’r Adgyfodiad Mawr’, ‘I am the great Resurrection’. More of his hymns, and two carolau plygain, the carols of the Christmas dawn service, were published by his son Edward in 1755.[[cite:pt-wynne-dwb]]",
], cy=[
    "## Y tŷ yn Lasynys",
    "Mae’r Lasynys Fawr, lle ganwyd Ellis Wynne ac y bu’n byw, yn adeilad rhestredig. Mae ei brif ran, ar ffurf L, o ddechrau’r ail ganrif ar bymtheg mae’n debyg, gydag adain wedi’i hychwanegu’n gynnar yn y ddeunawfed. Fe’i codwyd o gerrig lleol yn erbyn brigiad o graig, a’r prif ystafelloedd ar y llawr cyntaf.[[cite:k7-lasynys-cadw]]",
    "Mae gan y parlwr ar y llawr cyntaf baneli, pilastrau rhychiog a chilfach fwaog wedi’i pheintio â phennau angylion asgellog, ac mae cwpwrdd derw o ddechrau’r ddeunawfed ganrif yn cuddio gwely sy’n plygu o’r golwg. Mae plac llechen wrth y drws yn nodi adferiad cynharach ac agor y tŷ yn 1922.[[cite:k7-lasynys-cadw]]",
    "## Clerigwr yn Ardudwy",
    "Yn ôl traddodiad lleol astudiodd y gyfraith cyn i’w berthynas Humphrey Humphreys, esgob Bangor, ei berswadio i gymryd urddau eglwysig. Priododd gyntaf, yn 1698, Lowri Wynne o Foel-y-glo, a fu farw’r flwyddyn wedyn, ac yna Lowri Llwyd o Hafod Lwyfog, ger Beddgelert, a roddodd iddo naw o blant.[[cite:pt-wynne-dwb]]",
    "Gofalai am ei bobl a’u tref. Ym mis Tachwedd 1706 ysgrifennodd fod ei blwyfolion ac yntau ‘extreamly desirous of a Chappell again at Harlech’, yn awyddus iawn i gael capel eto yn Harlech.[[cite:pt-wynne-dwb]]",
    "## Emynau a’r Llyfr Gweddi",
    "Yn 1710 cyhoeddodd argraffiad o’r Llyfr Gweddi Gyffredin yn Gymraeg, ac ynddo yr ymddangosodd ei emyn enwocaf, ‘Myfi yw’r Adgyfodiad Mawr’. Cyhoeddwyd rhagor o’i emynau, a dwy garol blygain, gan ei fab Edward yn 1755.[[cite:pt-wynne-dwb]]",
])

ADD["llanbeblig"] = dict(en=[
    "## Saint Peblig",
    "The saint whose feast the calendar keeps on 3 July is Peblig. Welsh tradition makes him the son of Macsen Wledig, the emperor Maximus, and of Elen Luyddog, and the brother of Owain and Cystennin, and he is honoured as the founder of Llanbeblig, near Caernarfon. Baring-Gould and Fisher tell that he built his church among the remains of the Roman town of Segontium, and that his name comes from the Latin Publicius.[[cite:bk3-lbs-peblig]]",
    "Bonedd y Saint, the descent of the saints of Wales, names Elen daughter of Eudaf as his mother, and the old list of the Twenty-four Mightiest Kings gives Macsen three sons by Elen: Peblig, Custennin and Owain Finddu. Caernarfon also had a Capel Elen, and near by a well called Ffynnon Elen.[[cite:bk3-wcd-elen]]",
    "## His day in the calendars",
    "The book of hours is not alone in keeping his day. Many Welsh calendars give the feast of Peblig on 3 July, among them those in the Peniarth manuscripts 27, 186 and 219, and the printed primers of 1546, 1618 and 1633. On his plan of Caernarfon in 1610, John Speed named the road out of the town towards the church ‘Lone Peblike’.[[cite:bk3-lbs-peblig]]",
    "## The mother church of Caernarfon",
    "Caernarfon itself lay in the parish of Llanbeblig. Samuel Lewis’s Topographical Dictionary of Wales counted the parish church of Llanbeblig, with its fine altar tomb, among the most interesting churches of the county, and noted that the road from the town to the church runs across the site of Segontium.[[cite:bk3-lewis-caernarfon]]",
    "So the calendar of this little book joins together the Roman fort, the saint of Welsh tradition, the church that bears his name and the town that grew beside it.[[cite:nlw-llanbeblig,bk3-lbs-peblig]]",
], cy=[
    "## Sant Peblig",
    "Y sant y mae’r calendr yn cadw ei ŵyl ar 3 Gorffennaf yw Peblig. Yn ôl traddodiad Cymru roedd yn fab i Facsen Wledig, yr ymerawdwr Macsimus, ac i Elen Luyddog, ac yn frawd i Owain a Chystennin, a chaiff ei anrhydeddu fel sylfaenydd Llanbeblig, ger Caernarfon. Mae Baring-Gould a Fisher yn adrodd iddo godi ei eglwys ymysg olion tref Rufeinig Segontium, a bod ei enw’n dod o’r Lladin Publicius.[[cite:bk3-lbs-peblig]]",
    "Mae Bonedd y Saint, ach saint Cymru, yn enwi Elen ferch Eudaf yn fam iddo, ac mae’r hen restr o’r Pedwar Brenin ar Hugain Cadarnaf yn rhoi tri mab i Facsen o Elen: Peblig, Custennin ac Owain Finddu. Roedd gan Gaernarfon hefyd Gapel Elen, a ffynnon gerllaw o’r enw Ffynnon Elen.[[cite:bk3-wcd-elen]]",
    "## Ei ddydd yn y calendrau",
    "Nid y llyfr oriau hwn yn unig sy’n cadw ei ddydd. Mae llawer o galendrau Cymreig yn rhoi gŵyl Peblig ar 3 Gorffennaf, yn eu plith y rhai yn llawysgrifau Peniarth 27, 186 a 219, a’r prymerau printiedig o 1546, 1618 a 1633. Ar ei gynllun o Gaernarfon yn 1610, galwodd John Speed y ffordd allan o’r dref tua’r eglwys yn ‘Lone Peblike’.[[cite:bk3-lbs-peblig]]",
    "## Mam eglwys Caernarfon",
    "Roedd Caernarfon ei hun ym mhlwyf Llanbeblig. Cyfrifai Topographical Dictionary of Wales Samuel Lewis eglwys blwyf Llanbeblig, gyda’i chist-fedd allor gain, ymhlith eglwysi mwyaf diddorol y sir, a nododd fod y ffordd o’r dref i’r eglwys yn croesi safle Segontium.[[cite:bk3-lewis-caernarfon]]",
    "Felly mae calendr y llyfr bach hwn yn uno’r gaer Rufeinig, sant traddodiad Cymru, yr eglwys sy’n dwyn ei enw a’r dref a dyfodd wrth ei hymyl.[[cite:nlw-llanbeblig,bk3-lbs-peblig]]",
])

ADD["llyfr-ancr"] = dict(en=[
    "## In the anchorite’s own words",
    "The anchorite wrote his own note about the making of the book: ‘Gruffudd ap Llywelyn ap Phylip ap Trahaearn, of Cantref Mawr, caused this book to be written by the hand of a friend of his, to wit, the man who was Anchorite at that time at Llanddewibrefi … A.D. 1346.’ Its editors of 1894 thought that, if the heading of a later poem can be trusted, his patron was an uncle of Ifor Hael, the patron of Dafydd ap Gwilym.[[cite:bk3-ancr-1894]]",
    "## Seventeen books in one",
    "A note in the book counts seventeen Welsh texts. Beside those named above it holds the Life of Saint David, the Life of Saint Beuno, the story of how Mary went to heaven, the Creed of Saint Athanasius, the virtues of hearing Mass, Gabriel’s message to Mary, and the Gospel of Saint John explained.[[cite:bk3-ancr-1894,bk3-evans-jesus]]",
    "Its Life of Saint David is the earliest version of the Life in Welsh.[[cite:ki-rhyg-dwb]]",
    "## Lost and found",
    "Thomas Wilkins had it bound for himself in 1684 and gave it to Jesus College. Then it strayed. In 1800 Owain Myfyr and William Owen bought it, with other books, from Griffith Roberts, the physician of Dolgellau; seeing Wilkins’s hand in it, they knew it was the college’s, and after having it bound in London in July 1806 they gave it back. It is a small book of 144 leaves of vellum, about six inches by four.[[cite:bk3-ancr-1894,bk3-evans-jesus]]",
    "## The church of Brefi",
    "The anchorite’s cell stood beside a church of great age. Llanddewibrefi is built on an important early medieval clas site, the mound where, tradition holds, the ground rose beneath Saint David, and Bishop Bek founded a college of canons there that lasted until the Reformation.[[cite:lp-brefi-coflein]]",
], cy=[
    "## Yng ngeiriau’r ancr ei hun",
    "Ysgrifennodd yr ancr ei nodyn ei hun am wneud y llyfr: ‘Gruffudd ap Llywelyn ap Phylip ap Trahaearn o’r Cantref Mawr a barodd ysgrifennu’r llyfr hwn â llaw cyfaill iddo, sef y gŵr a oedd yn Ancr ar y pryd yn Llanddewibrefi … O.C. 1346.’ Tybiai ei olygyddion yn 1894, os gellir ymddiried ym mhennawd cerdd ddiweddarach, mai ewythr i Ifor Hael, noddwr Dafydd ap Gwilym, oedd ei noddwr.[[cite:bk3-ancr-1894]]",
    "## Dau lyfr ar bymtheg mewn un",
    "Mae nodyn yn y llyfr yn cyfrif dau destun ar bymtheg yn Gymraeg. Yn ogystal â’r rhai a enwir uchod mae ynddo Fuchedd Dewi Sant, Buchedd Beuno Sant, hanes y modd yr aeth Mair i’r nef, Credo Sant Athanasius, rhinweddau gwrando offeren, rhybudd Gabriel at Fair, ac Efengyl Ieuan wedi’i hesbonio.[[cite:bk3-ancr-1894,bk3-evans-jesus]]",
    "Ei Fuchedd Dewi Sant yw’r fersiwn gynharaf o’r Fuchedd yn Gymraeg.[[cite:ki-rhyg-dwb]]",
    "## Ar goll ac wedi’i ganfod",
    "Rhoddodd Thomas Wilkins ei rwymo iddo’i hun yn 1684 a’i roi i Goleg yr Iesu. Yna aeth ar grwydr. Yn 1800 prynodd Owain Myfyr a William Owen ef, gyda llyfrau eraill, gan Griffith Roberts, meddyg Dolgellau; wrth weld llaw Wilkins ynddo, gwyddent mai eiddo’r coleg ydoedd, ac wedi ei rwymo yn Llundain ym mis Gorffennaf 1806 rhoesant ef yn ôl. Llyfr bach ydyw o 144 o ddail memrwn, tua chwe modfedd wrth bedair.[[cite:bk3-ancr-1894,bk3-evans-jesus]]",
    "## Eglwys Brefi",
    "Safai cell yr ancr wrth eglwys hen iawn. Mae Llanddewibrefi wedi’i chodi ar safle clas pwysig o’r Oesoedd Canol cynnar, y twmpath lle, yn ôl traddodiad, y cododd y tir dan draed Dewi Sant, a sefydlodd yr Esgob Bek goleg o ganoniaid yno a barhaodd hyd y Diwygiad.[[cite:lp-brefi-coflein]]",
])

ADD["peniarth-17"] = dict(en=[
    "## The only life of a prince",
    "J. E. Lloyd wrote that Gruffudd ap Cynan has the unique distinction among the Welsh princes of being the subject of a biography. It was composed in the reign of his son Owain Gwynedd, near enough to Gruffudd’s own time to be a valuable authority, and Lloyd used its evidence ‘without hesitation’.[[cite:bk3-lloyd-gruffudd]]",
    "## Born in Dublin",
    "From the History we learn that Gruffudd’s father Cynan had found safety in the Norse kingdom of Dublin, and married Ragnhildr, a granddaughter of King Sitric Silkbeard. Gruffudd was born there in 1054 or 1055 and was fostered with a family at Swords, north of the city.[[cite:bk3-lloyd-gruffudd]]",
    "When he first came to Gwynedd to claim his inheritance he was called not ‘son of Cynan’ but ‘grandson of Iago’, for no one of his line had ruled north Wales since his grandfather Iago ab Idwal was killed in 1039.[[cite:bk3-lloyd-gruffudd]]",
    "## A book of the great age",
    "Peniarth 17 was written in the years that Daniel Huws saw as the first great age of Welsh books, when, from the middle of the thirteenth century, they suddenly ‘crowd in’, better made than most of those that came after.[[cite:bk3-huws-five,nlw-pen17]]",
    "At Hengwrt it was manuscript 406, in the library of Robert Vaughan, a man who loved the history of Gwynedd. He turned Brut y Tywysogion into English, and in his British Antiquities Revived of 1662 he argued that the princes of Deheubarth had no superiority over those of Gwynedd.[[cite:nlw-pen17,bk3-vaughan-dwb]]",
], cy=[
    "## Unig fuchedd tywysog",
    "Ysgrifennodd J. E. Lloyd fod gan Ruffudd ap Cynan yr anrhydedd unigryw ymhlith tywysogion Cymru o fod yn wrthrych cofiant. Fe’i lluniwyd yn nheyrnasiad ei fab Owain Gwynedd, yn ddigon agos i amser Gruffudd ei hun i fod yn awdurdod gwerthfawr, a defnyddiodd Lloyd ei dystiolaeth ‘yn ddibetrus’.[[cite:bk3-lloyd-gruffudd]]",
    "## Ei eni yn Nulyn",
    "O’r Hanes y dysgwn fod Cynan, tad Gruffudd, wedi cael noddfa yn nheyrnas Lychlynnaidd Dulyn, ac wedi priodi Ragnhildr, wyres i’r brenin Sitric Farf Sidan. Ganwyd Gruffudd yno yn 1054 neu 1055 a’i fagu ar faeth gyda theulu yn Swords, i’r gogledd o’r ddinas.[[cite:bk3-lloyd-gruffudd]]",
    "Pan ddaeth gyntaf i Wynedd i hawlio’i etifeddiaeth fe’i gelwid nid yn ‘fab Cynan’ ond yn ‘ŵyr Iago’, oherwydd ni bu neb o’i linach yn rheoli’r gogledd ers lladd ei daid Iago ab Idwal yn 1039.[[cite:bk3-lloyd-gruffudd]]",
    "## Llyfr o’r oes fawr",
    "Ysgrifennwyd Peniarth 17 yn y blynyddoedd a welai Daniel Huws fel oes fawr gyntaf y llyfrau Cymraeg, pan, o ganol y drydedd ganrif ar ddeg, y maent yn sydyn yn ‘tyrru i mewn’, yn well eu gwneuthuriad na’r rhan fwyaf o’r rhai a ddaeth wedyn.[[cite:bk3-huws-five,nlw-pen17]]",
    "Yn Hengwrt llawysgrif 406 ydoedd, yn llyfrgell Robert Vaughan, gŵr a garai hanes Gwynedd. Trodd Brut y Tywysogion i’r Saesneg, ac yn ei British Antiquities Revived yn 1662 dadleuodd nad oedd gan dywysogion Deheubarth uchafiaeth ar rai Gwynedd.[[cite:nlw-pen17,bk3-vaughan-dwb]]",
])

ADD["peniarth-16"] = dict(en=[
    "## The Dream of Macsen",
    "Its copy of the Dream of Macsen Wledig tells how Macsen, emperor in Rome, saw a maiden in a dream: ‘to look at her excelling beauty was no easier than to look at the sun when it is brightest’. His messengers searched until they found her at Caer Aber Saint, Caernarfon, with her father Eudaf. Macsen came to Arfon and made Elen his wife, and she had roads made across the island from one stronghold to another, the Roads of Elen of the Hosts.[[cite:bk3-wcd-elen,nlw-pen16]]",
    "Peter Bartrum saw the story as woven about a tradition that Maximus, while he was in Britain, married Elen, the daughter of Eudaf, a prince of Arfon, and he found no reason to doubt that tradition. Roman roads and old mountain tracks in Wales are still called Sarn Elen, Ffordd Elen or Llwybr Elen, Elen’s causeway, road or path.[[cite:bk3-wcd-elen]]",
    "Sir Ifor Williams edited the Dream as Breuddwyd Maxen in 1908.[[cite:bk3-ifor-dwb]]",
    "## A book of the great age",
    "The oldest part of Peniarth 16 belongs to the years when, as Daniel Huws showed, books in Welsh suddenly ‘crowd in’, more than fifty of them surviving from the century after about 1250.[[cite:bk3-huws-five,nlw-pen16]]",
    "At Hengwrt it was manuscript 54, one of the treasures of Robert Vaughan’s library. W. W. E. Wynne inherited the library in 1859 and catalogued it for scholars, and its purchase for Aberystwyth in 1905 helped bring the National Library of Wales there.[[cite:nlw-pen16,bk3-vaughan-dwb,bk3-wynne-dwb]]",
], cy=[
    "## Breuddwyd Macsen",
    "Mae ei gopi o Freuddwyd Macsen Wledig yn adrodd sut y gwelodd Macsen, ymerawdwr yn Rhufain, forwyn mewn breuddwyd: ‘nid haws edrych ar yr haul pan fo egluraf nag edrych arni hi’. Chwiliodd ei negeswyr nes ei chael yng Nghaer Aber Saint, Caernarfon, gyda’i thad Eudaf. Daeth Macsen i Arfon a gwneud Elen yn wraig iddo, a pharodd hi wneud ffyrdd ar draws yr ynys o un gaer i’r llall, Ffyrdd Elen Luyddog.[[cite:bk3-wcd-elen,nlw-pen16]]",
    "Gwelai Peter Bartrum y stori wedi’i gweu am draddodiad i Facsimus, tra oedd ym Mhrydain, briodi Elen, merch Eudaf, tywysog yn Arfon, ac ni welai reswm i amau’r traddodiad hwnnw. Gelwir ffyrdd Rhufeinig a hen lwybrau mynydd yng Nghymru o hyd yn Sarn Elen, Ffordd Elen neu Lwybr Elen.[[cite:bk3-wcd-elen]]",
    "Golygodd Syr Ifor Williams y Breuddwyd fel Breuddwyd Maxen yn 1908.[[cite:bk3-ifor-dwb]]",
    "## Llyfr o’r oes fawr",
    "Mae rhan hynaf Peniarth 16 yn perthyn i’r blynyddoedd pan, fel y dangosodd Daniel Huws, y mae llyfrau Cymraeg yn sydyn yn ‘tyrru i mewn’, dros hanner cant ohonynt wedi goroesi o’r ganrif wedi tua 1250.[[cite:bk3-huws-five,nlw-pen16]]",
    "Yn Hengwrt llawysgrif 54 ydoedd, un o drysorau llyfrgell Robert Vaughan. Etifeddodd W. W. E. Wynne y llyfrgell yn 1859 a’i chatalogio i ysgolheigion, a helpodd ei phrynu i Aberystwyth yn 1905 i ddwyn Llyfrgell Genedlaethol Cymru yno.[[cite:nlw-pen16,bk3-vaughan-dwb,bk3-wynne-dwb]]",
])

ADD["talgarth"] = dict(en=[
    "## Hywel Fychan’s books",
    "Its scribe wrote a rounded textura hand of the late fourteenth century. Hywel Fychan also wrote Peniarth 11, with the stories of the Holy Grail, Ystoriau Saint Greal; Jesus College 57, with the Book of Blegywryd; a book now in Philadelphia with Ystoria Dared and Brut y Brenhinedd; and parts of the Red Book of Hergest. In the Philadelphia book he names himself and his master: it was written by Hywel Fychan son of Hywel Goch of Buellt, ‘at the command of his master, Hopcyn son of Tomas son of Einion’.[[cite:bk3-talgarth-tei]]",
    "D. Simon Evans suggested in 1959 that Hywel wrote both this book and the Red Book of Hergest for Hopcyn, the faith of the one filling the place left by the other. Latin prayers in it name a ‘Rhys son of Thomas’, perhaps Hopcyn’s brother.[[cite:bk3-talgarth-tei]]",
    "## A book in three places",
    "The Red Book of Talgarth did not stay whole. Two of its gatherings, with part of Ystoria Lucidar, now form part of Peniarth 12, and its last gathering, with the end of the Miracles of Mary and a copy of Bonedd y Saint, is bound into a manuscript at Cardiff. Among the texts still in it are the Life of Saint Beuno, Saint Patrick’s Purgatory, the Gospel of Nicodemus, the Counsels of Cato and a book for reading dreams.[[cite:bk3-talgarth-tei]]",
    "## From Moses Williams to Aberystwyth",
    "When Moses Williams died in 1742 his Welsh manuscripts were sold to the mathematician William Jones, who left them in 1749 to his pupil, the second earl of Macclesfield. The book stayed at Shirburn Castle, where it was numbered Shirburn E 58, until Sir John Williams bought it in 1899, and in 1909 he gave it with all his great collection to the National Library of Wales. Every word of it has been transcribed for the Welsh Prose 1300–1425 project at Cardiff University.[[cite:bk3-talgarth-tei]]",
], cy=[
    "## Llyfrau Hywel Fychan",
    "Ysgrifennai ei gopïydd law textura gron o ddiwedd y bedwaredd ganrif ar ddeg. Ysgrifennodd Hywel Fychan hefyd Peniarth 11, â storïau’r Greal Sanctaidd, Ystoriau Saint Greal; Coleg yr Iesu 57, â Llyfr Blegywryd; llyfr sydd bellach yn Philadelphia ag Ystoria Dared a Brut y Brenhinedd; a rhannau o Lyfr Coch Hergest. Yn llyfr Philadelphia mae’n enwi ei hun a’i feistr: fe’i hysgrifennwyd gan Hywel Fychan fab Hywel Goch o Fuellt, ‘o arch a gorchymyn ei feistr, Hopcyn fab Tomas fab Einion’.[[cite:bk3-talgarth-tei]]",
    "Awgrymodd D. Simon Evans yn 1959 i Hywel ysgrifennu’r llyfr hwn a Llyfr Coch Hergest ill dau i Hopcyn, ffydd y naill yn llenwi’r lle a adawodd y llall. Mae gweddïau Lladin ynddo’n enwi ‘Rhys fab Tomas’, brawd Hopcyn efallai.[[cite:bk3-talgarth-tei]]",
    "## Llyfr mewn tri lle",
    "Nid arhosodd Llyfr Coch Talgarth yn gyfan. Mae dau o’i gasgliadau, â rhan o Ystoria Lucidar, bellach yn rhan o Peniarth 12, ac mae ei gasgliad olaf, â diwedd Gwyrthiau Mair a chopi o Fonedd y Saint, wedi’i rwymo mewn llawysgrif yng Nghaerdydd. Ymhlith y testunau sy’n dal ynddo mae Buchedd Beuno Sant, Purdan Padrig, Efengyl Nicodemus, Cynghorau Catwn a llyfr i ddeall breuddwydion.[[cite:bk3-talgarth-tei]]",
    "## O Moses Williams i Aberystwyth",
    "Pan fu farw Moses Williams yn 1742 gwerthwyd ei lawysgrifau Cymraeg i’r mathemategydd William Jones, a’u gadawodd yn 1749 i’w ddisgybl, ail iarll Macclesfield. Arhosodd y llyfr yng nghastell Shirburn, lle cafodd y rhif Shirburn E 58, nes i Syr John Williams ei brynu yn 1899, ac yn 1909 rhoddodd ef gyda’i holl gasgliad mawr i Lyfrgell Genedlaethol Cymru. Mae pob gair ohono wedi’i drawsgrifio i brosiect Rhyddiaith Gymraeg 1300–1425 ym Mhrifysgol Caerdydd.[[cite:bk3-talgarth-tei]]",
])

ADD["jesus-20"] = dict(en=[
    "## The book itself",
    "J. Gwenogvryn Evans described it in his Report on Manuscripts in the Welsh Language: seventy leaves of vellum, only about five and a half inches by three and a half, strongly bound between boards of oak. Some leaves are rubbed and hard to read, and there are gaps in the middle. Copies of it were made long ago, one of them in Peniarth 120.[[cite:bk3-evans-jesus]]",
    "It opens with poetry: sets of englynion that are also in the Red Book of Hergest, among them the Gorwynion and the Gnodau, and englynion of things heard and of proverbs. Then come a fragment of the Romance of Owain and Luned, the Lady of the Fountain, and a description of the appearance of Christ. Daniel Huws named it among the few books in which early Welsh poetry is part of the main text.[[cite:bk3-evans-jesus,bk3-huws-five]]",
    "## Trusted by the historians",
    "J. E. Lloyd leaned on its family trees. For the children of Brychan, twelve sons and twenty-four daughters, he followed its figures, and for the parents of Merfyn Frych, the king of Gwynedd who came ‘from the land of Manaw’, he preferred its account, which agrees with the oldest Welsh genealogies in the Harleian manuscript, to the one more commonly told.[[cite:bk3-lloyd-brychan]]",
    "Peter Bartrum printed its genealogies in his Early Welsh Genealogical Tracts, and his Welsh Classical Dictionary turns to them again and again for the kings and saints of early Wales.[[cite:bk3-wcd-jc20,g44-mj-j20gen]]",
], cy=[
    "## Y llyfr ei hun",
    "Disgrifiodd J. Gwenogvryn Evans ef yn ei Report on Manuscripts in the Welsh Language: saith deg o ddail memrwn, dim ond tua phum modfedd a hanner wrth dair a hanner, wedi’u rhwymo’n gadarn rhwng byrddau derw. Mae rhai dail wedi’u rhwbio ac yn anodd eu darllen, ac mae bylchau yn y canol. Gwnaed copïau ohono ers talwm, un ohonynt yn Peniarth 120.[[cite:bk3-evans-jesus]]",
    "Mae’n agor â barddoniaeth: cyfresi o englynion sydd hefyd yn Llyfr Coch Hergest, yn eu plith y Gorwynion a’r Gnodau, ac englynion y clywed ac englynion diarhebion. Yna daw darn o Ramant Owain a Luned, Iarlles y Ffynnon, a disgrifiad o bryd a gwedd Crist. Enwodd Daniel Huws ef ymhlith yr ychydig lyfrau lle mae hen farddoniaeth Gymraeg yn rhan o’r prif destun.[[cite:bk3-evans-jesus,bk3-huws-five]]",
    "## Ymddiriedaeth yr haneswyr",
    "Pwysai J. E. Lloyd ar ei achau. Am blant Brychan, deuddeg mab a phedair merch ar hugain, dilynodd ei ffigurau, ac am rieni Merfyn Frych, brenin Gwynedd a ddaeth ‘o dir Manaw’, roedd yn well ganddo ei gyfrif ef, sy’n cytuno â’r achau Cymreig hynaf yn llawysgrif Harley, na’r un a adroddir yn amlach.[[cite:bk3-lloyd-brychan]]",
    "Argraffodd Peter Bartrum ei achau yn ei Early Welsh Genealogical Tracts, ac mae ei Welsh Classical Dictionary yn troi atynt dro ar ôl tro am frenhinoedd a saint Cymru gynnar.[[cite:bk3-wcd-jc20,g44-mj-j20gen]]",
])

ADD["myddfai"] = dict(en=[
    "## A third book at Jesus College",
    "A third book of the Physicians’ medicine is at Jesus College, Oxford, in Jesus College MS 22. It is a small book of vellum of the late fifteenth century, with a calendar and a medical treatise, and J. Gwenogvryn Evans found that part of its text agrees closely with the Physicians of Myddfai in the Red Book of Hergest, columns 911 to 947.[[cite:bk3-evans-jesus]]",
    "It begins with the roll of the Physicians: Rhiwallon the physician and his sons, Cadwgan, Gruffudd and Einion. Every physician, it says, ought to know this book and keep it well, for fear that his skill should fail him.[[cite:bk3-evans-jesus]]",
    "## The book of 1861",
    "The edition of 1861, The Physicians of Myddvai, was printed at Llandovery for the Welsh Manuscripts Society, with John Williams ab Ithel and John Pughe among its makers. It was drawn from old manuscripts in the libraries of Jesus College, Oxford, of Llanover and of Tonn, with an English translation and the story of the lady of Llyn y Fan, and it runs to almost five hundred pages.[[cite:bk3-pughe-1861]]",
    "## Lewis Morris",
    "The British Library’s book once belonged to Lewis Morris of Anglesey, one of the foremost benefactors of his people. By the middle of the eighteenth century he was the highest authority on the Welsh language, and many volumes of his own manuscripts are now in the British Library and the National Library of Wales.[[cite:pt-lmorris-dwb,bl-14912]]",
], cy=[
    "## Trydydd llyfr yng Ngholeg yr Iesu",
    "Mae trydydd llyfr o feddyginiaeth y Meddygon yng Ngholeg yr Iesu, Rhydychen, yn llawysgrif Coleg yr Iesu 22. Llyfr bach o femrwn ydyw o ddiwedd y bymthegfed ganrif, â chalendr a thraethawd meddygol, a chafodd J. Gwenogvryn Evans fod rhan o’i destun yn cytuno’n agos â Meddygon Myddfai yn Llyfr Coch Hergest, colofnau 911 i 947.[[cite:bk3-evans-jesus]]",
    "Mae’n dechrau â rhôl y Meddygon: Rhiwallon feddyg a’i feibion, Cadwgan, Gruffudd ac Einion. Dylai pob meddyg, meddai, adnabod y llyfr hwn a’i gadw’n dda, rhag ofn i’w gelfyddyd ballu.[[cite:bk3-evans-jesus]]",
    "## Llyfr 1861",
    "Argraffwyd argraffiad 1861, The Physicians of Myddvai, yn Llanymddyfri i Gymdeithas y Llawysgrifau Cymreig, gyda John Williams ab Ithel a John Pughe ymhlith ei wneuthurwyr. Fe’i tynnwyd o hen lawysgrifau yn llyfrgelloedd Coleg yr Iesu, Rhydychen, Llanofer a’r Ton, gyda chyfieithiad Saesneg a hanes y wraig o Lyn y Fan, ac mae’n cyrraedd bron i bum can tudalen.[[cite:bk3-pughe-1861]]",
    "## Lewis Morris",
    "Bu llyfr y Llyfrgell Brydeinig unwaith yn eiddo i Lewis Morris o Fôn, un o gymwynaswyr pennaf ei bobl. Erbyn canol y ddeunawfed ganrif ef oedd yr awdurdod uchaf ar yr iaith Gymraeg, ac mae llawer cyfrol o’i lawysgrifau ei hun bellach yn y Llyfrgell Brydeinig a Llyfrgell Genedlaethol Cymru.[[cite:pt-lmorris-dwb,bl-14912]]",
])

ADD["testament"] = dict(en=[
    "## What the law ordered",
    "The Act of 1563 laid the work on the bishops of Hereford, St Davids, St Asaph, Bangor and Llandaff: they were to see that the whole Bible and the service were put into ‘the British or Welsh tongue’. The parishioners were to pay half the cost of the books and the parson the other half, and any bishop who failed would be fined. Until the translation was ready, the Articles of the faith, the Ten Commandments and the Litany were to be read in Welsh at least once a week.[[cite:bk3-bowen-statutes]]",
    "The Act itself said that English was not understood by most of the people of Wales. Ivor Bowen, who edited the statutes of Wales, called it the most interesting and important result of the laws of 1562 for Wales, and wrote that the real Reformation in Wales began with it.[[cite:bk3-bowen-statutes]]",
    "## The bishop of Abergwili",
    "Richard Davies had lived in exile at Frankfurt in the reign of Mary. As bishop of St Davids he kept learning and hospitality at his palace and was a generous patron of poets, and Archbishop Parker gave him the books from Joshua to 2 Samuel to translate for the Bishops’ Bible of 1568.[[cite:pt-davies-dwb]]",
    "## The crown of Salesbury’s work",
    "The editors of Salesbury’s English and Welsh dictionary of 1547, published online by Taylor Editions at Oxford, call the New Testament of 1567 the high point of his career, the work of a man who longed to bring the riches of learning to Wales in a new Europe.[[cite:bk3-taylor-salesbury]]",
], cy=[
    "## Beth a orchmynnodd y gyfraith",
    "Gosododd Deddf 1563 y gwaith ar esgobion Henffordd, Tyddewi, Llanelwy, Bangor a Llandaf: roeddent i sicrhau troi’r Beibl cyfan a’r gwasanaeth i’r ‘iaith Frytaneg neu Gymraeg’. Roedd y plwyfolion i dalu hanner cost y llyfrau a’r offeiriad yr hanner arall, a dirwyid unrhyw esgob a fethai. Nes bod y cyfieithiad yn barod, roedd Erthyglau’r ffydd, y Deg Gorchymyn a’r Litani i’w darllen yn Gymraeg o leiaf unwaith yr wythnos.[[cite:bk3-bowen-statutes]]",
    "Dywedai’r Ddeddf ei hun nad oedd y rhan fwyaf o bobl Cymru’n deall Saesneg. Galwodd Ivor Bowen, a olygodd statudau Cymru, hi yn ganlyniad mwyaf diddorol a phwysig deddfau 1562 i Gymru, ac ysgrifennodd mai gyda hi y dechreuodd y Diwygiad go iawn yng Nghymru.[[cite:bk3-bowen-statutes]]",
    "## Esgob Abergwili",
    "Bu Richard Davies yn alltud yn Frankfurt yn nheyrnasiad Mari. Fel esgob Tyddewi cadwai ddysg a lletygarwch yn ei balas ac roedd yn noddwr hael i’r beirdd, a rhoddodd yr Archesgob Parker iddo’r llyfrau o Josua i 2 Samuel i’w cyfieithu i Feibl yr Esgobion yn 1568.[[cite:pt-davies-dwb]]",
    "## Coron gwaith Salesbury",
    "Mae golygyddion geiriadur Saesneg a Chymraeg Salesbury o 1547, a gyhoeddwyd ar-lein gan Taylor Editions yn Rhydychen, yn galw Testament Newydd 1567 yn uchafbwynt ei yrfa, gwaith gŵr a hiraethai am ddwyn cyfoeth dysg i Gymru mewn Ewrop newydd.[[cite:bk3-taylor-salesbury]]",
])

ADD["de-trinitate"] = dict(en=[
    "## Copied for his father",
    "Ieuan copied the book at his father’s request, and he wrote his poem on its fly-leaves while he was at work on it, between 1085 and 1091. J. E. Lloyd valued it for two reasons: it shows how wide the studies of Sulien’s school were, and its hand is a fine example of Welsh writing just before the coming of the Normans changed it.[[cite:bk3-lloyd-sulien]]",
    "Daniel Huws wrote that excellent Insular script was still being written at Llanbadarn Fawr about 1100.[[cite:bk3-huws-five]]",
    "## Sulien’s journey",
    "Ieuan’s poem tells that Sulien set out to study in Ireland but was driven by contrary winds to Scotland, where he studied for five years, before he reached Ireland and stayed there for many years more. He came home to Ceredigion, won great fame as a teacher, and made the education of his four sons, Rhygyfarch, Arthen, Daniel and Ieuan, his special care.[[cite:bk3-lloyd-sulien,pk-sulien-dwb]]",
    "## Ieuan, archpriest of Llanbadarn",
    "From the same school came the Psalter now at Trinity College, Dublin, written by a scribe named Ithael and illuminated by Ieuan. Ieuan died on 30 March 1137, and the chronicle that tells of his death calls him archpriest of Llanbadarn and ‘wisest of the wise’.[[cite:bk3-lloyd-sulien]]",
    "At Llanbadarn Fawr, where Sulien’s family taught, the great church of Saint Padarn that stands today was built in the thirteenth century.[[cite:lp-llanbadarn-coflein,pk-sulien-dwb]]",
], cy=[
    "## Ei gopïo i’w dad",
    "Copïodd Ieuan y llyfr ar gais ei dad, ac ysgrifennodd ei gerdd ar ei ddail rhydd tra oedd wrth y gwaith, rhwng 1085 a 1091. Gwerthfawrogai J. E. Lloyd ef am ddau reswm: mae’n dangos mor eang oedd astudiaethau ysgol Sulien, ac mae ei law yn enghraifft gain o ysgrifen Gymreig ychydig cyn i ddyfodiad y Normaniaid ei newid.[[cite:bk3-lloyd-sulien]]",
    "Ysgrifennodd Daniel Huws fod llaw Ynysig ragorol yn dal i gael ei hysgrifennu yn Llanbadarn Fawr tua 1100.[[cite:bk3-huws-five]]",
    "## Taith Sulien",
    "Mae cerdd Ieuan yn adrodd i Sulien gychwyn i astudio yn Iwerddon ond iddo gael ei yrru gan wyntoedd croes i’r Alban, lle bu’n astudio am bum mlynedd, cyn cyrraedd Iwerddon ac aros yno am flynyddoedd lawer eto. Daeth adref i Geredigion, enillodd fri mawr fel athro, a rhoddodd ofal arbennig i addysg ei bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan.[[cite:bk3-lloyd-sulien,pk-sulien-dwb]]",
    "## Ieuan, archoffeiriad Llanbadarn",
    "O’r un ysgol y daeth y Sallwyr sydd bellach yng Ngholeg y Drindod, Dulyn, a ysgrifennwyd gan gopïydd o’r enw Ithael ac a addurnwyd gan Ieuan. Bu farw Ieuan ar 30 Mawrth 1137, ac mae’r cronicl sy’n sôn am ei farw yn ei alw’n archoffeiriad Llanbadarn ac yn ‘ddoethaf o’r doethion’.[[cite:bk3-lloyd-sulien]]",
    "Yn Llanbadarn Fawr, lle bu teulu Sulien yn dysgu, codwyd eglwys fawr Sant Padarn sy’n sefyll heddiw yn y drydedd ganrif ar ddeg.[[cite:lp-llanbadarn-coflein,pk-sulien-dwb]]",
])

ADD["drych"] = dict(en=[
    "## Edition after edition",
    "Its success was greater than its author could have hoped. Five editions appeared in the eighteenth century, from the first at Shrewsbury in 1716 and the second, printed there by Thomas Durston in 1740, to three at Oswestry in the 1790s, and fourteen more followed in the nineteenth, from Merthyr, Carmarthen, Trefriw, Llanidloes and Caernarfon. In 1834 it was put into English in America by the Revd George Roberts, as A View of the Primitive Ages.[[cite:bk3-drych-1902]]",
    "## Why readers loved it",
    "Samuel J. Evans, who edited the 1740 text in 1902, explained its hold on its readers. Theophilus Evans gave his authorities with scrupulous care; he dealt in details, not vague generalities; and he gave the very words of the chief actors in the great national drama. Above all there was his style, which fascinates the reader and makes him read and read again: his countrymen, wrote Samuel Evans, have proclaimed him without a peer among Welsh writers.[[cite:bk3-drych-1902]]",
    "The second part of the book tells of the preaching of the Gospel and of the early Church in Britain, its government and its sacraments.[[cite:bk3-drych-1902]]",
    "Samuel Evans reprinted the 1740 text letter for letter, as the second of a series of Welsh prose classics for the Guild of Graduates of the University of Wales.[[cite:bk3-drych-1902]]",
], cy=[
    "## Argraffiad ar ôl argraffiad",
    "Bu ei lwyddiant yn fwy nag y gallai’r awdur fod wedi’i obeithio. Ymddangosodd pum argraffiad yn y ddeunawfed ganrif, o’r cyntaf yn Amwythig yn 1716 a’r ail, a argraffwyd yno gan Thomas Durston yn 1740, i dri yng Nghroesoswallt yn y 1790au, a dilynodd pedwar ar ddeg arall yn y bedwaredd ganrif ar bymtheg, o Ferthyr, Caerfyrddin, Trefriw, Llanidloes a Chaernarfon. Yn 1834 fe’i troswyd i’r Saesneg yn America gan y Parchedig George Roberts, fel A View of the Primitive Ages.[[cite:bk3-drych-1902]]",
    "## Pam y’i carwyd",
    "Esboniodd Samuel J. Evans, a olygodd destun 1740 yn 1902, ei afael ar ei ddarllenwyr. Rhoddai Theophilus Evans ei awdurdodau â gofal manwl; ymdriniai â manylion, nid â chyffredinolion niwlog; a rhoddai union eiriau prif actorion y ddrama genedlaethol fawr. Yn anad dim roedd ei arddull, sy’n swyno’r darllenydd a’i gymell i ddarllen a darllen eto: cyhoeddodd ei gydwladwyr, meddai Samuel Evans, nad oes ei debyg ymhlith llenorion Cymru.[[cite:bk3-drych-1902]]",
    "Mae ail ran y llyfr yn adrodd am bregethu’r Efengyl ac am yr Eglwys fore ym Mhrydain, ei llywodraeth a’i sacramentau.[[cite:bk3-drych-1902]]",
    "Adargraffodd Samuel Evans destun 1740 lythyren am lythyren, yn ail mewn cyfres o glasuron rhyddiaith Gymraeg i Urdd y Graddedigion, Prifysgol Cymru.[[cite:bk3-drych-1902]]",
])

ADD["gwyn-hergest"] = dict(en=[
    "## The poems of Dafydd ap Gwilym",
    "Dafydd Johnston, editor of the poems of Dafydd ap Gwilym, has worked out from the copies what the lost book held. It was a large book of vellum with a varied collection of poetry and prose. Lewys Glyn Cothi wrote four of his own poems in it, among them poems to Tomas Fychan of Hergest and his son Watcyn Fychan that can be dated after 1469, and it was probably Watcyn who had Dafydd’s poems written into it, in the 1470s or 1480s.[[cite:bk3-johnston-dg]]",
    "The White Book held thirty-eight poems by Dafydd ap Gwilym. John Davies of Mallwyd copied twenty-seven of them in full and noted the readings of eleven more, and his copy keeps their order; twenty-three were copied again in the seventeenth century. It was one of the great books of south-east Wales (Gwent and Morgannwg), where most of the copying of Dafydd’s poems was done in the second half of the fifteenth century.[[cite:bk3-johnston-dg]]",
    "## In the printed laws",
    "Its law was not wholly lost either. Aneurin Owen printed passages from the White Book of Hergest, marked D, in his great edition of the Welsh laws.[[cite:bk3-owen-laws]]",
], cy=[
    "## Cerddi Dafydd ap Gwilym",
    "Mae Dafydd Johnston, golygydd cerddi Dafydd ap Gwilym, wedi gweithio allan o’r copïau beth oedd yn y llyfr coll. Llyfr mawr o femrwn ydoedd ac ynddo gasgliad amrywiol o farddoniaeth a rhyddiaith. Ysgrifennodd Lewys Glyn Cothi bedair o’i gerddi ei hun ynddo, yn eu plith gerddi i Domas Fychan o Hergest a’i fab Watcyn Fychan y gellir eu dyddio wedi 1469, a Watcyn, mae’n debyg, a barodd ysgrifennu cerddi Dafydd ynddo, yn y 1470au neu’r 1480au.[[cite:bk3-johnston-dg]]",
    "Roedd tri deg wyth o gerddi Dafydd ap Gwilym yn y Llyfr Gwyn. Copïodd John Davies o Fallwyd ddau ddeg saith ohonynt yn llawn a nodi darlleniadau un ar ddeg arall, ac mae ei gopi’n cadw eu trefn; copïwyd dau ddeg tri eto yn yr ail ganrif ar bymtheg. Roedd yn un o lyfrau mawr de-ddwyrain Cymru (Gwent a Morgannwg), lle gwnaed y rhan fwyaf o’r gwaith o gopïo cerddi Dafydd yn ail hanner y bymthegfed ganrif.[[cite:bk3-johnston-dg]]",
    "## Yn y gyfraith brintiedig",
    "Ni chollwyd ei gyfraith yn llwyr chwaith. Argraffodd Aneurin Owen ddarnau o Lyfr Gwyn Hergest, wedi’u marcio’n D, yn ei argraffiad mawr o gyfreithiau Cymru.[[cite:bk3-owen-laws]]",
])

ADD["juvencus"] = dict(en=[
    "## The first written Welsh",
    "Daniel Huws set the Juvencus in its place in the story of written Welsh. The earliest Welsh in any manuscript is probably the notes in the margins of the Lichfield Gospels, of about 800. The earliest Welsh poetry in manuscript is here, in the two series of englynion added in the late ninth or early tenth century, and for over three hundred years after them, he wrote, the manuscripts have nothing more substantial to offer.[[cite:bk3-huws-five]]",
    "## Ifor Williams and the saga englynion",
    "Sir Ifor Williams, who interpreted the Juvencus englynion, believed that the old saga englynion, like those of Llywarch Hen, are what remain of stories told partly in verse and partly in prose and kept alive by memory. He set out the idea in his John Rhŷs Memorial Lecture to the British Academy in 1933.[[cite:bk3-ifor-dwb]]",
    "## Learning in the monasteries",
    "For J. E. Lloyd, books like this showed that learning did not die in the monasteries of Wales. Their Welsh notes on Juvencus, Ovid and Martianus Capella prove that the monks’ studies ranged far beyond the Scriptures.[[cite:bk3-lloyd-glosses]]",
], cy=[
    "## Y Gymraeg ysgrifenedig gyntaf",
    "Gosododd Daniel Huws y Juvencus yn ei le yn hanes y Gymraeg ysgrifenedig. Y Gymraeg gynharaf mewn unrhyw lawysgrif, mae’n debyg, yw’r nodiadau ar ymylon Efengylau Caerlwytgoed, o tua 800. Mae’r farddoniaeth Gymraeg gynharaf mewn llawysgrif yma, yn y ddwy gyfres o englynion a ychwanegwyd ar ddiwedd y nawfed ganrif neu ddechrau’r ddegfed, ac am dros dri chan mlynedd ar eu hôl, meddai, nid oes gan y llawysgrifau ddim mwy sylweddol i’w gynnig.[[cite:bk3-huws-five]]",
    "## Ifor Williams ac englynion y sagâu",
    "Credai Syr Ifor Williams, a ddehonglodd englynion y Juvencus, mai’r hyn sy’n weddill o storïau a adroddid rhan ar gân a rhan ar ryddiaith, ac a gadwyd yn fyw ar y cof, yw hen englynion y sagâu, fel rhai Llywarch Hen. Cyflwynodd y syniad yn ei Ddarlith Goffa John Rhŷs i’r Academi Brydeinig yn 1933.[[cite:bk3-ifor-dwb]]",
    "## Dysg yn y mynachlogydd",
    "I J. E. Lloyd, dangosai llyfrau fel hwn na bu farw dysg ym mynachlogydd Cymru. Mae eu nodiadau Cymraeg ar Juvencus, Ofydd a Martianus Capella yn profi bod astudiaethau’r mynaich yn crwydro ymhell y tu hwnt i’r Ysgrythur.[[cite:bk3-lloyd-glosses]]",
])
