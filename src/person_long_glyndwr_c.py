"""The fuller person pages of Glyndŵr’s Wales (1282 to 1485), part three: Rhys ap Maredudd of Dryslwyn (died 1292), Sir
Gruffudd Llwyd (died 1335) and Gruffudd Young, Owain Glyndŵr’s chancellor (about 1370 to about 1435), from the Dictionary
of Welsh Biography research of 23 November 2026 (_research/day1/). Same format as src/person_long.py; their P(...)
entries are in src/people2j.py. House rules (EDITORIAL.md): nothing negative about the figures of Welsh history; a Welshman
who served the English crown is told respectfully, without blame either way.

Sources: the three Dictionary articles (new keys, prefix d1r-), and chips already checked by earlier threads and kept in
other files: Morris's Welsh Wars of Edward I (dn-morris-*, b3g-morris-*), Cadw and Coflein records, the Myvyrian text of
Bleddyn Fardd (gg-myv), the Owain Glyndŵr Society, Bradley's Owen Glyndwr and the Pennal Letter translations. Rhys's page
is written in its own words; his rising has its own page (event-the-rising-of-rhys-ap-maredudd.html).
Left out for lack of a source: Rhys's and Gruffudd Llwyd's birth years, the poems to Gruffudd Llwyd, Gruffudd Young's
burial place, and (as not to the point) the Dictionary's remarks on Young's birth and on Bishop Byford.
"""
from refs import P, B, JOHN_DAVIES, R_R_DAVIES_AGE, ADAM_USK
from refs2 import LLOYD, REVOLT, DWB
from person_long_common import src

CITES, LONG = {}, {}


def _dwb(key, title, author, year, note_en, note_cy, url, url_cy):
    CITES[key] = src("Dictionary of Welsh Biography", "Y Bywgraffiadur", title,
                     f"{author}, Dictionary of Welsh Biography, National Library of Wales, {year}",
                     f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, {year}",
                     note_en, note_cy, url=url, lang=None)
    CITES[key]["url_cy"] = url_cy


_dwb("d1r-rhys-dwb", "RHYS ap MAREDUDD (died 1292), lord of Dryslwyn in Ystrad Tywi", "R. T. Jenkins", 1959,
     "Son of Maredudd son of Rhys Gryg; he submitted to Edward in 1277, giving up Dinefwr and keeping Dryslwyn; in 1282 "
     "Llywelyn ap Gruffudd put forward grievances on his behalf against the royal officers in west Wales, but Rhys stayed "
     "out of the war and helped the king, joining the attack on Llanbadarn and patrolling Ceredigion; after 1283 he was "
     "‘dominus de Estretewy’ with the homage of the Welsh lords of north Carmarthenshire; in 1285 he married Ada de Hastings "
     "and received Newcastle Emlyn; irked by the shire officials and at feud with the Giffards of Is Cennen, he rose on "
     "8 June 1287, overran Is Cennen and raided as far as Llanbadarn; Dryslwyn was taken about 5 September and Newcastle "
     "Emlyn on 20 January 1288; in 1289 a writ feared he would escape to Ireland, and Gilbert of Gloucester was suspected "
     "of helping him; he was caught and put to death at York in 1292. Its sources note that the Brut in Peniarth MS 20, "
     "under 1290, says he was betrayed by his own men in the woods of the commote of Mallaen, and it names Ralph A. "
     "Griffiths, ‘The revolt of Rhys ap Maredudd, 1287–88’, Welsh History Review 3 (1966), for further reading.",
     "Mab Maredudd fab Rhys Gryg; ildiodd i Edward yn 1277, gan roi’r gorau i Ddinefwr a chadw Dryslwyn; yn 1282 dug "
     "Llywelyn ap Gruffudd gwynion ar ei ran yn erbyn swyddogion y brenin yng ngorllewin Cymru, ond cadwodd Rhys allan o’r "
     "rhyfel a chynorthwyo’r brenin, gan ymuno â’r ymosodiad ar Lanbadarn a gwylio Ceredigion; wedi 1283 roedd yn ‘dominus "
     "de Estretewy’ gyda gwrogaeth arglwyddi Cymreig gogledd Sir Gaerfyrddin; yn 1285 priododd Ada de Hastings a chael "
     "Castellnewydd Emlyn; wedi ei flino gan swyddogion y sir ac mewn cynnen â theulu Giffard o Is Cennen, cododd ar 8 "
     "Mehefin 1287, goresgyn Is Cennen ac anrheithio cyn belled â Llanbadarn; cipiwyd Dryslwyn tua 5 Medi a Chastellnewydd "
     "Emlyn ar 20 Ionawr 1288; yn 1289 ofnai gwrit y byddai’n dianc i Iwerddon, a drwgdybid Gilbert o Gaerloyw o’i helpu; "
     "daliwyd ef a’i ddienyddio yn Efrog yn 1292. Noda ei ffynonellau fod y Brut yn llawysgrif Peniarth 20, dan 1290, yn "
     "dweud iddo gael ei fradychu gan ei wŷr ei hun yng nghoedwigoedd cwmwd Mallaen, ac mae’n enwi erthygl Ralph A. "
     "Griffiths yng Nghylchgrawn Hanes Cymru 3 (1966) i’w darllen ymhellach.",
     "https://biography.wales/article/s1-RHYS-APM-1291", "https://bywgraffiadur.cymru/article/c3-RHYS-APM-1291")

_dwb("d1r-gllwyd-dwb", "GRUFFYDD LLWYD, Sir, or GRUFFYDD ap RHYS ap GRUFFYDD ab EDNYFED (died 1335)", "J. Goronwy Edwards", 1959,
     "Great-grandson of Ednyfed Fychan, seneschal of Llywelyn ab Iorwerth; called in the pedigrees lord of Tregarnedd in "
     "Anglesey and of Dinorwig, with lands at Twynan in north Denbighshire, Llansadwrn and Llanrhystud; Tregarnedd and the "
     "Denbigh lands came from his father Rhys ap Gruffudd (died early 1284) and Llanrhystud from his uncle Sir Hywel ap "
     "Gruffudd, who died at ‘the bridge of Anglesey’ in November 1282; his father and uncle served Edward I in the war of "
     "1282–4; he joined Queen Eleanor’s household and in 1283 became a yeoman of the king’s household; already a knight, he "
     "did homage in 1301 to Edward of Caernarfon as prince of Wales and joined his household; from 1297 to 1314 he raised "
     "Welsh troops for Flanders and Scotland and served in both; the first Welshman to serve widely as sheriff in North "
     "Wales (Caernarfonshire 1301–5 and 1308–10, Anglesey 1305–6, Merioneth 1314–16 and 1321–7) and forester of North Wales "
     "1307–17; in January 1322, on Edward II’s orders, he took the castles of Holt, Welshpool and Mortimer’s Chirk, and the "
     "Mortimers submitted; tradition misread this as a revolt, but he acted for the king; in 1327 he kept away from the "
     "parliament that saw Edward’s fall; he died shortly before 12 July 1335; his heir was his son Ieuan, and the pedigrees "
     "give him seven daughters by his wife Gwenllian, daughter of Cynan ap Maredudd; ten years after his death he was still "
     "spoken of in North Wales as ‘a man of the court’.",
     "Gorwyr Ednyfed Fychan, distain Llywelyn ab Iorwerth; geilw’r achau ef yn arglwydd Tregarnedd ym Môn a Dinorwig, gyda "
     "thiroedd yn Nhwynan yng ngogledd sir Ddinbych, Llansadwrn a Llanrhystud; daeth Tregarnedd a thiroedd Dinbych gan ei "
     "dad Rhys ap Gruffudd (bu farw yn gynnar yn 1284) a Llanrhystud gan ei ewythr Syr Hywel ap Gruffudd, a fu farw ar ‘bont "
     "Môn’ ym mis Tachwedd 1282; gwasanaethodd ei dad a’i ewythr Edward I yn rhyfel 1282–4; ymunodd â llys y frenhines "
     "Eleanor ac yn 1283 daeth yn iwmon yn llys y brenin; ac yntau eisoes yn farchog, talodd wrogaeth yn 1301 i Edward o "
     "Gaernarfon fel tywysog Cymru ac ymuno â’i lys; o 1297 hyd 1314 cododd filwyr Cymreig i Fflandrys a’r Alban a "
     "gwasanaethu yn y ddwy; y Cymro cyntaf i wasanaethu’n helaeth yn siryf yng Ngogledd Cymru (Sir Gaernarfon 1301–5 a "
     "1308–10, Môn 1305–6, Meirionnydd 1314–16 a 1321–7) a fforestydd Gogledd Cymru 1307–17; ym mis Ionawr 1322, ar "
     "orchymyn Edward II, cipiodd gestyll yr Holt, y Trallwng a’r Waun, castell Mortimer, ac ymostyngodd y Mortimeriaid; "
     "camddeallodd traddodiad hyn fel gwrthryfel, ond gweithredai dros y brenin; yn 1327 cadwodd draw o’r senedd a welodd "
     "gwymp Edward; bu farw ychydig cyn 12 Gorffennaf 1335; ei etifedd oedd ei fab Ieuan, ac mae’r achau’n rhoi iddo saith "
     "merch o’i wraig Gwenllian, merch Cynan ap Maredudd; ddeng mlynedd wedi ei farw soniwyd amdano o hyd yng Ngogledd "
     "Cymru fel ‘gŵr y llys’.",
     "https://biography.wales/article/s-GRUF-LLW-1335", "https://bywgraffiadur.cymru/article/s-GRUF-LLW-1335")

_dwb("d1r-young-dwb", "YOUNG, GRUFFYDD (c. 1370 – c. 1435), cleric, and supporter of Owain Glyndŵr", "Glyn Roberts", 1959,
     "He won the favour of Anne of Bohemia, queen of Richard II, and between 1391 and 1403 held many church livings in the "
     "dioceses of Bangor and St Davids: Llanynys, Llanbadarn Fawr, and the prebends of Garthbrengi, Boughrood, Lampeter and "
     "Bangor; he was vicar-general of St Davids and archdeacon of Merioneth; about 1403 he joined Owain Glyndŵr and became "
     "his chancellor, and in 1404 he was in Paris with John Trevor treating for an alliance with Charles VI; he was "
     "probably the author of the ‘Pennal policy’, by which the Welsh church was to turn from Rome to Benedict XIII of "
     "Avignon; in February 1407 he was provided to the see of Bangor and in April 1407 moved to St Davids, which that "
     "policy meant to be the metropolitan see of Wales; he kept in touch with Owain to the end; when the Council of "
     "Constance ended the schism with the election of Martin V in 1417 he left the Avignon allegiance; Martin made him "
     "bishop of Ross in 1418, and in 1423 he was moved to the see of Hippo ‘in partibus infidelium’, holding livings in the "
     "provinces of Reims and Tours; he still called himself bishop of Ross in 1430 and was alive in 1432.",
     "Enillodd ffafr Anne o Bohemia, brenhines Richard II, a rhwng 1391 a 1403 daliodd lawer o fywiolaethau yn esgobaethau "
     "Bangor a Thyddewi: Llanynys, Llanbadarn Fawr, a phrebendau Garthbrengi, Bochrwyd, Llanbedr Pont Steffan a Bangor; bu’n "
     "ficer cyffredinol Tyddewi ac yn archddiacon Meirionnydd; tua 1403 ymunodd ag Owain Glyndŵr a dod yn ganghellor iddo, "
     "ac yn 1404 roedd ym Mharis gyda John Trefor yn trefnu cynghrair â Siarl VI; ef, mae’n debyg, a luniodd ‘bolisi "
     "Pennal’, a fyddai’n troi eglwys Cymru o Rufain at Bened XIII yn Avignon; ym mis Chwefror 1407 cafodd esgobaeth Bangor "
     "ac ym mis Ebrill 1407 symudodd i Dyddewi, a fwriadai’r polisi hwnnw’n fam-esgobaeth Cymru; cadwodd mewn cysylltiad ag "
     "Owain hyd y diwedd; pan ddaeth cyngor Constance â’r sism i ben gydag ethol Martin V yn 1417 gadawodd ochr Avignon; "
     "gwnaeth Martin ef yn esgob Ross yn 1418, ac yn 1423 symudwyd ef i esgobaeth Hippo ‘in partibus infidelium’, gan ddal "
     "bywiolaethau yn nhaleithiau Reims a Tours; galwai ei hun yn esgob Ross o hyd yn 1430 ac roedd yn fyw yn 1432.",
     "https://biography.wales/article/s-YOUN-GRU-1370", "https://bywgraffiadur.cymru/article/s-YOUN-GRU-1370")

MORRIS = (B, "J. E. Morris", "The Welsh Wars of Edward I", "Clarendon Press, Oxford, 1901",
          "The war of 1287 from the pay rolls and letters, with the sieges of Dryslwyn and Emlyn.",
          "Rhyfel 1287 o’r rholiau tâl a’r llythyrau, gyda gwarchaeau Dryslwyn ac Emlyn.")
GRIFFITHS = (P, "Ralph A. Griffiths", "The revolt of Rhys ap Maredudd, 1287–88", "Welsh History Review 3, no. 2 (1966), pp. 121–143",
             "The fullest modern study of Rhys’s rising.", "Yr astudiaeth fodern lawnaf o wrthryfel Rhys.")
MYV = (P, "Owen Jones, Edward Williams and William Owen Pughe (eds)", "The Myvyrian Archaiology of Wales", "second edition, Denbigh, 1870",
       "Prints Bleddyn Fardd’s awdl to Rhys ap Maredudd.", "Yn argraffu awdl Bleddyn Fardd i Rys ap Maredudd.")
EDWARDS_EHR = (P, "J. Goronwy Edwards", "Sir Gruffydd Llwyd", "English Historical Review 30, no. 120 (October 1915), pp. 589–601",
               "The study that showed from the records what Sir Gruffudd Llwyd did in 1322.",
               "Yr astudiaeth a ddangosodd o’r cofnodion beth a wnaeth Syr Gruffudd Llwyd yn 1322.")
GLENDOWER = (B, "J. E. Lloyd", "Owen Glendower: Owen Glyn Dŵr", "Clarendon Press, 1931",
             "The first full modern life of Owain, with the Pennal policy and its makers.",
             "Y cofiant modern llawn cyntaf i Owain, gyda pholisi Pennal a’i luniwyr.")
WELSH_RECORDS_PARIS = (P, "T. Matthews (ed.)", "Welsh Records in Paris", "Carmarthen, 1910",
                       "The French treaty papers and the Pennal Letter, with translations.",
                       "Papurau’r cytundeb â Ffrainc a Llythyr Pennal, gyda chyfieithiadau.")
BRADLEY = (B, "A. G. Bradley", "Owen Glyndwr and the Last Struggle for Welsh Independence", "G. P. Putnam’s Sons, 1901",
           "Owain’s court, his council and his letters, told from the chronicles and records.",
           "Llys Owain, ei gyngor a’i lythyrau, o’r croniclau a’r cofnodion.")

CITES["hw-edward-rhys-1286"] = src(
    "Edward I to Edmund of Cornwall, 1286", "Edward I at Edmwnd o Gernyw, 1286",
    "Letter close of Edward I to Edmund, earl of Cornwall, keeper of England, 17 September 1286 (14 Edward I)",
    "Edward I; the original sealed letter in Latin, read and translated for this site",
    "Edward I; y llythyr gwreiddiol dan sêl yn Lladin, wedi ei ddarllen a’i gyfieithu i’r wefan hon",
    "Sent from France to the regent: Rhys son of Maredudd has complained that Robert de Tibetot, justice of West Wales, "
    "demands more of him for a custody he holds by the king’s grant than he has had from it; that the justice’s bailiffs "
    "take his men’s goods for unacknowledged debts; that Rhys and his men are made to make good thefts and robberies done in his "
    "land by others, though they did their best to take the thieves; that outsiders, trusting in the justice’s favour, "
    "drive his men from his pastures; and that the justice compels his Welsh men to plead by a law [name unclear on the original], ‘minus juste’. The "
    "king wills that Rhys and his men be protected from every wrong and orders all the grievances corrected without delay.",
    "Anfonwyd o Ffrainc at y rhaglaw: cwynodd Rhys fab Maredudd fod Robert de Tibetot, ustus Gorllewin Cymru, yn mynnu "
    "mwy ganddo am ddalfa a ddaliai drwy rodd y brenin nag a gafodd ohoni; fod beilïaid yr ustus yn cymryd nwyddau ei wŷr "
    "am ddyledion heb eu cydnabod; fod Rhys a’i wŷr yn gorfod talu am ladradau ac ysbeiliadau a wnaed yn ei dir gan eraill, er "
    "iddynt wneud eu gorau i ddal y lladron; fod dieithriaid, gan bwyso ar ffafr yr ustus, yn gyrru ei wŷr o’i borfeydd; a "
    "bod yr ustus yn gorfodi ei wŷr Cymreig i bledio yn ôl cyfraith [enw aneglur ar y gwreiddiol], ‘minus juste’. Mynn y brenin warchod Rhys a’i wŷr rhag "
    "pob cam a gorchymyn unioni’r holl gwynion yn ddi-oed.",
    lang=None)

CITES["hw-cvcr-1287"] = src(
    "Calendar of Welsh Rolls", "Calendr y Rholiau Cymreig",
    "Calendar of Various Chancery Rolls … Welsh Rolls, 1277–1326 (Public Record Office, 1912), p. 306",
    "Public Record Office, 1912", "Swyddfa’r Cofnodion Cyhoeddus, 1912",
    "20 May 1287, Westminster: Ralph de Hengham, John de Cobeham and Roger de Boighull are appointed to hear, with the "
    "suitors of the county court of Carmarthen, the record and process there between the king and Rhys son of Maredudd, "
    "for which he had been put in exigent, and to go to the county court on the Thursday after Trinity.",
    "20 Mai 1287, Westminster: penodi Ralph de Hengham, John de Cobeham a Roger de Boighull i wrando, gyda gwŷr "
    "llys sir Caerfyrddin, gofnod a phroses yr achos yno rhwng y brenin a Rhys fab Maredudd, y gwysiwyd ef dan fygythiad "
    "herwriaeth o’i blegid, ac i fynd i’r llys sir ar y dydd Iau wedi’r Drindod.",
    url="https://archive.org/details/cu31924026113880", lang="en")

LONG["rhys-ap-maredudd"] = dict(
    refs=[MORRIS, GRIFFITHS, MYV, R_R_DAVIES_AGE, JOHN_DAVIES, DWB],
    en=[
        'Rhys ap Maredudd was lord of Dryslwyn, the great castle on its lone hill above the Tywi, and a grandson of Rhys Gryg of the royal house of Deheubarth. Five years after Llywelyn ap Gruffudd fell, he rose in arms against the officers of Edward I, took back the old royal seat of Dinefwr, and kept an army of thousands busy for seven months. Dryslwyn and Emlyn were taken in the end, but Rhys himself stayed free for years. His poet, Bleddyn Fardd, called him the brave dragon of Deheubarth.[[cite:d1r-rhys-dwb,dn-morris-1287,gg-myv]]',
        '|| Name | Rhys ap Maredudd[[cite:d1r-rhys-dwb]]',
        '|| Father | Maredudd ap Rhys Gryg, died 1271[[cite:d1r-rhys-dwb,t3e-lloyd-dryslwyn-1271]]',
        '|| Lord of | Dryslwyn and Ystrad Tywi[[cite:d1r-rhys-dwb]]',
        '|| Wife | Ada de Hastings, married 1285[[cite:d1r-rhys-dwb,b3g-morris-dryslwyn]]',
        '|| His castles | Dryslwyn and Newcastle Emlyn[[cite:d1r-rhys-dwb]]',
        '|| Rose | 8 June 1287[[cite:d1r-rhys-dwb]]',
        '|| Died | York, 1292[[cite:d1r-rhys-dwb]]',
        '## Of the house of Dinefwr',
        'Rhys was the son of Maredudd, son of Rhys Gryg, and so of the line of the Lord Rhys.[[cite:d1r-rhys-dwb]] Gerald of Wales had counted Dinefwr, high above the Tywi, as the royal seat of the princes of South Wales, one of the three royal palaces of Wales.[[cite:g04-gerald-dinevor]]',
        'Rhys Gryg was given Ystrad Tywi in 1216, and in the 1220s he built a new castle at Dryslwyn: a round keep and a walled court with a great hall. In 1233 it passed to his son Maredudd, who added a second hall and a middle ward and made Dryslwyn the centre from which he ruled his lands.[[cite:g05-cadw-dryslwyn]] Maredudd built Newcastle Emlyn too, on the Teifi.[[cite:g03-gatehouse-emlyn]]',
        'Maredudd was a soldier of renown. In 1257 he and Maredudd ab Owain gathered the Welsh of Ceredigion and Ystrad Tywi in the woods round a royal army in the Tywi valley. They harried it for two days and broke it at Cymerau, and the Welsh annals say that more than three thousand fell.[[cite:dn-ac-1257]] Maredudd died at Dryslwyn on 27 July 1271, and Rhys was his heir.[[cite:t3e-lloyd-dryslwyn-1271]]',
        '-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, his father',
        '-> person-rhys-gryg.html | Rhys Gryg, his grandfather',
        '-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257',
        '## Between the prince and the king',
        'Rhys came into his inheritance at a hard time. In the war of 1277 a royal army under Pain de Chaworth came up the Tywi. By 11 April Rhys had given up Dinefwr, and he kept Dryslwyn. The treaty said Dinefwr was to be held in the king’s name, perhaps to be given back to him.[[cite:dn-morris-1277,d1r-rhys-dwb]] It was not given back. Dinefwr became the king’s new stronghold on the Tywi, and money was spent at once on its walls.[[cite:dn-morris-1277]]',
        'When war came again in 1282, Llywelyn ap Gruffudd took up Rhys’s cause. Among the wrongs he set out against the royal officers in the west was that some of Rhys’s men had been killed by Pain’s followers at the time of the surrender.[[cite:d1r-rhys-dwb,dn-morris-1277]]',
        'Rhys himself kept to his peace with the king in that war. He joined the attack on Llanbadarn and kept watch over Ceredigion for the king while the royal commander was away.[[cite:d1r-rhys-dwb]]',
        '-> event-the-war-of-1282-begins.html | The war of 1282 begins',
        '## Lord of the Vale of Tywi',
        'After 1283 Rhys was recognised as ‘dominus de Estretewy’, lord of Ystrad Tywi, and the Welsh lords of the north of Carmarthenshire owed homage to him.[[cite:d1r-rhys-dwb]]',
        'Rhys made sure of his own men. In September and October 1284 he bound a number of Welshmen to his service by formal agreement, with their possessions as the pledge of their loyalty.[[cite:mr-griffiths-1284]] While the king’s officials were pressing English law on the country around him, a Welsh lord in the Vale of Tywi was still gathering his own following about him.',
        'He made Dryslwyn greater than ever. Cadw tells how an apartment block and a chapel were added in his time, the gatehouse rebuilt and an outer ward made, with a large settlement beside the castle.[[cite:g19-cadw-dryslwyn]] It became the largest castle in Wales built by a Welsh lord.[[cite:g19-cadw-dryslwyn]] Coflein, the national record, says the most striking part left today is the outer face of the great apartments.[[cite:lp-dryslwyn-coflein]]',
        'In June 1285 he married Ada, sister of John de Hastings, lord of Abergavenny. Rhys gave her the lands of Ostrelof and Mabwynion, and with her came the castle of Emlyn, her brother’s gift, part of his march of Cilgerran.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb,t2a-morris-position]] So he held his father’s two castles, one on the Tywi and one on the Teifi.',
        'Yet his place in the new Wales was a hard one. In Powys, Morris noted, the sons of Gruffudd ap Gwenwynwyn had accepted the new order: Owain ap Gruffudd was no longer prince of Powys but Owen de la Pole of Welshpool, an English baron who took the king’s wages. Rhys was, in Morris’s words, ‘a descendant of an old line of princes, as well as an invaluable ally of England’, and he had his grievance.[[cite:t2a-morris-position]]',
        'The king’s men in the new shire pressed hard on him.[[cite:d1r-rhys-dwb]] J. E. Morris, who read the records of the war, found that Rhys resented the new shires and hundreds set up around him and the near-royal power of the justiciar of West Wales, Robert de Tibotot, who challenged his right to hold his own courts.[[cite:dn-morris-1287,b3g-morris-dryslwyn]]',
        'He had a quarrel too with John Giffard, who held Is Cennen and its castle of Carreg Cennen.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb]] Carreg Cennen had been part of the inheritance of the princes of Deheubarth, of the Lord Rhys and Rhys Fychan, before Giffard rebuilt it.[[cite:g03-cadw-carregcennen]]',
        '## Rhys Takes His Case to the King',
        'Rhys took the lawful road first. He laid his complaints before the king, and on 17 September 1286 Edward, who was then in France, sent a letter close to his cousin Edmund, earl of Cornwall, who was ruling England in his place. Its opening words are Rhys’s own case: ‘Resus filius Mereduci nobis exposuit conquerendo’, Rhys son of Maredudd has laid his complaint before us. It then sets out his grievances against Robert de Tibotot, the king’s justice of West Wales, and his bailiffs, one by one.[[cite:hw-edward-rhys-1286]]',
        '> Resus filius Mereduci nobis exposuit conquerendo | Edward I to Edmund, earl of Cornwall, 17 September 1286',
        'The justice, the letter says, demanded more from Rhys for a custody he held by the king’s own grant than Rhys had had from it. The justice’s bailiffs seized goods from Rhys’s men for debts they had never acknowledged. When thieves and robbers, among them men over whom Rhys had no jurisdiction, struck in his land, the justice made Rhys and his men make good their thefts, though Rhys and his people had done all they could to catch them. Outsiders, trusting in the justice’s favour, drove Rhys’s men off his pastures. And the justice forced Rhys’s Welsh men to plead at law. Three times the letter sets down the same two words against these doings: ‘minus juste’, unjustly.[[cite:hw-edward-rhys-1286]]',
        'The king took Rhys’s side. He did not wish Rhys and his men to be troubled by Tibotot or by anyone else, the letter runs, but to be protected and defended by the king and his officers from every wrong and harm. Edmund was to have every one of these grievances, and any others Rhys showed him, put right without delay, so that the king need not be troubled any further with the matter.[[cite:hw-edward-rhys-1286]]',
        'Eight months later the matter was still not settled. Edward was still in Gascony, and only on 20 May 1287 were judges named to hear the record of the case between the king and Rhys in the county court of Carmarthen, where by then Rhys had been summoned on pain of outlawry.[[cite:b3g-morris-dryslwyn,hw-cvcr-1287]] Rhys did not wait for them.',
        '## The summer of 1287',
        'On 8 June 1287 Rhys rose.[[cite:d1r-rhys-dwb]] He overran Is Cennen and drove Giffard back to Builth, and he took Dinefwr, Carreg Cennen and Llandovery. His men rode to the gates of Carmarthen, burned Swansea and reached Llanbadarn. An English chronicler adds that he took a royal castle and left his wife to hold it.[[cite:dn-morris-1287]]',
        'Of all the writers of the time, the Welsh chronicler who kept the Annales Cambriae told Rhys’s war best. Morris tested its account against the king’s own records, and found that its facts for this war ‘are always found to be correct’.[[cite:t2a-morris-position]]',
        'The regent, the earl of Cornwall, called up forces from Chester, Montgomery and Hereford, and within a month nearly eleven thousand foot were on the Tywi.[[cite:dn-morris-1287]]',
        'It was only the beginning. Rhys’s rising called out a host such as Wales had not seen even in the wars of Llywelyn. J. E. Morris, who traced the war day by day in the royal records, found that some 24,000 men in all were enlisted against him, partly from England, partly from Gwynedd, but mostly from the March and the districts loyal to the king: ‘the largest force raised in all these wars’.[[cite:t2a-morris-1287]]',
        'The regent’s own army gathered at Hereford from 21 July and marched by Usk, Newport and Cowbridge, reaching Carmarthen by the coast road on 8 August. Herefordshire sent 1,280 men, south Shropshire 500, and the march of Monmouth 360, and from London came fifty-two crossbowmen and from Bristol twenty-eight. From the north came men of Chester, Hope, Ruthin and Denbigh, and John de Havering brought some two thousand men of Snowdonia and Merioneth, with 120 carpenters, masons, smiths and quarrymen from the new castles of the north. On 12 August the regent moved up the Tywi by its right bank to lay siege to the castle, and on 15 August he had about 10,600 foot and perhaps 600 horse around Dryslwyn.[[cite:t2a-morris-1287]]',
        '## The siege of Dryslwyn',
        'Rhys himself was never caught behind a wall. The English chronicler Thomas Wykes wrote that the royal castle where Rhys had left his wife was blockaded and taken, but that both the lady and the garrison were carried off under cover of darkness. Rhys, Morris wrote, never intended to let himself be caught inside a castle, and he took to the mountains with his men.[[cite:t2a-morris-dryslwyn]]',
        'Dryslwyn was besieged from 15 August with a great engine and miners, and with all the craft of the age. The bill for fitting up the great engine, with hides, timber, rope and lead, came to £14, and twenty quarrymen and four carters made the stone balls and brought them up. Pickaxes and other tools were bought, and woodmen and ditchers were pressed into the work.[[cite:dn-morris-1287,t2a-morris-dryslwyn]]',
        'The mining and battering were at their height between 20 and 30 August, when men were paid to clear away stone and mortar and to break down the wall of the chapel, which Morris thought the castle’s most vulnerable point. In those days the numbers of the English of Herefordshire, Shropshire and Derbyshire, who seem to have worked at that breach, fell by more than seven hundred men, over a third of their strength, and on 29 August the Earl of Gloucester came up with 3,500 fresh foot.[[cite:t2a-morris-dryslwyn]] Part of an undermined wall came down on the besiegers themselves and killed many, William de Montchensy among them, and about 5 September the castle was taken.[[cite:dn-morris-1287,d1r-rhys-dwb]]',
        'On 8 September Alan Plukenet was made keeper of Dryslwyn in the king’s name, and with Rhys gone into the hills, the castle became a royal garrison. Plukenet held it under the crown with two knights, twenty-two troopers, twenty crossbowmen and eighty bowmen, and he raised money by selling cattle taken from Rhys’s lands. Only four of the horsemen and forty of the bowmen were Cymry.[[cite:t2a-morris-dryslwyn]] The great castle of the lords of the Tywi, the largest any Welsh lord had built, now guarded the valley for the king.',
        '-> battle-dryslwyn.html | The siege of Dryslwyn, 1287',
        '-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd, 1287',
        '## The winter war',
        'Rhys was not beaten yet. Early in November he broke out again and seized the new castle of Emlyn, which the justiciar’s men had held since the summer, and took its keeper, Roger Mortimer of West Wales, captive. Then he came back to the Tywi and laid siege to Dinefwr. This time the regent would not call out the great lords again: he wrote to the lords of the March ordering them to stay on their own lands and guard their own castles, and left the work to Robert de Tibotot.[[cite:t2a-morris-winter]]',
        'Tibotot gathered between 1,200 and 1,300 Welsh foot of Cardigan, Kidwelly and Gower, and with them relieved Dinefwr on 2 December. The next day he led his men up the Cothi to Brechfa, Morris says, ‘to seek Rhys’, but he did not find him.[[cite:dn-morris-1287]] From 8 to 16 December he was raiding up the Tywi from Dinefwr and taking the surrender of the men of Is Cennen, whom Rhys had brought out once more, while Plukenet raised the garrison of Dryslwyn to forty-eight horse and thirty-eight crossbowmen.[[cite:t2a-morris-winter]]',
        'The engine that had battered Dryslwyn was dragged across the country to Emlyn by sixty oxen, with 480 stones gathered on the beach below Cardigan, and Emlyn fell on 20 January 1288.[[cite:dn-morris-1287,d1r-rhys-dwb]]',
        'The war shows too how the new shires worked. Under the Statute of Wales, Morris found, the Cymry (the Welsh) who served the king outside their own county were paid, but not those who served in defence of their own. So the levies of Carmarthenshire were paid for the siege of Dryslwyn and the relief of Dinefwr, while the men of Cardiganshire received nothing for the siege of Emlyn but a small gift from the king.[[cite:t2a-morris-1287]]',
        '## Years in the hills',
        'Rhys was still free. In 1289 a royal writ warned that he might try to escape to Ireland, and there were whispers that the earl of Gloucester himself was helping him.[[cite:d1r-rhys-dwb]] He stayed at large until 1291.[[cite:dn-morris-1287]]',
        'The Brut in the Peniarth manuscript tells how it ended: in the woods of Mallaen, in the north of Carmarthenshire, he was given up by men of his own company.[[cite:d1r-rhys-dwb]] He was sent to the king, and in 1292 he was put to death at York.[[cite:d1r-rhys-dwb,dn-morris-1287]]',
        '## How he is remembered',
        'His poet did not forget him. Bleddyn Fardd made an awdl for Rhys in which line after line begins with ‘Teyrn’, king: a king generous of hand, a mighty king over the vale of Tywi, ‘tros ystrat tywy’, a king in iron.[[cite:gg-myv,gg-anwyl]]',
        '> Eryr caer vyrddin vyddin veiddyat | Bleddyn Fardd, awdl to Rhys ap Maredudd',
        '‘The eagle of Carmarthen, daring of host’, Bleddyn calls him, a shield-breaker like Arthur, and at the end ‘Dewrddreic deheubarth’, the brave dragon of Deheubarth.[[cite:gg-myv,gg-anwyl]]',
        '-> text-bleddyn-rhys-ap-maredudd.html | Bleddyn Fardd’s awdl to Rhys ap Maredudd',
        'His castle outlived him. In 1403 Owain Glyndŵr took Dryslwyn and held it for some three years.[[cite:g19-cadw-dryslwyn]] Today Cadw lists it as one of the most important medieval castles built for a Welsh lord, high in its spectacular setting above the Tywi.[[cite:g06-cadw-lb-dryslwyn]] The fullest modern study of his rising is Ralph A. Griffiths’s article in the Welsh History Review.[[cite:d1r-rhys-dwb]]',
        'In the accounts of the king’s clerks and in the words of a Welsh chronicler alike, the lord of Dryslwyn is remembered as the man against whom the greatest army of Edward I’s Welsh wars was raised, and who, when the castles fell, still could not be found.',
        '-> place-dryslwyn.html | Dryslwyn Castle',
        '-> place-dinefwr.html | Dinefwr Castle',
        '-> place-carregcennen.html | Carreg Cennen Castle',
        '-> era-glyndwr.html | Glyndŵr’s Wales 1282 – 1485',
    ],
    cy=[
        'Rhys ap Maredudd oedd arglwydd Dryslwyn, y castell mawr ar ei fryn unig uwchben Tywi, ac ŵyr i Rys Gryg o dŷ brenhinol Deheubarth. Bum mlynedd wedi cwymp Llywelyn ap Gruffudd, cododd mewn arfau yn erbyn swyddogion Edward I, cipio’n ôl hen lys brenhinol Dinefwr, a chadw byddin o filoedd yn brysur am saith mis. Cipiwyd Dryslwyn ac Emlyn yn y diwedd, ond bu Rhys ei hun yn rhydd am flynyddoedd. Galwodd ei fardd, Bleddyn Fardd, ef yn ddewrddraig Deheubarth.[[cite:d1r-rhys-dwb,dn-morris-1287,gg-myv]]',
        '|| Enw | Rhys ap Maredudd[[cite:d1r-rhys-dwb]]',
        '|| Tad | Maredudd ap Rhys Gryg, bu farw 1271[[cite:d1r-rhys-dwb,t3e-lloyd-dryslwyn-1271]]',
        '|| Arglwydd | Dryslwyn ac Ystrad Tywi[[cite:d1r-rhys-dwb]]',
        '|| Gwraig | Ada de Hastings, priodi 1285[[cite:d1r-rhys-dwb,b3g-morris-dryslwyn]]',
        '|| Ei gestyll | Dryslwyn a Chastellnewydd Emlyn[[cite:d1r-rhys-dwb]]',
        '|| Cododd | 8 Mehefin 1287[[cite:d1r-rhys-dwb]]',
        '|| Bu farw | Efrog, 1292[[cite:d1r-rhys-dwb]]',
        '## O dŷ Dinefwr',
        'Roedd Rhys yn fab i Faredudd, mab Rhys Gryg, ac felly o linach yr Arglwydd Rhys.[[cite:d1r-rhys-dwb]] Roedd Gerallt Gymro wedi cyfrif Dinefwr, yn uchel uwchben Tywi, yn llys brenhinol tywysogion Deheubarth, un o dri llys brenhinol Cymru.[[cite:g04-gerald-dinevor]]',
        'Cafodd Rhys Gryg Ystrad Tywi yn 1216, ac yn y 1220au cododd gastell newydd yn Nryslwyn: gorthwr crwn a chwrt caerog gyda neuadd fawr. Yn 1233 aeth i’w fab Maredudd, a ychwanegodd ail neuadd a ward ganol a gwneud Dryslwyn yn ganolfan i reoli ei diroedd ohoni.[[cite:g05-cadw-dryslwyn]] Maredudd a gododd Gastellnewydd Emlyn hefyd, ar afon Teifi.[[cite:g03-gatehouse-emlyn]]',
        'Roedd Maredudd yn filwr enwog. Yn 1257 casglodd ef a Maredudd ab Owain Gymry Ceredigion ac Ystrad Tywi yn y coedydd o gwmpas byddin y brenin yn nyffryn Tywi. Buont yn ei phlagio am ddeuddydd a’i thorri yng Nghymerau, a dywed yr annalau Cymreig i fwy na thair mil syrthio.[[cite:dn-ac-1257]] Bu farw Maredudd yn Nryslwyn ar 27 Gorffennaf 1271, a Rhys oedd ei etifedd.[[cite:t3e-lloyd-dryslwyn-1271]]',
        '-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, ei dad',
        '-> person-rhys-gryg.html | Rhys Gryg, ei daid',
        '-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257',
        '## Rhwng y tywysog a’r brenin',
        'Daeth Rhys i’w etifeddiaeth ar adeg galed. Yn rhyfel 1277 daeth byddin y brenin dan Pain de Chaworth i fyny Tywi. Erbyn 11 Ebrill roedd Rhys wedi ildio Dinefwr, a chadwodd Ddryslwyn. Dywedai’r cytundeb fod Dinefwr i’w ddal yn enw’r brenin, efallai i’w roi’n ôl iddo.[[cite:dn-morris-1277,d1r-rhys-dwb]] Ni roddwyd ef yn ôl. Daeth Dinefwr yn gadarnle newydd y brenin ar Dywi, a gwariwyd arian ar ei furiau ar unwaith.[[cite:dn-morris-1277]]',
        'Pan ddaeth rhyfel eto yn 1282, cymerodd Llywelyn ap Gruffudd achos Rhys. Ymhlith y camweddau a osododd yn erbyn swyddogion y brenin yn y gorllewin roedd i rai o wŷr Rhys gael eu lladd gan ddilynwyr Pain adeg yr ildio.[[cite:d1r-rhys-dwb,dn-morris-1277]]',
        'Cadwodd Rhys ei hun at ei heddwch â’r brenin yn y rhyfel hwnnw. Ymunodd â’r ymosodiad ar Lanbadarn a gwylio Ceredigion dros y brenin tra oedd pennaeth byddin y brenin i ffwrdd.[[cite:d1r-rhys-dwb]]',
        '-> event-the-war-of-1282-begins.html | Dechrau rhyfel 1282',
        '## Arglwydd Dyffryn Tywi',
        'Wedi 1283 cydnabuwyd Rhys yn ‘dominus de Estretewy’, arglwydd Ystrad Tywi, ac roedd arglwyddi Cymreig gogledd Sir Gaerfyrddin yn talu gwrogaeth iddo.[[cite:d1r-rhys-dwb]]',
        'Gofalodd Rhys am ei wŷr ei hun. Ym Medi a Hydref 1284 rhwymodd nifer o Gymry i’w wasanaeth trwy gytundeb ffurfiol, a’u heiddo yn wystl am eu teyrngarwch.[[cite:mr-griffiths-1284]] Tra oedd swyddogion y brenin yn gwthio cyfraith Lloegr ar y wlad o’i gwmpas, roedd arglwydd Cymreig yn Nyffryn Tywi yn dal i gasglu ei osgordd ei hun o’i amgylch.',
        'Gwnaeth Ddryslwyn yn fwy nag erioed. Mae Cadw yn adrodd sut yr ychwanegwyd bloc o ystafelloedd a chapel yn ei amser, ailgodi’r porthdy a gwneud ward allanol, gyda thref fawr wrth ymyl y castell.[[cite:g19-cadw-dryslwyn]] Daeth yn gastell mwyaf Cymru a godwyd gan arglwydd Cymreig.[[cite:g19-cadw-dryslwyn]] Dywed Coflein, y cofnod cenedlaethol, mai’r rhan fwyaf trawiadol sydd ar ôl heddiw yw wyneb allanol yr ystafelloedd mawr.[[cite:lp-dryslwyn-coflein]]',
        'Ym mis Mehefin 1285 priododd ag Ada, chwaer John de Hastings, arglwydd y Fenni. Rhoes Rhys iddi diroedd Ostrelof a Mabwynion, a daeth gyda hi gastell Emlyn, rhodd ei brawd, rhan o’i arglwyddiaeth yng Nghilgerran.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb,t2a-morris-position]] Felly daliai ddau gastell ei dad, un ar Dywi ac un ar Deifi.',
        'Eto roedd ei le yn y Gymru newydd yn un anodd. Ym Mhowys, nododd Morris, derbyniasai meibion Gruffudd ap Gwenwynwyn y drefn newydd: nid tywysog Powys oedd Owain ap Gruffudd mwyach ond Owen de la Pole o’r Trallwng, barwn Seisnig a gymerai gyflog y brenin. Roedd Rhys, yng ngeiriau Morris, ‘o hen linach o dywysogion, yn ogystal â chynghreiriad amhrisiadwy i Loegr’, ac roedd ganddo ei gŵyn.[[cite:t2a-morris-position]]',
        'Pwysai gwŷr y brenin yn y sir newydd yn drwm arno.[[cite:d1r-rhys-dwb]] Cafodd J. E. Morris, a ddarllenodd gofnodion y rhyfel, fod Rhys yn digio wrth y siroedd a’r cantrefi newydd a osodwyd o’i gwmpas ac wrth awdurdod bron brenhinol ustus Gorllewin Cymru, Robert de Tibotot, a heriai ei hawl i gynnal ei lysoedd ei hun.[[cite:dn-morris-1287,b3g-morris-dryslwyn]]',
        'Roedd ganddo gweryl hefyd â John Giffard, a ddaliai Is Cennen a’i gastell, Carreg Cennen.[[cite:b3g-morris-dryslwyn,d1r-rhys-dwb]] Bu Carreg Cennen yn rhan o etifeddiaeth tywysogion Deheubarth, yr Arglwydd Rhys a Rhys Fychan, cyn i Giffard ei ailgodi.[[cite:g03-cadw-carregcennen]]',
        '## Rhys yn Mynd â’i Achos at y Brenin',
        'Ar hyd ffordd y gyfraith yr aeth Rhys yn gyntaf. Gosododd ei gwynion gerbron y brenin, ac ar 17 Medi 1286 anfonodd Edward, a oedd yn Ffrainc ar y pryd, lythyr caeedig at ei gefnder Edmwnd, iarll Cernyw, a lywodraethai Loegr yn ei le. Achos Rhys ei hun yw ei eiriau cyntaf: ‘Resus filius Mereduci nobis exposuit conquerendo’, gosododd Rhys fab Maredudd ei gŵyn ger ein bron. Yna mae’n rhestru ei gwynion yn erbyn Robert de Tibotot, ustus y brenin yng Ngorllewin Cymru, a’i feilïaid, fesul un.[[cite:hw-edward-rhys-1286]]',
        '> Resus filius Mereduci nobis exposuit conquerendo | Edward I at Edmwnd, iarll Cernyw, 17 Medi 1286',
        'Mynnai’r ustus, medd y llythyr, fwy gan Rys am ddalfa a ddaliai drwy rodd y brenin ei hun nag a gawsai Rhys ohoni. Atafaelai beilïaid yr ustus nwyddau gwŷr Rhys am ddyledion na chydnabuont erioed. Pan drawai lladron ac ysbeilwyr yn ei dir, rhai ohonynt yn wŷr nad oedd gan Rys awdurdod drostynt, gorfodai’r ustus Rys a’i wŷr i dalu am eu lladradau, er i Rys a’i bobl wneud eu gorau i’w dal. Gyrrai dieithriaid, gan bwyso ar ffafr yr ustus, wŷr Rhys oddi ar ei borfeydd. A gorfodai’r ustus wŷr Cymreig Rhys i bledio mewn cyfraith. Deirgwaith y gosododd y llythyr yr un ddau air yn erbyn y pethau hyn: ‘minus juste’, yn anghyfiawn.[[cite:hw-edward-rhys-1286]]',
        'Cymerodd y brenin ochr Rhys. Nid oedd am i Rys a’i wŷr gael eu blino gan Tibotot na neb arall, medd y llythyr, ond eu gwarchod a’u hamddiffyn gan y brenin a’i swyddogion rhag pob cam a niwed. Roedd Edmwnd i beri unioni pob un o’r cwynion hyn, ac unrhyw rai eraill a ddangosai Rhys iddo, yn ddi-oed, fel na fyddai raid blino’r brenin ymhellach â’r mater.[[cite:hw-edward-rhys-1286]]',
        'Wyth mis yn ddiweddarach nid oedd y mater wedi ei setlo o hyd. Roedd Edward yng Ngasgwyn o hyd, a dim ond ar 20 Mai 1287 yr enwyd barnwyr i wrando cofnod yr achos rhwng y brenin a Rhys yn llys sir Caerfyrddin, lle’r oedd Rhys erbyn hynny wedi ei wysio dan fygythiad herwriaeth.[[cite:b3g-morris-dryslwyn,hw-cvcr-1287]] Nid arhosodd Rhys amdanynt.',
        '## Haf 1287',
        'Ar 8 Mehefin 1287 cododd Rhys.[[cite:d1r-rhys-dwb]] Goresgynnodd Is Cennen a gyrru Giffard yn ôl i Fuellt, a chipiodd Ddinefwr, Carreg Cennen a Llanymddyfri. Marchogodd ei wŷr hyd byrth Caerfyrddin, llosgi Abertawe a chyrraedd Llanbadarn. Ychwanega cronicler o Sais iddo gipio castell brenhinol a gadael ei wraig i’w ddal.[[cite:dn-morris-1287]]',
        'O holl awduron yr oes, y croniclydd Cymreig a gadwai’r Annales Cambriae a adroddodd ryfel Rhys orau. Profodd Morris ei hanes yn erbyn cofnodion y brenin ei hun, a chael bod ei ffeithiau am y rhyfel hwn ‘bob amser yn gywir’.[[cite:t2a-morris-position]]',
        'Galwodd y rhaglyw, iarll Cernyw, luoedd o Gaer, Trefaldwyn a Henffordd, ac o fewn mis roedd bron un fil ar ddeg o wŷr traed ar Dywi.[[cite:dn-morris-1287]]',
        'Dim ond y dechrau oedd hynny. Galwodd gwrthryfel Rhys lu allan na welsai Cymru ei debyg hyd yn oed yn rhyfeloedd Llywelyn. Cafodd J. E. Morris, a ddilynodd y rhyfel o ddydd i ddydd yng nghofnodion y brenin, i ryw 24,000 o wŷr i gyd gael eu codi yn ei erbyn, rhai o Loegr, rhai o Wynedd, ond y rhan fwyaf o’r Mers a’r ardaloedd a oedd yn deyrngar i’r brenin: ‘y llu mwyaf a godwyd yn yr holl ryfeloedd hyn’.[[cite:t2a-morris-1287]]',
        'Ymgasglodd byddin y rhaglaw ei hun yn Henffordd o 21 Gorffennaf a gorymdeithio trwy Frynbuga, Casnewydd a’r Bont-faen, gan gyrraedd Caerfyrddin ar hyd ffordd yr arfordir ar 8 Awst. Anfonodd swydd Henffordd 1,280 o wŷr, de swydd Amwythig 500, ac arglwyddiaeth Trefynwy 360, a daeth deuddeg a deugain o fwasaethwyr croes o Lundain ac wyth ar hugain o Fryste. O’r gogledd daeth gwŷr Caer, yr Hob, Rhuthun a Dinbych, a daeth John de Havering â rhyw ddwy fil o wŷr Eryri a Meirionnydd, gyda 120 o seiri, seiri maen, gofaint a chwarelwyr o gestyll newydd y gogledd. Ar 12 Awst symudodd y rhaglaw i fyny’r Tywi ar hyd ei glan dde i warchae ar y castell, ac ar 15 Awst roedd ganddo tua 10,600 o wŷr traed ac efallai 600 o farchogion o gwmpas Dryslwyn.[[cite:t2a-morris-1287]]',
        '## Gwarchae Dryslwyn',
        'Ni ddaliwyd Rhys ei hun erioed y tu ôl i fur. Ysgrifennodd y croniclydd Seisnig Thomas Wykes i’r castell brenhinol lle gadawsai Rhys ei wraig gael ei warchae a’i gipio, ond i’r foneddiges a’r garsiwn ill dau gael eu dwyn ymaith dan len y nos. Ni fwriadai Rhys erioed, meddai Morris, adael i’w hun gael ei ddal mewn castell, ac aeth i’r mynyddoedd gyda’i wŷr.[[cite:t2a-morris-dryslwyn]]',
        'Gwarchaewyd ar Ddryslwyn o 15 Awst gyda pheiriant mawr a chloddwyr, a chyda holl grefft yr oes. Costiodd paratoi’r peiriant mawr, gyda chrwyn, coed, rhaffau a phlwm, £14, a gwnaeth ugain chwarelwr a phedwar cariwr y peli carreg a’u dwyn i fyny. Prynwyd ceibiau ac offer eraill, a gorfodwyd coedwigwyr a chloddwyr ffosydd i’r gwaith.[[cite:dn-morris-1287,t2a-morris-dryslwyn]]',
        'Roedd y cloddio a’r hyrddio ar eu hanterth rhwng 20 a 30 Awst, pan delid gwŷr i glirio cerrig a morter ac i fwrw i lawr fur y capel, a dybiai Morris oedd man gwannaf y castell. Yn y dyddiau hynny syrthiodd nifer Saeson swydd Henffordd, swydd Amwythig a swydd Derby, a oedd, mae’n debyg, yn gweithio wrth y bwlch hwnnw, dros saith gant o wŷr, mwy na thraean o’u nerth, ac ar 29 Awst daeth Iarll Caerloyw i fyny gyda 3,500 o wŷr traed newydd.[[cite:t2a-morris-dryslwyn]] Syrthiodd rhan o fur wedi ei danseilio ar y gwarchaewyr eu hunain a lladd llawer, William de Montchensy yn eu plith, a thua 5 Medi cipiwyd y castell.[[cite:dn-morris-1287,d1r-rhys-dwb]]',
        'Ar 8 Medi gwnaed Alan Plukenet yn geidwad Dryslwyn yn enw’r brenin, a chyda Rhys wedi mynd i’r bryniau, daeth y castell yn garsiwn brenhinol. Daliai Plukenet ef dan y goron gyda dau farchog, dau ar hugain o farchogion arfog, ugain o fwasaethwyr croes a phedwar ugain o saethwyr bwa, a chododd arian trwy werthu gwartheg a gymerwyd o diroedd Rhys. Dim ond pedwar o’r marchogion a deugain o’r saethwyr bwa oedd yn Gymry.[[cite:t2a-morris-dryslwyn]] Roedd castell mawr arglwyddi’r Tywi, y mwyaf a gododd unrhyw arglwydd Cymreig, yn awr yn gwarchod y dyffryn dros y brenin.',
        '-> battle-dryslwyn.html | Gwarchae Dryslwyn, 1287',
        '-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd, 1287',
        '## Rhyfel y gaeaf',
        'Nid oedd Rhys wedi ei drechu eto. Ddechrau mis Tachwedd torrodd allan eto a chipio castell newydd Emlyn, a ddaliasai gwŷr yr ustus ers yr haf, a dal ei geidwad, Roger Mortimer o Orllewin Cymru, yn garcharor. Yna daeth yn ôl i’r Tywi a gwarchae ar Ddinefwr. Y tro hwn ni alwai’r rhaglaw yr arglwyddi mawr allan eto: ysgrifennodd at arglwyddi’r Mers yn gorchymyn iddynt aros ar eu tiroedd eu hunain a gwarchod eu cestyll eu hunain, a gadael y gwaith i Robert de Tibotot.[[cite:t2a-morris-winter]]',
        'Casglodd Tibotot rhwng 1,200 a 1,300 o wŷr traed Cymreig o Geredigion, Cydweli a Gŵyr, a chyda hwy achubodd Ddinefwr ar 2 Rhagfyr. Trannoeth arweiniodd ei wŷr i fyny Cothi i Frechfa, medd Morris, ‘i chwilio am Rys’, ond ni chafodd hyd iddo.[[cite:dn-morris-1287]] O 8 hyd 16 Rhagfyr bu’n anrheithio i fyny’r Tywi o Ddinefwr ac yn derbyn ildiad gwŷr Is Cennen, a godasai Rhys allan unwaith eto, tra cododd Plukenet garsiwn Dryslwyn i wyth a deugain o farchogion a deunaw ar hugain o fwasaethwyr croes.[[cite:t2a-morris-winter]]',
        'Llusgwyd y peiriant a fu’n pwnio Dryslwyn ar draws y wlad i Emlyn gan drigain o ychen, gyda 480 o gerrig a gasglwyd ar y traeth islaw Aberteifi, a syrthiodd Emlyn ar 20 Ionawr 1288.[[cite:dn-morris-1287,d1r-rhys-dwb]]',
        'Dengys y rhyfel hefyd sut y gweithiai’r siroedd newydd. Dan Statud Cymru, cafodd Morris, telid y Cymry a wasanaethai’r brenin y tu allan i’w sir eu hunain, ond nid y rhai a wasanaethai i amddiffyn eu sir. Felly talwyd mintai sir Gaerfyrddin am warchae Dryslwyn ac am achub Dinefwr, tra na chafodd gwŷr sir Aberteifi ddim am warchae Emlyn ond rhodd fechan gan y brenin.[[cite:t2a-morris-1287]]',
        '## Blynyddoedd yn y bryniau',
        'Roedd Rhys yn rhydd o hyd. Yn 1289 rhybuddiodd gwrit brenhinol y gallai geisio dianc i Iwerddon, a sibrydid fod iarll Caerloyw ei hun yn ei helpu.[[cite:d1r-rhys-dwb]] Bu’n rhydd hyd 1291.[[cite:dn-morris-1287]]',
        'Mae’r Brut yn llawysgrif Peniarth yn adrodd sut y daeth y diwedd: yng nghoedwigoedd Mallaen, yng ngogledd Sir Gaerfyrddin, fe’i rhoddwyd i fyny gan wŷr o’i gwmni ei hun.[[cite:d1r-rhys-dwb]] Anfonwyd ef at y brenin, ac yn 1292 fe’i dienyddiwyd yn Efrog.[[cite:d1r-rhys-dwb,dn-morris-1287]]',
        '## Sut y’i cofir',
        'Nid anghofiodd ei fardd ef. Lluniodd Bleddyn Fardd awdl i Rys lle mae llinell ar ôl llinell yn dechrau â ‘Teyrn’: teyrn hael ei law, teyrn nerthol ‘tros ystrat tywy’, teyrn mewn haearn.[[cite:gg-myv,gg-anwyl]]',
        '> Eryr caer vyrddin vyddin veiddyat | Bleddyn Fardd, awdl i Rys ap Maredudd',
        '‘Eryr Caerfyrddin’, medd Bleddyn amdano, un a dorrai darianau fel Arthur, ac ar y diwedd ‘Dewrddreic deheubarth’, dewrddraig Deheubarth.[[cite:gg-myv,gg-anwyl]]',
        '-> text-bleddyn-rhys-ap-maredudd.html | Awdl Bleddyn Fardd i Rys ap Maredudd',
        'Bu ei gastell fyw ar ei ôl. Yn 1403 cipiodd Owain Glyndŵr Ddryslwyn a’i ddal am ryw dair blynedd.[[cite:g19-cadw-dryslwyn]] Heddiw mae Cadw yn ei restru’n un o gestyll canoloesol pwysicaf Cymru a godwyd i arglwydd Cymreig, yn uchel yn ei leoliad gwych uwchben Tywi.[[cite:g06-cadw-lb-dryslwyn]] Yr astudiaeth fodern lawnaf o’i wrthryfel yw erthygl Ralph A. Griffiths yng Nghylchgrawn Hanes Cymru.[[cite:d1r-rhys-dwb]]',
        'Yng nghyfrifon clercod y brenin ac yng ngeiriau croniclydd Cymreig fel ei gilydd, cofir arglwydd Dryslwyn fel y gŵr y codwyd byddin fwyaf rhyfeloedd Cymreig Edward I yn ei erbyn, ac na ellid, wedi i’r cestyll syrthio, ddod o hyd iddo o hyd.',
        '-> place-dryslwyn.html | Castell Dryslwyn',
        '-> place-dinefwr.html | Castell Dinefwr',
        '-> place-carregcennen.html | Castell Carreg Cennen',
        '-> era-glyndwr.html | Cymru Glyndŵr 1282 – 1485',
    ],
)

LONG["gruffudd-llwyd"] = dict(
    refs=[EDWARDS_EHR, R_R_DAVIES_AGE, JOHN_DAVIES, DWB],
    en=[
        "Sir Gruffudd Llwyd, of Tregarnedd in Môn, was a great-grandson of Ednyfed Fychan and the first Welshman to serve widely as sheriff in Gwynedd after the conquest. He was a knight of Edward of Caernarfon, the first English prince of Wales, raised Welsh soldiers for the wars in Flanders and Scotland for seventeen years, and was sheriff in turn of Caernarfonshire, Anglesey and Merioneth. In January 1322 he took the castles of Holt, Welshpool and Chirk. Welsh tradition remembered him as the hero of a rising; the records show a man of the court who stood by his king to the end.[[cite:d1r-gllwyd-dwb]]",
        "|| Name | Gruffudd ap Rhys ap Gruffudd ab Ednyfed, called Sir Gruffudd Llwyd[[cite:d1r-gllwyd-dwb]]",
        "|| Lord of | Tregarnedd in Môn and Dinorwig in Arfon[[cite:d1r-gllwyd-dwb]]",
        "|| Great-grandfather | Ednyfed Fychan, seneschal of Llywelyn the Great[[cite:d1r-gllwyd-dwb]]",
        "|| Sheriff of | Caernarfonshire, Anglesey and Merioneth, 1301–1327[[cite:d1r-gllwyd-dwb]]",
        "|| Wife | Gwenllian, daughter of Cynan ap Maredudd[[cite:d1r-gllwyd-dwb]]",
        "|| Heir | His son Ieuan[[cite:d1r-gllwyd-dwb]]",
        "|| Died | Shortly before 12 July 1335[[cite:d1r-gllwyd-dwb]]",
        "## The line of Ednyfed",
        "Gruffudd came of one of the great families of Gwynedd. His great-grandfather, Ednyfed Fychan, was seneschal of Gwynedd under Llywelyn the Great, from about 1215 until his death in 1246.[[cite:d1r-gllwyd-dwb,pm-ednyfed-dwb]]",
        "For his service Llywelyn gave Ednyfed lands in Môn, Nant Conwy, Arllechwedd and Creuddyn, and granted that his kin should hold their lands anywhere in Wales free of every due except service in war. Even before 1282 Ednyfed’s descendants were a wealthy family of officers of state, the forerunners of the Welsh squires, with lands reaching as far as Llansadwrn in Carmarthenshire.[[cite:pm-ednyfed-dwb]]",
        "Two of Ednyfed’s sons, Goronwy and Tudur, were seneschals in their turn to Llywelyn ap Gruffudd. From Goronwy came the Tudors of Penmynydd, and so in time Owain Tudur and Henry VII.[[cite:pm-ednyfed-dwb]] Gruffudd Llwyd was of the same stock.",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, his great-grandfather",
        "## Tregarnedd",
        "The Welsh pedigrees call Gruffudd lord of Tregarnedd in Môn and of Dinorwig in Arfon. He held land at Twynan and elsewhere in the north of the later Denbighshire, at Llansadwrn in Carmarthenshire and at Llanrhystud in Ceredigion.[[cite:d1r-gllwyd-dwb]]",
        "Tregarnedd lies about a mile from Llangefni. Samuel Lewis, writing in 1849, recorded it as the old home of Ednyfed Fychan, named after a great carnedd in a field nearby, and as the birthplace of Sir Gruffudd Llwyd. He tells too of a moated stronghold called Ynys Gefni, which Gruffudd built in the marsh close by.[[cite:t3a-lewis-llangefni]]",
        "## A family that served the king",
        "Gruffudd’s nearest kin had taken the king’s side. His father, Rhys ap Gruffudd, and his uncle, Sir Hywel ap Gruffudd, were active and trusted supporters of Edward I in the war of 1282 to 1284.[[cite:d1r-gllwyd-dwb]]",
        "Sir Hywel lost his life in November 1282 at ‘the bridge of Anglesey’, the bridge of boats that Edward’s army had thrown across the Menai.[[cite:d1r-gllwyd-dwb]] Coflein tells how the king’s men crossed it from Môn and were caught on the mainland shore by the turning tide.[[cite:g05-coflein-moel]] From Hywel, Gruffudd had Llanrhystud; Tregarnedd and the Denbigh lands came to him when his father died early in 1284.[[cite:d1r-gllwyd-dwb]]",
        "He grew up in royal service. He joined the household of Queen Eleanor, and in 1283 he was taken into the king’s own household as a yeoman.[[cite:d1r-gllwyd-dwb]]",
        "## The prince’s knight",
        "On 25 April 1284 the queen gave birth at Caernarfon to a son, Edward of Caernarfon. In 1301 he was presented to the Welsh nobility as their prince, the first English prince of Wales.[[cite:g05-cadw-caernarfon-more]]",
        "Gruffudd was already a knight when he did homage to the new prince in 1301, and he joined the prince’s household.[[cite:d1r-gllwyd-dwb]] Edward put great trust in him, first as prince and then as king.[[cite:d1r-gllwyd-dwb]]",
        "-> event-an-english-prince-of-wales.html | An English prince of Wales, 1301",
        "## Sheriff in Gwynedd",
        "After 1284 the Statute of Rhuddlan had put Anglesey, Caernarfonshire and Merioneth under the justice of Snowdon at Caernarfon, each with its sheriff and its county court. The sheriff went round every commote twice a year to hold his court there.[[cite:g19-bowen-statute,g05-cadw-rhuddlan-more]]",
        "Gruffudd was the first Welshman to be widely employed as sheriff in North Wales: in Caernarfonshire from 1301 to 1305 and again from 1308 to 1310, in Anglesey from 1305 to 1306, and in Merioneth from 1314 to 1316 and again from 1321 to 1327. He was forester of North Wales from 1307 to 1317.[[cite:d1r-gllwyd-dwb]]",
        "As sheriff of Merioneth he probably made Harlech one of his main bases. Arnold Taylor found that in 1323 and 1324, in his time there, two bridge towers, sixty and forty feet high, were built in the ditch before the castle gate.[[cite:ha-tay-later]]",
        "-> event-statute-of-rhuddlan.html | The Statute of Rhuddlan, 1284",
        "-> place-harlech.html | Harlech Castle",
        "## The Welsh in the king’s wars",
        "From 1297 to 1314, the Dictionary says, Gruffudd was in effect the king’s standing commissioner of array in North Wales. Again and again he raised companies of Welshmen to serve in Flanders and in Scotland, and he served himself in both wars.[[cite:d1r-gllwyd-dwb]]",
        "## Chirk, Holt and Welshpool, 1322",
        "In 1321 Edward II faced one of the great crises of his reign. A league of Marcher barons rose against him, led by Roger Mortimer of Chirk, who was then justice of Wales. The king ordered Gruffudd to raise men in North Wales and join him, putting down any rebels on the way.[[cite:d1r-gllwyd-dwb]]",
        "In January 1322 Gruffudd struck. He took a number of castles, among them Holt, Welshpool and Mortimer’s own stronghold of Chirk, and the Mortimers gave themselves up to the king without further fight.[[cite:d1r-gllwyd-dwb]]",
        "They were strong places. Chirk had been begun soon after 1295 for Roger Mortimer, as the centre of his new lordship of Chirkland, perhaps to a plan by Master James of St George.[[cite:g24-cadw-chirk]] Holt, on the Dee, had been built from about 1282 by John de Warenne to an unusual five-sided plan with five high round towers.[[cite:g24-wrexhamcom-holtcastle]] The castle of the lords of Powys at Welshpool had been rebuilt about 1300.[[cite:g02-cadw-powis]]",
        "-> place-chirk.html | Chirk Castle",
        "-> place-powis.html | Powis Castle, Welshpool",
        "## The hero of 1322",
        "Welsh tradition came to remember that winter campaign as a rising of the Welsh against the king’s officers in Wales, with Sir Gruffudd Llwyd as its hero.[[cite:d1r-gllwyd-dwb]]",
        "In 1915 J. Goronwy Edwards set out what the records show: that Gruffudd acted in the closest concert with the king, and that by taking Chirk he did him a crowning service.[[cite:d1r-gllwyd-dwb]] Either way, the men who took those castles were raised in North Wales and led by a Welshman of the line of Ednyfed.",
        "## Loyal to the end",
        "Gruffudd held to Edward II until the king’s fall. In 1327 he contrived not to appear as one of the members for Merioneth in the parliament that saw the last formalities of Edward’s overthrow.[[cite:d1r-gllwyd-dwb]] One of the last records of him, in 1331, shows him among men who had evidently favoured the putting to death of Edward’s old enemy Mortimer the year before.[[cite:d1r-gllwyd-dwb]]",
        "He died shortly before 12 July 1335. His heir was his son Ieuan, and the pedigrees give him seven daughters by his wife Gwenllian, daughter of Cynan ap Maredudd.[[cite:d1r-gllwyd-dwb]] Ten years after his death he was still spoken of in North Wales as ‘a man of the court’.[[cite:d1r-gllwyd-dwb]]",
        "## The Welsh knights after him",
        "Other Welsh knights served the crown after him. Sir Hywel ap Gruffudd of Eifionydd, Hywel y Fwyall, won fame in Edward III’s wars in France, was knighted in 1355 and was made constable of Criccieth in 1359.[[cite:b3h-gsr-hywel]]",
        "Gruffudd’s kinsmen of Penmynydd took another road. Three sons of Tudur ap Goronwy, of the line of Ednyfed, were in the following of Richard II, and the surviving brothers were among the leading supporters of Owain Glyndŵr.[[cite:g19-dwb-ednyfed]] Their brother Maredudd was the father of Owain Tudur and the great-grandfather of Henry VII.[[cite:g19-dwb-ednyfed]]",
        "-> person-hywel-y-fwyall.html | Hywel y Fwyall",
        "-> person-owain-tudur.html | Owain Tudur",
        "-> era-glyndwr.html | Glyndŵr’s Wales 1282 – 1485",
    ],
    cy=[
        "Roedd Syr Gruffudd Llwyd, o Dregarnedd ym Môn, yn orwyr i Ednyfed Fychan, ac ef oedd y Cymro cyntaf i wasanaethu’n helaeth yn siryf yng Ngwynedd wedi’r goresgyniad. Roedd yn farchog i Edward o Gaernarfon, tywysog Seisnig cyntaf Cymru, cododd filwyr Cymreig i’r rhyfeloedd yn Fflandrys a’r Alban am ddwy flynedd ar bymtheg, a bu’n siryf yn ei dro ar Sir Gaernarfon, Môn a Meirionnydd. Ym mis Ionawr 1322 cipiodd gestyll yr Holt, y Trallwng a’r Waun. Cofiodd traddodiad Cymru ef fel arwr gwrthryfel; mae’r cofnodion yn dangos gŵr y llys a safodd gyda’i frenin hyd y diwedd.[[cite:d1r-gllwyd-dwb]]",
        "|| Enw | Gruffudd ap Rhys ap Gruffudd ab Ednyfed, a elwid Syr Gruffudd Llwyd[[cite:d1r-gllwyd-dwb]]",
        "|| Arglwydd | Tregarnedd ym Môn a Dinorwig yn Arfon[[cite:d1r-gllwyd-dwb]]",
        "|| Hen daid | Ednyfed Fychan, distain Llywelyn Fawr[[cite:d1r-gllwyd-dwb]]",
        "|| Siryf | Sir Gaernarfon, Môn a Meirionnydd, 1301–1327[[cite:d1r-gllwyd-dwb]]",
        "|| Gwraig | Gwenllian, merch Cynan ap Maredudd[[cite:d1r-gllwyd-dwb]]",
        "|| Etifedd | Ei fab Ieuan[[cite:d1r-gllwyd-dwb]]",
        "|| Bu farw | Ychydig cyn 12 Gorffennaf 1335[[cite:d1r-gllwyd-dwb]]",
        "## Llinach Ednyfed",
        "Deuai Gruffudd o un o deuluoedd mawr Gwynedd. Ei hen daid, Ednyfed Fychan, oedd distain Gwynedd dan Lywelyn Fawr, o tua 1215 hyd ei farw yn 1246.[[cite:d1r-gllwyd-dwb,pm-ednyfed-dwb]]",
        "Am ei wasanaeth rhoddodd Llywelyn diroedd i Ednyfed ym Môn, Nant Conwy, Arllechwedd a Chreuddyn, a chaniatáu i’w deulu ddal eu tiroedd unrhyw le yng Nghymru yn rhydd o bob dyled ond gwasanaeth mewn rhyfel. Hyd yn oed cyn 1282 roedd disgynyddion Ednyfed yn deulu cyfoethog o swyddogion gwladol, rhagflaenwyr yr uchelwyr Cymreig, gyda thiroedd mor bell â Llansadwrn yn Sir Gaerfyrddin.[[cite:pm-ednyfed-dwb]]",
        "Bu dau o feibion Ednyfed, Goronwy a Thudur, yn ddistain yn eu tro i Lywelyn ap Gruffudd. O Oronwy y daeth Tuduriaid Penmynydd, ac felly ymhen amser Owain Tudur a Harri VII.[[cite:pm-ednyfed-dwb]] O’r un cyff yr oedd Gruffudd Llwyd.",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, ei hen daid",
        "## Tregarnedd",
        "Mae’r achau Cymreig yn galw Gruffudd yn arglwydd Tregarnedd ym Môn a Dinorwig yn Arfon. Daliai dir yn Nhwynan a mannau eraill yng ngogledd sir Ddinbych ddiweddarach, yn Llansadwrn yn Sir Gaerfyrddin ac yn Llanrhystud yng Ngheredigion.[[cite:d1r-gllwyd-dwb]]",
        "Mae Tregarnedd tua milltir o Langefni. Cofnododd Samuel Lewis, yn ysgrifennu yn 1849, mai hen gartref Ednyfed Fychan ydoedd, wedi ei enwi ar ôl carnedd fawr mewn cae gerllaw, a man geni Syr Gruffudd Llwyd. Mae’n sôn hefyd am gadarnle â ffos o’i gwmpas o’r enw Ynys Gefni, a gododd Gruffudd yn y gors gerllaw.[[cite:t3a-lewis-llangefni]]",
        "## Teulu a wasanaethodd y brenin",
        "Roedd perthnasau agosaf Gruffudd wedi cymryd ochr y brenin. Bu ei dad, Rhys ap Gruffudd, a’i ewythr, Syr Hywel ap Gruffudd, yn gefnogwyr gweithgar a dibynadwy i Edward I yn rhyfel 1282 hyd 1284.[[cite:d1r-gllwyd-dwb]]",
        "Collodd Syr Hywel ei fywyd ym mis Tachwedd 1282 ar ‘bont Môn’, y bont gychod a daflodd byddin Edward ar draws y Fenai.[[cite:d1r-gllwyd-dwb]] Mae Coflein yn adrodd sut y croesodd gwŷr y brenin hi o Fôn a chael eu dal ar lan y tir mawr gan y llanw’n troi.[[cite:g05-coflein-moel]] Gan Hywel y cafodd Gruffudd Lanrhystud; daeth Tregarnedd a thiroedd Dinbych iddo pan fu farw ei dad yn gynnar yn 1284.[[cite:d1r-gllwyd-dwb]]",
        "Tyfodd i fyny yng ngwasanaeth y brenin. Ymunodd â llys y frenhines Eleanor, ac yn 1283 fe’i derbyniwyd i lys y brenin ei hun yn iwmon.[[cite:d1r-gllwyd-dwb]]",
        "## Marchog y tywysog",
        "Ar 25 Ebrill 1284 ganwyd mab i’r frenhines yng Nghaernarfon, Edward o Gaernarfon. Yn 1301 fe’i cyflwynwyd i uchelwyr Cymru fel eu tywysog, tywysog Seisnig cyntaf Cymru.[[cite:g05-cadw-caernarfon-more]]",
        "Roedd Gruffudd eisoes yn farchog pan dalodd wrogaeth i’r tywysog newydd yn 1301, ac ymunodd â llys y tywysog.[[cite:d1r-gllwyd-dwb]] Ymddiriedai Edward yn fawr ynddo, yn gyntaf yn dywysog ac yna’n frenin.[[cite:d1r-gllwyd-dwb]]",
        "-> event-an-english-prince-of-wales.html | Tywysog Seisnig ar Gymru, 1301",
        "## Siryf yng Ngwynedd",
        "Wedi 1284 roedd Statud Rhuddlan wedi gosod Môn, Sir Gaernarfon a Meirionnydd dan ustus Eryri yng Nghaernarfon, pob un â’i siryf a’i lys sir. Âi’r siryf o amgylch pob cwmwd ddwywaith y flwyddyn i gynnal ei lys yno.[[cite:g19-bowen-statute,g05-cadw-rhuddlan-more]]",
        "Gruffudd oedd y Cymro cyntaf i’w gyflogi’n helaeth yn siryf yng Ngogledd Cymru: yn Sir Gaernarfon o 1301 hyd 1305 ac eto o 1308 hyd 1310, ym Môn o 1305 hyd 1306, ac ym Meirionnydd o 1314 hyd 1316 ac eto o 1321 hyd 1327. Bu’n fforestydd Gogledd Cymru o 1307 hyd 1317.[[cite:d1r-gllwyd-dwb]]",
        "Fel siryf Meirionnydd mae’n debyg iddo wneud Harlech yn un o’i brif ganolfannau. Cafodd Arnold Taylor fod dau dŵr pont, trigain a deugain troedfedd o uchder, wedi eu codi yn y ffos o flaen porth y castell yn 1323 a 1324, yn ei amser ef yno.[[cite:ha-tay-later]]",
        "-> event-statute-of-rhuddlan.html | Statud Rhuddlan, 1284",
        "-> place-harlech.html | Castell Harlech",
        "## Y Cymry yn rhyfeloedd y brenin",
        "O 1297 hyd 1314, medd y Bywgraffiadur, Gruffudd oedd prif gynullydd milwyr y brenin yng Ngogledd Cymru i bob pwrpas. Dro ar ôl tro cododd fintai o Gymry i wasanaethu yn Fflandrys ac yn yr Alban, a gwasanaethodd ef ei hun yn y ddau ryfel.[[cite:d1r-gllwyd-dwb]]",
        "## Y Waun, yr Holt a’r Trallwng, 1322",
        "Yn 1321 wynebodd Edward II un o argyfyngau mawr ei deyrnasiad. Cododd cynghrair o farwniaid y Mers yn ei erbyn, dan arweiniad Roger Mortimer o’r Waun, a oedd yn ustus Cymru ar y pryd. Gorchmynnodd y brenin i Ruffudd godi gwŷr yng Ngogledd Cymru ac ymuno ag ef, gan ddarostwng unrhyw wrthryfelwyr ar y ffordd.[[cite:d1r-gllwyd-dwb]]",
        "Ym mis Ionawr 1322 trawodd Gruffudd. Cipiodd nifer o gestyll, yn eu plith yr Holt, y Trallwng a chadarnle Mortimer ei hun yn y Waun, ac ildiodd y Mortimeriaid i’r brenin heb ymladd ymhellach.[[cite:d1r-gllwyd-dwb]]",
        "Roeddent yn lleoedd cryfion. Dechreuwyd y Waun yn fuan wedi 1295 i Roger Mortimer, yn ganolfan i’w arglwyddiaeth newydd y Waun, efallai i gynllun Meistr James o St George.[[cite:g24-cadw-chirk]] Codwyd yr Holt, ar afon Dyfrdwy, o tua 1282 gan John de Warenne ar gynllun pum ochr anarferol gyda phum tŵr crwn uchel.[[cite:g24-wrexhamcom-holtcastle]] Ailgodwyd castell arglwyddi Powys yn y Trallwng tua 1300.[[cite:g02-cadw-powis]]",
        "-> place-chirk.html | Castell y Waun",
        "-> place-powis.html | Castell Powis, y Trallwng",
        "## Arwr 1322",
        "Daeth traddodiad Cymru i gofio’r ymgyrch aeaf honno fel gwrthryfel y Cymry yn erbyn swyddogion y brenin yng Nghymru, gyda Syr Gruffudd Llwyd yn arwr iddo.[[cite:d1r-gllwyd-dwb]]",
        "Yn 1915 dangosodd J. Goronwy Edwards yr hyn a ddengys y cofnodion: fod Gruffudd yn gweithredu mewn cysylltiad clos â’r brenin, a’i fod drwy gipio’r Waun wedi gwneud y gwasanaeth mwyaf iddo.[[cite:d1r-gllwyd-dwb]] Y naill ffordd neu’r llall, yng Ngogledd Cymru y codwyd y gwŷr a gipiodd y cestyll hynny, ac fe’u harweiniwyd gan Gymro o linach Ednyfed.",
        "## Ffyddlon hyd y diwedd",
        "Glynodd Gruffudd wrth Edward II hyd gwymp y brenin. Yn 1327 llwyddodd i osgoi ymddangos fel un o gynrychiolwyr Meirionnydd yn y senedd a welodd ffurfioldebau olaf diorseddu Edward.[[cite:d1r-gllwyd-dwb]] Mae un o’r cofnodion olaf amdano, yn 1331, yn ei ddangos ymhlith gwŷr a oedd, mae’n amlwg, o blaid rhoi Mortimer, hen elyn Edward, i farwolaeth y flwyddyn cynt.[[cite:d1r-gllwyd-dwb]]",
        "Bu farw ychydig cyn 12 Gorffennaf 1335. Ei etifedd oedd ei fab Ieuan, ac mae’r achau’n rhoi iddo saith merch o’i wraig Gwenllian, merch Cynan ap Maredudd.[[cite:d1r-gllwyd-dwb]] Ddeng mlynedd wedi ei farw soniwyd amdano o hyd yng Ngogledd Cymru fel ‘gŵr y llys’.[[cite:d1r-gllwyd-dwb]]",
        "## Y marchogion Cymreig ar ei ôl",
        "Gwasanaethodd marchogion Cymreig eraill y goron ar ei ôl. Enillodd Syr Hywel ap Gruffudd o Eifionydd, Hywel y Fwyall, enwogrwydd yn rhyfeloedd Edward III yn Ffrainc, fe’i hurddwyd yn farchog yn 1355 a’i wneud yn gwnstabl Cricieth yn 1359.[[cite:b3h-gsr-hywel]]",
        "Cymerodd ei geraint ym Mhenmynydd ffordd arall. Roedd tri o feibion Tudur ap Goronwy, o linach Ednyfed, yng ngosgordd Richard II, ac roedd y brodyr a oedd yn fyw ymhlith prif gefnogwyr Owain Glyndŵr.[[cite:g19-dwb-ednyfed]] Eu brawd Maredudd oedd tad Owain Tudur a hen daid Harri VII.[[cite:g19-dwb-ednyfed]]",
        "-> person-hywel-y-fwyall.html | Hywel y Fwyall",
        "-> person-owain-tudur.html | Owain Tudur",
        "-> era-glyndwr.html | Cymru Glyndŵr 1282 – 1485",
    ],
)

LONG["gruffudd-young"] = dict(
    refs=[GLENDOWER, REVOLT, WELSH_RECORDS_PARIS, BRADLEY, ADAM_USK, DWB],
    en=[
        "Gruffudd Young was a churchman of Bangor and St Davids who became Owain Glyndŵr’s chancellor. In 1404 he went to Paris and helped to make a treaty of alliance between the prince of Wales and the king of France. He is thought to have shaped the plan behind the Pennal Letter of 1406: a Welsh church with its own archbishop at St Davids, clergy who spoke the language of the people, and two universities for Wales. He became bishop of Bangor and then of St Davids, and he kept faith with his prince to the end.[[cite:d1r-young-dwb,gl-ogs-1404,k5-ogs-pennal]]",
        "|| Name | Gruffudd Young, also written Yonge[[cite:d1r-young-dwb,ha-brad-court]]",
        "|| Born | About 1370[[cite:d1r-young-dwb]]",
        "|| Office | Chancellor of Owain Glyndŵr[[cite:d1r-young-dwb,gl-ogs-1404]]",
        "|| Embassy | Paris, 1404: the treaty with France[[cite:d1r-young-dwb,gl-ogs-1404]]",
        "|| Bishop of | Bangor and St Davids, 1407; later Ross and Hippo[[cite:d1r-young-dwb]]",
        "|| Last heard of | Alive in 1432[[cite:d1r-young-dwb]]",
        "## A churchman of Wales",
        "Gruffudd Young was born about 1370. He won the favour of Anne of Bohemia, the queen of Richard II, and between 1391 and 1403 he held a long list of church livings in the dioceses of Bangor and St Davids: Llanynys, Llanbadarn Fawr, and canon’s places at Garthbrengi, Boughrood, Lampeter and Bangor.[[cite:d1r-young-dwb]] He rose to be vicar-general of St Davids, the bishop’s deputy, and archdeacon of Merioneth.[[cite:d1r-young-dwb]]",
        "These were old and honoured places. Gerald of Wales wrote that Llanbadarn Fawr had once been a cathedral.[[cite:s3-gerald-ceredigion]] St Davids had been a monastery since at least the seventh century, where Latin annals were kept from the eighth, and a source of the ninth century already calls it an archbishopric. Coflein calls its cathedral the most important medieval church building in Wales.[[cite:lp-stdavids-coflein]]",
        "-> place-llanbadarn.html | Llanbadarn Fawr",
        "-> place-stdavids.html | St Davids",
        "## Owain’s chancellor",
        "On 16 September 1400 Owain Glyndŵr rose with his kinsmen, and in 1404 he took Aberystwyth and Harlech.[[cite:gl-owain-dwb]] About 1403 Gruffudd Young joined him and became his chancellor.[[cite:d1r-young-dwb]] The Owain Glyndŵr Society dates the appointment to 10 May 1404, at Dolgellau, where Owain also made John Hanmer his special ambassador.[[cite:gl-ogs-1404]]",
        "That same day Owain wrote from Dolgellau to the king of France as ‘Prince of Wales’.[[cite:cf-wylie-1404]] On 21 June 1404 he held his first parliament at Machynlleth.[[cite:gl-ogs-1404]] Bradley wrote that four persons of standing came to it from every cantref.[[cite:ha-brad-1405]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> event-parliament-at-machynlleth.html | The parliament at Machynlleth, 1404",
        "## The treaty with France",
        "In 1404 Gruffudd Young was in Paris. The Dictionary names John Trevor beside him, and the Owain Glyndŵr Society names John Hanmer, Owain’s brother-in-law.[[cite:d1r-young-dwb,k5-ogs-statesman]] On 14 June the French opened formal talks with ‘the magnificent and mighty Owen, Prince of Wales’.[[cite:k5-histtoday]]",
        "On 14 July 1404 Gruffudd Young and John Hanmer concluded a treaty of alliance with Charles VI.[[cite:gl-ogs-1404]] It was made for France by Jacques de Bourbon, count of La Marche, against ‘Henry of Lancaster’, and Owain sent the French a list of the harbours of Wales.[[cite:k5-dnb-owain]]",
        "It was not empty paper. Owain ratified the treaty in January 1405, and that summer a French army sailed from Brest and landed at Milford. With Owain’s men it marched through south Wales as far as Woodbury Hill, within eight miles of Worcester.[[cite:k5-ogs-1405camp,k5-ogs-statesman]]",
        "-> event-wales-and-france-make-a-treaty.html | Wales and France make a treaty, 1404",
        "-> event-the-french-land.html | The French land, 1405",
        "## At Owain’s court",
        "Late in 1404 Harlech became the home of Owain’s court and family, and one of the two places, with Machynlleth, where he called his parliaments.[[cite:ha-tay-glyndwr]] A. G. Bradley pictured the castle that winter as the gathering place of the poets and of Owain’s faithful captains. ‘Yonge the Chancellor’, the bishop of Bangor and Bishop Trefor of St Asaph, he wrote, ‘were at Harlech beyond a doubt’, and with them was Iolo Goch, Owain’s chief poet.[[cite:ha-brad-court]]",
        "-> place-harlech.html | Harlech Castle",
        "-> person-iolo-goch.html | Iolo Goch",
        "## The Pennal policy",
        "In those years the Church in the West had two popes, one at Rome and one at Avignon. The Dictionary of Welsh Biography thinks it was probably Gruffudd Young who shaped the ‘Pennal policy’, by which Owain agreed to turn the Welsh church from Rome to Benedict XIII of Avignon, the pope France obeyed.[[cite:d1r-young-dwb,wi-canolfan-pennal2]]",
        "On 8 March 1406 Owain’s envoys brought him the French king’s articles. ‘Following the advice of our council,’ Owain wrote, ‘we have called together the nobles of our race, the prelates of our Principality and others.’[[cite:wi-canolfan-pennal2]]",
        "The letter they made was dated at Pennal, near Machynlleth, on 31 March 1406, and sent in Latin to the king of France.[[cite:k5-ogs-pennal,wi-brad-pennal]] Owain would recognise Benedict as pope. In return St Davids was to be restored as the metropolitan church of Wales, with the names of twenty-four archbishops after Dewi, and under it the sees of Wales and of the English border as far as Exeter, Bath, Hereford, Worcester and Lichfield.[[cite:wi-canolfan-pennal2]]",
        "The letter asked for clergy ‘who know our language’, for the churches of Wales to keep their own income instead of paying it to English monasteries, and for ‘two universities or places of general study, namely, one in north Wales and the other in south Wales’.[[cite:wi-canolfan-pennal2]]",
        "> Given at Pennal on the thirty-first day of March, A.D. 1406, and in the sixth year of our rule | The Pennal Letter, translation of 1910",
        "The original is kept in the Archives nationales in Paris. Facsimiles made by the National Library of Wales, with the seal cast again from moulds of the original, were given to the church of St Peter ad Vincula at Pennal, to the Owain Glyndŵr Centre at Machynlleth and to other places in Wales.[[cite:k5-ogs-pennal,g20-canolfan-pennal]]",
        "-> event-the-pennal-letter.html | The Pennal Letter, 1406",
        "-> story-pennal-letter.html | The Pennal Letter: the long read",
        "-> place-pennal.html | Pennal",
        "## Bishop of Bangor and St Davids",
        "In February 1407 Gruffudd Young was made bishop of Bangor, and in April of the same year he was moved to St Davids, the see the Pennal policy meant to be the mother church of Wales.[[cite:d1r-young-dwb]]",
        "By 1408 Owain’s power was waning, but Gruffudd Young kept in touch with him to the end.[[cite:d1r-young-dwb]] Owain was never taken. He is not heard of after 1412, and he probably died in 1416.[[cite:gl-owain-dwb]]",
        "-> place-bangor.html | Bangor Cathedral",
        "## The last years abroad",
        "In 1417 the Council of Constance brought the long division of the Church to an end with the election of Pope Martin V, and Gruffudd Young left the Avignon side.[[cite:d1r-young-dwb]]",
        "Martin made him bishop of Ross in 1418, though he never truly held that see. In 1423 he was moved to the see of Hippo ‘in partibus infidelium’, a bishop’s title without a flock, and he was allowed to hold church livings in the French provinces of Reims and Tours.[[cite:d1r-young-dwb]] He was still calling himself bishop of Ross in 1430, and he was alive in 1432.[[cite:d1r-young-dwb]]",
        "## How he is remembered",
        "His name stands beside Owain’s at the high point of the war, when Wales had its own prince, its own parliament and an ally across the sea.[[cite:gl-ogs-1404,d1r-young-dwb]]",
        "The Dictionary of Welsh Biography says that Owain held to the ideas of a Welsh parliament and an independent Welsh church.[[cite:gl-owain-dwb]] The church plan, in the Dictionary’s view, was very likely Gruffudd Young’s own work.[[cite:d1r-young-dwb]] Bradley noted that the call for Welsh-speaking clergy, ‘from the metropolitan down to the curate’, would be made again and again in later centuries.[[cite:wi-brad-pennal]]",
        "Today a facsimile of the Pennal Letter is on show in the Parliament House at Machynlleth.[[cite:k5-ogs-parliaments]]",
        "-> town-machynlleth.html | Machynlleth",
        "-> event-glyndwrs-rising.html | Glyndŵr’s rising, 1400",
        "-> era-glyndwr.html | Glyndŵr’s Wales 1282 – 1485",
    ],
    cy=[
        "Gŵr eglwysig o Fangor a Thyddewi oedd Gruffudd Young a ddaeth yn ganghellor i Owain Glyndŵr. Yn 1404 aeth i Baris a helpu i wneud cytundeb cynghrair rhwng tywysog Cymru a brenin Ffrainc. Credir mai ef a luniodd y cynllun y tu ôl i Lythyr Pennal yn 1406: eglwys Gymreig gyda’i harchesgob ei hun yn Nhyddewi, clerigwyr a siaradai iaith y bobl, a dwy brifysgol i Gymru. Daeth yn esgob Bangor ac yna Tyddewi, a chadwodd yn ffyddlon i’w dywysog hyd y diwedd.[[cite:d1r-young-dwb,gl-ogs-1404,k5-ogs-pennal]]",
        "|| Enw | Gruffudd Young, a ysgrifennir hefyd Yonge[[cite:d1r-young-dwb,ha-brad-court]]",
        "|| Ganed | Tua 1370[[cite:d1r-young-dwb]]",
        "|| Swydd | Canghellor Owain Glyndŵr[[cite:d1r-young-dwb,gl-ogs-1404]]",
        "|| Llysgenhadaeth | Paris, 1404: y cytundeb â Ffrainc[[cite:d1r-young-dwb,gl-ogs-1404]]",
        "|| Esgob | Bangor a Thyddewi, 1407; wedyn Ross a Hippo[[cite:d1r-young-dwb]]",
        "|| Clywir amdano olaf | Yn fyw yn 1432[[cite:d1r-young-dwb]]",
        "## Gŵr eglwysig o Gymru",
        "Ganed Gruffudd Young tua 1370. Enillodd ffafr Anne o Bohemia, brenhines Richard II, a rhwng 1391 a 1403 daliodd restr hir o fywiolaethau eglwysig yn esgobaethau Bangor a Thyddewi: Llanynys, Llanbadarn Fawr, a lleoedd canon yng Ngarthbrengi, Bochrwyd, Llanbedr Pont Steffan a Bangor.[[cite:d1r-young-dwb]] Cododd i fod yn ficer cyffredinol Tyddewi, dirprwy’r esgob, ac yn archddiacon Meirionnydd.[[cite:d1r-young-dwb]]",
        "Roedd y rhain yn lleoedd hen ac anrhydeddus. Ysgrifennodd Gerallt Gymro fod Llanbadarn Fawr unwaith yn eglwys gadeiriol.[[cite:s3-gerald-ceredigion]] Bu Tyddewi’n fynachlog ers y seithfed ganrif o leiaf, lle cedwid annalau Lladin o’r wythfed, ac mae ffynhonnell o’r nawfed ganrif eisoes yn ei galw’n archesgobaeth. Mae Coflein yn galw ei heglwys gadeiriol yr adeilad eglwysig canoloesol pwysicaf yng Nghymru.[[cite:lp-stdavids-coflein]]",
        "-> place-llanbadarn.html | Llanbadarn Fawr",
        "-> place-stdavids.html | Tyddewi",
        "## Canghellor Owain",
        "Ar 16 Medi 1400 cododd Owain Glyndŵr gyda’i geraint, ac yn 1404 cipiodd Aberystwyth a Harlech.[[cite:gl-owain-dwb]] Tua 1403 ymunodd Gruffudd Young ag ef a dod yn ganghellor iddo.[[cite:d1r-young-dwb]] Mae Cymdeithas Owain Glyndŵr yn dyddio’r penodi i 10 Mai 1404, yn Nolgellau, lle gwnaeth Owain John Hanmer hefyd yn llysgennad arbennig iddo.[[cite:gl-ogs-1404]]",
        "Yr un diwrnod ysgrifennodd Owain o Ddolgellau at frenin Ffrainc fel ‘Tywysog Cymru’.[[cite:cf-wylie-1404]] Ar 21 Mehefin 1404 cynhaliodd ei senedd gyntaf ym Machynlleth.[[cite:gl-ogs-1404]] Ysgrifennodd Bradley fod pedwar gŵr o bwys wedi dod iddi o bob cantref.[[cite:ha-brad-1405]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr",
        "-> event-parliament-at-machynlleth.html | Y senedd ym Machynlleth, 1404",
        "## Y cytundeb â Ffrainc",
        "Yn 1404 roedd Gruffudd Young ym Mharis. Mae’r Bywgraffiadur yn enwi John Trefor wrth ei ochr, ac mae Cymdeithas Owain Glyndŵr yn enwi John Hanmer, brawd-yng-nghyfraith Owain.[[cite:d1r-young-dwb,k5-ogs-statesman]] Ar 14 Mehefin agorodd y Ffrancwyr drafodaethau ffurfiol ag ‘Owain fawreddog a nerthol, Tywysog Cymru’.[[cite:k5-histtoday]]",
        "Ar 14 Gorffennaf 1404 gwnaeth Gruffudd Young a John Hanmer gytundeb cynghrair â Siarl VI.[[cite:gl-ogs-1404]] Fe’i gwnaed dros Ffrainc gan Jacques de Bourbon, iarll La Marche, yn erbyn ‘Harri o Lancaster’, ac anfonodd Owain restr o borthladdoedd Cymru at y Ffrancwyr.[[cite:k5-dnb-owain]]",
        "Nid papur gwag mohono. Cadarnhaodd Owain y cytundeb ym mis Ionawr 1405, a’r haf hwnnw hwyliodd byddin o Ffrainc o Brest a glanio yn Aberdaugleddau. Gyda gwŷr Owain ymdeithiodd drwy dde Cymru cyn belled â Woodbury Hill, o fewn wyth milltir i Gaerwrangon.[[cite:k5-ogs-1405camp,k5-ogs-statesman]]",
        "-> event-wales-and-france-make-a-treaty.html | Cymru a Ffrainc yn gwneud cytundeb, 1404",
        "-> event-the-french-land.html | Y Ffrancwyr yn glanio, 1405",
        "## Yn llys Owain",
        "Yn hwyr yn 1404 daeth Harlech yn gartref i lys a theulu Owain, ac yn un o’r ddau le, gyda Machynlleth, lle galwodd ei seneddau.[[cite:ha-tay-glyndwr]] Darluniodd A. G. Bradley y castell y gaeaf hwnnw fel man cyfarfod y beirdd a chapteiniaid ffyddlon Owain. Roedd ‘Yonge y Canghellor’, esgob Bangor a’r Esgob Trefor o Lanelwy, meddai, yn Harlech ‘heb os’, a chyda hwy roedd Iolo Goch, prif fardd Owain.[[cite:ha-brad-court]]",
        "-> place-harlech.html | Castell Harlech",
        "-> person-iolo-goch.html | Iolo Goch",
        "## Polisi Pennal",
        "Yn y blynyddoedd hynny roedd gan Eglwys y Gorllewin ddau bab, un yn Rhufain ac un yn Avignon. Cred y Bywgraffiadur Cymreig mai Gruffudd Young, mae’n debyg, a luniodd ‘bolisi Pennal’, pan gytunodd Owain i droi eglwys Cymru o Rufain at Bened XIII yn Avignon, y pab a ufuddhâi Ffrainc iddo.[[cite:d1r-young-dwb,wi-canolfan-pennal2]]",
        "Ar 8 Mawrth 1406 daeth negeswyr Owain ag erthyglau brenin Ffrainc iddo. ‘Ar gyngor ein cynghorwyr,’ ysgrifennodd Owain, ‘galwasom ynghyd uchelwyr ein cenedl, preladiaid ein Tywysogaeth ac eraill.’[[cite:wi-canolfan-pennal2]]",
        "Dyddiwyd y llythyr a luniwyd ganddynt ym Mhennal, ger Machynlleth, ar 31 Mawrth 1406, a’i anfon yn Lladin at frenin Ffrainc.[[cite:k5-ogs-pennal,wi-brad-pennal]] Byddai Owain yn cydnabod Bened yn bab. Yn gyfnewid roedd Tyddewi i’w hadfer yn eglwys fetropolitan Cymru, gydag enwau pedwar archesgob ar hugain ar ôl Dewi, a than ei hawdurdod esgobaethau Cymru a gororau Lloegr cyn belled ag Exeter, Caerfaddon, Henffordd, Caerwrangon a Lichfield.[[cite:wi-canolfan-pennal2]]",
        "Gofynnai’r llythyr am glerigwyr ‘sy’n gwybod ein hiaith’, i eglwysi Cymru gadw eu hincwm eu hunain yn lle ei dalu i fynachlogydd Lloegr, ac am ‘ddwy brifysgol neu fan astudio cyffredinol, sef un yng ngogledd Cymru a’r llall yn ne Cymru’.[[cite:wi-canolfan-pennal2]]",
        "> Rhoddwyd ym Mhennal ar yr unfed dydd ar ddeg ar hugain o Fawrth 1406, ac yn y chweched flwyddyn o’n teyrnasiad | Llythyr Pennal, cyfieithiad 1910",
        "Cedwir y gwreiddiol yn yr Archives nationales ym Mharis. Rhoddwyd copïau a wnaed gan Lyfrgell Genedlaethol Cymru, gyda’r sêl wedi ei bwrw eto o fowldiau’r gwreiddiol, i eglwys Sant Pedr ad Vincula ym Mhennal, i Ganolfan Owain Glyndŵr ym Machynlleth ac i leoedd eraill yng Nghymru.[[cite:k5-ogs-pennal,g20-canolfan-pennal]]",
        "-> event-the-pennal-letter.html | Llythyr Pennal, 1406",
        "-> story-pennal-letter.html | Llythyr Pennal: yr erthygl hir",
        "-> place-pennal.html | Pennal",
        "## Esgob Bangor a Thyddewi",
        "Ym mis Chwefror 1407 gwnaed Gruffudd Young yn esgob Bangor, ac ym mis Ebrill yr un flwyddyn symudwyd ef i Dyddewi, yr esgobaeth y bwriadai polisi Pennal iddi fod yn fam-eglwys Cymru.[[cite:d1r-young-dwb]]",
        "Erbyn 1408 roedd grym Owain yn edwino, ond cadwodd Gruffudd Young mewn cysylltiad ag ef hyd y diwedd.[[cite:d1r-young-dwb]] Ni ddaliwyd Owain erioed. Ni chlywir amdano wedi 1412, ac mae’n debyg iddo farw yn 1416.[[cite:gl-owain-dwb]]",
        "-> place-bangor.html | Eglwys Gadeiriol Bangor",
        "## Y blynyddoedd olaf dramor",
        "Yn 1417 daeth Cyngor Constance â rhwyg hir yr Eglwys i ben gydag ethol y Pab Martin V, a gadawodd Gruffudd Young ochr Avignon.[[cite:d1r-young-dwb]]",
        "Gwnaeth Martin ef yn esgob Ross yn 1418, er na ddaliodd yr esgobaeth honno erioed mewn gwirionedd. Yn 1423 symudwyd ef i esgobaeth Hippo ‘in partibus infidelium’, teitl esgob heb braidd, a chaniatawyd iddo ddal bywiolaethau eglwysig yn nhaleithiau Reims a Tours yn Ffrainc.[[cite:d1r-young-dwb]] Galwai ei hun yn esgob Ross o hyd yn 1430, ac roedd yn fyw yn 1432.[[cite:d1r-young-dwb]]",
        "## Sut y’i cofir",
        "Saif ei enw wrth ymyl enw Owain ar anterth y rhyfel, pan oedd gan Gymru ei thywysog ei hun, ei senedd ei hun a chynghreiriad dros y môr.[[cite:gl-ogs-1404,d1r-young-dwb]]",
        "Dywed y Bywgraffiadur Cymreig fod Owain yn glynu wrth y syniad o senedd Gymreig ac eglwys Gymreig annibynnol.[[cite:gl-owain-dwb]] Gwaith Gruffudd Young ei hun, ym marn y Bywgraffiadur, oedd cynllun yr eglwys yn fwy na thebyg.[[cite:d1r-young-dwb]] Nododd Bradley y byddai’r alwad am glerigwyr Cymraeg eu hiaith, ‘o’r archesgob i lawr i’r curad’, yn cael ei gwneud dro ar ôl tro yn y canrifoedd wedyn.[[cite:wi-brad-pennal]]",
        "Heddiw mae copi o Lythyr Pennal i’w weld yn y Senedd-dy ym Machynlleth.[[cite:k5-ogs-parliaments]]",
        "-> town-machynlleth.html | Machynlleth",
        "-> event-glyndwrs-rising.html | Gwrthryfel Glyndŵr, 1400",
        "-> era-glyndwr.html | Cymru Glyndŵr 1282 – 1485",
    ],
)
