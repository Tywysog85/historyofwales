"""Miles of Gloucester, lord of Brecon and earl of Hereford (died 24 December 1143): a long read
(story-miles-of-gloucester.html, /en/long-reads/miles-of-gloucester, /cy/erthyglau/miles-o-gaerloyw).

Read for this page (no Wikipedia): Gerald of Wales, Itinerary i, 2–3; the Gesta Stephani (Forester's translation, "Acts of King Stephen", 1853);
the Worcester continuation of Florence (Forester, 1854); J. E. Lloyd, History of Wales ii; J. H. Round in the DNB; David Walker, Medieval Wales;
VCH Gloucester ii on Llanthony Secunda; Cadw on Caldicot; Janet Burton on Llanspyddid (Brycheiniog 53).
Notes: Gerald calls him earl at the lake, but he was made earl only in 1141; the page says so. The story of Nest's oath against her son Mahel is
left out as gossip. The Forest of Dean as the place of his death: Lloyd ii, 495, and the VCH.
"""
from lrkit import PD, SA2, SA3, fig, sources

_O, _B, _W = "p", "b", "w"
_src, _own = sources("lr-mog-")
_GER = "https://www.gutenberg.org/ebooks/1148"
_GES = "https://archive.org/details/chroniclehenryh00foregoog"
_FLO = "https://archive.org/details/chronicleofflore00flor"
_LLO = "https://archive.org/details/historyofwalesfr02lloyuoft"
_DNB = "https://en.wikisource.org/wiki/Dictionary_of_National_Biography,_1885-1900/Gloucester,_Miles_de"
_VCH = "https://www.british-history.ac.uk/vch/glos/vol2/pp87-91"

FIGS = {
    "mog-brecon": fig("Brecon Castle (geograph 4250259).jpg", "Philip Pankhurst", SA2,
        "Brecon Castle, the head of the lordship that came to Miles by his marriage",
        "Castell Aberhonddu, canolfan yr arglwyddiaeth a ddaeth i Miles drwy ei briodas", 1280, 839),
    "mog-lake": fig("Lllangorse lake from llangorse mountain.jpg", "Velella", SA3,
        "Llangorse Lake, Llyn Syfaddan, seen from the mountain above it",
        "Llyn Syfaddan o’r mynydd uwch ei ben", 960, 640),
    "mog-matilda": fig("Empress Matilda silver penny from the Oxford Mint.jpg", "C. L. Stainer", PD,
        "A silver penny of the Empress Matilda, from the mint at Oxford",
        "Ceiniog arian yr Ymerodres Matilda, o’r bathdy yn Rhydychen", 605, 309),
}

CITES = dict([
    _src("ger", "Gerald of Wales, Itinerary", "Gerallt Gymro, Hanes y Daith", "The Itinerary through Wales, book i, chapters 2 and 3",
         "Gerald of Wales, 1191, trans. R. C. Hoare", "Gerallt Gymro, 1191, cyf. R. C. Hoare",
         "The birds of Llangorse Lake, Sybil’s family, the five sons, and the two Llanthonys.",
         "Adar Llyn Syfaddan, teulu Sybil, y pum mab, a’r ddwy Landdewi Nant Hodni.", _GER),
    _src("ges", "Gesta Stephani", "Gesta Stephani", "The Acts of King Stephen",
         "a chronicler of the time, trans. Thomas Forester, London, 1853", "croniclydd o’r cyfnod, cyf. Thomas Forester, Llundain, 1853",
         "The ride to Cardigan, the war for the Empress, the quarrel with the bishop, and the arrow on Christmas Eve.",
         "Y daith i Aberteifi, y rhyfel dros yr Ymerodres, y ffrae â’r esgob, a’r saeth ar Noswyl Nadolig.", _GES),
    _src("flo", "The Worcester chronicle", "Cronicl Caerwrangon", "The Chronicle of Florence of Worcester with the two Continuations",
         "a monk of Worcester, trans. Thomas Forester, London, 1854", "mynach o Gaerwrangon, cyf. Thomas Forester, Llundain, 1854",
         "What Miles told the monk about feeding the Empress, and his escape from Winchester.",
         "Yr hyn a ddywedodd Miles wrth y mynach am fwydo’r Ymerodres, a’i ddihangfa o Gaer-wynt.", _FLO),
    _src("llo", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. ii, pp. 398, 436–439, 446, 471–479, 495–496, 546–547",
         "J. E. Lloyd, London, 1911", "J. E. Lloyd, Llundain, 1911",
         "The marriage of 1121, the rescue at Cardigan, the Forest of Dean, and the end of his sons.",
         "Priodas 1121, yr achub yn Aberteifi, Fforest y Ddena, a diwedd ei feibion.", _LLO),
    _src("dnb", "J. H. Round on Miles", "J. H. Round ar Miles", "Gloucester, Miles de, Earl of Hereford (d. 1143)",
         "John Horace Round, Dictionary of National Biography, vol. 21, 1890", "John Horace Round, Dictionary of National Biography, cyf. 21, 1890",
         "His offices, his charters, and the four days’ argument over his body.",
         "Ei swyddi, ei siarteri, a’r ddadl bedwar diwrnod dros ei gorff.", _DNB),
    _src("wal", "David Walker, Medieval Wales", "David Walker, Medieval Wales", "Medieval Wales, pp. 40–55",
         "David Walker, Cambridge University Press, 1990", "David Walker, Gwasg Prifysgol Caergrawnt, 1990",
         "How Miles joined Caldicot, Brecon and Abergavenny, and where they went after him.",
         "Sut y cysylltodd Miles Gil-y-coed, Aberhonddu a’r Fenni, ac i ble yr aethant ar ei ôl.", None),
    _src("vch", "Victoria County History, Llanthony", "Victoria County History, Llanthony", "The priory of Lanthony by Gloucester",
         "A History of the County of Gloucester, vol. 2, ed. William Page, London, 1907", "A History of the County of Gloucester, cyf. 2, gol. William Page, Llundain, 1907",
         "The canons who left the valley, the new house of 1136, and the bells that followed.",
         "Y canoniaid a adawodd y dyffryn, tŷ newydd 1136, a’r clychau a aeth ar eu hôl.", _VCH),
])

TITLE = "Miles of Gloucester, the Lord the Birds Would Not Sing For"
TITLE_CY = "Miles o Gaerloyw, yr Arglwydd na Chanai’r Adar Iddo"

_T = [
 ("One winter’s day in the reign of Henry I three men rode along the shore of Llangorse Lake, in Brycheiniog. The water was covered with birds. One of the three was Miles of Gloucester, the lord of all that country. Another was Gruffudd ap Rhys, whose father had been king of the south, and who now had a quarter of one cantref to live on.[[ger]]",
  "Un diwrnod o aeaf yn nheyrnasiad Harri I marchogai tri gŵr ar lan Llyn Syfaddan, ym Mrycheiniog. Roedd y dŵr yn llawn adar. Miles o Gaerloyw, arglwydd yr holl wlad honno, oedd un o’r tri. Un arall oedd Gruffudd ap Rhys. Bu ei dad yn frenin y de, a chwarter un cantref oedd ganddo yntau bellach i fyw arno.[[ger]]"),
 ("Miles was in good humour, and he reminded Gruffudd of an old saying in Wales. If the natural prince of the country came to this lake and told the birds to sing, they would sing for him at once.[[ger]]",
  "Roedd Miles mewn hwyl dda, ac atgoffodd Ruffudd o hen ddywediad yng Nghymru. Pe dôi tywysog naturiol y wlad at y llyn hwn a gorchymyn i’r adar ganu, canent iddo ar unwaith.[[ger]]"),
 ("Gruffudd was riding home from the king’s court. All that he held was a commote in Cantref Mawr, but the Welsh honoured it, Gerald says, as much as the whole of Deheubarth. He was ‘richer in mind than in gold’.[[ger]] And the ground under the horses’ feet was not strange to his family. In Easter week 1093 his father, Rhys ap Tewdwr, was killed near Brecon by the Normans who were taking Brycheiniog.[[llo]] The man who led them was Bernard de Neufmarché.[[llo]] Miles was married to Bernard’s daughter.",
  "Marchogaeth adref o lys y brenin yr oedd Gruffudd. Un cwmwd yng Nghantref Mawr oedd y cwbl a ddaliai, ond parchai’r Cymry hwnnw, medd Gerallt, gymaint â Deheubarth i gyd. Cyfoethocach oedd ef o feddwl nag o aur.[[ger]] Ac nid oedd y tir dan garnau’r meirch yn ddieithr i’w deulu. Yn wythnos y Pasg 1093 lladdwyd ei dad, Rhys ap Tewdwr, ger Aberhonddu gan y Normaniaid a oedd yn cipio Brycheiniog.[[llo]] Bernard de Neufmarché oedd eu harweinydd.[[llo]] Roedd Miles yn briod â merch Bernard."),
 ("## A Sheriff’s Son", "## Mab y Siryf"),
 ("Miles came from a family of king’s servants. His grandfather, Roger, had been sheriff of Gloucester, and so had his father, Walter, who kept the castle there and was one of the royal constables.[[dnb]] Walter had worked for the king in the west as well, at Carmarthen.[[wal]] When he was old he gave up the world and went to end his days among the canons of Llanthony, in the Honddu valley under the mountains.[[llo]]",
  "O deulu o weision y brenin y dôi Miles. Bu ei daid, Roger, yn siryf Caerloyw, a’i dad hefyd, Walter, a gadwai’r castell yno ac a oedd yn un o gwnstabliaid y brenin.[[dnb]] Buasai Walter yn gweithio i’r brenin yn y gorllewin hefyd, yng Nghaerfyrddin.[[wal]] Yn ei henaint gadawodd y byd a mynd i dreulio diwedd ei oes ymhlith canoniaid Llanddewi Nant Hodni, dan y mynyddoedd.[[llo]]"),
 ("In the spring of 1121 the king gave Miles a wife, and with her he gave him a country. She was Sybil, the daughter of Bernard de Neufmarché, who had conquered Brycheiniog about thirty years before.[[llo]] Miles was to have part of the land at once and all of it when Bernard died.[[llo]]",
  "Yng ngwanwyn 1121 rhoddodd y brenin wraig i Miles, a gwlad gyda hi. Sybil oedd hi, merch Bernard de Neufmarché, a oedd wedi goresgyn Brycheiniog ryw ddeng mlynedd ar hugain ynghynt.[[llo]] Câi Miles ran o’r tir ar unwaith, a’r cwbl ar farwolaeth Bernard.[[llo]]"),
 ("!! mog-brecon", "!! mog-brecon"),
 ("There was Welsh blood in the marriage, and it was the best in Wales. Sybil’s mother was called Nest, and Nest’s mother, another Nest, was the daughter of Gruffudd ap Llywelyn, the king who had ruled the whole country before 1063.[[ger]] So the children born to Miles and Sybil were descended from the last king of all Wales.",
  "Roedd gwaed Cymreig yn y briodas, a’r gorau yng Nghymru oedd hwnnw. Nest oedd enw mam Sybil, ac roedd mam Nest, Nest arall, yn ferch i Gruffudd ap Llywelyn, y brenin a lywodraethai’r wlad gyfan cyn 1063.[[ger]] Felly roedd y plant a aned i Miles a Sybil yn disgyn o frenin olaf Cymru gyfan."),
 ("## What the Birds Said", "## Yr Hyn a Ddywedodd yr Adar"),
 ("At the lake Gruffudd ap Rhys answered him politely. Miles was the lord of this land now, he said, so Miles should speak first. Miles gave the order, and nothing happened. The third rider, Payn fitz John, lord of Ewias, tried it next. The birds took no notice of him either.[[ger]]",
  "Wrth y llyn atebodd Gruffudd ap Rhys ef yn gwrtais. Miles oedd arglwydd y tir hwn bellach, meddai, felly Miles a ddylai siarad gyntaf. Rhoddodd Miles y gorchymyn, ac ni ddigwyddodd dim. Rhoddodd y trydydd marchog, Payn fitz John, arglwydd Ewias, gynnig arni wedyn. Ni chymerodd yr adar sylw ohono yntau.[[ger]]"),
 ("Then Gruffudd got down from his horse. He knelt towards the east, as if he were going into battle, and prayed. He stood up and made the sign of the cross on his face. If God had made him the true heir of the princes of Wales, he said, then in God’s name let the birds declare it. All over the lake they beat the water with their wings, and cried aloud, and proclaimed him.[[ger]]",
  "Yna disgynnodd Gruffudd oddi ar ei geffyl. Penliniodd tua’r dwyrain, fel pe bai’n mynd i frwydr, a gweddïo. Cododd a thorri arwydd y groes ar ei wyneb. Os oedd Duw wedi’i wneud yn wir etifedd tywysogion Cymru, meddai, yna yn enw Duw, cyhoedded yr adar hynny. Dros y llyn i gyd curasant y dŵr â’u hadenydd, a gweiddi’n uchel, a’i gyhoeddi.[[ger]]"),
 ("!! mog-lake", "!! mog-lake"),
 ("Miles and Payn hurried back to court and told the king. Henry swore his usual oath, by the death of Christ, and said that he was not much surprised. ‘Although by our great authority we commit acts of violence and wrong against these people, yet they are known to be the rightful inheritors of this land.’[[ger]]",
  "Brysiodd Miles a Payn yn ôl i’r llys a dweud wrth y brenin. Tyngodd Harri ei lw arferol, myn angau Crist, a dweud nad oedd yn synnu rhyw lawer. Er eu bod hwy, drwy eu hawdurdod mawr, yn gwneud trais a cham â’r bobl hyn, meddai, gwyddai pawb mai hwy oedd gwir etifeddion y tir.[[ger]]"),
 ("Gerald of Wales wrote this down about 1191. He calls Miles an earl in it, though that honour was still to come.[[ger,dnb]] Gerald was archdeacon of Brecon, and he had a small house there, at Llanddew.[[ger]]",
  "Gerallt Gymro a ysgrifennodd hyn tua 1191. Geilw Miles yn iarll ynddo, er bod yr anrhydedd honno eto i ddod.[[ger,dnb]] Archddiacon Aberhonddu oedd Gerallt, a chanddo dŷ bach yno, yn Llan-ddew.[[ger]]"),
 ("The people beside the lake told him more about it. Sometimes the water had red streaks in it, as if blood were running there in little channels. Sometimes they saw it covered with buildings, pastures, gardens and orchards. In winter, when it froze, it moaned like a great many animals gathered together. It was a lake full of pike, perch, trout, tench and eels, in a country that high mountains kept cool in summer.[[ger]] This was the land that Miles had been given.",
  "Dywedodd pobl glan y llyn ragor wrtho amdano. Weithiau byddai rhediadau coch yn y dŵr, fel pe bai gwaed yn llifo yno mewn sianeli bychain. Weithiau gwelent ef wedi’i orchuddio ag adeiladau, porfeydd, gerddi a pherllannau. Yn y gaeaf, pan rewai, griddfanai fel llawer o anifeiliaid wedi ymgasglu. Llyn llawn penhwyaid, draenogiaid, brithyllod, ysgretennod a llyswennod oedd hwn, mewn gwlad a gadwai’r mynyddoedd uchel yn oer yn yr haf.[[ger]] Dyma’r tir a roddwyd i Miles."),
 ("## From the Severn to the Sea", "## O Hafren i’r Môr"),
 ("By 1130 Miles had followed his father as sheriff and as constable. He was a judge as well, and a justice of the king’s forests.[[dnb]] He and Payn fitz John had the whole border between them, ‘from the river Severn to the sea’. A chronicler of the time says that nobody in it was safe from their lawsuits and their demands for money.[[ges]]",
  "Erbyn 1130 roedd Miles wedi dilyn ei dad yn siryf ac yn gwnstabl. Roedd yn farnwr hefyd, ac yn ustus ar fforestydd y brenin.[[dnb]] Rhyngddynt roedd ganddo ef a Payn fitz John y gororau i gyd, o Hafren i’r môr. Yn ôl croniclydd o’r cyfnod nid oedd neb yno’n ddiogel rhag eu cyfreithio a’u hawlio arian.[[ges]]"),
 ("In Brycheiniog he held on, Lloyd says, ‘with a firm grip’.[[llo]] He gave away its churches too. At Llanspyddid, just west of Brecon, there was an old Welsh church of Saint Cattwg with its own community of clergy. Miles gave it to the monks of Great Malvern about 1126. The Welsh clergy were not to be turned out. They were to be followed by monks as they died, one after another.[[cite:bk-brecon-priory-monasteries-burton-short,bk-brecon-priory-monasteries-cc-llanspyddid]]",
  "Daliodd Frycheiniog yn dynn yn ei afael, medd Lloyd.[[llo]] Rhoddodd ei heglwysi ymaith hefyd. Yn Llansbyddyd, ychydig i’r gorllewin o Aberhonddu, roedd hen eglwys Gymreig i Sant Cattwg a’i chymuned ei hun o glerigwyr. Rhoddodd Miles hi i fynaich Malvern Fawr tua 1126. Nid oedd y clerigwyr Cymreig i’w troi allan. Mynaich oedd i gymryd eu lle wrth iddynt farw, o un i un.[[cite:bk-brecon-priory-monasteries-burton-short,bk-brecon-priory-monasteries-cc-llanspyddid]]"),
 ("## Over the Mountains to Cardigan", "## Dros y Mynyddoedd i Aberteifi"),
 ("Henry I died in December 1135, and Stephen took the crown. He needed the two men who held the border. Miles and Payn would not go near him until he had promised them a safe journey and everything they asked for. Then they met him at Reading and did him homage. Stephen put it in writing that Miles should keep the shire, the castle of Gloucester and Brycheiniog.[[dnb]]",
  "Bu farw Harri I ym mis Rhagfyr 1135, a chymerodd Steffan y goron. Roedd arno angen y ddau ŵr a ddaliai’r gororau. Ni fynnai Miles a Payn fynd yn agos ato nes iddo addo taith ddiogel iddynt, a phopeth a ofynnent. Yna daethant i’w gyfarfod yn Reading a thalu gwrogaeth iddo. Rhoddodd Steffan ar ddu a gwyn fod Miles i gadw’r sir, castell Caerloyw a Brycheiniog.[[dnb]]"),
 ("By then Wales was rising. In April 1136 Richard fitz Gilbert, the lord of Ceredigion, was killed on the road from Abergavenny. That autumn the sons of Gruffudd ap Cynan came down from Gwynedd, and Gruffudd ap Rhys joined them. At Crug Mawr, two miles from Cardigan, they broke the army of the Normans.[[llo,wal]]",
  "Erbyn hynny roedd Cymru’n codi. Ym mis Ebrill 1136 lladdwyd Richard fitz Gilbert, arglwydd Ceredigion, ar y ffordd o’r Fenni. Yr hydref hwnnw daeth meibion Gruffudd ap Cynan i lawr o Wynedd, ac ymunodd Gruffudd ap Rhys â hwy. Yng Nghrug Mawr, ddwy filltir o Aberteifi, chwalasant fyddin y Normaniaid.[[llo,wal]]"),
 ("Ceredigion was Welsh again, all but one castle. In Cardigan, with the Cymry all round it, sat Richard’s widow, a sister of the Earl of Chester. Food was running short, and none of her neighbours could reach her.[[ges,llo]] The new king, Stephen, asked Miles to fetch her out.",
  "Roedd Ceredigion yn eiddo i’r Cymry eto, ond am un castell. Yn Aberteifi, a’r Cymry o’i chwmpas ym mhobman, yr oedd gweddw Richard, chwaer i Iarll Caer. Roedd y bwyd yn mynd yn brin, ac ni allai neb o’i chymdogion ei chyrraedd.[[ges,llo]] Gofynnodd y brenin newydd, Steffan, i Miles ei nôl oddi yno."),
 ("He set off from Brecon and went straight across the country, through the woods and over the tops of the mountains, with the Cymry holding the roads. He reached the castle, took out the lady and all her people, and brought them safe to England.[[ges,llo]] The chronicler who tells it did not like Miles, but he says that he went as much out of pity as because the king had ordered it.[[ges]]",
  "Cychwynnodd o Aberhonddu ac aeth yn syth ar draws gwlad, drwy’r coedydd a thros bennau’r mynyddoedd, a’r ffyrdd yn nwylo’r Cymry. Cyrhaeddodd y castell, aeth â’r foneddiges a’i phobl i gyd allan, a’u dwyn yn ddiogel i Loegr.[[ges,llo]] Nid oedd y croniclydd sy’n adrodd yr hanes yn hoff o Miles, ond dywed iddo fynd lawn cymaint o dosturi ag am i’r brenin orchymyn.[[ges]]"),
 ("He brought the people out, but he did not win back a yard of the land. Nor did Stephen. The king gave Richard’s brother Baldwin a great sum of money and sent him west with horsemen and five hundred archers. Baldwin got as far as Brecon Castle. There he heard that the Cymry were coming to meet him in great numbers, and that they had felled trees across the roads. He sat down to wait until they grew tired or hungry. He ate and drank until his own supplies were gone, and then he went home.[[ges]] Payn fitz John was killed by an arrow in 1137, chasing Welshmen, the only one of his company to fall.[[ges,llo]] Gruffudd ap Rhys died that same year, with Ceredigion free.[[wal]]",
  "Daeth â’r bobl allan, ond nid enillodd yr un droedfedd o’r tir yn ôl. Ni wnaeth Steffan ychwaith. Rhoddodd y brenin swm mawr o arian i Baldwin, brawd Richard, a’i anfon tua’r gorllewin gyda marchogion a phum cant o saethwyr. Cyrhaeddodd Baldwin Gastell Aberhonddu. Yno clywodd fod y Cymry’n dod i’w gyfarfod yn lluoedd mawr, a’u bod wedi cwympo coed ar draws y ffyrdd. Eisteddodd i ddisgwyl iddynt flino neu newynu. Bwytaodd ac yfodd nes bod ei fwyd ei hun wedi darfod, ac yna aeth adref.[[ges]] Lladdwyd Payn fitz John gan saeth yn 1137 wrth ymlid Cymry, yr unig un o’i gwmni i syrthio.[[ges,llo]] Bu farw Gruffudd ap Rhys yr un flwyddyn, a Cheredigion yn rhydd.[[wal]]"),
 ("## The Two Llanthonys", "## Dwy Lanthony"),
 ("The rising reached the Honddu valley too. A Welsh lord took shelter in Llanthony Priory with the women of his house, and the canons had nothing to eat. Most of them left for Hereford. In 1136 Miles gave them a new home, a piece of land just outside Gloucester. They built a church on it, and it was dedicated on 10 September 1137.[[vch]] They called it Llanthony too, after the valley: Llanthony Secunda, the second.[[vch]]",
  "Cyrhaeddodd y gwrthryfel ddyffryn Honddu hefyd. Cymerodd arglwydd o Gymro loches ym mhriordy Llanddewi Nant Hodni gyda gwragedd ei dŷ, ac nid oedd gan y canoniaid ddim i’w fwyta. Aeth y rhan fwyaf ohonynt i Henffordd. Yn 1136 rhoddodd Miles gartref newydd iddynt, darn o dir y tu allan i Gaerloyw. Codasant eglwys arno, a’i chysegru ar 10 Medi 1137.[[vch]] Llanthony oedd enw honno hefyd, ar ôl y dyffryn: Llanthony Secunda, yr ail.[[vch]]"),
 ("It was meant as a shelter until the trouble was over, but the daughter grew rich and the mother grew poor. The books went to Gloucester, and the charters, and even the bells. Some of the canons said that they wished every stone of the old church were a hare.[[vch]] Gerald knew which he liked better. Let the busy men live there, he wrote, and the men of prayer here, in the mountains.[[ger]] The old house found its feet again. The great church whose walls still stand in the valley was built mostly between about 1175 and 1220, after Miles’s time.[[cite:cf-ewia-cadw-priory]]",
  "Lloches oedd i fod nes i’r helynt fynd heibio, ond aeth y ferch yn gyfoethog a’r fam yn dlawd. Aeth y llyfrau i Gaerloyw, a’r siarteri, a hyd yn oed y clychau. Dywedai rhai o’r canoniaid y carent weld pob carreg o’r hen eglwys yn troi’n ysgyfarnog.[[vch]] Gwyddai Gerallt pa un oedd orau ganddo. Boed i’r gwŷr prysur fyw yno, ysgrifennodd, a gwŷr gweddi yma, yn y mynyddoedd.[[ger]] Cafodd yr hen dŷ ei draed dano eto. Rhwng tua 1175 a 1220, wedi oes Miles, y codwyd y rhan fwyaf o’r eglwys fawr y saif ei muriau yn y dyffryn o hyd.[[cite:cf-ewia-cadw-priory]]"),
 ("## The Empress’s Man", "## Gŵr yr Ymerodres"),
 ("In 1139 the Empress Matilda, King Henry’s daughter, landed in England to claim her father’s crown. Miles had sworn loyalty to Stephen. He went over to her at once, and welcomed her to Gloucester, and never left her side of the war again.[[dnb]] She gave him the castle of St Briavels and the Forest of Dean.[[dnb]]",
  "Yn 1139 glaniodd yr Ymerodres Matilda, merch y Brenin Harri, yn Lloegr i hawlio coron ei thad. Roedd Miles wedi tyngu llw i Steffan. Aeth drosodd ati hi ar unwaith, ei chroesawu i Gaerloyw, ac aros ar ei hochr hi hyd ddiwedd ei oes.[[dnb]] Rhoddodd hithau iddo gastell St Briavels a Fforest y Ddena.[[dnb]]"),
 ("!! mog-matilda", "!! mog-matilda"),
 ("He was the best soldier she had after her brother, Earl Robert of Gloucester. He rode to Wallingford by night and broke the king’s siege there. He burned Worcester, and Winchcombe after it, and he took Hereford Castle.[[ges,flo,dnb]] He opened Gloucester to everybody whose land the king had wasted.[[ges]] In February 1141 he fought at Lincoln, where Stephen himself was taken prisoner, and a month later he rode into Winchester beside the Empress.[[dnb,ges]] A monk of Worcester, who had no cause to love him, heard from Miles’s own mouth that in all her time in England the Empress had not eaten one day’s food, nor had her table laid, except at his expense.[[flo]] On 25 July 1141, at Oxford, she made him Earl of Hereford.[[dnb]]",
  "Ef oedd ei milwr gorau ar ôl ei brawd, yr Iarll Robert o Gaerloyw. Marchogodd liw nos i Wallingford a thorri gwarchae’r brenin yno. Llosgodd Gaerwrangon, a Winchcombe wedyn, a chipiodd Gastell Henffordd.[[ges,flo,dnb]] Agorodd Gaerloyw i bawb yr oedd y brenin wedi difrodi eu tir.[[ges]] Ym mis Chwefror 1141 ymladdodd yn Lincoln, lle cymerwyd Steffan ei hun yn garcharor, a mis yn ddiweddarach marchogodd i Gaer-wynt wrth ochr yr Ymerodres.[[dnb,ges]] Clywodd mynach o Gaerwrangon, nad oedd ganddo achos i’w garu, o enau Miles ei hun nad oedd yr Ymerodres, yn ei holl amser yn Lloegr, wedi bwyta gwerth diwrnod o fwyd, na chael gosod ei bwrdd, ond ar ei draul ef.[[flo]] Ar 25 Gorffennaf 1141, yn Rhydychen, gwnaeth hi ef yn Iarll Henffordd.[[dnb]]"),
 ("Seven weeks later it nearly ended at Winchester. The Empress’s army was cut to pieces in the retreat. Miles was surrounded. He threw off his armour and all his gear, and got away on his own, and came home to Gloucester ‘weary, alone, and half naked’.[[flo]]",
  "Saith wythnos yn ddiweddarach bu bron i’r cwbl ddod i ben yng Nghaer-wynt. Chwalwyd byddin yr Ymerodres wrth iddi gilio. Amgylchynwyd Miles. Taflodd ei arfwisg a’i holl offer, a dianc ar ei ben ei hun, a chyrraedd adref i Gaerloyw yn flinedig, yn unig ac yn hanner noeth.[[flo]]"),
 ("He went on adding to his Welsh lands. Brian fitz Count handed him Abergavenny in 1141 or 1142, and so he now had Caldicot, Abergavenny and Brecon, a line of lordships from the Severn shore to the upper Usk.[[wal]] At Caldicot he had the first castle put up in earth and timber.[[cite:cb07-cadw-sam-caldicot]]",
  "Daliai i ychwanegu at ei diroedd yng Nghymru. Trosglwyddodd Brian fitz Count y Fenni iddo yn 1141 neu 1142, ac felly roedd ganddo bellach Gil-y-coed, y Fenni ac Aberhonddu, llinell o arglwyddiaethau o lan Hafren i flaenau Wysg.[[wal]] Yng Nghil-y-coed cododd y castell cyntaf, o bridd a phren.[[cite:cb07-cadw-sam-caldicot]]"),
 ("But his money and his men were going into the war in England. The lords of the border had nothing to spare for Wales, and the Cymry used the time well.[[wal]] Ceredigion stayed free. In Gwynedd and in Powys the Welsh kings were growing stronger every year.[[wal]]",
  "Ond i’r rhyfel yn Lloegr yr âi ei arian a’i wŷr. Nid oedd gan arglwyddi’r gororau ddim dros ben at Gymru, a gwnaeth y Cymry ddefnydd da o’r amser.[[wal]] Arhosodd Ceredigion yn rhydd. Yng Ngwynedd ac ym Mhowys roedd brenhinoedd Cymru’n cryfhau bob blwyddyn.[[wal]]"),
 ("## Christmas Eve 1143", "## Noswyl Nadolig 1143"),
 ("War has to be paid for. In 1143 Miles was short of money for his soldiers, and he demanded it from the Church. Robert de Béthune, Bishop of Hereford, had once been prior of Llanthony. He refused. Property given to God, he said, was not for any layman to touch. Miles sent his men to lay the bishop’s lands waste.[[ges,vch]]",
  "Rhaid talu am ryfel. Yn 1143 roedd Miles yn brin o arian i’w filwyr, a mynnodd ef gan yr Eglwys. Bu Robert de Béthune, Esgob Henffordd, yn brior Llanddewi Nant Hodni ar un adeg. Gwrthododd. Nid oedd gan yr un lleygwr hawl i gyffwrdd ag eiddo a roddwyd i Dduw, meddai. Anfonodd Miles ei wŷr i ddifrodi tiroedd yr esgob.[[ges,vch]]"),
 ("The bishop called his clergy together and cut Miles off from the Church. Then he closed the churches in all the earl’s lands. There was to be no service in any of them. Nobody could be buried, in earth or in water, until every farthing had been paid back.[[ges]] Miles promised to pay, but the reckoning dragged on, and he was still outside the Church when winter came.[[ges]]",
  "Galwodd yr esgob ei glerigwyr ynghyd a thorri Miles allan o’r Eglwys. Yna caeodd yr eglwysi yn holl diroedd yr iarll. Nid oedd gwasanaeth i fod yn yr un ohonynt. Ni châi neb ei gladdu, mewn pridd nac mewn dŵr, nes i bob ffyrling gael ei thalu’n ôl.[[ges]] Addawodd Miles dalu, ond llusgodd y cyfrif ymlaen, ac roedd yn dal y tu allan i’r Eglwys pan ddaeth y gaeaf.[[ges]]"),
 ("On Christmas Eve he went hunting deer in the Forest of Dean.[[llo,ges]] One of his own men shot at a stag. The arrow went into the earl’s breast, and he died where he fell.[[ges]]",
  "Ar Noswyl Nadolig aeth i hela ceirw yn Fforest y Ddena.[[llo,ges]] Saethodd un o’i wŷr ei hun at hydd. Aeth y saeth i fron yr iarll, a bu farw yn y fan.[[ges]]"),
 ("Two houses wanted the body. The canons of Llanthony Secunda claimed the man who had founded their priory, and the monks of Gloucester Abbey claimed him too. Three bishops had to hear the case, from Worcester, Hereford and St Davids. On 28 December they reached an agreement, and Miles was buried in the chapter house of Llanthony, beside Gloucester.[[dnb]]",
  "Roedd ar ddau dŷ eisiau’r corff. Hawliai canoniaid Llanthony Secunda y gŵr a sefydlodd eu priordy, a hawliai mynaich Abaty Caerloyw ef hefyd. Bu’n rhaid i dri esgob wrando’r achos, o Gaerwrangon, Henffordd a Thyddewi. Ar 28 Rhagfyr daethant i gytundeb, a chladdwyd Miles yng nghabidyldy Llanthony, ger Caerloyw.[[dnb]]"),
 ("Even there he was not left in peace. The prior, William of Wycombe, was an old friend of the bishop. He wrote a book about him, and in it he called the dead earl a tyrant. His own canons, who were tired of his strict rule, told the earl’s son what the prior had written. The new earl swore vengeance on the house, and William had to resign and leave Gloucester for good.[[vch]]",
  "Hyd yn oed yno ni chafodd lonydd. Hen gyfaill i’r esgob oedd y prior, William o Wycombe. Ysgrifennodd lyfr amdano, a galw’r iarll marw’n ormeswr ynddo. Roedd ei ganoniaid ei hun wedi blino ar ei reolaeth lem, a dywedasant wrth fab yr iarll beth a ysgrifennodd y prior. Tyngodd yr iarll newydd ddial ar y tŷ, a bu’n rhaid i William ymddiswyddo a gadael Caerloyw am byth.[[vch]]"),
 ("## Five Sons", "## Pum Mab"),
 ("His eldest son, Roger, built an abbey for monks at Flaxley in the Forest, on the spot where his father died.[[llo]] In 1155 he stood out against the new king, Henry II, counting on the Welshmen of Brycheiniog to stand with him.[[llo]] He submitted, but he died within the year.[[wal]] There were four more, Walter, Henry, William and Mahel, and Gerald calls them all famous soldiers.[[ger]] Four of the five held their father’s lands in turn. Not one of them left a child.[[ger,llo]]",
  "Cododd ei fab hynaf, Roger, abaty i fynaich yn Flaxley yn y Fforest, yn y fan lle bu farw ei dad.[[llo]] Yn 1155 safodd yn erbyn y brenin newydd, Harri II, gan bwyso ar gefnogaeth Cymry Brycheiniog.[[llo]] Ildiodd, ond bu farw cyn pen y flwyddyn.[[wal]] Roedd pedwar arall, Walter, Henry, William a Mahel, a geilw Gerallt hwy i gyd yn filwyr enwog.[[ger]] Daliodd pedwar o’r pump diroedd eu tad yn eu tro. Ni adawodd yr un ohonynt blentyn.[[ger,llo]]"),
 ("Henry was killed in Gwent on 12 April 1175 by Seisyll ap Dyfnwal, the Welsh lord of the hills above Abergavenny. A few months later Mahel was staying at Bronllys Castle when it caught fire, and a stone fell on his head from the top of the tower.[[llo]] The lands went to their sisters. Margaret took Caldicot to the de Bohuns, and Bertha took Brecon and Abergavenny to the de Braoses.[[wal]]",
  "Lladdwyd Henry yng Ngwent ar 12 Ebrill 1175 gan Seisyll ap Dyfnwal, arglwydd Cymreig y bryniau uwchlaw’r Fenni. Ychydig fisoedd wedyn roedd Mahel yn aros yng Nghastell Bronllys pan aeth ar dân, a syrthiodd carreg ar ei ben o ben y tŵr.[[llo]] I’w chwiorydd yr aeth y tiroedd. Aeth Margaret â Chil-y-coed i deulu de Bohun, ac aeth Bertha ag Aberhonddu a’r Fenni i deulu de Braose.[[wal]]"),
 ("Gruffudd ap Rhys had a son as well, by Gwenllian, daughter of Gruffudd ap Cynan. He was the Lord Rhys. He ruled the south, and he began castles of his own at Dinefwr and at Cardigan, where the lady had once waited for Miles. The eisteddfod of 1176 was held there.[[cite:gr-dwb-rhys]]",
  "Roedd gan Gruffudd ap Rhys fab hefyd, o Wenllian, merch Gruffudd ap Cynan. Yr Arglwydd Rhys oedd hwnnw. Llywodraethai’r de, a dechreuodd godi ei gestyll ei hun yn Ninefwr ac yn Aberteifi, lle bu’r foneddiges gynt yn disgwyl am Miles. Yno y cynhaliwyd eisteddfod 1176.[[cite:gr-dwb-rhys]]"),
 ("The lake is still there below the hills, and in winter it still fills with birds. Miles had the king’s charter for it. He had the castle at Brecon and the sheriff’s seal, and he held on to all of it until the day he died. What people have told about him in Brycheiniog for more than eight hundred years is that he once gave an order by that water, and nothing answered.",
  "Mae’r llyn yno o hyd islaw’r bryniau, ac yn y gaeaf mae’n dal i lenwi ag adar. Roedd gan Miles siarter y brenin amdano. Roedd ganddo’r castell yn Aberhonddu a sêl y siryf, a daliodd ei afael ar y cwbl hyd ddydd ei farw. Yr hyn a adroddwyd amdano ym Mrycheiniog ers dros wyth can mlynedd yw iddo roi gorchymyn unwaith wrth y dŵr hwnnw, ac nad atebodd dim."),
]

P_EN = _own([a for a, _ in _T])
P_CY = _own([b for _, b in _T])

STORY = dict(id="miles-of-gloucester", era="medieval", art="castle", mins=11, figs=FIGS, people=[], places=[],
  links=[("person-gruffudd-ap-rhys.html", "Gruffudd ap Rhys, the prince at the lake", "Gruffudd ap Rhys, y tywysog wrth y llyn"),
         ("place-brecon-castle.html", "Brecon Castle", "Castell Aberhonddu"),
         ("place-llanthony.html", "Llanthony Priory", "Priordy Llanddewi Nant Hodni"),
         ("place-caldicot-castle.html", "Caldicot Castle", "Castell Cil-y-coed")],
  en=TITLE, cy=TITLE_CY,
  sumEn="Miles of Gloucester was given Brycheiniog with his bride in 1121. He rode over the mountains to Cardigan in 1136, fed an empress at his own expense, and was killed by an arrow on Christmas Eve 1143. The birds of Llangorse Lake would not sing for him.",
  sumCy="Cafodd Miles o Gaerloyw Frycheiniog gyda’i briodferch yn 1121. Marchogodd dros y mynyddoedd i Aberteifi yn 1136, bwydodd ymerodres ar ei draul ei hun, a lladdwyd ef gan saeth ar Noswyl Nadolig 1143. Ni chanai adar Llyn Syfaddan iddo.",
  pEn=P_EN, pCy=P_CY)

WIRE = {"miles-of-gloucester": dict(cy_slug="miles-o-gaerloyw", picture="c:Brecon Castle (geograph 4250259).jpg",
    related=["brecon-priory-monasteries", "brycheiniog-holds-on"], subjects=["war"], dwb=[],
    refs=[
      (_B, "Gerald of Wales", "The Itinerary through Wales", "1191, trans. R. C. Hoare",
       "The birds of the lake and the family of Brecon.", "Adar y llyn a theulu Aberhonddu.", _GER),
      (_B, "Thomas Forester (trans.)", "The Acts of King Stephen (Gesta Stephani)", "London, 1853",
       "The rescue at Cardigan, the war and the death of Miles.", "Yr achub yn Aberteifi, y rhyfel a marw Miles.", _GES),
      (_B, "Thomas Forester (trans.)", "The Chronicle of Florence of Worcester with the two Continuations", "London, 1854",
       "The war of the Empress, by a monk who had spoken with Miles.", "Rhyfel yr Ymerodres, gan fynach a fu’n siarad â Miles.", _FLO),
      (_B, "J. E. Lloyd", "A History of Wales, vol. ii", "London, 1911",
       "Brycheiniog under Miles, and the rising of 1136.", "Brycheiniog dan Miles, a gwrthryfel 1136.", _LLO),
      (_W, "John Horace Round", "Gloucester, Miles de, Earl of Hereford", "Dictionary of National Biography, vol. 21, 1890",
       "His life from the charters.", "Ei fywyd o’r siarteri.", _DNB),
      (_B, "David Walker", "Medieval Wales", "Cambridge University Press, 1990",
       "His lordships and his heirs.", "Ei arglwyddiaethau a’i etifeddion.", None),
      (_W, "William Page (ed.)", "The priory of Lanthony by Gloucester", "Victoria County History, Gloucester, vol. 2, 1907",
       "The second Llanthony.", "Yr ail Lanthony.", _VCH),
    ])}
