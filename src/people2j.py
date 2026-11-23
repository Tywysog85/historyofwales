# More famous Welsh people, part J (23 November 2026): four people from the Dictionary of Welsh Biography research in
# _research/day1/, each with a five-minute write-up (Cadwgan in src/person_long_kings_b.py, the other three in
# src/person_long_glyndwr_c.py). Same format and house voice as people2a.py (EDITORIAL.md: proud, nothing negative
# about Welsh figures; kings are kings). No Wikipedia slug. The three later people carry the old id "medieval" (data.py
# sorts people2 before the twelve ages exist); ages12.person_era() moves them into Glyndŵr's Wales by date. Rhys's
# date is written "died 1292" so that it counts as 1292, not 1252 as "d. 1292" would.
from people2a import P

PEOPLE = [
 P("cadwgan-ap-bleddyn", "kings", "died 1111", "Cadwgan ap Bleddyn", "Cadwgan ap Bleddyn", "King of Powys", "Brenin Powys", "", "rulers",
   "The son of Bleddyn ap Cynfyn who ruled Powys and Ceredigion, beat the Normans at Coed Yspwys in 1094 and stood with Gruffudd ap Cynan in the defence of Môn.",
   "Mab Bleddyn ap Cynfyn a reolodd Bowys a Cheredigion, a orchfygodd y Normaniaid yng Nghoed Yspwys yn 1094 ac a safodd gyda Gruffudd ap Cynan i amddiffyn Môn.",
   ["Cadwgan ap Bleddyn was king of Powys in the years when the Normans tried to take all Wales. In 1094 he routed a Norman army at Coed Yspwys, and in 1098 he defended Môn with Gruffudd ap Cynan before both crossed to Ireland and came home again.",
    "From 1099 he ruled Ceredigion as well as Powys. He lost and won back his lands more than once, and in 1111 he was killed at Welshpool, where he meant to build a castle. The Anglo-Saxon Chronicle called him the worthiest of the Welsh leaders."],
   ["Cadwgan ap Bleddyn oedd brenin Powys yn y blynyddoedd pan geisiodd y Normaniaid gipio Cymru gyfan. Yn 1094 gyrrodd fyddin Normanaidd ar ffo yng Nghoed Yspwys, ac yn 1098 amddiffynnodd Fôn gyda Gruffudd ap Cynan cyn i’r ddau groesi i Iwerddon a dod adref eto.",
    "O 1099 rheolai Geredigion yn ogystal â Phowys. Collodd ac enillodd ei diroedd yn ôl fwy nag unwaith, ac yn 1111 fe’i lladdwyd yn y Trallwng, lle bwriadai godi castell. Galwodd y Cronicl Eingl-Sacsonaidd ef y mwyaf teilwng o arweinwyr Cymru."]),
 P("rhys-ap-maredudd", "medieval", "died 1292", "Rhys ap Maredudd", "Rhys ap Maredudd", "Lord of Dryslwyn", "Arglwydd Dryslwyn", "", "rulers",
   "The lord of Dryslwyn, grandson of Rhys Gryg, who rose in 1287, took back Dinefwr and kept an army of eleven thousand busy in the Tywi valley.",
   "Arglwydd Dryslwyn, ŵyr i Rys Gryg, a gododd yn 1287, cipio Dinefwr yn ôl a chadw byddin o un mil ar ddeg yn brysur yn nyffryn Tywi.",
   ["Rhys ap Maredudd held Dryslwyn, the largest castle in Wales built by a Welsh lord, and was recognised as lord of Ystrad Tywi after 1283. Pressed by the king’s officers, he rose on 8 June 1287 and took Dinefwr, Carreg Cennen and Llandovery.",
    "Dryslwyn fell after a hard siege and Emlyn in January 1288, but Rhys stayed free in the hills until 1291. He was put to death at York in 1292. Bleddyn Fardd praised him as the eagle of Carmarthen and the brave dragon of Deheubarth."],
   ["Daliai Rhys ap Maredudd Ddryslwyn, y castell mwyaf yng Nghymru a godwyd gan arglwydd Cymreig, ac fe’i cydnabuwyd yn arglwydd Ystrad Tywi wedi 1283. Dan bwysau swyddogion y brenin, cododd ar 8 Mehefin 1287 a chipio Dinefwr, Carreg Cennen a Llanymddyfri.",
    "Syrthiodd Dryslwyn wedi gwarchae caled ac Emlyn yn Ionawr 1288, ond bu Rhys yn rhydd yn y bryniau hyd 1291. Fe’i dienyddiwyd yn Efrog yn 1292. Canodd Bleddyn Fardd ei glod fel eryr Caerfyrddin a dewrddraig Deheubarth."]),
 P("gruffudd-llwyd", "medieval", "died 1335", "Sir Gruffudd Llwyd", "Syr Gruffudd Llwyd", "Knight and sheriff of Gwynedd", "Marchog a siryf yng Ngwynedd", "", "heroes",
   "The great-grandson of Ednyfed Fychan who was the first Welshman to serve widely as sheriff in North Wales, and who took Chirk, Holt and Welshpool in 1322.",
   "Gorwyr Ednyfed Fychan a fu’r Cymro cyntaf i wasanaethu’n helaeth yn siryf yng Ngogledd Cymru, ac a gipiodd y Waun, yr Holt a’r Trallwng yn 1322.",
   ["Sir Gruffudd Llwyd of Tregarnedd in Môn, of the line of Ednyfed Fychan, was a knight of Edward of Caernarfon and for seventeen years raised Welsh soldiers for the wars in Flanders and Scotland. He was sheriff of Caernarfonshire, Anglesey and Merioneth.",
    "In January 1322, on the king’s orders, he took the castles of Holt, Welshpool and Chirk, and the Mortimers gave in. Welsh tradition remembered him as the hero of a rising that year. He died in 1335."],
   ["Roedd Syr Gruffudd Llwyd o Dregarnedd ym Môn, o linach Ednyfed Fychan, yn farchog i Edward o Gaernarfon, ac am ddwy flynedd ar bymtheg cododd filwyr Cymreig i’r rhyfeloedd yn Fflandrys a’r Alban. Bu’n siryf Sir Gaernarfon, Môn a Meirionnydd.",
    "Ym mis Ionawr 1322, ar orchymyn y brenin, cipiodd gestyll yr Holt, y Trallwng a’r Waun, ac ildiodd y Mortimeriaid. Cofiodd traddodiad Cymru ef fel arwr gwrthryfel y flwyddyn honno. Bu farw yn 1335."]),
 P("gruffudd-young", "medieval", "c. 1370–c. 1435", "Gruffudd Young", "Gruffudd Young", "Owain Glyndŵr’s chancellor", "Canghellor Owain Glyndŵr", "", "faith",
   "The churchman who became Owain Glyndŵr’s chancellor, made the treaty with France in 1404 and is thought to have shaped the Welsh church plan of the Pennal Letter.",
   "Y gŵr eglwysig a ddaeth yn ganghellor i Owain Glyndŵr, a wnaeth y cytundeb â Ffrainc yn 1404, ac y credir iddo lunio cynllun eglwys Cymru yn Llythyr Pennal.",
   ["Gruffudd Young held church livings across the dioceses of Bangor and St Davids and was archdeacon of Merioneth before he joined Owain Glyndŵr and became his chancellor. In July 1404 he and John Hanmer made a treaty of alliance with Charles VI of France in Paris.",
    "He is thought to have shaped the Pennal policy of 1406, with an archbishop of Wales at St Davids and two Welsh universities. He became bishop of Bangor and then of St Davids in 1407, and later was bishop of Ross and of Hippo."],
   ["Daliodd Gruffudd Young fywiolaethau ar draws esgobaethau Bangor a Thyddewi a bu’n archddiacon Meirionnydd cyn ymuno ag Owain Glyndŵr a dod yn ganghellor iddo. Ym mis Gorffennaf 1404 gwnaeth ef a John Hanmer gytundeb cynghrair â Siarl VI o Ffrainc ym Mharis.",
    "Credir iddo lunio polisi Pennal yn 1406, gydag archesgob Cymru yn Nhyddewi a dwy brifysgol Gymreig. Daeth yn esgob Bangor ac yna Tyddewi yn 1407, ac wedyn bu’n esgob Ross a Hippo."]),
]
