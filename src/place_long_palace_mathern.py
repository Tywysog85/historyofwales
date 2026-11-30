"""Mathern, Merthyr Tewdrig, Gwent: the ten-minute page for "The Royal Palaces of Wales" (30 November 2026). Same format
as src/place_long.py; the place id is "mathern", so the page is place-mathern.html.

New sources, prefix mth- (all read 30 Nov 2026): the Book of Llandaf in W. J. Rees's translation (1840), the grant of
King Meurig son of Tewdrig (pp. 383-385) and the Life of Oudoceus (pp. 372 and 381-382); Samuel Lewis, A Topographical
Dictionary of England (1848), Mathern (Monmouthshire is in his England volumes, not his Wales of 1849); William Coxe, An
Historical Tour in Monmouthshire (1801), pp. 7-12; Cadw listed buildings 2040 (St Tewdric's church) and 2007 (Mathern
Palace); J. E. Lloyd, A History of Wales (1911), vol. I, pp. 273-274. Older key sic-lewis-church reused.
House rules (EDITORIAL.md): Tewdrig and Meurig are kings; the Book of Llandaf told in its own words, never "myth"; never
"Celts" (Cadw's "Celtic" site is given as the early site); nothing negative about the bishops."""
from person_long_common import src

LONG, CITES = {}, {}

CITES["mth-llandaf-tewdrig"] = src(
    "Book of Llandaf", "Llyfr Llandaf",
    "The Liber Landavensis, Llyfr Teilo: ‘Grant of King Meurig son of Tewdrig’, pp. 383–385",
    "trans. W. J. Rees, Society for the Publication of Ancient Welsh Manuscripts, Llandovery, 1840",
    "cyf. W. J. Rees, Cymdeithas Cyhoeddi Hen Lawysgrifau Cymreig, Llanymddyfri, 1840",
    "King Tewdrig, ruling in peace and justice, gave up his kingdom to his son Meurig and lived as a hermit among the "
    "rocks of Tintern; when the Saxons invaded against Meurig, an angel told him the enemy would flee as far as Pwll "
    "Brochwael and not dare to come back for thirty years in his son’s time, but that he would be wounded by a single "
    "stroke at Rhyd Tintern and die in three days; he stood armed in the battle on the Wye by the ford of Tintern, the "
    "enemy fled at the sight of his face, and one of them wounded him with a lance; he would not go home but asked to lie "
    "on the island of Echni; two yoked stags drew him, fountains flowing wherever they rested, to a place near a meadow "
    "towards the Severn, where the carriage broke and he died; Rees notes the place is now Mathern, by the Pwll Meurig "
    "brook near where the Wye meets the Severn; Meurig built there an oratory and cemetery, consecrated by Oudoceus, and "
    "for his father’s soul gave the whole territory to Bishop Oudoceus and the Church of Llandaf, its bounds running along "
    "the Wye and Severn ‘with their wears for fisheries, and ship landing places’.",
    "Rhoes y Brenin Tewdrig, a deyrnasai mewn heddwch a chyfiawnder, ei deyrnas i’w fab Meurig a byw fel meudwy ymhlith "
    "creigiau Tyndyrn; pan ymosododd y Saeson yn erbyn Meurig, dywedodd angel wrtho y ffoai’r gelyn hyd Bwll Brochwael ac "
    "na feiddient ddod yn ôl am ddeng mlynedd ar hugain yn amser ei fab, ond y câi ef ei glwyfo ag un ergyd yn Rhyd Tyndyrn "
    "a marw ymhen tridiau; safodd yn arfog yn y frwydr ar lan Gwy wrth ryd Tyndyrn, ffodd y gelyn wrth weld ei wyneb, a "
    "chlwyfodd un ohonynt ef â gwaywffon; ni fynnai fynd adref ond gofynnodd am gael gorwedd ar ynys Echni; tynnodd dau "
    "garw dan iau ef, a ffynhonnau’n tarddu lle bynnag y gorffwysent, i le ger dôl tua Hafren, lle torrodd y cerbyd a bu "
    "farw; noda Rees mai Matharn yw’r lle heddiw, ar lan nant Pwll Meurig ger aber Gwy yn Hafren; cododd Meurig yno "
    "weddïfa a mynwent, a gysegrwyd gan Euddogwy, ac er mwyn enaid ei dad rhoes yr holl diriogaeth i’r Esgob Euddogwy ac "
    "Eglwys Llandaf, a’i ffiniau’n rhedeg ar hyd Gwy a Hafren ‘gyda’u coredau pysgota a’u glanfeydd llongau’.",
    url="https://archive.org/details/liberlandavensi00reesgoog")

CITES["mth-llandaf-meurig"] = src(
    "Book of Llandaf", "Llyfr Llandaf",
    "The Liber Landavensis, Llyfr Teilo: the Life of St Oudoceus and the grants of King Meurig, pp. 372 and 381–382",
    "trans. W. J. Rees, Society for the Publication of Ancient Welsh Manuscripts, Llandovery, 1840",
    "cyf. W. J. Rees, Cymdeithas Cyhoeddi Hen Lawysgrifau Cymreig, Llanymddyfri, 1840",
    "When Oudoceus was chosen bishop, the witnesses among the laity were King Meurig and his sons Athrwys and Idnerth, with "
    "all the princes of the diocese; on his return from his consecration King Meurig, with his two sons and his wife "
    "Onbrawst, daughter of Gwrgan the Great, and the abbots of the three monasteries, received him with joy and went round "
    "the bounds with the king holding the four Gospels in his hand; a later grant is made by ‘Meurig son of Tewdrig, King "
    "of Glamorgan, and his wife Onbrawst’.",
    "Pan ddewiswyd Euddogwy yn esgob, y tystion o blith y lleygwyr oedd y Brenin Meurig a’i feibion Athrwys ac Idnerth, "
    "gyda holl dywysogion yr esgobaeth; pan ddychwelodd o’i gysegru derbyniodd y Brenin Meurig ef yn llawen, gyda’i ddau "
    "fab a’i wraig Onbrawst, merch Gwrgan Fawr, ac abadau’r tair mynachlog, a cherddasant o gwmpas y ffiniau a’r brenin yn "
    "dal y pedair Efengyl yn ei law; gwneir rhodd ddiweddarach gan ‘Meurig fab Tewdrig, Brenin Morgannwg, a’i wraig "
    "Onbrawst’.",
    url="https://archive.org/details/liberlandavensi00reesgoog")

CITES["mth-lewis-mathern"] = src(
    "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary",
    "Mathern (St Theodoric), in A Topographical Dictionary of England, vol. III, pp. 271–277",
    "Samuel Lewis, London, 1848; British History Online", "Samuel Lewis, Llundain, 1848; British History Online",
    "Mathern, 2½ miles south-south-west of Chepstow, takes its name from Merthyr Tewdric, a ruler of Glamorgan in the "
    "fifth century who several times defeated invading Saxons and was at last mortally wounded fighting them at Tintern; a "
    "church was built by his son on the spot where he died and called by his name, since worn down to Mathern; the parish "
    "is bounded on the south by the Severn; Moynes Court was built about 1609 by Dr Godwin, Bishop of Llandaff; the church "
    "has a nave, chancel, aisles and a lofty embattled tower; beside the churchyard is the ancient palace of the bishops of "
    "Llandaff, last lived in by Bishop Beaw, who died in 1706; bishops Anthony Kitchin, Hugh Jones, William Blethyn and "
    "Matthew Murray are said to be buried here.",
    "Mae Matharn, 2½ milltir i’r de-dde-orllewin o Gas-gwent, yn cael ei enw o Ferthyr Tewdrig, rheolwr Morgannwg yn y "
    "bumed ganrif a drechodd y Saeson goresgynnol sawl gwaith ac a glwyfwyd yn angheuol o’r diwedd wrth ymladd â hwy yn "
    "Nhyndyrn; codwyd eglwys gan ei fab yn y fan lle bu farw a’i galw ar ei enw, a dreuliwyd wedyn yn Matharn; ffinia’r "
    "plwyf ar Hafren yn y de; codwyd Moynes Court tua 1609 gan Dr Godwin, Esgob Llandaf; mae gan yr eglwys gorff, cangell, "
    "eiliau a thŵr uchel â murfylchau; wrth ymyl y fynwent saif hen balas esgobion Llandaf, a’r olaf i fyw ynddo oedd yr "
    "Esgob Beaw, a fu farw yn 1706; dywedir bod yr esgobion Anthony Kitchin, Hugh Jones, William Blethyn a Matthew Murray "
    "wedi’u claddu yma.",
    url="https://www.british-history.ac.uk/topographical-dict/england/pp271-277")

CITES["mth-coxe-mathern"] = src(
    "Coxe, Historical Tour in Monmouthshire", "Coxe, Historical Tour in Monmouthshire",
    "An Historical Tour in Monmouthshire, chapter 2: ‘Mathern, ancient residence of the bishops of Landaff, church, "
    "inscription on King Theodorick, Moinscourt’, pp. 7–12",
    "William Coxe, London, T. Cadell and W. Davies, 1801", "William Coxe, Llundain, T. Cadell a W. Davies, 1801",
    "Leland called Mathern ‘a preaty pyle in Base Venteland, longing to the bishop of Landaff’; the palace, a quadrangle "
    "round a courtyard, was built by several bishops: the tower, porch and northern parts probably by John de la Zouch, "
    "consecrated 1408, and the chapel, hall and kitchen by Miles Salley, bishop from 1504; the last bishop to live there was "
    "William Beaw, who died in 1706; Coxe gives Bishop Godwin’s account: the manor was given to the bishops of Llandaff by "
    "Maurice (Meurig), king of Glamorgan, about 560, after his father St Theodoric (Tewdrig) left his hermitage to lead the "
    "army, defeated the Saxons near Tintern, was mortally wounded and died on his way home near where the Wye meets the "
    "Severn, and was laid in a stone coffin; Godwin, ordering the coffin repaired, found his bones unchanged after a thousand "
    "years, the skull still showing a great wound; Meurig is thought by some to be the father of the Arthur renowned in "
    "British history; Godwin wrote the memorial on the north side of the chancel, quoted in full, ending ‘in the year 600’; "
    "the bishop’s seat is inscribed for Theophilus Field, 1622; Hugh Jones, bishop from 1566 and the first Welshman raised "
    "to the see, and William Blethyn, another Welshman, bishop from 1575, are buried in the church; Moynes Court was built or "
    "repaired by Godwin, with his arms over the door, and in its courtyard walls are two Roman inscriptions from Caerleon "
    "that Godwin moved there, one recording that T. Flavius Postumius Varus restored a temple of Diana, the other an altar "
    "for the Emperor Severus and his sons.",
    "Galwodd Leland Fatharn yn ‘a preaty pyle in Base Venteland, longing to the bishop of Landaff’; codwyd y palas, pedrongl "
    "o gwmpas cwrt, gan sawl esgob: y tŵr, y porth a’r rhannau gogleddol yn ôl pob tebyg gan John de la Zouch, a gysegrwyd "
    "yn 1408, a’r capel, y neuadd a’r gegin gan Miles Salley, esgob o 1504; yr esgob olaf i fyw yno oedd William Beaw, a fu "
    "farw yn 1706; rhydd Coxe hanes yr Esgob Godwin: rhoddwyd y faenor i esgobion Llandaf gan Feurig, brenin Morgannwg, tua "
    "560, wedi i’w dad Tewdrig Sant adael ei feudwyfa i arwain y fyddin, trechu’r Saeson ger Tyndyrn, cael ei glwyfo’n "
    "angheuol a marw ar ei ffordd adref ger aber Gwy yn Hafren, a’i osod mewn arch garreg; pan orchmynnodd Godwin drwsio’r "
    "arch, cafodd ei esgyrn heb newid wedi mil o flynyddoedd, a’r benglog yn dal i ddangos clwyf mawr; tybia rhai mai Meurig "
    "oedd tad yr Arthur enwog yn hanes Prydain; ysgrifennodd Godwin y gofeb ar ochr ogleddol y gangell, a ddyfynnir yn "
    "llawn, gan orffen ‘in the year 600’; mae sedd yr esgob wedi’i harysgrifio i Theophilus Field, 1622; claddwyd Hugh Jones, "
    "esgob o 1566 a’r Cymro cyntaf a godwyd i’r esgobaeth, a William Blethyn, Cymro arall, esgob o 1575, yn yr eglwys; "
    "codwyd neu atgyweiriwyd Moynes Court gan Godwin, a’i arfbais dros y drws, ac yn waliau ei gwrt mae dau arysgrif "
    "Rhufeinig o Gaerllion a symudodd Godwin yno, un yn cofnodi i T. Flavius Postumius Varus adfer teml i Diana, a’r llall "
    "yn allor i’r Ymerawdwr Severus a’i feibion.",
    url="https://archive.org/details/historicaltourin00coxe")

CITES["mth-cadw-church"] = src(
    "Cadw listed building 2040", "Adeilad rhestredig Cadw 2040",
    "Church of St Tewdric, Mathern (listed building 2040, Grade I)",
    "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig",
    "The site and dedication are early, though nothing before the Normans is now visible; the different line of nave and "
    "chancel may mean the church began as a single cell where the chancel is; the present church begins in the thirteenth "
    "century, the nave was largely rebuilt in the late Middle Ages, probably by John Marshall, bishop of Llandaff 1478–96, "
    "and the tower arch is of 1483; it is built mainly of local limestone and sandstone of the Tintern group; the medieval "
    "font was found under the porch floor in 1943 and put back; the six bells are all dated 1765; John Prichard restored the "
    "church in 1882; it is listed Grade I as a very fine medieval church and for its link with the bishops of Llandaff and "
    "their nearby Mathern Palace.",
    "Mae’r safle a’r cysegriad yn gynnar, er nad oes dim o’r cyfnod cyn y Normaniaid i’w weld bellach; gall llinell wahanol "
    "y corff a’r gangell olygu i’r eglwys ddechrau fel un gell lle mae’r gangell; mae’r eglwys bresennol yn dechrau yn y "
    "drydedd ganrif ar ddeg, ailgodwyd y corff yn helaeth yn yr Oesoedd Canol diweddar, yn ôl pob tebyg gan John Marshall, "
    "esgob Llandaf 1478–96, ac mae bwa’r tŵr o 1483; fe’i codwyd yn bennaf o galchfaen lleol a thywodfaen grŵp Tyndyrn; "
    "cafwyd y fedyddfaen ganoloesol dan lawr y porth yn 1943 a’i rhoi’n ôl; mae’r chwe chloch i gyd yn dwyn y dyddiad 1765; "
    "adferodd John Prichard yr eglwys yn 1882; mae wedi’i rhestru’n Radd I fel eglwys ganoloesol wych iawn ac am ei chyswllt "
    "ag esgobion Llandaf a’u Palas Matharn gerllaw.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=2040")

CITES["mth-cadw-palace"] = src(
    "Cadw listed building 2007", "Adeilad rhestredig Cadw 2007",
    "Mathern Palace (listed building 2007, Grade I)",
    "Cadw, Full Report for Listed Buildings", "Cadw, Adroddiad Llawn ar Adeiladau Rhestredig",
    "The surviving parts of the medieval palace of the bishops of Llandaff date from the late fourteenth or early fifteenth "
    "century, when it is said to have been built by John de la Zouch (bishop 1408–23), and it was added to by John Marshall "
    "(bishop 1478–96), whose emblem is carved on the oriel over the entrance; it is built of local rubble stone, mostly "
    "yellow, round a quadrangle, and the tower holds the original stone spiral stair; the bishop moved to Moynes Court in "
    "1610, but the building stayed in church use until 1763, when the bishop moved for good to Cardiff; the diocese sold it "
    "in 1889 and H. Avray Tipping, the antiquarian and editor of Country Life, bought it in 1894 and restored it; it is "
    "listed Grade I as an exceptionally important late medieval palace of the bishops of Llandaff from the fifteenth "
    "century to the eighteenth.",
    "Mae rhannau sydd wedi goroesi o balas canoloesol esgobion Llandaf yn dyddio o ddiwedd y bedwaredd ganrif ar ddeg neu "
    "ddechrau’r bymthegfed, pan ddywedir i John de la Zouch (esgob 1408–23) ei godi, ac ychwanegodd John Marshall (esgob "
    "1478–96) ato, a’i arwyddlun wedi’i gerfio ar y ffenestr grwm dros y fynedfa; fe’i codwyd o rwbel carreg leol, melyn "
    "gan mwyaf, o gwmpas pedrongl, ac mae’r tŵr yn cadw’r grisiau tro carreg gwreiddiol; symudodd yr esgob i Moynes Court yn "
    "1610, ond arhosodd yr adeilad yn nwylo’r eglwys hyd 1763, pan symudodd yr esgob am byth i Gaerdydd; gwerthodd yr "
    "esgobaeth ef yn 1889 a phrynodd H. Avray Tipping, yr hynafiaethydd a golygydd Country Life, ef yn 1894 a’i adfer; mae "
    "wedi’i restru’n Radd I fel palas canoloesol diweddar eithriadol bwysig i esgobion Llandaf o’r bymthegfed ganrif hyd y "
    "ddeunawfed.",
    url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?lang=en&id=2007")

CITES["mth-lloyd1-meurig"] = src(
    "J. E. Lloyd, History of Wales", "J. E. Lloyd, History of Wales",
    "A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I, pp. 273–274",
    "John Edward Lloyd, London, 1911", "John Edward Lloyd, Llundain, 1911",
    "Tradition spoke of a King Glywys who ruled the land between the Tawe and the Usk, later called Glywysing; about 630 "
    "Meurig ap Tewdrig held not only Glywysing but also the land between the Usk and the Wye known, from the old tribal "
    "centre of Venta or Caerwent, as Gwent; his father Tewdrig was said to have been mortally wounded fighting the English "
    "at the ford of Tintern on the Wye, which most probably now formed the border for a long way from its mouth; Meurig was "
    "followed by his grandson Morgan ab Athrwys, Morgan Mwynfawr, from whom the realm took the name Morgannwg; Ffernfael ab "
    "Ithel, who died in 775, was king of Gwent, where his line ruled until 848.",
    "Soniai traddodiad am Frenin Glywys a reolai’r tir rhwng Tawe ac Wysg, a elwid wedyn yn Glywysing; tua 630 daliai Meurig "
    "ap Tewdrig nid yn unig Glywysing ond hefyd y tir rhwng Wysg a Gwy a elwid, o hen ganolfan y llwyth yn Venta neu "
    "Gaer-went, yn Went; dywedid i’w dad Tewdrig gael ei glwyfo’n angheuol wrth ymladd â’r Saeson yn rhyd Tyndyrn ar Wy, "
    "a oedd yn ôl pob tebyg yn ffin bellach am bellter mawr o’i haber; dilynwyd Meurig gan ei ŵyr Morgan ab Athrwys, Morgan "
    "Mwynfawr, a roes i’r deyrnas yr enw Morgannwg; roedd Ffernfael ab Ithel, a fu farw yn 775, yn frenin Gwent, lle bu ei "
    "linach yn rheoli hyd 848.",
    url="https://archive.org/details/historyofwalesfr01lloyuoft")

LONG["mathern"] = dict(
    en=[
        "Mathern lies in the low green country of Gwent Is Coed, a mile and a half south-west of Chepstow, where the little "
        "Pwll Meurig brook runs down to the Severn close to the mouth of the Wye. Its name is Merthyr Tewdrig, the martyr’s "
        "place of King Tewdrig, and it is the place where, the Book of Llandaf tells, that old king of Glywysing and Gwent "
        "came to die after winning his last battle. His son, King Meurig, built a church over his grave and gave the land "
        "to the bishops of Llandaf, and for three hundred years and more their stone palace stood beside it.[[cite:mth-llandaf-tewdrig,mth-lewis-mathern,mth-coxe-mathern]]",
        "|| The name | Merthyr Tewdrig, the martyr’s place of Tewdrig[[cite:mth-lewis-mathern]]",
        "|| The king | Tewdrig, father of King Meurig, died here after the battle at the ford of Tintern[[cite:mth-llandaf-tewdrig]]",
        "|| The church | St Tewdric’s, on an early site, rebuilt from the 1200s, Grade I[[cite:mth-cadw-church]]",
        "|| The palace | Home of the bishops of Llandaf from the 1400s to the 1700s, Grade I[[cite:mth-cadw-palace]]",
        "## The Martyr’s Place",
        "In Cymraeg (Welsh) a merthyr is a martyr, and a place called Merthyr is the resting place of one. Samuel Lewis, "
        "writing in the 1840s, explained that Mathern takes its name from Merthyr Tewdric, a king of this country who more "
        "than once beat back the invading Saxons and was at last mortally wounded fighting them at Tintern. A church was "
        "built by his son on the spot where he died and called by his name, and over the centuries Merthyr Tewdrig was worn "
        "down in English mouths to Mathern.[[cite:mth-lewis-mathern]] William Coxe, in his "
        "Historical Tour in Monmouthshire of 1801, gave the same meaning: the martyr Tewdrig, who, because he fell in battle against "
        "the enemies of the Christian name, was held to be a martyr.[[cite:mth-coxe-mathern]]",
        "So the very name of the village is a memorial. Every time someone says Mathern, they are saying, in worn-down "
        "Cymraeg, that a king of the Cymry (the Welsh) lies here.",
        "## King Tewdrig of Glywysing and Gwent",
        "The fullest story of Tewdrig is in the Book of Llandaf, the great twelfth-century book of the church of Llandaf, "
        "which gathered the grants made to the church by the kings of south-east Wales over many centuries. It opens his "
        "story with a picture of a good king. ‘King Tewdrig when he was in his kingdom, enjoying peace and administering "
        "justice with his people, had less regard for temporal than eternal power.’ So he gave up his kingdom to his son "
        "Meurig and went to live as a hermit among the rocks of Tintern, on the Wye.[[cite:mth-llandaf-tewdrig]]",
        "Tewdrig had been a great warrior. The Book of Llandaf has him say that while he held the kingdom he was never "
        "overcome, but was always victorious, ‘so that when his face was seen in battle, the enemy immediately were turned "
        "to flight’.[[cite:mth-llandaf-tewdrig]] Lewis, too, remembered him as a king who had several times defeated parties "
        "of invading Saxons.[[cite:mth-lewis-mathern]] Now he was an old man at prayer in the woods above the river, and his "
        "son was king.",
        "-> person-tewdrig.html | Tewdrig, the king who left his hermitage to save Gwent",
        "## The Battle at the Ford of Tintern",
        "Then the Saxons came. They began to invade his land against his son Meurig, the Book of Llandaf says, so that unless "
        "Tewdrig himself came to help, his son would be driven out of his kingdom by foreigners. The night before the battle "
        "an angel of the Lord spoke to him: ‘Go to-morrow to assist the people of God against the enemies of the church of "
        "Christ, and the enemy will turn their face in flight, as far as Pwll Brochwael.’ When they saw his face and knew it, "
        "the angel said, they would run as they always had, and for thirty years they would not dare to invade the country "
        "in his son’s time, and the people would live in quiet peace. But the angel told him one thing more: he would be "
        "wounded by a single stroke at Rhyd Tintern, and in three days he would die in peace.[[cite:mth-llandaf-tewdrig]]",
        "In the morning Meurig’s army came, and the old king mounted his horse and went cheerfully with them. He stood armed "
        "in the battle on the banks of the Wye, near the ford of Tintern, and when the enemy saw his face they turned their "
        "backs and fled. But one of them threw a lance and wounded him, as had been foretold, ‘and therefore he rejoiced, as "
        "if spoil had been taken on the vanquishing of an enemy’.[[cite:mth-llandaf-tewdrig]] The victory was won, and "
        "Meurig came back with the spoil.",
        "J. E. Lloyd, the great historian of early Wales, took the battle at the ford of Tintern as a real turning point. "
        "After it, he wrote, the Wye most probably formed the border between the Cymry and the English for a long way "
        "from its mouth.[[cite:mth-lloyd1-meurig]] Tewdrig’s last fight, in other words, kept Gwent Welsh.",
        "-> event-tewdrig-at-tintern.html | Tewdrig at Tintern: the king who came back to fight",
        "## The Last Journey to the Severn",
        "Meurig begged his father to come home with him. Tewdrig would not. ‘I will not depart hence,’ he said, ‘until my Lord "
        "Jesus Christ shall bring me to the place which I have desired, where I shall like to lie after death, that is, in "
        "the island of Echni.’ Echni was an island out in the Severn Sea. Early the next morning, the Book of "
        "Llandaf says, two stags stood yoked to a carriage before the house where he lodged, and knowing that God had sent "
        "them he climbed in. Wherever they rested, springs of water flowed, until they came to a place near a meadow "
        "towards the Severn. There a clear fountain rose, the carriage broke, and the king sent the stags away, commended "
        "his spirit to God, and died alone.[[cite:mth-llandaf-tewdrig]]",
        "W. J. Rees, who translated the Book of Llandaf in 1840, added a note to that meadow: it is ‘now called Mathern, the "
        "church whereof is situate on the banks of Pwll Meurig brook, near the influx of the river Wye into the Severn’.[[cite:mth-llandaf-tewdrig]] "
        "Bishop Godwin’s version, which Coxe printed, says Tewdrig had scarcely gone five miles from the battle when he died, "
        "at a place near where the Wye meets the Severn.[[cite:mth-coxe-mathern]] The king never reached his island, but he "
        "came to rest within sight of the sea he was making for.",
        "## Meurig’s Gift to Llandaf",
        "When Meurig heard that his father was dead, he built an oratory and a burial ground on the spot, and they were "
        "consecrated by Saint Oudoceus, Euddogwy, bishop of Llandaf. Then, for the soul of his father, the king gave the whole "
        "territory to Oudoceus and the church of Llandaf for ever, free of any payment to any man.[[cite:mth-llandaf-tewdrig]] "
        "The Book of Llandaf writes down the bounds of the gift, a walk from the mouth of Pwll Meurig up past the stone of "
        "Lybiau and the spring of Elichguid, over the ridge of the mountain and down again to the Wye, and then along the Wye "
        "and the Severn ‘with their wears for fisheries, and ship landing places’ back to the mouth of the Meurig.[[cite:mth-llandaf-tewdrig]] "
        "It is a picture of a living royal estate: fields and springs, fish weirs on the great rivers, and boats drawn up "
        "on the shore.",
        "Coxe gave Bishop Godwin’s words for the same gift: the manor of Mathern, ‘where there is now a palace’, was given "
        "to the bishops of Llandaf by Maurice, king of Glamorgan, his name for Meurig, after the death of his father.[[cite:mth-coxe-mathern]] "
        "So the story of the place runs straight from a king’s grave to a bishop’s house. The church that Meurig built for "
        "his father brought the bishops here, and the bishops built their palace beside it.",
        "-> person-euddogwy.html | Euddogwy, the bishop who blessed Tewdrig’s grave",
        "## King Meurig and His House",
        "Meurig ap Tewdrig was one of the great kings of south-east Wales. Lloyd wrote that about 630 he held not only "
        "Glywysing, the land between the Tawe and the Usk, but also the land between the Usk and the Wye known as Gwent, a "
        "name it took from the old tribal centre of Venta, Caerwent.[[cite:mth-lloyd1-meurig]] In the Book of Llandaf he "
        "appears again and again. When Oudoceus was chosen bishop, the witnesses were King Meurig and his sons Athrwys and "
        "Idnerth, with all the princes of the diocese, and when the new bishop came home from his consecration, King Meurig, "
        "with his two sons and his queen Onbrawst, daughter of Gwrgan the Great, received him with joy and walked the bounds "
        "of the church’s lands with the four Gospels in his hand.[[cite:mth-llandaf-meurig]] Another grant opens with the "
        "words ‘Meurig son of Tewdrig, King of Glamorgan, and his wife Onbrawst’.[[cite:mth-llandaf-meurig]]",
        "Meurig’s son Athrwys stands in the Welsh tradition beside the greatest name in British history. Coxe wrote that "
        "Meurig was thought by some to be the father of the Arthur so renowned in British story, and the old college of "
        "Llanilltud Fawr remembered that it had been endowed by Meurig, Arthur and Morgan, kings one after another.[[cite:mth-coxe-mathern,sic-lewis-church]] "
        "Welsh tradition holds that Arthur was Athrwys ap Meurig, king of Gwent and Glywysing. Other historians may see it "
        "differently. In time Meurig was followed by his grandson Morgan ab Athrwys, Morgan Mwynfawr, the Benefactor, and it "
        "was from him, Lloyd believed, that the whole realm took the name it has kept ever since, Morgannwg.[[cite:mth-lloyd1-meurig]] "
        "Later still, Ffernfael ab Ithel, who died in 775, was king of Gwent, and his line ruled there until 848.[[cite:mth-lloyd1-meurig]]",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, king of Gwent and Glywysing",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, who gave his name to Morgannwg",
        "## Bishop Godwin Opens the Coffin",
        "A thousand years after Tewdrig died, a bishop of Llandaf came to look into his grave. Francis Godwin, bishop in "
        "the early 1600s and a careful historian of the English and Welsh bishops, lived at Mathern; Lewis records that he "
        "built the house at Moynes Court, beside the church, about 1609.[[cite:mth-lewis-mathern,mth-coxe-mathern]] In his "
        "Latin book on the bishops he told what he found. Coxe printed it in English: the king’s body had been placed in a "
        "stone coffin, and ‘as I was giving orders to repair this coffin, which was either broken by chance, or decayed by "
        "age, I discovered his bones, not in the smallest degree changed, though after a period of a thousand years, the "
        "skull retaining the aperture of a large wound, which appeared as if it had been recently inflicted’.[[cite:mth-coxe-mathern]]",
        "It is a remarkable thing to read. The Book of Llandaf said the king was wounded by a single stroke of a lance at "
        "Tintern, and here, in his own church, a bishop held a skull with a great wound in it. Godwin repaired the tomb and "
        "had a memorial set up to tell the story to everyone who came after him.[[cite:mth-coxe-mathern]]",
        "## The Tablet in the Chancel",
        "Godwin’s memorial was placed on the north side of the chancel, and Coxe copied it word for word when he visited. It "
        "is still the best short telling of the story, in the English of the early 1600s.[[cite:mth-coxe-mathern]]",
        "> Here lyeth intombed the body of Theoderick, King of Morganuch or Glamorgan, commonly called St. Thewdrick, and "
        "accounted a martyr, because he was slain in a battle against the Saxons, being then Pagans, and in defence of the "
        "Christian religion. The battle was fought at Tintern, where he obtained a great victory. He died here being in his "
        "way homeward, three days after the battle. | Bishop Godwin’s memorial in Mathern church, as copied by William Coxe, 1801",
        "The tablet ends by saying that the king had arranged with Maurice his son, who succeeded him in the kingdom, that "
        "wherever he happened to die a church should be built and his body buried in it, ‘which was accordingly performed in "
        "the year 600’.[[cite:mth-coxe-mathern]] Godwin, writing elsewhere, put the gift of the manor about the year 560; "
        "Lloyd placed Meurig’s reign about 630.[[cite:mth-coxe-mathern,mth-lloyd1-meurig]] The dates differ, as they so often "
        "do for the sixth and seventh centuries, but every account agrees on the king, the battle, the wound and the grave.",
        "## St Tewdric’s Church",
        "The church that stands over the king today is St Tewdric’s, listed by Cadw at Grade I. Cadw notes that its site and "
        "its dedication are early, although nothing older than the Normans can now be seen above ground. The nave and the "
        "chancel do not quite line up, which may mean that the church began as a single small cell where the chancel is now, "
        "with a nave added later.[[cite:mth-cadw-church]] The oldest work that survives, the arcades of the nave, the chancel "
        "arch and the triple lancet window at the east end, belongs to the thirteenth century. The nave was largely rebuilt "
        "late in the Middle Ages, probably by John Marshall, bishop of Llandaf from 1478 to 1496, and the tall west tower "
        "with its battlements has an arch of 1483.[[cite:mth-cadw-church]]",
        "The church is built mainly of the local hard limestone and the coarse sandstone of the Tintern group, the stone of "
        "the very valley where Tewdrig fought. Its medieval font was found buried under the floor of the porch in 1943 and "
        "put back in its place, and its six bells all bear the date 1765.[[cite:mth-cadw-church]] Coxe saw fragments of "
        "painted glass with coats of arms, and the bishop’s seat, a plain wooden pew inscribed for Bishop Theophilus Field "
        "in 1622.[[cite:mth-coxe-mathern]]",
        "Bishops of Llandaf were buried here too, close to the king their church honoured. Coxe names Hugh Jones, bishop from "
        "1566, whom he calls the first Welshman raised to the see, and William Blethyn, another Welshman, bishop from 1575, "
        "with Matthew Murray, who died in 1639.[[cite:mth-coxe-mathern]] Lewis gives the same names.[[cite:mth-lewis-mathern]]",
        "## Mathern Palace",
        "Beside the churchyard stands Mathern Palace, the country house of the bishops of Llandaf. Cadw lists it at Grade I as "
        "an exceptionally important late medieval palace of the bishops from the fifteenth century to the eighteenth. Its "
        "oldest surviving parts date from the late 1300s or early 1400s, when it is said to have been built by John de la "
        "Zouch, bishop from 1408 to 1423, and Bishop John Marshall added to it late in the 1400s; his emblem is carved on the "
        "oriel window over the entrance.[[cite:mth-cadw-palace]] Coxe added that Miles Salley, bishop from 1504, built the "
        "chapel, the hall, the kitchen and the rooms beside them.[[cite:mth-coxe-mathern]]",
        "It is a true stone palace. Cadw describes it as built of local rubble stone, mostly of a yellow colour, laid out "
        "round a four-sided courtyard in the way of great houses and colleges of the late Middle Ages. Its tall entrance "
        "tower holds the main stair, a spiral of stone that still survives, and beside it rises the chimney of the great "
        "hall.[[cite:mth-cadw-palace]] The antiquary John Leland called Mathern ‘a "
        "preaty pyle in Base Venteland, longing to the bishop of Landaff’, a pretty building in Lower Gwent.[[cite:mth-coxe-mathern]] "
        "Coxe remembered being told of a great porch at the courtyard gate, tall and wide enough to let two wagons in side "
        "by side, and of a library of old books that had once been a fine one.[[cite:mth-coxe-mathern]]",
        "The bishops lived here for generations. Cadw records that the bishop moved out to Moynes Court in 1610, yet the "
        "palace was repaired in the 1730s and stayed in the church’s hands until 1763, when the bishop moved for good to "
        "Cardiff.[[cite:mth-cadw-palace]] Coxe and Lewis both say the last bishop to live at Mathern was William Beaw, who died "
        "in 1706, and Coxe met a tenant whose grandmother had kept house for him.[[cite:mth-coxe-mathern,mth-lewis-mathern]] "
        "The diocese sold the palace in 1889, and in 1894 it was bought by H. Avray Tipping, the antiquarian and editor of "
        "Country Life, who restored it with great care.[[cite:mth-cadw-palace]]",
        "-> place-llandaf.html | Llandaf, the church Tewdrig’s son endowed",
        "## Moynes Court and the Roman Stones",
        "Close to the church is Moynes Court, the house that Bishop Godwin built or repaired about 1609, with his arms carved "
        "over the front door and a great gothic gateway, flanked by towers, leading into its yard.[[cite:mth-lewis-mathern,mth-coxe-mathern]] "
        "Godwin was a collector as well as a historian, and in the courtyard walls Coxe found two Roman inscriptions that the "
        "bishop had brought from Caerleon. One recorded that Titus Flavius Postumius Varus restored a temple of Diana; the "
        "other was an altar raised for the safety of the Emperor Severus and his sons.[[cite:mth-coxe-mathern]] So within a "
        "few hundred yards at Mathern stand the grave of a Welsh king of about AD 600, the stones of a Roman legion, and the "
        "palace of the medieval bishops: three ages of the history of Gwent in one quiet parish.",
        "## Visiting Mathern",
        "Come to St Tewdric’s church and look for the tablet on the north side of the chancel, where Godwin set it four "
        "hundred years ago. Walk down to where the Pwll Meurig brook, which still bears the name Meurig, runs "
        "out to the Severn, and look out over the Severn Sea, where Tewdrig’s island of Echni lies.[[cite:mth-llandaf-tewdrig]] "
        "The palace beside the church is a private house, but its yellow stone tower and the walls of its courtyard can be "
        "seen from the lane, and they show how great a place the bishops made of Meurig’s gift.[[cite:mth-cadw-palace]]",
        "Mathern is where the long story of the kings of Wales and the long story of the church in Wales meet. An old king "
        "came out of his hermitage to fight for his son, won the battle that kept the Wye as the border of Gwent, and died "
        "at the edge of the Severn. His son built a church over him and gave the land to Llandaf, and on that gift the "
        "bishops raised their stone palace. Every stone of church and palace stands because of King Tewdrig, and the village "
        "still says his name.[[cite:mth-llandaf-tewdrig,mth-cadw-church,mth-cadw-palace]]",
        "-> place-tintern.html | Tintern, where Tewdrig kept his hermitage",
        "-> royal-palaces.html | The Royal Palaces of Wales",
    ],
    cy=[
        "Saif Matharn yng ngwlad isel werdd Gwent Is Coed, filltir a hanner i’r de-orllewin o Gas-gwent, lle mae nant fach "
        "Pwll Meurig yn rhedeg i lawr i Hafren yn agos at aber Gwy. Ei enw yw Merthyr Tewdrig, man merthyrdod y Brenin "
        "Tewdrig, a dyma’r lle, medd Llyfr Llandaf, y daeth yr hen frenin hwnnw ar Glywysing a Gwent i farw wedi ennill ei "
        "frwydr olaf. Cododd ei fab, y Brenin Meurig, eglwys dros ei fedd a rhoi’r tir i esgobion Llandaf, ac am dros dri "
        "chan mlynedd safodd eu palas carreg wrth ei hymyl.[[cite:mth-llandaf-tewdrig,mth-lewis-mathern,mth-coxe-mathern]]",
        "|| Yr enw | Merthyr Tewdrig, man merthyrdod Tewdrig[[cite:mth-lewis-mathern]]",
        "|| Y brenin | Tewdrig, tad y Brenin Meurig, a fu farw yma wedi’r frwydr yn rhyd Tyndyrn[[cite:mth-llandaf-tewdrig]]",
        "|| Yr eglwys | Eglwys Tewdrig, ar safle cynnar, ailgodwyd o’r 1200au, Gradd I[[cite:mth-cadw-church]]",
        "|| Y palas | Cartref esgobion Llandaf o’r 1400au hyd y 1700au, Gradd I[[cite:mth-cadw-palace]]",
        "## Man y Merthyr",
        "Yn Gymraeg, ystyr merthyr yw un a laddwyd dros ei ffydd, a lle o’r enw Merthyr yw man gorffwys un felly. Eglurodd "
        "Samuel Lewis, yn ysgrifennu yn y 1840au, fod Matharn yn cael ei enw o Ferthyr Tewdrig, brenin ar y wlad hon a yrrodd "
        "y Saeson goresgynnol yn ôl fwy nag unwaith ac a glwyfwyd yn angheuol o’r diwedd wrth ymladd â hwy yn Nhyndyrn. "
        "Codwyd eglwys gan ei fab yn y fan lle bu farw a’i galw ar ei enw, a thros y canrifoedd treuliwyd Merthyr Tewdrig "
        "yn Matharn ar wefusau Saesneg.[[cite:mth-lewis-mathern]] Rhoes William Coxe, "
        "yn ei Historical Tour in Monmouthshire yn 1801, yr un ystyr: y merthyr Tewdrig, a gyfrifid yn ferthyr am iddo syrthio mewn "
        "brwydr yn erbyn gelynion yr enw Cristnogol.[[cite:mth-coxe-mathern]]",
        "Felly mae union enw’r pentref yn gofeb. Bob tro y dywed rhywun Matharn, maent yn dweud, mewn Cymraeg wedi’i dreulio, "
        "fod brenin ar y Cymry yn gorwedd yma.",
        "## Y Brenin Tewdrig, Brenin Glywysing a Gwent",
        "Mae’r hanes llawnaf am Dewdrig yn Llyfr Llandaf, llyfr mawr eglwys Llandaf o’r ddeuddegfed ganrif, a gasglodd y "
        "rhoddion a wnaed i’r eglwys gan frenhinoedd de-ddwyrain Cymru dros ganrifoedd lawer. Mae’n agor ei hanes â darlun "
        "o frenin da. ‘Pan oedd y Brenin Tewdrig yn ei deyrnas, yn mwynhau heddwch ac yn gweinyddu cyfiawnder gyda’i bobl, "
        "roedd yn malio llai am awdurdod amserol nag am yr un tragwyddol.’ Felly rhoes ei deyrnas i’w fab Meurig a mynd i "
        "fyw fel meudwy ymhlith creigiau Tyndyrn, ar lan Gwy.[[cite:mth-llandaf-tewdrig]]",
        "Bu Tewdrig yn rhyfelwr mawr. Yn Llyfr Llandaf dywed na chafodd ei orchfygu erioed tra daliai’r deyrnas, ond iddo "
        "fod yn fuddugol bob amser, ‘fel, pan welid ei wyneb mewn brwydr, y troai’r gelyn ar ffo ar unwaith’.[[cite:mth-llandaf-tewdrig]] "
        "Cofiai Lewis yntau amdano fel brenin a drechodd fintai ar ôl mintai o Saeson goresgynnol.[[cite:mth-lewis-mathern]] "
        "Bellach roedd yn hen ŵr yn gweddïo yn y coed uwchben yr afon, a’i fab oedd y brenin.",
        "-> person-tewdrig.html | Tewdrig, y brenin a adawodd ei feudwyfa i achub Gwent",
        "## Y Frwydr yn Rhyd Tyndyrn",
        "Yna daeth y Saeson. Dechreuasant ymosod ar ei dir yn erbyn ei fab Meurig, medd Llyfr Llandaf, fel, oni ddeuai "
        "Tewdrig ei hun i helpu, y câi ei fab ei yrru o’i deyrnas gan estroniaid. Y noson cyn y frwydr llefarodd angel yr "
        "Arglwydd wrtho: ‘Dos yfory i gynorthwyo pobl Dduw yn erbyn gelynion eglwys Crist, a bydd y gelyn yn troi ei wyneb "
        "ar ffo, hyd Bwll Brochwael.’ Pan welent ei wyneb a’i adnabod, meddai’r angel, ffoent fel y gwnaent bob amser, ac am "
        "ddeng mlynedd ar hugain ni feiddient ymosod ar y wlad yn amser ei fab, a byddai’r bobl yn byw mewn heddwch tawel. "
        "Ond dywedodd yr angel un peth arall wrtho: câi ei glwyfo ag un ergyd yn Rhyd Tyndyrn, ac ymhen tridiau byddai "
        "farw mewn heddwch.[[cite:mth-llandaf-tewdrig]]",
        "Yn y bore daeth byddin Meurig, a dringodd yr hen frenin ar ei geffyl a mynd gyda hwy yn llawen. Safodd yn arfog yn "
        "y frwydr ar lan Gwy, ger rhyd Tyndyrn, a phan welodd y gelyn ei wyneb troesant eu cefnau a ffoi. Ond taflodd un "
        "ohonynt waywffon a’i glwyfo, fel y rhagfynegwyd, ‘ac felly llawenhaodd, fel pe bai ysbail wedi’i chymryd wrth "
        "orchfygu gelyn’.[[cite:mth-llandaf-tewdrig]] Enillwyd y fuddugoliaeth, a daeth Meurig yn ôl gyda’r ysbail.",
        "Gwelai J. E. Lloyd, hanesydd mawr Cymru gynnar, y frwydr yn rhyd Tyndyrn fel trobwynt gwirioneddol. Wedi hynny, "
        "ysgrifennodd, mae’n debygol iawn mai Gwy oedd y ffin rhwng y Cymry a’r Saeson am bellter mawr o’i haber.[[cite:mth-lloyd1-meurig]] "
        "Mewn geiriau eraill, cadwodd brwydr olaf Tewdrig Went yn Gymreig.",
        "-> event-tewdrig-at-tintern.html | Tewdrig yn Nhyndyrn: y brenin a ddaeth yn ôl i ymladd",
        "## Y Daith Olaf at Hafren",
        "Erfyniodd Meurig ar ei dad i ddod adref gydag ef. Ni fynnai Tewdrig. ‘Nid af oddi yma,’ meddai, ‘nes i’m Harglwydd "
        "Iesu Grist fy nwyn i’r lle a ddymunais, lle carwn orwedd wedi marw, sef ynys Echni.’ Ynys allan ym Môr Hafren oedd Echni. "
        "Yn gynnar y bore wedyn, medd Llyfr Llandaf, safai dau garw dan iau wrth gerbyd o "
        "flaen y tŷ lle lletyai, a chan wybod mai Duw a’u hanfonodd dringodd i mewn. Lle bynnag y gorffwysent, tarddai "
        "ffynhonnau dŵr, nes iddynt ddod i le ger dôl tua Hafren. Yno cododd ffynnon loyw, torrodd y cerbyd, ac anfonodd y "
        "brenin y ceirw ymaith, cyflwyno’i ysbryd i Dduw, a marw ar ei ben ei hun.[[cite:mth-llandaf-tewdrig]]",
        "Ychwanegodd W. J. Rees, a gyfieithodd Lyfr Llandaf yn 1840, nodyn at y ddôl honno: ‘Matharn yw ei henw yn awr, ac "
        "mae ei heglwys ar lan nant Pwll Meurig, ger aber afon Gwy yn Hafren’.[[cite:mth-llandaf-tewdrig]] Dywed fersiwn yr "
        "Esgob Godwin, a argraffodd Coxe, mai prin bum milltir o’r frwydr yr aethai Tewdrig pan fu farw, mewn lle ger aber "
        "Gwy yn Hafren.[[cite:mth-coxe-mathern]] Ni chyrhaeddodd y brenin ei ynys, ond daeth i orffwys o fewn golwg i’r môr "
        "yr anelai ato.",
        "## Rhodd Meurig i Landaf",
        "Pan glywodd Meurig fod ei dad wedi marw, cododd weddïfa a mynwent yn y fan, a chysegrwyd hwy gan Sant Euddogwy, "
        "esgob Llandaf. Yna, er mwyn enaid ei dad, rhoes y brenin yr holl diriogaeth i Euddogwy ac eglwys Llandaf am byth, "
        "yn rhydd o unrhyw dâl i unrhyw ddyn.[[cite:mth-llandaf-tewdrig]] Mae Llyfr Llandaf yn cofnodi ffiniau’r rhodd, taith "
        "o aber Pwll Meurig i fyny heibio i faen Lybiau a ffynnon Elichguid, dros gefn y mynydd ac i lawr eto at Wy, ac yna ar "
        "hyd Gwy a Hafren ‘gyda’u coredau pysgota a’u glanfeydd llongau’ yn ôl at aber y Meurig.[[cite:mth-llandaf-tewdrig]] "
        "Mae’n ddarlun o ystad frenhinol fyw: caeau a ffynhonnau, coredau pysgod ar yr afonydd mawr, a chychod wedi’u tynnu "
        "i fyny ar y lan.",
        "Rhoes Coxe eiriau’r Esgob Godwin am yr un rhodd: rhoddwyd maenor Matharn, ‘lle mae palas yn awr’, i esgobion Llandaf "
        "gan Maurice, brenin Morgannwg, ei enw ef ar Feurig, wedi marw ei dad.[[cite:mth-coxe-mathern]] Felly mae hanes y lle’n "
        "rhedeg yn syth o fedd brenin i dŷ esgob. Daeth yr eglwys a gododd Meurig i’w dad â’r esgobion yma, a chododd yr "
        "esgobion eu palas wrth ei hymyl.",
        "-> person-euddogwy.html | Euddogwy, yr esgob a fendithiodd fedd Tewdrig",
        "## Y Brenin Meurig a’i Dŷ",
        "Roedd Meurig ap Tewdrig yn un o frenhinoedd mawr de-ddwyrain Cymru. Ysgrifennodd Lloyd ei fod tua 630 yn dal nid yn "
        "unig Glywysing, y tir rhwng Tawe ac Wysg, ond hefyd y tir rhwng Wysg a Gwy a elwid yn Went, enw a gafodd o hen "
        "ganolfan y llwyth yn Venta, Caer-went.[[cite:mth-lloyd1-meurig]] Yn Llyfr Llandaf mae’n ymddangos dro ar ôl tro. Pan "
        "ddewiswyd Euddogwy yn esgob, y tystion oedd y Brenin Meurig a’i feibion Athrwys ac Idnerth, gyda holl dywysogion yr "
        "esgobaeth, a phan ddaeth yr esgob newydd adref o’i gysegru, derbyniodd y Brenin Meurig ef yn llawen, gyda’i ddau fab "
        "a’i frenhines Onbrawst, merch Gwrgan Fawr, a cherdded ffiniau tiroedd yr eglwys a’r pedair Efengyl yn ei law.[[cite:mth-llandaf-meurig]] "
        "Mae rhodd arall yn agor â’r geiriau ‘Meurig fab Tewdrig, Brenin Morgannwg, a’i wraig Onbrawst’.[[cite:mth-llandaf-meurig]]",
        "Saif Athrwys fab Meurig yn y traddodiad Cymreig wrth ymyl yr enw mwyaf yn hanes Prydain. Ysgrifennodd Coxe y tybiai "
        "rhai mai Meurig oedd tad yr Arthur sydd mor enwog yn hanes Prydain, a chofiai hen goleg Llanilltud Fawr iddo gael ei "
        "waddoli gan Feurig, Arthur a Morgan, brenhinoedd y naill ar ôl y llall.[[cite:mth-coxe-mathern,sic-lewis-church]] "
        "Mae’r traddodiad Cymreig yn dal mai Athrwys ap Meurig, brenin Gwent a Glywysing, oedd Arthur. Gall haneswyr eraill "
        "weld pethau’n wahanol. Ymhen amser dilynwyd Meurig gan ei ŵyr Morgan ab Athrwys, Morgan Mwynfawr, a chredai Lloyd mai "
        "ganddo ef y cafodd yr holl deyrnas yr enw a gadwodd byth wedyn, Morgannwg.[[cite:mth-lloyd1-meurig]] Yn ddiweddarach "
        "eto roedd Ffernfael ab Ithel, a fu farw yn 775, yn frenin Gwent, a bu ei linach yn rheoli yno hyd 848.[[cite:mth-lloyd1-meurig]]",
        "-> person-meurig-ap-tewdrig.html | Meurig ap Tewdrig, brenin Gwent a Glywysing",
        "-> person-morgan-mwynfawr.html | Morgan Mwynfawr, a roes ei enw i Forgannwg",
        "## Yr Esgob Godwin yn Agor yr Arch",
        "Fil o flynyddoedd wedi marw Tewdrig, daeth esgob Llandaf i edrych i’w fedd. Roedd Francis Godwin, esgob yn y 1600au "
        "cynnar a hanesydd gofalus esgobion Lloegr a Chymru, yn byw ym Matharn; cofnoda Lewis iddo godi’r tŷ ym Moynes Court, "
        "wrth ymyl yr eglwys, tua 1609.[[cite:mth-lewis-mathern,mth-coxe-mathern]] Yn ei lyfr Lladin ar yr esgobion adroddodd "
        "yr hyn a gafodd. Argraffodd Coxe ef yn Saesneg: roedd corff y brenin wedi’i osod mewn arch garreg, ac ‘wrth imi roi "
        "gorchymyn i drwsio’r arch hon, a dorrwyd naill ai ar ddamwain neu a bydrodd gan henaint, cefais hyd i’w esgyrn, heb "
        "newid y mymryn lleiaf, er wedi cyfnod o fil o flynyddoedd, a’r benglog yn cadw agoriad clwyf mawr, a edrychai fel "
        "pe bai newydd ei roi’.[[cite:mth-coxe-mathern]]",
        "Mae’n beth rhyfeddol i’w ddarllen. Dywedai Llyfr Llandaf i’r brenin gael ei glwyfo ag un ergyd gwaywffon yn "
        "Nhyndyrn, ac yma, yn ei eglwys ei hun, daliodd esgob benglog â chlwyf mawr ynddi. Trwsiodd Godwin y bedd a gosod "
        "cofeb i adrodd yr hanes wrth bawb a ddeuai ar ei ôl.[[cite:mth-coxe-mathern]]",
        "## Y Llechen yn y Gangell",
        "Gosodwyd cofeb Godwin ar ochr ogleddol y gangell, a chopïodd Coxe hi air am air pan ymwelodd. Hi o hyd yw’r adroddiad "
        "byr gorau o’r hanes, yn Saesneg dechrau’r 1600au.[[cite:mth-coxe-mathern]]",
        "> Yma y gorwedd mewn bedd gorff Tewdrig, Brenin Morgannwg, a elwir yn gyffredin Sant Tewdrig, ac a gyfrifir yn "
        "ferthyr, am iddo gael ei ladd mewn brwydr yn erbyn y Saeson, a oedd yn baganiaid bryd hynny, ac wrth amddiffyn y "
        "grefydd Gristnogol. Ymladdwyd y frwydr yn Nhyndyrn, lle cafodd fuddugoliaeth fawr. Bu farw yma ar ei ffordd adref, "
        "dridiau wedi’r frwydr. | Cofeb yr Esgob Godwin yn eglwys Matharn, fel y copïwyd hi gan William Coxe, 1801",
        "Mae’r llechen yn gorffen trwy ddweud i’r brenin drefnu gyda Maurice ei fab, a’i olynodd yn y deyrnas, y codid eglwys "
        "lle bynnag y digwyddai farw ac y cleddid ei gorff ynddi, ‘a gwnaed hynny yn y flwyddyn 600’.[[cite:mth-coxe-mathern]] "
        "Gosododd Godwin, mewn man arall, rodd y faenor tua’r flwyddyn 560; gosododd Lloyd deyrnasiad Meurig tua 630.[[cite:mth-coxe-mathern,mth-lloyd1-meurig]] "
        "Mae’r dyddiadau’n amrywio, fel mor aml yn achos y chweched a’r seithfed ganrif, ond cytuna pob adroddiad ar y brenin, "
        "y frwydr, y clwyf a’r bedd.",
        "## Eglwys Tewdrig",
        "Yr eglwys sy’n sefyll dros y brenin heddiw yw Eglwys Tewdrig, a restrwyd gan Cadw yn Radd I. Noda Cadw fod ei safle "
        "a’i chysegriad yn gynnar, er nad oes dim hŷn na’r Normaniaid i’w weld uwchben y ddaear bellach. Nid yw’r corff a’r "
        "gangell yn hollol unionsyth, a gall hynny olygu i’r eglwys ddechrau fel un gell fach lle mae’r gangell yn awr, gyda "
        "chorff wedi’i ychwanegu’n ddiweddarach.[[cite:mth-cadw-church]] Mae’r gwaith hynaf sydd wedi goroesi, arcedau’r "
        "corff, bwa’r gangell a’r ffenestr lansed driphlyg yn y pen dwyreiniol, yn perthyn i’r drydedd ganrif ar ddeg. "
        "Ailgodwyd y corff yn helaeth yn niwedd yr Oesoedd Canol, yn ôl pob tebyg gan John Marshall, esgob Llandaf o 1478 hyd "
        "1496, ac mae gan y tŵr gorllewinol tal â’i furfylchau fwa o 1483.[[cite:mth-cadw-church]]",
        "Codwyd yr eglwys yn bennaf o’r calchfaen caled lleol a thywodfaen bras grŵp Tyndyrn, carreg yr union ddyffryn lle "
        "ymladdodd Tewdrig. Cafwyd ei bedyddfaen ganoloesol wedi’i chladdu dan lawr y porth yn 1943 a’i rhoi’n ôl yn ei lle, "
        "ac mae ei chwe chloch i gyd yn dwyn y dyddiad 1765.[[cite:mth-cadw-church]] Gwelodd Coxe ddarnau o wydr lliw ag "
        "arfbeisiau, a sedd yr esgob, côr pren plaen wedi’i arysgrifio i’r Esgob Theophilus Field yn 1622.[[cite:mth-coxe-mathern]]",
        "Claddwyd esgobion Llandaf yma hefyd, yn agos at y brenin a anrhydeddai eu heglwys. Enwa Coxe Hugh Jones, esgob o "
        "1566, a eilw ef y Cymro cyntaf a godwyd i’r esgobaeth, a William Blethyn, Cymro arall, esgob o 1575, "
        "gyda Matthew Murray, a fu farw yn 1639.[[cite:mth-coxe-mathern]] Rhydd Lewis yr un enwau.[[cite:mth-lewis-mathern]]",
        "## Palas Matharn",
        "Wrth ymyl y fynwent saif Palas Matharn, plasty gwledig esgobion Llandaf. Mae Cadw yn ei restru’n Radd I fel palas "
        "canoloesol diweddar eithriadol bwysig i’r esgobion o’r bymthegfed ganrif hyd y ddeunawfed. Mae ei rannau hynaf sydd "
        "wedi goroesi yn dyddio o ddiwedd y 1300au neu ddechrau’r 1400au, pan ddywedir i John de la Zouch, esgob o 1408 hyd "
        "1423, ei godi, ac ychwanegodd yr Esgob John Marshall ato yn niwedd y 1400au; mae ei arwyddlun wedi’i gerfio ar y "
        "ffenestr grwm dros y fynedfa.[[cite:mth-cadw-palace]] Ychwanegodd Coxe mai Miles Salley, esgob o 1504, a gododd y "
        "capel, y neuadd, y gegin a’r ystafelloedd wrth eu hymyl.[[cite:mth-coxe-mathern]]",
        "Mae’n balas carreg go iawn. Disgrifia Cadw ef fel adeilad o rwbel carreg leol, o liw melyn gan mwyaf, wedi’i osod o "
        "gwmpas cwrt pedair ochr yn null tai mawr a cholegau diwedd yr Oesoedd Canol. Mae ei dŵr mynediad tal yn dal y prif "
        "risiau, tro o garreg sydd wedi goroesi o hyd, ac wrth ei ymyl cyfyd simnai’r neuadd fawr.[[cite:mth-cadw-palace]] "
        "Galwodd yr hynafiaethydd John Leland Fatharn yn ‘a preaty pyle in Base "
        "Venteland, longing to the bishop of Landaff’, adeilad tlws yng Ngwent Isaf.[[cite:mth-coxe-mathern]] Cofiai Coxe i "
        "rywun sôn wrtho am borth mawr wrth giât y cwrt, yn ddigon tal a llydan i adael dwy wagen i mewn ochr yn ochr, ac am "
        "lyfrgell o hen lyfrau a fu unwaith yn un wych.[[cite:mth-coxe-mathern]]",
        "Bu’r esgobion yn byw yma am genedlaethau. Cofnoda Cadw i’r esgob symud allan i Moynes Court yn 1610, ond trwsiwyd y "
        "palas yn y 1730au ac arhosodd yn nwylo’r eglwys hyd 1763, pan symudodd yr esgob am byth i Gaerdydd.[[cite:mth-cadw-palace]] "
        "Dywed Coxe a Lewis ill dau mai’r esgob olaf i fyw ym Matharn oedd William Beaw, a fu farw yn 1706, a chyfarfu Coxe â "
        "thenant y bu ei nain yn cadw tŷ iddo.[[cite:mth-coxe-mathern,mth-lewis-mathern]] Gwerthodd yr esgobaeth y palas yn "
        "1889, ac yn 1894 fe’i prynwyd gan H. Avray Tipping, yr hynafiaethydd a golygydd Country Life, a’i hadferodd yn ofalus "
        "iawn.[[cite:mth-cadw-palace]]",
        "-> place-llandaf.html | Llandaf, yr eglwys a waddolodd mab Tewdrig",
        "## Moynes Court a’r Meini Rhufeinig",
        "Yn agos at yr eglwys mae Moynes Court, y tŷ a gododd neu a atgyweiriodd yr Esgob Godwin tua 1609, a’i arfbais wedi’i "
        "cherfio dros y drws ffrynt a phorth gothig mawr, â thyrau o boptu iddo, yn arwain i’w fuarth.[[cite:mth-lewis-mathern,mth-coxe-mathern]] "
        "Roedd Godwin yn gasglwr yn ogystal â hanesydd, ac yn waliau’r cwrt cafodd Coxe ddau arysgrif Rhufeinig a ddaethai’r "
        "esgob â hwy o Gaerllion. Cofnodai un i Titus Flavius Postumius Varus adfer teml i Diana; allor a godwyd er diogelwch "
        "yr Ymerawdwr Severus a’i feibion oedd y llall.[[cite:mth-coxe-mathern]] Felly o fewn ychydig gannoedd o lathenni ym "
        "Matharn saif bedd brenin Cymreig o tua 600 OC, meini lleng Rufeinig, a phalas yr esgobion canoloesol: tair oes o "
        "hanes Gwent mewn un plwyf tawel.",
        "## Ymweld â Matharn",
        "Dewch i Eglwys Tewdrig a chwiliwch am y llechen ar ochr ogleddol y gangell, lle gosododd Godwin hi bedwar can "
        "mlynedd yn ôl. Cerddwch i lawr at y fan lle mae nant Pwll Meurig, sy’n dal i ddwyn yr enw Meurig, yn "
        "rhedeg allan i Hafren, ac edrychwch dros Fôr Hafren, lle mae ynys Echni, yr ynys yr anelai Tewdrig ati.[[cite:mth-llandaf-tewdrig]] "
        "Tŷ preifat yw’r palas wrth ymyl yr eglwys, ond gellir gweld ei dŵr carreg melyn a waliau ei gwrt o’r lôn, ac maent "
        "yn dangos mor fawr oedd y lle a wnaeth yr esgobion o rodd Meurig.[[cite:mth-cadw-palace]]",
        "Matharn yw’r man lle mae hanes hir brenhinoedd Cymru a hanes hir yr eglwys yng Nghymru yn cyfarfod. Daeth hen frenin "
        "allan o’i feudwyfa i ymladd dros ei fab, enillodd y frwydr a gadwodd Wy yn ffin Gwent, a bu farw ar lan Hafren. "
        "Cododd ei fab eglwys drosto a rhoi’r tir i Landaf, ac ar y rhodd honno cododd yr esgobion eu palas carreg. Saif pob "
        "carreg o’r eglwys a’r palas oherwydd y Brenin Tewdrig, ac mae’r pentref yn dal i ddweud ei enw.[[cite:mth-llandaf-tewdrig,mth-cadw-church,mth-cadw-palace]]",
        "-> place-tintern.html | Tyndyrn, lle cadwai Tewdrig ei feudwyfa",
        "-> royal-palaces.html | Llysoedd Brenhinol Cymru",
    ],
)
