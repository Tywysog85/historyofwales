"""Castell Dinefwr: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Dinefwr set (place, the Lord Rhys, Hywel Dda, the rising of 1287, the battle of 1257) are all kept here, prefix dn-."""
from person_long_common import src

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)


CITES["dn-lloyd1-hywel"] = _s(
    "Lloyd, 1911, vol. I", "Lloyd, 1911, cyf. I",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, chapter X, ‘Hywel the Good’, pp. 332–343",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("Of all the rulers of medieval Wales only Hywel was honoured by later ages with the title ‘Good’, which first appears in the "
     "prefaces to the lawbooks; he was the son of Cadell ap Rhodri, and with his younger brother Clydog submitted to Edward the "
     "Elder in 918 as rulers of Seisyllwg; he married Elen, daughter of Llywarch ap Hyfaidd, the last of the old kings of Dyfed "
     "(died 904); when Clydog died two years later Seisyllwg and Dyfed together formed Deheubarth, from the Dyfi to the Tawe, the "
     "kingdom of Rhys ap Tewdwr and of the Lord Rhys; in 928 ‘Higuel rex perrexit ad romam’, a journey with no true parallel in the "
     "life of any other Welsh prince, made in the full prime of his life, and he ruled with vigour and marked intelligence for "
     "twenty years after; he probably took Alfred, in whose reign he was born, as his model; from 928 to 949 his name stands first "
     "among the Welsh names on every English charter that has them; in 937 the Britons of the south held aloof from the league "
     "against Wessex; his son Edwin bore an English name; the codes call him ‘by the grace of God king of all Wales’; in 942 Idwal "
     "Foel and his brother were killed fighting the English and Hywel became master of Gwynedd and, most probably, Powys, so that "
     "Wales was united almost as completely as at any time in its history, Morgannwg and Gwent keeping their own kings; it was "
     "then, no doubt, that he issued his coin, the only one known to have been struck for a Welsh king; the lawbooks agree that he "
     "called six men from each cantref to his hunting lodge of Y Tŷ Gwyn ar Daf, now Whitland, for the six weeks of Lent, and no "
     "other national gathering of the kind is recorded until the fifteenth century; the laws were the ancient customs of the "
     "people and could be changed only by national assent; Blegywryd ab Einon was the clerk and teacher of law to Hywel’s "
     "household, and the judge of his court was Gwrnerth Llwyd of Is Cennen; no copy of the original code survives; Hywel died in "
     "949 or 950, the Welsh annals calling him ‘rex brittonum’; ‘the conception of one law, valid for the whole of Wales, took its "
     "rise from the measures of Hywel … in this domain the Welsh people early arrived at national self-consciousness’.",
     "O holl reolwyr Cymru’r Oesoedd Canol dim ond Hywel a anrhydeddwyd gan yr oesoedd wedyn â’r teitl ‘Da’, a ymddengys gyntaf "
     "yn rhagymadroddion y llyfrau cyfraith; mab Cadell ap Rhodri ydoedd, a chyda’i frawd iau Clydog ymostyngodd i Edward yr "
     "Hynaf yn 918 fel rheolwyr Seisyllwg; priododd Elen, merch Llywarch ap Hyfaidd, yr olaf o hen frenhinoedd Dyfed (bu farw "
     "904); pan fu farw Clydog ddwy flynedd wedyn ffurfiodd Seisyllwg a Dyfed gyda’i gilydd Ddeheubarth, o Ddyfi i Dawe, teyrnas "
     "Rhys ap Tewdwr a’r Arglwydd Rhys; yn 928 ‘Higuel rex perrexit ad romam’, taith heb ei thebyg ym mywyd yr un tywysog Cymreig "
     "arall, a hynny ar anterth ei oes, a theyrnasodd yn egnïol ac yn ddeallus am ugain mlynedd wedyn; mae’n debyg mai Alffred, "
     "y ganed ef yn ei deyrnasiad, oedd ei batrwm; o 928 hyd 949 saif ei enw yn gyntaf ymhlith yr enwau Cymreig ar bob siarter "
     "Seisnig sy’n eu cynnwys; yn 937 cadwodd Brythoniaid y de draw o’r gynghrair yn erbyn Wessex; enw Saesneg oedd gan ei fab "
     "Edwin; geilw’r llyfrau ef ‘o ras Duw yn frenin Cymru oll’; yn 942 lladdwyd Idwal Foel a’i frawd yn ymladd â’r Saeson a daeth "
     "Hywel yn feistr ar Wynedd ac, yn ôl pob tebyg, ar Bowys, fel yr unwyd Cymru bron mor llwyr ag ar unrhyw adeg yn ei hanes, "
     "gyda Morgannwg a Gwent yn cadw’u brenhinoedd eu hunain; bryd hynny, yn ddiau, y bathodd ei geiniog, yr unig un y gwyddys "
     "iddi gael ei tharo i frenin Cymreig; cytuna’r llyfrau cyfraith iddo alw chwe gŵr o bob cantref i’w hendref hela, Y Tŷ Gwyn "
     "ar Daf, Hendy-gwyn heddiw, am chwe wythnos y Grawys, ac ni chofnodir yr un cynulliad cenedlaethol tebyg hyd y bymthegfed "
     "ganrif; hen arferion y bobl oedd y cyfreithiau, ac ni ellid eu newid heb gydsyniad y genedl; Blegywryd ab Einon oedd clerc "
     "ac athro cyfraith llys Hywel, a Gwrnerth Llwyd o Is Cennen oedd ynad ei lys; ni chadwyd copi o’r gyfraith wreiddiol; bu "
     "farw Hywel yn 949 neu 950, a’r cronicl Cymreig yn ei alw’n ‘rex brittonum’; yn ôl Lloyd, o waith Hywel y tarddodd y syniad o "
     "un gyfraith i Gymru gyfan, a thrwyddi y daeth y Cymry’n gynnar yn ymwybodol ohonynt eu hunain fel cenedl."),
    url=_ARCH + "historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt")

CITES["dn-lloyd2-dinefwr"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 513, 579–580, 619, 641, 683, 750 and 758",
    "J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("P. 513: with Rhys a prisoner in 1163, the question was whether he should be put back at Dinefwr; Henry II’s resolve to send "
     "him back rested on the knowledge that the Welsh were not to be dislodged from their last retreat. Pp. 579–580: on the Lord "
     "Rhys’s death his son Gruffudd’s claim to Dinefwr and the headship of Deheubarth was conceded; in 1195 Rhys Gryg and his "
     "young brother Maredudd won Dinefwr and Llandovery by an understanding with the men of the Great and Little Cantref, which "
     "spurred their father to one last effort. P. 619: in 1203 Maelgwn ap Rhys, with Gwenwynwyn, seized Dinefwr, and the next "
     "year he was driven out by a compact between his nephews and Rhys Gryg, who took Cantref Mawr. P. 641: in 1213 Rhys Gryg was "
     "defeated near Llandeilo, Dinefwr was captured and he fled to Ceredigion. P. 683: from 1230 Llywelyn ap Iorwerth styled "
     "himself prince of Aberffraw, the ‘principal seat’ to which tradition gave the first place, and as such held himself to be "
     "the natural lord of the prince of Dinefwr. P. 750: Maredudd ap Rhys died at his castle of Dryslwyn on 27 July 1271 and Rhys "
     "Fychan at Dinefwr on 17 August 1271. P. 758: in 1277 Rhys Wyndod surrendered Dinefwr and Llandovery, ‘which thus passed "
     "finally from the line of Rhys ap Tewdwr’.",
     "T. 513: gyda Rhys yn garcharor yn 1163, y cwestiwn oedd a ddylid ei roi’n ôl yn Ninefwr; seiliwyd penderfyniad Harri II i’w "
     "anfon yn ôl ar y ddealltwriaeth na ellid symud y Cymry o’u lloches olaf. Tt. 579–580: wedi marw’r Arglwydd Rhys cydnabuwyd "
     "hawl ei fab Gruffudd i Ddinefwr ac i benarglwyddiaeth Deheubarth; yn 1195 enillodd Rhys Gryg a’i frawd ifanc Maredudd "
     "Ddinefwr a Llanymddyfri drwy ddealltwriaeth â gwŷr y Cantref Mawr a’r Cantref Bychan, a sbardunodd hyn eu tad i un ymdrech "
     "olaf. T. 619: yn 1203 cipiodd Maelgwn ap Rhys, gyda Gwenwynwyn, Ddinefwr, a’r flwyddyn wedyn gyrrwyd ef allan drwy gytundeb "
     "rhwng ei neiaint a Rhys Gryg, a gymerodd y Cantref Mawr. T. 641: yn 1213 trechwyd Rhys Gryg ger Llandeilo, cipiwyd Dinefwr "
     "a ffodd ef i Geredigion. T. 683: o 1230 galwai Llywelyn ab Iorwerth ei hun yn dywysog Aberffraw, y ‘prif lys’ y rhoddai "
     "traddodiad y lle cyntaf iddo, ac fel hwnnw daliai mai ef oedd arglwydd naturiol tywysog Dinefwr. T. 750: bu farw Maredudd "
     "ap Rhys yn ei gastell yn Nryslwyn ar 27 Gorffennaf 1271 a Rhys Fychan yn Ninefwr ar 17 Awst 1271. T. 758: yn 1277 ildiodd "
     "Rhys Wyndod Ddinefwr a Llanymddyfri, ‘a aeth felly’n derfynol o law llinach Rhys ap Tewdwr’."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["dn-ac-1257"] = _s(
    "Annales Cambriae, 1257", "Annales Cambriae, 1257",
    "Annales Cambriæ, the year 1257 (pp. 91–95)",
    "ed. John Williams ab Ithel, Rolls Series (London: Longman, 1860), the Latin text; Internet Archive",
    "gol. John Williams ab Ithel, Cyfres y Rolls (Llundain: Longman, 1860), y testun Lladin; Internet Archive",
    ("Early in 1257 Llywelyn entered Powys and burned Welshpool, called to him the two barons of South Wales, Maredudd son of Rhys "
     "Gryg among them, burned Swansea and brought the Welsh of those lands under him, and went home before Easter. "
     "On the Wednesday after Pentecost Stephen Bauzan and many barons, with a host of strong fighting men, spent the night at "
     "Carmarthen; next day, armed, with many armoured horses and other gear of war, they set out to lay waste Ystrad Tywi and came, "
     "not without hindrance, to Llandeilo Fawr, where they camped without fear; the Welsh of Ceredigion and Ystrad Tywi, Maredudd "
     "son of Rhys Gryg and Maredudd son of Owain, with all their power, gathered round them in the woods, groves and valleys with "
     "great shouting, and all Friday harried them with spears and arrows; on Saturday, the vigil of Trinity, 2 June, the guide of the "
     "English, Rhys son of Rhys Mechyll, left them in danger and fled secretly with a few men to his castle of Dinefwr; the knights "
     "trusted in their iron armour, which could protect them no more than linen clothes; they set off boldly towards Cardigan, and "
     "the Welsh fought them from the woods from the first hour of the day until midday; at Coed Llathen the English lost all their "
     "victuals, the horses carrying their arms and baggage, and all their palfreys; about midday, fighting, they came to Cymerau, "
     "where the Welsh, with God’s help, fell upon them, threw them from their armoured horses and trampled them in the marshes, "
     "ditches and valleys; more than three thousand fell that day, few or none of the knights escaped, and the Welsh went home safe "
     "and sound with spoils, armoured horses and arms, giving thanks to God; on Trinity Sunday two hundred English less six fell in "
     "Gower. A second manuscript says that many English, and Welsh who took the English side, were killed at Cymerau in Ystrad Tywi "
     "on the vigil of the Holy Trinity, the leaders being Stephen Bauzan for the English and Maredudd son of Rhys and Maredudd son of "
     "Owain for the Welsh.",
     "Yn gynnar ym 1257 aeth Llywelyn i mewn i Bowys a llosgi’r Trallwng, galw ato ddau farwn y De, Maredudd ap Rhys Gryg yn eu "
     "plith, llosgi Abertawe a darostwng Cymry’r tiroedd hynny, a mynd adref cyn y Pasg. "
     "Ar y dydd Mercher wedi’r Sulgwyn treuliodd Stephen Bauzan a llawer o farwniaid, gyda llu o ymladdwyr cryfion, y nos yng "
     "Nghaerfyrddin; drannoeth, yn arfog, gyda llawer o feirch mewn llurigau ac offer rhyfel eraill, cychwynasant i anrheithio "
     "Ystrad Tywi a dod, nid heb rwystr, hyd Landeilo Fawr, lle y gwersyllasant heb ofn; ymgasglodd Cymry Ceredigion ac Ystrad "
     "Tywi, Maredudd ap Rhys Gryg a Maredudd ab Owain, â’u holl nerth, o’u cwmpas yn y coedydd, y llwyni a’r cymoedd gyda bloeddio "
     "mawr, ac ar hyd y dydd Gwener poenasant hwy â gwaywffyn a saethau; ar y dydd Sadwrn, gŵyl y Drindod, 2 Mehefin, gadawodd "
     "tywysydd y Saeson, Rhys ap Rhys Mechyll, hwy mewn perygl a ffoi’n ddirgel gydag ychydig wŷr i’w gastell yn Ninefwr; "
     "ymddiriedai’r marchogion yn eu harfwisg haearn, na allai eu hamddiffyn mwy na dillad lliain; troesant yn hy tua Aberteifi, "
     "ac ymladdodd y Cymry â hwy o’r coedydd o awr gyntaf y dydd hyd hanner dydd; yng Nghoed Llathen collodd y Saeson eu holl "
     "fwyd, y meirch a gariai eu harfau a’u paciau, a’u holl balffreiau; tua hanner dydd, gan ymladd, daethant i Gymerau, lle "
     "y rhuthrodd y Cymry, â chymorth Duw, i’w canol, eu bwrw o’u meirch arfog a’u sathru yn y corsydd, y ffosydd a’r cymoedd; "
     "syrthiodd dros dair mil y diwrnod hwnnw, prin neb o’r marchogion a ddihangodd, ac aeth y Cymry adref yn ddianaf gydag "
     "ysbail, meirch arfog ac arfau, gan ddiolch i Dduw; ar Sul y Drindod syrthiodd dau gant namyn chwech o Saeson yng Ngŵyr. "
     "Dywed ail lawysgrif i lawer o Saeson, a Chymry a gymerai ochr y Saeson, gael eu lladd yng Nghymerau yn Ystrad Tywi ar ŵyl "
     "y Drindod Sanctaidd, a’r arweinwyr oedd Stephen Bauzan dros y Saeson a Maredudd ap Rhys a Maredudd ab Owain dros y Cymry."),
    url=_ARCH + "annalescambri20will/annalescambri20will_djvu.txt")

CITES["dn-paris-1257"] = _s(
    "Matthew Paris, 1257", "Matthew Paris, 1257",
    "Matthew Paris’s English History from the Year 1235 to 1273, vol. III, the year 1257, pp. 243–244",
    "trans. J. A. Giles (London: Henry G. Bohn, 1854); Internet Archive",
    "cyf. J. A. Giles (Llundain: Henry G. Bohn, 1854); Internet Archive",
    ("The monk of St Albans writes that the Welsh, seeing it was a matter of life or death, made a firm alliance, the men of the "
     "north joining those of the south, ‘a circumstance never before known’; they fell suddenly on the king’s army, which was in "
     "difficulty in a marshy place near a castle of theirs, where it had hoped to find refuge; caught ‘as it were between two "
     "millstones’, attacked in front and rear, it was routed, and Stephen Bauzan (‘Bancan’), ‘a dear friend of the king’, fell with "
     "other knights; he then gives a speech of Llywelyn to his men, ending ‘if we remain inseparable, we shall be invincible … It "
     "is better for us to die and to depart to the Lord, than to live in oppression’.",
     "Mae mynach Sant Alban yn ysgrifennu i’r Cymry, gan weld mai mater o fyw neu farw ydoedd, wneud cynghrair gadarn, gwŷr y "
     "gogledd yn uno â gwŷr y de, ‘peth na wyddid amdano erioed o’r blaen’; trawsant yn sydyn ar fyddin y brenin, a oedd mewn "
     "trafferth mewn lle corsiog ger un o’u cestyll hwy, lle y gobeithiai gael lloches; wedi’i dal ‘megis rhwng dau faen melin’, "
     "a’i tharo o’r blaen ac o’r tu ôl, fe’i chwalwyd, a syrthiodd Stephen Bauzan (‘Bancan’), ‘cyfaill annwyl i’r brenin’, gyda "
     "marchogion eraill; yna rhydd araith Llywelyn i’w wŷr, sy’n gorffen ‘os arhoswn yn anwahanadwy, ni ellir ein gorchfygu … "
     "Gwell inni farw a mynd at yr Arglwydd na byw dan ormes’."),
    url=_ARCH + "matthewparissen03rishgoog/matthewparissen03rishgoog_djvu.txt")

CITES["dn-morris-1277"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, pp. 124–125, 147 and 169–170",
    "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("In 1277 Pain de Chaworth struck up the Tywi, and by 11 April Rhys ap Maredudd, lord of the Vale of Tywi, surrendered his "
     "castle of Dinefwr; the treaty said the castle should be held in the king’s name, perhaps to be restored to him, and Rhys "
     "kept Dryslwyn; Dinefwr, far inland and at a bend of the river, became a base for the advance and, in Morris’s words, ‘the "
     "new strategic centre on the Towy’; £285 was spent at once on the defences of Dinefwr and Carreg Cennen; in 1282 Llywelyn "
     "set out Rhys’s complaints that some of his men had been killed by Pain’s followers at the time of the surrender; after the "
     "fight at Llandeilo Fawr in June 1282 the English kept a stronger garrison at Dinefwr than at Cardigan.",
     "Yn 1277 trawodd Pain de Chaworth i fyny dyffryn Tywi, ac erbyn 11 Ebrill ildiodd Rhys ap Maredudd, arglwydd Ystrad Tywi, ei "
     "gastell yn Ninefwr; dywedai’r cytundeb y delid y castell yn enw’r brenin, efallai i’w roi’n ôl iddo, a chadwodd Rhys "
     "Ddryslwyn; daeth Dinefwr, ymhell i mewn i’r tir ac ar dro yn yr afon, yn ganolfan i’r ymosodiad ac, yng ngeiriau Morris, yn "
     "‘ganolfan strategol newydd ar y Tywi’; gwariwyd £285 ar unwaith ar amddiffynfeydd Dinefwr a Charreg Cennen; yn 1282 "
     "gosododd Llywelyn gwynion Rhys allan, fod rhai o’i wŷr wedi’u lladd gan ddilynwyr Pain adeg yr ildio; wedi’r ymladd yn "
     "Llandeilo Fawr ym Mehefin 1282 cadwai’r Saeson garsiwn cryfach yn Ninefwr nag yn Aberteifi."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["dn-morris-1287"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, chapter VI, ‘Rhys’s rising’, pp. 204–218",
    "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("Rhys was Dominus de Estratewy, lord of the Vale of Tywi; as a descendant of an old line of princes and an invaluable ally of "
     "England he had his grievance, resenting the new shires and hundreds and the near-viceregal power of the justiciar Robert de "
     "Tibotot; Edward wrote from Gascony promising justice; 8 June 1287 was the first outbreak; the English still held his former "
     "stronghold of Dinefwr; he overran Is Cennen, driving John Giffard back to Builth, and seized Dinefwr, Carreg Cennen and "
     "Llandovery, as the Annales Cambriae say, and an English chronicler says he took a royal castle and left his wife there; he "
     "ravaged to the gates of Carmarthen, burned Swansea and reached Llanbadarn; the regent wrote on 14 June; within a month nearly "
     "11,000 foot were on the Tywi, most of them Welsh; Rhys never meant to be caught in a castle and took to the mountains; "
     "Dryslwyn was besieged from 15 August, with an engine and miners, a wall fell on the besiegers and killed William de "
     "Montchensy among others, and it was taken or surrendered about 5 September; in November Rhys seized Emlyn, failed to take "
     "Dinefwr by surprise and laid siege to it, until Tibotot relieved it on 2 December with 1,200–1,300 Welsh foot and next day "
     "went up the Cothi to Brechfa ‘to seek Rhys’; Emlyn fell by 20 January 1288 after the engine from Dryslwyn had been hauled "
     "there by sixty oxen with 480 stones from the beach below Cardigan; Rhys was at large till 1291, and in 1289 a writ warned "
     "that he might escape to Ireland; he was at last caught and sent to the king for sentence at York.",
     "Rhys oedd Dominus de Estratewy, arglwydd Ystrad Tywi; fel disgynnydd hen linach o dywysogion a chynghreiriad gwerthfawr i "
     "Loegr roedd ganddo gŵyn, gan ddigio wrth y siroedd a’r cantrefi newydd a grym bron brenhinol yr ustus Robert de Tibotot; "
     "ysgrifennodd Edward o Gasgwyn yn addo cyfiawnder; 8 Mehefin 1287 oedd y codi cyntaf; daliai’r Saeson o hyd ei hen gadarnle "
     "yn Ninefwr; goresgynnodd Is Cennen, gan yrru John Giffard yn ôl i Lanfair-ym-Muallt, a chipio Dinefwr, Carreg Cennen a "
     "Llanymddyfri, fel y dywed yr Annales Cambriae, a dywed croniclwr Seisnig iddo gipio castell brenhinol a gadael ei wraig "
     "yno; anrheithiodd hyd byrth Caerfyrddin, llosgi Abertawe a chyrraedd Llanbadarn; ysgrifennodd y rhaglaw ar 14 Mehefin; o "
     "fewn mis roedd bron 11,000 o wŷr traed ar y Tywi, y rhan fwyaf yn Gymry; ni fwriadai Rhys gael ei ddal mewn castell ac "
     "aeth i’r mynyddoedd; gwarchaewyd Dryslwyn o 15 Awst, gyda pheiriant a chloddwyr, syrthiodd mur ar y gwarchaewyr gan ladd "
     "William de Montchensy ac eraill, a chipiwyd neu ildiwyd y castell tua 5 Medi; ym mis Tachwedd cipiodd Rhys Emlyn, methu "
     "â chipio Dinefwr drwy syndod a gwarchae arno, nes i Tibotot ei achub ar 2 Rhagfyr gyda 1,200–1,300 o wŷr traed Cymreig a "
     "mynd drannoeth i fyny’r Cothi i Frechfa ‘i chwilio am Rhys’; syrthiodd Emlyn erbyn 20 Ionawr 1288 wedi i’r peiriant o "
     "Ddryslwyn gael ei lusgo yno gan drigain o ychen gyda 480 o gerrig o’r traeth islaw Aberteifi; bu Rhys yn rhydd hyd 1291, "
     "ac yn 1289 rhybuddiodd gwrit y gallai ddianc i Iwerddon; fe’i daliwyd o’r diwedd a’i anfon at y brenin i’w ddedfrydu yng "
     "Nghaerefrog."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["dn-morris-three"] = _s(
    "Morris, 1901, app. III", "Morris, 1901, atod. III",
    "The Welsh Wars of Edward I, appendix III, on the castles, pp. 310–311",
    "John E. Morris (Oxford: Clarendon Press, 1901); Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901); Internet Archive",
    ("The group of three in South Wales, Dryslwyn, Dinefwr and Carreg Cennen, ‘must have been designed by one man, or by the members "
     "of one family’; Dryslwyn and Dinefwr look at each other four miles apart, each on its steep hill over the Tywi on the north "
     "bank, and Carreg Cennen signals across to both from five miles south-east of Dinefwr; Dinefwr keep ‘now frowns grimly through "
     "trees’, but then stood on an open plateau, precipitous towards the river; the later additions formed a long rectangle over the "
     "plateau, and then half of the castle was dismantled and a new curtain and a drum tower built to fill the gap.",
     "Mae’r tri yn y de, Dryslwyn, Dinefwr a Charreg Cennen, ‘wedi’u cynllunio gan un dyn, neu gan aelodau un teulu’; mae Dryslwyn "
     "a Dinefwr yn edrych ar ei gilydd bedair milltir oddi wrth ei gilydd, pob un ar ei fryn serth uwchben y Tywi ar y lan "
     "ogleddol, ac mae Carreg Cennen yn arwyddo at y ddau o bum milltir i’r de-ddwyrain o Ddinefwr; mae gorthwr Dinefwr ‘yn gwgu’n "
     "ddu drwy’r coed’ heddiw, ond safai bryd hynny ar lwyfandir agored, yn serth tua’r afon; ffurfiodd yr ychwanegiadau diweddarach "
     "betryal hir dros y llwyfandir, ac yna datgymalwyd hanner y castell a chodi llenfur newydd a thŵr crwn i lenwi’r bwlch."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["dn-lewis"] = _s(
    "Lewis, 1849", "Lewis, 1849",
    "A Topographical Dictionary of Wales: Llandilo-Vawr and Llandeveyson",
    "Samuel Lewis (London, 1849), British History Online",
    "Samuel Lewis (Llundain, 1849), British History Online",
    ("Llandeilo took its name from St Teilo and drew its former importance from the castle of Dinas Fawr, or Dinefwr, which "
     "tradition held was first raised as a royal palace by Rhodri the Great, and which in the tenth century held a copy of the "
     "laws of Hywel Dda; about 1150 the brothers Rhys and Maredudd rebuilt ‘this palace of their ancestors’ stronger than ever; "
     "Rhys returned to Dinefwr ‘laden with spoil and military honour’; in the reign of Henry VII it was part of the estates of Sir "
     "Rhys ap Thomas, and on ‘the unjust attainder of his grandson, Rhys ab Grufydd’ under Henry VIII it went to the Crown; Charles "
     "I restored the family estates to Sir Henry Rice; in 1849 Lord Dynevor owned the ancient castle; the modern mansion in Newton "
     "Park, ‘formerly called Newton House, and now Dynevor Castle’, was a square house with a cupola at each corner; the park held "
     "‘a richer assemblage of scenery than is perhaps to be found within the same circuit in almost any other part of the "
     "principality’; Spenser wrote of the ‘woody hills of Dynevor’; the castle towers rose above the foliage ‘preserving even in "
     "their ruins an air of venerable majesty’.",
     "Cafodd Llandeilo ei henw o Sant Teilo a’i phwysigrwydd gynt o gastell Dinas Fawr, neu Ddinefwr, y daliai traddodiad iddo "
     "gael ei godi’n gyntaf yn llys brenhinol gan Rodri Fawr, ac y cadwyd ynddo yn y ddegfed ganrif gopi o gyfreithiau Hywel Dda; "
     "tua 1150 ailgododd y brodyr Rhys a Maredudd ‘y llys hwn eu hynafiaid’ yn gryfach nag erioed; dychwelodd Rhys i Ddinefwr "
     "‘yn llwythog o ysbail ac anrhydedd milwrol’; yn nheyrnasiad Harri VII roedd yn rhan o diroedd Syr Rhys ap Thomas, ac ar "
     "‘ddedfryd anghyfiawn ei ŵyr, Rhys ap Gruffudd’ dan Harri VIII aeth i’r Goron; adferodd Siarl I diroedd y teulu i Syr Henry "
     "Rice; yn 1849 yr Arglwydd Dynevor oedd biau’r hen gastell; plasty sgwâr gyda chromen ar bob cornel oedd y tŷ newydd ym Mharc "
     "Newton, ‘a elwid gynt yn Newton House, ac yn awr Dynevor Castle’; daliai’r parc olygfeydd cyfoethocach, efallai, nag "
     "unrhyw le o’r un maint yng Nghymru; soniodd Spenser am ‘fryniau coediog Dinefwr’; codai tyrau’r castell uwchben y dail gan "
     "gadw ‘hyd yn oed yn eu hadfeilion naws o fawredd hybarch’."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp524-536")

CITES["dn-nt-history"] = _s(
    "National Trust, History of Dinefwr", "Yr Ymddiriedolaeth Genedlaethol",
    "History of Dinefwr",
    "National Trust, Dinefwr",
    "Yr Ymddiriedolaeth Genedlaethol, Dinefwr",
    ("Newton House was home to the Rhys or Rice family, descendants of the Lord Rhys, for over three hundred years; in 1547 "
     "Gruffudd ap Rhys, Griffith Rice, petitioned Edward VI to restore the status of his family and began buying back its lost "
     "land, and his son Walter and grandson Henry carried the work into the 17th century; by 1659 Henry’s son Edward owned the "
     "estate, made a deer park and built boundary walls; Newton House was built in 1660 by Edward Rice and takes its name from the "
     "medieval ‘New Town’; a Gothic front was added in the 1850s, and the grand staircase and ornate ceilings of the 17th century "
     "remain; in the 18th century George Rice and his wife Cecil, only child of William Talbot of Hensol, remade the park; "
     "Capability Brown visited in 1775 and wrote ‘Nature has been truly bountiful and art has done no harm’; in the 1960s Richard, "
     "9th Baron Dynevor, held exhibitions and jazz performances in the house; the park came to the National Trust in 1987 and "
     "Newton House in 1990.",
     "Bu Newton House yn gartref i deulu Rhys neu Rice, disgynyddion yr Arglwydd Rhys, am dros dri chan mlynedd; yn 1547 "
     "deisebodd Gruffudd ap Rhys, Griffith Rice, Edward VI i adfer statws ei deulu a dechrau prynu’n ôl ei diroedd coll, a "
     "pharhaodd ei fab Walter a’i ŵyr Henry y gwaith i’r 17eg ganrif; erbyn 1659 roedd yr ystad gan Edward, mab Henry, a wnaeth "
     "barc ceirw a chodi muriau terfyn; codwyd Newton House yn 1660 gan Edward Rice, a daw’r enw o’r ‘Dref Newydd’ ganoloesol; "
     "ychwanegwyd ffrynt Gothig yn y 1850au, ac erys y grisiau mawr a’r nenfydau addurnedig o’r 17eg ganrif; yn y 18fed ganrif "
     "ailluniodd George Rice a’i wraig Cecil, unig blentyn William Talbot o’r Hensol, y parc; ymwelodd Capability Brown yn 1775 ac "
     "ysgrifennu fod natur wedi bod yn hael iawn a chelfyddyd heb wneud niwed; yn y 1960au cynhaliodd Richard, 9fed Barwn Dynevor, "
     "arddangosfeydd a chyngherddau jazz yn y tŷ; daeth y parc i’r Ymddiriedolaeth Genedlaethol yn 1987 a Newton House yn 1990."),
    url="https://www.nationaltrust.org.uk/visit/wales/dinefwr/history-of-dinefwr")

CITES["dn-nt-brown"] = _s(
    "National Trust, Brown walk", "Yr Ymddiriedolaeth Genedlaethol",
    "‘Capability’ Brown walk at Dinefwr",
    "National Trust, Dinefwr",
    "Yr Ymddiriedolaeth Genedlaethol, Dinefwr",
    ("The path was designed by Lancelot ‘Capability’ Brown when he visited Dinefwr in 1775, with specimen trees as markers; the "
     "clumps and avenues of trees were laid out about 1770 by George and Cecil Rice; the deer park was much admired by followers of "
     "the Picturesque in the 1790s and holds some of the oldest trees in Wales; ravens and red kites nest there, and ravens have been "
     "linked with the Dinefwr family for centuries; a herd of fallow deer roams the park.",
     "Cynlluniwyd y llwybr gan Lancelot ‘Capability’ Brown pan ymwelodd â Dinefwr yn 1775, gyda choed arbennig yn nodau; plannwyd "
     "y clystyrau a’r rhodfeydd coed tua 1770 gan George a Cecil Rice; edmygid y parc ceirw’n fawr gan ddilynwyr y Pictiwrésg yn y "
     "1790au, ac ynddo mae rhai o goed hynaf Cymru; mae cigfrain a barcutiaid coch yn nythu yno, a bu cysylltiad rhwng y gigfran a "
     "theulu Dinefwr ers canrifoedd; mae gyr o hyddod brith yn crwydro’r parc."),
    url="https://www.nationaltrust.org.uk/visit/wales/dinefwr/capability-brown-walk-dinefwr")

CITES["dn-nt-home"] = _s(
    "National Trust, Dinefwr", "Yr Ymddiriedolaeth Genedlaethol",
    "Dinefwr",
    "National Trust",
    "Yr Ymddiriedolaeth Genedlaethol",
    ("‘A magical land of power and influence for more than 2,000 years’: two Roman forts, the court of the Lord Rhys, and Newton "
     "House, home for over three hundred years to his descendants; George and Cecil Rice designed the 18th-century landscape, now "
     "a parkland National Nature Reserve; it quotes Wynford Vaughan Thomas: ‘If you take a handful of the soil of Dinefwr and "
     "squeeze it in your hand, the juice that will flow from your hands is the essence of Wales’.",
     "‘Tir hudol o rym a dylanwad ers dros 2,000 o flynyddoedd’: dwy gaer Rufeinig, llys yr Arglwydd Rhys, a Newton House, "
     "cartref ei ddisgynyddion am dros dri chan mlynedd; George a Cecil Rice a gynlluniodd dirwedd y 18fed ganrif, sydd bellach yn "
     "Warchodfa Natur Genedlaethol o barcdir; dyfynna Wynford Vaughan Thomas: os cymerwch ddyrnaid o bridd Dinefwr a’i wasgu yn "
     "eich llaw, y sudd a lifa o’ch dwylo yw hanfod Cymru."),
    url="https://www.nationaltrust.org.uk/visit/wales/dinefwr")

CITES["dn-cadw-visit"] = _s(
    "Cadw, Castell Dinefwr", "Cadw, Castell Dinefwr",
    "Castell Dinefwr: much fought-over seat of the kingdom of Deheubarth",
    "Cadw, Welsh Government",
    "Cadw, Llywodraeth Cymru",
    ("In the 12th century the fortress was held by the Lord Rhys, ruler of Deheubarth, whose reign brought a rare time of peace and "
     "a flowering of Welsh culture, music and poetry; it fell into English control in 1287 and stayed so for centuries, ‘despite "
     "Owain Glyndŵr’s attempt to wrest it back during his uprising of 1403’; the walk up through the woods from the car park near "
     "Newton House takes about twenty minutes and is steep in parts.",
     "Yn y 12fed ganrif roedd y gaer gan yr Arglwydd Rhys, rheolwr Deheubarth, y daeth ei deyrnasiad â chyfnod prin o heddwch a "
     "blodeuo diwylliant, cerddoriaeth a barddoniaeth Cymru; syrthiodd i ddwylo’r Saeson yn 1287 ac aros felly am ganrifoedd, er "
     "gwaethaf ymgais Owain Glyndŵr i’w adennill yn ei wrthryfel yn 1403; mae’r daith i fyny drwy’r coed o’r maes parcio ger "
     "Newton House yn cymryd tua ugain munud ac yn serth mewn mannau."),
    url="https://cadw.gov.wales/visit/places-to-visit/castell-dinefwr")

CITES["dn-gerald-1188"] = _s(
    "Gerald of Wales, 1191", "Gerallt Gymro, 1191",
    "The Itinerary through Wales, book I, chapters 1 and 10, and book II, chapters 2, 4 and 5",
    "Giraldus Cambrensis, trans. Sir Richard Colt Hoare (Everyman edition, London: J. M. Dent, 1908); Internet Archive",
    "Giraldus Cambrensis, cyf. Syr Richard Colt Hoare (argraffiad Everyman, Llundain: J. M. Dent, 1908); Internet Archive",
    ("On Ash Wednesday 1188 Archbishop Baldwin came to Radnor and there met ‘Rhys, son of Gruffydd, prince of South Wales’; when "
     "canons of St Davids urged Rhys not to let the archbishop go on to St Davids, ‘the natural kindness and civility of the "
     "prince would not suffer them to prevail’; later the archbishop hastened to meet Rhys at Aberteifi, where the travellers "
     "were ‘handsomely entertained by prince Rhys’, and Rhys and his sons Maelgwn and Gruffudd heard the preaching; Gerald "
     "describes his son Cynwrig, tall and handsome, ‘bearing in his presence an innate, not an acquired, dignity of manners’; "
     "Rhys, ‘with a liberality peculiarly praiseworthy in so illustrious a prince’, went with them from Aberteifi through all "
     "Ceredigion to the Dyfi; near Dinefwr, across the Tywi in Cantref Bychan, is a spring that ebbs and flows like the tide "
     "twice a day.",
     "Ar Ddydd Mercher y Lludw 1188 daeth yr Archesgob Baldwin i Faesyfed a chwrdd yno â ‘Rhys ap Gruffudd, tywysog Deheubarth’; "
     "pan anogodd canoniaid Tyddewi Rhys i rwystro’r archesgob rhag mynd ymlaen i Dyddewi, ni adawai ‘caredigrwydd a "
     "chwrteisi naturiol y tywysog’ iddynt lwyddo; wedyn brysiodd yr archesgob i gwrdd â Rhys yn Aberteifi, lle y cafodd y "
     "teithwyr ‘groeso hael gan y tywysog Rhys’, a gwrandawodd Rhys a’i feibion Maelgwn a Gruffudd ar y pregethu; disgrifia "
     "Gerallt ei fab Cynwrig, yn dal a golygus, ac urddas naturiol yn ei osgo; aeth Rhys, ‘â haelioni neilltuol glodwiw mewn "
     "tywysog mor enwog’, gyda hwy o Aberteifi drwy Geredigion gyfan hyd Ddyfi; ger Dinefwr, dros y Tywi yn y Cantref Bychan, "
     "mae ffynnon sy’n trai a llanw fel y môr ddwywaith y dydd."),
    url=_ARCH + "itinerarythroug00girauoft/itinerarythroug00girauoft_djvu.txt")


# ---------------------------------------------------------------- Castell Dinefwr
LONG["dinefwr"] = dict(
    en=[
        "Castell Dinefwr stands on a high rock above the river Tywi, a mile west of Llandeilo, looking down a valley that has been the heart of the south-west for more than a thousand years. Welsh tradition counts it one of the three chief courts of Wales. Hywel Dda’s law named its lord, the Lord Rhys made it his own, and his descendants came back to live beside it for three hundred years. This is the story of the seat of the south, from the sons of Rhodri Mawr to the park that visitors walk today.[[cite:lp-dinefwr-coflein,g45-lloyd1-owain,dn-nt-history]]",
        "|| Kingdom | Deheubarth, the seat of its kings and princes[[cite:g04-cadw-dinefwr]]",
        "|| One of three | With Aberffraw and Mathrafal (Gerald names Pengwern)[[cite:b3b-wcd-rhodri-sons,gerald-desc-4,g06-castlewales-mathrafal]]",
        "|| Stone castle | Begun by the Lord Rhys, made strong by his sons[[cite:lp-dinefwr-coflein,ct-castlewales-dinefwr]]",
        "|| Great victory | Coed Llathen and Cymerau, June 1257[[cite:dn-ac-1257]]",
        "|| Newton House | Built 1660 by Edward Rice[[cite:dn-nt-history]]",
        "|| Care | Cadw, in the National Trust’s Dinefwr Park[[cite:g70-cadw-dinefwr,g72-nt-dinefwr]]",
        "## The seat of the south",
        "When Rhodri Mawr died in 878 he held Gwynedd, Powys and most of the south, the first loose union of the Welsh lands, and his sons and grandsons ruled after him. The usual Welsh account, which the poet Dafydd Nanmor set down in the fifteenth century, says that his lands were shared between three sons: Anarawd took the north and ruled from Aberffraw, Merfyn took Powys with its seat at Mathrafal, and Cadell took the south, with his seat at Dinefwr.[[cite:pk-rhodri-dwb,b3b-wcd-rhodri-sons]]",
        "From that grew the idea of the three chief courts of Wales. Gerald of Wales, writing in the 1190s, named them as Dinefwr in the south, Aberffraw in the north and Pengwern in Powys, and later writers put Mathrafal in Powys’s place. Samuel Lewis, in 1849, still gave the old belief of Llandeilo that Rhodri himself first built a royal palace on the rock.[[cite:gerald-desc-4,g06-castlewales-mathrafal,dn-lewis]]",
        "The rock earned its place. It rises steeply from the north bank of the Tywi, about a hundred feet above the river, with the wide valley spread out below it to the south and west. J. E. Lloyd wrote that Dinefwr, ‘an ancient stronghold on a little hill’ near the church of Llandeilo Fawr, was the royal home whose holding carried with it the first place among the rulers of South Wales.[[cite:g45-lloyd1-owain,ct-am-dinefwr]]",
        "That first place mattered for centuries. When Llywelyn the Great began to call himself prince of Aberffraw in 1230, Lloyd explains, he was claiming the ‘principal seat’ of tradition, and as its lord he held himself to be the natural lord of the prince of Dinefwr.[[cite:dn-lloyd2-dinefwr]] The two old courts, north and south, stood for the two great halves of Wales.",
        "## Hywel’s law and the court of Dinefwr",
        "Cadell’s son was Hywel, the king the Welsh remember as Hywel Dda, Hywel the Good. He joined Dyfed and his father’s land of Seisyllwg into one kingdom, Deheubarth, and in 942 he added Gwynedd and Powys, so that almost the whole of Wales answered to one king.[[cite:dn-lloyd1-hywel,g11-dwb-hywel]]",
        "Hywel’s great gift was the law. The lawbooks tell how he called men from every cantref to Whitland to set the law of the Welsh in order. The Dictionary of Welsh Biography gives the tradition that three books of the law were made, one for each part of the land, and one of them for the court at Dinefwr, so that the south had the law at hand.[[cite:dn-lloyd1-hywel,g82-dwb-hywel]]",
        "The law did not forget the court it served. The books of Blegywryd, the lawbooks of the south, name the King of Dinefwr, just as the books of Gwynedd name the King of Aberffraw. One law even sets out the honour price of the lord of Dinefwr: white cattle standing head to tail, with a bull between every score, all the way from Argoel to the court of Dinefwr.[[cite:g83-wade-intro,g10-mj-laws]]",
        "Those white cattle still graze below the castle. The National Trust writes that the White Park breed has been linked with Dinefwr since the ninth century, that fines were once paid to the lords of Dinefwr in these cattle, and that it is probably the oldest breed of cattle native to these islands.[[cite:g03-nt-whitepark,g72-nt-dinefwr]] Hywel’s own story has a page of its own, below.",
        "## The line of Hywel",
        "Hywel died in 950, and his line held the south for most of the next three hundred years. His son Owain ruled Deheubarth until 988, and in his reign the oldest Welsh annals and the old pedigrees were written down. Owain’s son Maredudd joined Gwynedd to the south again in 986 and held both for thirteen years.[[cite:g45-lloyd1-owain,k3-maredudd-dwb]]",
        "The house of Dinefwr met the Normans in the time of Rhys ap Tewdwr, a descendant of Hywel Dda, who won a great victory with Gruffudd ap Cynan at Mynydd Carn in 1081 and fell fighting the Normans of Brycheiniog in 1093.[[cite:g11-dwb-rhys]] For a generation after his death the old kingdom lay broken.",
        "It was rebuilt by his grandsons. Gruffudd ap Rhys married Gwenllian, daughter of Gruffudd ap Cynan of Gwynedd, who fell leading an attack on Kidwelly in 1136. Their sons won back the south step by step. Lewis wrote that about 1150 the brothers Rhys and Maredudd rebuilt ‘this palace of their ancestors’ at Dinefwr and made it stronger than it had ever been.[[cite:pm-gwenllian-dwb,pm-rhys-dwb,dn-lewis]]",
        "## The Lord Rhys",
        "The younger of those brothers became the greatest of the princes of the south. Rhys ap Gruffudd ruled Deheubarth alone from 1155 until his death in 1197, and the chronicles call him simply ‘the lord Rhys’. His reign, in Cadw’s words, brought a rare time of peace and a flowering of Welsh culture, music and poetry.[[cite:g07-dwb-rhys,dn-cadw-visit]]",
        "The castle as we know it begins with him. The Royal Commission thinks it was founded in stone in the later twelfth century by the Lord Rhys, and the Dictionary of Welsh Biography says that castles in the new style were begun in his time at Dinefwr and at Cardigan.[[cite:lp-dinefwr-coflein,g07-dwb-rhys]]",
        "Gerald of Wales, Rhys’s own kinsman, tells a story of those years. When Rhys was taken into England in 1163, Henry II sent a Breton knight to spy out the way to Dinefwr. His guide, Guaidanus, dean of Cantref Mawr, led him by the roughest paths he could find and stopped in the woods to eat grass, saying that the people lived on such things in time of need. The knight told the king the country could not be lived in, and Rhys was sent home.[[cite:g04-gerald-dinevor,t3e-gerald-pencader]]",
        "Lloyd thought Henry was not so easily fooled. The real reason, he wrote, was that the king knew the Welsh could not be driven from their last refuge in the great woods of Cantref Mawr.[[cite:dn-lloyd2-dinefwr]] From then on Rhys grew in strength until he was the leading Welsh ruler of his day. His story has a page of its own.",
        "## Rhys Gryg and the round tower",
        "After 1197 Dinefwr passed among the Lord Rhys’s sons and grandsons, and more than once it changed hands between them. His heir Gruffudd held it first; in 1203 Maelgwn took it, and the next year his brother Rhys Gryg won Cantref Mawr with Dinefwr in it.[[cite:dn-lloyd2-dinefwr]] The castle was strong enough by 1213 to stand up to siege engines, though it was taken that year.[[cite:ct-castlewales-dinefwr,dn-lloyd2-dinefwr]]",
        "Rhys Gryg, ‘Rhys the Hoarse’, was the fourth son of the Lord Rhys, a man of great physical courage. From 1215 he stood by Llywelyn the Great, and at the council of Aberdyfi in 1216 Llywelyn confirmed him in most of Cantref Mawr and Cantref Bychan, with Dinefwr at their heart.[[cite:g05-dwb-rhysgryg,g81-lloyd-aberdyfi]]",
        "The great round keep that still crowns the rock is thought to be his work. It belongs to a family of round towers with Bronllys, Skenfrith, Tretower and Dryslwyn, usually dated to about the 1230s. Its base is battered outwards, a heavy rolled moulding runs round it, and it was entered by a door at first-floor level above a dark basement reached only by a trapdoor.[[cite:ct-castlewales-dinefwr,ct-am-dinefwr]]",
        "Rhys Gryg’s court is remembered for more than war. Rhiwallon of Myddfai and his sons Cadwgan, Gruffudd and Einion were his court physicians, and their remedies, written down in the Red Book of Hergest a century later, were handed down in the same family at Myddfai for five hundred years.[[cite:t3e-wellcome-myddfai,g06-nbgw-myddfai]]",
        "He was mortally wounded attacking Carmarthen castle in 1234. He died at Llandeilo Fawr, below his own castle, and was buried at St Davids beside his father.[[cite:g05-dwb-rhysgryg]]",
        "## The stones on the rock",
        "The castle you climb to today is mostly the work of the Welsh princes of the thirteenth century, with changes made after 1277. It stands in two enclosures side by side along the crest of the ridge, cut off on the three open sides by a deep ditch hewn out of the rock.[[cite:g30-cadw-dinefwr,ct-castlewales-dinefwr,ct-am-dinefwr]]",
        "The outer ward was laid out in terraces, the lower one closed by a bank and ditch, and there probably stood the stables, the smithy and the bakehouse. A middle gate led into a long, narrow passage, guarded by a high wall, which ran on to the inner gate.[[cite:ct-am-dinefwr]]",
        "Inside, the round keep stands on the east side, and timber buildings probably leaned against the western curtain. The hall was a later addition, and the rectangular north tower was probably built after 1277. The Welsh town may have stood on the flat ground to the north of the castle.[[cite:ct-am-dinefwr,ct-castlewales-dinefwr,g30-cadw-dinefwr]]",
        "J. E. Morris, the historian of Edward I’s wars, noticed something more. Dinefwr, Dryslwyn four miles down the river and Carreg Cennen on its crag five miles to the south-east all watch one another, and he was sure the three were planned by one man, or by one family, at a time when the house of the Lord Rhys stood together.[[cite:dn-morris-three]]",
        "## 1257: the princes of the south stand together",
        "That family did stand together in 1257, and Dinefwr saw one of the greatest Welsh victories of the age. In June a royal army under Stephen Bauzan marched up from Carmarthen to put Rhys Fychan, Rhys Gryg’s grandson, back into Dinefwr. Maredudd ap Rhys Gryg and Maredudd ab Owain gathered the men of Ystrad Tywi and Ceredigion in the woods around it.[[cite:dn-ac-1257,b3g-lloyd-1257]]",
        "For a day they harried the army from the hills. Then Rhys Fychan slipped away into the castle, and the army turned for home. At Coed Llathen it lost its baggage, and at Cymerau about midday it was destroyed, with its leader. Matthew Paris, an English monk, wrote that the men of the north and the south had joined in an alliance ‘never before known’.[[cite:dn-ac-1257,dn-paris-1257]] The battle has its own page.",
        "Rhys Fychan was a prince of Dinefwr to the end of his life, and he died there on 17 August 1271, three weeks after his uncle Maredudd died at Dryslwyn.[[cite:dn-lloyd2-dinefwr]]",
        "## 1277 and 1287",
        "The end of Welsh rule at Dinefwr came with the war of 1277. Edward I’s commander in the south, Pain de Chaworth, struck up the Tywi, and Dinefwr was given up to the king that spring. Lloyd wrote that it ‘thus passed finally from the line of Rhys ap Tewdwr’.[[cite:dn-morris-1277,dn-lloyd2-dinefwr]]",
        "The English made it their base on the Tywi. Morris called it ‘the new strategic centre on the Towy’, and £285 was spent at once on its defences and those of Carreg Cennen. In the war of 1282 it was the starting point of the army that went to Carreg Cennen, and on the way back that army was badly beaten by the Welsh at Llandeilo Fawr.[[cite:dn-morris-1277,b3g-morris-llandeilo]]",
        "Rhys ap Maredudd, great-grandson of the Lord Rhys and lord of Dryslwyn, never forgot that Dinefwr had been his. When he rose in June 1287 he took Dinefwr, Carreg Cennen and Llandovery, and in November, after the fall of Dryslwyn, he came back and laid siege to Dinefwr until it was relieved on 2 December.[[cite:dn-morris-1287]] His rising has a page of its own.",
        "## ‘The chef plas in old tyme’",
        "More than a century later the Welsh came again. On 2 July 1403 the men of Carmarthenshire rose for Owain Glyndŵr and surrounded Dinefwr, which an English letter of the time called ‘the chef plas in old tyme’, the chief place of old. Owain burned the new town by the castle and Llandeilo Fawr, and went on to take Carmarthen.[[cite:b3h-wylie-1403,b3h-ogs-carm]]",
        "The garrison held out, and Cadw notes that Dinefwr stayed in English hands for centuries, despite Owain’s attempt to win it back. Its constable’s letters that summer are among the best records of Owain’s campaign in the south.[[cite:dn-cadw-visit,g19-bradley-south]]",
        "## The Rhys family comes home",
        "Within a few years of Owain’s war the descendants of the old princes were rising again through the Crown’s own offices. Gruffudd ap Nicolas leased the lordship of Dinefwr in 1440 and laid the foundation of his family’s fortune, and about 1450 he was judge over the poets at the great eisteddfod held at Carmarthen.[[cite:g26-dwb-rhys,g20-dwb-gapn]]",
        "His grandson was Sir Rhys ap Thomas, the chief Welsh supporter of Henry Tudor, who joined Henry with the men of the Tywi valley and was knighted on the field of Bosworth in 1485. Cadw records his additions to the castle at the end of the fifteenth century.[[cite:g26-dwb-rhys,g30-cadw-dinefwr]]",
        "The estates were lost to the Crown under Henry VIII, through what Lewis called ‘the unjust attainder’ of Rhys ap Thomas’s grandson. In 1547 Gruffudd ap Rhys, known in English as Griffith Rice, asked Edward VI to restore his family, and began buying back its lands; his son Walter and grandson Henry carried on the work.[[cite:dn-lewis,dn-nt-history]]",
        "By 1659 the estate was whole again in the hands of Edward Rice, who made a deer park, and in 1660 he built Newton House a little to the north of the castle. It took its name from the medieval ‘new town’. The top of the great round keep was rebuilt as a summerhouse, so that the family could look out over their park from the tower of Rhys Gryg.[[cite:dn-nt-history,g04-coflein-dinefwr,ct-castlewales-dinefwr]]",
        "The family stayed for over three hundred years. By 1849 its head was Lord Dynevor, and the house itself was called Dynevor Castle. In the 1850s it was given the Gothic front it still wears.[[cite:dn-lewis,dn-nt-history]]",
        "## The park",
        "In the eighteenth century George Rice and his wife Cecil remade the park, laying out clumps of trees and avenues about 1770. Lancelot ‘Capability’ Brown, the most famous landscape designer of the age, came in 1775 and wrote: ‘Nature has been truly bountiful and art has done no harm.’ He suggested a walk with trees as markers, which visitors still follow.[[cite:dn-nt-history,dn-nt-brown]]",
        "> Nature has been truly bountiful and art has done no harm. | Capability Brown at Dinefwr, 1775",
        "The deer park holds some of the oldest trees in Wales, and its fallow deer still roam beneath them. Ravens, long linked with the Dinefwr family, and red kites nest in its trees. The whole park, some 800 acres, is now a National Nature Reserve.[[cite:dn-nt-brown,dn-nt-home,g72-nt-dinefwr]]",
        "The park is older than the castle. Between 2003 and 2007 survey and digging found two Roman forts here, one on top of the other, with roads and a civilian settlement, all exceptionally well preserved.[[cite:g03-heneb-llandeilo-forts]] The poet Spenser wrote of the ‘woody hills of Dynevor’, and by the later seventeenth century the ruined castle was already a famous sight in the Picturesque landscape of the park.[[cite:dn-lewis,lp-dinefwr-coflein]]",
        "## Dinefwr today",
        "The National Trust took the park into its care in 1987 and Newton House in 1990. The castle is looked after by Cadw, and since 2024 Cadw has used its Welsh name, Castell Dinefwr, in English as well as in Welsh.[[cite:dn-nt-history,g70-cadw-dinefwr,g77-gov-cadwnames]]",
        "From the car park by Newton House a steep path climbs through the woods to the castle in about twenty minutes. From the top of the keep you look west down the Tywi to Dryslwyn and south across the valley towards Carreg Cennen, the lands the Lord Rhys and his sons ruled.[[cite:dn-cadw-visit,dn-morris-three]]",
        "The broadcaster Wynford Vaughan Thomas put it best: ‘If you take a handful of the soil of Dinefwr and squeeze it in your hand, the juice that will flow from your hands is the essence of Wales.’[[cite:dn-nt-home]] I have drawn the castle as it might have looked about 1250, and you can walk through it in 3D.",
        "-> court-dinefwr.html | Walk through Dinefwr in 3D",
        "## More on Dinefwr",
        "-> event-the-lord-rhys.html | The Lord Rhys, prince of the south",
        "-> person-hywel-dda.html | Hywel Dda, the king and his law",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen and Cymerau, 1257",
        "-> event-the-rising-of-rhys-ap-maredudd.html | The rising of Rhys ap Maredudd, 1287",
        "-> person-rhys-gryg.html | Rhys Gryg, builder of the round tower",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, victor of Cymerau",
    ],
    cy=[
        "Saif Castell Dinefwr ar graig uchel uwchben afon Tywi, filltir i’r gorllewin o Landeilo, yn edrych i lawr dyffryn a fu’n galon i’r de-orllewin ers dros fil o flynyddoedd. Mae traddodiad Cymru yn ei gyfrif yn un o dri phrif lys Cymru. Enwodd cyfraith Hywel Dda ei arglwydd, gwnaeth yr Arglwydd Rhys ef yn eiddo iddo’i hun, a daeth ei ddisgynyddion yn ôl i fyw wrth ei ymyl am dri chan mlynedd. Dyma stori llys y de, o feibion Rhodri Mawr hyd y parc y mae ymwelwyr yn cerdded ynddo heddiw.[[cite:lp-dinefwr-coflein,g45-lloyd1-owain,dn-nt-history]]",
        "|| Teyrnas | Deheubarth, llys ei brenhinoedd a’i thywysogion[[cite:g04-cadw-dinefwr]]",
        "|| Un o dri | Gydag Aberffraw a Mathrafal (Pengwern yw enw Gerallt)[[cite:b3b-wcd-rhodri-sons,gerald-desc-4,g06-castlewales-mathrafal]]",
        "|| Castell carreg | Dechreuwyd gan yr Arglwydd Rhys, cryfhawyd gan ei feibion[[cite:lp-dinefwr-coflein,ct-castlewales-dinefwr]]",
        "|| Buddugoliaeth fawr | Coed Llathen a Chymerau, Mehefin 1257[[cite:dn-ac-1257]]",
        "|| Newton House | Codwyd 1660 gan Edward Rice[[cite:dn-nt-history]]",
        "|| Gofal | Cadw, ym Mharc Dinefwr yr Ymddiriedolaeth Genedlaethol[[cite:g70-cadw-dinefwr,g72-nt-dinefwr]]",
        "## Llys y de",
        "Pan fu farw Rhodri Mawr yn 878 roedd yn dal Gwynedd, Powys a’r rhan fwyaf o’r de, yr undeb llac cyntaf o diroedd Cymru, a’i feibion a’i wyrion a deyrnasodd ar ei ôl. Yn ôl yr hanes Cymreig arferol, a gofnododd y bardd Dafydd Nanmor yn y bymthegfed ganrif, rhannwyd ei diroedd rhwng tri mab: cafodd Anarawd y gogledd gan deyrnasu o Aberffraw, cafodd Merfyn Bowys a’i lys ym Mathrafal, a chafodd Cadell y de, a’i lys yn Ninefwr.[[cite:pk-rhodri-dwb,b3b-wcd-rhodri-sons]]",
        "O hynny y tyfodd y syniad o dri phrif lys Cymru. Yn y 1190au enwodd Gerallt Gymro hwy: Dinefwr yn y de, Aberffraw yn y gogledd a Phengwern ym Mhowys, a rhoddodd awduron diweddarach Fathrafal yn lle Pengwern. Yn 1849 roedd Samuel Lewis yn dal i gofnodi hen gred Llandeilo mai Rhodri ei hun a gododd lys brenhinol gyntaf ar y graig.[[cite:gerald-desc-4,g06-castlewales-mathrafal,dn-lewis]]",
        "Haeddai’r graig ei lle. Cwyd yn serth o lan ogleddol y Tywi, ryw gan troedfedd uwchben yr afon, gyda’r dyffryn llydan yn ymestyn oddi tani i’r de a’r gorllewin. Ysgrifennodd J. E. Lloyd mai Dinefwr, ‘hen gadarnle ar fryn bychan’ ger eglwys Llandeilo Fawr, oedd y llys brenhinol y rhoddai ei feddiant y lle cyntaf ymhlith rheolwyr y de.[[cite:g45-lloyd1-owain,ct-am-dinefwr]]",
        "Bu’r lle cyntaf hwnnw’n bwysig am ganrifoedd. Pan ddechreuodd Llywelyn Fawr alw’i hun yn dywysog Aberffraw yn 1230, eglura Lloyd, roedd yn hawlio ‘prif lys’ y traddodiad, ac fel ei arglwydd daliai mai ef oedd arglwydd naturiol tywysog Dinefwr.[[cite:dn-lloyd2-dinefwr]] Safai’r ddau hen lys, y gogledd a’r de, dros ddau hanner mawr Cymru.",
        "## Cyfraith Hywel a llys Dinefwr",
        "Mab Cadell oedd Hywel, y brenin a gofia’r Cymry fel Hywel Dda. Unodd Ddyfed a thir ei dad, Seisyllwg, yn un deyrnas, Deheubarth, ac yn 942 ychwanegodd Wynedd a Phowys, fel yr atebai bron Cymru gyfan i un brenin.[[cite:dn-lloyd1-hywel,g11-dwb-hywel]]",
        "Rhodd fawr Hywel oedd y gyfraith. Mae’r llyfrau cyfraith yn adrodd sut y galwodd wŷr o bob cantref i Hendy-gwyn i roi trefn ar gyfraith y Cymry. Rhydd y Bywgraffiadur y traddodiad y gwnaed tri llyfr o’r gyfraith, un i bob rhan o’r wlad, ac un ohonynt i’r llys yn Ninefwr, fel y byddai’r gyfraith wrth law yn y de.[[cite:dn-lloyd1-hywel,g82-dwb-hywel]]",
        "Nid anghofiodd y gyfraith y llys a wasanaethai. Mae llyfrau Blegywryd, llyfrau cyfraith y de, yn enwi Brenin Dinefwr, fel y mae llyfrau Gwynedd yn enwi Brenin Aberffraw. Mae un gyfraith hyd yn oed yn gosod sarhad arglwydd Dinefwr: gwartheg gwynion yn sefyll pen wrth gynffon, a tharw rhwng pob ugain, yr holl ffordd o Argoel hyd lys Dinefwr.[[cite:g83-wade-intro,g10-mj-laws]]",
        "Mae’r gwartheg gwynion hynny’n pori dan y castell o hyd. Dywed yr Ymddiriedolaeth Genedlaethol fod cysylltiad rhwng brîd y Gwartheg Gwynion a Dinefwr ers y nawfed ganrif, y telid dirwyon i arglwyddi Dinefwr yn y gwartheg hyn, ac mai hwn, mae’n debyg, yw’r brîd hynaf o wartheg sy’n frodorol i’r ynysoedd hyn.[[cite:g03-nt-whitepark,g72-nt-dinefwr]] Mae gan stori Hywel ei hun dudalen ei hun, isod.",
        "## Llinach Hywel",
        "Bu farw Hywel yn 950, a daliodd ei linach y de am y rhan fwyaf o’r tri chan mlynedd nesaf. Teyrnasodd ei fab Owain ar Ddeheubarth hyd 988, ac yn ei deyrnasiad ef yr ysgrifennwyd yr hen gronicl Cymreig a’r hen achau. Unodd Maredudd ab Owain Wynedd â’r de eto yn 986 a dal y ddwy am dair blynedd ar ddeg.[[cite:g45-lloyd1-owain,k3-maredudd-dwb]]",
        "Cyfarfu tŷ Dinefwr â’r Normaniaid yn amser Rhys ap Tewdwr, un o ddisgynyddion Hywel Dda, a enillodd fuddugoliaeth fawr gyda Gruffudd ap Cynan ym Mynydd Carn yn 1081 ac a syrthiodd yn ymladd yn erbyn Normaniaid Brycheiniog yn 1093.[[cite:g11-dwb-rhys]] Am genhedlaeth wedi ei farw bu’r hen deyrnas yn ddarnau.",
        "Ei wyrion a’i hailgododd. Priododd Gruffudd ap Rhys Wenllian, merch Gruffudd ap Cynan o Wynedd, a syrthiodd yn arwain ymosodiad ar Gydweli yn 1136. Enillodd eu meibion y de yn ôl gam wrth gam. Ysgrifennodd Lewis i’r brodyr Rhys a Maredudd, tua 1150, ailgodi ‘llys eu hynafiaid’ yn Ninefwr a’i wneud yn gryfach nag y bu erioed.[[cite:pm-gwenllian-dwb,pm-rhys-dwb,dn-lewis]]",
        "## Yr Arglwydd Rhys",
        "Daeth yr ieuengaf o’r brodyr hynny’n fwyaf o dywysogion y de. Teyrnasodd Rhys ap Gruffudd ar Ddeheubarth ar ei ben ei hun o 1155 hyd ei farw yn 1197, a geilw’r croniclau ef yn syml ‘yr Arglwydd Rhys’. Daeth ei deyrnasiad, yng ngeiriau Cadw, â chyfnod prin o heddwch a blodeuo diwylliant, cerddoriaeth a barddoniaeth Cymru.[[cite:g07-dwb-rhys,dn-cadw-visit]]",
        "Gydag ef y dechreua’r castell fel y’i hadwaenwn. Cred y Comisiwn Brenhinol i’r Arglwydd Rhys ei sefydlu mewn carreg ddiwedd y ddeuddegfed ganrif, a dywed y Bywgraffiadur i gestyll yn y dull newydd gael eu dechrau yn ei amser ef yn Ninefwr ac yn Aberteifi.[[cite:lp-dinefwr-coflein,g07-dwb-rhys]]",
        "Mae Gerallt Gymro, perthynas i Rhys ei hun, yn adrodd stori o’r blynyddoedd hynny. Pan aed â Rhys i Loegr yn 1163, anfonodd Harri II farchog o Lydaw i chwilio’r ffordd i Ddinefwr. Arweiniodd ei dywysydd, Guaidanus, deon y Cantref Mawr, ef ar hyd y llwybrau garwaf y gallai eu cael, a sefyll yn y coed i fwyta glaswellt, gan ddweud mai ar y fath bethau y byw’r bobl adeg prinder. Dywedodd y marchog wrth y brenin na ellid byw yn y wlad, ac anfonwyd Rhys adref.[[cite:g04-gerald-dinevor,t3e-gerald-pencader]]",
        "Credai Lloyd nad oedd Harri mor hawdd ei dwyllo. Y gwir reswm, meddai, oedd fod y brenin yn gwybod na ellid gyrru’r Cymry o’u lloches olaf yng nghoedwigoedd mawr y Cantref Mawr.[[cite:dn-lloyd2-dinefwr]] O hynny ymlaen tyfodd Rhys mewn nerth nes oedd yn brif reolwr Cymreig ei oes. Mae gan ei stori dudalen ei hun.",
        "## Rhys Gryg a’r tŵr crwn",
        "Wedi 1197 aeth Dinefwr o law i law ymhlith meibion ac wyrion yr Arglwydd Rhys, a newidiodd berchennog fwy nag unwaith rhyngddynt. Ei etifedd Gruffudd a’i daliodd gyntaf; yn 1203 cymerodd Maelgwn ef, a’r flwyddyn wedyn enillodd ei frawd Rhys Gryg y Cantref Mawr a Dinefwr ynddo.[[cite:dn-lloyd2-dinefwr]] Erbyn 1213 roedd y castell yn ddigon cryf i wrthsefyll peiriannau gwarchae, er iddo gael ei gipio’r flwyddyn honno.[[cite:ct-castlewales-dinefwr,dn-lloyd2-dinefwr]]",
        "Rhys Gryg oedd pedwerydd mab yr Arglwydd Rhys, gŵr o ddewrder corfforol mawr. O 1215 safodd gyda Llywelyn Fawr, ac yng nghyngor Aberdyfi yn 1216 cadarnhaodd Llywelyn ef ym meddiant y rhan fwyaf o’r Cantref Mawr a’r Cantref Bychan, gyda Dinefwr yn eu calon.[[cite:g05-dwb-rhysgryg,g81-lloyd-aberdyfi]]",
        "Credir mai ei waith ef yw’r gorthwr crwn mawr sy’n coroni’r graig o hyd. Mae’n perthyn i deulu o dyrau crwn gyda Bronllys, Ynysgynwraidd, Tretŵr a Dryslwyn, a ddyddir fel arfer i tua’r 1230au. Mae ei waelod yn goleddu allan, mae mowldin crwn trwm yn rhedeg o’i amgylch, ac fe’i cyrhaeddid drwy ddrws ar y llawr cyntaf uwchben islawr tywyll na ellid mynd iddo ond drwy ddrws trap.[[cite:ct-castlewales-dinefwr,ct-am-dinefwr]]",
        "Cofir llys Rhys Gryg am fwy na rhyfel. Rhiwallon o Fyddfai a’i feibion Cadwgan, Gruffudd ac Einion oedd meddygon ei lys, a throsglwyddwyd eu meddyginiaethau, a ysgrifennwyd yn Llyfr Coch Hergest ganrif yn ddiweddarach, yn yr un teulu ym Myddfai am bum can mlynedd.[[cite:t3e-wellcome-myddfai,g06-nbgw-myddfai]]",
        "Clwyfwyd ef yn angheuol yn ymosod ar gastell Caerfyrddin yn 1234. Bu farw yn Llandeilo Fawr, islaw ei gastell ei hun, a’i gladdu yn Nhyddewi wrth ymyl ei dad.[[cite:g05-dwb-rhysgryg]]",
        "## Y cerrig ar y graig",
        "Gwaith tywysogion Cymru yn y drydedd ganrif ar ddeg yw’r rhan fwyaf o’r castell y dringwch ato heddiw, gyda newidiadau wedi 1277. Saif mewn dau gaeadle ochr yn ochr ar hyd crib y grib, wedi’u torri i ffwrdd ar y tair ochr agored gan ffos ddofn wedi’i naddu o’r graig.[[cite:g30-cadw-dinefwr,ct-castlewales-dinefwr,ct-am-dinefwr]]",
        "Gosodwyd y beili allanol yn derasau, a’r isaf wedi’i gau gan glawdd a ffos, ac yno, mae’n debyg, y safai’r stablau, yr efail a’r popty. Arweiniai porth canol i dramwyfa hir, gul, wedi’i gwarchod gan fur uchel, a redai ymlaen at y porth mewnol.[[cite:ct-am-dinefwr]]",
        "Y tu mewn, saif y gorthwr crwn ar yr ochr ddwyreiniol, ac mae’n debyg fod adeiladau pren yn pwyso yn erbyn y llenfur gorllewinol. Ychwanegiad diweddarach oedd y neuadd, a chodwyd y tŵr gogleddol petryal, mae’n debyg, wedi 1277. Efallai fod y dref Gymreig ar y tir gwastad i’r gogledd o’r castell.[[cite:ct-am-dinefwr,ct-castlewales-dinefwr,g30-cadw-dinefwr]]",
        "Sylwodd J. E. Morris, hanesydd rhyfeloedd Edward I, ar rywbeth mwy. Mae Dinefwr, Dryslwyn bedair milltir i lawr yr afon a Charreg Cennen ar ei chraig bum milltir i’r de-ddwyrain i gyd yn gwylio’i gilydd, ac roedd yn sicr mai un dyn, neu un teulu, a gynlluniodd y tri, ar adeg pan safai tŷ’r Arglwydd Rhys yn unedig.[[cite:dn-morris-three]]",
        "## 1257: tywysogion y de yn sefyll ynghyd",
        "Safodd y teulu hwnnw ynghyd yn 1257, a gwelodd Dinefwr un o fuddugoliaethau Cymreig mwyaf yr oes. Ym mis Mehefin ymdeithiodd byddin frenhinol dan Stephen Bauzan i fyny o Gaerfyrddin i roi Rhys Fychan, ŵyr Rhys Gryg, yn ôl yn Ninefwr. Casglodd Maredudd ap Rhys Gryg a Maredudd ab Owain wŷr Ystrad Tywi a Cheredigion yn y coed o’i chwmpas.[[cite:dn-ac-1257,b3g-lloyd-1257]]",
        "Am ddiwrnod poenasant y fyddin o’r bryniau. Yna llithrodd Rhys Fychan i mewn i’r castell, a throdd y fyddin am adref. Yng Nghoed Llathen collodd ei phaciau, ac yng Nghymerau tua hanner dydd fe’i dinistriwyd, gyda’i harweinydd. Ysgrifennodd Matthew Paris, mynach o Sais, fod gwŷr y gogledd a’r de wedi uno mewn cynghrair ‘na wyddid amdani erioed o’r blaen’.[[cite:dn-ac-1257,dn-paris-1257]] Mae gan y frwydr ei thudalen ei hun.",
        "Bu Rhys Fychan yn dywysog Dinefwr hyd ddiwedd ei oes, a bu farw yno ar 17 Awst 1271, dair wythnos wedi i’w ewythr Maredudd farw yn Nryslwyn.[[cite:dn-lloyd2-dinefwr]]",
        "## 1277 a 1287",
        "Daeth diwedd rheolaeth Gymreig yn Ninefwr gyda rhyfel 1277. Trawodd Pain de Chaworth, cadlywydd Edward I yn y de, i fyny dyffryn Tywi, ac ildiwyd Dinefwr i’r brenin y gwanwyn hwnnw. Ysgrifennodd Lloyd iddo ‘fynd felly’n derfynol o law llinach Rhys ap Tewdwr’.[[cite:dn-morris-1277,dn-lloyd2-dinefwr]]",
        "Gwnaeth y Saeson ef yn ganolfan iddynt ar y Tywi. Galwodd Morris ef yn ‘ganolfan strategol newydd ar y Tywi’, a gwariwyd £285 ar unwaith ar ei amddiffynfeydd ef a rhai Carreg Cennen. Yn rhyfel 1282 ohono ef y cychwynnodd y fyddin a aeth i Garreg Cennen, ac ar y ffordd yn ôl trechwyd y fyddin honno’n drwm gan y Cymry yn Llandeilo Fawr.[[cite:dn-morris-1277,b3g-morris-llandeilo]]",
        "Nid anghofiodd Rhys ap Maredudd, gor-ŵyr yr Arglwydd Rhys ac arglwydd Dryslwyn, mai ef a fu biau Dinefwr. Pan gododd ym Mehefin 1287 cipiodd Ddinefwr, Carreg Cennen a Llanymddyfri, ac ym mis Tachwedd, wedi cwymp Dryslwyn, daeth yn ôl a gwarchae ar Ddinefwr nes i’r castell gael ei achub ar 2 Rhagfyr.[[cite:dn-morris-1287]] Mae gan ei wrthryfel dudalen ei hun.",
        "## ‘The chef plas in old tyme’",
        "Dros ganrif yn ddiweddarach daeth y Cymry eto. Ar 2 Gorffennaf 1403 cododd gwŷr Sir Gaerfyrddin dros Owain Glyndŵr ac amgylchynu Dinefwr, a alwyd mewn llythyr Saesneg o’r cyfnod yn ‘the chef plas in old tyme’, prif lys yr hen amser. Llosgodd Owain y dref newydd wrth y castell a Llandeilo Fawr, ac aeth ymlaen i gipio Caerfyrddin.[[cite:b3h-wylie-1403,b3h-ogs-carm]]",
        "Daliodd y garsiwn eu tir, a noda Cadw i Ddinefwr aros yn nwylo’r Saeson am ganrifoedd, er gwaethaf ymgais Owain i’w adennill. Mae llythyrau ei gwnstabl yr haf hwnnw ymhlith cofnodion gorau ymgyrch Owain yn y de.[[cite:dn-cadw-visit,g19-bradley-south]]",
        "## Teulu Rhys yn dod adref",
        "O fewn ychydig flynyddoedd i ryfel Owain roedd disgynyddion yr hen dywysogion yn codi eto drwy swyddi’r Goron ei hun. Prydlesodd Gruffudd ap Nicolas arglwyddiaeth Dinefwr yn 1440 a gosod sylfaen ffortiwn ei deulu, a thua 1450 ef oedd beirniad y beirdd yn yr eisteddfod fawr a gynhaliwyd yng Nghaerfyrddin.[[cite:g26-dwb-rhys,g20-dwb-gapn]]",
        "Ei ŵyr oedd Syr Rhys ap Thomas, prif gefnogwr Cymreig Harri Tudur, a ymunodd â Harri gyda gwŷr dyffryn Tywi ac a urddwyd yn farchog ar faes Bosworth yn 1485. Mae Cadw yn cofnodi ei ychwanegiadau at y castell ddiwedd y bymthegfed ganrif.[[cite:g26-dwb-rhys,g30-cadw-dinefwr]]",
        "Collwyd y tiroedd i’r Goron dan Harri VIII, drwy’r hyn a alwodd Lewis yn ‘ddedfryd anghyfiawn’ ŵyr Rhys ap Thomas. Yn 1547 gofynnodd Gruffudd ap Rhys, Griffith Rice yn Saesneg, i Edward VI adfer ei deulu, a dechrau prynu’n ôl ei diroedd; parhaodd ei fab Walter a’i ŵyr Henry y gwaith.[[cite:dn-lewis,dn-nt-history]]",
        "Erbyn 1659 roedd yr ystad yn gyfan eto yn nwylo Edward Rice, a wnaeth barc ceirw, ac yn 1660 cododd Newton House ychydig i’r gogledd o’r castell. Cafodd ei enw o’r ‘dref newydd’ ganoloesol. Ailgodwyd pen y gorthwr crwn mawr yn dŷ haf, fel y gallai’r teulu edrych allan dros eu parc o dŵr Rhys Gryg.[[cite:dn-nt-history,g04-coflein-dinefwr,ct-castlewales-dinefwr]]",
        "Arhosodd y teulu am dros dri chan mlynedd. Erbyn 1849 yr Arglwydd Dynevor oedd ei ben, a galwyd y tŷ ei hun yn Dynevor Castle. Yn y 1850au cafodd y ffrynt Gothig sydd ganddo o hyd.[[cite:dn-lewis,dn-nt-history]]",
        "## Y parc",
        "Yn y ddeunawfed ganrif ailluniodd George Rice a’i wraig Cecil y parc, gan blannu clystyrau a rhodfeydd o goed tua 1770. Daeth Lancelot ‘Capability’ Brown, cynllunydd tirweddau enwocaf yr oes, yn 1775 ac ysgrifennu fod natur wedi bod yn hael iawn a chelfyddyd heb wneud dim niwed. Awgrymodd lwybr gyda choed yn nodau, a ddilynir gan ymwelwyr o hyd.[[cite:dn-nt-history,dn-nt-brown]]",
        "> Nature has been truly bountiful and art has done no harm. | Capability Brown yn Ninefwr, 1775",
        "Yn y parc ceirw mae rhai o goed hynaf Cymru, ac mae ei hyddod brith yn crwydro oddi tanynt o hyd. Mae cigfrain, sy’n gysylltiedig ers tro â theulu Dinefwr, a barcutiaid coch yn nythu yn ei goed. Mae’r parc cyfan, rhyw 800 erw, bellach yn Warchodfa Natur Genedlaethol.[[cite:dn-nt-brown,dn-nt-home,g72-nt-dinefwr]]",
        "Mae’r parc yn hŷn na’r castell. Rhwng 2003 a 2007 daeth arolwg a chloddio o hyd i ddwy gaer Rufeinig yma, y naill ar ben y llall, gyda ffyrdd ac anheddiad sifil, i gyd wedi’u cadw’n eithriadol o dda.[[cite:g03-heneb-llandeilo-forts]] Ysgrifennodd y bardd Spenser am ‘fryniau coediog Dinefwr’, ac erbyn diwedd yr ail ganrif ar bymtheg roedd y castell adfeiliedig eisoes yn olygfa enwog yn nhirwedd Bictiwrésg y parc.[[cite:dn-lewis,lp-dinefwr-coflein]]",
        "## Dinefwr heddiw",
        "Daeth y parc i ofal yr Ymddiriedolaeth Genedlaethol yn 1987 a Newton House yn 1990. Cadw sy’n gofalu am y castell, ac ers 2024 mae Cadw yn defnyddio’i enw Cymraeg, Castell Dinefwr, yn Saesneg yn ogystal ag yn Gymraeg.[[cite:dn-nt-history,g70-cadw-dinefwr,g77-gov-cadwnames]]",
        "O’r maes parcio wrth Newton House dringa llwybr serth drwy’r coed at y castell mewn rhyw ugain munud. O ben y gorthwr edrychwch i’r gorllewin i lawr y Tywi at Ddryslwyn ac i’r de dros y dyffryn tua Charreg Cennen, y tiroedd a reolai’r Arglwydd Rhys a’i feibion.[[cite:dn-cadw-visit,dn-morris-three]]",
        "Y darlledwr Wynford Vaughan Thomas a’i dywedodd orau: os cymerwch ddyrnaid o bridd Dinefwr a’i wasgu yn eich llaw, y sudd a lifa o’ch dwylo yw hanfod Cymru.[[cite:dn-nt-home]] Rwyf wedi tynnu llun y castell fel y gallai fod wedi edrych tua 1250, a gallwch gerdded drwyddo mewn 3D.",
        "-> court-dinefwr.html | Cerdded drwy Ddinefwr mewn 3D",
        "## Rhagor am Ddinefwr",
        "-> event-the-lord-rhys.html | Yr Arglwydd Rhys, tywysog y de",
        "-> person-hywel-dda.html | Hywel Dda, y brenin a’i gyfraith",
        "-> battle-coed-llathen-and-cymerau.html | Coed Llathen a Chymerau, 1257",
        "-> event-the-rising-of-rhys-ap-maredudd.html | Gwrthryfel Rhys ap Maredudd, 1287",
        "-> person-rhys-gryg.html | Rhys Gryg, adeiladydd y tŵr crwn",
        "-> person-maredudd-ap-rhys-gryg.html | Maredudd ap Rhys Gryg, buddugwr Cymerau",
    ],
)
