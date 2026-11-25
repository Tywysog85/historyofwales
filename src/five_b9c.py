"""Five-minute top-ups, batch b9c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_CPAT = ("Clwyd-Powys Archaeological Trust (now Heneb), Your Community: Flint",
         "Ymddiriedolaeth Archaeolegol Clwyd-Powys (Heneb bellach), Eich Cymuned: Y Fflint")
_c("f9c-cpat-flimed", ("CPAT", "CPAT"), "Flint: the medieval castle, town and countryside", _CPAT,
   ("The royal army from Chester had a foothold at Flint by 21 July 1277; castle and borough were begun by the autumn and "
    "land was allotted to incomers by spring 1278; the aims were military and commercial, by land and sea; the site lay "
    "midway between Chester and Rhuddlan, a day's journey from either; the name le Flynt came from the rocky headland, and "
    "documents also call it le Cayllou, from French caillou, a stone; after the war of 1282 the focus moved west, Flint got "
    "no stone town walls, became county town of the new shire of Flint in March 1284, and in 1301 was given to Edward of "
    "Caernarfon with the earldom of Chester.",
    "Roedd y fyddin frenhinol o Gaer yn y Fflint erbyn 21 Gorffennaf 1277; dechreuwyd y castell a'r fwrdeistref erbyn yr "
    "hydref a rhannwyd tir i newydd-ddyfodiaid erbyn gwanwyn 1278; daw'r enw le Flynt o'r penrhyn creigiog, ac weithiau "
    "le Cayllou, o'r Ffrangeg am garreg; daeth yn dref sirol y sir newydd ym mis Mawrth 1284, ac yn 1301 fe'i rhoddwyd i "
    "Edward o Gaernarfon gydag iarllaeth Caer."),
   "https://heneb.org.uk/archive/cpat/ycom/flint/flimed.htm")
_c("f9c-cpat-fli150", ("CPAT", "CPAT"), "Flint between 1500 and 1700", _CPAT,
   ("By the late 1530s Flint had no more than 35 men over sixteen but clung to its status as borough, county town and "
    "judicial centre on the Chester circuit; Shakespeare's Bolingbroke speaks of 'this castle's tatter'd battlements'; John "
    "Speed's drawing of 1607 shows about 100 buildings within the defences, with the town hall, church, market cross and "
    "stocks, and his plan was printed in 1610; a survey of 1618-24 found three towers in ruins and the Great Tower, then "
    "called the 'Thieves' Tower', letting in the rain; after the siege of 1646 Mytton slighted the castle in 1647 except "
    "the Great Tower, kept as a gaol; a county prison was built in the outer ward in 1785.",
    "Erbyn diwedd y 1530au nid oedd mwy na 35 o ddynion dros un ar bymtheg yn y Fflint, ond daliodd ei gafael ar ei statws "
    "yn fwrdeistref, yn dref sirol ac yn ganolfan farnwrol; mae llun John Speed (1607) yn dangos tua 100 o adeiladau; yn "
    "1618-24 roedd tri thŵr yn adfeilion; wedi 1647 cadwyd y Tŵr Mawr yn garchar; codwyd carchar sir yn y ward allanol yn 1785."),
   "https://heneb.org.uk/archive/cpat/ycom/flint/fli150.htm")
_c("f9c-cpat-fli170", ("CPAT", "CPAT"), "Industrial expansion of Flint between 1700 and 1950", _CPAT,
   ("From about 1700 lead and coal turned a small rural village into an industrial town; by the 1840s the lead smeltery "
    "gave way to an alkali works said to be 'one of the most extensive works of the kind in the world', employing many "
    "hundreds; the railway in the mid nineteenth century superseded shipping and ended Flint's short-lived name as a "
    "seaside resort; a German company made viscose rayon in a former paper mill from 1913; Courtaulds took it over in "
    "1917 as the Aber Works, took over the alkali works west of the castle in 1920 as the Castle Works, and brought wood "
    "pulp from its own forests in southern Africa, with water from the Halkyn lead-mine drainage tunnel.",
    "O tua 1700 trodd plwm a glo bentref bach gwledig yn dref ddiwydiannol; erbyn y 1840au daeth gwaith alcali, 'un o'r "
    "rhai mwyaf o'i fath yn y byd', yn lle'r gwaith toddi plwm; daeth y rheilffordd â diwedd ar y llongau ac ar y dref "
    "glan môr; o 1913 gwnaed reion fiscos yno, ac o 1917 cymerodd Courtaulds y gwaith, gan godi Gwaith y Castell yn 1920."),
   "https://heneb.org.uk/archive/cpat/ycom/flint/fli170.htm")

ADD["town:town-flint"] = dict(
    en=["## A Town Named for Its Rock",
        "The coal and lead of the nineteenth century were the newest chapter of a town that had been planned, street by street, almost six hundred years before. Edward I’s army came along the coast from Chester and had a foothold at Flint by 21 July 1277.[[cite:f9c-cpat-flimed]] Its first works were of wood, for there was no time to prepare stone, and great loads of timber came by sea from Chester.[[cite:fl2-morris-flint]] By the autumn both castle and borough had been begun, and by the spring of 1278 land was being shared out to settlers, most of them English, who were urged to come and live in the new town.[[cite:f9c-cpat-flimed]]",
        "The place was well chosen. It stood midway between Chester and Rhuddlan, no more than a day’s journey from either by land or by sea, and a lone rocky headland on the flat shore of the estuary gave the castle a firm footing. That rock gave the town its name: it first appears as le Flynt, from the English word for hard stone, and late in 1277 the clerks also wrote le Cayllou, from the French caillou, a pebble.[[cite:f9c-cpat-flimed]]",
        "## The County Town",
        "The war of 1282, which began with Dafydd ap Gruffudd’s attack on Hawarden on Palm Sunday, changed Edward’s plans. His great new castles went up further west, at Conwy, Caernarfon, Harlech and Beaumaris, and Flint never needed the stone town walls that were raised around those boroughs. Instead it was given a new standing: in March 1284 it became the county town of the newly made shire of Flint, and in 1301 town and castle were granted to Edward of Caernarfon, Prince of Wales, as part of his earldom of Chester.[[cite:f9c-cpat-flimed]] Later the Black Prince held them in his turn, and he confirmed the old grants of the burgesses and gave them new favours in a fresh charter.[[cite:g19-lewis-flint]]",
        "## Quiet Centuries",
        "After the wars the town grew very slowly. By the late 1530s it had no more than thirty-five men over the age of sixteen, yet it held on stoutly to its standing as a borough, as the county town and as a seat of the courts on the Chester circuit. John Speed’s drawing of 1607 shows about a hundred buildings inside the old defences, with the town hall, the church, the market cross in the square and the stocks, and half the ground within still given to fields, gardens and orchards.[[cite:f9c-cpat-fli150]]",
        "The castle aged with the town. A survey of the royal castles between 1618 and 1624 found three of Flint’s towers in ruins and the roof of the great tower, by then called the Thieves’ Tower, unable to keep out the rain. When Mytton slighted the castle in 1647 after the long siege, the great tower was spared to serve as a gaol, and in 1785 a new county prison was built in the outer ward.[[cite:f9c-cpat-fli150]]",
        "## Alkali, Rayon and the Railway",
        "When the lead trade faltered in the 1840s, the smelting works gave way to a factory making alkali and chloride of lime, said to be one of the most extensive of its kind in the world, which employed many hundreds of people. The railway along the coast in the middle of the century took the trade away from the ships, and it also brought to an end Flint’s brief name as a seaside resort.[[cite:f9c-cpat-fli170]]",
        "In the new century came a new industry. From 1913 a German company made viscose rayon, an artificial silk, in an old paper mill, and in 1917 Courtaulds took the works over as the Aber Works. In 1920 the firm took over the alkali works just west of the castle and built the Castle Works there, bringing wood pulp from its own forests in southern Africa and drawing its water from the tunnel that drained the lead mines of Halkyn Mountain.[[cite:f9c-cpat-fli170]] So the town that Edward’s men began beside the rock in 1277 lived on by the same shore, and the castle that saw Llywelyn’s men, King Richard and the Civil War still stands over the estuary beside it."],
    cy=["## Tref a gafodd ei henw o'r graig",
        "Pennod ddiweddaraf oedd glo a phlwm y bedwaredd ganrif ar bymtheg yn hanes tref a gynlluniwyd, stryd wrth stryd, bron chwe chan mlynedd ynghynt. Daeth byddin Edward I ar hyd yr arfordir o Gaer, ac roedd ganddi droedle yn y Fflint erbyn 21 Gorffennaf 1277.[[cite:f9c-cpat-flimed]] Pren oedd y gweithfeydd cyntaf, gan nad oedd amser i baratoi cerrig, a daeth llwythi mawr o goed ar y môr o Gaer.[[cite:fl2-morris-flint]] Erbyn yr hydref roedd y castell a'r fwrdeistref wedi'u dechrau, ac erbyn gwanwyn 1278 roedd tir yn cael ei rannu i ymsefydlwyr, Saeson gan mwyaf, a anogwyd i ddod i fyw yn y dref newydd.[[cite:f9c-cpat-flimed]]",
        "Dewiswyd y lle yn dda. Safai hanner ffordd rhwng Caer a Rhuddlan, heb fod yn fwy na thaith diwrnod o'r naill na'r llall ar dir nac ar fôr, a rhoddai penrhyn creigiog unig ar lan wastad yr aber sylfaen gadarn i'r castell. O'r graig honno y daeth enw'r dref: mae'n ymddangos gyntaf fel le Flynt, o'r gair Saesneg am garreg galed, ac yn niwedd 1277 ysgrifennodd y clercod le Cayllou hefyd, o'r Ffrangeg caillou, carreg fach.[[cite:f9c-cpat-flimed]]",
        "## Y dref sirol",
        "Newidiodd rhyfel 1282, a ddechreuodd ag ymosodiad Dafydd ap Gruffudd ar Benarlâg ar Sul y Blodau, gynlluniau Edward. Codwyd ei gestyll mawr newydd ymhellach i'r gorllewin, yng Nghonwy, Caernarfon, Harlech a Biwmares, ac ni fu angen ar y Fflint y muriau tref o gerrig a godwyd o gwmpas y bwrdeistrefi hynny. Yn hytrach cafodd statws newydd: ym mis Mawrth 1284 daeth yn dref sirol sir newydd y Fflint, ac yn 1301 rhoddwyd y dref a'r castell i Edward o Gaernarfon, Tywysog Cymru, yn rhan o'i iarllaeth Caer.[[cite:f9c-cpat-flimed]] Yn ddiweddarach daliodd y Tywysog Du hwy yn ei dro, a chadarnhaodd hen freintiau'r bwrdeiswyr a rhoi ffafrau newydd iddynt mewn siarter newydd.[[cite:g19-lewis-flint]]",
        "## Canrifoedd tawel",
        "Wedi'r rhyfeloedd tyfodd y dref yn araf iawn. Erbyn diwedd y 1530au nid oedd ynddi fwy na phymtheg ar hugain o ddynion dros un ar bymtheg oed, ac eto daliodd ei gafael yn gadarn ar ei statws yn fwrdeistref, yn dref sirol ac yn sedd i'r llysoedd ar gylchdaith Caer. Mae llun John Speed o 1607 yn dangos tua chant o adeiladau o fewn yr hen amddiffynfeydd, gyda neuadd y dref, yr eglwys, y groes farchnad yn y sgwâr a'r cyffion, a hanner y tir oddi mewn yn dal yn gaeau, gerddi a pherllannau.[[cite:f9c-cpat-fli150]]",
        "Heneiddiodd y castell gyda'r dref. Cafodd arolwg o'r cestyll brenhinol rhwng 1618 a 1624 dri o dyrau'r Fflint yn adfeilion, ac na allai to'r tŵr mawr, a elwid erbyn hynny yn Dŵr y Lladron, gadw'r glaw allan. Pan ddifethodd Mytton y castell yn 1647 wedi'r gwarchae hir, arbedwyd y tŵr mawr i fod yn garchar, ac yn 1785 codwyd carchar sir newydd yn y ward allanol.[[cite:f9c-cpat-fli150]]",
        "## Alcali, reion a'r rheilffordd",
        "Pan ballodd y fasnach blwm yn y 1840au, daeth ffatri a wnâi alcali a chlorid calch yn lle'r gwaith toddi, a dywedid ei bod yn un o'r rhai mwyaf o'i bath yn y byd; cyflogai gannoedd lawer o bobl. Dygodd y rheilffordd ar hyd yr arfordir yng nghanol y ganrif y fasnach oddi ar y llongau, a daeth hefyd â diwedd ar enw byr y Fflint fel tref glan môr.[[cite:f9c-cpat-fli170]]",
        "Gyda'r ganrif newydd daeth diwydiant newydd. O 1913 gwnâi cwmni o'r Almaen reion fiscos, sidan artiffisial, mewn hen felin bapur, ac yn 1917 cymerodd Courtaulds y gwaith drosodd yn Waith Aber. Yn 1920 cymerodd y cwmni yr hen waith alcali ychydig i'r gorllewin o'r castell a chodi Gwaith y Castell yno, gan ddod â mwydion coed o'i fforestydd ei hun yn ne Affrica a chymryd ei ddŵr o'r twnnel a ddraeniai fwyngloddiau plwm Mynydd Helygain.[[cite:f9c-cpat-fli170]] Felly bu'r dref a ddechreuodd gwŷr Edward wrth y graig yn 1277 fyw ymlaen ar yr un lan, ac mae'r castell a welodd wŷr Llywelyn, y Brenin Richard a'r Rhyfel Cartref yn dal i sefyll uwch yr aber wrth ei hymyl."],
)

ADD["event:The Book of Llandaf"] = dict(
    en=["## Dyfrig and the Kings of Ergyng",
        "Once the book could be read in print, its pages opened on a Wales far older than Bishop Urban. The Life of Dyfrig tells how his fame spread through all Britain, and how learned men came to him, Teilo, Samson, Ufelwy and Arwystyl among them. He kept two thousand clergy for seven years at Henllan on the banks of the Wye, in the study of divine and human wisdom, and then for many years at Mochros, in his own country.[[cite:sp-arwystl-llandaf2]]",
        "His own king was Pebiau son of Erb, king of Ergyng, the land by the Wye that the English call Archenfield. The book records Pebiau’s gifts of land in Ergyng to Dyfrig, and names Mochros on the Wye as the place where Dyfrig first lived.[[cite:g81-llandaf-dyfrig]] One of those grants, of the manor of Garthbenni, also gave the land of King Cystennyn, Pebiau’s father-in-law, beyond the river Wye.[[cite:sp-custennin-gorneu-llandaf]]",
        "## The Faith of King Lucius",
        "The book sets the church of Llandaf at the end of a much longer story, which begins with the first Christian king of the Britons. In AD 156, it says, Lucius, king of the Britons, sent his ambassadors, Elfan and Medwy, to Eleutherius, the twelfth pope. Elfan was made a bishop and Medwy a teacher, and through their preaching Lucius and the nobles of all Britain were baptised. The faith was kept, the book goes on, until Germanus and Lupus came and made Dyfrig archbishop, with his seat at Llandaf.[[cite:lr2-llandaf-lucius]]",
        "W. J. Rees, who put the book into English in 1840, noted that the Welsh Triads know the same king as Lleurwg ap Coel ap Cyllin, called Lleufer Mawr, and that English ambassadors at the Council of Constance once pleaded Lucius’s conversion to win precedence over the ambassador of Castile.[[cite:lr2-llandaf-lucius]]",
        "## The Life of Teilo",
        "The heart of the book is Teilo, the saint whose name it bore. His Life tells how Teilo, Dewi and Padarn went to Jerusalem and were made bishops there, and were given three gifts: to Padarn a staff and a cap of precious silk, to Dewi a wonderful altar, and to Teilo a bell sweeter than any organ, which rang every hour without a hand to move it.[[cite:g83-lib-teilo]] It tells too of his years in Brittany, where at Dol he and Samson planted a great orchard about three miles long, still called in the writer’s day the orchards of Teilo and Samson.[[cite:g28-teilo-life]]",
        "When Teilo died, three of his churches each claimed his body: Penally, where his fathers were buried, Llandeilo Fawr, where he had ended his life by the Tywi, and Llandaf, his seat as bishop. They fasted and prayed through the night, and in the morning, the Life says, they found three bodies, alike in size and in the beauty of the face, and each church carried one home.[[cite:t3b-teilo-threebodies]]",
        "## Oaths on the Altar",
        "The charters show the church of Llandaf as a keeper of the peace among the kings of the south. Tewdwr son of Rhun and Elgystyl son of Awst, king of Brycheiniog, swore on the altar of Dyfrig, with the holy books and relics laid before them and Bishop Gwrwan and his clergy looking on, that neither would plot against the other and that they would keep firm peace without deceit.[[cite:sp-rhain-llandaf5]]",
        "Gift by gift, such records built the book that Urban needed, and the old Welsh of their bounds is still its treasure. When the antiquary Robert Vaughan of Hengwrt saw it in 1656, he wrote that it ‘contayneth many ancient charters and donations of lands bestowed upon the see and the bishops thereof, whose meares and bounds are therein written in the ancient British tongue’.[[cite:g07-evans-llandav]]"],
    cy=["## Dyfrig a brenhinoedd Erging",
        "Unwaith y gellid darllen y llyfr mewn print, agorodd ei dudalennau ar Gymru lawer hŷn nag Esgob Urban. Mae Buchedd Dyfrig yn adrodd fel yr aeth ei glod ar led drwy Brydain gyfan, ac fel y daeth gwŷr dysgedig ato, yn eu plith Teilo, Samson, Ufelwy ac Arwystl. Cadwodd ddwy fil o glerigwyr am saith mlynedd yn Henllan ar lan Gwy, yn astudio doethineb ddwyfol a dynol, ac yna am flynyddoedd lawer ym Mochros, yn ei wlad ei hun.[[cite:sp-arwystl-llandaf2]]",
        "Ei frenin ei hun oedd Peibio fab Erb, brenin Erging, y wlad ger afon Gwy y mae'r Saeson yn ei galw yn Archenfield. Mae'r llyfr yn cofnodi rhoddion tir Peibio yn Erging i Ddyfrig, ac yn enwi Mochros ar Wy fel y lle y bu Dyfrig yn byw gyntaf.[[cite:g81-llandaf-dyfrig]] Rhoddodd un o'r grantiau hynny, sef maenor Garthbenni, dir y Brenin Cystennin, tad-yng-nghyfraith Peibio, y tu hwnt i afon Gwy hefyd.[[cite:sp-custennin-gorneu-llandaf]]",
        "## Ffydd y Brenin Lles",
        "Mae'r llyfr yn gosod eglwys Llandaf ar ddiwedd stori lawer hwy, sy'n dechrau gyda brenin Cristnogol cyntaf y Brythoniaid. Yn 156 OC, meddai, anfonodd Lles (Lucius), brenin y Brythoniaid, ei genhadon, Elfan a Medwy, at Eleutherius, y deuddegfed pab. Gwnaed Elfan yn esgob a Medwy yn athro, a thrwy eu pregethu bedyddiwyd Lles a phendefigion Prydain gyfan. Cadwyd y ffydd, medd y llyfr wedyn, nes i Garmon a Lupus ddod a gwneud Dyfrig yn archesgob, a'i sedd yn Llandaf.[[cite:lr2-llandaf-lucius]]",
        "Nododd W. J. Rees, a droes y llyfr i'r Saesneg yn 1840, fod Trioedd Ynys Prydain yn adnabod yr un brenin fel Lleurwg ap Coel ap Cyllin, a elwir Lleufer Mawr, a bod cenhadon Lloegr yng Nghyngor Constanz unwaith wedi pledio tröedigaeth Lles er mwyn ennill y blaen ar genhadwr Castilia.[[cite:lr2-llandaf-lucius]]",
        "## Buchedd Teilo",
        "Calon y llyfr yw Teilo, y sant y dygai ei enw. Mae ei Fuchedd yn adrodd fel yr aeth Teilo, Dewi a Phadarn i Gaersalem a'u gwneud yn esgobion yno, a chael tair rhodd: i Badarn ffon a chap o sidan gwerthfawr, i Ddewi allor ryfeddol, ac i Deilo gloch felysach nag unrhyw organ, a ganai bob awr heb law i'w symud.[[cite:g83-lib-teilo]] Mae'n sôn hefyd am ei flynyddoedd yn Llydaw, lle y plannodd ef a Samson berllan fawr tua thair milltir o hyd yn Dol, a elwid yn nydd yr awdur yn berllannau Teilo a Samson.[[cite:g28-teilo-life]]",
        "Pan fu farw Teilo, hawliodd tair o'i eglwysi ei gorff: Penalun, lle claddwyd ei dadau, Llandeilo Fawr, lle y gorffennodd ei oes ar lan Tywi, a Llandaf, ei sedd fel esgob. Buont yn ymprydio ac yn gweddïo drwy'r nos, ac yn y bore, medd y Fuchedd, cawsant dri chorff, yr un faint ac yr un mor brydferth eu hwyneb, a dygodd pob eglwys un adref.[[cite:t3b-teilo-threebodies]]",
        "## Llwon ar yr allor",
        "Mae'r siarteri'n dangos eglwys Llandaf yn cadw'r heddwch rhwng brenhinoedd y de. Tyngodd Tewdwr fab Rhun ac Elgystl fab Awst, brenin Brycheiniog, ar allor Dyfrig, gyda'r llyfrau sanctaidd a'r creiriau wedi'u gosod o'u blaen ac Esgob Gwrwan a'i glerigwyr yn gwylio, na fyddai'r naill yn cynllwynio yn erbyn y llall ac y cadwent heddwch cadarn heb dwyll.[[cite:sp-rhain-llandaf5]]",
        "Rhodd wrth rodd, cofnodion fel hyn a luniodd y llyfr yr oedd ar Urban ei angen, a hen Gymraeg eu terfynau yw ei drysor o hyd. Pan welodd yr hynafiaethydd Robert Vaughan o'r Hengwrt ef yn 1656, ysgrifennodd ei fod yn cynnwys llawer o hen siarteri a rhoddion tir i'r esgobaeth a'i hesgobion, a'u terfynau wedi'u hysgrifennu 'in the ancient British tongue', yn yr hen iaith Frythoneg.[[cite:g07-evans-llandav]]"],
)

_c("f9c-dwb-jwilliams", ("DWB", "Y Bywgraffiadur"), "Williams, John (1582–1650), dean of Westminster, lord keeper of the great seal, archbishop of York",
   ("Barbara Dew Roberts, Dictionary of Welsh Biography, National Library of Wales",
    "Barbara Dew Roberts, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("From Ruthin he went in 1598 to St John's College, Cambridge; a sermon before King James in 1611 won him royal favour; in "
    "1612 he became chaplain to Lord Chancellor Ellesmere, his tutor in statesmanship; dean of Westminster 1620, lord keeper "
    "in succession to Bacon and bishop of Lincoln 1621; lost the seal in 1625; imprisoned until the Lords ordered his release "
    "in November 1640, when the king sought his advice; Gardiner believed his counsels might have averted the Civil War; "
    "archbishop of York 1641; in 1642 he fled back to north Wales when the younger Hotham marched against his palace; he "
    "repaired and fortified Conwy castle at his own cost, with the king's written assurance that it should stay in his "
    "custody until repaid; in May 1645 Sir John Owen of Clenennau took the castle from him; he had bought back Penrhyn in "
    "his prosperity; Hacket wrote the epitaph on his monument at Llandygai, beside which hang his helmet and spurs; he built "
    "the library building of St John's College.",
    "O Ruthun aeth yn 1598 i Goleg Sant Ioan, Caergrawnt; enillodd bregeth gerbron y Brenin Iago yn 1611 ffafr y brenin; yn "
    "1612 daeth yn gaplan i Ellesmere; deon Westminster 1620, arglwydd-geidwad y sêl fawr ac esgob Lincoln 1621; atgyweiriodd "
    "ac amddiffynnodd gastell Conwy ar ei draul ei hun; prynodd y Penrhyn yn ôl; wrth ei gofeb yn Llandygái mae ei helm a'i "
    "ysbardunau; ef a gododd adeilad llyfrgell Coleg Sant Ioan."),
   "https://biography.wales/article/s-WILL-JOH-1582")
_c("f9c-wabbey-jwilliams", ("Westminster Abbey", "Abaty Westminster"), "John Williams, Dean and Philanthropist",
   ("Westminster Abbey", "Abaty Westminster"),
   ("Dean of Westminster 1620–1644; a great benefactor of the Abbey, endowing its Library with bookcases, books and "
    "manuscripts, improving its music, giving scholarships for boys of Westminster School and money for the fabric; for the "
    "betrothal of Prince Charles to Henrietta Maria he redecorated the Jerusalem Chamber and gave its carved cedarwood "
    "overmantel; a portrait of 1624 hangs in the Library; he held posts as prebendary of Hereford, archdeacon of Carmarthen "
    "and dean of Salisbury; he preached at James I's funeral; his monument at Llandygai shows a kneeling figure with an "
    "epitaph by his chaplain John Hacket; his last years were spent at Gloddaeth, cared for by his cousin Lady Mary Mostyn.",
    "Deon Westminster 1620–1644 a chymwynaswr mawr i'r Abaty: llyfrau a llawysgrifau i'r Llyfrgell, gwell cerddoriaeth, "
    "ysgoloriaethau i fechgyn Ysgol Westminster; addurnodd Siambr Jerwsalem; pregethodd yn angladd Iago I; treuliodd ei "
    "flynyddoedd olaf yng Ngloddaeth dan ofal ei gyfnither, y Fonesig Mary Mostyn."),
   "https://www.westminster-abbey.org/abbey-commemorations/commemorations/john-williams/")

ADD["person:john-williams-archbishop"] = dict(
    en=["## From Cambridge to the Court",
        "Dew Roberts’s book follows a boy from Conwy all the way to the king’s side, and the road began at Cambridge. Williams went from Ruthin to St John’s College in 1598, and after he was ordained he stayed on at the university. In 1611 he preached a sermon before King James that won him the king’s favour, and in 1612 he became chaplain to the Lord Chancellor, Ellesmere, who taught him the craft of statesmanship.[[cite:f9c-dwb-jwilliams]]",
        "Honours came one after another. He was a prebendary of Hereford, archdeacon of Carmarthen and dean of Salisbury before he was made dean of Westminster in 1620.[[cite:f9c-wabbey-jwilliams]] The next year the king made him lord keeper of the great seal, in succession to Francis Bacon, and bishop of Lincoln, and he kept the deanery as well.[[cite:f9c-dwb-jwilliams]]",
        "## The Dean of Westminster",
        "Williams was dean of Westminster from 1620 until 1644, and he gave the Abbey a great deal. He filled its Library with bookcases, books and manuscripts, he raised the standard of its music, he gave scholarships for the boys of Westminster School, and he gave money to restore the fabric of the church. For the betrothal of Prince Charles to Princess Henrietta Maria he decorated the Jerusalem Chamber anew and gave it a carved cedarwood overmantel. A full-length portrait of him, painted in 1624, still hangs in the Library, and it was he who preached the sermon at the funeral of King James.[[cite:f9c-wabbey-jwilliams]] His own old college at Cambridge did as well by him: he built the fine building that houses the library of St John’s.[[cite:f9c-dwb-jwilliams]]",
        "## Years of Trial",
        "After King James died, Williams had powerful rivals at court, and in 1625 the great seal was taken from him. In 1637 he was sent to the Tower, and he stayed there until the Long Parliament met. In November 1640 the House of Lords ordered his release, and the king at once sought his advice. The historian S. R. Gardiner believed that if his counsels had been followed they might have kept the country out of civil war.[[cite:f9c-dwb-jwilliams]]",
        "In 1641 he became Archbishop of York, and he was held again for a short time over that winter. When he was free he followed the king to Yorkshire, and later in 1642, when the younger Hotham marched against his palace, he came home to north Wales.[[cite:f9c-dwb-jwilliams]]",
        "## Conwy Castle and Gloddaeth",
        "At home he set to work on the castle of his native town. He repaired and fortified Conwy Castle at his own cost, and he held the king’s written promise that it would stay in his keeping until the money was paid back. In May 1645 the castle passed to the Royalist Sir John Owen of Clenennau.[[cite:f9c-dwb-jwilliams]]",
        "His last years were spent at Gloddaeth, where his cousin Lady Mary Mostyn cared for him.[[cite:f9c-wabbey-jwilliams]] In the years of his prosperity he had bought back Penrhyn, the old house of his father’s family, and so he was laid to rest at Llandygai, close by it. His chaplain and biographer, John Hacket, wrote the epitaph on his monument, and beside it hang the archbishop’s own helmet and spurs, a soldier’s keepsakes for the churchman who came home to stand by Conwy in the war.[[cite:f9c-dwb-jwilliams]]"],
    cy=["## O Gaergrawnt i'r llys",
        "Mae llyfr Dew Roberts yn dilyn bachgen o Gonwy yr holl ffordd i ochr y brenin, a dechreuodd y daith yng Nghaergrawnt. Aeth Williams o Ruthun i Goleg Sant Ioan yn 1598, ac wedi ei ordeinio arhosodd yn y brifysgol. Yn 1611 pregethodd gerbron y Brenin Iago bregeth a enillodd iddo ffafr y brenin, ac yn 1612 daeth yn gaplan i'r Arglwydd Ganghellor, Ellesmere, a'i dysgodd yng nghrefft y gwladweinydd.[[cite:f9c-dwb-jwilliams]]",
        "Daeth anrhydeddau y naill ar ôl y llall. Bu'n brebendari yn Henffordd, yn archddiacon Caerfyrddin ac yn ddeon Salisbury cyn ei wneud yn ddeon Westminster yn 1620.[[cite:f9c-wabbey-jwilliams]] Y flwyddyn ddilynol gwnaeth y brenin ef yn arglwydd-geidwad y sêl fawr, yn olynydd i Francis Bacon, ac yn esgob Lincoln, a chadwodd y ddeoniaeth hefyd.[[cite:f9c-dwb-jwilliams]]",
        "## Deon Westminster",
        "Bu Williams yn ddeon Westminster o 1620 hyd 1644, a rhoddodd lawer iawn i'r Abaty. Llanwodd ei Lyfrgell â chypyrddau llyfrau, llyfrau a llawysgrifau, cododd safon ei gerddoriaeth, rhoddodd ysgoloriaethau i fechgyn Ysgol Westminster, a rhoddodd arian i adfer adeiladwaith yr eglwys. Ar achlysur dyweddïad y Tywysog Siarl â'r Dywysoges Henrietta Maria addurnodd Siambr Jerwsalem o'r newydd a rhoi iddi uwchfantell o gedrwydd cerfiedig. Mae portread llawn ohono, a baentiwyd yn 1624, yn dal i hongian yn y Llyfrgell, ac ef a bregethodd yn angladd y Brenin Iago.[[cite:f9c-wabbey-jwilliams]] Cafodd ei hen goleg yng Nghaergrawnt yr un haelioni: ef a gododd yr adeilad hardd sy'n gartref i lyfrgell Sant Ioan.[[cite:f9c-dwb-jwilliams]]",
        "## Blynyddoedd o brawf",
        "Wedi marw'r Brenin Iago roedd gan Williams wrthwynebwyr grymus yn y llys, ac yn 1625 cymerwyd y sêl fawr oddi arno. Yn 1637 fe'i hanfonwyd i'r Tŵr, ac yno y bu nes i'r Senedd Hir gyfarfod. Ym mis Tachwedd 1640 gorchmynnodd Tŷ'r Arglwyddi ei ryddhau, a gofynnodd y brenin am ei gyngor ar unwaith. Credai'r hanesydd S. R. Gardiner y gallai ei gynghorion, pe dilynid hwy, fod wedi cadw'r wlad rhag rhyfel cartref.[[cite:f9c-dwb-jwilliams]]",
        "Yn 1641 daeth yn Archesgob Caerefrog, a chafodd ei ddal eto am gyfnod byr y gaeaf hwnnw. Wedi ei ryddhau dilynodd y brenin i swydd Efrog, ac yn ddiweddarach yn 1642, pan orymdeithiodd Hotham yr ieuengaf yn erbyn ei blas, daeth adref i ogledd Cymru.[[cite:f9c-dwb-jwilliams]]",
        "## Castell Conwy a Gloddaeth",
        "Gartref aeth ati i weithio ar gastell ei dref enedigol. Atgyweiriodd ac amddiffynnodd Gastell Conwy ar ei draul ei hun, a chafodd addewid ysgrifenedig gan y brenin y câi'r castell aros yn ei ofal nes talu'r arian yn ôl. Ym mis Mai 1645 aeth y castell i ddwylo'r Brenhinwr Syr John Owen o Glenennau.[[cite:f9c-dwb-jwilliams]]",
        "Treuliodd ei flynyddoedd olaf yng Ngloddaeth, lle y gofalai ei gyfnither, y Fonesig Mary Mostyn, amdano.[[cite:f9c-wabbey-jwilliams]] Yn nyddiau ei lwyddiant roedd wedi prynu'r Penrhyn yn ôl, hen dŷ teulu ei dad, ac felly fe'i rhoddwyd i orffwys yn Llandygái, gerllaw. Ysgrifennodd ei gaplan a'i gofiannydd, John Hacket, yr arysgrif ar ei gofeb, ac wrth ei hymyl mae helm ac ysbardunau'r archesgob ei hun yn hongian, cofroddion milwr i'r gŵr eglwysig a ddaeth adref i sefyll gyda Chonwy yn y rhyfel.[[cite:f9c-dwb-jwilliams]]"],
)

_c("f9c-dwb-johnprice", ("DWB", "Y Bywgraffiadur"), "Price, Sir John (1502?–1555), of Brecon, notary, Secretary of the Council in Wales and the Marches",
   ("Evan David Jones, Dictionary of Welsh Biography, National Library of Wales",
    "Evan David Jones, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He leased Brecon priory in 1537-8 and was made secretary of the affairs of the Crown in Wales and the Marches in 1540; "
    "knighted in 1547; he married Johan Williamson in 1534 and they had eleven children; one daughter, Johan, born 14 "
    "November 1542, took as her second husband Thomas Jones, Twm Siôn Cati; he was one of the first collectors of Welsh "
    "manuscripts; he caused the Paternoster, the Creed and the Ten Commandments to be printed in Welsh in Yny Lhyvyr hwnn "
    "of 1546/7; against Polydore Vergil he defended the Brutus history, the Trojan origin of the Britons and Arthur's "
    "empire, and his son Richard published his Historiae Britannicae Defensio in 1573.",
    "Cafodd brydles ar Briordy Aberhonddu yn 1537-8; un o'i un ar ddeg o blant oedd Johan, a anwyd 14 Tachwedd 1542, a "
    "briododd Thomas Jones, Twm Siôn Cati, yn ail ŵr iddi; un o'r casglwyr cyntaf o lawysgrifau Cymraeg; trefnodd argraffu "
    "Yny Lhyvyr hwnn (1546/7); amddiffynnodd hanes Brutus, tarddiad Troeaidd y Brythoniaid ac ymerodraeth Arthur yn erbyn "
    "Polydore Vergil, a chyhoeddodd ei fab Richard ei Historiae Britannicae Defensio yn 1573."),
   "https://biography.wales/article/s-PRIC-JOH-1502")

ADD["event:Twm Siôn Cati"] = dict(
    en=["## Sir John Price’s Daughter",
        "From the market town of Tregaron, Twm’s marriage linked him to one of the most learned houses in Wales. His wife Joan, born on 14 November 1542, was one of the eleven children of Sir John Price of Brecon, and she took Twm as her second husband.[[cite:f9c-dwb-johnprice]]",
        "Her father had been a great servant of the Crown in Wales and a great lover of its past. He was one of the first collectors of Welsh manuscripts, and it was he who had the Lord’s Prayer, the Creed and the Ten Commandments printed in Welsh in Yny Lhyvyr hwnn of 1546. When the Italian Polydore Vergil attacked the history of Geoffrey of Monmouth, Price stood up for Brutus, for the Trojan descent of the Britons and for the empire of Arthur, and his son Richard published his full answer, Historiae Britannicae Defensio, in 1573.[[cite:f9c-dwb-johnprice]] So the man who kept the pedigrees of Wales married into the family that had defended its oldest history.",
        "## The Heralds of Wales",
        "Pedigrees were the great learning of Twm’s day. Lewys Dwnn was made deputy herald for the three provinces of Wales in 1585, and he went on gathering the pedigrees of the families of Wales until 1614; his books were printed long after as the Heraldic Visitations of Wales, at Llandovery in 1846.[[cite:fam-dwnn]] Twm was one of those who helped him, as he helped George Owen and the officers of the Heralds’ College in London.[[cite:pt-twm-dwb]]",
        "His neighbours trusted him too. Samuel Lewis, writing in 1849, records that he was made sheriff of the county,[[cite:lg3-lewis-tregaron]] and in later life he served as a Justice of the Peace.[[cite:lg3-dc-twm]]",
        "## From Deacon to Prichard",
        "For two hundred years after his death Twm lived on in stories told by word of mouth. Then the London journalist William Deacon gave him a chapter, ‘Twm John Catty: The Welch Rob Roy’, in his Innkeeper’s Album, and that chapter set a local man turned London actor, Llewelyn Prichard, to write his book.[[cite:g68-iwa-twm-prichard]]",
        "Prichard was born at Trallong or Builth about 1790 and acted in plays at Brecon and Aberystwyth. The Adventures and Vagaries of Twm Shôn Catti was first printed at Aberystwyth in 1828 for the author by John Cox. A second edition followed at Cowbridge, with a preface written in 1839, and a third at Llanidloes in 1871, and the next year John Evans, Eilonydd, put it into Welsh. Prichard also wrote The Heroines of Welsh History, and for many years he catalogued the library at Llanover.[[cite:f8b-dwb-prichard]]",
        "## Twm for Every Generation",
        "Each generation has made Twm its own. The Ceredigion author T. Llew Jones wrote of his adventures for Welsh children, and the BBC television series Hawkmoor of the 1970s was built on them.[[cite:lg3-dc-twm]] In Tregaron itself the Heritage Centre keeps a copy of his will,[[cite:lg3-dc-twm]] a quiet reminder that behind the hero of the cave stood Thomas Jones of Fountain Gate, poet, herald and gentleman of Caron, whose birth John Dee wrote down in 1532."],
    cy=["## Merch Syr John Prys",
        "O dref farchnad Tregaron, cysylltodd priodas Twm ef ag un o dai mwyaf dysgedig Cymru. Roedd ei wraig Joan, a anwyd ar 14 Tachwedd 1542, yn un o un ar ddeg o blant Syr John Prys o Aberhonddu, a chymerodd Twm yn ail ŵr iddi.[[cite:f9c-dwb-johnprice]]",
        "Bu ei thad yn was mawr i'r Goron yng Nghymru ac yn un a garai ei gorffennol yn fawr. Roedd yn un o'r casglwyr cyntaf o lawysgrifau Cymraeg, ac ef a drefnodd argraffu Gweddi'r Arglwydd, y Credo a'r Deg Gorchymyn yn Gymraeg yn Yny Lhyvyr hwnn yn 1546. Pan ymosododd yr Eidalwr Polydore Vergil ar hanes Sieffre o Fynwy, safodd Prys dros Brutus, dros dras Droeaidd y Brythoniaid a thros ymerodraeth Arthur, a chyhoeddodd ei fab Richard ei ateb llawn, Historiae Britannicae Defensio, yn 1573.[[cite:f9c-dwb-johnprice]] Felly priododd y gŵr a gadwai achau Cymru i mewn i'r teulu a fu'n amddiffyn ei hanes hynaf.",
        "## Herodron Cymru",
        "Achau oedd dysg fawr dyddiau Twm. Gwnaed Lewys Dwnn yn ddirprwy herodr dros dair talaith Cymru yn 1585, a bu wrthi'n casglu achau teuluoedd Cymru hyd 1614; argraffwyd ei lyfrau ymhen hir a hwyr fel Heraldic Visitations of Wales, yn Llanymddyfri yn 1846.[[cite:fam-dwnn]] Roedd Twm yn un o'r rhai a'i helpodd, fel y helpodd George Owen a swyddogion Coleg yr Herodron yn Llundain.[[cite:pt-twm-dwb]]",
        "Roedd ei gymdogion yn ymddiried ynddo hefyd. Mae Samuel Lewis, yn ysgrifennu yn 1849, yn cofnodi iddo gael ei wneud yn siryf y sir,[[cite:lg3-lewis-tregaron]] ac yn ddiweddarach yn ei oes bu'n Ynad Heddwch.[[cite:lg3-dc-twm]]",
        "## O Deacon i Prichard",
        "Am ddau can mlynedd wedi ei farw bu Twm fyw mewn straeon ar lafar gwlad. Yna rhoddodd y newyddiadurwr o Lundain William Deacon bennod iddo, 'Twm John Catty: The Welch Rob Roy', yn ei Innkeeper's Album, a symbylodd y bennod honno ŵr lleol a aethai'n actor yn Llundain, Llewelyn Prichard, i ysgrifennu ei lyfr.[[cite:g68-iwa-twm-prichard]]",
        "Ganwyd Prichard yn Nhrallong neu yn Llanfair-ym-Muallt tua 1790, a bu'n actio mewn dramâu yn Aberhonddu ac Aberystwyth. Argraffwyd The Adventures and Vagaries of Twm Shôn Catti gyntaf yn Aberystwyth yn 1828 i'r awdur gan John Cox. Daeth ail argraffiad yn y Bont-faen, gyda rhagair a ysgrifennwyd yn 1839, a thrydydd yn Llanidloes yn 1871, a'r flwyddyn wedyn troes John Evans, Eilonydd, ef i'r Gymraeg. Ysgrifennodd Prichard hefyd The Heroines of Welsh History, a bu am flynyddoedd yn catalogio'r llyfrgell yn Llanofer.[[cite:f8b-dwb-prichard]]",
        "## Twm i bob cenhedlaeth",
        "Mae pob cenhedlaeth wedi gwneud Twm yn eiddo iddi ei hun. Ysgrifennodd awdur o Geredigion, T. Llew Jones, am ei anturiaethau i blant Cymru, ac arnynt hwy y seiliwyd cyfres deledu'r BBC Hawkmoor yn y 1970au.[[cite:lg3-dc-twm]] Yn Nhregaron ei hun mae'r Ganolfan Dreftadaeth yn cadw copi o'i ewyllys,[[cite:lg3-dc-twm]] yn atgof tawel mai y tu ôl i arwr yr ogof safai Thomas Jones o Borth y Ffynnon, bardd, herodr a bonheddwr o Garon, y cofnododd John Dee ei eni yn 1532."],
)

ADD["place:trefeca"] = dict(
    en=["## A House He Planned Himself",
        "The papers Harris left are kept in a house that is itself his work. The farm of Trefeca Fawr was his home, and it was at Trefeca Fach that he set up his ‘teulu’, his family, as a pattern of Christian life and of working together. When Madam Sidney Griffith of Cefnamlwch gave £900 in 1752, building began at once, in a ‘Modern Gothick’ style after the manner of William Kent, and the architect Alwyn Lloyd held that Harris was his own architect. The main building went up between 1752 and 1759, with a clock tower of 1754, and the old clock is now in the museum on the site.[[cite:g12-cadw-trefeca]] Cadw lists it for its remarkable Gothick work and for its place in the early history of Nonconformity.[[cite:g12-cadw-trefeca]]",
        "## Friends and Brothers",
        "Harris did not stand alone. He was the youngest of three brothers. Joseph, the eldest, wrote treatises on astronomy and mathematics and held a post under the government, and Thomas made a fortune in London and was sheriff of Breconshire in 1768.[[cite:g61-morgan-harris]]",
        "His preaching won friends in unlikely places. The squire Marmaduke Gwynne of Garth came to hear him with the Riot Act in his pocket, ready to break up the meeting, but when the sermon was over he shook Harris by the hand and took him home to supper.[[cite:g61-morgan-harris]]",
        "## Trefeca Isaf and the Countess",
        "A little way from the Family’s buildings stands Trefeca Isaf, a house first built in 1576. In 1764 it was leased to Selina, Countess of Huntingdon, to found a college for training preachers, and when the college opened in 1768 George Whitefield preached at its inauguration. When the lease ran out the college moved to Cheshunt in Hertfordshire, and the house became a farm again. Its Gothic work is more correct than Harris’s own of twelve years before, and Cadw lists it for the great place of the Countess of Huntingdon’s college in the history of Nonconformity in Wales.[[cite:g12-cadw-trefecaisaf]] John Wesley came to Trefeca three times, in 1756, 1763 and 1769.[[cite:g12-cadw-trefeca]]",
        "## The Trefeca Press",
        "The Family’s printing press worked for almost fifty years, from 1758 to 1806.[[cite:g12-cadw-trefeca]] In 1774, the year after Harris died, it printed his last testimony, and the Family made his own life story from his diaries, published in English in 1791 and in Welsh in 1792. His hymns had already appeared in Llyfr o Hymneu o Waith Amryw Awdwyr in 1740.[[cite:f2b-dwb-harris]]",
        "So Trefeca carried his voice on long after the crowds at Talgarth had gone home. His preaching woke the common people of Wales and showed them their own spiritual gifts. The Dictionary of Welsh Biography counts him one of the makers of modern Wales and the greatest spiritual force of his generation, and many believe he was the greatest Welshman of his age.[[cite:pv-harris-dwb]] The house below the Black Mountains where he was born, and where he gathered his Family, is still a place of worship, learning and welcome."],
    cy=["## Tŷ a gynlluniodd ei hun",
        "Mae'r papurau a adawodd Harris yn cael eu cadw mewn tŷ sydd ei hun yn waith iddo. Fferm Trefeca Fawr oedd ei gartref, ac yn Nhrefeca Fach y sefydlodd ei 'deulu', yn batrwm o fywyd Cristnogol ac o gydweithio. Pan roddodd Madam Sidney Griffith o Gefnamwlch £900 yn 1752, dechreuwyd adeiladu ar unwaith, mewn arddull 'Modern Gothick' yn null William Kent, a daliai'r pensaer Alwyn Lloyd mai Harris oedd ei bensaer ei hun. Codwyd y prif adeilad rhwng 1752 a 1759, gyda thŵr cloc o 1754, ac mae'r hen gloc bellach yn yr amgueddfa ar y safle.[[cite:g12-cadw-trefeca]] Mae Cadw yn ei restru am ei waith Gothig rhyfeddol ac am ei le yn hanes cynnar Anghydffurfiaeth.[[cite:g12-cadw-trefeca]]",
        "## Cyfeillion a brodyr",
        "Nid oedd Harris ar ei ben ei hun. Ef oedd yr ieuengaf o dri brawd. Ysgrifennodd Joseph, yr hynaf, draethodau ar seryddiaeth a mathemateg a daliai swydd dan y llywodraeth, a gwnaeth Thomas ffortiwn yn Llundain a bu'n siryf Brycheiniog yn 1768.[[cite:g61-morgan-harris]]",
        "Enillodd ei bregethu gyfeillion mewn mannau annisgwyl. Daeth y sgweier Marmaduke Gwynne o'r Garth i'w glywed â'r Ddeddf Terfysg yn ei boced, yn barod i chwalu'r cyfarfod, ond pan ddaeth y bregeth i ben ysgydwodd law Harris a mynd ag ef adref i swper.[[cite:g61-morgan-harris]]",
        "## Trefeca Isaf a'r Iarlles",
        "Ychydig bellter o adeiladau'r Teulu saif Trefeca Isaf, tŷ a godwyd gyntaf yn 1576. Yn 1764 fe'i gosodwyd ar brydles i Selina, Iarlles Huntingdon, i sefydlu coleg i hyfforddi pregethwyr, a phan agorodd y coleg yn 1768 pregethodd George Whitefield yn ei agoriad. Pan ddaeth y brydles i ben symudodd y coleg i Cheshunt yn swydd Hertford, a daeth y tŷ yn ffermdy unwaith eto. Mae ei waith Gothig yn fwy cywir na gwaith Harris ei hun ddeuddeng mlynedd ynghynt, ac mae Cadw yn ei restru am le mawr coleg Iarlles Huntingdon yn hanes Anghydffurfiaeth yng Nghymru.[[cite:g12-cadw-trefecaisaf]] Daeth John Wesley i Drefeca dair gwaith, yn 1756, 1763 a 1769.[[cite:g12-cadw-trefeca]]",
        "## Gwasg Trefeca",
        "Bu gwasg argraffu'r Teulu wrthi am bron hanner can mlynedd, o 1758 hyd 1806.[[cite:g12-cadw-trefeca]] Yn 1774, y flwyddyn wedi marw Harris, argraffodd ei dystiolaeth olaf, a lluniodd y Teulu hanes ei fywyd o'i ddyddiaduron, a gyhoeddwyd yn Saesneg yn 1791 ac yn Gymraeg yn 1792. Roedd ei emynau eisoes wedi ymddangos yn Llyfr o Hymneu o Waith Amryw Awdwyr yn 1740.[[cite:f2b-dwb-harris]]",
        "Felly cariodd Trefeca ei lais ymlaen ymhell wedi i'r tyrfaoedd yn Nhalgarth fynd adref. Deffrôdd ei bregethu werin Cymru a dangos iddynt eu doniau ysbrydol eu hunain. Mae'r Bywgraffiadur Cymreig yn ei gyfrif yn un o wneuthurwyr y Gymru fodern ac yn rym ysbrydol mwyaf ei genhedlaeth, a chred llawer mai ef oedd Cymro mwyaf ei oes.[[cite:pv-harris-dwb]] Mae'r tŷ dan y Mynydd Du lle y'i ganed, a lle y casglodd ei Deulu, yn dal yn lle i addoli, i ddysgu ac i groesawu."],
)

_c("f9c-dwb-annie", ("DWB", "Y Bywgraffiadur"), "Hughes Griffiths, Annie Jane (1873–1942), peace campaigner",
   ("Meg Elis, Dictionary of Welsh Biography, National Library of Wales",
    "Meg Elis, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born 5 April 1873 at Cwrt Mawr, Llangeitho, sixth of ten children of Robert Joseph Davies and Frances; at the "
    "University College of Wales, Aberystwyth, from 1892; kept house in London for her brothers from 1895; married Thomas "
    "Edward Ellis, MP for Merioneth, in June 1898; he died at Cannes in April 1899, and their son Thomas Iorwerth Ellis was "
    "born on 19 December 1899; a member of the Welsh chapel at Charing Cross, whose minister, Peter Hughes Griffiths, she "
    "married in 1916; by 1923 President of the Welsh National Council of the League of Nations Union and an honorary "
    "treasurer of the petition; after conferences at Llandrindod and Aberystwyth in May 1923 women proposed, seconded and "
    "supported the appeal; local committees, meetings and volunteers from door to door gathered the names; the New York "
    "luncheon was attended by over four hundred women of scores of organisations with millions of members; she gave her "
    "address several times on the journey; the meeting with Coolidge was informal, as the visit was non-political and "
    "non-partisan, its aim a bond between the women of Wales and of America; she kept a diary; though the United States did "
    "not join the League, her zeal for peace never waned; she died at Neuadd Wen, Aberystwyth, on 7 October 1942 and was "
    "buried at Gwynfil chapel, Llangeitho, with her brother J. H. Davies.",
    "Ganwyd 5 Ebrill 1873 yng Nghwrt Mawr, Llangeitho; priododd T. E. Ellis AS yn 1898, a fu farw yn 1899; ganwyd eu mab "
    "T. I. Ellis yn Rhagfyr 1899; priododd Peter Hughes Griffiths yn 1916; yn 1923 roedd yn Llywydd Cyngor Cenedlaethol "
    "Cymreig Undeb Cynghrair y Cenhedloedd; cynadleddau yn Llandrindod ac Aberystwyth, Mai 1923; bu farw yn Aberystwyth 7 "
    "Hydref 1942 a'i chladdu yng nghapel Gwynfil, Llangeitho."),
   "https://biography.wales/article/s14-ELLI-JAN-1873")

ADD["event:The women’s peace petition"] = dict(
    en=["## How the Appeal Began",
        "The story of the chest that came home in 2023 began a hundred years before, in two meetings of the women of Wales. After conferences at Llandrindod and then at Aberystwyth in May 1923, it was women who proposed, seconded and carried the call for the women of all Wales to join in appealing to the women of America. A small band of campaigners took on the work and named local organisers to spread the word, and the names came in through local committees, through meetings held to explain the appeal, and through volunteers who went from door to door.[[cite:f9c-dwb-annie]]",
        "By 1923 Annie Hughes Griffiths was President of the Welsh National Council of the League of Nations Union, and she was chosen as one of the appeal’s honorary treasurers. When it was decided to send a deputation to America, she was the obvious choice to lead it.[[cite:f9c-dwb-annie]]",
        "## Annie of Cwrt Mawr",
        "Annie Jane Davies was the sixth of the ten children of Robert Joseph Davies of Cwrt Mawr, Llangeitho, and his wife Frances. She went to school in Llangeitho and then in Aberystwyth, London and Chester, and in 1892 she enrolled at the University College of Wales, Aberystwyth. From 1895 she kept house in London for her brothers John and Walter, who were students there, and she came to love the Welsh life of the capital.[[cite:f9c-dwb-annie]]",
        "In June 1898 she married Thomas Edward Ellis, the Member of Parliament for Merioneth. They had barely ten months together, for he died at Cannes in April 1899, and their son, Thomas Iorwerth Ellis, was born that December. She was a well-known figure both in Wales, through the college at Aberystwyth and the National Library, and in London, through the Welsh chapel at Charing Cross, and in 1916 its minister, the Reverend Peter Hughes Griffiths, became her second husband.[[cite:f9c-dwb-annie]]",
        "## Her Address to America",
        "In America her words carried the day. The women at the great New York luncheon spoke for scores of organisations with millions of members between them, and Annie gave the address that moved them there several times more, to other societies and gatherings on the journey. The meeting with President Coolidge was kept informal, for the deputation took care that its visit should be above party and politics: its true aim was a bond between the women of Wales and the women of America. She kept a diary of her days there, with notes for her speeches, and her interviews show her pride at the welcome the appeal received.[[cite:f9c-dwb-annie]]",
        "The United States never did join the League of Nations, but her zeal for peace never waned. Annie Hughes Griffiths died at Neuadd Wen in Aberystwyth on 7 October 1942, in the middle of another world war, and she was buried at Gwynfil chapel in her home village of Llangeitho, beside her brother J. H. Davies.[[cite:f9c-dwb-annie]]",
        "## The Children’s Message",
        "The man who first thought of sending the women to America, Gwilym Davies of Cwm Rhymni, had already given Wales another gift for peace. In 1922 he sent out the first message of peace and goodwill from the children of Wales to the children of the world. It was first broadcast on the BBC in 1924, by 1935 children in sixty-eight countries had answered it, and it went out without fail even through the Second World War.[[cite:g35-urdd-peacehistory]] In 1954 the message passed into the care of the Urdd,[[cite:g35-wcia-peace]] and today it goes out in more than fifty languages.[[cite:g35-urdd-peacehistory]] The women’s chest and the children’s message are two parts of one Welsh hope, carried across the world in the years after the Great War."],
    cy=["## Sut y dechreuodd yr apêl",
        "Dechreuodd hanes y gist a ddaeth adref yn 2023 gan mlynedd ynghynt, mewn dau gyfarfod o ferched Cymru. Wedi cynadleddau yn Llandrindod ac yna yn Aberystwyth ym mis Mai 1923, merched a gynigiodd, a eiliodd ac a gefnogodd yr alwad ar ferched Cymru gyfan i ymuno i apelio at ferched America. Ymgymerodd mintai fach o ymgyrchwyr â'r gwaith a phenodi trefnwyr lleol i ledu'r neges, a daeth yr enwau i mewn drwy bwyllgorau lleol, drwy gyfarfodydd i egluro'r apêl, a thrwy wirfoddolwyr a aeth o ddrws i ddrws.[[cite:f9c-dwb-annie]]",
        "Erbyn 1923 roedd Annie Hughes Griffiths yn Llywydd Cyngor Cenedlaethol Cymreig Undeb Cynghrair y Cenhedloedd, a dewiswyd hi yn un o drysoryddion anrhydeddus yr apêl. Pan benderfynwyd anfon dirprwyaeth i America, hi oedd y dewis amlwg i'w harwain.[[cite:f9c-dwb-annie]]",
        "## Annie o Gwrt Mawr",
        "Annie Jane Davies oedd y chweched o ddeg plentyn Robert Joseph Davies o Gwrt Mawr, Llangeitho, a'i wraig Frances. Aeth i'r ysgol yn Llangeitho ac yna yn Aberystwyth, Llundain a Chaer, ac yn 1892 ymunodd â Choleg Prifysgol Cymru, Aberystwyth. O 1895 bu'n cadw tŷ yn Llundain i'w brodyr John a Walter, a oedd yn fyfyrwyr yno, a daeth i garu bywyd Cymreig y brifddinas.[[cite:f9c-dwb-annie]]",
        "Ym mis Mehefin 1898 priododd Thomas Edward Ellis, Aelod Seneddol Meirionnydd. Prin ddeng mis a gawsant gyda'i gilydd, oherwydd bu ef farw yn Cannes ym mis Ebrill 1899, a ganwyd eu mab, Thomas Iorwerth Ellis, y mis Rhagfyr hwnnw. Roedd hi'n adnabyddus yng Nghymru, drwy'r coleg yn Aberystwyth a'r Llyfrgell Genedlaethol, ac yn Llundain, drwy gapel Cymraeg Charing Cross, ac yn 1916 daeth ei weinidog, y Parchedig Peter Hughes Griffiths, yn ail ŵr iddi.[[cite:f9c-dwb-annie]]",
        "## Ei hanerchiad i America",
        "Yn America ei geiriau hi a orfu. Roedd y merched yn y cinio mawr yn Efrog Newydd yn siarad dros ugeiniau o fudiadau a chanddynt filiynau o aelodau rhyngddynt, a thraddododd Annie yr anerchiad a'u cyffyrddodd yno sawl gwaith wedyn, i gymdeithasau a chynulliadau eraill ar y daith. Cadwyd y cyfarfod â'r Arlywydd Coolidge yn anffurfiol, gan fod y ddirprwyaeth yn gofalu bod ei hymweliad uwchlaw plaid a gwleidyddiaeth: ei gwir nod oedd cwlwm rhwng merched Cymru a merched America. Cadwodd ddyddiadur o'i dyddiau yno, gyda nodiadau ar gyfer ei hareithiau, ac mae ei chyfweliadau'n dangos ei balchder yn y croeso a gafodd yr apêl.[[cite:f9c-dwb-annie]]",
        "Nid ymunodd yr Unol Daleithiau â Chynghrair y Cenhedloedd erioed, ond ni phallodd ei sêl dros heddwch. Bu farw Annie Hughes Griffiths yn Neuadd Wen, Aberystwyth, ar 7 Hydref 1942, ynghanol rhyfel byd arall, a chladdwyd hi yng nghapel Gwynfil yn ei phentref genedigol, Llangeitho, wrth ochr ei brawd J. H. Davies.[[cite:f9c-dwb-annie]]",
        "## Neges y plant",
        "Roedd y gŵr a feddyliodd gyntaf am anfon y merched i America, Gwilym Davies o Gwm Rhymni, eisoes wedi rhoi rhodd arall i Gymru er mwyn heddwch. Yn 1922 anfonodd y neges gyntaf o heddwch ac ewyllys da oddi wrth blant Cymru at blant y byd. Fe'i darlledwyd gyntaf ar y BBC yn 1924, erbyn 1935 roedd plant mewn chwe deg ac wyth o wledydd wedi ei hateb, ac aeth allan yn ddi-ffael hyd yn oed drwy'r Ail Ryfel Byd.[[cite:g35-urdd-peacehistory]] Yn 1954 aeth y neges i ofal yr Urdd,[[cite:g35-wcia-peace]] a heddiw mae'n mynd allan mewn mwy na hanner cant o ieithoedd.[[cite:g35-urdd-peacehistory]] Mae cist y merched a neges y plant yn ddwy ran o un gobaith Cymreig, a gariwyd ar draws y byd yn y blynyddoedd wedi'r Rhyfel Mawr."],
)

_c("f9c-dwb-kyffin", ("DWB", "Y Bywgraffiadur"), "Williams, Sir John Kyffin (1918–2006), artist",
   ("David Meredith, Dictionary of Welsh Biography, National Library of Wales",
    "David Meredith, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("In 2004, at eighty-six, he went to Venice for the BBC Cymru Wales programme Reflections in a Gondola, directed by John "
    "Hefin, and named the four fateful events of his life: his birth in Anglesey, Piero della Francesca's Resurrection, "
    "painting on Cader Idris in 1947, when he first realised he might become an artist, and his first visit to Venice in "
    "1950; his two autobiographies, Across the Straits (1973) and A Wider Sky (1991), are classics of their kind; Boyo "
    "Ballads (1995) shows his cartoons; both parents spoke Welsh fluently; he recited Dafydd ap Gwilym, wrote to friends in "
    "Welsh, said in the 1980s 'I paint in Welsh', signed books 'Cofion Gorau - Kyffin', and speaking in Patagonia improved "
    "his Welsh; he urged the National Museum to show Welsh art as Welsh, wanted Richard Wilson and John Gibson recognised as "
    "Welshmen, and worked to keep Charles Tunnicliffe's collection for Wales, the basis of Oriel Ynys Môn; he lectured "
    "widely and welcomed countless school classes to Pwllfanogl; he exhibited at the Thackeray Gallery, London, for thirty "
    "years from 1975; honours included an honorary MA (1978), OBE (1983), Deputy Lieutenant of Gwynedd (1987), the "
    "Cymmrodorion medal (1991) and two terms as President of the Royal Cambrian Academy; his funeral on 11 September 2006 "
    "was in Bangor Cathedral, led by Archbishop Barry Morgan; his gravestone, by Ieuan Rees, is of Aberllefenni slate; Oriel "
    "Kyffin Williams opened in Llangefni on 18 July 2008.",
    "Yn 2004 aeth i Fenis i raglen BBC Cymru, Reflections in a Gondola, ac enwi pedwar digwyddiad tyngedfennol ei fywyd; "
    "Across the Straits (1973) ac A Wider Sky (1991); 'I paint in Welsh'; brwydrodd dros gelf Gymreig a thros gasgliad "
    "Tunnicliffe; ei angladd yng Nghadeirlan Bangor, 11 Medi 2006; agorwyd Oriel Kyffin Williams yn Llangefni ar 18 "
    "Gorffennaf 2008."),
   "https://biography.wales/article/s10-WILL-KYF-1918")

ADD["person:kyffin-williams"] = dict(
    en=["## Four Turning Points",
        "Two years before he died, Kyffin looked back over his long life on camera. In 2004, at the age of eighty-six, he travelled to Venice for a BBC Cymru Wales programme, Reflections in a Gondola, directed by John Hefin. In it he named the four great turning points of his life: his birth in Anglesey; the day he stood before Piero della Francesca’s Resurrection; a day’s painting on Cader Idris in 1947, when he first understood that he might truly become an artist; and his first visit to Venice in 1950, when he marvelled at its masterpieces.[[cite:f9c-dwb-kyffin]]",
        "He told his own story too, in two books of autobiography, Across the Straits in 1973 and A Wider Sky in 1991, both counted classics of their kind, and his gift for comic drawing shines in Boyo Ballads of 1995.[[cite:f9c-dwb-kyffin]]",
        "## Painting in Welsh",
        "Both his parents spoke Welsh fluently, though it was not the language of the house when he was a boy. Kyffin made it his own. He spoke a good deal of Welsh, he could recite the poetry of Dafydd ap Gwilym, and he wrote to his close friends in Welsh. When he said in the 1980s, ‘I paint in Welsh’, he meant every word, and when he signed his books his favourite greeting was ‘Cofion gorau, Kyffin’. In Patagonia he had to broadcast and speak to audiences in Welsh, and by his own account those months did a great deal for what he called his ‘common Welsh’.[[cite:f9c-dwb-kyffin]]",
        "## Standing Up for Welsh Art",
        "He used his fame for the art of his country. He urged the National Museum to show Welsh art and to make clear that its artists were Welsh, and he wanted Richard Wilson and the great sculptor John Gibson of Conwy honoured as the Welshmen they were. With others he worked hard to keep for Wales the collection of his friend, the bird painter Charles Tunnicliffe, which became the foundation of Oriel Ynys Môn. He lectured on art all over Wales, he was twice President of the Royal Cambrian Academy, and he welcomed countless classes of schoolchildren into his home and studio at Pwllfanogl.[[cite:f9c-dwb-kyffin]]",
        "Honours came to him in Anglesey one after another: an honorary degree from the University of Wales in 1978, the OBE in 1983, Deputy Lieutenant of Gwynedd in 1987, and the medal of the Cymmrodorion in 1991, before the knighthood of 1999. In London the Thackeray Gallery showed his work for thirty years from 1975.[[cite:f9c-dwb-kyffin]]",
        "## Oriel Kyffin Williams",
        "Wales gave him a farewell worthy of him. His funeral was held on 11 September 2006 in Bangor Cathedral, where his grandfather had been chancellor, and it was led by the Archbishop of Wales, Barry Morgan. His gravestone at Llanfair-yng-Nghornwy, designed by his friend the sculptor Ieuan Rees, is a plain stone of slate from Aberllefenni.[[cite:f9c-dwb-kyffin]]",
        "On 18 July 2008 Oriel Kyffin Williams was opened at Oriel Ynys Môn in Llangefni, the town where he was born, as a lasting memorial to him.[[cite:f9c-dwb-kyffin]] There, among the mountains and seas he set down with his palette knife, the boy from Tanygraig came home for good."],
    cy=["## Pedwar trobwynt",
        "Ddwy flynedd cyn ei farw, edrychodd Kyffin yn ôl dros ei oes hir o flaen y camera. Yn 2004, yn wyth deg chwech oed, teithiodd i Fenis ar gyfer rhaglen gan BBC Cymru Wales, Reflections in a Gondola, a gyfarwyddwyd gan John Hefin. Ynddi enwodd bedwar trobwynt mawr ei fywyd: ei eni ym Môn; y dydd y safodd o flaen Atgyfodiad Piero della Francesca; diwrnod o beintio ar Gadair Idris yn 1947, pan ddeallodd gyntaf y gallai ddod yn arlunydd go iawn; a'i ymweliad cyntaf â Fenis yn 1950, pan ryfeddodd at ei champweithiau.[[cite:f9c-dwb-kyffin]]",
        "Adroddodd ei stori ei hun hefyd, mewn dwy gyfrol o hunangofiant, Across the Straits yn 1973 ac A Wider Sky yn 1991, a gyfrifir yn glasuron o'u bath, ac mae ei ddawn i dynnu lluniau digrif yn disgleirio yn Boyo Ballads (1995).[[cite:f9c-dwb-kyffin]]",
        "## Peintio yn Gymraeg",
        "Roedd ei rieni ill dau yn siarad Cymraeg yn rhugl, er nad hi oedd iaith yr aelwyd pan oedd yn fachgen. Gwnaeth Kyffin hi'n eiddo iddo'i hun. Siaradai lawer o Gymraeg, gallai adrodd barddoniaeth Dafydd ap Gwilym, ac ysgrifennai at ei ffrindiau agos yn Gymraeg. Pan ddywedodd yn y 1980au, 'I paint in Welsh', roedd yn golygu pob gair, a phan lofnodai ei lyfrau ei hoff gyfarchiad oedd 'Cofion gorau, Kyffin'. Ym Mhatagonia bu'n rhaid iddo ddarlledu ac annerch cynulleidfaoedd yn Gymraeg, ac yn ôl ei dystiolaeth ei hun gwnaeth y misoedd hynny lawer i'r hyn a alwai'n ei 'Gymraeg cyffredin'.[[cite:f9c-dwb-kyffin]]",
        "## Sefyll dros gelf Cymru",
        "Defnyddiodd ei enwogrwydd er mwyn celf ei wlad. Anogodd yr Amgueddfa Genedlaethol i ddangos celf Gymreig ac i ddweud yn glir mai Cymry oedd ei harlunwyr, a mynnai fod Richard Wilson a'r cerflunydd mawr John Gibson o Gonwy yn cael eu hanrhydeddu fel y Cymry yr oeddynt. Gydag eraill gweithiodd yn galed i gadw i Gymru gasgliad ei gyfaill, yr arlunydd adar Charles Tunnicliffe, a ddaeth yn sylfaen i Oriel Ynys Môn. Darlithiodd ar gelf ledled Cymru, bu ddwywaith yn Llywydd yr Academi Frenhinol Gymreig, a chroesawodd ddosbarthiadau dirifedi o blant ysgol i'w gartref a'i stiwdio ym Mhwllfanogl.[[cite:f9c-dwb-kyffin]]",
        "Daeth anrhydeddau iddo ym Môn y naill ar ôl y llall: gradd er anrhydedd gan Brifysgol Cymru yn 1978, yr OBE yn 1983, Dirprwy Raglaw Gwynedd yn 1987, a medal y Cymmrodorion yn 1991, cyn y marchogaeth yn 1999. Yn Llundain dangosodd Oriel Thackeray ei waith am ddeng mlynedd ar hugain o 1975.[[cite:f9c-dwb-kyffin]]",
        "## Oriel Kyffin Williams",
        "Rhoddodd Cymru ffarwel deilwng iddo. Cynhaliwyd ei angladd ar 11 Medi 2006 yng Nghadeirlan Bangor, lle bu ei daid yn ganghellor, dan arweiniad Archesgob Cymru, Barry Morgan. Mae ei garreg fedd yn Llanfair-yng-Nghornwy, a gynlluniwyd gan ei gyfaill y cerflunydd Ieuan Rees, yn garreg blaen o lechen Aberllefenni.[[cite:f9c-dwb-kyffin]]",
        "Ar 18 Gorffennaf 2008 agorwyd Oriel Kyffin Williams yn Oriel Ynys Môn yn Llangefni, y dref lle y'i ganed, yn gofeb barhaol iddo.[[cite:f9c-dwb-kyffin]] Yno, ymhlith y mynyddoedd a'r moroedd a osododd ar gynfas â'i gyllell balet, daeth y bachgen o Danygraig adref am byth."],
)

_c("f9c-richmond-dee", ("Richmond local history", "Hanes lleol Richmond"), "Elizabeth I and Dr John Dee",
   ("London Borough of Richmond upon Thames, local history notes", "Bwrdeistref Richmond upon Thames, nodiadau hanes lleol"),
   ("Dee lived at Mortlake from 1565 to 1595, except 1583-1589 when he travelled in Europe; he was taken into Elizabeth's "
    "service almost at once after her accession; she often called at his riverside house on her way to and from Richmond, "
    "and he was summoned to court at Richmond, Windsor or elsewhere whenever she wanted his advice; in November 1577 he was "
    "called to Windsor when a comet appeared; on 3 October 1580 he went to Richmond, the queen having asked him to find out "
    "what lands, such as Greenland and Newfoundland, she could call hers; on 11 February 1583 she called on him on her way to "
    "dine with Walsingham at Barn Elms; in 1589 she called him home, and he had an audience at Richmond on 19 December; in "
    "1590 they met three times; he was made warden of Manchester College in April 1595 and did not return to Mortlake until "
    "1604; John Aubrey described him as tall, slender and handsome, with a beard 'as white as milke', in a gown 'like an "
    "artist's gowne', and wrote 'A mighty good man he was'.",
    "Bu Dee yn byw ym Mortlake o 1565 hyd 1595, ac eithrio 1583-1589 pan deithiai yn Ewrop; galwai'r frenhines yn aml yn ei "
    "dŷ; ar 3 Hydref 1580 gofynnodd iddo pa diroedd, megis yr Ynys Las a Newfoundland, y gallai eu galw'n eiddo iddi; "
    "disgrifiodd John Aubrey ef: 'A mighty good man he was'."),
   "https://www.richmond.gov.uk/elizabeth_i_and_dr_john_dee")
_c("f9c-cpat-flipre", ("CPAT", "CPAT"), "Flint in the prehistoric, Roman and early medieval periods", _CPAT,
   ("Writing in 1574 of the Croes-ati area by Flint, John Dee noted that 'in ancient tyme stode a town . . . now utterly "
    "defaced, no ruyn thereof or monument appearing', and he mentions 'an old cross which place is called Adecross'; the "
    "Domesday hundred of Atiscros is named after this cross, Croes-ati; Edward Lhuyd wrote of it again in 1699; the site of "
    "the Roman lead-working settlement at Pentre Ffwrndan lay there.",
    "Yn 1574 nododd John Dee am ardal Croes-ati ger y Fflint fod tref wedi sefyll yno gynt, a soniodd am hen groes o'r enw "
    "Adecross; ar ôl y groes hon yr enwyd cantref Atiscros yn Llyfr Domesday; ysgrifennodd Edward Lhuyd amdani yn 1699."),
   "https://heneb.org.uk/archive/cpat/ycom/flint/flipre.htm")

ADD["person:john-dee"] = dict(
    en=["## The House at Mortlake",
        "Before Manchester, the heart of Dee’s life was his house by the Thames. He lived at Mortlake from 1565 until 1595, except for six years between 1583 and 1589 when he was travelling in Europe. Elizabeth had taken him into her service almost as soon as she came to the throne, and his riverside house was often visited by the queen as she went to and from her palace at Richmond. Whenever she wanted his advice, he was summoned to court, at Richmond, at Windsor or wherever she might be. When a comet suddenly appeared in November 1577 and troubled the court, it was Dee who was called to Windsor.[[cite:f9c-richmond-dee]]",
        "## The Lands in the West",
        "His learning in maps and navigation made him the queen’s guide to the new world across the Atlantic. On 3 October 1580 he went to Richmond because Elizabeth had asked him to find out what lands, such as Greenland and Newfoundland, she was entitled to call her own.[[cite:f9c-richmond-dee]] It was the same vision that runs through his General and Rare Memorials, of a British realm upon the sea. On 11 February 1583, on her way from Richmond to dine with her secretary Walsingham at Barn Elms, the queen called on him again.[[cite:f9c-richmond-dee]]",
        "## A Welshman Among the Ruins",
        "Dee’s love of the past reached into the Wales of his fathers. In 1574 he wrote of the land by Croes-ati, just outside Flint, that ‘in ancient tyme stode a town . . . now utterly defaced, no ruyn thereof or monument appearing’, and he recorded ‘an old cross which place is called Adecross’. It was the cross that had given its name to the old hundred of Atiscros in Domesday Book, and the place where Roman lead had been worked long before. More than a century later Edward Lhuyd, another scholar of Welsh blood, wrote of the same cross.[[cite:f9c-cpat-flipre]]",
        "## Home from Europe",
        "In September 1583 Dee went abroad, and he stayed away for six years. It was Elizabeth herself who called him home, and on 19 December 1589 he had an audience with her at Richmond. In November and December 1590 the queen met him three times more. In April 1595 she made him warden of the college at Manchester, and he did not come back to Mortlake until 1604.[[cite:f9c-richmond-dee]]",
        "The antiquary John Aubrey left a picture of him in his Brief Lives: tall and slender, with ‘a very cleare rosie complexion’ and ‘a long beard as white as milke’, dressed in a gown ‘like an artist’s gowne, with hanging sleeves’. ‘A very handsome man’, Aubrey wrote, and ‘a mighty good man he was’.[[cite:f9c-richmond-dee]] So the grandson of Bedo Ddu of Radnorshire is remembered: the queen’s philosopher, the teacher of navigators, and a Welshman proud of his line from Rhodri Mawr."],
    cy=["## Y tŷ ym Mortlake",
        "Cyn Manceinion, calon bywyd Dee oedd ei dŷ ar lan Tafwys. Bu'n byw ym Mortlake o 1565 hyd 1595, ac eithrio chwe blynedd rhwng 1583 a 1589 pan oedd yn teithio yn Ewrop. Roedd Elisabeth wedi ei gymryd i'w gwasanaeth bron cyn gynted ag y daeth i'r orsedd, a byddai'r frenhines yn galw'n aml yn ei dŷ ar lan yr afon wrth fynd a dod o'i phalas yn Richmond. Pryd bynnag y dymunai ei gyngor, gelwid ef i'r llys, i Richmond, i Windsor neu ble bynnag y byddai hi. Pan ymddangosodd seren gynffon yn sydyn ym mis Tachwedd 1577 a pheri pryder i'r llys, Dee a alwyd i Windsor.[[cite:f9c-richmond-dee]]",
        "## Y tiroedd yn y gorllewin",
        "Gwnaeth ei ddysg mewn mapiau a mordwyo ef yn arweinydd i'r frenhines at y byd newydd dros yr Iwerydd. Ar 3 Hydref 1580 aeth i Richmond am fod Elisabeth wedi gofyn iddo ddarganfod pa diroedd, megis yr Ynys Las a Newfoundland, y gallai hi eu hawlio'n eiddo iddi.[[cite:f9c-richmond-dee]] Yr un weledigaeth sy'n rhedeg drwy ei General and Rare Memorials, o deyrnas Brydeinig ar y môr. Ar 11 Chwefror 1583, ar ei ffordd o Richmond i giniawa gyda'i hysgrifennydd Walsingham yn Barn Elms, galwodd y frenhines heibio iddo eto.[[cite:f9c-richmond-dee]]",
        "## Cymro ymhlith yr adfeilion",
        "Cyrhaeddodd cariad Dee at y gorffennol i mewn i Gymru ei dadau. Yn 1574 ysgrifennodd am y tir ger Croes-ati, ychydig y tu allan i'r Fflint, fod tref wedi sefyll yno yn yr hen amser ond ei bod bellach wedi'i dileu'n llwyr, heb adfail na chofeb ar ôl, a chofnododd 'an old cross which place is called Adecross'. Dyma'r groes a roddodd ei henw i hen gantref Atiscros yn Llyfr Domesday, a'r lle y gweithiwyd plwm gan y Rhufeiniaid ymhell cyn hynny. Dros ganrif yn ddiweddarach ysgrifennodd Edward Lhuyd, ysgolhaig arall o waed Cymreig, am yr un groes.[[cite:f9c-cpat-flipre]]",
        "## Adref o Ewrop",
        "Ym mis Medi 1583 aeth Dee dramor, ac arhosodd i ffwrdd am chwe blynedd. Elisabeth ei hun a'i galwodd adref, ac ar 19 Rhagfyr 1589 cafodd wrandawiad ganddi yn Richmond. Ym mis Tachwedd a Rhagfyr 1590 cyfarfu'r frenhines ag ef deirgwaith eto. Ym mis Ebrill 1595 gwnaeth hi ef yn warden y coleg ym Manceinion, ac ni ddaeth yn ôl i Mortlake tan 1604.[[cite:f9c-richmond-dee]]",
        "Gadawodd yr hynafiaethydd John Aubrey ddarlun ohono yn ei Brief Lives: tal a main, â gwedd lân, rosliw a barf hir 'as white as milke', mewn gŵn tebyg i ŵn arlunydd, â llewys llaes. 'A very handsome man', meddai Aubrey, ac 'a mighty good man he was', gŵr da iawn oedd ef.[[cite:f9c-richmond-dee]] Felly y cofir ŵyr Bedo Ddu o Faesyfed: athronydd y frenhines, athro'r morwyr, a Chymro balch o'i ach o Rodri Mawr."],
)

_c("f9c-dwb-ifor", ("DWB", "Y Bywgraffiadur"), "Williams, Sir Ifor (1881–1965), Welsh scholar",
   ("Sir Thomas Parry, Dictionary of Welsh Biography, National Library of Wales",
    "Syr Thomas Parry, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He won the prize for an essay on spoken Welsh at the Caernarfon National Eisteddfod of 1906 and lectured on it for "
    "years; in 1907 he wrote on local place-names in Y Gwyliwr; in 1949, at the request of I. A. Richards and O. G. S. "
    "Crawford, he wrote on 118 names in the Ravenna Cosmography; he edited Ieuan Deulwyn (1909, 200 copies), wrote on "
    "Dafydd ap Gwilym's dates in 1909, studied Sir Rhys ap Gruffudd and Einion Offeiriad, author of the first treatise on "
    "Welsh grammar and prosody, and edited Cywyddau Iolo Goch ac Eraill (1925), Dafydd Nanmor (1923) and Guto'r Glyn "
    "(1939); in his John Rhŷs Memorial Lecture of 1933 he set out his view that the englynion are what remains of sagas "
    "partly in verse and partly in prose, kept by word of mouth, telling of Llywarch, old and bereft of his sons, and of "
    "Heledd grieving for the court of her brother Cynddylan, both dated about 850; he showed that parts of Y Gododdin were "
    "written down in the ninth or tenth century after long oral life, and that the battle of Catraeth was fought about 600; "
    "he was President of the Anglesey Historical Society 1939-54 and of the Cambrian Archaeological Association in 1949; "
    "he preached on Sundays for many years and inspired his students; he married Myfanwy Jones of Cae-glas, Pontllyfni, in "
    "1913, and they had a daughter and a son.",
    "Enillodd wobr am draethawd ar y Gymraeg lafar yn Eisteddfod Caernarfon 1906; ysgrifennodd ar 118 o enwau Cosmograffeg "
    "Ravenna yn 1949; golygodd Ieuan Deulwyn, Dafydd Nanmor a Guto'r Glyn; yn 1933 cynigiodd mai gweddillion sagâu ar lafar "
    "yw'r englynion, am Lywarch ac am Heledd, tua 850; dangosodd mai tua 600 yr ymladdwyd brwydr Catraeth; pregethai ar y "
    "Sul; priododd Myfanwy Jones o Gae-glas, Pontllyfni, yn 1913."),
   "https://biography.wales/article/s2-WILL-IFO-1881")

ADD["person:ifor-williams"] = dict(
    en=["## The Welsh of Everyday Speech",
        "Behind those honours lay a love of Welsh that began not in old books but in the speech of his own people. At the National Eisteddfod at Caernarfon in 1906, the year he took his degree in Welsh, he won the prize for an essay on spoken Welsh, and for many years afterwards he lectured on it to Welsh societies. In 1907 he wrote notes on the place-names of his home district for Y Gwyliwr, the paper of Tre-garth and Bethesda, and long after, in 1949, the scholars I. A. Richards and O. G. S. Crawford asked him to write on the 118 names of Britain found in the Ravenna Cosmography.[[cite:f9c-dwb-ifor]]",
        "## The World of Dafydd ap Gwilym",
        "His work on Dafydd ap Gwilym led him on into the age of the great poets. In 1909 he wrote on the dates of Dafydd’s life, and his search for Dafydd’s kinsman and friend, Sir Rhys ap Gruffudd, brought him to Einion Offeiriad, the poet who sang Sir Rhys’s praise and wrote the first treatise on Welsh grammar and the art of verse. For his students he edited Cywyddau Iolo Goch ac Eraill in 1925, with Thomas Roberts and Henry Lewis, and he saw into print the poems of Dafydd Nanmor in 1923 and of Guto’r Glyn in 1939.[[cite:f9c-dwb-ifor]]",
        "## Heledd and the Court of Cynddylan",
        "From there he went back to the oldest poems of all. In 1933 he gave the John Rhŷs Memorial Lecture to the British Academy, and in it he set out his view that the englynion once given to Llywarch Hen are what remains of old stories told partly in verse and partly in prose and kept alive by word of mouth. One tells of Llywarch, old and grieving for the sons he has lost; the other of Heledd, mourning over the empty court of her brother Cynddylan. He dated both to about 850.[[cite:f9c-dwb-ifor]]",
        "With Y Gododdin he did the same patient work. He showed that the language of parts of the poem proves it was written down in the ninth or tenth century, after a long life on the lips of the people, and that what it tells agrees with all that is known of the north of Britain in the sixth century. So the battle of Catraeth, he concluded, was fought about the year 600.[[cite:f9c-dwb-ifor]]",
        "## Scholar and Preacher",
        "He gave little time to public life outside learning, but he served the bodies that cared for the past of Wales: he was President of the Anglesey Historical Society from 1939 to 1954 and of the Cambrian Archaeological Association in 1949. He was a true son of Welsh Nonconformity and preached on Sundays for many years, and he lectured to Welsh societies in every part of the country, always able to hold his listeners. In the lecture room at Bangor his great learning and his gift for making things clear inspired his students.[[cite:f9c-dwb-ifor]]",
        "In 1913 he married Myfanwy Jones of Cae-glas, Pontllyfni, in Arfon, and they had a daughter and a son.[[cite:f9c-dwb-ifor]] The quarryman’s son from Tregarth never left his own corner of Gwynedd for long, yet from Bangor he gave back to all of Wales the voices of Aneirin, Taliesin and Heledd."],
    cy=["## Cymraeg bob dydd",
        "Y tu ôl i'r anrhydeddau hynny roedd cariad at y Gymraeg a ddechreuodd nid mewn hen lyfrau ond yn lleferydd ei bobl ei hun. Yn yr Eisteddfod Genedlaethol yng Nghaernarfon yn 1906, y flwyddyn y graddiodd yn y Gymraeg, enillodd y wobr am draethawd ar y Gymraeg lafar, ac am flynyddoedd lawer wedyn bu'n darlithio arni i gymdeithasau Cymraeg. Yn 1907 ysgrifennodd nodiadau ar enwau lleoedd ei fro i'r Gwyliwr, papur Tre-garth a Bethesda, ac ymhen hir a hwyr, yn 1949, gofynnodd yr ysgolheigion I. A. Richards ac O. G. S. Crawford iddo ysgrifennu ar y 118 o enwau Prydain a geir yng Nghosmograffeg Ravenna.[[cite:f9c-dwb-ifor]]",
        "## Byd Dafydd ap Gwilym",
        "Arweiniodd ei waith ar Ddafydd ap Gwilym ef ymlaen i oes y beirdd mawr. Yn 1909 ysgrifennodd ar ddyddiadau bywyd Dafydd, a daeth ei chwilio am Syr Rhys ap Gruffudd, câr a chyfaill Dafydd, ag ef at Einion Offeiriad, y bardd a ganodd fawl Syr Rhys ac a ysgrifennodd y traethawd cyntaf ar ramadeg a cherdd dafod y Gymraeg. I'w fyfyrwyr golygodd Cywyddau Iolo Goch ac Eraill yn 1925, gyda Thomas Roberts a Henry Lewis, a gwelodd gerddi Dafydd Nanmor drwy'r wasg yn 1923 a cherddi Guto'r Glyn yn 1939.[[cite:f9c-dwb-ifor]]",
        "## Heledd a llys Cynddylan",
        "Oddi yno aeth yn ôl at yr hynaf o'r cerddi i gyd. Yn 1933 traddododd Ddarlith Goffa John Rhŷs i'r Academi Brydeinig, ac ynddi gosododd allan ei farn mai'r hyn sy'n weddill o hen storïau, a adroddid yn rhannol ar gân ac yn rhannol mewn rhyddiaith ac a gadwyd yn fyw ar lafar, yw'r englynion a briodolwyd unwaith i Lywarch Hen. Mae un yn sôn am Lywarch, yn hen ac yn galaru am y meibion a gollodd; a'r llall am Heledd, yn galaru uwch llys gwag ei brawd Cynddylan. Dyddiodd y ddwy i tua 850.[[cite:f9c-dwb-ifor]]",
        "Gyda'r Gododdin gwnaeth yr un gwaith amyneddgar. Dangosodd fod iaith rhannau o'r gerdd yn profi iddi gael ei hysgrifennu yn y nawfed neu'r ddegfed ganrif, wedi oes hir ar wefusau'r bobl, a bod yr hyn a ddywed yn cytuno â'r cyfan sy'n hysbys am ogledd Prydain yn y chweched ganrif. Felly, meddai, ymladdwyd brwydr Catraeth tua'r flwyddyn 600.[[cite:f9c-dwb-ifor]]",
        "## Ysgolhaig a phregethwr",
        "Ychydig o amser a roddodd i fywyd cyhoeddus y tu allan i ddysg, ond gwasanaethodd y cyrff a ofalai am orffennol Cymru: bu'n Llywydd Cymdeithas Hanes Môn o 1939 hyd 1954 ac yn Llywydd Cymdeithas Hynafiaethau Cymru yn 1949. Roedd yn fab go iawn i Anghydffurfiaeth Gymreig a bu'n pregethu ar y Sul am flynyddoedd lawer, a darlithiodd i gymdeithasau Cymraeg ym mhob rhan o'r wlad, bob amser yn gallu dal ei wrandawyr. Yn ystafell ddarlithio Bangor ysbrydolwyd ei fyfyrwyr gan ei ddysg fawr a'i ddawn i wneud pethau'n glir.[[cite:f9c-dwb-ifor]]",
        "Yn 1913 priododd Myfanwy Jones o Gae-glas, Pontllyfni, yn Arfon, a chawsant ferch a mab.[[cite:f9c-dwb-ifor]] Ni adawodd mab y chwarelwr o Dregarth ei gornel ei hun o Wynedd am yn hir, ac eto o Fangor rhoddodd yn ôl i Gymru gyfan leisiau Aneirin, Taliesin a Heledd."],
)

ADD["battle:cogwy"] = dict(
    en=["## The House of Cyndrwyn",
        "The princes who rode out to Cogwy were one family, and the old books of the saints of Wales remember them. Cyndrwyn was prince of that part of old Powys that held the valley of the Severn above Shrewsbury, and one of his children was the valiant Cynddylan, who came after him. Another son was Morfael, whose name is set down as Mormayl in the Old Welsh pedigrees of Harleian manuscript 3859, and a third was Caranfael, who lived at Llystinwynnan in Caereinion.[[cite:sp-heledd-kin]]",
        "When the sons of Cyndrwyn fell defending the town of Tren, Caranfael among them, his three sons, Llwchaiarn, Aelhaiarn and Cynhaiarn, lost their inheritance and gave their lives to the church instead.[[cite:sp-heledd-kin]] So the house that fought beside Penda gave Wales three saints.",
        "## The Raid on Caer Lwytgoed",
        "The elegy for Cynddylan is older than the Heledd poems that mourn the same sorrow: it comes from the seventh century itself, though it is found only in later manuscripts. Besides the son of Pyd, who was most likely Penda, it tells of a raid on Caer Lwytgoed, the place the English call Lichfield, in the heart of Mercia, where Morfael carried off fifteen hundred cattle and eighty stallions.[[cite:g83-wcd-cynddylan]]",
        "The same elegy calls Cynddylan’s brothers ‘the young whelps of great Arthur, the mighty fortress’, and Jenny Rowland, who has studied these poems more closely than anyone, judged that it was probably made in the east of Powys not long after Cynddylan’s death in 655.[[cite:g83-mj-cynddylan]] To the poet, the men of Pengwern stood in the line of Arthur.",
        "## Maes yr Onnen",
        "The name of the battle lived on in the fields around Oswestry. The Historia Brittonum, the History of the Britons, speaks of bellum Cocboy, the battle of Cogwy, in which Oswald was slain fighting Penda, and the site is almost certainly Oswestry. When Edward Lhuyd went through the district in 1699 he wrote down a local saying about Treflach, just outside the town: ‘There was a great battle at Maes yr Owen in Treflach’. The scholar A. W. Wade-Evans thought that ‘Owen’ should be read ‘Onnen’, the ash tree, so that the field took its name from Oswald’s tree itself.[[cite:b3b-wcd-cogwy]]",
        "So the day of 642 is remembered three ways: in Bede’s pages and the Welsh Annals, in the stones of Oswald’s church and well, and in the verses of Powys that honour Cynddylan and his brothers. A thousand years after the battle the people of Treflach still knew that a great fight had been fought in their fields, where the men of Powys stood with Penda and the mightiest king in Britain fell."],
    cy=["## Tŷ Cyndrwyn",
        "Un teulu oedd y tywysogion a farchogodd i Gogwy, ac mae hen lyfrau saint Cymru yn eu cofio. Cyndrwyn oedd tywysog y rhan honno o'r hen Bowys a ddaliai ddyffryn Hafren uwchlaw Amwythig, ac un o'i blant oedd y dewr Gynddylan, a ddaeth ar ei ôl. Mab arall oedd Morfael, y cofnodir ei enw fel Mormayl yn achau Hen Gymraeg llawysgrif Harley 3859, a thrydydd oedd Caranfael, a drigai yn Llystinwynnan yng Nghaereinion.[[cite:sp-heledd-kin]]",
        "Pan syrthiodd meibion Cyndrwyn yn amddiffyn tref Tren, Caranfael yn eu plith, collodd ei dri mab, Llwchaearn, Aelhaearn a Chynhaearn, eu hetifeddiaeth a rhoi eu bywydau i'r eglwys yn hytrach.[[cite:sp-heledd-kin]] Felly rhoddodd y tŷ a ymladdodd ochr yn ochr â Phenda dri sant i Gymru.",
        "## Y cyrch ar Gaer Lwytgoed",
        "Mae Marwnad Cynddylan yn hŷn na cherddi Heledd sy'n galaru am yr un tristwch: daw o'r seithfed ganrif ei hun, er mai mewn llawysgrifau diweddarach yn unig y'i ceir. Heblaw am fab Pyd, sef Penda yn fwyaf tebyg, mae'n sôn am gyrch ar Gaer Lwytgoed, y lle a elwir gan y Saeson yn Lichfield, ym mherfedd Mersia, lle y dygodd Morfael bymtheg cant o wartheg a phedwar ugain o feirch.[[cite:g83-wcd-cynddylan]]",
        "Mae'r un farwnad yn cymharu brodyr Cynddylan â chenawon Arthur fawr, a barnodd Jenny Rowland, a astudiodd y cerddi hyn yn fanylach na neb, iddi gael ei llunio yn nwyrain Powys yn fuan wedi marw Cynddylan yn 655.[[cite:g83-mj-cynddylan]] I'r bardd, roedd gwŷr Pengwern yn sefyll yn llinach Arthur.",
        "## Maes yr Onnen",
        "Bu enw'r frwydr fyw yn y caeau o gwmpas Croesoswallt. Mae'r Historia Brittonum, Hanes y Brythoniaid, yn sôn am bellum Cocboy, brwydr Cogwy, pan laddwyd Oswald yn ymladd yn erbyn Penda, a Chroesoswallt yw'r safle bron yn sicr. Pan aeth Edward Lhuyd drwy'r ardal yn 1699 cofnododd ddywediad lleol am Dreflach, ychydig y tu allan i'r dref: 'There was a great battle at Maes yr Owen in Treflach', bu brwydr fawr ym Maes yr Owen yn Nhreflach. Credai'r ysgolhaig A. W. Wade-Evans y dylid darllen 'Owen' fel 'Onnen', y goeden onnen, fel bod y maes wedi cael ei enw o goeden Oswald ei hun.[[cite:b3b-wcd-cogwy]]",
        "Felly cofir dydd 642 mewn tair ffordd: yn nhudalennau Beda a'r Annales Cambriae, yng ngherrig eglwys a ffynnon Oswald, ac ym mhenillion Powys sy'n anrhydeddu Cynddylan a'i frodyr. Fil o flynyddoedd wedi'r frwydr roedd pobl Treflach yn dal i wybod bod ymladd mawr wedi bod yn eu caeau, lle y safodd gwŷr Powys gyda Phenda ac y syrthiodd brenin cryfaf Prydain."],
)

