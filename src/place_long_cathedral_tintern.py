"""Abaty Tyndyrn, Tintern Abbey: the ten-minute page, one of the abbeys (Ifan, 27 and 28 November 2026: "add all the
cathedrals, abbeys, and churches in Wales"). Same format as src/place_long.py; the place id is "tintern". This text takes
the place of the older LONG["tintern"] (place_long_medieval.py), GROW["tintern"] (place_grow_medieval.py) and
ADD["place:tintern"] (five_b27c.py), which are folded in here; their CITES stay where they were.

New sources, prefix tin- (read 14 Dec 2026): William Coxe, An Historical Tour in Monmouthshire (1801) on archive.org,
pp. 188, 350–355 and 373–374; Samuel Lewis's Topographical Dictionary of England (1848), Chapel-Hill, and of Ireland
(1837), Tintern, Wexford; the Glamorgan-Gwent Archaeological Trust's landscape report HLCA 013; Cadw's visitor page; the
Dictionary of Welsh Biography on William Herbert. House rules (EDITORIAL.md): Tewdrig told proudly as the Lives give it;
William Herbert told proudly as Guto'r Glyn's patron; never "Celts"."""
from person_long_common import src

LONG, CITES = {}, {}

_COXE_BY = ("William Coxe, An Historical Tour in Monmouthshire (London, 1801), Internet Archive",
            "William Coxe, An Historical Tour in Monmouthshire (Llundain, 1801), Internet Archive")
_COXE_URL = "https://archive.org/details/historicaltourin00coxe"

CITES["tin-coxe-church"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 36, pp. 350–355: the Wye and Tintern Abbey",
    _COXE_BY[0], _COXE_BY[1],
    "Coming down the Wye from Ross, Coxe passed fishermen in coracles, ribbed with laths and covered with pitched canvas, "
    "light enough to be carried home on the shoulder; landing half a mile above Tintern he passed ruins over the water "
    "thought to be part of the abbot's villa and other monks' buildings, some made into cottages among the iron foundries; "
    "the abbey stood half hidden by mean buildings, and he forced his way through a crowd of beggars to the west front; "
    "all the pillars stood except those between the nave and the north aisle; the frame of the west window was perfect; "
    "the east window filled the breadth of the choir and was parted by a slender shaft not less than fifty feet high; "
    "William of Worcester described it as of eight lights, with the arms of Roger Bigod; the window was 60 feet high and "
    "27 broad, and the east, west, north and south windows and the four crossing arches rose 67 feet to the point; among "
    "the figures on the turf was the effigy of a man in mail, wrongly thought to be Richard Strongbow, who (Leland says) was buried at Gloucester; the abbey was "
    "dedicated to St Mary, and Gilbert Strongbow and his successors as lords of Chepstow increased its endowments; at the "
    "Dissolution its estates were valued at £132 1s 4d a year by Dugdale and £256 11s 6d by Speed.",
    "Wrth ddod i lawr afon Gwy o Ross, aeth Coxe heibio i bysgotwyr mewn cwryglau, wedi’u hasennu â llafnau a’u gorchuddio "
    "â chynfas pyg, mor ysgafn nes eu cario adref ar yr ysgwydd; gan lanio hanner milltir uwchlaw Tyndyrn aeth heibio i "
    "adfeilion uwch y dŵr y tybid eu bod yn rhan o dŷ’r abad ac adeiladau eraill y mynaich, rhai wedi’u troi’n fythynnod "
    "ymysg y ffowndrïau haearn; roedd yr abaty’n hanner cudd y tu ôl i adeiladau gwael, a gwthiodd drwy dyrfa o "
    "gardotwyr at y talcen gorllewinol; safai’r holl bileri ond y rhai rhwng corff yr eglwys a’r eil ogleddol; roedd "
    "ffrâm y ffenestr orllewinol yn berffaith; llenwai’r ffenestr ddwyreiniol led y côr, wedi’i rhannu gan siafft fain "
    "dim llai na hanner can troedfedd o uchder; disgrifiodd William Worcester hi’n wyth golau, gydag arfau Roger Bigod; "
    "roedd y ffenestr yn 60 troedfedd o uchder a 27 o led, a chodai’r ffenestri dwyreiniol, gorllewinol, gogleddol a "
    "deheuol a phedwar bwa’r groesfa 67 troedfedd i’w brig; ymhlith y delwau ar y dywarchen roedd delw gŵr mewn llurig, "
    "y tybid ar gam mai Richard Strongbow ydoedd, a gladdwyd (medd Leland) yng Nghaerloyw; cysegrwyd yr abaty i’r Santes Fair, ac ychwanegodd Gilbert Strongbow a’i "
    "olynwyr fel arglwyddi Cas-gwent at ei waddol; adeg y Diddymu prisiwyd ei ystadau’n £132 1s 4c y flwyddyn gan Dugdale "
    "a £256 11s 6c gan Speed.",
    url=_COXE_URL)

CITES["tin-coxe-maud"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 33, pp. 373–374: the lords of Chepstow",
    _COXE_BY[0], _COXE_BY[1],
    "Maud, eldest daughter of William Marshal, brought Chepstow to Hugh Bigod, earl of Norfolk; she later married John de "
    "Warenne, earl of Surrey, and on her death in 1248 she was buried in the abbey of Tintern, her four sons Roger, Hugh, "
    "Ralph and John carrying her body into the choir.",
    "Daeth Maud, merch hynaf William Marshal, â Chas-gwent i Hugh Bigod, iarll Norfolk; priododd wedyn â John de Warenne, "
    "iarll Surrey, ac ar ei marw yn 1248 claddwyd hi yn abaty Tyndyrn, a’i phedwar mab Roger, Hugh, Ralph a John yn cludo "
    "ei chorff i’r côr.",
    url=_COXE_URL)

CITES["tin-coxe-herbert"] = src(
    "Coxe, 1801", "Coxe, 1801", "An Historical Tour in Monmouthshire, chapter 19, pp. 186–188: Abergavenny church and the Herberts",
    _COXE_BY[0], _COXE_BY[1],
    "After the defeat of 1469 Sir Richard Herbert and his brother William, earl of Pembroke, were put to death; in his "
    "will, dated the day of his death, the earl asked to be buried in the priory of Abergavenny, between his father's tomb "
    "and the chancel, yet notwithstanding this he appears to have been buried in Tintern abbey.",
    "Wedi’r gorchfygiad yn 1469 dienyddiwyd Syr Richard Herbert a’i frawd William, iarll Penfro; yn ei ewyllys, a "
    "ddyddiwyd ddydd ei farw, gofynnodd yr iarll am gael ei gladdu ym mhriordy’r Fenni, rhwng bedd ei dad a’r gangell, "
    "ac eto, er hynny, ymddengys iddo gael ei gladdu yn abaty Tyndyrn.",
    url=_COXE_URL)

CITES["tin-dwb-herbert"] = src(
    "Dictionary of Welsh Biography", "Y Bywgraffiadur Cymreig", "HERBERT, WILLIAM (died 1469), earl of Pembroke",
    "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
    "In July 1468 Herbert was commissioned to take Harlech, still held by the Lancastrians, and the castle surrendered in "
    "August; he was made earl of Pembroke on 8 September 1468; in a striking poem Guto'r Glyn appealed to him to become a "
    "national leader and rid Wales of English officials; he was defeated at Edgecote in July 1469, taken prisoner and "
    "executed, a defeat that the Welsh poets of the day regarded as a national calamity.",
    "Ym mis Gorffennaf 1468 comisiynwyd Herbert i gipio Harlech, a ddelid o hyd gan y Lancastriaid, ac ildiodd y castell ym "
    "mis Awst; fe’i gwnaed yn iarll Penfro ar 8 Medi 1468; mewn cerdd drawiadol galwodd Guto’r Glyn arno i fod yn "
    "arweinydd cenedlaethol a chlirio swyddogion Seisnig o Gymru; fe’i gorchfygwyd yn Edgecote ym mis Gorffennaf 1469, "
    "ei ddal a’i ddienyddio, a chyfrifai beirdd Cymru’r dydd y gorchfygiad yn drychineb cenedlaethol.",
    url="https://biography.wales/article/s-HERB-WIL-1469")

CITES["tin-lewis-chapelhill"] = src(
    "Lewis, 1848", "Lewis, 1848", "A Topographical Dictionary of England (1848): Chapel-Hill and Tintern, Little",
    "Samuel Lewis, A Topographical Dictionary of England, British History Online",
    "Samuel Lewis, A Topographical Dictionary of England, British History Online",
    "Chapel-Hill parish, five miles north of Chepstow, held 521 people, several of them making iron wire; it held the "
    "remains of Tintern Abbey, founded for Cistercian monks by Walter de Clare and dedicated to St Mary; at the Dissolution "
    "its revenue was put at £256 11s 6d and the site was granted to the earl of Worcester, from whom it came to the duke "
    "of Beaufort; the walls of the church stood almost entire, richly mantled with ivy, though the outside was spoiled by "
    "cottages built with the abbey's stone; the clustered columns of the south aisle and the arches of the transepts "
    "stood, the east window filled nearly the whole end of the choir, and the style, Early English in its richest state "
    "merging into the Decorated, was unsurpassed in the kingdom.",
    "Roedd 521 o bobl ym mhlwyf Chapel-Hill, bum milltir i’r gogledd o Gas-gwent, nifer ohonynt yn gwneud gwifren haearn; "
    "ynddo roedd gweddillion Abaty Tyndyrn, a sefydlwyd i fynaich Sistersaidd gan Walter de Clare a’i gysegru i’r Santes "
    "Fair; adeg y Diddymu prisiwyd ei incwm yn £256 11s 6c a rhoddwyd y safle i iarll Caerwrangon, ac oddi wrtho daeth i "
    "ddug Beaufort; safai muriau’r eglwys bron yn gyfan, dan fantell drwchus o eiddew, er bod bythynnod a godwyd o gerrig "
    "yr abaty’n difetha’r olwg o’r tu allan; safai colofnau clwstwr yr eil ddeheuol a bwâu’r transeptau, llenwai’r "
    "ffenestr ddwyreiniol bron holl ben y côr, ac roedd yr arddull, y Seisnig Cynnar ar ei chyfoethocaf yn troi’n "
    "Addurnedig, heb ei hail yn y deyrnas.",
    url="https://www.british-history.ac.uk/topographical-dict/england/pp545-549")

CITES["tin-lewis-ireland"] = src(
    "Lewis, 1837", "Lewis, 1837", "A Topographical Dictionary of Ireland (1837): Tintern, county Wexford",
    "Samuel Lewis, A Topographical Dictionary of Ireland, Library Ireland",
    "Samuel Lewis, A Topographical Dictionary of Ireland, Library Ireland",
    "The place takes its name from a monastery founded by William Marshal, earl of Pembroke, after he escaped shipwreck off "
    "this coast in 1200, in fulfilment of a vow made in his peril; he dedicated it to the Blessed Virgin and placed in it "
    "monks from the Cistercian abbey of Tintern in Monmouthshire, so that it was called Tintern Minor.",
    "Daw enw’r lle o fynachlog a sefydlodd William Marshal, iarll Penfro, wedi iddo ddianc o longddrylliad ger yr arfordir "
    "hwn yn 1200, i gyflawni adduned a wnaeth yn ei berygl; cysegrodd hi i’r Forwyn Fair a gosod ynddi fynaich o abaty "
    "Sistersaidd Tyndyrn yn Sir Fynwy, fel y’i gelwid yn Tintern Minor.",
    url="https://www.libraryireland.com/topog/T/Tintern-Shelburne-Wexford.php")

CITES["tin-ggat013"] = src(
    "Glamorgan-Gwent Archaeological Trust", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent",
    "Lower Wye Valley historic landscape characterisation: HLCA 013 Tintern",
    "Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw",
    "Staffed from L'Aumône near Chartres, a daughter house of Cîteaux; after 1536 the abbey passed to Henry Somerset, earl "
    "of Worcester, lord of Chepstow and Raglan, and the lead of its roofs was soon stripped, the profit reserved for the "
    "Crown; the earliest known picture of the abbey is by the Buck brothers in 1732; the fourth duke of Beaufort repaired "
    "it about 1750; the eleventh edition of Charles Heath's Descriptive Account of Tintern Abbey (first 1793) came out in "
    "1828; the Crown bought the abbey in 1901 for £15,000, and restoration under F. W. Waller and Sir Harold Brakspear went "
    "on until 1928; the church is of Devonian sandstone; the precinct wall survives up to 2.5–3 metres high, and part of "
    "the gatehouse, with windows thought to come from the chapel at the gate, stands in St Anne's House; the watergate "
    "survives beside the Anchor, once the house of the abbey's miller and ferryman, and the ferry ran from the fourteenth "
    "century until about 1920; excavation in the 1980s found large-scale fifteenth-century working of lead and copper "
    "inside the abbey; a cobbled medieval road, the Stony Way, linked Tintern to the grange of Ruddings and the manor of "
    "Porthcasseg; the water meadows were probably worked by the lay brothers; St Mary's church on Chapel Hill, made "
    "redundant in 1972, was burnt in 1977.",
    "Daeth y mynaich o L’Aumône ger Chartres, un o ferch-dai Cîteaux; wedi 1536 aeth yr abaty i Henry Somerset, iarll "
    "Caerwrangon, arglwydd Cas-gwent a Rhaglan, a chyn hir tynnwyd plwm ei doeau, a’r elw’n mynd i’r Goron; y llun "
    "cynharaf y gwyddys amdano o’r abaty yw un y brodyr Buck yn 1732; atgyweiriodd pedwerydd dug Beaufort ef tua 1750; "
    "daeth unfed argraffiad ar ddeg Descriptive Account of Tintern Abbey Charles Heath (cyntaf 1793) allan yn 1828; "
    "prynodd y Goron yr abaty yn 1901 am £15,000, a pharhaodd yr adfer dan F. W. Waller a Syr Harold Brakspear hyd 1928; "
    "tywodfaen Defonaidd yw’r eglwys; erys mur y clos hyd at 2.5–3 metr o uchder, ac mae rhan o’r porthdy, gyda ffenestri "
    "y tybir iddynt ddod o’r capel wrth y porth, yn sefyll yn St Anne’s House; erys porth y dŵr wrth ymyl yr Anchor, tŷ "
    "melinydd a fferïwr yr abaty gynt, a bu’r fferi’n rhedeg o’r bedwaredd ganrif ar ddeg hyd tua 1920; cafodd cloddio yn "
    "y 1980au olion gweithio plwm a chopr ar raddfa fawr yn y bymthegfed ganrif y tu mewn i’r abaty; cysylltai ffordd "
    "goblog ganoloesol, y Stony Way, Dyndyrn â maenor Ruddings a maenor Porthcasseg; y brodyr lleyg a weithiai’r dolydd, "
    "mae’n debyg; llosgwyd eglwys y Santes Fair ar Chapel Hill, a gaewyd yn 1972, yn 1977.",
    url="https://www.ggat.org.uk/cadw/historic_landscape/wye_valley/english/wyevalley_013.htm")

CITES["tin-cadw-visit"] = src(
    "Cadw", "Cadw", "Tintern Abbey (visitor page)", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
    "Founded in 1131 by Cistercian monks content at first with timber buildings; Abbot Henry, a reformed robber, was better "
    "known for crying at the altar than for building; thanks to the patronage of wealthy Marcher lords the white-robed "
    "monks began to think bigger, and in 1269 began the new church, one of the masterpieces of British Gothic, with its "
    "seven-lancet west window and the soaring arches of the nave; the site shows the cloister, the abbot's lodgings, the "
    "warming house, the monks' day room and the infirmary; from 8 April 2024 scaffolding was put up around the church to "
    "repair the weathered sandstone of its upper walls.",
    "Sefydlwyd yn 1131 gan fynaich Sistersaidd a fodlonai ar adeiladau pren ar y dechrau; roedd yr Abad Harri, lleidr a "
    "drodd o’i ffordd, yn fwy adnabyddus am wylo wrth yr allor nag am adeiladu; diolch i nawdd arglwyddi cyfoethog y "
    "Mers dechreuodd y mynaich mewn gwisg wen feddwl yn fwy, ac yn 1269 dechreuasant yr eglwys newydd, un o gampweithiau "
    "Gothig Prydain, â’i ffenestr orllewinol saith lansed a bwâu uchel corff yr eglwys; mae’r safle’n dangos y clwysty, "
    "llety’r abad, y tŷ cynhesu, ystafell ddydd y mynaich a’r clafdy; o 8 Ebrill 2024 codwyd sgaffaldiau o amgylch yr "
    "eglwys i drwsio tywodfaen hindreuliedig ei muriau uchaf.",
    url="https://cadw.gov.wales/visit/places-to-visit/tintern-abbey")

LONG["tintern"] = dict(
    en=[
        "Abaty Tyndyrn, Tintern Abbey, stands on the Welsh bank of the Wye, in a deep green bend of the river a few miles above "
        "Chepstow. Founded on 9 May 1131, it was the first Cistercian abbey in Wales, and for four hundred years its white monks "
        "prayed, farmed and built here. Its roofless Gothic church, one of the masterpieces of British Gothic, has drawn poets "
        "and painters, the Cymry (the Welsh) and the English alike, ever since.[[cite:g07-cadw-tintern,lp-tintern-coflein,g04-dwb-alun,tin-cadw-visit]]",
        "|| Founded | 9 May 1131, by Walter de Clare[[cite:g07-cadw-tintern]]",
        "|| Dedicated | To St Mary[[cite:tin-coxe-church,tin-lewis-chapelhill]]",
        "|| Great church | Built 1269 to 1301[[cite:g04-cist-tintern,g07-coflein-tintern]]",
        "|| Closed | 8 September 1536, with thirteen monks[[cite:g07-cadw-tintern,g1c-coxe-tintern]]",
        "|| In care of | Cadw, since 1984[[cite:g07-cadw-tintern]]",
        "## King Tewdrig at the Ford",
        "Long before the monks came, this bend of the Wye had its own hero. The Lives of the British Saints tell that Tewdrig, "
        "King of Morgannwg, the son of Teithfall, gave up his rule to his son Meurig in his old age and lived as a hermit in a "
        "cell in the rock at Tintern. When the Saxons broke into Gwent he took up arms again, and an angel told him that the "
        "enemy would flee and would not dare to come into the land for thirty years, in the reign of his son. He stood fully "
        "armed at the head of the army at the ford over the Wye, and the Saxons fled.[[cite:g38-bg-tewdrig]]",
        "A lance thrown across the water wounded the old king. He was carried towards the Severn, and he died where a clear "
        "spring began to flow, near the meeting of the Wye and the Severn. Meurig raised a chapel there, and the place was "
        "called Merthyr Tewdrig, Tewdrig’s martyr-shrine; it is Mathern today. Bishop Godwin later found his bones in a stone "
        "coffin, the skull still showing the wound, and set up a tablet which says plainly: ‘The battle was fought at Tintern, "
        "where he obtained a great victory.’[[cite:g38-bg-tewdrig,g1c-coxe-mathern]]",
        "## The White Monks Come",
        "Walter de Clare, lord of Chepstow, brought monks here from L’Aumône in France, a daughter house of Cîteaux itself. "
        "Tintern became the first Cistercian house in Wales and the second in Britain, after Waverley. The abbey was "
        "dedicated to St Mary, like every Cistercian church. When Walter died without children, the patronage passed to "
        "Gilbert Strongbow, lord of Chepstow and earl of Pembroke, and he and the later lords of Chepstow added to the "
        "abbey’s lands.[[cite:lp-tintern-coflein,g04-cist-tintern,tin-ggat013,g1c-coxe-tintern,tin-coxe-church]]",
        "The first monks were content with timber buildings. Cadw records that one early abbot, Henry, a reformed robber, was "
        "better known for weeping at the altar than for building. By the middle of the twelfth century the community had a "
        "modest stone church and cloister. Their lands were divided into granges, farms worked by lay brothers, men who took "
        "vows but laboured in the fields while the choir monks kept the hours of prayer.[[cite:lp-tintern-coflein,g07-coflein-tintern,tin-cadw-visit,g19-coflein-tintern]]",
        "## Daughters of Tintern",
        "Tintern soon sent out monks of its own. By 1139 a colony had gone to Kingswood in Gloucestershire, and in 1201–3 its "
        "second and last colony went across the sea to Ireland.[[cite:g04-cist-tintern]] Samuel Lewis tells how that Irish "
        "house began. William Marshal, earl of Pembroke, was caught in a storm off the coast of Wexford in 1200 and vowed to "
        "found an abbey if he came safe to land. He kept his word, dedicated the new house to the Virgin, and filled it with "
        "monks from Tintern, so that it was called Tintern Minor, or Tintern Parva.[[cite:tin-lewis-ireland,g04-cist-tintern]]",
        "## Lands, Granges and the Stony Way",
        "Gifts of land flowed in. By 1291 Tintern was farming more than 3,000 acres and was the fifth richest religious house in "
        "Wales.[[cite:t3c-ggat-wye013]] A cobbled medieval road, still called the Stony Way, linked the abbey to its grange of "
        "Ruddings and to its manor of Porthcasseg on the hills above, and the water meadows along the river below were "
        "worked by the lay brothers.[[cite:tin-ggat013]] Up the little Angidy valley the monks built weirs to drive two "
        "grain mills and a fulling mill for their cloth, and kept the pools above them as fish ponds.[[cite:t3c-ggat-wye014]]",
        "The heart of it all was the precinct. Its wall enclosed twenty-seven acres, and in places it still stands two and a "
        "half to three metres high. Of the eighty-six Cistercian abbeys founded in Britain only seven, Tintern among them, keep "
        "lengths of their precinct wall and gateways.[[cite:t3c-ggat-wye013,tin-ggat013]] Part of the great gatehouse, with "
        "windows that came from the chapel at the gate where travellers prayed, survives in St Anne’s House. Down by the "
        "river the abbey’s watergate still stands beside the Anchor, which was once the house of the abbey’s miller and "
        "ferryman, and the ferry across the Wye ran from the fourteenth century until about 1920.[[cite:tin-ggat013]]",
        "## The Great Church",
        "In the thirteenth century the abbey was rebuilt almost entirely. Thanks to the patronage of wealthy Marcher lords the "
        "monks began to think bigger, and in 1269 they began a new church. The first Mass at its high altar was heard in "
        "1288, and the great church was consecrated in 1301. Roger Bigod, earl of Norfolk and lord of Chepstow, was its "
        "generous patron, and in 1302 he gave the abbey rich lands in Norfolk, which let it complete the work. William of "
        "Worcester, writing in the fifteenth century, named Bigod as the builder of the church, and later observers counted "
        "him its founder.[[cite:g04-cist-tintern,g04-cadw-tintern,g07-coflein-tintern,tin-cadw-visit,t3c-ggat-wye013,g1c-coxe-tintern]]",
        "The church was built of local red sandstone, Devonian sandstone in the geologists’ word. It is about 72 metres long, "
        "and its style passes from Early English to full Decorated, which Samuel Lewis called ‘the early English in its "
        "richest state, merging into the decorated’.[[cite:g04-cadw-tintern,tin-ggat013,tin-lewis-chapelhill]] The great west "
        "front holds a window of seven lancets. The east window, William of Worcester wrote, had eight lights and bore the "
        "arms of Roger Bigod. William Coxe measured it at 60 feet high and 27 feet broad, and the four arches that carried "
        "the central tower rose 67 feet from the ground to their points.[[cite:g04-cadwvisit-tintern,tin-coxe-church]]",
        "The great were buried here. Maud, the eldest daughter of William Marshal, who had brought Chepstow to the Bigods, "
        "died in 1248 and was laid in the abbey, and her four sons, Roger, Hugh, Ralph and John, carried her body into the "
        "choir.[[cite:tin-coxe-maud]] In 1469 came a burial that linked Tintern with the poets of Wales. William Herbert of "
        "Raglan, the Welsh earl of Pembroke, had taken Harlech for King Edward IV in 1468, and Guto’r Glyn had called on him "
        "to be a national leader and to rid Wales of English officials. When Herbert fell after the battle of Edgecote in "
        "July 1469, the Welsh poets mourned it as a national calamity. His will asked for burial at Abergavenny, but William "
        "Coxe found that he was buried in Tintern Abbey.[[cite:tin-dwb-herbert,tin-coxe-herbert]]",
        "## Hard Years and the Last Monks",
        "The monks did not forget their patron. They were so grateful to Bigod that they were still giving alms on his behalf "
        "in 1535.[[cite:g09-cadw-tintern-visit]] Hard years came too. When the Black Death swept the country in 1348 and 1349, "
        "decimating monks and people alike, the abbey’s lands could no longer be worked by lay brothers and had to be let out "
        "to tenants.[[cite:g19-coflein-tintern]] Close by, the church of St Michael, first mentioned about 1348, served the "
        "people of the valley, and it is now the only church in Tintern.[[cite:t3c-cadw-tinternstmichael]] In the fifteenth "
        "century the abbey was a place of work as well as prayer: excavation in the 1980s found the remains of lead and "
        "copper working on a large scale inside the abbey itself, with one open hearth built of old millstones.[[cite:tin-ggat013]]",
        "Even so, in 1535 Tintern was still the wealthiest abbey in Wales.[[cite:g04-cist-tintern]] Its income at the end was "
        "put at £256 11s 6d a year by Speed, or £132 1s 4d by Dugdale.[[cite:tin-coxe-church,tin-lewis-chapelhill]] The end came "
        "on 8 September 1536, in the first round of the closing of the monasteries, after four centuries of monastic life. "
        "Only thirteen monks were left in the house.[[cite:g07-cadw-tintern,g04-cadwvisit-tintern,g1c-coxe-tintern]] The site "
        "was granted to Henry Somerset, second earl of Worcester, lord of Chepstow and Raglan, and in time it passed to his "
        "descendants, the dukes of Beaufort. The lead was soon stripped from the roofs and sold for the Crown, and the church "
        "stood open to the sky.[[cite:g1c-coxe-tintern,tin-ggat013]]",
        "## The Wireworks",
        "The valley did not fall silent. For about three centuries the Angidy stream powered works and forges that ruled the "
        "life of the village. The Abbey Wireworks, at work by 1566, was the first water-powered wire-drawing works in Britain; "
        "from 1568 the Society of Mineral and Battery Works built a string of works up the Angidy valley, the Old Furnace was "
        "in blast from 1669, and wire was made here until about 1900.[[cite:g09-cadw-lowerwireworks,g04-ggat-angidy,g09-wvg-wireworks]] "
        "It was said that by 1597 some 5,000 workers around the country were making goods from Tintern wire.[[cite:g09-wvg-wireworks]] "
        "Many of the monks’ buildings became cottages and workshops, and much of the abbey’s stone can still be seen in the "
        "houses of the village.[[cite:tin-ggat013,tin-coxe-church]]",
        "## The Wye Tour",
        "The earliest known picture of the abbey was made by the Buck brothers in 1732. About 1750 Charles, the fourth duke "
        "of Beaufort, repaired the ruins, and the abbey began its second life as one of the great sights of Britain.[[cite:tin-ggat013,g04-ggat-tintern]] "
        "William Gilpin visited in 1770, and his Observations on the River Wye of 1782 sent visitors down the river in growing "
        "numbers; Charles Heath’s Descriptive Account of Tintern Abbey, first printed in 1793, reached its eleventh edition in "
        "1828.[[cite:g04-cadw-tintern,tin-ggat013]] Until the Wye Valley turnpike opened in 1829, running straight through the "
        "abbey precinct, Tintern could be reached by road only from Devauden, and almost everyone came by water.[[cite:t3c-ggat-wye013]]",
        "One of the visitors who left the fullest account was the historian William Coxe, who came down the Wye for his "
        "Historical Tour in Monmouthshire. On the way he passed fishermen in coracles, so light that they carried them home on "
        "their shoulders. Above the village he saw ruins hanging over the water, thought to be part of the abbot’s house, and "
        "he had to push through cottages and a crowd of beggars to reach the west front.[[cite:tin-coxe-church]] Then the door "
        "opened. Inside the church he felt ‘an instantaneous burst of admiration’, and he praised ‘the regularity of the plan, "
        "the lightness of the architecture, and the delicacy of the ornaments’, calling it ‘an excellent specimen of gothic "
        "architecture in its greatest purity’. The roof had fallen, but the shell stood whole; the east window filled the "
        "breadth of the choir, divided by a slender shaft not less than fifty feet high, and the floor was smooth turf "
        "scattered with carved stones and figures of monks.[[cite:g1c-coxe-tintern]] Visitors in his day even came by moonlight, "
        "with burning torches.[[cite:t3c-ggat-wye013]]",
        "Coxe looked closely, too. Every pillar of the church still stood except those between the nave and the north aisle, whose bases alone marked where they had been, and the frame of the west window was perfect. Among the carved figures on the turf lay the effigy of a knight in a coat of mail with his shield on his arm, which visitors took to be Richard Strongbow, earl of Pembroke; Coxe showed that this could not be so, for Strongbow was buried at Gloucester. Some of the ruins by the river had become dwellings, others stood among the iron foundries, so that the old house of prayer and the new works of the valley stood side by side.[[cite:tin-coxe-church]]",
        "Coxe also found the names of the abbey’s benefactors, kept by William of Worcester, with Roger Bigod among them as the "
        "builder of the church.[[cite:g1c-coxe-tintern]] William Wordsworth first came in 1793, aged 23, and returned in the "
        "summer of 1798, when he wrote his ‘Lines Composed a Few Miles above Tintern Abbey’, and J. M. W. Turner painted here "
        "too.[[cite:g09-ggat-wye013,g04-ggat-tintern]] The Welsh poets answered the ruin in their own tongue. John Blackwell, "
        "Alun, wrote his ‘Abaty Tintern’, a free rendering of an English original with four lines of his own added at the end, "
        "and it is counted among the forerunners of the romantic lyric in Cymraeg (Welsh).[[cite:g04-dwb-alun]]",
        "## The Railway",
        "The Wye Valley Railway reached Tintern in 1876, and a branch to the wireworks crossed the Wye on its own bridge, built "
        "in 1874–5. The railway put Tintern Abbey on the map as a great international destination.[[cite:g09-wvg-wireworks,g04-ggat-tintern]] "
        "The old station is now a visitor centre, with restored railway carriages full of local history.[[cite:g09-monlife-station]]",
        "## Saved for the Nation",
        "In 1901 the Crown bought the ruins from the Beaufort estate for £15,000, as a monument of national importance. Careful "
        "restoration under F. W. Waller and Sir Harold Brakspear went on until 1928: all the ivy that Lewis had seen ‘richly "
        "mantled’ over the walls was taken off, and the south arcade of the nave was rebuilt.[[cite:lp-tintern-coflein,tin-ggat013,t3c-ggat-wye013,tin-lewis-chapelhill]] "
        "Since 1984 Tintern has been in the care of Cadw. From April 2024 scaffolding has stood around the church so that the "
        "weathered sandstone of its upper walls can be repaired for those who come after.[[cite:g07-cadw-tintern,tin-cadw-visit]]",
        "## Visiting Tintern",
        "Come in by the west front and look up at the seven-lancet window, then walk the length of the nave to the crossing, "
        "where the four great arches once carried the tower, and on to the frame of the east window at the end of the "
        "choir.[[cite:g04-cadwvisit-tintern,tin-coxe-church]] To the north lie the cloister and the rooms of the monks: the "
        "warming house, where they could sit by a fire, the monks’ day room, the infirmary for the sick and old, and the "
        "abbot’s lodgings.[[cite:tin-cadw-visit]] Then go down to the river, to the watergate by the Anchor, and walk along "
        "the lane to see the lengths of precinct wall and St Anne’s House at the old gate.[[cite:tin-ggat013]]",
        "There is more in the valley. The roofless church of St Mary on Chapel Hill, burnt in 1977, stands above the abbey, and "
        "St Michael’s by the river still serves the village.[[cite:tin-ggat013,t3c-cadw-tinternstmichael]] Up the Angidy are the "
        "remains of the wireworks and the Old Furnace, and the Old Station has its carriages and its story of the line.[[cite:g04-ggat-angidy,g09-monlife-station]]",
        "From Tewdrig’s cell above the ford to the white monks of L’Aumône, from Roger Bigod’s great church to the grave of "
        "William Herbert and the lines of Alun and Wordsworth, the bend of the Wye at Tintern has drawn the faithful and the "
        "curious for many centuries. The first Cistercian house in Wales still stands at the river’s edge, open to the sky, "
        "as fine a church as any in the land.",
        "-> person-tewdrig.html | Tewdrig, king of Morgannwg, who won the battle at the ford",
        "-> place-mathern.html | Mathern, where Tewdrig was laid to rest",
        "-> place-chepstow.html | Chepstow Castle, seat of the abbey’s patrons",
        "-> person-william-herbert.html | William Herbert, earl of Pembroke",
        "-> town-tintern.html | Tintern village and the Angidy valley",
        "-> churches.html | Cathedrals, abbeys and churches of Wales",
    ],
    cy=[
        "Saif Abaty Tyndyrn ar lan Gymreig afon Gwy, mewn tro dwfn gwyrdd yn yr afon ychydig filltiroedd uwchlaw Cas-gwent. Fe’i "
        "sefydlwyd ar 9 Mai 1131, a dyma’r abaty Sistersaidd cyntaf yng Nghymru; am bedair canrif bu ei fynaich gwynion yn "
        "gweddïo, yn ffermio ac yn adeiladu yma. Mae ei eglwys Gothig ddi-do, un o gampweithiau Gothig Prydain, wedi denu "
        "beirdd ac arlunwyr, Cymry a Saeson fel ei gilydd, byth ers hynny.[[cite:g07-cadw-tintern,lp-tintern-coflein,g04-dwb-alun,tin-cadw-visit]]",
        "|| Sefydlwyd | 9 Mai 1131, gan Walter de Clare[[cite:g07-cadw-tintern]]",
        "|| Cysegrwyd | I’r Santes Fair[[cite:tin-coxe-church,tin-lewis-chapelhill]]",
        "|| Yr eglwys fawr | Codwyd 1269 i 1301[[cite:g04-cist-tintern,g07-coflein-tintern]]",
        "|| Caewyd | 8 Medi 1536, gyda thri ar ddeg o fynaich[[cite:g07-cadw-tintern,g1c-coxe-tintern]]",
        "|| Yng ngofal | Cadw, ers 1984[[cite:g07-cadw-tintern]]",
        "## Y Brenin Tewdrig wrth y Rhyd",
        "Ymhell cyn i’r mynaich ddod, roedd gan y tro hwn yn afon Gwy ei arwr ei hun. Yn ôl Bucheddau Saint Prydain, rhoddodd "
        "Tewdrig, Brenin Morgannwg, mab Teithfall, ei deyrnas i’w fab Meurig yn ei henaint a byw fel meudwy mewn cell yn y graig "
        "yn Nhyndyrn. Pan dorrodd y Saeson i mewn i Went cododd arfau eto, a dywedodd angel wrtho y ffoai’r gelyn ac na feiddient "
        "ddod i’r wlad am ddeng mlynedd ar hugain, yn ystod teyrnasiad ei fab. Safodd yn arfog ar ben y fyddin wrth y rhyd dros "
        "afon Gwy, a ffodd y Saeson.[[cite:g38-bg-tewdrig]]",
        "Clwyfwyd yr hen frenin gan waywffon a daflwyd dros y dŵr. Fe’i cludwyd tua Hafren, a bu farw lle dechreuodd ffynnon loyw "
        "darddu, ger cymer Gwy a Hafren. Cododd Meurig gapel yno, a galwyd y lle’n Ferthyr Tewdrig; Mathern yw heddiw. Cafodd "
        "yr Esgob Godwin ei esgyrn wedyn mewn arch garreg, a’r benglog yn dal i ddangos y clwyf, a gosododd lechen sy’n dweud yn "
        "blaen: ‘The battle was fought at Tintern, where he obtained a great victory.’[[cite:g38-bg-tewdrig,g1c-coxe-mathern]]",
        "## Dyfodiad y Mynaich Gwynion",
        "Daeth Walter de Clare, arglwydd Cas-gwent, â mynaich yma o L’Aumône yn Ffrainc, un o ferch-dai Cîteaux ei hun. Daeth "
        "Tyndyrn yn dŷ Sistersaidd cyntaf Cymru a’r ail ym Mhrydain, wedi Waverley. Cysegrwyd yr abaty i’r Santes Fair, fel pob "
        "eglwys Sistersaidd. Pan fu farw Walter yn ddi-blant, aeth y nawdd i Gilbert Strongbow, arglwydd Cas-gwent ac iarll "
        "Penfro, ac ychwanegodd ef ac arglwyddi diweddarach Cas-gwent at diroedd yr abaty.[[cite:lp-tintern-coflein,g04-cist-tintern,tin-ggat013,g1c-coxe-tintern,tin-coxe-church]]",
        "Bodlonai’r mynaich cyntaf ar adeiladau pren. Mae Cadw’n nodi bod un abad cynnar, Harri, lleidr a drodd o’i ffordd, yn "
        "fwy adnabyddus am wylo wrth yr allor nag am adeiladu. Erbyn canol y ddeuddegfed ganrif roedd gan y gymuned eglwys "
        "garreg gymedrol a chlwysty. Rhannwyd eu tiroedd yn faenorau, ffermydd a weithid gan frodyr lleyg, gwŷr a gymerai "
        "addunedau ond a lafuriai yn y caeau tra cadwai mynaich y côr oriau’r weddi.[[cite:lp-tintern-coflein,g07-coflein-tintern,tin-cadw-visit,g19-coflein-tintern]]",
        "## Merched Tyndyrn",
        "Cyn hir anfonodd Tyndyrn fynaich ei hun allan. Erbyn 1139 roedd mintai wedi mynd i Kingswood yn Swydd Gaerloyw, ac yn "
        "1201–3 aeth ei hail fintai a’r olaf dros y môr i Iwerddon.[[cite:g04-cist-tintern]] Mae Samuel Lewis yn adrodd sut y "
        "dechreuodd y tŷ Gwyddelig hwnnw. Daliwyd William Marshal, iarll Penfro, mewn storm ger arfordir Wexford yn 1200, a "
        "thyngodd y sefydlai abaty pe deuai’n ddiogel i dir. Cadwodd ei air, cysegrodd y tŷ newydd i’r Forwyn, a’i lenwi â "
        "mynaich o Dyndyrn, fel y’i gelwid yn Tintern Minor, neu Tintern Parva.[[cite:tin-lewis-ireland,g04-cist-tintern]]",
        "## Tiroedd, Maenorau a’r Stony Way",
        "Llifai rhoddion o dir i mewn. Erbyn 1291 roedd Tyndyrn yn ffermio mwy na 3,000 o erwau a hi oedd y bumed gyfoethocaf o "
        "dai crefydd Cymru.[[cite:t3c-ggat-wye013]] Cysylltai ffordd goblog ganoloesol, a elwir o hyd y Stony Way, yr abaty â’i "
        "maenor yn Ruddings ac â’i maenor yn Porthcasseg ar y bryniau uwchben, a’r brodyr lleyg a weithiai’r "
        "dolydd ar lan yr afon islaw.[[cite:tin-ggat013]] I fyny cwm bach Angidy cododd y mynaich goredau i yrru dwy felin ŷd a "
        "melin bannu i’w brethyn, gan gadw’r pyllau uwch eu pennau’n bysgodlynnoedd.[[cite:t3c-ggat-wye014]]",
        "Calon y cyfan oedd y clos. Amgaeai ei fur saith erw ar hugain, a hyd heddiw mae’n sefyll dau fetr a hanner i dri metr o "
        "uchder mewn mannau. O’r chwe abaty Sistersaidd a phedwar ugain a sefydlwyd ym Mhrydain dim ond saith, Tyndyrn yn eu "
        "plith, sy’n cadw darnau o fur eu clos a’u pyrth.[[cite:t3c-ggat-wye013,tin-ggat013]] Erys rhan o’r porthdy mawr, gyda "
        "ffenestri a ddaeth o’r capel wrth y porth lle gweddïai teithwyr, yn St Anne’s House. I lawr wrth yr afon "
        "saif porth dŵr yr abaty o hyd wrth ymyl yr Anchor, tŷ melinydd a fferïwr yr abaty gynt, a bu’r fferi dros afon Gwy’n "
        "rhedeg o’r bedwaredd ganrif ar ddeg hyd tua 1920.[[cite:tin-ggat013]]",
        "## Yr Eglwys Fawr",
        "Yn y drydedd ganrif ar ddeg ailgodwyd yr abaty bron yn llwyr. Diolch i nawdd arglwyddi cyfoethog y Mers dechreuodd y "
        "mynaich feddwl yn fwy, ac yn 1269 dechreuasant eglwys newydd. Clywyd yr Offeren gyntaf wrth ei hallor uchel yn 1288, a "
        "chysegrwyd yr eglwys fawr yn 1301. Roger Bigod, iarll Norfolk ac arglwydd Cas-gwent, oedd ei noddwr hael, ac yn 1302 "
        "rhoddodd i’r abaty diroedd breision yn Norfolk, a’i galluogodd i orffen y gwaith. Enwodd William Worcester, yn y "
        "bymthegfed ganrif, Bigod fel adeiladydd yr eglwys, a chyfrifai rhai diweddarach mai ef oedd ei sylfaenydd.[[cite:g04-cist-tintern,g04-cadw-tintern,g07-coflein-tintern,tin-cadw-visit,t3c-ggat-wye013,g1c-coxe-tintern]]",
        "Codwyd yr eglwys o dywodfaen coch lleol, tywodfaen Defonaidd yn iaith y daearegwyr. Mae tua 72 metr o hyd, ac mae ei "
        "harddull yn symud o’r Seisnig Cynnar i’r Addurnedig llawn; galwodd Samuel Lewis hi’n ‘the early English in its richest "
        "state, merging into the decorated’.[[cite:g04-cadw-tintern,tin-ggat013,tin-lewis-chapelhill]] Yn y talcen gorllewinol "
        "mawr mae ffenestr o saith lansed. Roedd gan y ffenestr ddwyreiniol, yn ôl William Worcester, wyth golau ac arfau Roger "
        "Bigod arni. Mesurodd William Coxe hi’n 60 troedfedd o uchder a 27 troedfedd o led, a chodai’r pedwar bwa a gariai’r "
        "tŵr canol 67 troedfedd o’r llawr i’w brig.[[cite:g04-cadwvisit-tintern,tin-coxe-church]]",
        "Claddwyd y mawrion yma. Bu farw Maud, merch hynaf William Marshal, a ddaethai â Chas-gwent i’r Bigodiaid, yn 1248 a "
        "rhoddwyd hi i orwedd yn yr abaty, a chludodd ei phedwar mab, Roger, Hugh, Ralph a John, ei chorff i’r côr.[[cite:tin-coxe-maud]] "
        "Yn 1469 daeth claddedigaeth a gysylltodd Dyndyrn â beirdd Cymru. Roedd William Herbert o Raglan, iarll Cymreig Penfro, "
        "wedi cipio Harlech i’r Brenin Edward IV yn 1468, a galwasai Guto’r Glyn arno i fod yn arweinydd cenedlaethol a chlirio "
        "swyddogion Seisnig o Gymru. Pan gwympodd Herbert wedi brwydr Edgecote ym mis Gorffennaf 1469, galarodd beirdd Cymru "
        "amdano fel trychineb cenedlaethol. Gofynnodd ei ewyllys am fedd yn y Fenni, ond cafodd William Coxe mai yn Abaty "
        "Tyndyrn y’i claddwyd.[[cite:tin-dwb-herbert,tin-coxe-herbert]]",
        "## Blynyddoedd Caled a’r Mynaich Olaf",
        "Nid anghofiodd y mynaich eu noddwr. Roeddent mor ddiolchgar i Bigod nes eu bod yn dal i roi elusen ar ei ran yn "
        "1535.[[cite:g09-cadw-tintern-visit]] Daeth blynyddoedd caled hefyd. Pan ysgubodd y Pla Du drwy’r wlad yn 1348 a 1349, "
        "gan ddifa mynaich a phobl fel ei gilydd, ni ellid gweithio tiroedd yr abaty gan y brodyr lleyg mwyach a bu rhaid eu gosod "
        "i denantiaid.[[cite:g19-coflein-tintern]] Gerllaw, gwasanaethai eglwys San Mihangel, a grybwyllir gyntaf tua 1348, bobl y "
        "dyffryn, a hi bellach yw’r unig eglwys yn Nhyndyrn.[[cite:t3c-cadw-tinternstmichael]] Yn y bymthegfed ganrif roedd yr "
        "abaty’n lle gwaith yn ogystal â gweddi: cafodd cloddio yn y 1980au olion gweithio plwm a chopr ar raddfa fawr y tu mewn i’r "
        "abaty ei hun, ac un aelwyd agored wedi’i chodi o hen feini melin.[[cite:tin-ggat013]]",
        "Er hynny, yn 1535 Tyndyrn oedd abaty cyfoethocaf Cymru o hyd.[[cite:g04-cist-tintern]] Prisiwyd ei incwm ar y diwedd yn "
        "£256 11s 6c y flwyddyn gan Speed, neu £132 1s 4c gan Dugdale.[[cite:tin-coxe-church,tin-lewis-chapelhill]] Daeth y "
        "diwedd ar 8 Medi 1536, yng nghylch cyntaf cau’r mynachlogydd, wedi pedair canrif o fywyd mynachaidd. Dim ond tri ar ddeg "
        "o fynaich oedd ar ôl yn y tŷ.[[cite:g07-cadw-tintern,g04-cadwvisit-tintern,g1c-coxe-tintern]] Rhoddwyd y safle i Henry "
        "Somerset, ail iarll Caerwrangon, arglwydd Cas-gwent a Rhaglan, ac aeth maes o law i’w ddisgynyddion, dugiaid Beaufort. "
        "Tynnwyd y plwm oddi ar y toeau cyn hir a’i werthu i’r Goron, a safai’r eglwys yn agored i’r awyr.[[cite:g1c-coxe-tintern,tin-ggat013]]",
        "## Y Gwaith Gwifrau",
        "Ni thawodd y cwm. Am ryw dair canrif bu nant Angidy’n gyrru gweithfeydd a gefeiliau a reolai fywyd y pentref. Gwaith "
        "Gwifrau’r Abaty, a oedd yn gweithio erbyn 1566, oedd y gwaith tynnu gwifrau cyntaf ym Mhrydain i’w yrru gan ddŵr; o 1568 "
        "cododd y Society of Mineral and Battery Works gyfres o weithfeydd i fyny cwm Angidy, roedd yr Hen Ffwrnais yn chwythu o "
        "1669, a gwnaed gwifrau yma hyd tua 1900.[[cite:g09-cadw-lowerwireworks,g04-ggat-angidy,g09-wvg-wireworks]] Dywedid bod "
        "rhyw 5,000 o weithwyr ledled y wlad erbyn 1597 yn gwneud nwyddau o wifren Tyndyrn.[[cite:g09-wvg-wireworks]] Trodd llawer "
        "o adeiladau’r mynaich yn fythynnod a gweithdai, ac mae llawer o gerrig yr abaty i’w gweld o hyd yn nhai’r pentref.[[cite:tin-ggat013,tin-coxe-church]]",
        "## Taith Dyffryn Gwy",
        "Gwnaed y llun cynharaf y gwyddys amdano o’r abaty gan y brodyr Buck yn 1732. Tua 1750 atgyweiriodd Charles, pedwerydd "
        "dug Beaufort, yr adfeilion, a dechreuodd yr abaty ar ei ail fywyd fel un o ryfeddodau mawr Prydain.[[cite:tin-ggat013,g04-ggat-tintern]] "
        "Ymwelodd William Gilpin yn 1770, ac anfonodd ei Observations on the River Wye yn 1782 ymwelwyr i lawr yr afon yn fwy "
        "niferus; cyrhaeddodd Descriptive Account of Tintern Abbey Charles Heath, a argraffwyd gyntaf yn 1793, ei unfed argraffiad "
        "ar ddeg yn 1828.[[cite:g04-cadw-tintern,tin-ggat013]] Hyd nes agor ffordd dyrpeg Dyffryn Gwy yn 1829, a redai’n syth drwy "
        "glos yr abaty, dim ond o Ddyfawden y gellid cyrraedd Tyndyrn ar y ffordd, a deuai bron pawb ar y dŵr.[[cite:t3c-ggat-wye013]]",
        "Un o’r ymwelwyr a adawodd yr hanes llawnaf oedd yr hanesydd William Coxe, a ddaeth i lawr afon Gwy ar gyfer ei Historical "
        "Tour in Monmouthshire. Ar y ffordd aeth heibio i bysgotwyr mewn cwryglau, mor ysgafn nes eu cario adref ar eu "
        "hysgwyddau. Uwchlaw’r pentref gwelodd adfeilion yn crogi dros y dŵr, y tybid eu bod yn rhan o dŷ’r abad, a bu rhaid "
        "iddo wthio heibio i fythynnod a thyrfa o gardotwyr i gyrraedd y talcen gorllewinol.[[cite:tin-coxe-church]] Yna agorodd y "
        "drws. Y tu mewn i’r eglwys profodd ‘ffrwd sydyn o edmygedd’, a chanmolodd ‘reoleidd-dra’r cynllun, ysgafnder y "
        "bensaernïaeth a cheinder yr addurniadau’, gan ei galw’n ‘enghraifft ragorol o bensaernïaeth Gothig yn ei phurdeb "
        "mwyaf’. Roedd y to wedi syrthio, ond safai’r gragen yn gyfan; llenwai’r ffenestr ddwyreiniol led y côr, wedi ei rhannu "
        "gan biler main dim llai na hanner can troedfedd o uchder, ac roedd y llawr yn dywarchen esmwyth a cherrig cerfiedig a "
        "delwau mynaich ar wasgar drosto.[[cite:g1c-coxe-tintern]] Yn ei ddydd deuai ymwelwyr hyd yn oed liw nos, dan olau "
        "ffaglau.[[cite:t3c-ggat-wye013]]",
        "Edrychodd Coxe yn fanwl hefyd. Safai pob piler yn yr eglwys o hyd ond y rhai rhwng corff yr eglwys a’r eil ogleddol, a dim ond eu sylfeini’n dangos lle buont, ac roedd ffrâm y ffenestr orllewinol yn berffaith. Ymhlith y delwau cerfiedig ar y dywarchen gorweddai delw marchog mewn llurig â’i darian ar ei fraich, y tybiai ymwelwyr mai Richard Strongbow, iarll Penfro, ydoedd; dangosodd Coxe na allai hynny fod, gan mai yng Nghaerloyw y claddwyd Strongbow. Roedd rhai o’r adfeilion ar lan yr afon wedi troi’n anheddau, a safai eraill ymysg y ffowndrïau haearn, fel bod hen dŷ’r weddi a gweithfeydd newydd y cwm yn sefyll ochr yn ochr.[[cite:tin-coxe-church]]",
        "Daeth Coxe o hyd hefyd i enwau cymwynaswyr yr abaty, a gadwyd gan William Worcester, a Roger Bigod yn eu plith fel "
        "adeiladydd yr eglwys.[[cite:g1c-coxe-tintern]] Daeth William Wordsworth gyntaf yn 1793, yn 23 oed, a dychwelyd yn haf "
        "1798, pan ysgrifennodd ei ‘Lines Composed a Few Miles above Tintern Abbey’, a bu J. M. W. Turner yn paentio yma hefyd.[[cite:g09-ggat-wye013,g04-ggat-tintern]] "
        "Atebodd y beirdd Cymraeg yr adfail yn eu hiaith eu hunain. Canodd John Blackwell, Alun, ei ‘Abaty Tintern’, cyfieithiad "
        "rhydd o gerdd Saesneg gyda phedair llinell o’i eiddo ei hun wedi eu hychwanegu ar y diwedd, ac fe’i cyfrifir ymysg "
        "rhagflaenwyr y delyneg ramantaidd yn Gymraeg.[[cite:g04-dwb-alun]]",
        "## Y Rheilffordd",
        "Cyrhaeddodd Rheilffordd Dyffryn Gwy Dyndyrn yn 1876, a chroesai cangen i’r gwaith gwifrau afon Gwy ar ei phont ei hun, a "
        "godwyd yn 1874–5. Rhoddodd y rheilffordd Abaty Tyndyrn ar y map fel cyrchfan ryngwladol fawr.[[cite:g09-wvg-wireworks,g04-ggat-tintern]] "
        "Mae’r hen orsaf yn ganolfan ymwelwyr bellach, gyda cherbydau rheilffordd wedi’u hadfer yn llawn hanes lleol.[[cite:g09-monlife-station]]",
        "## Wedi’i Achub i’r Genedl",
        "Yn 1901 prynodd y Goron yr adfeilion gan ystâd Beaufort am £15,000, fel heneb o bwys cenedlaethol. Parhaodd adfer "
        "gofalus dan F. W. Waller a Syr Harold Brakspear hyd 1928: tynnwyd yr holl eiddew a welsai Lewis yn fantell drwchus dros y "
        "muriau, ac ailgodwyd arcêd ddeheuol corff yr eglwys.[[cite:lp-tintern-coflein,tin-ggat013,t3c-ggat-wye013,tin-lewis-chapelhill]] "
        "Ers 1984 mae Tyndyrn yng ngofal Cadw. O Ebrill 2024 mae sgaffaldiau wedi sefyll o amgylch yr eglwys er mwyn trwsio "
        "tywodfaen hindreuliedig ei muriau uchaf i’r rhai a ddaw ar ein hôl.[[cite:g07-cadw-tintern,tin-cadw-visit]]",
        "## Ymweld â Thyndyrn",
        "Dewch i mewn drwy’r talcen gorllewinol ac edrych i fyny ar y ffenestr saith lansed, yna cerddwch ar hyd corff yr eglwys "
        "at y groesfa, lle cariai’r pedwar bwa mawr y tŵr gynt, ac ymlaen at ffrâm y ffenestr ddwyreiniol ym mhen draw’r côr.[[cite:g04-cadwvisit-tintern,tin-coxe-church]] "
        "I’r gogledd mae’r clwysty ac ystafelloedd y mynaich: y tŷ cynhesu, lle gallent eistedd wrth dân, ystafell ddydd y "
        "mynaich, y clafdy i’r cleifion a’r hen, a llety’r abad.[[cite:tin-cadw-visit]] Yna ewch i lawr at yr afon, at borth y dŵr "
        "wrth yr Anchor, a cherdded ar hyd y lôn i weld darnau o fur y clos a St Anne’s House wrth yr hen borth.[[cite:tin-ggat013]]",
        "Mae rhagor yn y cwm. Saif eglwys ddi-do’r Santes Fair ar Chapel Hill, a losgwyd yn 1977, uwchlaw’r abaty, ac mae San "
        "Mihangel ar lan yr afon yn dal i wasanaethu’r pentref.[[cite:tin-ggat013,t3c-cadw-tinternstmichael]] I fyny cwm Angidy mae "
        "olion y gwaith gwifrau a’r Hen Ffwrnais, ac mae gan yr Hen Orsaf ei cherbydau a hanes y lein.[[cite:g04-ggat-angidy,g09-monlife-station]]",
        "O gell Tewdrig uwchlaw’r rhyd i fynaich gwynion L’Aumône, o eglwys fawr Roger Bigod i fedd William Herbert a llinellau "
        "Alun a Wordsworth, mae tro afon Gwy yn Nhyndyrn wedi denu’r ffyddlon a’r chwilfrydig ers canrifoedd lawer. Mae tŷ "
        "Sistersaidd cyntaf Cymru’n sefyll o hyd ar lan yr afon, yn agored i’r awyr, yn eglwys gystal ag unrhyw un yn y wlad.",
        "-> person-tewdrig.html | Tewdrig, brenin Morgannwg, a enillodd y frwydr wrth y rhyd",
        "-> place-mathern.html | Mathern, lle rhoddwyd Tewdrig i orffwys",
        "-> place-chepstow.html | Castell Cas-gwent, cartref noddwyr yr abaty",
        "-> person-william-herbert.html | William Herbert, iarll Penfro",
        "-> town-tintern.html | Pentref Tyndyrn a chwm Angidy",
        "-> churches.html | Eglwysi cadeiriol, abatai ac eglwysi Cymru",
    ],
)
