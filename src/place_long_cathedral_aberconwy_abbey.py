"""Abaty Aberconwy, Aberconwy Abbey (with Maenan): the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026:
"add all the cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is
"aberconwy-abbey" (a new place, its line in src/places2.py). Conwy Castle has its own page, place-conwy.html, and the
Treaty of Aberconwy its event page, event-treaty-of-aberconwy.html.

New sources, prefix abc- (read 16 Dec 2026): Monastic Wales site records for Aberconwy (site 22) and Maenan (site 23) and
its event records for Maenan (events 104, 774 and 778); Cadw's listed-building report for St Mary's church, Conwy (3353);
the Dictionary of Welsh Biography on Dafydd ab Owain (died 1512), abbot of Aberconwy and bishop of St Asaph; and J. Beverley
Smith, 'Llywelyn's Hall at Conwy', Archaeologia Cambrensis 160 (2011), pp. 205-218 (Archaeology Data Service). Keys
already in the repo are reused: g05-monwales-aberconwy, g04-dhi-aberconwy, g04-bj-1240, me-llew-dwb, cw-register,
cw-brut-aberconwy, cw-rymer-1277, cw-rymer-1283, cw-brut-1277, cw-morris-1283, cw-wylie-conwy, g07-lloyd-1277,
g23-lewis-conwy, g23-lewis-llanrwst, e8a-gwydir-chapel, gh-gw-cadw, lp-conwy-coflein, cf-arl-cadw-conwy.
Middle way: Monastic Wales gives the founding as 24 July 1186 and the move to Conwy as about 1192 (Lewis's 1185 and
Cadw's 1197 are not used); Maenan closed in March 1537 (Monastic Wales, DHI; Coflein's 1538 not used). Not used: the
1199 charter date and the 40,000 acres (found only in Wikipedia-derived pages); Elis Wynn's grant of 1563 (same)."""
from person_long_common import src

LONG, CITES = {}, {}

_MW_BY = ("Monastic Wales database (Bangor, Cardiff and Aberystwyth universities)",
          "Cronfa ddata Monastic Wales (prifysgolion Bangor, Caerdydd ac Aberystwyth)")

CITES["abc-mw-site"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Aberconwy (Abbey)", _MW_BY[0], _MW_BY[1],
    "Founded on 24 July 1186 and colonised by monks from Strata Florida; the community first settled at Rhedynog Felen "
    "and moved about 1192 because of the harsh conditions there; patrons and benefactors: Rhodri ab Owain Gwynedd, "
    "Gruffudd ap Cynan, Llywelyn ab Iorwerth (about 1200, the township of Nanhwynain), Dafydd ap Llywelyn and Llywelyn ap "
    "Gruffudd (about 1255, the tithes of Llanbadrig, to reward the monks’ loyalty); 1216, Hywel ap Gruffudd buried there; "
    "1245, the abbey sacked and its church destroyed by Henry III’s men; 1277, the Treaty of Aberconwy sealed at the "
    "abbey; 1280, the Cistercian General Chapter agreed to the abbot’s request for prayers for Dafydd ap Gruffudd and his "
    "wife; 1281, the monks gave Llywelyn ap Gruffudd £40 in gratitude for his kindness; 1283, Edward I quartered at the "
    "abbey from 13 March to 9 May; standing remains: the parish church of St Mary, Conwy, occupies the site of the abbey "
    "church and keeps some medieval work in its east and west walls.",
    "Fe’i sefydlwyd ar 24 Gorffennaf 1186 a’i wladychu gan fynaich o Ystrad Fflur; ymsefydlodd y gymuned gyntaf yn "
    "Rhedynog Felen a symud tua 1192 oherwydd caledi’r lle; noddwyr a chymwynaswyr: Rhodri ab Owain Gwynedd, Gruffudd ap "
    "Cynan, Llywelyn ab Iorwerth (tua 1200, trefgordd Nanhwynain), Dafydd ap Llywelyn a Llywelyn ap Gruffudd (tua 1255, "
    "degwm Llanbadrig, yn wobr am deyrngarwch y mynaich); 1216, claddu Hywel ap Gruffudd yno; 1245, ysbeilio’r abaty a "
    "dinistrio’i eglwys gan wŷr Harri III; 1277, selio Cytundeb Aberconwy yn yr abaty; 1280, cytunodd Cabidwl Cyffredinol "
    "y Sistersiaid i gais yr abad am weddïau dros Ddafydd ap Gruffudd a’i wraig; 1281, rhoddodd y mynaich £40 i Lywelyn ap "
    "Gruffudd o ddiolch am ei garedigrwydd; 1283, lletyodd Edward I yn yr abaty o 13 Mawrth hyd 9 Mai; olion: saif eglwys "
    "blwyf y Santes Fair, Conwy, ar safle eglwys yr abaty, ac mae peth gwaith canoloesol yn ei muriau dwyreiniol a "
    "gorllewinol.",
    url="https://www.monasticwales.org/site/22")

CITES["abc-mw-maenan"] = src(
    "Monastic Wales", "Monastic Wales", "Site details: Maenan (Abbey), also known as Aberconwy 2", _MW_BY[0], _MW_BY[1],
    "Cistercian, dedicated to the Virgin Mary, in the medieval diocese of St Asaph, daughter of Strata Florida; in "
    "1283–1284 Edward I made the community move to Maenan so that he could build a castle and a walled town at "
    "Aberconwy, and the monks stayed at Maenan until the Dissolution; Edward regarded the move as a refoundation and saw "
    "himself as the abbey’s royal patron; October 1284, Edward I and his queen visited the newly built monastery; 1291, "
    "the Taxatio gave its income as £76 15s 8d; 1379, the poll tax names the abbot, the prior and four monks; c. 1535, "
    "the Valor Ecclesiasticus gave its net income as £162; March 1537, closed in the Suppression; people: Dafydd ab "
    "Owain, abbot and bishop of St Asaph, Lewys Môn, resident bard, and Tudur Aled; remains: a nineteenth-century hotel "
    "stands on the site and the abbey seems to have lain east of it; the plan of the thirteenth-century church is known "
    "from excavations in 1924, 1963 and 1968.",
    "Sistersaidd, wedi’i gysegru i’r Forwyn Fair, yn esgobaeth ganoloesol Llanelwy, merch i Ystrad Fflur; yn 1283–1284 "
    "gorfododd Edward I y gymuned i symud i Faenan er mwyn codi castell a thref gaerog yn Aberconwy, ac arhosodd y "
    "mynaich ym Maenan hyd y Diddymu; ystyriai Edward y symud yn ailsefydlu, ac ef ei hun yn noddwr brenhinol yr abaty; "
    "Hydref 1284, ymwelodd Edward I a’i frenhines â’r fynachlog newydd; 1291, rhoes y Taxatio ei incwm yn £76 15s 8c; 1379, "
    "mae’r dreth y pen yn enwi’r abad, y prior a phedwar mynach; tua 1535, rhoes y Valor Ecclesiasticus ei incwm clir yn "
    "£162; Mawrth 1537, ei gau yn y Diddymu; pobl: Dafydd ab Owain, abad ac esgob Llanelwy, Lewys Môn, bardd a drigai "
    "yno, a Thudur Aled; olion: saif gwesty o’r bedwaredd ganrif ar bymtheg ar y safle, ac mae’n ymddangos i’r abaty fod "
    "i’r dwyrain ohono; mae cynllun eglwys y drydedd ganrif ar ddeg yn hysbys o gloddio yn 1924, 1963 a 1968.",
    url="https://www.monasticwales.org/site/23")

CITES["abc-mw-1537"] = src(
    "Monastic Wales", "Monastic Wales", "Maenan, 1537: Dissolution (event record)", _MW_BY[0], _MW_BY[1],
    "The abbey was one of the first casualties of the Suppression and was closed in March 1537; some materials from the "
    "destroyed site were used to help repair the justice’s hall in the borough of Caernarfon (D. M. Robinson (ed.), The "
    "Cistercian Abbeys of Britain, 1998, pp. 64–65).",
    "Roedd yr abaty ymhlith y cyntaf i’w ddiddymu, a’i gau ym mis Mawrth 1537; defnyddiwyd peth o ddeunydd y safle i "
    "helpu i atgyweirio neuadd yr ustus ym mwrdeistref Caernarfon (D. M. Robinson (gol.), The Cistercian Abbeys of "
    "Britain, 1998, tt. 64–65).",
    url="https://monasticwales.org/event/104")

CITES["abc-mw-1284"] = src(
    "Monastic Wales", "Monastic Wales", "Maenan, 1284: grant from Edward I (event record)", _MW_BY[0], _MW_BY[1],
    "Edward I awarded the abbey £100 to make good the damage the community had suffered in his campaigns, a large sum: "
    "only one of the other five Welsh houses received more from the king (D. M. Robinson, The Cistercians in Wales, 2006, "
    "p. 251).",
    "Dyfarnodd Edward I £100 i’r abaty i wneud iawn am y niwed a gafodd y gymuned yn ei ymgyrchoedd, swm mawr: dim ond un "
    "o’r pum tŷ Cymreig arall a gafodd fwy gan y brenin (D. M. Robinson, The Cistercians in Wales, 2006, t. 251).",
    url="https://monasticwales.org/event/774")

CITES["abc-mw-1401"] = src(
    "Monastic Wales", "Monastic Wales", "Maenan, c. 1401: damage in the rising (event record)", _MW_BY[0], _MW_BY[1],
    "The monastery suffered damage during the rising; in 1448 and 1449 the community was excused a payment to Henry VI "
    "because of its poverty and the cost of building, the monks saying that the monastery had been burned and their "
    "chalices, ornaments, books and vestments destroyed or carried off (Calendar of Patent Rolls 1446–1452, pp. 227, "
    "296; D. M. Robinson, The Cistercians in Wales, 2006, p. 251).",
    "Cafodd y fynachlog niwed yn ystod y gwrthryfel; yn 1448 ac 1449 esgusodwyd y gymuned rhag talu i Harri VI oherwydd "
    "ei thlodi a chost adeiladu, a dywedodd y mynaich fod y fynachlog wedi’i llosgi a’u caregl, eu haddurniadau, eu "
    "llyfrau a’u gwisgoedd wedi’u dinistrio neu eu dwyn (Calendar of Patent Rolls 1446–1452, tt. 227, 296; D. M. "
    "Robinson, The Cistercians in Wales, 2006, t. 251).",
    url="https://monasticwales.org/event/778")

CITES["abc-cadw-stmary"] = src(
    "Cadw, listed building 3353", "Cadw, adeilad rhestredig 3353", "Church of St Mary, Conwy (Grade I)",
    "Cadw, the Welsh Government’s historic environment service: full report for listed buildings",
    "Cadw, gwasanaeth amgylchedd hanesyddol Llywodraeth Cymru: adroddiad llawn adeiladau rhestredig",
    "The church of the Cistercian abbey, damaged in the war of 1282, became the parish church in 1284 when the borough "
    "of Conwy was created; the thirteenth-century fabric is part of the west front: the pointed west doorway, said to "
    "have been reused from the abbey’s chapter house, and the three stepped lights of the west window above it; the south "
    "transept was added in the mid fourteenth century; the rood screen bears the badge of Sir Richard Pole, constable of "
    "Conwy Castle 1488–1504; Sir Gilbert Scott restored the church in 1872; memorials include the Wynn tomb (Robert Wynn, "
    "died 1598) and a memorial with a marble bust to the sculptor John Gibson (1790–1866).",
    "Daeth eglwys yr abaty Sistersaidd, a ddifrodwyd yn rhyfel 1282, yn eglwys y plwyf yn 1284 pan grëwyd bwrdeistref "
    "Conwy; rhan o’r ffrynt gorllewinol yw gwaith y drydedd ganrif ar ddeg: y drws gorllewinol bwaog, y dywedir iddo ddod "
    "o gabidyldy’r abaty, a thri golau grisiog y ffenestr orllewinol uwch ei ben; ychwanegwyd y transept deheuol ganol y "
    "bedwaredd ganrif ar ddeg; mae bathodyn Syr Richard Pole, cwnstabl Castell Conwy 1488–1504, ar y groglen; adferodd "
    "Syr Gilbert Scott yr eglwys yn 1872; ymhlith y cofebion mae beddrod y Wynniaid (Robert Wynn, bu farw 1598) a chofeb â "
    "phenddelw farmor i’r cerflunydd John Gibson (1790–1866).",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=3353")

CITES["abc-dwb-dafydd"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur", "DAVID ab OWEN (died 1512), abbot and bishop",
    "Evan David Jones, Dictionary of Welsh Biography, National Library of Wales, 1959",
    "Evan David Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru, 1959",
    "Of Glasgoed in Meifod; studied canon and civil law at Oxford; abbot of Strata Marcella and of Strata Florida, then "
    "abbot of Aberconwy, which he kept after he was made bishop of St Asaph on 12 December 1503; he restored the abbey of "
    "Aberconwy and rebuilt the bishop’s palace at St Asaph; died 12 February 1512 and was buried in his cathedral; poets "
    "who sang to him include Guto’r Glyn, Tudur Aled, Lewys Môn, Ieuan Deulwyn and Bedo Brwynllys.",
    "O’r Glasgoed ym Meifod; astudiodd gyfraith ganon a sifil yn Rhydychen; abad Ystrad Marchell ac Ystrad Fflur, yna abad "
    "Aberconwy, a gadwodd wedi’i wneud yn esgob Llanelwy ar 12 Rhagfyr 1503; adferodd abaty Aberconwy ac ailgodi plas yr "
    "esgob yn Llanelwy; bu farw 12 Chwefror 1512 a’i gladdu yn ei eglwys gadeiriol; ymhlith y beirdd a ganodd iddo mae "
    "Guto’r Glyn, Tudur Aled, Lewys Môn, Ieuan Deulwyn a Bedo Brwynllys.",
    url="https://biography.wales/article/s-DAFY-ABO-1512")

CITES["abc-smith-hall"] = src(
    "Smith, Archaeologia Cambrensis, 2011", "Smith, Archaeologia Cambrensis, 2011", "Llywelyn’s Hall at Conwy",
    "J. Beverley Smith, Archaeologia Cambrensis 160 (2011), pp. 205–218; Archaeology Data Service",
    "J. Beverley Smith, Archaeologia Cambrensis 160 (2011), tt. 205–218; Archaeology Data Service",
    "When the monks sought Edward I’s confirmation of their lands, the charters they presented were those of Llywelyn ap "
    "Iorwerth alone among the princes, and the lands they held were theirs by the generosity of the princes of Gwynedd; "
    "Rhodri ab Owain Gwynedd gave much in the early years; documents of the princes were sealed at granges of the abbey "
    "such as Ardda, Hafod y Llan and Llanfair Rhyd Gastell; in 1278 a transcript of the proceedings at Dolforwyn in 1274 "
    "was sealed by Maredudd, abbot of Aberconwy, and Dafydd, dean of Arllechwedd, for Llywelyn ap Gruffudd’s case for "
    "Arwystli; Abbot Maredudd, like the bishops of Bangor and St Asaph, served as the prince’s envoy on important "
    "missions; work on the castle at Conwy began on a king’s order of 30 March 1283; by September 1283 the king had "
    "taken land at Maenan, on the east bank of the Conwy in the lordship of Denbigh, to give to the monks, and the General "
    "Chapter of the Cistercians had agreed to the move; by October 1284 Maredudd Crach and his brother Gwrgenau, Welsh "
    "tenants moved from Maenan, had been given the townships of Glyn and Gronant; the court of Gronant, centre of the "
    "commote of Arllechwedd Isaf, stood little more than four miles upstream in the parish of Caerhun, near the crossing at "
    "Tal-y-cafn, and its hall, the prince’s hall, was taken down and raised again at Conwy, where the building account of "
    "November 1285 to September 1286 names ‘the hall called the Prince’s Hall’ and a later account (work of 1294–1301) "
    "calls it ‘Llywelyn’s Hall’; in 1316 orders were given to dismantle ‘the old hall of Llywelyn’ and move it whole to "
    "Caernarfon, and the carpenter John le Mere rebuilt its timbers in the castle there.",
    "Pan geisiodd y mynaich gadarnhad Edward I i’w tiroedd, siarteri Llywelyn ab Iorwerth yn unig o’r tywysogion a "
    "gyflwynwyd ganddynt, ac roedd eu tiroedd yn eiddo iddynt drwy haelioni tywysogion Gwynedd; rhoddodd Rhodri ab Owain "
    "Gwynedd lawer yn y blynyddoedd cynnar; selid dogfennau’r tywysogion ym maenorau’r abaty fel Ardda, Hafod y Llan a "
    "Llanfair Rhyd Gastell; yn 1278 seliwyd copi o achos Dolforwyn (1274) gan Faredudd, abad Aberconwy, a Dafydd, deon "
    "Arllechwedd, ar gyfer achos Llywelyn ap Gruffudd am Arwystli; gwasanaethodd yr Abad Maredudd, fel esgobion Bangor a "
    "Llanelwy, yn gennad i’r tywysog ar negesau pwysig; dechreuwyd y castell yng Nghonwy ar orchymyn y brenin ar 30 "
    "Mawrth 1283; erbyn Medi 1283 roedd y brenin wedi cymryd tir ym Maenan, ar lan ddwyreiniol Conwy yn arglwyddiaeth "
    "Dinbych, i’w roi i’r mynaich, a Chabidwl Cyffredinol y Sistersiaid wedi cytuno i’r symud; erbyn Hydref 1284 roedd "
    "Maredudd Crach a’i frawd Gwrgenau, tenantiaid Cymreig a symudwyd o Faenan, wedi cael trefgorddau Glyn a Gronant; "
    "safai llys Gronant, canolfan cwmwd Arllechwedd Isaf, ychydig dros bedair milltir i fyny’r afon ym mhlwyf Caerhun, ger "
    "croesfan Tal-y-cafn, a thynnwyd ei neuadd, neuadd y tywysog, i lawr a’i hailgodi yng Nghonwy, lle mae cyfrif adeiladu "
    "Tachwedd 1285 hyd Fedi 1286 yn enwi ‘y neuadd a elwir Neuadd y Tywysog’ a chyfrif diweddarach (gwaith 1294–1301) yn ei "
    "galw’n ‘Neuadd Llywelyn’; yn 1316 gorchmynnwyd tynnu ‘hen neuadd Llywelyn’ i lawr a’i symud yn gyfan i Gaernarfon, ac "
    "ailgododd y saer John le Mere ei choed yn y castell yno.",
    url="https://archaeologydataservice.ac.uk/catalogue/adsdata/arch-3493-1/dissemination/160-2011/08-ArchCamb160_Smith_205-218.pdf")


LONG["aberconwy-abbey"] = dict(
    en=[
        "Abaty Aberconwy, Aberconwy Abbey, was the abbey of the princes of Gwynedd. For a hundred years its white monks "
        "prayed at the mouth of the river Conwy, under the mountains of Eryri, and in their church lay Llywelyn the Great, "
        "the greatest prince of the Cymry (the Welsh), with his sons around him. Its abbots carried the princes’ letters, "
        "kept their records and stood beside them in peace and war. When Edward I took the place for his castle, the monks "
        "carried their abbey seven miles up the valley to Maenan, and there it lived on until 1537.[[cite:abc-mw-site,g04-dhi-aberconwy,me-llew-dwb]]",
        "|| Founded | 24 July 1186, at Rhedynog Felen[[cite:abc-mw-site,cw-register]]",
        "|| Moved to Conwy | About 1192[[cite:abc-mw-site,g05-monwales-aberconwy]]",
        "|| Mother house | Strata Florida[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "|| Dedicated | To St Mary[[cite:abc-mw-maenan]]",
        "|| Great patron | Llywelyn the Great[[cite:me-llew-dwb,abc-smith-hall]]",
        "|| Moved to Maenan | 1283–4[[cite:abc-mw-maenan,g05-monwales-aberconwy]]",
        "|| Closed | March 1537[[cite:abc-mw-1537,g04-dhi-aberconwy]]",
        "## From Strata Florida to Rhedynog Felen",
        "The white monks of the Cistercian order came to Wales in the twelfth century, and the Welsh princes took them to "
        "their hearts. In the south the Lord Rhys had given Strata Florida its lands in the hills of Ceredigion, and from "
        "Strata Florida, in turn, a colony of monks went north into Gwynedd.[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "The abbey’s own chronicle gives the day. The monastery of Aberconwy, of the Cistercian order, was founded on the "
        "ninth day before the kalends of August, 24 July 1186.[[cite:cw-register]] The first monks settled at Rhedynog "
        "Felen, near Caernarfon, in the land of Arfon. The place was hard, and about 1192 the community moved east to a new "
        "home where the Conwy meets the sea.[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "## The Abbey at the Mouth of the Conwy",
        "The new site was well chosen. It stood on the west bank of the river, at the crossing between Gwynedd above Conwy "
        "and the lands to the east, with good land along the valley and the sea at its door. The first friends of the "
        "abbey were princes of the house of Owain Gwynedd: his son Rhodri ab Owain gave much in the early years, and so did "
        "Rhodri’s nephew Gruffudd ap Cynan.[[cite:abc-mw-site,abc-smith-hall]]",
        "Gruffudd ap Cynan chose to end his life among the monks. In 1200, the Welsh chronicle says, he died ‘after taking "
        "upon him the religious habit, at Aberconwy’, and it praises him as ‘the man who was known by all in the isle of "
        "Britain for the extent of his gifts, and his kindness and goodness’.[[cite:cw-brut-aberconwy]] From the very "
        "beginning, Aberconwy was where the princes of Gwynedd came to rest.",
        "## Llywelyn the Great and His Gifts",
        "The prince who made Aberconwy great was Llywelyn ab Iorwerth, Llywelyn the Great. Between 1199 and 1203 he "
        "brought the whole of Gwynedd under his rule, and in later years he styled himself Prince of Aberffraw and Lord of "
        "Snowdon.[[cite:me-llew-dwb]] About 1200 he gave the monks the township of Nanhwynain, deep in the mountains of "
        "Eryri.[[cite:abc-mw-site]] His charter to the abbey was remarkably generous, and under him Aberconwy became the "
        "most important monastery in north Wales.[[cite:g04-dhi-aberconwy]]",
        "The abbey’s chronicle remembers him as the prince who gave it ‘wide liberties and ample possessions’.[[cite:cw-register]] "
        "Generations later, when the monks went to Edward I to have their lands and their rights confirmed, the charters "
        "they laid before the king were Llywelyn’s, and his alone among the princes. The lands they held then were theirs "
        "by the generosity of the princes of Gwynedd, and Llywelyn stood for them all.[[cite:abc-smith-hall]]",
        "Those lands spread across Gwynedd. Like every Cistercian house, Aberconwy farmed through granges, outlying farms "
        "run by lay brothers and servants, and some of its granges were known places in the life of the princes: "
        "documents of state were sealed at the abbey’s granges of Ardda, Hafod y Llan and Llanfair Rhyd Gastell.[[cite:abc-smith-hall]] "
        "The Dictionary of Welsh Biography calls Llywelyn the abbey’s ‘greatest benefactor’.[[cite:me-llew-dwb]]",
        "## Princes at Rest",
        "Aberconwy became the burial church of the house of Gwynedd. Hywel ap Gruffudd ap Cynan, ‘an excellent young man, "
        "and beloved by all’, was buried there in 1216, and in 1230 young Llywelyn ap Maelgwn was ‘honourably buried at "
        "Aberconwy’.[[cite:cw-brut-aberconwy,abc-mw-site]]",
        "Llywelyn the Great died at Aberconwy on 11 April 1240. He had taken the habit of a monk shortly before his death, "
        "and he was buried in the abbey he had loved and enriched.[[cite:me-llew-dwb,g04-bj-1240,g05-monwales-aberconwy]] "
        "The abbey’s chronicle records the place: ‘this Llywelyn is buried in the monastery of Aberconwy, before the high "
        "altar’.[[cite:cw-register]]",
        "His son Dafydd ap Llywelyn, who followed him as prince, died at Aber in March 1246 and was buried with his father "
        "at Aberconwy.[[cite:g04-bj-1240]] Llywelyn’s elder son Gruffudd had died in 1244, falling from the Tower of "
        "London as he tried to escape from the king’s prison. In 1248 King Henry allowed the abbots of Strata Florida and "
        "Aberconwy to have his body, and they brought it home from London to lie at Aberconwy beside his kinsmen.[[cite:g04-bj-1240,abc-smith-hall]] "
        "Father and sons lay together in the abbey church by the Conwy.",
        "## War Comes to the Abbey, 1245",
        "In the war of 1245 Henry III brought his army to Deganwy, across the river. His soldiers crossed to Aberconwy, "
        "plundered the abbey and set it on fire, and Monastic Wales records that the church was destroyed.[[cite:abc-mw-site,g23-lewis-conwy]] "
        "The Cymry came down from the mountains and fell on the raiders as they went back laden with spoil, and drove many "
        "of them into the river.[[cite:g23-lewis-conwy]] The monks rebuilt, and the abbey stood again.",
        "## Abbots in the Service of the Prince",
        "Under Llywelyn ap Gruffudd, the last prince of Wales of the line of Gwynedd, the abbey served its prince as "
        "faithfully as ever. About 1255 he granted the monks the tithes of Llanbadrig in Anglesey, as a reward for their "
        "loyalty.[[cite:abc-mw-site,g05-monwales-aberconwy]] In 1274 the abbots of Aberconwy and six other Welsh houses "
        "wrote to the pope in Llywelyn’s defence.[[cite:g04-dhi-aberconwy]]",
        "The monks also helped to keep the prince’s records. In 1278, when Llywelyn was preparing his claim to the cantref "
        "of Arwystli, a copy of the proceedings held before his court at Dolforwyn in 1274 was sealed by Maredudd, abbot of "
        "Aberconwy, and Dafydd, dean of Arllechwedd. Abbot Maredudd, like the bishops of Bangor and St Asaph, went as the "
        "prince’s envoy on important missions.[[cite:abc-smith-hall,g04-dhi-aberconwy]]",
        "The friendship ran both ways. In 1280 the abbot asked the Cistercian General Chapter to remember the prince’s "
        "brother Dafydd ap Gruffudd and his wife in the prayers of the whole order, and the Chapter agreed. In 1281 the "
        "monks gave Llywelyn £40, in thanks for his kindness to them.[[cite:abc-mw-site]]",
        "## The Treaty of Aberconwy, 1277",
        "In 1277 Edward I made war on Llywelyn. The king’s army moved along the coast from Chester, building strongholds at "
        "Flint and Rhuddlan, while a fleet from the Cinque Ports took the harvest of Anglesey.[[cite:g07-lloyd-1277,cw-brut-1277]] "
        "The peace was made at the prince’s own abbey. The treaty was dated at Aberconwy on the Tuesday before the feast of "
        "St Martin, 9 November 1277, and Llywelyn sealed his ratification there the same day.[[cite:cw-rymer-1277,abc-mw-site]]",
        "Two of Llywelyn’s men, Tudur ab Ednyfed and Goronwy ab Heilyn, bargained for ‘Llywelyn son of Gruffudd, prince of "
        "Wales’. The prince gave up the Four Cantrefs east of the Conwy and kept Anglesey for a yearly payment, and matters "
        "arising in Wales were to be settled by the laws of Wales.[[cite:cw-rymer-1277]] He kept his title, his court and "
        "Gwynedd above Conwy, and the next year he married Eleanor de Montfort at Worcester.[[cite:g07-lloyd-1277,cw-brut-1277]]",
        "## Edward I at Aberconwy, 1283",
        "After Llywelyn was betrayed and killed near Builth in December 1282, the king came back to Aberconwy to stay. "
        "Edward I made the abbey his headquarters from 13 March to 9 May 1283, and dated his letters ‘from the abbey of "
        "Aberconwy’.[[cite:abc-mw-site,cw-rymer-1283,cw-morris-1283]] There, that spring, Einion ab Ynyr and his sons "
        "brought him the Croes Naid, the relic of the True Cross that the princes of Wales had kept as the treasure of their "
        "house.[[cite:cw-rymer-1283]]",
        "The king had already chosen the place for a castle. Work on Conwy Castle began on his order of 30 March 1283, and "
        "castle and walled town were raised as a single whole in a little over four years, by Master James of St George.[[cite:abc-smith-hall,lp-conwy-coflein,cf-arl-cadw-conwy]] "
        "The abbey stood in the way.",
        "## The Move to Maenan",
        "So the monks had to go. By September 1283 the king had taken land at Maenan, on the east bank of the Conwy in the "
        "lordship of Denbigh, to give to the abbey, and the General Chapter of the Cistercians had agreed to the move.[[cite:abc-smith-hall]] "
        "The abbey’s chronicle says that Edward, ‘wishing to make Wales more secure than before’, moved the abbey of "
        "Aberconwy, ‘built at the entrance of Snowdon’, raised a castle and a town there, and gave the monks Maenan with "
        "large sums for their new buildings and all their possessions.[[cite:cw-register]]",
        "The Welsh who farmed at Maenan were moved in their turn: by October 1284 Maredudd Crach and his brother Gwrgenau "
        "had been given the townships of Glyn and Gronant in place of their land.[[cite:abc-smith-hall]] The same year the "
        "king awarded the monks £100 for the harm his wars had done them; of five other Welsh houses, only one received more, "
        "and in October 1284 Edward and his queen visited the newly built monastery.[[cite:abc-mw-1284,abc-mw-maenan]] "
        "Edward counted Maenan as a new foundation and himself as its royal patron. Pope Nicholas IV confirmed the move in 1289.[[cite:abc-mw-maenan,cw-register]]",
        "## Llywelyn’s Hall",
        "Edward’s new town had a Welsh building at its heart. The court of Gronant, the centre of the commote of Arllechwedd "
        "Isaf, stood little more than four miles up the river, near the crossing at Tal-y-cafn. When the tenants of Maenan "
        "were moved to Glyn and Gronant, the old court was given up, and its hall, the prince’s hall, was taken down and "
        "raised again inside the walls of Conwy.[[cite:abc-smith-hall]]",
        "The king’s builders knew whose hall it was. Their accounts for November 1285 to September 1286 buy locks for three "
        "rooms ‘in the hall called the Prince’s Hall’, and a later account, for work done between 1294 and 1301, calls it "
        "‘Llywelyn’s Hall’. In 1316 orders were given to take down ‘the old hall of Llywelyn’ and move it whole to "
        "Caernarfon, and the carpenter John le Mere carried its timbers there by sea and rebuilt them in the castle.[[cite:abc-smith-hall]] "
        "A hall raised for a prince of Gwynedd was thought too fine to waste, and it stood in three places in turn.",
        "## St Mary’s Church, Conwy",
        "The church of the monks did not vanish. When the borough of Conwy was made in 1284, the abbey church became the "
        "parish church of the new town, and St Mary’s still stands on the site.[[cite:abc-cadw-stmary,abc-mw-site]] Its "
        "oldest work belongs to the abbey: the pointed west doorway, brought from the monks’ chapter house, and "
        "the three stepped lights of the west window above it, from the thirteenth century.[[cite:abc-cadw-stmary]]",
        "The church kept a place in Welsh history. On Good Friday 1401 the garrison of Conwy Castle went down to the "
        "service in this church, which had been the church of the abbey, and while they were there Gwilym ap Tudur and his "
        "men took the castle for Owain Glyndŵr.[[cite:cw-wylie-conwy]] Inside, the rood screen bears the badge of Sir "
        "Richard Pole, constable of the castle from 1488 to 1504, and among the memorials is a marble bust of the sculptor "
        "John Gibson (1790–1866).[[cite:abc-cadw-stmary]]",
        "## The Abbey at Maenan",
        "At Maenan the monks built a new church and cloister on the east bank of the Conwy, in the diocese of St Asaph, "
        "dedicated, like the old, to St Mary.[[cite:abc-mw-maenan]] In 1291 the Taxatio put its income at £76 15s 8d, and "
        "in 1379 the poll tax names the abbot, the prior and four monks.[[cite:abc-mw-maenan]]",
        "The war of the early 1400s reached Maenan too. The monastery was burned, and its chalices, ornaments, books and "
        "vestments were destroyed or carried off. In 1448 and 1449 the community was excused a payment to Henry VI because "
        "of its poverty and the cost of rebuilding.[[cite:abc-mw-1401]]",
        "## Poets and a Bishop",
        "Maenan rose again under a great abbot. Dafydd ab Owain, of Glasgoed in Meifod, a lawyer trained at Oxford, had "
        "been abbot of Strata Marcella and of Strata Florida before he came to Aberconwy. He restored the abbey, and when "
        "he was made bishop of St Asaph on 12 December 1503 he kept his abbey as well. He died on 12 February 1512 and was "
        "buried in his cathedral.[[cite:abc-dwb-dafydd]]",
        "He was a patron of the poets, and some of the best of them sang to him: Guto’r Glyn, Tudur Aled, Lewys Môn, Ieuan "
        "Deulwyn and Bedo Brwynllys.[[cite:abc-dwb-dafydd]] Lewys Môn lived at the abbey as its bard.[[cite:abc-mw-maenan]] "
        "In the last years of the monks, Maenan was a house of Welsh poetry as well as of prayer.",
        "## The Closing of Maenan",
        "About 1535 the king’s Valor Ecclesiasticus put the abbey’s net income at £162 a year.[[cite:g04-dhi-aberconwy,abc-mw-maenan]] "
        "It was among the first houses to be closed by the king, in March 1537.[[cite:abc-mw-1537,g04-dhi-aberconwy]] "
        "Its buildings were taken down and their stone carried away: some was used to repair the justice’s hall in the "
        "borough of Caernarfon.[[cite:abc-mw-1537]] At Gwydir, near Llanrwst, John Wynn built stone from Maenan into his "
        "house, and a stair turret in its courtyard was carried there from the abbey.[[cite:gh-gw-cadw]]",
        "## Llywelyn’s Coffin at Llanrwst",
        "One treasure of the abbey was saved. When Maenan was closed, the stone coffin of Llywelyn the Great was brought "
        "from the abbey to Llanrwst, a few miles up the valley.[[cite:g23-lewis-llanrwst,g05-monwales-aberconwy]] In 1633 "
        "Sir Richard Wynn built the Gwydir Chapel beside St Grwst’s church as the burial place of his family, and the "
        "prince’s coffin rests in the chapel.[[cite:e8a-gwydir-chapel,g23-lewis-llanrwst]] The marble tablet of the Wynns in the "
        "same chapel traces their descent back to Owain Gwynedd, and names ‘Leolinus Magnus’, Llywelyn the Great, among "
        "the princes of their line.[[cite:e8a-gwydir-chapel]]",
        "## Aberconwy and Maenan Today",
        "Nothing of the abbey stands above ground at Conwy except what lives on in St Mary’s church, inside the town walls "
        "and a short walk from the castle that took its place.[[cite:abc-mw-site,abc-cadw-stmary]] At Maenan a hotel of the "
        "nineteenth century now stands on the site, and the abbey lay to the east of it; the plan of its thirteenth-century "
        "church is known from excavations in 1924, 1963 and 1968.[[cite:abc-mw-maenan]] The abbey’s Register and Chronicle, "
        "kept by the monks, survives in the British Library as Harleian MS 3725, and was printed in 1847.[[cite:cw-register]]",
        "From Rhedynog Felen to the mouth of the Conwy, and from Conwy to Maenan, the monks of Aberconwy kept faith with the "
        "princes of Gwynedd. They buried Llywelyn the Great before their high altar, brought his son home from London, "
        "carried the letters of the last prince and sealed his records, and saw his peace made in their own house. When a "
        "king took their ground for his castle they built again up the valley, and filled their new abbey with poets. The "
        "castle still stands at Conwy, but so does the abbey church of the princes, and Llywelyn’s coffin still rests in "
        "the valley he ruled.",
        "-> place-conwy.html | Conwy Castle, built on the abbey’s ground",
        "-> town-conwy.html | The town of Conwy",
        "-> event-treaty-of-aberconwy.html | The Treaty of Aberconwy, 1277",
        "-> person-llywelyn-fawr.html | Llywelyn the Great, the abbey’s great patron",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, buried with his father",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, brought home in 1248",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, the last prince",
        "-> town-llanrwst.html | Llanrwst, where Llywelyn’s coffin rests",
        "-> place-gwydir-castle.html | Gwydir Castle, built with stone from Maenan",
        "-> place-strataflorida.html | Strata Florida, the mother abbey",
        "-> person-tudur-aled.html | Tudur Aled, one of Maenan’s poets",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Abaty Aberconwy oedd abaty tywysogion Gwynedd. Am ganrif bu ei fynaich gwyn yn gweddïo wrth aber afon Conwy, dan "
        "fynyddoedd Eryri, ac yn eu heglwys gorweddai Llywelyn Fawr, tywysog mwyaf y Cymry, a’i feibion o’i amgylch. Cludai "
        "ei abadau lythyrau’r tywysogion, cadwent eu cofnodion a safent wrth eu hochr mewn hedd a rhyfel. Pan gymerodd "
        "Edward I y lle i’w gastell, cariodd y mynaich eu habaty saith milltir i fyny’r dyffryn i Faenan, a bu fyw yno hyd "
        "1537.[[cite:abc-mw-site,g04-dhi-aberconwy,me-llew-dwb]]",
        "|| Sefydlu | 24 Gorffennaf 1186, yn Rhedynog Felen[[cite:abc-mw-site,cw-register]]",
        "|| Symud i Gonwy | Tua 1192[[cite:abc-mw-site,g05-monwales-aberconwy]]",
        "|| Mam-dŷ | Ystrad Fflur[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "|| Cysegriad | I’r Santes Fair[[cite:abc-mw-maenan]]",
        "|| Prif noddwr | Llywelyn Fawr[[cite:me-llew-dwb,abc-smith-hall]]",
        "|| Symud i Faenan | 1283–4[[cite:abc-mw-maenan,g05-monwales-aberconwy]]",
        "|| Cau | Mawrth 1537[[cite:abc-mw-1537,g04-dhi-aberconwy]]",
        "## O Ystrad Fflur i Redynog Felen",
        "Daeth mynaich gwyn urdd y Sistersiaid i Gymru yn y ddeuddegfed ganrif, a chymerodd tywysogion Cymru hwy at eu "
        "calon. Yn y de roedd yr Arglwydd Rhys wedi rhoi i Ystrad Fflur ei thiroedd ym mryniau Ceredigion, ac o Ystrad Fflur "
        "yn ei thro aeth trefedigaeth o fynaich i’r gogledd i Wynedd.[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "Cronicl yr abaty ei hun sy’n rhoi’r dydd. Sefydlwyd mynachlog Aberconwy, o urdd y Sistersiaid, ar y nawfed dydd cyn "
        "calan Awst, 24 Gorffennaf 1186.[[cite:cw-register]] Ymsefydlodd y mynaich cyntaf yn Rhedynog Felen, ger Caernarfon, "
        "yng ngwlad Arfon. Roedd y lle’n galed, a thua 1192 symudodd y gymuned i’r dwyrain i gartref newydd lle mae Conwy’n "
        "cwrdd â’r môr.[[cite:abc-mw-site,g04-dhi-aberconwy]]",
        "## Yr Abaty wrth Aber Conwy",
        "Roedd y safle newydd wedi’i ddewis yn dda. Safai ar lan orllewinol yr afon, wrth y groesfan rhwng Gwynedd Uwch "
        "Conwy a’r tiroedd i’r dwyrain, â thir da ar hyd y dyffryn a’r môr wrth y drws. Tywysogion o dŷ Owain Gwynedd oedd "
        "cyfeillion cyntaf yr abaty: rhoddodd ei fab Rhodri ab Owain lawer yn y blynyddoedd cynnar, a nai Rhodri, Gruffudd "
        "ap Cynan, hefyd.[[cite:abc-mw-site,abc-smith-hall]]",
        "Dewisodd Gruffudd ap Cynan orffen ei oes ymhlith y mynaich. Yn 1200, medd y cronicl, bu farw ‘wedi cymryd abid "
        "crefydd amdano yn Aberconwy’, a’i ganmol fel ‘y gŵr a oedd adnabyddus gan bawb o ynys Prydain o achos helaethrwydd "
        "ei roddion a’i hynawsedd a’i ddaioni’.[[cite:cw-brut-aberconwy]] O’r cychwyn cyntaf, i Aberconwy y deuai "
        "tywysogion Gwynedd i orffwys.",
        "## Llywelyn Fawr a’i Roddion",
        "Y tywysog a wnaeth Aberconwy’n fawr oedd Llywelyn ab Iorwerth, Llywelyn Fawr. Rhwng 1199 a 1203 dygodd Wynedd gyfan "
        "dan ei reolaeth, ac yn ei flynyddoedd olaf galwai ei hun yn Dywysog Aberffraw ac Arglwydd Eryri.[[cite:me-llew-dwb]] "
        "Tua 1200 rhoddodd i’r mynaich drefgordd Nanhwynain, yn nyfnder mynyddoedd Eryri.[[cite:abc-mw-site]] Roedd ei "
        "siarter i’r abaty yn hael dros ben, a than ei nawdd daeth Aberconwy yn fynachlog bwysicaf y gogledd.[[cite:g04-dhi-aberconwy]]",
        "Mae cronicl yr abaty yn ei gofio fel y tywysog a roddodd iddi ‘ryddid helaeth ac eiddo eang’.[[cite:cw-register]] "
        "Genedlaethau wedyn, pan aeth y mynaich at Edward I i gael cadarnhau eu tiroedd a’u hawliau, siarteri Llywelyn, a’i "
        "rai ef yn unig o’r tywysogion, a osodwyd ganddynt gerbron y brenin. Eiddo’r mynaich oedd y tiroedd hynny drwy "
        "haelioni tywysogion Gwynedd, a Llywelyn a safai drostynt oll.[[cite:abc-smith-hall]]",
        "Ymestynnai’r tiroedd hynny ar draws Gwynedd. Fel pob tŷ Sistersaidd, ffermiai Aberconwy drwy faenorau, ffermydd "
        "pell a redid gan frodyr lleyg a gweision, ac roedd rhai o’i maenorau’n lleoedd adnabyddus ym mywyd y tywysogion: "
        "selid dogfennau gwladol ym maenorau’r abaty yn Ardda, Hafod y Llan a Llanfair Rhyd Gastell.[[cite:abc-smith-hall]] "
        "Mae’r Bywgraffiadur yn galw Llywelyn yn noddwr mwyaf yr abaty.[[cite:me-llew-dwb]]",
        "## Tywysogion yn Gorffwys",
        "Daeth Aberconwy yn eglwys gladdu tŷ Gwynedd. Claddwyd Hywel ap Gruffudd ap Cynan, ‘gwas ieuanc ardderchog, caredig "
        "gan bawb’, yno yn 1216, ac yn 1230 claddwyd Llywelyn ap Maelgwn ieuanc ‘yn Aberconwy yn anrhydeddus’.[[cite:cw-brut-aberconwy,abc-mw-site]]",
        "Bu farw Llywelyn Fawr yn Aberconwy ar 11 Ebrill 1240. Roedd wedi cymryd abid mynach ychydig cyn ei farw, ac fe’i "
        "claddwyd yn yr abaty a garodd ac a gyfoethogodd.[[cite:me-llew-dwb,g04-bj-1240,g05-monwales-aberconwy]] Mae cronicl "
        "yr abaty yn cofnodi’r fan: ‘claddwyd y Llywelyn hwn ym mynachlog Aberconwy, o flaen yr allor fawr’.[[cite:cw-register]]",
        "Bu farw ei fab Dafydd ap Llywelyn, a’i dilynodd yn dywysog, yn Aber ym mis Mawrth 1246, a’i gladdu gyda’i dad yn "
        "Aberconwy.[[cite:g04-bj-1240]] Roedd Gruffudd, mab hynaf Llywelyn, wedi marw yn 1244, wrth syrthio o Dŵr Llundain "
        "wrth geisio dianc o garchar y brenin. Yn 1248 caniataodd y Brenin Harri i abadau Ystrad Fflur ac Aberconwy gael ei "
        "gorff, a daethant ag ef adref o Lundain i orwedd yn Aberconwy gyda’i dylwyth.[[cite:g04-bj-1240,abc-smith-hall]] "
        "Gorweddai’r tad a’r meibion gyda’i gilydd yn eglwys yr abaty ar lan Conwy.",
        "## Rhyfel yn Cyrraedd yr Abaty, 1245",
        "Yn rhyfel 1245 daeth Harri III â’i fyddin i Ddegannwy, yr ochr draw i’r afon. Croesodd ei filwyr i Aberconwy, "
        "ysbeilio’r abaty a’i roi ar dân, ac mae Monastic Wales yn cofnodi i’r eglwys gael ei dinistrio.[[cite:abc-mw-site,g23-lewis-conwy]] "
        "Daeth y Cymry i lawr o’r mynyddoedd a disgyn ar yr ysbeilwyr wrth iddynt fynd yn ôl yn llwythog, a gyrru llawer "
        "ohonynt i’r afon.[[cite:g23-lewis-conwy]] Ailgododd y mynaich, a safodd yr abaty eto.",
        "## Abadau yng Ngwasanaeth y Tywysog",
        "Dan Lywelyn ap Gruffudd, tywysog olaf Cymru o linach Gwynedd, gwasanaethodd yr abaty ei dywysog mor ffyddlon ag "
        "erioed. Tua 1255 rhoddodd ef i’r mynaich ddegwm Llanbadrig ym Môn, yn wobr am eu teyrngarwch.[[cite:abc-mw-site,g05-monwales-aberconwy]] "
        "Yn 1274 ysgrifennodd abadau Aberconwy a chwe thŷ Cymreig arall at y pab i amddiffyn Llywelyn.[[cite:g04-dhi-aberconwy]]",
        "Helpai’r mynaich hefyd i gadw cofnodion y tywysog. Yn 1278, pan oedd Llywelyn yn paratoi ei hawl i gantref "
        "Arwystli, seliwyd copi o’r achos a fu gerbron ei lys yn Nolforwyn yn 1274 gan Faredudd, abad Aberconwy, a Dafydd, "
        "deon Arllechwedd. Âi’r Abad Maredudd, fel esgobion Bangor a Llanelwy, yn gennad i’r tywysog ar negesau pwysig.[[cite:abc-smith-hall,g04-dhi-aberconwy]]",
        "Roedd y cyfeillgarwch yn mynd y ddwy ffordd. Yn 1280 gofynnodd yr abad i Gabidwl Cyffredinol y Sistersiaid gofio "
        "brawd y tywysog, Dafydd ap Gruffudd, a’i wraig yng ngweddïau’r urdd gyfan, a chytunodd y Cabidwl. Yn 1281 rhoddodd y "
        "mynaich £40 i Lywelyn, o ddiolch am ei garedigrwydd tuag atynt.[[cite:abc-mw-site]]",
        "## Cytundeb Aberconwy, 1277",
        "Yn 1277 aeth Edward I i ryfel yn erbyn Llywelyn. Symudodd byddin y brenin ar hyd yr arfordir o Gaer, gan godi "
        "amddiffynfeydd yn y Fflint a Rhuddlan, tra cymerodd llynges o’r Cinque Ports gynhaeaf Môn.[[cite:g07-lloyd-1277,cw-brut-1277]] "
        "Yn abaty’r tywysog ei hun y gwnaed yr heddwch. Dyddiwyd y cytundeb yn Aberconwy ar y dydd Mawrth cyn gŵyl Sant "
        "Martin, 9 Tachwedd 1277, a seliodd Llywelyn ei gadarnhad yno yr un dydd.[[cite:cw-rymer-1277,abc-mw-site]]",
        "Dau o wŷr Llywelyn, Tudur ab Ednyfed a Goronwy ab Heilyn, a fargeiniodd dros ‘Lywelyn fab Gruffudd, tywysog Cymru’. "
        "Ildiodd y tywysog y Pedwar Cantref i’r dwyrain o Gonwy a chadw Môn am daliad blynyddol, ac roedd materion a gododd "
        "yng Nghymru i’w barnu yn ôl cyfraith Cymru.[[cite:cw-rymer-1277]] Cadwodd ei deitl, ei lys a Gwynedd Uwch Conwy, a’r "
        "flwyddyn wedyn priododd Elinor de Montfort yng Nghaerwrangon.[[cite:g07-lloyd-1277,cw-brut-1277]]",
        "## Edward I yn Aberconwy, 1283",
        "Wedi i Lywelyn gael ei fradychu a’i ladd ger Llanfair-ym-Muallt ym mis Rhagfyr 1282, daeth y brenin yn ôl i "
        "Aberconwy i aros. Gwnaeth Edward I yr abaty yn bencadlys iddo o 13 Mawrth hyd 9 Mai 1283, a dyddio’i lythyrau ‘o "
        "abaty Aberconwy’.[[cite:abc-mw-site,cw-rymer-1283,cw-morris-1283]] Yno, y gwanwyn hwnnw, daeth Einion ab Ynyr a’i "
        "feibion â’r Groes Naid iddo, crair y Wir Groes a gadwasai tywysogion Cymru yn drysor eu tŷ.[[cite:cw-rymer-1283]]",
        "Roedd y brenin eisoes wedi dewis lle i gastell. Dechreuwyd Castell Conwy ar ei orchymyn ar 30 Mawrth 1283, a "
        "chodwyd y castell a’r dref gaerog yn un cyfanwaith mewn ychydig dros bedair blynedd, gan Feistr Iago o San Siôr.[[cite:abc-smith-hall,lp-conwy-coflein,cf-arl-cadw-conwy]] "
        "Roedd yr abaty yn y ffordd.",
        "## Y Symud i Faenan",
        "Felly bu’n rhaid i’r mynaich fynd. Erbyn Medi 1283 roedd y brenin wedi cymryd tir ym Maenan, ar lan ddwyreiniol "
        "Conwy yn arglwyddiaeth Dinbych, i’w roi i’r abaty, a Chabidwl Cyffredinol y Sistersiaid wedi cytuno i’r symud.[[cite:abc-smith-hall]] "
        "Dywed cronicl yr abaty i Edward, ‘gan ddymuno gwneud Cymru’n ddiogelach nag o’r blaen’, symud abaty Aberconwy, ‘a "
        "godwyd wrth fynedfa Eryri’, codi castell a thref yno, a rhoi Maenan i’r mynaich gyda symiau mawr at adeiladau "
        "newydd a’u holl eiddo.[[cite:cw-register]]",
        "Symudwyd y Cymry a ffermiai ym Maenan yn eu tro: erbyn Hydref 1284 roedd Maredudd Crach a’i frawd Gwrgenau wedi "
        "cael trefgorddau Glyn a Gronant yn lle eu tir.[[cite:abc-smith-hall]] Yr un flwyddyn dyfarnodd y brenin £100 i’r "
        "mynaich am y niwed a wnaethai ei ryfeloedd iddynt; o bum tŷ Cymreig arall, dim ond un a gafodd fwy. Ym mis Hydref "
        "1284 ymwelodd Edward a’i frenhines â’r fynachlog newydd.[[cite:abc-mw-1284,abc-mw-maenan]] Cyfrifai Edward Faenan "
        "yn sefydliad newydd, ac ef ei hun yn noddwr brenhinol iddo. Cadarnhaodd y Pab Nicolas IV y symud yn 1289.[[cite:abc-mw-maenan,cw-register]]",
        "## Neuadd Llywelyn",
        "Roedd adeilad Cymreig yng nghanol tref newydd Edward. Safai llys Gronant, canolfan cwmwd Arllechwedd Isaf, ychydig "
        "dros bedair milltir i fyny’r afon, ger croesfan Tal-y-cafn. Pan symudwyd tenantiaid Maenan i Lyn a Gronant, "
        "rhoddwyd yr hen lys heibio, a thynnwyd ei neuadd, neuadd y tywysog, i lawr a’i hailgodi y tu mewn i furiau "
        "Conwy.[[cite:abc-smith-hall]]",
        "Gwyddai seiri’r brenin neuadd pwy oedd hi. Mae eu cyfrifon am Dachwedd 1285 hyd Fedi 1286 yn prynu cloeon i dair "
        "ystafell ‘yn y neuadd a elwir Neuadd y Tywysog’, ac mae cyfrif diweddarach, am waith rhwng 1294 a 1301, yn ei "
        "galw’n ‘Neuadd Llywelyn’. Yn 1316 gorchmynnwyd tynnu ‘hen neuadd Llywelyn’ i lawr a’i symud yn gyfan i Gaernarfon, "
        "a chludodd y saer John le Mere ei choed yno ar y môr a’u hailgodi yn y castell.[[cite:abc-smith-hall]] Ystyrid "
        "neuadd a godwyd i dywysog Gwynedd yn rhy gain i’w gwastraffu, a safodd mewn tri lle yn eu tro.",
        "## Eglwys y Santes Fair, Conwy",
        "Ni ddiflannodd eglwys y mynaich. Pan wnaed bwrdeistref Conwy yn 1284, daeth eglwys yr abaty yn eglwys blwyf y dref "
        "newydd, ac mae eglwys y Santes Fair yn dal i sefyll ar y safle.[[cite:abc-cadw-stmary,abc-mw-site]] I’r abaty y "
        "perthyn ei gwaith hynaf: y drws gorllewinol bwaog, a ddaeth o gabidyldy’r mynaich, a thri golau grisiog "
        "y ffenestr orllewinol uwch ei ben, o’r drydedd ganrif ar ddeg.[[cite:abc-cadw-stmary]]",
        "Cadwodd yr eglwys ei lle yn hanes Cymru. Ar Ddydd Gwener y Groglith 1401 aeth garsiwn Castell Conwy i lawr i’r "
        "gwasanaeth yn yr eglwys hon, a fu’n eglwys yr abaty, a thra oeddent yno cipiodd Gwilym ap Tudur a’i wŷr y castell "
        "i Owain Glyndŵr.[[cite:cw-wylie-conwy]] Y tu mewn, mae bathodyn Syr Richard Pole, cwnstabl y castell o 1488 hyd "
        "1504, ar y groglen, ac ymhlith y cofebion mae penddelw farmor o’r cerflunydd John Gibson (1790–1866).[[cite:abc-cadw-stmary]]",
        "## Yr Abaty ym Maenan",
        "Ym Maenan cododd y mynaich eglwys a chlwysty newydd ar lan ddwyreiniol Conwy, yn esgobaeth Llanelwy, wedi’u "
        "cysegru, fel yr hen, i’r Santes Fair.[[cite:abc-mw-maenan]] Yn 1291 rhoes y Taxatio ei incwm yn £76 15s 8c, ac yn "
        "1379 mae’r dreth y pen yn enwi’r abad, y prior a phedwar mynach.[[cite:abc-mw-maenan]]",
        "Cyrhaeddodd rhyfel dechrau’r 1400au Faenan hefyd. Llosgwyd y fynachlog, a dinistriwyd neu dygwyd ei charegl, ei "
        "haddurniadau, ei llyfrau a’i gwisgoedd. Yn 1448 ac 1449 esgusodwyd y gymuned rhag talu i Harri VI oherwydd ei "
        "thlodi a chost ailadeiladu.[[cite:abc-mw-1401]]",
        "## Beirdd ac Esgob",
        "Cododd Maenan eto dan abad mawr. Roedd Dafydd ab Owain, o’r Glasgoed ym Meifod, cyfreithiwr a hyfforddwyd yn "
        "Rhydychen, wedi bod yn abad Ystrad Marchell ac Ystrad Fflur cyn dod i Aberconwy. Adferodd yr abaty, a phan wnaed ef "
        "yn esgob Llanelwy ar 12 Rhagfyr 1503 cadwodd ei abaty hefyd. Bu farw ar 12 Chwefror 1512 a’i gladdu yn ei eglwys "
        "gadeiriol.[[cite:abc-dwb-dafydd]]",
        "Roedd yn noddwr i’r beirdd, a chanodd rhai o’r goreuon iddo: Guto’r Glyn, Tudur Aled, Lewys Môn, Ieuan Deulwyn a "
        "Bedo Brwynllys.[[cite:abc-dwb-dafydd]] Trigai Lewys Môn yn yr abaty yn fardd iddo.[[cite:abc-mw-maenan]] Ym "
        "mlynyddoedd olaf y mynaich, roedd Maenan yn dŷ barddoniaeth Gymraeg yn ogystal ag yn dŷ gweddi.",
        "## Cau Maenan",
        "Tua 1535 rhoes Valor Ecclesiasticus y brenin incwm clir yr abaty yn £162 y flwyddyn.[[cite:g04-dhi-aberconwy,abc-mw-maenan]] "
        "Roedd ymhlith y tai cyntaf i’w cau gan y brenin, ym mis Mawrth 1537.[[cite:abc-mw-1537,g04-dhi-aberconwy]] "
        "Tynnwyd ei adeiladau i lawr a chludo’r cerrig ymaith: defnyddiwyd peth i atgyweirio neuadd yr ustus ym mwrdeistref "
        "Caernarfon.[[cite:abc-mw-1537]] Yng Ngwydir, ger Llanrwst, cododd John Wynn gerrig o Faenan i mewn i’w dŷ, a chludwyd "
        "tŵr grisiau yn ei gwrt yno o’r abaty.[[cite:gh-gw-cadw]]",
        "## Arch Llywelyn yn Llanrwst",
        "Achubwyd un o drysorau’r abaty. Pan gaewyd Maenan, dygwyd arch garreg Llywelyn Fawr o’r abaty i Lanrwst, ychydig "
        "filltiroedd i fyny’r dyffryn.[[cite:g23-lewis-llanrwst,g05-monwales-aberconwy]] Yn 1633 cododd Syr Richard Wynn "
        "Gapel Gwydir wrth eglwys Sant Grwst yn gladdfa i’w deulu, ac yn y capel hwnnw mae arch y tywysog yn gorffwys.[[cite:e8a-gwydir-chapel,g23-lewis-llanrwst]] "
        "Mae llechen farmor y Wynniaid yn yr un capel yn olrhain eu tras yn ôl at Owain Gwynedd, ac yn enwi Llywelyn Fawr "
        "ymhlith tywysogion eu llinach.[[cite:e8a-gwydir-chapel]]",
        "## Aberconwy a Maenan Heddiw",
        "Nid oes dim o’r abaty yn sefyll uwchben y ddaear yng Nghonwy ond yr hyn sy’n byw yn eglwys y Santes Fair, y tu mewn "
        "i furiau’r dref ac ychydig gamau o’r castell a gymerodd ei le.[[cite:abc-mw-site,abc-cadw-stmary]] Ym Maenan saif "
        "gwesty o’r bedwaredd ganrif ar bymtheg ar y safle bellach, ac roedd yr abaty i’r dwyrain ohono; mae cynllun ei "
        "eglwys o’r drydedd ganrif ar ddeg yn hysbys o gloddio yn 1924, 1963 a 1968.[[cite:abc-mw-maenan]] Mae Cofrestr a "
        "Chronicl yr abaty, a gadwyd gan y mynaich, wedi goroesi yn y Llyfrgell Brydeinig fel Llawysgrif Harley 3725, ac fe’u "
        "hargraffwyd yn 1847.[[cite:cw-register]]",
        "O Redynog Felen i aber Conwy, ac o Gonwy i Faenan, cadwodd mynaich Aberconwy eu ffydd â thywysogion Gwynedd. "
        "Claddasant Lywelyn Fawr o flaen eu hallor fawr, daethant â’i fab adref o Lundain, cludasant lythyrau’r tywysog olaf "
        "a selio’i gofnodion, a gwelsant ei heddwch yn cael ei wneud yn eu tŷ eu hunain. Pan gymerodd brenin eu tir i’w "
        "gastell codasant eto i fyny’r dyffryn, a llenwi’u habaty newydd â beirdd. Mae’r castell yn dal i sefyll yng "
        "Nghonwy, ond felly hefyd eglwys abaty’r tywysogion, ac mae arch Llywelyn yn dal i orffwys yn y dyffryn a reolodd.",
        "-> place-conwy.html | Castell Conwy, a godwyd ar dir yr abaty",
        "-> town-conwy.html | Tref Conwy",
        "-> event-treaty-of-aberconwy.html | Cytundeb Aberconwy, 1277",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr, noddwr mawr yr abaty",
        "-> person-dafydd-ap-llywelyn.html | Dafydd ap Llywelyn, a gladdwyd gyda’i dad",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn, a ddygwyd adref yn 1248",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, y tywysog olaf",
        "-> town-llanrwst.html | Llanrwst, lle mae arch Llywelyn yn gorffwys",
        "-> place-gwydir-castle.html | Castell Gwydir, a godwyd â cherrig o Faenan",
        "-> place-strataflorida.html | Ystrad Fflur, y fam abaty",
        "-> person-tudur-aled.html | Tudur Aled, un o feirdd Maenan",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
