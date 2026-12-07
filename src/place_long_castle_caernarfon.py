"""Castell Caernarfon: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute page, with
more pages on its sieges, builders and people). Same format as src/place_long.py. The new sources for the whole
Caernarfon set (place, battles, investiture, Madog ap Llywelyn) are all kept here, prefix ca-."""
from person_long_common import src

LONG, CITES = {}, {}

_ARCH = "https://archive.org/stream/"


def _s(short_en, short_cy, title, by_en, by_cy, note, url=None):
    return src(short_en, short_cy, title, by_en, by_cy, note[0], note[1], url=url)

CITES["ca-cadw-lb3814"] = _s(
    "Cadw, listed building 3814", "Cadw, adeilad rhestredig 3814",
    "Caernarfon Castle (listed building 3814, Grade I): history and description",
    "Cadw, Full Report for Listed Buildings, drawing on Arnold Taylor, Caernarfon Castle and Town Walls (5th edition, 2001)",
    "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig, yn seiliedig ar Arnold Taylor, Caernarfon Castle and Town Walls (5ed argraffiad, 2001)",
    ("Begun in 1283 and still unfinished when work stopped about 1330, as fortress, palace and seat of government; Earl Hugh of "
     "Chester raised a motte and bailey here in the late 11th century, and after the Welsh regained Gwynedd by 1115 it became a "
     "residence of the Welsh princes, Llywelyn ap Gruffudd among them; James of St George, who had built St Georges d’Espéranche "
     "for Philip of Savoy, was the architect; the polygonal towers and banded stone echo the walls of Constantinople; the south "
     "side, from the Eagle Tower to the North-east Tower, was built mainly in 1283–1292, and the side facing the town after the "
     "rising of 1294, largely in 1295–1301; the Eagle Tower was finished in 1316–17, and in 1316 the timber ‘Hall of Llywelyn’ was "
     "taken down at Conwy and shipped to Caernarfon; the upper part of the King’s Gate, with its statue of Edward II, dates from "
     "1321; a water gate below the Eagle Tower was planned for supplies by boat but not finished; the Queen’s Gate stands high above "
     "the ground and was never finished; the shouldered door heads are called the ‘Caernarfon lintel’; the Queen’s Tower was called "
     "the ‘Banner Tower’ in the 14th century; it was held for Charles I in the Civil War and surrendered to Parliament in 1646; in "
     "the 18th century it became one of the most celebrated ruins in Wales; restored from the late 19th century under Sir Llewelyn "
     "Turner, deputy constable; it passed from the Crown to the Office of Works in 1908, and floors and wall-walks were put back by "
     "1911; the Royal Welch Fusiliers museum is in the Queen’s and Chamberlain Towers; listed Grade I as one of the finest medieval "
     "castles in Wales, unique in its royal associations.",
     "Dechreuwyd yn 1283 ac roedd heb ei orffen pan beidiodd y gwaith tua 1330, yn gaer, yn balas ac yn ganolfan llywodraeth; "
     "cododd yr Iarll Hugh o Gaer fwnt a beili yma ddiwedd yr 11eg ganrif, ac wedi i’r Cymry adennill Gwynedd erbyn 1115 daeth yn "
     "un o lysoedd y tywysogion, Llywelyn ap Gruffudd yn eu plith; James o St George, a gododd St Georges d’Espéranche i Philip o "
     "Safwy, oedd y pensaer; mae’r tyrau amlochrog a’r bandiau cerrig yn adleisio muriau Caergystennin; codwyd yr ochr ddeheuol "
     "yn bennaf yn 1283–1292, a’r ochr at y dref wedi gwrthryfel 1294, yn bennaf yn 1295–1301; gorffennwyd Tŵr yr Eryr yn "
     "1316–17, ac yn 1316 tynnwyd ‘Neuadd Llywelyn’ o bren i lawr yng Nghonwy a’i chludo ar long i Gaernarfon; mae rhan uchaf Porth "
     "y Brenin, gyda delw Edward II, o 1321; cynlluniwyd porth dŵr dan Dŵr yr Eryr ond nis gorffennwyd; ni orffennwyd Porth y "
     "Frenhines chwaith; gelwir pen siâp ysgwydd y drysau yn ‘lintel Caernarfon’; ‘Tŵr y Faner’ oedd Tŵr y Frenhines yn y 14eg "
     "ganrif; fe’i daliwyd dros Siarl I yn y Rhyfel Cartref ac ildiodd i’r Senedd yn 1646; yn y 18fed ganrif daeth yn un o "
     "adfeilion enwocaf Cymru; fe’i hadferwyd o ddiwedd y 19eg ganrif dan Syr Llewelyn Turner, y dirprwy gwnstabl; aeth o ddwylo’r "
     "Goron i’r Swyddfa Weithfeydd yn 1908, a rhoddwyd lloriau a rhodfeydd y muriau yn ôl erbyn 1911; mae amgueddfa’r Ffiwsilwyr "
     "Brenhinol Cymreig yn Nhŵr y Frenhines a Thŵr y Siambrlen; rhestredig Gradd I fel un o gestyll canoloesol gorau Cymru."),
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3814")

CITES["ca-clark"] = _s(
    "Clark, 1884", "Clark, 1884",
    "Mediaeval Military Architecture in England, vol. I, ‘Caernarvon Castle’, pp. 309–314",
    "George T. Clark (London: Wyman and Sons, 1884); Internet Archive",
    "George T. Clark (Llundain: Wyman and Sons, 1884); Internet Archive",
    ("Of Edward I’s three greatest works in Wales Caernarfon is the chief, and no castle in Britain is laid out with greater "
     "uniformity; it stands where the Seiont meets the Menai, so that river and sea guard two sides; Segontium, or Caer Seiont, was "
     "followed by the Welsh Caer yn Arfon; the castle is shaped somewhat like an hourglass, about 100 yards long and 30 to 40 broad; "
     "the King’s Gate bears a statue of Edward II; the sill of the Queen’s Gate is some 25 feet above the ground; each tower has a "
     "tall stair turret rising about 20 feet above the roof; on the south front two galleries run through the thickness of the "
     "wall below the wall-walk, giving a triple line of loops fit for longbow or crossbow; the Eagle Tower is a kind of keep, the "
     "most ornate, meant for distinguished visitors; the Well Tower holds a well 5 feet across; the great hall was 100 feet by 60; "
     "the castle is mainly of limestone; it was begun in 1283, and in one year Caernarfon alone cost above £3,000; the Eagle Tower "
     "was roofed in 1316 and the king’s statue set over the gate in 1320; Mr Salvin advised on its repair and Mr Turner, deputy "
     "constable, watched over it.",
     "O dri gwaith mwyaf Edward I yng Nghymru Caernarfon yw’r pennaf, ac nid oes castell ym Mhrydain â chynllun mwy unffurf; saif "
     "lle mae Seiont yn cwrdd â’r Fenai, fel bod afon a môr yn gwarchod dwy ochr; daeth Caer yn Arfon y Cymry ar ôl Segontium; mae "
     "siâp y castell braidd fel awrwydr, tua 100 llath o hyd a 30 i 40 o led; mae delw Edward II ar Borth y Brenin; mae trothwy "
     "Porth y Frenhines tua 25 troedfedd uwchlaw’r ddaear; mae gan bob tŵr dyred grisiau tal; ar yr wyneb deheuol mae dwy oriel yn "
     "rhedeg drwy drwch y mur dan y rhodfa, gan roi tair rhes o saethdyllau i’r bwa hir neu’r bwa croes; Tŵr yr Eryr yw’r mwyaf "
     "addurnedig, ar gyfer ymwelwyr o fri; mae ffynnon 5 troedfedd ar draws yn Nhŵr y Ffynnon; roedd y neuadd fawr yn 100 troedfedd "
     "wrth 60; calchfaen yw’r rhan fwyaf o’r castell; dechreuwyd yn 1283, ac mewn un flwyddyn costiodd Caernarfon dros £3,000; "
     "toiwyd Tŵr yr Eryr yn 1316 a gosodwyd delw’r brenin uwchben y porth yn 1320."),
    url=_ARCH + "mediaevalmilitar01claruoft/mediaevalmilitar01claruoft_djvu.txt")

CITES["ca-lloyd2"] = _s(
    "Lloyd, 1911, vol. II", "Lloyd, 1911, cyf. II",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 392, 686 and 744–746",
    "John Edward Lloyd (London: Longmans, Green, 1911); Internet Archive",
    "John Edward Lloyd (Llundain: Longmans, Green, 1911); Internet Archive",
    ("p. 392: according to the Life of Gruffudd ap Cynan, Earl Hugh of Chester built castles in Arfon, ‘the one at Carnarvon and "
     "the other at Bangor’, and in Anglesey; by 1094 the Norman conquest of North Wales seemed almost complete, but in the years "
     "that followed the Normans were challenged, attacked and finally driven altogether out of the region; p. 686 note: among the "
     "royal residences of Llywelyn ab Iorwerth’s time were Carnarvon, Rhosyr, Cemais and Llanfaes; p. 744 note: on 12 April 1272, "
     "at Carnarvon, Rhodri ap Gruffudd sealed a deed giving up any share of Gwynedd to Llywelyn; p. 746: Llywelyn ap Gruffudd gave "
     "the abbey of Aberconwy the royal chapels of Llanbadrig and Llanbeblig, attached to his courts of Cemais and Carnarvon.",
     "t. 392: yn ôl Buchedd Gruffudd ap Cynan, cododd yr Iarll Hugh o Gaer gestyll yn Arfon, ‘un yng Nghaernarfon a’r llall ym "
     "Mangor’, ac ym Môn; erbyn 1094 ymddangosai concwest y Normaniaid ar y Gogledd bron yn gyflawn, ond yn y blynyddoedd wedyn "
     "fe’u heriwyd, ymosodwyd arnynt a’u gyrru’n llwyr o’r ardal; t. 686 nodyn: ymhlith llysoedd brenhinol oes Llywelyn ab "
     "Iorwerth roedd Caernarfon, Rhosyr, Cemais a Llan-faes; t. 744 nodyn: ar 12 Ebrill 1272, yng Nghaernarfon, seliodd Rhodri ap "
     "Gruffudd weithred yn ildio unrhyw gyfran o Wynedd i Lywelyn; t. 746: rhoddodd Llywelyn ap Gruffudd gapeli brenhinol "
     "Llanbadrig a Llanbeblig, a oedd yn perthyn i’w lysoedd yng Nghemais a Chaernarfon, i abaty Aberconwy."),
    url=_ARCH + "historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt")

CITES["ca-lewis"] = _s(
    "Lewis, 1849", "Lewis, 1849",
    "Carnarvon, in A Topographical Dictionary of Wales",
    "Samuel Lewis, A Topographical Dictionary of Wales (London, 1849), via British History Online",
    "Samuel Lewis, A Topographical Dictionary of Wales (Llundain, 1849), drwy British History Online",
    ("Gerald of Wales passed through in 1188, and a charter of Llywelyn ab Iorwerth to Penmon priory is dated from Carnarvon in "
     "1221; Edward I first entered the town on 1 April 1284, and Queen Eleanor gave birth there on 25 April; the first constable, "
     "John de Havering, had a garrison of forty, fifteen of them crossbowmen, with a chaplain, a surgeon and a smith; limestone "
     "came from Anglesey and gritstone from near the Faenol, and the walls of Segontium furnished part of the stone; Roger de "
     "Puleston, made sheriff of Anglesey in 1284, lived at Plas Puleston in the town; in 1294, ordered to raise a tax for the war "
     "with France, he was killed, and the rising surprised the castle and the town when it was crowded for the great fair, and set the town on fire; after "
     "the rising the works began afresh; Edward of Carnarvon received the homage of the Welsh at Chester in 1301, with a chaplet of "
     "gold and a silver sceptre; the Eagle Tower was roofed in November 1316, floored in February 1317 and its eagle set up in "
     "March; the king’s statue was fixed over the gate in April 1320, dates first brought to light by the Rev. C. H. Hartshorne at a meeting of the Cambrian "
     "Archaeological Association held at Carnarvon in 1848; in 1402 the town was assaulted by Owain Glyndŵr’s troops and defended by Ieuan ap Maredudd and Maredudd ab Hwlcyn "
     "Llwyd of Glynllifon, and Ieuan, who died in the siege, had to be carried by sea to be buried at Penmorfa; in the Civil War "
     "Captain Swanley took the town and castle in 1644 with 400 prisoners, the Royalists won it back under Lord Byron, and in 1646 "
     "it surrendered on honourable terms to Major-General Mytton; in 1648 Sir John Owen besieged Mytton there but was beaten near "
     "Aber; the town was made a free borough by Edward I in 1284; the west gate is called Porth yr Aur.",
     "Aeth Gerallt Gymro drwyddi yn 1188, a dyddiwyd siarter gan Lywelyn ab Iorwerth i briordy Penmon o Gaernarfon yn 1221; daeth "
     "Edward I i’r dref am y tro cyntaf ar 1 Ebrill 1284, a ganwyd mab i’r Frenhines Eleanor yno ar 25 Ebrill; roedd gan y "
     "cwnstabl cyntaf, John de Havering, garsiwn o ddeugain, pymtheg ohonynt yn wŷr bwa croes, gyda chaplan, meddyg a gof; daeth "
     "calchfaen o Fôn a charreg grut o gyffiniau’r Faenol, a rhoddodd muriau Segontium ran o’r cerrig; lladdwyd Roger de "
     "Puleston, siryf Môn, yn 1294 wrth gasglu treth at y rhyfel â Ffrainc, a chipiodd y gwrthryfel y castell a’r dref pan oedd yn "
     "llawn adeg y ffair fawr; wedi’r gwrthryfel dechreuwyd y gwaith o’r newydd; cafodd Edward o Gaernarfon wrogaeth y Cymry yng "
     "Nghaer yn 1301; toiwyd Tŵr yr Eryr ym mis Tachwedd 1316, a chodwyd ei eryr ym mis Mawrth 1317; gosodwyd delw’r brenin uwchben "
     "y porth ym mis Ebrill 1320; yn 1402 ymosododd milwyr Owain Glyndŵr ar y dref, a’i hamddiffyn gan Ieuan ap Maredudd a "
     "Maredudd ab Hwlcyn Llwyd o Lynllifon, a bu rhaid cludo corff Ieuan, a fu farw yn y gwarchae, ar y môr i’w gladdu ym "
     "Mhenmorfa; yn y Rhyfel Cartref cipiodd Capten Swanley y dref a’r castell yn 1644 gyda 400 o garcharorion, adenillodd y "
     "Brenhinwyr hi dan yr Arglwydd Byron, ac yn 1646 ildiodd ar delerau anrhydeddus i’r Uwchfrigadydd Mytton; yn 1648 bu Syr John "
     "Owen yn gwarchae ar Mytton yno ond fe’i trechwyd ger Aber; gwnaeth Edward I y dref yn fwrdeistref rydd yn 1284."),
    url="https://www.british-history.ac.uk/topographical-dict/wales/pp202-228")

CITES["ca-morris"] = _s(
    "Morris, 1901", "Morris, 1901",
    "The Welsh Wars of Edward I, pp. 253–270 and 308–309",
    "John E. Morris (Oxford: Clarendon Press, 1901), from the original documents; Internet Archive",
    "John E. Morris (Rhydychen: Clarendon Press, 1901), o’r dogfennau gwreiddiol; Internet Archive",
    ("p. 253: the Earl of Surrey was sent to Chester on 18 October 1294; the first to rise in the north were doubtless the men "
     "raised for Gascony, and they ravaged the king’s manor of Overton in Flintshire; their chief exploit was the seizure of "
     "Caernarfon; pp. 255–256: Edward was at Bangor on 7 and 8 January 1295, the Welsh rushed down from the spurs of Snowdonia and "
     "took his whole supply train, and he had to fall back on Conwy and be besieged there, with floods and a high tide cutting him "
     "off; he would not keep for himself the one small cask of wine; pp. 259–260: the castles of the coast were fed by sea, and "
     "ships from Ireland relieved Harlech and Criccieth in the spring; pp. 263–266: Anglesey was occupied on 15 April and the "
     "building of Beaumaris begun; a list survives of seventy-four hostages from Caernarfonshire and Meirionnydd; John de Havering "
     "was made Justiciar of North Wales to make the peace and see to the castle-building, and later received Madog’s submission; a later Welsh chronicle says that Madog, still in arms, made a successful raid into Shropshire before Havering brought him to surrender, which Morris thought may well be true; "
     "Edward had Havering look into the grievances of the people of North Wales against the king’s officers since the conquest; "
     "pp. 267–270: a report of 26 February 1296 by Walter de Hereford and Hugh de Leominster, clerks of the works at Caernarfon, "
     "says the town walls were done first and finished by 10 September 1295, and John de Havering’s covering letter begged that the money for the slow work at Caernarfon should not be turned aside to Beaumaris, whose officials had stopped 650 marks; by 27 November the men had been paid only £100 with "
     "at least £400 owing, yet they had gone on building; pp. 308–309: the court rolls of Ruthin show the mood before the rising, "
     "and in August 1295 a man was fined for cutting down a tree by Madog’s leave ‘at the time when the said Madog made himself "
     "lord’.",
     "t. 253: anfonwyd Iarll Surrey i Gaer ar 18 Hydref 1294; y cyntaf i godi yn y gogledd oedd y gwŷr a godwyd i fynd i "
     "Gasgwyn, ac anrheithiasant faenor y brenin yn Overton yn sir y Fflint; eu camp bennaf oedd cipio Caernarfon; tt. 255–256: "
     "roedd Edward ym Mangor ar 7 ac 8 Ionawr 1295, rhuthrodd y Cymry i lawr o lethrau Eryri a chipio’i holl wagenni bwyd, a bu "
     "rhaid iddo encilio i Gonwy a dioddef gwarchae yno; tt. 259–260: bwydwyd cestyll yr arfordir o’r môr; tt. 263–266: "
     "meddiannwyd Môn ar 15 Ebrill a dechrau codi Biwmares; erys rhestr o saith deg pedwar o wystlon o siroedd Caernarfon a "
     "Meirionnydd; gwnaed John de Havering yn Ustus Gogledd Cymru, a derbyniodd ymostyngiad Madog; gorchmynnodd Edward iddo holi "
     "cwynion pobl y Gogledd yn erbyn swyddogion y brenin; tt. 267–270: adroddiad 26 Chwefror 1296 gan Walter de Hereford a Hugh "
     "de Leominster, clercod y gwaith yng Nghaernarfon: codwyd muriau’r dref yn gyntaf a’u gorffen erbyn 10 Medi 1295; erbyn 27 "
     "Tachwedd dim ond £100 a dalwyd i’r gweithwyr gydag o leiaf £400 yn ddyledus, ond aethant ymlaen i adeiladu; tt. 308–309: "
     "dirwywyd dyn ym mis Awst 1295 am dorri coeden drwy ganiatâd Madog ‘yn yr amser pan wnaeth y dywededig Fadog ei hun yn "
     "arglwydd’."),
    url=_ARCH + "welshwarsofedwar00morr/welshwarsofedwar00morr_djvu.txt")

CITES["ca-wylie-1401"] = _s(
    "Wylie, 1884", "Wylie, 1884",
    "History of England under Henry the Fourth, vol. I, pp. 147–148 and 245–247",
    "James Hamilton Wylie (London: Longmans, Green, 1884); Internet Archive",
    "James Hamilton Wylie (Llundain: Longmans, Green, 1884); Internet Archive",
    ("Early in the rising Caernarfon was given a strong garrison of twenty men-at-arms and eighty archers under John Bolde, with a "
     "promise of three months’ pay; on 2 November 1401 Owain, with a large host, appeared before Caernarfon, but Bolde had lately "
     "received his long-awaited arrears, the garrison had learnt caution from what had happened at Conwy, and when Owain’s men came "
     "on under his white standard with the golden dragon the townsmen poured out against them and drove them off with a loss of "
     "300 men.",
     "Yn gynnar yn y gwrthryfel cafodd Caernarfon garsiwn cryf o ugain o wŷr arfog ac wyth deg o saethwyr dan John Bolde, gydag "
     "addewid o dri mis o gyflog; ar 2 Tachwedd 1401 daeth Owain gyda llu mawr o flaen Caernarfon, ond roedd Bolde newydd gael ei "
     "ôl-gyflog, roedd y garsiwn wedi dysgu gwers o’r hyn a ddigwyddodd yng Nghonwy, a phan ddaeth gwŷr Owain dan ei faner wen â’r "
     "ddraig aur rhuthrodd gwŷr y dref allan a’u gyrru ymaith gan golli 300 o ddynion."),
    url=_ARCH + "historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["ca-wylie-1401b"] = _s(
    "Wylie, 1884", "Wylie, 1884",
    "History of England under Henry the Fourth, vol. I, pp. 216 and 248–250",
    "James Hamilton Wylie (London: Longmans, Green, 1884); Internet Archive",
    "James Hamilton Wylie (Llundain: Longmans, Green, 1884); Internet Archive",
    ("p. 216: while Conwy was held against him in 1401, Henry Percy went on to Caernarfon to hold his sessions as Justice of North "
     "Wales, proclaiming the king’s pardon, and on 3 May he reported that the commons of Meirionnydd and Caernarfon, ‘the two most "
     "disaffected counties in Wales’, had come before him and promised to pay the dues they had paid under King Richard; "
     "pp. 248–250: early in June Scottish ships had appeared off the coast of Caernarfon, and Percy fitted out vessels at his own "
     "cost and chased one with 35 armed men into Milford Haven; Owain’s letters to the King of Scotland and the lords of Ireland "
     "were dated from North Wales on 29 November and sent by way of Ireland; to the Scottish king he wrote, in French, that both "
     "were descended from sons of Brutus, he from Camber and the king from Albanact, and asked ‘kneeling on my knees’ for soldiers; "
     "to the Irish lords he wrote that only while he held out in Wales could they hope for peace; through that winter Owain was "
     "master of the open country in Caernarfonshire and Meirionnydd; an attack on Harlech was averted only by sending 100 "
     "men-at-arms and 400 archers from Chester on 14 December 1401; early in 1402 Owain drew Lord Grey of Ruthin into a trap, took "
     "him prisoner and carried him for safety to the mountains of Caernarfonshire.",
     "t. 216: tra daliwyd Conwy yn ei erbyn yn 1401, aeth Henry Percy ymlaen i Gaernarfon i gynnal ei sesiynau fel Ustus Gogledd "
     "Cymru, gan gyhoeddi pardwn y brenin, ac ar 3 Mai adroddodd fod cymunedau Meirionnydd a Chaernarfon, ‘y ddwy sir fwyaf "
     "anfodlon yng Nghymru’, wedi dod ger ei fron ac addo talu’r tollau a dalent dan y Brenin Rhisiart; tt. 248–250: yn gynnar ym "
     "mis Mehefin ymddangosodd llongau o’r Alban oddi ar arfordir Caernarfon, a pharatôdd Percy longau ar ei gost ei hun ac "
     "ymlid un gyda 35 o wŷr arfog i Aberdaugleddau; dyddiwyd llythyrau Owain at frenin yr Alban ac arglwyddi Iwerddon o Ogledd "
     "Cymru ar 29 Tachwedd a’u hanfon drwy Iwerddon; at frenin yr Alban ysgrifennodd, yn Ffrangeg, fod y ddau’n disgyn o feibion "
     "Brutus, ef o Gamber a’r brenin o Albanact, a gofyn ‘ar fy ngliniau’ am filwyr; at arglwyddi Iwerddon ysgrifennodd mai dim "
     "ond tra daliai ef allan yng Nghymru y gallent hwy obeithio am heddwch; drwy’r gaeaf hwnnw Owain oedd meistr y wlad agored yn "
     "siroedd Caernarfon a Meirionnydd; arbedwyd Harlech rhag ymosodiad dim ond drwy anfon 100 o wŷr arfog a 400 o saethwyr o Gaer "
     "ar 14 Rhagfyr 1401; yn gynnar yn 1402 denodd Owain yr Arglwydd Grey o Ruthun i fagl, ei ddal a’i gludo i ddiogelwch i "
     "fynyddoedd sir Gaernarfon."),
    url=_ARCH + "historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["ca-wylie-1403"] = _s(
    "Wylie, 1884", "Wylie, 1884",
    "History of England under Henry the Fourth, vol. I, chapter XXXI, ‘Caernarvon, Harlech, and Dartmouth’, pp. 429–433, and pp. 445–446",
    "James Hamilton Wylie (London: Longmans, Green, 1884), from the letters and Exchequer records; Internet Archive",
    "James Hamilton Wylie (Llundain: Longmans, Green, 1884), o’r llythyrau a chofnodion y Trysorlys; Internet Archive",
    ("The French and Bretons who landed in Carmarthen Bay in October 1403 stayed on the Welsh coasts through the winter with the "
     "help of Owain’s men; late in the year they sailed north and attempted an assault on Caernarfon Castle, in armed ships under "
     "Jean d’Espagne, but were beaten off; upon this the Welsh of Anglesey, cut off from the mainland and overawed by Beaumaris, submitted on 2 December; the garrison of twenty men-at-arms and eighty archers under John Bolde then dwindled, "
     "eleven dying of sickness or wounds, until by the end of the year only 28 fighting men were left for town and castle; Owain "
     "and the French then made great preparations, with engines, ‘sows’ and long scaling ladders, while ‘all Caernarvonshire’ "
     "made ready to cross to Anglesey and fetch away its people and cattle; the siege began on Wednesday 16 January 1404; with "
     "Bolde away, the defence was led by his deputy Robert Pary, and a woman of Caernarfon carried the news to Chester; the keeper "
     "of Conwy wrote that 200 men at Conwy and 200 at Caernarfon could hold the two counties through the winter; Cardigan, "
     "Aberystwyth, Lampeter, Harlech, Criccieth and Caernarfon were closely blockaded, kept supplied by two Bristol captains; the "
     "siege of Caernarfon does not seem to have prospered, but Harlech fell to the Welsh in the spring; Ieuan ap Maredudd of the "
     "garrison died about this time, and his body had to be taken by sea to Penmorfa because it was not safe to carry it across "
     "the county by land.",
     "Arhosodd y Ffrancod a’r Llydawyr a laniodd ym Mae Caerfyrddin ym mis Hydref 1403 ar arfordir Cymru drwy’r gaeaf gyda chymorth "
     "gwŷr Owain; tua diwedd y flwyddyn hwyliasant i’r gogledd a cheisio ymosod ar Gastell Caernarfon, mewn llongau arfog dan Jean "
     "d’Espagne, ond fe’u gyrrwyd ymaith; ar hynny ymostyngodd Cymry Môn, wedi’u torri i ffwrdd o’r tir mawr, ar 2 Rhagfyr; yna crebachodd y garsiwn o ugain o wŷr arfog ac wyth deg o saethwyr dan John Bolde, gydag "
     "un ar ddeg yn marw o haint neu glwyfau, nes nad oedd ond 28 o ymladdwyr ar ôl erbyn diwedd y flwyddyn; paratôdd Owain a’r "
     "Ffrancod yn fawr, gydag offer gwarchae, ‘hychod’ ac ysgolion hirion, a pharatôdd ‘holl sir Gaernarfon’ i groesi i Fôn i "
     "gyrchu ei phobl a’i gwartheg; dechreuodd y gwarchae ddydd Mercher 16 Ionawr 1404; gyda Bolde i ffwrdd arweiniwyd yr "
     "amddiffyn gan ei ddirprwy Robert Pary, a chariodd gwraig o Gaernarfon y newydd i Gaer; ysgrifennodd ceidwad Conwy y gallai "
     "200 o wŷr yng Nghonwy a 200 yng Nghaernarfon ddal y ddwy sir drwy’r gaeaf; roedd Aberteifi, Aberystwyth, Llanbedr, Harlech, "
     "Cricieth a Chaernarfon dan warchae clos; nid ymddengys i’r gwarchae ar Gaernarfon lwyddo, ond syrthiodd Harlech i’r Cymry yn "
     "y gwanwyn; bu farw Ieuan ap Maredudd o’r garsiwn tua’r adeg hon, a bu rhaid cludo’i gorff ar y môr i Benmorfa."),
    url=_ARCH + "historyofengland01wyliuoft/historyofengland01wyliuoft_djvu.txt")

CITES["ca-bradley"] = _s(
    "Bradley, 1901", "Bradley, 1901",
    "Owen Glyndwr and the Last Struggle for Welsh Independence, pp. 139–140, 175–176 and 217–219",
    "A. G. Bradley (New York and London: G. P. Putnam’s Sons, 1901); Internet Archive",
    "A. G. Bradley (Efrog Newydd a Llundain: G. P. Putnam’s Sons, 1901); Internet Archive",
    ("pp. 139–140: in 1401 Hotspur left his force before Conwy and went on to Caernarfon, where he held his sessions as Justice of North Wales and openly proclaimed a pardon to all who would come in and give up their arms; Bradley thought his report that the north was coming back to its allegiance sanguine and premature; pp. 175–176: in 1402 Owain came north and invested the three castles of Caernarfon, Harlech and Criccieth, with Rhys and "
     "Gwilym ap Tudur beside him again; Robert ap Maredudd of Cefn-y-fan and Gesail Gyfarch near Criccieth was with Owain, while "
     "his brother Ieuan ap Maredudd stood for the king and was in Caernarfon Castle as joint governor with John Bolde; pp. 217–219: "
     "a few hundred Bretons crept round the coast of Llŷn and made an attempt on Caernarfon, and soon afterwards joined Glyndŵr in "
     "its investment; Anglesey, cut off by the castles of Conwy, Caernarfon and Beaumaris, gave in for the moment, though so many of Glyndŵr’s soldiers, the Tudurs at their head, came from Anglesey; in January 1404 the garrison was down to fewer than thirty, and only twenty-eight men were inside when Owain, "
     "with his own people and the French, threw themselves against it; the walls and defences of the castle are much what they "
     "were in Glyndŵr’s day, with the deep moat on the town side and the harbour below on the other.",
     "tt. 175–176: yn 1402 daeth Owain i’r gogledd a gwarchae ar dri chastell Caernarfon, Harlech a Chricieth, gyda Rhys a Gwilym "
     "ap Tudur wrth ei ochr eto; roedd Robert ap Maredudd o Gefn-y-fan a Gesail Gyfarch ger Cricieth gydag Owain, tra safai ei "
     "frawd Ieuan ap Maredudd dros y brenin a’i fod yng Nghastell Caernarfon yn gyd-lywodraethwr gyda John Bolde; tt. 217–219: "
     "ymlusgodd ychydig gannoedd o Lydawyr o amgylch arfordir Llŷn a cheisio ymosod ar Gaernarfon, ac yn fuan wedyn ymunasant â "
     "Glyndŵr yn y gwarchae; ym mis Ionawr 1404 roedd y garsiwn i lawr i lai na deg ar hugain, a dim ond wyth ar hugain oedd y tu "
     "mewn pan daflodd Owain, gyda’i bobl ei hun a’r Ffrancod, ei hun yn ei erbyn."),
    url=_ARCH + "owenglyndwrlasts00brad/owenglyndwrlasts00brad_djvu.txt")

CITES["ca-bbc-evans"] = _s(
    "Neil Evans, BBC Wales", "Neil Evans, BBC Cymru",
    "The Investiture of the Prince of Wales, 1969",
    "Neil Evans, Cardiff University, for BBC Wales History, drawing on John S. Ellis, Investiture (2008)",
    "Neil Evans, Prifysgol Caerdydd, i BBC Cymru Hanes, ar sail John S. Ellis, Investiture (2008)",
    ("The title Prince of Wales was created by Llywelyn ap Gruffudd in 1267, but since the conquest of 1282 it has been given to the eldest son of the king or queen; the 1911 ceremony appeared ancient but was the first held in that form, and 1969 was an update of it; Charles was proclaimed "
     "Prince of Wales at the Empire Games in Cardiff in 1958, aged nine, and was 20 when invested; a Conservative government had "
     "decided to hold the investiture at Caernarfon; the Labour government hoped it would show a new Wales to the world and "
     "promote tourism, and Croeso ’69 was built around it; George Thomas, Secretary of State for Wales, took a prominent part; "
     "surveys showed around three quarters of people in Wales supported it, though almost half were concerned about the expense; "
     "many supporters of Plaid Cymru backed the monarchy, while its youth section under Dafydd Elis Thomas saw the ceremony as an "
     "insult to Wales; Dafydd Iwan of Cymdeithas yr Iaith wrote and sang ‘Carlo’; early on the day two members of Mudiad Amddiffyn "
     "Cymru were killed at Abergele when the bomb they were carrying to the railway line of the royal train exploded; some days later a young boy was badly hurt by a bomb left in the "
     "town; on his tour afterwards Charles was greeted by large crowds, met Gwynfor Evans at Carmarthen and announced city status "
     "for Swansea before some 7,000 people.",
     "Llywelyn ap Gruffudd a greodd y teitl Tywysog Cymru yn 1267, ond ers concwest 1282 fe’i rhoddwyd i fab hynaf y brenin neu’r frenhines; ymddangosai seremoni 1911 yn hynafol ond dyna’r tro cyntaf iddi gael ei chynnal ar y ffurf honno, a diweddariad ohoni oedd "
     "1969; cyhoeddwyd Charles yn Dywysog Cymru yng Ngêmau’r Ymerodraeth yng Nghaerdydd yn 1958, yn naw oed, ac roedd yn 20 pan "
     "arwisgwyd ef; llywodraeth Geidwadol a benderfynodd gynnal yr arwisgo yng Nghaernarfon; gobeithiai’r llywodraeth Lafur y byddai’n "
     "dangos Cymru newydd i’r byd ac yn hybu twristiaeth, ac adeiladwyd Croeso ’69 o’i gwmpas; cymerodd George Thomas, Ysgrifennydd "
     "Gwladol Cymru, ran amlwg; dangosodd arolygon fod tua thri chwarter pobl Cymru o’i blaid, er bod bron eu hanner yn poeni am y "
     "gost; cefnogai llawer yn Plaid Cymru y frenhiniaeth, ond gwelai ei hadran ieuenctid dan Dafydd Elis Thomas y seremoni yn "
     "sarhad ar Gymru; ysgrifennodd a chanodd Dafydd Iwan ‘Carlo’; yn gynnar ar y dydd lladdwyd dau aelod o Fudiad Amddiffyn Cymru "
     "pan ffrwydrodd y bom a gariant; rai dyddiau wedyn anafwyd bachgen ifanc yn ddrwg gan fom a adawyd yn y dref; ar ei daith "
     "wedyn cafodd Charles groeso torfeydd mawr, cyfarfu â Gwynfor Evans yng Nghaerfyrddin a chyhoeddi statws dinas i Abertawe."),
    url="https://www.bbc.co.uk/wales/history/sites/investiture/pages/investiture-background.shtml")

CITES["ca-royal-honours"] = _s(
    "The Royal Household", "Y Teulu Brenhinol",
    "Honours of the Principality of Wales",
    "The Royal Household, royal.uk",
    "Y Teulu Brenhinol, royal.uk",
    ("In 1911 a new set of Welsh honours was designed for the investiture of Prince Edward at Caernarfon Castle: a coronet, a rod, a "
     "ring, a sword and a mantle; it used gold from a mine in Gwynedd, and the Welsh dragon is on the rod, ring and sword; the rod, "
     "ring and sword of 1911 were used again in 1969, as were the clasps of the 1911 robe; in 1969, before 4,000 guests, the "
     "letters patent were read in English and Welsh, and the Prince received the sword as a symbol of justice, the coronet as a "
     "token of rank, the ring as a token of duty and the rod as a symbol of government.",
     "Yn 1911 cynlluniwyd set newydd o arwyddion Cymreig ar gyfer arwisgo’r Tywysog Edward yng Nghastell Caernarfon: coronig, gwialen, "
     "modrwy, cleddyf a mantell; defnyddiwyd aur o fwynglawdd yng Ngwynedd, ac mae’r ddraig Gymreig ar y wialen, y fodrwy a’r "
     "cleddyf; defnyddiwyd gwialen, modrwy a chleddyf 1911 eto yn 1969; yn 1969, o flaen 4,000 o westeion, darllenwyd y llythyrau "
     "breinio yn Saesneg ac yn Gymraeg, a derbyniodd y Tywysog y cleddyf yn arwydd o gyfiawnder, y goronig yn arwydd o radd, y "
     "fodrwy yn arwydd o ddyletswydd a’r wialen yn arwydd o lywodraeth."),
    url="https://www.royal.uk/encyclopedia/honours-of-the-principality-of-wales")

CITES["ca-hansard-1968"] = _s(
    "Hansard, 12 Dec 1968", "Hansard, 12 Rhag 1968",
    "Prince of Wales (Investiture), House of Commons, 12 December 1968",
    "Hansard, House of Commons debates, vol. 775 (historic Hansard, UK Parliament)",
    "Hansard, dadleuon Tŷ’r Cyffredin, cyf. 775 (Hansard hanesyddol, Senedd y DU)",
    ("Emrys Hughes, MP for South Ayrshire, objected to spending £200,000 at Caernarfon, including £137,000 for temporary "
     "buildings, and said there had been only one investiture at the castle before, in 1911; he cited the Duke of Windsor’s "
     "memoirs, which put the idea down to David Lloyd George, the castle’s constable and the local member; Hughes added from the memoirs that the young prince had not wanted to go and, measured for his costume, protested ‘I cannot go in this rig-out and be photographed before my old friends’; George Thomas, for the "
     "government, replied that a poll had found three people in four in Wales in favour, that Welsh singers, composers and the "
     "BBC Welsh Orchestra were giving their services free, and that he had been at Cardiff Arms Park in 1958 when the Queen’s "
     "message naming Charles Prince of Wales was read out; Hughes listed £12,000 to bring the Household Cavalry from London and "
     "£36,000 for public conveniences; Thomas said there would be one fifth as many troops as before, largely from Welsh regiments, "
     "helping the police to line the route; Thomas also said councils all over Wales were asking for the prince to visit them.",
     "Gwrthwynebodd Emrys Hughes, AS De Ayrshire, wario £200,000 yng Nghaernarfon, gan gynnwys £137,000 ar adeiladau dros dro, a "
     "dywedodd mai un arwisgo yn unig a fu yn y castell o’r blaen, yn 1911; dyfynnodd atgofion Dug Windsor, a roddai’r syniad i "
     "David Lloyd George, cwnstabl y castell a’r aelod lleol; atebodd George Thomas, dros y llywodraeth, fod arolwg wedi canfod tri "
     "o bob pedwar yng Nghymru o’i blaid, fod cantorion a chyfansoddwyr Cymreig a Cherddorfa Gymreig y BBC yn rhoi eu gwasanaeth "
     "am ddim, a’i fod ym Mharc yr Arfau yn 1958 pan ddarllenwyd neges y Frenhines yn enwi Charles yn Dywysog Cymru."),
    url="https://api.parliament.uk/historic-hansard/commons/1968/dec/12/prince-of-wales-investiture")

CITES["ca-hnn"] = _s(
    "History News Network", "History News Network",
    "Medieval document reveals new insights into a 13th century Welsh uprising",
    "History News Network, on G. Rex Smith, ‘The Penmachno Letter Patent and the Welsh Uprising of 1294–95’, Cambrian Medieval Celtic Studies 58 (2009)",
    "History News Network, am G. Rex Smith, ‘The Penmachno Letter Patent and the Welsh Uprising of 1294–95’, Cambrian Medieval Celtic Studies 58 (2009)",
    ("Rex Smith gives the text and translation of a letter patent sealed by Madog ap Llywelyn in December 1294, the only surviving "
     "document issued by a Welsh leader of the rising, confirming a grant of land to Bleddyn Fychan; Bleddyn’s family had stayed "
     "loyal to Edward but wanted their land safe if the Welsh won; Madog styles himself ‘prince of Wales, lord of Snowdonia’, "
     "Snowdonia being the old seat of the Welsh princes; Smith sees the rising as a popular one, caused by the harsh treatment of "
     "the Welsh by Edward’s officials; in September and October 1294 the Welsh overran several castles and large parts of the "
     "country, forcing Edward to give up his planned campaign in Gascony; winning it back cost him about £55,000; Madog surrendered "
     "or was captured in the summer of 1295 and spent the rest of his life in the Tower of London.",
     "Mae Rex Smith yn rhoi testun a chyfieithiad llythyr breinio a seliwyd gan Madog ap Llywelyn ym mis Rhagfyr 1294, yr unig "
     "ddogfen sydd wedi goroesi gan un o arweinwyr Cymreig y gwrthryfel, yn cadarnhau rhodd o dir i Fleddyn Fychan; roedd teulu "
     "Bleddyn wedi aros yn deyrngar i Edward ond am gadw’u tir yn ddiogel pe bai’r Cymry’n ennill; geilw Madog ei hun yn "
     "‘dywysog Cymru, arglwydd Eryri’, Eryri’n hen gartref grym y tywysogion; gwêl Smith y gwrthryfel yn un poblogaidd, wedi’i achosi "
     "gan driniaeth lem swyddogion Edward; ym mis Medi a Hydref 1294 cipiodd y Cymry sawl castell a rhannau helaeth o’r wlad, gan "
     "orfodi Edward i roi’r gorau i’w ymgyrch arfaethedig yng Ngasgwyn; costiodd tua £55,000 iddo adennill y wlad; ildiodd Madog "
     "neu fe’i daliwyd yn haf 1295, a threuliodd weddill ei oes yn Nhŵr Llundain."),
    url="https://www.historynewsnetwork.org/article/125270")


# ---------------------------------------------------------------- Castell Caernarfon
LONG["caernarfon"] = dict(
    en=[
        "Castell Caernarfon stands where the river Seiont meets the Menai Strait, with the mountains of Eryri behind it and Môn across the water. Its banded towers were made to recall the walls of Constantinople and the Welsh story of Macsen Wledig, and it is now part of a World Heritage Site. But the stones tell a longer story than the castle alone: of a Roman fort, of the courts of the Welsh princes, of Edward I’s great plan, and of the Welsh who came back again and again to take it.[[cite:lp-caernarfon-coflein,g75-cadw-caernarfon,mc-castles-unesco]]",
        "|| Roman fort | Segontium, founded AD 77[[cite:sl-cadw-segontium]]",
        "|| Court of the princes | From 1115 to 1283[[cite:ca-cadw-lb3814]]",
        "|| Edward’s castle | Begun 1283, unfinished when work stopped about 1330[[cite:ca-cadw-lb3814]]",
        "|| Taken by the Welsh | 1294, under Madog ap Llywelyn[[cite:b3g-morris-1294,pg-madog-dwb]]",
        "|| Besieged by Owain Glyndŵr | 1401, 1402 and 1403–1404[[cite:ca-wylie-1401,ca-lewis,ca-wylie-1403]]",
        "|| World Heritage Site | Since 1986[[cite:mc-castles-unesco]]",
        "## The fort by the Seiont",
        "The story begins long before the castle, on the hill above the town. There, in AD 77, the Romans built the fort of Segontium, probably under Agricola, and held it for most of the Roman years. It took its name from the river, whose old name, from sego-, ‘vigorous’, still hides in the word Seiont.[[cite:sl-cadw-segontium,g37-museum-segontium]]",
        "Segontium was garrisoned until about AD 394, longer than any other Roman fort in Wales. It stood at the end of the road through north Wales, covered about six acres where Llanbeblig church now stands, and in its later years its main task was to guard the coast against raiders from Ireland. About AD 200 its soldiers of the First Cohort of Sunici repaired the channel that brought in its water.[[cite:g37-museum-segontium,g43-lloyd-segontium]]",
        "Around the fort grew a small town of traders and soldiers’ families, with a bath-house, a guest house and a temple of Mithras. Its foundations can still be seen. Many of its stones, though, went into a later building: the medieval builders took them for Edward I’s castle by the river.[[cite:g43-cadw-segontium,g37-cadw-segontium-more]]",
        "## Macsen and Elen",
        "To the Welsh this was never just a Roman ruin. They called it Caer Saint yn Arfon, or simply Y Gaer yn Arfon, ‘the fort in Arfon’, Arfon being the land facing Môn, and that is where the name Caernarfon comes from.[[cite:g23-lloyd-arfon,g75-lewis-caernarfon]]",
        "Here, in the old story of the Dream of Macsen Wledig, the emperor’s messengers found Elen, daughter of Eudaf, the maiden he had seen in his dream. She asked for three strongholds as her dowry, in Arfon, Caerleon and Carmarthen, and had high roads made between them, the Roads of Elen of the Hosts.[[cite:g62-wcd-elen,lp-caernarfon-coflein]]",
        "Macsen is Magnus Maximus, the general raised as emperor in Britain in AD 383, who led the youth of Britain into Gaul. J. E. Lloyd saw in the old story the deep mark he left on the people of this island.[[cite:g37-lloyd-maximus]] Welsh tradition holds that Elen bore him a son, Peblig, founder of the church of Llanbeblig among the ruins of Segontium.[[cite:g44-bg-peblig,g62-wcd-elen]]",
        "The memory was still strong in the thirteenth century. In 1283, the year Edward I came, the body of ‘Maximus, prince, father of the noble emperor Constantine’ was found at Caernarfon and, at the king’s command, laid with honour in the church.[[cite:cn-flores-1283]]",
        "## A castle of the princes",
        "The first castle here was not Welsh. After the Normans took England, their earl Hugh of Chester pushed into Gwynedd, and the Life of Gruffudd ap Cynan records that he built castles in Arfon, ‘the one at Carnarvon and the other at Bangor’. It was a motte and bailey, an earth mound with a timber tower.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "The Normans did not hold it long. In the years after 1094 they were challenged, attacked and at last driven out of Gwynedd altogether, and by 1115 the Welsh had won back the whole kingdom. The castle at Caernarfon became a home of the Welsh princes.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "When Gerald of Wales travelled through Gwynedd in Lent 1188 he passed through Caernarfon, ‘the castle of Arvon’.[[cite:g23-gerald-gwynedd]] Llywelyn Fawr knew it well: a charter of his to the priory of Penmon was dated from Caernarfon in 1221, and in his day it was one of the royal courts of Gwynedd, with Rhosyr, Cemais and Llanfaes.[[cite:ca-lewis,ca-lloyd2]]",
        "His grandson Llywelyn ap Gruffudd kept court here too. He gave the royal chapel of Llanbeblig, which belonged to his court at Caernarfon, to the monks of Aberconwy. On 12 April 1272, at Caernarfon, his brother Rhodri sealed a deed giving up any claim to a share of Gwynedd.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "## Edward’s great plan",
        "Llywelyn ap Gruffudd fell in 1282, and the conquest of Gwynedd followed quickly. Edward I chose Caernarfon for the grandest of all his works in Wales. Work began in 1283 on a castle, a walled town and a quay together, under his master mason James of St George, who had built a castle-palace for Philip of Savoy.[[cite:ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "The first job was to dig the great ditch and gather men and stone. Limestone came across from Anglesey, gritstone from near the Faenol, and carpenters, diggers and masons were brought in from the English counties. In one year Caernarfon alone cost more than £3,000.[[cite:ca-clark,ca-lewis]]",
        "Edward and Queen Eleanor first came in the summer of 1283 and lodged in timber rooms on the building site. When they came back the next spring the queen was close to her time, and on 25 April 1284 she gave birth to a son, Edward of Caernarfon, later Edward II.[[cite:g05-cadw-caernarfon-more,ca-lewis]]",
        "Caernarfon was made the seat of the new government of the north. The Statute of Wales of 1284 put Anglesey, Caernarfon and Meirionnydd under the Justice of Snowdon, with his chancery and exchequer at Caernarfon. That same year the new town was made a free borough.[[cite:g19-bowen-statute,ca-lewis]]",
        "The first constable, John de Havering, kept the castle with a garrison of forty men, fifteen of them crossbowmen, and a chaplain, a surgeon and a smith.[[cite:ca-lewis]]",
        "The child born here in 1284 was made Prince of Wales in 1301, and Cadw tells how he was presented to the Welsh nobility as a prince ‘that was borne in Wales and could speak never a word of English’. He was the first English Prince of Wales, and all the money of the Crown’s lands in Wales was now his: in Cadw’s words, a bitter pill for a newly conquered nation.[[cite:g05-cadw-caernarfon-more,ca-lewis]]",
        "## Towers of Constantinople",
        "The castle was built to look like no other. Its towers have many sides, and dark bands of stone run through the pale limestone, as on the walls of Constantinople, the city of the emperor Constantine. That was a message for anyone who knew the story of Macsen: this was an imperial seat.[[cite:ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "Seen from above, it is shaped rather like an hourglass, about a hundred yards long and narrow in the middle, following the ridge of rock it stands on. A cross-wall once split it into an upper and a lower ward.[[cite:ca-clark,ca-cadw-lb3814]]",
        "The Eagle Tower, at the western end, is the largest. It was meant for the king’s lieutenant, has walls 18 feet thick, and is crowned by three tall turrets. Carved heads and eagles still stand, weathered, on its battlements, and inside are two small eight-sided chapels.[[cite:g05-cadw-caernarfon-more,ca-cadw-lb3814,lp-caernarfon-coflein]]",
        "Along the south front the builders made something new. Two galleries run through the thickness of the wall below the wall-walk, so that three rows of loops look out over the river, each wide enough for the longbow or the crossbow.[[cite:ca-clark]]",
        "There were two great gates. The King’s Gate faces the town, with a statue of Edward II above its arch. The Queen’s Gate, at the eastern end, opens about 25 feet above the ground today and was never finished. A water gate was planned beneath the Eagle Tower so that boats could bring in supplies, but that too was left undone.[[cite:ca-clark,ca-cadw-lb3814]]",
        "Inside, the Well Tower still holds its well, five feet across, and the outline of the great hall, 100 feet by 60, can be traced against the south wall. The odd shouldered tops of the doorways are so typical of the place that builders call them ‘Caernarfon lintels’.[[cite:ca-clark,ca-cadw-lb3814]]",
        "## Taken in 1294",
        "By 1292 the side facing the river was probably finished, but the side facing the town was still only a ditch and the town wall. Then, at Michaelmas 1294, Wales rose. The Welsh took the town, killed the sheriff, Roger de Puleston, and wrecked the half-built castle, so that it could not be held against them.[[cite:ca-cadw-lb3814,b3g-morris-1294,ca-lewis]]",
        "The leader in the north was Madog ap Llywelyn, of the old royal house of Gwynedd, who took the title Prince of Wales and kept Edward himself on the defensive through that winter. The full story is on its own page, below.[[cite:pg-madog-dwb]]",
        "## Finished and unfinished",
        "Edward came to Caernarfon in person in July 1295 to start the work again. The town walls were rebuilt first, and the castle’s north side, facing the town, rose in the years from 1295 to 1301.[[cite:b3g-morris-1294,ca-cadw-lb3814]]",
        "The work went on more slowly under Edward II. The Eagle Tower was roofed in November 1316 and its stone eagle set up the following March. In 1316 the timber hall of Llywelyn at Conwy, the princes’ own hall, was taken down and shipped round the coast to Caernarfon.[[cite:ca-lewis,ca-cadw-lb3814]]",
        "The statue of the king was fixed over the great gate in 1320. Then, about 1330, the building simply stopped, with the Queen’s Gate, the great hall and much of the inside never done. Cadw reckons the whole work of castle, walls and quay took 47 years and cost £25,000.[[cite:ca-lewis,ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "## Glyndŵr at the gates",
        "A century after the conquest the Welsh came again. On 2 November 1401 Owain Glyndŵr raised his banner, a golden dragon on a white field, before Caernarfon. In 1402 his men assaulted the town, and in the winter of 1403–1404 they came back with French and Breton allies and siege engines.[[cite:b3h-usk-1401,ca-lewis,ca-wylie-1403]]",
        "The castle never fell to Owain, but the garrison was down to 28 men by the new year of 1404, and the whole country round it was his.[[cite:ca-wylie-1403,ca-bradley]] The sieges have a page of their own.",
        "## Later centuries",
        "In the Wars of the Roses the Lancastrians of north Wales, with Jasper Tudur, made a last stand on Twthill, just outside the town walls, on 16 October 1461.[[cite:b3h-evans-twthill]] As the Tudor peace came, the castle was garrisoned less and less.[[cite:ca-cadw-lb3814]]",
        "In the Civil War it was held for King Charles I. Parliament’s Captain Swanley took it in 1644 with 400 prisoners, the Royalists won it back under Lord Byron, and in 1646 it surrendered on honourable terms to Major-General Mytton. Two years later Sir John Owen besieged Mytton there, until he was beaten near Aber.[[cite:ca-lewis,ca-cadw-lb3814]]",
        "After the wars the castle was left to the weather, but its walls stood. In the eighteenth century it became one of the most celebrated ruins in Wales, and Romantic travellers came in ever greater numbers.[[cite:ca-cadw-lb3814,g16-coflein-caernarfon]] In 1848 the Rev. C. H. Hartshorne read out the first account of its building dates from the old records, at a meeting held in the town.[[cite:ca-lewis]]",
        "In the late nineteenth century Sir Llewelyn Turner, the deputy constable, began to restore it, with the architect Salvin advising. In 1908 the castle passed from the Crown to the Office of Works, and by 1911 floors had been put back in most of the towers and the wall-walks made whole again.[[cite:ca-cadw-lb3814,ca-clark]]",
        "## The investitures",
        "That work was done in time for a new kind of ceremony. In 1911 Prince Edward, later Edward VIII, was invested as Prince of Wales in the castle, thanks to David Lloyd George, the town’s own member of Parliament. In 1969 Prince Charles was invested here before a world-wide television audience.[[cite:g05-cadw-caernarfon-more,ca-bbc-evans]] Both days, and what Wales thought of them, are told on their own page.",
        "## The town of the Cofis",
        "Edward’s town walls still run almost complete for nearly half a mile, with eight towers and two gateways. The East Gate was the way in from the land, and the West Gate, Porth yr Aur, faced the sea.[[cite:g23-cadw-caernarfon-walls,ca-lewis]]",
        "Inside them is a living Welsh town. In 2021 the Caernarfon area had the highest share of Welsh speakers in Gwynedd, 81.5 per cent, and its people, the Cofis, have their own town speech, Cofi Welsh, a rare thing in the language.[[cite:g23-gwynedd-census2021,g19-mw-cofi]]",
        "On Y Maes, the square before the castle, David Lloyd George stands in bronze by W. Goscombe John, put up in 1921. He was the member for Caernarfon Boroughs from 1890 to 1945.[[cite:g72-cadw-lgstatue]]",
        "Slate from the Nantlle valley came down to the quays on the Seiont, and today the Welsh Highland Railway runs from a station in the town into the heart of Eryri.[[cite:g23-lewis-caernarfon,g25-festrail-whr]] The National Eisteddfod has come to Caernarfon eight times since 1880.[[cite:g24-eisteddfod-places]]",
        "## Visiting",
        "The castle is in the care of Cadw. Two of its towers hold the museum of the Royal Welch Fusiliers, the oldest infantry regiment of Wales. Since 1986 it has been part of the World Heritage Site of the Castles and Town Walls of King Edward in Gwynedd, which UNESCO counts among the finest military buildings of their age in Europe.[[cite:g05-cadw-caernarfon-more,ca-cadw-lb3814,mc-castles-unesco]] In 2026 the site marked forty years on the World Heritage list, one of the first seven in Britain.[[cite:dz-whs40]] For the Cymry, these walls stand too as a witness to Gwynedd’s long fight: it took the mightiest castles of their age to hold the land of the princes.",
        "Walk up to the hill of Segontium first, then down to the castle and along the walls to Porth yr Aur. In one short walk you cross nearly two thousand years: Macsen’s fort, the princes’ court, Edward’s towers and a town where Welsh is still the language of the street.",
        "## More on Caernarfon",
        "-> battle-caernarfon-taken.html | Caernarfon taken, 1294",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, Prince of Wales in 1294",
        "-> battle-owains-banner-at-caernarfon.html | Owain’s banner at Caernarfon, 1401–1404",
        "-> event-investiture-at-caernarfon.html | The investitures of 1911 and 1969",
        "-> place-segontium.html | Segontium, the Roman fort",
    ],
    cy=[
        "Saif Castell Caernarfon lle mae afon Seiont yn cwrdd â’r Fenai, gyda mynyddoedd Eryri y tu ôl iddo a Môn dros y dŵr. Gwnaed ei dyrau bandiog i ddwyn i gof furiau Caergystennin a stori Gymreig Macsen Wledig, ac mae bellach yn rhan o Safle Treftadaeth y Byd. Ond mae’r cerrig yn adrodd stori hwy na’r castell ei hun: caer Rufeinig, llysoedd tywysogion Cymru, cynllun mawr Edward I, a’r Cymry a ddaeth yn ôl dro ar ôl tro i’w gipio.[[cite:lp-caernarfon-coflein,g75-cadw-caernarfon,mc-castles-unesco]]",
        "|| Caer Rufeinig | Segontium, a sefydlwyd 77 OC[[cite:sl-cadw-segontium]]",
        "|| Llys y tywysogion | O 1115 hyd 1283[[cite:ca-cadw-lb3814]]",
        "|| Castell Edward | Dechreuwyd 1283, heb ei orffen pan beidiodd y gwaith tua 1330[[cite:ca-cadw-lb3814]]",
        "|| Cipiwyd gan y Cymry | 1294, dan Madog ap Llywelyn[[cite:b3g-morris-1294,pg-madog-dwb]]",
        "|| Gwarchae Owain Glyndŵr | 1401, 1402 a 1403–1404[[cite:ca-wylie-1401,ca-lewis,ca-wylie-1403]]",
        "|| Safle Treftadaeth y Byd | Ers 1986[[cite:mc-castles-unesco]]",
        "## Y gaer ger Seiont",
        "Mae’r stori’n dechrau ymhell cyn y castell, ar y bryn uwchben y dref. Yno, yn 77 OC, cododd y Rhufeiniaid gaer Segontium, dan Agricola mae’n debyg, a’i dal am y rhan fwyaf o’r cyfnod Rhufeinig. Cafodd ei henw o’r afon, ac mae’r hen enw, o sego-, ‘egnïol’, yn cuddio o hyd yn y gair Seiont.[[cite:sl-cadw-segontium,g37-museum-segontium]]",
        "Bu garsiwn yn Segontium hyd tua 394 OC, yn hwy nag yn unrhyw gaer Rufeinig arall yng Nghymru. Safai ym mhen draw’r ffordd drwy ogledd Cymru, ar ryw chwe erw lle saif eglwys Llanbeblig heddiw, ac yn ei blynyddoedd olaf ei phrif waith oedd gwarchod yr arfordir rhag ysbeilwyr o Iwerddon. Tua 200 OC trwsiodd milwyr y Fintai Gyntaf o Sunici y sianel a ddôi â dŵr iddi.[[cite:g37-museum-segontium,g43-lloyd-segontium]]",
        "O amgylch y gaer tyfodd tref fach o fasnachwyr a theuluoedd milwyr, gyda baddondy, tŷ llety a theml i Mithras. Gellir gweld ei sylfeini o hyd. Ond aeth llawer o’i cherrig i adeilad diweddarach: cymerodd seiri’r Oesoedd Canol hwy i godi castell Edward I wrth yr afon.[[cite:g43-cadw-segontium,g37-cadw-segontium-more]]",
        "## Macsen ac Elen",
        "I’r Cymry nid adfail Rhufeinig yn unig fu hwn erioed. Caer Saint yn Arfon oedd eu henw arno, neu’n syml Y Gaer yn Arfon, a’r Arfon yw’r tir gyferbyn â Môn, ac oddi yno y daw’r enw Caernarfon.[[cite:g23-lloyd-arfon,g75-lewis-caernarfon]]",
        "Yma, yn hen stori Breuddwyd Macsen Wledig, y cafodd negeswyr yr ymerawdwr hyd i Elen ferch Eudaf, y forwyn a welsai yn ei freuddwyd. Gofynnodd hi am dair caer yn waddol, yn Arfon, Caerllion a Chaerfyrddin, a gwnaeth ffyrdd mawr rhyngddynt, Ffyrdd Elen Luyddog.[[cite:g62-wcd-elen,lp-caernarfon-coflein]]",
        "Macsen yw Magnus Maximus, y cadfridog a godwyd yn ymerawdwr ym Mhrydain yn 383 OC, ac a arweiniodd ieuenctid Prydain i Gâl. Gwelai J. E. Lloyd yn yr hen stori’r ôl dwfn a adawodd ar bobl yr ynys hon.[[cite:g37-lloyd-maximus]] Yn ôl traddodiad Cymreig ganed iddo ef ac Elen fab, Peblig, sylfaenydd eglwys Llanbeblig ymysg adfeilion Segontium.[[cite:g44-bg-peblig,g62-wcd-elen]]",
        "Roedd y cof yn gryf o hyd yn y drydedd ganrif ar ddeg. Yn 1283, y flwyddyn y daeth Edward I, cafwyd hyd i gorff ‘Maximus, tywysog, tad yr ymerawdwr urddasol Cystennin’ yng Nghaernarfon, ac ar orchymyn y brenin fe’i gosodwyd mewn anrhydedd yn yr eglwys.[[cite:cn-flores-1283]]",
        "## Castell y tywysogion",
        "Nid Cymreig oedd y castell cyntaf yma. Wedi i’r Normaniaid gipio Lloegr, gwthiodd eu hiarll Hugh o Gaer i mewn i Wynedd, a dywed Buchedd Gruffudd ap Cynan iddo godi cestyll yn Arfon, ‘un yng Nghaernarfon a’r llall ym Mangor’. Mwnt a beili ydoedd, twmpath pridd â thŵr pren.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "Ni ddaliodd y Normaniaid ef yn hir. Yn y blynyddoedd wedi 1094 fe’u heriwyd, ymosodwyd arnynt ac yn y diwedd fe’u gyrrwyd yn llwyr o Wynedd, ac erbyn 1115 roedd y Cymry wedi adennill y deyrnas gyfan. Daeth castell Caernarfon yn un o gartrefi tywysogion Cymru.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "Pan deithiodd Gerallt Gymro drwy Wynedd yn y Grawys 1188 aeth drwy Gaernarfon, ‘castell Arfon’.[[cite:g23-gerald-gwynedd]] Roedd Llywelyn Fawr yn ei adnabod yn dda: dyddiwyd un o’i siarteri i briordy Penmon o Gaernarfon yn 1221, ac yn ei ddydd ef roedd yn un o lysoedd brenhinol Gwynedd, gyda Rhosyr, Cemais a Llan-faes.[[cite:ca-lewis,ca-lloyd2]]",
        "Cadwodd ei ŵyr Llywelyn ap Gruffudd lys yma hefyd. Rhoddodd gapel brenhinol Llanbeblig, a berthynai i’w lys yng Nghaernarfon, i fynaich Aberconwy. Ar 12 Ebrill 1272, yng Nghaernarfon, seliodd ei frawd Rhodri weithred yn ildio pob hawl i gyfran o Wynedd.[[cite:ca-lloyd2,ca-cadw-lb3814]]",
        "## Cynllun mawr Edward",
        "Syrthiodd Llywelyn ap Gruffudd yn 1282, a daeth concwest Gwynedd yn fuan wedyn. Dewisodd Edward I Gaernarfon ar gyfer y mwyaf mawreddog o’i holl waith yng Nghymru. Dechreuwyd yn 1283 ar gastell, tref gaerog a chei gyda’i gilydd, dan ei brif saer maen James o St George, a oedd wedi codi castell-balas i Philip o Safwy.[[cite:ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "Y gwaith cyntaf oedd cloddio’r ffos fawr a chasglu dynion a cherrig. Daeth calchfaen dros y dŵr o Fôn, carreg grut o gyffiniau’r Faenol, a dygwyd seiri coed, cloddwyr a seiri maen o siroedd Lloegr. Mewn un flwyddyn costiodd Caernarfon ar ei ben ei hun dros £3,000.[[cite:ca-clark,ca-lewis]]",
        "Daeth Edward a’r Frenhines Eleanor gyntaf yn haf 1283 a lletya mewn ystafelloedd pren ar safle’r gwaith. Pan ddaethant yn ôl y gwanwyn canlynol roedd y frenhines bron â’i hamser, ac ar 25 Ebrill 1284 ganwyd iddi fab, Edward o Gaernarfon, Edward II yn ddiweddarach.[[cite:g05-cadw-caernarfon-more,ca-lewis]]",
        "Gwnaed Caernarfon yn ganolfan llywodraeth newydd y gogledd. Rhoddodd Statud Cymru 1284 Fôn, Caernarfon a Meirionnydd dan Ustus Eryri, gyda’i siawnsri a’i drysorlys yng Nghaernarfon. Yr un flwyddyn gwnaed y dref newydd yn fwrdeistref rydd.[[cite:g19-bowen-statute,ca-lewis]]",
        "Cadwai’r cwnstabl cyntaf, John de Havering, y castell gyda garsiwn o ddeugain, pymtheg ohonynt yn wŷr bwa croes, a chaplan, meddyg a gof.[[cite:ca-lewis]]",
        "Gwnaed y plentyn a anwyd yma yn 1284 yn Dywysog Cymru yn 1301, ac mae Cadw yn adrodd sut y’i cyflwynwyd i uchelwyr Cymru fel tywysog ‘a anwyd yng Nghymru ac na fedrai air o Saesneg’. Ef oedd Tywysog Cymru Seisnig cyntaf, ac arno ef bellach yr oedd holl arian tiroedd y Goron yng Nghymru: yng ngeiriau Cadw, pilsen chwerw i genedl newydd ei choncro.[[cite:g05-cadw-caernarfon-more,ca-lewis]]",
        "## Tyrau Caergystennin",
        "Codwyd y castell i edrych yn wahanol i bob un arall. Mae i’w dyrau sawl ochr, ac mae bandiau tywyll o garreg yn rhedeg drwy’r calchfaen golau, fel ar furiau Caergystennin, dinas yr ymerawdwr Cystennin. Neges oedd hynny i bawb a wyddai stori Macsen: dyma sedd ymerodrol.[[cite:ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "O’r awyr mae ei siâp braidd fel awrwydr, tua chan llath o hyd ac yn gul yn y canol, gan ddilyn y grib o graig y saif arni. Ar un adeg rhannai mur croes ef yn ward uchaf a ward isaf.[[cite:ca-clark,ca-cadw-lb3814]]",
        "Tŵr yr Eryr, yn y pen gorllewinol, yw’r mwyaf. Fe’i bwriadwyd ar gyfer rhaglaw’r brenin, mae ei furiau’n 18 troedfedd o drwch, ac fe’i coronir gan dri thyred tal. Mae pennau ac eryrod cerfiedig yn sefyll o hyd, wedi treulio, ar ei fylchfuriau, ac y tu mewn mae dau gapel bach wythochrog.[[cite:g05-cadw-caernarfon-more,ca-cadw-lb3814,lp-caernarfon-coflein]]",
        "Ar hyd yr wyneb deheuol gwnaeth yr adeiladwyr rywbeth newydd. Mae dwy oriel yn rhedeg drwy drwch y mur dan y rhodfa, fel bod tair rhes o saethdyllau’n edrych dros yr afon, pob un yn ddigon llydan i’r bwa hir neu’r bwa croes.[[cite:ca-clark]]",
        "Roedd dau borth mawr. Mae Porth y Brenin yn wynebu’r dref, gyda delw Edward II uwchben ei fwa. Mae Porth y Frenhines, yn y pen dwyreiniol, yn agor tua 25 troedfedd uwchlaw’r ddaear heddiw ac ni orffennwyd ef erioed. Cynlluniwyd porth dŵr dan Dŵr yr Eryr i gychod ddod â chyflenwadau i mewn, ond gadawyd hwnnw hefyd heb ei wneud.[[cite:ca-clark,ca-cadw-lb3814]]",
        "Y tu mewn, mae ffynnon Tŵr y Ffynnon yno o hyd, bum troedfedd ar draws, a gellir dilyn amlinell y neuadd fawr, 100 troedfedd wrth 60, yn erbyn y mur deheuol. Mae pennau siâp ysgwydd y drysau mor nodweddiadol o’r lle nes bod adeiladwyr yn eu galw’n ‘lintelau Caernarfon’.[[cite:ca-clark,ca-cadw-lb3814]]",
        "## Cipio 1294",
        "Erbyn 1292 roedd yr ochr at yr afon wedi’i gorffen mae’n debyg, ond ar yr ochr at y dref nid oedd ond ffos a mur y dref. Yna, adeg Gŵyl Fihangel 1294, cododd Cymru. Cipiodd y Cymry’r dref, lladd y siryf, Roger de Puleston, a dryllio’r castell hanner-adeiledig, rhag iddo gael ei ddal yn eu herbyn.[[cite:ca-cadw-lb3814,b3g-morris-1294,ca-lewis]]",
        "Yr arweinydd yn y gogledd oedd Madog ap Llywelyn, o hen dŷ brenhinol Gwynedd, a gymerodd y teitl Tywysog Cymru a chadw Edward ei hun ar yr amddiffynnol drwy’r gaeaf hwnnw. Mae’r stori lawn ar ei thudalen ei hun, isod.[[cite:pg-madog-dwb]]",
        "## Wedi’i orffen a heb ei orffen",
        "Daeth Edward i Gaernarfon ei hun ym mis Gorffennaf 1295 i ailgychwyn y gwaith. Ailgodwyd muriau’r dref yn gyntaf, a chododd ochr ogleddol y castell, at y dref, yn y blynyddoedd 1295 i 1301.[[cite:b3g-morris-1294,ca-cadw-lb3814]]",
        "Arafodd y gwaith dan Edward II. Toiwyd Tŵr yr Eryr ym mis Tachwedd 1316 a chodwyd ei eryr carreg y mis Mawrth wedyn. Yn 1316 tynnwyd neuadd bren Llywelyn yng Nghonwy, neuadd y tywysogion eu hunain, i lawr a’i chludo ar long o amgylch yr arfordir i Gaernarfon.[[cite:ca-lewis,ca-cadw-lb3814]]",
        "Gosodwyd delw’r brenin uwchben y porth mawr yn 1320. Yna, tua 1330, peidiodd yr adeiladu, heb wneud Porth y Frenhines, y neuadd fawr na llawer o’r tu mewn. Yn ôl Cadw cymerodd holl waith y castell, y muriau a’r cei 47 o flynyddoedd a chostio £25,000.[[cite:ca-lewis,ca-cadw-lb3814,g75-cadw-caernarfon]]",
        "## Glyndŵr wrth y pyrth",
        "Ganrif wedi’r goncwest daeth y Cymry eto. Ar 2 Tachwedd 1401 cododd Owain Glyndŵr ei faner, draig aur ar gefndir gwyn, o flaen Caernarfon. Yn 1402 ymosododd ei wŷr ar y dref, ac yng ngaeaf 1403–1404 daethant yn ôl gyda chynghreiriaid o Ffrainc a Llydaw a pheiriannau gwarchae.[[cite:b3h-usk-1401,ca-lewis,ca-wylie-1403]]",
        "Ni syrthiodd y castell i Owain, ond erbyn dechrau 1404 nid oedd ond 28 o ddynion yn y garsiwn, ac roedd yr holl wlad o’i gwmpas yn eiddo iddo.[[cite:ca-wylie-1403,ca-bradley]] Mae gan y gwarchaeau dudalen eu hunain.",
        "## Y canrifoedd wedyn",
        "Yn Rhyfeloedd y Rhosynnau safodd Lancastriaid gogledd Cymru, gyda Siasbar Tudur, am y tro olaf ar Dwthill, ychydig y tu allan i furiau’r dref, ar 16 Hydref 1461.[[cite:b3h-evans-twthill]] Wrth i heddwch y Tuduriaid ddod, llai a llai o filwyr a gadwyd yn y castell.[[cite:ca-cadw-lb3814]]",
        "Yn y Rhyfel Cartref fe’i daliwyd dros y Brenin Siarl I. Cipiodd Capten Swanley, dros y Senedd, ef yn 1644 gyda 400 o garcharorion, adenillodd y Brenhinwyr ef dan yr Arglwydd Byron, ac yn 1646 ildiodd ar delerau anrhydeddus i’r Uwchfrigadydd Mytton. Ddwy flynedd yn ddiweddarach bu Syr John Owen yn gwarchae ar Mytton yno, nes ei drechu ger Aber.[[cite:ca-lewis,ca-cadw-lb3814]]",
        "Wedi’r rhyfeloedd gadawyd y castell i’r tywydd, ond safodd ei furiau. Yn y ddeunawfed ganrif daeth yn un o adfeilion enwocaf Cymru, a daeth teithwyr Rhamantaidd yn fwy niferus o hyd.[[cite:ca-cadw-lb3814,g16-coflein-caernarfon]] Yn 1848 darllenodd y Parch. C. H. Hartshorne yr hanes cyntaf o ddyddiadau’r adeiladu o’r hen gofnodion, mewn cyfarfod yn y dref.[[cite:ca-lewis]]",
        "Ar ddiwedd y bedwaredd ganrif ar bymtheg dechreuodd Syr Llewelyn Turner, y dirprwy gwnstabl, ei adfer, gyda’r pensaer Salvin yn cynghori. Yn 1908 aeth y castell o ddwylo’r Goron i’r Swyddfa Weithfeydd, ac erbyn 1911 roedd lloriau wedi’u rhoi’n ôl yn y rhan fwyaf o’r tyrau a rhodfeydd y muriau’n gyfan eto.[[cite:ca-cadw-lb3814,ca-clark]]",
        "## Yr arwisgiadau",
        "Gwnaed y gwaith hwnnw mewn pryd ar gyfer seremoni o fath newydd. Yn 1911 arwisgwyd y Tywysog Edward, Edward VIII yn ddiweddarach, yn Dywysog Cymru yn y castell, diolch i David Lloyd George, aelod seneddol y dref ei hun. Yn 1969 arwisgwyd y Tywysog Charles yma o flaen cynulleidfa deledu drwy’r byd.[[cite:g05-cadw-caernarfon-more,ca-bbc-evans]] Mae’r ddau ddiwrnod, a barn Cymru amdanynt, ar eu tudalen eu hunain.",
        "## Tref y Cofis",
        "Mae muriau tref Edward yn rhedeg bron yn gyfan o hyd am bron i hanner milltir, gydag wyth tŵr a dau borth. Porth y Dwyrain oedd y ffordd i mewn o’r tir, ac roedd Porth y Gorllewin, Porth yr Aur, yn wynebu’r môr.[[cite:g23-cadw-caernarfon-walls,ca-lewis]]",
        "Y tu mewn iddynt mae tref Gymraeg fyw. Yn 2021 ardal Caernarfon oedd â’r gyfran uchaf o siaradwyr Cymraeg yng Ngwynedd, 81.5 y cant, ac mae gan ei phobl, y Cofis, eu hiaith dref eu hunain, Cymraeg y Cofi, peth prin yn yr iaith.[[cite:g23-gwynedd-census2021,g19-mw-cofi]]",
        "Ar y Maes, y sgwâr o flaen y castell, saif David Lloyd George mewn efydd gan W. Goscombe John, a godwyd yn 1921. Ef oedd yr aelod dros Fwrdeistrefi Caernarfon o 1890 hyd 1945.[[cite:g72-cadw-lgstatue]]",
        "Daeth llechi o Ddyffryn Nantlle i lawr i’r ceiau ar Seiont, a heddiw mae Rheilffordd Eryri’n rhedeg o orsaf yn y dref i galon y mynyddoedd.[[cite:g23-lewis-caernarfon,g25-festrail-whr]] Daeth yr Eisteddfod Genedlaethol i Gaernarfon wyth gwaith ers 1880.[[cite:g24-eisteddfod-places]]",
        "## Ymweld",
        "Mae’r castell yng ngofal Cadw. Mewn dau o’i dyrau mae amgueddfa’r Ffiwsilwyr Brenhinol Cymreig, catrawd troedfilwyr hynaf Cymru. Ers 1986 mae’n rhan o Safle Treftadaeth y Byd Cestyll a Muriau Trefi’r Brenin Edward yng Ngwynedd, a gyfrifir gan UNESCO ymhlith adeiladau milwrol gorau eu hoes yn Ewrop.[[cite:g05-cadw-caernarfon-more,ca-cadw-lb3814,mc-castles-unesco]] Yn 2026 nododd y safle ddeugain mlynedd ar restr Treftadaeth y Byd, un o’r saith cyntaf ym Mhrydain.[[cite:dz-whs40]] I’r Cymry, saif y muriau hyn hefyd yn dyst i frwydr hir Gwynedd: bu rhaid cael cestyll cryfaf eu hoes i ddal gwlad y tywysogion.",
        "Cerddwch i fyny i fryn Segontium yn gyntaf, yna i lawr at y castell ac ar hyd y muriau at Borth yr Aur. Mewn un daith fer rydych yn croesi bron i ddwy fil o flynyddoedd: caer Macsen, llys y tywysogion, tyrau Edward a thref lle mai’r Gymraeg yw iaith y stryd o hyd.",
        "## Rhagor am Gaernarfon",
        "-> battle-caernarfon-taken.html | Cipio Caernarfon, 1294",
        "-> person-madog-ap-llywelyn.html | Madog ap Llywelyn, Tywysog Cymru yn 1294",
        "-> battle-owains-banner-at-caernarfon.html | Baner Owain yng Nghaernarfon, 1401–1404",
        "-> event-investiture-at-caernarfon.html | Arwisgiadau 1911 a 1969",
        "-> place-segontium.html | Segontium, y gaer Rufeinig",
    ],
)
