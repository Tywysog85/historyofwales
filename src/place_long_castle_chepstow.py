"""Castell Cas-gwent, Chepstow Castle: the ten-minute main page (Ifan, 23 November 2026: every big castle to a ten-minute
page, with more pages on its sieges, builders and people). Same format as src/place_long.py; the place id is "chepstow"
(more.py), so the page is place-chepstow.html. The town has its own page, town-chepstow.html, linked below.

The new sources for the whole Chepstow set (the castle, "Normans at Chepstow" in 1067 and "The siege of Chepstow" in
1648) are all kept here, prefix cs-. Each was opened and read on 23 November 2026: Cadw's visitor page, its
scheduled-monument report (MM003) and listed-building report (2475); William Coxe's Historical Tour in Monmouthshire
(1801), chapters 38 and 39; J. R. Phillips's Memoirs of the Civil War in Wales and the Marches (1874), both volumes,
with Colonel Ewer's letter of 25 May 1648 and Cromwell's letters of June 1648; J. E. Lloyd's History of Wales (1911);
Gerald of Wales's Journey through Wales (book I, chapter 4); G. T. Clark's Mediaeval Military Architecture (1884); and
William Gilpin's Observations on the River Wye (1782). The older keys (lp-, g09-, g11-, g27-, g72-, g77-, fin2-, fin3-,
b3d-, k3-, ki-, gl-) stay where they were.
Left out for want of a source that could be opened: Edward II's flight by way of Chepstow in 1326, and Bishop Jeremy
Taylor's spell as a prisoner here; a separate Henry Marten page (his story is told here instead) and a William Marshal
page (he is shared with Pembroke and Cardigan).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_CADW = ("Cadw", "Cadw")
_s("cs-cadw-visit", "Cadw, Chepstow Castle", "Cadw, Castell Cas-gwent", "Chepstow Castle", *_CADW,
   "Cadw’s visitor page: the castle ‘stretches out along a limestone cliff above the River Wye like a history lesson in "
   "stone’, the best place in Britain to see how castles changed to meet ever more destructive weapons; for more than six "
   "centuries it was home to some of the wealthiest and most powerful men of the medieval and Tudor ages; begun in 1067 by "
   "Earl William fitz Osbern, close friend of William the Conqueror; William Marshal, Roger Bigod and Charles Somerset each "
   "made their mark before it declined after the Civil War; its lords moved from house to house, bringing their gold and "
   "silver vessels, rich silk and brightly painted furniture with them.",
   "Tudalen ymwelwyr Cadw: mae’r castell yn ymestyn ar hyd clogwyn calchfaen uwchben afon Gwy ‘fel gwers hanes mewn "
   "carreg’, y lle gorau ym Mhrydain i weld sut y newidiodd cestyll i wynebu arfau mwy a mwy dinistriol; am dros chwe "
   "chanrif bu’n gartref i rai o wŷr cyfoethocaf a grymusaf yr Oesoedd Canol a chyfnod y Tuduriaid; dechreuwyd yn 1067 gan "
   "yr Iarll William fitz Osbern; gadawodd William Marshal, Roger Bigod a Charles Somerset eu hôl arno cyn iddo ddirywio "
   "wedi’r Rhyfel Cartref; symudai ei arglwyddi o dŷ i dŷ gan gludo eu llestri aur ac arian, sidan cyfoethog a dodrefn "
   "lliwgar gyda hwy.",
   "https://cadw.gov.wales/visit/places-to-visit/chepstow-castle")
_s("cs-cadw-sam", "Cadw, scheduled monument MM003", "Cadw, heneb gofrestredig MM003",
   "Chepstow Castle: scheduled monument full report (MM003)", *_CADW,
   "Begun in 1067 by William fitz Osbern on a limestone promontory above the Wye, commanding the town, the bridge into south "
   "Wales and the river; the Great Tower, 36 m by 14 m, the oldest building, has reused material probably brought from the "
   "Roman town of Venta Silurum (Caerwent), and was probably an audience chamber; the Upper Bailey was probably the heart "
   "of the first castle; Marshal’s Tower, with five fine windows, built by William Marshal (d. 1219) in the very early "
   "thirteenth century; the Upper Barbican added in the second quarter of the thirteenth century; the Middle Bailey walls and "
   "towers added by Marshal in the late twelfth century; the Lower Bailey added by Marshal and remodelled by Roger Bigod a "
   "hundred years later, with the hall, the earl’s ‘gloriette’ chamber and Marten’s Tower (the ‘New Tower’ of his accounts, "
   "begun about 1288, in use by 1293, with a basement, a room in the roof and a private chapel over the curtain wall); the "
   "main gatehouse, two round towers close together, thought to be the oldest twin-towered gatehouse in Britain, its left "
   "tower the prison and its right a guardroom; the doors of the upper and middle bailey gates, two layers of elm and oak "
   "boards clenched with iron nails, over 800 years old and believed to be the oldest castle doors surviving in Europe.",
   "Dechreuwyd yn 1067 gan William fitz Osbern ar bentir calchfaen uwchben Gwy, yn rheoli’r dref, y bont i dde Cymru a’r "
   "afon; y Tŵr Mawr, 36 m wrth 14 m, yr adeilad hynaf, gyda deunydd wedi’i ailddefnyddio a ddaeth yn ôl pob tebyg o dref "
   "Rufeinig Venta Silurum (Caer-went), ac a oedd yn neuadd dderbyn; y Beili Uchaf oedd calon y castell cyntaf; Tŵr Marshal, "
   "â phum ffenestr gain, gan William Marshal ar ddechrau’r drydedd ganrif ar ddeg; y Barbican Uchaf o ail chwarter y "
   "ganrif honno; muriau a thyrau’r Beili Canol gan Marshal ddiwedd y ddeuddegfed ganrif; y Beili Isaf gan Marshal, wedi’i "
   "ailwampio gan Roger Bigod ganrif yn ddiweddarach, gyda’r neuadd, ystafell ‘gloriette’ yr iarll a Thŵr Marten (y ‘Tŵr "
   "Newydd’, a ddechreuwyd tua 1288 ac a oedd ar waith erbyn 1293, gyda chapel preifat); y prif borthdy, dau dŵr crwn yn "
   "agos at ei gilydd, y porthdy dau-dŵr hynaf ym Mhrydain yn ôl y gred; drysau pyrth y beili uchaf a’r beili canol, dwy "
   "haen o estyll llwyfen a derw wedi’u clensio â hoelion haearn, dros 800 oed, a’r drysau castell hynaf sydd wedi goroesi "
   "yn Ewrop yn ôl y gred.",
   "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=3137")
_s("cs-cadw-lb", "Cadw, listed building 2475", "Cadw, adeilad rhestredig 2475",
   "Chepstow Castle: full report for listed buildings (2475)", *_CADW,
   "Grade I, listed 1950. Domesday Book (1086) records a castle built by William fitz Osbern, who died in 1071; the Great "
   "Tower is traditionally held part of it, though it may rather belong to the years after the castle was forfeited to the "
   "Crown after 1075. William Marshal (1189–1219) rebuilt the upper and middle bailey defences, with a rectangular tower "
   "at the south-west corner, perhaps for his wife; the D-shaped towers of the middle bailey are very early examples of "
   "their kind; tree-ring dating puts the doors of the main gatehouse no later than the 1190s. Marshal was succeeded by five "
   "sons in turn; the upper barbican and a new storey on the Great Tower date from their time. In the last quarter of the "
   "thirteenth century Roger Bigod, fifth earl of Norfolk, built the great suite of rooms in the lower bailey and the "
   "massive south-east tower (Marten’s Tower), crowned by worn stone figures; timber ranges were added in the sixteenth "
   "century, and in the seventeenth the castle was refortified against artillery, especially on the south.",
   "Gradd I, rhestrwyd 1950. Mae Llyfr Domesday (1086) yn cofnodi castell a godwyd gan William fitz Osbern, a fu farw yn "
   "1071; credid yn draddodiadol fod y Tŵr Mawr yn rhan ohono, er efallai ei fod yn perthyn i’r blynyddoedd wedi i’r Goron "
   "gymryd y castell ar ôl 1075. Ailgododd William Marshal (1189–1219) amddiffynfeydd y beili uchaf a’r beili canol; mae "
   "tyrau siâp D y beili canol ymhlith yr enghreifftiau cynharaf; mae cylchoedd coed drysau’r prif borthdy yn eu dyddio i "
   "ddim hwyrach na’r 1190au. Dilynwyd Marshal gan bump o’i feibion yn eu tro. Yn chwarter olaf y drydedd ganrif ar ddeg "
   "cododd Roger Bigod, pumed iarll Norfolk, ystafelloedd mawr y beili isaf a’r tŵr anferth yn y de-ddwyrain (Tŵr "
   "Marten), a ffigurau carreg ar ei ben; yn yr ail ganrif ar bymtheg ailgaerwyd y castell rhag magnelau.",
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2475")

_COXE = _AO + "historicaltourin00coxe"
_COXEBY = ("William Coxe, T. Cadell and W. Davies, London, 1801", "William Coxe, T. Cadell a W. Davies, Llundain, 1801")
_s("cs-coxe-38", "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 38: the castle of Chepstow or Striguil (pp. 365–377)",
   *_COXEBY,
   "Coxe describes the castle on the brow of a precipice over the Wye, its north side built so close to the edge that it "
   "seems part of the cliff, with four courts and twenty-four old chimneys; Domesday Book shows that William fitz Osbern "
   "built the castle of ‘Estrighoiel’; his son Roger rebelled, lost his lands and died in prison, after burning the robes "
   "the king sent him at Easter; Gilbert Strongbow held the whole lordship of Striguil and was styled earl of Striguil; "
   "his son Richard Strongbow landed at Waterford in 1171 and won Leinster; Gerald of Wales called him ‘verie liberall, "
   "courteous, and gentle’; his daughter Isabel brought Striguil to William Marshal, who ‘supported the tottering crown’ "
   "of King John, fixed Henry III on the throne and died in 1219, with the epitaph ‘Sum qui Saturnum sibi sensit Hibernia, "
   "solem Anglia, Mercurium Normannia, Gallia Martem’; his five sons died without issue and Hugh Bigod, by his marriage "
   "with Maud, the eldest daughter, had the castle and borough; later lords were Thomas de Brotherton, the Mowbrays, "
   "William Herbert, earl of Pembroke, who bought it, and Charles Somerset, earl of Worcester. In 1645 Colonel Morgan, "
   "governor of Gloucester, with 300 horse and 400 foot, took the town and made the governor, Colonel Fitzmorris, surrender "
   "the castle; Sir Nicholas Kemeys later won the castle by a secret understanding that gave him the west gate; Cromwell "
   "took the town but assaulted the castle without success, though it had only 160 men, and left Colonel Ewer, with a train of artillery, seven companies of foot and four "
   "troops of horse, to besiege it; the garrison ‘defended themselves valiantly’ until their food was gone and still refused mercy, hoping to escape by a boat, until a "
   "soldier swam the river with a knife between his teeth, cut its cable and brought it away; the castle was stormed and "
   "Sir Nicholas and 40 men slain; Parliament gave the captain who brought the news £50; the castle and park, with the chase "
   "of Wentwood, were settled by Parliament on Oliver Cromwell; at the Restoration they went back to the marquess of "
   "Worcester; Mrs Williams, who lived in the castle rooms and was 85 when Coxe met her, held them on a lease that ended at "
   "her death in 1799.",
   "Mae Coxe yn disgrifio’r castell ar ymyl dibyn uwchben Gwy, a’i ochr ogleddol mor agos at yr ymyl fel ei fod yn ymddangos "
   "yn rhan o’r clogwyn, gyda phedwar cwrt a phedwar simnai ar hugain; dengys Llyfr Domesday i William fitz Osbern godi "
   "castell ‘Estrighoiel’; gwrthryfelodd ei fab Roger a marw yn y carchar, wedi llosgi’r gwisgoedd a anfonodd y brenin "
   "iddo adeg y Pasg; Gilbert Strongbow a ddaliai holl arglwyddiaeth Striguil, ac fe’i gelwid yn iarll Striguil; glaniodd ei "
   "fab Richard Strongbow yn Waterford yn 1171 ac ennill Leinster; galwodd Gerallt Gymro ef yn hael, cwrtais a bonheddig; "
   "dug ei ferch Isabel Striguil i William Marshal, a gynhaliodd goron simsan y Brenin John, a gododd Harri III i’r orsedd "
   "ac a fu farw yn 1219; bu farw ei bum mab yn ddi-blant a chafodd Hugh Bigod, gŵr Maud, y ferch hynaf, y castell; wedyn "
   "daeth Thomas de Brotherton, y Mowbrayaid, William Herbert, iarll Penfro, a’i prynodd, a Charles Somerset, iarll "
   "Caerwrangon. Yn 1645 cipiodd y Cyrnol Morgan, llywodraethwr Caerloyw, y dref a gwneud i’r llywodraethwr, y Cyrnol "
   "Fitzmorris, ildio’r castell; yn ddiweddarach enillodd Syr Nicholas Kemeys y castell drwy gytundeb cudd a roddodd y "
   "porth gorllewinol iddo; cipiodd Cromwell y dref ond methu ag ymosod ar y castell, er mai dim ond 160 o wŷr oedd ynddo, a "
   "gadael y Cyrnol Ewer i warchae arno; daliodd y gwarchodlu allan nes i’w bwyd ddarfod, gan obeithio dianc mewn cwch, nes "
   "i filwr nofio’r afon â chyllell rhwng ei ddannedd, torri’r rhaff a dod â’r cwch ymaith; ymosodwyd ar y castell a "
   "lladdwyd Syr Nicholas a 40 o wŷr; rhoddodd y Senedd £50 i’r capten a ddaeth â’r newydd; rhoddwyd y castell, y parc a "
   "fforest Coed Gwent i Oliver Cromwell; adeg yr Adferiad aethant yn ôl i ardalydd Caerwrangon; daliai Mrs Williams, a oedd "
   "yn byw yn ystafelloedd y castell ac yn 85 oed pan gyfarfu Coxe â hi, brydles a ddaeth i ben pan fu farw yn 1799.",
   _COXE)
_s("cs-coxe-39", "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 39: Harry Marten’s Tower (pp. 378–390)",
   *_COXEBY,
   "Henry Marten, one of those who signed the death warrant of Charles I, was confined in the south-east tower; Coxe found "
   "not a dungeon but a comfortable suite: a room for Marten and his wife, 36 feet by 23, with two fireplaces and three "
   "windows, and lodgings above for his servants; born at Oxford in 1602, son of the judge Sir Henry Marten, he sat for "
   "Berkshire and wished for a commonwealth of representatives chosen by the people; at the Restoration he gave himself up "
   "on the king’s proclamation, was tried and found guilty, and was spared on condition of perpetual imprisonment, first in "
   "the Tower of London and then at Chepstow, where he was treated with great leniency: his wife lived with him, he kept his "
   "property, received visitors and, with a guard, visited the gentry round about, especially at St Pierre; two of his "
   "maidservants spoke of him as a kind master; he died of a stroke at dinner, aged 78, in the twentieth year of his "
   "confinement, and was buried in the chancel of the parish church; his own epitaph begins ‘September the 9, in the Year "
   "of our Lord 1680, Was buryed a true Englishman, Who in Berkshire was well known To love his country’s freedom ’bove his "
   "own’.",
   "Carcharwyd Henry Marten, un o’r rhai a lofnododd warant marwolaeth Siarl I, yn y tŵr de-ddwyreiniol; nid daeargell a "
   "gafodd Coxe ond cyfres gyfforddus o ystafelloedd: ystafell i Marten a’i wraig, 36 troedfedd wrth 23, gyda dau le tân a "
   "thair ffenestr, a llety i’w weision uwchben; fe’i ganed yn Rhydychen yn 1602 ac roedd yn aelod dros Berkshire; adeg yr "
   "Adferiad ildiodd ar gyhoeddiad y brenin, fe’i cafwyd yn euog ac fe’i harbedwyd ar amod carchar am oes, yn Nhŵr Llundain "
   "ac yna yng Nghas-gwent, lle’r oedd ei wraig yn byw gydag ef, a châi dderbyn ymwelwyr a mynd, gyda gwarchodwr, i dai’r "
   "boneddigion, yn enwedig St Pierre; bu farw o strôc wrth ginio, yn 78 oed, yn ugeinfed flwyddyn ei gaethiwed, ac fe’i "
   "claddwyd yng nghangell eglwys y plwyf; mae ei feddargraff ei hun yn ei alw’n ‘wir Sais’ a garai ryddid ei wlad yn fwy "
   "na’i ryddid ei hun.",
   _COXE)

_PH1, _PH2 = _AO + "memoirsofcivilwa01philiala", _AO + "memoirsofcivilwa02philiala"
_PHBY = ("John Roland Phillips, Longmans, 1874", "John Roland Phillips, Longmans, 1874")
_s("cs-phil-1643", "Phillips, 1874", "Phillips, 1874",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, p. 153", *_PHBY,
   "Early in 1643, after the defeat of Lord Herbert’s Welsh army near Gloucester, Sir William Waller marched into "
   "Monmouthshire; the Welsh garrisons of Newnham, Ross bridge, Monmouth and Chepstow left their posts, and Waller entered "
   "the towns without striking a blow, but his men were weary of ‘the Welsh ways over the mountains’, where the Welsh, at "
   "home on their own hills and roads, had the advantage; he left Chepstow on 10 April.",
   "Yn gynnar yn 1643, wedi trechu byddin Gymreig yr Arglwydd Herbert ger Caerloyw, gorymdeithiodd Syr William Waller i "
   "Sir Fynwy; gadawodd gwarchodluoedd Cymreig Newnham, pont Rhosan, Trefynwy a Chas-gwent eu safleoedd, ac aeth Waller i’r "
   "trefi heb daro ergyd, ond roedd ei wŷr wedi blino ar ‘ffyrdd y Cymry dros y mynyddoedd’, lle’r oedd y fantais gan y "
   "Cymry; gadawodd Gas-gwent ar 10 Ebrill.",
   _PH1 + "/page/153")
_s("cs-phil-1644", "Phillips, 1874", "Phillips, 1874",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 257–258 and 272–273", *_PHBY,
   "In 1644 Sir John Winter fortified Beachley to secure the Severn crossing for the king; when Colonel Massey marched "
   "to stop him, the king’s men ‘out of Chepstow, some 600 strong’ tried to hinder his march, but failed, and Massey took "
   "the works; on Sunday 17 November 1644 Major Throgmorton marched out of Monmouth with some 300 men towards Chepstow, "
   "meaning to attack the castle; Royalists of Monmouth, some of them tenants of the Raglan family, told Lord Herbert, and "
   "Lord Charles Somerset with men from Raglan, Abergavenny and Llangibby forced Dixton gate before dawn on the 19th and "
   "won the town back; Massey met the party that had gone towards Chepstow in the Forest of Dean, and all Monmouthshire "
   "was once more lost to Parliament.",
   "Yn 1644 caerodd Syr John Winter Beachley i ddiogelu croesfan Hafren i’r brenin; pan orymdeithiodd y Cyrnol Massey i’w "
   "rwystro, ceisiodd gwŷr y brenin ‘o Gas-gwent, rhyw 600 o gryfder’ ei atal, ond methu; ar ddydd Sul 17 Tachwedd 1644 "
   "gorymdeithiodd y Mejor Throgmorton o Drefynwy gyda rhyw 300 o wŷr tua Chas-gwent i ymosod ar y castell; rhoddodd "
   "brenhinwyr Trefynwy wybod i’r Arglwydd Herbert, a thorrodd yr Arglwydd Charles Somerset borth Dixton cyn y wawr ar y "
   "19eg ac adennill y dref; collwyd Sir Fynwy gyfan i’r Senedd unwaith eto.",
   _PH1 + "/page/257")
_s("cs-phil-1645", "Phillips, 1874", "Phillips, 1874",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 339–340", *_PHBY,
   "Chepstow had long been held for the king, with Colonel Fitzmorris as governor of the castle; Colonel Morgan, governor of "
   "Gloucester and himself a Monmouthshire man, crossed the Severn with some 300 horse and about 400 foot; the town made no "
   "resistance, but the castle refused to yield; batteries were made, a breach opened with mortars, and on Saturday "
   "11 October 1645 the castle was yielded with about sixty men, among them the governor, three lieutenant-colonels and "
   "majors and six captains, and thirty horses, seventeen pieces of ordnance, three hundred arms and ten barrels of powder.",
   "Bu Cas-gwent yn hir yn nwylo’r brenin, a’r Cyrnol Fitzmorris yn llywodraethwr y castell; croesodd y Cyrnol Morgan, "
   "llywodraethwr Caerloyw ac yntau’n ŵr o Sir Fynwy, afon Hafren gyda rhyw 300 o wŷr meirch a thua 400 o wŷr traed; nid "
   "ymladdodd y dref, ond gwrthododd y castell ildio; codwyd magnelfeydd a thorri bwlch â morterau, ac ar ddydd Sadwrn "
   "11 Hydref 1645 ildiwyd y castell gyda thua thrigain o wŷr, yn eu plith y llywodraethwr, tri is-gyrnol a mejor a chwe "
   "chapten, a deg ar hugain o geffylau, dau ddarn ar bymtheg o ynnau, tri chant o arfau a deg casgen o bowdr.",
   _PH1 + "/page/339")
_s("cs-phil-1648", "Phillips, 1874", "Phillips, 1874",
   "Memoirs of the Civil War in Wales and the Marches, vol. I, pp. 398 and 406–409", *_PHBY,
   "In 1648 Monmouthshire was quiet at first, with the old marquess of Worcester in prison and his son abroad, but Sir "
   "Charles Kemeys threw himself into the rising, and by a stratagem Chepstow Castle was taken by Sir Nicholas Kemeys; Sir "
   "Trevor Williams was probably partly behind its surprise. Cromwell reached Monmouth on 10 May, where he heard of the victory "
   "at St Fagans; on the 11th he came to Chepstow, where the town walls were lined with musketeers, but Colonel Pride’s men "
   "took the gate and the town; the garrison fell back into the strong castle, and Cromwell, with no time for a siege, left "
   "Colonel Ewer before it and was at Cardiff on the 15th. Ewer brought guns from Gloucester, razed the battlements, silenced "
   "the castle’s guns and on 25 May made a breach; ‘Esquire’ Lewis, of St Pierre, Phillips thought, offered from the walls to "
   "yield to mercy; Kemeys would yield only if he and his men could march out; when Ewer refused, the soldiers deserted him, "
   "Ewer’s men rushed in and Sir Nicholas Kemeys fell; 120 officers and men were taken.",
   "Yn 1648 roedd Sir Fynwy’n dawel ar y dechrau, ond taflodd Syr Charles Kemeys ei hun i’r gwrthryfel, a thrwy ystryw "
   "cipiwyd Castell Cas-gwent gan Syr Nicholas Kemeys; mae’n debyg fod gan Syr Trevor Williams ran yn hynny. Cyrhaeddodd "
   "Cromwell Drefynwy ar 10 Mai, lle clywodd am fuddugoliaeth Sain Ffagan; ar yr 11eg daeth i Gas-gwent, lle’r oedd "
   "mysgedwyr ar furiau’r dref, ond cipiodd gwŷr y Cyrnol Pride y porth a’r dref; ciliodd y gwarchodlu i’r castell cadarn, "
   "a gadawodd Cromwell y Cyrnol Ewer o’i flaen; roedd yng Nghaerdydd ar y 15fed. Daeth Ewer â gynnau o Gaerloyw, chwalu’r "
   "murfylchau a thewi gynnau’r castell, ac ar 25 Mai torri bwlch; cynigiodd ‘Esquire’ Lewis ildio i drugaredd; ni ildiai "
   "Kemeys oni châi ef a’i wŷr orymdeithio allan; pan wrthododd Ewer, gadawodd y milwyr ef, rhuthrodd gwŷr Ewer i mewn a "
   "syrthiodd Syr Nicholas Kemeys; daliwyd 120 o swyddogion a milwyr.",
   _PH1 + "/page/406")
_s("cs-phil-ewer", "Ewer’s letter, 1648", "Llythyr Ewer, 1648",
   "Colonel Isaac Ewer to the Speaker, Chepstow, 25 May 1648 (A Full Relation of the Taking of Chepstow Castle), in Phillips, "
   "Memoirs of the Civil War in Wales and the Marches, vol. II, document CXII, pp. 375–376", *_PHBY,
   "Ewer’s own account: Cromwell, marching on to Pembroke, left him with his regiment to take Chepstow Castle, held by Sir "
   "Nicholas Kemeys with 120 officers and soldiers; he sent for two guns from Gloucester and two from a ship, beat down the "
   "battlements of the towers and silenced the castle’s guns; a mortar shot fell into the governor’s chamber, so that he moved "
   "his lodging to the other end of the castle; on the morning of 25 May the batteries were finished, and about noon they made "
   "‘a hole through the wall, so low that a man might walk into it’; some of the garrison tried to come away and were fired on "
   "to keep them in; ‘Esquire’ Lewis spoke from the wall to gentlemen of the county he knew, offering to yield to mercy; Ewer "
   "said it was Sir Nicholas Kemeys and his officers he aimed at; persuaded by the gentlemen, he dismounted and went to the "
   "drawbridge, where Kemeys spoke with him through a port-hole and asked that all might march out with nothing taken from "
   "them; Ewer offered only mercy, ‘which he swore he would not do’; the soldiers then deserted him and ran out at the breach, "
   "Ewer’s men ran in, killed Sir Nicholas Kemeys and the man who had betrayed the castle, and took prisoner Esquire Lewis, "
   "Major Lewis, Major Thomas and others, 120 in all, who were put into the church, to be kept there until "
   "Cromwell sent further orders.",
   "Hanes Ewer ei hun: gadawodd Cromwell, ar ei ffordd i Benfro, ef a’i gatrawd i gipio Castell Cas-gwent, a ddelid gan Syr "
   "Nicholas Kemeys gyda 120 o swyddogion a milwyr; anfonodd am ddau wn o Gaerloyw a dau o long, chwalu murfylchau’r tyrau "
   "a thewi gynnau’r castell; syrthiodd ergyd morter i ystafell y llywodraethwr, a symudodd yntau i ben arall y castell; "
   "fore 25 Mai gorffennwyd y magnelfeydd, a thua hanner dydd gwnaed ‘twll drwy’r mur, mor isel fel y gallai dyn gerdded "
   "i mewn iddo’; siaradodd ‘Esquire’ Lewis o’r mur â boneddigion o’r sir, gan gynnig ildio i drugaredd; aeth Ewer at y "
   "bont godi, lle siaradodd Kemeys ag ef drwy dwll yn y mur a gofyn am gael gorymdeithio allan heb golli dim; ni chynigiai "
   "Ewer ddim ond trugaredd, ‘a thyngodd na wnâi hynny’; yna gadawodd y milwyr ef a rhedeg allan drwy’r bwlch, rhuthrodd "
   "gwŷr Ewer i mewn, lladd Syr Nicholas Kemeys a’r gŵr a fradychodd y castell, a dal 120, a roddwyd yn yr eglwys.",
   _PH2 + "/page/375")
_s("cs-phil-cromwell", "Cromwell’s letters, 1648", "Llythyrau Cromwell, 1648",
   "Cromwell’s letters from the leaguer before Pembroke, June 1648, in Phillips, Memoirs of the Civil War in Wales and the "
   "Marches, vol. II, document CXVI, pp. 389–391", *_PHBY,
   "Cromwell ordered Colonel Saunders to seize Sir Trevor Williams of Llangibby, ‘very deep in the plot of betraying "
   "Chepstow Castle’, and Mr Morgan, the high sheriff of Monmouthshire, describing Williams as ‘full of craft and subtlety, "
   "very bold and resolute’, with a strong house well stored with arms and neighbours ready to rescue him, and told Saunders to use the pretence of quartering his men about Newport and Caerleon; on 18 June he "
   "warned Richard Herbert of St Julian’s that through such secret practices Sir Nicholas Kemeys, ‘with his horse, did "
   "surprise the Castle of Chepstow’, and that papers taken by Colonel Ewer on recovering the castle showed Sir Trevor "
   "Williams had set the plot on foot; Captain Nicholas then held Chepstow for Parliament.",
   "Gorchmynnodd Cromwell i’r Cyrnol Saunders ddal Syr Trevor Williams o Langybi, a oedd ‘yn ddwfn iawn yn y cynllwyn i "
   "fradychu Castell Cas-gwent’, a Mr Morgan, uchel siryf Sir Fynwy, gan ddisgrifio Williams yn ŵr ‘llawn cyfrwystra, "
   "hy a phenderfynol iawn’; ar 18 Mehefin rhybuddiodd Richard Herbert o St Julian’s mai drwy’r fath ddichellion y bu i Syr "
   "Nicholas Kemeys, ‘gyda’i wŷr meirch, gipio Castell Cas-gwent’, ac i bapurau a gafodd Ewer yn y castell ddangos mai Syr "
   "Trevor Williams a gychwynnodd y cynllwyn; y Capten Nicholas a ddaliai Gas-gwent dros y Senedd wedyn.",
   _PH2 + "/page/389")

_LL1, _LL2 = _AO + "historyofwalesfr01lloyuoft", _AO + "historyofwalesfr02lloyuoft"
_LLBY = ("J. E. Lloyd, Longmans, 1911", "J. E. Lloyd, Longmans, 1911")
_s("cs-lloyd-gwent", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 278–279", *_LLBY,
   "The two cantrefs of the kingdom of Gwent filled the land between the Usk, the Wye, the Monnow and the sea; the great "
   "forest of Wentwood (Coed Gwent) parted it into Gwent Iscoed by the sea and Gwent Uchcoed in the uplands; the seaboard "
   "part, though smaller, was the more important, famed for its fertility, and the wheat and bees of Maes Gwenith passed "
   "into a proverb throughout Wales; here the princes of Gwent held court, and here was Caerwent, from which the land took "
   "its name; the men of Gwent revered St Tathan, teacher at Caerwent, as the father of their land.",
   "Llenwai dau gantref teyrnas Gwent y tir rhwng Wysg, Gwy, Mynwy a’r môr; rhannai fforest fawr Coed Gwent hi’n Went Is "
   "Coed ger y môr a Gwent Uwch Coed yn yr ucheldir; y rhan ger y môr, er yn llai, oedd bwysicaf, ac yn enwog am ei "
   "ffrwythlondeb, a daeth gwenith a gwenyn Maes Gwenith yn ddihareb drwy Gymru; yma y cynhaliai tywysogion Gwent eu llys, "
   "ac yma’r oedd Caer-went, a roddodd ei henw i’r wlad; parchai gwŷr Gwent Sant Tathan, athro yng Nghaer-went, yn dad eu "
   "gwlad.",
   _LL1 + "/page/278")
_s("cs-lloyd-1040", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 363–364", *_LLBY,
   "Gwent Iscoed had been taken about 1040 by the house of Morgannwg: Meurig ap Hywel ab Owain, who ruled for his aged father "
   "before his death in 1043, won the land and ruled it through his son Cadwgan.",
   "Cipiwyd Gwent Is Coed tua 1040 gan dylwyth Morgannwg: enillodd Meurig ap Hywel ab Owain, a deyrnasai yn lle ei dad oedrannus "
   "cyn ei farw yn 1043, y wlad a’i rheoli drwy ei fab Cadwgan.",
   _LL2 + "/page/363")
_s("cs-lloyd-375", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 373–376 and notes", *_LLBY,
   "William fitz Osbern, lord of Breteuil, the king’s second cousin and hereditary steward of Normandy, was made earl of "
   "Hereford, and in four years did so much that with a longer life he might have won South Wales twenty years sooner; he "
   "built strong castles at Wigmore, Clifford, Ewias Harold, Monmouth and Chepstow, each the centre of a Norman settlement; "
   "he attacked Maredudd and Rhys ab Owain of Deheubarth and Cadwgan ap Meurig of Morgannwg (Orderic: he ‘laid low the Welsh "
   "kings Rhys, Cadwgan and Maredudd and many others’), and from his bases at Monmouth and Chepstow pushed on to the Usk, "
   "ending the independence of this ancient border realm; many of the people kept their lands on the easy terms Gruffudd ap "
   "Llywelyn had given them, and the Welsh maers kept their offices: Domesday names three under the castle of "
   "‘Estrighoiel’, Elmui, Idhel and Wasuuic, the Elinui son of Idnerth, Ithel son of Teudus and Guassuith who witness a grant "
   "in the Book of Llandaff; in 1086 four villages in Gwent had still not recovered from being laid waste ‘per regem "
   "Caraduech’, by King Caradog; fitz Osbern left England at the end of 1070 and was killed near Cassel in Flanders on 20 "
   "February 1071; his son Roger plotted against the king in 1075 and was punished with lifelong prison and the loss of all "
   "his lands.",
   "Gwnaed William fitz Osbern, arglwydd Breteuil, ail gefnder y brenin, yn iarll Henffordd, ac mewn pedair blynedd "
   "cyflawnodd gymaint fel y gallai, o fyw’n hwy, fod wedi ennill De Cymru ugain mlynedd ynghynt; cododd gestyll cryfion yn "
   "Wigmore, Clifford, Ewias Harold, Trefynwy a Chas-gwent; ymosododd ar Faredudd a Rhys ab Owain o Ddeheubarth ac ar "
   "Gadwgan ap Meurig o Forgannwg (Orderic: ‘bwriodd i lawr y brenhinoedd Cymreig Rhys, Cadwgan a Maredudd’), a gwthio "
   "ymlaen at Wysg, gan ddod ag annibyniaeth yr hen deyrnas ffin hon i ben; cadwodd llawer eu tiroedd ar y telerau hawdd a "
   "roddodd Gruffudd ap Llywelyn iddynt, a chadwodd y meiri Cymreig eu swyddi: mae Domesday yn enwi tri dan gastell "
   "‘Estrighoiel’, sef Elinui ab Idnerth, Ithel ap Teudus a Guassuith o Lyfr Llandaf; yn 1086 roedd pedwar pentref yng "
   "Ngwent heb ddod dros eu difrodi ‘per regem Caraduech’, gan y Brenin Caradog; lladdwyd fitz Osbern ger Cassel yn "
   "Fflandrys ar 20 Chwefror 1071; cynllwyniodd ei fab Roger yn erbyn y brenin yn 1075 a cholli’r cyfan.",
   _LL2 + "/page/373")
_s("cs-lloyd-clare", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 443–446 and 538 note", *_LLBY,
   "Henry I, before 1119, gave the forfeited lands of Earl Roger in Gwent Iscoed or Netherwent to Walter fitz Richard, "
   "brother of Gilbert fitz Richard, and so set the Clares between the Usk and the Wye, ‘where they long held in their hands "
   "the key of South Wales, the rock-built keep of Chepstow’; ‘Cas’ in names such as Cas Gwent (Chepstow) and Cas Llychwr is "
   "the Welsh for castle; the priory at Chepstow was the oldest of all the Norman church foundations in the area, made by "
   "William fitz Osbern a cell of his abbey of Cormeilles; Walter fitz Richard, founder of Tintern, died without issue in "
   "1138, and the lordship passed through Gilbert to his son Richard, called ‘comes Strigulensis’, earl of Striguil, as often "
   "as earl of Pembroke.",
   "Cyn 1119 rhoddodd Harri I diroedd fforffed yr Iarll Roger yng Ngwent Is Coed i Walter fitz Richard, brawd Gilbert fitz "
   "Richard, a gosod teulu Clare rhwng Wysg a Gwy, ‘lle buont yn hir yn dal yn eu dwylo allwedd De Cymru, gorthwr "
   "Cas-gwent ar ei graig’; ‘cas’, sef castell, sydd mewn enwau fel Cas-gwent a Chasllwchwr; priordy Cas-gwent oedd yr "
   "hynaf o sefydliadau eglwysig y Normaniaid yno, yn gell i abaty Cormeilles; bu farw Walter fitz Richard, sylfaenydd "
   "Tyndyrn, yn 1138, ac aeth yr arglwyddiaeth drwy Gilbert i’w fab Richard, ‘comes Strigulensis’, iarll Striguil.",
   _LL2 + "/page/443")
_s("cs-lloyd-1173", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 545–546", *_LLBY,
   "Henry II had taken Caerleon from Iorwerth ab Owain in 1171; in 1172 the killing of Iorwerth’s young son Owain by men of "
   "the Earl of Gloucester ended talks with the king; in 1173, when the great revolt against Henry broke out, Iorwerth won "
   "back the keep of Caerleon on 21 July, and on 16 August his son Hywel made a great raid on Nether Went that carried him "
   "to the walls of Chepstow; Hywel held the castle of Usk until it was betrayed to Earl Richard’s men, and early in 1175 "
   "Caerleon was lost and then given back to Iorwerth through the good offices of the Lord Rhys.",
   "Roedd Harri II wedi cymryd Caerllion oddi ar Iorwerth ab Owain yn 1171; yn 1172 rhoddodd lladd mab ifanc Iorwerth, "
   "Owain, gan wŷr Iarll Caerloyw ben ar y trafod â’r brenin; yn 1173, pan dorrodd y gwrthryfel mawr yn erbyn Harri, "
   "adenillodd Iorwerth orthwr Caerllion ar 21 Gorffennaf, ac ar 16 Awst aeth ei fab Hywel ar gyrch mawr drwy Went Is Coed "
   "hyd at furiau Cas-gwent; daliodd Hywel gastell Brynbuga nes ei fradychu i wŷr yr Iarll Richard, a rhoddwyd Caerllion "
   "yn ôl i Iorwerth drwy’r Arglwydd Rhys.",
   _LL2 + "/page/546")
_s("cs-lloyd-1233", "Lloyd, History of Wales", "Lloyd, History of Wales",
   "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. II, pp. 678–679, 711–712", *_LLBY,
   "In 1233 Richard Marshal, earl of Pembroke, rose against Henry III, and Llywelyn ab Iorwerth took his side: in the war "
   "on the March ‘the Welsh acted with the Marshall interest’; the earl won Abergavenny, Newport and Monmouth besides his "
   "own castles of Usk, Caerleon and Chepstow, and Hubert de Burgh, freed from captivity, was carried off to Chepstow by "
   "way of Aust ferry; Anselm, the fifth and last of the Earl Marshal’s sons, died at Chepstow in December 1245, none of "
   "them leaving children; in the share-out Roger of Norfolk succeeded, in right of his mother, to Chepstow and Nether Went.",
   "Yn 1233 cododd Richard Marshal, iarll Penfro, yn erbyn Harri III, ac ochrodd Llywelyn ab Iorwerth ag ef: yn y rhyfel "
   "ar y Mers ‘gweithredai’r Cymry gyda phlaid y Marshal’; enillodd yr iarll y Fenni, Casnewydd a Threfynwy yn ogystal â’i "
   "gestyll ei hun ym Mrynbuga, Caerllion a Chas-gwent, a chludwyd Hubert de Burgh, wedi’i ryddhau, i Gas-gwent dros fferi "
   "Aust; bu farw Anselm, pumed ac olaf meibion yr Iarll Marshal, yng Nghas-gwent ym mis Rhagfyr 1245, heb blant; yn y "
   "rhannu cafodd Roger o Norfolk, drwy ei fam, Gas-gwent a Gwent Is Coed.",
   _LL2 + "/page/679")
_s("cs-gerald-gwent", "Gerald of Wales", "Gerallt Gymro", "The Itinerary through Wales, book I, chapter 4",
   "Gerald of Wales, 1191, translated by Sir Richard Colt Hoare, Everyman edition",
   "Gerallt Gymro, 1191, cyfieithiad Syr Richard Colt Hoare, argraffiad Everyman",
   "‘The people of what is called Venta are more accustomed to war, more famous for valour, and more expert in archery, than "
   "those of any other part of Wales’: at the last taking of Abergavenny castle Welsh arrows went through the oaken door "
   "of a tower, four fingers thick, and the arrows were kept in the gate in memory; William de Braose told of a knight "
   "pinned to his saddle by an arrow through thigh, armour and saddle.",
   "‘Y mae pobl yr hyn a elwir Venta yn fwy cyfarwydd â rhyfel, yn enwocach am eu gwroldeb ac yn fwy medrus â’r bwa na "
   "phobl unrhyw ran arall o Gymru’: pan gipiwyd castell y Fenni y tro olaf aeth saethau’r Cymry drwy ddrws derw tŵr, "
   "pedwar bys o drwch, a chadwyd y saethau yn y porth er cof.",
   _AO + "itinerarythroug00girauoft")
_s("cs-clark", "Clark, Mediaeval Military Architecture", "Clark, Mediaeval Military Architecture",
   "Mediaeval Military Architecture in England, vol. I, pp. 120 and 168", "G. T. Clark, Wyman and Sons, 1884",
   "G. T. Clark, Wyman and Sons, 1884",
   "Chepstow stands on a cliff on the right bank of the Wye, a bridgehead covering the crossing of a river that cannot be "
   "forded there; the town’s name is English, ‘though its Domesday designation, Estrighoil, corrupted into Striguil, is "
   "Welsh’; the castle is cut off from the town by a deep ravine and stands outside the town wall, which was unusual; the "
   "keep, of Norman masonry, may be the work of William fitz Osbern or at latest of his son Roger; from Henry I’s reign it "
   "was held by the de Clares of the Strongbow line, often called earls of Striguil, and it let the Marshals hold their "
   "earldom against Henry III; Marten’s Tower is a good example of a mural tower, with a fine oratory.",
   "Saif Cas-gwent ar glogwyn ar lan dde Gwy, yn gwarchod croesfan afon na ellir ei rhydio yno; Saesneg yw enw’r dref, "
   "‘er mai Cymraeg yw ei henw yn Domesday, Estrighoil, a lygrwyd yn Striguil’; mae ceunant dwfn rhwng y castell a’r dref, "
   "ac mae y tu allan i fur y dref, peth anarferol; gallai’r gorthwr Normanaidd fod yn waith William fitz Osbern neu ei fab "
   "Roger; o deyrnasiad Harri I fe’i daliwyd gan deulu Clare, ‘ieirll Striguil’; mae Tŵr Marten yn enghraifft dda o dŵr "
   "mur, gydag oratori gain.",
   _AO + "mediaevalmilitar01claruoft")
_s("cs-gilpin", "Gilpin, 1782", "Gilpin, 1782", "Observations on the River Wye, and Several Parts of South Wales",
   "William Gilpin, R. Blamire, London, 1782", "William Gilpin, R. Blamire, Llundain, 1782",
   "Gilpin made his voyage down the Wye in 1770, and quotes the poet Thomas Gray, who made it the same year: he went down "
   "the river ‘in a boat for near 40 miles from Ross to Chepstow. Its banks are a succession of nameless beauties’; from "
   "Persfield (Piercefield) Gilpin saw the mouth of the Wye entering the Severn and the town of Chepstow with its castle "
   "and abbey.",
   "Aeth Gilpin ar ei fordaith i lawr Gwy yn 1770, ac mae’n dyfynnu’r bardd Thomas Gray, a’i gwnaeth yr un flwyddyn: aeth i "
   "lawr yr afon ‘mewn cwch am bron 40 milltir o Rosan i Gas-gwent. Mae ei glannau’n olyniaeth o brydferthwch dienw’; o "
   "Persfield gwelai Gilpin aber Gwy’n llifo i Hafren a thref Cas-gwent gyda’i chastell a’i habaty.",
   _AO + "cu31924104096304")


LONG["chepstow"] = dict(
    en=[
        "Castell Cas-gwent, Chepstow Castle, stretches out along a limestone cliff above the Wye, at the very edge of Wales. Cadw calls it ‘a history lesson in stone’. Begun in 1067, the year after Hastings, it is the oldest surviving stone fortification built in Britain since the Romans, and for more than six centuries it was home to some of the richest and most powerful men of their age.[[cite:cs-cadw-visit,g77-argus-chepstow,cs-cadw-sam]]",
        "|| Begun | 1067, by Earl William fitz Osbern[[cite:cs-cadw-sam,cs-cadw-visit]]",
        "|| In Domesday Book | ‘Estrighoiel’, a Welsh name, later Striguil[[cite:cs-clark,cs-cadw-lb]]",
        "|| Great builders | William Marshal (1189–1219) and Roger Bigod (from the 1270s)[[cite:cs-cadw-lb,cs-cadw-sam]]",
        "|| Oldest doors | Over 800 years old, believed the oldest castle doors in Europe[[cite:cs-cadw-sam]]",
        "|| Sieges | 1645 and 1648, in the Civil Wars[[cite:cs-phil-1645,cs-phil-ewer]]",
        "|| In the care of | Cadw[[cite:cs-cadw-visit]]",
        "## The kingdom of Gwent",
        "Long before any Norman came, this was the land of a Welsh kingdom. The two cantrefs of Gwent filled the country between the Usk, the Wye, the Monnow and the sea. The great forest of Wentwood, Coed Gwent, parted it into Gwent Is Coed, the lowland by the Severn, and Gwent Uwch Coed, the hill country to the north.[[cite:cs-lloyd-gwent]]",
        "The lowland was the richer part. It was famed for its fertile soil, and the wheat and the bees of Maes Gwenith passed into a proverb all over Wales. Here the princes of Gwent held their court, and here stood Caerwent, the old Roman town that gave the whole land its name. The men of Gwent honoured Saint Tathan, who taught at Caerwent, as the father of their country and the guardian of its rights.[[cite:cs-lloyd-gwent]]",
        "Gwent was ruled by its own kings for centuries. In its last free years it was held by the royal house of Morgannwg. About 1040 Meurig ap Hywel won Gwent Is Coed and ruled it through his son Cadwgan.[[cite:cs-lloyd-1040]] Then the great Gruffudd ap Llywelyn, king of all Wales, held it, and he gave its people easy and generous terms for their land.[[cite:cs-lloyd-375,g11-dwb-fitzosbern]]",
        "The men of Gwent did not bow to England. In 1065 Earl Harold built a hunting lodge for King Edward at Portskewet, only a few miles from Chepstow. On 24 August Caradog ap Gruffudd came down from the hills, killed the workmen and carried off the stores laid in for the king. The spirit of the Welsh, J. E. Lloyd wrote, was still unbroken.[[cite:b3d-lloyd2-march,k3-caradog-dwb]]",
        "-> place-caerwent.html | Caerwent, Venta Silurum",
        "## The year 1067",
        "Then everything changed. Within a year of Hastings, King William made his kinsman and closest friend, William fitz Osbern, earl of Hereford. Fitz Osbern built castles along the border at Wigmore, Clifford, Ewias Harold and Monmouth, and at Chepstow, where the road into south Wales crossed the Wye.[[cite:g11-dwb-fitzosbern,cs-lloyd-375]] From his bases at Monmouth and Chepstow he pushed on to the Usk, and he overthrew the Welsh kings Maredudd and Rhys ab Owain of Deheubarth and Cadwgan ap Meurig of Morgannwg.[[cite:cs-lloyd-375]]",
        "Even so, Gwent kept something of its own. Many of its people held their lands on the old terms Gruffudd ap Llywelyn had given them, and the Welsh maers stayed in their offices. Domesday Book names three of them under the castle of Chepstow: Elinui son of Idnerth, Ithel son of Teudus and Guassuith.[[cite:cs-lloyd-375]] The coming of the Normans has its own page.",
        "-> event-normans-at-chepstow.html | Normans at Chepstow, 1067",
        "## The Great Tower",
        "The oldest building in the castle is the Great Tower. It is a long hall of stone, 36 metres by 14, standing in the middle of the castle on its narrow ridge. Its builders took stone and tile from the ruins of Roman Caerwent and set them in its walls. It was most likely an audience chamber, a place where the lord sat in state to receive his people and do justice.[[cite:cs-cadw-sam,g09-ggat-wye003]]",
        "Who built it is still argued over. Domesday Book, in 1086, records a castle built here by William fitz Osbern, and the Great Tower has always been taken to be part of it.[[cite:cs-cadw-lb]] Cadw’s record notes that it may rather belong to the years after 1075, when the castle came to the Crown, and the Royal Commission suggests King William himself may have ordered it on his journey through South Wales in 1081.[[cite:cs-cadw-lb,lp-chepstow-coflein]]",
        "## A Welsh name on the cliffs",
        "The castle’s first name was Welsh. In Domesday Book it is ‘Estrighoiel’, the name that became Striguil, and G. T. Clark, the great Victorian scholar of castles, wrote that the name is Welsh.[[cite:cs-clark]] Gerald of Wales knew it as Strigul: the Wye, he wrote, ‘proceeds to Strigul castle, below which it empties itself into the sea’.[[cite:g77-gerald-desc-rivers]] The Welsh also called the place Cas-gwent, the castle in Gwent, from ‘cas’, the Welsh for castle.[[cite:cs-lloyd-clare]]",
        "For centuries Striguil was the name of the castle and its whole lordship, and the great lords who held it were called earls of Striguil. Only later did the English name of the market town below, Chepstow, take over.[[cite:g77-coxe-striguil,cs-clark]]",
        "## The house of Clare",
        "Fitz Osbern was killed in battle in Flanders in February 1071. His son Roger rose against the king in 1075 and lost everything.[[cite:cs-lloyd-375]] William Coxe tells how Roger, in prison, burned the royal robes the king had sent him at Easter, and the king swore that he would never come out of prison while he lived.[[cite:cs-coxe-38]] Chepstow stayed with the Crown until 1115.[[cite:fin2-ggat-lowerwye]]",
        "Then Henry I gave the lowland of Gwent to Walter fitz Richard of the great house of Clare. J. E. Lloyd wrote that the Clares long held in their hands ‘the key of South Wales, the rock-built keep of Chepstow’.[[cite:cs-lloyd-clare]] Walter founded Tintern Abbey up the valley in 1131, the first Cistercian house in Wales, and died without children in 1138.[[cite:g04-cist-tintern,cs-lloyd-clare]]",
        "The lordship passed to his nephew Gilbert, and then to Gilbert’s son Richard, called Strongbow. Both were styled earls of Striguil.[[cite:cs-coxe-38,cs-lloyd-clare]] In 1170 Richard landed at Waterford and won the kingdom of Leinster in Ireland.[[cite:cs-coxe-38]] Gerald of Wales drew him as a tall man with grey eyes and a soft voice, ‘verie liberall, courteous, and gentle’, a soldier who was never cast down by bad fortune nor puffed up by good.[[cite:cs-coxe-38]]",
        "## The Welsh lords of Gwent",
        "The Welsh of Gwent never forgot that it was their land. In the hills north and west of Chepstow, Welsh lords of the line of Caradog ap Gruffudd still held Caerleon and fought for their country.[[cite:k3-caradog-dwb]] In 1171 Henry II took Caerleon from Iorwerth ab Owain, and the next year Iorwerth’s young son Owain was killed by men of the Earl of Gloucester.[[cite:cs-lloyd-1173]]",
        "Iorwerth and his son Hywel struck back. In 1173, when the great revolt against Henry broke out, Iorwerth won back the keep of Caerleon on 21 July. On 16 August Hywel led a great raid through the lowland of Gwent that carried him to the very walls of Chepstow.[[cite:cs-lloyd-1173]] Through the help of the Lord Rhys, Iorwerth was given back Caerleon in 1175.[[cite:cs-lloyd-1173]]",
        "These were the men whom Gerald of Wales most admired as fighters. The people of Gwent, he wrote, were ‘more accustomed to war, more famous for valour, and more expert in archery, than those of any other part of Wales’. At Abergavenny their arrows went through an oak door four fingers thick, and the arrows were kept in the gate in memory of it.[[cite:cs-gerald-gwent]] The longbowmen of Gwent were known far beyond Wales.",
        "-> battle-gelli-carnant.html | Gelli Carnant, 1096: the men of Gwent rise",
        "## William Marshal",
        "In 1189 Strongbow’s daughter Isabel married William Marshal, and he became lord of Striguil.[[cite:cs-coxe-38,g11-coflein-chepstow]] Marshal was the most famous knight of his day. Coxe called him ‘the greatest warrior in a period of warfare’, who held up the tottering crown of King John and set the boy Henry III on his throne. His epitaph said that Ireland had known him as Saturn, England as the sun, Normandy as Mercury and France as Mars.[[cite:cs-coxe-38]]",
        "From the early 1190s until his death in 1219 Marshal rebuilt Chepstow. He gave it a new gatehouse at its eastern end, two round towers built close together and fitted with arrow loops. It is thought to be the oldest twin-towered gatehouse in Britain, and its left tower was the castle prison.[[cite:cs-cadw-sam,g11-coflein-chepstow]] He walled the middle bailey with D-shaped towers, very early examples of their kind, and in the upper bailey he built Marshal’s Tower, whose first-floor room is lit by five fine windows.[[cite:cs-cadw-lb,cs-cadw-sam]] Cadw says this shows that Marshal and his master craftsmen were at the forefront of castle design, building on what they had seen in France and the Holy Land.[[cite:cs-cadw-sam]]",
        "## The oldest castle doors in Europe",
        "Marshal also left something rarer than stone. Tree-ring dating has shown that the great wooden doors of the main gatehouse were made no later than the 1190s.[[cite:cs-cadw-lb]] Other doors survive in the gates of the upper and middle baileys. They are built of two layers of elm and oak boards, clenched together with a regular pattern of iron nails. At over 800 years old, they are believed to be the oldest castle doors surviving in Europe.[[cite:cs-cadw-sam]]",
        "## Marshal’s sons",
        "Marshal’s five sons held the castle one after another, and in their time the upper barbican was built and a new storey was added to the Great Tower.[[cite:cs-cadw-lb]] In 1233 the second son, Richard Marshal, rose against Henry III, and Llywelyn ab Iorwerth, Prince of Wales, took his side. In that war, Lloyd wrote, the Welsh fought with the Marshal cause, and the earl held his own castles of Usk, Caerleon and Chepstow.[[cite:cs-lloyd-1233]] None of the brothers left a child, and the youngest, Anselm, died at Chepstow in December 1245.[[cite:cs-lloyd-1233]]",
        "## Roger Bigod’s palace",
        "The Marshal lands were shared among the five daughters. Chepstow went with the eldest, Maud, to the Bigods, earls of Norfolk, and her grandson Roger Bigod made it a palace.[[cite:cs-coxe-38,cs-lloyd-1233]] In the 1270s he built a great range of rooms in the lower bailey, with a hall, kitchens and, above the service rooms, the earl’s own chamber, called the ‘gloriette’, a room fit for one of the richest lords of Edward I’s reign.[[cite:cs-cadw-sam,cs-cadw-lb]]",
        "Bigod also built the huge tower by the gate that is now called Marten’s Tower. His accounts call it the ‘New Tower’. It was begun about 1288 and in use by 1293, with a basement, three storeys, a room in the roof and a private chapel built out over the wall. Worn stone figures still stand on its battlements.[[cite:cs-cadw-sam,cs-cadw-lb]] Between 1272 and 1278 he walled the town as well with the Port Wall, up to four metres high, and long stretches of it still stand.[[cite:g11-cadw-portwall,g09-cadw-portwall-lb]] The same Roger was patron of the great new church at Tintern.[[cite:g04-cadwvisit-tintern,g04-cist-tintern]]",
        "## Later lords",
        "After the Bigods Chepstow passed to Thomas de Brotherton, a son of Edward I, and then to the Mowbrays, dukes of Norfolk.[[cite:cs-coxe-38]] When Owain Glyndŵr rose for Wales, a garrison was put into the castle against him.[[cite:lp-chepstow-coflein]] Later it was bought by William Herbert, earl of Pembroke, of the Welsh family of Raglan.[[cite:cs-coxe-38]]",
        "In the Wars of the Roses Jasper Tudor, uncle of the future Henry VII, came to Chepstow in 1471, and there Sir Roger Vaughan of Tretower was slain.[[cite:gl-jasper-dwb,g72-evans-vaughan]] Then the castle passed by marriage to Charles Somerset, later earl of Worcester. He too left his mark, and timber lodgings were built along the middle bailey in his century.[[cite:cs-cadw-visit,cs-cadw-lb]]",
        "## The Civil War",
        "In the Civil War Chepstow belonged to the Somersets of Raglan, the king’s greatest supporters in Wales, and it was held for the king. In October 1645 Colonel Morgan of Gloucester took the town and battered the castle until it yielded.[[cite:cs-phil-1645]] In 1648 Sir Nicholas Kemeys of Cefn Mabli won it back for the king by a stratagem. Oliver Cromwell took the town on 11 May and left Colonel Ewer to besiege the castle. On 25 May the guns broke the wall, and Sir Nicholas fell fighting rather than yield.[[cite:cs-phil-1648,cs-phil-ewer]] That siege has its own page.",
        "-> event-the-siege-of-chepstow.html | The siege of Chepstow, 1648",
        "Afterwards the castle was made strong again to resist cannon, above all on the south side.[[cite:cs-cadw-lb]] The castle, its park and the chase of Wentwood were given by Parliament to Cromwell, but at the Restoration they went back to the marquess of Worcester.[[cite:cs-coxe-38]]",
        "## Henry Marten’s Tower",
        "Bigod’s great tower by the gate takes its name from a prisoner. Henry Marten, a Berkshire member of Parliament, had signed the death warrant of Charles I. At the Restoration he gave himself up on the king’s word and was spared, on condition that he stayed a prisoner for life. He was kept at Chepstow from 1668 until he died in 1680.[[cite:cs-coxe-39,g72-coxe-chepstow,g11-coflein-chepstow]]",
        "His prison was no dungeon. Coxe found a comfortable suite: a room 36 feet by 23 with two fireplaces and three windows, where he lived with his wife, and lodgings above it for his servants. He kept his property, received visitors, and with a guard could visit his neighbours, above all the Lewis family at St Pierre. Two of his maids remembered him as a kind master. He died of a stroke at dinner, aged 78, and was buried in the parish church of Chepstow. His own epitaph calls him a man known ‘to love his country’s freedom ’bove his own’.[[cite:cs-coxe-39,g72-coxe-chepstow]]",
        "## The Wye Tour",
        "In the eighteenth century the ruin found new visitors. In 1770 the poet Thomas Gray went down the Wye ‘in a boat for near 40 miles from Ross to Chepstow’, and wrote that ‘its banks are a succession of nameless beauties’. William Gilpin made the same voyage that year, and his book of 1782 sent many more after him.[[cite:cs-gilpin]] With the rise of tourism, travellers came here in search of picturesque Wales, among them the German Carl Gottlob Kuttner in 1784.[[cite:g11-coflein-chepstow]]",
        "J. M. W. Turner painted the castle over the Wye in 1794, when he was nineteen, and Chepstow Museum has since bought his watercolour at auction.[[cite:g11-nation-turner]] When Coxe came, people still lived in the castle. Mrs Williams, aged 85, had rooms in the first court, and the family held them on a lease that ended only at her death in 1799.[[cite:cs-coxe-38]]",
        "## Visiting today",
        "Cadw now cares for the castle. Visitors walk from Marshal’s gatehouse through the lower bailey, past Bigod’s hall and kitchens, up through the middle and upper baileys to the Great Tower and the western barbican, the whole story of the castle laid out in order along the ridge.[[cite:cs-cadw-sam,cs-cadw-visit]] You can climb to the wall walks and to the top of Marten’s Tower, and the old doors are kept inside.[[cite:g11-cadw-chepstow,cs-cadw-sam]] In 2013 the castle was a film set for the fiftieth birthday of Doctor Who.[[cite:fin3-argus-chepstow]]",
        "The town below still has long stretches of Bigod’s Port Wall and its town gate.[[cite:g11-cadw-portwall]] The Wye Valley Walk follows the river for 136 miles from the uplands of mid Wales to the Severn here, and the Offa’s Dyke Path sets out for Prestatyn from Sedbury Cliffs across the river.[[cite:g11-wvw,g11-nt-offa]] Tintern Abbey is a few miles up the valley.",
        "-> town-chepstow.html | The town of Chepstow",
        "-> place-tintern.html | Tintern Abbey",
        "## More on Chepstow",
        "-> event-normans-at-chepstow.html | Normans at Chepstow, 1067: fitz Osbern and the kingdom of Gwent",
        "-> event-the-siege-of-chepstow.html | The siege of Chepstow, 1648",
        "-> battle-st-fagans.html | St Fagans, 1648",
        "-> story-william-marshal-and-his-five-sons.html | William Marshal and his five sons",
        "-> person-jasper-tudor.html | Jasper Tudor",
    ],
    cy=[
        "Mae Castell Cas-gwent yn ymestyn ar hyd clogwyn calchfaen uwchben afon Gwy, ar union ffin Cymru. ‘Gwers hanes mewn carreg’ yw ei ddisgrifiad gan Cadw. Fe’i dechreuwyd yn 1067, y flwyddyn ar ôl Hastings, a dyma’r amddiffynfa garreg hynaf sydd wedi goroesi ym Mhrydain o’r oes wedi’r Rhufeiniaid. Am dros chwe chanrif bu’n gartref i rai o wŷr cyfoethocaf a grymusaf eu hoes.[[cite:cs-cadw-visit,g77-argus-chepstow,cs-cadw-sam]]",
        "|| Dechreuwyd | 1067, gan yr Iarll William fitz Osbern[[cite:cs-cadw-sam,cs-cadw-visit]]",
        "|| Yn Llyfr Domesday | ‘Estrighoiel’, enw Cymraeg, Striguil yn ddiweddarach[[cite:cs-clark,cs-cadw-lb]]",
        "|| Adeiladwyr mawr | William Marshal (1189–1219) a Roger Bigod (o’r 1270au)[[cite:cs-cadw-lb,cs-cadw-sam]]",
        "|| Y drysau hynaf | Dros 800 oed, y drysau castell hynaf yn Ewrop yn ôl y gred[[cite:cs-cadw-sam]]",
        "|| Gwarchaeau | 1645 a 1648, yn y Rhyfeloedd Cartref[[cite:cs-phil-1645,cs-phil-ewer]]",
        "|| Yng ngofal | Cadw[[cite:cs-cadw-visit]]",
        "## Teyrnas Gwent",
        "Ymhell cyn dyfod yr un Norman, gwlad teyrnas Gymreig oedd hon. Llenwai dau gantref Gwent y tir rhwng Wysg, Gwy, Mynwy a’r môr. Rhannai fforest fawr Coed Gwent hi’n Went Is Coed, y tir isel ger Hafren, a Gwent Uwch Coed, y bryniau i’r gogledd.[[cite:cs-lloyd-gwent]]",
        "Y tir isel oedd y rhan gyfoethocaf. Roedd yn enwog am ei bridd ffrwythlon, a daeth gwenith a gwenyn Maes Gwenith yn ddihareb drwy Gymru gyfan. Yma y cynhaliai tywysogion Gwent eu llys, ac yma y safai Caer-went, yr hen dref Rufeinig a roddodd ei henw i’r wlad. Parchai gwŷr Gwent Sant Tathan, a fu’n athro yng Nghaer-went, yn dad eu gwlad ac yn warchodwr ei hawliau.[[cite:cs-lloyd-gwent]]",
        "Bu brenhinoedd Gwent ei hun yn ei rheoli am ganrifoedd. Yn ei blynyddoedd rhydd olaf daliwyd hi gan dylwyth brenhinol Morgannwg. Tua 1040 enillodd Meurig ap Hywel Went Is Coed a’i rheoli drwy ei fab Cadwgan.[[cite:cs-lloyd-1040]] Yna daliodd Gruffudd ap Llywelyn mawr, brenin Cymru gyfan, hi, a rhoddodd delerau hawdd a hael i’w phobl am eu tir.[[cite:cs-lloyd-375,g11-dwb-fitzosbern]]",
        "Ni phlygodd gwŷr Gwent i Loegr. Yn 1065 cododd yr Iarll Harold borthdy hela i’r Brenin Edward ym Mhorth Ysgewin, ychydig filltiroedd o Gas-gwent. Ar 24 Awst daeth Caradog ap Gruffudd i lawr o’r bryniau, lladd y gweithwyr a chludo ymaith y bwyd a gasglwyd i’r brenin. Roedd ysbryd y Cymry, meddai J. E. Lloyd, heb ei dorri o hyd.[[cite:b3d-lloyd2-march,k3-caradog-dwb]]",
        "-> place-caerwent.html | Caer-went, Venta Silurum",
        "## Y flwyddyn 1067",
        "Yna newidiodd popeth. O fewn blwyddyn i Hastings gwnaeth y Brenin Wiliam ei berthynas a’i gyfaill pennaf, William fitz Osbern, yn iarll Henffordd. Cododd fitz Osbern gestyll ar hyd y ffin yn Wigmore, Clifford, Ewias Harold a Threfynwy, ac yng Nghas-gwent, lle croesai’r ffordd i Dde Cymru afon Gwy.[[cite:g11-dwb-fitzosbern,cs-lloyd-375]] O’i gaerau yn Nhrefynwy a Chas-gwent gwthiodd ymlaen at Wysg, a bwriodd i lawr y brenhinoedd Cymreig Maredudd a Rhys ab Owain o Ddeheubarth a Chadwgan ap Meurig o Forgannwg.[[cite:cs-lloyd-375]]",
        "Er hynny cadwodd Gwent beth o’i heiddo ei hun. Daliai llawer o’i phobl eu tir ar yr hen delerau a roddodd Gruffudd ap Llywelyn iddynt, ac arhosodd y meiri Cymreig yn eu swyddi. Mae Llyfr Domesday yn enwi tri ohonynt dan gastell Cas-gwent: Elinui ab Idnerth, Ithel ap Teudus a Guassuith.[[cite:cs-lloyd-375]] Mae gan ddyfodiad y Normaniaid ei dudalen ei hun.",
        "-> event-normans-at-chepstow.html | Y Normaniaid yng Nghas-gwent, 1067",
        "## Y Tŵr Mawr",
        "Yr adeilad hynaf yn y castell yw’r Tŵr Mawr. Neuadd hir o garreg ydyw, 36 metr wrth 14, yn sefyll yng nghanol y castell ar ei grib gul. Cymerodd ei adeiladwyr gerrig a theils o adfeilion Caer-went Rufeinig a’u gosod yn ei furiau. Neuadd dderbyn oedd hi yn ôl pob tebyg, lle eisteddai’r arglwydd yn ei urddas i dderbyn ei bobl a gwneud cyfiawnder.[[cite:cs-cadw-sam,g09-ggat-wye003]]",
        "Mae dadlau o hyd pwy a’i cododd. Mae Llyfr Domesday, yn 1086, yn cofnodi castell a godwyd yma gan William fitz Osbern, a chredid erioed fod y Tŵr Mawr yn rhan ohono.[[cite:cs-cadw-lb]] Mae cofnod Cadw’n nodi y gallai berthyn yn hytrach i’r blynyddoedd wedi 1075, pan ddaeth y castell i’r Goron, ac mae’r Comisiwn Brenhinol yn awgrymu efallai mai’r Brenin Wiliam ei hun a’i gorchmynnodd ar ei daith drwy Dde Cymru yn 1081.[[cite:cs-cadw-lb,lp-chepstow-coflein]]",
        "## Enw Cymraeg ar y clogwyni",
        "Cymraeg oedd enw cyntaf y castell. Yn Llyfr Domesday ‘Estrighoiel’ yw ef, yr enw a ddaeth yn Striguil, ac ysgrifennodd G. T. Clark, ysgolhaig mawr cestyll oes Victoria, mai Cymraeg yw’r enw.[[cite:cs-clark]] Strigul oedd enw Gerallt Gymro arno: llifa Gwy, meddai, ‘ymlaen at gastell Strigul, islaw iddo y mae’n arllwys i’r môr’.[[cite:g77-gerald-desc-rivers]] Galwai’r Cymry’r lle’n Gas-gwent hefyd, y castell yng Ngwent, o’r gair ‘cas’, sef castell.[[cite:cs-lloyd-clare]]",
        "Am ganrifoedd Striguil oedd enw’r castell a’i holl arglwyddiaeth, a gelwid yr arglwyddi mawr a’i daliai yn ieirll Striguil. Dim ond yn ddiweddarach y daeth enw Saesneg y dref farchnad islaw, Chepstow, i’r blaen.[[cite:g77-coxe-striguil,cs-clark]]",
        "## Tylwyth Clare",
        "Lladdwyd fitz Osbern mewn brwydr yn Fflandrys ym mis Chwefror 1071. Cododd ei fab Roger yn erbyn y brenin yn 1075 a cholli’r cyfan.[[cite:cs-lloyd-375]] Mae William Coxe yn adrodd sut y llosgodd Roger, yn y carchar, y gwisgoedd brenhinol a anfonodd y brenin iddo adeg y Pasg, a thyngodd y brenin na ddeuai byth o’r carchar tra byddai ef byw.[[cite:cs-coxe-38]] Arhosodd Cas-gwent gyda’r Goron hyd 1115.[[cite:fin2-ggat-lowerwye]]",
        "Yna rhoddodd Harri I dir isel Gwent i Walter fitz Richard o dylwyth mawr Clare. Ysgrifennodd J. E. Lloyd i deulu Clare ddal yn eu dwylo am amser hir ‘allwedd De Cymru, gorthwr Cas-gwent ar ei graig’.[[cite:cs-lloyd-clare]] Sefydlodd Walter Abaty Tyndyrn i fyny’r dyffryn yn 1131, y tŷ Sistersaidd cyntaf yng Nghymru, a bu farw’n ddi-blant yn 1138.[[cite:g04-cist-tintern,cs-lloyd-clare]]",
        "Aeth yr arglwyddiaeth i’w nai Gilbert, ac yna i fab Gilbert, Richard, a elwid Strongbow. Gelwid y ddau’n ieirll Striguil.[[cite:cs-coxe-38,cs-lloyd-clare]] Yn 1170 glaniodd Richard yn Waterford ac ennill teyrnas Leinster yn Iwerddon.[[cite:cs-coxe-38]] Darluniodd Gerallt Gymro ef yn ŵr tal â llygaid llwyd a llais tyner, yn hael, cwrtais a bonheddig, yn filwr na ddigalonnai mewn adfyd ac na chwyddai mewn llwyddiant.[[cite:cs-coxe-38]]",
        "## Arglwyddi Cymreig Gwent",
        "Nid anghofiodd Cymry Gwent erioed mai eu gwlad hwy oedd hi. Yn y bryniau i’r gogledd a’r gorllewin o Gas-gwent daliai arglwyddi Cymreig o linach Caradog ap Gruffudd Gaerllion o hyd, ac ymladd dros eu gwlad.[[cite:k3-caradog-dwb]] Yn 1171 cymerodd Harri II Gaerllion oddi ar Iorwerth ab Owain, a’r flwyddyn wedyn lladdwyd Owain, mab ifanc Iorwerth, gan wŷr Iarll Caerloyw.[[cite:cs-lloyd-1173]]",
        "Taro’n ôl a wnaeth Iorwerth a’i fab Hywel. Yn 1173, pan dorrodd y gwrthryfel mawr yn erbyn Harri, adenillodd Iorwerth orthwr Caerllion ar 21 Gorffennaf. Ar 16 Awst arweiniodd Hywel gyrch mawr drwy dir isel Gwent a’i dug hyd at union furiau Cas-gwent.[[cite:cs-lloyd-1173]] Drwy gymorth yr Arglwydd Rhys rhoddwyd Caerllion yn ôl i Iorwerth yn 1175.[[cite:cs-lloyd-1173]]",
        "Dyma’r gwŷr a edmygai Gerallt Gymro fwyaf fel ymladdwyr. Roedd pobl Gwent, meddai, ‘yn fwy cyfarwydd â rhyfel, yn enwocach am eu gwroldeb ac yn fwy medrus â’r bwa na phobl unrhyw ran arall o Gymru’. Yn y Fenni aeth eu saethau drwy ddrws derw pedwar bys o drwch, a chadwyd y saethau yn y porth er cof am hynny.[[cite:cs-gerald-gwent]] Roedd saethwyr bwa hir Gwent yn enwog ymhell y tu hwnt i Gymru.",
        "-> battle-gelli-carnant.html | Gelli Carnant, 1096: gwŷr Gwent yn codi",
        "## William Marshal",
        "Yn 1189 priododd Isabel, merch Strongbow, â William Marshal, a daeth yntau’n arglwydd Striguil.[[cite:cs-coxe-38,g11-coflein-chepstow]] Marshal oedd marchog enwocaf ei oes. Galwodd Coxe ef ‘y rhyfelwr mwyaf mewn oes o ryfela’, a gynhaliodd goron simsan y Brenin John a gosod y bachgen Harri III ar ei orsedd. Dywedai ei feddargraff i Iwerddon ei adnabod fel Sadwrn, Lloegr fel yr haul, Normandi fel Mercher a Ffrainc fel Mawrth.[[cite:cs-coxe-38]]",
        "O ddechrau’r 1190au hyd ei farw yn 1219 ailgododd Marshal Gas-gwent. Rhoddodd borthdy newydd iddo yn ei ben dwyreiniol, dau dŵr crwn wedi’u codi’n agos at ei gilydd a saethdyllau ynddynt. Credir mai hwn yw’r porthdy dau-dŵr hynaf ym Mhrydain, a charchar y castell oedd ei dŵr chwith.[[cite:cs-cadw-sam,g11-coflein-chepstow]] Amgaeodd y beili canol â thyrau siâp D, rhai o’r enghreifftiau cynharaf o’u math, ac yn y beili uchaf cododd Dŵr Marshal, a’i ystafell ar y llawr cyntaf yn olau drwy bum ffenestr gain.[[cite:cs-cadw-lb,cs-cadw-sam]] Dywed Cadw fod hyn yn dangos bod Marshal a’i brif grefftwyr ar flaen y gad yng nghynllun cestyll, gan adeiladu ar yr hyn a welsent yn Ffrainc a’r Tir Sanctaidd.[[cite:cs-cadw-sam]]",
        "## Y drysau castell hynaf yn Ewrop",
        "Gadawodd Marshal rywbeth prinnach na charreg hefyd. Mae dyddio cylchoedd coed wedi dangos i ddrysau pren mawr y prif borthdy gael eu gwneud ddim hwyrach na’r 1190au.[[cite:cs-cadw-lb]] Mae drysau eraill wedi goroesi ym mhyrth y beili uchaf a’r beili canol. Fe’u gwnaed o ddwy haen o estyll llwyfen a derw, wedi’u clensio ynghyd â phatrwm rheolaidd o hoelion haearn. A hwythau dros 800 oed, credir mai dyma’r drysau castell hynaf sydd wedi goroesi yn Ewrop.[[cite:cs-cadw-sam]]",
        "## Meibion Marshal",
        "Daliodd pum mab Marshal y castell y naill ar ôl y llall, ac yn eu hamser codwyd y barbican uchaf ac ychwanegwyd llawr newydd at y Tŵr Mawr.[[cite:cs-cadw-lb]] Yn 1233 cododd yr ail fab, Richard Marshal, yn erbyn Harri III, ac ochrodd Llywelyn ab Iorwerth, Tywysog Cymru, ag ef. Yn y rhyfel hwnnw, meddai Lloyd, ymladdodd y Cymry gyda phlaid y Marshal, a daliodd yr iarll ei gestyll ei hun ym Mrynbuga, Caerllion a Chas-gwent.[[cite:cs-lloyd-1233]] Ni adawodd yr un o’r brodyr blentyn, a bu farw’r ieuengaf, Anselm, yng Nghas-gwent ym mis Rhagfyr 1245.[[cite:cs-lloyd-1233]]",
        "## Palas Roger Bigod",
        "Rhannwyd tiroedd Marshal rhwng y pum merch. Aeth Cas-gwent gyda’r hynaf, Maud, i deulu Bigod, ieirll Norfolk, a gwnaeth ei hŵyr Roger Bigod ef yn balas.[[cite:cs-coxe-38,cs-lloyd-1233]] Yn yr 1270au cododd gyfres fawr o ystafelloedd yn y beili isaf, gyda neuadd, ceginau ac, uwchben yr ystafelloedd gwasanaeth, ystafell yr iarll ei hun, a elwid y ‘gloriette’, ystafell deilwng o un o arglwyddi cyfoethocaf teyrnasiad Edward I.[[cite:cs-cadw-sam,cs-cadw-lb]]",
        "Cododd Bigod hefyd y tŵr anferth wrth y porth a elwir heddiw’n Dŵr Marten. Y ‘Tŵr Newydd’ yw ei enw yn ei gyfrifon. Fe’i dechreuwyd tua 1288 ac roedd ar waith erbyn 1293, gyda seler, tri llawr, ystafell yn y to a chapel preifat wedi’i adeiladu allan dros y mur. Saif ffigurau carreg treuliedig ar ei furfylchau o hyd.[[cite:cs-cadw-sam,cs-cadw-lb]] Rhwng 1272 a 1278 amgaeodd y dref hefyd â Mur y Porth, hyd at bedwar metr o uchder, ac mae darnau hir ohono’n sefyll o hyd.[[cite:g11-cadw-portwall,g09-cadw-portwall-lb]] Yr un Roger oedd noddwr eglwys fawr newydd Tyndyrn.[[cite:g04-cadwvisit-tintern,g04-cist-tintern]]",
        "## Arglwyddi diweddarach",
        "Wedi teulu Bigod aeth Cas-gwent i Thomas de Brotherton, mab i Edward I, ac yna i’r Mowbrayaid, dugiaid Norfolk.[[cite:cs-coxe-38]] Pan gododd Owain Glyndŵr dros Gymru, rhoddwyd gwarchodlu yn y castell yn ei erbyn.[[cite:lp-chepstow-coflein]] Yn ddiweddarach fe’i prynwyd gan William Herbert, iarll Penfro, o deulu Cymreig Rhaglan.[[cite:cs-coxe-38]]",
        "Yn Rhyfeloedd y Rhosynnau daeth Siasbar Tudur, ewythr y Harri VII a fyddai, i Gas-gwent yn 1471, a lladdwyd Syr Roger Vaughan o Dretŵr yno.[[cite:gl-jasper-dwb,g72-evans-vaughan]] Yna aeth y castell drwy briodas i Charles Somerset, iarll Caerwrangon yn ddiweddarach. Gadawodd yntau ei ôl, a chodwyd llety pren ar hyd y beili canol yn ei ganrif ef.[[cite:cs-cadw-visit,cs-cadw-lb]]",
        "## Y Rhyfel Cartref",
        "Yn y Rhyfel Cartref perthynai Cas-gwent i deulu Somerset Rhaglan, cefnogwyr pennaf y brenin yng Nghymru, ac fe’i daliwyd dros y brenin. Ym mis Hydref 1645 cipiodd y Cyrnol Morgan o Gaerloyw y dref a phledu’r castell nes iddo ildio.[[cite:cs-phil-1645]] Yn 1648 enillodd Syr Nicholas Kemeys o Gefn Mabli ef yn ôl dros y brenin drwy ystryw. Cipiodd Oliver Cromwell y dref ar 11 Mai a gadael y Cyrnol Ewer i warchae ar y castell. Ar 25 Mai torrodd y gynnau’r mur, a syrthiodd Syr Nicholas yn ymladd yn hytrach nag ildio.[[cite:cs-phil-1648,cs-phil-ewer]] Mae gan y gwarchae hwnnw ei dudalen ei hun.",
        "-> event-the-siege-of-chepstow.html | Gwarchae Cas-gwent, 1648",
        "Wedyn cryfhawyd y castell eto i wrthsefyll magnelau, yn enwedig ar yr ochr ddeheuol.[[cite:cs-cadw-lb]] Rhoddwyd y castell, ei barc a fforest Coed Gwent gan y Senedd i Cromwell, ond adeg yr Adferiad aethant yn ôl i ardalydd Caerwrangon.[[cite:cs-coxe-38]]",
        "## Tŵr Henry Marten",
        "Mae tŵr mawr Bigod wrth y porth yn cymryd ei enw oddi wrth garcharor. Roedd Henry Marten, aelod seneddol dros Berkshire, wedi llofnodi gwarant marwolaeth Siarl I. Adeg yr Adferiad ildiodd ar air y brenin ac fe’i harbedwyd, ar amod ei fod yn garcharor am oes. Fe’i cadwyd yng Nghas-gwent o 1668 nes iddo farw yn 1680.[[cite:cs-coxe-39,g72-coxe-chepstow,g11-coflein-chepstow]]",
        "Nid daeargell oedd ei garchar. Cafodd Coxe gyfres gyfforddus o ystafelloedd: ystafell 36 troedfedd wrth 23 gyda dau le tân a thair ffenestr, lle bu’n byw gyda’i wraig, a llety i’w weision uwchben. Cadwodd ei eiddo, derbyniodd ymwelwyr, a gallai, gyda gwarchodwr, ymweld â’i gymdogion, yn enwedig teulu Lewis yn St Pierre. Cofiai dwy o’i forynion ef yn feistr caredig. Bu farw o strôc wrth ginio, yn 78 oed, ac fe’i claddwyd yn eglwys y plwyf yng Nghas-gwent. Mae ei feddargraff ei hun yn ei alw’n ŵr a garai ryddid ei wlad yn fwy na’i ryddid ei hun.[[cite:cs-coxe-39,g72-coxe-chepstow]]",
        "## Taith afon Gwy",
        "Yn y ddeunawfed ganrif daeth ymwelwyr newydd at yr adfail. Yn 1770 aeth y bardd Thomas Gray i lawr Gwy ‘mewn cwch am bron 40 milltir o Rosan i Gas-gwent’, ac ysgrifennu bod ‘ei glannau’n olyniaeth o brydferthwch dienw’. Aeth William Gilpin ar yr un fordaith y flwyddyn honno, ac anfonodd ei lyfr yn 1782 lawer mwy ar ei ôl.[[cite:cs-gilpin]] Gyda thwf twristiaeth daeth teithwyr yma i chwilio am Gymru ddarluniadwy, yn eu plith yr Almaenwr Carl Gottlob Kuttner yn 1784.[[cite:g11-coflein-chepstow]]",
        "Peintiodd J. M. W. Turner y castell uwchben Gwy yn 1794, ac yntau’n bedair ar bymtheg oed, ac mae Amgueddfa Cas-gwent wedi prynu ei ddyfrlliw mewn ocsiwn ers hynny.[[cite:g11-nation-turner]] Pan ddaeth Coxe, roedd pobl yn dal i fyw yn y castell. Roedd gan Mrs Williams, 85 oed, ystafelloedd yn y cwrt cyntaf, a daliai’r teulu hwy ar brydles a ddaeth i ben dim ond pan fu hi farw yn 1799.[[cite:cs-coxe-38]]",
        "## Ymweld heddiw",
        "Cadw sy’n gofalu am y castell heddiw. Mae ymwelwyr yn cerdded o borthdy Marshal drwy’r beili isaf, heibio i neuadd a cheginau Bigod, i fyny drwy’r beili canol a’r beili uchaf at y Tŵr Mawr a’r barbican gorllewinol, holl hanes y castell wedi’i osod yn ei drefn ar hyd y grib.[[cite:cs-cadw-sam,cs-cadw-visit]] Gallwch ddringo at rodfeydd y muriau ac i ben Tŵr Marten, a chedwir yr hen ddrysau dan do.[[cite:g11-cadw-chepstow,cs-cadw-sam]] Yn 2013 bu’r castell yn set ffilm ar gyfer hanner canmlwyddiant Doctor Who.[[cite:fin3-argus-chepstow]]",
        "Mae gan y dref islaw ddarnau hir o Fur y Porth Bigod a phorth y dref o hyd.[[cite:g11-cadw-portwall]] Mae Llwybr Dyffryn Gwy yn dilyn yr afon am 136 milltir o ucheldir canolbarth Cymru i Hafren yma, ac mae Llwybr Clawdd Offa yn cychwyn am Brestatyn o Glogwyni Sedbury dros yr afon.[[cite:g11-wvw,g11-nt-offa]] Mae Abaty Tyndyrn ychydig filltiroedd i fyny’r dyffryn.",
        "-> town-chepstow.html | Tref Cas-gwent",
        "-> place-tintern.html | Abaty Tyndyrn",
        "## Rhagor am Gas-gwent",
        "-> event-normans-at-chepstow.html | Y Normaniaid yng Nghas-gwent, 1067: fitz Osbern a theyrnas Gwent",
        "-> event-the-siege-of-chepstow.html | Gwarchae Cas-gwent, 1648",
        "-> battle-st-fagans.html | Sain Ffagan, 1648",
        "-> story-william-marshal-and-his-five-sons.html | William Marshal a’i bum mab",
        "-> person-jasper-tudor.html | Siasbar Tudur",
    ],
)
