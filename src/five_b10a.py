"""Five-minute top-ups, batch b10a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ================================================================ saints/brycheiniog
_c("f10a-asc-916", ("Anglo-Saxon Chronicle", "Cronicl yr Eingl-Sacsoniaid"),
   "The Anglo-Saxon Chronicle, vol. II (translation), the year 916",
   ("The Anglo-Saxon Chronicle, ed. and trans. Benjamin Thorpe, 1861", "The Anglo-Saxon Chronicle, gol. a chyf. Benjamin Thorpe, 1861"),
   ("Under 916: abbot Ecgbriht was slain guiltless before Midsummer, on 16 June, the feast of St Ciricus; ‘and three nights "
    "after, Æthelflæd sent a force into Wales, and took Brecknock by storm, and there captured the king’s wife with four "
    "and thirty persons’; the index names the place Brecenanmere.",
    "Dan 916: lladdwyd yr abad Ecgbriht yn ddieuog cyn canol haf, ar 16 Mehefin, gŵyl Sant Ciricus; ‘a thair noson wedyn "
    "anfonodd Æthelflæd lu i Gymru, a chymryd Brycheiniog drwy ymosod, a dal yno wraig y brenin gyda phedwar ar ddeg ar "
    "hugain o bobl’; mae’r mynegai’n enwi’r lle yn Brecenanmere."),
   "https://archive.org/details/anglosaxonchron02thor")

ADD["saints:brycheiniog"] = dict(
    en=[
        "## The King’s Island in Llyn Syfaddan",
        "The clas of Llangors looked out over Llyn Syfaddan, and on that same water the kings of Brycheiniog had a home of "
        "their own. Close to the north shore lies Bwlc Islet, an island made by hand, about 42 metres long and 29 wide. It was "
        "first explored in 1868, and when it was surveyed and dug again between 1989 and 1992 it was shown to have been lived "
        "on in the late eighth and early ninth centuries AD.[[cite:d1s-coflein-llangors]]",
        "The historian J. E. Lloyd called it a crannog, using the Irish name for such a lake dwelling, and in his day it was "
        "the only one known in Wales. He was sure that it was a royal stronghold of the kings of Brycheiniog.[[cite:g81-lloyd1-llangors]]",
        "Its end is told in the English chronicle. In the summer of AD 916 an English abbot named Ecgbriht was killed, though "
        "he had done no wrong, and three nights later Æthelflæd, Lady of the Mercians, sent an army into Wales. It took "
        "Brecenanmere by storm and carried away the king’s wife with thirty-four of her people.[[cite:f10a-asc-916]] The king "
        "of the land was most probably Tewdwr ab Elise, and it was the antiquary William Camden who first saw that the "
        "Brecenanmere of the chronicle must be Llangors Lake.[[cite:g81-lloyd1-llangors]]",
        "## The Birds of the Lake",
        "Two centuries later the lake was still a place where men remembered the right of the true princes of Wales. Gerald "
        "of Wales lived nearby at Llanddew as Archdeacon of Brecon,[[cite:s3-lloyd1-brycheiniog]] and he wrote of Llyn "
        "Syfaddan with real pleasure: it gave the people pike, perch, trout, tench and eels.[[cite:b3c-gerald-syfaddan]]",
        "He also set down what happened there in the reign of Henry I. Gruffudd, son of Rhys ap Tewdwr, was passing the lake "
        "with Milo, earl of Hereford, and Payn fitz John. Milo told him of an ancient saying in Wales, that if the natural "
        "prince of the country came to this lake and ordered the birds to sing, they would obey him at once. The two Norman "
        "lords gave their orders, and the birds took no notice. Then Gruffudd knelt and prayed, and in God’s name he commanded "
        "the birds to declare whether he came in a true line from the natural princes of Wales.[[cite:b3c-gerald-syfaddan]]",
        "At once, Gerald wrote, the birds beat the water with their wings and cried aloud, and proclaimed him. When the story "
        "reached the king of England, he said that it was no wonder, for the Cymry are known to be the rightful inheritors of "
        "this land.[[cite:b3c-gerald-syfaddan]]",
        "So the lake of Brycheiniog keeps both memories: the island court of the kings who traced their line back to Brychan "
        "through his son Rhain Dremrudd,[[cite:s3-lloyd1-brycheiniog]] and the birds that knew a true prince. Around its "
        "shore the churches of Brychan’s family still stand, among them Llangasty, the church of Gastyn, who baptised Cynog, "
        "the eldest son of Brychan.[[cite:sp-cynog-lbs]]",
    ],
    cy=[
        "## Ynys y brenin yn Llyn Syfaddan",
        "Edrychai clas Llan-gors dros Lyn Syfaddan, ac ar yr un dŵr hwnnw roedd gan frenhinoedd Brycheiniog gartref eu hunain. "
        "Yn agos at y lan ogleddol mae Ynys Bwlc, ynys a godwyd â llaw, tua 42 metr o hyd a 29 o led. Fe’i harchwiliwyd gyntaf "
        "yn 1868, a phan gafodd ei harolygu a’i chloddio eto rhwng 1989 a 1992 dangoswyd bod pobl yn byw arni ar ddiwedd yr "
        "wythfed ganrif a dechrau’r nawfed ganrif OC.[[cite:d1s-coflein-llangors]]",
        "Galwodd yr hanesydd J. E. Lloyd hi’n grannog, gan ddefnyddio’r enw Gwyddeleg am annedd o’r fath ar lyn, ac yn ei ddydd "
        "ef hon oedd yr unig un a wyddid amdani yng Nghymru. Roedd yn sicr mai amddiffynfa frenhinol brenhinoedd Brycheiniog "
        "ydoedd.[[cite:g81-lloyd1-llangors]]",
        "Adroddir ei diwedd yn y cronicl Saesneg. Yn haf 916 OC lladdwyd abad o Sais o’r enw Ecgbriht, er na wnaethai ddim o’i "
        "le, a thair noson yn ddiweddarach anfonodd Æthelflæd, Arglwyddes Mersia, lu i Gymru. Cymerodd Brecenanmere drwy "
        "ymosod, a chludo ymaith wraig y brenin gyda phedwar ar ddeg ar hugain o’i phobl.[[cite:f10a-asc-916]] Brenin y wlad "
        "oedd Tewdwr ab Elise, yn ôl pob tebyg, a’r hynafiaethydd William Camden a welodd gyntaf mai Llyn Syfaddan oedd "
        "Brecenanmere y cronicl.[[cite:g81-lloyd1-llangors]]",
        "## Adar y llyn",
        "Ddwy ganrif yn ddiweddarach roedd y llyn yn dal yn lle i gofio hawl gwir dywysogion Cymru. Roedd Gerallt Gymro yn byw "
        "gerllaw yn Llanddew fel Archddiacon Aberhonddu,[[cite:s3-lloyd1-brycheiniog]] ac ysgrifennodd am Lyn Syfaddan gyda "
        "gwir bleser: rhoddai i’r bobl benhwyaid, draenogiaid, brithyllod, ysgretennod a llyswennod.[[cite:b3c-gerald-syfaddan]]",
        "Cofnododd hefyd beth a ddigwyddodd yno yn nheyrnasiad Harri I. Roedd Gruffudd, mab Rhys ap Tewdwr, yn mynd heibio i’r "
        "llyn gyda Milo, iarll Henffordd, a Payn fitz John. Dywedodd Milo wrtho am hen ddywediad yng Nghymru, pe deuai "
        "tywysog naturiol y wlad at y llyn hwn a gorchymyn i’r adar ganu, y byddent yn ufuddhau iddo ar unwaith. Rhoddodd y "
        "ddau arglwydd Normanaidd eu gorchmynion, ac ni chymerodd yr adar sylw. Yna penliniodd Gruffudd a gweddïo, ac yn enw "
        "Duw gorchmynnodd i’r adar ddatgan a oedd ef o linach wir tywysogion naturiol Cymru.[[cite:b3c-gerald-syfaddan]]",
        "Ar unwaith, ysgrifennodd Gerallt, curodd yr adar y dŵr â’u hadenydd a gweiddi’n uchel, a’i gyhoeddi’n dywysog. Pan "
        "gyrhaeddodd yr hanes frenin Lloegr, dywedodd nad oedd ryfedd, oherwydd fe wyddys mai’r Cymry yw gwir etifeddion y "
        "wlad hon.[[cite:b3c-gerald-syfaddan]]",
        "Felly mae llyn Brycheiniog yn cadw’r ddau gof: llys ynys y brenhinoedd a olrheiniai eu llinach yn ôl at Frychan drwy "
        "ei fab Rhain Dremrudd,[[cite:s3-lloyd1-brycheiniog]] a’r adar a adwaenai wir dywysog. O gwmpas ei lannau saif "
        "eglwysi teulu Brychan o hyd, yn eu plith Llangasty, eglwys Gastyn, a fedyddiodd Gynog, mab hynaf Brychan.[[cite:sp-cynog-lbs]]",
    ],
)


# ================================================================ people/gwytherin
_c("f10a-cadw-llanvetherine", ("Cadw", "Cadw"),
   "Church of St James, Llanvetherine (listed building 1959)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("In a gently sloping churchyard in the centre of Llanvetherine; probably of early medieval origin, the outer walls of "
    "the chancel seeming older than those of the nave; largely late 15th century, the upper stage of the tower heightened, "
    "probably in the 16th; restored in 1870 by Charles Buckeridge, who renewed the nave wagon roof and rebuilt the chancel "
    "arch; red sandstone rubble; nave, chancel, west tower and south porch; the tower rises in three stages with a stair "
    "turret to the north-east, the belfry projecting on stone corbels under a castellated parapet; the chancel wagon roof "
    "is 15th century; the east window of 1905 keeps fragments of medieval glass; a north nave window of 1976 shows St "
    "James and St Gwitherin; each side of the altar are exceptionally fine early 17th-century tombstones, moved from their "
    "first place, with effigies of the Rev. David Powell (died 1621) and Mary Powell his wife; a brass of 1729 to Anne "
    "Stephens engraved by Devereux Parry; slate monuments by the Brute family to Mary Williams, Samuel Watkins and Thomas "
    "Davies; a floorstone to Anthony Powell and a monument to John Price (died 1705); the oak pulpit and low chancel screen have carved 20th-century Arts and Crafts panels of a celestial city and a ship under sail; the font is of about 1870, octagonal; listed for its surviving medieval fabric, including a good tower.",
    "Mewn mynwent sy’n goleddfu’n dyner yng nghanol Llanwytherin; tarddiad canoloesol cynnar yn ôl pob tebyg, a muriau allanol "
    "y gangell i’w gweld yn hŷn na rhai corff yr eglwys; o ddiwedd y 15fed ganrif gan mwyaf, a rhan uchaf y tŵr wedi’i "
    "chodi’n uwch, yn yr 16eg ganrif mae’n debyg; adferwyd yn 1870 gan Charles Buckeridge, a adnewyddodd do casgen corff yr "
    "eglwys ac ailgodi bwa’r gangell; rwbel tywodfaen coch; corff, cangell, tŵr gorllewinol a chyntedd deheuol; mae’r tŵr "
    "yn codi’n dri chymal gyda thyred grisiau i’r gogledd-ddwyrain, a’r clochdy’n ymwthio ar gorbelau carreg dan barapet "
    "castellog; mae to casgen y gangell o’r 15fed ganrif; mae ffenestr ddwyreiniol 1905 yn cadw darnau o wydr canoloesol; "
    "mae ffenestr yng ngogledd corff yr eglwys o 1976 yn dangos Sant Iago a Sant Gwytherin; o boptu’r allor mae beddfeini "
    "eithriadol o gain o ddechrau’r 17eg ganrif, wedi’u symud o’u lle cyntaf, gyda delwau’r Parch. David Powell (bu farw "
    "1621) a Mary Powell ei wraig; pres o 1729 i Anne Stephens wedi’i ysgythru gan Devereux Parry; cofebau llechen gan "
    "deulu Brute i Mary Williams, Samuel Watkins a Thomas Davies; carreg lawr i Anthony Powell a chofeb i John Price (bu farw 1705); mae gan y pulpud derw a’r sgrin isel baneli cerfiedig o’r 20fed ganrif yn null y Celfyddydau a Chrefftau, o ddinas nefol a llong dan hwyliau; mae’r bedyddfaen wythonglog o tua 1870; rhestredig am ei wead canoloesol, gan gynnwys tŵr da."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=1959")

_c("f10a-lewis-gwytherin", ("Lewis 1849", "Lewis 1849"),
   "A Topographical Dictionary of Wales: Gwytherin",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("Gwytherin, Denbighshire, 6 miles east-south-east of Llanrwst, 403 people; the sources of the Elwy, Aled and Alwen "
    "rise in the parish, and the village stands on the Elwy about two miles below its source; 3,559 acres, about 2,000 "
    "common; three lakes, Llyn Alwen, Llyn Moelfre and Llyn Aled; St Winifred is said to have retired here on Beuno’s "
    "death and put herself under the protection of St Elerius, finding a convent of nuns under Theonia, where she took "
    "the veil and later became abbess; the church is dedicated to St James, ‘or, as some with probability assert, to St. "
    "Gwytherin, who lived in the latter part of the sixth century’; it held the remains of Theonia and of St Winifred, "
    "whose relics were removed to Shrewsbury, and the wooden chest that held them is still kept; in the churchyard are four "
    "upright stones marking her grave, one of them inscribed.",
    "Gwytherin, sir Ddinbych, 6 milltir i’r dwyrain-de-ddwyrain o Lanrwst, 403 o bobl; mae tarddleoedd Elwy, Aled ac Alwen "
    "yn y plwyf, a saif y pentref ar Elwy tua dwy filltir islaw ei tharddiad; 3,559 erw, tua 2,000 yn gomin; tri llyn, Llyn "
    "Alwen, Llyn Moelfre a Llyn Aled; dywedir i Wenfrewi ddod yma ar farwolaeth Beuno a’i rhoi ei hun dan nawdd Eleri, gan "
    "gael lleiandy dan Theonia, lle cymerodd y fêl a dod wedyn yn abades; cysegrwyd yr eglwys i Sant Iago, ‘neu, fel y "
    "dywed rhai yn debygol, i Sant Gwytherin, a oedd yn byw yn rhan olaf y chweched ganrif’; ynddi roedd gweddillion Theonia "
    "a Gwenfrewi, y symudwyd ei chreiriau hi i Amwythig, a chedwir o hyd y gist bren a’u daliai; yn y fynwent mae pedair "
    "carreg unionsyth yn nodi ei bedd, ac arysgrif ar un ohonynt."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp393-396")

_c("f10a-lbs-gwenfrewi", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. III: S. Gwenfael and S. Gwenfrewi",
   ("S. Baring-Gould and J. Fisher, The Lives of the British Saints, vol. III, 1911",
    "S. Baring-Gould a J. Fisher, The Lives of the British Saints, cyf. III, 1911"),
   ("The early inscribed stone ‘Vinnemagli fili Senemagli’ stands at Gwytherin, Denbighshire; Gwenfrewi was made superior "
    "over eleven virgins at Gwytherin, and there she died and was buried by St Eleri; her relics were translated with great "
    "pomp to the abbey at Shrewsbury in 1138; Edward Lhuyd in 1699 sketched her tombstone in Capel Gwenfrewi at Gwytherin "
    "and her arch or shrine in the church; Capel Gwenfrewi stood within the churchyard a few yards south of the church "
    "until, as the terrier of 1749 says, it had been taken down some years before.",
    "Saif y garreg arysgrifenedig gynnar ‘Vinnemagli fili Senemagli’ yng Ngwytherin, sir Ddinbych; gwnaed Gwenfrewi’n ben "
    "ar un ar ddeg o wyryfon yng Ngwytherin, a bu farw yno a’i chladdu gan Sant Eleri; symudwyd ei chreiriau gyda rhwysg "
    "mawr i’r abaty yn Amwythig yn 1138; yn 1699 brasluniodd Edward Lhuyd ei beddfaen yng Nghapel Gwenfrewi yng Ngwytherin "
    "a’i bwa neu ei chysegrfa yn yr eglwys; safai Capel Gwenfrewi yn y fynwent ychydig lathenni i’r de o’r eglwys nes, fel "
    "y dywed teriar 1749, iddo gael ei dynnu i lawr rai blynyddoedd ynghynt."),
   "https://archive.org/details/livesofbritishsa03bariuoft")

ADD["person:gwytherin"] = dict(
    en=[
        "## The Church Above the Trothy",
        "The charter in the Book of Llandaf gave the church of Gueithirin to Llandaf with the land around it, and a church "
        "still stands on that ground, in a gently sloping churchyard in the centre of the village. It probably has early "
        "medieval origins, for the outer walls of the chancel seem older than those of the nave.[[cite:f10a-cadw-llanvetherine]]",
        "Most of the church that stands today was built late in the 1400s, of red sandstone rubble, with a nave, a chancel, a "
        "south porch and a west tower. The tower rises in three stages, with a stair turret at one corner, and its top was "
        "raised higher, probably in the 1500s. Its belfry stands out on stone corbels and is crowned with a battlemented "
        "parapet, and Cadw lists the church for its surviving medieval work, including this good tower.[[cite:f10a-cadw-llanvetherine]]",
        "Inside, the chancel still has its wagon roof of the 1400s. When the church was restored in 1870 by the architect "
        "Charles Buckeridge, the roof of the nave was renewed and the chancel arch rebuilt, but the old shape of the building "
        "was kept.[[cite:f10a-cadw-llanvetherine]]",
        "## Saints in the Glass",
        "The saint who gave the parish its name is remembered inside his church. A window in the north wall of the nave, "
        "made in 1976, shows Saint James and Saint Gwitherin together: the apostle of the later dedication beside the first "
        "saint of the place. In the east window, made in 1905, small pieces of medieval glass are set in the tracery.[[cite:f10a-cadw-llanvetherine]]",
        "On each side of the altar lies a tombstone of the early 1600s, carved with a full figure: the Reverend David Powell, "
        "who died in 1621, and Mary Powell his wife. Cadw calls them exceptionally fine. The walls keep the names of the people "
        "of the parish over the next two centuries, on a rare brass of 1729 to Anne Stephens, engraved by Devereux Parry, and "
        "on slate memorials cut by the Brute family, among them those of Mary Williams, Samuel Watkins and Thomas Davies.[[cite:f10a-cadw-llanvetherine]]",
        "The church has gained fine work in every age since. The oak pulpit and the low chancel screen carry carved panels "
        "of the twentieth century in the Arts and Crafts style, one showing a heavenly city and another a ship under sail, "
        "and the octagonal font was made about 1870, when the church was restored. In the chancel there is also a good "
        "floorstone to Anthony Powell, and on the south wall a monument to John Price, who died in 1705.[[cite:f10a-cadw-llanvetherine]]",
        "## Gwytherin in the Hills",
        "Far to the north, the other Gwytherin carries the same Latin name of Victorinus into the hills of Denbighshire. "
        "When Samuel Lewis described it in 1849, it was a mountain parish of 403 people (from the census of 1841), six miles from Llanrwst. The rivers "
        "Elwy, Aled and Alwen all rise within it, and the village stands on the Elwy about two miles below its source. Of its "
        "3,559 acres, some 2,000 were open common, and it held three fine lakes, Llyn Alwen, Llyn Moelfre and Llyn Aled.[[cite:f10a-lewis-gwytherin]]",
        "Lewis thought that its church, dedicated to Saint James, might once have belonged to a Saint Gwytherin of the late "
        "sixth century.[[cite:f10a-lewis-gwytherin]] The scholars of the Lives of the British Saints later showed that its "
        "first saint was Eleri, who is named ‘at Pennant Gwytherin in Rhufoniog’ in the old pedigrees of the saints.[[cite:sp-gwytherin-lbs]]",
        "## Gwenfrewi at Gwytherin",
        "It was to that quiet valley, Lewis wrote, that Gwenfrewi came after the death of Beuno. She put herself under the care "
        "of Eleri and found there a house of holy women led by Theonia. She took the veil among them, and when Theonia died "
        "she became their abbess.[[cite:f10a-lewis-gwytherin]] The Lives tell that she was set over eleven sisters at "
        "Gwytherin, and that there she died and was buried by Eleri. In 1138 her relics were carried with great honour to the "
        "abbey at Shrewsbury.[[cite:f10a-lbs-gwenfrewi]]",
        "Gwytherin kept her memory long after. Lewis saw the wooden chest that had held her relics, still kept in the church, "
        "and four upright stones in the churchyard that marked her grave, one of them inscribed.[[cite:f10a-lewis-gwytherin]] "
        "An early stone at Gwytherin bears the words Vinnemagli fili Senemagli, a name the scholars link with Gwynfael. When the "
        "great scholar Edward Lhuyd came in 1699, he sketched her tombstone in Capel Gwenfrewi, which stood a few yards south "
        "of the church, and her shrine inside it.[[cite:f10a-lbs-gwenfrewi]]",
        "So the name of Victorinus, given its Cymraeg form of Gwytherin, lives on at both ends of Wales: in the Trothy valley, where the "
        "saint himself is remembered in his own church and in its glass, and in the hills of Rhufoniog, where Eleri and "
        "Gwenfrewi made the ground holy.[[cite:sp-gwytherin-lbs]]",
    ],
    cy=[
        "## Yr eglwys uwchben Troddi",
        "Rhoddodd y siarter yn Llyfr Llandaf eglwys Gueithirin i Landaf gyda’r tir o’i chwmpas, ac mae eglwys yn sefyll ar y "
        "tir hwnnw o hyd, mewn mynwent sy’n goleddfu’n dyner yng nghanol y pentref. Mae’n debyg fod iddi wreiddiau "
        "canoloesol cynnar, oherwydd ymddengys muriau allanol y gangell yn hŷn na rhai corff yr eglwys.[[cite:f10a-cadw-llanvetherine]]",
        "Codwyd y rhan fwyaf o’r eglwys sy’n sefyll heddiw ar ddiwedd y 1400au, o rwbel tywodfaen coch, gyda chorff, cangell, "
        "cyntedd deheuol a thŵr gorllewinol. Mae’r tŵr yn codi’n dri chymal, gyda thyred grisiau mewn un gornel, a chodwyd ei "
        "ben yn uwch, yn y 1500au mae’n debyg. Mae ei glochdy’n ymwthio allan ar gorbelau carreg ac wedi’i goroni â pharapet "
        "castellog, ac mae Cadw’n rhestru’r eglwys am ei gwaith canoloesol sydd wedi goroesi, gan gynnwys y tŵr da hwn.[[cite:f10a-cadw-llanvetherine]]",
        "Y tu mewn, mae gan y gangell ei tho casgen o’r 1400au o hyd. Pan adferwyd yr eglwys yn 1870 gan y pensaer Charles "
        "Buckeridge, adnewyddwyd to corff yr eglwys ac ailgodwyd bwa’r gangell, ond cadwyd hen ffurf yr adeilad.[[cite:f10a-cadw-llanvetherine]]",
        "## Seintiau yn y gwydr",
        "Cofir y sant a roddodd ei enw i’r plwyf y tu mewn i’w eglwys. Mae ffenestr ym mur gogleddol corff yr eglwys, a "
        "wnaed yn 1976, yn dangos Sant Iago a Sant Gwytherin gyda’i gilydd: apostol y cysegriad diweddarach wrth ochr sant "
        "cyntaf y lle. Yn y ffenestr ddwyreiniol, a wnaed yn 1905, gosodwyd darnau bach o wydr canoloesol yn y rhwyllwaith.[[cite:f10a-cadw-llanvetherine]]",
        "O boptu’r allor gorwedd beddfaen o ddechrau’r 1600au, gyda delw lawn wedi’i cherfio arno: y Parchedig David Powell, "
        "a fu farw yn 1621, a Mary Powell ei wraig. Mae Cadw’n eu galw’n eithriadol o gain. Mae’r muriau’n cadw enwau pobl y "
        "plwyf dros y ddwy ganrif nesaf, ar bres prin o 1729 i Anne Stephens, a ysgythrwyd gan Devereux Parry, ac ar gofebau "
        "llechen a dorrwyd gan deulu Brute, yn eu plith rai Mary Williams, Samuel Watkins a Thomas Davies.[[cite:f10a-cadw-llanvetherine]]",
        "Mae’r eglwys wedi ennill gwaith cain ym mhob oes ers hynny. Mae’r pulpud derw a’r sgrin isel o flaen y gangell yn "
        "dwyn paneli cerfiedig o’r ugeinfed ganrif yn null y Celfyddydau a Chrefftau, un yn dangos dinas nefol ac un arall "
        "long dan hwyliau, a gwnaed y bedyddfaen wythonglog tua 1870, pan adferwyd yr eglwys. Yn y gangell hefyd mae carreg "
        "lawr dda i Anthony Powell, ac ar y mur deheuol gofeb i John Price, a fu farw yn 1705.[[cite:f10a-cadw-llanvetherine]]",
        "## Gwytherin yn y bryniau",
        "Ymhell i’r gogledd, mae’r Gwytherin arall yn cario’r un enw Lladin, Victorinus, i fryniau sir Ddinbych. Pan "
        "ddisgrifiodd Samuel Lewis y lle yn 1849, plwyf mynyddig o 403 o bobl (yn ôl cyfrifiad 1841) ydoedd, chwe milltir o Lanrwst. Mae afonydd "
        "Elwy, Aled ac Alwen i gyd yn tarddu ynddo, a saif y pentref ar Elwy tua dwy filltir islaw ei tharddiad. O’i 3,559 "
        "erw, roedd tua 2,000 yn gomin agored, ac roedd ynddo dri llyn hardd, Llyn Alwen, Llyn Moelfre a Llyn Aled.[[cite:f10a-lewis-gwytherin]]",
        "Credai Lewis y gallai ei eglwys, a gysegrwyd i Sant Iago, fod wedi perthyn unwaith i Sant Gwytherin o ddiwedd y "
        "chweched ganrif.[[cite:f10a-lewis-gwytherin]] Dangosodd ysgolheigion y Lives of the British Saints yn ddiweddarach "
        "mai Eleri oedd ei sant cyntaf, a enwir ‘ym Mhennant Gwytherin yn Rhufoniog’ yn hen achau’r saint.[[cite:sp-gwytherin-lbs]]",
        "## Gwenfrewi yng Ngwytherin",
        "I’r dyffryn tawel hwnnw, ysgrifennodd Lewis, y daeth Gwenfrewi wedi marwolaeth Beuno. Rhoddodd ei hun dan ofal Eleri "
        "a chael yno dŷ o wragedd sanctaidd dan arweiniad Theonia. Cymerodd y fêl yn eu plith, a phan fu farw Theonia daeth yn "
        "abades arnynt.[[cite:f10a-lewis-gwytherin]] Dywed y bucheddau iddi gael ei gosod yn ben ar un ar ddeg o chwiorydd yng "
        "Ngwytherin, ac iddi farw yno a’i chladdu gan Eleri. Yn 1138 cludwyd ei chreiriau gydag anrhydedd mawr i’r abaty yn "
        "Amwythig.[[cite:f10a-lbs-gwenfrewi]]",
        "Cadwodd Gwytherin ei chof yn hir wedyn. Gwelodd Lewis y gist bren a fu’n dal ei chreiriau, yn dal i’w chadw yn yr "
        "eglwys, a phedair carreg unionsyth yn y fynwent yn nodi ei bedd, ac arysgrif ar un ohonynt.[[cite:f10a-lewis-gwytherin]] "
        "Mae carreg gynnar yng Ngwytherin yn dwyn y geiriau Vinnemagli fili Senemagli, enw y mae’r ysgolheigion yn ei gysylltu â Gwynfael. Pan ddaeth "
        "yr ysgolhaig mawr Edward Lhuyd yn 1699, brasluniodd ei beddfaen yng Nghapel Gwenfrewi, a safai ychydig lathenni i’r "
        "de o’r eglwys, a’i chysegrfa y tu mewn iddi.[[cite:f10a-lbs-gwenfrewi]]",
        "Felly mae enw Victorinus, a wnaed yn Gymraeg fel Gwytherin, yn byw ar ddau ben Cymru: yn nyffryn Troddi, lle cofir y "
        "sant ei hun yn ei eglwys ei hun ac yn ei gwydr, ac ym mryniau Rhufoniog, lle gwnaeth Eleri a Gwenfrewi’r tir yn "
        "sanctaidd.[[cite:sp-gwytherin-lbs]]",
    ],
)


# ================================================================ towns/whitland
_c("f10a-dwb-hywel", ("DWB", "Y Bywgraffiadur"), "Hywel Dda (Hywel the Good) (died 950), king and legislator",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("The manuscripts agree that Hywel summoned six representatives from each commote to a great conference at Tŷ Gwyn "
    "ar Daf, about 945; Blegywryd was chosen with twelve of the king’s wisest men to determine and expound the laws; the "
    "king commanded that they be written in three parts, the law of his daily court, the law of the land and the custom "
    "of each, and that three books be made, one for his daily court wherever he should be, one for the court at Dinefwr "
    "and one for the court at Aberffraw, so that Gwynedd, Powys and the South should have the law at hand; some old laws "
    "were confirmed, some amended and some repealed, new laws being put in their place.",
    "Cytuna’r llawysgrifau i Hywel alw chwe chynrychiolydd o bob cwmwd i gynhadledd fawr yn y Tŷ Gwyn ar Daf, tua 945; "
    "dewiswyd Blegywryd gyda deuddeg o wŷr doethaf y brenin i bennu ac egluro’r cyfreithiau; gorchmynnodd y brenin eu "
    "hysgrifennu’n dair rhan, cyfraith ei lys beunyddiol, cyfraith y wlad, a’r arfer ym mhob un, a gwneud tri llyfr, un "
    "i’w lys beunyddiol lle bynnag y byddai, un i’r llys yn Ninefwr ac un i’r llys yn Aberffraw, fel y byddai’r gyfraith "
    "wrth law i Wynedd, Powys a’r De; cadarnhawyd rhai hen gyfreithiau, diwygiwyd rhai a diddymwyd eraill, a rhoi rhai "
    "newydd yn eu lle."),
   "https://biography.wales/article/s-HYWE-DDA-0950")

_c("f10a-mw-whitland", ("Monastic Wales", "Monastic Wales"), "Whitland (Albalanda; Abaty Hendy-gwyn; Y Tŷ Gwyn ar Daf)",
   ("Monastic Wales, a project of Bangor, Cardiff and Lampeter universities", "Monastic Wales, prosiect prifysgolion Bangor, Caerdydd a Llanbedr Pont Steffan"),
   ("Founded by Bernard, bishop of St Davids (1115–1148), and supported by the native Welsh; the first of two houses in "
    "Wales colonised direct from Clairvaux; moved to Whitland about 1151 after Bernard’s death; Rhys ap Gruffudd took on "
    "its patronage in the 1160s, and by 1166 had confirmed and extended its grant of Hendy-gwyn ar Daf; daughter "
    "houses at Strata Florida (1164), Strata Marcella (1170), Cwmhir (1176), Comber in County Down (25 January 1200) and "
    "Tracton in County Cork (1224); Irish abbots on the way to the General Chapter at Cîteaux broke their journey there; "
    "Rhys’s son Cadwaladr was buried there in 1186; Gerald of Wales and Archbishop Baldwin stayed there in 1188; Maredudd "
    "ap Rhys Gryg was buried at the steps of the high altar in 1271; Edward I stayed on 5 June 1295; about 1405 its abbot "
    "was accused of supporting Glyndŵr; finally closed in February 1539; the plan of the church was recovered in "
    "excavations of 1926, and walls of the cloister stand in a 19th-century walled garden.",
    "Sefydlwyd gan Bernard, esgob Tyddewi (1115–1148), a’i gefnogi gan y Cymry brodorol; y cyntaf o ddau dŷ yng Nghymru a "
    "wladychwyd yn uniongyrchol o Clairvaux; symudodd i Hendy-gwyn tua 1151 wedi marw Bernard; cymerodd Rhys ap Gruffudd "
    "ei nawdd yn y 1160au, ac erbyn 1166 roedd wedi cadarnhau ac ehangu ei rodd o Hendy-gwyn ar Daf; tai merch "
    "yn Ystrad Fflur (1164), Ystrad Marchell (1170), Cwm-hir (1176), Comber yn swydd Down (25 Ionawr 1200) a Tracton yn "
    "swydd Cork (1224); torrai abadau o Iwerddon eu taith yno ar y ffordd i’r Cabidwl Cyffredinol yn Cîteaux; claddwyd "
    "Cadwaladr fab Rhys yno yn 1186; arhosodd Gerallt Gymro a’r Archesgob Baldwin yno yn 1188; claddwyd Maredudd ap Rhys "
    "Gryg wrth risiau’r brif allor yn 1271; arhosodd Edward I yno ar 5 Mehefin 1295; tua 1405 cyhuddwyd ei abad o gefnogi "
    "Glyndŵr; caewyd yn derfynol ym mis Chwefror 1539; adferwyd cynllun yr eglwys mewn cloddio yn 1926, ac mae muriau’r "
    "clas yn sefyll mewn gardd furiog o’r 19eg ganrif."),
   "https://monasticwales.org/site/36")

_c("f10a-pcw-creamery", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Whitland Dairies",
   ("People’s Collection Wales", "Casgliad y Werin Cymru"),
   ("The creamery at Whitland was established in 1914 and grew to become the largest manufacturing creamery in Britain, "
    "covering 19 acres; it was served by rail from 1930; it had a spray drier tower for making milk powder, and made "
    "butter but not cheese; the site closed in November 1994.",
    "Sefydlwyd yr hufenfa yn Hendy-gwyn yn 1914 a thyfodd i fod yr hufenfa gynhyrchu fwyaf ym Mhrydain, dros 19 erw; "
    "cafodd reilffordd o 1930; roedd ganddi dŵr sychu chwistrell i wneud powdr llaeth, a gwnâi fenyn ond nid caws; caeodd "
    "y safle ym mis Tachwedd 1994."),
   "https://www.peoplescollection.wales/items/493306")

_c("f10a-dp-creamery", ("Daily Post", "Daily Post"), "£14m plan to return dairy to former glory",
   ("Daily Post (North Wales)", "Daily Post (Gogledd Cymru)"),
   ("In its heyday Whitland Creamery was the most modern milk drying and butter factory in Europe, processing eight "
    "million litres of milk each week and employing more than 150 people; it was owned by Dairy Crest when it closed in "
    "1994, and the site was mothballed for more than a decade; south-west Wales is the nation’s leading dairy area.",
    "Yn ei hanterth Hufenfa Hendy-gwyn oedd ffatri sychu llaeth a menyn fwyaf modern Ewrop, yn trin wyth miliwn litr o "
    "laeth bob wythnos ac yn cyflogi dros 150 o bobl; Dairy Crest oedd piau hi pan gaeodd yn 1994, a bu’r safle’n segur am dros ddegawd; de-orllewin Cymru "
    "yw prif ardal laeth y genedl."),
   "https://www.dailypost.co.uk/news/local-news/14m-plan-return-dairy-glory-2696344")

ADD["town:town-whitland"] = dict(
    en=[
        "## Six Men From Every Cantref",
        "The laws that made Whitland famous were not set down in a day. The lawbooks agree that Hywel called six men from "
        "every cantref of his kingdom to his hunting lodge, Y Tŷ Gwyn ar Daf, and kept them there for the six weeks of Lent. "
        "No other gathering of the whole nation like it is recorded until the fifteenth century.[[cite:dn-lloyd1-hywel]]",
        "The laws they worked on were the ancient customs of the people, which could only be changed with the consent of the "
        "nation. Blegywryd ab Einon was the clerk and teacher of law in Hywel’s household, and the judge of his court was "
        "Gwrnerth Llwyd of Is Cennen.[[cite:dn-lloyd1-hywel]] Blegywryd was chosen with twelve of the king’s wisest men to "
        "set out the laws, and some of the old laws were confirmed, some were amended and some were put aside for new ones.[[cite:f10a-dwb-hywel]]",
        "The king ordered the law to be written in three parts: the law of his daily court, the law of the land, and the "
        "custom of each. Three books were to be made: one for his own court wherever he went, one for the court at Dinefwr "
        "and one for the court at Aberffraw, so that Gwynedd, Powys and the South should each have the law close at hand.[[cite:f10a-dwb-hywel]] "
        "As the historian J. E. Lloyd put it, the idea of one law for the whole of Wales grew from Hywel’s work, and through "
        "it the Cymry came early to know themselves as one nation.[[cite:dn-lloyd1-hywel]]",
        "## The Family of Whitland",
        "Two centuries after Hywel’s assembly, monks came to the banks of the Taf. Their abbey was founded by Bernard, bishop "
        "of St Davids, and it was the first of only two houses in Wales to be settled straight from Clairvaux. The monks "
        "moved to Whitland about 1151, and from the start the native Welsh gave them their support.[[cite:f10a-mw-whitland]]",
        "In the 1160s the Lord Rhys became their patron, and by 1166 he had confirmed and enlarged their land at "
        "Hendy-gwyn ar Daf. Whitland grew into the mother of a great family. Its monks went out to found Strata Florida in "
        "1164, Strata Marcella in 1170 and Cwmhir in 1176, and then crossed the sea to Comber in County Down in 1200 and to "
        "Tracton in County Cork in 1224. Abbots from Ireland on their way to the great chapter at Cîteaux broke their journey "
        "here.[[cite:f10a-mw-whitland]]",
        "The princes of Deheubarth chose it as a place to rest. Rhys’s son Cadwaladr was buried at Whitland in 1186, and in "
        "1271 Maredudd ap Rhys Gryg was laid at the steps of the high altar. Gerald of Wales and Archbishop Baldwin stayed "
        "here in 1188 as they preached the Crusade, and Edward I stayed on 5 June 1295. About 1405 the abbot was accused of standing with Owain Glyndŵr, and the "
        "abbey lasted until February 1539. When the site was dug in 1926 the plan of its church was found again, and walls "
        "of the cloister still stand in a walled garden.[[cite:f10a-mw-whitland]]",
        "## The Creamery",
        "The monks had farmed the rich land of the Taf, and in the twentieth century that land made Whitland famous once "
        "more. A creamery was opened here in 1914, and it grew to be the largest manufacturing creamery in Britain, covering "
        "nineteen acres. It had its own railway line from 1930 and a tall spray-drier tower for making milk powder, and it "
        "made butter, though never cheese.[[cite:f10a-pcw-creamery]]",
        "At its height it was the most modern milk drying and butter factory in Europe. It took in eight million litres of "
        "milk every week from the farms of south-west Wales, the leading dairy country of the nation, and gave work to more "
        "than 150 people.[[cite:f10a-dp-creamery]] The creamery closed in November 1994,[[cite:f10a-pcw-creamery]] and its buildings then stood idle for more than ten years,[[cite:f10a-dp-creamery]] but the "
        "story it told was an old one: from Hywel’s lodge to the White Abbey and the milk of the Taf valley, Whitland has "
        "always lived from the good land around the Tŷ Gwyn.",
    ],
    cy=[
        "## Chwe gŵr o bob cantref",
        "Ni luniwyd y cyfreithiau a wnaeth Hendy-gwyn yn enwog mewn diwrnod. Cytuna’r llyfrau cyfraith i Hywel alw chwe gŵr "
        "o bob cantref yn ei deyrnas i’w hendref hela, Y Tŷ Gwyn ar Daf, a’u cadw yno am chwe wythnos y Grawys. Ni chofnodir "
        "yr un cynulliad tebyg o’r genedl gyfan hyd y bymthegfed ganrif.[[cite:dn-lloyd1-hywel]]",
        "Hen arferion y bobl oedd y cyfreithiau y buont yn gweithio arnynt, ac ni ellid eu newid heb gydsyniad y genedl. "
        "Blegywryd ab Einon oedd clerc ac athro cyfraith llys Hywel, a Gwrnerth Llwyd o Is Cennen oedd ynad ei lys.[[cite:dn-lloyd1-hywel]] "
        "Dewiswyd Blegywryd gyda deuddeg o wŷr doethaf y brenin i osod y cyfreithiau allan, a chadarnhawyd rhai o’r hen "
        "gyfreithiau, diwygiwyd rhai a rhoddwyd rhai o’r neilltu er mwyn rhai newydd.[[cite:f10a-dwb-hywel]]",
        "Gorchmynnodd y brenin ysgrifennu’r gyfraith yn dair rhan: cyfraith ei lys beunyddiol, cyfraith y wlad, a’r arfer "
        "ym mhob un. Roedd tri llyfr i’w gwneud: un i’w lys ei hun lle bynnag yr âi, un i’r llys yn Ninefwr ac un i’r llys "
        "yn Aberffraw, fel y byddai gan Wynedd, Powys a’r De y gyfraith yn agos wrth law.[[cite:f10a-dwb-hywel]] "
        "Fel y dywedodd yr hanesydd J. E. Lloyd, o waith Hywel y tyfodd y syniad o un gyfraith i Gymru gyfan, a thrwyddi y "
        "daeth y Cymry’n gynnar i’w hadnabod eu hunain fel un genedl.[[cite:dn-lloyd1-hywel]]",
        "## Teulu Hendy-gwyn",
        "Ddwy ganrif wedi cynulliad Hywel, daeth mynaich i lannau Taf. Sefydlwyd eu habaty gan Bernard, esgob Tyddewi, a hwn "
        "oedd y cyntaf o ddau dŷ yn unig yng Nghymru i’w wladychu’n syth o Clairvaux. Symudodd y mynaich i Hendy-gwyn tua "
        "1151, ac o’r dechrau rhoddodd y Cymry brodorol eu cefnogaeth iddynt.[[cite:f10a-mw-whitland]]",
        "Yn y 1160au daeth yr Arglwydd Rhys yn noddwr iddynt, ac erbyn 1166 roedd wedi cadarnhau ac ehangu eu tir yn "
        "Hendy-gwyn ar Daf. Tyfodd Hendy-gwyn yn fam i deulu mawr. Aeth ei fynaich allan i sefydlu Ystrad Fflur yn 1164, "
        "Ystrad Marchell yn 1170 a Chwm-hir yn 1176, ac yna croesi’r môr i Comber yn swydd Down yn 1200 ac i Tracton yn "
        "swydd Cork yn 1224. Torrai abadau o Iwerddon eu taith yma ar eu ffordd i’r cabidwl mawr yn Cîteaux.[[cite:f10a-mw-whitland]]",
        "Dewisodd tywysogion Deheubarth y lle i orffwys. Claddwyd Cadwaladr fab Rhys yn Hendy-gwyn yn 1186, ac yn 1271 "
        "rhoddwyd Maredudd ap Rhys Gryg i orwedd wrth risiau’r brif allor. Arhosodd Gerallt Gymro a’r Archesgob Baldwin yma "
        "yn 1188 wrth bregethu’r Groesgad, ac arhosodd Edward I yma ar 5 Mehefin 1295. Tua 1405 cyhuddwyd yr abad o sefyll gydag Owain Glyndŵr, a pharhaodd yr abaty hyd "
        "fis Chwefror 1539. Pan gloddiwyd y safle yn 1926 cafwyd cynllun ei eglwys eto, ac mae muriau’r clas yn dal i sefyll "
        "mewn gardd furiog.[[cite:f10a-mw-whitland]]",
        "## Yr hufenfa",
        "Bu’r mynaich yn ffermio tir bras Taf, ac yn yr ugeinfed ganrif gwnaeth y tir hwnnw Hendy-gwyn yn enwog unwaith eto. "
        "Agorwyd hufenfa yma yn 1914, a thyfodd i fod yr hufenfa gynhyrchu fwyaf ym Mhrydain, dros bedair erw ar bymtheg. "
        "Roedd ganddi ei rheilffordd ei hun o 1930 a thŵr sychu chwistrell tal i wneud powdr llaeth, a gwnâi fenyn, ond "
        "byth gaws.[[cite:f10a-pcw-creamery]]",
        "Yn ei hanterth hi oedd ffatri sychu llaeth a menyn fwyaf modern Ewrop. Derbyniai wyth miliwn litr o laeth bob "
        "wythnos o ffermydd de-orllewin Cymru, prif wlad laeth y genedl, a rhoddai waith i fwy na 150 o bobl.[[cite:f10a-dp-creamery]] "
        "Caeodd yr hufenfa ym mis Tachwedd 1994,[[cite:f10a-pcw-creamery]] a bu ei hadeiladau’n segur am dros ddeng mlynedd wedyn,[[cite:f10a-dp-creamery]] ond hen stori oedd y stori a adroddai: o hendref "
        "Hywel i’r Abaty Gwyn a llaeth dyffryn Taf, bu Hendy-gwyn erioed yn byw ar y tir da o gwmpas y Tŷ Gwyn.",
    ],
)


# ================================================================ towns/treorchy
_c("f10a-ggat-treorchy", ("GGAT", "YAMG"), "The Rhondda historic landscape: HLCA 011 Treorchy",
   ("Glamorgan-Gwent Archaeological Trust, for Cadw", "Ymddiriedolaeth Archaeolegol Morgannwg-Gwent, i Cadw"),
   ("The area held the most extensive demesne land of the medieval lordship of Glynrhondda, the holdings of Ystrad Ferchan "
    "and Tir Cadogan, which in the later 16th century were part of the freehold of the Cadwgan family, known from the "
    "poems of the contemporary poet Dafydd Benwyn; the modern town was built entirely on Bute estate land from the 1850s, "
    "its spacious roads reflecting the estate’s control of planning after the Public Health Act of 1848; the first growth "
    "was along the main road, Bute Street and High Street; by 1875 a grid was forming, including Luton Street with the "
    "Parc and Dare Band room, home of the famous colliery band; St Matthew’s church by George E. Robinson, 1871; Capel "
    "Bethlehem (Calvinistic Methodists, remodelled 1881), Noddfa (Welsh Baptists), Horeb, and Tabernacle (Welsh "
    "Independents); a large cemetery with two mortuary chapels; Tyle-coch Colliery sunk 1854 and closed 1895; Abergorki "
    "sold to J. H. Insole in 1862 and closed 1938; Ty’n-y-bedw Colliery 1876–1933; the Parc and Dare Workmen’s Hall by "
    "Jacob Rees, 1895, with its classical front of 1913; the Crown Hotel, about 1910, in Arts and Crafts Baroque.",
    "Yn yr ardal roedd tir demên helaethaf arglwyddiaeth ganoloesol Glynrhondda, daliadau Ystrad Ferchan a Thir Cadogan, a "
    "oedd yn ail hanner yr 16eg ganrif yn rhan o dir rhydd teulu Cadwgan, a adwaenir o gerddi’r bardd cyfoes Dafydd "
    "Benwyn; codwyd y dref fodern yn gyfan gwbl ar dir ystad Bute o’r 1850au, a’i heolydd llydan yn adlewyrchu rheolaeth yr "
    "ystad dros gynllunio wedi Deddf Iechyd Cyhoeddus 1848; ar hyd y brif ffordd, Stryd Bute a’r Stryd Fawr, y bu’r twf "
    "cyntaf; erbyn 1875 roedd grid yn ffurfio, gan gynnwys Stryd Luton gydag ystafell Band y Parc a’r Dâr, cartref y band "
    "glofa enwog; eglwys Sant Mathew gan George E. Robinson, 1871; Capel Bethlehem (Methodistiaid Calfinaidd, ailwampiwyd "
    "1881), Noddfa (Bedyddwyr), Horeb, a Thabernacl (Annibynwyr); mynwent fawr gyda dau gapel corffdy; suddwyd Glofa "
    "Tyle-coch yn 1854 a’i chau yn 1895; gwerthwyd Abergorci i J. H. Insole yn 1862 a’i chau yn 1938; Glofa Ty’n-y-bedw "
    "1876–1933; Neuadd Gweithwyr y Parc a’r Dâr gan Jacob Rees, 1895, a’i thalcen clasurol o 1913; Gwesty’r Crown, tua "
    "1910, mewn arddull Baróc y Celfyddydau a Chrefftau."),
   "https://www.ggat.org.uk/cadw/historic_landscape/Rhondda/English/Rhondda_011.htm")

_c("f10a-rct-treorchy", ("RCT Council", "Cyngor RhCT"), "Rhondda heritage trail: Treorchy",
   ("Rhondda Cynon Taf County Borough Council", "Cyngor Bwrdeistref Sirol Rhondda Cynon Taf"),
   ("The name seems to come from the stream Nant Orky, so spelt on the 1875 map, where Treorchy is Treorky, perhaps from "
    "gorchwy, a stream marking a boundary; before industry the tithe maps show scattered farms such as Abergorchwy, "
    "Tile-du and Glyn Coli, among meadows, pastures and woods farmed by tenants such as Walter Edwards, Llewellyn Lewis and Mary Evans; the opening of the pits brought thousands "
    "of newcomers; by the 1900s Treorchy was a major shopping and social centre; the 1928 National Eisteddfod is the only "
    "one ever held in the Rhondda; Polikoff’s clothing factory, an EMI factory and T. C. Jones’s steel works helped the "
    "town after the pits; the Workingmen’s Library and Institute opened in March 1895 at a cost of £4,000, paid for by "
    "the workers of the Parc and the Dare, who gave a penny in every pound they earned, when wages averaged under £2 a "
    "week; in 1913 the theatre by the Merthyr-born architect Jacob Rees was added, planned as a music hall but opening as "
    "a cinema, with local drama companies and a semi-national eisteddfod; in the 1926 strike the miners had to sell 99% "
    "of their shares to the Ocean Coal Company; in 1930 it showed the first talking picture, Broadway Melody; after "
    "nationalisation the Parc and Dare lodge of the NUM bought it back for £35,000; it was given to Rhondda Borough "
    "Council in 1975 and is now a thriving cinema, theatre and concert hall.",
    "Ymddengys fod yr enw’n dod o’r nant Nant Orky, fel y’i sillafwyd ar fap 1875, lle mae Treorci yn Treorky, efallai "
    "o gorchwy, nant sy’n nodi ffin; cyn y diwydiant dengys mapiau’r degwm ffermydd gwasgaredig fel Abergorchwy, Tyle-du a "
    "Glyn Coli, ymhlith dolydd, porfeydd a choed a ffermid gan denantiaid fel Walter Edwards, Llewellyn Lewis a Mary Evans; daeth agor y pyllau â miloedd o newydd-ddyfodiaid; "
    "erbyn y 1900au roedd Treorci yn ganolfan siopa a chymdeithasol fawr; Eisteddfod Genedlaethol 1928 yw’r unig un a "
    "gynhaliwyd erioed yn y Rhondda; bu ffatri ddillad Polikoff, ffatri EMI a gwaith dur T. C. Jones o gymorth i’r dref "
    "wedi’r pyllau; agorodd Llyfrgell a Sefydliad y Gweithwyr ym mis Mawrth 1895 am £4,000, wedi’i thalu gan weithwyr y "
    "Parc a’r Dâr, a roddai geiniog o bob punt a enillent, pan oedd cyflogau dan £2 yr wythnos ar gyfartaledd; yn 1913 "
    "ychwanegwyd y theatr gan y pensaer o Ferthyr, Jacob Rees, a gynlluniwyd yn neuadd gerdd ond a agorodd yn sinema, gyda "
    "chwmnïau drama lleol ac eisteddfod led-genedlaethol; yn streic 1926 bu’n rhaid i’r glowyr werthu 99% o’u cyfranddaliadau "
    "i Gwmni Glo’r Ocean; yn 1930 dangosodd y ffilm lafar gyntaf, Broadway Melody; wedi gwladoli prynodd cyfrinfa’r Parc "
    "a’r Dâr o’r NUM hi’n ôl am £35,000; fe’i rhoddwyd i Gyngor Bwrdeistref Rhondda yn 1975 ac mae’n awr yn sinema, theatr "
    "a neuadd gyngerdd lewyrchus."),
   "https://webapps.rctcbc.gov.uk/heritagetrail/english/rhondda/treorchy.html")

ADD["town:town-treorchy"] = dict(
    en=[
        "## Before the Pits",
        "Long before the choir and the collieries, the upper Rhondda Fawr was quiet farming country. In the Middle Ages the "
        "land where Treorchy stands held the largest demesne of the lordship of Glynrhondda, the holdings of Ystrad Ferchan "
        "and Tir Cadogan. In the later 1500s they belonged to the Cadwgan family, a family of standing whose story is known "
        "from the poems of Dafydd Benwyn, a poet of their own day.[[cite:f10a-ggat-treorchy]]",
        "The town takes its name from the stream that runs down the mountainside into the Rhondda. On the Ordnance Survey "
        "map of 1875 it is Nant Orky, and the village itself is spelt Treorky. The word may come from gorchwy, a stream that "
        "marks a boundary.[[cite:f10a-rct-treorchy]] Before the coal was worked the tithe maps show only scattered farms, "
        "Abergorchwy, Tile-du and Glyn Coli among them, set in meadows, pastures and woods, with tenant farmers such as "
        "Walter Edwards, Llewellyn Lewis and Mary Evans.[[cite:f10a-rct-treorchy]]",
        "## A Planned Town",
        "When the pits opened, thousands of people came to the valley in search of work.[[cite:f10a-rct-treorchy]] The new "
        "town grew on Bute estate land, and its streets were laid out wide and spacious, for the estate kept a firm hand on "
        "planning after the Public Health Act of 1848. Bute Street and High Street came first, along the main road, and by "
        "1875 a grid of streets was spreading out on either side. Luton Street held the band room of the Parc and Dare, home "
        "of the famous colliery band.[[cite:f10a-ggat-treorchy]]",
        "The people built their places of worship as fast as their homes. St Matthew’s church was designed by George E. "
        "Robinson in 1871, and the chapels stood along the main street: Bethlehem of the Calvinistic Methodists, Noddfa of "
        "the Baptists, Horeb, and Tabernacle of the Independents. A large cemetery with two mortuary chapels served the whole "
        "upper valley, and about 1910 the Crown Hotel was built in a handsome Arts and Crafts style.[[cite:f10a-ggat-treorchy]]",
        "By the 1900s Treorchy was the great shopping and social centre of the Rhondda. When the pits began to close, it was "
        "better placed than many places in the valleys, for it had other work as well: Polikoff’s clothing factory, a "
        "factory of EMI, and the steel works of T. C. Jones.[[cite:f10a-rct-treorchy]] "
        "The pits themselves closed one by one: Tyle-coch, sunk in 1854, in 1895; Ty’n-y-bedw in 1933; Abergorki, which had "
        "begun the town and was sold to J. H. Insole of Cymmer in 1862, in 1938; and the Parc and the Dare in 1966.[[cite:f10a-ggat-treorchy,g08-ggat-treorchy]]",
        "## The Miners’ Hall",
        "The finest building of the town was paid for by the miners themselves. The Workingmen’s Library and Institute "
        "opened in March 1895 at a cost of £4,000. The men of the Parc and the Dare pledged a penny out of every pound they "
        "earned to build it and keep it, at a time when the average wage was less than two pounds a week.[[cite:f10a-rct-treorchy]]",
        "In 1913 a theatre was added, designed by the Merthyr-born architect Jacob Rees, with the grand classical front that "
        "still faces the street.[[cite:f10a-ggat-treorchy]] It was planned as a music hall, but it opened as a cinema, with "
        "plays by local companies and a semi-national eisteddfod. In the strike of 1926 the miners had no wages to keep it "
        "going and had to sell most of their shares, but in 1930 crowds came from miles around to see its first talking "
        "picture, Broadway Melody. After the mines were nationalised, the Parc and Dare lodge of the miners’ union bought "
        "the hall back for £35,000, and in 1975 it was given to the borough council.[[cite:f10a-rct-treorchy]]",
        "Today the Parc and Dare is a thriving cinema, theatre and concert hall.[[cite:f10a-rct-treorchy]] It is the "
        "proudest sign of what this page began with: Treorchy has been a town of culture from its first days, home of the "
        "famous male choir, and in 1928 the only place in the Rhondda ever to welcome the National Eisteddfod.[[cite:f10a-rct-treorchy]]",
    ],
    cy=[
        "## Cyn y pyllau",
        "Ymhell cyn y côr a’r glofeydd, gwlad ffermio dawel oedd blaenau’r Rhondda Fawr. Yn yr Oesoedd Canol roedd y tir lle "
        "saif Treorci yn dal demên fwyaf arglwyddiaeth Glynrhondda, daliadau Ystrad Ferchan a Thir Cadogan. Yn y 1500au "
        "diweddar roeddent yn eiddo i deulu Cadwgan, teulu o fri yr adwaenir eu hanes o gerddi Dafydd Benwyn, bardd o’u "
        "hoes eu hunain.[[cite:f10a-ggat-treorchy]]",
        "Mae’r dref yn cymryd ei henw o’r nant sy’n rhedeg i lawr llethr y mynydd i’r Rhondda. Ar fap yr Arolwg Ordnans yn "
        "1875 Nant Orky yw hi, a sillefir y pentref ei hun yn Treorky. Efallai fod y gair yn dod o gorchwy, nant sy’n nodi "
        "ffin.[[cite:f10a-rct-treorchy]] Cyn gweithio’r glo dengys mapiau’r degwm ffermydd gwasgaredig yn unig, Abergorchwy, "
        "Tyle-du a Glyn Coli yn eu plith, ymhlith dolydd, porfeydd a choed, gyda ffermwyr tenant fel Walter Edwards, "
        "Llewellyn Lewis a Mary Evans.[[cite:f10a-rct-treorchy]]",
        "## Tref wedi’i chynllunio",
        "Pan agorodd y pyllau, daeth miloedd o bobl i’r cwm i chwilio am waith.[[cite:f10a-rct-treorchy]] Tyfodd y dref "
        "newydd ar dir ystad Bute, a gosodwyd ei heolydd yn llydan ac yn eang, oherwydd cadwodd yr ystad afael gadarn ar y "
        "cynllunio wedi Deddf Iechyd Cyhoeddus 1848. Stryd Bute a’r Stryd Fawr a ddaeth gyntaf, ar hyd y brif ffordd, ac "
        "erbyn 1875 roedd grid o strydoedd yn ymledu o boptu. Yn Stryd Luton roedd ystafell band y Parc a’r Dâr, cartref y "
        "band glofa enwog.[[cite:f10a-ggat-treorchy]]",
        "Codai’r bobl eu haddoldai mor gyflym â’u cartrefi. Cynlluniwyd eglwys Sant Mathew gan George E. Robinson yn 1871, "
        "a safai’r capeli ar hyd y brif stryd: Bethlehem y Methodistiaid Calfinaidd, Noddfa’r Bedyddwyr, Horeb, a Thabernacl "
        "yr Annibynwyr. Gwasanaethai mynwent fawr gyda dau gapel corffdy flaenau’r cwm i gyd, a thua 1910 codwyd Gwesty’r "
        "Crown mewn arddull gain y Celfyddydau a Chrefftau.[[cite:f10a-ggat-treorchy]]",
        "Erbyn y 1900au Treorci oedd canolfan siopa a chymdeithasol fawr y Rhondda. Pan ddechreuodd y pyllau gau, roedd mewn "
        "gwell sefyllfa na llawer lle yn y cymoedd, oherwydd roedd ganddi waith arall hefyd: ffatri ddillad Polikoff, ffatri "
        "EMI, a gwaith dur T. C. Jones.[[cite:f10a-rct-treorchy]] "
        "Caeodd y pyllau eu hunain fesul un: Tyle-coch, a suddwyd yn 1854, yn 1895; Ty’n-y-bedw yn 1933; Abergorci, a "
        "ddechreuodd y dref ac a werthwyd i J. H. Insole o’r Cymer yn 1862, yn 1938; a’r Parc a’r Dâr yn 1966.[[cite:f10a-ggat-treorchy,g08-ggat-treorchy]]",
        "## Neuadd y glowyr",
        "Y glowyr eu hunain a dalodd am adeilad gorau’r dref. Agorodd Llyfrgell a Sefydliad y Gweithwyr ym mis Mawrth 1895 "
        "am £4,000. Addawodd dynion y Parc a’r Dâr geiniog o bob punt a enillent i’w godi a’i gynnal, a hynny pan oedd y "
        "cyflog cyfartalog yn llai na dwy bunt yr wythnos.[[cite:f10a-rct-treorchy]]",
        "Yn 1913 ychwanegwyd theatr, a gynlluniwyd gan y pensaer o Ferthyr, Jacob Rees, gyda’r talcen clasurol mawreddog sy’n "
        "dal i wynebu’r stryd.[[cite:f10a-ggat-treorchy]] Fe’i cynlluniwyd yn neuadd gerdd, ond agorodd yn sinema, gyda "
        "dramâu gan gwmnïau lleol ac eisteddfod led-genedlaethol. Yn streic 1926 nid oedd gan y glowyr gyflog i’w chynnal a "
        "bu’n rhaid iddynt werthu’r rhan fwyaf o’u cyfranddaliadau, ond yn 1930 daeth tyrfaoedd o filltiroedd o gwmpas i weld "
        "ei ffilm lafar gyntaf, Broadway Melody. Wedi gwladoli’r pyllau, prynodd cyfrinfa’r Parc a’r Dâr o undeb y glowyr y "
        "neuadd yn ôl am £35,000, ac yn 1975 fe’i rhoddwyd i gyngor y fwrdeistref.[[cite:f10a-rct-treorchy]]",
        "Heddiw mae’r Parc a’r Dâr yn sinema, theatr a neuadd gyngerdd lewyrchus.[[cite:f10a-rct-treorchy]] Dyma arwydd "
        "balchaf yr hyn y dechreuodd y dudalen hon ag ef: bu Treorci yn dref diwylliant o’i dyddiau cyntaf, yn gartref i’r "
        "côr meibion enwog, ac yn 1928 yr unig le yn y Rhondda erioed i groesawu’r Eisteddfod Genedlaethol.[[cite:f10a-rct-treorchy]]",
    ],
)


# ================================================================ people/tanni-grey-thompson
_c("f10a-nu-tanni", ("Northumbria University", "Prifysgol Northumbria"), "Paralympic champion named as Chancellor",
   ("Northumbria University news, June 2015", "Newyddion Prifysgol Northumbria, Mehefin 2015"),
   ("Baroness Tanni Grey-Thompson was appointed Chancellor of Northumbria University, Newcastle, by the Board of "
    "Governors, taking up her duties on 27 July 2015 and succeeding Lord Stevens of Kirkwhelpington; the Chancellor is the "
    "ceremonial head of the university, presiding at congregations to confer degrees and acting as its ambassador; she "
    "won the London Wheelchair Marathon six times between 1992 and 2002; she became a Dame in 2005 for services to sport, "
    "and in 2010 entered the House of Lords as a crossbench peer, taking an active part in debates on sport, disability, "
    "health, welfare and youth development; the Vice-Chancellor, Professor Andrew Wathey, said she was ‘an inspiration to millions around the world’ and that her work as a champion for diversity, youth and wellbeing would enrich the life of the university; she said: ‘In my career I have tried to inspire young people to be the best "
    "that they can be, to take chances and to bring about positive change in society.’",
    "Penodwyd y Farwnes Tanni Grey-Thompson yn Ganghellor Prifysgol Northumbria, Newcastle, gan y Bwrdd Llywodraethwyr, "
    "gan ddechrau ar ei dyletswyddau ar 27 Gorffennaf 2015 ac olynu’r Arglwydd Stevens o Kirkwhelpington; y Canghellor yw "
    "pennaeth seremonïol y brifysgol, yn llywyddu mewn cynulliadau i gyflwyno graddau ac yn llysgennad iddi; enillodd "
    "Farathon Cadair Olwyn Llundain chwe gwaith rhwng 1992 a 2002; daeth yn Fonesig yn 2005 am wasanaeth i chwaraeon, ac yn "
    "2010 aeth i Dŷ’r Arglwyddi fel arglwydd croesfainc, gan gymryd rhan weithgar mewn dadleuon am chwaraeon, anabledd, "
    "iechyd, lles a datblygiad pobl ifanc; dywedodd yr Is-Ganghellor, yr Athro Andrew Wathey, ei bod yn ysbrydoliaeth i filiynau ledled y byd ac y byddai ei gwaith dros amrywiaeth, pobl ifanc a lles yn cyfoethogi bywyd y brifysgol; dywedodd hi: ‘Yn fy ngyrfa ceisiais ysbrydoli pobl ifanc i fod y gorau y gallant "
    "fod, i fentro ac i sicrhau newid cadarnhaol yn y gymdeithas.’"),
   "https://northumbria.ac.uk/about-us/news-events/news/2015/06/paralympic-champion-named-as-chancellor")

_c("f10a-govuk-dutycare", ("GOV.UK", "GOV.UK"), "Duty of Care in Sport: independent report",
   ("Department for Culture, Media and Sport", "Yr Adran Diwylliant, y Cyfryngau a Chwaraeon"),
   ("An independent report by Baroness Grey-Thompson into the duty of care sport has towards its participants; in "
    "December 2015, as part of the Sporting Future strategy, the Minister for Sport asked her to carry out the review, and "
    "the report sets out its findings.",
    "Adroddiad annibynnol gan y Farwnes Grey-Thompson i’r ddyletswydd gofal sydd gan chwaraeon tuag at y rhai sy’n cymryd "
    "rhan; ym mis Rhagfyr 2015, yn rhan o strategaeth Sporting Future, gofynnodd y Gweinidog Chwaraeon iddi gynnal yr "
    "adolygiad, ac mae’r adroddiad yn gosod ei ganfyddiadau."),
   "https://www.gov.uk/government/publications/duty-of-care-in-sport-review")

_c("f10a-uks-dutycare", ("UK Sport", "UK Sport"), "UK Sport welcomes Duty of Care report",
   ("UK Sport news, 21 April 2017", "Newyddion UK Sport, 21 Ebrill 2017"),
   ("The Department of Culture, Media and Sport published on 21 April 2017 the Duty of Care report conducted by Baroness "
    "Tanni Grey-Thompson; UK Sport’s chief executive Liz Nicholl welcomed its ‘recommendations for improving the welfare "
    "and duty of care for all those engaged in sport’.",
    "Cyhoeddodd yr Adran Diwylliant, y Cyfryngau a Chwaraeon ar 21 Ebrill 2017 yr adroddiad Dyletswydd Gofal a luniwyd gan "
    "y Farwnes Tanni Grey-Thompson; croesawodd prif weithredwr UK Sport, Liz Nicholl, ei ‘argymhellion ar gyfer gwella "
    "lles a dyletswydd gofal pawb sy’n ymwneud â chwaraeon’."),
   "https://www.uksport.gov.uk/news/2017/04/21/uk-sport-welcomes-duty-of-care-report")

_c("f10a-gw-tanni", ("Welsh Government", "Llywodraeth Cymru"), "Baroness Tanni Grey-Thompson appointed Chair of Sport Wales",
   ("Welsh Government news, March 2022", "Newyddion Llywodraeth Cymru, Mawrth 2022"),
   ("Announced on International Women’s Day by the Deputy Minister for Arts and Sport, Dawn Bowden; she competed for Wales "
    "at five Paralympic Games and three Commonwealth Games, winning 16 medals including 11 golds and holding over 35 world "
    "records; born in Cardiff, she joined Bridgend Athletic Club at fifteen; she studied Politics and Social Administration "
    "at Loughborough and has been an independent crossbench member of the House of Lords since 2010; she has worked as a "
    "development officer and a talent pathway coach; chair of UK Active until June 2022, a trustee of the Commonwealth "
    "Sports Foundation and an ambassador for UNICEF; Dawn Bowden said she had ‘inspired a nation in the competitive arena’ and called her ‘a credible and persuasive voice for youth, for "
    "women, and for disabled athletes’; Tanni said: ‘I firmly believe that had I not been born and raised in Wales, I would "
    "not have experienced the opportunities that came my way’, and that the post completed a circle, since Sport Wales "
    "(and Elite Cymru) was the first board she joined while still competing; she would start on 4 July, taking over from "
    "Lawrence Conway.",
    "Cyhoeddwyd ar Ddiwrnod Rhyngwladol y Menywod gan y Dirprwy Weinidog Celfyddydau a Chwaraeon, Dawn Bowden; cystadlodd "
    "dros Gymru mewn pum Gemau Paralympaidd a thair Gêm y Gymanwlad, gan ennill 16 medal gan gynnwys 11 aur a dal dros 35 "
    "record byd; fe’i ganed yng Nghaerdydd, ac ymunodd â Chlwb Athletau Pen-y-bont yn bymtheg oed; astudiodd Wleidyddiaeth "
    "a Gweinyddiaeth Gymdeithasol yn Loughborough ac mae wedi bod yn aelod croesfainc annibynnol o Dŷ’r Arglwyddi ers "
    "2010; bu’n swyddog datblygu ac yn hyfforddwr llwybr talent; cadeirydd UK Active hyd fis Mehefin 2022, ymddiriedolwr "
    "Sefydliad Chwaraeon y Gymanwlad a llysgennad i UNICEF; dywedodd Dawn Bowden iddi ysbrydoli cenedl yn y maes cystadlu, a’i galw’n ‘llais credadwy a pherswadiol dros "
    "bobl ifanc, menywod ac athletwyr anabl’; dywedodd Tanni ei bod yn credu’n gryf na fyddai wedi cael y cyfleoedd a "
    "ddaeth i’w rhan oni bai iddi gael ei geni a’i magu yng Nghymru, a bod y swydd yn cwblhau cylch, gan mai Chwaraeon Cymru "
    "(ac Elite Cymru) oedd y bwrdd cyntaf iddi ymuno ag ef tra oedd yn dal i gystadlu; byddai’n dechrau ar 4 Gorffennaf, "
    "gan olynu Lawrence Conway."),
   "https://gov.wales/baroness-tanni-grey-thompson-appointed-chair-sport-wales")

_c("f10a-govuk-ukboard", ("GOV.UK", "GOV.UK"), "The Secretary of State has appointed Baroness Tanni Grey-Thompson as the Wales Member on the Board of UK Sport",
   ("Department for Digital, Culture, Media and Sport", "Yr Adran Digidol, Diwylliant, y Cyfryngau a Chwaraeon"),
   ("Appointed Welsh Member of UK Sport for four years; born and brought up in Cardiff; a BA in Politics and Social "
    "Administration from Loughborough; at five Paralympic Games she won 16 medals (11 gold, 4 silver and 1 bronze) and held "
    "35 world records; a crossbench peer since 2010; she had earlier been a board member of the Sports Council for Wales, "
    "the English Lottery Awards Panel, UK Sport, the National Disability Council, Transport for London, the London Legacy "
    "Development Corporation and the BBC, and chair of ukactive; she was then a board member of Yorkshire Cricket.",
    "Penodwyd yn Aelod Cymru o UK Sport am bedair blynedd; fe’i ganed a’i magu yng Nghaerdydd; BA mewn Gwleidyddiaeth a "
    "Gweinyddiaeth Gymdeithasol o Loughborough; mewn pum Gemau Paralympaidd enillodd 16 medal (11 aur, 4 arian ac 1 efydd) "
    "a dal 35 record byd; arglwydd croesfainc ers 2010; bu cyn hynny’n aelod o fyrddau Cyngor Chwaraeon Cymru, Panel "
    "Gwobrau’r Loteri yn Lloegr, UK Sport, y Cyngor Anabledd Cenedlaethol, Transport for London, Corfforaeth Datblygu "
    "Etifeddiaeth Llundain a’r BBC, ac yn gadeirydd ukactive; roedd ar y pryd yn aelod o fwrdd Criced Swydd Efrog."),
   "https://gov.uk/government/news/the-secretary-of-state-has-appointed-baroness-tanni-grey-thompson-as-the-wales-member-on-the-board-of-uk-sport")

ADD["person:tanni-grey-thompson"] = dict(
    en=[
        "## A Voice in the Lords",
        "When Tanni Grey-Thompson took her seat in the House of Lords in 2010, she came as an independent crossbench peer, "
        "bound to no party.[[cite:f10a-gw-tanni]] She has taken an active part in its debates ever since, above all on "
        "sport, disability, health, welfare and the lives of young people.[[cite:f10a-nu-tanni]]",
        "She brought to that work far more than her medals. Before and after her racing years she had worked as a "
        "development officer and as a coach on the pathway that brings young talent through, and she had raced at three "
        "Commonwealth Games for Wales as well as at five Paralympic Games.[[cite:f10a-gw-tanni]]",
        "Her advice was sought across public life. Over the years she served on the boards of the Sports Council for Wales, "
        "UK Sport, the National Disability Council, Transport for London, the London Legacy Development Corporation and the "
        "BBC, and she chaired ukactive, which works to help people lead more active lives. She later joined the board of "
        "Yorkshire Cricket as well.[[cite:f10a-govuk-ukboard]]",
        "## The Duty of Care",
        "In December 2015, as part of its new strategy for sport, Sporting Future, the government asked her to lead an "
        "independent review of the duty of care that sport owes to everyone who takes part in it.[[cite:f10a-govuk-dutycare]] "
        "Her report was published on 21 April 2017. UK Sport welcomed what it called her recommendations for improving the "
        "welfare and duty of care for all those engaged in sport, and "
        "promised to weigh carefully the ones that touched high-performance sport.[[cite:f10a-uks-dutycare]]",
        "It was work that suited her well. She had come up through Welsh sport herself, from St Cyres school in Penarth to "
        "Bridgend Athletic Club, which she joined at fifteen,[[cite:f10a-gw-tanni]] and she knew from her own life how much "
        "an athlete depends on the care of the people around them.",
        "## Chancellor of Northumbria",
        "In 2015 the governors of Northumbria University in Newcastle chose her as their Chancellor, and she took up the post "
        "on 27 July that year, following Lord Stevens of Kirkwhelpington. The Chancellor is the ceremonial head of the "
        "university, who presides when degrees are given and speaks for it at home and abroad.[[cite:f10a-nu-tanni]]",
        "The university recalled that she had won the London Wheelchair Marathon six times between 1992 and 2002, and that "
        "she had been made a Dame in 2005 for her services to sport. Tanni said of the honour: ‘In my career I have tried to "
        "inspire young people to be the best that they can be, to take chances and to bring about positive change in "
        "society.’[[cite:f10a-nu-tanni]] The Vice-Chancellor, Professor Andrew Wathey, "
        "answered that she was an inspiration to millions around the world, and that her work as a champion of diversity, "
        "young people and wellbeing would enrich the life of the university.[[cite:f10a-nu-tanni]]",
        "## Chair of Sport Wales",
        "The greatest honour came from home. On International Women’s Day in 2022 the Welsh Government named her the new "
        "Chair of Sport Wales, and she began the work on 4 July, taking over from Lawrence Conway. The Deputy Minister for "
        "Arts and Sport, Dawn Bowden, said that she had inspired a nation in the competitive arena, and called her ‘a credible and persuasive voice for youth, for women, and for disabled "
        "athletes’.[[cite:f10a-gw-tanni]]",
        "At the time she was also chair of UK Active, a trustee of the Commonwealth Sports Foundation and an ambassador for "
        "UNICEF.[[cite:f10a-gw-tanni]] But for Tanni the new post had a special meaning. Sport Wales, and Elite Cymru, had been "
        "the first board she ever joined, while she was still racing, so the appointment completed a circle. That same year "
        "she was made the Wales member of the board of UK Sport for four years.[[cite:f10a-govuk-ukboard]] ‘I firmly "
        "believe,’ she said, ‘that had I not been born and raised in Wales, I would not have experienced the opportunities "
        "that came my way.’[[cite:f10a-gw-tanni]] The girl from Cardiff who raced for Wales at fifteen now leads the sport of "
        "the whole nation.",
    ],
    cy=[
        "## Llais yn yr Arglwyddi",
        "Pan gymerodd Tanni Grey-Thompson ei sedd yn Nhŷ’r Arglwyddi yn 2010, daeth yno fel arglwydd croesfainc annibynnol, "
        "heb fod yn rhwym wrth unrhyw blaid.[[cite:f10a-gw-tanni]] Mae wedi cymryd rhan weithgar yn ei ddadleuon byth "
        "oddi ar hynny, yn bennaf am chwaraeon, anabledd, iechyd, lles a bywydau pobl ifanc.[[cite:f10a-nu-tanni]]",
        "Daeth â llawer mwy na’i medalau i’r gwaith hwnnw. Cyn ac wedi ei blynyddoedd rasio bu’n gweithio fel swyddog "
        "datblygu ac fel hyfforddwr ar y llwybr sy’n dod â thalent ifanc yn ei blaen, a bu’n rasio dros Gymru mewn tair Gêm "
        "y Gymanwlad yn ogystal â phum Gemau Paralympaidd.[[cite:f10a-gw-tanni]]",
        "Gofynnwyd am ei chyngor ar draws bywyd cyhoeddus. Dros y blynyddoedd bu ar fyrddau Cyngor Chwaraeon Cymru, UK "
        "Sport, y Cyngor Anabledd Cenedlaethol, Transport for London, Corfforaeth Datblygu Etifeddiaeth Llundain a’r BBC, a "
        "bu’n gadeirydd ukactive, sy’n gweithio i helpu pobl i fyw bywydau mwy egnïol. Ymunodd yn ddiweddarach â bwrdd "
        "Criced Swydd Efrog hefyd.[[cite:f10a-govuk-ukboard]]",
        "## Y ddyletswydd gofal",
        "Ym mis Rhagfyr 2015, yn rhan o’i strategaeth newydd ar gyfer chwaraeon, Sporting Future, gofynnodd y llywodraeth "
        "iddi arwain adolygiad annibynnol o’r ddyletswydd gofal sydd gan chwaraeon tuag at bawb sy’n cymryd rhan.[[cite:f10a-govuk-dutycare]] "
        "Cyhoeddwyd ei hadroddiad ar 21 Ebrill 2017. Croesawodd UK Sport yr hyn a alwodd yn ei hargymhellion ar gyfer gwella "
        "lles a dyletswydd gofal pawb sy’n ymwneud â chwaraeon, ac addawodd "
        "bwyso’n ofalus y rhai a gyffyrddai â chwaraeon perfformiad uchel.[[cite:f10a-uks-dutycare]]",
        "Roedd yn waith a’i siwtiai’n dda. Daeth hi ei hun i fyny drwy chwaraeon Cymru, o ysgol St Cyres ym Mhenarth i Glwb "
        "Athletau Pen-y-bont, yr ymunodd ag ef yn bymtheg oed,[[cite:f10a-gw-tanni]] a gwyddai o’i bywyd ei hun gymaint y "
        "mae athletwr yn dibynnu ar ofal y bobl o’i gwmpas.",
        "## Canghellor Northumbria",
        "Yn 2015 dewisodd llywodraethwyr Prifysgol Northumbria yn Newcastle hi’n Ganghellor, a dechreuodd ar y swydd ar 27 "
        "Gorffennaf y flwyddyn honno, gan ddilyn yr Arglwydd Stevens o Kirkwhelpington. Y Canghellor yw pennaeth seremonïol "
        "y brifysgol, sy’n llywyddu pan roddir graddau ac yn siarad drosti gartref a thramor.[[cite:f10a-nu-tanni]]",
        "Cofiodd y brifysgol iddi ennill Marathon Cadair Olwyn Llundain chwe gwaith rhwng 1992 a 2002, a’i gwneud yn Fonesig "
        "yn 2005 am ei gwasanaeth i chwaraeon. Meddai Tanni am yr anrhydedd: ‘Yn fy ngyrfa ceisiais ysbrydoli pobl ifanc i "
        "fod y gorau y gallant fod, i fentro ac i sicrhau newid cadarnhaol yn y gymdeithas.’[[cite:f10a-nu-tanni]] Atebodd yr Is-Ganghellor, yr Athro Andrew Wathey, "
        "ei bod yn ysbrydoliaeth i filiynau ledled y byd, ac y byddai ei gwaith dros amrywiaeth, pobl ifanc a lles yn "
        "cyfoethogi bywyd y brifysgol.[[cite:f10a-nu-tanni]]",
        "## Cadeirydd Chwaraeon Cymru",
        "O gartref y daeth yr anrhydedd fwyaf. Ar Ddiwrnod Rhyngwladol y Menywod yn 2022 enwodd Llywodraeth Cymru hi’n "
        "Gadeirydd newydd Chwaraeon Cymru, a dechreuodd ar y gwaith ar 4 Gorffennaf, gan olynu Lawrence Conway. Dywedodd y "
        "Dirprwy Weinidog Celfyddydau a Chwaraeon, Dawn Bowden, ei bod wedi ysbrydoli cenedl yn y maes cystadlu, a’i galw’n ‘llais credadwy a pherswadiol dros bobl ifanc, menywod "
        "ac athletwyr anabl’.[[cite:f10a-gw-tanni]]",
        "Ar y pryd roedd hefyd yn gadeirydd UK Active, yn ymddiriedolwr Sefydliad Chwaraeon y Gymanwlad ac yn llysgennad i "
        "UNICEF.[[cite:f10a-gw-tanni]] Ond i Tanni roedd ystyr arbennig i’r swydd newydd. Chwaraeon Cymru, ac Elite Cymru, "
        "oedd y bwrdd cyntaf iddi ymuno ag ef erioed, tra oedd yn dal i rasio, felly roedd y penodiad yn cwblhau cylch. "
        "Yr un flwyddyn fe’i gwnaed yn aelod Cymru ar fwrdd UK Sport am bedair blynedd.[[cite:f10a-govuk-ukboard]] "
        "‘Rwy’n credu’n gryf,’ meddai, ‘na fyddwn wedi cael y cyfleoedd a ddaeth i’m rhan oni bai i mi gael fy ngeni a’m "
        "magu yng Nghymru.’[[cite:f10a-gw-tanni]] Mae’r ferch o Gaerdydd a rasiodd dros Gymru yn bymtheg oed yn awr yn arwain "
        "chwaraeon y genedl gyfan.",
    ],
)


# ================================================================ people/elizabeth-phillips-hughes
_c("f10a-hh-history", ("Hughes Hall", "Hughes Hall"), "History of Hughes Hall",
   ("Hughes Hall, University of Cambridge", "Hughes Hall, Prifysgol Caergrawnt"),
   ("Hughes Hall was founded in 1885, in the Victorian age of college foundations that, at Girton, Newnham and Hughes "
    "Hall, pioneered university education for women; its main building, now the Margaret Wileman Building, was designed "
    "by William Fawcett, one of Cambridge’s most distinguished architects, and inaugurated in 1895, built largely thanks "
    "to a bequest from the trustees of Jurgen Edward Pfeiffer and his wife Emily, whose name the Pfeiffer Wing keeps; it "
    "was unique in specialising in women graduates and is known as the oldest graduate college of the University; women "
    "became full members of the University in 1948, and within a year the college became a recognised institution and "
    "took the name Hughes Hall, honouring its first Principal, Elizabeth Phillips Hughes (1851–1925); calling it a ‘Hall’ "
    "was a nod to the medieval custom; it began to admit men in 1973, the first all-women college of the University to "
    "do so, fulfilling an old vision of its first Principal, who told the Royal Commission on Secondary Education in 1894 "
    "that first-rate training would not come until men and women were trained together, the ideal being an institution "
    "with ‘mixed staff and mixed classes’; it received its Royal Charter in 2006 and became a full college; training "
    "teachers are still an important core of its students; Girton (1869), Newnham (1871) and Hughes Hall (1885); Chancellor’s Court was opened in 1992 by the Chancellor, the Duke of Edinburgh, the Centenary Building in 1997, the Fenner’s Building, overlooking the University cricket ground, in 2005, and Gresham Court in 2016; the college has had sixteen principals, now called President; she collected a community of international students around "
    "her and built firm contacts with Japan by visiting in 1901–1902.",
    "Sefydlwyd Hughes Hall yn 1885, yn oes Fictoraidd sefydlu colegau a fu, yn Girton, Newnham a Hughes Hall, yn arloesi "
    "addysg prifysgol i fenywod; cynlluniwyd ei brif adeilad, Adeilad Margaret Wileman yn awr, gan William Fawcett, un o "
    "benseiri mwyaf nodedig Caergrawnt, a’i agor yn 1895, wedi’i godi’n bennaf diolch i gymynrodd gan ymddiriedolwyr Jurgen "
    "Edward Pfeiffer a’i wraig Emily, y mae Adain Pfeiffer yn cadw eu henw; roedd yn unigryw am arbenigo mewn menywod "
    "graddedig a’i adnabod fel coleg graddedig hynaf y Brifysgol; daeth menywod yn aelodau llawn o’r Brifysgol yn 1948, ac "
    "o fewn blwyddyn daeth y coleg yn sefydliad cydnabyddedig a chymryd yr enw Hughes Hall, er anrhydedd i’w Phrifathrawes "
    "gyntaf, Elizabeth Phillips Hughes (1851–1925); nod at yr arfer canoloesol oedd ei alw’n ‘Hall’; dechreuodd dderbyn "
    "dynion yn 1973, y coleg merched cyntaf yn y Brifysgol i wneud hynny, gan wireddu hen weledigaeth ei Phrifathrawes "
    "gyntaf, a ddywedodd wrth y Comisiwn Brenhinol ar Addysg Uwchradd yn 1894 na cheid hyfforddiant o’r radd flaenaf nes "
    "hyfforddi dynion a menywod gyda’i gilydd, a’r sefydliad delfrydol yn un â ‘staff cymysg a dosbarthiadau cymysg’; "
    "cafodd ei Siarter Frenhinol yn 2006 a dod yn goleg llawn; mae athrawon dan hyfforddiant yn dal yn graidd pwysig o’i "
    "fyfyrwyr; Girton (1869), Newnham (1871) a Hughes Hall (1885); agorwyd Chancellor’s Court yn 1992 gan y Canghellor, Dug Caeredin, yr Adeilad Canmlwyddiant yn 1997, Adeilad Fenner’s, uwchben maes criced y Brifysgol, yn 2005, a Gresham Court yn 2016; bu gan y coleg un ar bymtheg o benaethiaid, a elwir yn Llywydd yn awr; casglodd gymuned o fyfyrwyr rhyngwladol o’i chwmpas a meithrin cysylltiadau cadarn â Japan drwy ymweld yn "
    "1901–1902."),
   "https://www.hughes.cam.ac.uk/about/history/")

_c("f10a-cup-yasui", ("Britain and Japan", "Britain and Japan"),
   "Yasui Tetsu (1870–1945): promoter of women’s higher education",
   ("Britain and Japan: Biographical Portraits, vol. X (Cambridge University Press)", "Britain and Japan: Biographical Portraits, cyf. X (Gwasg Prifysgol Caergrawnt)"),
   ("Yasui Tetsu was born in Tokyo on 23 February 1870, of a family that had been samurai for many generations; she "
    "trained at the Tokyo Women’s Teachers’ Training College; she studied at the Cambridge Training College for Women "
    "Teachers, where she was deeply influenced by Elizabeth Phillips Hughes; after three years’ study in England she took "
    "a full-time teaching post in Tokyo; in 1904 she was posted to Thailand, and this was followed by a further year’s "
    "study in Wales; on her return she helped Nitobe Inazō establish Tokyo Joshi Daigaku (Tokyo Woman’s Christian "
    "University), to which she gave the rest of her life; she died in 1945.",
    "Ganed Yasui Tetsu yn Tokyo ar 23 Chwefror 1870, o deulu a fu’n samurai ers cenedlaethau lawer; hyfforddodd yng "
    "Ngholeg Hyfforddi Athrawesau Tokyo; astudiodd yng Ngholeg Hyfforddi Athrawesau Caergrawnt, lle cafodd Elizabeth "
    "Phillips Hughes ddylanwad dwfn arni; wedi tair blynedd o astudio yn Lloegr cymerodd swydd ddysgu amser llawn yn Tokyo; "
    "yn 1904 fe’i hanfonwyd i Wlad Thai, a dilynwyd hyn gan flwyddyn arall o astudio yng Nghymru; ar ei dychwelyd helpodd "
    "Nitobe Inazō i sefydlu Tokyo Joshi Daigaku (Prifysgol Gristnogol y Menywod, Tokyo), a rhoddodd weddill ei hoes iddi; "
    "bu farw yn 1945."),
   "https://www.cambridge.org/core/books/britain-japan-biographical-portraits-vol-x/yasui-tetsu-18701945-promoter-of-womens-higher-education/404872B549B62CD3414097D139F29E60")

ADD["person:elizabeth-phillips-hughes"] = dict(
    en=[
        "## Men and Women Trained Together",
        "Her college was for women, but Elizabeth Phillips Hughes looked further ahead than most of her age. When she gave "
        "evidence to the Royal Commission on Secondary Education in 1894, she told it that first-rate training of teachers "
        "would never come until men and women were trained together. The ideal place, she said, would have ‘mixed staff and "
        "mixed classes’.[[cite:f10a-hh-history]]",
        "She belonged to a great age of new colleges: Girton in 1869, Newnham in 1871 and her own in 1885 all opened "
        "university learning to women.[[cite:f10a-hh-history]] Yet it took the University of Cambridge a long time to catch up with her. Women only became full members of the "
        "University in 1948. Her old college began to admit men in 1973, the first of the women’s colleges of Cambridge to "
        "do so, and the college itself sees that step as the fulfilment of her vision and of her belief in fair and equal "
        "learning.[[cite:f10a-hh-history]]",
        "Her college was unusual in another way too. Girton and Newnham had opened the University to young women, but the "
        "Training College took in women who had already graduated, and so it led the way in planning its "
        "work around graduate students. Today Hughes Hall is known as the oldest graduate college of the University.[[cite:f10a-hh-history]]",
        "## A Pupil From Tokyo",
        "She gathered round her a community of students from many countries,[[cite:f10a-hh-history]] and one of them carried "
        "her ideas across the world. Yasui Tetsu was born in Tokyo on 23 February 1870, of a family that had been samurai "
        "for many generations, and trained as a teacher at the Tokyo Women’s Teachers’ Training College. She then came to "
        "the Cambridge Training College for Women Teachers, where she was deeply influenced by Elizabeth Hughes.[[cite:f10a-cup-yasui]]",
        "After three years of study in England, Yasui went home to teach in Tokyo, and later spent a further year studying "
        "in Wales. Back in Japan she helped Nitobe Inazō to found Tokyo Woman’s Christian University, and she gave the rest "
        "of her life to it until her death in 1945.[[cite:f10a-cup-yasui]] The links ran both ways, for Elizabeth Hughes "
        "herself built firm friendships with Japan on her visit of 1901 and 1902.[[cite:f10a-hh-history]]",
        "## The House on the Cricket Field",
        "In Cambridge her work can still be seen in stone. The fine building that her college moved into in 1895 was "
        "designed by William Fawcett, one of the most distinguished architects of the city, and it was built largely "
        "thanks to a bequest from the trustees of Jurgen Edward Pfeiffer and his wife Emily, whose name its Pfeiffer Wing "
        "keeps. Today it is called the Margaret Wileman Building, after the college’s seventh principal.[[cite:f10a-hh-history]]",
        "When the college became a recognised institution of the University, a year after women were admitted as members, "
        "it took the name Hughes Hall in honour of its first principal. Calling it a ‘Hall’ was a nod to the oldest "
        "customs of Cambridge, where the first colleges were known as halls. In 2006 it received its Royal Charter and "
        "became a full college of the University.[[cite:f10a-hh-history]]",
        "The college has kept growing around her first house. Chancellor’s Court was opened in 1992 by the Chancellor of "
        "the University, the Duke of Edinburgh, and the Centenary Building followed in 1997. In 2005 came the Fenner’s "
        "Building, which looks out over the University’s old cricket ground, and in 2016 Gresham Court rose across the "
        "field from the Wileman Building. Sixteen principals have led the college since she opened it, and its head is "
        "now called its President.[[cite:f10a-hh-history]]",
        "It still remembers where it began. Teachers in training are still an important part of its students every "
        "year,[[cite:f10a-hh-history]] and so the woman from Carmarthen who believed that the quickest way to better "
        "schools was to train good teachers is still doing that work, more than a century after she first opened its doors, through the college that bears her name.",
    ],
    cy=[
        "## Hyfforddi dynion a menywod gyda’i gilydd",
        "Coleg i fenywod oedd ei choleg hi, ond edrychai Elizabeth Phillips Hughes ymhellach ymlaen na’r rhan fwyaf yn ei "
        "hoes. Pan roddodd dystiolaeth i’r Comisiwn Brenhinol ar Addysg Uwchradd yn 1894, dywedodd wrtho na cheid byth "
        "hyfforddiant o’r radd flaenaf i athrawon nes hyfforddi dynion a menywod gyda’i gilydd. Byddai’r lle delfrydol, "
        "meddai, â ‘staff cymysg a dosbarthiadau cymysg’.[[cite:f10a-hh-history]]",
        "Perthynai i oes fawr o golegau newydd: agorodd Girton yn 1869, Newnham yn 1871 a’i choleg hi yn "
        "1885 ddysg prifysgol i fenywod.[[cite:f10a-hh-history]] Eto cymerodd Prifysgol Caergrawnt amser hir i ddal i fyny â hi. Dim ond yn 1948 y daeth menywod yn aelodau llawn o’r "
        "Brifysgol. Dechreuodd ei hen goleg dderbyn dynion yn 1973, y cyntaf o golegau merched Caergrawnt i wneud hynny, ac "
        "mae’r coleg ei hun yn gweld y cam hwnnw’n wireddu ei gweledigaeth a’i chred mewn dysg deg a chyfartal.[[cite:f10a-hh-history]]",
        "Roedd ei choleg yn anarferol mewn ffordd arall hefyd. Roedd Girton a Newnham wedi agor y Brifysgol i ferched ifanc, "
        "ond derbyniai’r Coleg Hyfforddi fenywod a oedd eisoes wedi graddio, ac felly arweiniodd y ffordd wrth gynllunio’i "
        "waith o gwmpas myfyrwyr graddedig. Heddiw adwaenir Hughes Hall fel coleg graddedig hynaf y "
        "Brifysgol.[[cite:f10a-hh-history]]",
        "## Disgybl o Tokyo",
        "Casglodd o’i chwmpas gymuned o fyfyrwyr o lawer gwlad,[[cite:f10a-hh-history]] ac aeth un ohonynt â’i syniadau ar "
        "draws y byd. Ganed Yasui Tetsu yn Tokyo ar 23 Chwefror 1870, o deulu a fu’n samurai ers cenedlaethau lawer, a "
        "hyfforddodd yn athrawes yng Ngholeg Hyfforddi Athrawesau Tokyo. Daeth wedyn i Goleg Hyfforddi Athrawesau "
        "Caergrawnt, lle cafodd Elizabeth Hughes ddylanwad dwfn arni.[[cite:f10a-cup-yasui]]",
        "Wedi tair blynedd o astudio yn Lloegr, aeth Yasui adref i ddysgu yn Tokyo, ac yn ddiweddarach treuliodd flwyddyn "
        "arall yn astudio yng Nghymru. Yn ôl yn Japan helpodd Nitobe Inazō i sefydlu Prifysgol Gristnogol y Menywod yn "
        "Tokyo, a rhoddodd weddill ei hoes iddi hyd ei marw yn 1945.[[cite:f10a-cup-yasui]] Rhedai’r cysylltiad y ddwy "
        "ffordd, oherwydd meithrinodd Elizabeth Hughes ei hun gyfeillgarwch cadarn â Japan ar ei hymweliad yn 1901 a 1902.[[cite:f10a-hh-history]]",
        "## Y tŷ ar y maes criced",
        "Yng Nghaergrawnt gellir gweld ei gwaith mewn carreg o hyd. Cynlluniwyd yr adeilad hardd y symudodd ei choleg iddo "
        "yn 1895 gan William Fawcett, un o benseiri mwyaf nodedig y ddinas, a chodwyd ef yn bennaf diolch i gymynrodd gan "
        "ymddiriedolwyr Jurgen Edward Pfeiffer a’i wraig Emily, y mae Adain Pfeiffer yn cadw eu henw. Heddiw fe’i gelwir yn "
        "Adeilad Margaret Wileman, ar ôl seithfed prifathrawes y coleg.[[cite:f10a-hh-history]]",
        "Pan ddaeth y coleg yn sefydliad cydnabyddedig o’r Brifysgol, flwyddyn wedi derbyn menywod yn aelodau, cymerodd yr "
        "enw Hughes Hall er anrhydedd i’w phrifathrawes gyntaf. Nod at arferion hynaf Caergrawnt oedd ei alw’n ‘Hall’, gan "
        "mai neuaddau oedd enw’r colegau cyntaf. Yn 2006 cafodd ei Siarter Frenhinol a dod yn goleg llawn o’r Brifysgol.[[cite:f10a-hh-history]]",
        "Mae’r coleg wedi dal i dyfu o gwmpas ei thŷ cyntaf. Agorwyd Chancellor’s Court yn 1992 gan Ganghellor y "
        "Brifysgol, Dug Caeredin, a dilynodd yr Adeilad Canmlwyddiant yn 1997. Yn 2005 daeth Adeilad Fenner’s, sy’n edrych "
        "allan dros hen faes criced y Brifysgol, ac yn 2016 cododd Gresham Court ar draws y maes o Adeilad Wileman. Mae un "
        "ar bymtheg o benaethiaid wedi arwain y coleg ers iddi hi ei agor, a Llywydd yw teitl ei bennaeth yn awr.[[cite:f10a-hh-history]]",
        "Nid anghofiodd erioed ble y dechreuodd. Mae athrawon dan hyfforddiant yn dal yn rhan bwysig o’i fyfyrwyr bob "
        "blwyddyn,[[cite:f10a-hh-history]] ac felly mae’r wraig o Gaerfyrddin a gredai mai’r ffordd gyflymaf at well ysgolion "
        "oedd hyfforddi athrawon da yn dal i wneud y gwaith hwnnw, fwy na chanrif wedi iddi agor ei ddrysau gyntaf, drwy’r coleg sy’n dwyn ei henw.",
    ],
)


# ================================================================ towns/usk
_c("f10a-cadw-uskprison", ("Cadw", "Cadw"), "HM Prison Usk (listed building 2155)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("The prison occupies the site of a Roman road, crossroads and cemetery of the Roman town; built 1841–2 by T. H. Wyatt "
    "and enlarged in 1868 by W. P. James, county surveyor; its layout follows the panopticon plan devised by Bentham and "
    "used at Pentonville, the model for prisons for a generation; the new House of Correction replaced the earlier prison "
    "in Bridge Street, later called the Old Bridewell; its cost is recorded as £16,000 or £22,000; when opened it held 100 men and 20 women; a high stone wall with a "
    "central gateway flanked by five-sided towers; listed Grade II* as a mid 19th-century gaol, mainly unaltered.",
    "Saif y carchar ar safle ffordd Rufeinig, croesffordd a mynwent y dref Rufeinig; codwyd 1841–2 gan T. H. Wyatt a’i "
    "helaethu yn 1868 gan W. P. James, syrfëwr y sir; dilyn ei gynllun y cynllun panopticon a ddyfeisiodd Bentham ac a "
    "ddefnyddiwyd yn Pentonville, patrwm carchardai am genhedlaeth; disodlodd y Tŷ Cywiro newydd yr hen garchar yn Stryd "
    "y Bont, a elwid wedyn yr Hen Fridwel; cofnodir ei gost fel £16,000 neu £22,000; pan agorodd daliai 100 o ddynion ac 20 o fenywod; mur carreg uchel gyda phorth "
    "canolog rhwng tyrau pum ochr; rhestredig Gradd II* fel carchar o ganol y 19eg ganrif, heb ei newid fawr."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2155")

_c("f10a-cadw-usksessions", ("Cadw", "Cadw"), "The Sessions House including balustraded terrace, Usk (listed building 2154)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("Built 1875–7 by T. H. Wyatt, who had built the gaol beside it over two decades before; the Quarter Sessions court for "
    "Monmouthshire, which had earlier met in the Market House; opened in 1877 by Samuel Bosanquet; one courtroom was "
    "destroyed by fire in 1944 and the Quarter Sessions moved to Newport, permanently from 1950; a magistrates’ court until "
    "1995, it was bought in 1999 by Usk Town Council as a civic centre; a court-house in the style of an Italian pavilion, "
    "of red rock-faced sandstone and pale yellow limestone; the library holds an important legal library bequeathed by Sir "
    "Henry Mather Jackson; Wyatt, nephew of the Duke of Beaufort’s agent, did many commissions in north-east Monmouthshire, most notably for the Rolls family and their houses at The Hendre and Llangattock; the courtroom keeps an almost complete set of fittings, with painted labels for counsel, jury, "
    "clerk and witnesses; below the dock a cell and passage once led to the prison; listed Grade II* as an unusual "
    "survival in a small market town of a court with its original fittings and layout.",
    "Codwyd 1875–7 gan T. H. Wyatt, a fu’n codi’r carchar gerllaw dros ddau ddegawd ynghynt; llys Sesiwn Chwarter sir "
    "Fynwy, a gyfarfu cyn hynny yn Nhŷ’r Farchnad; agorwyd yn 1877 gan Samuel Bosanquet; dinistriwyd un llys gan dân yn "
    "1944 a symudodd y Sesiwn Chwarter i Gasnewydd, yn barhaol o 1950; llys ynadon hyd 1995, fe’i prynwyd yn 1999 gan "
    "Gyngor Tref Brynbuga yn ganolfan ddinesig; llys yn null pafiliwn Eidalaidd, o dywodfaen coch garw a chalchfaen melyn "
    "golau; yn y llyfrgell mae llyfrgell gyfreithiol bwysig a adawodd Syr Henry Mather Jackson; gwnaeth Wyatt, nai i asiant Dug Beaufort, lawer o gomisiynau yng ngogledd-ddwyrain sir Fynwy, yn bennaf i deulu Rolls a’u tai yn yr Hendre a Llangatwg; ceidw’r llys set bron yn "
    "gyflawn o’i gelfi, gyda labeli wedi’u peintio i’r cwnsler, y rheithgor, y clerc a’r tystion; o dan y doc arweiniai "
    "cell a thramwyfa gynt i’r carchar; rhestredig Gradd II* fel goroesiad anarferol mewn tref farchnad fechan o lys gyda’i "
    "gelfi a’i drefn wreiddiol."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=2154")

ADD["town:town-usk"] = dict(
    en=[
        "## Pwll Melyn",
        "Adam of Usk wrote of the castles that fell to Owain Glyndŵr’s host, and he also set down the day the war came to "
        "the walls of his own town. Gruffudd, the eldest son of Owain, came with a great following and made an assault on "
        "the castle of Usk. It had been made ready for defence, and inside were Lord Grey of Codnor, Sir John Greyndour and "
        "many of the king’s soldiers.[[cite:bt-pwll-usk]]",
        "The battle was fought on the hill above the town that the old writers call Mynydd y Pwll Melyn. The Welsh fought "
        "with great courage and with skilful use of their pikes and bows, but the day went against them, and some 1,500 "
        "were killed or taken. Owain’s younger brother Tudur fell there.[[cite:bt-wylie2-usk]] The English drove the rest "
        "across the river Usk towards the hills of Upper Gwent and through the monks’ wood, where Gruffudd was taken. He "
        "was held a prisoner and died in the Tower of London.[[cite:bt-pwll-usk]]",
        "Adam dates the fight to the feast of Saint Gregory, while another chronicle of the time gives 5 May 1405. The "
        "monks’ wood is Monkswood, about a mile and a half north-west of Usk.[[cite:bt-pwll-usk]] The rising went on, and "
        "that same summer a French army sailed in a fleet of 120 ships and landed at Milford Haven and was met by Owain with a great force amid great "
        "rejoicing. Together they took the town of Haverfordwest and marched on to Tenby.[[cite:bt-wylie2-usk]]",
        "## The Gaol and the Court",
        "Four centuries later, Usk became the place where the county kept its law. Its gaol was built in 1841 and 1842 by "
        "the architect T. H. Wyatt, to replace an older prison in Bridge Street that came to be called the Old Bridewell. "
        "Its plan followed the panopticon of Jeremy Bentham, used at Pentonville in London, which was the model for prisons "
        "for a whole generation. When it opened it held a hundred men and twenty women, and it was enlarged in 1868.[[cite:f10a-cadw-uskprison]]",
        "Seen from outside, it is a fortress of red sandstone, with a high stone wall and a central gateway between two "
        "five-sided towers. Its cost was recorded as £16,000 or as £22,000, and Cadw lists it at Grade II* as a "
        "gaol of the mid 1800s that has hardly been altered.[[cite:f10a-cadw-uskprison]]",
        "Wyatt, the nephew of the Duke of Beaufort’s agent, did much work in this corner of Monmouthshire, above "
        "all for the Rolls family at The Hendre and Llangattock.[[cite:f10a-cadw-usksessions]] Beside the gaol he built the Sessions House in 1875 to 1877, as the Quarter Sessions court for Monmouthshire, which "
        "until then had met in the Market House. It was opened in 1877 by Samuel Bosanquet. It is built in the style of an "
        "Italian pavilion, of red sandstone and pale yellow limestone, and its courtroom still keeps almost all its old "
        "fittings, with painted labels to show where counsel, jury, clerk and witnesses should sit. Below the dock, a cell "
        "and a passage once led straight into the prison next door.[[cite:f10a-cadw-usksessions]]",
        "One courtroom was lost to fire in 1944, and from 1950 the Quarter Sessions met at Newport. The building served as a "
        "magistrates’ court until 1995, and in 1999 Usk Town Council bought it as the civic centre of the town. Its library "
        "still holds the fine legal library left to it by Sir Henry Mather Jackson.[[cite:f10a-cadw-usksessions]]",
        "## Burrium Beneath the Town",
        "Even the gaol brings the story back to where Usk began. It stands on Roman ground, over a Roman road, a crossroads "
        "and a cemetery of the town that grew up beside the fortress of Burrium.[[cite:f10a-cadw-uskprison]] From the "
        "Roman legions to the castle of the de Clares, the field of Pwll Melyn and the courts of Victorian Monmouthshire, "
        "this small town on its river has stood at the centre of the history of Gwent.",
    ],
    cy=[
        "## Pwll Melyn",
        "Ysgrifennodd Adda o Frynbuga am y cestyll a gwympodd i lu Owain Glyndŵr, a chofnododd hefyd y dydd y daeth y rhyfel "
        "at furiau ei dref ei hun. Daeth Gruffudd, mab hynaf Owain, gyda llu mawr ac ymosod ar gastell Brynbuga. Roedd wedi’i "
        "baratoi i’w amddiffyn, ac ynddo roedd yr Arglwydd Grey o Codnor, Syr John Greyndour a llawer o filwyr y brenin.[[cite:bt-pwll-usk]]",
        "Ymladdwyd y frwydr ar y bryn uwchben y dref a eilw’r hen awduron yn Fynydd y Pwll Melyn. Ymladdodd y Cymry’n ddewr "
        "iawn a defnyddio’u picellau a’u bwâu’n fedrus, ond aeth y dydd yn eu herbyn, a lladdwyd neu daliwyd rhyw 1,500. "
        "Syrthiodd Tudur, brawd iau Owain, yno.[[cite:bt-wylie2-usk]] Gyrrodd y Saeson y gweddill dros afon Wysg tua bryniau "
        "Gwent Uwch Coed a thrwy goed y mynaich, lle daliwyd Gruffudd. Fe’i cadwyd yn garcharor a bu farw yn Nhŵr Llundain.[[cite:bt-pwll-usk]]",
        "Mae Adda’n dyddio’r ymladd i ŵyl Sant Grigor, tra bo cronicl arall o’r cyfnod yn rhoi 5 Mai 1405. Coed y mynaich "
        "yw Monkswood, tua milltir a hanner i’r gogledd-orllewin o Frynbuga.[[cite:bt-pwll-usk]] Aeth y gwrthryfel yn ei "
        "flaen, a’r un haf hwyliodd byddin o Ffrainc mewn llynges o 120 o longau a glanio yn Aberdaugleddau a chael ei chyfarfod gan Owain gyda llu mawr ynghanol "
        "llawenydd mawr. Gyda’i gilydd cymerasant dref Hwlffordd a gorymdeithio ymlaen i Ddinbych-y-pysgod.[[cite:bt-wylie2-usk]]",
        "## Y carchar a’r llys",
        "Bedair canrif yn ddiweddarach, daeth Brynbuga’n lle i’r sir gadw ei chyfraith. Codwyd ei charchar yn 1841 a 1842 "
        "gan y pensaer T. H. Wyatt, yn lle hen garchar yn Stryd y Bont a ddaeth i’w alw’n Hen Fridwel. Dilynai ei gynllun "
        "banopticon Jeremy Bentham, a ddefnyddiwyd yn Pentonville yn Llundain, a fu’n batrwm carchardai am genhedlaeth "
        "gyfan. Pan agorodd daliai gant o ddynion ac ugain o fenywod, ac fe’i helaethwyd yn 1868.[[cite:f10a-cadw-uskprison]]",
        "O’r tu allan, caer o dywodfaen coch ydyw, gyda mur carreg uchel a phorth canolog rhwng dau dŵr pum ochr. Cofnodwyd ei gost "
        "fel £16,000 neu £22,000, ac mae Cadw’n ei restru’n Radd II* fel carchar o ganol y 1800au na newidiwyd fawr arno.[[cite:f10a-cadw-uskprison]]",
        "Gwnaeth Wyatt, nai i asiant Dug Beaufort, lawer o waith yn y gornel hon o sir Fynwy, yn bennaf i "
        "deulu Rolls yn yr Hendre a Llangatwg.[[cite:f10a-cadw-usksessions]] Wrth ochr y carchar cododd Dŷ’r Sesiwn yn 1875 i 1877, yn llys Sesiwn Chwarter sir Fynwy, a fu’n cyfarfod hyd hynny "
        "yn Nhŷ’r Farchnad. Fe’i hagorwyd yn 1877 gan Samuel Bosanquet. Mae wedi’i godi yn null pafiliwn Eidalaidd, o "
        "dywodfaen coch a chalchfaen melyn golau, a cheidw’r llys bron y cyfan o’i hen gelfi, gyda labeli wedi’u peintio i "
        "ddangos lle y dylai’r cwnsler, y rheithgor, y clerc a’r tystion eistedd. O dan y doc, arweiniai cell a thramwyfa "
        "gynt yn syth i’r carchar drws nesaf.[[cite:f10a-cadw-usksessions]]",
        "Collwyd un llys i dân yn 1944, ac o 1950 cyfarfu’r Sesiwn Chwarter yng Nghasnewydd. Bu’r adeilad yn llys ynadon hyd "
        "1995, ac yn 1999 prynodd Cyngor Tref Brynbuga ef yn ganolfan ddinesig i’r dref. Mae ei lyfrgell yn dal i gadw’r "
        "llyfrgell gyfreithiol gain a adawodd Syr Henry Mather Jackson iddo.[[cite:f10a-cadw-usksessions]]",
        "## Burrium dan y dref",
        "Mae hyd yn oed y carchar yn dod â’r stori’n ôl at ddechrau Brynbuga. Saif ar dir Rhufeinig, dros ffordd Rufeinig, "
        "croesffordd a mynwent y dref a dyfodd wrth ochr caer Burrium.[[cite:f10a-cadw-uskprison]] O’r llengoedd Rhufeinig i "
        "gastell teulu de Clare, maes Pwll Melyn a llysoedd sir Fynwy yn oes Victoria, bu’r dref fach hon ar ei hafon yng "
        "nghanol hanes Gwent.",
    ],
)


# ================================================================ towns/aberdulais
_c("f10a-cadw-aberaqueduct", ("Cadw", "Cadw"), "Aberdulais Aqueduct (listed building 11838)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("The Tennant Canal, engineered by William Kirkhouse, was begun in 1821, and the aqueduct across the River Neath at "
    "Aberdulais was begun in 1823; the canal opened in 1824 from the Neath Canal at Aberdulais to Port Tennant, Swansea; "
    "traffic declined from the 1860s with the railways, but it did not close to commercial traffic until 1934; a "
    "ten-arched aqueduct of coursed rubble with dressed stone segmental arch rings, the arches wider in the centre; "
    "V-shaped cutwaters with pyramidal caps on the upstream side; towpaths on both sides; it enters a lock on the west "
    "bank and at the east end has a cast-iron trough over an earlier navigable channel before entering Aberdulais Basin; "
    "listed Grade II* as a fine example of early 19th-century canal engineering; Scheduled Ancient Monument GM506.",
    "Dechreuwyd Camlas Tennant, a beiriannwyd gan William Kirkhouse, yn 1821, a dechreuwyd y draphont ddŵr dros afon Nedd "
    "yn Aberdulais yn 1823; agorodd y gamlas yn 1824 o Gamlas Nedd yn Aberdulais i Port Tennant, Abertawe; lleihaodd y "
    "drafnidiaeth o’r 1860au gyda’r rheilffyrdd, ond ni chaeodd i drafnidiaeth fasnachol hyd 1934; traphont ddŵr ddeg bwa o "
    "rwbel cwrs gyda chylchoedd bwa segmentol o garreg nadd, a’r bwâu’n lletach yn y canol; dyfrdorwyr siâp V gyda chapiau "
    "pyramid ar yr ochr i fyny’r afon; llwybrau halio ar y ddwy ochr; mae’n mynd i loc ar y lan orllewinol, ac yn y pen "
    "dwyreiniol mae ganddi gafn haearn bwrw dros sianel fordwyol gynharach cyn mynd i Fasn Aberdulais; rhestredig Gradd II* "
    "fel enghraifft gain o beirianneg camlesi’r 19eg ganrif gynnar; Heneb Gofrestredig GM506."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11838")

_c("f10a-cadw-aberbasin", ("Cadw", "Cadw"), "Aberdulais Basin (listed building 11839)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("The interchange basin is at the head of the Tennant Canal and linked the Neath and Tennant Canals; a dry dock was "
    "also built on its south-east side; an irregular stone-lined basin about 100 metres by 20; at its north-east end it "
    "joins the Neath Canal beneath Pont Gam, while the south-west end, now filled in, joined the aqueduct.",
    "Saif y basn cyfnewid ym mhen Camlas Tennant a chysylltai gamlesi Nedd a Thennant; codwyd doc sych hefyd ar ei ochr "
    "dde-ddwyreiniol; basn afreolaidd wedi’i leinio â cherrig, tua 100 metr wrth 20; yn ei ben gogledd-ddwyreiniol mae’n "
    "ymuno â Chamlas Nedd o dan Bont Gam, tra bo’r pen de-orllewinol, sydd wedi’i lenwi yn awr, yn ymuno â’r draphont ddŵr."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11839")

_c("f10a-ntct-aqueduct", ("Neath & Tennant Canals Trust", "Ymddiriedolaeth Camlesi Nedd a Thennant"), "Aberdulais Aqueduct",
   ("Neath & Tennant Canals Trust", "Ymddiriedolaeth Camlesi Nedd a Thennant"),
   ("The aqueduct, completed in 1824 to join the Neath and Tennant Canals, is a Grade II* listed building and Ancient "
    "Monument; it was badly damaged in February 2020 by Storm Dennis, but a survey showed the damage was not as bad as "
    "had been feared.",
    "Mae’r draphont ddŵr, a gwblhawyd yn 1824 i uno camlesi Nedd a Thennant, yn adeilad rhestredig Gradd II* ac yn Heneb; "
    "fe’i difrodwyd yn ddrwg ym mis Chwefror 2020 gan Storm Dennis, ond dangosodd arolwg nad oedd y difrod cynddrwg ag a "
    "ofnwyd."),
   "https://www.neath-tennant-canals.org.uk/portfolio/aberdulais-aqueduct/")

_c("f10a-lewis-cadoxton", ("Lewis 1849", "Lewis 1849"), "A Topographical Dictionary of Wales: Cadoxton-juxta-Neath",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("Besides the Neath, the parish is watered by the Dylas, and is distinguished for its mineral wealth, manufactures and "
    "public works as much as for its scenery; stone is quarried, and collieries and iron, tin, copper and spelter works "
    "employ most of the people; in 1847 it held the Neath Abbey ironworks, the Crown copper and spelter works, the Mines "
    "Royal copper and spelter works, Kirkhouse’s spelter works, the Aber-Dylas tin-works, the Abernant and Onllwyn "
    "ironworks and many collieries; a splendid brewery was built some years before by the Vale of Neath Company; the Neath canal and the Swansea and Neath Junction canal, joined by a handsome stone "
    "aqueduct at the village of Aber-Dylas, carry the produce to the shipping places at Briton Ferry and Swansea; the Vale "
    "of Neath railway, lately approved by Parliament, will pass through the parish; the church is thought to have been "
    "built about 1300, and holds the pedigree of the Williams family of Dyfryn engraved on sheets of copper, from Iestyn "
    "ab Gwrgan, last native prince of Glamorgan, down to Philip Williams, who died in 1717.",
    "Heblaw Nedd, dyfrheir y plwyf gan Ddulais, ac mae’n nodedig am ei gyfoeth mwynol, ei weithfeydd a’i weithiau "
    "cyhoeddus gymaint ag am ei olygfeydd; cloddir cerrig, a chyflogir y rhan fwyaf o’r bobl gan lofeydd a gweithfeydd "
    "haearn, alcam, copr a sbelter; yn 1847 roedd ynddo waith haearn Abaty Nedd, gwaith copr a sbelter y Crown, gwaith "
    "copr a sbelter y Mines Royal, gwaith sbelter Kirkhouse, gwaith alcam Aberdulais, gweithfeydd haearn Abernant ac "
    "Onllwyn a llawer o lofeydd; codwyd bragdy ysblennydd rai blynyddoedd ynghynt gan Gwmni Cwm Nedd; mae camlas Nedd a chamlas Cyffordd Abertawe a Nedd, a unir gan draphont ddŵr garreg hardd "
    "ym mhentref Aberdulais, yn cludo’r cynnyrch i’r porthladdoedd yn Llansawel ac Abertawe; bydd rheilffordd Cwm Nedd, a "
    "gymeradwywyd gan y Senedd yn ddiweddar, yn mynd drwy’r plwyf; credir i’r eglwys gael ei chodi tua 1300, ac ynddi mae "
    "ach teulu Williams o’r Dyffryn wedi’i hysgythru ar ddalennau copr, o Iestyn ap Gwrgant, tywysog brodorol olaf "
    "Morgannwg, hyd Philip Williams, a fu farw yn 1717."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp139-150")

_c("f10a-cadw-aberlock", ("Cadw", "Cadw"), "Aberdulais Lock on Tennant Canal (listed building 11836)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("On the west bank of the Neath between the Tennant Canal and the aqueduct; a canal lock of about 1823, the only one on "
    "the main line of the Tennant Canal; a lock chamber with parallel walls of coursed stone; the wooden lower gates "
    "survive intact, while the place of the upper gates is kept by their rebate but closed by a wall.",
    "Ar lan orllewinol Nedd rhwng Camlas Tennant a’r draphont ddŵr; loc camlas o tua 1823, yr unig un ar brif lwybr Camlas "
    "Tennant; siambr loc gyda muriau cyfochrog o gerrig cwrs; erys y llifddorau isaf pren yn gyfan, tra cedwir lle’r "
    "llifddorau uchaf gan eu hadwy ond ei gau â mur."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=11836")

ADD["town:town-aberdulais"] = dict(
    en=[
        "## Where Two Canals Meet",
        "The arch of the old tramway bridge is a reminder that the works at the falls stood beside a meeting of waterways. "
        "In 1821 work began on the Tennant Canal, engineered by William Kirkhouse, and in 1824 it opened, running from the "
        "Neath Canal at Aberdulais all the way to Port Tennant at Swansea.[[cite:f10a-cadw-aberaqueduct]]",
        "To join the two canals, the new waterway had to cross the river Neath, and so the great aqueduct at Aberdulais was "
        "begun in 1823. It strides over the river on ten arches of rubble stone, the arches widest in the middle, with "
        "sharp V-shaped cutwaters facing upstream to part the floods. There is a towpath on each side for the horses that "
        "pulled the boats. On the west bank the aqueduct runs into a lock, and at its east end the water flows through a "
        "trough of cast iron before it reaches the basin.[[cite:f10a-cadw-aberaqueduct]]",
        "The basin was the meeting place of the two canals, a stone-lined pool about a hundred metres long and twenty wide, "
        "joining the Neath Canal beneath Pont Gam. A dry dock was built on one side, where boats could be mended out of "
        "the water.[[cite:f10a-cadw-aberbasin]] Traffic fell away from the 1860s as the railways took the trade, but the "
        "Tennant Canal did not close to commercial boats until 1934. Today the aqueduct is listed at Grade II* as a fine "
        "piece of canal engineering, and it is a scheduled ancient monument.[[cite:f10a-cadw-aberaqueduct]]",
        "The lock at the west end of the aqueduct, built about 1823, is the only lock on the whole main line of the "
        "Tennant Canal. Its chamber has straight walls of coursed stone, and its wooden lower gates still survive intact, "
        "though the upper gates have been replaced by a wall.[[cite:f10a-cadw-aberlock]] "
        "It has had to be cared for. In February 2020 Storm Dennis did it serious damage, but when it was surveyed the harm "
        "proved less than had been feared.[[cite:f10a-ntct-aqueduct]]",
        "## Aberdulais in Lewis’s Day",
        "When Samuel Lewis wrote his account of Wales in 1849, Aberdulais lay in the busy parish of Cadoxton-juxta-Neath. "
        "Besides the Neath, he wrote, the parish was watered by the Dulais, and it was as famous for its mineral wealth, "
        "its works and its public works as for the beauty of its scenery. Stone was quarried, and most of the people "
        "worked in the collieries and in the iron, tin, copper and spelter works.[[cite:f10a-lewis-cadoxton]]",
        "He listed them with pride. In 1847 the parish held the Neath Abbey ironworks, the Crown and the Mines Royal "
        "copper and spelter works, Kirkhouse’s spelter works, the tinworks of Aberdulais, the ironworks of Abernant and "
        "Onllwyn, and many collieries. The two canals, joined by the handsome stone aqueduct at Aberdulais, carried all "
        "they made to the ships at Briton Ferry and Swansea, and Parliament had lately approved the Vale of Neath railway, "
        "which would soon run through the parish. The Vale of Neath Company had even built a splendid brewery there "
        "some years before, in that busy parish of works and pits.[[cite:f10a-lewis-cadoxton]]",
        "## Copper and the Pedigree of Iestyn",
        "Copper had a place even in the parish church. Lewis thought it was first built about 1300, and inside it he saw "
        "the pedigree of the Williams family of Dyffryn engraved on sheets of copper. It traced their line from Iestyn ap "
        "Gwrgant, the last native prince of Glamorgan, down to Philip Williams, who died in 1717.[[cite:f10a-lewis-cadoxton]]",
        "So the story of Aberdulais runs on from the falls to the canals and back again. Ulrich Frosse came here for its fast "
        "water and its quiet, and smelted copper that helped to pay for the fleet against the Armada.[[cite:t3e-nt-aberdulais-history]] "
        "Two and a half centuries later, the same valley was full of copper and tin works, and the stone arches of the "
        "aqueduct carried their goods to the sea.[[cite:f10a-lewis-cadoxton]]",
    ],
    cy=[
        "## Lle mae dwy gamlas yn cwrdd",
        "Mae bwa’r hen bont dramffordd yn dangos bod y gweithfeydd wrth y rhaeadr yn sefyll ger man cyfarfod dyfrffyrdd. "
        "Yn 1821 dechreuwyd ar Gamlas Tennant, a beiriannwyd gan William Kirkhouse, ac yn 1824 fe’i hagorwyd, yn rhedeg o "
        "Gamlas Nedd yn Aberdulais yr holl ffordd i Port Tennant yn Abertawe.[[cite:f10a-cadw-aberaqueduct]]",
        "I uno’r ddwy gamlas, roedd yn rhaid i’r ddyfrffordd newydd groesi afon Nedd, ac felly dechreuwyd y draphont ddŵr "
        "fawr yn Aberdulais yn 1823. Mae’n camu dros yr afon ar ddeg bwa o rwbel, a’r bwâu lletaf yn y canol, gyda "
        "dyfrdorwyr siâp V miniog yn wynebu i fyny’r afon i hollti’r llifogydd. Mae llwybr halio ar bob ochr i’r ceffylau a "
        "dynnai’r cychod. Ar y lan orllewinol mae’r draphont yn rhedeg i loc, ac yn ei phen dwyreiniol llifa’r dŵr drwy "
        "gafn o haearn bwrw cyn cyrraedd y basn.[[cite:f10a-cadw-aberaqueduct]]",
        "Y basn oedd man cyfarfod y ddwy gamlas, pwll wedi’i leinio â cherrig tua chan metr o hyd ac ugain o led, yn ymuno â "
        "Chamlas Nedd o dan Bont Gam. Codwyd doc sych ar un ochr, lle gellid trwsio cychod allan o’r dŵr.[[cite:f10a-cadw-aberbasin]] "
        "Lleihaodd y drafnidiaeth o’r 1860au wrth i’r rheilffyrdd gymryd y fasnach, ond ni chaeodd Camlas Tennant i gychod "
        "masnach hyd 1934. Heddiw mae’r draphont ddŵr wedi’i rhestru’n Radd II* fel darn cain o beirianneg camlesi, ac mae’n "
        "heneb gofrestredig.[[cite:f10a-cadw-aberaqueduct]]",
        "Y loc ym mhen gorllewinol y draphont ddŵr, a godwyd tua 1823, yw’r unig loc ar holl brif lwybr Camlas "
        "Tennant. Mae gan ei siambr furiau syth o gerrig cwrs, ac mae ei llifddorau isaf pren yn dal yn gyfan, er i fur "
        "gymryd lle’r llifddorau uchaf.[[cite:f10a-cadw-aberlock]] "
        "Bu’n rhaid gofalu amdani. Ym mis Chwefror 2020 gwnaeth Storm Dennis ddifrod difrifol iddi, ond pan arolygwyd hi "
        "profodd y niwed yn llai nag a ofnwyd.[[cite:f10a-ntct-aqueduct]]",
        "## Aberdulais yn nydd Lewis",
        "Pan ysgrifennodd Samuel Lewis ei hanes am Gymru yn 1849, roedd Aberdulais ym mhlwyf prysur Llangatwg Nedd. Heblaw "
        "Nedd, meddai, dyfrheid y plwyf gan Ddulais, ac roedd mor enwog am ei gyfoeth mwynol, ei weithfeydd a’i weithiau "
        "cyhoeddus ag am harddwch ei olygfeydd. Cloddid cerrig, a gweithiai’r rhan fwyaf o’r bobl yn y glofeydd ac yn y "
        "gweithfeydd haearn, alcam, copr a sbelter.[[cite:f10a-lewis-cadoxton]]",
        "Rhestrodd hwy gyda balchder. Yn 1847 roedd yn y plwyf waith haearn Abaty Nedd, gweithfeydd copr a sbelter y Crown "
        "a’r Mines Royal, gwaith sbelter Kirkhouse, gwaith alcam Aberdulais, gweithfeydd haearn Abernant ac Onllwyn, a "
        "llawer o lofeydd. Cludai’r ddwy gamlas, a unid gan y draphont ddŵr garreg hardd yn Aberdulais, bopeth a wnaent i’r "
        "llongau yn Llansawel ac Abertawe, ac roedd y Senedd newydd gymeradwyo rheilffordd Cwm Nedd, a fyddai’n rhedeg drwy’r "
        "plwyf cyn hir. Roedd Cwmni Cwm Nedd hyd yn oed wedi codi bragdy ysblennydd yno rai blynyddoedd ynghynt, yn y plwyf "
        "prysur hwnnw o weithfeydd a phyllau.[[cite:f10a-lewis-cadoxton]]",
        "## Copr ac ach Iestyn",
        "Roedd lle i gopr hyd yn oed yn eglwys y plwyf. Credai Lewis iddi gael ei chodi gyntaf tua 1300, a thu mewn iddi "
        "gwelodd ach teulu Williams o’r Dyffryn wedi’i hysgythru ar ddalennau copr. Olrheiniai eu llinach o Iestyn ap "
        "Gwrgant, tywysog brodorol olaf Morgannwg, hyd Philip Williams, a fu farw yn 1717.[[cite:f10a-lewis-cadoxton]]",
        "Felly mae stori Aberdulais yn rhedeg o’r rhaeadr i’r camlesi ac yn ôl eto. Daeth Ulrich Frosse yma am ei dŵr cyflym "
        "a’i dawelwch, a thoddi copr a helpodd i dalu am y llynges yn erbyn yr Armada.[[cite:t3e-nt-aberdulais-history]] Ddwy "
        "ganrif a hanner yn ddiweddarach, roedd yr un cwm yn llawn gweithfeydd copr ac alcam, a bwâu carreg y draphont ddŵr "
        "yn cludo’u nwyddau i’r môr.[[cite:f10a-lewis-cadoxton]]",
    ],
)


# ================================================================ towns/llantwit-major
_c("f10a-lewis-llantwit", ("Lewis 1849", "Lewis 1849"), "A Topographical Dictionary of Wales: Lantwit-Major, or Llanilltydvawr",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("1,027 people; originally called by the Welsh Caer-Wrgan, it takes its name Llan-Illtyd from its church of St "
    "Illtud, and Fawr, Major, from its pre-eminence; modern writers held Boverton in the parish to be the Roman station "
    "Bovium on the Julia Via Maritima between Isca Silurum (Caerleon) and Nidum (Neath), a Roman road having been traced "
    "there; the native kings lived at times at Boverton until Robert Fitzhamon; Illtud’s school was amply endowed by "
    "Meurig, Arthur and Morgan, successive kings of this part of Wales; scholars came from all over Christendom, at one "
    "time more than 2,000, with 400 lodgings and seven halls; he taught husbandry and other useful arts, and the common "
    "plough in parts of Wales is still called St Illtud’s plough; among his pupils were Gildas, David, Paulinus, Samson, "
    "Talhaearn and Taliesin; for many generations it was the university of Britain, until its revenue went to Tewkesbury "
    "after the Norman Conquest; the town hall has a bell said to have been given to Illtud, which when moved in 1815 was "
    "found inscribed ‘Ora pro nobis, Sancte Iltute’, though it was cast later; the place once traded with the coast of "
    "Somerset, whose dialect was spoken here within living memory; the soil, on blue limestone, is for richness and fertility almost unequalled in south Wales; a fair on 22 June; the old port of Colhow, near "
    "Colhugh, sheltered ships in Henry VIII’s reign, and the foundations of its pier and its wooden piles can still be "
    "seen at low water; the manor is styled in the court rolls the ‘Lordship of Boviarton and Lantwit’; the present church "
    "was built, an old manuscript says, by Richard Neville, Earl of Warwick and lord of Glamorgan, in the reign of Henry "
    "VI, with a more ancient church west of the tower, 64½ feet long, and beyond it the Lady Chapel.",
    "1,027 o bobl; gelwid y lle gan y Cymry’n wreiddiol yn Gaer-Wrgan, a daw’r enw Llanilltud o’i eglwys i Illtud Sant, a "
    "Fawr o’i blaenoriaeth; credai awduron diweddar mai Trebefered yn y plwyf oedd yr orsaf Rufeinig Bovium ar y Via Julia "
    "Maritima rhwng Isca Silurum (Caerllion) a Nidum (Castell-nedd), ac olrheiniwyd ffordd Rufeinig yno; bu’r brenhinoedd "
    "brodorol yn byw weithiau yn Nhrebefered hyd Robert Fitzhamon; gwaddolwyd ysgol Illtud yn hael gan Feurig, Arthur a "
    "Morgan, brenhinoedd olynol y rhan hon o Gymru; deuai ysgolheigion o bob rhan o Gristnogaeth, dros 2,000 ar un adeg, "
    "gyda 400 o letyau a saith neuadd; dysgai amaethyddiaeth a chrefftau buddiol eraill, a gelwir yr aradr gyffredin mewn "
    "rhannau o Gymru yn aradr Illtud o hyd; ymhlith ei ddisgyblion roedd Gildas, Dewi, Peulin, Samson, Talhaearn a Thaliesin; "
    "am genedlaethau lawer hi oedd prifysgol Prydain, nes i’w hincwm fynd i Tewkesbury wedi’r goncwest Normanaidd; mae "
    "gan neuadd y dref gloch y dywedir iddi gael ei rhoi i Illtud, ac wrth ei symud yn 1815 cafwyd arni’r geiriau ‘Ora pro "
    "nobis, Sancte Iltute’, er iddi gael ei bwrw’n ddiweddarach; masnachai’r lle gynt ag arfordir Gwlad yr Haf, a "
    "siaredid tafodiaith y sir honno yma o fewn cof; mae’r pridd, ar galchfaen glas, bron heb ei ail yn ne Cymru am ei gyfoeth a’i ffrwythlondeb; ffair ar 22 Mehefin; cysgodai llongau yn hen borthladd Colhuw yn oes "
    "Harri VIII, a gellir gweld sylfeini ei bier a’i bolion pren ar drai o hyd; gelwir y faenor yn rholiau’r llys yn "
    "‘Arglwyddiaeth Boviarton a Lantwit’; codwyd yr eglwys bresennol, medd hen lawysgrif, gan Richard Neville, Iarll "
    "Warwick ac arglwydd Morgannwg, yn nheyrnasiad Harri VI, gydag eglwys hŷn i’r gorllewin o’r tŵr, 64½ troedfedd o hyd, "
    "a thu hwnt iddi Gapel Mair."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp459-473")

ADD["town:town-llantwit-major"] = dict(
    en=[
        "## Caer-Wrgan and Boverton",
        "The Roman villa at Caermead is not the only sign that people were here long before Illtud. The Welsh, Samuel Lewis "
        "wrote in 1849, first called this place Caer-Wrgan, and it took its later name of Llanilltud from the church of Saint "
        "Illtud, with Fawr, ‘the great’, because it stood above all other places of the same name.[[cite:f10a-lewis-llantwit]]",
        "Close by is the village of Boverton. The writers of Lewis’s day believed that it was the Roman station of Bovium, "
        "on the coast road between Caerleon and Neath, for a Roman road had been traced there, leading to camps of Roman "
        "making. In later ages Boverton was a seat of the native kings of this part of Wales, who lived there at times "
        "until the coming of Robert Fitzhamon, and for that reason it was always named first in the old records. Even in "
        "Lewis’s time the manor was styled in its court rolls the Lordship of Boviarton and Lantwit.[[cite:f10a-lewis-llantwit]]",
        "## The University of Britain",
        "Lewis told the story of Illtud’s school as the tradition of Wales remembered it. The school was richly endowed, he "
        "wrote, by Meurig, Arthur and Morgan, kings of this part of Wales one after another, and scholars came to it from "
        "every part of Christendom, among them the sons of British nobles and of foreign princes. At one time there were "
        "more than two thousand pupils, with four hundred lodgings and seven halls to house them.[[cite:f10a-lewis-llantwit]]",
        "Illtud taught not only the learning that the clergy needed but also farming and other useful skills. The common "
        "plough in some parts of Wales was still called Saint Illtud’s plough, in honour of the saint who was said to have "
        "made it. Besides Gildas, David and Samson, Lewis named among his pupils Paulinus and two famous poets, Talhaearn "
        "and Taliesin. For many generations, he wrote, the school was the university of Britain, until after the Norman "
        "Conquest its income was given to the abbey of Tewkesbury.[[cite:f10a-lewis-llantwit]]",
        "## The Old Town and the Port",
        "The land around it was rich. The parish lay on the coast in the Vale of Glamorgan, and its soil, on a bed of blue "
        "limestone, was so fertile, Lewis wrote, that it was almost unequalled anywhere in south Wales.[[cite:f10a-lewis-llantwit]] "
        "The town itself, Lewis found, still had the look of a place of great importance, spread over a wide stretch of "
        "ground, with many roads meeting in it. The old town hall was in good repair, reached by a double flight of steps. "
        "Its bell was said to have been given to Illtud, and when it was taken down in 1815 it was found to bear the words "
        "‘Ora pro nobis, Sancte Iltute’, ‘Pray for us, Saint Illtud’, though it had been cast long after his time.[[cite:f10a-lewis-llantwit]]",
        "Llantwit had once traded across the water with Somerset, so closely that the speech of that county was heard here "
        "within living memory, and a fair was held every year on 22 June. Nearby was the old port of Colhuw, where ships "
        "often sheltered in the reign of Henry VIII. The sea had since changed the coast, but at low water the foundations "
        "of the pier and the wooden piles that guarded it could still be seen.[[cite:f10a-lewis-llantwit]]",
        "The church of Saint Illtud stood at the heart of it all. An old manuscript said that the main church was built by "
        "Richard Neville, Earl of Warwick and lord of Glamorgan, in the reign of Henry VI, but to the west of its tower stood "
        "a more ancient church, sixty-four and a half feet long, and beyond that the Lady Chapel.[[cite:f10a-lewis-llantwit]] "
        "Today the stones of Illtud’s monastery are kept in the Galilee Chapel at the west end of the church, among them the Houelt "
        "cross and the crosses of Samson, some of the finest in Wales.[[cite:s3-vale-illtud]]",
    ],
    cy=[
        "## Caer-Wrgan a Threbefered",
        "Nid y fila Rufeinig yng Nghaermead yw’r unig arwydd fod pobl yma ymhell cyn Illtud. Galwai’r Cymry’r lle hwn yn "
        "Gaer-Wrgan i ddechrau, ysgrifennodd Samuel Lewis yn 1849, a chymerodd ei enw diweddarach, Llanilltud, o eglwys Illtud "
        "Sant, gyda Fawr am ei fod yn uwch na phob lle arall o’r un enw.[[cite:f10a-lewis-llantwit]]",
        "Gerllaw mae pentref Trebefered. Credai awduron oes Lewis mai hwn oedd yr orsaf Rufeinig Bovium, ar ffordd yr arfordir "
        "rhwng Caerllion a Chastell-nedd, oherwydd olrheiniwyd ffordd Rufeinig yno, yn arwain at wersylloedd o waith y "
        "Rhufeiniaid. Mewn oesoedd diweddarach roedd Trebefered yn un o gartrefi brenhinoedd brodorol y rhan hon o Gymru, a "
        "fu’n byw yno weithiau hyd ddyfodiad Robert Fitzhamon, ac am hynny fe’i henwid yn gyntaf bob amser yn yr hen "
        "gofnodion. Hyd yn oed yn nydd Lewis gelwid y faenor yn rholiau ei llys yn Arglwyddiaeth Boviarton a Lantwit.[[cite:f10a-lewis-llantwit]]",
        "## Prifysgol Prydain",
        "Adroddodd Lewis hanes ysgol Illtud fel y cofiai traddodiad Cymru ef. Gwaddolwyd yr ysgol yn hael, meddai, gan Feurig, "
        "Arthur a Morgan, brenhinoedd y rhan hon o Gymru y naill ar ôl y llall, a deuai ysgolheigion iddi o bob rhan o "
        "Gristnogaeth, yn eu plith feibion uchelwyr Prydain a thywysogion tramor. Ar un adeg roedd dros ddwy fil o "
        "ddisgyblion, gyda phedwar cant o letyau a saith neuadd i’w cartrefu.[[cite:f10a-lewis-llantwit]]",
        "Dysgai Illtud nid yn unig y ddysg yr oedd ei hangen ar y clerigwyr ond hefyd ffermio a sgiliau buddiol eraill. "
        "Gelwid yr aradr gyffredin mewn rhai rhannau o Gymru yn aradr Illtud o hyd, er anrhydedd i’r sant y dywedid iddo ei "
        "dyfeisio. Heblaw Gildas, Dewi a Samson, enwodd Lewis ymhlith ei ddisgyblion Beulin a dau fardd enwog, Talhaearn a "
        "Thaliesin. Am genedlaethau lawer, meddai, yr ysgol oedd prifysgol Prydain, nes i’w hincwm gael ei roi i abaty "
        "Tewkesbury wedi’r goncwest Normanaidd.[[cite:f10a-lewis-llantwit]]",
        "## Yr hen dref a’r porthladd",
        "Roedd y tir o’i chwmpas yn fras. Gorweddai’r plwyf ar yr arfordir ym Mro Morgannwg, ac roedd ei bridd, ar wely o "
        "galchfaen glas, mor ffrwythlon, meddai Lewis, nes ei fod bron heb ei ail yn unman yn ne Cymru.[[cite:f10a-lewis-llantwit]] "
        "Roedd golwg lle o bwys mawr ar y dref ei hun o hyd, gwelodd Lewis, wedi’i thaenu dros dir eang, a llawer o ffyrdd "
        "yn cwrdd ynddi. Roedd hen neuadd y dref mewn cyflwr da, a grisiau dwbl yn arwain ati. Dywedid i’w chloch gael ei "
        "rhoi i Illtud, a phan dynnwyd hi i lawr yn 1815 cafwyd arni’r geiriau ‘Ora pro nobis, Sancte Iltute’, ‘Gweddïa "
        "drosom, Illtud Sant’, er iddi gael ei bwrw ymhell ar ôl ei amser ef.[[cite:f10a-lewis-llantwit]]",
        "Bu Llanilltud gynt yn masnachu dros y dŵr â Gwlad yr Haf, mor agos nes y clywid iaith y sir honno yma o fewn cof, a "
        "chynhelid ffair bob blwyddyn ar 22 Mehefin. Gerllaw roedd hen borthladd Colhuw, lle cysgodai llongau’n aml yn "
        "nheyrnasiad Harri VIII. Newidiodd y môr yr arfordir wedyn, ond ar drai gellid gweld sylfeini’r pier a’r polion pren "
        "a’i gwarchodai o hyd.[[cite:f10a-lewis-llantwit]]",
        "Safai eglwys Illtud wrth galon y cyfan. Dywedai hen lawysgrif mai Richard Neville, Iarll Warwick ac arglwydd "
        "Morgannwg, a gododd y brif eglwys yn nheyrnasiad Harri VI, ond i’r gorllewin o’i thŵr safai eglwys hŷn, "
        "chwe deg pedair troedfedd a hanner o hyd, a thu hwnt i honno Gapel Mair.[[cite:f10a-lewis-llantwit]] Heddiw "
        "cedwir meini mynachlog Illtud yng Nghapel Galilea ym mhen gorllewinol yr eglwys, yn eu plith croes Houelt a chroesau Samson, rhai o’r "
        "goreuon yng Nghymru.[[cite:s3-vale-illtud]]",
    ],
)


# ================================================================ people/henry-morgan
_c("f10a-dwb-hmorgan-exq", ("DWB", "Y Bywgraffiadur"), "Morgan, Henry (1635? – 1688), buccaneer",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Esquemelling, in his History of the Buccaneers, 1684, writes that Morgan served his time in Barbados and, obtaining "
    "his liberty, took himself to Jamaica to seek new fortunes; his greatest exploit was his march across the isthmus of "
    "Panama and capture of the town of that name in 1671.",
    "Ysgrifennodd Esquemelling, yn ei History of the Buccaneers, 1684, i Morgan wasanaethu ei amser yn Barbados ac, wedi "
    "cael ei ryddid, fynd i Jamaica i chwilio am ffortiwn newydd; ei gamp fwyaf oedd ei ymdaith ar draws culdir Panama a "
    "chipio’r dref o’r un enw yn 1671."),
   "https://biography.wales/article/s-MORG-HEN-1635")

_c("f10a-exq-panama", ("Exquemelin", "Exquemelin"), "The Buccaneers of America (part III, chapters on Chagre and Panama)",
   ("John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, English translation of 1684, edition of 1914",
    "John Esquemeling (Alexandre Exquemelin), The Buccaneers of America, cyfieithiad Saesneg 1684, argraffiad 1914"),
   ("Morgan sent four hundred men from St Catherine’s under Captain Brodely to take the castle of Chagre, which the "
    "Spaniards called St Lawrence; it stood on a high mountain at the river mouth, with strong palisades filled with "
    "earth, a ditch thirty feet deep crossed by a drawbridge, four bastions to the land and two to the sea, and a fort "
    "of eight great guns at its foot; Morgan set out from Chagre for Panama with twelve hundred men, five boats laden "
    "with artillery and thirty-two canoes; on the first day many had only a pipe of tobacco to eat; at Cruz de Juan "
    "Gallego they had to leave the boats, the river being very dry; on the ninth day, climbing a high mountain, they saw "
    "the South Sea, to their great joy, with a ship and six boats sailing from Panama; the guides led them by a way "
    "through the wood to avoid ambushes; the governor of Panama drew up two squadrons of horse, four regiments of foot "
    "and a great herd of wild bulls; from a little hill the buccaneers saw the Spanish army in battle array, so numerous that they doubted the fortune of the day, but they encouraged one another, resolving to conquer or spend the last drop of blood; a captured captain said the city’s strength was four hundred horse, twenty-four companies of foot of a hundred men each, and two thousand wild bulls; they formed three "
    "battalions with two hundred skilled marksmen in front, who knelt and fired a full volley; the Spanish horse could "
    "not wheel in the soft, marshy ground; the bulls, driven against them, ran away frightened by the noise of battle; "
    "after two hours the Spanish army gave way.",
    "Anfonodd Morgan bedwar cant o ddynion o St Catherine dan y Capten Brodely i gipio castell Chagre, a alwai’r Sbaenwyr "
    "yn St Lawrence; safai ar fynydd uchel wrth geg yr afon, gyda phalisadau cryfion wedi’u llenwi â phridd, ffos ddeg "
    "troedfedd ar hugain o ddyfnder a phont godi drosti, pedwar bastiwn tua’r tir a dau tua’r môr, a chaer o wyth gwn mawr "
    "wrth ei droed; cychwynnodd Morgan o Chagre am Panama gyda deuddeg cant o ddynion, pum cwch yn llawn magnelau a deuddeg "
    "canŵ ar hugain; ar y diwrnod cyntaf dim ond cetyn o dybaco oedd gan lawer i’w fwyta; yn Cruz de Juan Gallego bu’n rhaid "
    "gadael y cychod, gan fod yr afon yn sych iawn; ar y nawfed dydd, wrth ddringo mynydd uchel, gwelsant Fôr y De, er "
    "mawr lawenydd iddynt, gyda llong a chwe chwch yn hwylio o Panama; arweiniodd y tywyswyr hwy drwy’r coed i osgoi "
    "cynllwynion; trefnodd llywodraethwr Panama ddwy sgwadron o wŷr meirch, pedair catrawd o wŷr traed a gyr mawr o "
    "deirw gwyllt; o fryn bychan gwelodd byddin y môr-ladron y fyddin Sbaenaidd yn ei rhengoedd, cynifer nes iddynt amau tynged y dydd, ond calonogodd y naill y llall, gan benderfynu gorchfygu neu golli’r diferyn olaf o waed; dywedodd capten a ddaliwyd mai cryfder y ddinas oedd pedwar cant o wŷr meirch, pedwar cwmni ar hugain o wŷr traed o gant yr un, a dwy fil o deirw gwyllt; ffurfiasant dair bataliwn gyda "
    "dau gant o saethwyr gwn medrus ar y blaen, a benliniodd a thanio foli lawn; ni allai’r gwŷr meirch Sbaenaidd droi yn "
    "y tir meddal, corsiog; rhedodd y teirw, a yrrwyd yn eu herbyn, i ffwrdd wedi’u dychryn gan sŵn y frwydr; wedi dwy awr "
    "ildiodd y fyddin Sbaenaidd."),
   "https://archive.org/details/piratesofpanamao00exquuoft")

ADD["person:henry-morgan"] = dict(
    en=[
        "## The Castle at the River Mouth",
        "The fullest account of the march on Panama comes from Exquemelin, whose History of the Buccaneers was printed in "
        "English in 1684,[[cite:f10a-dwb-hmorgan-exq]] and he tells it as a story of daring from beginning to end. Before "
        "Morgan could cross the isthmus, he had to open the way by the river Chagres. He sent four hundred men ahead under "
        "Captain Brodely, a man who had long known those waters, to take the castle at its mouth, which the Spaniards called "
        "San Lorenzo.[[cite:f10a-exq-panama]]",
        "It was a formidable place. The castle stood on a high hill at the entry of the river, guarded by strong walls of "
        "timber filled with earth, which held as well as any wall of stone. A ditch thirty feet deep cut the hilltop in two, "
        "crossed only by a drawbridge, and there were four bastions towards the land and two towards the sea. At the foot "
        "of the hill a fort of eight great guns commanded the river.[[cite:f10a-exq-panama]] When it fell, the road to "
        "Panama lay open.",
        "## Across the Isthmus",
        "From the castle Morgan set out for Panama with twelve hundred men, five boats loaded with guns and thirty-two "
        "canoes. It was a hard road. The Spaniards had fled before them and taken all their food with them, and on the "
        "first day many of the men had nothing but a pipe of tobacco. On the second day, at Cruz de Juan Gallego, they had "
        "to leave the boats, for the river was almost dry and fallen trees blocked it, and they went on through the forest "
        "on foot.[[cite:f10a-exq-panama]]",
        "On the ninth morning they climbed a high mountain, and from its top they saw the South Sea, the Pacific, spread out "
        "before them. The sight filled them with joy, as if it were the end of all their labours, and below they could see a "
        "ship and six boats sailing out from Panama towards the islands. In the valley beyond they found cattle at last and "
        "ate their fill.[[cite:f10a-exq-panama]]",
        "## The Battle Before Panama",
        "The guides warned Morgan not to take the common highway, where ambushes waited, and he led his men by another way "
        "through the woods. The Spaniards had to leave their batteries and come out to meet him in the open. The governor "
        "of Panama drew up two squadrons of horse and four regiments of foot, and behind them a great herd of wild bulls, "
        "to be driven into the attackers’ ranks.[[cite:f10a-exq-panama]]",
        "From the top of a little hill Morgan’s men looked down on the city and the plain, and saw the army of Panama "
        "drawn up in battle array, so many that for a while they doubted the fortune of the day. Then they encouraged one "
        "another and resolved to win or to spend the last drop of their blood. A captured Spanish officer later told "
        "Morgan that the city had four hundred horse, twenty-four companies of foot and two thousand wild bulls ready "
        "against him.[[cite:f10a-exq-panama]]",
        "Morgan divided his men into three battalions and sent two hundred of his best marksmen in front. As the Spanish "
        "horse charged, the marksmen went down on one knee and opened the battle with a full volley. The fields were "
        "marshy and soft, and the horsemen could not wheel about as they wished. When the bulls were driven forward, the "
        "noise of the battle frightened them and most of them ran away. After two hours of fighting the Spanish army gave "
        "way.[[cite:f10a-exq-panama]]",
        "The city of Panama was his. It was the march across the isthmus and the taking of Panama that the Dictionary of "
        "Welsh Biography calls the greatest exploit of his life,[[cite:pt-hmorgan-dwb]] and it was this feat that carried "
        "the young man from Llanrhymni to London, to the favour of the king and to the knighthood that followed.",
    ],
    cy=[
        "## Y castell wrth geg yr afon",
        "Daw’r hanes llawnaf am yr ymdaith ar Panama gan Exquemelin, y cyhoeddwyd ei History of the Buccaneers yn Saesneg "
        "yn 1684,[[cite:f10a-dwb-hmorgan-exq]] ac mae’n ei adrodd fel stori o fentro o’r dechrau i’r diwedd. Cyn y gallai "
        "Morgan groesi’r culdir, roedd yn rhaid iddo agor y ffordd ar hyd afon Chagres. Anfonodd bedwar cant o ddynion o’i "
        "flaen dan y Capten Brodely, gŵr a adwaenai’r dyfroedd hynny ers tro, i gipio’r castell wrth ei cheg, a alwai’r "
        "Sbaenwyr yn San Lorenzo.[[cite:f10a-exq-panama]]",
        "Roedd yn lle aruthrol. Safai’r castell ar fryn uchel wrth fynedfa’r afon, wedi’i warchod gan furiau cryfion o goed "
        "wedi’u llenwi â phridd, a ddaliai cystal ag unrhyw fur o gerrig. Torrai ffos ddeg troedfedd ar hugain o ddyfnder "
        "ben y bryn yn ddau, gyda phont godi’n unig yn ei chroesi, ac roedd pedwar bastiwn tua’r tir a dau tua’r môr. Wrth "
        "droed y bryn rheolai caer o wyth gwn mawr yr afon.[[cite:f10a-exq-panama]] Pan syrthiodd, roedd y ffordd i Panama "
        "yn agored.",
        "## Ar draws y culdir",
        "O’r castell cychwynnodd Morgan am Panama gyda deuddeg cant o ddynion, pum cwch yn llawn gynnau a deuddeg canŵ ar "
        "hugain. Roedd yn ffordd galed. Roedd y Sbaenwyr wedi ffoi o’u blaen a mynd â’u holl fwyd gyda hwy, ac ar y diwrnod "
        "cyntaf nid oedd gan lawer o’r dynion ddim ond cetyn o dybaco. Ar yr ail ddiwrnod, yn Cruz de Juan Gallego, bu’n "
        "rhaid gadael y cychod, gan fod yr afon bron yn sych a choed wedi syrthio ar ei thraws, ac aethant ymlaen drwy’r "
        "goedwig ar droed.[[cite:f10a-exq-panama]]",
        "Ar y nawfed bore dringasant fynydd uchel, ac o’i gopa gwelsant Fôr y De, y Môr Tawel, wedi’i daenu o’u blaen. "
        "Llanwodd yr olygfa hwy â llawenydd, fel petai’n ddiwedd eu holl lafur, ac islaw gallent weld llong a chwe chwch yn "
        "hwylio allan o Panama tua’r ynysoedd. Yn y dyffryn y tu hwnt cawsant wartheg o’r diwedd a bwyta’u gwala.[[cite:f10a-exq-panama]]",
        "## Y frwydr o flaen Panama",
        "Rhybuddiodd y tywyswyr Morgan i beidio â chymryd y briffordd gyffredin, lle’r oedd cynllwynion yn aros, ac arweiniodd "
        "ei ddynion ar hyd ffordd arall drwy’r coed. Bu’n rhaid i’r Sbaenwyr adael eu magnelfeydd a dod allan i’w gyfarfod "
        "yn y maes agored. Trefnodd llywodraethwr Panama ddwy sgwadron o wŷr meirch a phedair catrawd o wŷr traed, a’r tu ôl "
        "iddynt gyr mawr o deirw gwyllt, i’w gyrru i rengoedd yr ymosodwyr.[[cite:f10a-exq-panama]]",
        "O ben bryn bychan edrychodd gwŷr Morgan i lawr ar y ddinas a’r gwastadedd, a gweld byddin Panama yn ei rhengoedd, "
        "cynifer nes iddynt am ennyd amau tynged y dydd. Yna calonogodd y naill y llall a phenderfynu ennill neu golli’r "
        "diferyn olaf o’u gwaed. Dywedodd swyddog o Sbaenwr a ddaliwyd wrth Morgan wedyn fod gan y ddinas bedwar cant o wŷr "
        "meirch, pedwar cwmni ar hugain o wŷr traed a dwy fil o deirw gwyllt yn barod yn ei erbyn.[[cite:f10a-exq-panama]]",
        "Rhannodd Morgan ei ddynion yn dair bataliwn ac anfon dau gant o’i saethwyr gwn gorau ar y blaen. Wrth i wŷr meirch "
        "Sbaen ruthro, aeth y saethwyr ar un pen-glin ac agor y frwydr â foli lawn. Roedd y caeau’n gorsiog ac yn feddal, ac "
        "ni allai’r marchogion droi fel y mynnent. Pan yrrwyd y teirw ymlaen, dychrynodd sŵn y frwydr hwy a rhedodd y rhan "
        "fwyaf ohonynt i ffwrdd. Wedi dwy awr o ymladd ildiodd y fyddin Sbaenaidd.[[cite:f10a-exq-panama]]",
        "Roedd dinas Panama yn eiddo iddo. Yr ymdaith ar draws y culdir a chipio Panama a eilw’r Bywgraffiadur Cymreig yn "
        "gamp fwyaf ei fywyd,[[cite:pt-hmorgan-dwb]] a’r gamp hon a ddug y gŵr ifanc o Lanrhymni i Lundain, at ffafr y "
        "brenin ac at yr urdd marchog a ddilynodd.",
    ],
)


# ================================================================ towns/abergele
_c("f10a-lewis-abergele", ("Lewis 1849", "Lewis 1849"), "A Topographical Dictionary of Wales: Abergele (Aber-Gelau)",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("2,661 people, 945 of them in the township; in the reign of William the Conqueror Hugh Lupus, marching to invade "
    "Anglesey through the defile of Cefn Ogo, the narrowest pass on this coast, was attacked by an armed band of Welshmen "
    "posted there, and after an obstinate battle 1,100 were left dead; in the reign of Henry II Owain Gwynedd, retreating "
    "from Flintshire, fortified himself in this pass and repulsed the king’s forces, then retreated to Pen-y-parc and "
    "effectually checked the invasion; near the same pass Richard II, brought from Conwy by Percy, Earl of Northumberland, "
    "was surrounded by a band under the Northumberland banner and taken to Flint; it has been said that on no spot in the "
    "principality has more blood been shed than in the defile of Cefn Ogo; at low water a tract of hard loam appears in "
    "which oak trees have been found almost whole, softened like wax; the air, the situation and the shore for sea-bathing "
    "had made it a fashionable watering-place; lead, copper, tin and manganese occur, lead only being worked; the "
    "limestone hills are quarried and the stone shipped weekly to Liverpool, employing 200 men and fifty horses; the "
    "Chester and Holyhead railway, opened in 1848, has a station half a mile away, served by an omnibus; a Saturday market "
    "well supplied with corn and seven fairs, once noted for cattle; Cefn Ogo, two miles west, holds one of the most spacious natural caverns in Europe, its arched "
    "entrance 48 feet high, a columnar rock dividing it in two, the right-hand chamber 30 feet high and of unexplored "
    "depth, with stalactites like organ pipes and floors of orange stalagmite; Brynffanigl in the parish was the home of "
    "Marchudd ap Cynan, head of one of the fifteen noble tribes of North Wales, a contemporary of Rhodri the Great, and "
    "later of his descendant, the brave Ednyfed Fychan.",
    "2,661 o bobl, 945 ohonynt yn y drefgordd; yn nheyrnasiad Gwilym Goncwerwr ymosodwyd ar Hugh Lupus, wrth iddo "
    "orymdeithio i oresgyn Môn drwy fwlch Cefn Ogo, y bwlch culaf ar yr arfordir hwn, gan fintai arfog o Gymry a osodwyd "
    "yno, ac wedi brwydr ystyfnig gadawyd 1,100 yn farw; yn nheyrnasiad Harri II ymgaerodd Owain Gwynedd, wrth gilio o sir "
    "y Fflint, yn y bwlch hwn a gyrru lluoedd y brenin yn ôl, yna cilio i Ben-y-parc a rhwystro’r goresgyniad yn llwyr; ger "
    "yr un bwlch amgylchynwyd Rhisiart II, a ddygwyd o Gonwy gan Percy, Iarll Northumberland, gan fintai dan faner "
    "Northumberland a’i gludo i’r Fflint; dywedwyd na thywalltwyd mwy o waed ar unrhyw fan yn y dywysogaeth nag ym mwlch "
    "Cefn Ogo; ar drai daw darn o glai caled i’r golwg lle cafwyd coed derw bron yn gyfan, wedi meddalu fel cwyr; gwnaeth "
    "yr awyr, y lleoliad a’r traeth i ymdrochi Abergele’n gyrchfan glan môr ffasiynol; ceir plwm, copr, tun a manganîs, "
    "ond plwm yn unig a weithir; cloddir y bryniau calchfaen ac anfonir y garreg bob wythnos i Lerpwl, gan gyflogi 200 o "
    "ddynion a hanner cant o geffylau; mae gan reilffordd Caer a Chaergybi, a agorwyd yn 1848, orsaf hanner milltir i "
    "ffwrdd, gydag omnibws; marchnad ar ddydd Sadwrn yn llawn ŷd a saith ffair, a fu’n enwog am wartheg; yng Nghefn Ogo, ddwy filltir i’r gorllewin, mae un o "
    "ogofâu naturiol eangaf Ewrop, a’i mynedfa fwaog 48 troedfedd o uchder, craig fel colofn yn ei rhannu’n ddwy, y siambr "
    "ar y dde 30 troedfedd o uchder ac o ddyfnder heb ei archwilio, gyda stalactidau fel pibau organ a lloriau o "
    "stalagmid oren; Brynffanugl yn y plwyf oedd cartref Marchudd ap Cynan, pennaeth un o bymtheg llwyth bonheddig Gwynedd, "
    "cyfoeswr Rhodri Mawr, ac yn ddiweddarach ei ddisgynnydd, y dewr Ednyfed Fychan."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp12-25")

ADD["town:town-abergele"] = dict(
    en=[
        "## The Pass of Cefn Ogo",
        "Gruffudd ap Llywelyn and Owain Gwynedd were not the only defenders of the narrow pass of Cefn Ogo. It is the "
        "narrowest pass on this part of the coast, where the road squeezes between the limestone and the sea, and Samuel "
        "Lewis told of three more great moments in its story.[[cite:f10a-lewis-abergele]]",
        "In the reign of William the Conqueror, Hugh Lupus marched this way to invade Môn. A band of "
        "armed men of Wales had been posted in the pass to stop him, and they fought an obstinate and long battle, in which "
        "1,100 were left dead on the spot. A century later Owain Gwynedd, falling back from Flintshire before Henry II, "
        "fortified himself in this same pass and drove the king’s army back with great loss. Then he took his stand at "
        "Pen-y-parc nearby and halted the invasion of his land.[[cite:f10a-lewis-abergele]]",
        "Near the pass, too, at the end of his reign, King Richard II was surrounded by men under the banner of the Earl of Northumberland, "
        "who had drawn him out of Conwy Castle, and was led away to Flint and into the power of Henry Bolingbroke. It was "
        "said, Lewis wrote, that on no spot in Wales had more blood been shed than in the pass of Cefn Ogo.[[cite:f10a-lewis-abergele]]",
        "## The Great Cave",
        "The rock that gives the pass its name holds a wonder of its own. About two miles west of the town, Cefn Ogo rises "
        "as a lofty cliff of limestone, and in it is one of the most spacious natural caverns in Europe. Its entrance, high "
        "above the road, is a fine arch forty-eight feet tall. A little way inside rises a tall pillar of rock, like a "
        "rough carved column, dividing the cave in two.[[cite:f10a-lewis-abergele]]",
        "The left-hand passage soon ends, but the right opens into a great chamber thirty feet high, running back into the "
        "mountain to a depth that no one had then explored. Its walls and roof are hung with long stalactites, set in such "
        "order that they look like the pipes of an organ and shine with bright colours, and the floor is strewn with huge "
        "masses of deep orange stalagmite.[[cite:f10a-lewis-abergele]]",
        "## A Resort and Its Quarries",
        "In Lewis’s day Abergele was a busy little town of some 2,600 people in the whole parish. Its clean air and fine "
        "beach had made it a fashionable place for sea-bathing, and every summer families came to stay. The great road and, "
        "from 1848, the Chester and Holyhead railway brought them, and an omnibus met every train at the station half a mile "
        "away. A market was held every Saturday, well supplied with corn, and there were seven fairs in the year, once "
        "famous for the sale of cattle.[[cite:f10a-lewis-abergele]]",
        "The hills to the south were full of limestone, and two hundred men worked in the quarries, with fifty horses to "
        "carry the stone down to the coast, where it was shipped every week to Liverpool. When the tide was low a stretch of "
        "hard clay appeared on the shore, in which oak trees had been found almost whole, but softened to the feel of wax, "
        "the remains of the lost land that the stone in the churchyard remembers.[[cite:f10a-lewis-abergele]]",
        "## Marchudd’s Hall",
        "The parish was also the home of one of the great families of Gwynedd. At Brynffanugl lived Marchudd ap Cynan, head "
        "of one of the fifteen noble tribes of North Wales, who was a man of the time of Rhodri the Great. Later it was the "
        "home of his descendant, the brave Ednyfed Fychan,[[cite:f10a-lewis-abergele]] who was seneschal of Gwynedd under "
        "Llywelyn the Great, and from whose son came the Tudors of Penmynydd.[[cite:g19-dwb-ednyfed]] So the valley of the Gele, guarded by its hillforts and its pass, sheltered the forebears of one of "
        "the proudest lines in Wales.",
    ],
    cy=[
        "## Bwlch Cefn Ogo",
        "Nid Gruffudd ap Llywelyn ac Owain Gwynedd oedd unig amddiffynwyr bwlch cul Cefn Ogo. Hwn yw’r bwlch culaf ar y "
        "rhan hon o’r arfordir, lle mae’r ffordd yn gwasgu rhwng y calchfaen a’r môr, ac adroddodd Samuel Lewis am dair "
        "awr fawr arall yn ei hanes.[[cite:f10a-lewis-abergele]]",
        "Yn nheyrnasiad Gwilym Goncwerwr, gorymdeithiodd Hugh Lupus y ffordd hon i oresgyn Môn. Roedd mintai o "
        "wŷr arfog Cymru wedi’u gosod yn y bwlch i’w rwystro, ac ymladdasant frwydr ystyfnig a hir, a gadawyd 1,100 yn farw "
        "yn y fan. Ganrif yn ddiweddarach ymgaerodd Owain Gwynedd, wrth gilio o sir y Fflint o flaen Harri II, yn yr un bwlch "
        "a gyrru byddin y brenin yn ôl gyda cholled fawr. Yna safodd ym Mhen-y-parc gerllaw ac atal goresgyniad ei wlad.[[cite:f10a-lewis-abergele]]",
        "Ger y bwlch hefyd, ar ddiwedd ei deyrnasiad, amgylchynwyd y Brenin Rhisiart II gan wŷr dan faner Iarll Northumberland, a’i denodd "
        "allan o Gastell Conwy, a’i arwain i’r Fflint ac i afael Harri Bolingbroke. Dywedid, ysgrifennodd Lewis, na "
        "thywalltwyd mwy o waed ar unrhyw fan yng Nghymru nag ym mwlch Cefn Ogo.[[cite:f10a-lewis-abergele]]",
        "## Yr ogof fawr",
        "Mae gan y graig sy’n rhoi ei henw i’r bwlch ryfeddod ei hun. Tua dwy filltir i’r gorllewin o’r dref, cyfyd Cefn Ogo "
        "yn glogwyn uchel o galchfaen, ac ynddo mae un o ogofâu naturiol eangaf Ewrop. Mae ei mynedfa, ymhell uwchben y "
        "ffordd, yn fwa hardd wyth troedfedd a deugain o uchder. Ychydig i mewn cyfyd piler tal o graig, fel colofn wedi’i "
        "naddu’n fras, yn rhannu’r ogof yn ddwy.[[cite:f10a-lewis-abergele]]",
        "Daw’r rhodfa ar y chwith i ben yn fuan, ond mae’r un ar y dde yn agor i siambr fawr ddeg troedfedd ar hugain o "
        "uchder, yn rhedeg yn ôl i’r mynydd i ddyfnder nad oedd neb wedi’i archwilio bryd hynny. Mae stalactidau hirion yn "
        "hongian o’i muriau a’i tho, wedi’u gosod mor drefnus nes eu bod yn edrych fel pibau organ ac yn disgleirio â lliwiau "
        "llachar, ac mae’r llawr wedi’i daenu â thalpiau anferth o stalagmid oren tywyll.[[cite:f10a-lewis-abergele]]",
        "## Cyrchfan a’i chwareli",
        "Yn nydd Lewis roedd Abergele’n dref fach brysur, a rhyw 2,600 o bobl yn y plwyf cyfan. Roedd ei hawyr lân a’i "
        "thraeth braf wedi’i gwneud yn lle ffasiynol i ymdrochi yn y môr, a phob haf deuai teuluoedd i aros. Daethai’r "
        "briffordd ac, o 1848, reilffordd Caer a Chaergybi â hwy, a chyfarfyddai omnibws â phob trên yn yr orsaf hanner "
        "milltir i ffwrdd. Cynhelid marchnad bob dydd Sadwrn, yn llawn ŷd, ac roedd saith ffair yn y flwyddyn, a fu "
        "gynt yn enwog am werthu gwartheg.[[cite:f10a-lewis-abergele]]",
        "Roedd y bryniau i’r de yn llawn calchfaen, a gweithiai dau gant o ddynion yn y chwareli, gyda hanner cant o geffylau "
        "i gludo’r garreg i lawr i’r arfordir, lle’i hanfonid bob wythnos i Lerpwl. Pan oedd y llanw ar drai deuai darn o "
        "glai caled i’r golwg ar y traeth, lle cafwyd coed derw bron yn gyfan, ond wedi meddalu fel cwyr, gweddillion y tir "
        "coll y mae’r garreg yn y fynwent yn ei gofio.[[cite:f10a-lewis-abergele]]",
        "## Neuadd Marchudd",
        "Roedd y plwyf hefyd yn gartref i un o deuluoedd mawr Gwynedd. Ym Mrynffanugl roedd Marchudd ap Cynan yn byw, pennaeth "
        "un o bymtheg llwyth bonheddig Gwynedd, gŵr o gyfnod Rhodri Mawr. Yn ddiweddarach bu’n gartref i’w ddisgynnydd, y "
        "dewr Ednyfed Fychan,[[cite:f10a-lewis-abergele]] a fu’n ddistain Gwynedd dan Lywelyn Fawr, ac o’i "
        "fab y daeth Tuduriaid Penmynydd.[[cite:g19-dwb-ednyfed]] Felly bu dyffryn Gele, dan warchodaeth "
        "ei fryngaerau a’i fwlch, yn gysgod i hynafiaid un o linachau balchaf Cymru.",
    ],
)


# ================================================================ towns/llanfairpwllgwyngyll
_c("f10a-pcw-wi", ("People’s Collection Wales", "Casgliad y Werin Cymru"), "Anglesey Panel (Women’s Institute centenary exhibition)",
   ("Ffederasiwn Sefydliad y Merched Sir Fôn, People’s Collection Wales, 2015", "Ffederasiwn Sefydliad y Merched Sir Fôn, Casgliad y Werin Cymru, 2015"),
   ("The WI was formed in Canada in 1897, at Stoney Creek, by Adelaide Hoodless; the first WI in the UK was at "
    "Llanfairpwll, meeting in the summerhouse at the Graig in September 1915, where it went on meeting for its first five "
    "years; in June 1915 Mrs Madge Watt gave an impressive speech in Bangor on the work of the WI movement in Canada, at "
    "the invitation of Colonel Stapleton Cotton, who then arranged the first meeting at Llanfairpwll; on 16 September 1915 "
    "the resolution ‘that we form a Women’s Institute (WI), affiliated to the Agricultural Organisation Society’ was "
    "taken; Colonel Stapleton Cotton was a descendant of the Marquess of Anglesey, and the land where the WI met belonged "
    "to the Marquess’s estate; the subscription was 2s; wounded soldiers were present at the first meeting and a harp was "
    "played; the first official meeting, on 25 September, discussed preserving fruit and vegetables, at a time when food "
    "had to be grown to feed the nation; the movement spread across the UK from Anglesey; Adelaide Hoodless, a teacher, had always championed technical training in schools and colleges, and saw in the WI the means of empowering women to improve the quality of life in their communities; the federation’s bilingual badge is an outline of Anglesey with a dragon at its centre, symbol of Wales.",
    "Ffurfiwyd Sefydliad y Merched yng Nghanada yn 1897, yn Stoney Creek, gan Adelaide Hoodless; roedd y gangen gyntaf yn y "
    "DU yn Llanfairpwll, yn cyfarfod yn y tŷ haf yn y Graig ym mis Medi 1915, lle bu’n cyfarfod am ei phum mlynedd cyntaf; "
    "ym mis Mehefin 1915 rhoddodd Mrs Madge Watt araith drawiadol ym Mangor am waith mudiad y Sefydliad yng Nghanada, ar "
    "wahoddiad y Cyrnol Stapleton Cotton, a drefnodd wedyn y cyfarfod cyntaf yn Llanfairpwll; ar 16 Medi 1915 pasiwyd y "
    "penderfyniad ‘ein bod yn ffurfio Sefydliad y Merched, yn gysylltiedig â’r Agricultural Organisation Society’; roedd y "
    "Cyrnol Stapleton Cotton yn un o ddisgynyddion Ardalydd Môn, a’r tir lle cyfarfu’r Sefydliad yn eiddo i ystad yr "
    "Ardalydd; 2s oedd y tâl aelodaeth; roedd milwyr clwyfedig yn y cyfarfod cyntaf a chwaraewyd telyn; trafododd y "
    "cyfarfod swyddogol cyntaf, ar 25 Medi, gadw ffrwythau a llysiau, pan oedd yn rhaid tyfu bwyd i fwydo’r genedl; "
    "ymledodd y mudiad ar draws y DU o Fôn; athrawes oedd Adelaide Hoodless a fu erioed yn hyrwyddo hyfforddiant technegol mewn ysgolion a cholegau, a gwelai yn y Sefydliad fodd i rymuso menywod i wella ansawdd bywyd yn eu cymunedau; mae bathodyn dwyieithog y ffederasiwn yn amlinell o Fôn gyda draig yn ei chanol, symbol Cymru."),
   "https://www.peoplescollection.wales/items/450069")

_c("f10a-cadw-anglesey-column", ("Cadw", "Cadw"), "Anglesey Column (listed building 5432)",
   ("Cadw, listed building full report", "Cadw, adroddiad llawn adeilad rhestredig"),
   ("On a hill called Cerrig y Borth overlooking the Menai Strait; built to honour Henry William Paget of Plas Newydd "
    "(1768–1854), leader of the British cavalry and second in command to Wellington at Waterloo on 18 June 1815, for "
    "which he was made the first Marquess of Anglesey; in September 1815 a meeting at Beaumaris decided to raise a tower "
    "or obelisk on Cerrig y Borth, an ancient common about to be enclosed, to be seen from Arfon as well as Anglesey; on "
    "the first anniversary of Waterloo, 18 June 1816, Paul Panton of Plas Gwyn laid the foundation stone; the work was "
    "finished on 8 September 1817; the bronze statue was placed on top in 1860, after the Marquess’s death; architect "
    "Thomas Harrison of Chester, sculptor Matthew Noble; a Greek Doric column of grey marble quarried at Moelfre, with a "
    "railed platform reached by a spiral stair; the foundation inscription, also in Welsh and Latin, says the people of "
    "Anglesey and Caernarfon raised it to their countryman; an impressive monument, notable for the quality and scale of the column and the fine figure on top, a well preserved and conspicuous landmark on the north-west shore of the Menai; listed Grade II*.",
    "Ar fryn o’r enw Cerrig y Borth uwchben y Fenai; codwyd i anrhydeddu Henry William Paget o Blas Newydd (1768–1854), "
    "arweinydd y marchoglu Prydeinig ac ail i Wellington yn Waterloo ar 18 Mehefin 1815, ac am hynny fe’i gwnaed yn "
    "Ardalydd Môn cyntaf; ym mis Medi 1815 penderfynodd cyfarfod ym Miwmares godi tŵr neu obelisg ar Gerrig y Borth, hen "
    "gomin ar fin cael ei gau, i’w weld o Arfon yn ogystal â Môn; ar ben-blwydd cyntaf Waterloo, 18 Mehefin 1816, gosododd "
    "Paul Panton o Blas Gwyn y garreg sylfaen; gorffennwyd y gwaith ar 8 Medi 1817; gosodwyd y cerflun efydd ar ei ben "
    "yn 1860, wedi marw’r Ardalydd; pensaer Thomas Harrison o Gaer, cerflunydd Matthew Noble; colofn Ddorig Roegaidd o "
    "farmor llwyd a gloddiwyd ym Moelfre, gyda llwyfan â rheiliau y cyrhaeddir ato ar risiau troellog; dywed arysgrif y "
    "sylfaen, sydd hefyd yn Gymraeg ac yn Lladin, i bobl Môn a Chaernarfon ei chodi i’w cydwladwr; cofeb drawiadol, nodedig am ansawdd a maint y golofn a’r ffigur cain ar ei phen, dirnod amlwg a gadwyd yn dda ar lan ogledd-orllewinol y Fenai; rhestredig Gradd II*."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=5432")

ADD["town:town-llanfairpwllgwyngyll"] = dict(
    en=[
        "## The Summerhouse at the Graig",
        "The long name brought visitors to Llanfairpwll, but the village gave something back to the whole of Britain. The "
        "Women’s Institute had begun in Canada, at Stoney Creek in 1897, through the work of Adelaide Hoodless, and in June "
        "1915 a member from Canada, Madge Watt, spoke in Bangor about what the institutes had done there. She came at the "
        "invitation of Colonel Stapleton Cotton, who then arranged a meeting at Llanfairpwll.[[cite:f10a-pcw-wi]] "
        "Adelaide Hoodless had been a teacher who always championed practical training in schools and colleges, and she "
        "saw in the institutes a way for women to improve the quality of life in their own communities.[[cite:f10a-pcw-wi]]",
        "On 16 September 1915 the women of the village resolved to form a Women’s Institute, joined to the "
        "Agricultural Organisation Society. They met in a summerhouse at the Graig, on land of the Marquess of Anglesey’s estate, and "
        "went on meeting there for the first five years. The subscription was two shillings. Wounded soldiers were present "
        "at that first meeting, and a harp was played.[[cite:f10a-pcw-wi]]",
        "It was wartime, and food had to be grown to feed the nation, so at the first full meeting, on 25 September, the "
        "members talked about how to preserve fruit and vegetables. From that small beginning on Anglesey the movement "
        "spread across the whole of Britain. The badge of the Anglesey federation still remembers it: bilingual, it shows "
        "the outline of the island with a dragon at its centre for Wales.[[cite:f10a-pcw-wi]]",
        "## The Column on Cerrig y Borth",
        "Colonel Stapleton Cotton was a descendant of the Marquess of Anglesey,[[cite:f10a-pcw-wi]] and the Marquess’s "
        "column stands high above the village on a hill called Cerrig y Borth. It honours Henry William Paget of Plas "
        "Newydd, who led the British cavalry and was second in command to Wellington at Waterloo on 18 June 1815, and was "
        "made the first Marquess of Anglesey for it.[[cite:f10a-cadw-anglesey-column]]",
        "In September 1815 a meeting at Beaumaris chose the site, an old common about to be enclosed, so that the monument "
        "could be seen from Arfon as well as from Môn. On the first anniversary of Waterloo, 18 June 1816, Paul Panton of "
        "Plas Gwyn laid the foundation stone, and the column was finished on 8 September 1817. It is a Greek Doric column of "
        "grey marble from Moelfre, designed by Thomas Harrison of Chester, and a spiral stair climbs inside it to a railed "
        "platform at the top.[[cite:f10a-cadw-anglesey-column]]",
        "The bronze statue of the Marquess by Matthew Noble was set on top only in 1860, after his death. The inscription on "
        "the foundation stone, in English, Cymraeg and Latin, says that the people of Anglesey and Caernarfonshire raised it "
        "in grateful memory of their countryman. Cadw calls it an impressive monument, notable for the scale of the "
        "column and the fine figure on its top, and a well-kept landmark on the shore of the Menai.[[cite:f10a-cadw-anglesey-column]]",
        "## The Railway Over the Strait",
        "From the top of the column the view runs down to the Menai and the bridge that brought the railway to the island. "
        "Robert Stephenson’s Britannia Bridge was begun in 1846 and opened in 1850, and four great lions in the Egyptian "
        "style guard its ends.[[cite:g23-coflein-britannia]] Stephenson designed it with the architect Francis Thompson and "
        "the engineer Sir William Fairbairn. The trains ran through twin iron tubes, 102 feet above high water at the centre, "
        "carried on piers of Penmon limestone, and the whole scheme cost £674,000.[[cite:g32-cadw-britannia]]",
        "After a serious fire on 23 May 1970 the bridge was rebuilt on steel arches, and on 11 June 1980 a road deck was "
        "opened above the railway.[[cite:g32-cadw-britannia]] So the village that once watched the coaches and the first "
        "trains pass on their way to Holyhead still stands at the gateway to Môn, as its name stands at the gateway of every "
        "visitor’s journey.",
    ],
    cy=[
        "## Y tŷ haf yn y Graig",
        "Daeth yr enw hir ag ymwelwyr i Lanfairpwll, ond rhoddodd y pentref rywbeth yn ôl i Brydain gyfan. Roedd Sefydliad "
        "y Merched wedi dechrau yng Nghanada, yn Stoney Creek yn 1897, drwy waith Adelaide Hoodless, ac ym mis Mehefin 1915 "
        "siaradodd aelod o Ganada, Madge Watt, ym Mangor am yr hyn a wnaeth y sefydliadau yno. Daeth ar wahoddiad y Cyrnol "
        "Stapleton Cotton, a drefnodd wedyn gyfarfod yn Llanfairpwll.[[cite:f10a-pcw-wi]] "
        "Athrawes oedd Adelaide Hoodless a fu erioed yn hyrwyddo hyfforddiant ymarferol mewn ysgolion a cholegau, a gwelai "
        "yn y sefydliadau ffordd i fenywod wella ansawdd bywyd yn eu cymunedau eu hunain.[[cite:f10a-pcw-wi]]",
        "Ar 16 Medi 1915 penderfynodd merched y pentref ffurfio Sefydliad y Merched, yn gysylltiedig â’r Agricultural "
        "Organisation Society. Cyfarfuant mewn tŷ haf yn y Graig, ar dir ystad Ardalydd Môn, a dal i gyfarfod yno am y pum "
        "mlynedd cyntaf. Dau swllt oedd y tâl aelodaeth. Roedd milwyr clwyfedig yn y cyfarfod cyntaf hwnnw, a chwaraewyd "
        "telyn.[[cite:f10a-pcw-wi]]",
        "Roedd yn adeg rhyfel, a rhaid oedd tyfu bwyd i fwydo’r genedl, felly yn y cyfarfod llawn cyntaf, ar 25 Medi, bu’r "
        "aelodau’n trafod sut i gadw ffrwythau a llysiau. O’r dechrau bach hwnnw ym Môn ymledodd y mudiad ar draws Prydain "
        "gyfan. Mae bathodyn ffederasiwn Môn yn dal i’w gofio: yn ddwyieithog, mae’n dangos amlinell yr ynys gyda draig yn "
        "ei chanol dros Gymru.[[cite:f10a-pcw-wi]]",
        "## Y golofn ar Gerrig y Borth",
        "Roedd y Cyrnol Stapleton Cotton yn un o ddisgynyddion Ardalydd Môn,[[cite:f10a-pcw-wi]] ac mae colofn yr Ardalydd "
        "yn sefyll yn uchel uwchben y pentref ar fryn o’r enw Cerrig y Borth. Mae’n anrhydeddu Henry William Paget o Blas "
        "Newydd, a arweiniodd y marchoglu Prydeinig ac a fu’n ail i Wellington yn Waterloo ar 18 Mehefin 1815, ac a wnaed "
        "yn Ardalydd Môn cyntaf am hynny.[[cite:f10a-cadw-anglesey-column]]",
        "Ym mis Medi 1815 dewisodd cyfarfod ym Miwmares y safle, hen gomin ar fin cael ei gau, fel y gellid gweld y gofeb o "
        "Arfon yn ogystal ag o Fôn. Ar ben-blwydd cyntaf Waterloo, 18 Mehefin 1816, gosododd Paul Panton o Blas Gwyn y garreg "
        "sylfaen, a gorffennwyd y golofn ar 8 Medi 1817. Colofn Ddorig Roegaidd o farmor llwyd o Moelfre ydyw, a gynlluniwyd "
        "gan Thomas Harrison o Gaer, ac mae grisiau troellog yn dringo y tu mewn iddi i lwyfan â rheiliau ar y brig.[[cite:f10a-cadw-anglesey-column]]",
        "Dim ond yn 1860, wedi ei farw, y gosodwyd cerflun efydd yr Ardalydd gan Matthew Noble ar y brig. Dywed yr arysgrif "
        "ar y garreg sylfaen, yn Saesneg, Cymraeg a Lladin, i bobl Môn a sir Gaernarfon ei chodi er cof diolchgar am eu "
        "cydwladwr. Mae Cadw’n ei galw’n gofeb drawiadol, nodedig am faint y golofn a’r ffigur cain ar ei phen, ac yn "
        "dirnod a gadwyd yn dda ar lan y Fenai.[[cite:f10a-cadw-anglesey-column]]",
        "## Y rheilffordd dros y Fenai",
        "O ben y golofn mae’r olygfa’n rhedeg i lawr at y Fenai a’r bont a ddaeth â’r rheilffordd i’r ynys. Dechreuwyd Pont "
        "Britannia Robert Stephenson yn 1846 a’i hagor yn 1850, ac mae pedwar llew mawr yn null yr Aifft yn gwarchod ei "
        "phennau.[[cite:g23-coflein-britannia]] Cynlluniodd Stephenson hi gyda’r pensaer Francis Thompson a’r peiriannydd "
        "Syr William Fairbairn. Rhedai’r trenau drwy ddau diwb haearn, 102 troedfedd uwchlaw’r penllanw yn y canol, ar "
        "bileri o galchfaen Penmon, a chostiodd y cynllun cyfan £674,000.[[cite:g32-cadw-britannia]]",
        "Wedi tân difrifol ar 23 Mai 1970 ailgodwyd y bont ar fwâu dur, ac ar 11 Mehefin 1980 agorwyd ffordd uwchben y "
        "rheilffordd.[[cite:g32-cadw-britannia]] Felly mae’r pentref a fu’n gwylio’r coetsys a’r trenau cyntaf yn mynd "
        "heibio ar eu ffordd i Gaergybi yn dal i sefyll wrth borth Môn, fel y saif ei enw wrth borth taith pob ymwelydd.",
    ],
)


# ================================================================ towns/llandysul
_c("f10a-dwb-dafis", ("DWB", "Y Bywgraffiadur"), "Davis, David (Dafis Castellhywel, 1745–1827), minister, schoolmaster and poet",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("Born at Goitre-isaf, Betws Bledrws, on 14 February 1745; educated at the Carmarthen Academy, where he was for a time "
    "an assistant master; from 1768 minister of Llwyn-rhyd-owen and its sister churches; about 1782 he moved to "
    "Castellhywel in the vale of Cletwr, and from then on was known as ‘Dafis Castellhywel’; there he kept a school for "
    "over thirty years, and his fame as a teacher spread throughout Wales, many candidates for Anglican orders being "
    "ordained direct from it; 111 of his former pupils are in the list of subscribers to Telyn Dewi; a friend of Richard "
    "Price and Iolo Morganwg; he translated Gray’s ‘Elegy’ (1789) and published his own verse, Telyn Dewi, in 1824; he "
    "retired on 16 January 1820 after fifty-two years as a minister, died on 3 July 1827 and was buried at Llanwenog.",
    "Ganed yng Ngoitre-isaf, Betws Bledrws, ar 14 Chwefror 1745; addysgwyd yn Academi Caerfyrddin, lle bu am gyfnod yn "
    "is-athro; o 1768 yn weinidog Llwyn-rhyd-owen a’i chwaer eglwysi; tua 1782 symudodd i Gastellhywel yn nyffryn Cletwr, "
    "ac o hynny ymlaen fe’i hadwaenid fel ‘Dafis Castellhywel’; yno cadwodd ysgol am dros ddeng mlynedd ar hugain, ac "
    "ymledodd ei enw fel athro drwy Gymru, gyda llawer o ymgeiswyr am urddau Anglicanaidd yn cael eu hordeinio’n syth o’r "
    "ysgol; mae 111 o’i gyn-ddisgyblion yn rhestr tanysgrifwyr Telyn Dewi; cyfaill i Richard Price ac Iolo Morganwg; "
    "cyfieithodd ‘Elegy’ Gray (1789) a chyhoeddi ei gerddi ei hun, Telyn Dewi, yn 1824; ymddeolodd ar 16 Ionawr 1820 wedi "
    "deuddeng mlynedd a deugain yn weinidog, bu farw 3 Gorffennaf 1827 a’i gladdu yn Llanwenog."),
   "https://biography.wales/article/s-DAVI-DAV-1745")

_c("f10a-dwb-christmas", ("DWB", "Y Bywgraffiadur"), "Evans, Christmas (1766–1838), Baptist minister",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("One of the most famous Welsh preachers; born at Esgair-waen, Llandysul, on Christmas Day 1766, son of Samuel Evans, "
    "boot-maker, and Joanna his wife; a farm labourer on local farms, among them the home of David Davis of Castellhywel; "
    "at about eighteen he joined one of Davis’s churches, learned to read Welsh and, at his master’s school for a short "
    "time, a little English and Latin; he joined the Baptists at Aberduar, went on a preaching tour of Llŷn, and on "
    "Christmas Day 1791 rode to Anglesey, his wife Catherine riding pillion, to lead the Baptists there from Cil-dwrn, Llangefni, liking to think of himself as "
    "‘bishop of Anglesey’; from 1794 possibly the most popular Baptist preacher of all; later ministries at Caerphilly, "
    "Cardiff and Caernarfon; he loved Welsh poetry and tried his hand at the englyn; one of the three giants of the Welsh "
    "pulpit in its golden age, the master allegorist of the pulpit in his day; he died at Swansea on 19 July 1838 and was "
    "buried beside Bethesda chapel there.",
    "Un o bregethwyr enwocaf Cymru; ganed yn Esgair-waen, Llandysul, ar ddydd Nadolig 1766, mab Samuel Evans, crydd, a "
    "Joanna ei wraig; gwas fferm ar ffermydd lleol, yn eu plith gartref David Davis o Gastellhywel; tua deunaw oed ymunodd "
    "ag un o eglwysi Davis, dysgu darllen Cymraeg ac, yn ysgol ei feistr am ychydig, ychydig o Saesneg a Lladin; ymunodd "
    "â’r Bedyddwyr yn Aberduar, aeth ar daith bregethu yn Llŷn, ac ar ddydd Nadolig 1791 marchogodd i Fôn, a’i wraig Catherine y tu ôl iddo, i arwain y "
    "Bedyddwyr yno o Gil-dwrn, Llangefni, gan hoffi meddwl amdano’i hun fel ‘esgob Môn’; o 1794 efallai’r pregethwr "
    "mwyaf poblogaidd o holl Fedyddwyr; gweinidogaethau wedyn yng Nghaerffili, Caerdydd a Chaernarfon; carai farddoniaeth "
    "Gymraeg a rhoi cynnig ar englyn; un o dri chawr pulpud Cymru yn ei oes aur, prif alegorïwr y pulpud yn ei ddydd; bu "
    "farw yn Abertawe ar 19 Gorffennaf 1838 a’i gladdu wrth gapel Bethesda yno."),
   "https://biography.wales/article/s-EVAN-CHR-1766")

_c("f10a-dwb-tllew", ("DWB", "Y Bywgraffiadur"), "Jones, Thomas Llewelyn (T. Llew Jones, 1915–2009), author and poet",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("He published about 100 books for children and adults; born at 1 Bwlch Melyn, Pentre-cwrt, on 11 October 1915, the "
    "eldest son of James and Hannah Mary Jones; his father was a weaver at the Derw Mill in Pentre-cwrt; educated at Capel "
    "Mair and Saron primary schools and Llandysul secondary school; after the war he trained as a teacher and was "
    "headmaster of Tre-groes school from 1950 and of Coed-y-bryn until he retired in 1975; he won the englyn prize at the "
    "1950 National Eisteddfod with ‘Ceiliog y Gwynt’ and the chair at Ebbw Vale in 1958 for ‘Caerllion-ar-Wysg’ and again "
    "at Caernarfon in 1959 for ‘Y Dringwr’; in the years after the war there was a grave shortage of Welsh books for schoolchildren; encouraged by Alun R. Edwards, Cardiganshire county librarian, he became the "
    "foremost children’s author in Welsh, winning the Tir na n-Og prize in 1976 for Tân ar y Comin and in 1990 for Lleuad "
    "yn Olau, and the Mary Vaughan Jones medal in 1991; Tân ar y Comin was translated into a number of languages; his "
    "children’s verse, Penillion y Plant, became classics, among them ‘Cwm Alltcafan’; T. Llew Jones Day has been "
    "celebrated by Welsh schoolchildren around his birthday, 11 October, since 2009, organised by the Welsh Books Council.",
    "Cyhoeddodd tua 100 o lyfrau i blant ac oedolion; ganed yn 1 Bwlch Melyn, Pentre-cwrt, ar 11 Hydref 1915, mab hynaf "
    "James a Hannah Mary Jones; roedd ei dad yn wehydd yn Ffatri’r Derw ym Mhentre-cwrt; addysgwyd yn ysgolion cynradd Capel "
    "Mair a Saron ac ysgol uwchradd Llandysul; wedi’r rhyfel hyfforddodd yn athro a bu’n brifathro ysgol Tre-groes o 1950 "
    "ac ysgol Coed-y-bryn hyd ei ymddeol yn 1975; enillodd wobr yr englyn yn Eisteddfod Genedlaethol 1950 gyda ‘Ceiliog y "
    "Gwynt’ a’r gadair yng Nglynebwy yn 1958 am ‘Caerllion-ar-Wysg’ ac eto yng Nghaernarfon yn 1959 am ‘Y Dringwr’; wedi’r rhyfel roedd prinder mawr o lyfrau Cymraeg i blant ysgol; gydag "
    "anogaeth Alun R. Edwards, llyfrgellydd sir Aberteifi, daeth yn brif awdur plant Cymraeg, gan ennill gwobr Tir na n-Og "
    "yn 1976 am Tân ar y Comin ac yn 1990 am Lleuad yn Olau, a medal Mary Vaughan Jones yn 1991; cyfieithwyd Tân ar y Comin "
    "i nifer o ieithoedd; daeth ei gerddi i blant, Penillion y Plant, yn glasuron, yn eu plith ‘Cwm Alltcafan’; dethlir "
    "Diwrnod T. Llew Jones gan blant ysgol Cymru o gwmpas ei ben-blwydd, 11 Hydref, ers 2009, wedi’i drefnu gan Gyngor "
    "Llyfrau Cymru."),
   "https://biography.wales/article/s8-JONE-LLE-1915")

ADD["town:town-llandysul"] = dict(
    en=[
        "## The School at Castell Hywel",
        "Centuries after Hywel ab Owain Gwynedd strengthened his fort, a house in the vale of the Cletwr bearing the same "
        "name, Castellhywel, became the home of one of the most famous schools in Wales. Its master had been trained at the "
        "Carmarthen Academy, where he taught for a time as an assistant master.[[cite:f10a-dwb-dafis]] About 1782 the minister David Davis "
        "moved there, and from then on all Wales knew him as Dafis Castellhywel.[[cite:f10a-dwb-dafis]]",
        "He kept his school at Castellhywel for more than thirty years, and his name as a teacher spread throughout the "
        "country. For many years young men who wished to become clergymen of the Church were ordained straight from his "
        "school, and when his poems were printed, 111 of his old pupils were among those who paid for the book.[[cite:f10a-dwb-dafis]]",
        "He was a poet and a friend of poets and thinkers, among them Richard Price and Iolo Morganwg. He put Gray’s "
        "famous ‘Elegy’ into Cymraeg in 1789, and in 1824 his own poems were published as Telyn Dewi. He served as a "
        "minister for fifty-two years before he retired in 1820, and he was buried at Llanwenog in 1827.[[cite:f10a-dwb-dafis]]",
        "## Christmas Evans of Esgair-waen",
        "One of the boys who worked on the farm at Castellhywel became the most famous of them all. Christmas Evans was born "
        "at Esgair-waen, Llandysul, on Christmas Day 1766, the son of Samuel Evans, a boot-maker, and his wife Joanna. As a "
        "youth he worked as a labourer on the farms around, among them the home of David Davis. At about eighteen he joined "
        "one of Davis’s churches, learned to read Cymraeg and, at his master’s school for a short time, a little English "
        "and Latin.[[cite:f10a-dwb-christmas]]",
        "He joined the Baptists at Aberduar, and was soon preaching in Llŷn. On Christmas Day 1791 he rode to Anglesey, with "
        "his wife Catherine riding pillion behind him, to lead the Baptists of the island, and he liked to call himself the "
        "‘bishop of Anglesey’. From 1794 he was perhaps the most popular Baptist preacher of all.[[cite:f10a-dwb-christmas]]",
        "He was one of the three giants of the Welsh pulpit in its golden age, a master of the living picture who could make "
        "a sermon into a drama. He loved Welsh poetry and tried his own hand at the englyn. He died at Swansea on 19 July "
        "1838, on a preaching journey, and was buried beside Bethesda chapel there.[[cite:f10a-dwb-christmas]]",
        "## T. Llew of Pentre-cwrt",
        "In the twentieth century the Teifi valley gave Wales another great teller of stories. T. Llew Jones was born at Bwlch "
        "Melyn, Pentre-cwrt, on 11 October 1915, the son of a weaver at the Derw Mill, and he went to school at Capel Mair, "
        "at Saron and at Llandysul secondary school.[[cite:f10a-dwb-tllew]]",
        "He won the englyn prize at the National Eisteddfod of 1950 with ‘Ceiliog y Gwynt’, the weathercock. He became a headmaster, at Tre-groes from 1950 and then at Coed-y-bryn until 1975, and he won the chair of the "
        "National Eisteddfod two years running, at Ebbw Vale in 1958 and at Caernarfon in 1959. With the encouragement of Alun R. Edwards, the "
        "county librarian of Cardiganshire, who wanted more books in Cymraeg for the children of Wales, he wrote about a hundred "
        "books and became the foremost children’s author in Cymraeg. Tân ar y Comin won the Tir na n-Og prize in 1976 and "
        "was translated into a number of languages, and his children’s poems, such as ‘Cwm Alltcafan’, became classics.[[cite:f10a-dwb-tllew]]",
        "Every year since 2009, around his birthday on 11 October, the schoolchildren of Wales keep T. Llew Jones Day.[[cite:f10a-dwb-tllew]] "
        "From Dafis Castellhywel to Christmas Evans and T. Llew, this reach of the Teifi has given Wales teachers, preachers "
        "and writers whose words are still heard and loved across the whole of the land.",
    ],
    cy=[
        "## Yr ysgol yng Nghastellhywel",
        "Ganrifoedd wedi i Hywel ab Owain Gwynedd gryfhau ei gaer, daeth tŷ yn nyffryn Cletwr a ddygai’r un enw, "
        "Castellhywel, yn gartref i un o ysgolion enwocaf Cymru. Cafodd ei feistr ei hyfforddi yn Academi Caerfyrddin, lle "
        "bu’n dysgu am gyfnod yn is-athro.[[cite:f10a-dwb-dafis]] Tua 1782 symudodd y gweinidog David Davis yno, ac o hynny ymlaen "
        "adwaenai Cymru gyfan ef fel Dafis Castellhywel.[[cite:f10a-dwb-dafis]]",
        "Cadwodd ei ysgol yng Nghastellhywel am fwy na deng mlynedd ar hugain, ac ymledodd ei enw fel athro drwy’r wlad. Am "
        "flynyddoedd lawer ordeiniwyd dynion ifanc a fynnai fod yn glerigwyr yr Eglwys yn syth o’i ysgol, a phan argraffwyd "
        "ei gerddi, roedd 111 o’i hen ddisgyblion ymhlith y rhai a dalodd am y llyfr.[[cite:f10a-dwb-dafis]]",
        "Roedd yn fardd ac yn gyfaill i feirdd a meddylwyr, yn eu plith Richard Price ac Iolo Morganwg. Trodd ‘Elegy’ enwog "
        "Gray i’r Gymraeg yn 1789, ac yn 1824 cyhoeddwyd ei gerddi ei hun dan y teitl Telyn Dewi. Bu’n weinidog am "
        "ddeuddeng mlynedd a deugain cyn ymddeol yn 1820, a’i gladdu yn Llanwenog yn 1827.[[cite:f10a-dwb-dafis]]",
        "## Christmas Evans o Esgair-waen",
        "Daeth un o’r bechgyn a weithiai ar fferm Castellhywel yn enwocaf ohonynt i gyd. Ganed Christmas Evans yn Esgair-waen, "
        "Llandysul, ar ddydd Nadolig 1766, mab Samuel Evans, crydd, a’i wraig Joanna. Yn llanc bu’n was ar y ffermydd o "
        "gwmpas, yn eu plith gartref David Davis. Tua deunaw oed ymunodd ag un o eglwysi Davis, dysgodd ddarllen Cymraeg ac, "
        "yn ysgol ei feistr am ychydig, ychydig o Saesneg a Lladin.[[cite:f10a-dwb-christmas]]",
        "Ymunodd â’r Bedyddwyr yn Aberduar, ac yn fuan roedd yn pregethu yn Llŷn. Ar ddydd Nadolig 1791 marchogodd i Fôn, "
        "gyda’i wraig Catherine yn marchogaeth y tu ôl iddo, i arwain Bedyddwyr yr ynys, a hoffai alw’i hun yn ‘esgob Môn’. "
        "O 1794 ef efallai oedd y pregethwr mwyaf poblogaidd o holl Fedyddwyr.[[cite:f10a-dwb-christmas]]",
        "Roedd yn un o dri chawr pulpud Cymru yn ei oes aur, meistr y darlun byw a allai droi pregeth yn ddrama. Carai "
        "farddoniaeth Gymraeg a rhoi cynnig ar englyn ei hun. Bu farw yn Abertawe ar 19 Gorffennaf 1838, ar daith bregethu, "
        "a’i gladdu wrth gapel Bethesda yno.[[cite:f10a-dwb-christmas]]",
        "## T. Llew o Bentre-cwrt",
        "Yn yr ugeinfed ganrif rhoddodd dyffryn Teifi storïwr mawr arall i Gymru. Ganed T. Llew Jones ym Mwlch Melyn, "
        "Pentre-cwrt, ar 11 Hydref 1915, mab i wehydd yn Ffatri’r Derw, ac aeth i’r ysgol yng Nghapel Mair, yn Saron ac yn "
        "ysgol uwchradd Llandysul.[[cite:f10a-dwb-tllew]]",
        "Enillodd wobr yr englyn yn Eisteddfod Genedlaethol 1950 gyda ‘Ceiliog y Gwynt’. Daeth yn brifathro, yn Nhre-groes o 1950 ac yna yng Nghoed-y-bryn hyd 1975, ac enillodd gadair yr Eisteddfod "
        "Genedlaethol ddwy flynedd yn olynol, yng Nglynebwy yn 1958 ac yng Nghaernarfon yn 1959. Gydag anogaeth Alun R. Edwards, "
        "llyfrgellydd sir Aberteifi, a fynnai fwy o lyfrau Cymraeg i blant Cymru, ysgrifennodd tua chant o "
        "lyfrau a dod yn brif awdur plant y Gymraeg. Enillodd Tân ar y Comin wobr Tir na n-Og yn 1976 a’i chyfieithu i nifer "
        "o ieithoedd, a daeth ei gerddi i blant, fel ‘Cwm Alltcafan’, yn glasuron.[[cite:f10a-dwb-tllew]]",
        "Bob blwyddyn ers 2009, o gwmpas ei ben-blwydd ar 11 Hydref, mae plant ysgol Cymru’n cadw Diwrnod T. Llew Jones.[[cite:f10a-dwb-tllew]] "
        "O Ddafis Castellhywel i Christmas Evans a T. Llew, mae’r rhan hon o ddyffryn Teifi wedi rhoi i Gymru athrawon, "
        "pregethwyr ac awduron y clywir ac y cerir eu geiriau o hyd drwy’r wlad i gyd.",
    ],
)


# ================================================================ towns/llanarthne
_c("f10a-lewis-llanarthney", ("Lewis 1849", "Lewis 1849"), "A Topographical Dictionary of Wales: Llanarthney (Llan-Arthneu)",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("2,171 people; on the south bank of the Tywi; about 11,000 acres, with much of Mynydd Mawr, arable and pasture in "
    "about equal parts, and 2,000 to 3,000 acres of wood, oak the chief timber; the soil as good as any in the "
    "principality; the village, on the road from Carmarthen to Llandeilo, seems enclosed by lofty hills; the shattered "
    "walls of Dryslwyn crown an isolated rock, and further west is Grongar Hill, the subject of one of Dyer’s most popular "
    "poems, while above all rise the ancient towers of Dinefwr above a forest of aged oaks; Myddelton Hall, first the "
    "property of David, brother of Sir Hugh Myddelton, and lately of Sir William Paxton, who built the present Grecian "
    "mansion with its noble portico; Paxton’s tower to Nelson stands on the highest summit of the ridge, triangular in "
    "plan, with three round towers joined by embattled walls and a hexagonal turret rising from the centre as an "
    "observatory with an almost boundless view; on the second floor a sumptuous banqueting room, and over the arched "
    "entrances tablets in English, Welsh and Latin in praise of the hero; in the park are chalybeate springs, analysed at "
    "Paxton’s direction by Drs Saunders and Babington, who found in each gallon carbonic acid gas, carbonate of iron and of lime and other salts, by which hot and cold baths were built; fairs on 5 and 6 June and after 12 July, and at Voel Gastell on the north slope of Mynydd Mawr on 24 June; the church of St "
    "David has a low square tower, and in the churchyard part of an ancient cross forms a stile; the first church is said "
    "to have stood 400 yards north, by the Tywi, destroyed by a great flood, the site still called Hen-llan; a gold ring "
    "with a medallion of the Virgin was found in a field in the parish.",
    "2,171 o bobl; ar lan ddeheuol Tywi; tua 11,000 erw, gyda llawer o Fynydd Mawr, tir âr a phorfa yn gyfartal fwy neu "
    "lai, a 2,000 i 3,000 erw o goed, derw yn bennaf; y pridd cystal ag unrhyw un yn y dywysogaeth; ymddengys y pentref, "
    "ar y ffordd o Gaerfyrddin i Landeilo, wedi’i amgáu gan fryniau uchel; coronir craig unig gan furiau drylliedig "
    "Dryslwyn, ac ymhellach i’r gorllewin mae Bryn Grongar, testun un o gerddi mwyaf poblogaidd Dyer, tra cyfyd hen "
    "dyrau Dinefwr uwchlaw coedwig o hen dderw; Plas Myddelton, eiddo David, brawd Syr Hugh Myddelton, i ddechrau, ac yn "
    "ddiweddar Syr William Paxton, a gododd y plasty Groegaidd presennol a’i bortico urddasol; saif tŵr Paxton i Nelson ar "
    "gopa uchaf y grib, yn drionglog ei gynllun, gyda thri thŵr crwn wedi’u cysylltu gan furiau castellog a thyred "
    "chweochrog yn codi o’r canol yn arsyllfa ag iddi olygfa bron yn ddiderfyn; ar yr ail lawr ystafell wledda foethus, a "
    "thros y mynedfeydd bwaog lechi yn Saesneg, Cymraeg a Lladin yn moli’r arwr; yn y parc mae ffynhonnau haearnaidd, a "
    "ddadansoddwyd ar gais Paxton gan y Drs Saunders a Babington, a gafodd ym mhob galwyn nwy asid carbonig, carbonad haearn a chalch a halwynau eraill, a chodwyd baddonau poeth ac oer wrthynt; ffeiriau ar 5 a 6 Mehefin ac ar ôl 12 "
    "Gorffennaf, ac yn y Foel Gastell ar lethr ogleddol Mynydd Mawr ar 24 Mehefin; mae gan eglwys Dewi Sant dŵr sgwâr isel, ac yn y fynwent mae rhan o hen groes yn gamfa; dywedir i’r "
    "eglwys gyntaf sefyll 400 llath i’r gogledd, ger Tywi, a’i dinistrio gan lifogydd mawr, a gelwir y safle’n Hen-llan o "
    "hyd; cafwyd modrwy aur gyda medaliwn o’r Forwyn mewn cae yn y plwyf."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp478-493")

_c("f10a-nbgw-glasshouse", ("National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"), "The Great Glasshouse",
   ("National Botanic Garden of Wales", "Gardd Fotaneg Genedlaethol Cymru"),
   ("Designed by Foster and Partners, the Great Glasshouse is poised on the landscape like a giant raindrop, the largest "
    "single-span glasshouse in the world; it houses some of the most endangered plants on the planet from six areas with a "
    "Mediterranean climate: California, Australia, the Canary Islands, Chile, South Africa and the Mediterranean Basin; "
    "these regions cover less than 2% of the Earth’s surface but hold more than 20% of all known flowering plants; Kathryn "
    "Gustafson designed the flowing landscape inside, 3,500 square metres of rocky terraces, sandstone cliffs and gravel "
    "scree slopes, contoured to make many habitats.",
    "Wedi’i chynllunio gan Foster and Partners, mae’r Tŷ Gwydr Mawr yn eistedd ar y tirlun fel diferyn glaw anferth, y tŷ "
    "gwydr un rhychwant mwyaf yn y byd; ynddo mae rhai o blanhigion mwyaf dan fygythiad y blaned o chwe ardal â hinsawdd "
    "Fôr y Canoldir: Califfornia, Awstralia, yr Ynysoedd Dedwydd, Chile, De Affrica a Basn Môr y Canoldir; mae’r "
    "ardaloedd hyn yn llai na 2% o arwyneb y Ddaear ond yn dal dros 20% o’r holl blanhigion blodeuol hysbys; cynlluniodd "
    "Kathryn Gustafson y tirlun llifeiriol y tu mewn, 3,500 metr sgwâr o derasau creigiog, clogwyni tywodfaen a llethrau "
    "sgri graean, wedi’u siapio i greu llawer o gynefinoedd."),
   "https://botanicgarden.wales/post/garden-areas/the-great-glasshouse/")

ADD["town:town-llanarthne"] = dict(
    en=[
        "## The Vale From Llanarthne",
        "Before there was a garden, there was the view. When Samuel Lewis wrote in 1849, Llanarthne was a parish of 2,171 "
        "people (from the census of 1841) on the south bank of the Tywi, some 11,000 acres reaching up onto Mynydd Mawr, with between two and three "
        "thousand acres of woodland, most of it oak. Its soil, he wrote, was as good as any in Wales.[[cite:f10a-lewis-llanarthney]]",
        "The village, on the road from Carmarthen to Llandeilo, seemed to him to be closed in on every side by lofty hills, "
        "in one of the finest reaches of that beautiful river. From it the eye ran to the shattered walls of Dryslwyn on "
        "their lonely rock, to Grongar Hill, the hill of one of John Dyer’s best-loved poems, and above all to the ancient "
        "towers of Dinefwr rising above a forest of old oaks.[[cite:f10a-lewis-llanarthney]]",
        "Lewis had a story about the church as well. The first church, people said, had stood four hundred yards to the "
        "north, beside the Tywi, until a great flood swept it away, and its site was still called Hen-llan, the old church. "
        "Part of an ancient cross stood in the churchyard of St David, and a ring of pure gold with a medallion of the Virgin "
        "had once been found in a field of the parish. Fairs were held on 5 and 6 June and after 12 July, and "
        "another at Foel Gastell on the slopes of Mynydd Mawr on 24 June.[[cite:f10a-lewis-llanarthney]]",
        "## Paxton’s House and Tower",
        "Middleton Hall, whose land is now the Botanic Garden, had first belonged, Lewis wrote, to David, the brother of "
        "Sir Hugh Myddelton. Sir William Paxton built the new mansion there, an elegant house in the Grecian "
        "style with a noble portico, looking out over the vale.[[cite:f10a-lewis-llanarthney]]",
        "His tower to Nelson, which Samuel Pepys Cockerell designed for him,[[cite:g06-cadw-lb-paxton]] stands on the highest "
        "summit of the long ridge to the south. Lewis described it with delight: triangular in plan, with three round towers "
        "joined by battlemented walls, and a six-sided turret rising from the centre as an observatory, with a view that "
        "seemed to have no end. On its second floor was a splendid banqueting room, and over the arched entrances were "
        "tablets in English, Cymraeg and Latin in praise of the hero.[[cite:f10a-lewis-llanarthney]]",
        "In the park were springs rich in iron. Paxton had their waters tested by Dr Saunders and Dr Babington, who found carbonic "
        "acid gas, iron and lime in every gallon, and hot and cold baths were built beside them,[[cite:f10a-lewis-llanarthney]] so that even then this estate was a place where people came for "
        "the good of their health.",
        "## The Great Glasshouse",
        "Two centuries later, Paxton’s old estate opened again to the world, as the National Botanic Garden of Wales, in May "
        "2000.[[cite:g06-bbc-botanic20]] Its centrepiece is the Great Glasshouse, designed by Foster and Partners, which sits "
        "on the hillside like a giant raindrop and is the largest single-span glasshouse in the world.[[cite:f10a-nbgw-glasshouse]]",
        "Inside grow some of the most endangered plants on earth, from six parts of the world that share a Mediterranean "
        "climate: California, Australia, the Canary Islands, Chile, South Africa and the lands around the Mediterranean "
        "itself. Those regions cover less than two in every hundred parts of the earth’s surface, yet they hold more than a "
        "fifth of all the flowering plants known. Kathryn Gustafson shaped the land beneath the glass, 3,500 square metres of "
        "rocky terraces, sandstone cliffs and slopes of gravel scree, so that each plant finds the light, shade and water it "
        "needs.[[cite:f10a-nbgw-glasshouse]]",
        "So the vale that Lewis praised for its rich soil and its noble views is still, as it was in his day, a place of growing things, watched "
        "over by Paxton’s Tower on the ridge and by Dryslwyn, the castle of the princes, across the river.",
    ],
    cy=[
        "## Y dyffryn o Lanarthne",
        "Cyn bod gardd, roedd yr olygfa. Pan ysgrifennodd Samuel Lewis yn 1849, plwyf o 2,171 o bobl (yn ôl cyfrifiad 1841) oedd Llanarthne ar lan "
        "ddeheuol Tywi, rhyw 11,000 erw yn ymestyn i fyny i Fynydd Mawr, gyda rhwng dwy a thair mil o erwau o goed, derw gan "
        "mwyaf. Roedd ei bridd, meddai, cystal ag unrhyw un yng Nghymru.[[cite:f10a-lewis-llanarthney]]",
        "Ymddangosai’r pentref, ar y ffordd o Gaerfyrddin i Landeilo, iddo ef wedi’i gau i mewn ar bob ochr gan fryniau "
        "uchel, yn un o rannau harddaf yr afon hyfryd honno. Ohono rhedai’r llygad at furiau drylliedig Dryslwyn ar eu craig "
        "unig, at Fryn Grongar, bryn un o gerddi mwyaf annwyl John Dyer, ac yn anad dim at hen dyrau Dinefwr yn codi uwchlaw "
        "coedwig o hen dderw.[[cite:f10a-lewis-llanarthney]]",
        "Roedd gan Lewis hanes am yr eglwys hefyd. Safai’r eglwys gyntaf, meddai’r bobl, bedwar can llath i’r gogledd, ger "
        "Tywi, nes i lifogydd mawr ei sgubo ymaith, a gelwid ei safle’n Hen-llan o hyd. Safai rhan o hen groes ym mynwent "
        "Dewi Sant, a chafwyd modrwy o aur pur gyda medaliwn o’r Forwyn unwaith mewn cae yn y plwyf. Cynhelid ffeiriau ar 5 a 6 Mehefin ac ar ôl 12 Gorffennaf, ac un arall "
        "yn y Foel Gastell ar lethrau Mynydd Mawr ar 24 Mehefin.[[cite:f10a-lewis-llanarthney]]",
        "## Plasty a thŵr Paxton",
        "Roedd Plas Middleton, y mae ei dir yn awr yn Ardd Fotaneg, wedi perthyn i ddechrau, meddai Lewis, i David, brawd "
        "Syr Hugh Myddelton. Cododd Syr William Paxton y plasty newydd yno, tŷ cain yn null Groeg gyda "
        "phortico urddasol, yn edrych allan dros y dyffryn.[[cite:f10a-lewis-llanarthney]]",
        "Saif ei dŵr i Nelson, a gynlluniodd Samuel Pepys Cockerell iddo,[[cite:g06-cadw-lb-paxton]] ar gopa uchaf y grib hir "
        "i’r de. Disgrifiodd Lewis ef gyda hyfrydwch: trionglog ei gynllun, gyda thri thŵr crwn wedi’u cysylltu gan furiau "
        "castellog, a thyred chwe ochr yn codi o’r canol yn arsyllfa, gyda golygfa a ymddangosai’n ddiderfyn. Ar ei ail lawr "
        "roedd ystafell wledda ysblennydd, a thros y mynedfeydd bwaog roedd llechi yn Saesneg, Cymraeg a Lladin yn moli’r "
        "arwr.[[cite:f10a-lewis-llanarthney]]",
        "Yn y parc roedd ffynhonnau llawn haearn. Cafodd Paxton y Dr Saunders a’r Dr Babington i brofi eu dyfroedd, a chawsant nwy "
        "asid carbonig, haearn a chalch ym mhob galwyn, a chodwyd baddonau poeth ac oer wrth eu hymyl,[[cite:f10a-lewis-llanarthney]] fel bod yr ystad hon hyd yn oed bryd hynny’n lle y deuai pobl iddo "
        "er lles eu hiechyd.",
        "## Y Tŷ Gwydr Mawr",
        "Ddwy ganrif yn ddiweddarach, agorodd hen ystad Paxton i’r byd eto, fel Gardd Fotaneg Genedlaethol Cymru, ym mis Mai "
        "2000.[[cite:g06-bbc-botanic20]] Ei chanolbwynt yw’r Tŷ Gwydr Mawr, a gynlluniwyd gan Foster and Partners, sy’n "
        "eistedd ar lethr y bryn fel diferyn glaw anferth a hwn yw’r tŷ gwydr un rhychwant mwyaf yn y byd.[[cite:f10a-nbgw-glasshouse]]",
        "Y tu mewn tyf rhai o blanhigion mwyaf dan fygythiad y ddaear, o chwe rhan o’r byd sy’n rhannu hinsawdd Môr y "
        "Canoldir: Califfornia, Awstralia, yr Ynysoedd Dedwydd, Chile, De Affrica a’r tiroedd o gwmpas Môr y Canoldir ei hun. "
        "Mae’r ardaloedd hynny’n llai na dwy ran o bob cant o arwyneb y ddaear, ac eto maent yn dal mwy na phumed ran o’r "
        "holl blanhigion blodeuol hysbys. Lluniodd Kathryn Gustafson y tir dan y gwydr, 3,500 metr sgwâr o derasau creigiog, "
        "clogwyni tywodfaen a llethrau o sgri graean, fel bod pob planhigyn yn cael y golau, y cysgod a’r dŵr sydd eu hangen "
        "arno.[[cite:f10a-nbgw-glasshouse]]",
        "Felly mae’r dyffryn a ganmolodd Lewis am ei bridd bras a’i olygfeydd urddasol yn dal, fel yn ei ddydd ef, yn lle i bethau dyfu, a Thŵr "
        "Paxton ar y grib a Dryslwyn, castell y tywysogion, dros yr afon yn gwylio drosto.",
    ],
)


# ================================================================ people/mary-hopkin
_c("f10a-bbc-hopkin", ("BBC Wales Music", "BBC Wales Music"), "Mary Hopkin: biography",
   ("BBC Wales Music", "BBC Wales Music"),
   ("News came that Sandie Shaw had also recorded Those Were the Days and was rushing it out for Mary’s release date of 30 "
    "August 1968; Apple advertised: ‘Listen to Mary Hopkin sing Those Were The Days. Listen to Sandie Shaw’s version. "
    "Then buy the one you like’; the gamble paid off; Postcard included her versions of Donovan’s Lord of the Reedy River "
    "and Happiness Runs; her last top 20 hit was Think About Your Children, written by Hot Chocolate; Earth Song/Ocean "
    "Song (1970) featured Danny Thompson of Pentangle, Ralph McTell and Dave Cousins of the Strawbs; she later worked with "
    "former members of the Springfields and ELO and guested on the Crocketts’ album The Great Brain Robbery; in 2005 her "
    "1972 concert at the Royal Festival Hall was released through her website; in 2006 a Christmas download single, "
    "Snowed Under; Valentine (2007), Recollections (2008) and Now and Then (2009), the Archive Set, hold unreleased music "
    "from 1973 to 1983.",
    "Daeth newydd fod Sandie Shaw hefyd wedi recordio Those Were the Days a’i bod yn ei rhuthro allan ar gyfer dyddiad "
    "rhyddhau Mary, 30 Awst 1968; hysbysebodd Apple: ‘Gwrandewch ar Mary Hopkin yn canu Those Were The Days. Gwrandewch ar "
    "fersiwn Sandie Shaw. Yna prynwch yr un a hoffwch’; talodd y fenter; ar Postcard roedd ei fersiynau o Lord of the "
    "Reedy River a Happiness Runs gan Donovan; ei llwyddiant olaf yn yr ugain uchaf oedd Think About Your Children, a "
    "ysgrifennwyd gan Hot Chocolate; ar Earth Song/Ocean Song (1970) roedd Danny Thompson o Pentangle, Ralph McTell a Dave "
    "Cousins o’r Strawbs; yn ddiweddarach gweithiodd gyda chyn-aelodau’r Springfields ac ELO a chanu ar albwm y Crocketts, "
    "The Great Brain Robbery; yn 2005 rhyddhawyd ei chyngerdd yn y Royal Festival Hall yn 1972 drwy ei gwefan; yn 2006 "
    "sengl Nadolig i’w lawrlwytho, Snowed Under; mae Valentine (2007), Recollections (2008) a Now and Then (2009), y Set "
    "Archif, yn dal cerddoriaeth heb ei rhyddhau o 1973 i 1983."),
   "https://www.bbc.co.uk/wales/music/sites/mary-hopkin/pages/biography.shtml")

_c("f10a-nc-hopkin-award", ("Nation.Cymru", "Nation.Cymru"), "Welsh folk legend Mary Hopkin to be recognised with prestigious music award",
   ("Nation.Cymru, October 2026", "Nation.Cymru, Hydref 2026"),
   ("She was to receive the Welsh Music Inspiration Award at the Welsh Music Prize on Wednesday 7 October, at the Wales "
    "Millennium Centre in Cardiff; the award honours those who have shaped Welsh culture and influenced future "
    "generations; raised in Pontardawe, she was noticed by Twiggy after Opportunity Knocks, who recommended her to Paul "
    "McCartney; she was one of the first artists signed to Apple; Those Were the Days topped the UK charts, sold more than "
    "eight million copies worldwide and reached number two in the United States, kept from the top only by the Beatles’ "
    "Hey Jude; at the 1969 launch of Postcard Jimi Hendrix, Brian Wilson and Eric Clapton joined McCartney; she sang backing "
    "vocals on David Bowie’s Low and vocals for Vangelis’s soundtrack to Blade Runner (1982); in 1972 she performed with "
    "Ralph McTell, who praised her ability to get to the emotional heart of a song; Yusuf/Cat Stevens said of her cover of "
    "The Wind that she had ‘one of those rare voices that carries a natural purity and innocence’; she has worked with her "
    "son Morgan Visconti and daughter Jessica Lee Morgan, with whom she made Two Hearts (2023); Jessica said her mother "
    "even inspired Tony Visconti to learn Welsh, and accepted the award on her behalf; Mary said: ‘I’m very grateful for "
    "this honour’; earlier winners include Dafydd Iwan, Meic Stevens, and Meredydd Evans and Phyllis Kinney.",
    "Roedd i dderbyn Gwobr Ysbrydoliaeth Cerddoriaeth Gymreig yng Ngwobr Gerddoriaeth Gymreig ddydd Mercher 7 Hydref, yng "
    "Nghanolfan Mileniwm Cymru yng Nghaerdydd; mae’r wobr yn anrhydeddu’r rhai a luniodd ddiwylliant Cymru a dylanwadu ar "
    "genedlaethau i ddod; wedi’i magu ym Mhontardawe, sylwodd Twiggy arni wedi Opportunity Knocks a’i chymeradwyo i Paul "
    "McCartney; roedd ymhlith yr artistiaid cyntaf i arwyddo ag Apple; aeth Those Were the Days i frig siartiau’r DU, "
    "gwerthu dros wyth miliwn o gopïau ledled y byd a chyrraedd rhif dau yn yr Unol Daleithiau, a dim ond Hey Jude y "
    "Beatles yn ei chadw o’r brig; yn lansiad Postcard yn 1969 ymunodd Jimi Hendrix, Brian Wilson ac Eric Clapton â "
    "McCartney; canodd leisiau cefndir ar Low David Bowie a lleisiau i drac sain Vangelis i Blade Runner (1982); yn 1972 "
    "perfformiodd gyda Ralph McTell, a ganmolodd ei gallu i gyrraedd calon emosiynol cân; dywedodd Yusuf/Cat Stevens am ei "
    "fersiwn o The Wind fod ganddi ‘un o’r lleisiau prin hynny sy’n cario purdeb a diniweidrwydd naturiol’; bu’n gweithio "
    "gyda’i mab Morgan Visconti a’i merch Jessica Lee Morgan, a gyda hi gwnaeth Two Hearts (2023); dywedodd Jessica i’w mam "
    "hyd yn oed ysbrydoli Tony Visconti i ddysgu Cymraeg, a derbyniodd y wobr ar ei rhan; meddai Mary: ‘Rwy’n ddiolchgar "
    "iawn am yr anrhydedd hon’; ymhlith yr enillwyr cynt mae Dafydd Iwan, Meic Stevens, a Meredydd Evans a Phyllis Kinney."),
   "https://nation.cymru/culture/welsh-folk-legend-mary-hopkin-to-be-recognised-with-prestigious-music-award/")

_c("f10a-nc-hopkin-album", ("Nation.Cymru", "Nation.Cymru"), "Those Were the Days star Mary Hopkin to release new album",
   ("Nation.Cymru", "Nation.Cymru"),
   ("A joyful and experimental new album of original music that she called ‘a series of musical doodles’: eighteen "
    "tracks, choral and orchestral, Latin grooves, haunting piano and folky acoustic guitar, all written and performed by "
    "her, without lyrics, with additions from her daughter Jessica, her son Morgan and Jessica’s partner Christian; she was "
    "born into a Welsh-speaking family in Pontardawe and took weekly singing lessons as a child; she released an EP of "
    "Welsh-language songs for Cambrian, a label based in her home town, before signing to Apple; she has released twelve "
    "albums in all.",
    "Albwm newydd llawen ac arbrofol o gerddoriaeth wreiddiol a alwodd yn ‘gyfres o ddwdls cerddorol’: deunaw trac, corawl "
    "a cherddorfaol, rhythmau Lladin, piano hiraethus a gitâr acwstig werinol, i gyd wedi’u hysgrifennu a’u perfformio "
    "ganddi hi, heb eiriau, gydag ychwanegiadau gan ei merch Jessica, ei mab Morgan a phartner Jessica, Christian; fe’i "
    "ganed i deulu Cymraeg ym Mhontardawe a chafodd wersi canu bob wythnos yn blentyn; rhyddhaodd EP o ganeuon Cymraeg i "
    "Cambrian, label yn ei thref enedigol, cyn arwyddo ag Apple; mae wedi rhyddhau deuddeg albwm i gyd."),
   "https://nation.cymru/culture/those-were-the-days-star-mary-hopkin-to-release-new-album")

ADD["person:mary-hopkin"] = dict(
    en=[
        "## Twiggy and the Race for the Charts",
        "It was the model Twiggy who first saw what Mary Hopkin could be. She watched the girl from Pontardawe win "
        "Opportunity Knocks and told Paul McCartney about her, and so Mary became one of the very first artists signed to "
        "Apple.[[cite:f10a-nc-hopkin-award]] She had grown up in a Cymraeg-speaking family and taken singing lessons every "
        "week as a child, and Cambrian, the label that made her first records, was based in her own home town.[[cite:f10a-nc-hopkin-album]]",
        "Her first Apple single nearly met a rival. Word came that Sandie Shaw had recorded Those Were the Days too, and was "
        "rushing it out for the same day, 30 August 1968. Apple answered with a bold advertisement: listen to Mary Hopkin, "
        "listen to Sandie Shaw, then buy the one you like. The gamble paid off.[[cite:f10a-bbc-hopkin]] Mary’s record "
        "went to the top of the British charts, sold more than eight million copies around the world and reached number two "
        "in the United States, kept from the top only by the Beatles’ own Hey Jude.[[cite:f10a-nc-hopkin-award]]",
        "When her first album, Postcard, was launched in 1969, Jimi Hendrix, Brian Wilson and Eric Clapton came to the party "
        "with McCartney.[[cite:f10a-nc-hopkin-award]] Her last hit in the top twenty was Think About Your Children, a song "
        "written by Hot Chocolate.[[cite:f10a-bbc-hopkin]]",
        "That first album also showed the young singer’s own taste, for among its songs were her versions of Donovan’s Lord of the Reedy "
        "River and Happiness Runs.[[cite:f10a-bbc-hopkin]]",
        "## A Voice for Others",
        "Her voice was wanted by some of the greatest names in music. She sang backing vocals on David Bowie’s album Low, "
        "and she sang for the soundtrack that Vangelis wrote for the film Blade Runner in 1982.[[cite:f10a-nc-hopkin-award]] "
        "In 1972 she sang with Ralph McTell in his concerts, and McTell said that her gift lay not only in her tone and "
        "accuracy but in her power to reach the emotional heart of a song.[[cite:f10a-nc-hopkin-award]] Later she worked with former members of the "
        "Springfields and of ELO, and sang as a guest on the Crocketts’ album The Great Brain Robbery.[[cite:f10a-bbc-hopkin]] "
        "Her version of The Wind moved its writer, "
        "Yusuf, Cat Stevens, to say that she had ‘one of those rare voices that carries a natural purity and innocence’.[[cite:f10a-nc-hopkin-award]]",
        "Her own songs were never lost. Her concert of 1972 at the Royal Festival Hall was brought out in 2005, and in the "
        "years that followed came three albums of music recorded between 1973 and 1983 that had never been heard before: Valentine in 2007, "
        "Recollections in 2008 and Now and Then in 2009. In 2006 she also shared a Christmas song, Snowed Under, as a "
        "download.[[cite:f10a-bbc-hopkin]] In all she has released twelve albums, and more recently came an album of eighteen pieces without words, all written "
        "and sung by Mary herself, which she called ‘a series of musical doodles’.[[cite:f10a-nc-hopkin-album]]",
        "## A Welsh Home in Music",
        "Music has stayed a family matter. She has written and recorded with her son, Morgan Visconti, and her daughter, "
        "Jessica Lee Morgan, and her daughter has said that Mary even inspired their American father, Tony Visconti, to "
        "learn Cymraeg.[[cite:f10a-nc-hopkin-award]]",
        "In October 2026 Wales gave her one of its highest honours in music. At the Welsh Music Prize, held at the Wales "
        "Millennium Centre in Cardiff on 7 October, she received the Welsh Music Inspiration Award, given to those who have "
        "shaped the culture of Wales and inspired the generations that follow. Jessica accepted it for her, and Mary sent her "
        "thanks: ‘I’m very grateful for this honour.’ Earlier winners of the award include Dafydd Iwan, Meic Stevens, and "
        "Meredydd Evans and Phyllis Kinney.[[cite:f10a-nc-hopkin-award]] So the schoolgirl who first sang in Cymraeg for a "
        "little label in Pontardawe now stands among the voices that have shaped the music of her nation.",
    ],
    cy=[
        "## Twiggy a’r ras am y siartiau",
        "Y fodel Twiggy a welodd gyntaf beth allai Mary Hopkin fod. Gwyliodd y ferch o Bontardawe yn ennill Opportunity "
        "Knocks a dweud wrth Paul McCartney amdani, ac felly daeth Mary yn un o’r artistiaid cyntaf un i arwyddo ag Apple.[[cite:f10a-nc-hopkin-award]] "
        "Roedd wedi’i magu mewn teulu Cymraeg a chael gwersi canu bob wythnos yn blentyn, ac roedd Cambrian, y label a wnaeth "
        "ei recordiau cyntaf, yn ei thref enedigol ei hun.[[cite:f10a-nc-hopkin-album]]",
        "Bu bron i’w sengl gyntaf i Apple gwrdd â chystadleuydd. Daeth newydd fod Sandie Shaw hefyd wedi recordio Those Were "
        "the Days, a’i bod yn ei rhuthro allan ar yr un diwrnod, 30 Awst 1968. Atebodd Apple â hysbyseb feiddgar: gwrandewch "
        "ar Mary Hopkin, gwrandewch ar Sandie Shaw, yna prynwch yr un a hoffwch. Talodd y fenter.[[cite:f10a-bbc-hopkin]] Aeth "
        "record Mary i frig y siartiau Prydeinig, gwerthu dros wyth miliwn o gopïau ledled y byd a chyrraedd rhif dau yn yr "
        "Unol Daleithiau, a dim ond Hey Jude y Beatles eu hunain yn ei chadw o’r brig.[[cite:f10a-nc-hopkin-award]]",
        "Pan lansiwyd ei halbwm cyntaf, Postcard, yn 1969, daeth Jimi Hendrix, Brian Wilson ac Eric Clapton i’r parti gyda "
        "McCartney.[[cite:f10a-nc-hopkin-award]] Ei llwyddiant olaf yn yr ugain uchaf oedd Think About Your Children, cân a "
        "ysgrifennwyd gan Hot Chocolate.[[cite:f10a-bbc-hopkin]]",
        "Roedd yr albwm cyntaf hwnnw hefyd yn dangos chwaeth y gantores ifanc ei hun, oherwydd ymhlith ei chaneuon roedd ei fersiynau o Lord "
        "of the Reedy River a Happiness Runs gan Donovan.[[cite:f10a-bbc-hopkin]]",
        "## Llais i eraill",
        "Roedd rhai o enwau mwyaf byd cerddoriaeth am gael ei llais. Canodd leisiau cefndir ar albwm David Bowie, Low, a "
        "chanodd ar y trac sain a ysgrifennodd Vangelis i’r ffilm Blade Runner yn 1982.[[cite:f10a-nc-hopkin-award]] Yn 1972 "
        "canodd gyda Ralph McTell yn ei gyngherddau, a dywedodd McTell fod ei dawn nid yn unig yn ei thôn a’i chywirdeb ond "
        "yn ei gallu i gyrraedd calon emosiynol cân.[[cite:f10a-nc-hopkin-award]] Yn ddiweddarach gweithiodd gyda chyn-aelodau’r "
        "Springfields ac ELO, a chanu fel gwestai ar albwm y Crocketts, The Great Brain Robbery.[[cite:f10a-bbc-hopkin]] "
        "Symudodd ei fersiwn o The Wind ei hawdur, Yusuf, Cat Stevens, i ddweud "
        "bod ganddi ‘un o’r lleisiau prin hynny sy’n cario purdeb a diniweidrwydd naturiol’.[[cite:f10a-nc-hopkin-award]]",
        "Ni chollwyd ei chaneuon ei hun. Rhyddhawyd ei chyngerdd yn y Royal Festival Hall yn 1972 yn 2005, ac yn y blynyddoedd "
        "a ddilynodd daeth tri albwm o gerddoriaeth a recordiwyd rhwng 1973 a 1983 na chlywyd erioed o’r blaen: Valentine yn 2007, "
        "Recollections yn 2008 a Now and Then yn 2009. Yn 2006 rhannodd hefyd gân Nadolig, Snowed Under, i’w "
        "lawrlwytho.[[cite:f10a-bbc-hopkin]] I gyd mae wedi rhyddhau deuddeg albwm, ac yn fwy diweddar daeth albwm o ddeunaw darn heb eiriau, i gyd wedi’u "
        "hysgrifennu a’u canu gan Mary ei hun, a alwodd yn ‘gyfres o ddwdls cerddorol’.[[cite:f10a-nc-hopkin-album]]",
        "## Cartref Cymreig mewn cerddoriaeth",
        "Mae cerddoriaeth wedi aros yn fater teuluol. Mae wedi ysgrifennu a recordio gyda’i mab, Morgan Visconti, a’i merch, "
        "Jessica Lee Morgan, ac mae ei merch wedi dweud i Mary hyd yn oed ysbrydoli eu tad Americanaidd, Tony Visconti, i "
        "ddysgu Cymraeg.[[cite:f10a-nc-hopkin-award]]",
        "Ym mis Hydref 2026 rhoddodd Cymru un o’i hanrhydeddau cerddorol uchaf iddi. Yng Ngwobr Gerddoriaeth Gymreig, a "
        "gynhaliwyd yng Nghanolfan Mileniwm Cymru yng Nghaerdydd ar 7 Hydref, derbyniodd Wobr Ysbrydoliaeth Cerddoriaeth "
        "Gymreig, a roddir i’r rhai a luniodd ddiwylliant Cymru ac a ysbrydolodd y cenedlaethau sy’n dilyn. Derbyniodd "
        "Jessica hi ar ei rhan, ac anfonodd Mary ei diolch: ‘Rwy’n ddiolchgar iawn am yr anrhydedd hon.’ Ymhlith enillwyr "
        "blaenorol y wobr mae Dafydd Iwan, Meic Stevens, a Meredydd Evans a Phyllis Kinney.[[cite:f10a-nc-hopkin-award]] Felly "
        "mae’r ferch ysgol a ganodd gyntaf yn Gymraeg i label bach ym Mhontardawe yn awr yn sefyll ymhlith y lleisiau a "
        "luniodd gerddoriaeth ei chenedl.",
    ],
)
