# Historic places of real importance: the royal seats, the castles of the princes, the abbeys and saints' places,
# Roman forts, hillforts, and the places of later Wales (November 2026). Ifan asked for Dinefwr "and other places of
# importance", the places cared for by Cadw and the National Trust, and for people to be able to visit them.
#
#   NEW     new places (same shape as src/places2.py); data.py adds them to PLACES at the end
#   LONG    the longer text for a place page (new places, and fuller text for existing ones); long.py merges it
#           into PLACE_LONG. "## " starts a sub-heading. Sources go beside the claims with [[cite:key]] (src/cites.py);
#           the keys used here are in CITES at the bottom and are added to cites.S.
#   PEOPLE  person slugs linked with each place. A slug with no page yet is skipped, so it lights up by itself
#           when another thread adds that person. Person pages list these places back.
#   LINKS   other pages on the site about the place (legends, long reads, 3D)
# Visiting details (who looks after it, the official link, postcode, entry) are in src/visit.py.
# Each new page's picture is one line in PAGE in src/pictures.py.


def P(id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy):
    return dict(id=id, en=en, cy=cy, era=era, lat=lat, lon=lon, year=year, ill=ill, src=wiki, dEn=dEn, dCy=dCy)


NEW = [
 # ---------- the courts and castles of the princes ----------
 P("garthcelyn", "Garth Celyn, Abergwyngregyn", "Garth Celyn, Abergwyngregyn", "medieval", 53.238, -4.019, "1200s", "crown", "Aber,_Gwynedd",
   "The court of the princes of Gwynedd at Aber, looking out over the Menai Strait. Siwan died here, and here Llywelyn ap Gruffudd’s daughter Gwenllian was born in 1282.",
   "Llys tywysogion Gwynedd yn Aber, yn edrych dros y Fenai. Yma y bu farw Siwan, ac yma y ganed Gwenllian, merch Llywelyn ap Gruffudd, yn 1282."),
 P("dolwyddelan", "Dolwyddelan Castle", "Castell Dolwyddelan", "medieval", 53.053, -3.908, "c. 1210", "castle", "Dolwyddelan_Castle",
   "Llywelyn the Great’s tower on a rock above the Lledr valley, guarding the mountain road through the heart of Gwynedd.",
   "Tŵr Llywelyn Fawr ar graig uwchben dyffryn Lledr, yn gwarchod y ffordd fynydd drwy galon Gwynedd."),
 P("dinasemrys", "Dinas Emrys", "Dinas Emrys", "saints", 53.022, -4.090, "5th century", "mtn", "Dinas_Emrys",
   "The hill near Beddgelert where, in the old story, Gwrtheyrn’s tower kept falling, and the boy Emrys showed the red and white dragons fighting beneath it.",
   "Y bryn ger Beddgelert lle, yn yr hen stori, roedd tŵr Gwrtheyrn yn dal i syrthio, a lle dangosodd y bachgen Emrys y ddraig goch a’r ddraig wen yn ymladd oddi tano."),
 P("llysrhosyr", "Llys Rhosyr", "Llys Rhosyr", "medieval", 53.162, -4.366, "1200s", "crown", "Llys_Rhosyr",
   "The only court of the Welsh princes whose walls you can walk among today, at Newborough on Ynys Môn. A great storm buried it in sand in 1332.",
   "Yr unig lys o eiddo tywysogion Cymru y gallwch gerdded ymysg ei furiau heddiw, yn Niwbwrch ar Ynys Môn. Claddwyd ef dan dywod gan storm fawr yn 1332."),
 P("cricieth", "Criccieth Castle", "Castell Cricieth", "medieval", 52.916, -4.232, "c. 1230", "castle", "Criccieth_Castle",
   "A castle of the princes of Gwynedd on a headland above Tremadog Bay. Llywelyn the Great built its great gatehouse and his grandson Llywelyn ap Gruffudd made it larger.",
   "Castell tywysogion Gwynedd ar bentir uwchben Bae Tremadog. Llywelyn Fawr a gododd ei borthdy mawr, a gwnaeth ei ŵyr Llywelyn ap Gruffudd ef yn fwy."),
 P("dolforwyn", "Dolforwyn Castle", "Castell Dolforwyn", "medieval", 52.546, -3.252, "1273", "castle", "Dolforwyn_Castle",
   "Llywelyn ap Gruffudd’s castle above the Severn, begun in 1273. When the king told him to stop the work, Llywelyn answered that he needed no one’s leave to build on his own land.",
   "Castell Llywelyn ap Gruffudd uwchben afon Hafren, y dechreuwyd ei godi yn 1273. Pan orchmynnodd y brenin iddo roi’r gorau i’r gwaith, atebodd Llywelyn nad oedd angen caniatâd neb arno i adeiladu ar ei dir ei hun."),
 P("dryslwyn", "Dryslwyn Castle", "Castell Dryslwyn", "medieval", 51.862, -4.102, "1200s", "castle", "Dryslwyn_Castle",
   "A castle of the princes of Deheubarth on a lone hill in the Tywi valley. In 1287 Rhys ap Maredudd held it against an army of eleven thousand.",
   "Castell tywysogion Deheubarth ar fryn unig yn nyffryn Tywi. Yn 1287 daliodd Rhys ap Maredudd ef yn erbyn byddin o un fil ar ddeg."),
 P("carregcennen", "Carreg Cennen Castle", "Castell Carreg Cennen", "medieval", 51.854, -3.936, "c. 1280", "castle", "Carreg_Cennen_Castle",
   "A castle on a limestone cliff at the edge of the Black Mountain, in the old lands of Deheubarth. Voted the most romantic ruin in Wales.",
   "Castell ar glogwyn calchfaen ar ymyl y Mynydd Du, yn hen diroedd Deheubarth. Pleidleisiwyd mai hwn yw’r adfail mwyaf rhamantus yng Nghymru."),
 P("ewloe", "Ewloe Castle", "Castell Ewloe", "medieval", 53.200, -3.067, "c. 1210", "castle", "Ewloe_Castle",
   "A Welsh castle hidden in a wooded hollow in Flintshire, close to where Owain Gwynedd ambushed the army of Henry II in 1157.",
   "Castell Cymreig ynghudd mewn pant coediog yn Sir y Fflint, yn agos i’r fan lle ymosododd Owain Gwynedd ar fyddin Harri II yn 1157."),
 P("deganwy", "Deganwy", "Degannwy", "saints", 53.297, -3.825, "c. 530", "crown", "Deganwy_Castle",
   "Twin hills above the mouth of the Conwy where, in Welsh tradition, Maelgwn Gwynedd kept his court and the young Taliesin out-sang his bards.",
   "Dau fryn uwchben aber afon Conwy lle, yn ôl traddodiad Cymru, y cadwai Maelgwn Gwynedd ei lys, ac y canodd y Taliesin ifanc yn well na’i feirdd."),
 P("dinasbran", "Castell Dinas Brân", "Castell Dinas Brân", "medieval", 52.979, -3.159, "c. 1260", "castle", "Castell_Dinas_Br%C3%A2n",
   "The castle of the princes of Powys Fadog, high on a hill above Llangollen, inside a far older hillfort.",
   "Castell tywysogion Powys Fadog, yn uchel ar fryn uwchben Llangollen, o fewn bryngaer lawer hŷn."),
 P("cwmhir", "Abbey Cwmhir", "Abaty Cwm-hir", "medieval", 52.331, -3.390, "1176", "cross", "Cwmhir_Abbey",
   "A Cistercian abbey in a quiet valley of Maelienydd. Here, by long tradition, the monks buried the body of Llywelyn ap Gruffudd in December 1282.",
   "Abaty Sistersaidd mewn cwm tawel ym Maelienydd. Yma, yn ôl hen draddodiad, y claddodd y mynachod gorff Llywelyn ap Gruffudd ym mis Rhagfyr 1282."),
 P("powis", "Powis Castle", "Castell Powys", "medieval", 52.650, -3.157, "1200s", "castle", "Powis_Castle",
   "The red castle of the princes of Powys Wenwynwyn above Welshpool, lived in ever since and now famous for its terraced gardens.",
   "Castell coch tywysogion Powys Wenwynwyn uwchben y Trallwng, sydd wedi bod yn gartref byth ers hynny ac sy’n enwog heddiw am ei erddi teras."),
 P("kidwelly", "Kidwelly Castle", "Castell Cydweli", "medieval", 51.740, -4.308, "1136", "castle", "Kidwelly_Castle",
   "Near this castle in 1136 Gwenllian, daughter of Gruffudd ap Cynan, led an army against its Norman lord and gave her life. The Lord Rhys took the castle in 1159.",
   "Ger y castell hwn yn 1136 arweiniodd Gwenllian, merch Gruffudd ap Cynan, fyddin yn erbyn ei arglwydd Normanaidd a rhoi ei bywyd. Cipiodd yr Arglwydd Rhys y castell yn 1159."),
 P("llanymddyfri", "Llandovery Castle", "Castell Llanymddyfri", "medieval", 51.995, -3.796, "1401", "castle", "Llywelyn_ap_Gruffydd_Fychan",
   "Before the castle gate here in 1401, Llywelyn ap Gruffudd Fychan of Caeo was put to death for leading the king’s army astray to save Owain Glyndŵr. His statue stands beside it.",
   "O flaen porth y castell yma yn 1401, rhoddwyd Llywelyn ap Gruffudd Fychan o Gaeo i farwolaeth am arwain byddin y brenin ar gyfeiliorn i achub Owain Glyndŵr. Mae ei gerflun yn sefyll gerllaw."),
]


LONG = {
 # ---------- the royal seats ----------
 "dinefwr": (
  ["## The seat of the south",
   "Dinefwr stands on a wooded hill above the River Tywi, close to Llandeilo. It was the chief court of Deheubarth, the kingdom of the south-west. Welsh tradition holds that Rhodri Mawr shared his lands among his sons, giving Aberffraw to Anarawd, Dinefwr to Cadell and Mathrafal to Merfyn, and from Cadell came the kings of the south.",
   "Gerald of Wales, writing in the 1190s, named three royal seats of Wales: Dinefwr in the south, Aberffraw in the north and Pengwern in Powys. He wrote that the royal seat of the south had moved to Dinefwr from Caerleon.[[cite:pl-gerald-seats]]",
   "## The Lord Rhys",
   "Hywel Dda, the lawgiver king, was Cadell’s son. From the same line came Rhys ap Tewdwr, king of Deheubarth, and his grandson Rhys ap Gruffudd, the Lord Rhys, who ruled the south from 1155 until his death in 1197. At Dinefwr, the ancient capital, Rhys began a castle in the new style, in stone.[[cite:pl-dwb-rhys]]",
   "His years brought a rare peace to the south, and Welsh music and poetry flowered.[[cite:pl-cadw-dinefwr]] He held the famous eisteddfod at Cardigan in 1176, made Strata Florida Abbey almost his own creation and founded Talley Abbey, a few miles from Dinefwr.[[cite:pl-dwb-rhys]]",
   "## Held through hard years",
   "After Rhys died, his sons and grandsons held Dinefwr through long struggles with one another and with the English. It fell into the hands of the English crown in 1287, and in 1403 Owain Glyndŵr’s army came to win it back.[[cite:pl-cadw-dinefwr]]",
   "The family of Sir Rhys ap Thomas, who helped Harri Tudur to the crown in 1485, made their home at Dinefwr, and in the 1600s they built Newton House in the park below the castle.",
   "## Dinefwr today",
   "The castle is cared for by Cadw on land owned by the National Trust, which looks after the deer park, the old cattle herd and Newton House.[[cite:pl-nt-dinefwr]] From the walls you can see far along the Tywi valley, the heart of the old kingdom, and Dryslwyn and the Black Mountain beyond."],
  ["## Llys y de",
   "Saif Dinefwr ar fryn coediog uwchben afon Tywi, yn ymyl Llandeilo. Dyma brif lys Deheubarth, teyrnas y de-orllewin. Yn ôl traddodiad Cymru rhannodd Rhodri Mawr ei diroedd rhwng ei feibion, gan roi Aberffraw i Anarawd, Dinefwr i Gadell a Mathrafal i Ferfyn, ac o Gadell y daeth brenhinoedd y de.",
   "Yn y 1190au enwodd Gerallt Gymro dri llys brenhinol Cymru: Dinefwr yn y de, Aberffraw yn y gogledd a Phengwern ym Mhowys. Ysgrifennodd fod llys brenhinol y de wedi symud i Ddinefwr o Gaerllion.[[cite:pl-gerald-seats]]",
   "## Yr Arglwydd Rhys",
   "Roedd Hywel Dda, y brenin a roddodd y gyfraith, yn fab i Gadell. O’r un llinach y daeth Rhys ap Tewdwr, brenin Deheubarth, a’i ŵyr Rhys ap Gruffudd, yr Arglwydd Rhys, a reolodd y de o 1155 hyd ei farw yn 1197. Yn Ninefwr, yr hen brifddinas, dechreuodd Rhys godi castell yn y dull newydd, o gerrig.[[cite:pl-dwb-rhys]]",
   "Daeth ei flynyddoedd â heddwch prin i’r de, a blodeuodd cerddoriaeth a barddoniaeth Gymraeg.[[cite:pl-cadw-dinefwr]] Cynhaliodd yr eisteddfod enwog yn Aberteifi yn 1176, gwnaeth Abaty Ystrad Fflur bron yn greadigaeth iddo’i hun, a sefydlodd Abaty Talyllychau, ychydig filltiroedd o Ddinefwr.[[cite:pl-dwb-rhys]]",
   "## Ei ddal drwy flynyddoedd caled",
   "Wedi marw Rhys, daliodd ei feibion a’i wyrion Ddinefwr drwy frwydrau hir â’i gilydd ac â’r Saeson. Syrthiodd i ddwylo coron Lloegr yn 1287, ac yn 1403 daeth byddin Owain Glyndŵr i’w ennill yn ôl.[[cite:pl-cadw-dinefwr]]",
   "Gwnaeth teulu Syr Rhys ap Thomas, a helpodd Harri Tudur i’r goron yn 1485, eu cartref yn Ninefwr, ac yn y 1600au codasant Dŷ Newton yn y parc islaw’r castell.",
   "## Dinefwr heddiw",
   "Cadw sy’n gofalu am y castell, ar dir sy’n eiddo i’r Ymddiriedolaeth Genedlaethol, sy’n gofalu am y parc ceirw, yr hen fuches wartheg a Thŷ Newton.[[cite:pl-nt-dinefwr]] O’r muriau gallwch weld ymhell ar hyd dyffryn Tywi, calon yr hen deyrnas, a Dryslwyn a’r Mynydd Du y tu hwnt."]),

 "aberffraw": (
  ["## The chief court of Gwynedd",
   "Aberffraw, a village by the sea on the south-west coast of Ynys Môn, was the chief court of the kings of Gwynedd. Gerald of Wales named it the royal seat of the north, one of the three royal seats of Wales.[[cite:pl-gerald-seats]] Welsh tradition holds that Rhodri Mawr left Aberffraw to his son Anarawd, and Anarawd’s line ruled Gwynedd for the next four hundred years.",
   "Here the kings and princes kept their hall, their law court and their household of officers, the steward, the judge, the chief poet and the rest, as the Laws of Hywel Dda describe them. From the 1230s Llywelyn the Great called himself Prince of Aberffraw and Lord of Snowdon, and the name of this small place stood for the whole of Gwynedd.",
   "## In the Mabinogi",
   "In the Second Branch of the Mabinogi, Branwen daughter of Llŷr is married to Matholwch, king of Ireland, at Aberffraw, and the wedding feast is held here in tents, because no house could hold Bendigeidfran.",
   "## What became of the court",
   "After the conquest of 1283 the court fell out of use, and in 1317 its buildings were taken down to provide materials for Caernarfon Castle across the Menai. No one knows today exactly where the hall stood. The church of St Beuno, with stonework of the 1100s, is the oldest building in the village.",
   "Today Aberffraw is a quiet village with a sandy bay. Walk down to the old bridge over the Ffraw and look out over the dunes: this was the centre of power in north Wales for four centuries."],
  ["## Prif lys Gwynedd",
   "Aberffraw, pentref ger y môr ar arfordir de-orllewin Ynys Môn, oedd prif lys brenhinoedd Gwynedd. Enwodd Gerallt Gymro ef yn llys brenhinol y gogledd, un o dri llys brenhinol Cymru.[[cite:pl-gerald-seats]] Yn ôl traddodiad Cymru gadawodd Rhodri Mawr Aberffraw i’w fab Anarawd, a llinach Anarawd a reolodd Wynedd am y pedwar can mlynedd nesaf.",
   "Yma y cadwai’r brenhinoedd a’r tywysogion eu neuadd, eu llys barn a’u teulu o swyddogion, y distain, yr ynad, y pencerdd a’r lleill, fel y mae Cyfreithiau Hywel Dda yn eu disgrifio. O’r 1230au galwai Llywelyn Fawr ei hun yn Dywysog Aberffraw ac Arglwydd Eryri, a daeth enw’r lle bychan hwn i olygu Gwynedd gyfan.",
   "## Yn y Mabinogi",
   "Yn Ail Gainc y Mabinogi, priodir Branwen ferch Llŷr â Matholwch, brenin Iwerddon, yn Aberffraw, a chynhelir y wledd yma mewn pebyll, am na allai unrhyw dŷ ddal Bendigeidfran.",
   "## Beth ddaeth o’r llys",
   "Wedi’r goncwest yn 1283 aeth y llys yn segur, ac yn 1317 tynnwyd ei adeiladau i lawr i gael defnyddiau i Gastell Caernarfon dros y Fenai. Ni ŵyr neb heddiw yn union ble safai’r neuadd. Eglwys Beuno, gyda gwaith maen o’r 1100au, yw’r adeilad hynaf yn y pentref.",
   "Heddiw mae Aberffraw yn bentref tawel gyda bae tywodlyd. Cerddwch i lawr at yr hen bont dros afon Ffraw ac edrych allan dros y twyni: dyma ganolfan grym gogledd Cymru am bedair canrif."]),

 "mathrafal": (
  ["## The court of Powys",
   "Mathrafal lies where the River Banwy meets the Vyrnwy, a few miles from Meifod. It was the seat of the kings and princes of Powys, probably from the 800s. Welsh tradition holds that Rhodri Mawr gave Mathrafal to his son Merfyn, and counts it, with Aberffraw and Dinefwr, among the three chief courts of Wales.",
   "Gerald of Wales named Pengwern, where Shrewsbury now stands, as the old royal seat of Powys.[[cite:pl-gerald-seats]] As the border moved west, Mathrafal became the heart of the kingdom. The princes of Powys, descended from Bleddyn ap Cynfyn, ruled from here, and the poet Cynddelw Brydydd Mawr sang to his heirs.",
   "## The castle of 1212",
   "In 1212 King John’s commander Robert de Vieuxpont built a castle at Mathrafal. Llywelyn the Great and Gwenwynwyn of Powys besieged it together, and when King John came to relieve it, the castle was destroyed. The court was never rebuilt.",
   "## What you can see",
   "The site is a square enclosure about 90 metres across, with a bank and ditch on three sides and the river on the fourth, and a castle mound in one corner. It is on private farmland, but you can see it from the lane. Nearby Meifod church, where the princes of Powys were buried, is open to visitors."],
  ["## Llys Powys",
   "Mae Mathrafal lle mae afon Banwy yn cwrdd ag afon Efyrnwy, ychydig filltiroedd o Feifod. Dyma lys brenhinoedd a thywysogion Powys, o’r 800au yn ôl pob tebyg. Yn ôl traddodiad Cymru rhoddodd Rhodri Mawr Fathrafal i’w fab Merfyn, ac mae’n ei gyfrif, gydag Aberffraw a Dinefwr, yn un o dri phrif lys Cymru.",
   "Enwodd Gerallt Gymro Bengwern, lle saif Amwythig heddiw, yn hen lys brenhinol Powys.[[cite:pl-gerald-seats]] Wrth i’r ffin symud tua’r gorllewin, daeth Mathrafal yn galon y deyrnas. Oddi yma y rheolai tywysogion Powys, disgynyddion Bleddyn ap Cynfyn, a chanodd y bardd Cynddelw Brydydd Mawr i’w etifeddion.",
   "## Castell 1212",
   "Yn 1212 cododd Robert de Vieuxpont, cadlywydd y Brenin John, gastell ym Mathrafal. Gwarchaeodd Llywelyn Fawr a Gwenwynwyn o Bowys arno gyda’i gilydd, a phan ddaeth y Brenin John i’w achub, dinistriwyd y castell. Ni chodwyd y llys byth eto.",
   "## Beth welwch chi",
   "Mae’r safle’n lloc sgwâr tua 90 metr ar draws, gyda chlawdd a ffos ar dair ochr a’r afon ar y bedwaredd, a thomen castell mewn un gornel. Mae ar dir fferm preifat, ond gallwch ei weld o’r lôn. Mae eglwys Meifod gerllaw, lle claddwyd tywysogion Powys, ar agor i ymwelwyr."]),

 "garthcelyn": (
  ["## The princes’ court at Aber",
   "Abergwyngregyn, Aber for short, lies between the mountains and the sea where the old road from Conwy came down to the shore across from Ynys Môn. The princes of Gwynedd had a court here, which they called Garth Celyn.",
   "Siwan, wife of Llywelyn the Great and daughter of King John, died at Aber in 1237, and Llywelyn founded a friary at Llanfaes across the water in her memory. His grandson Llywelyn ap Gruffudd made Garth Celyn one of his chief homes.",
   "## 1282",
   "Here, on 19 June 1282, Eleanor de Montfort, Llywelyn’s wife, died after giving birth to their daughter Gwenllian.[[cite:pl-dwb-eleanor]] Six months later Llywelyn was killed near Builth, and in June 1283 his brother Dafydd was taken in the mountains above the village.",
   "## The site today",
   "Where exactly the court stood is still argued over. A mound in the valley floor, Pen y Mwd, and a large stone building found by excavation nearby may belong to it. Pen y Bryn, a house on the hill to the east, stands within old banks that many hold to be Garth Celyn itself; it is a private home.",
   "The village is the start of the walk up the valley to Rhaeadr Fawr, the Aber Falls, the same path the princes’ people would have known."],
  ["## Llys y tywysogion yn Aber",
   "Mae Abergwyngregyn, neu Aber, rhwng y mynyddoedd a’r môr lle deuai’r hen ffordd o Gonwy i lawr at y lan gyferbyn ag Ynys Môn. Roedd gan dywysogion Gwynedd lys yma, a’i alw’n Garth Celyn.",
   "Bu farw Siwan, gwraig Llywelyn Fawr a merch y Brenin John, yn Aber yn 1237, a sefydlodd Llywelyn frodordy yn Llan-faes dros y dŵr er cof amdani. Gwnaeth ei ŵyr Llywelyn ap Gruffudd Garth Celyn yn un o’i brif gartrefi.",
   "## 1282",
   "Yma, ar 19 Mehefin 1282, bu farw Elinor de Montfort, gwraig Llywelyn, ar ôl geni eu merch Gwenllian.[[cite:pl-dwb-eleanor]] Chwe mis yn ddiweddarach lladdwyd Llywelyn ger Llanfair-ym-Muallt, ac ym Mehefin 1283 daliwyd ei frawd Dafydd yn y mynyddoedd uwchben y pentref.",
   "## Y safle heddiw",
   "Mae dadlau o hyd am union safle’r llys. Gall tomen yng ngwaelod y dyffryn, Pen y Mwd, ac adeilad carreg mawr a gafwyd wrth gloddio gerllaw berthyn iddo. Saif Pen y Bryn, tŷ ar y bryn i’r dwyrain, o fewn hen gloddiau y mae llawer yn credu mai Garth Celyn ei hun ydynt; cartref preifat yw.",
   "Mae’r pentref yn fan cychwyn y daith gerdded i fyny’r dyffryn at Raeadr Fawr, yr un llwybr ag a adwaenai pobl y tywysogion."]),

 "llysrhosyr": (
  ["## A court of the princes",
   "The princes of Gwynedd moved around their land with their household, staying at a llys, a royal court, in each commote. Llys Rhosyr was the court of the commote of Menai, beside the village now called Newborough.",
   "Gwynedd Archaeological Trust began to dig here in 1992 and found a walled enclosure with three large buildings: probably the great hall, the prince’s chamber and storehouses. It is the only undefended court of the Welsh princes that excavation has confirmed, and the only one with walls you can visit.[[cite:pl-cadw-llysrhosyr]]",
   "## Buried by the sand",
   "In the winter of 1332 a great storm blew the dunes over the fields and buildings of Rhosyr, and the court was lost under the sand until our own time.",
   "## See it rebuilt",
   "St Fagans National Museum of History has rebuilt the hall and chamber of Llys Rhosyr full size, as Llys Llywelyn, opened in 2018. On this site you can also walk through the court in 3D: see the link below."],
  ["## Un o lysoedd y tywysogion",
   "Symudai tywysogion Gwynedd o gwmpas eu tir gyda’u llys, gan aros mewn llys brenhinol ym mhob cwmwd. Llys Rhosyr oedd llys cwmwd Menai, ger y pentref a elwir heddiw yn Niwbwrch.",
   "Dechreuodd Ymddiriedolaeth Archaeolegol Gwynedd gloddio yma yn 1992 a chael lloc â mur o’i gwmpas a thri adeilad mawr: y neuadd fawr, ystafell y tywysog a stordai, yn ôl pob tebyg. Dyma’r unig lys diamddiffyn o eiddo tywysogion Cymru a gadarnhawyd drwy gloddio, a’r unig un â muriau y gallwch ymweld â nhw.[[cite:pl-cadw-llysrhosyr]]",
   "## Dan y tywod",
   "Yn ystod gaeaf 1332 chwythodd storm fawr y twyni dros gaeau ac adeiladau Rhosyr, a chollwyd y llys dan y tywod hyd ein hamser ni.",
   "## Ei weld wedi’i ailgodi",
   "Mae Sain Ffagan Amgueddfa Werin Cymru wedi ailgodi neuadd ac ystafell Llys Rhosyr maint llawn, fel Llys Llywelyn, a agorwyd yn 2018. Ar y wefan hon gallwch hefyd gerdded drwy’r llys mewn 3D: gweler y ddolen isod."]),

 # ---------- castles of the princes ----------
 "dolbadarn": (
  ["Dolbadarn stands on a rock between the two lakes of Llanberis, Llyn Padarn and Llyn Peris, beneath Yr Wyddfa. It guarded the road from Caernarfon over the mountains to the upper Conwy valley, one of the main ways into the heart of Gwynedd.[[cite:pl-cadw-dolbadarn]]",
   "Llywelyn the Great most likely built it in the early 1200s. Its round tower, 15 metres high, is one of the finest towers built by a Welsh prince, and Llywelyn seems to have taken the idea from the castles of his rivals in the southern March, then built it better.[[cite:pl-cadw-dolbadarn]]",
   "His grandson Llywelyn ap Gruffudd held it, and in 1283 it was among the last strongholds of his brother Dafydd. Five hundred years later its tower drew the painters: J. M. W. Turner painted Dolbadarn in 1800, and it became a picture of Wales known across Europe.",
   "The castle is cared for by Cadw and is free to visit, a short walk from Llanberis."],
  ["Saif Dolbadarn ar graig rhwng dau lyn Llanberis, Llyn Padarn a Llyn Peris, dan yr Wyddfa. Gwarchodai’r ffordd o Gaernarfon dros y mynyddoedd i ddyffryn Conwy uchaf, un o’r prif ffyrdd i galon Gwynedd.[[cite:pl-cadw-dolbadarn]]",
   "Llywelyn Fawr a’i cododd, yn ôl pob tebyg, ar ddechrau’r 1200au. Mae ei dŵr crwn, 15 metr o uchder, yn un o’r tyrau gorau a godwyd gan dywysog o Gymro, ac mae’n ymddangos i Lywelyn gymryd y syniad o gestyll ei gystadleuwyr yn y Mers deheuol, ac yna ei godi’n well.[[cite:pl-cadw-dolbadarn]]",
   "Daliodd ei ŵyr Llywelyn ap Gruffudd ef, ac yn 1283 roedd ymhlith cadarnleoedd olaf ei frawd Dafydd. Bum can mlynedd yn ddiweddarach denodd ei dŵr yr arlunwyr: peintiodd J. M. W. Turner Ddolbadarn yn 1800, a daeth yn llun o Gymru a adwaenid ar draws Ewrop.",
   "Cadw sy’n gofalu am y castell, ac mae am ddim i ymweld ag ef, dro byr o Lanberis."]),

 "ybere": (
  ["Castell y Bere rises from a rock in the Dysynni valley, under Cadair Idris. Llywelyn the Great began it in 1221 to guard the southern border of Gwynedd.[[cite:pl-cadw-ybere]]",
   "Its Welsh builders gave it an entrance through two gatehouses with drawbridges, extremely advanced for its day, even by the standards of English castles. Carved stone found here shows how fine its buildings once were.[[cite:pl-cadw-ybere]]",
   "In the war of 1282 to 1283, after Llywelyn ap Gruffudd was killed, his brother Dafydd carried on the fight. Castell y Bere held out until April 1283, the last castle of the Welsh princes to fall.",
   "Down the valley at Llanfihangel-y-Pennant is the ruined cottage of Mary Jones, who in 1800 walked some 25 miles to Bala to buy a Welsh Bible. The castle is cared for by Cadw and free to visit."],
  ["Mae Castell y Bere yn codi o graig yn nyffryn Dysynni, dan Gadair Idris. Dechreuodd Llywelyn Fawr ei godi yn 1221 i warchod ffin ddeheuol Gwynedd.[[cite:pl-cadw-ybere]]",
   "Rhoddodd ei adeiladwyr Cymreig fynedfa iddo drwy ddau borthdy â phontydd codi, yn hynod o ddatblygedig yn ei ddydd, hyd yn oed o’i gymharu â chestyll Lloegr. Mae cerrig cerfiedig a gafwyd yma’n dangos mor gain oedd ei adeiladau ar un adeg.[[cite:pl-cadw-ybere]]",
   "Yn rhyfel 1282 i 1283, wedi lladd Llywelyn ap Gruffudd, parhaodd ei frawd Dafydd â’r frwydr. Daliodd Castell y Bere ei dir tan fis Ebrill 1283, castell olaf tywysogion Cymru i syrthio.",
   "I lawr y dyffryn yn Llanfihangel-y-Pennant mae adfail bwthyn Mary Jones, a gerddodd tua 25 milltir i’r Bala yn 1800 i brynu Beibl Cymraeg. Cadw sy’n gofalu am y castell, ac mae am ddim i ymweld ag ef."]),

 "dolwyddelan": (
  ["Dolwyddelan Castle stands on a ridge above the Lledr valley, on the old road between Meirionnydd and the Conwy valley. It was one of the castles built to hold the mountain passes of Gwynedd, and it is a lasting memorial to Llywelyn the Great, ruler of Gwynedd from 1201 to 1240.[[cite:pl-cadw-dolwyddelan]]",
   "Welsh tradition holds that Llywelyn himself was born nearby, at the older castle on the rocky knoll of Tomen Castell in the valley floor, in about 1173.",
   "The castle stayed in Welsh hands until January 1283, when it was taken by the army of Edward I.[[cite:pl-cadw-dolwyddelan]] In the 1800s Lord Willoughby de Eresby gave the keep new battlements, but Llywelyn’s own stonework can still be told apart from the later work.",
   "The castle is cared for by Cadw and free to visit; the ground around it belongs to the farm below, and the keep itself is open on set days."],
  ["Saif Castell Dolwyddelan ar grib uwchben dyffryn Lledr, ar yr hen ffordd rhwng Meirionnydd a dyffryn Conwy. Roedd yn un o’r cestyll a godwyd i ddal bylchau mynydd Gwynedd, ac mae’n gofeb barhaol i Lywelyn Fawr, rheolwr Gwynedd o 1201 hyd 1240.[[cite:pl-cadw-dolwyddelan]]",
   "Yn ôl traddodiad Cymru ganed Llywelyn ei hun gerllaw, yn yr hen gastell ar y bryncyn creigiog Tomen Castell yng ngwaelod y dyffryn, tua 1173.",
   "Arhosodd y castell yn nwylo’r Cymry tan fis Ionawr 1283, pan gipiwyd ef gan fyddin Edward I.[[cite:pl-cadw-dolwyddelan]] Yn y 1800au rhoddodd yr Arglwydd Willoughby de Eresby fylchfuriau newydd ar y gorthwr, ond gellir adnabod gwaith maen Llywelyn ei hun o hyd.",
   "Cadw sy’n gofalu am y castell ac mae am ddim i ymweld ag ef; mae’r tir o’i gwmpas yn eiddo i’r fferm islaw, ac mae’r gorthwr ei hun ar agor ar ddyddiau penodol."]),

 "dinasemrys": (
  ["## The tower that would not stand",
   "Dinas Emrys is a steep wooded hill in Nant Gwynant, near Beddgelert. The History of the Britons, written in Gwynedd about 829, tells how King Gwrtheyrn (Vortigern) tried to build a stronghold here, but each night the building materials vanished.[[cite:pl-historia-brittonum]]",
   "A boy named Emrys (Ambrosius) told the king what lay beneath the hill: a pool, and in it two dragons, one red and one white. When the pool was opened the dragons woke and fought, and at last the red dragon drove out the white. The boy said that the red dragon was the people of Britain and the white the invaders, who would one day be driven out.[[cite:pl-historia-brittonum]] The red dragon has been the sign of Wales ever since.[[cite:pl-nt-dinasemrys]]",
   "## What was found",
   "When archaeologists dug on the hill in the 1900s, they found that people had lived on it from the Iron Age on, and inside the enclosure they found a pool, just as the story says.[[cite:pl-nt-dinasemrys]] The base of a stone tower on the summit is thought to be part of a castle of the princes of Gwynedd.",
   "## Walking there",
   "The hill belongs to the National Trust, and a waymarked path leads up to it from Craflwyn, just outside Beddgelert. The climb is short but steep and rough underfoot."],
  ["## Y tŵr na safai",
   "Bryn coediog serth yn Nant Gwynant, ger Beddgelert, yw Dinas Emrys. Mae Hanes y Brythoniaid, a ysgrifennwyd yng Ngwynedd tua 829, yn adrodd sut y ceisiodd y Brenin Gwrtheyrn godi caer yma, ond bob nos diflannai’r defnyddiau adeiladu.[[cite:pl-historia-brittonum]]",
   "Dywedodd bachgen o’r enw Emrys wrth y brenin beth oedd dan y bryn: llyn, ac ynddo ddwy ddraig, un goch ac un wen. Pan agorwyd y llyn deffrôdd y dreigiau ac ymladd, ac o’r diwedd gyrrodd y ddraig goch y ddraig wen allan. Dywedodd y bachgen mai pobl Prydain oedd y ddraig goch a’r goresgynwyr oedd y wen, ac y byddent un dydd yn cael eu gyrru allan.[[cite:pl-historia-brittonum]] Bu’r ddraig goch yn arwydd Cymru byth ers hynny.[[cite:pl-nt-dinasemrys]]",
   "## Yr hyn a gafwyd",
   "Pan gloddiodd archaeolegwyr ar y bryn yn y 1900au, cawsant fod pobl wedi byw arno o Oes yr Haearn ymlaen, ac o fewn y lloc cawsant lyn, yn union fel y dywed y stori.[[cite:pl-nt-dinasemrys]] Credir bod sylfaen tŵr carreg ar y copa yn rhan o gastell tywysogion Gwynedd.",
   "## Cerdded yno",
   "Mae’r bryn yn eiddo i’r Ymddiriedolaeth Genedlaethol, ac mae llwybr wedi’i arwyddo’n arwain ato o Graflwyn, ychydig y tu allan i Feddgelert. Mae’r dringo’n fyr ond yn serth ac yn arw dan draed."]),

 "cricieth": (
  ["Criccieth Castle crowns a headland between two beaches, looking across Tremadog Bay to Harlech. Llywelyn the Great built its great gatehouse, flanked by two D-shaped towers, and his grandson Llywelyn ap Gruffudd added the outer ward, the curtain walls and two new towers.[[cite:pl-cadw-cricieth]]",
   "After 1283 Edward I held it, with a stone-throwing engine on its north tower. In 1404 the castle was still in English hands when the army of Owain Glyndŵr took it and burned its towers red, and after that the town became entirely Welsh once more.[[cite:pl-cadw-cricieth]]",
   "J. M. W. Turner painted the ruin, and a mile away at Llanystumdwy grew up David Lloyd George. The castle is cared for by Cadw, with a visitor centre at the foot of the hill."],
  ["Mae Castell Cricieth yn coroni pentir rhwng dau draeth, gan edrych ar draws Bae Tremadog at Harlech. Llywelyn Fawr a gododd ei borthdy mawr, rhwng dau dŵr siâp D, ac ychwanegodd ei ŵyr Llywelyn ap Gruffudd y ward allanol, y llenfuriau a dau dŵr newydd.[[cite:pl-cadw-cricieth]]",
   "Wedi 1283 daliodd Edward I ef, gyda pheiriant taflu cerrig ar ei dŵr gogleddol. Yn 1404 roedd y castell yn nwylo’r Saeson o hyd pan gipiodd byddin Owain Glyndŵr ef a llosgi ei dyrau’n goch, ac wedi hynny daeth y dref yn gwbl Gymreig unwaith eto.[[cite:pl-cadw-cricieth]]",
   "Peintiodd J. M. W. Turner yr adfail, a filltir i ffwrdd yn Llanystumdwy y magwyd David Lloyd George. Cadw sy’n gofalu am y castell, gyda chanolfan ymwelwyr wrth droed y bryn."]),

 "dolforwyn": (
  ["## Built in defiance",
   "In 1273 Llywelyn ap Gruffudd, Prince of Wales, began a castle on a ridge above the Severn valley, near Abermule, and founded a new town beside it.[[cite:pl-dwb-llywelyn]] Dolforwyn was meant to hold the middle March and to show who ruled there.",
   "Edward I wrote to forbid him to go on building. Llywelyn answered that he did not need the king’s permission to build on his own land, and carried on.[[cite:pl-cadw-dolforwyn]] It is one of the proudest replies in Welsh history.",
   "## The siege of 1277",
   "In the war of 1277 the Marcher lord Roger Mortimer took Dolforwyn after a two-week siege. The castle was abandoned in the 1300s, and its walls were lost under turf until excavation uncovered them in our own time.[[cite:pl-cadw-dolforwyn]]",
   "Today it is cared for by Cadw and free to visit. A steep path climbs to the ridge, with wide views over the Severn towards Montgomery."],
  ["## Ei godi er gwaethaf y brenin",
   "Yn 1273 dechreuodd Llywelyn ap Gruffudd, Tywysog Cymru, godi castell ar grib uwchben dyffryn Hafren, ger Aber-miwl, a sefydlu tref newydd wrth ei ymyl.[[cite:pl-dwb-llywelyn]] Bwriad Dolforwyn oedd dal canol y Mers a dangos pwy oedd yn rheoli yno.",
   "Ysgrifennodd Edward I i’w wahardd rhag parhau i adeiladu. Atebodd Llywelyn nad oedd angen caniatâd y brenin arno i adeiladu ar ei dir ei hun, a daliodd ati.[[cite:pl-cadw-dolforwyn]] Dyma un o’r atebion balchaf yn hanes Cymru.",
   "## Gwarchae 1277",
   "Yn rhyfel 1277 cipiodd Roger Mortimer, un o arglwyddi’r Mers, Ddolforwyn ar ôl gwarchae o bythefnos. Gadawyd y castell yn y 1300au, a chollwyd ei furiau dan y dywarchen nes i gloddio eu datguddio yn ein hamser ni.[[cite:pl-cadw-dolforwyn]]",
   "Heddiw Cadw sy’n gofalu amdano, ac mae am ddim i ymweld ag ef. Mae llwybr serth yn dringo i’r grib, gyda golygfeydd eang dros Hafren tuag at Drefaldwyn."]),

 "dryslwyn": (
  ["Dryslwyn stands on a lonely hill in the middle of the Tywi valley, between Llandeilo and Carmarthen. It was founded in the 1200s by the princes of Deheubarth, the heirs of the Lord Rhys, and was one of their chief seats.[[cite:pl-cadw-dryslwyn]] A small walled town grew up beside it.",
   "In 1287 Rhys ap Maredudd, lord of Dryslwyn, rose against the English crown. Eleven thousand men were sent to besiege him. For two weeks his castle held out against siege engines and miners, until a great part of the walls was brought down.[[cite:pl-cadw-dryslwyn]] Rhys himself escaped and carried on the fight for some years.",
   "From the top of the hill you can see Dinefwr to the east and Paxton’s Tower to the west. The castle is cared for by Cadw and free to visit."],
  ["Saif Dryslwyn ar fryn unig yng nghanol dyffryn Tywi, rhwng Llandeilo a Chaerfyrddin. Fe’i sefydlwyd yn y 1200au gan dywysogion Deheubarth, etifeddion yr Arglwydd Rhys, ac roedd yn un o’u prif lysoedd.[[cite:pl-cadw-dryslwyn]] Tyfodd tref fechan â mur o’i chwmpas wrth ei ymyl.",
   "Yn 1287 cododd Rhys ap Maredudd, arglwydd Dryslwyn, yn erbyn coron Lloegr. Anfonwyd un fil ar ddeg o ddynion i warchae arno. Am bythefnos daliodd ei gastell yn erbyn peiriannau gwarchae a chloddwyr, nes dymchwel rhan fawr o’r muriau.[[cite:pl-cadw-dryslwyn]] Dihangodd Rhys ei hun a pharhau â’r frwydr am rai blynyddoedd.",
   "O ben y bryn gallwch weld Dinefwr i’r dwyrain a Thŵr Paxton i’r gorllewin. Cadw sy’n gofalu am y castell, ac mae am ddim i ymweld ag ef."]),

 "carregcennen": (
  ["Carreg Cennen sits on a sheer limestone crag nearly 100 metres above the River Cennen, on the western edge of the Black Mountain. It was in the lands of Deheubarth, and there was a Welsh castle here before the one you see now.",
   "The present castle was probably built at the end of the 1200s by John Giffard, one of Edward I’s barons.[[cite:pl-cadw-carregcennen]] In 1403 the army of Owain Glyndŵr besieged it, and in the Wars of the Roses it was held for the House of Lancaster until it was pulled apart in 1462.",
   "A passage cut into the cliff leads down by candlelight to a cave under the castle, where a spring rises. Readers of a national poll voted Carreg Cennen the most romantic ruin in Wales.[[cite:pl-cadw-carregcennen]]",
   "The castle is in Cadw’s care but is reached through the farm at its foot, which runs the ticket office and tea room."],
  ["Mae Carreg Cennen ar glogwyn calchfaen serth bron i 100 metr uwchben afon Cennen, ar ymyl orllewinol y Mynydd Du. Roedd yn nhiroedd Deheubarth, ac roedd castell Cymreig yma cyn yr un a welwch heddiw.",
   "John Giffard, un o farwniaid Edward I, a gododd y castell presennol ar ddiwedd y 1200au, yn ôl pob tebyg.[[cite:pl-cadw-carregcennen]] Yn 1403 gwarchaeodd byddin Owain Glyndŵr arno, ac yn Rhyfeloedd y Rhosynnau daliwyd ef dros Dŷ Lancaster nes ei dynnu’n ddarnau yn 1462.",
   "Mae llwybr wedi’i dorri i’r clogwyn yn arwain i lawr, yng ngolau cannwyll, i ogof dan y castell lle mae ffynnon yn codi. Pleidleisiodd darllenwyr arolwg cenedlaethol mai Carreg Cennen yw’r adfail mwyaf rhamantus yng Nghymru.[[cite:pl-cadw-carregcennen]]",
   "Mae’r castell yng ngofal Cadw ond fe’i cyrhaeddir drwy’r fferm wrth ei droed, sy’n cadw’r swyddfa docynnau a’r ystafell de."]),

 "ewloe": (
  ["Ewloe is a castle of the Welsh princes in an unusual place: not on a crag but in a hollow in thick woodland near Hawarden, in the borderlands that the Welsh and English fought over for centuries.[[cite:pl-cadw-ewloe]]",
   "In 1157 Owain Gwynedd ambushed the army of Henry II in the woods near here, and the king himself was nearly killed. The D-shaped stone tower, so typical of Welsh castles, was probably built by Llywelyn the Great some time after 1210, and his grandson Llywelyn ap Gruffudd added the curtain walls and the round western tower nearly sixty years later.[[cite:pl-cadw-ewloe]]",
   "The castle is cared for by Cadw and free to visit, along a woodland path from the road."],
  ["Mae Ewloe yn gastell o eiddo tywysogion Cymru mewn lle anarferol: nid ar graig ond mewn pant mewn coedwig drwchus ger Penarlâg, yn y gororau y bu’r Cymry a’r Saeson yn ymladd drostynt am ganrifoedd.[[cite:pl-cadw-ewloe]]",
   "Yn 1157 ymosododd Owain Gwynedd ar fyddin Harri II yn y coed gerllaw, a bu bron i’r brenin ei hun gael ei ladd. Llywelyn Fawr, yn ôl pob tebyg, a gododd y tŵr carreg siâp D, mor nodweddiadol o gestyll Cymreig, rywbryd ar ôl 1210, ac ychwanegodd ei ŵyr Llywelyn ap Gruffudd y llenfuriau a’r tŵr crwn gorllewinol bron i drigain mlynedd yn ddiweddarach.[[cite:pl-cadw-ewloe]]",
   "Cadw sy’n gofalu am y castell, ac mae am ddim i ymweld ag ef, ar hyd llwybr drwy’r coed o’r ffordd."]),

 "deganwy": (
  ["## Maelgwn’s court",
   "The two rocky hills of Deganwy, the Faerdre, look across the mouth of the Conwy to Conwy town. Welsh tradition holds that Maelgwn Gwynedd, the great king of the 500s, kept his court here. When Leslie Alcock dug on the hill from 1961 to 1966, he found pieces of pottery brought from the Mediterranean in that very age, the sign of a royal household with links across the seas.",
   "In the tale of Taliesin, the boy poet came to Maelgwn’s court at Deganwy to free his master Elffin, and with his song struck Maelgwn’s twenty-four bards dumb.",
   "## Fought over for centuries",
   "The Annals of Wales record the fortress destroyed in the early 800s. The Normans built a castle here in the 1080s, the Welsh princes took it back, and Henry III built a great new castle in the 1240s. Llywelyn ap Gruffudd destroyed it in 1263, and when Edward I came he built Conwy Castle across the river instead and left Deganwy in ruins.",
   "Footpaths from the town lead up to the two summits, with some of the finest views in north Wales."],
  ["## Llys Maelgwn",
   "Mae dau fryn creigiog Degannwy, y Faerdre, yn edrych ar draws aber afon Conwy at dref Conwy. Yn ôl traddodiad Cymru y cadwai Maelgwn Gwynedd, brenin mawr y 500au, ei lys yma. Pan gloddiodd Leslie Alcock ar y bryn rhwng 1961 a 1966, cafodd ddarnau o grochenwaith a ddygwyd o fôr y Canoldir yn yr union oes honno, arwydd o lys brenhinol â chysylltiadau dros y moroedd.",
   "Yn chwedl Taliesin, daeth y bardd ifanc i lys Maelgwn yn Negannwy i ryddhau ei feistr Elffin, a thrwy ei gân gwnaeth bedwar bardd ar hugain Maelgwn yn fud.",
   "## Ymladd drosto am ganrifoedd",
   "Mae Annales Cambriae yn cofnodi dinistrio’r gaer ar ddechrau’r 800au. Cododd y Normaniaid gastell yma yn yr 1080au, cipiodd tywysogion Cymru ef yn ôl, a chododd Harri III gastell mawr newydd yn y 1240au. Dinistriodd Llywelyn ap Gruffudd ef yn 1263, a phan ddaeth Edward I cododd Gastell Conwy dros yr afon yn ei le a gadael Degannwy’n adfail.",
   "Mae llwybrau o’r dref yn arwain i fyny i’r ddau gopa, gyda rhai o’r golygfeydd gorau yng ngogledd Cymru."]),

 "dinasbran": (
  ["Castell Dinas Brân crowns a steep hill above Llangollen and the Dee. Around 600 BC the people of this land built a hillfort on the summit, with a bank and a deep ditch.",
   "In the 1260s Gruffudd ap Madog, prince of Powys Fadog, built a stone castle inside it, with a great hall, a keep and a gatehouse. In 1277, when Edward I’s army came, its Welsh defenders set it alight themselves rather than let it be taken whole.",
   "The castle is linked with the love of the poet Hywel ab Einion for Myfanwy Fychan of Dinas Brân in the 1300s. The story inspired Ceiriog’s poem Myfanwy Fychan and Joseph Parry’s song Myfanwy, still sung by male voice choirs across the world.",
   "Denbighshire County Council looks after the castle with Cadw’s help. It is open all year and free, but the paths up are steep and exposed, so wear good shoes."],
  ["Mae Castell Dinas Brân yn coroni bryn serth uwchben Llangollen ac afon Dyfrdwy. Tua 600 CC cododd pobl y wlad hon fryngaer ar y copa, gyda chlawdd a ffos ddofn.",
   "Yn y 1260au cododd Gruffudd ap Madog, tywysog Powys Fadog, gastell carreg y tu mewn iddi, gyda neuadd fawr, gorthwr a phorthdy. Yn 1277, pan ddaeth byddin Edward I, rhoddodd ei amddiffynwyr Cymreig ef ar dân eu hunain yn hytrach na’i adael yn gyfan i’r gelyn.",
   "Cysylltir y castell â chariad y bardd Hywel ab Einion at Fyfanwy Fychan o Ddinas Brân yn y 1300au. Ysbrydolodd y stori gerdd Ceiriog, Myfanwy Fychan, a chân Joseph Parry, Myfanwy, sy’n dal i gael ei chanu gan gorau meibion ar draws y byd.",
   "Cyngor Sir Ddinbych sy’n gofalu am y castell gyda help Cadw. Mae ar agor drwy’r flwyddyn ac am ddim, ond mae’r llwybrau i fyny’n serth ac yn agored, felly gwisgwch esgidiau da."]),

 "cwmhir": (
  ["Abbey Cwmhir lies in a quiet valley in the hills of Maelienydd, between Rhaeadr and Llandrindod. Cadwallon ap Madog, lord of Maelienydd, founded it for Cistercian monks in 1176. In the 1200s the monks began a church on the scale of a cathedral, with a nave of fourteen bays, as long as many a cathedral’s.",
   "After Llywelyn ap Gruffudd was killed beside the Irfon in December 1282, his body was buried by the Cistercians of Cwm Hir.[[cite:pl-dwb-llywelyn]] His head was taken to London. A slate slab laid in the ruins in modern times marks his resting place, and people still leave flowers there.",
   "The abbey suffered in the rising of Owain Glyndŵr from 1401 and was closed in 1536. Some of its arches were carried to Llanidloes, where they still stand in St Idloes’ church.",
   "The ruins are open to visit, free, in the grounds beside Abbey Cwmhir Hall and the village church."],
  ["Mae Abaty Cwm-hir mewn cwm tawel ym mryniau Maelienydd, rhwng Rhaeadr a Llandrindod. Sefydlodd Cadwallon ap Madog, arglwydd Maelienydd, ef i fynachod Sistersaidd yn 1176. Yn y 1200au dechreuodd y mynachod godi eglwys ar raddfa eglwys gadeiriol, gyda chorff o bedwar bae ar ddeg, cyhyd â chorff llawer eglwys gadeiriol.",
   "Wedi i Lywelyn ap Gruffudd gael ei ladd ger afon Irfon ym mis Rhagfyr 1282, claddwyd ei gorff gan Sistersiaid Cwm Hir.[[cite:pl-dwb-llywelyn]] Aed â’i ben i Lundain. Mae llechen a osodwyd yn yr adfeilion yn ein hoes ni yn nodi ei orweddfan, ac mae pobl yn dal i adael blodau yno.",
   "Dioddefodd yr abaty yng ngwrthryfel Owain Glyndŵr o 1401 ymlaen, a chaewyd ef yn 1536. Cludwyd rhai o’i fwâu i Lanidloes, lle maent yn dal i sefyll yn eglwys Idloes.",
   "Mae’r adfeilion ar agor i ymwelwyr, am ddim, yn y tir ger Neuadd Abaty Cwm-hir ac eglwys y pentref."]),

 "powis": (
  ["Powis Castle stands on a rock above Welshpool, built of the red stone that gave it its Welsh name, Castell Coch. It was raised in the 1200s by the princes of Powys Wenwynwyn, the southern half of the old kingdom of Powys, whose line went back to Bleddyn ap Cynfyn.",
   "Unlike almost every other castle of the Welsh princes, it never fell to ruin. The princes’ heirs, and after them the Herbert family, lived in it without a break, and turned it into a great house. In the late 1600s its famous terraced gardens were cut into the hillside below.",
   "The National Trust cares for the castle, its collections and gardens. It is ticketed; see the official page for times and prices."],
  ["Saif Castell Powys ar graig uwchben y Trallwng, wedi’i godi o’r garreg goch a roddodd iddo ei enw Cymraeg, Castell Coch. Fe’i codwyd yn y 1200au gan dywysogion Powys Wenwynwyn, hanner deheuol hen deyrnas Powys, y deuai eu llinach o Fleddyn ap Cynfyn.",
   "Yn wahanol i bron bob castell arall o eiddo tywysogion Cymru, ni aeth erioed yn adfail. Bu etifeddion y tywysogion, ac ar eu hôl teulu’r Herbertiaid, yn byw ynddo heb fwlch, gan ei droi’n blasty mawr. Ar ddiwedd y 1600au torrwyd ei erddi teras enwog i ochr y bryn islaw.",
   "Yr Ymddiriedolaeth Genedlaethol sy’n gofalu am y castell, ei gasgliadau a’i erddi. Rhaid prynu tocyn; gweler y dudalen swyddogol am amseroedd a phrisiau."]),

 "kidwelly": (
  ["## Gwenllian’s battle",
   "In 1136, while her husband Gruffudd ap Rhys was away in Gwynedd seeking help, Gwenllian, daughter of Gruffudd ap Cynan, led an army against Maurice de Londres, the Norman lord of Kidwelly. She fell in battle near the castle, at the place still called Maes Gwenllian. Her death stirred all Wales, and Welsh tradition holds that for years after, Welsh soldiers went into battle with the cry ‘Revenge for Gwenllian!’",
   "Her son, the Lord Rhys, took the castle in 1159.[[cite:pl-cadw-kidwelly]]",
   "## The castle",
   "Kidwelly began in the early 1100s as a Norman ringwork of earth and timber. By the 1280s the Chaworth brothers had built the stone castle within a castle that stands today, and later the great gatehouse was added. In the rising of Owain Glyndŵr his forces besieged it.[[cite:pl-cadw-kidwelly]]",
   "A memorial to Gwenllian stands near the castle. The castle is cared for by Cadw; see the official page for times and prices."],
  ["## Brwydr Gwenllian",
   "Yn 1136, tra oedd ei gŵr Gruffudd ap Rhys i ffwrdd yng Ngwynedd yn ceisio cymorth, arweiniodd Gwenllian, merch Gruffudd ap Cynan, fyddin yn erbyn Maurice de Londres, arglwydd Normanaidd Cydweli. Syrthiodd mewn brwydr ger y castell, yn y lle a elwir o hyd yn Faes Gwenllian. Cynhyrfodd ei marwolaeth Gymru gyfan, ac yn ôl traddodiad Cymru âi milwyr Cymru i’r frwydr am flynyddoedd wedyn gyda’r gri ‘Dial am Wenllian!’",
   "Cipiodd ei mab, yr Arglwydd Rhys, y castell yn 1159.[[cite:pl-cadw-kidwelly]]",
   "## Y castell",
   "Dechreuodd Cydweli ar ddechrau’r 1100au fel cylchfur Normanaidd o bridd a phren. Erbyn yr 1280au roedd y brodyr Chaworth wedi codi’r castell carreg o fewn castell sy’n sefyll heddiw, ac ychwanegwyd y porthdy mawr yn ddiweddarach. Yng ngwrthryfel Owain Glyndŵr gwarchaeodd ei luoedd arno.[[cite:pl-cadw-kidwelly]]",
   "Mae cofeb i Wenllian ger y castell. Cadw sy’n gofalu am y castell; gweler y dudalen swyddogol am amseroedd a phrisiau."]),

 "llanymddyfri": (
  ["## Llywelyn ap Gruffudd Fychan",
   "In 1401 Henry IV marched into the Tywi valley hunting Owain Glyndŵr. Llywelyn ap Gruffudd Fychan of Caeo, a landowner known for his open-handed household, agreed to guide the king’s army to Owain. Instead he led it for days through the hills of Deheubarth, while Owain got away to Gwynedd.",
   "When the trick was found out, Llywelyn was put to death before the castle gate at Llandovery on 9 October 1401, with the king looking on. Adam of Usk, who wrote at the time, said that he willingly chose death rather than betray his lord.[[cite:pl-adam-usk-caeo]]",
   "## The statue",
   "Six hundred years later, the people of Llandovery raised a memorial to him. Toby and Gideon Petersen’s figure, nearly five metres high, of empty armour and a cloak, stands on a stone base brought from Caeo, beside the castle mound.",
   "## The town",
   "Llandovery is also the town of Rhys Prichard, the Old Vicar, whose plain Welsh verses, Canwyll y Cymry, were read in homes across Wales for two hundred years. The castle mound is open to all, free, in the centre of the town."],
  ["## Llywelyn ap Gruffudd Fychan",
   "Yn 1401 gorymdeithiodd Harri IV i ddyffryn Tywi yn hela Owain Glyndŵr. Cytunodd Llywelyn ap Gruffudd Fychan o Gaeo, tirfeddiannwr a oedd yn adnabyddus am ei aelwyd hael, i dywys byddin y brenin at Owain. Yn hytrach, arweiniodd hi am ddyddiau drwy fryniau Deheubarth, tra dihangodd Owain i Wynedd.",
   "Pan ddaeth y tric i’r golwg, rhoddwyd Llywelyn i farwolaeth o flaen porth y castell yn Llanymddyfri ar 9 Hydref 1401, a’r brenin yn edrych arno. Dywedodd Adda o Frynbuga, a ysgrifennai ar y pryd, iddo ddewis marw o’i wirfodd yn hytrach na bradychu ei arglwydd.[[cite:pl-adam-usk-caeo]]",
   "## Y cerflun",
   "Chwe chan mlynedd yn ddiweddarach, cododd pobl Llanymddyfri gofeb iddo. Saif ffigwr Toby a Gideon Petersen, bron yn bum metr o uchder, o arfwisg wag a chlogyn, ar sylfaen o garreg a ddygwyd o Gaeo, ger tomen y castell.",
   "## Y dref",
   "Llanymddyfri hefyd yw tref Rhys Prichard, yr Hen Ficer, y bu ei benillion Cymraeg syml, Canwyll y Cymry, yn cael eu darllen ar aelwydydd ledled Cymru am ddau gan mlynedd. Mae tomen y castell ar agor i bawb, am ddim, yng nghanol y dref."]),

 "cilmeri": (
  ["## 11 December 1282",
   "Llywelyn ap Gruffudd, Prince of Wales, came south in the winter of 1282 to raise the men of Builth and the middle March. On 11 December, on the banks of the Irfon near here, he was killed by a soldier who did not know who he was.[[cite:pl-dwb-llywelyn]] His head was sent to Edward I and carried to London; his body was buried by the monks of Abbey Cwmhir.",
   "The poet Gruffudd ab yr Ynad Coch mourned him in one of the greatest poems in the Welsh language, asking whether the world itself was ending: ‘Poni welwch-chwi hynt y gwynt a’r glaw? Poni welwch-chwi’r deri’n ymdaraw?’ (Do you not see the rush of the wind and the rain? Do you not see the oaks beating together?)",
   "## The memorial",
   "The memorial stone, a block of granite from Trefor in Llŷn, was set up in 1956. Every December people gather here to remember Llywelyn, the last Welsh-born Prince of Wales. Nearby is a spring where, tradition says, his head was washed after his death.",
   "The memorial stands beside the main road at Cilmeri, open at all times and free."],
  ["## 11 Rhagfyr 1282",
   "Daeth Llywelyn ap Gruffudd, Tywysog Cymru, i’r de yn ystod gaeaf 1282 i godi gwŷr Buallt a chanol y Mers. Ar 11 Rhagfyr, ar lan afon Irfon gerllaw, lladdwyd ef gan filwr nad oedd yn gwybod pwy ydoedd.[[cite:pl-dwb-llywelyn]] Anfonwyd ei ben at Edward I a’i gludo i Lundain; claddwyd ei gorff gan fynachod Abaty Cwm-hir.",
   "Galarodd y bardd Gruffudd ab yr Ynad Coch amdano yn un o’r cerddi mwyaf yn yr iaith Gymraeg, gan ofyn ai diwedd y byd ei hun oedd hwn: ‘Poni welwch-chwi hynt y gwynt a’r glaw? Poni welwch-chwi’r deri’n ymdaraw?’",
   "## Y gofeb",
   "Codwyd y garreg goffa, bloc o wenithfaen o Drefor yn Llŷn, yn 1956. Bob mis Rhagfyr mae pobl yn ymgynnull yma i gofio Llywelyn, Tywysog Cymru olaf a aned yng Nghymru. Gerllaw mae ffynnon lle, yn ôl traddodiad, y golchwyd ei ben ar ôl ei farw.",
   "Saif y gofeb wrth ymyl y briffordd yng Nghilmeri, ar agor bob amser ac am ddim."]),

 "cardigan": (
  ["## The Lord Rhys’s castle",
   "Cardigan stands where the Teifi meets the sea. The Normans held a castle here from the 1090s, but in 1166 the Lord Rhys took it, and in 1171 he began a new castle in stone.[[cite:pl-dwb-rhys]]",
   "## The first eisteddfod",
   "At Christmas 1176 Rhys held a great festival at his castle, with contests for poets and for musicians, proclaimed a year ahead throughout Wales and beyond. The chair for poetry went to a poet of Gwynedd, and the prize for music to a young man of Rhys’s own court. It is the first eisteddfod on record.[[cite:pl-dwb-rhys]]",
   "## Saved",
   "Over the centuries the castle fell into ruin and was hidden behind a Regency house. After a long campaign by local people it was restored and reopened in 2015 as a heritage centre, with a festival field that honours the eisteddfod of 1176. It is run by a local trust; see the official page for times and prices."],
  ["## Castell yr Arglwydd Rhys",
   "Saif Aberteifi lle mae afon Teifi yn cwrdd â’r môr. Daliai’r Normaniaid gastell yma o’r 1090au, ond yn 1166 cipiodd yr Arglwydd Rhys ef, ac yn 1171 dechreuodd godi castell newydd o gerrig.[[cite:pl-dwb-rhys]]",
   "## Yr eisteddfod gyntaf",
   "Adeg y Nadolig 1176 cynhaliodd Rhys ŵyl fawr yn ei gastell, gyda chystadlaethau i feirdd ac i gerddorion, wedi’i chyhoeddi flwyddyn ymlaen llaw drwy Gymru a thu hwnt. Aeth cadair y beirdd i fardd o Wynedd, a gwobr y gerddoriaeth i ŵr ifanc o lys Rhys ei hun. Dyma’r eisteddfod gyntaf a gofnodwyd.[[cite:pl-dwb-rhys]]",
   "## Ei achub",
   "Dros y canrifoedd aeth y castell yn adfail a’i guddio y tu ôl i dŷ Rhaglywiaeth. Ar ôl ymgyrch hir gan bobl leol fe’i hadferwyd a’i ailagor yn 2015 fel canolfan dreftadaeth, gyda maes gŵyl sy’n anrhydeddu eisteddfod 1176. Ymddiriedolaeth leol sy’n ei redeg; gweler y dudalen swyddogol am amseroedd a phrisiau."]),
}


PEOPLE = {
 "dinefwr": ["rhodri-mawr", "hywel-dda", "rhys-ap-tewdwr", "nest", "yr-arglwydd-rhys", "gwenllian", "owain-glyndwr", "rhys-ap-thomas"],
 "aberffraw": ["rhodri-mawr", "anarawd", "gruffudd-ap-cynan", "owain-gwynedd", "llywelyn-fawr", "llywelyn-ap-gruffudd"],
 "mathrafal": ["rhodri-mawr", "bleddyn-ap-cynfyn", "owain-cyfeiliog", "cynddelw", "llywelyn-fawr"],
 "garthcelyn": ["llywelyn-fawr", "siwan", "llywelyn-ap-gruffudd", "gwenllian-ferch-llywelyn", "dafydd-ap-gruffudd"],
 "llysrhosyr": ["llywelyn-fawr", "llywelyn-ap-gruffudd"],
 "dolbadarn": ["llywelyn-fawr", "llywelyn-ap-gruffudd", "dafydd-ap-gruffudd"],
 "ybere": ["llywelyn-fawr", "llywelyn-ap-gruffudd", "dafydd-ap-gruffudd", "mary-jones"],
 "dolwyddelan": ["llywelyn-fawr", "llywelyn-ap-gruffudd"],
 "dinasemrys": ["emrys-wledig", "myrddin", "nennius"],
 "cricieth": ["llywelyn-fawr", "llywelyn-ap-gruffudd", "owain-glyndwr", "lloyd-george", "gruffudd-ap-llywelyn-fawr", "hywel-y-fwyall"],
 "dolforwyn": ["llywelyn-ap-gruffudd"],
 "dryslwyn": ["yr-arglwydd-rhys"],
 "carregcennen": ["owain-glyndwr"],
 "ewloe": ["owain-gwynedd", "llywelyn-fawr", "llywelyn-ap-gruffudd"],
 "deganwy": ["maelgwn-gwynedd", "taliesin", "llywelyn-ap-gruffudd"],
 "dinasbran": ["joseph-parry"],
 "cwmhir": ["llywelyn-ap-gruffudd", "owain-glyndwr"],
 "powis": ["bleddyn-ap-cynfyn", "owain-cyfeiliog"],
 "kidwelly": ["gwenllian", "gruffudd-ap-cynan", "yr-arglwydd-rhys", "owain-glyndwr"],
 "llanymddyfri": ["owain-glyndwr", "rhys-prichard"],
 "cilmeri": ["llywelyn-ap-gruffudd", "dafydd-ap-gruffudd", "gwenllian-ferch-llywelyn"],
 "cardigan": ["yr-arglwydd-rhys"],
 "sycharth": ["owain-glyndwr", "iolo-goch"],
 "machynlleth": ["owain-glyndwr"],
}


LINKS = {
 "dinasemrys": [("legend-dragons.html", "The red and the white dragon", "Y ddraig goch a’r ddraig wen")],
 "aberffraw": [("court-aberffraw.html", "Walk through Aberffraw in 3D", "Cerdded drwy Aberffraw mewn 3D"), ("legend-branwen.html", "Branwen daughter of Llŷr", "Branwen ferch Llŷr"), ("laws.html", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda")],
 "llysrhosyr": [("llys-rhosyr.html", "Walk through Llys Rhosyr in 3D", "Cerdded drwy Lys Rhosyr mewn 3D")],
 "deganwy": [("legend-taliesin.html", "The tale of Taliesin", "Hanes Taliesin")],
 "dinefwr": [("court-dinefwr.html", "Walk through Dinefwr in 3D", "Cerdded drwy Ddinefwr mewn 3D"), ("laws.html", "The Laws of Hywel Dda", "Cyfreithiau Hywel Dda")],
}


# Sources beside the claims (merged into cites.S). Every one of these was opened and read when the text was written.
def _cadw(key, name_en, name_cy, slug, note_en, note_cy):
    return key, dict(short=("Cadw", "Cadw"), t=name_en, by=("Cadw, the Welsh Government’s historic environment service", "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru"),
                     note=(note_en, note_cy), url="https://cadw.gov.wales/visit/places-to-visit/" + slug)


CITES = dict([
 _cadw("pl-cadw-dinefwr", "Castell Dinefwr", "Castell Dinefwr", "castell-dinefwr",
       "Cadw’s page on the castle: seat of Deheubarth, held by the Lord Rhys, a rare period of peace with a flowering of Welsh culture, music and poetry; in English hands from 1287; Glyndŵr’s attempt to win it back in 1403.",
       "Tudalen Cadw am y castell: llys Deheubarth, yn nwylo’r Arglwydd Rhys, cyfnod prin o heddwch pan flodeuodd diwylliant, cerddoriaeth a barddoniaeth Gymraeg; yn nwylo’r Saeson o 1287; ymgais Glyndŵr i’w ennill yn ôl yn 1403."),
 _cadw("pl-cadw-dolwyddelan", "Castell Dolwyddelan", "Castell Dolwyddelan", "castell-dolwyddelan",
       "Cadw’s page: a lasting memorial to Llywelyn the Great, ruler of Gwynedd from 1201 to 1240; taken by Edward I in 1283; the keep restored in the 1800s by Lord Willoughby de Eresby.",
       "Tudalen Cadw: cofeb barhaol i Lywelyn Fawr, rheolwr Gwynedd o 1201 hyd 1240; cipiwyd gan Edward I yn 1283; adferwyd y gorthwr yn y 1800au gan yr Arglwydd Willoughby de Eresby."),
 _cadw("pl-cadw-dolbadarn", "Castell Dolbadarn", "Castell Dolbadarn", "castell-dolbadarn",
       "Cadw’s page: most likely built by Llywelyn the Great; guarded the route inland from Caernarfon to the upper Conwy valley; its 15-metre round tower probably inspired by castles in the southern March.",
       "Tudalen Cadw: Llywelyn Fawr a’i cododd yn ôl pob tebyg; gwarchodai’r ffordd o Gaernarfon i ddyffryn Conwy uchaf; ei dŵr crwn 15 metr wedi’i ysbrydoli, mae’n debyg, gan gestyll y Mers deheuol."),
 _cadw("pl-cadw-ybere", "Castell y Bere", "Castell y Bere", "castell-y-bere",
       "Cadw’s page: begun by Llywelyn the Great in 1221 to protect Gwynedd’s southern frontier; its double gatehouse entrance extremely advanced for its time.",
       "Tudalen Cadw: dechreuwyd gan Lywelyn Fawr yn 1221 i warchod ffin ddeheuol Gwynedd; ei fynedfa drwy ddau borthdy yn hynod ddatblygedig yn ei ddydd."),
 _cadw("pl-cadw-cricieth", "Castell Cricieth", "Castell Cricieth", "castell-cricieth",
       "Cadw’s page: Llywelyn the Great built the gatehouse; Llywelyn ap Gruffudd added the outer ward, walls and two towers; in 1404 Owain Glyndŵr burned its towers and the town became entirely Welsh once more.",
       "Tudalen Cadw: Llywelyn Fawr a gododd y porthdy; ychwanegodd Llywelyn ap Gruffudd y ward allanol, y muriau a dau dŵr; yn 1404 llosgodd Owain Glyndŵr ei dyrau a daeth y dref yn gwbl Gymreig unwaith eto."),
 _cadw("pl-cadw-dolforwyn", "Castell Dolforwyn", "Castell Dolforwyn", "castell-dolforwyn",
       "Cadw’s page: built by Llywelyn ap Gruffudd in 1273; Edward I wrote forbidding him to continue and Llywelyn replied that he did not need the king’s permission to build on his own land; taken by Roger Mortimer in 1277 after a two-week siege.",
       "Tudalen Cadw: codwyd gan Lywelyn ap Gruffudd yn 1273; ysgrifennodd Edward I i’w wahardd ac atebodd Llywelyn nad oedd angen caniatâd y brenin arno i adeiladu ar ei dir ei hun; cipiwyd gan Roger Mortimer yn 1277 ar ôl gwarchae o bythefnos."),
 _cadw("pl-cadw-dryslwyn", "Castell Dryslwyn", "Castell Dryslwyn", "castell-dryslwyn",
       "Cadw’s page: founded in the 1200s, an important seat of Deheubarth; in 1287, after the rising of Rhys ap Maredudd, 11,000 English troops besieged it for two weeks.",
       "Tudalen Cadw: sefydlwyd yn y 1200au, un o lysoedd pwysig Deheubarth; yn 1287, wedi gwrthryfel Rhys ap Maredudd, bu 11,000 o filwyr Lloegr yn gwarchae arno am bythefnos."),
 _cadw("pl-cadw-carregcennen", "Castell Carreg Cennen", "Castell Carreg Cennen", "castell-carreg-cennen",
       "Cadw’s page: probably built by Edward I’s baron John Giffard at the end of the 1200s; voted the most romantic ruin in Wales; jointly managed with the farm.",
       "Tudalen Cadw: John Giffard, un o farwniaid Edward I, a’i cododd ar ddiwedd y 1200au yn ôl pob tebyg; pleidleisiwyd mai dyma’r adfail mwyaf rhamantus yng Nghymru; yn cael ei reoli ar y cyd â’r fferm."),
 _cadw("pl-cadw-ewloe", "Castell Ewloe", "Castell Ewloe", "castell-ewloe",
       "Cadw’s page: the D-shaped tower probably built by Llywelyn the Great some time after 1210; walls and western tower added by Llywelyn ap Gruffudd nearly 60 years later; a woodland hollow in contested borderland.",
       "Tudalen Cadw: Llywelyn Fawr a gododd y tŵr siâp D rywbryd ar ôl 1210 yn ôl pob tebyg; ychwanegodd Llywelyn ap Gruffudd y muriau a’r tŵr gorllewinol bron i 60 mlynedd yn ddiweddarach; pant coediog mewn gororau y bu ymladd drostynt."),
 _cadw("pl-cadw-llysrhosyr", "Llys Rhosyr", "Llys Rhosyr", "llys-rhosyr",
       "Cadw’s page: an important court of the princes of Gwynedd, the only one with visible remains open to the public, and the only undefended llys confirmed by excavation.",
       "Tudalen Cadw: un o lysoedd pwysig tywysogion Gwynedd, yr unig un ag olion gweladwy sydd ar agor i’r cyhoedd, a’r unig lys diamddiffyn a gadarnhawyd drwy gloddio."),
 _cadw("pl-cadw-kidwelly", "Kidwelly Castle", "Castell Cydweli", "kidwelly-castle",
       "Cadw’s page: a Norman ringwork of the early 1100s; captured by the Lord Rhys in 1159; the stone castle built by the Chaworth brothers by the 1280s; Owain Glyndŵr’s forces could not break through.",
       "Tudalen Cadw: cylchfur Normanaidd o ddechrau’r 1100au; cipiwyd gan yr Arglwydd Rhys yn 1159; y castell carreg wedi’i godi gan y brodyr Chaworth erbyn yr 1280au; ni allodd lluoedd Owain Glyndŵr dorri drwodd."),
 ("pl-gerald-seats", dict(short=("Gerald of Wales", "Gerallt Gymro"), t="The Description of Wales, Book I, chapter 4",
       by=("Gerald of Wales (Giraldus Cambrensis), 1194; translated by Sir Richard Colt Hoare, on A Vision of Britain Through Time", "Gerallt Gymro, 1194; cyfieithiad Saesneg Syr Richard Colt Hoare, ar A Vision of Britain Through Time"),
       note=("“There were three royal seats ... Dinevor, in South Wales, removed from Caerleon; Aberfraw, in North Wales; and Pengwern, in Powys.”",
             "“Roedd tri llys brenhinol ... Dinefwr, yn Ne Cymru, a symudwyd o Gaerllion; Aberffraw, yng Ngogledd Cymru; a Phengwern, ym Mhowys.”"),
       url="https://visionofbritain.org.uk/travellers/Cambrensis_Desc/6", lang="en")),
 ("pl-dwb-rhys", dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="Rhys ap Gruffydd (1132–1197), ‘Yr Arglwydd Rhys’",
       by=("Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales", "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       note=("Sole ruler of Deheubarth from 1155; at Dinefwr, the ancient capital, a castle in the new style was begun; the eisteddfod of 1176 at Cardigan; Strata Florida virtually his creation and Talley his own foundation; died 28 April 1197.",
             "Unig reolwr Deheubarth o 1155; yn Ninefwr, yr hen brifddinas, dechreuwyd castell yn y dull newydd; eisteddfod 1176 yn Aberteifi; Ystrad Fflur bron yn greadigaeth iddo a Thalyllychau yn sefydliad iddo’i hun; bu farw 28 Ebrill 1197."),
       url="https://biography.wales/article/s-RHYS-APG-1132", url_cy="https://bywgraffiadur.cymru/article/s-RHYS-APG-1132")),
 ("pl-dwb-llywelyn", dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="Llywelyn ap Gruffydd (‘Llywelyn the Last’), Prince of Wales (died 1282)",
       by=("Thomas Jones Pierce, Dictionary of Welsh Biography, National Library of Wales", "Thomas Jones Pierce, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       note=("Recognised as Prince of Wales in the peace of Montgomery (1267); built Dolforwyn and founded the borough of Abermule; killed on the banks of the Irfon on 11 December 1282 and buried by the Cistercians of Cwm Hir.",
             "Cydnabuwyd yn Dywysog Cymru yng nghytundeb Trefaldwyn (1267); cododd Ddolforwyn a sefydlu bwrdeistref Aber-miwl; lladdwyd ar lan Irfon ar 11 Rhagfyr 1282 a’i gladdu gan Sistersiaid Cwm Hir."),
       url="https://biography.wales/article/s-LLYW-APG-1200", url_cy="https://bywgraffiadur.cymru/article/s-LLYW-APG-1200")),
 ("pl-dwb-eleanor", dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t="Eleanor de Montfort (c. 1258–1282), princess and diplomat",
       by=("Danna R. Messer, Dictionary of Welsh Biography, National Library of Wales", "Danna R. Messer, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
       note=("Eleanor died in childbirth on 19 June 1282 and was buried at the Franciscan friary of Llan-faes; her daughter was Gwenllian.",
             "Bu farw Elinor wrth eni plentyn ar 19 Mehefin 1282 a’i chladdu ym mrodordy’r Ffransisiaid yn Llan-faes; ei merch oedd Gwenllian."),
       url="https://biography.wales/article/s11-ELEA-WRL-1200", url_cy="https://bywgraffiadur.cymru/article/s11-ELEA-WRL-1200")),
 ("pl-nt-dinefwr", dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="Dinefwr", by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
       note=("The National Trust’s page for Dinefwr park and Newton House, which says the castle is cared for by Cadw.",
             "Tudalen yr Ymddiriedolaeth Genedlaethol am barc Dinefwr a Thŷ Newton, sy’n dweud mai Cadw sy’n gofalu am y castell."),
       url="https://www.nationaltrust.org.uk/visit/wales/dinefwr", lang="en")),
 ("pl-nt-dinasemrys", dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="Discover the legend of two dragons",
       by=("National Trust, Craflwyn and Beddgelert", "Yr Ymddiriedolaeth Genedlaethol, Craflwyn a Beddgelert"),
       note=("The story of the red and white dragons at Dinas Emrys, the red dragon celebrated ever since, and the excavation that found a pool and the ruins of a fortress rebuilt several times.",
             "Stori’r ddraig goch a’r ddraig wen yn Ninas Emrys, y ddraig goch a ddathlwyd byth ers hynny, a’r cloddio a gafodd lyn ac adfeilion caer a ailgodwyd sawl gwaith."),
       url="https://www.nationaltrust.org.uk/visit/wales/craflwyn-and-beddgelert/discover-the-legend-of-two-dragons", lang="en")),
])

CITES["pl-historia-brittonum"] = dict(short=("Historia Brittonum", "Historia Brittonum"), t="History of the Britons (Historia Brittonum), chapters 40–42",
    by=("translated by J. A. Giles, Project Gutenberg", "cyfieithiad Saesneg J. A. Giles, Project Gutenberg"),
    note=("The History of the Britons, gathered in Gwynedd about 829: Vortigern’s fortress in Snowdonia, the boy Ambrosius, the pool and the red and white dragons.",
          "Hanes y Brythoniaid, a gasglwyd yng Ngwynedd tua 829: caer Gwrtheyrn yn Eryri, y bachgen Emrys, y llyn a’r ddraig goch a’r ddraig wen."),
    url="https://www.gutenberg.org/ebooks/1972", lang="en")
CITES["pl-adam-usk-caeo"] = dict(short=("Adam of Usk", "Adda o Frynbuga"), t="Chronicon Adae de Usk, A.D. 1377–1421",
    by=("Edward Maunde Thompson (ed. and trans.), London, 1904", "Edward Maunde Thompson (gol. a chyf.), Llundain, 1904"),
    note=("Adam of Usk, writing at the time, tells of Llywelyn ap Gruffudd Fychan of Caeo, put to death at Llandovery in 1401, who willingly preferred death to treachery.",
          "Mae Adda o Frynbuga, a ysgrifennai ar y pryd, yn adrodd hanes Llywelyn ap Gruffudd Fychan o Gaeo, a roddwyd i farwolaeth yn Llanymddyfri yn 1401, ac a ddewisodd farw o’i wirfodd yn hytrach na bradychu."),
    url="https://archive.org/details/chroniconadaedeu00adamuoft", lang="en")



# ======================================================================================================
# Batch 2: saints, abbeys and holy places
# ======================================================================================================
NEW += [
 P("vallecrucis", "Valle Crucis Abbey", "Abaty Glyn y Groes", "medieval", 52.98879, -3.18671, "1201", "cross", "Valle_Crucis_Abbey",
   "The Cistercian abbey of the princes of northern Powys, founded in 1201 near Llangollen and named after the Pillar of Eliseg. Poets praised its feasts, and Guto’r Glyn spent his last years here.",
   "Abaty Sistersaidd tywysogion gogledd Powys, a sefydlwyd yn 1201 ger Llangollen ac a enwyd ar ôl Colofn Eliseg. Canmolai’r beirdd ei wleddoedd, a threuliodd Guto’r Glyn ei flynyddoedd olaf yma."),
 P("penmon", "Penmon Priory and St Seiriol’s Well", "Priordy Penmon a Ffynnon Seiriol", "saints", 53.305, -4.056, "6th century", "cross", "Penmon_Priory",
   "Saint Seiriol founded a monastery here at the eastern tip of Ynys Môn in the 500s. His holy well, a carved cross of the 900s and a church of the 1100s still stand.",
   "Sefydlodd Seiriol Sant fynachlog yma ym mhen dwyreiniol Ynys Môn yn y 500au. Mae ei ffynnon sanctaidd, croes gerfiedig o’r 900au ac eglwys o’r 1100au yn dal i sefyll."),
 P("talley", "Talley Abbey", "Abaty Talyllychau", "medieval", 51.977, -3.990, "1180s", "cross", "Talley_Abbey",
   "The abbey founded by the Lord Rhys in the 1180s between two lakes north of Llandeilo, the only house of the White Canons in Wales.",
   "Yr abaty a sefydlodd yr Arglwydd Rhys yn yr 1180au rhwng dau lyn i’r gogledd o Landeilo, yr unig dŷ o’r Canoniaid Gwyn yng Nghymru."),
 P("basingwerk", "Basingwerk Abbey", "Abaty Dinas Basing", "medieval", 53.287, -3.209, "1131", "cross", "Basingwerk_Abbey",
   "A Cistercian abbey near Holywell, founded in 1131, which cared for the pilgrims to St Winefride’s Well. Today it is the start of the North Wales Pilgrim’s Way to Enlli.",
   "Abaty Sistersaidd ger Treffynnon, a sefydlwyd yn 1131, a ofalai am y pererinion at Ffynnon Gwenffrewi. Heddiw dyma fan cychwyn Llwybr Pererinion Gogledd Cymru i Enlli."),
 P("margam", "Margam Stones", "Meini Margam", "kings", 51.563, -3.728, "500s–900s", "cross", "Margam_Stones_Museum",
   "Nearly thirty carved stones and crosses from the first Christian centuries of Glamorgan, gathered in an old school beside Margam Abbey church.",
   "Bron i ddeg ar hugain o feini a chroesau cerfiedig o ganrifoedd Cristnogol cyntaf Morgannwg, wedi’u casglu mewn hen ysgol wrth ymyl eglwys Abaty Margam."),
 P("stnons", "St Non’s Chapel", "Capel Non", "saints", 51.873, -5.268, "6th century", "cross", "St_Non%27s_Chapel",
   "On the clifftop south of St Davids, the place where, Welsh tradition holds, Non gave birth to Dewi during a great storm. Her holy well still flows beside the path.",
   "Ar ben y clogwyn i’r de o Dyddewi, y lle y ganed Dewi i Non, yn ôl traddodiad Cymru, yn ystod storm fawr. Mae ei ffynnon sanctaidd yn dal i lifo wrth ymyl y llwybr."),
 P("caergybi", "Caer Gybi, Holyhead", "Caer Gybi", "roman", 53.311, -4.633, "200s", "arches", "Caer_Gybi_(fort)",
   "A Roman fort by the harbour at Holyhead, with walls still four metres high. Welsh tradition holds that Maelgwn Gwynedd gave it to Saint Cybi, whose church stands inside it.",
   "Caer Rufeinig ger yr harbwr yng Nghaergybi, a’i muriau’n dal yn bedwar metr o uchder. Yn ôl traddodiad Cymru rhoddodd Maelgwn Gwynedd hi i Gybi Sant, y mae ei eglwys yn sefyll y tu mewn iddi."),
 P("neathabbey", "Neath Abbey", "Abaty Nedd", "medieval", 51.661, -3.826, "1130", "cross", "Neath_Abbey",
   "One of the richest abbeys in Wales, praised by Lewys Morgannwg as the fairest in the land. Its ruins are among the finest monastic remains in south Wales.",
   "Un o abatai cyfoethocaf Cymru, a ganmolwyd gan Lewys Morgannwg fel y tecaf yn y wlad. Mae ei adfeilion ymhlith olion mynachaidd gorau de Cymru."),
 P("llanthony", "Llanthony Priory", "Priordy Llanddewi Nant Hodni", "medieval", 51.945, -3.036, "1118", "cross", "Llanthony_Priory",
   "A priory in the Vale of Ewyas in the Black Mountains, begun at a hermit’s chapel of Saint David. Gerald of Wales called it truly suited to the monastic life.",
   "Priordy yn Nyffryn Ewias yn y Mynyddoedd Duon, a ddechreuodd mewn capel meudwy i Ddewi Sant. Dywedodd Gerallt Gymro ei fod yn wir addas i’r bywyd mynachaidd."),
 P("cymer", "Cymer Abbey", "Abaty Cymer", "medieval", 52.7583, -3.8962, "1198", "cross", "Cymer_Abbey",
   "A small Cistercian abbey near Dolgellau where the Mawddach meets the Wnion, founded in 1198 under the princes of Gwynedd.",
   "Abaty Sistersaidd bychan ger Dolgellau lle mae afon Mawddach yn cwrdd ag afon Wnion, a sefydlwyd yn 1198 dan dywysogion Gwynedd."),
 P("nanhyfer", "Nevern", "Nanhyfer", "saints", 52.025, -4.795, "6th century", "cross", "Nevern",
   "Saint Brynach’s church in a wooded valley in Pembrokeshire, with one of the finest carved crosses in Wales, stones inscribed in Latin and ogham, and a ‘bleeding’ yew.",
   "Eglwys Brynach Sant mewn cwm coediog yn Sir Benfro, gydag un o’r croesau cerfiedig gorau yng Nghymru, meini ag arysgrifau Lladin ac ogam, ac ywen sy’n ‘gwaedu’."),
 P("clynnog", "Clynnog Fawr", "Clynnog Fawr", "saints", 53.022, -4.366, "7th century", "cross", "St_Beuno%27s_Church,_Clynnog_Fawr",
   "The great church of Saint Beuno on the coast of Arfon, where pilgrims on their way to Enlli stopped to pray at his grave.",
   "Eglwys fawr Beuno Sant ar arfordir Arfon, lle arhosai pererinion ar eu ffordd i Enlli i weddïo wrth ei fedd."),
 P("pennantmelangell", "Pennant Melangell", "Pennant Melangell", "saints", 52.825, -3.451, "c. 600", "cross", "Pennant_Melangell",
   "The church at the head of a valley in the Berwyn where Melangell sheltered a hare from the hounds of Brochwel Ysgithrog. Her shrine of the 1100s is the oldest of its kind in northern Europe.",
   "Yr eglwys ym mhen cwm yn y Berwyn lle cysgododd Melangell ysgyfarnog rhag cŵn Brochwel Ysgithrog. Ei chysegrfa o’r 1100au yw’r hynaf o’i bath yng ngogledd Ewrop."),
 P("llanddewibrefi", "Llanddewi Brefi", "Llanddewi Brefi", "saints", 52.180, -3.957, "c. 545", "cross", "Llanddewi_Brefi",
   "Here, Welsh tradition holds, the ground rose beneath Dewi Sant as he preached to the great synod of Brefi, so that all could see and hear him.",
   "Yma, yn ôl traddodiad Cymru, cododd y tir dan draed Dewi Sant wrth iddo bregethu i synod fawr Brefi, fel y gallai pawb ei weld a’i glywed."),
 P("llancarfan", "Llancarfan", "Llancarfan", "saints", 51.430, -3.358, "6th century", "cross", "Llancarfan",
   "Saint Cadog’s monastery in the Vale of Glamorgan, famed for its learning. Its church hides some of the finest medieval wall paintings in Wales.",
   "Mynachlog Cadog Sant ym Mro Morgannwg, a oedd yn enwog am ei dysg. Mae ei heglwys yn cuddio rhai o’r paentiadau wal canoloesol gorau yng Nghymru."),
 P("llanbadarn", "Llanbadarn Fawr", "Llanbadarn Fawr", "saints", 52.408, -4.065, "6th century", "cross", "St_Padarn%27s_Church,_Llanbadarn_Fawr",
   "Saint Padarn’s church above Aberystwyth, one of the leading centres of learning of early Wales, where Sulien and his sons wrote and copied books in the 1000s.",
   "Eglwys Padarn Sant uwchben Aberystwyth, un o brif ganolfannau dysg Cymru gynnar, lle bu Sulien a’i feibion yn ysgrifennu a chopïo llyfrau yn yr 1000au."),
 P("bangor", "Bangor Cathedral", "Eglwys Gadeiriol Bangor", "saints", 53.227, -4.129, "c. 530", "cross", "Bangor_Cathedral",
   "Founded by Saint Deiniol about 530 on land given by Maelgwn Gwynedd, and the burial place of Gruffudd ap Cynan and Owain Gwynedd.",
   "Sefydlwyd gan Ddeiniol Sant tua 530 ar dir a roddwyd gan Faelgwn Gwynedd, a dyma fan claddu Gruffudd ap Cynan ac Owain Gwynedd."),
 P("llandaf", "Llandaff Cathedral", "Eglwys Gadeiriol Llandaf", "saints", 51.495, -3.218, "6th century", "cross", "Llandaff_Cathedral",
   "The cathedral of the saints Dyfrig, Teilo and Euddogwy beside the Taf in Cardiff. Its Book of Llandaf traces the church back to King Lleurwg.",
   "Eglwys gadeiriol y saint Dyfrig, Teilo ac Euddogwy ger afon Taf yng Nghaerdydd. Mae ei Llyfr Llandaf yn olrhain yr eglwys yn ôl i’r Brenin Lleurwg."),
 P("llanelwy", "St Asaph Cathedral", "Eglwys Gadeiriol Llanelwy", "saints", 53.257, -3.442, "6th century", "cross", "St_Asaph_Cathedral",
   "The smallest ancient cathedral in Britain, founded by Saint Cyndeyrn, where Bishop William Morgan, who gave Wales the Bible in Welsh, is remembered.",
   "Yr eglwys gadeiriol hynafol leiaf ym Mhrydain, a sefydlwyd gan Gyndeyrn Sant, lle cofir yr Esgob William Morgan, a roddodd y Beibl yn Gymraeg i Gymru."),
 P("carewcross", "Carew Cross", "Croes Caeriw", "kings", 51.698, -4.828, "c. 1035", "cross", "Carew_Cross",
   "A tall carved cross of the 1000s raised for Maredudd ab Edwin, king of Deheubarth and descendant of Hywel Dda, who fell in battle in 1035.",
   "Croes gerfiedig dal o’r 1000au a godwyd er cof am Faredudd ab Edwin, brenin Deheubarth a disgynnydd Hywel Dda, a syrthiodd mewn brwydr yn 1035."),
]

LONG.update({
 "strataflorida": (
  ["## The Westminster Abbey of Wales",
   "Strata Florida, Ystrad Fflur, the Vale of Flowers, has stood on the meadows beside the Teifi since 1184. Its white-robed Cistercian monks came under the protection of the Lord Rhys, and the abbey soon became the most famous church in Wales after St Davids.[[cite:pl-cadw-strataflorida]] The Dictionary of Welsh Biography calls it virtually his creation.[[cite:pl-dwb-rhys]]",
   "Generations of the princes of Deheubarth were buried here, and the abbey has been called the Westminster Abbey of Wales.[[cite:pl-cadw-strataflorida]] In 1238 Llywelyn the Great called the princes of Wales to Strata Florida to swear loyalty to his son Dafydd, the first time all Wales was asked to recognise one heir.",
   "## Books and poets",
   "The monks kept a chronicle of Welsh history, and Strata Florida is linked with Brut y Tywysogion, the Chronicle of the Princes, and with the copying of Welsh books. Dafydd ap Gwilym, the greatest poet of medieval Wales, is said to be buried under a yew in the churchyard.[[cite:pl-cadw-strataflorida]]",
   "## Visiting",
   "The great west doorway still stands, and the floor tiles of the 1300s include the Man with the Mirror. Cadw cares for the ruins, and the farmhouse next door, Mynachlog Fawr, is being restored by the Strata Florida Trust."],
  ["## Abaty Westminster Cymru",
   "Mae Ystrad Fflur, Strata Florida, Dyffryn y Blodau, wedi sefyll ar y dolydd ger afon Teifi ers 1184. Daeth ei fynachod Sistersaidd mewn gwisg wen dan nawdd yr Arglwydd Rhys, a buan y daeth yr abaty’n eglwys enwocaf Cymru ar ôl Tyddewi.[[cite:pl-cadw-strataflorida]] Mae’r Bywgraffiadur yn ei alw bron yn greadigaeth iddo.[[cite:pl-dwb-rhys]]",
   "Claddwyd cenedlaethau o dywysogion Deheubarth yma, a galwyd yr abaty’n Abaty Westminster Cymru.[[cite:pl-cadw-strataflorida]] Yn 1238 galwodd Llywelyn Fawr dywysogion Cymru i Ystrad Fflur i dyngu llw o ffyddlondeb i’w fab Dafydd, y tro cyntaf y gofynnwyd i Gymru gyfan gydnabod un etifedd.",
   "## Llyfrau a beirdd",
   "Cadwai’r mynachod gronicl o hanes Cymru, a chysylltir Ystrad Fflur â Brut y Tywysogion ac â chopïo llyfrau Cymraeg. Dywedir bod Dafydd ap Gwilym, bardd mwyaf Cymru’r Oesoedd Canol, wedi’i gladdu dan ywen yn y fynwent.[[cite:pl-cadw-strataflorida]]",
   "## Ymweld",
   "Mae’r drws gorllewinol mawr yn dal i sefyll, ac mae teils llawr y 1300au yn cynnwys y Dyn â’r Drych. Cadw sy’n gofalu am yr adfeilion, ac mae’r ffermdy drws nesaf, Mynachlog Fawr, yn cael ei adfer gan Ymddiriedolaeth Ystrad Fflur."]),

 "llanilltud": (
  ["## The oldest centre of learning in Britain",
   "Llanilltud Fawr, Llantwit Major, lies in a hollow near the coast of the Vale of Glamorgan. Here, around the year 500, Saint Illtud founded a monastery and school. Welsh tradition holds that Dewi Sant, Samson of Dol, Gildas and Paulinus all studied under him, and the Life of Samson, written within a century or so of his death, calls Illtud the most learned of all the Britons.",
   "From this school the saints went out to Wales, Cornwall and Brittany, and Llanilltud is counted the oldest centre of learning in Britain.",
   "## The stones of the kings",
   "In the Galilee Chapel at the west end of St Illtud’s Church stands a remarkable group of carved stones. One cross was raised by Hywel ap Rhys, king of Glywysing in the 800s, for the soul of his father Rhys; another bears the name of Samson. They show that this was a place where kings chose to be remembered.",
   "## Visiting",
   "St Illtud’s Church is open most days, and the stones are shown in the restored Galilee Chapel. The town keeps its medieval streets, and the coast path runs close by."],
  ["## Canolfan ddysg hynaf Prydain",
   "Mae Llanilltud Fawr mewn pant ger arfordir Bro Morgannwg. Yma, tua’r flwyddyn 500, sefydlodd Illtud Sant fynachlog ac ysgol. Yn ôl traddodiad Cymru astudiodd Dewi Sant, Samson o Dol, Gildas a Pheulin i gyd dano, ac mae Buchedd Samson, a ysgrifennwyd o fewn canrif neu ddwy i’w farw, yn galw Illtud y mwyaf dysgedig o’r holl Frythoniaid.",
   "O’r ysgol hon aeth y saint allan i Gymru, Cernyw a Llydaw, a chyfrifir Llanilltud yn ganolfan ddysg hynaf Prydain.",
   "## Meini’r brenhinoedd",
   "Yng Nghapel Galilea ym mhen gorllewinol Eglwys Illtud saif casgliad hynod o feini cerfiedig. Codwyd un groes gan Hywel ap Rhys, brenin Glywysing yn yr 800au, er enaid ei dad Rhys; mae enw Samson ar un arall. Maent yn dangos mai dyma le y dewisai brenhinoedd gael eu cofio.",
   "## Ymweld",
   "Mae Eglwys Illtud ar agor y rhan fwyaf o ddyddiau, a dangosir y meini yng Nghapel Galilea a adferwyd. Mae’r dref yn cadw ei strydoedd canoloesol, ac mae llwybr yr arfordir gerllaw."]),

 "enlli": (
  ["Ynys Enlli, Bardsey, lies two miles off the tip of Llŷn across a fierce tide race. Saint Cadfan is said to have founded a monastery here in the 500s, and Welsh tradition holds that twenty thousand saints are buried on the island.",
   "For centuries pilgrims walked the length of Llŷn to Aberdaron and crossed to Enlli. In the Middle Ages three pilgrimages to Enlli were counted equal to one to Rome. The ruined tower of the abbey of St Mary still stands near the island’s farmhouses.",
   "The island is cared for by the Bardsey Island Trust. Boats sail from Porth Meudwy near Aberdaron in good weather; you can go for the day or stay in one of the island’s cottages."],
  ["Mae Ynys Enlli ddwy filltir oddi ar ben Llŷn, dros swnt o lanw ffyrnig. Dywedir i Gadfan Sant sefydlu mynachlog yma yn y 500au, ac yn ôl traddodiad Cymru mae ugain mil o saint wedi’u claddu ar yr ynys.",
   "Am ganrifoedd cerddai pererinion hyd Lŷn i Aberdaron a chroesi i Enlli. Yn yr Oesoedd Canol cyfrifid tair pererindod i Enlli yn gyfwerth ag un i Rufain. Mae tŵr adfeiliedig abaty Santes Fair yn dal i sefyll ger ffermdai’r ynys.",
   "Ymddiriedolaeth Ynys Enlli sy’n gofalu am yr ynys. Mae cychod yn hwylio o Borth Meudwy ger Aberdaron pan fo’r tywydd yn deg; gallwch fynd am y dydd neu aros yn un o fythynnod yr ynys."]),

 "treffynnon": (
  ["The story is told that in the 600s Gwenffrewi (Winefride) was struck down by Caradog when she refused him, and where her head fell a spring burst from the ground. Her uncle Saint Beuno brought her back to life, and she lived on as an abbess at Gwytherin.",
   "The well has been a place of pilgrimage since at least 1115, and it is reputed to be the oldest continually visited pilgrim site in Britain.[[cite:pl-cadw-treffynnon]] The beautiful chapel over the spring was built in the late 1400s, and pilgrims still bathe in the pool.",
   "The chapel is in Cadw’s care; the well and its small museum are run by St Winefride’s Well shrine. Basingwerk Abbey, whose monks cared for the pilgrims, is a short walk down the valley."],
  ["Adroddir i Wenffrewi, yn y 600au, gael ei tharo i lawr gan Garadog pan wrthododd hi ef, ac yn y fan lle syrthiodd ei phen tarddodd ffynnon o’r ddaear. Adferodd ei hewythr Beuno Sant hi’n fyw, a bu fyw wedyn yn abades yng Ngwytherin.",
   "Bu’r ffynnon yn gyrchfan pererinion ers o leiaf 1115, a dywedir mai hi yw’r safle pererindod hynaf ym Mhrydain a gafodd ymwelwyr yn ddi-dor.[[cite:pl-cadw-treffynnon]] Codwyd y capel hardd dros y ffynnon ar ddiwedd y 1400au, ac mae pererinion yn dal i ymdrochi yn y pwll.",
   "Mae’r capel yng ngofal Cadw; cysegrfa Ffynnon Gwenffrewi sy’n rhedeg y ffynnon a’i hamgueddfa fach. Mae Abaty Dinas Basing, y gofalai ei fynachod am y pererinion, dro byr i lawr y cwm."]),

 "eliseg": (
  ["The Pillar of Eliseg stands on an ancient burial mound near Valle Crucis. It was put up in the first half of the 800s by Cyngen, king of Powys, in memory of his great-grandfather Elisedd, who drove the English out of this part of Wales.[[cite:pl-cadw-eliseg]]",
   "Its long Latin inscription, now worn away, was copied in 1696 by Edward Lhuyd. It named the kings of Powys and traced their line back to Gwrtheyrn and to Macsen Wledig. It used the language of law and was probably meant to be read aloud, perhaps at the place where the kings of Powys were made.[[cite:pl-cadw-eliseg]]",
   "Only the round lower shaft survives, but it gave its name to the valley and to the abbey: Valle Crucis, Glyn y Groes, the Valley of the Cross. Cadw cares for it, and it is free to visit."],
  ["Saif Colofn Eliseg ar hen domen gladdu ger Glyn y Groes. Fe’i codwyd yn hanner cyntaf yr 800au gan Gyngen, brenin Powys, er cof am ei hen daid Elisedd, a yrrodd y Saeson allan o’r rhan hon o Gymru.[[cite:pl-cadw-eliseg]]",
   "Copïwyd ei harysgrif Ladin hir, sydd wedi treulio erbyn hyn, yn 1696 gan Edward Lhuyd. Enwai frenhinoedd Powys gan olrhain eu llinach yn ôl i Wrtheyrn ac i Facsen Wledig. Defnyddiai iaith y gyfraith ac roedd i’w darllen yn uchel, mae’n debyg, efallai yn y fan lle gwneid brenhinoedd Powys.[[cite:pl-cadw-eliseg]]",
   "Dim ond rhan isaf grwn y golofn sydd ar ôl, ond rhoddodd ei henw i’r cwm ac i’r abaty: Valle Crucis, Glyn y Groes. Cadw sy’n gofalu amdani, ac mae am ddim i ymweld â hi."]),

 "maenachwyfan": (
  ["Maen Achwyfan stands in a field near Whitford in Flintshire: at nearly three and a half metres, the tallest wheel-headed cross in Britain. It probably dates from the late 900s and was raised in memory of a person or event now forgotten.[[cite:pl-cadw-maenachwyfan]]",
   "Its carving of knots and plaits shows the influence of the Norse seafarers who knew this coast, side by side with the Christian art of Wales.[[cite:pl-cadw-maenachwyfan]] It is free to visit, a short walk from the lane."],
  ["Saif Maen Achwyfan mewn cae ger Chwitffordd yn Sir y Fflint: bron yn dri metr a hanner o uchder, y groes olwyn dalaf ym Mhrydain. Mae’n dyddio o ddiwedd y 900au yn ôl pob tebyg, ac fe’i codwyd er cof am berson neu ddigwyddiad sydd wedi’i anghofio.[[cite:pl-cadw-maenachwyfan]]",
   "Mae ei cherfiadau o glymau a phlethau yn dangos dylanwad morwyr Llychlyn a adwaenai’r arfordir hwn, ochr yn ochr â chelfyddyd Gristnogol Cymru.[[cite:pl-cadw-maenachwyfan]] Mae am ddim i ymweld â hi, dro byr o’r lôn."]),

 "tintern": (
  ["Tintern was founded in 1131 by Cistercian monks, who made do with timber buildings at first. In 1269 they began the great abbey church whose walls still stand, one of the finest Gothic buildings in Britain.[[cite:pl-cadw-tintern]]",
   "The abbey surrendered in 1536, in the first round of the closing of the monasteries, and slowly became a ruin.[[cite:pl-cadw-tintern]] Two hundred years later it drew poets and painters to the Wye valley: Wordsworth wrote his Lines Composed a Few Miles above Tintern Abbey in 1798, and Turner painted it.",
   "Cadw cares for the abbey; see the official page for times and prices."],
  ["Sefydlwyd Tyndyrn yn 1131 gan fynachod Sistersaidd, a fodlonai ar adeiladau pren ar y dechrau. Yn 1269 dechreuasant godi’r eglwys abaty fawr y mae ei muriau’n dal i sefyll, un o adeiladau Gothig gorau Prydain.[[cite:pl-cadw-tintern]]",
   "Ildiodd yr abaty yn 1536, yn y don gyntaf o gau’r mynachlogydd, ac aeth yn adfail yn araf.[[cite:pl-cadw-tintern]] Ddau gan mlynedd yn ddiweddarach denodd feirdd ac arlunwyr i ddyffryn Gwy: ysgrifennodd Wordsworth ei gerdd Lines Composed a Few Miles above Tintern Abbey yn 1798, a pheintiodd Turner ef.",
   "Cadw sy’n gofalu am yr abaty; gweler y dudalen swyddogol am amseroedd a phrisiau."]),

 "vallecrucis": (
  ["Valle Crucis, Glyn y Groes, was founded in 1201 by Madog ap Gruffudd Maelor, prince of northern Powys, for Cistercian monks, and it was truly Welsh from the moment it was founded. Its name, the Valley of the Cross, comes from the Pillar of Eliseg up the road.[[cite:pl-cadw-vallecrucis]]",
   "Its monks had names like Tudur and Hywel, and the families of the rulers of northern Powys were buried in its church; the grave slab of Madog himself survives.[[cite:pl-cadw-vallecrucis]] The poets loved it. They praised feasts served on silver and ale that flowed like a river, and Guto’r Glyn, one of the greatest of them, spent his last years here as the guest of Abbot Dafydd ab Ieuan.",
   "When the abbey was closed in 1537, only Tintern in Wales was richer. It has the only surviving monastic fishpond in Wales.[[cite:pl-cadw-vallecrucis]] Cadw cares for it, and it is free to visit."],
  ["Sefydlwyd Glyn y Groes yn 1201 gan Fadog ap Gruffudd Maelor, tywysog gogledd Powys, i fynachod Sistersaidd, ac roedd yn wirioneddol Gymreig o’r dechrau. Daw ei enw, Valle Crucis, Glyn y Groes, o Golofn Eliseg i fyny’r ffordd.[[cite:pl-cadw-vallecrucis]]",
   "Roedd gan ei fynachod enwau fel Tudur a Hywel, a chladdwyd teuluoedd rheolwyr gogledd Powys yn ei eglwys; mae carreg fedd Madog ei hun wedi goroesi.[[cite:pl-cadw-vallecrucis]] Carai’r beirdd y lle. Canmolent wleddoedd ar lestri arian a chwrw’n llifo fel afon, a threuliodd Guto’r Glyn, un o’r mwyaf ohonynt, ei flynyddoedd olaf yma yn westai i’r Abad Dafydd ab Ieuan.",
   "Pan gaewyd yr abaty yn 1537, dim ond Tyndyrn yng Nghymru oedd yn gyfoethocach. Yma mae’r unig bysgodlyn mynachaidd sydd wedi goroesi yng Nghymru.[[cite:pl-cadw-vallecrucis]] Cadw sy’n gofalu amdano, ac mae am ddim i ymweld ag ef."]),

 "penmon": (
  ["At Penmon, on the eastern tip of Ynys Môn looking out to Ynys Seiriol, Saint Seiriol founded a monastery in the 500s. His holy well, with its healing waters, is thought to go back to his time, though the little building over it is much later.[[cite:pl-cadw-penmon]]",
   "Welsh tradition tells of Seiriol and his friend Cybi of Holyhead meeting each week in the middle of the island. Cybi walked east in the morning and west in the evening with the sun in his face, and was called Cybi Felyn, the tanned; Seiriol walked with the sun behind him and was Seiriol Wyn, the fair.",
   "The priory ruins date mostly from the 1200s, when it became a house of Augustinian canons. Inside the church stands the Penmon Cross of the 900s, carved with frets and plaits, and nearby is a great dovecote of the 1400s.[[cite:pl-cadw-penmon]] All are free to visit."],
  ["Ym Mhenmon, ym mhen dwyreiniol Ynys Môn yn edrych allan at Ynys Seiriol, sefydlodd Seiriol Sant fynachlog yn y 500au. Credir bod ei ffynnon sanctaidd, â’i dyfroedd iachusol, yn mynd yn ôl i’w amser ef, er bod yr adeilad bach drosti yn llawer diweddarach.[[cite:pl-cadw-penmon]]",
   "Mae traddodiad Cymru yn sôn am Seiriol a’i gyfaill Cybi o Gaergybi yn cwrdd bob wythnos yng nghanol yr ynys. Cerddai Cybi tua’r dwyrain yn y bore a thua’r gorllewin gyda’r hwyr a’r haul yn ei wyneb, a’i alw’n Gybi Felyn; cerddai Seiriol a’r haul y tu ôl iddo, a’i alw’n Seiriol Wyn.",
   "Mae adfeilion y priordy’n dyddio’n bennaf o’r 1200au, pan ddaeth yn dŷ i ganoniaid Awstinaidd. Y tu mewn i’r eglwys saif Croes Penmon o’r 900au, wedi’i cherfio â phlethau, a gerllaw mae colomendy mawr o’r 1400au.[[cite:pl-cadw-penmon]] Mae’r cyfan am ddim i ymweld ag ef."]),

 "talley": (
  ["Talley lies between two lakes in the hills north of Llandeilo; its Welsh name, Talyllychau, means the head of the lakes. The Lord Rhys founded the abbey in the 1180s for the White Canons, the Premonstratensians, and it was the first and only abbey of that order in Wales.[[cite:pl-cadw-talley]] The Dictionary of Welsh Biography calls it his special and unique foundation.[[cite:pl-dwb-rhys]]",
   "The money ran short and the church was never finished as planned, but one great wall of its tower stands almost to its full height, and the footings show how ambitious it was meant to be.[[cite:pl-cadw-talley]] Cadw cares for it, and it is free to visit."],
  ["Mae Talyllychau rhwng dau lyn yn y bryniau i’r gogledd o Landeilo; ystyr yr enw yw pen y llynnoedd. Sefydlodd yr Arglwydd Rhys yr abaty yn yr 1180au i’r Canoniaid Gwyn, y Premonstratensiaid, a dyma’r cyntaf a’r unig abaty o’r urdd honno yng Nghymru.[[cite:pl-cadw-talley]] Mae’r Bywgraffiadur yn ei alw’n sefydliad arbennig ac unigryw iddo.[[cite:pl-dwb-rhys]]",
   "Aeth yr arian yn brin ac ni orffennwyd yr eglwys fel y bwriadwyd, ond mae un mur mawr o’i thŵr yn sefyll bron i’w lawn uchder, ac mae’r sylfeini’n dangos mor uchelgeisiol y bwriadwyd iddi fod.[[cite:pl-cadw-talley]] Cadw sy’n gofalu amdano, ac mae am ddim i ymweld ag ef."]),

 "basingwerk": (
  ["Basingwerk Abbey stands at the foot of the Greenfield valley below Holywell. It was founded in 1131 and later joined the Cistercians, part of a network of their abbeys across Wales; it was remodelled in the 1200s.[[cite:pl-cadw-basingwerk]]",
   "Its monks cared for the pilgrims who came to St Winefride’s Well, and the Welsh poets praised the welcome of its abbots. The oldest part is the chapter house of the 1100s, and the finest room is the monks’ dining hall.[[cite:pl-cadw-basingwerk]]",
   "Today the abbey is the start of the North Wales Pilgrim’s Way, which runs 130 miles to Enlli, the island of twenty thousand saints.[[cite:pl-cadw-basingwerk]] It is free to visit, beside the Greenfield Valley Heritage Park."],
  ["Saif Abaty Dinas Basing wrth droed Dyffryn Maes-glas islaw Treffynnon. Fe’i sefydlwyd yn 1131 ac yn ddiweddarach ymunodd â’r Sistersiaid, yn rhan o rwydwaith o’u habatai ledled Cymru; fe’i hailwampiwyd yn y 1200au.[[cite:pl-cadw-basingwerk]]",
   "Gofalai ei fynachod am y pererinion a ddeuai i Ffynnon Gwenffrewi, a chanmolai beirdd Cymru groeso ei abadau. Y rhan hynaf yw’r cabidyldy o’r 1100au, a’r ystafell orau yw ffreutur y mynachod.[[cite:pl-cadw-basingwerk]]",
   "Heddiw yr abaty yw man cychwyn Llwybr Pererinion Gogledd Cymru, sy’n rhedeg 130 milltir i Enlli, ynys yr ugain mil o saint.[[cite:pl-cadw-basingwerk]] Mae am ddim i ymweld ag ef, wrth ymyl Parc Treftadaeth Dyffryn Maes-glas."]),

 "margam": (
  ["In an old school beside the church of Margam Abbey, Cadw keeps nearly thirty carved stones and crosses. Some date from the first days of Christianity in Wales in the 500s. Several began life as milestones on Roman roads, and were later carved again to remember the local rulers.[[cite:pl-cadw-margam]]",
   "The great disc-headed and wheel crosses of the 800s and 900s are among the finest in Wales, among them the Cross of Cynfelin with its hunting scene. Upstairs are carvings from Margam Abbey itself, including a knight of the 1300s with a small dragon at the foot of his shield.[[cite:pl-cadw-margam]]",
   "The museum opens on set days in summer only; check Cadw’s page before you go. Margam Country Park, with the abbey ruins and the orangery, is next door."],
  ["Mewn hen ysgol wrth ymyl eglwys Abaty Margam, mae Cadw yn cadw bron i ddeg ar hugain o feini a chroesau cerfiedig. Mae rhai’n dyddio o ddyddiau cyntaf Cristnogaeth yng Nghymru yn y 500au. Dechreuodd sawl un fel cerrig milltir ar ffyrdd Rhufeinig, a’u cerfio eto wedyn er cof am reolwyr lleol.[[cite:pl-cadw-margam]]",
   "Mae croesau olwyn a chroesau pen disg mawr yr 800au a’r 900au ymhlith y gorau yng Nghymru, yn eu plith Croes Cynfelin â’i golygfa hela. Ar y llawr uchaf mae cerfiadau o Abaty Margam ei hun, gan gynnwys marchog o’r 1300au gyda draig fach wrth droed ei darian.[[cite:pl-cadw-margam]]",
   "Dim ond ar ddyddiau penodol yn yr haf y mae’r amgueddfa ar agor; edrychwch ar dudalen Cadw cyn mynd. Mae Parc Gwledig Margam, gydag adfeilion yr abaty a’r orendy, drws nesaf."]),

 "stnons": (
  ["On the cliffs a short walk south of St Davids, the ruin of a small chapel stands in a field above the sea. It is named after Non, mother of Dewi Sant, and Welsh tradition holds that Dewi was born here in the 500s, during a great storm.[[cite:pl-cadw-stnons]]",
   "Its few walls are of uncertain date, but the place has drawn pilgrims ever since. Beside the path is Non’s holy well, believed to have healing powers.[[cite:pl-cadw-stnons]] A later chapel to Our Lady and St Non stands nearby. The ruin is cared for by Cadw and free to visit at any time."],
  ["Ar y clogwyni, dro byr i’r de o Dyddewi, saif adfail capel bach mewn cae uwchben y môr. Fe’i henwir ar ôl Non, mam Dewi Sant, ac yn ôl traddodiad Cymru ganed Dewi yma yn y 500au, yn ystod storm fawr.[[cite:pl-cadw-stnons]]",
   "Ansicr yw oed ei ychydig furiau, ond mae’r lle wedi denu pererinion byth ers hynny. Wrth ymyl y llwybr mae ffynnon sanctaidd Non, y credir bod ganddi rym i iacháu.[[cite:pl-cadw-stnons]] Saif capel diweddarach i Fair a Non gerllaw. Cadw sy’n gofalu am yr adfail, ac mae am ddim i ymweld ag ef ar unrhyw adeg."]),

 "caergybi": (
  ["## A Roman fort",
   "Caer Gybi is a small Roman fort of the 200s on the cliff above Holyhead harbour. Its walls are remarkably well preserved, up to four metres high and a metre and a half thick, with round towers at the corners. It was probably part of a chain of coastal defences against raiders from the sea, linked with the watchtower on top of Holyhead Mountain.[[cite:pl-cadw-caergybi]]",
   "## Cybi’s church",
   "Welsh tradition holds that in the 500s Maelgwn Gwynedd gave the empty fort to Saint Cybi, who founded a monastery inside its walls. The town’s Welsh name, Caergybi, means Cybi’s fort, and St Cybi’s church still stands within the Roman walls. The fort is free to visit, in the town centre."],
  ["## Caer Rufeinig",
   "Caer Rufeinig fechan o’r 200au yw Caer Gybi, ar y clogwyn uwchben harbwr Caergybi. Mae ei muriau mewn cyflwr rhyfeddol, hyd at bedwar metr o uchder a metr a hanner o drwch, gyda thyrau crwn yn y corneli. Roedd yn rhan, mae’n debyg, o gadwyn o amddiffynfeydd arfordirol rhag ysbeilwyr o’r môr, ynghyd â’r tŵr gwylio ar ben Mynydd Twr.[[cite:pl-cadw-caergybi]]",
   "## Eglwys Cybi",
   "Yn ôl traddodiad Cymru rhoddodd Maelgwn Gwynedd y gaer wag i Gybi Sant yn y 500au, a sefydlodd ef fynachlog o fewn ei muriau. Ystyr enw’r dref yw caer Cybi, ac mae eglwys Cybi yn dal i sefyll o fewn y muriau Rhufeinig. Mae’r gaer am ddim i ymweld â hi, yng nghanol y dref."]),

 "neathabbey": (
  ["Neath Abbey was founded in 1130, and by the late 1200s it was one of the wealthiest abbeys in Wales, with some fifty monks and many more lay brothers working its lands.[[cite:pl-cadw-neathabbey]] In the 1500s the poet Lewys Morgannwg praised it as the fairest abbey in all Wales.",
   "Long after the monks left it was turned into a copper works, with furnaces and workers’ houses, and an ironworks was built next door, yet it survived. Almost the whole plan of the abbey can still be seen, and with Tintern and Llanthony its ruins are the finest monastic remains in south Wales.[[cite:pl-cadw-neathabbey]] It is free to visit."],
  ["Sefydlwyd Abaty Nedd yn 1130, ac erbyn diwedd y 1200au roedd yn un o abatai cyfoethocaf Cymru, gyda thua hanner cant o fynachod a llawer mwy o frodyr lleyg yn gweithio’i diroedd.[[cite:pl-cadw-neathabbey]] Yn y 1500au canmolodd y bardd Lewys Morgannwg ef fel yr abaty tecaf yng Nghymru gyfan.",
   "Ymhell wedi i’r mynachod adael, troed ef yn waith copr, gyda ffwrneisi a thai gweithwyr, a chodwyd gwaith haearn drws nesaf, ond goroesodd. Gellir gweld bron holl gynllun yr abaty o hyd, a chyda Thyndyrn a Llanddewi Nant Hodni ei adfeilion yw olion mynachaidd gorau de Cymru.[[cite:pl-cadw-neathabbey]] Mae am ddim i ymweld ag ef."]),

 "llanthony": (
  ["Llanthony lies deep in the Vale of Ewyas in the Black Mountains. Its full Welsh name, Llanddewi Nant Hodni, remembers a chapel of Saint David by the Honddu stream, where the knight William de Lacy gave up war to live as a hermit. By 1118 it had become a priory of Augustinian canons.[[cite:pl-cadw-llanthony]]",
   "Gerald of Wales, who knew it well, called it truly suited to the monastic life, a wilderness far from the bustle of mankind.[[cite:pl-cadw-llanthony]] The tall arches of its church still frame the hills. It was closed in 1539, and the view has changed little since. It is free to visit."],
  ["Mae Llanddewi Nant Hodni yn ddwfn yn Nyffryn Ewias yn y Mynyddoedd Duon. Mae’r enw’n cofio capel i Ddewi Sant ger nant Hodni, lle rhoddodd y marchog William de Lacy y gorau i ryfel i fyw fel meudwy. Erbyn 1118 roedd wedi dod yn briordy i ganoniaid Awstinaidd.[[cite:pl-cadw-llanthony]]",
   "Dywedodd Gerallt Gymro, a’i hadwaenai’n dda, ei fod yn wir addas i’r bywyd mynachaidd, yn anialwch ymhell o brysurdeb dynion.[[cite:pl-cadw-llanthony]] Mae bwâu tal ei eglwys yn dal i fframio’r bryniau. Caewyd ef yn 1539, ac ychydig a newidiodd yr olygfa ers hynny. Mae am ddim i ymweld ag ef."]),

 "cymer": (
  ["Cymer Abbey stands where the Mawddach and the Wnion meet, just outside Dolgellau. It was founded in 1198 by the princes of Gwynedd for Cistercian monks, one of the smaller houses of the order.[[cite:pl-cadw-cymer]] The Cistercians were farmers as well as monks, pioneers of sheep farming in the Welsh hills.",
   "The abbey suffered greatly in the wars between Wales and England in the 1200s, and its church was never finished, but substantial parts of it still stand.[[cite:pl-cadw-cymer]] It is free to visit."],
  ["Saif Abaty Cymer lle mae afon Mawddach ac afon Wnion yn cwrdd, ychydig y tu allan i Ddolgellau. Fe’i sefydlwyd yn 1198 gan dywysogion Gwynedd i fynachod Sistersaidd, un o dai lleiaf yr urdd.[[cite:pl-cadw-cymer]] Roedd y Sistersiaid yn ffermwyr yn ogystal â mynachod, arloeswyr ffermio defaid ym mryniau Cymru.",
   "Dioddefodd yr abaty’n fawr yn rhyfeloedd Cymru a Lloegr yn y 1200au, ac ni orffennwyd ei eglwys erioed, ond mae rhannau sylweddol ohoni’n dal i sefyll.[[cite:pl-cadw-cymer]] Mae am ddim i ymweld ag ef."]),

 "nanhyfer": (
  ["Nevern church, in a wooded valley below the Preseli hills, was founded by Saint Brynach in the 500s. It was a stopping place for pilgrims on their way to St Davids, and a cross carved in the rock on the path nearby is known as the Pilgrims’ Cross.",
   "In the churchyard stands the Great Cross of Nevern, some four metres tall and covered in knotwork, one of the finest carved crosses in Wales, from around the year 1000. Near the porch is the Vitalianus stone, inscribed in both Latin and ogham in the 400s or 500s, and inside the church another stone carries the name Maglocunus, son of Clutorius, in both scripts.",
   "One of the old yews in the avenue to the church weeps a red sap, and the story is told that it will bleed until a Welshman again rules Nevern castle. The church is usually open in daytime."],
  ["Sefydlwyd eglwys Nanhyfer, mewn cwm coediog islaw’r Preseli, gan Frynach Sant yn y 500au. Roedd yn fan aros i bererinion ar eu ffordd i Dyddewi, a gelwir croes a gerfiwyd yn y graig ar y llwybr gerllaw yn Groes y Pererinion.",
   "Yn y fynwent saif Croes Fawr Nanhyfer, tua phedwar metr o uchder ac wedi’i gorchuddio â chlymwaith, un o’r croesau cerfiedig gorau yng Nghymru, o tua’r flwyddyn 1000. Ger y porth mae carreg Vitalianus, ag arysgrif mewn Lladin ac ogam o’r 400au neu’r 500au, ac y tu mewn i’r eglwys mae carreg arall ag enw Maglocunus fab Clutorius yn y ddwy wyddor.",
   "Mae un o’r hen ywennod yn y rhodfa at yr eglwys yn wylo nodd coch, ac adroddir y bydd yn gwaedu nes y bydd Cymro eto’n rheoli castell Nanhyfer. Mae’r eglwys ar agor fel arfer yn ystod y dydd."]),

 "clynnog": (
  ["Saint Beuno, the great saint of north Wales in the 600s, founded a clas, a community of clergy, at Clynnog Fawr on the coast of Arfon, and he was buried here. His tomb made Clynnog one of the main stopping places for pilgrims on the road to Enlli.",
   "The church that stands today was built around 1480 to 1500, large and full of light, the finest late medieval church in Gwynedd. A passage joins it to St Beuno’s Chapel, on the site of his grave. Just outside the village is Ffynnon Beuno, his holy well. The church is usually open in daytime."],
  ["Sefydlodd Beuno Sant, sant mawr gogledd Cymru yn y 600au, glas, cymuned o glerigwyr, yng Nghlynnog Fawr ar arfordir Arfon, ac fe’i claddwyd yma. Gwnaeth ei fedd Glynnog yn un o brif fannau aros pererinion ar y ffordd i Enlli.",
   "Codwyd yr eglwys bresennol tua 1480 i 1500, yn fawr ac yn llawn goleuni, yr eglwys orau o ddiwedd yr Oesoedd Canol yng Ngwynedd. Mae rhodfa’n ei chysylltu â Chapel Beuno, ar safle ei fedd. Ychydig y tu allan i’r pentref mae Ffynnon Beuno, ei ffynnon sanctaidd. Mae’r eglwys ar agor fel arfer yn ystod y dydd."]),

 "pennantmelangell": (
  ["At the head of the Tanat valley in the Berwyn mountains stands the little church of Pennant Melangell. The story is told that Melangell, a king’s daughter from Ireland, lived here alone in prayer for fifteen years. One day Brochwel Ysgithrog, king of Powys, was hunting, and his hounds chased a hare into a thicket. There he found Melangell at prayer with the hare safe under the hem of her dress, and the hounds would not go near. Moved, he gave her the valley as a place of refuge for ever.",
   "Her shrine, carved in the 1100s, is the oldest surviving Romanesque shrine in northern Europe; it was pieced together again from fragments in the 1950s and restored once more in 1991. For centuries no one in the parish would kill a hare, and hares are still called Melangell’s lambs. The church is open daily, a peaceful place at the end of a long lane."],
  ["Ym mhen dyffryn Tanat ym mynyddoedd y Berwyn saif eglwys fach Pennant Melangell. Adroddir i Felangell, merch i frenin o Iwerddon, fyw yma ar ei phen ei hun mewn gweddi am bymtheng mlynedd. Un diwrnod roedd Brochwel Ysgithrog, brenin Powys, yn hela, ac erlidiodd ei gŵn ysgyfarnog i lwyn. Yno cafodd Felangell yn gweddïo a’r ysgyfarnog yn ddiogel dan odre ei gwisg, ac nid âi’r cŵn yn agos. Wedi’i gyffwrdd, rhoddodd y cwm iddi yn noddfa am byth.",
   "Ei chysegrfa, a gerfiwyd yn y 1100au, yw’r gysegrfa Romanésg hynaf sydd wedi goroesi yng ngogledd Ewrop; fe’i hailosodwyd o ddarnau yn y 1950au a’i hadfer eto yn 1991. Am ganrifoedd ni laddai neb yn y plwyf ysgyfarnog, a gelwir ysgyfarnogod o hyd yn ŵyn Melangell. Mae’r eglwys ar agor bob dydd, yn lle tawel ym mhen lôn hir."]),

 "llanddewibrefi": (
  ["Llanddewi Brefi lies in the Teifi valley below the hills of Ceredigion. In the 500s, the story goes, the bishops and clergy of Wales met here in the great synod of Brefi. The crowd was so large that no one could hear the speakers, until Dewi rose to preach and the ground beneath him lifted into a hill, so that all could see and hear him.",
   "The church of St David stands on that hill, a place of worship since at least the 600s. Bishop Thomas Bek of St Davids made it a college of priests in 1287, and stones from the old church and from a Roman fort nearby are built into it. The church is usually open in daytime."],
  ["Mae Llanddewi Brefi yn nyffryn Teifi islaw bryniau Ceredigion. Yn y 500au, yn ôl y stori, cyfarfu esgobion a chlerigwyr Cymru yma yn synod fawr Brefi. Roedd y dyrfa mor fawr fel na allai neb glywed y siaradwyr, nes i Ddewi godi i bregethu a’r tir dano’n codi’n fryn, fel y gallai pawb ei weld a’i glywed.",
   "Saif eglwys Dewi ar y bryn hwnnw, man addoli ers o leiaf y 600au. Gwnaeth yr Esgob Thomas Bek o Dyddewi hi’n goleg o offeiriaid yn 1287, ac mae cerrig o’r hen eglwys ac o gaer Rufeinig gerllaw wedi’u codi i mewn iddi. Mae’r eglwys ar agor fel arfer yn ystod y dydd."]),

 "llancarfan": (
  ["Llancarfan, in a quiet valley of the Vale of Glamorgan, is the site of Saint Cadog’s monastery of the 500s, famed for its learning. Cadog, son of King Gwynllyw and Gwladys, was one of the greatest of the Welsh saints, and Welsh tradition holds that Gildas taught and wrote here. In the 1100s Caradog of Llancarfan wrote lives of the saints here.",
   "In 2008, under layers of whitewash in St Cadoc’s church, workmen found medieval wall paintings, among them a great Saint George, one of only three in the churches of Wales. They were fully uncovered by 2013. The church is usually open in daytime."],
  ["Llancarfan, mewn cwm tawel ym Mro Morgannwg, yw safle mynachlog Cadog Sant o’r 500au, a oedd yn enwog am ei dysg. Roedd Cadog, mab y Brenin Gwynllyw a Gwladys, yn un o’r mwyaf o saint Cymru, ac yn ôl traddodiad Cymru bu Gildas yn dysgu ac yn ysgrifennu yma. Yn y 1100au ysgrifennodd Caradog o Lancarfan fucheddau’r saint yma.",
   "Yn 2008, dan haenau o wyngalch yn eglwys Cadog, daeth gweithwyr o hyd i baentiadau wal canoloesol, yn eu plith San Siôr mawr, un o ddim ond tri yn eglwysi Cymru. Datgelwyd hwy’n llawn erbyn 2013. Mae’r eglwys ar agor fel arfer yn ystod y dydd."]),

 "llanbadarn": (
  ["Saint Padarn founded a church at Llanbadarn Fawr in the early 500s, and it became one of the leading clasau, communities of learned clergy, of early Wales.",
   "In the 1000s Sulien, twice bishop of St Davids, made Llanbadarn a home of scholarship. His son Rhygyfarch wrote here the Life of Saint David, around 1090, and the beautiful Psalter of Rhygyfarch was made here around 1079. In the 1300s Dafydd ap Gwilym wrote his poem The Girls of Llanbadarn, complaining that not one of them would look at him in church.",
   "The church that stands today was rebuilt in the 1200s, and two carved stone crosses of the 900s and 1000s stand inside. It is usually open in daytime."],
  ["Sefydlodd Padarn Sant eglwys yn Llanbadarn Fawr ar ddechrau’r 500au, a daeth yn un o brif glasau, cymunedau o glerigwyr dysgedig, Cymru gynnar.",
   "Yn yr 1000au gwnaeth Sulien, esgob Tyddewi ddwywaith, Lanbadarn yn gartref dysg. Ysgrifennodd ei fab Rhygyfarch Fuchedd Dewi Sant yma tua 1090, a gwnaed Sallwyr hardd Rhygyfarch yma tua 1079. Yn y 1300au ysgrifennodd Dafydd ap Gwilym ei gerdd Merched Llanbadarn, yn cwyno na edrychai’r un ohonynt arno yn yr eglwys.",
   "Ailgodwyd yr eglwys bresennol yn y 1200au, ac mae dwy groes garreg gerfiedig o’r 900au a’r 1000au y tu mewn iddi. Mae ar agor fel arfer yn ystod y dydd."]),

 "bangor": (
  ["Saint Deiniol founded a monastery at Bangor around 530, on land given by Maelgwn Gwynedd, and he is said to have been consecrated its first bishop. The word bangor itself means a wattled fence, the kind that ringed an early monastery. Christians have worshipped on this site ever since.",
   "Gruffudd ap Cynan, who won back Gwynedd, was buried by the high altar in 1137, and his son Owain Gwynedd was laid beside him. The oldest parts of the present cathedral date from the 1120s; the nave was rebuilt in the 1300s and the tower finished in 1532. It is usually open to visitors in daytime."],
  ["Sefydlodd Deiniol Sant fynachlog ym Mangor tua 530, ar dir a roddwyd gan Faelgwn Gwynedd, a dywedir iddo gael ei gysegru’n esgob cyntaf yno. Ystyr y gair bangor yw clawdd plethedig, y math a amgylchynai fynachlog gynnar. Mae Cristnogion wedi addoli ar y safle hwn byth ers hynny.",
   "Claddwyd Gruffudd ap Cynan, a enillodd Wynedd yn ôl, ger yr allor fawr yn 1137, a gosodwyd ei fab Owain Gwynedd wrth ei ymyl. Mae rhannau hynaf yr eglwys gadeiriol bresennol yn dyddio o’r 1120au; ailgodwyd corff yr eglwys yn y 1300au a gorffennwyd y tŵr yn 1532. Mae ar agor i ymwelwyr fel arfer yn ystod y dydd."]),

 "llandaf": (
  ["Llandaff Cathedral stands in a hollow by the River Taf in north Cardiff, dedicated to Saints Peter and Paul and to three Welsh saints: Dyfrig, Teilo and Euddogwy. The Book of Llandaf, written in the 1100s, gathers the charters and lives of these saints, and Welsh tradition, as the Book tells it, holds that King Lleurwg sent to Rome in the 100s for teachers of the faith, and that the first church here grew from his time.",
   "The present cathedral was begun in 1120 by Bishop Urban. On 2 January 1941 a German parachute mine blew the roof off the nave; it was rebuilt and back in use by 1958, with Jacob Epstein’s great figure of Christ in Majesty raised above the nave on a concrete arch. It is open daily."],
  ["Saif Eglwys Gadeiriol Llandaf mewn pant ger afon Taf yng ngogledd Caerdydd, wedi’i chysegru i Bedr a Phaul ac i dri sant o Gymru: Dyfrig, Teilo ac Euddogwy. Mae Llyfr Llandaf, a ysgrifennwyd yn y 1100au, yn casglu siarteri a bucheddau’r saint hyn, ac mae traddodiad Cymru, fel yr adroddir yn y Llyfr, yn dal i’r Brenin Lleurwg anfon i Rufain yn y 100au am athrawon y ffydd, ac i’r eglwys gyntaf yma dyfu o’i amser ef.",
   "Dechreuwyd yr eglwys gadeiriol bresennol yn 1120 gan yr Esgob Urban. Ar 2 Ionawr 1941 chwythodd ffrwydryn parasiwt Almaenig do corff yr eglwys i ffwrdd; fe’i hailgodwyd ac roedd yn cael ei defnyddio eto erbyn 1958, gyda ffigwr mawr Jacob Epstein o Grist mewn Mawrhydi wedi’i godi uwchben corff yr eglwys ar fwa concrit. Mae ar agor bob dydd."]),

 "llanelwy": (
  ["St Asaph, Llanelwy, by the River Elwy in Denbighshire, has one of the oldest bishoprics in Wales. Welsh tradition holds that Saint Cyndeyrn (Kentigern) founded a monastery here in the 500s and left it to his pupil Asaph, after whom the town is named in English.",
   "Its cathedral, the smallest ancient cathedral in Britain, holds a special place in the story of the Welsh language. William Morgan, who translated the whole Bible into Welsh in 1588, was bishop here from 1601 to 1604. Outside stands the Translators’ Memorial of 1888, honouring him and the others who gave Wales its Bible. The cathedral is open daily."],
  ["Mae gan Lanelwy, ger afon Elwy yn Sir Ddinbych, un o esgobaethau hynaf Cymru. Yn ôl traddodiad Cymru sefydlodd Cyndeyrn Sant fynachlog yma yn y 500au a’i gadael i’w ddisgybl Asa, y caiff y dref ei henw Saesneg ar ei ôl.",
   "Mae gan ei heglwys gadeiriol, yr eglwys gadeiriol hynafol leiaf ym Mhrydain, le arbennig yn hanes yr iaith Gymraeg. Roedd William Morgan, a gyfieithodd y Beibl cyfan i’r Gymraeg yn 1588, yn esgob yma o 1601 hyd 1604. Y tu allan saif Cofeb y Cyfieithwyr o 1888, sy’n ei anrhydeddu ef a’r lleill a roddodd ei Beibl i Gymru. Mae’r eglwys gadeiriol ar agor bob dydd."]),

 "carewcross": (
  ["Carew Cross stands beside the road at the entrance to Carew Castle in Pembrokeshire, more than four metres tall and carved with knots and plaits. It is believed to be the memorial of a fallen Welsh king.[[cite:pl-cadw-carewcross]]",
   "Its Latin inscription reads ‘the cross of Margiteut son of Etguin’: Maredudd ab Edwin, a descendant of the lawgiver Hywel Dda, who ruled Deheubarth and died in battle in 1035.[[cite:pl-cadw-carewcross]] Its shape inspired Cadw’s own badge. It is free to see at any time."],
  ["Saif Croes Caeriw wrth ymyl y ffordd wrth fynedfa Castell Caeriw yn Sir Benfro, dros bedwar metr o uchder ac wedi’i cherfio â chlymau a phlethau. Credir mai cofeb brenin o Gymro a syrthiodd mewn brwydr yw hi.[[cite:pl-cadw-carewcross]]",
   "Mae ei harysgrif Ladin yn darllen ‘croes Margiteut fab Etguin’: Maredudd ab Edwin, disgynnydd Hywel Dda y deddfwr, a reolai Ddeheubarth ac a fu farw mewn brwydr yn 1035.[[cite:pl-cadw-carewcross]] Ei siâp a ysbrydolodd fathodyn Cadw ei hun. Mae am ddim i’w gweld ar unrhyw adeg."]),
})

PEOPLE.update({
 "strataflorida": ["yr-arglwydd-rhys", "llywelyn-fawr", "dafydd-ap-llywelyn", "dafydd-ap-gwilym"],
 "llanilltud": ["illtud", "samson", "gildas", "dewi-sant"],
 "enlli": ["cadfan", "dyfrig", "beuno"],
 "treffynnon": ["gwenfrewi", "beuno"],
 "eliseg": ["elisedd", "cyngen", "macsen-wledig", "edward-lhuyd"],
 "vallecrucis": ["guto-r-glyn", "elisedd"],
 "penmon": ["seiriol", "cybi"],
 "talley": ["yr-arglwydd-rhys"],
 "basingwerk": ["gwenfrewi"],
 "stnons": ["non", "dewi-sant"],
 "caergybi": ["cybi", "maelgwn-gwynedd", "seiriol"],
 "llanthony": ["gerallt-gymro", "dewi-sant"],
 "nanhyfer": ["brynach", "dewi-sant"],
 "clynnog": ["beuno", "gwenfrewi"],
 "pennantmelangell": ["melangell", "brochwel-ysgithrog"],
 "llanddewibrefi": ["dewi-sant"],
 "llancarfan": ["cadog", "gwynllyw", "gwladys", "gildas"],
 "llanbadarn": ["padarn", "sulien", "rhygyfarch", "dafydd-ap-gwilym"],
 "bangor": ["deiniol", "maelgwn-gwynedd", "gruffudd-ap-cynan", "owain-gwynedd"],
 "llandaf": ["dyfrig", "teilo", "euddogwy", "lleurwg"],
 "llanelwy": ["cyndeyrn", "william-morgan"],
 "carewcross": ["hywel-dda"],
})

LINKS.update({
 "eliseg": [("kings-powys.html", "The kings of Powys", "Brenhinoedd Powys")],
 "treffynnon": [("legend-gwenffrewi.html", "The legend of Gwenffrewi", "Chwedl Gwenffrewi")],
 "llanilltud": [("story-learning.html", "The oldest centre of learning", "Y ganolfan ddysg hynaf")],
})

CITES.update(dict([
 _cadw("pl-cadw-strataflorida", "Strata Florida Abbey", "Abaty Ystrad Fflur", "strata-florida-abbey",
       "Cadw’s page: on the banks of the Teifi since 1184; soon the most famous church in Wales after St Davids; resting place of generations of Welsh princes, the ‘Westminster Abbey of Wales’; Dafydd ap Gwilym said to lie under a yew in the churchyard.",
       "Tudalen Cadw: ar lannau Teifi ers 1184; buan yr eglwys enwocaf yng Nghymru ar ôl Tyddewi; gorweddfan cenedlaethau o dywysogion; ‘Abaty Westminster Cymru’; dywedir bod Dafydd ap Gwilym dan ywen yn y fynwent."),
 _cadw("pl-cadw-vallecrucis", "Valle Crucis Abbey", "Abaty Glyn y Groes", "valle-crucis-abbey",
       "Cadw’s page: founded in 1201 by Prince Madog ap Gruffydd, truly Welsh from the start; named after the Pillar of Eliseg; feasts praised by poets; only Tintern richer in 1537; the only surviving monastic fishpond in Wales.",
       "Tudalen Cadw: sefydlwyd yn 1201 gan y Tywysog Madog ap Gruffudd, yn Gymreig o’r dechrau; enwyd ar ôl Colofn Eliseg; gwleddoedd a ganmolwyd gan feirdd; dim ond Tyndyrn yn gyfoethocach yn 1537; yr unig bysgodlyn mynachaidd sydd ar ôl yng Nghymru."),
 _cadw("pl-cadw-penmon", "Penmon Priory, Cross and St Seiriol’s Well", "Priordy, Croes a Ffynnon Seiriol, Penmon", "penmon-priory-cross-and-st-seiriols-well",
       "Cadw’s page: a monastery founded by St Seiriol in the 500s; his holy well; priory ruins of the 1200s; the Penmon Cross of the 900s; the dovecote of the 1400s.",
       "Tudalen Cadw: mynachlog a sefydlwyd gan Seiriol yn y 500au; ei ffynnon sanctaidd; adfeilion priordy o’r 1200au; Croes Penmon o’r 900au; colomendy o’r 1400au."),
 _cadw("pl-cadw-talley", "Talley Abbey", "Abaty Talyllychau", "talley-abbey",
       "Cadw’s page: founded in the 1180s by Rhys ap Gruffydd, the Lord Rhys, the first and only Premonstratensian abbey in Wales; never completed; the tower stands almost to full height.",
       "Tudalen Cadw: sefydlwyd yn yr 1180au gan Rys ap Gruffudd, yr Arglwydd Rhys, yr abaty Premonstratensaidd cyntaf ac unig yng Nghymru; ni orffennwyd; mae’r tŵr bron yn ei lawn uchder."),
 _cadw("pl-cadw-basingwerk", "Basingwerk Abbey", "Abaty Dinas Basing", "basingwerk-abbey",
       "Cadw’s page: founded in 1131, part of the Cistercian network in Wales, remodelled in the 1200s; the chapter house of the 1100s and the monks’ dining hall; start of the North Wales Pilgrim’s Way to Bardsey.",
       "Tudalen Cadw: sefydlwyd yn 1131, yn rhan o rwydwaith y Sistersiaid yng Nghymru, ailwampiwyd yn y 1200au; cabidyldy’r 1100au a ffreutur y mynachod; man cychwyn Llwybr Pererinion Gogledd Cymru i Enlli."),
 _cadw("pl-cadw-margam", "Margam Stones Museum", "Amgueddfa Meini Margam", "margam-stones-museum",
       "Cadw’s page: nearly 30 inscribed stones and crosses, some from the 500s, some first used as Roman milestones; disc-headed and wheel crosses of the 800s and 900s, the Cross of Cynfelin; a knight of the 1300s.",
       "Tudalen Cadw: bron i 30 o feini a chroesau ag arysgrifau, rhai o’r 500au, rhai’n gerrig milltir Rhufeinig yn gyntaf; croesau pen disg ac olwyn o’r 800au a’r 900au, Croes Cynfelin; marchog o’r 1300au."),
 _cadw("pl-cadw-stnons", "St Non’s Chapel", "Capel Non", "st-nons-chapel",
       "Cadw’s page: said to be the birthplace of St David in the 500s, named after his mother St Non; walls of uncertain date; still a place of pilgrimage, with a holy well.",
       "Tudalen Cadw: dywedir mai yma y ganed Dewi Sant yn y 500au, ac fe’i henwir ar ôl ei fam Non; muriau o oed ansicr; yn dal yn gyrchfan pererinion, gyda ffynnon sanctaidd."),
 _cadw("pl-cadw-treffynnon", "St Winefride’s Chapel and Well", "Capel a Ffynnon Gwenffrewi", "st-winefrides-chapel-and-well",
       "Cadw’s page: a place of pilgrimage since at least 1115; the spring rises where St Beuno brought Winefride back to life; the chapel dates from the late 1400s; reputedly the oldest continually visited pilgrim site in Britain.",
       "Tudalen Cadw: cyrchfan pererinion ers o leiaf 1115; mae’r ffynnon yn tarddu lle’r adferodd Beuno Wenffrewi’n fyw; mae’r capel o ddiwedd y 1400au; dywedir mai dyma’r safle pererindod hynaf ym Mhrydain a gafodd ymwelwyr yn ddi-dor."),
 _cadw("pl-cadw-eliseg", "Eliseg’s Pillar", "Colofn Eliseg", "elisegs-pillar",
       "Cadw’s page: raised in the first half of the 800s by Cyngen in memory of his great-grandfather Eliseg, who drove the English out of this part of Wales; the inscription named the rulers of Powys and was probably read aloud; it gave Valle Crucis its name.",
       "Tudalen Cadw: codwyd yn hanner cyntaf yr 800au gan Gyngen er cof am ei hen daid Eliseg, a yrrodd y Saeson allan o’r rhan hon o Gymru; enwai’r arysgrif reolwyr Powys ac roedd i’w darllen yn uchel; rhoddodd ei enw i Lyn y Groes."),
 _cadw("pl-cadw-maenachwyfan", "Maen Achwyfan Cross", "Croes Maen Achwyfan", "maen-achwyfan-cross",
       "Cadw’s page: probably late 900s, made in commemoration of a person or event; its design heavily influenced by Viking seafarers on this coast.",
       "Tudalen Cadw: diwedd y 900au yn ôl pob tebyg, er cof am berson neu ddigwyddiad; ei chynllun dan ddylanwad trwm morwyr Llychlyn ar yr arfordir hwn."),
 _cadw("pl-cadw-tintern", "Tintern Abbey", "Abaty Tyndyrn", "tintern-abbey",
       "Cadw’s page: founded in 1131 by Cistercian monks; the new abbey church begun in 1269; surrendered in 1536 in the first round of the dissolution.",
       "Tudalen Cadw: sefydlwyd yn 1131 gan fynachod Sistersaidd; dechreuwyd yr eglwys abaty newydd yn 1269; ildiodd yn 1536 yn y don gyntaf o ddiddymu’r mynachlogydd."),
 _cadw("pl-cadw-caergybi", "Caer Gybi Roman Fort", "Caer Rufeinig Caergybi", "caer-gybi-roman-fort",
       "Cadw’s page: a fort of the 200s, part of a coastal network of defences, perhaps linked to the watchtower on Holyhead Mountain; walls up to 4 m high and 1.5 m thick, with four corner towers.",
       "Tudalen Cadw: caer o’r 200au, yn rhan o rwydwaith o amddiffynfeydd arfordirol, efallai’n gysylltiedig â’r tŵr gwylio ar Fynydd Twr; muriau hyd at 4 m o uchder a 1.5 m o drwch, gyda phedwar tŵr cornel."),
 _cadw("pl-cadw-neathabbey", "Neath Abbey", "Abaty Nedd", "neath-abbey",
       "Cadw’s page: founded in 1130; one of Wales’s wealthiest abbeys by the late 1200s, with about 50 monks; later a copper smelting works; with Llanthony and Tintern the most important monastic remains in south Wales.",
       "Tudalen Cadw: sefydlwyd yn 1130; un o abatai cyfoethocaf Cymru erbyn diwedd y 1200au, gyda thua 50 o fynachod; gwaith toddi copr yn ddiweddarach; gyda Llanddewi Nant Hodni a Thyndyrn, yr olion mynachaidd pwysicaf yn ne Cymru."),
 _cadw("pl-cadw-llanthony", "Llanthony Priory", "Priordy Llanddewi Nant Hodni", "llanthony-priory",
       "Cadw’s page: William de Lacy founded a hermitage here; a priory of Augustinian canons by 1118; Gerald of Wales called it truly suited to the monastic life; suppressed in 1539.",
       "Tudalen Cadw: sefydlodd William de Lacy feudwyfa yma; priordy i ganoniaid Awstinaidd erbyn 1118; dywedodd Gerallt Gymro ei fod yn wir addas i’r bywyd mynachaidd; diddymwyd yn 1539."),
 _cadw("pl-cadw-cymer", "Cymer Abbey", "Abaty Cymer", "cymer-abbey",
       "Cadw’s page: founded in 1198, one of the lesser Cistercian houses; suffered greatly in the wars between Wales and England in the 1200s; substantial remains of the church survive.",
       "Tudalen Cadw: sefydlwyd yn 1198, un o dai lleiaf y Sistersiaid; dioddefodd yn fawr yn rhyfeloedd Cymru a Lloegr yn y 1200au; mae rhannau sylweddol o’r eglwys wedi goroesi."),
 _cadw("pl-cadw-carewcross", "Carew Cross", "Croes Caeriw", "carew-cross",
       "Cadw’s page: believed to be the memorial of a fallen Welsh king; inscribed ‘the cross of Margiteut son of Etguin’, Maredudd, descendant of Hywel Dda, who ruled Deheubarth and died in battle in 1035; it inspired the Cadw logo.",
       "Tudalen Cadw: credir mai cofeb brenin o Gymro a syrthiodd mewn brwydr yw hi; arysgrif ‘croes Margiteut fab Etguin’, Maredudd, disgynnydd Hywel Dda, a reolai Ddeheubarth ac a fu farw mewn brwydr yn 1035; ysbrydolodd logo Cadw."),
]))


def _wiki(key, title, slug, note_en, note_cy):
    return key, dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia, drawing on Cadw’s listing and the Coflein record", "Wikipedia, yn seiliedig ar restriad Cadw a chofnod Coflein"),
                     note=(note_en, note_cy), url="https://en.wikipedia.org/wiki/" + slug, lang="en")


CITES.update(dict([
 _wiki("pl-wiki-clynnog", "St Beuno’s Church, Clynnog Fawr", "St_Beuno%27s_Church,_Clynnog_Fawr",
       "Beuno founded a clas on the site and was buried there; the chancel and transepts c. 1480 to 1486, the nave c. 1500; St Beuno’s Chapel joined to the church; Ffynnon Beuno near the village.",
       "Sefydlodd Beuno glas ar y safle a’i gladdu yno; y gangell a’r croesfreichiau tua 1480 i 1486, corff yr eglwys tua 1500; Capel Beuno ynghlwm wrth yr eglwys; Ffynnon Beuno ger y pentref."),
 _wiki("pl-wiki-melangell", "Pennant Melangell", "Pennant_Melangell",
       "Melangell and the hare under her hem, and Prince Brochwel’s gift of the land; the shrine of c. 1160 to 1170, the oldest surviving Romanesque shrine in northern Europe; rebuilt in 1958 and restored in 1991.",
       "Melangell a’r ysgyfarnog dan ei gwisg, a rhodd Brochwel o’r tir; y gysegrfa o tua 1160 i 1170, y gysegrfa Romanésg hynaf sydd wedi goroesi yng ngogledd Ewrop; ailgodwyd yn 1958 a’i hadfer yn 1991."),
 _wiki("pl-wiki-brefi", "Llanddewi Brefi", "Llanddewi_Brefi",
       "The synod of Brefi in the 500s, when the ground rose under David so that all could hear him; worship on the site since the 600s; Bishop Thomas Bek’s collegiate church; Roman stones from the nearby fort.",
       "Synod Brefi yn y 500au, pan gododd y tir dan Ddewi fel y gallai pawb ei glywed; addoli ar y safle ers y 600au; eglwys golegol yr Esgob Thomas Bek; cerrig Rhufeinig o’r gaer gerllaw."),
 _wiki("pl-wiki-llancarfan", "Llancarfan", "Llancarfan",
       "The site of St Cadoc’s 6th-century clas, famed for its learning; medieval wall paintings found under whitewash in 2008, including one of only three depictions of St George in Welsh churches, uncovered by 2013.",
       "Safle clas Cadog o’r chweched ganrif, a oedd yn enwog am ei dysg; paentiadau wal canoloesol a gafwyd dan wyngalch yn 2008, gan gynnwys un o ddim ond tri llun o San Siôr yn eglwysi Cymru, wedi’u datgelu erbyn 2013."),
 _wiki("pl-wiki-llanbadarn", "St Padarn’s Church, Llanbadarn Fawr", "St_Padarn%27s_Church,_Llanbadarn_Fawr",
       "Founded in the early 500s, probably by Padarn; one of the leading clasau of early Wales; Sulien and his son Rhygyfarch, who wrote the Life of St David; the Psalter made here c. 1079; two carved crosses; rebuilt in the 1200s.",
       "Sefydlwyd ar ddechrau’r 500au, gan Badarn yn ôl pob tebyg; un o brif glasau Cymru gynnar; Sulien a’i fab Rhygyfarch, awdur Buchedd Dewi; y Sallwyr a wnaed yma tua 1079; dwy groes gerfiedig; ailgodwyd yn y 1200au."),
 _wiki("pl-wiki-bangor", "Bangor Cathedral", "Bangor_Cathedral",
       "Deiniol’s monastery of about 530 on land given by Maelgwn Gwynedd; Gruffudd ap Cynan buried by the high altar in 1137 and Owain Gwynedd beside him; building from the 1120s, nave of the 1300s, tower 1532.",
       "Mynachlog Deiniol tua 530 ar dir a roddwyd gan Faelgwn Gwynedd; claddwyd Gruffudd ap Cynan ger yr allor fawr yn 1137 ac Owain Gwynedd wrth ei ymyl; adeiladu o’r 1120au, corff yr eglwys o’r 1300au, y tŵr 1532."),
 _wiki("pl-wiki-llandaf", "Llandaff Cathedral", "Llandaff_Cathedral",
       "Dedicated to Saints Peter and Paul and to Dyfrig, Teilo and Euddogwy; the Book of Llandaf of the 1100s; begun under Bishop Urban in 1120; the parachute mine of 2 January 1941; Epstein’s Christ in Majesty; back in use in 1958.",
       "Wedi’i chysegru i Bedr a Phaul ac i Ddyfrig, Teilo ac Euddogwy; Llyfr Llandaf o’r 1100au; dechreuwyd dan yr Esgob Urban yn 1120; ffrwydryn parasiwt 2 Ionawr 1941; Crist mewn Mawrhydi gan Epstein; yn ôl mewn defnydd yn 1958."),
]))

# ======================================================================================================
# Batch 3: Roman forts and towns, hillforts and the tombs of the first farmers
# ======================================================================================================
NEW += [
 # ---------- Roman Wales ----------
 P("ygaer", "Y Gaer, Brecon", "Y Gaer, Aberhonddu", "roman", 51.95647, -3.45170, "c. AD 75", "arches", "Y_Gaer",
   "One of the largest Roman forts inland in Wales, at a crossroads of Roman roads in the Usk valley west of Brecon. Its stone walls still stand up to three metres high.",
   "Un o gaerau Rhufeinig mwyaf mewndirol Cymru, ar groesffordd ffyrdd Rhufeinig yn nyffryn Wysg i’r gorllewin o Aberhonddu. Mae ei muriau cerrig yn dal i sefyll hyd at dri metr o uchder."),
 P("tomenymur", "Tomen y Mur", "Tomen y Mur", "roman", 52.948, -3.930, "AD 78", "arches", "Tomen_y_Mur",
   "A Roman fort high on the moors above Trawsfynydd, with its own small amphitheatre and parade ground. In the Fourth Branch of the Mabinogi it is Mur Castell, the court of Ardudwy.",
   "Caer Rufeinig yn uchel ar y rhostir uwchben Trawsfynydd, gyda’i hamffitheatr fach ei hun a’i maes parêd. Ym Mhedwaredd Gainc y Mabinogi hi yw Mur Castell, llys Ardudwy."),
 P("moridunum", "Moridunum, Carmarthen", "Moridunum, Caerfyrddin", "roman", 51.862, -4.297, "c. AD 75", "arches", "Moridunum_(Carmarthen)",
   "The Roman town of the Demetae, the people of the south-west, under today’s Carmarthen. Its amphitheatre, uncovered in 1968, is one of only seven left in Britain.",
   "Tref Rufeinig y Demetae, pobl y de-orllewin, dan Gaerfyrddin heddiw. Mae ei hamffitheatr, a ddatgelwyd yn 1968, yn un o ddim ond saith sydd ar ôl ym Mhrydain."),
 P("dinlligwy", "Din Lligwy", "Din Lligwy", "roman", 53.350, -4.259, "AD 200s–300s", "stone", "Din_Lligwy",
   "A walled farming village of the late Roman years on Ynys Môn, with round houses and workshops among the trees. A Neolithic tomb and a medieval chapel stand close by.",
   "Pentref ffermio caerog o flynyddoedd olaf y Rhufeiniaid ar Ynys Môn, gyda thai crwn a gweithdai ymysg y coed. Mae siambr gladdu Neolithig a chapel canoloesol gerllaw."),
 # ---------- hillforts ----------
 P("llanmelin", "Llanmelin Wood hillfort", "Bryngaer Coed Llanmelin", "ancient", 51.62908, -2.77981, "Iron Age", "mtn", "Llanmelin",
   "The Iron Age stronghold of the Silures above Caerwent. It seems to have been left around AD 75, just as the Roman town of Venta Silurum was built below.",
   "Cadarnle’r Silwriaid o Oes yr Haearn uwchben Caer-went. Ymddengys iddo gael ei adael tua OC 75, yr union adeg y codwyd tref Rufeinig Venta Silurum islaw."),
 P("caerytwr", "Caer y Twr, Holyhead Mountain", "Caer y Twr, Mynydd Twr", "ancient", 53.313, -4.675, "Iron Age", "mtn", "Caer_y_Twr",
   "An Iron Age fort on the summit of Holyhead Mountain, its ramparts still three metres high, with the base of a Roman watchtower inside looking out over the Irish Sea.",
   "Caer o Oes yr Haearn ar gopa Mynydd Twr, Caergybi, a’i rhagfuriau’n dal yn dri metr o uchder, gyda sylfaen gwylfa Rufeinig y tu mewn yn edrych dros Fôr Iwerddon."),
 P("tymawr", "Holyhead Mountain hut circles", "Cytiau Gwyddelod Tŷ Mawr", "ancient", 53.30459, -4.68557, "prehistoric", "stone", "Ty_Mawr_Hut_Circles",
   "A farming village on the slopes of Holyhead Mountain near South Stack. About twenty of its round stone houses survive, used by many generations of the same community.",
   "Pentref ffermio ar lethrau Mynydd Twr ger Ynys Lawd. Mae tua ugain o’i dai cerrig crwn wedi goroesi, a ddefnyddiwyd gan genedlaethau lawer o’r un gymuned."),
 P("caerdrewyn", "Caer Drewyn", "Caer Drewyn", "ancient", 52.991, -3.366, "c. 500 BC", "mtn", "Caer_Drewyn",
   "A great stone-walled hillfort above Corwen. Tradition holds that Owain Gwynedd camped here in 1165, and that Owain Glyndŵr gathered his men here in 1400.",
   "Bryngaer fawr â mur cerrig uwchben Corwen. Yn ôl traddodiad gwersyllodd Owain Gwynedd yma yn 1165, a chasglodd Owain Glyndŵr ei wŷr yma yn 1400."),
 # ---------- tombs of the first farmers ----------
 P("barclodiad", "Barclodiad y Gawres", "Barclodiad y Gawres", "ancient", 53.207, -4.503, "c. 3000 BC", "dolmen", "Barclodiad_y_Gawres",
   "The Giantess’s Apronful, a passage tomb on the cliffs of Ynys Môn whose stones are carved with zig-zags and spirals, one of only two tombs in Britain with such art.",
   "Barclodiad y Gawres, siambr gladdu ar glogwyni Ynys Môn y mae ei cherrig wedi’u cerfio â igam-ogamau a throellau, un o ddim ond dwy siambr ym Mhrydain â chelf o’r fath."),
 P("tinkinswood", "Tinkinswood burial chamber", "Siambr gladdu Tinkinswood", "ancient", 51.452, -3.308, "c. 3800 BC", "dolmen", "Tinkinswood",
   "A Neolithic tomb in the Vale of Glamorgan whose capstone weighs about forty tons. The bones of more than fifty people were found inside.",
   "Siambr gladdu Neolithig ym Mro Morgannwg y mae ei maen capan yn pwyso tua deugain tunnell. Cafwyd esgyrn mwy na hanner cant o bobl y tu mewn."),
 P("maenceti", "Maen Ceti, Arthur’s Stone", "Maen Ceti", "ancient", 51.594, -4.180, "c. 3000 BC", "dolmen", "Arthur%27s_Stone,_Gower",
   "A Neolithic tomb with a huge capstone on the ridge of Cefn Bryn in Gower. The old story says Arthur threw the stone here from Llanelli.",
   "Siambr gladdu Neolithig â maen capan anferth ar gefnen Cefn Bryn ym Mro Gŵyr. Mae’r hen stori’n dweud mai Arthur a daflodd y maen yma o Lanelli."),
 P("parclebreos", "Parc le Breos burial chamber", "Siambr gladdu Parc le Breos", "ancient", 51.58819, -4.11277, "c. 3700 BC", "dolmen", "Parc_le_Breos_Cwm",
   "A long cairn in a wooded valley in Gower, found in 1869 by men digging for road stone. The bones of at least forty people lay in its chambers.",
   "Carnedd hir mewn cwm coediog ym Mro Gŵyr, a gafwyd yn 1869 gan weithwyr yn cloddio am gerrig ffordd. Gorweddai esgyrn o leiaf deugain o bobl yn ei siambrau."),
 P("carregsamson", "Carreg Samson", "Carreg Samson", "ancient", 51.960, -5.135, "c. 3000 BC", "dolmen", "Carreg_Samson",
   "A dolmen on the Pembrokeshire coast near Abercastle. Its great capstone rests on three of six uprights, and tradition says Saint Samson set it there with his little finger.",
   "Cromlech ar arfordir Penfro ger Abercastell. Mae ei maen capan mawr yn gorffwys ar dri o chwe maen unionsyth, ac yn ôl traddodiad gosododd Samson Sant ef yno â’i fys bach."),
]


def _src(key, short, t, by, url, note_en, note_cy):
    return key, dict(short=short, t=t, by=by, note=(note_en, note_cy), url=url, lang="en")


LONG.update({
 # ---------- Roman Wales: fuller pages ----------
 "caerleon": (
  ["## Isca, the fortress of the Second Legion",
   "Caerllion on the Usk was Isca, one of only three permanent legionary fortresses in Roman Britain.[[cite:pl-cadw-caerleon]] It was the home of the Second Augustan Legion for some two hundred years. From here the legion held the Silures, who had fought Rome longer than almost any people in Britain.",
   "Here you can still see the fortress baths, whose open-air swimming pool once held more than 80,000 gallons of water; the amphitheatre, the most complete in Britain, with room for about 6,000; and the soldiers’ barracks, the only legionary barracks still on view anywhere in Europe.[[cite:pl-cadw-caerleon]]",
   "## Arthur’s city",
   "Caerleon was never forgotten. Gerald of Wales saw its great walls, baths and palaces still standing in 1188, and Welsh tradition holds that Arthur held court here: the three Welsh romances of Owain, Peredur and Gereint all begin with Arthur at Caerllion ar Wysg. Gildas tells of Julius and Aaron, martyred in the City of the Legions, among the first Christian martyrs of Britain.",
   "## Visiting",
   "Cadw cares for the baths, the amphitheatre and the barracks. The National Roman Legion Museum next door, part of Amgueddfa Cymru, is free and holds the finds from the fortress."],
  ["## Isca, caer yr Ail Leng",
   "Caerllion ar Wysg oedd Isca, un o ddim ond tair caer barhaol i leng ym Mhrydain Rufeinig.[[cite:pl-cadw-caerleon]] Hi oedd cartref yr Ail Leng Awgwstaidd am ryw ddau gan mlynedd. Oddi yma daliai’r lleng y Silwriaid, a ymladdodd yn erbyn Rhufain yn hwy na bron neb ym Mhrydain.",
   "Yma gallwch weld o hyd faddonau’r gaer, y daliai eu pwll nofio awyr agored fwy nag 80,000 galwyn o ddŵr; yr amffitheatr, yr un fwyaf cyflawn ym Mhrydain, gyda lle i tua 6,000; a barics y milwyr, yr unig farics lleng sydd i’w gweld yn unman yn Ewrop.[[cite:pl-cadw-caerleon]]",
   "## Dinas Arthur",
   "Ni anghofiwyd Caerllion erioed. Gwelodd Gerallt Gymro ei muriau mawr, ei baddonau a’i phlastai’n dal i sefyll yn 1188, ac yn ôl traddodiad Cymru cynhaliai Arthur ei lys yma: mae tair rhamant Gymraeg Owain, Peredur a Geraint i gyd yn dechrau gydag Arthur yng Nghaerllion ar Wysg. Mae Gildas yn sôn am Iwl ac Aaron, a ferthyrwyd yn Ninas y Llengoedd, ymysg merthyron Cristnogol cyntaf Prydain.",
   "## Ymweld",
   "Cadw sy’n gofalu am y baddonau, yr amffitheatr a’r barics. Mae Amgueddfa Lleng Rufeinig Cymru drws nesaf, rhan o Amgueddfa Cymru, am ddim ac yn cadw’r darganfyddiadau o’r gaer."]),

 "caerwent": (
  ["## The town of the Silures",
   "Venta Silurum, the market town of the Silures, was laid out around AD 75 to 80 on a neat grid of streets, with a forum and basilica, public baths and a Romano-British temple.[[cite:pl-cadw-caerwent]] The Silures had held out against Rome for a generation; here their leaders became the council of their own self-governing town.",
   "Its walls still stand up to five metres high, among the finest town walls left anywhere in Roman Britain.[[cite:pl-cadw-caerwent]] The people seem to have come down from their old stronghold at Llanmelin Wood, on the hill above, which was left at about the time the town was built.[[cite:pl-cadw-llanmelin]]",
   "## Visiting",
   "Cadw cares for the walls, the forum, the temple and the houses, which lie among the homes of the village today. Entry is free."],
  ["## Tref y Silwriaid",
   "Gosodwyd Venta Silurum, tref farchnad y Silwriaid, tua OC 75 i 80 ar batrwm grid taclus o strydoedd, gyda fforwm a basilica, baddonau cyhoeddus a theml Rufeinig-Brydeinig.[[cite:pl-cadw-caerwent]] Roedd y Silwriaid wedi dal eu tir yn erbyn Rhufain am genhedlaeth; yma daeth eu harweinwyr yn gyngor ar eu tref hunanlywodraethol eu hunain.",
   "Mae ei muriau’n dal i sefyll hyd at bum metr o uchder, ymysg y muriau tref gorau sydd ar ôl yn unman ym Mhrydain Rufeinig.[[cite:pl-cadw-caerwent]] Ymddengys i’r bobl ddod i lawr o’u hen gadarnle yng Nghoed Llanmelin ar y bryn uwchben, a adawyd tua’r adeg y codwyd y dref.[[cite:pl-cadw-llanmelin]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y muriau, y fforwm, y deml a’r tai, sydd ymysg cartrefi’r pentref heddiw. Mae mynediad am ddim."]),

 "segontium": (
  ["## The fort at the mouth of the Seiont",
   "Agricola founded Segontium in AD 77, after a rising of the Ordovices, for a regiment of about a thousand auxiliary soldiers. Roman roads joined it to Chester and Caerleon, and it guarded the way to Ynys Môn.[[cite:pl-cadw-segontium]]",
   "Coins show that the Romans stayed until about AD 394, longer than at any other fort in Wales, and in its last years it helped guard the coast against raiders from Ireland.[[cite:pl-cadw-segontium]]",
   "## Macsen’s dream",
   "In the Dream of Macsen Wledig, the emperor dreams of a maiden in a fort at the mouth of the river Seiont, and crosses the world to find her.[[cite:pl-cadw-segontium]] She is Elen, and Welsh tradition remembers her as Elen Luyddog, Elen of the Hosts, who made the roads of Wales.",
   "## Visiting",
   "Cadw cares for the fort, on the hill above Caernarfon. Entry is free."],
  ["## Y gaer wrth aber Seiont",
   "Sefydlodd Agricola Segontium yn OC 77, ar ôl gwrthryfel yr Ordoficiaid, ar gyfer catrawd o tua mil o filwyr cynorthwyol. Cysylltai ffyrdd Rhufeinig hi â Chaer a Chaerllion, a gwarchodai’r ffordd i Ynys Môn.[[cite:pl-cadw-segontium]]",
   "Mae darnau arian yn dangos i’r Rhufeiniaid aros tan tua OC 394, yn hwy nag yn unrhyw gaer arall yng Nghymru, ac yn ei blynyddoedd olaf helpodd i warchod yr arfordir rhag ysbeilwyr o Iwerddon.[[cite:pl-cadw-segontium]]",
   "## Breuddwyd Macsen",
   "Ym Mreuddwyd Macsen Wledig, mae’r ymerawdwr yn breuddwydio am forwyn mewn caer wrth aber afon Seiont, ac yn croesi’r byd i’w chael.[[cite:pl-cadw-segontium]] Elen yw hi, a chofia traddodiad Cymru amdani fel Elen Luyddog, a wnaeth ffyrdd Cymru.",
   "## Ymweld",
   "Cadw sy’n gofalu am y gaer, ar y bryn uwchben Caernarfon. Mae mynediad am ddim."]),

 "dolaucothi": (
  ["## Britain’s only known Roman gold mine",
   "At Dolaucothi, by Pumsaint in the hills of Carmarthenshire, gold was mined at least two thousand years ago. It is the only Roman gold mine known in Britain.[[cite:pl-nt-dolaucothi]] A Roman fort stood at Pumsaint below; it was dug in the 1980s and 1990s, and its finds are shown on the site.[[cite:pl-nt-dolaucothi]]",
   "Mining came back in Victorian times and went on until just before the Second World War, in the 1930s.[[cite:pl-nt-dolaucothi]]",
   "## Visiting",
   "The National Trust cares for the mines. You can walk into a floodlit Roman tunnel, take a guided tour underground, pan for gold and walk the estate. The mine closes in winter, while the woodland walks stay open."],
  ["## Yr unig gloddfa aur Rufeinig hysbys ym Mhrydain",
   "Yn Nolaucothi, ger Pumsaint ym mryniau Sir Gaerfyrddin, cloddiwyd am aur o leiaf ddwy fil o flynyddoedd yn ôl. Dyma’r unig gloddfa aur Rufeinig y gwyddys amdani ym Mhrydain.[[cite:pl-nt-dolaucothi]] Safai caer Rufeinig ym Mhumsaint islaw; cloddiwyd hi yn yr 1980au a’r 1990au, a dangosir ei darganfyddiadau ar y safle.[[cite:pl-nt-dolaucothi]]",
   "Daeth y cloddio’n ôl yn oes Victoria a pharhau tan ychydig cyn yr Ail Ryfel Byd, yn y 1930au.[[cite:pl-nt-dolaucothi]]",
   "## Ymweld",
   "Yr Ymddiriedolaeth Genedlaethol sy’n gofalu am y cloddfeydd. Gallwch gerdded i mewn i dwnnel Rhufeinig dan olau, mynd ar daith dywys dan ddaear, chwilio am aur a cherdded yr ystad. Mae’r gloddfa ar gau yn y gaeaf, ond mae’r llwybrau coed ar agor."]),

 "ygaer": (
  ["## A fort at the crossroads",
   "Y Gaer was built around AD 75 where two great Roman roads met in the Usk valley, and it was one of the largest Roman forts inland in Wales.[[cite:pl-cadw-ygaer]] Its garrison was a cavalry regiment raised among the Vettones of Spain, up to 500 horsemen. The Second Legion from Caerleon rebuilt it in stone in the 100s.",
   "Its walls still stand nearly three metres high in places, with gateways, corner towers, a guardhouse, a granary and a heated bathhouse.[[cite:pl-cadw-ygaer]] Mortimer Wheeler dug here in the 1920s, and some of its stone may have gone into Brecon Castle after 1093.",
   "## Visiting",
   "Cadw cares for the fort, which lies on a working farm west of Brecon. There is no car park; reach it on foot along the lane."],
  ["## Caer ar y groesffordd",
   "Codwyd Y Gaer tua OC 75 lle cyfarfyddai dwy ffordd Rufeinig fawr yn nyffryn Wysg, ac roedd yn un o gaerau Rhufeinig mwyaf mewndirol Cymru.[[cite:pl-cadw-ygaer]] Ei gwarchodlu oedd catrawd o farchogion a godwyd ymysg y Vettones yn Sbaen, hyd at 500 o farchogion. Ailgododd yr Ail Leng o Gaerllion hi mewn carreg yn y 100au.",
   "Mae ei muriau’n dal bron yn dri metr o uchder mewn mannau, gyda phyrth, tyrau cornel, gwarchodfa, ysgubor a baddondy wedi’i gynhesu.[[cite:pl-cadw-ygaer]] Bu Mortimer Wheeler yn cloddio yma yn yr 1920au, ac efallai i rai o’i cherrig fynd i Gastell Aberhonddu ar ôl 1093.",
   "## Ymweld",
   "Cadw sy’n gofalu am y gaer, sydd ar fferm weithiol i’r gorllewin o Aberhonddu. Nid oes maes parcio; cerddwch ati ar hyd y lôn."]),

 "tomenymur": (
  ["## A fort on the moors",
   "Tomen y Mur was built in AD 78 during Agricola’s campaign in the north. It was first of earth and timber, then rebuilt in stone for about 500 infantry, and left around AD 140. Here Sarn Helen met the road from Segontium to Caer Gai.[[cite:pl-cf-tomenymur]]",
   "Around it you can trace a small military amphitheatre, rare in Britain, and a levelled parade ground.[[cite:pl-cf-tomenymur]] The mound that gives the place its name, the Tomen, is a Norman motte raised on the fort’s western rampart, perhaps by William Rufus in 1095.",
   "## Mur Castell",
   "In the Fourth Branch of the Mabinogi this is Mur Castell, the court of Ardudwy, where Lleu Llaw Gyffes lived with Blodeuwedd, the woman made of flowers.",
   "## Visiting",
   "A one-mile waymarked walk with information panels starts from a small car park on a lane off the A487.[[cite:pl-cf-tomenymur]] The land is open, with sheep grazing, and the views reach across to the mountains of Eryri."],
  ["## Caer ar y rhos",
   "Codwyd Tomen y Mur yn OC 78 yn ystod ymgyrch Agricola yn y gogledd. Roedd o bridd a phren i ddechrau, yna ailgodwyd hi mewn carreg ar gyfer tua 500 o filwyr traed, a’i gadael tua OC 140. Yma cyfarfyddai Sarn Helen â’r ffordd o Segontium i Gaer Gai.[[cite:pl-cf-tomenymur]]",
   "O’i chwmpas gallwch olrhain amffitheatr filwrol fach, sy’n brin ym Mhrydain, a maes parêd wedi’i lefelu.[[cite:pl-cf-tomenymur]] Twmpath Normanaidd ar ragfur gorllewinol y gaer yw’r domen sy’n rhoi ei henw i’r lle, efallai gan Wiliam Rufus yn 1095.",
   "## Mur Castell",
   "Ym Mhedwaredd Gainc y Mabinogi dyma Fur Castell, llys Ardudwy, lle bu Lleu Llaw Gyffes yn byw gyda Blodeuwedd, y wraig a wnaed o flodau.",
   "## Ymweld",
   "Mae taith gerdded filltir ag arwyddion a phaneli gwybodaeth yn dechrau o faes parcio bach ar lôn oddi ar yr A487.[[cite:pl-cf-tomenymur]] Mae’r tir yn agored, gyda defaid yn pori, ac mae’r golygfeydd yn cyrraedd mynyddoedd Eryri."]),

 "moridunum": (
  ["## The town of the Demetae",
   "Moridunum was the chief town of the Demetae, the people of the south-west. A fort was built here about AD 75, perhaps in place of a hillfort on Merlin’s Hill, and around 120 the town took over, with a grid of streets, public baths, and later a bank, a ditch and a stone wall.",
   "Its amphitheatre, east of the old town, was dug in 1968. It is one of only seven Roman amphitheatres left in Britain, and far larger than a town of its size would seem to need.",
   "## Caerfyrddin",
   "The Welsh name Caerfyrddin adds caer, fort, to the old Roman name. Welsh tradition holds that this is Myrddin’s fort, and that Myrddin was born here.",
   "## Visiting",
   "The amphitheatre is a grassy hollow beside Priory Street, open at any time. Carmarthenshire Museum at Abergwili holds finds from the Roman town."],
  ["## Tref y Demetae",
   "Moridunum oedd prif dref y Demetae, pobl y de-orllewin. Codwyd caer yma tua OC 75, efallai yn lle bryngaer ar Fryn Myrddin, a thua 120 cymerodd y dref ei lle, gyda grid o strydoedd, baddonau cyhoeddus, ac yn ddiweddarach clawdd, ffos a mur cerrig.",
   "Cloddiwyd ei hamffitheatr, i’r dwyrain o’r hen dref, yn 1968. Mae’n un o ddim ond saith amffitheatr Rufeinig sydd ar ôl ym Mhrydain, ac yn llawer mwy nag y byddai tref o’i maint fel petai ei angen.",
   "## Caerfyrddin",
   "Mae’r enw Cymraeg Caerfyrddin yn ychwanegu caer at yr hen enw Rhufeinig. Yn ôl traddodiad Cymru, caer Myrddin yw hon, ac yma y ganed Myrddin.",
   "## Ymweld",
   "Pant glaswelltog ger Heol y Prior yw’r amffitheatr, ar agor unrhyw adeg. Mae Amgueddfa Sir Gaerfyrddin yn Abergwili yn cadw darganfyddiadau o’r dref Rufeinig."]),

 "dinlligwy": (
  ["## A village of the late Roman years",
   "Din Lligwy covers more than a quarter of a football pitch, within a stone wall: two round houses and several rectangular buildings, probably barns and workshops. Coins, pottery and glass date it to the 200s and 300s, and traces outside the wall suggest people lived here from the Iron Age.[[cite:pl-cadw-dinlligwy]]",
   "It was a farming community, and the wall probably kept in livestock rather than keeping out enemies.[[cite:pl-cadw-dinlligwy]] Here the Britons of Môn went on living their own lives while Rome ruled at Segontium across the strait.",
   "## Three ages in one walk",
   "A few minutes away stand the roofless medieval chapel of Capel Lligwy and the Lligwy burial chamber, with its enormous capstone.[[cite:pl-cadw-dinlligwy]]",
   "## Visiting",
   "Cadw cares for all three; entry is free. They lie off the A5025, about a mile north of Llanallgo."],
  ["## Pentref o flynyddoedd olaf y Rhufeiniaid",
   "Mae Din Lligwy’n gorchuddio mwy na chwarter cae pêl-droed, o fewn mur cerrig: dau dŷ crwn a sawl adeilad petryal, ysguboriau a gweithdai yn ôl pob tebyg. Mae darnau arian, crochenwaith a gwydr yn ei ddyddio i’r 200au a’r 300au, ac mae olion y tu allan i’r mur yn awgrymu bod pobl yn byw yma o Oes yr Haearn.[[cite:pl-cadw-dinlligwy]]",
   "Cymuned ffermio oedd hi, a chadw da byw i mewn yn hytrach na chadw gelynion allan oedd gwaith y mur yn ôl pob tebyg.[[cite:pl-cadw-dinlligwy]] Yma aeth Brythoniaid Môn ymlaen â’u bywydau eu hunain tra rheolai Rhufain yn Segontium dros y Fenai.",
   "## Tair oes mewn un daith",
   "Ychydig funudau i ffwrdd saif Capel Lligwy, capel canoloesol heb do, a siambr gladdu Lligwy, â’i maen capan anferth.[[cite:pl-cadw-dinlligwy]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y tri; mae mynediad am ddim. Maen nhw oddi ar yr A5025, tua milltir i’r gogledd o Lanallgo."]),

 # ---------- hillforts ----------
 "trerceiri": (
  ["## The town of the giants",
   "Tre’r Ceiri, the town of the giants, stands 450 metres up on Yr Eifl above the Llŷn coast. It was first built around 200 BC, but most finds date from AD 150 to 400: the Britons of Llŷn went on living here all through the Roman years.",
   "Inside walls that still stand up to four metres high are the ruins of about 150 stone houses, which once had roofs of turf. In Roman times it may have been home to as many as 400 people.",
   "## Visiting",
   "A steep path climbs from the road between Llanaelhaearn and Llithfaen. Keep to the paths and don’t move any stones: the walls are fragile."],
  ["## Tref y cewri",
   "Saif Tre’r Ceiri 450 metr i fyny ar Yr Eifl uwchben arfordir Llŷn. Fe’i codwyd gyntaf tua 200 CC, ond mae’r rhan fwyaf o’r darganfyddiadau’n dyddio o OC 150 i 400: aeth Brythoniaid Llŷn ymlaen i fyw yma drwy holl flynyddoedd y Rhufeiniaid.",
   "O fewn muriau sy’n dal hyd at bedwar metr o uchder mae adfeilion tua 150 o dai cerrig, a fu unwaith â thoeau tywyrch. Yn oes y Rhufeiniaid efallai i gynifer â 400 o bobl fyw yma.",
   "## Ymweld",
   "Mae llwybr serth yn dringo o’r ffordd rhwng Llanaelhaearn a Llithfaen. Cadwch at y llwybrau a pheidiwch â symud cerrig: mae’r muriau’n fregus."]),

 "castellhenllys": (
  ["## A village of the Demetae",
   "Castell Henllys is one of the most thoroughly dug and studied Iron Age sites in Britain. Archaeologists and volunteers have rebuilt its roundhouses on the very spot where they stood two thousand years ago, using the same kinds of materials.[[cite:pl-pcnp-henllys]]",
   "The people who lived here were the Demetae, the Britons of the south-west, before, during and after the Roman conquest.[[cite:pl-pcnp-henllys]]",
   "## Visiting",
   "The Pembrokeshire Coast National Park Authority owns and runs the village. There is an entry charge, and costumed guides bring the Iron Age to life."],
  ["## Pentref y Demetae",
   "Mae Castell Henllys yn un o’r safleoedd Oes yr Haearn a gloddiwyd ac a astudiwyd fwyaf trylwyr ym Mhrydain. Mae archaeolegwyr a gwirfoddolwyr wedi ailgodi ei thai crwn ar yr union fan lle safent ddwy fil o flynyddoedd yn ôl, gan ddefnyddio’r un math o ddeunyddiau.[[cite:pl-pcnp-henllys]]",
   "Y Demetae, Brythoniaid y de-orllewin, oedd yn byw yma, cyn, yn ystod ac ar ôl y goresgyniad Rhufeinig.[[cite:pl-pcnp-henllys]]",
   "## Ymweld",
   "Awdurdod Parc Cenedlaethol Arfordir Penfro sy’n berchen ar y pentref ac yn ei redeg. Mae tâl mynediad, ac mae tywyswyr mewn gwisg yn dod ag Oes yr Haearn yn fyw."]),

 "llanmelin": (
  ["## The stronghold of the Silures",
   "Llanmelin was built by Britons in the Iron Age, before the Romans came. Digging found that its people lived in round houses of timber and mud, kept livestock, made pottery, smelted copper and carved red deer antler.[[cite:pl-cadw-llanmelin]]",
   "The fort seems to have been left around AD 75, just when the Roman town of Caerwent was founded below. Its people may have moved down to become the townsfolk of Venta Silurum, the market town of the Silures.[[cite:pl-cadw-llanmelin]]",
   "## Visiting",
   "Cadw cares for the earthworks in the wood: a main camp, an annexe and an outpost about 250 metres away. Entry is free, in daylight hours.[[cite:pl-cadw-llanmelin]]"],
  ["## Cadarnle’r Silwriaid",
   "Codwyd Llanmelin gan Frythoniaid yn Oes yr Haearn, cyn i’r Rhufeiniaid ddod. Dangosodd cloddio fod ei phobl yn byw mewn tai crwn o bren a llaid, yn cadw da byw, yn gwneud crochenwaith, yn mwyndoddi copr ac yn cerfio cyrn carw coch.[[cite:pl-cadw-llanmelin]]",
   "Ymddengys i’r gaer gael ei gadael tua OC 75, yr union adeg y sefydlwyd tref Rufeinig Caer-went islaw. Efallai i’w phobl symud i lawr i fod yn drigolion Venta Silurum, tref farchnad y Silwriaid.[[cite:pl-cadw-llanmelin]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y cloddiau yn y coed: prif wersyll, atodiad a gwylfa tua 250 metr i ffwrdd. Mae mynediad am ddim, yng ngolau dydd.[[cite:pl-cadw-llanmelin]]"]),

 "caerytwr": (
  ["## A fort on the edge of Wales",
   "Caer y Twr encloses some seventeen acres on the summit of Holyhead Mountain, with ramparts that still stand three metres high and up to four metres thick.[[cite:pl-cadw-caerytwr]]",
   "The only building inside is a later Roman watchtower and signal station, which may have worked with the fort of Caer Gybi below to watch the Irish Sea.[[cite:pl-cadw-caerytwr]]",
   "## Visiting",
   "Cadw cares for it; it is free and open in daylight. Paths climb from the South Stack road, and the round houses of Tŷ Mawr are on the slopes below.[[cite:pl-cadw-tymawr]]"],
  ["## Caer ar ymyl Cymru",
   "Mae Caer y Twr yn amgáu rhyw ddwy erw ar bymtheg ar gopa Mynydd Twr, gyda rhagfuriau sy’n dal yn dri metr o uchder a hyd at bedwar metr o drwch.[[cite:pl-cadw-caerytwr]]",
   "Yr unig adeilad y tu mewn yw gwylfa a gorsaf signal Rufeinig ddiweddarach, a allai fod wedi cydweithio â chaer Caergybi islaw i wylio Môr Iwerddon.[[cite:pl-cadw-caerytwr]]",
   "## Ymweld",
   "Cadw sy’n gofalu amdani; mae am ddim ac ar agor yng ngolau dydd. Mae llwybrau’n dringo o ffordd Ynys Lawd, ac mae tai crwn Tŷ Mawr ar y llethrau islaw.[[cite:pl-cadw-tymawr]]"]),

 "tymawr": (
  ["## A village by South Stack",
   "On the slopes of Holyhead Mountain about twenty round houses survive of a village that once had perhaps fifty. They were built of stone with tall thatched roofs, and some still show divisions inside, storage places, stone benches and basins.[[cite:pl-cadw-tymawr]]",
   "Roman coins and pottery were found here, and the village was once thought to be Roman; it is now known to be older, a farming village used by many generations.[[cite:pl-cadw-tymawr]]",
   "## Visiting",
   "Cadw cares for the huts; entry is free. They are beside the road to South Stack, and Caer y Twr is on the summit above.[[cite:pl-cadw-tymawr]]"],
  ["## Pentref ger Ynys Lawd",
   "Ar lethrau Mynydd Twr mae tua ugain o dai crwn wedi goroesi o bentref a fu unwaith â hanner cant efallai. Fe’u codwyd o gerrig gyda thoeau gwellt uchel, ac mae rhai’n dal i ddangos rhaniadau y tu mewn, mannau storio, meinciau a basnau cerrig.[[cite:pl-cadw-tymawr]]",
   "Cafwyd darnau arian a chrochenwaith Rhufeinig yma, a chredid unwaith mai Rhufeinig oedd y pentref; gwyddys yn awr ei fod yn hŷn, yn bentref ffermio a ddefnyddiwyd gan genedlaethau lawer.[[cite:pl-cadw-tymawr]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y cytiau; mae mynediad am ddim. Maen nhw ger y ffordd i Ynys Lawd, ac mae Caer y Twr ar y copa uwchben.[[cite:pl-cadw-tymawr]]"]),

 "caerdrewyn": (
  ["## A fort of the Iron Age",
   "Caer Drewyn is an Iron Age hillfort of about 500 BC on a spur above Corwen, between Llangollen and Corwen. It covers about three hectares, and its later dry-stone wall may once have stood some four and a half metres high.",
   "## Two Owains",
   "It stayed a stronghold long after the Iron Age. Tradition holds that Owain Gwynedd held the fort in 1165, when Henry II came against Wales and was turned back on the Berwyn, and that in 1400, after his followers proclaimed him Prince of Wales at Glyndyfrdwy, Owain Glyndŵr gathered his men here.",
   "## Visiting",
   "The fort is on farmland above the Dee, north of Corwen. Keep to the public paths."],
  ["## Caer o Oes yr Haearn",
   "Bryngaer o Oes yr Haearn tua 500 CC yw Caer Drewyn, ar ysgwydd o fryn uwchben Corwen, rhwng Llangollen a Chorwen. Mae’n gorchuddio tua thri hectar, ac efallai i’w mur sych diweddarach sefyll unwaith ryw bedwar metr a hanner o uchder.",
   "## Dau Owain",
   "Arhosodd yn gadarnle ymhell ar ôl Oes yr Haearn. Yn ôl traddodiad daliai Owain Gwynedd y gaer yn 1165, pan ddaeth Harri II yn erbyn Cymru a chael ei droi’n ôl ar y Berwyn, ac yn 1400, ar ôl i’w ddilynwyr ei gyhoeddi’n Dywysog Cymru yng Nglyndyfrdwy, casglodd Owain Glyndŵr ei wŷr yma.",
   "## Ymweld",
   "Mae’r gaer ar dir fferm uwchben afon Dyfrdwy, i’r gogledd o Gorwen. Cadwch at y llwybrau cyhoeddus."]),

 # ---------- tombs and treasures ----------
 "brynceliddu": (
  ["## The tomb of the longest day",
   "Bryn Celli Ddu began as a henge, a bank and ditch around a circle of stones, in the Neolithic. Later a chambered tomb was built in its place, under a mound up to 26 metres across.[[cite:pl-cadw-brynceliddu]]",
   "A long, narrow passage leads to an eight-sided chamber, where human bones, arrowheads and carved stones have been found. At sunrise on midsummer’s day, shafts of light shine straight down the passage into the chamber.[[cite:pl-cadw-brynceliddu]]",
   "## Visiting",
   "Cadw cares for the tomb, a short walk from the lane near Llanddaniel Fab. Entry is free."],
  ["## Siambr y dydd hwyaf",
   "Dechreuodd Bryn Celli Ddu fel hengor, clawdd a ffos o amgylch cylch o gerrig, yn yr oes Neolithig. Yn ddiweddarach codwyd siambr gladdu yn ei le, dan dwmpath hyd at 26 metr ar draws.[[cite:pl-cadw-brynceliddu]]",
   "Mae cyntedd hir, cul yn arwain at siambr wyth ochr, lle cafwyd esgyrn dynol, pennau saethau a cherrig cerfiedig. Ar godiad haul ar ddydd hirddydd haf, mae pelydrau o oleuni’n disgleirio’n syth i lawr y cyntedd i’r siambr.[[cite:pl-cadw-brynceliddu]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y siambr, ychydig gamau o’r lôn ger Llanddaniel Fab. Mae mynediad am ddim."]),

 "pentreifan": (
  ["## Five thousand years on three stones",
   "Pentre Ifan has stood for more than five thousand years. Its capstone, about five metres long, rests on three upright stones; once the whole frame was covered by a mound of earth.[[cite:pl-cadw-pentreifan]]",
   "It looks out over the Preseli Hills, the mountains whose bluestones were carried to Stonehenge.",
   "## Visiting",
   "Cadw cares for it; entry is free. It is near Nevern, a short walk from the lane."],
  ["## Pum mil o flynyddoedd ar dri maen",
   "Mae Pentre Ifan wedi sefyll am fwy na phum mil o flynyddoedd. Mae ei faen capan, tua phum metr o hyd, yn gorffwys ar dri maen unionsyth; unwaith roedd y fframwaith cyfan dan dwmpath o bridd.[[cite:pl-cadw-pentreifan]]",
   "Mae’n edrych dros y Preseli, y mynyddoedd y cludwyd eu cerrig gleision i Gôr y Cewri.",
   "## Ymweld",
   "Cadw sy’n gofalu amdano; mae mynediad am ddim. Mae ger Nanhyfer, ychydig gamau o’r lôn."]),

 "barclodiad": (
  ["## The Giantess’s Apronful",
   "Under a great mound on the headland above Porth Trecastell, a passage seven metres long leads to a cross-shaped chamber. Five of its stones are carved with zig-zags and spirals.[[cite:pl-cadw-barclodiad]]",
   "Carvings like these are found at the great tombs of Ireland, and the only other tomb in Britain with such art is Bryn Celli Ddu, a few miles away.[[cite:pl-cadw-barclodiad]] The farmers of Môn and Ireland shared one sea and one way of honouring their dead.",
   "## Visiting",
   "Cadw cares for the tomb; it is free, and you can see it from outside all year. Cadw runs guided tours inside on set summer days. Park at Porth Trecastell and take the coast path, with care where the cliff is eroding.[[cite:pl-cadw-barclodiad]]"],
  ["## Barclodiad y Gawres",
   "Dan dwmpath mawr ar y pentir uwchben Porth Trecastell, mae cyntedd saith metr o hyd yn arwain at siambr ar ffurf croes. Mae pump o’i cherrig wedi’u cerfio â igam-ogamau a throellau.[[cite:pl-cadw-barclodiad]]",
   "Ceir cerfiadau fel hyn yn siambrau mawr Iwerddon, a’r unig siambr arall ym Mhrydain â chelf o’r fath yw Bryn Celli Ddu, ychydig filltiroedd i ffwrdd.[[cite:pl-cadw-barclodiad]] Rhannai ffermwyr Môn ac Iwerddon un môr ac un ffordd o anrhydeddu eu meirw.",
   "## Ymweld",
   "Cadw sy’n gofalu am y siambr; mae am ddim, a gallwch ei gweld o’r tu allan drwy’r flwyddyn. Mae Cadw’n cynnal teithiau tywys y tu mewn ar ddyddiau penodol yn yr haf. Parciwch ym Mhorth Trecastell a dilyn llwybr yr arfordir, yn ofalus lle mae’r clogwyn yn erydu.[[cite:pl-cadw-barclodiad]]"]),

 "tinkinswood": (
  ["## A capstone of forty tons",
   "The capstone of Tinkinswood is about seven metres long and weighs some forty tons, as much as a loaded lorry; at least 200 people would have been needed to raise it.[[cite:pl-cadw-tinkinswood]] Digging found the remains of more than fifty people, with broken pottery and flint tools.[[cite:pl-cadw-tinkinswood]]",
   "## A night at the stones",
   "The old story says that whoever spends the night here on May Eve, St John’s Eve or Midwinter Eve will die, go mad, or become a poet.[[cite:pl-cadw-tinkinswood]]",
   "## Visiting",
   "Cadw cares for the tomb, near St Nicholas in the Vale of Glamorgan; entry is free. St Lythans burial chamber is a short drive away."],
  ["## Maen capan deugain tunnell",
   "Mae maen capan Tinkinswood tua saith metr o hyd ac yn pwyso rhyw ddeugain tunnell, cymaint â lori lawn; byddai angen o leiaf 200 o bobl i’w godi.[[cite:pl-cadw-tinkinswood]] Cafwyd gweddillion mwy na hanner cant o bobl, gyda chrochenwaith toredig ac offer fflint.[[cite:pl-cadw-tinkinswood]]",
   "## Noson wrth y meini",
   "Mae’r hen stori’n dweud y bydd pwy bynnag a dreulia’r nos yma ar Nos Galan Mai, Noswyl Ifan neu Nos Ganol Gaeaf yn marw, yn mynd yn wallgof, neu’n dod yn fardd.[[cite:pl-cadw-tinkinswood]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y siambr, ger Sain Nicolas ym Mro Morgannwg; mae mynediad am ddim. Mae siambr gladdu Llwyneliddon daith fer i ffwrdd."]),

 "maenceti": (
  ["## Arthur’s Stone",
   "Maen Ceti is a Neolithic burial chamber just north of the summit of Cefn Bryn, the long ridge at the heart of Gower. Its English name, Arthur’s Stone, comes from the old story that Arthur threw the great stone here from Llanelli, across the estuary.",
   "It is a scheduled monument, protected by Cadw.[[cite:pl-aubrey-maenceti]]",
   "## Visiting",
   "The stone is on open common land, a short walk north from the Reynoldston road across Cefn Bryn, with views over the Loughor estuary."],
  ["## Maen Ceti",
   "Siambr gladdu Neolithig ychydig i’r gogledd o gopa Cefn Bryn, y gefnen hir yng nghanol Gŵyr, yw Maen Ceti. Daw ei enw Saesneg, Arthur’s Stone, o’r hen stori mai Arthur a daflodd y maen mawr yma o Lanelli, ar draws yr aber.",
   "Mae’n heneb gofrestredig, wedi’i gwarchod gan Cadw.[[cite:pl-aubrey-maenceti]]",
   "## Ymweld",
   "Mae’r maen ar dir comin agored, taith gerdded fer i’r gogledd o ffordd Reynoldston ar draws Cefn Bryn, gyda golygfeydd dros aber Llwchwr."]),

 "parclebreos": (
  ["## A tomb found by roadmen",
   "In 1869 workmen digging for road stone in a quiet Gower valley broke into a long cairn. Inside, later digging found the bones of at least forty people.[[cite:pl-cadw-parclebreos]] It is one of the finest tombs of the first farmers in Wales.",
   "## Visiting",
   "Cadw cares for the tomb; entry is free. It is about a mile and a half north-north-east of Penmaen, off the A4118, on foot through Parc le Breos.[[cite:pl-cadw-parclebreos]]"],
  ["## Siambr a gafwyd gan weithwyr ffordd",
   "Yn 1869 torrodd gweithwyr a oedd yn cloddio am gerrig ffordd mewn cwm tawel yng Ngŵyr i mewn i garnedd hir. Y tu mewn, cafodd cloddio diweddarach esgyrn o leiaf deugain o bobl.[[cite:pl-cadw-parclebreos]] Mae’n un o siambrau gorau’r ffermwyr cyntaf yng Nghymru.",
   "## Ymweld",
   "Cadw sy’n gofalu am y siambr; mae mynediad am ddim. Mae tua milltir a hanner i’r gogledd-gogledd-ddwyrain o Benmaen, oddi ar yr A4118, ar droed drwy Barc le Breos.[[cite:pl-cadw-parclebreos]]"]),

 "carregsamson": (
  ["## Samson’s stone",
   "Carreg Samson stands about half a mile west of Abercastle, near the Pembrokeshire Coast Path. It is some five thousand years old. Its capstone, almost five metres long and a metre thick, rests on three of six upright stones.",
   "Tradition holds that Saint Samson of Dol, the pupil of Illtud, set the capstone in place with his little finger. Digging in 1968 found the holes of more stones, a pit, burnt bone, pottery and flints.",
   "## Visiting",
   "The dolmen stands in a field near the Coast Path west of Abercastle, with a view over the sea."],
  ["## Carreg Samson",
   "Saif Carreg Samson tua hanner milltir i’r gorllewin o Abercastell, ger Llwybr Arfordir Penfro. Mae tua phum mil o flynyddoedd oed. Mae ei maen capan, bron yn bum metr o hyd ac yn fetr o drwch, yn gorffwys ar dri o chwe maen unionsyth.",
   "Yn ôl traddodiad gosododd Samson Sant o Dol, disgybl Illtud, y maen capan yn ei le â’i fys bach. Cafodd cloddio yn 1968 dyllau rhagor o gerrig, pydew, asgwrn wedi’i losgi, crochenwaith a fflint.",
   "## Ymweld",
   "Saif y gromlech mewn cae ger Llwybr yr Arfordir i’r gorllewin o Abercastell, gyda golygfa dros y môr."]),

 "mold": (
  ["## The gold cape",
   "In 1833 workmen at Bryn yr Ellyllon, a Bronze Age burial mound near Mold, found a cape of solid sheet gold, beaten from a single ingot and decorated with rows of ribs and bosses. It was made around 1900 to 1600 BC.",
   "Once some 200 to 300 amber beads hung on it in rows; only one survives. Nothing like it has been found anywhere else.",
   "## Where it is now",
   "The British Museum has held most of the cape since 1836. It has come home on loan, to Cardiff and Wrexham in 2013, and small pieces are kept at the Daniel Owen Centre in Mold. Welsh politicians have often called for it to come back to Wales for good."],
  ["## Y fantell aur",
   "Yn 1833 cafodd gweithwyr ym Mryn yr Ellyllon, twmpath claddu o’r Oes Efydd ger yr Wyddgrug, fantell o ddalen aur solet, wedi’i churo o un ingot a’i haddurno â rhesi o asennau a chnapiau. Fe’i gwnaed tua 1900 i 1600 CC.",
   "Unwaith roedd rhyw 200 i 300 o fwclis ambr yn hongian arni mewn rhesi; dim ond un sydd wedi goroesi. Ni chafwyd dim tebyg iddi yn unman arall.",
   "## Ble mae hi heddiw",
   "Mae’r Amgueddfa Brydeinig wedi cadw’r rhan fwyaf o’r fantell ers 1836. Mae wedi dod adref ar fenthyg, i Gaerdydd a Wrecsam yn 2013, a chedwir darnau bach yng Nghanolfan Daniel Owen yn yr Wyddgrug. Mae gwleidyddion Cymru wedi galw droeon iddi ddod yn ôl i Gymru am byth."]),

 "cerrigbach": (
  ["## Treasure in the peat",
   "In 1942, while peat was being cleared to lengthen a runway at RAF Valley, the head groundsman found the first of more than 150 Iron Age metal objects in the bed of a small lake.",
   "There were swords, spearheads, parts of shields, a bronze trumpet, wagon tyres, horse gear, a blacksmith’s tools, cauldrons, and an iron gang chain with five neck-rings. They are the most important collection of their kind in Wales, given to the lake over a long time, from about 300 BC to AD 100.",
   "## Môn of the druids",
   "Tacitus tells how the Romans crossed to Môn in AD 60 and met the druids on the shore. Cyril Fox saw the offerings of Llyn Cerrig Bach as the work of that same druid island.",
   "## Visiting",
   "The lake is beside the airfield at Valley. Almost all the finds are at National Museum Cardiff, part of Amgueddfa Cymru."],
  ["## Trysor yn y mawn",
   "Yn 1942, wrth glirio mawn i estyn rhedfa yn RAF y Fali, cafodd y prif dirmon y cyntaf o fwy na 150 o wrthrychau metel o Oes yr Haearn yng ngwely llyn bach.",
   "Roedd yno gleddyfau, pennau gwaywffyn, darnau o darianau, utgorn efydd, teiars wagen, harnais ceffyl, offer gof, crochanau, a chadwyn gaethion haearn â phum cylch gwddf. Dyma’r casgliad pwysicaf o’i fath yng Nghymru, a roddwyd i’r llyn dros gyfnod hir, o tua 300 CC i OC 100.",
   "## Môn y derwyddon",
   "Mae Tacitus yn adrodd sut y croesodd y Rhufeiniaid i Fôn yn OC 60 a chyfarfod y derwyddon ar y lan. Gwelodd Cyril Fox offrymau Llyn Cerrig Bach yn waith yr un ynys dderwyddol honno.",
   "## Ymweld",
   "Mae’r llyn ger maes awyr y Fali. Mae bron y cyfan o’r darganfyddiadau yn Amgueddfa Genedlaethol Caerdydd, rhan o Amgueddfa Cymru."]),
})

PEOPLE.update({
 "caerleon": ["arthur", "caratacus"],
 "caerwent": ["caratacus"],
 "segontium": ["macsen-wledig", "elen-luyddog"],
 "llanmelin": ["caratacus"],
 "tomenymur": [],
 "moridunum": ["myrddin"],
 "caerdrewyn": ["owain-gwynedd", "owain-glyndwr"],
 "carregsamson": ["samson"],
 "maenceti": ["arthur"],
})

LINKS.update({
 "caerdrewyn": [("court-glyndyfrdwy.html", "Walk through Glyndyfrdwy in 3D", "Cerdded drwy Lyndyfrdwy mewn 3D")],
 "tomenymur": [("legend-blodeuwedd.html", "Blodeuwedd", "Blodeuwedd")],
 "segontium": [("legend-macsen.html", "The Dream of Macsen Wledig", "Breuddwyd Macsen Wledig")],
 "caerleon": [("legend-arthur.html", "Arthur", "Arthur")],
})

CITES.update(dict([
 _cadw("pl-cadw-caerleon", "Caerleon Roman Fortress and Baths", "Caer a Baddonau Rhufeinig Caerllion", "caerleon-roman-fortress-and-baths",
       "Cadw’s page: Isca, one of only three permanent legionary fortresses in Britain; the open-air pool held over 80,000 gallons; the most complete Roman amphitheatre in Britain, for about 6,000; the only legionary barracks on view in Europe.",
       "Tudalen Cadw: Isca, un o ddim ond tair caer leng barhaol ym Mhrydain; daliai’r pwll awyr agored dros 80,000 galwyn; yr amffitheatr Rufeinig fwyaf cyflawn ym Mhrydain, i tua 6,000; yr unig farics lleng i’w gweld yn Ewrop."),
 _cadw("pl-cadw-caerwent", "Caerwent Roman Town", "Tref Rufeinig Caer-went", "caerwent-roman-town",
       "Cadw’s page: Venta Silurum, settlement of the Silures; established around AD 75–80 on a grid; forum and basilica, baths, a Romano-British temple; walls still up to 17ft/5m.",
       "Tudalen Cadw: Venta Silurum, anheddiad y Silwriaid; sefydlwyd tua OC 75–80 ar grid; fforwm a basilica, baddonau, teml Rufeinig-Brydeinig; muriau hyd at 5m o hyd."),
 _cadw("pl-cadw-segontium", "Segontium Roman Fort", "Caer Rufeinig Segontium", "segontium-roman-fort",
       "Cadw’s page: founded by Agricola in AD 77 after a rising of the Ordovices, for about 1,000 auxiliary infantry; roads to Chester and Caerleon; coins to about AD 394, longer than any other Welsh fort; the fort at the mouth of the Seiont in the Dream of Macsen Wledig.",
       "Tudalen Cadw: sefydlwyd gan Agricola yn OC 77 ar ôl gwrthryfel yr Ordoficiaid, ar gyfer tua 1,000 o filwyr traed cynorthwyol; ffyrdd i Gaer a Chaerllion; darnau arian hyd tua OC 394, yn hwy nag unrhyw gaer arall yng Nghymru; y gaer wrth aber Seiont ym Mreuddwyd Macsen Wledig."),
 _cadw("pl-cadw-ygaer", "Brecon Gaer Roman Fort", "Caer Rufeinig Y Gaer, Aberhonddu", "brecon-gaer-roman-fort",
       "Cadw’s page: founded around AD 75; one of the largest inland Roman forts, where two major roads met; guardhouse, granary, heated bathhouse, towers and two gateways; walls up to 8ft/2.4m; on a working farm, no parking.",
       "Tudalen Cadw: sefydlwyd tua OC 75; un o’r caerau Rhufeinig mewndirol mwyaf, lle cyfarfyddai dwy brif ffordd; gwarchodfa, ysgubor, baddondy, tyrau a dau borth; muriau hyd at 2.4m; ar fferm weithiol, dim parcio."),
 _cadw("pl-cadw-dinlligwy", "Din Lligwy Hut Group", "Cytiau Din Lligwy", "din-lligwy-hut-group",
       "Cadw’s page: more than a quarter of a football pitch; two round huts and rectangular buildings in a stone wall; coins, pottery and glass of the 3rd and 4th centuries; possibly used since the Iron Age; Capel Lligwy and Lligwy burial chamber nearby.",
       "Tudalen Cadw: mwy na chwarter cae pêl-droed; dau gwt crwn ac adeiladau petryal o fewn mur cerrig; darnau arian, crochenwaith a gwydr o’r drydedd a’r bedwaredd ganrif; efallai’n cael ei ddefnyddio ers Oes yr Haearn; Capel Lligwy a siambr Lligwy gerllaw."),
 _cadw("pl-cadw-llanmelin", "Llanmelin Wood Hillfort", "Bryngaer Coed Llanmelin", "llanmelin-wood-hillfort",
       "Cadw’s page: Iron Age hillfort of native Britons; round houses, livestock, pottery, copper smelting, antler carving; apparently abandoned around AD 75 as Caerwent, ‘the market town of the Silures’, was founded.",
       "Tudalen Cadw: bryngaer Oes yr Haearn y Brythoniaid; tai crwn, da byw, crochenwaith, mwyndoddi copr, cerfio cyrn; ymddengys iddi gael ei gadael tua OC 75 pan sefydlwyd Caer-went, ‘tref farchnad y Silwriaid’."),
 _cadw("pl-cadw-caerytwr", "Caer y Twr", "Caer y Twr", "caer-y-twr",
       "Cadw’s page: Iron Age enclosure of about 17 acres on the summit of Holyhead Mountain; ramparts 10ft/3m high, up to 4m thick; a later Roman watchtower inside, perhaps linked with Caer Gybi.",
       "Tudalen Cadw: lloc Oes yr Haearn o tua 17 erw ar gopa Mynydd Twr; rhagfuriau 3m o uchder, hyd at 4m o drwch; gwylfa Rufeinig ddiweddarach y tu mewn, efallai’n gysylltiedig â Chaergybi."),
 _cadw("pl-cadw-tymawr", "Holyhead Mountain Hut Circles", "Cytiau Gwyddelod Mynydd Twr", "holyhead-mountain-hut-circles",
       "Cadw’s page: about 20 of perhaps 50 buildings survive; stone huts with conical thatched roofs, benches and basins; once thought Roman, now known to be prehistoric; Caer y Twr on the summit.",
       "Tudalen Cadw: tua 20 o efallai 50 o adeiladau wedi goroesi; cytiau cerrig â thoeau gwellt, meinciau a basnau; credid unwaith eu bod yn Rhufeinig, gwyddys yn awr eu bod yn gynhanesyddol; Caer y Twr ar y copa."),
 _cadw("pl-cadw-brynceliddu", "Bryn Celli Ddu Burial Chamber", "Siambr Gladdu Bryn Celli Ddu", "bryn-celli-ddu-burial-chamber",
       "Cadw’s page: an early Neolithic henge and stone circle, later replaced by a chambered tomb under a mound up to 85ft/26m; octagonal chamber; bones, arrowheads, carved stones; midsummer sunrise shines down the passage.",
       "Tudalen Cadw: hengor a chylch cerrig Neolithig cynnar, a ddisodlwyd yn ddiweddarach gan siambr dan dwmpath hyd at 26m; siambr wythochrog; esgyrn, pennau saethau, cerrig cerfiedig; codiad haul hirddydd haf yn disgleirio i lawr y cyntedd."),
 _cadw("pl-cadw-pentreifan", "Pentre Ifan Burial Chamber", "Siambr Gladdu Pentre Ifan", "pentre-ifan-burial-chamber",
       "Cadw’s page: a Neolithic tomb of over 5,000 years; capstone about 5m long on three uprights; once covered by an earth mound.",
       "Tudalen Cadw: siambr Neolithig dros 5,000 oed; maen capan tua 5m o hyd ar dri maen unionsyth; unwaith dan dwmpath pridd."),
 _cadw("pl-cadw-barclodiad", "Barclodiad y Gawres Burial Chamber", "Siambr Gladdu Barclodiad y Gawres", "barclodiad-y-gawres-burial-chamber",
       "Cadw’s page: ‘the Giantess’s Apronful’; a 23ft/7m passage to a cross-shaped chamber under a reconstructed mound; five stones carved with zig-zags and spirals, like Irish tombs; the only other such tomb in Britain is Bryn Celli Ddu; guided tours on set summer dates.",
       "Tudalen Cadw: cyntedd 7m at siambr ar ffurf croes dan dwmpath a ailadeiladwyd; pum maen wedi’u cerfio â igam-ogamau a throellau, fel siambrau Iwerddon; yr unig siambr arall o’r fath ym Mhrydain yw Bryn Celli Ddu; teithiau tywys ar ddyddiau penodol yn yr haf."),
 _cadw("pl-cadw-tinkinswood", "Tinkinswood Burial Chamber", "Siambr Gladdu Tinkinswood", "tinkinswood-burial-chamber",
       "Cadw’s page: a Neolithic tomb; capstone about 40 tons, 7m by 4.5m, needing at least 200 people to raise; remains of over 50 people, pottery and flints; the old saying of death, madness or poetry for a night there on May Eve, St John’s Eve or Midwinter Eve.",
       "Tudalen Cadw: siambr Neolithig; maen capan tua 40 tunnell, 7m wrth 4.5m, angen o leiaf 200 o bobl i’w godi; gweddillion dros 50 o bobl, crochenwaith a fflint; hen ddywediad am farwolaeth, gwallgofrwydd neu farddoniaeth am noson yno."),
 _cadw("pl-cadw-parclebreos", "Parc le Breos Burial Chamber", "Siambr Gladdu Parc le Breos", "parc-le-breos-burial-chamber",
       "Cadw’s page: discovered in 1869 by workmen digging for road stone; bones of at least 40 individuals; 1.4 miles NNE of Penmaen, off the A4118.",
       "Tudalen Cadw: darganfuwyd yn 1869 gan weithwyr yn cloddio am gerrig ffordd; esgyrn o leiaf 40 o unigolion; 1.4 milltir i’r GGDd o Benmaen, oddi ar yr A4118."),
 ("pl-nt-dolaucothi", dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t="Dolaucothi",
     by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
     note=("The Trust’s page: the UK’s only known Roman gold mine; mining began at least 2,000 years ago and ended just before the Second World War; the Roman fort at Pumsaint was excavated in the 1980s and 1990s.",
           "Tudalen yr Ymddiriedolaeth: yr unig gloddfa aur Rufeinig hysbys yn y DU; dechreuodd y cloddio o leiaf 2,000 o flynyddoedd yn ôl a dod i ben ychydig cyn yr Ail Ryfel Byd; cloddiwyd y gaer Rufeinig ym Mhumsaint yn yr 1980au a’r 1990au."),
     url="https://www.nationaltrust.org.uk/visit/wales/dolaucothi", lang="en")),
 ("pl-pcnp-henllys", dict(short=("Pembrokeshire Coast National Park", "Parc Cenedlaethol Arfordir Penfro"), t="About Castell Henllys",
     by=("Pembrokeshire Coast National Park Authority", "Awdurdod Parc Cenedlaethol Arfordir Penfro"),
     note=("The Park’s page: owned and managed by the National Park Authority; roundhouses rebuilt ‘on the very spot they would have stood’; the Demetae ‘before, during and after the Roman invasion’; one of the most extensively excavated Iron Age sites in the UK.",
           "Tudalen y Parc: yn eiddo i’r Awdurdod Parc Cenedlaethol ac yn cael ei reoli ganddo; tai crwn wedi’u hailgodi ar yr union fan; y Demetae cyn, yn ystod ac ar ôl y goresgyniad Rhufeinig; un o’r safleoedd Oes yr Haearn a gloddiwyd fwyaf yn y DU."),
     url="https://www.pembrokeshirecoast.wales/castell-henllys/about-castell-henllys", lang="en")),
 ("pl-cf-tomenymur", dict(short=("Countryfile", "Countryfile"), t="Day out: Tomen y Mur, Gwynedd",
     by=("BBC Countryfile Magazine", "Cylchgrawn BBC Countryfile"),
     note=("Built AD 78 under Agricola, rebuilt in stone around 120, left by about 140; a small amphitheatre for weapon training; a parade ground; the meeting of Sarn Helen with the road from Segontium to Caer Gai; a one-mile waymarked walk from a car park off the A487.",
           "Codwyd OC 78 dan Agricola, ailgodwyd mewn carreg tua 120, gadawyd erbyn tua 140; amffitheatr fach i ymarfer arfau; maes parêd; man cyfarfod Sarn Helen a’r ffordd o Segontium i Gaer Gai; taith filltir o faes parcio oddi ar yr A487."),
     url="https://www.countryfile.com/go-outdoors/days-out/day-out-tomen-y-mur-gwynedd", lang="en")),
 ("pl-aubrey-maenceti", dict(short=("Scheduled monument GM003", "Heneb gofrestredig GM003"), t="Arthur’s Stone, Cefn Bryn (GM003)",
     by=("Aubrey Research, from Cadw’s schedule of monuments", "Aubrey Research, o restr henebion Cadw"),
     note=("A Neolithic chambered tomb of about 3500–2500 BC on Cefn Bryn, Gower, protected by Cadw as scheduled monument GM003.",
           "Siambr gladdu Neolithig o tua 3500–2500 CC ar Gefn Bryn, Gŵyr, wedi’i gwarchod gan Cadw fel heneb gofrestredig GM003."),
     url="https://www.aubreyresearch.com/monuments/arthurs-stone-cefn-bryn-gm003", lang="en")),
 _wiki("pl-wiki-ygaer", "Y Gaer", "Y_Gaer",
       "Cicucium; built around AD 75, rebuilt in the 2nd century by the Second Augustan Legion; up to 500 Vettonian cavalry from Spain; walls up to 3m; excavated by Mortimer Wheeler in the 1920s; stone perhaps taken to Brecon Castle around 1093.",
       "Cicucium; codwyd tua OC 75, ailgodwyd yn yr ail ganrif gan yr Ail Leng Awgwstaidd; hyd at 500 o farchogion Vettonaidd o Sbaen; muriau hyd at 3m; cloddiwyd gan Mortimer Wheeler yn yr 1920au; efallai i’r cerrig fynd i Gastell Aberhonddu tua 1093."),
 _wiki("pl-wiki-tomenymur", "Tomen y Mur", "Tomen_y_Mur",
       "Built AD 78 under Agricola, rebuilt in stone for about 500 infantry, abandoned around 140; a rare military amphitheatre; a Norman motte, possibly of William Rufus in 1095; the palace of Ardudwy, Mur Castell, in the Fourth Branch of the Mabinogi.",
       "Codwyd OC 78 dan Agricola, ailgodwyd mewn carreg ar gyfer tua 500 o filwyr traed, gadawyd tua 140; amffitheatr filwrol brin; twmpath Normanaidd, efallai gan Wiliam Rufus yn 1095; llys Ardudwy, Mur Castell, ym Mhedwaredd Gainc y Mabinogi."),
 _wiki("pl-wiki-moridunum", "Moridunum (Carmarthen)", "Moridunum_(Carmarthen)",
       "Civitas capital of the Demetae; fort about AD 75, perhaps replacing a hillfort on Merlin’s Hill; a town from about 120 with a street grid and baths; amphitheatre excavated in 1968, one of seven surviving in the UK, arena 46 by 27 metres; the name Caerfyrddin and Myrddin.",
       "Prifddinas civitas y Demetae; caer tua OC 75, efallai yn lle bryngaer ar Fryn Myrddin; tref o tua 120 gyda grid o strydoedd a baddonau; amffitheatr a gloddiwyd yn 1968, un o saith sydd ar ôl yn y DU; yr enw Caerfyrddin a Myrddin."),
 _wiki("pl-wiki-trerceiri", "Tre’r Ceiri", "Tre%27r_Ceiri",
       "On Yr Eifl, 450 metres above the sea; first built around 200 BC, most finds AD 150–400; perhaps 400 people in the Roman period; about 150 stone houses; walls up to 4 metres; ‘town of the giants’.",
       "Ar Yr Eifl, 450 metr uwchben y môr; codwyd gyntaf tua 200 CC, y rhan fwyaf o’r darganfyddiadau OC 150–400; efallai 400 o bobl yn oes y Rhufeiniaid; tua 150 o dai cerrig; muriau hyd at 4 metr; ‘tref y cewri’."),
 _wiki("pl-wiki-moldcape", "Mold cape", "Mold_cape",
       "Found in 1833 at Bryn yr Ellyllon near Mold; about 1900–1600 BC; beaten from a single gold ingot; once 200–300 amber beads, one survives; in the British Museum since 1836; shown in Cardiff and Wrexham in 2013; fragments at the Daniel Owen Centre; calls for its return to Wales.",
       "Cafwyd yn 1833 ym Mryn yr Ellyllon ger yr Wyddgrug; tua 1900–1600 CC; wedi’i churo o un ingot aur; unwaith 200–300 o fwclis ambr, un ar ôl; yn yr Amgueddfa Brydeinig ers 1836; dangoswyd yng Nghaerdydd a Wrecsam yn 2013; darnau yng Nghanolfan Daniel Owen; galwadau iddi ddychwelyd i Gymru."),
 _wiki("pl-wiki-cerrigbach", "Llyn Cerrig Bach", "Llyn_Cerrig_Bach",
       "Found in 1942 during runway work at RAF Valley; over 150 Iron Age objects incl. swords, spears, a trumpet, wagon parts, a gang chain with five neck-rings; deposited from about 300 BC to AD 100; Cyril Fox and the druids of Tacitus; nearly all in National Museum Cardiff.",
       "Cafwyd yn 1942 wrth weithio ar redfa RAF y Fali; dros 150 o wrthrychau Oes yr Haearn gan gynnwys cleddyfau, gwaywffyn, utgorn, rhannau wagen, cadwyn â phum cylch gwddf; rhoddwyd o tua 300 CC i OC 100; Cyril Fox a derwyddon Tacitus; bron y cyfan yn Amgueddfa Genedlaethol Caerdydd."),
 _wiki("pl-wiki-caerdrewyn", "Caer Drewyn", "Caer_Drewyn",
       "Early Iron Age hillfort of about 500 BC north of Corwen, about three hectares, a dry-stone wall perhaps 4.6m high; tradition of Owain Gwynedd in 1165 and of Owain Glyndŵr gathering his troops here in 1400.",
       "Bryngaer Oes yr Haearn gynnar tua 500 CC i’r gogledd o Gorwen, tua thri hectar, mur sych efallai 4.6m o uchder; traddodiad am Owain Gwynedd yn 1165 ac Owain Glyndŵr yn casglu ei filwyr yma yn 1400."),
 _wiki("pl-wiki-maenceti", "Arthur’s Stone, Gower", "Arthur%27s_Stone,_Gower",
       "Maen Ceti, a Neolithic burial ground just north of the summit of Cefn Bryn; named from the story that Arthur threw a great stone from Llanelli.",
       "Maen Ceti, man claddu Neolithig ychydig i’r gogledd o gopa Cefn Bryn; wedi’i enwi o’r stori i Arthur daflu maen mawr o Lanelli."),
 _wiki("pl-wiki-carregsamson", "Carreg Samson", "Carreg_Samson",
       "About half a mile west of Abercastle near the Coast Path; about 5,000 years old; capstone about 4.7 by 2.7 metres on three of six uprights; Samson of Dol and his little finger; the 1968 excavation.",
       "Tua hanner milltir i’r gorllewin o Abercastell ger Llwybr yr Arfordir; tua 5,000 oed; maen capan tua 4.7 wrth 2.7 metr ar dri o chwe maen; Samson o Dol a’i fys bach; cloddio 1968."),
]))

# ======================================================================================================
# Batch 4: the castles, houses and places of later Wales: Glyndŵr, the Tudors, industry and today
# ======================================================================================================
NEW += [
 P("pilleth", "Pilleth, Bryn Glas", "Pilleth, Bryn Glas", "medieval", 52.299, -3.079, "1402", "harp", "Battle_of_Bryn_Glas",
   "The hillside in Radnorshire where Owain Glyndŵr’s army won the battle of Bryn Glas on 22 June 1402, one of the greatest Welsh victories in open field. Edmund Mortimer was taken, and later married Owain’s daughter Catrin.",
   "Y llethr ym Maesyfed lle enillodd byddin Owain Glyndŵr frwydr Bryn Glas ar 22 Mehefin 1402, un o fuddugoliaethau mwyaf y Cymry ar faes agored. Daliwyd Edmund Mortimer, a phriododd yn ddiweddarach â Chatrin, merch Owain."),
 P("pennal", "Pennal", "Pennal", "medieval", 52.585, -3.931, "1406", "book", "Pennal",
   "The village by the Dyfi where, in 1406, Owain Glyndŵr wrote the Pennal Letter to the King of France: his plan for an independent Wales, with its own church and two universities.",
   "Y pentref ger afon Dyfi lle, yn 1406, ysgrifennodd Owain Glyndŵr Lythyr Pennal at Frenin Ffrainc: ei gynllun ar gyfer Cymru annibynnol, gyda’i heglwys ei hun a dwy brifysgol."),
 P("chirk", "Chirk Castle", "Castell y Waun", "medieval", 52.936, -3.090, "1295", "castle", "Chirk_Castle",
   "A border castle of the 1290s on the edge of the Ceiriog valley, home of the Myddelton family for over 400 years from 1595. Part of Offa’s Dyke runs through its park.",
   "Castell y gororau o’r 1290au ar ymyl Dyffryn Ceiriog, cartref teulu Myddelton am dros 400 mlynedd o 1595. Mae rhan o Glawdd Offa yn rhedeg drwy’r parc."),
 P("tretower", "Tretower Court and Castle", "Llys a Chastell Tretŵr", "medieval", 51.884, -3.186, "1460s", "castle", "Tretower_Court",
   "A thirteenth-century round tower, built by Roger Picard II inside an older stone keep, and beside it the fifteenth-century court of Sir Roger Vaughan, one of the most powerful men in Wales in the Wars of the Roses, where Welsh poets came to feast and sing.",
   "Tŵr crwn o’r drydedd ganrif ar ddeg, a gododd Roger Picard II y tu mewn i orthwr carreg hŷn, ac wrth ei ymyl llys Syr Roger Vaughan o’r bymthegfed ganrif, un o wŷr mwyaf grymus Cymru yn Rhyfeloedd y Rhosynnau, lle deuai beirdd Cymru i wledda a chanu."),
 P("plasmawr", "Plas Mawr, Conwy", "Plas Mawr, Conwy", "tudor", 53.281, -3.830, "1576", "crown", "Plas_Mawr",
   "The finest Elizabethan town house left in Britain, built in Conwy between 1576 and 1585 by Robert Wynn, with ornamental plasterwork repainted in its original colours.",
   "Y tŷ tref Elisabethaidd gorau sydd ar ôl ym Mhrydain, a godwyd yng Nghonwy rhwng 1576 a 1585 gan Robert Wynn, a’i waith plastr addurnol wedi’i ailbaentio yn ei liwiau gwreiddiol."),
 P("penmynydd", "Penmynydd", "Penmynydd", "tudor", 53.246, -4.247, "1400s", "crown", "Penmynydd",
   "The Anglesey home of the Tudors of Penmynydd. From this family came Owain Tudur, whose grandson Henry Tudor took the crown in 1485.",
   "Cartref Tuduriaid Penmynydd ar Ynys Môn. O’r teulu hwn y daeth Owain Tudur, a’i ŵyr Harri Tudur a gipiodd y goron yn 1485."),
 P("tymawrwybrnant", "Tŷ Mawr Wybrnant", "Tŷ Mawr Wybrnant", "tudor", 53.055, -3.823, "1588", "book", "Ty_Mawr_Wybrnant",
   "The farmhouse in the hills above Penmachno where William Morgan was born, the man who gave Wales the whole Bible in Welsh in 1588.",
   "Y ffermdy yn y bryniau uwchben Penmachno lle ganed William Morgan, y gŵr a roddodd y Beibl cyfan yn Gymraeg i Gymru yn 1588."),
 P("erddig", "Erddig", "Erddig", "tudor", 53.027, -3.005, "1680s", "crown", "Erddig",
   "A country house near Wrexham where, for nearly 200 years, the Yorke family remembered their servants in portraits and poems, a record of working people found nowhere else.",
   "Plasty ger Wrecsam lle, am bron i 200 mlynedd, cofiai teulu Yorke eu gweision mewn portreadau a cherddi, cofnod o bobl gyffredin nas ceir yn unman arall."),
 P("penrhyn", "Penrhyn Castle", "Castell Penrhyn", "industrial", 53.226, -4.095, "1820s", "slate", "Penrhyn_Castle",
   "A vast neo-Norman castle near Bangor built in 1820 to 1837 on slate and sugar money. Its story is also the story of the quarrymen of Bethesda and their Great Strike of 1900 to 1903.",
   "Castell neo-Normanaidd anferth ger Bangor a godwyd rhwng 1820 ac 1837 ar arian llechi a siwgr. Mae ei hanes hefyd yn hanes chwarelwyr Bethesda a’u Streic Fawr 1900 i 1903."),
 P("bigpit", "Big Pit, Blaenavon", "Pwll Mawr, Blaenafon", "industrial", 51.773, -3.105, "1880", "wheel", "Big_Pit_National_Coal_Museum",
   "An old coal mine whose shaft was sunk about 1860 and which closed in 1980. Today miners guide visitors 90 metres underground. It is part of the Blaenavon World Heritage landscape.",
   "Hen bwll glo y suddwyd ei siafft tua 1860 ac a gaeodd yn 1980. Heddiw mae glowyr yn tywys ymwelwyr 90 metr o dan y ddaear. Mae’n rhan o dirwedd Treftadaeth y Byd Blaenafon."),
 P("llanystumdwy", "Llanystumdwy", "Llanystumdwy", "modern", 52.920, -4.274, "1916", "harp", "Lloyd_George_Museum",
   "The village by the Dwyfor where David Lloyd George grew up at Highgate, a cottage near the Lloyd George Museum.",
   "Y pentref ger afon Dwyfor lle magwyd David Lloyd George yn Highgate, bwthyn ger Amgueddfa Lloyd George."),
 P("wmc", "Wales Millennium Centre", "Canolfan Mileniwm Cymru", "today", 51.465, -3.163, "2004", "harp", "Wales_Millennium_Centre",
   "The arts centre in Cardiff Bay, opened in 2004, clad in Welsh slate and crowned with Gwyneth Lewis’s words in Welsh and English: Creu gwir fel gwydr o ffwrnais awen, In these stones horizons sing.",
   "Y ganolfan gelfyddydau ym Mae Caerdydd, a agorwyd yn 2004, wedi’i gorchuddio â llechi Cymru ac â geiriau Gwyneth Lewis yn Gymraeg a Saesneg ar ei blaen: Creu gwir fel gwydr o ffwrnais awen, In these stones horizons sing."),
 P("botanic", "National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru", "today", 51.842, -4.148, "2000", "wheel", "National_Botanic_Garden_of_Wales",
   "The national garden in the Tywi valley, opened in 2000 on William Paxton’s old Middleton Hall estate. Its Great Glasshouse is the largest single-span glasshouse in the world.",
   "Yr ardd genedlaethol yn nyffryn Tywi, a agorwyd yn 2000 ar hen ystad Middleton William Paxton. Ei Thŷ Gwydr Mawr yw’r tŷ gwydr un rhychwant mwyaf yn y byd."),
]

LONG.update({
 "sycharth": (
  ["## Owain’s court",
   "Sycharth, near Llansilin, was the chief home of Owain Glyndŵr and the place of his birth. He inherited it in 1369 and lived here with his wife Margaret Hanmer and their children.",
   "The poet Iolo Goch praised it as a court of nine halls on a green hill, with a tiled roof and a chimney on every house. Digging in 1962–63 found two timber buildings on the mound, one about 13 metres (43 feet) long.[[cite:ct-coflein-sycharth,ct-hague-1966]]",
   "## Burned in 1403",
   "In May 1403 Prince Henry, the future Henry V, came to Sycharth and wrote to his father that he had burned the whole place. Owain fought on, and the court lives on in Iolo’s poem.",
   "## Visiting",
   "Cadw looks after the grassy mound and its banks. There is a small car park with information boards on the lane near the B4580, south of Llansilin."],
  ["## Llys Owain",
   "Sycharth, ger Llansilin, oedd prif gartref Owain Glyndŵr a man ei eni. Etifeddodd ef yn 1369 a bu’n byw yma gyda’i wraig Marged Hanmer a’u plant.",
   "Canmolodd y bardd Iolo Goch ef fel llys naw neuadd ar fryn gwyrdd, gyda tho teils a simnai ar bob tŷ. Cafodd cloddio yn 1962–63 ddau adeilad pren ar y domen, un tua 13 metr (43 troedfedd) o hyd.[[cite:ct-coflein-sycharth,ct-hague-1966]]",
   "## Ei losgi yn 1403",
   "Ym Mai 1403 daeth y Tywysog Harri, Harri V yn ddiweddarach, i Sycharth ac ysgrifennu at ei dad iddo losgi’r lle i gyd. Ymladdodd Owain ymlaen, ac mae’r llys yn byw yng ngherdd Iolo.",
   "## Ymweld",
   "Cadw sy’n gofalu am y domen laswelltog a’i chloddiau. Mae maes parcio bach gyda byrddau gwybodaeth ar y lôn ger y B4580, i’r de o Lansilin."]),

 "pilleth": (
  ["## Bryn Glas, 22 June 1402",
   "On the hillside of Bryn Glas above Pilleth, near Knighton and Presteigne, Owain Glyndŵr’s army met an English force under Sir Edmund Mortimer and won one of the greatest Welsh victories over an English army in open field.",
   "Welsh longbowmen in Mortimer’s army turned and shot at the men beside them. Mortimer was captured; when Henry IV would not ransom him, he joined Owain, backed his nephew’s claim to the English crown and married Owain’s daughter Catrin.",
   "## Visiting",
   "St Mary’s Church stands on Bryn Glas itself and is older than the battle; there is a spring-fed well in its grounds. A stand of Wellingtonia trees on the slope marks where the dead are said to lie."],
  ["## Bryn Glas, 22 Mehefin 1402",
   "Ar lethr Bryn Glas uwchben Pilleth, ger Trefyclo a Llanandras, cyfarfu byddin Owain Glyndŵr â llu Seisnig dan Syr Edmund Mortimer ac ennill un o fuddugoliaethau mwyaf y Cymry dros fyddin Seisnig ar faes agored.",
   "Trodd saethwyr bwa hir Cymreig ym myddin Mortimer a saethu at y gwŷr wrth eu hymyl. Daliwyd Mortimer; pan wrthododd Harri IV dalu amdano, ymunodd ag Owain, cefnogodd hawl ei nai i goron Lloegr a phriodi Catrin, merch Owain.",
   "## Ymweld",
   "Saif Eglwys y Santes Fair ar Fryn Glas ei hun ac mae’n hŷn na’r frwydr; mae ffynnon yn ei thir. Mae clwstwr o goed Wellingtonia ar y llethr yn nodi lle dywedir bod y meirw’n gorwedd."]),

 "pennal": (
  ["## The Pennal Letter, 1406",
   "At Pennal, by the Dyfi, Owain Glyndŵr wrote to Charles VI, King of France, in 1406. The letter set out his plans for Wales: a policy for an independent Wales in the Middle Ages. Owain asked for a Welsh church free of Canterbury, with its own archbishop at St Davids, and for two universities, one in the north and one in the south.",
   "The letter itself is kept in Paris. It came home to Wales for an exhibition at the National Library in 2000, and there is a campaign for it to return for good.",
   "## Visiting",
   "The church of St Peter ad Vincula stands in the village, on the road between Machynlleth and Aberdyfi."],
  ["## Llythyr Pennal, 1406",
   "Ym Mhennal, ger afon Dyfi, ysgrifennodd Owain Glyndŵr at Siarl VI, Brenin Ffrainc, yn 1406. Gosodai’r llythyr ei gynlluniau ar gyfer Cymru: polisi ar gyfer Cymru annibynnol yn yr Oesoedd Canol. Gofynnodd Owain am eglwys Gymreig yn rhydd o Gaergaint, gyda’i harchesgob ei hun yn Nhyddewi, ac am ddwy brifysgol, un yn y gogledd ac un yn y de.",
   "Cedwir y llythyr ei hun ym Mharis. Daeth adref i Gymru ar gyfer arddangosfa yn y Llyfrgell Genedlaethol yn 2000, ac mae ymgyrch iddo ddychwelyd am byth.",
   "## Ymweld",
   "Saif eglwys Sant Pedr ad Vincula yn y pentref, ar y ffordd rhwng Machynlleth ac Aberdyfi."]),

 "conwy": (
  ["## Built in four years",
   "Edward I and his master mason James of St George built Conwy Castle and the town walls between 1283 and 1287, in a barely believable four years. Eight tall towers rise from the rock, and the town is still ringed by 0.8 miles of walls.[[cite:pl-cadw-conwy]] Inside are the most complete set of medieval royal rooms in Wales.[[cite:pl-cadw-conwy]]",
   "## Good Friday, 1401",
   "On Good Friday 1401, while the garrison was at church, Rhys and Gwilym ap Tudur of Penmynydd, Owain Glyndŵr’s cousins, took Conwy Castle with a handful of men and held it for weeks.",
   "## Visiting",
   "Cadw cares for the castle, part of the World Heritage Site of Edward’s castles in Gwynedd with Beaumaris, Harlech and Caernarfon.[[cite:pl-cadw-conwy]] You can walk much of the town walls, and Plas Mawr is a few minutes away."],
  ["## Ei godi mewn pedair blynedd",
   "Cododd Edward I a’i brif saer maen Iago o San Siôr Gastell Conwy a muriau’r dref rhwng 1283 ac 1287, mewn pedair blynedd anhygoel. Mae wyth tŵr uchel yn codi o’r graig, ac mae 0.8 milltir o furiau’n dal i amgylchynu’r dref.[[cite:pl-cadw-conwy]] Y tu mewn mae’r set fwyaf cyflawn o ystafelloedd brenhinol canoloesol yng Nghymru.[[cite:pl-cadw-conwy]]",
   "## Dydd Gwener y Groglith, 1401",
   "Ar Ddydd Gwener y Groglith 1401, tra oedd y gwarchodlu yn yr eglwys, cipiodd Rhys a Gwilym ap Tudur o Benmynydd, cefndryd Owain Glyndŵr, Gastell Conwy gyda llond llaw o wŷr a’i ddal am wythnosau.",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell, rhan o Safle Treftadaeth y Byd cestyll Edward yng Ngwynedd gyda Biwmares, Harlech a Chaernarfon.[[cite:pl-cadw-conwy]] Gallwch gerdded llawer o furiau’r dref, ac mae Plas Mawr ychydig funudau i ffwrdd."]),

 "plasmawr": (
  ["## A Welshman’s town house",
   "Robert Wynn, a younger son of a Gwynedd family, made his fortune serving Tudor diplomats at the courts of Europe. He came home, bought a house in Conwy for £200, and between 1576 and 1585 made it into Plas Mawr.[[cite:pl-cadw-plasmawr]]",
   "Its plasterwork, painted in bright colours, carries his initials R.W. all through the house.[[cite:pl-cadw-plasmawr]] Historians call it the finest surviving town house of the Elizabethan age, and the most complete memorial to Elizabethan Wales.",
   "## Visiting",
   "From 1887 to 1993 it was the home of the Royal Cambrian Academy; Cadw has cared for it since. It opens from March to the start of November, and the Elizabethan garden has been recreated.[[cite:pl-cadw-plasmawr]]"],
  ["## Tŷ tref Cymro",
   "Gwnaeth Robert Wynn, mab iau i deulu o Wynedd, ei ffortiwn yn gwasanaethu diplomyddion y Tuduriaid yn llysoedd Ewrop. Daeth adref, prynu tŷ yng Nghonwy am £200, a rhwng 1576 ac 1585 ei droi’n Blas Mawr.[[cite:pl-cadw-plasmawr]]",
   "Mae ei waith plastr, wedi’i baentio mewn lliwiau llachar, yn dwyn ei lythrennau R.W. drwy’r tŷ i gyd.[[cite:pl-cadw-plasmawr]] Mae haneswyr yn ei alw’n dŷ tref gorau oes Elisabeth sydd wedi goroesi, a’r gofeb fwyaf cyflawn i Gymru Elisabethaidd.",
   "## Ymweld",
   "O 1887 i 1993 roedd yn gartref i’r Academi Gymreig Frenhinol; Cadw sydd wedi gofalu amdano ers hynny. Mae ar agor o fis Mawrth hyd ddechrau Tachwedd, ac mae’r ardd Elisabethaidd wedi’i hail-greu.[[cite:pl-cadw-plasmawr]]"]),

 "beaumaris": (
  ["## The castle to end all castles",
   "Beaumaris was the last royal castle Edward I built in Wales, designed by James of St George after Conwy, Caernarfon and Harlech. It has four rings of defences and a water-filled moat with its own dock.[[cite:pl-cadw-beaumaris]]",
   "Money ran out and war in Scotland drew the king away, and by the 1320s building had stopped. It was never finished.[[cite:pl-cadw-beaumaris]]",
   "## Visiting",
   "Cadw cares for the castle, part of the World Heritage Site of Edward’s castles in Gwynedd.[[cite:pl-cadw-beaumaris]]"],
  ["## Y castell i roi terfyn ar bob castell",
   "Biwmares oedd y castell brenhinol olaf a gododd Edward I yng Nghymru, wedi’i gynllunio gan Iago o San Siôr ar ôl Conwy, Caernarfon a Harlech. Mae ganddo bedwar cylch o amddiffynfeydd a ffos ddŵr gyda’i doc ei hun.[[cite:pl-cadw-beaumaris]]",
   "Rhedodd yr arian allan a thynnodd rhyfel yn yr Alban y brenin i ffwrdd, ac erbyn y 1320au roedd yr adeiladu wedi peidio. Ni orffennwyd ef erioed.[[cite:pl-cadw-beaumaris]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell, rhan o Safle Treftadaeth y Byd cestyll Edward yng Ngwynedd.[[cite:pl-cadw-beaumaris]]"]),

 "rhuddlan": (
  ["## A Welsh court, then a royal castle",
   "Long before the castle, Rhuddlan was a court of Gruffudd ap Llywelyn, the only king to rule all Wales, until Harold Godwinson attacked it in the winter of 1062 to 1063.",
   "Edward I began the castle in 1277, the first of James of St George’s concentric castles, walls within walls. Hundreds of men were set to deepen and move the river Clwyd so that ships could reach it.[[cite:pl-cadw-rhuddlan]] The new town’s grid of streets can still be traced in Rhuddlan today.[[cite:pl-cadw-rhuddlan]]",
   "## Visiting",
   "Cadw cares for the castle; there is an entry charge."],
  ["## Llys Cymreig, yna castell brenhinol",
   "Ymhell cyn y castell, roedd Rhuddlan yn llys i Ruffudd ap Llywelyn, yr unig frenin i reoli Cymru gyfan, nes i Harold Godwinson ymosod arno yng ngaeaf 1062 i 1063.",
   "Dechreuodd Edward I y castell yn 1277, y cyntaf o gestyll consentrig Iago o San Siôr, muriau o fewn muriau. Gosodwyd cannoedd o ddynion i ddyfnhau a symud afon Clwyd er mwyn i longau ei gyrraedd.[[cite:pl-cadw-rhuddlan]] Gellir olrhain grid strydoedd y dref newydd yn Rhuddlan heddiw.[[cite:pl-cadw-rhuddlan]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell; mae tâl mynediad."]),

 "caerffili": (
  ["## Built because of Llywelyn",
   "Gilbert de Clare began Caerphilly Castle in 1268 because of the rising power of Llywelyn ap Gruffudd, Prince of Wales. Llywelyn never built it, but he was the reason for it, and twice he tried to pull it down before it was finished.[[cite:pl-cadw-caerffili]]",
   "It covers about 30 acres, second only to Windsor in all Britain.[[cite:pl-cadw-caerffili]] Its south-east tower, left leaning by gunpowder in the Civil War, tilts further than the tower of Pisa.[[cite:pl-cadw-caerffili]]",
   "## Visiting",
   "Cadw cares for the castle, ringed by its lakes in the middle of the town."],
  ["## Ei godi o achos Llywelyn",
   "Dechreuodd Gilbert de Clare Gastell Caerffili yn 1268 o achos grym cynyddol Llywelyn ap Gruffudd, Tywysog Cymru. Nid Llywelyn a’i cododd, ond ef oedd y rheswm drosto, a dwywaith ceisiodd ei dynnu i lawr cyn ei orffen.[[cite:pl-cadw-caerffili]]",
   "Mae’n gorchuddio tua 30 erw, yn ail yn unig i Windsor ym Mhrydain gyfan.[[cite:pl-cadw-caerffili]] Mae ei dŵr de-ddwyreiniol, a adawyd yn gwyro gan bowdr gwn yn y Rhyfel Cartref, yn gwyro’n fwy na thŵr Pisa.[[cite:pl-cadw-caerffili]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell, a’i lynnoedd o’i amgylch yng nghanol y dref."]),

 "rhaglan": (
  ["## The castle of the Welsh lords of Gwent",
   "Sir William ap Thomas, the Blue Knight of Gwent, built the moated Great Tower in 1435. His son Sir William Herbert, Earl of Pembroke, added the great gatehouse.[[cite:pl-cadw-rhaglan]] Welsh poets, Guto’r Glyn among them, sang the praises of the Herberts of Raglan.",
   "Under the earls of Worcester it became a great country house, with a long gallery and one of the finest Renaissance gardens in Britain.[[cite:pl-cadw-rhaglan]]",
   "## The siege",
   "In the Civil War its garrison of 800 held out through one of the longest sieges of the war before Parliament took it and slighted it.[[cite:pl-cadw-rhaglan]]",
   "## Visiting",
   "Cadw cares for the castle; there is an entry charge."],
  ["## Castell arglwyddi Cymreig Gwent",
   "Cododd Syr William ap Thomas, y Marchog Glas o Went, y Tŵr Mawr a’i ffos yn 1435. Ychwanegodd ei fab Syr William Herbert, Iarll Penfro, y porthdy mawr.[[cite:pl-cadw-rhaglan]] Canodd beirdd Cymru, Guto’r Glyn yn eu plith, glod Herbertiaid Rhaglan.",
   "Dan ieirll Caerwrangon daeth yn blasty mawr, gydag oriel hir ac un o erddi Dadeni gorau Prydain.[[cite:pl-cadw-rhaglan]]",
   "## Y gwarchae",
   "Yn y Rhyfel Cartref daliodd ei gwarchodlu o 800 eu tir drwy un o warchaeau hwyaf y rhyfel cyn i’r Senedd ei gipio a’i ddymchwel.[[cite:pl-cadw-rhaglan]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell; mae tâl mynediad."]),

 "chepstow": (
  ["## One of the first Norman strongholds",
   "Building began at Chepstow in 1067, the year after Hastings, under Earl William fitz Osbern, a close friend of William the Conqueror. It is one of the first Norman strongholds in Wales.[[cite:pl-cadw-chepstow]]",
   "For more than six centuries it was home to some of the richest and most powerful men of the medieval and Tudor ages, William Marshal and Roger Bigod among them. It declined after the Civil War.[[cite:pl-cadw-chepstow]]",
   "## Visiting",
   "Cadw cares for the castle on its cliff above the Wye; Tintern Abbey is a few miles up the valley."],
  ["## Un o gadarnleoedd Normanaidd cyntaf",
   "Dechreuwyd adeiladu yng Nghas-gwent yn 1067, y flwyddyn ar ôl Hastings, dan yr Iarll William fitz Osbern, cyfaill agos i Wiliam y Gorchfygwr. Mae’n un o gadarnleoedd Normanaidd cyntaf Cymru.[[cite:pl-cadw-chepstow]]",
   "Am dros chwe chanrif bu’n gartref i rai o wŷr cyfoethocaf a mwyaf grymus yr Oesoedd Canol a chyfnod y Tuduriaid, William Marshal a Roger Bigod yn eu plith. Dirywiodd ar ôl y Rhyfel Cartref.[[cite:pl-cadw-chepstow]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y castell ar ei glogwyn uwchben afon Gwy; mae Abaty Tyndyrn ychydig filltiroedd i fyny’r dyffryn."]),

 "penfro": (
  ["## Where Henry Tudor was born",
   "Henry Tudor, the future Henry VII, was born in Pembroke Castle on 28 January 1457. His mother, Margaret Beaufort, was a young widow: his father Edmund had died the year before. She had been taken in by Edmund’s brother Jasper Tudor, to whom Henry VI had given the castle and the earldom of Pembroke in 1454.[[cite:pl-pembroke-henry]]",
   "The Henry VII Tower above Westgate Hill was long thought to be the room of his birth; recent digging suggests a Tudor mansion at its foot is more likely.[[cite:pl-pembroke-henry]] Twenty-eight years later Henry landed at Mill Bay, not far away, and marched through Wales to Bosworth.",
   "## Visiting",
   "The castle is run by its own trust. It is open every day, with free guided tours at 11am and 1pm.[[cite:pl-pembroke-henry]]"],
  ["## Lle ganed Harri Tudur",
   "Ganed Harri Tudur, Harri VII yn ddiweddarach, yng Nghastell Penfro ar 28 Ionawr 1457. Gweddw ifanc oedd ei fam, Margaret Beaufort: roedd ei dad Edmwnd wedi marw’r flwyddyn cynt. Roedd brawd Edmwnd, Siasbar Tudur, wedi ei chymryd i mewn; roedd Harri VI wedi rhoi’r castell ac iarllaeth Penfro iddo yn 1454.[[cite:pl-pembroke-henry]]",
   "Credid ers tro mai yn Nhŵr Harri VII uwchben Westgate Hill y’i ganed; mae cloddio diweddar yn awgrymu bod plasty Tuduraidd wrth ei droed yn fwy tebygol.[[cite:pl-pembroke-henry]] Wyth mlynedd ar hugain yn ddiweddarach glaniodd Harri ym Mae’r Felin, heb fod ymhell, a gorymdeithio drwy Gymru i Bosworth.",
   "## Ymweld",
   "Ymddiriedolaeth y castell ei hun sy’n ei redeg. Mae ar agor bob dydd, gyda theithiau tywys am ddim am 11am ac 1pm.[[cite:pl-pembroke-henry]]"]),

 "chirk": (
  ["## A castle of the March",
   "Chirk is a Marcher castle of the 1200s, one of a line of fortresses built along the border to hold the Welsh under English rule.[[cite:pl-nt-chirk]] From 1595 it was the home of the Myddelton family for more than 400 years.[[cite:pl-nt-chirk]]",
   "Visitors still enter through the white iron Davies gates, and part of Offa’s Dyke runs through the estate.[[cite:pl-nt-chirk]]",
   "## Visiting",
   "The National Trust cares for the castle; the castle and gardens are paid, while the estate and car park are free.[[cite:pl-nt-chirk]]"],
  ["## Castell y Mers",
   "Castell y Mers o’r 1200au yw’r Waun, un o res o gaerau a godwyd ar hyd y ffin i ddal y Cymry dan reolaeth Lloegr.[[cite:pl-nt-chirk]] O 1595 bu’n gartref i deulu Myddelton am fwy na 400 mlynedd.[[cite:pl-nt-chirk]]",
   "Mae ymwelwyr yn dal i fynd i mewn drwy gatiau haearn gwyn Davies, ac mae rhan o Glawdd Offa yn rhedeg drwy’r ystad.[[cite:pl-nt-chirk]]",
   "## Ymweld",
   "Yr Ymddiriedolaeth Genedlaethol sy’n gofalu am y castell; mae tâl am y castell a’r gerddi, ond mae’r ystad a’r maes parcio am ddim.[[cite:pl-nt-chirk]]"]),

 "tretower": (
  ["## From tower to court",
   "Tretower takes its name from the great round tower of Roger Picard II. Over two centuries from about 1100 the Picards rose from Norman newcomers to powerful lords in Wales.[[cite:pl-cadw-tretower]]",
   "Across the green, Sir Roger Vaughan and his descendants built the court, whose name became a byword for magnificence. In the Wars of the Roses Sir Roger was among the most powerful men in Wales, and Welsh poets came to Tretower to drink his wine and praise their host.[[cite:pl-cadw-tretower]]",
   "## Visiting",
   "Cadw cares for the court and castle. The great hall is laid out for a feast of the 1460s, and the garden has been replanted as it was in the 1400s, with Sir Roger’s white roses of York.[[cite:pl-cadw-tretower]]"],
  ["## O dŵr i lys",
   "Daw enw Tretŵr o dŵr crwn mawr Roger Picard II. Dros ddwy ganrif o tua 1100 cododd y Picardiaid o fod yn Normaniaid newydd i fod yn arglwyddi grymus yng Nghymru.[[cite:pl-cadw-tretower]]",
   "Ar draws y lawnt, cododd Syr Roger Vaughan a’i ddisgynyddion y llys, a daeth ei enw’n gyfystyr â gwychder. Yn Rhyfeloedd y Rhosynnau roedd Syr Roger ymysg gwŷr mwyaf grymus Cymru, a deuai beirdd Cymru i Dretŵr i yfed ei win a chanu clod eu noddwr.[[cite:pl-cadw-tretower]]",
   "## Ymweld",
   "Cadw sy’n gofalu am y llys a’r castell. Mae’r neuadd fawr wedi’i gosod ar gyfer gwledd o’r 1460au, ac mae’r ardd wedi’i hailblannu fel yr oedd yn y 1400au, gyda rhosynnau gwyn Efrog Syr Roger.[[cite:pl-cadw-tretower]]"]),

 "penmynydd": (
  ["## The cradle of the Tudors",
   "Penmynydd, ‘the top of the mountain’, was home to the Tudors of Penmynydd. Tudur ap Goronwy’s son Maredudd was the father of Owain Tudur, who served in Henry V’s army and married Catherine of Valois, Henry’s widow. Their grandson Henry Tudor became King Henry VII.",
   "Plas Penmynydd was rebuilt in 1576 by Richard Owen Tudor, of the senior Tudor line. The village is also known for its almshouses of the early 1600s.",
   "## Visiting",
   "Plas Penmynydd is a private house. The almshouses and the parish church of St Gredifael are in the village."],
  ["## Crud y Tuduriaid",
   "Penmynydd oedd cartref Tuduriaid Penmynydd. Mab Tudur ap Goronwy, Maredudd, oedd tad Owain Tudur, a wasanaethodd ym myddin Harri V a phriodi Catrin o Valois, gweddw Harri. Daeth eu hŵyr Harri Tudur yn Frenin Harri VII.",
   "Ailgodwyd Plas Penmynydd yn 1576 gan Richard Owen Tudor, o brif linach y Tuduriaid. Mae’r pentref hefyd yn adnabyddus am ei elusendai o ddechrau’r 1600au.",
   "## Ymweld",
   "Tŷ preifat yw Plas Penmynydd. Mae’r elusendai ac eglwys blwyf Gredifael yn y pentref."]),

 "tymawrwybrnant": (
  ["## The birthplace of the Welsh Bible",
   "Tŷ Mawr Wybrnant, in the Wybrnant valley above Penmachno, is the birthplace of Bishop William Morgan, the first to translate the whole Bible into Welsh.[[cite:pl-nt-wybrnant]] His Bible of 1588 gave Wales one standard, beautiful Welsh for every church in the land, and helped the language live.",
   "The National Trust has restored the house to how it probably looked in the 1500s. When it is open, an original 1588 Bible is shown in the farmhouse, and the library holds hundreds of Bibles in many languages.[[cite:pl-nt-wybrnant]]",
   "## Visiting",
   "The garden and walks are open every day; the house and library open on set days from April to September. Use postcode LL24 0UG for the village and follow the brown signs.[[cite:pl-nt-wybrnant]]"],
  ["## Man geni’r Beibl Cymraeg",
   "Tŷ Mawr Wybrnant, yng nghwm Wybrnant uwchben Penmachno, yw man geni’r Esgob William Morgan, y cyntaf i gyfieithu’r Beibl cyfan i’r Gymraeg.[[cite:pl-nt-wybrnant]] Rhoddodd ei Feibl yn 1588 un Gymraeg safonol, hardd i bob eglwys yn y wlad, a helpu’r iaith i fyw.",
   "Mae’r Ymddiriedolaeth Genedlaethol wedi adfer y tŷ i’r ffordd yr oedd yn edrych yn y 1500au, yn ôl pob tebyg. Pan fydd ar agor, dangosir Beibl gwreiddiol 1588 yn y ffermdy, ac mae’r llyfrgell yn cadw cannoedd o Feiblau mewn llawer o ieithoedd.[[cite:pl-nt-wybrnant]]",
   "## Ymweld",
   "Mae’r ardd a’r llwybrau ar agor bob dydd; mae’r tŷ a’r llyfrgell ar agor ar ddyddiau penodol o Ebrill i Fedi. Defnyddiwch y cod post LL24 0UG ar gyfer y pentref a dilynwch yr arwyddion brown.[[cite:pl-nt-wybrnant]]"]),

 "erddig": (
  ["## A house that remembered its servants",
   "For nearly 200 years the Yorke family of Erddig remembered the people who worked for them in a unique collection of portraits, photographs and verses.[[cite:pl-nt-erddig]] Gardeners, carpenters, cooks and housemaids look out from the walls, named and honoured.",
   "The house, of the late 1600s, was saved from ruin in the 1970s. Today it holds some 30,000 objects in an estate of about 1,200 acres.[[cite:pl-nt-erddig]]",
   "## Visiting",
   "The National Trust cares for Erddig; the house and garden are paid, while the park and car park are free.[[cite:pl-nt-erddig]]"],
  ["## Tŷ a gofiodd ei weision",
   "Am bron i 200 mlynedd cofiai teulu Yorke Erddig y bobl a weithiai iddynt mewn casgliad unigryw o bortreadau, ffotograffau a phenillion.[[cite:pl-nt-erddig]] Mae garddwyr, seiri, cogyddion a morynion yn edrych allan o’r muriau, wedi’u henwi a’u hanrhydeddu.",
   "Achubwyd y tŷ, o ddiwedd y 1600au, rhag adfeilio yn y 1970au. Heddiw mae’n cadw rhyw 30,000 o wrthrychau mewn ystad o tua 1,200 erw.[[cite:pl-nt-erddig]]",
   "## Ymweld",
   "Yr Ymddiriedolaeth Genedlaethol sy’n gofalu am Erddig; mae tâl am y tŷ a’r ardd, ond mae’r parc a’r maes parcio am ddim.[[cite:pl-nt-erddig]]"]),

 "penrhyn": (
  ["## A castle built on slate and sugar",
   "Penrhyn Castle, a vast neo-Norman castle, was built between 1820 and 1837 as the home of the Pennant family. Its wealth came from the slate quarry at Bethesda and from sugar plantations in Jamaica.[[cite:pl-nt-penrhyn]]",
   "## The quarrymen’s stand",
   "From 1900 to 1903 the quarrymen of Bethesda stood together in the Penrhyn quarry dispute, the longest-running industrial dispute in British history.[[cite:pl-nt-penrhyn]] Many homes in the village showed a card in the window: Nid oes bradwr yn y tŷ hwn, there is no traitor in this house.",
   "## Visiting",
   "The National Trust cares for the castle and grounds, and tells the stories of the quarry and the plantations as well as the family.[[cite:pl-nt-penrhyn]]"],
  ["## Castell a godwyd ar lechi a siwgr",
   "Codwyd Castell Penrhyn, castell neo-Normanaidd anferth, rhwng 1820 ac 1837 yn gartref i deulu Pennant. Daeth ei gyfoeth o chwarel lechi Bethesda ac o blanhigfeydd siwgr yn Jamaica.[[cite:pl-nt-penrhyn]]",
   "## Safiad y chwarelwyr",
   "O 1900 i 1903 safodd chwarelwyr Bethesda gyda’i gilydd yn Streic Fawr y Penrhyn, yr anghydfod diwydiannol hwyaf yn hanes Prydain.[[cite:pl-nt-penrhyn]] Dangosai llawer o gartrefi’r pentref gerdyn yn y ffenestr: Nid oes bradwr yn y tŷ hwn.",
   "## Ymweld",
   "Yr Ymddiriedolaeth Genedlaethol sy’n gofalu am y castell a’r tir, ac yn adrodd hanes y chwarel a’r planhigfeydd yn ogystal â’r teulu.[[cite:pl-nt-penrhyn]]"]),

 "bigpit": (
  ["## Down the pit",
   "Big Pit was a working coal mine from 1880 until 2 February 1980. It opened to visitors in 1983, and the underground tour takes you 90 metres below ground. Miner guides lead the way through a real coal mine.[[cite:pl-amg-bigpit]]",
   "It is part of the Blaenavon Industrial Landscape, named a World Heritage Site in 2000, the iron and coal country that helped make modern Wales.",
   "## Visiting",
   "Big Pit is part of Amgueddfa Cymru, and the museum is free; there is a small charge for the underground tour.[[cite:pl-amg-bigpit]]"],
  ["## I lawr y pwll",
   "Roedd y Pwll Mawr yn bwll glo gweithredol o 1880 tan 2 Chwefror 1980. Agorodd i ymwelwyr yn 1983, ac mae’r daith dan ddaear yn mynd â chi 90 metr dan y ddaear. Glowyr sy’n tywys y ffordd drwy bwll glo go iawn.[[cite:pl-amg-bigpit]]",
   "Mae’n rhan o Dirwedd Ddiwydiannol Blaenafon, a enwyd yn Safle Treftadaeth y Byd yn 2000, gwlad yr haearn a’r glo a helpodd i greu Cymru fodern.",
   "## Ymweld",
   "Mae’r Pwll Mawr yn rhan o Amgueddfa Cymru, ac mae’r amgueddfa am ddim; mae tâl bach am y daith dan ddaear.[[cite:pl-amg-bigpit]]"]),

 "llanystumdwy": (
  ["## The boy from Llanystumdwy",
   "David Lloyd George grew up at Highgate in Llanystumdwy, by the river Dwyfor. He became Prime Minister in 1916, the only Welsh-speaking Welshman ever to hold the office, and brought in the first old-age pensions.",
   "He grew up at Highgate, a cottage near the Lloyd George Museum. At the museum you can see the garden where he grew vegetables as a boy, the Treaty of Versailles, and ‘Lloyd George’s crown’, the first old-age pension paid in Wales.[[cite:pl-gwynedd-lg]]",
   "## Visiting",
   "Gwynedd Council runs the museum, open from April to October; there is an entry charge.[[cite:pl-gwynedd-lg]] Lloyd George is buried by the river nearby."],
  ["## Y bachgen o Lanystumdwy",
   "Magwyd David Lloyd George yn Highgate, Llanystumdwy, ger afon Dwyfor. Daeth yn Brif Weinidog yn 1916, yr unig Gymro Cymraeg erioed i ddal y swydd, a chyflwyno’r pensiynau henoed cyntaf.",
   "Magwyd ef yn Highgate, bwthyn ger Amgueddfa Lloyd George. Yn yr amgueddfa gallwch weld yr ardd lle tyfai lysiau’n fachgen, Cytundeb Versailles, a ‘choron Lloyd George’, y pensiwn henoed cyntaf a dalwyd yng Nghymru.[[cite:pl-gwynedd-lg]]",
   "## Ymweld",
   "Cyngor Gwynedd sy’n rhedeg yr amgueddfa, ar agor o Ebrill i Hydref; mae tâl mynediad.[[cite:pl-gwynedd-lg]] Mae Lloyd George wedi’i gladdu ger yr afon gerllaw."]),

 "wmc": (
  ["## In these stones horizons sing",
   "The Wales Millennium Centre opened in Cardiff Bay in 2004. Its front carries words by Gwyneth Lewis, the first National Poet of Wales: Creu gwir fel gwydr o ffwrnais awen, and In these stones horizons sing.[[cite:pl-wmc-building]]",
   "The building is clad in 2,000 tonnes of Welsh slate, reclaimed from the waste tips of the quarries, laid over 4,500 tonnes of steel.[[cite:pl-wmc-building]] It is home to the Welsh National Opera and to companies that perform in Welsh and English.",
   "## Visiting",
   "The centre is on Bute Place in Cardiff Bay, a short walk from the Senedd."],
  ["## Creu gwir fel gwydr o ffwrnais awen",
   "Agorodd Canolfan Mileniwm Cymru ym Mae Caerdydd yn 2004. Ar ei blaen mae geiriau gan Gwyneth Lewis, Bardd Cenedlaethol cyntaf Cymru: Creu gwir fel gwydr o ffwrnais awen, ac In these stones horizons sing.[[cite:pl-wmc-building]]",
   "Mae’r adeilad wedi’i orchuddio â 2,000 tunnell o lechi Cymru, a achubwyd o domenni gwastraff y chwareli, dros 4,500 tunnell o ddur.[[cite:pl-wmc-building]] Mae’n gartref i Opera Cenedlaethol Cymru ac i gwmnïau sy’n perfformio yn Gymraeg ac yn Saesneg.",
   "## Ymweld",
   "Mae’r ganolfan ar Stryd Bute ym Mae Caerdydd, taith gerdded fer o’r Senedd."]),

 "botanic": (
  ["## A national garden",
   "The National Botanic Garden of Wales opened in May 2000 at Llanarthne in the Tywi valley. It stands on the Middleton Hall estate, which Sir William Paxton bought in 1789 and made into a water park of lakes, cascades and reservoirs; his tower for Nelson, Paxton’s Tower, still looks down on it.",
   "Its Great Glasshouse, by Foster and Partners, stands near the site of Paxton’s mansion and is the largest single-span glasshouse in the world.",
   "## Visiting",
   "The garden is open all year; there is an entry charge."],
  ["## Gardd genedlaethol",
   "Agorodd Gardd Fotaneg Genedlaethol Cymru ym Mai 2000 yn Llanarthne yn nyffryn Tywi. Mae ar ystad Middleton, a brynodd Syr William Paxton yn 1789 a’i throi’n barc dŵr o lynnoedd, rhaeadrau a chronfeydd; mae ei dŵr i Nelson, Tŵr Paxton, yn dal i edrych i lawr arni.",
   "Mae ei Thŷ Gwydr Mawr, gan Foster and Partners, ger safle plasty Paxton a dyma’r tŷ gwydr un rhychwant mwyaf yn y byd.",
   "## Ymweld",
   "Mae’r ardd ar agor drwy’r flwyddyn; mae tâl mynediad."]),
})

PEOPLE.update({
 "sycharth": ["owain-glyndwr", "iolo-goch", "catrin-glyndwr"],
 "glyndyfrdwy": ["owain-glyndwr", "iolo-goch", "madog-ap-maredudd"],
 "pilleth": ["owain-glyndwr", "catrin-glyndwr", "rhys-gethin"],
 "pennal": ["owain-glyndwr"],
 "conwy": ["rhys-ap-tudur", "gwilym-ap-tudur", "owain-glyndwr"],
 "rhuddlan": ["gruffudd-ap-llywelyn"],
 "caerffili": ["llywelyn-ap-gruffudd", "llywelyn-bren"],
 "rhaglan": ["william-herbert", "guto-r-glyn"],
 "penfro": ["harri-tudur", "jasper-tudor", "john-poyer"],
 "penmynydd": ["owain-tudur", "harri-tudur", "rhys-ap-tudur", "gwilym-ap-tudur"],
 "tymawrwybrnant": ["william-morgan"],
 "tretower": ["roger-vaughan"],
 "llanystumdwy": ["lloyd-george", "megan-lloyd-george"],
 "wmc": ["gwyneth-lewis"],
 "penrhyn": ["thomas-pennant"],
})

LINKS.update({
 "sycharth": [("court-sycharth.html", "Walk through Sycharth in 3D", "Cerdded drwy Sycharth mewn 3D"), ("court-glyndyfrdwy.html", "Glyndyfrdwy in 3D", "Glyndyfrdwy mewn 3D"), ("story-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr"), ("ride-glyndwr.html", "Ride with Glyndŵr, 1400", "Marchogaeth gyda Glyndŵr, 1400")],
 "garthcelyn": [("court-aber.html", "Walk through Garth Celyn in 3D", "Cerdded drwy Garth Celyn mewn 3D")],
 "dolwyddelan": [("court-dolwyddelan.html", "Walk through Dolwyddelan in 3D", "Cerdded drwy Ddolwyddelan mewn 3D")],
 "pilleth": [("story-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr")],
 "pennal": [("story-glyndwr.html", "Owain Glyndŵr", "Owain Glyndŵr")],
 "penmynydd": [("trail-tudors.html", "The Tudor trail", "Llwybr y Tuduriaid")],
 "penfro": [("trail-tudors.html", "The Tudor trail", "Llwybr y Tuduriaid")],
})


def _nt(key, title, slug, note_en, note_cy):
    return key, dict(short=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"), t=title, by=("National Trust", "Yr Ymddiriedolaeth Genedlaethol"),
                     note=(note_en, note_cy), url="https://www.nationaltrust.org.uk/visit/wales/" + slug, lang="en")


CITES.update(dict([
 _cadw("pl-cadw-conwy", "Conwy Castle", "Castell Conwy", "conwy-castle",
       "Cadw’s page: built with the town walls by Edward I and James of St George in 1283–87, a ‘barely believable four years’; eight towers; 0.8 miles of walls; the most intact medieval royal apartments in Wales; World Heritage Site.",
       "Tudalen Cadw: codwyd gyda muriau’r dref gan Edward I ac Iago o San Siôr yn 1283–87, mewn pedair blynedd; wyth tŵr; 0.8 milltir o furiau; yr ystafelloedd brenhinol canoloesol mwyaf cyflawn yng Nghymru; Safle Treftadaeth y Byd."),
 _cadw("pl-cadw-plasmawr", "Plas Mawr", "Plas Mawr", "plas-mawr",
       "Cadw’s page: Robert Wynn made his fortune serving Tudor diplomats; bought a Conwy house for £200 and transformed it in 1576–85; painted plasterwork with his initials; later a courthouse, school and gallery; Elizabethan garden recreated; opens March to early November.",
       "Tudalen Cadw: gwnaeth Robert Wynn ei ffortiwn yn gwasanaethu diplomyddion y Tuduriaid; prynodd dŷ yng Nghonwy am £200 a’i drawsnewid yn 1576–85; gwaith plastr wedi’i baentio â’i lythrennau; ail-grewyd yr ardd Elisabethaidd."),
 _cadw("pl-cadw-beaumaris", "Beaumaris Castle", "Castell Biwmares", "beaumaris-castle",
       "Cadw’s page: Edward I’s last royal fortress in Wales; James of St George; four concentric rings and a moat with its own dock; building stalled by the 1320s, never finished; World Heritage Site.",
       "Tudalen Cadw: caer frenhinol olaf Edward I yng Nghymru; Iago o San Siôr; pedwar cylch consentrig a ffos â’i doc ei hun; peidiodd yr adeiladu erbyn y 1320au, ni orffennwyd erioed; Safle Treftadaeth y Byd."),
 _cadw("pl-cadw-rhuddlan", "Rhuddlan Castle", "Castell Rhuddlan", "rhuddlan-castle",
       "Cadw’s page: begun in 1277, the first of James of St George’s concentric castles; the river Clwyd deepened and diverted; the planned town’s grid still visible.",
       "Tudalen Cadw: dechreuwyd yn 1277, y cyntaf o gestyll consentrig Iago o San Siôr; dyfnhawyd afon Clwyd a newid ei chwrs; mae grid y dref yn dal i’w weld."),
 _cadw("pl-cadw-caerffili", "Caerphilly Castle", "Castell Caerffili", "caerphilly-castle",
       "Cadw’s page: begun by Gilbert de Clare in 1268 in response to Llywelyn ap Gruffudd, who twice tried to knock it down; about 30 acres, second only to Windsor; Hugh Despenser’s great hall; the leaning tower, ‘even wonkier than that of Pisa’.",
       "Tudalen Cadw: dechreuwyd gan Gilbert de Clare yn 1268 mewn ymateb i Lywelyn ap Gruffudd, a geisiodd ei ddymchwel ddwywaith; tua 30 erw, yn ail i Windsor; y tŵr sy’n gwyro, yn fwy na Pisa."),
 _cadw("pl-cadw-rhaglan", "Raglan Castle", "Castell Rhaglan", "raglan-castle",
       "Cadw’s page: Sir William ap Thomas, the ‘blue knight of Gwent’, built the Great Tower in 1435; William Herbert, Earl of Pembroke, added the gatehouse; the earls of Worcester’s long gallery and Renaissance garden; a garrison of 800 in one of the longest sieges of the Civil War.",
       "Tudalen Cadw: cododd Syr William ap Thomas, y ‘marchog glas o Went’, y Tŵr Mawr yn 1435; ychwanegodd William Herbert y porthdy; oriel hir a gardd Dadeni ieirll Caerwrangon; gwarchodlu o 800 yn un o warchaeau hwyaf y Rhyfel Cartref."),
 _cadw("pl-cadw-chepstow", "Chepstow Castle", "Castell Cas-gwent", "chepstow-castle",
       "Cadw’s page: begun in 1067 by Earl William fitz Osbern, friend of William the Conqueror; one of the first Norman strongholds in Wales; home for six centuries to William Marshal, Roger Bigod and others; declined after the Civil War.",
       "Tudalen Cadw: dechreuwyd yn 1067 gan yr Iarll William fitz Osbern, cyfaill Wiliam y Gorchfygwr; un o gadarnleoedd Normanaidd cyntaf Cymru; cartref am chwe chanrif i William Marshal, Roger Bigod ac eraill."),
 _cadw("pl-cadw-tretower", "Tretower Court and Castle", "Llys a Chastell Tretŵr", "tretower-court-and-castle",
       "Cadw’s page: the round tower of Roger Picard II; the Picards’ rise from about 1100; Sir Roger Vaughan’s court, ‘a byword for magnificence’; Welsh poets praised their host; great hall laid out for a feast of the 1460s; garden with Yorkist white roses.",
       "Tudalen Cadw: tŵr crwn Roger Picard II; llys Syr Roger Vaughan, yn gyfystyr â gwychder; beirdd Cymru’n canmol eu noddwr; y neuadd fawr wedi’i gosod ar gyfer gwledd o’r 1460au; gardd â rhosynnau gwyn Efrog."),
 _nt("pl-nt-chirk", "Chirk Castle", "chirk-castle",
     "The Trust’s page: a 13th-century Marcher castle built to keep the Welsh under English rule; home of the Myddelton family for over 400 years from 1595; the white iron Davies gates; part of Offa’s Dyke on the estate; estate and parking free, castle and garden paid.",
     "Tudalen yr Ymddiriedolaeth: castell y Mers o’r drydedd ganrif ar ddeg; cartref teulu Myddelton am dros 400 mlynedd o 1595; gatiau haearn gwyn Davies; rhan o Glawdd Offa ar yr ystad."),
 _nt("pl-nt-erddig", "Erddig", "erddig",
     "The Trust’s page: the Yorke family remembered their staff for nearly 200 years in a unique collection of portraits, photographs and verses; saved from dereliction in the 1970s; about 30,000 items; about 1,200 acres.",
     "Tudalen yr Ymddiriedolaeth: cofiai teulu Yorke eu staff am bron i 200 mlynedd mewn casgliad unigryw o bortreadau, ffotograffau a phenillion; achubwyd rhag adfeilio yn y 1970au; tua 30,000 o eitemau; tua 1,200 erw."),
 _nt("pl-nt-penrhyn", "Penrhyn Castle and Garden", "penrhyn-castle-and-garden",
     "The Trust’s page: a vast neo-Norman castle of 1820–37, home of the Pennant family; wealth from slate and Jamaican sugar plantations; the Penrhyn quarry dispute of 1900–03, the longest-running industrial dispute in British history.",
     "Tudalen yr Ymddiriedolaeth: castell neo-Normanaidd anferth o 1820–37, cartref teulu Pennant; cyfoeth o lechi a phlanhigfeydd siwgr Jamaica; anghydfod chwarel y Penrhyn 1900–03, yr hwyaf yn hanes Prydain."),
 _nt("pl-nt-wybrnant", "Tŷ Mawr Wybrnant", "ty-mawr-wybrnant",
     "The Trust’s page: birthplace of Bishop William Morgan, translator of the Bible into Welsh; an original 1588 Bible shown in the farmhouse; a library of hundreds of Bibles; garden open daily, house on set days April to September; use LL24 0UG for satnav.",
     "Tudalen yr Ymddiriedolaeth: man geni’r Esgob William Morgan, cyfieithydd y Beibl i’r Gymraeg; Beibl gwreiddiol 1588 yn y ffermdy; llyfrgell o gannoedd o Feiblau; yr ardd ar agor bob dydd."),
 ("pl-amg-bigpit", dict(short=("Amgueddfa Cymru", "Amgueddfa Cymru"), t="Big Pit National Coal Museum", by=("Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru"),
     note=("The museum’s page: free entry; underground tours of a real coal mine with miner guides, for a small charge; postcode NP4 9XP.",
           "Tudalen yr amgueddfa: mynediad am ddim; teithiau dan ddaear mewn pwll glo go iawn gyda glowyr yn tywys, am dâl bach; cod post NP4 9XP."),
     url="https://museum.wales/bigpit/", lang="en")),
 ("pl-pembroke-henry", dict(short=("Pembroke Castle", "Castell Penfro"), t="Birthplace of Henry VII", by=("Pembroke Castle Trust", "Ymddiriedolaeth Castell Penfro"),
     note=("Henry VII born in the castle on 28 January 1457; Margaret Beaufort a young widow after Edmund died in 1456; Jasper Tudor given the castle and earldom in 1454; the Henry VII Tower, or perhaps a Tudor mansion at its foot; open daily with free guided tours.",
           "Ganed Harri VII yn y castell ar 28 Ionawr 1457; Margaret Beaufort yn weddw ifanc ar ôl i Edmwnd farw yn 1456; rhoddwyd y castell a’r iarllaeth i Siasbar Tudur yn 1454; Tŵr Harri VII, neu efallai blasty Tuduraidd wrth ei droed."),
     url="https://pembrokecastle.co.uk/history/birthplace-of-henry-vii/", lang="en")),
 ("pl-gwynedd-lg", dict(short=("Gwynedd Council", "Cyngor Gwynedd"), t="The Lloyd George Museum", by=("Gwynedd Council", "Cyngor Gwynedd"),
     note=("Highgate, Lloyd George’s childhood home; the garden where he grew vegetables; the Versailles Treaty; ‘Lloyd George’s crown’, the first old age pension paid in Wales; open April to October; LL52 0SH.",
           "Highgate, cartref plentyndod Lloyd George; yr ardd lle tyfai lysiau; Cytundeb Versailles; ‘coron Lloyd George’, y pensiwn henoed cyntaf a dalwyd yng Nghymru; ar agor Ebrill i Hydref."),
     url="https://www.gwynedd.llyw.cymru/en-gb/libraries-archives-and-culture/museums-and-the-arts/the-lloyd-george-museum", lang="en")),
 ("pl-wmc-building", dict(short=("Wales Millennium Centre", "Canolfan Mileniwm Cymru"), t="Our building", by=("Wales Millennium Centre", "Canolfan Mileniwm Cymru"),
     note=("Opened in 2004; the inscription ‘In These Stones, Horizons Sing’ by Gwyneth Lewis, former National Poet of Wales; 2,000 tonnes of recycled Welsh slate over 4,500 tonnes of steel; Bute Place, CF10 5AL.",
           "Agorwyd yn 2004; yr arysgrif gan Gwyneth Lewis, cyn-Fardd Cenedlaethol Cymru; 2,000 tunnell o lechi Cymru wedi’u hailgylchu dros 4,500 tunnell o ddur; Stryd Bute, CF10 5AL."),
     url="https://www.wmc.org.uk/en/what-we-do/our-building-and-people/our-building", lang="en")),
 _wiki("pl-wiki-sycharth", "Sycharth", "Sycharth",
       "Owain Glyndŵr’s principal residence and birthplace, inherited in 1369; Iolo Goch’s nine halls with tiled roofs and chimneys; 1960s excavation found two timber halls on the mound; burned in May 1403 by Prince Henry, who wrote to his father that he found it empty; managed by Cadw, with a small car park near the B4580.",
       "Prif gartref a man geni Owain Glyndŵr, a etifeddwyd yn 1369; naw neuadd Iolo Goch; cloddio’r 1960au; llosgwyd ym Mai 1403 gan y Tywysog Harri; Cadw sy’n ei reoli, gyda maes parcio bach ger y B4580."),
 _wiki("pl-wiki-bryn-glas", "Battle of Bryn Glas", "Battle_of_Bryn_Glas",
       "22 June 1402 near Pilleth; one of the greatest Welsh victories over an English army in open field; Welsh longbowmen in Mortimer’s army changed sides; Mortimer captured, not ransomed, married Catrin; Wellingtonia trees mark the burial site; St Mary’s church and well.",
       "22 Mehefin 1402 ger Pilleth; un o fuddugoliaethau mwyaf y Cymry; saethwyr bwa hir Cymreig ym myddin Mortimer yn newid ochr; Mortimer yn cael ei ddal ac yn priodi Catrin; coed Wellingtonia’n nodi’r beddau; eglwys y Santes Fair a’i ffynnon."),
 _wiki("pl-wiki-pennal", "Pennal", "Pennal",
       "Owain Glyndŵr wrote the Pennal Letter here in 1406 to the King of France, ‘a policy document for an independent Wales in the Middle Ages’; shown at the National Library of Wales in 2000; campaign for its return.",
       "Ysgrifennodd Owain Glyndŵr Lythyr Pennal yma yn 1406 at Frenin Ffrainc, polisi ar gyfer Cymru annibynnol; dangoswyd yn y Llyfrgell Genedlaethol yn 2000; ymgyrch iddo ddychwelyd."),
 _wiki("pl-wiki-plasmawr", "Plas Mawr", "Plas_Mawr",
       "Built by Robert Wynn in three phases, 1576–85; ‘the finest surviving town house of the Elizabethan era’ (Rick Turner); ‘the most perfect and the most complete memorial to Elizabethan Wales’ (Peter Smith); Royal Cambrian Academy 1887–1993; then Cadw.",
       "Codwyd gan Robert Wynn mewn tri chyfnod, 1576–85; y tŷ tref Elisabethaidd gorau sydd wedi goroesi; y gofeb fwyaf cyflawn i Gymru Elisabethaidd; yr Academi Gymreig Frenhinol 1887–1993; yna Cadw."),
 _wiki("pl-wiki-penmynydd", "Penmynydd", "Penmynydd",
       "Home of the Tudors of Penmynydd; Tudur ap Goronwy, Maredudd, Owen Tudor who married Catherine of Valois, and their grandson Henry VII; Plas Penmynydd built 1576 by Richard Owen Tudor; almshouses of the early 1600s.",
       "Cartref Tuduriaid Penmynydd; Tudur ap Goronwy, Maredudd, Owain Tudur a briododd Catrin o Valois, a’u hŵyr Harri VII; Plas Penmynydd 1576; elusendai o ddechrau’r 1600au."),
 _wiki("pl-wiki-wybrnant", "Tŷ Mawr Wybrnant", "Ty_Mawr_Wybrnant",
       "Birthplace of Bishop William Morgan, first translator of the whole Bible into Welsh; owned by the National Trust and restored to its probable 16th-century appearance; in the Wybrnant valley near Betws-y-Coed.",
       "Man geni’r Esgob William Morgan, cyfieithydd cyntaf y Beibl cyfan i’r Gymraeg; yn eiddo i’r Ymddiriedolaeth Genedlaethol ac wedi’i adfer i’w olwg yn yr unfed ganrif ar bymtheg."),
 _wiki("pl-wiki-bigpit", "Big Pit National Coal Museum", "Big_Pit_National_Coal_Museum",
       "A working coal mine 1880–1980, closed 2 February 1980; opened to visitors in 1983; underground tour 90 metres (300 ft) below ground; part of the Blaenavon Industrial Landscape World Heritage Site (2000).",
       "Pwll glo gweithredol 1880–1980; agorodd i ymwelwyr yn 1983; taith 90 metr dan ddaear; rhan o Safle Treftadaeth y Byd Tirwedd Ddiwydiannol Blaenafon (2000)."),
 _wiki("pl-wiki-botanic", "National Botanic Garden of Wales", "National_Botanic_Garden_of_Wales",
       "Opened May 2000 at Llanarthney; the Middleton Hall estate bought by William Paxton in 1789 and made a water park; Paxton’s Tower for Nelson, 1809; the Great Glasshouse by Foster and Partners, the world’s largest single-span glasshouse.",
       "Agorwyd Mai 2000 yn Llanarthne; ystad Middleton a brynwyd gan William Paxton yn 1789; Tŵr Paxton i Nelson, 1809; y Tŷ Gwydr Mawr gan Foster and Partners, y tŷ gwydr un rhychwant mwyaf yn y byd."),
]))


# Every batch above adds to CITES; this hands them all to src/cites.py, so it must stay at the end.
import cites as _CITES  # noqa: E402
for _k in CITES:
    if _k in _CITES.S and _CITES.S[_k] is not CITES[_k]:
        raise SystemExit(f"src/places3.py: source key {_k} is already used in src/cites.py")
_CITES.S.update(CITES)


# Mynydd Epynt and the clearing of 1940 (src/epynt.py)
LINKS["epynt"] = [("story-epynt.html", "Cofiwch Epynt: the clearing of the mountain, 1940", "Cofiwch Epynt: clirio’r mynydd, 1940")]
PEOPLE["epynt"] = ["john-penry", "iorwerth-peate", "jim-griffiths"]


# How Welsh Slate Roofed the World (src/slate.py): the Penrhyn quarry and Llechwedd on the map, and the long read on the
# pages of the slate places
import slate as _SLATE
NEW += [P(*_p) for _p in _SLATE.PLACES]
_SLATE_LINK = ("story-slate-roofing-the-world.html", "How Welsh Slate Roofed the World – and Why Bethesda Walked Out for Three Years",
               "Sut y Toeodd Llechi Cymru’r Byd – a Pham y Cerddodd Bethesda Allan am Dair Blynedd")
for _id in ("dinorwig", "penrhyn"):
    LINKS[_id] = [_SLATE_LINK] + LINKS.get(_id, [])
LINKS["penrhyn-quarry"] = [_SLATE_LINK, ("story-penrhyn-dispute.html", "Slate, solidarity and survival: reading the Penrhyn dispute", "Llechi, undod a goroesi: darllen anghydfod y Penrhyn"),
                           ("town-bethesda.html", "Bethesda", "Bethesda")]
LINKS["llechwedd"] = [_SLATE_LINK, ("town-blaenau-ffestiniog.html", "Blaenau Ffestiniog", "Blaenau Ffestiniog")]
PEOPLE["penrhyn-quarry"] = ["richard-pennant", "george-douglas-pennant", "w-j-parry", "arafon", "caradog-prichard"]
PEOPLE["penrhyn"] = PEOPLE.get("penrhyn", []) + ["richard-pennant", "george-douglas-pennant"]


# Silver in the hills (src/silver.py): Cwmystwyth, Aberystwyth Castle, Dyfi Furnace and Llywernog on the map, and the long
# read on their pages
import silver as _SILVER
NEW += [P(*_p) for _p in _SILVER.PLACES]
_SILVER_LINK = ("story-silver-and-lead.html", "Silver in the hills: the ‘Welsh Potosi’ and the King’s Mint at Aberystwyth",
                "Arian yn y bryniau: ‘Potosí Cymru’ a Bathdy’r Brenin yn Aberystwyth")
LINKS["cwmystwyth"] = [_SILVER_LINK, ("event-the-banc-tynddol-sun-disc.html", "The Banc Tynddol sun-disc", "Disg haul Banc Tynddol")]
LINKS["aberystwyth-castle"] = [_SILVER_LINK, ("event-the-kings-mint-at-aberystwyth.html", "The King’s Mint at Aberystwyth", "Bathdy’r Brenin yn Aberystwyth"),
                               ("town-aberystwyth.html", "Aberystwyth", "Aberystwyth")]
LINKS["dyfi-furnace"] = [_SILVER_LINK, ("town-machynlleth.html", "Machynlleth", "Machynlleth")]
LINKS["llywernog"] = [_SILVER_LINK]
PEOPLE["aberystwyth-castle"] = ["thomas-bushell"]
PEOPLE["cwmystwyth"] = []
PEOPLE["llywernog"] = ["hugh-myddelton", "carbery-pryse"]


# The Copper Kingdom (src/copper.py): Amlwch Port and the National Waterfront Museum on the map, and the long read on the
# pages of the copper places
import copper as _COPPER
NEW += [P(*_p) for _p in _COPPER.PLACES]
_COPPER_LINK = ("story-copper-kingdom.html", "The Copper Kingdom: Anglesey’s red mountain and the furnaces of Swansea",
                "Teyrnas y Copr: mynydd coch Môn a ffwrneisi Abertawe")
LINKS["amlwch-port"] = [_COPPER_LINK, ("place-parys.html", "Mynydd Parys", "Mynydd Parys"), ("town-amlwch.html", "Amlwch", "Amlwch")]
LINKS["waterfront-museum"] = [_COPPER_LINK, ("place-hafod.html", "The Hafod-Morfa copperworks", "Gwaith copr yr Hafod-Morfa"),
                              ("town-swansea.html", "Swansea", "Abertawe")]
for _k in ("parys", "hafod", "orme"):
    LINKS[_k] = [_COPPER_LINK] + LINKS.get(_k, [])
_CPO_LINK = ("story-copperopolis.html", "Copperopolis: wealth, smoke and the wider world", "Copperopolis: cyfoeth, mwg a’r byd ehangach")
for _k in ("hafod", "parys", "waterfront-museum"):
    LINKS[_k] = LINKS[_k][:1] + [_CPO_LINK] + LINKS[_k][1:]
PEOPLE["amlwch-port"] = ["thomas-williams-llanidan", "jonathan-roose"]
PEOPLE["waterfront-museum"] = ["john-henry-vivian"]
PEOPLE["parys"] = PEOPLE.get("parys", []) + ["jonathan-roose"]
PEOPLE["hafod"] = PEOPLE.get("hafod", []) + ["john-henry-vivian"]
LINKS["greenfield"] = [_COPPER_LINK, ("place-basingwerk.html", "Basingwerk Abbey, in the same valley", "Abaty Dinas Basing, yn yr un cwm"),
                      ("place-parys.html", "Mynydd Parys, where the copper came from", "Mynydd Parys, o ble y daeth y copr"),
                      ("event-copper-bolts-for-the-navy.html", "Copper bolts for the navy, 1783", "Bolltau copr i’r llynges, 1783")]
LINKS["basingwerk"] = LINKS.get("basingwerk", []) + [("place-greenfield.html", "The Greenfield Valley copper mills, in the same valley", "Melinau copr Maes-glas, yn yr un cwm")]
PEOPLE["greenfield"] = ["thomas-williams-llanidan", "edward-hughes-kinmel"]
PEOPLE["parys"] = PEOPLE["parys"] + ["edward-hughes-kinmel"]

# Water and the drowned valleys (src/drowned.py): Lake Vyrnwy, the Elan Valley dams and the Cofiwch Dryweryn wall
import drowned as _DROWNED
NEW += [P(*_p) for _p in _DROWNED.PLACES]
_DRV_LINK = ("story-drowned-valleys.html", "Water and the drowned valleys: from Vyrnwy and Cwm Elan to Capel Celyn",
             "Dŵr a’r cymoedd a foddwyd: o Efyrnwy a Chwm Elan i Gapel Celyn")
_TRY_LINK = ("story-tryweryn.html", "Cofiwch Dryweryn: the drowning of Capel Celyn", "Cofiwch Dryweryn: boddi Capel Celyn")
LINKS["vyrnwy"] = [_DRV_LINK, ("story-llanwddyn.html", "The Drowning of Llanwddyn and Lake Vyrnwy", "Boddi Llanwddyn a Llyn Efyrnwy"), ("event-llanwddyn-drowned-for-liverpool.html", "Llanwddyn drowned for Liverpool, 1888", "Boddi Llanwddyn i Lerpwl, 1888"),
                   ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan")]
LINKS["elan"] = [_DRV_LINK, ("event-the-elan-valley-water-opens.html", "The Elan Valley water opens, 1904", "Agor dŵr Cwm Elan, 1904"),
                 ("town-rhayader.html", "Rhayader", "Rhaeadr Gwy"), ("place-vyrnwy.html", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn")]
LINKS["cofiwch-dryweryn"] = [_TRY_LINK, _DRV_LINK, ("place-celyn.html", "Capel Celyn", "Capel Celyn"),
                             ("event-cofiwch-dryweryn-across-wales.html", "Cofiwch Dryweryn across Wales, 2019", "Cofiwch Dryweryn ledled Cymru, 2019")]
LINKS["celyn"] = [_DRV_LINK, ("place-cofiwch-dryweryn.html", "The Cofiwch Dryweryn wall at Llanrhystud", "Mur Cofiwch Dryweryn yn Llanrhystud")] + LINKS.get("celyn", [])
PEOPLE["vyrnwy"] = []
PEOPLE["elan"] = ["james-mansergh"]
PEOPLE["cofiwch-dryweryn"] = ["meic-stephens"]
PEOPLE["celyn"] = PEOPLE.get("celyn", []) + ["meic-stephens"]
# The dams and reservoirs of Wales (src/dams.py, Ifan 27 Nov 2026): Llyn Brianne first
import dams as _DAMS
NEW += [P(*_p) for _p in _DAMS.PLACES]
for _k, _v in _DAMS.LINKS.items():
    LINKS[_k] = _v
for _k, _v in _DAMS.PEOPLE.items():
    PEOPLE[_k] = _v
for _k in ("vyrnwy", "elan", "celyn"):
    LINKS[_k] = LINKS[_k] + [_DAMS.LINKS["brianne"][0]]
LINKS["elan"] = LINKS["elan"] + [("place-brianne.html", "Llyn Brianne, the tallest dam in Britain", "Llyn Brianne, yr argae talaf ym Mhrydain")]
# The museums of Wales (src/museums.py, Ifan 29 Nov 2026): new museum pages; the hub is src/museumshub.py
import museums as _MUS
NEW += [P(*_p) for _p in _MUS.PLACES]
for _k, _v in _MUS.LINKS.items():
    LINKS[_k] = _v
for _k, _v in _MUS.PEOPLE.items():
    PEOPLE[_k] = _v
LINKS["library"] = LINKS.get("library", []) + [_MUS.HUB] + [_l for _l in _MUS.LIBRARY_LINKS if _l[0] not in {_x[0] for _x in LINKS.get("library", [])}]
for _k in ("stfagans", "bigpit", "margam", "waterfront-museum", "newtown-textile-museum", "dinorwig"):
    LINKS[_k] = LINKS.get(_k, []) + [_MUS.HUB]
LINKS["dinorwig"] = LINKS["dinorwig"] + [("place-slate-museum.html", "The National Slate Museum at Gilfach Ddu", "Amgueddfa Lechi Cymru yng Ngilfach Ddu")]
LINKS["stfagans"] = LINKS["stfagans"] + [("place-national-museum-cardiff.html", "National Museum Cardiff", "Amgueddfa Genedlaethol Caerdydd")]
LINKS["margam"] = LINKS["margam"] + [("place-margam-castle.html", "Margam Castle, the Talbots’ house in the park", "Castell Margam, tŷ’r Talbotiaid yn y parc")]
# The universities and colleges of Wales (src/unis.py, Ifan 4 Dec 2026); the hub is src/unishub.py
import unis as _UNIS
NEW += [P(*_p) for _p in _UNIS.PLACES]
for _k, _v in _UNIS.LINKS.items():
    LINKS[_k] = _v
for _k, _v in _UNIS.PEOPLE.items():
    PEOPLE[_k] = _v
# The cantrefi of Wales (src/cantrefs.py, Ifan 8 Dec 2026); the hub is src/cantrefhub.py
import cantrefs as _CANTREFS
NEW += [P(*_p) for _p in _CANTREFS.PLACES]
for _k, _v in _CANTREFS.LINKS.items():
    LINKS[_k] = _v
for _k, _v in _CANTREFS.PEOPLE.items():
    PEOPLE[_k] = _v
# Wool, flannel and the looms of Wales (src/wool.py): the National Wool Museum and the Newtown Textile Museum
import wool as _WOOLPL
NEW += [P(*_p) for _p in _WOOLPL.PLACES]
_WOOL_LINK = ("story-wool-and-the-looms.html", "Wool, flannel and the looms of Wales: from the border markets to mail order",
              "Gwlân, gwlanen a gwyddiau Cymru: o farchnadoedd y ffin i archebu drwy’r post")
LINKS["wool-museum"] = [_WOOL_LINK, ("event-the-mills-of-the-west.html", "The mills of the west, 1890s", "Melinau’r gorllewin, y 1890au"),
                        ("event-the-national-wool-museum-is-founded.html", "The National Wool Museum is founded, 1976", "Sefydlu Amgueddfa Wlân Cymru, 1976")]
LINKS["newtown-textile-museum"] = [_WOOL_LINK, ("town-newtown.html", "Newtown", "Y Drenewydd"),
                                   ("event-mail-order-is-born.html", "Mail order is born", "Geni archebu drwy’r post"),
                                   ("event-the-llanidloes-rising.html", "The Llanidloes rising, 1839", "Gwrthryfel Llanidloes, 1839")]
LINKS["wool-museum"] = LINKS["wool-museum"] + [_MUS.HUB]
PEOPLE["wool-museum"] = ["j-geraint-jenkins"]
PEOPLE["newtown-textile-museum"] = ["pryce-pryce-jones", "robert-owen"]
# Iron and tinplate (src/iron.py): Cyfarthfa Castle, the Dowlais ironworks, the Kidwelly tinplate works
import iron as _IRONPL
NEW += [P(*_p) for _p in _IRONPL.PLACES]
_IRON_LINK = ("story-iron-and-tinplate.html", "Iron and tinplate: how Welsh furnaces and rolling mills built the industrial world",
              "Haearn a thunplat: sut yr adeiladodd ffwrneisi a melinau rholio Cymru’r byd diwydiannol")
LINKS["cyfarthfa-castle"] = [_IRON_LINK, ("person-richard-crawshay.html", "Richard Crawshay of Cyfarthfa", "Richard Crawshay o Gyfarthfa"),
                             ("story-merthyr-rising.html", "Iron, Power and Protest: Merthyr and the Rising of 1831", "Haearn, Grym a Phrotest: Merthyr a Gwrthryfel 1831"),
                             ("place-merthyr.html", "Merthyr Tydfil", "Merthyr Tudful")]
LINKS["dowlais-ironworks"] = [_IRON_LINK, ("person-lady-charlotte-guest.html", "Lady Charlotte Guest", "Yr Arglwyddes Charlotte Guest"),
                              ("event-dowlais-biggest-in-the-world.html", "Dowlais, biggest in the world", "Dowlais, y mwyaf yn y byd"),
                              ("place-merthyr.html", "Merthyr Tydfil", "Merthyr Tudful")]
LINKS["kidwelly-tinplate"] = [_IRON_LINK, ("person-john-hanbury.html", "John Hanbury, father of British tinplate", "John Hanbury, tad tunplat Prydain"),
                              ("event-tinopolis.html", "Tinopolis", "Tre’r Sosban"), ("event-the-mckinley-tariff.html", "The McKinley tariff, 1890", "Tariff McKinley, 1890"),
                              ("place-kidwelly.html", "Kidwelly Castle", "Castell Cydweli")]
PEOPLE["cyfarthfa-castle"] = ["richard-crawshay", "william-crawshay-ii"]
PEOPLE["dowlais-ironworks"] = ["lady-charlotte-guest"]
PEOPLE["kidwelly-tinplate"] = ["john-hanbury"]

# The Welsh longhouse (src/longhouse.py): Cilewent and Hendre'r-ywydd Uchaf stand at St Fagans
LINKS["stfagans"] = [("story-welsh-longhouse.html", "The Welsh longhouse: people and cattle under one roof", "Y tŷ hir: pobl a gwartheg dan yr un to")] + LINKS.get("stfagans", [])
# The medieval hall-houses and the cottages of Wales (src/hallhouse.py, src/cottages.py)
LINKS["tretower"] = [("story-hall-houses.html", "Halls of the uchelwyr: the great medieval houses of Wales", "Neuaddau’r uchelwyr: tai mawr canoloesol Cymru")] + LINKS.get("tretower", [])
LINKS["llanthony"] = [("story-hall-houses.html", "Llwyn Celyn, the hall of 1420 on Llanthony’s lands", "Llwyn Celyn, neuadd 1420 ar dir Llanddewi Nant Hodni")] + LINKS.get("llanthony", [])
LINKS["stfagans"] = [("story-cottages.html", "Cottages of Wales: Llainfadyn and Nant Wallter", "Bythynnod Cymru: Llainfadyn a Nant Wallter"),
                     ("topic-buildings.html", "Houses and buildings of Wales", "Tai ac adeiladau Cymru")] + LINKS.get("stfagans", [])
# The chapels of Wales and the ironworkers' terraces (src/chapels.py, src/terraces.py)
LINKS["llanfaches"] = [("story-chapels.html", "Chapels of Wales: from Maesyronnen to the Tabernacl", "Capeli Cymru: o Faesyronnen i’r Tabernacl")] + LINKS.get("llanfaches", [])
LINKS["blaenavon"] = [("story-terraces.html", "Stack Square and the ironworkers’ terraces", "Stack Square a thai teras y gweithwyr haearn")] + LINKS.get("blaenavon", [])
LINKS["blaenavon"] = LINKS["blaenavon"] + [_IRON_LINK]
LINKS["merthyr"] = [_IRON_LINK, ("story-terraces.html", "Rhyd-y-car and the ironworkers’ terraces", "Rhyd-y-car a thai teras y gweithwyr haearn")] + LINKS.get("merthyr", [])
LINKS["stfagans"] = [("story-chapels.html", "Pen-rhiw, the barn that became a chapel", "Pen-rhiw, yr ysgubor a ddaeth yn gapel"),
                     ("story-terraces.html", "Rhyd-y-car: six houses, two hundred years", "Rhyd-y-car: chwe thŷ, dau gan mlynedd")] + LINKS.get("stfagans", [])
# The great houses of the Welsh gentry and the old churches of Wales (src/gentry.py, src/oldchurches.py)
LINKS["plasmawr"] = [("story-gentry-houses.html", "Plas and manor: Plas Mawr, Gwydir and the great houses of the Welsh gentry", "Plastai’r uchelwyr: Plas Mawr, Gwydir a thai mawr bonedd Cymru")] + LINKS.get("plasmawr", [])
LINKS["conwy"] = [("story-gentry-houses.html", "Plas Mawr, Robert Wynn’s great house inside the walls", "Plas Mawr, tŷ mawr Robert Wynn y tu mewn i’r muriau")] + LINKS.get("conwy", [])
LINKS["pennantmelangell"] = [("story-old-churches.html", "The shrine of Melangell and the old churches of Wales", "Creirfa Melangell a hen eglwysi Cymru")] + LINKS.get("pennantmelangell", [])
LINKS["stfagans"] = [("story-old-churches.html", "St Teilo’s, the painted church rebuilt at the museum", "Eglwys Sant Teilo, yr eglwys liwgar a ailgodwyd yn yr amgueddfa")] + LINKS.get("stfagans", [])

# Wales at War (src/ww2.py): the Italian chapel at Henllan Bridge
import ww2 as _WW2PL
NEW += [P(*_p) for _p in _WW2PL.PLACES]
LINKS["henllan-chapel"] = [("story-home-front-wales.html", "The Home Front in Wales, 1939–1945", "Y Ffrynt Cartref yng Nghymru, 1939–1945"),
                           ("story-wales-at-war.html", "Wales at War, 1939–1945", "Cymru yn y Rhyfel, 1939–1945"),
                           ("topic-war.html", "War and defence: the topic guide", "Rhyfel ac amddiffyn: y canllaw pwnc")]

# The Civil War in Wales (src/civilwar.py): Golden Grove (Gelli Aur), home of the Earl of Carbery
import civilwar as _CWPL
NEW += [P(*_p) for _p in _CWPL.PLACES]
LINKS["golden-grove"] = [("story-civil-war.html", "The Civil War in Wales, 1642–1660", "Y Rhyfel Cartref yng Nghymru, 1642–1660"),
                         ("person-richard-vaughan-carbery.html", "Richard Vaughan, Earl of Carbery", "Richard Vaughan, Iarll Carbery"),
                         ("story-kingdom-divided.html", "A kingdom divided: Wales and the coming of the Civil War", "Teyrnas ranedig: Cymru a dyfodiad y Rhyfel Cartref")]
# Newport Cathedral, St Woolos (outside audit, 28 Nov 2026: the Cathedrals list lacked it); text in place_long_cathedral_newport.py
NEW += [P("newport-cathedral", "Newport Cathedral, St Woolos", "Eglwys Gadeiriol Casnewydd, Gwynllyw", "saints", 51.5831, -2.9985, "c. AD 500", "cross", "",
          "The cathedral of the Diocese of Monmouth on Stow Hill, the church of Gwynllyw, king of Gwynllŵg, whose name became Woolos. A Norman arch on Roman columns from Caerleon, the tower of Jasper Tudor, and the graves of the Chartists of 1839.",
          "Eglwys gadeiriol Esgobaeth Mynwy ar Allt Stow, eglwys Gwynllyw, brenin Gwynllŵg. Bwa Normanaidd ar golofnau Rhufeinig o Gaerllion, tŵr Siasbar Tudur, a beddau Siartwyr 1839.")]
LINKS["newport-cathedral"] = [("churches.html", "Cathedrals, abbeys and churches of Wales", "Eglwysi cadeiriol, abatai ac eglwysi Cymru"),
                              ("place-westgate.html", "The Westgate and the Newport Rising of 1839", "Y Westgate a Gwrthryfel Casnewydd 1839"),
                              ("place-caerleon.html", "Caerleon, where the arch’s Roman columns came from", "Caerllion, o ble daeth colofnau Rhufeinig y bwa")]
PEOPLE["newport-cathedral"] = ["gwynllyw", "gwladys", "cadog", "tathan", "jasper-tudor", "john-frost"]
LINKS["westgate"] = LINKS.get("westgate", []) + [("place-newport-cathedral.html", "Newport Cathedral, where ten of the Chartists lie", "Eglwys Gadeiriol Casnewydd, lle gorwedd deg o’r Siartwyr")]
