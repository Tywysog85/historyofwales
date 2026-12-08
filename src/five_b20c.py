"""Five-minute top-ups, batch b20c (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


LLOYD = ("J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911",
         "J. E. Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, 1911")
LEWIS = ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
         "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)")
DWB = ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru")

# ================================================================ battles/the-norman-castles-thrown-down
_c("f20c-lloyd2-1094", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. II, chapter XII, pp. 403–407 (the rising of 1094–1096)", LLOYD,
   ("Lloyd tells how Cadwgan ap Bleddyn beat a Norman army at Coed Yspwys and was perhaps the leading spirit of the rising; "
    "how Gruffudd ap Cynan came back, escaping from Chester with Cynwrig the Tall, sought the help of Godred, king of Man, "
    "and took Aber Lleiniog after landing at Nefyn; how the revolt of Earl Robert of Northumberland kept Rufus busy in 1095; "
    "how the king's army gathered at Mur y Castell about 1 November 1095 and went back to Chester; and how in 1096 the men "
    "of Gwent won at Celli Carnant and the men of Brycheiniog, under the sons of Idnerth, at Aber Llech.",
    "Mae Lloyd yn adrodd sut y trechodd Cadwgan ap Bleddyn fyddin Normanaidd yng Nghoed Yspwys, ac mai ef efallai oedd "
    "enaid y gwrthryfel; sut y daeth Gruffudd ap Cynan yn ôl, wedi dianc o Gaer gyda Chynwrig Hir, gan ofyn help Godred, "
    "brenin Manaw, a chipio Aber Lleiniog wedi glanio yn Nefyn; sut y cadwodd gwrthryfel Iarll Robert o Northumbria Rufus "
    "yn brysur yn 1095; sut y cynullodd byddin y brenin ym Mur y Castell tua 1 Tachwedd 1095 cyn troi’n ôl i Gaer; a sut "
    "yn 1096 yr enillodd gwŷr Gwent yng Nghelli Carnant a gwŷr Brycheiniog, dan feibion Idnerth, yn Aber Llech."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

ADD["battle:castles1094"] = dict(
    en=[
        "## Cadwgan and Gruffudd",
        "Gruffudd was not the only leader of the rising. Lloyd held that among the Welsh leaders Cadwgan ap Bleddyn was "
        "certainly the most prominent, and perhaps did most to stir his countrymen to resist. When a Norman army was sent to "
        "win back what had been lost in Gwynedd, it was Cadwgan who beat it at Coed Yspwys, a place that has never been found "
        "on the map.[[cite:f20c-lloyd2-1094]]",
        "Yet Lloyd also saw that this was the year when Gruffudd ap Cynan came back onto the stage, and he could not doubt that "
        "the presence of their own hereditary lord gave special heart to the men of Môn and Arfon. The History of Gruffudd ap "
        "Cynan tells how young Cynwrig the Tall of Edeirnion carried him off in his fetters from Chester market-place while the "
        "burgesses were at dinner, and bore him on his shoulders to a safe place outside the city.[[cite:f20c-lloyd2-1094]]",
        "After that Gruffudd wandered in Ireland, in Ceredigion, in Ardudwy and in Llŷn, hunted but never without friends. He "
        "first called on Godred, king of Man, for help against the Norman garrison of Aber Lleiniog. When that plan failed he "
        "landed at Nefyn, gathered a great host of the men of Gwynedd and took the castle. Lloyd judged that Gruffudd played an "
        "honourable and strenuous part in the struggle, which ended so well for Gwynedd that it was left alone for more than a "
        "year.[[cite:f20c-lloyd2-1094]]",
        "## The Normans Fall Out Among Themselves",
        "While Gwynedd held its gains, the south fought on. The king’s return at the end of 1094 did nothing to stop the rising, "
        "for the Norman lords were quarrelling among themselves. In 1095 Earl Robert of Northumberland took up arms against "
        "Rufus, and most of that year went in putting his revolt down. Roger de Lacy lost his lands for his part in it, and they "
        "were given to his brother Hugh.[[cite:f20c-lloyd2-1094]]",
        "Meanwhile the barons of the March did little. From Glamorgan and Brycheiniog they struck at Gower, Cydweli and Ystrad "
        "Tywi, but the Cymry did not lose heart, and when they took the border castle of Montgomery, Rufus saw that he must "
        "throw the whole power of the crown against them.[[cite:f20c-lloyd2-1094]]",
        "## The King in Eryri",
        "The royal army came into north Wales in October 1095 in great strength, split into several bodies moving along "
        "different roads towards Snowdon. Woodcutters went ahead to clear the thickets and woods, which slowed the English and "
        "hid their enemies. About 1 November the whole army gathered at Mur y Castell in northern Ardudwy.[[cite:f20c-lloyd2-1094]]",
        "Then the king learned that the campaign was only beginning. The Cymry had left their homesteads before him, taken their "
        "cattle and household goods to safety in Môn and in Eryri, and were now harrying the invaders from one ambush after "
        "another. Rufus was content with the show of strength he had made and went back to Chester, without having checked the "
        "storm in any way.[[cite:f20c-lloyd2-1094]]",
        "## The Rising Reaches Gwent and Brycheiniog",
        "Throughout 1096 the tide of revolt ran high. With Rhyd-y-gors empty, Pembroke stood alone in the west, and, spurred on "
        "by the success of the north and the west, the Cymry of Brycheiniog, Gwynllŵg and Gwent threw off the yoke. Their "
        "victories, Lloyd says, made no small stir at the time, though the castles in those lands were not taken.[[cite:f20c-lloyd2-1094]]",
        "The men of Gwent beat back an army that had marched on them, Lloyd thought from Glamorgan, and won a great victory at "
        "Celli Carnant. The men of Brycheiniog, led by Gruffudd and Ifor, sons of Idnerth ap Cadwgan, fell on another host and "
        "routed it at Aber Llech, about three miles north-east of Ystradgynlais.[[cite:f20c-lloyd2-1094]]",
        "So the work begun when the castles of Gwynedd were thrown down in 1094 ran on for years. From Môn to Gwent the Cymry had "
        "shown that the Normans’ castles could be broken, and the land west of the Conwy, won back in the first rush of the "
        "rising, stayed under its own princes.[[cite:f20c-lloyd2-1094]]",
    ],
    cy=[
        "## Cadwgan a Gruffudd",
        "Nid Gruffudd oedd unig arweinydd y gwrthryfel. Barn Lloyd oedd mai Cadwgan ap Bleddyn yn sicr oedd yr amlycaf o "
        "arweinwyr y Cymry, ac mai ef efallai a wnaeth fwyaf i godi ei gydwladwyr i wrthsefyll. Pan anfonwyd byddin Normanaidd "
        "i adennill yr hyn a gollwyd yng Ngwynedd, Cadwgan a’i trechodd yng Nghoed Yspwys, lle na chafwyd hyd iddo ar y map "
        "erioed.[[cite:f20c-lloyd2-1094]]",
        "Ac eto gwelodd Lloyd hefyd mai dyma’r flwyddyn y daeth Gruffudd ap Cynan yn ôl i’r llwyfan, ac ni allai amau na roddodd "
        "presenoldeb eu harglwydd etifeddol eu hunain galon arbennig i wŷr Môn ac Arfon. Mae Hanes Gruffudd ap Cynan yn adrodd "
        "sut y cipiodd Cynwrig Hir ifanc o Edeirnion ef yn ei hual o farchnadfa Caer tra oedd y bwrdeisiaid wrth eu cinio, a’i "
        "gario ar ei ysgwyddau i le diogel y tu allan i’r ddinas.[[cite:f20c-lloyd2-1094]]",
        "Wedi hynny crwydrodd Gruffudd yn Iwerddon, yng Ngheredigion, yn Ardudwy ac yn Llŷn, yn cael ei hela ond byth heb "
        "gyfeillion. Yn gyntaf galwodd ar Godred, brenin Manaw, am help yn erbyn y garsiwn Normanaidd yn Aber Lleiniog. Pan "
        "fethodd y cynllun hwnnw glaniodd yn Nefyn, casglodd lu mawr o wŷr Gwynedd a chipio’r castell. Barn Lloyd oedd i Ruffudd "
        "chwarae rhan anrhydeddus a dygn yn yr ymdrech, a ddaeth i ben mor dda i Wynedd fel y’i gadawyd yn llonydd am fwy na "
        "blwyddyn.[[cite:f20c-lloyd2-1094]]",
        "## Y Normaniaid yn ymrafael â’i gilydd",
        "Tra daliai Gwynedd ei henillion, ymladdai’r de yn ei flaen. Ni wnaeth dychweliad y brenin ddiwedd 1094 ddim i atal y "
        "gwrthryfel, oherwydd yr oedd yr arglwyddi Normanaidd yn cweryla ymysg ei gilydd. Yn 1095 cododd Iarll Robert o "
        "Northumbria arfau yn erbyn Rufus, ac aeth y rhan fwyaf o’r flwyddyn honno i drechu ei wrthryfel. Collodd Roger de Lacy "
        "ei diroedd am ei ran ynddo, a rhoddwyd hwy i’w frawd Hugh.[[cite:f20c-lloyd2-1094]]",
        "Yn y cyfamser ychydig a wnaeth barwniaid y Mers. O Forgannwg a Brycheiniog trawsant at Gŵyr, Cydweli ac Ystrad Tywi, "
        "ond ni chollodd y Cymry galon, a phan gipiwyd ganddynt gastell Trefaldwyn ar y ffin, gwelodd Rufus fod rhaid iddo daflu "
        "holl rym y goron yn eu herbyn.[[cite:f20c-lloyd2-1094]]",
        "## Y brenin yn Eryri",
        "Daeth y fyddin frenhinol i ogledd Cymru ym mis Hydref 1095 yn gryf iawn, wedi’i rhannu’n sawl corff yn symud ar hyd "
        "ffyrdd gwahanol tuag at yr Wyddfa. Âi torwyr coed o’u blaen i glirio’r drysni a’r coedydd, a oedd yn arafu’r Saeson ac yn "
        "cuddio’u gelynion. Tua 1 Tachwedd ymgasglodd yr holl fyddin ym Mur y Castell yng ngogledd Ardudwy.[[cite:f20c-lloyd2-1094]]",
        "Yna deallodd y brenin mai dim ond dechrau yr oedd yr ymgyrch. Yr oedd y Cymry wedi gadael eu cartrefi o’i flaen, wedi "
        "mynd â’u gwartheg a’u heiddo i ddiogelwch ym Môn ac yn Eryri, ac yn awr yn poeni’r goresgynwyr o un cudd-ymosodiad i’r "
        "llall. Bodlonodd Rufus ar y dangos nerth a wnaethai a dychwelodd i Gaer, heb atal y storm mewn unrhyw ffordd.[[cite:f20c-lloyd2-1094]]",
        "## Y gwrthryfel yn cyrraedd Gwent a Brycheiniog",
        "Drwy gydol 1096 rhedodd llanw’r gwrthryfel yn uchel. A Rhyd-y-gors yn wag, safai Penfro ar ei ben ei hun yn y gorllewin, "
        "ac wedi’u calonogi gan lwyddiant y gogledd a’r gorllewin, taflodd Cymry Brycheiniog, Gwynllŵg a Gwent yr iau. Bu cryn "
        "sôn am eu buddugoliaethau ar y pryd, medd Lloyd, er na chipiwyd y cestyll yn y tiroedd hynny.[[cite:f20c-lloyd2-1094]]",
        "Gyrrodd gwŷr Gwent yn ôl fyddin a ddaethai yn eu herbyn, o Forgannwg yn ôl tyb Lloyd, ac ennill buddugoliaeth fawr "
        "yng Nghelli Carnant. Syrthiodd gwŷr Brycheiniog, dan arweiniad Gruffudd ac Ifor, meibion Idnerth ap Cadwgan, ar lu arall "
        "a’i chwalu yn Aber Llech, tua thair milltir i’r gogledd-ddwyrain o Ystradgynlais.[[cite:f20c-lloyd2-1094]]",
        "Felly parhaodd am flynyddoedd y gwaith a ddechreuodd pan fwriwyd cestyll Gwynedd i lawr yn 1094. O Fôn i Went yr oedd y "
        "Cymry wedi dangos y gellid torri cestyll y Normaniaid, ac arhosodd y tir i’r gorllewin o Gonwy, a adenillwyd yn rhuthr "
        "cyntaf y gwrthryfel, dan ei dywysogion ei hun.[[cite:f20c-lloyd2-1094]]",
    ],
)

# ================================================================ towns/llanidloes
_c("f20c-lewis-llanidloes", ("Lewis 1849", "Lewis 1849"),
   "Llanidloes, in A Topographical Dictionary of Wales (Llangybi – Llaniestyn)", LEWIS,
   ("Lewis describes the flannel trade (once the only flannel made in the county, carried by packhorse to Welshpool; six "
    "carding mills, eighteen fulling mills, nearly 35,000 spindles, over 2,000 hands, about 300 pieces sent each fortnight to "
    "Newtown), the new wool hall near the Trewythen Arms, the charters from John de Charlton and John Tiptoft, lords of Powys, "
    "the parliamentary franchise lost in 1728 and restored in 1832, the bridges over the Severn near the Clywedog, the carved "
    "oak roof of St Idloes’ church said to have come from Cwm-hir, and Pumlumon, where the Severn (Hafren) rises.",
    "Mae Lewis yn disgrifio’r fasnach wlanen (unwaith yr unig wlanen a wnaed yn y sir, yn cael ei chario ar gefn ceffylau i’r "
    "Trallwng; chwe melin gardio, deunaw pandy, bron 35,000 o werthydau, dros 2,000 o weithwyr, tua 300 o ddarnau’n mynd bob "
    "pythefnos i’r Drenewydd), y neuadd wlân newydd ger y Trewythen Arms, y siarteri gan John de Charlton a John Tiptoft, "
    "arglwyddi Powys, yr hawl seneddol a gollwyd yn 1728 ac a adferwyd yn 1832, y pontydd dros Hafren ger Clywedog, to derw "
    "cerfiedig eglwys Idloes y dywedir iddo ddod o Gwm-hir, a Phumlumon, lle mae Hafren yn tarddu."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp56-69")
_c("f20c-dwb-davies1818", ("DWB", "Y Bywgraffiadur"),
   "Davies, David, Llandinam (1818–1890), industrialist and Member of Parliament", DWB,
   ("Born at Llandinam in 1818; as a boy he farmed and sawed timber with his father and boasted he was always ‘top sawyer’; "
    "built the first section of the Llanidloes and Newtown railway (1855, opened 1859), the Van railway (1871) and other "
    "lines; sank the Ocean pits in the Rhondda and carried through Barry dock (1889); a Calvinistic Methodist who gave his "
    "wealth generously to religious and educational causes; his only child was Edward (1852–1898).",
    "Ganwyd yn Llandinam yn 1818; yn fachgen bu’n ffermio ac yn llifio coed gyda’i dad, a broliai mai ef oedd y ‘top "
    "sawyer’ bob amser; adeiladodd ran gyntaf rheilffordd Llanidloes a’r Drenewydd (1855, agorwyd 1859), rheilffordd y Fan "
    "(1871) a llinellau eraill; suddodd byllau’r Ocean yn y Rhondda a chwblhau doc y Barri (1889); Methodist Calfinaidd a "
    "roddodd ei gyfoeth yn hael i achosion crefyddol ac addysgol; ei unig blentyn oedd Edward (1852–1898)."),
   "https://biography.wales/article/s-DAVI-DAV-1818")

ADD["town:town-llanidloes"] = dict(
    en=[
        "## The Flannel Town",
        "Thomas Powell’s crowd of 1839 were the working people of a cloth town, for lead was not the only trade of Llanidloes. "
        "Samuel Lewis, writing in 1849, said that flannel had been made in the town from a very early time, and that sixty years "
        "before he wrote it had been the only place in Montgomeryshire where flannel was made. The cloth went by packhorse to "
        "the market at Welshpool.[[cite:f20c-lewis-llanidloes]]",
        "Newtown later outdid it with a finer flannel, but Lewis judged the Llanidloes cloth probably the more lasting, and the "
        "trade kept on growing. There were six carding mills and eighteen fulling mills in the parish, and nearly 35,000 "
        "spindles at work in the town and round about, giving work to well over 2,000 people. Spinning and weaving had once "
        "been done in homes and cottages, but eight or nine factories had lately been built. About 300 pieces of flannel, each "
        "some 150 yards long, went every fortnight to the market at Newtown.[[cite:f20c-lewis-llanidloes]]",
        "A new hall had been built near the Trewythen Arms, with the wool market on its upper floor and the shambles and butter "
        "market below. The town’s market was held on Saturdays, and to its sheep fairs in May and June came shepherds from both "
        "north and south Wales.[[cite:f20c-lewis-llanidloes]]",
        "## The Borough and Its Church",
        "Llanidloes was a borough long before the mills. Lewis records that it had its first charter from John de Charlton, lord "
        "of Powys, in the eighteenth year of Edward III, and further charters after it, the last from John Tiptoft, lord of "
        "Powys, in the twenty-sixth year of Henry VI. The charters themselves were lost, but under them the town was governed "
        "by a mayor, a recorder, aldermen and burgesses.[[cite:f20c-lewis-llanidloes]]",
        "In the reign of Henry VIII the town became one of the boroughs that shared in returning the member for Montgomery. It "
        "lost that right by a vote of the House of Commons in 1728, together with Llanfyllin and Welshpool, and won it back with "
        "the Reform Act of 1832.[[cite:f20c-lewis-llanidloes]]",
        "Its church kept treasures from Cwm-hir besides the arches. The roof of the nave is of carved oak, with cherubim holding "
        "shields, and by tradition it too came from the abbey; the date 1542 on one of the shields fits the time when the abbey "
        "was dissolved.[[cite:f20c-lewis-llanidloes]]",
        "## Where the Severn Begins",
        "From the town the land climbs west to Pumlumon, the five-peaked mountain, part of which lies inside the parish, and "
        "Lewis wrote that the climb to its top was usually made from Llanidloes. On its slopes rise the Severn, the Wye, the "
        "Rheidol and the Llyfnant. The Severn, called here by its old name, Hafren, rises on the northern side in a strong "
        "spring, and is swollen by many streams and mountain torrents before it reaches Llanidloes.[[cite:f20c-lewis-llanidloes]]",
        "Below the town the Clywedog flows in, and Lewis tells of a handsome stone bridge of three arches, built for £3,000 close "
        "to where the two rivers meet, and of an older bridge of one arch on the west side of the town, near the vicarage.[[cite:f20c-lewis-llanidloes]]",
        "## The Railway Comes",
        "The railway soon joined the town to the wider world, and it was built by a man of the same valley. David Davies of "
        "Llandinam, the Top Sawyer, built the first section of the Llanidloes and Newtown railway in 1855, and the line was "
        "opened in 1859. In 1871 he built the Van railway, from Caersws to the Van mines, the line that carried the lead of the "
        "hills.[[cite:f20c-dwb-davies1818]]",
        "Flannel and lead shaped the market town Lewis described in 1849, with two broad streets crossing near the timber "
        "market hall, the first town on the Severn. The railway reached Llanidloes a decade later, in 1859.[[cite:f20c-lewis-llanidloes,f20c-dwb-davies1818]]",
    ],
    cy=[
        "## Tref y wlanen",
        "Pobl weithgar tref frethyn oedd tyrfa Thomas Powell yn 1839, oherwydd nid plwm oedd unig fasnach Llanidloes. Dywedodd "
        "Samuel Lewis, yn ysgrifennu yn 1849, fod gwlanen wedi’i gwneud yn y dref er yn gynnar iawn, a’i bod chwe deg mlynedd "
        "cyn ei amser ef yr unig le yn Sir Drefaldwyn lle gwnaed gwlanen. Âi’r brethyn ar gefn ceffylau i’r farchnad yn y "
        "Trallwng.[[cite:f20c-lewis-llanidloes]]",
        "Yn ddiweddarach rhagorodd y Drenewydd arni gyda gwlanen fanach, ond barnai Lewis mai brethyn Llanidloes oedd y mwyaf "
        "parhaol mae’n debyg, a daliodd y fasnach i dyfu. Yr oedd chwe melin gardio a deunaw pandy yn y plwyf, a bron 35,000 o "
        "werthydau ar waith yn y dref a’r cylch, yn rhoi gwaith i ymhell dros 2,000 o bobl. Gynt nyddid a gweuid mewn tai a "
        "bythynnod, ond yn ddiweddar codwyd wyth neu naw ffatri. Âi tua 300 o ddarnau o wlanen, pob un tua 150 llath o hyd, bob "
        "pythefnos i’r farchnad yn y Drenewydd.[[cite:f20c-lewis-llanidloes]]",
        "Codwyd neuadd newydd ger y Trewythen Arms, gyda marchnad y gwlân ar ei llawr uchaf a’r cigfeydd a marchnad yr ymenyn "
        "oddi tani. Cynhelid marchnad y dref ar y Sadwrn, ac i’w ffeiriau defaid ym Mai a Mehefin deuai bugeiliaid o ogledd a de "
        "Cymru fel ei gilydd.[[cite:f20c-lewis-llanidloes]]",
        "## Y fwrdeistref a’i heglwys",
        "Yr oedd Llanidloes yn fwrdeistref ymhell cyn y melinau. Mae Lewis yn cofnodi iddi gael ei siarter gyntaf gan John de "
        "Charlton, arglwydd Powys, yn y ddeunawfed flwyddyn o deyrnasiad Edward III, a siarteri eraill wedyn, yr olaf gan John "
        "Tiptoft, arglwydd Powys, yn y chweched flwyddyn ar hugain o deyrnasiad Harri VI. Collwyd y siarteri eu hunain, ond "
        "oddi tanynt llywodraethid y dref gan faer, cofiadur, henaduriaid a bwrdeisiaid.[[cite:f20c-lewis-llanidloes]]",
        "Yn nheyrnasiad Harri VIII daeth y dref yn un o’r bwrdeistrefi a rannai yn ethol yr aelod dros Drefaldwyn. Collodd yr "
        "hawl honno drwy bleidlais Tŷ’r Cyffredin yn 1728, ynghyd â Llanfyllin a’r Trallwng, a’i hennill yn ôl gyda Deddf "
        "Diwygio 1832.[[cite:f20c-lewis-llanidloes]]",
        "Cadwai ei heglwys drysorau o Gwm-hir heblaw’r bwâu. Mae to corff yr eglwys o dderw cerfiedig, gyda cheriwbiaid yn dal "
        "tarianau, ac yn ôl traddodiad daeth yntau hefyd o’r abaty; mae’r dyddiad 1542 ar un o’r tarianau’n cyd-fynd â’r adeg y "
        "diddymwyd yr abaty.[[cite:f20c-lewis-llanidloes]]",
        "## Lle mae Hafren yn tarddu",
        "O’r dref mae’r tir yn dringo tua’r gorllewin at Bumlumon, y mynydd pum copa, y mae rhan ohono o fewn y plwyf, ac "
        "ysgrifennodd Lewis mai o Lanidloes y dringid i’w gopa fel rheol. Ar ei lethrau tardd Hafren, Gwy, Rheidol a Llyfnant. "
        "Mae Hafren, a elwir yma wrth ei hen enw, yn tarddu ar yr ochr ogleddol mewn ffynnon gref, ac yn chwyddo gan lawer o "
        "nentydd a llifeiriant mynydd cyn cyrraedd Llanidloes.[[cite:f20c-lewis-llanidloes]]",
        "Islaw’r dref llifa Clywedog i mewn iddi, ac mae Lewis yn sôn am bont gerrig hardd o dri bwa, a godwyd am £3,000 yn ymyl "
        "y fan lle mae’r ddwy afon yn cyfarfod, ac am bont hŷn o un bwa ar ochr orllewinol y dref, ger y ficerdy.[[cite:f20c-lewis-llanidloes]]",
        "## Dyfodiad y rheilffordd",
        "Cyn hir cysylltodd y rheilffordd y dref â’r byd ehangach, a dyn o’r un dyffryn a’i hadeiladodd. Adeiladodd David Davies, "
        "Llandinam, y Top Sawyer, ran gyntaf rheilffordd Llanidloes a’r Drenewydd yn 1855, ac agorwyd y lein yn 1859. Yn 1871 "
        "adeiladodd reilffordd y Fan, o Gaersŵs i weithfeydd y Fan, y lein a gariai blwm y bryniau.[[cite:f20c-dwb-davies1818]]",
        "Y wlanen a’r plwm a luniodd y dref farchnad a ddisgrifiodd Lewis yn 1849, gyda dwy stryd lydan yn croesi ger y neuadd "
        "farchnad bren, y dref gyntaf ar Hafren. Cyrhaeddodd y rheilffordd Lanidloes ddegawd yn ddiweddarach, yn 1859.[[cite:f20c-lewis-llanidloes,f20c-dwb-davies1818]]",
    ],
)

# ================================================================ people/nicole-cooke
_c("f20c-wshof-cooke", ("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
   "Nicole Cooke", ("Welsh Sports Hall of Fame", "Oriel Anfarwolion Chwaraeon Cymru"),
   ("A fall in the road race at Athens meant she finished fifth at the 2004 Olympics; second in the world road race in 2005 "
    "and third in 2006; bronze for Wales at the 2006 Commonwealth Games; wins including the GP Castilla y León (2006) and the "
    "Geelong World Cup (2007); The Breakaway was also named Sweetspot cycling book of the year and shortlisted for the "
    "William Hill and British Sports Book awards.",
    "Oherwydd codwm yn y ras ffordd yn Athen gorffennodd yn bumed yng Ngemau Olympaidd 2004; ail yn ras ffordd y byd yn 2005 "
    "a thrydydd yn 2006; efydd i Gymru yng Ngemau’r Gymanwlad 2006; buddugoliaethau gan gynnwys y GP Castilla y León (2006) "
    "a Chwpan y Byd Geelong (2007); enwyd The Breakaway hefyd yn llyfr seiclo’r flwyddyn Sweetspot ac fe’i rhoddwyd ar restr "
    "fer gwobrau William Hill a’r British Sports Book Awards."),
   "https://welsh-sports-hall-of-fame.wales/hall-of-fame/nicole-cooke/")
_c("f20c-bbc-cooke-retire", ("BBC Sport", "BBC Sport"),
   "Nicole Cooke retires from cycling (14 January 2013)", ("Nick Hope, BBC Sport", "Nick Hope, BBC Sport"),
   ("On retiring she said she had won more than she dreamt she could and was very proud to have ridden clean; at nineteen, in "
    "her first Tour de France, she was offered ‘medicines’ in a team camper and refused; in 2009 she launched her own team, "
    "Vision1 Racing, and later joined the Italian MCipollini-Giordana team; Brian Cookson called her ‘a pioneering force in "
    "women’s cycling’ who ‘inspired many youngsters to take up our sport’.",
    "Wrth ymddeol dywedodd iddi ennill mwy nag y breuddwydiodd y gallai a’i bod yn falch iawn iddi rasio’n lân; yn "
    "bedair ar bymtheg oed, yn ei Tour de France cyntaf, cynigiwyd ‘moddion’ iddi mewn fan y tîm a gwrthododd; yn 2009 "
    "sefydlodd ei thîm ei hun, Vision1 Racing, ac yn ddiweddarach ymunodd â thîm Eidalaidd MCipollini-Giordana; galwodd Brian "
    "Cookson hi’n ‘rym arloesol ym myd seiclo merched’ a ‘ysbrydolodd lawer o bobl ifanc i ddechrau ar ein camp’."),
   "https://www.bbc.co.uk/sport/cycling/20946301")
_c("f20c-bbc-cooke-coverage", ("BBC News", "BBC News"),
   "Nicole Cooke calls for women’s sport to have equal coverage on BBC (2014)",
   ("Gareth Lewis, BBC Wales Sports News", "Gareth Lewis, BBC Wales Sports News"),
   ("Cooke asked the BBC to give women’s sport the same coverage as men’s, saying there was ‘a very obvious lack of women "
    "role models and that is because they are invisible’; her old school, Brynteg in Bridgend, was running a ‘girls’ power "
    "programme’; she was then studying for an MBA at Cardiff University and writing her autobiography.",
    "Gofynnodd Cooke i’r BBC roi’r un sylw i chwaraeon merched ag i chwaraeon dynion, gan ddweud bod ‘prinder amlwg iawn o "
    "esiamplau benywaidd, a hynny am eu bod yn anweledig’; yr oedd ei hen ysgol, Brynteg ym Mhen-y-bont ar Ogwr, yn cynnal "
    "‘rhaglen grym y merched’; yr oedd hithau ar y pryd yn astudio am MBA ym Mhrifysgol Caerdydd ac yn ysgrifennu ei hunangofiant."),
   "https://www.bbc.co.uk/news/uk-wales-26653208")

ADD["person:nicole-cooke"] = dict(
    en=[
        "## Athens and the World Podium",
        "The gold in Beijing crowned years of hard racing at the very top. Four years earlier, at the Athens Olympics of 2004, "
        "she rode the road race for Britain, but a fall during the race meant she could finish only fifth.[[cite:f20c-wshof-cooke]]",
        "She came back stronger. In the world championship road race she was second in 2005 and third in 2006, and in 2006 she "
        "won a bronze medal for Wales at the Commonwealth Games, four years after her gold in Manchester. Among her "
        "other wins were the GP Castilla y León in 2006 and the Geelong World Cup race in 2007.[[cite:f20c-wshof-cooke]]",
        "## Her Own Team",
        "After her double triumph of 2008 she looked for new ways to keep racing at her best. In 2009 she set up her own team, "
        "Vision1 Racing, “to keep things interesting” and to carry her career on. When it came to an end she joined the Italian "
        "team MCipollini-Giordana, and in 2012 she rode for Britain at her third Olympic Games, in London.[[cite:f20c-bbc-cooke-retire]]",
        "## Riding Clean",
        "When she retired in January 2013 she said: “I won every race and more than I dreamt I could win.” She spoke too of "
        "something she had kept to all her life. In her first Tour de France, at nineteen, as her strength left her during the "
        "race, she was invited into a team camper and asked what ‘medicines’ she would like to take. “I said I would do my best "
        "until I had to drop out of the race, but I was not taking anything.”[[cite:f20c-bbc-cooke-retire]]",
        "“I am very proud that I have ridden true to myself and placed my morals beyond a need to win,” she said. “I have ridden "
        "clean throughout my career.” She had always remained true, in her own words, “to the 12-year-old inside me”.[[cite:f20c-bbc-cooke-retire]]",
        "Brian Cookson, president of British Cycling, called her Beijing win one of the finest moments of the sport in Britain. "
        "“There is no doubt that Nicole has been a pioneering force in women’s cycling for the past decade,” he said. “She "
        "inspired many youngsters to take up our sport.”[[cite:f20c-bbc-cooke-retire]]",
        "## A Voice for Women’s Sport",
        "Once she had left racing, Nicole spoke up for the girls coming after her. In 2014 she called on the BBC to give women’s "
        "sport the same coverage as men’s. “There is a very obvious lack of women role models and that is because they are "
        "invisible,” she said. “There are lots of female athletes out there achieving great things, but there aren’t the role "
        "models to aspire to like there are on the men’s side.”[[cite:f20c-bbc-cooke-coverage]]",
        "At the same time her old school, Brynteg in Bridgend, the school she had once raced her father to every morning, was "
        "running its own “girls’ power programme” to keep girls in sport. Nicole herself was studying for an MBA at Cardiff "
        "University and writing the story of her life.[[cite:f20c-bbc-cooke-coverage]]",
        "That book, The Breakaway, was named the Sweetspot cycling book of the year as well as The Sunday Times sport book of the "
        "year, and it was shortlisted for the William Hill prize and the British Sports Book Awards. The girl from Wick who had "
        "dreamed of the Tour de France had become a champion of the world, and a champion for those who would follow her.[[cite:f20c-wshof-cooke]]",
    ],
    cy=[
        "## Athen a phodiwm y byd",
        "Coronodd yr aur yn Beijing flynyddoedd o rasio caled ar y brig. Bedair blynedd ynghynt, yng Ngemau Olympaidd Athen yn "
        "2004, rasiodd y ras ffordd dros Brydain, ond oherwydd codwm yn ystod y ras dim ond yn bumed y gallodd "
        "orffen.[[cite:f20c-wshof-cooke]]",
        "Daeth yn ôl yn gryfach. Ym mhencampwriaeth ras ffordd y byd bu’n ail yn 2005 ac yn drydydd yn 2006, ac yn 2006 enillodd "
        "fedal efydd i Gymru yng Ngemau’r Gymanwlad, bedair blynedd wedi’i haur ym Manceinion. Ymhlith ei "
        "buddugoliaethau eraill yr oedd y GP Castilla y León yn 2006 a ras Cwpan y Byd Geelong yn 2007.[[cite:f20c-wshof-cooke]]",
        "## Ei thîm ei hun",
        "Wedi buddugoliaeth ddwbl 2008 chwiliodd am ffyrdd newydd o ddal i rasio ar ei gorau. Yn 2009 sefydlodd ei thîm ei hun, "
        "Vision1 Racing, “i gadw pethau’n ddiddorol” ac i fwrw ymlaen â’i gyrfa. Pan ddaeth hwnnw i ben ymunodd â’r tîm "
        "Eidalaidd MCipollini-Giordana, ac yn 2012 rasiodd dros Brydain yn ei thrydydd Gemau Olympaidd, yn Llundain.[[cite:f20c-bbc-cooke-retire]]",
        "## Rasio’n lân",
        "Pan ymddeolodd ym mis Ionawr 2013 dywedodd: “Enillais bob ras, a mwy nag y breuddwydiais y gallwn ei ennill.” Soniodd "
        "hefyd am rywbeth a gadwodd ar hyd ei hoes. Yn ei Tour de France cyntaf, yn bedair ar bymtheg oed, wrth i’w nerth ei "
        "gadael yn ystod y ras, fe’i gwahoddwyd i fan y tîm a gofyn iddi pa ‘foddion’ yr hoffai eu cymryd. “Dywedais y gwnawn "
        "fy ngorau nes y byddai’n rhaid imi adael y ras, ond nad oeddwn yn cymryd dim.”[[cite:f20c-bbc-cooke-retire]]",
        "“Rwy’n falch iawn imi fod yn driw i mi fy hun a gosod fy egwyddorion uwchlaw’r angen i ennill,” meddai. “Rwyf wedi rasio’n "
        "lân drwy gydol fy ngyrfa.” Arhosodd yn driw, yn ei geiriau ei hun, “i’r ferch ddeuddeg oed sydd y tu mewn imi”.[[cite:f20c-bbc-cooke-retire]]",
        "Galwodd Brian Cookson, llywydd British Cycling, ei buddugoliaeth yn Beijing yn un o oriau gorau’r gamp ym Mhrydain. "
        "“Does dim amheuaeth bod Nicole wedi bod yn rym arloesol ym myd seiclo merched dros y degawd diwethaf,” meddai. "
        "“Ysbrydolodd lawer o bobl ifanc i ddechrau ar ein camp.”[[cite:f20c-bbc-cooke-retire]]",
        "## Llais dros chwaraeon merched",
        "Wedi iddi adael y rasio, siaradodd Nicole dros y merched a ddeuai ar ei hôl. Yn 2014 galwodd ar y BBC i roi’r un sylw i "
        "chwaraeon merched ag i chwaraeon dynion. “Mae prinder amlwg iawn o esiamplau benywaidd, a hynny am eu bod yn "
        "anweledig,” meddai. “Mae llawer o athletwyr benywaidd yn cyflawni pethau mawr, ond does dim esiamplau i anelu atynt fel "
        "sydd ar ochr y dynion.”[[cite:f20c-bbc-cooke-coverage]]",
        "Ar yr un pryd yr oedd ei hen ysgol, Brynteg ym Mhen-y-bont ar Ogwr, yr ysgol y rasiai ei thad iddi bob bore gynt, yn "
        "cynnal ei “rhaglen grym y merched” ei hun i gadw merched yn y byd chwaraeon. Yr oedd Nicole ei hun yn astudio am MBA "
        "ym Mhrifysgol Caerdydd ac yn ysgrifennu hanes ei bywyd.[[cite:f20c-bbc-cooke-coverage]]",
        "Enwyd y llyfr hwnnw, The Breakaway, yn llyfr seiclo’r flwyddyn Sweetspot yn ogystal â llyfr chwaraeon y flwyddyn The "
        "Sunday Times, ac fe’i rhoddwyd ar restr fer gwobr William Hill a’r British Sports Book Awards. Yr oedd y ferch o’r Wig a "
        "freuddwydiodd am y Tour de France wedi dod yn bencampwraig y byd, ac yn bencampwraig dros y rhai a ddeuai ar ei hôl.[[cite:f20c-wshof-cooke]]",
    ],
)

# ================================================================ battles/edwin-ab-einions-raid
BRUT_ITHEL = ("Brut y Tywysogion, ed. and trans. John Williams ab Ithel (Rolls Series), 1860",
              "Brut y Tywysogion, gol. a chyf. John Williams ab Ithel (Cyfres y Rolls), 1860")
_c("f20c-brut-980s", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, the years 981 to 998 in the chronicle’s reckoning", BRUT_ITHEL,
   ("Under 981 Godfrey son of Harold laid waste Dyfed and Menevia; under 987 the Pagans laid waste Llanbadarn, Menevia, "
    "Llanilltud, Llancarfan and Llandudoch; under 988 Maredudd paid the black Pagans a tribute of a penny for each person, "
    "and there was a great death through famine; under 993 there was a great famine in Maredudd’s land and a battle near "
    "Llangwm in which Tewdwr son of Einion was slain; under 998 Menevia was laid waste, Bishop Morgeneu was killed, and "
    "Maredudd, ‘the most celebrated king of the Britons’, died.",
    "Dan 981 diffeithiodd Godfrey fab Harold Ddyfed a Mynyw; dan 987 diffeithiodd y Paganiaid Lanbadarn, Mynyw, Llanilltud, "
    "Llancarfan a Llandudoch; dan 988 talodd Maredudd i’r Paganiaid duon deyrnged o geiniog am bob person, a bu marwolaeth "
    "fawr o newyn; dan 993 bu newyn mawr yng nghyfoeth Maredudd a brwydr ger Llangwm y lladdwyd Tewdwr fab Einion ynddi; dan "
    "998 diboblwyd Mynyw, lladdwyd yr Esgob Morgeneu, a bu farw Maredudd, ‘y clodforusaf frenin y Brytaniaid’."),
   "https://archive.org/details/brutytywysogiono00cara")
_c("f20c-lloyd1-maredudd", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, chapter X, pp. 345–348 (the reign of Maredudd ab Owain and after)", LLOYD,
   ("Lloyd says that in the thirteen years of his rule (986–999) Maredudd held both north and south Wales, stood boldly "
    "against the English and the Norse, raided Maes Hyfaidd and redeemed the captives of the sea-rovers with a large ransom; "
    "that on his death his work was undone, Cynan ap Hywel winning Gwynedd; and that men outside the direct line of Rhodri, "
    "Aeddan ap Blegywryd, Llywelyn ap Seisyll (who married Maredudd’s daughter Angharad) and Rhydderch ab Iestyn, king of "
    "the south from 1023 to 1033, then seized royal power.",
    "Dywed Lloyd i Faredudd, yn nhair blynedd ar ddeg ei deyrnasiad (986–999), ddal gogledd a de Cymru, sefyll yn hy yn "
    "erbyn y Saeson a’r Llychlynwyr, anrheithio Maes Hyfaidd a phrynu’n ôl gaethion y môr-ladron â phridwerth mawr; i’w waith "
    "gael ei ddadwneud ar ei farw, Cynan ap Hywel yn ennill Gwynedd; ac i wŷr y tu allan i linach uniongyrchol Rhodri, Aeddan "
    "ap Blegywryd, Llywelyn ap Seisyll (a briododd Angharad ferch Maredudd) a Rhydderch ab Iestyn, brenin y de o 1023 hyd "
    "1033, gipio’r frenhiniaeth wedyn."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")
_c("f20c-wcd-einion", ("Bartrum", "Bartrum"),
   "A Welsh Classical Dictionary, entry Einion ab Owain ap Hywel Dda (d. 984)",
   ("Peter C. Bartrum, A Welsh Classical Dictionary, National Library of Wales, 1993",
    "Peter C. Bartrum, A Welsh Classical Dictionary, Llyfrgell Genedlaethol Cymru, 1993"),
   ("Bartrum names Einion as father of Edwin, Tewdwr and Cadell, perhaps also of Gronwy, father of Edwin of Tegeingl, and of "
    "Gwenllian, wife of Elystan Glodrydd.",
    "Mae Bartrum yn enwi Einion yn dad Edwin, Tewdwr a Chadell, efallai hefyd Gronwy, tad Edwin o Degeingl, a Gwenllian, "
    "gwraig Elystan Glodrydd."),
   "https://archive.org/details/a-welsh-classical-dictionary-people-in-history-and-legend-up-to-about-a.-d.-1000")

ADD["battle:edwin992"] = dict(
    en=[
        "## Menevia Three Times",
        "The chronicle says that Edwin and his ally laid waste Menevia ‘a third time’, and the Brut keeps a record of the raids "
        "before. Menevia is St Davids, the church of Dewi Sant. Under the year 981 it says that Godfrey, son of Harold, laid waste Dyfed and Menevia. Under 987 it says that "
        "the Pagans laid waste Llanbadarn, Menevia, Llanilltud, Llancarfan and Llandudoch, the great churches of the south one "
        "after another.[[cite:f20c-brut-980s]]",
        "Nor was Edwin’s raid the last. Under the year 998 the Brut records that Menevia was laid waste by the Pagans and that "
        "Bishop Morgeneu was killed by them, in the same year that Maredudd, ‘the most celebrated king of the Britons’, died.[[cite:f20c-brut-980s]]",
        "## A Penny for Every Person",
        "Maredudd’s reign was full of such raids, and he met them with a cool head. Under 988 the Brut says that he paid the "
        "black Pagans a tribute of a penny for each person, in a year when a great death came on the people through famine. "
        "Lloyd saw in this an alert and resourceful king, who won back the captives of the sea-rovers by paying a large ransom.[[cite:f20c-brut-980s]][[cite:f20c-lloyd1-maredudd]]",
        "Lloyd wrote that in the thirteen years of his rule Maredudd kept his hold over both north and south Wales and stood "
        "boldly against the English and the Norse alike. He led a raid into Maes Hyfaidd, the plain about Radnor, and for his "
        "times he was a man of mark, well worthy of the title the Bruts gave him.[[cite:f20c-lloyd1-maredudd]]",
        "## Edwin’s Brothers and Sister",
        "Edwin was one of a large family. Bartrum names the children of Einion ab Owain as Edwin, Tewdwr and Cadell, perhaps "
        "also Goronwy, the father of Edwin of Tegeingl, and a daughter, Gwenllian, who married Elystan Glodrydd.[[cite:f20c-wcd-einion]]",
        "Tewdwr ab Einion fell not long after Edwin’s raid. Under 993 the Brut tells of a great famine in Maredudd’s land, and "
        "of a battle near Llangwm between Maredudd and the sons of Meurig, in which the sons of Meurig won and Tewdwr, son of "
        "Einion, was slain.[[cite:f20c-brut-980s]]",
        "## After Maredudd",
        "When Maredudd died, Lloyd wrote, his work was wholly undone. Gwynedd went back to the line of Idwal in the person of "
        "Cynan ap Hywel, who ruled there for six years, and a veil fell over the history of Deheubarth. Men outside the direct line of Rhodri the Great now "
        "won the crown: Aeddan ap Blegywryd; then Llywelyn ap Seisyll, who strengthened his place by marrying Maredudd’s "
        "daughter Angharad; and Rhydderch ab Iestyn, king of the south from 1023 to 1033.[[cite:f20c-lloyd1-maredudd]]",
        "Llywelyn ap Seisyll overthrew Aeddan, and at Abergwili in 1022 he beat Rhain, an Irishman who claimed to be a son of Maredudd. His time at the head of Wales was short, for he died in 1023, but Lloyd says it was long remembered by his people.[[cite:f20c-lloyd1-maredudd]]",
        "So it was only after Rhydderch that the sons of Edwin came into their own, as this page tells. The house of Einion, which "
        "had stood against Maredudd in 992, in the end carried the line of Hywel Dda forward in the south.[[cite:f20c-lloyd1-maredudd]][[cite:f20c-wcd-einion]]",
    ],
    cy=[
        "## Mynyw deirgwaith",
        "Dywed y cronicl i Edwin a’i gynghreiriad ddiffeithio Mynyw am y drydedd waith, ac mae’r Brut yn cadw cof am yr "
        "ymosodiadau cyn hynny. Tyddewi yw Mynyw, eglwys Dewi Sant. Dan y flwyddyn 981 mae’n adrodd i Godfrey, fab Harold, ddiffeithio Dyfed a Mynyw. Dan 987 dywed "
        "i’r Paganiaid ddiffeithio Llanbadarn, Mynyw, Llanilltud, Llancarfan a Llandudoch, eglwysi mawr y de y naill ar ôl y "
        "llall.[[cite:f20c-brut-980s]]",
        "Ac nid ymosodiad Edwin oedd yr olaf. Dan y flwyddyn 998 mae’r Brut yn cofnodi i Fynyw gael ei diboblogi gan y "
        "Paganiaid ac i’r Esgob Morgeneu gael ei ladd ganddynt, yn yr un flwyddyn ag y bu farw Maredudd, ‘y clotuorussaf vrenhin "
        "y Brytanyeit’ yng ngeiriau’r Llyfr Coch.[[cite:f20c-brut-980s]]",
        "## Ceiniog am bob person",
        "Yr oedd teyrnasiad Maredudd yn llawn o ymosodiadau o’r fath, ac fe’u hwynebodd â phen oer. Dan 988 dywed y Brut iddo "
        "dalu i’r Paganiaid duon deyrnged o geiniog am bob person, mewn blwyddyn pan ddaeth marwolaeth fawr ar y bobl drwy "
        "newyn. Gwelodd Lloyd yn hyn frenin effro a dyfeisgar, a enillodd yn ôl gaethion y môr-ladron drwy dalu pridwerth "
        "mawr.[[cite:f20c-brut-980s]][[cite:f20c-lloyd1-maredudd]]",
        "Ysgrifennodd Lloyd i Faredudd, yn nhair blynedd ar ddeg ei deyrnasiad, ddal ei afael ar ogledd a de Cymru a sefyll yn "
        "hy yn erbyn y Saeson a’r Llychlynwyr fel ei gilydd. Arweiniodd gyrch i Faes Hyfaidd, y gwastadedd o gwmpas Maesyfed, "
        "ac yn ei oes yr oedd yn ŵr o bwys, yn llwyr deilwng o’r teitl a roddodd y Brutiau iddo.[[cite:f20c-lloyd1-maredudd]]",
        "## Brodyr a chwaer Edwin",
        "Un o deulu mawr oedd Edwin. Mae Bartrum yn enwi plant Einion ab Owain yn Edwin, Tewdwr a Chadell, efallai Gronwy "
        "hefyd, tad Edwin o Degeingl, a merch, Gwenllian, a briododd Elystan Glodrydd.[[cite:f20c-wcd-einion]]",
        "Syrthiodd Tewdwr ab Einion yn fuan wedi cyrch Edwin. Dan 993 mae’r Brut yn sôn am newyn mawr yng nghyfoeth Maredudd, "
        "ac am frwydr ger Llangwm rhwng Maredudd a meibion Meurig, lle gorfu meibion Meurig ac y lladdwyd Tewdwr, fab "
        "Einion.[[cite:f20c-brut-980s]]",
        "## Wedi Maredudd",
        "Pan fu farw Maredudd, ysgrifennodd Lloyd, dadwnaed ei waith yn llwyr. Aeth Gwynedd yn ôl at linach Idwal ym mherson "
        "Cynan ap Hywel, a fu’n teyrnasu yno am chwe blynedd, a disgynnodd llen dros hanes Deheubarth. Enillwyd y goron yn awr gan wŷr y tu allan i linach "
        "uniongyrchol Rhodri Fawr: Aeddan ap Blegywryd; yna Llywelyn ap Seisyll, a gryfhaodd ei le drwy briodi Angharad ferch "
        "Maredudd; a Rhydderch ab Iestyn, brenin y de o 1023 hyd 1033.[[cite:f20c-lloyd1-maredudd]]",
        "Trechodd Llywelyn ap Seisyll Aeddan, ac yn Abergwili yn 1022 gorchfygodd Rain, Gwyddel a honnai ei fod yn fab i Faredudd. Byr fu ei gyfnod ar flaen Cymru, oherwydd bu farw yn 1023, ond dywed Lloyd i’w bobl ei gofio’n hir.[[cite:f20c-lloyd1-maredudd]]",
        "Felly dim ond wedi Rhydderch y daeth meibion Edwin i’w hetifeddiaeth, fel y mae’r dudalen hon yn adrodd. Tŷ Einion, a safodd yn "
        "erbyn Maredudd yn 992, a gariodd linach Hywel Dda ymlaen yn y de yn y diwedd.[[cite:f20c-lloyd1-maredudd]][[cite:f20c-wcd-einion]]",
    ],
)

# ================================================================ battles/gheluvelt
_c("f20c-nam-rees", ("National Army Museum", "Amgueddfa Genedlaethol y Fyddin"),
   "Captain Hubert Rees, Soldiers’ Stories, WW1", ("National Army Museum, London", "Amgueddfa Genedlaethol y Fyddin, Llundain"),
   ("Rees’s own account, from Marden’s History of the Welch Regiment (1932): after the 2nd Welsh were broken he stayed with "
    "the 54th Battery RFA, gathered stragglers, set about 25 men in a firing line across a turnip field, saw Lieutenant "
    "Blewitt duel with a German field gun, and at about 5 pm took command of the 1st Queen’s too, some 60 men in all where "
    "the two battalions had been about 1,200 that morning; Lieutenant Hewitt, cut off with 24 men, marched them through the "
    "Germans in the dark. The page also gives the Race to the Sea, Rees’s DSO at Langemarck on 23 October 1914 and his life "
    "(born at the vicarage in Conwy, 1882; captured in May 1918; retired 1922; died 1948).",
    "Hanes Rees ei hun, o History of the Welch Regiment gan Marden (1932): wedi i’r 2il Gymreig gael eu chwalu arhosodd "
    "gyda’r 54fed Batri RFA, casglodd grwydriaid, gosododd tua 25 o ddynion yn llinell danio ar draws cae maip, gwelodd yr "
    "Is-gapten Blewitt yn ymryson â gwn maes Almaenig, a thua 5 y prynhawn cymerodd y 1af Queen’s dan ei ofal hefyd, tua 60 "
    "o ddynion i gyd lle bu’r ddau fataliwn tua 1,200 y bore hwnnw; arweiniodd yr Is-gapten Hewitt, wedi’i dorri i ffwrdd gyda "
    "24 o ddynion, hwy drwy’r Almaenwyr yn y tywyllwch. Mae’r dudalen hefyd yn rhoi’r Ras i’r Môr, DSO Rees yn Langemarck ar "
    "23 Hydref 1914 a hanes ei fywyd (ganed yn ficerdy Conwy, 1882; daliwyd ym Mai 1918; ymddeolodd 1922; bu farw 1948)."),
   "https://ww1.nam.ac.uk/?p=1043")
_c("f20c-wfa-gheluvelt", ("Western Front Association", "Western Front Association"),
   "The 2nd Battalion Worcestershire Regiment at Gheluvelt", ("Western Front Association, October 2024", "Western Front Association, Hydref 2024"),
   ("On the morning of 31 October Brigadier-General FitzClarence rode out to Gheluvelt, saw that the British line would be "
    "completely broken unless steps were taken at once, and sent in the 2nd Worcestershire; the 1st South Wales Borderers’ "
    "memorial stands in Gheluvelt, near the mound of the old windmill.",
    "Fore 31 Hydref marchogodd y Brigadydd-Gadfridog FitzClarence allan i Gheluvelt, gwelodd y câi’r llinell Brydeinig ei "
    "thorri’n llwyr oni weithredid ar unwaith, ac anfonodd yr 2il Swydd Gaerwrangon i mewn; mae cofeb y 1af Gyffinwyr De "
    "Cymru yn sefyll yn Gheluvelt, ger twmpath yr hen felin wynt."),
   "https://www.westernfrontassociation.com/world-war-i-articles/2024/october/the-2nd-battalion-worcestershire-regiment-at-gheluvelt/")

ADD["battle:gheluvelt1914"] = dict(
    en=[
        "## From the Aisne to Ypres",
        "The two Welsh battalions came to Gheluvelt after months of hard fighting. When the Germans were beaten on the Marne in "
        "September 1914 they dug in on the high ground above the Aisne, and both sides then tried to outflank each other further "
        "and further north, in what is often called the Race to the Sea. In October the British Expeditionary Force was moved "
        "from the Aisne to Ypres, and from 20 October to 22 November it helped to defeat a great German attempt to break through "
        "to the Channel ports.[[cite:f20c-nam-rees]]",
        "Hubert Rees had been with the 2nd Welsh through it all, in the retreat from Mons, on the Marne and on the Aisne. At "
        "Langemarck on 23 October 1914, a week before Gheluvelt, he won the Distinguished Service Order for his part in beating "
        "off several German attacks.[[cite:f20c-nam-rees]]",
        "## The Afternoon by the Guns",
        "When the 2nd Welsh were broken on 31 October, Rees gathered the men he could. He reported to Major Peel of the 54th "
        "Battery, Royal Field Artillery, and stayed by the guns as their escort, collecting stragglers until he had forty or "
        "fifty men. At midday he saw a battalion advancing from the left rear under heavy shrapnel fire: it was the Worcesters, "
        "and he followed them into the fight.[[cite:f20c-nam-rees]]",
        "They had been sent by Brigadier-General FitzClarence, who had ridden out to Gheluvelt that morning and seen that, "
        "unless something was done at once, the British line would be completely broken.[[cite:f20c-wfa-gheluvelt]]",
        "Later, with only Captain Corder and about twenty-five men left of the Welsh, Rees spread them as a firing line across "
        "a turnip field in front of the guns. He asked the battery to fire on houses south of the Menin Road that were full of "
        "snipers, and that put a stop to the rifle fire. When the Germans seemed to be bringing a field gun up to the barricade "
        "in the middle of Gheluvelt, Lieutenant Blewitt of the battery manhandled an 18-pounder onto the road; the German gun "
        "fired first and missed, and Blewitt did not give it another chance.[[cite:f20c-nam-rees]]",
        "About five o’clock Rees was also given command of the 1st Queen’s, which was down to Lieutenant Lloyd and twenty-one "
        "men. His two battalions together came to some sixty men and two officers, when that morning, he reckoned, they could "
        "hardly have been fewer than 1,200.[[cite:f20c-nam-rees]]",
        "## Hewitt’s March in the Dark",
        "That night one more party came in. About eleven o’clock Lieutenant Hewitt, Sergeant Smedley and five men reported to "
        "Rees, the only survivors of the two platoons who had gone with Hewitt on 29 October. They had held trenches with the "
        "7th Division and beaten off every attack, until after dark on the 30th Hewitt found himself with twenty-four men cut off "
        "by the Germans. He made a bold choice: he formed his men up in fours and marched them through the Germans in the dark "
        "without being found out.[[cite:f20c-nam-rees]]",
        "## The Captain From Conwy",
        "Rees was born at the vicarage in Conwy in 1882, the only son of Canon Henry Rees, and had served in South Africa before "
        "the war. In 1915 he left the 2nd Welsh for the staff, and he went on to command brigades on the Somme, at Arras and in "
        "the German spring offensive of 1918, when he was taken prisoner. He retired from the army in 1922 and died in 1948.[[cite:f20c-nam-rees]]",
        "His account of the day keeps alive the memory of the Cymry who stood at Gheluvelt, the 2nd Welsh in the sunken lane "
        "and the 1st South Wales Borderers among the trees of the château grounds, where their memorial stands today.[[cite:f20c-nam-rees]][[cite:f20c-wfa-gheluvelt]]",
    ],
    cy=[
        "## O’r Aisne i Ypres",
        "Daeth y ddau fataliwn Cymreig i Gheluvelt wedi misoedd o ymladd caled. Pan drechwyd yr Almaenwyr ar y Marne ym Medi "
        "1914 ymsefydlasant ar y tir uchel uwchben yr Aisne, ac yna ceisiodd y ddwy ochr fynd heibio i ystlys ei gilydd ymhellach "
        "ac ymhellach i’r gogledd, yn yr hyn a elwir yn aml yn Ras i’r Môr. Ym mis Hydref symudwyd Byddin Alldeithiol Prydain o’r "
        "Aisne i Ypres, ac o 20 Hydref hyd 22 Tachwedd helpodd i drechu ymgais fawr gan yr Almaen i dorri drwodd at borthladdoedd "
        "y Sianel.[[cite:f20c-nam-rees]]",
        "Bu Hubert Rees gyda’r 2il Gymreig drwy’r cyfan, yn yr enciliad o Mons, ar y Marne ac ar yr Aisne. Yn Langemarck ar 23 "
        "Hydref 1914, wythnos cyn Gheluvelt, enillodd y Distinguished Service Order am ei ran yn gyrru’n ôl sawl ymosodiad "
        "Almaenig.[[cite:f20c-nam-rees]]",
        "## Y prynhawn wrth y gynnau",
        "Pan chwalwyd yr 2il Gymreig ar 31 Hydref, casglodd Rees y dynion a allai. Adroddodd wrth yr Uwchgapten Peel o’r 54fed "
        "Batri, y Magnelwyr Maes Brenhinol, ac arhosodd wrth y gynnau fel gosgordd iddynt, gan gasglu crwydriaid nes bod ganddo "
        "ddeugain neu hanner cant o ddynion. Ganol dydd gwelodd fataliwn yn symud ymlaen o’r chwith y tu ôl dan danio shrapnel "
        "trwm: y Worcesters oeddynt, a dilynodd hwy i’r frwydr.[[cite:f20c-nam-rees]]",
        "Fe’u hanfonwyd gan y Brigadydd-Gadfridog FitzClarence, a farchogodd allan i Gheluvelt y bore hwnnw a gweld, oni "
        "wneid rhywbeth ar unwaith, y câi’r llinell Brydeinig ei thorri’n llwyr.[[cite:f20c-wfa-gheluvelt]]",
        "Yn ddiweddarach, a dim ond y Capten Corder a rhyw bump ar hugain o ddynion ar ôl o’r Cymreig, gosododd Rees hwy’n "
        "llinell danio ar draws cae maip o flaen y gynnau. Gofynnodd i’r batri danio ar dai i’r de o Ffordd Menin a oedd yn llawn "
        "o saethwyr cudd, a rhoddodd hynny daw ar danio’r reifflau. Pan ymddangosai fod yr Almaenwyr yn dod â gwn maes at y "
        "barricêd yng nghanol Gheluvelt, llusgodd yr Is-gapten Blewitt o’r batri 18-pwys ar y ffordd â’i ddwylo; taniodd y gwn "
        "Almaenig gyntaf a methu, ac ni roddodd Blewitt gyfle arall iddo.[[cite:f20c-nam-rees]]",
        "Tua phump o’r gloch rhoddwyd i Rees hefyd ofal y 1af Queen’s, nad oedd ar ôl ohono ond yr Is-gapten Lloyd ac un ar "
        "hugain o ddynion. Rhyw drigain o ddynion a dau swyddog oedd ei ddau fataliwn gyda’i gilydd, pan na allent, yn ei farn "
        "ef, fod wedi bod yn llai na 1,200 y bore hwnnw.[[cite:f20c-nam-rees]]",
        "## Ymdaith Hewitt yn y tywyllwch",
        "Y noson honno daeth un fintai arall i mewn. Tua un ar ddeg o’r gloch adroddodd yr Is-gapten Hewitt, y Rhingyll Smedley "
        "a phump o ddynion wrth Rees, yr unig rai a oroesodd o’r ddwy blatŵn a aeth gyda Hewitt ar 29 Hydref. Buont yn dal "
        "ffosydd gyda’r 7fed Adran ac yn gyrru’n ôl bob ymosodiad, nes i Hewitt, wedi iddi dywyllu ar y 30ain, gael ei hun gyda "
        "phedwar ar hugain o ddynion wedi’u torri i ffwrdd gan yr Almaenwyr. Gwnaeth ddewis beiddgar: trefnodd ei ddynion yn "
        "bedwar a phedwar a’u harwain drwy’r Almaenwyr yn y tywyllwch heb gael eu darganfod.[[cite:f20c-nam-rees]]",
        "## Y capten o Gonwy",
        "Ganed Rees yn ficerdy Conwy yn 1882, unig fab y Canon Henry Rees, a bu’n gwasanaethu yn Ne Affrica cyn y rhyfel. Yn 1915 "
        "gadawodd yr 2il Gymreig am y staff, ac aeth ymlaen i arwain brigadau ar y Somme, yn Arras ac yn ymosodiad gwanwyn yr "
        "Almaen yn 1918, pan gymerwyd ef yn garcharor. Ymddeolodd o’r fyddin yn 1922 a bu farw yn 1948.[[cite:f20c-nam-rees]]",
        "Mae ei hanes am y dydd yn cadw’n fyw y cof am y Cymry a safodd yn Gheluvelt, yr 2il Gymreig yn y lôn bant a’r 1af "
        "Gyffinwyr De Cymru ymysg coed tiroedd y château, lle saif eu cofeb heddiw.[[cite:f20c-nam-rees]][[cite:f20c-wfa-gheluvelt]]",
    ],
)

# ================================================================ battles/the-fall-of-cadwgan-ab-owain
_c("f20c-lloyd1-glywysing", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. I, chapters VIII–X, pp. 274–276, 327 and 347–349 (Glywysing, Gwent and the court of Wessex)", LLOYD,
   ("Lloyd places the churches of Margam and Llanilltud Fawr in the cantref of Gorfynydd, between the Tawe and the Thaw, "
    "notes that Margam was first the name of a district, describes the wheel crosses of Margam and Llanilltud and the "
    "Llanilltud cross set up by ‘Houelt’ for the soul of his father ‘Res’, whom he takes for the Hywel ap Rhys of Asser; says "
    "Hywel ap Rhys and other southern kings put themselves under Alfred’s protection; lists the kings of Gwent from "
    "Arthfael ap Hywel to Edwin ap Gwriad; and says that Morgan the Aged, Owain ap Hywel Dda and Iago ab Idwal were at "
    "Edred’s court in 955, but that under Edgar no Welsh names appear in English royal charters.",
    "Mae Lloyd yn gosod eglwysi Margam a Llanilltud Fawr yng nghantref Gorfynydd, rhwng Tawe a Ddawan, yn nodi mai enw ardal "
    "oedd Margam gyntaf, yn disgrifio croesau olwyn Margam a Llanilltud a’r groes yn Llanilltud a gododd ‘Houelt’ er enaid ei "
    "dad ‘Res’, a gymer ef yn Hywel ap Rhys Asser; dywed i Hywel ap Rhys a brenhinoedd eraill y de eu gosod eu hunain dan "
    "nawdd Alffred; rhestra frenhinoedd Gwent o Arthfael ap Hywel hyd Edwin ap Gwriad; a dywed fod Morgan Hen, Owain ap Hywel "
    "Dda ac Iago ab Idwal yn llys Edred yn 955, ond nad yw enwau Cymreig yn ymddangos yn siarteri brenhinoedd Lloegr dan Edgar."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

ADD["battle:cadwgan951"] = dict(
    en=[
        "## His Grandfather’s Cross",
        "Cadwgan came of a house that had ruled the south-east for generations. His grandfather was Hywel ap Rhys, king of "
        "Glywysing, one of the southern kings named by Asser, the Welsh friend of King Alfred. Pressed by the Mercians and wary "
        "of the growing power of the sons of Rhodri Mawr, Hywel and the kings of Dyfed, Brycheiniog and Gwent all placed "
        "themselves under Alfred’s protection.[[cite:f20c-lloyd1-glywysing]]",
        "Lloyd believed that the same Hywel still speaks from a stone at Llanilltud Fawr: ‘In the name of God the Father and "
        "the Holy Spirit Houelt set up this cross for the soul of his father Res.’ The wheel crosses of Margam and Llanilltud, "
        "carved with fine plait-work, show that a school of skilled carvers in stone worked in that country in the ninth and "
        "tenth centuries.[[cite:f20c-lloyd1-glywysing]]",
        "That was Cadwgan’s own country. Margam, Lloyd says, was first the name of a district, probably a commote of Gorfynydd, "
        "the cantref that ran along the sea from the mouth of the Tawe to the mouth of the Thaw, with the old churches of Margam "
        "and Llanilltud Fawr within it.[[cite:f20c-lloyd1-glywysing]]",
        "## At the Court of the English Kings",
        "In Cadwgan’s lifetime and for some years after it, the Welsh kings were often found at the court of Wessex. Lloyd writes that the close ties between the "
        "Welsh princes and the West Saxon court in the time of Hywel Dda went on for some years after his death, and that there "
        "is evidence that in 955 three leading Welsh rulers, Morgan the Aged, Owain ap Hywel Dda and Iago ab Idwal, were at the "
        "court of King Edred.[[cite:f20c-lloyd1-glywysing]]",
        "When Edgar came to the throne the policy changed, and from then on no Welsh names are found among the witnesses to the "
        "charters of English kings. Lloyd could not say for certain why, but he thought that with no Hywel left to speak for "
        "peace and friendship with the English, the old way had little chance of lasting.[[cite:f20c-lloyd1-glywysing]]",
        "## Gwent Beside Morgannwg",
        "East of the Usk lay Gwent, a kingdom of its own. Lloyd says that Arthfael ap Hywel was king of Gwent in the time of "
        "Bishop Cyfeiliog of Llandaf, who died in 927, and was followed by his son Cadell, who died in 942. A new line then "
        "came in, with Noe ap Gwriad in 955 and his son Arthfael, and after them the sons of Elise, Rhodri and Gruffudd. So two kingdoms stood side by side in the south-east.[[cite:f20c-lloyd1-glywysing]]",
        "About 1020 they gave way to Edwin ap Gwriad, the last independent king of Gwent, who held it until Meurig ab Hywel of "
        "Morgannwg took it from him. All that time, west of the Usk, the house of Hywel ap Rhys kept a firm hold, and it was "
        "there that Cadwgan’s kin ruled on.[[cite:f20c-lloyd1-glywysing]]",
        "So when the annal remembers ‘Cadwgan son of Owain’, it remembers a king of the oldest royal line of the south-east, the "
        "grandson of the Hywel who, Lloyd believed, set up the cross at Llanilltud, and the lord of the land around Margam where its carvers "
        "worked.[[cite:f20c-lloyd1-glywysing]]",
    ],
    cy=[
        "## Croes ei dad-cu",
        "Hanai Cadwgan o dŷ a fu’n rheoli’r de-ddwyrain ers cenedlaethau. Ei dad-cu oedd Hywel ap Rhys, brenin Glywysing, un o "
        "frenhinoedd y de a enwir gan Asser, cyfaill Cymreig y Brenin Alffred. Dan bwysau’r Mersiaid, ac yn wyliadwrus o rym "
        "cynyddol meibion Rhodri Mawr, gosododd Hywel a brenhinoedd Dyfed, Brycheiniog a Gwent eu hunain dan nawdd Alffred.[[cite:f20c-lloyd1-glywysing]]",
        "Credai Lloyd fod yr un Hywel yn dal i lefaru o garreg yn Llanilltud Fawr: ‘Yn enw Duw Dad a’r Ysbryd Glân cododd Houelt "
        "y groes hon er enaid ei dad Res.’ Mae croesau olwyn Margam a Llanilltud, wedi’u cerfio â gwaith plethog cain, yn dangos "
        "bod ysgol o gerfwyr medrus mewn carreg yn gweithio yn y wlad honno yn y nawfed a’r ddegfed ganrif.[[cite:f20c-lloyd1-glywysing]]",
        "Gwlad Cadwgan ei hun oedd honno. Enw ardal oedd Margam gyntaf, medd Lloyd, cwmwd o Orfynydd mae’n debyg, y cantref a "
        "redai ar hyd y môr o aber Tawe hyd aber Ddawan, gydag hen eglwysi Margam a Llanilltud Fawr o’i fewn.[[cite:f20c-lloyd1-glywysing]]",
        "## Yn llys brenhinoedd Lloegr",
        "Yn ystod oes Cadwgan ac am rai blynyddoedd wedi hynny, ceid brenhinoedd Cymru’n aml yn llys Wessex. Ysgrifennodd Lloyd fod y cysylltiad agos rhwng "
        "tywysogion Cymru a llys y Sacsoniaid Gorllewinol yn amser Hywel Dda wedi parhau am rai blynyddoedd wedi’i farw, a bod "
        "tystiolaeth fod tri o brif reolwyr Cymru, Morgan Hen, Owain ap Hywel Dda ac Iago ab Idwal, yn llys y Brenin Edred yn 955.[[cite:f20c-lloyd1-glywysing]]",
        "Pan ddaeth Edgar i’r orsedd newidiodd y polisi, ac o hynny ymlaen ni cheir enwau Cymreig ymhlith tystion siarteri "
        "brenhinoedd Lloegr. Ni allai Lloyd ddweud i sicrwydd pam, ond tybiai, heb Hywel ar ôl i siarad dros heddwch a "
        "chyfeillgarwch â’r Saeson, mai bychan oedd gobaith yr hen ffordd i bara.[[cite:f20c-lloyd1-glywysing]]",
        "## Gwent wrth ochr Morgannwg",
        "I’r dwyrain o Wysg gorweddai Gwent, teyrnas ar ei phen ei hun. Dywed Lloyd mai Arthfael ap Hywel oedd brenin Gwent yn "
        "amser yr Esgob Cyfeiliog o Landaf, a fu farw yn 927, ac i’w fab Cadell, a fu farw yn 942, ei ddilyn. Yna daeth llinach "
        "newydd i mewn, gyda Noe ap Gwriad yn 955 a’i fab Arthfael, ac ar eu hôl feibion Elise, Rhodri a Gruffudd. Felly safai dwy deyrnas ochr yn ochr yn y de-ddwyrain.[[cite:f20c-lloyd1-glywysing]]",
        "Tua 1020 ildiasant i Edwin ap Gwriad, brenin annibynnol olaf Gwent, a’i daliodd nes i Feurig ab Hywel o Forgannwg ei "
        "chymryd oddi arno. Yr holl amser hwnnw, i’r gorllewin o Wysg, cadwodd tŷ Hywel ap Rhys afael gadarn, ac yno y parhaodd "
        "teulu Cadwgan i deyrnasu.[[cite:f20c-lloyd1-glywysing]]",
        "Felly pan fo’r cronicl yn cofio ‘Cadwgan fab Owain’, mae’n cofio brenin o linach frenhinol hynaf y de-ddwyrain, ŵyr i’r "
        "Hywel a gododd, yn ôl cred Lloyd, y groes yn Llanilltud, ac arglwydd y tir o gwmpas Margam lle gweithiai ei cherfwyr.[[cite:f20c-lloyd1-glywysing]]",
    ],
)

# ================================================================ people/ednyfed-fychan
_c("f20c-lloyd2-ednyfed", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. II, chapters XVIII–XX, pp. 684–685, 693–694, 705–707, 728 and 742–743 (Ednyfed Fychan and his sons)", LLOYD,
   ("Lloyd says Dafydd ap Llywelyn had the powerful support of Ednyfed Fychan, the bishop of St Asaph and Einion Fychan in "
    "1240, and that they were with him at Coleshill on 25 July 1240 when he granted a charter to Basingwerk as prince of North "
    "Wales; that a young son of Ednyfed was among the noble prisoners killed by the English in the war of 1245; that wise "
    "counsellors, perhaps including Ednyfed, persuaded Owain and Llywelyn to divide Gwynedd in 1246; that Goronwy ab Ednyfed "
    "succeeded as distain (Lloyd also judging that, had Dafydd lived, he might have won a decisive triumph), witnessed the great agreements of Llywelyn ap Gruffudd, led a Welsh host to Abergavenny with the "
    "princes of the south, and died on 17 October 1268, mourned as ‘the buttress of Gwynedd’; that Tudur followed him as "
    "‘steward of Wales’ and was chief adviser in 1277; that the sons of Ednyfed helped make a settlement with the bishop of "
    "Bangor in 1261; and that the greatness of Ednyfed cast a shade over Llywelyn’s lesser agents.",
    "Dywed Lloyd fod gan Ddafydd ap Llywelyn gefnogaeth gref Ednyfed Fychan, esgob Llanelwy ac Einion Fychan yn 1240, a’u bod "
    "gydag ef yng Nghwnsyllt ar 25 Gorffennaf 1240 pan roddodd siarter i Ddinas Basing fel tywysog Gogledd Cymru; fod mab ifanc "
    "i Ednyfed ymhlith y carcharorion bonheddig a laddwyd gan y Saeson yn rhyfel 1245; i gynghorwyr doeth, Ednyfed efallai yn "
    "eu plith, berswadio Owain a Llywelyn i rannu Gwynedd yn 1246; i Oronwy ab Ednyfed ei ddilyn yn ddistain (gan farnu hefyd y gallasai Dafydd, pe bai wedi byw, ennill buddugoliaeth bendant), tystio i "
    "gytundebau mawr Llywelyn ap Gruffudd, arwain llu Cymreig at y Fenni gyda thywysogion y de, a marw ar 17 Hydref 1268, a’i "
    "alaru fel ‘the buttress of Gwynedd’; i Dudur ei ddilyn fel ‘steward of Wales’ a bod yn brif gynghorydd yn 1277; i feibion "
    "Ednyfed helpu i wneud cytundeb ag esgob Bangor yn 1261; ac i fawredd Ednyfed fwrw cysgod dros gynorthwywyr llai Llywelyn."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

ADD["person:ednyfed-fychan"] = dict(
    en=[
        "## Standing by Dafydd",
        "When Llywelyn died in 1240, his old steward did not step aside. Lloyd writes that Dafydd’s first steps as prince were "
        "easily taken, so carefully had the way been prepared, and that he had the powerful support of Ednyfed Fychan, of the "
        "bishop of St Asaph and of Einion Fychan.[[cite:f20c-lloyd2-ednyfed]]",
        "On 25 July 1240, at Coleshill, Dafydd granted a charter to the abbey of Basingwerk as prince of North Wales, and the "
        "three were with him: the bishop of St Asaph, Ednyfed Fychan and Einion Fychan.[[cite:f20c-lloyd2-ednyfed]]",
        "The long war with Henry III that followed cost Ednyfed dear. In 1245, Lloyd records, the English put noble prisoners "
        "to death, and among them was a young son of Ednyfed Fychan. Yet in Lloyd’s view the crown had not won: Dafydd had "
        "overcome his early troubles, and had he lived there is no reason why he might not have achieved a decisive triumph.[[cite:f20c-lloyd2-ednyfed]]",
        "## A Last Service",
        "Dafydd died in 1246, and Gwynedd might have been torn between his nephews, Owain and Llywelyn, the sons of "
        "Gruffudd. Lloyd tells how wise counsellors, among whom Ednyfed Fychan may perhaps be counted, rendering his country a "
        "last service before his death, turned aside the coming conflict and persuaded the two young men to divide Gwynedd "
        "between them.[[cite:f20c-lloyd2-ednyfed]]",
        "## Goronwy, the Buttress of Gwynedd",
        "Ednyfed’s sons carried on his work for the next prince. Lloyd counted them among the trusty counsellors of Llywelyn ap "
        "Gruffudd. The elder, Goronwy, followed his father as distain of Gwynedd and was constantly at the prince’s side, "
        "witnessing the agreement with the Scots, the compact with Gruffudd ap Gwenwynwyn, the Treaty of Pipton and the Peace of "
        "Montgomery. In the years of war on the March he led a Welsh host, with the princes of the south, as far as "
        "Abergavenny.[[cite:f20c-lloyd2-ednyfed]]",
        "Goronwy died on 17 October 1268. The poets Bleddyn Fardd and Y Prydydd Bychan mourned him as ‘the buttress of Gwynedd’, "
        "Lloyd writes, the loss of whom made all men sad; in his English rendering of their lament, ‘Hard it is to learn to be "
        "without him.’[[cite:f20c-lloyd2-ednyfed]]",
        "## Tudur and the Honour of the Court",
        "His brother Tudur, no less busy in the prince’s service, followed him as ‘steward of Wales’, and he was Llywelyn’s chief "
        "adviser in the stormy year 1277. In 1261 the sons of Ednyfed, with the bishop of St Asaph and others, helped to make a "
        "settlement in the long dispute between Llywelyn and the bishop of Bangor over the bounds of the prince’s and the "
        "bishop’s rights.[[cite:f20c-lloyd2-ednyfed]]",
        "Both Goronwy and Tudur, Lloyd wrote, worthily upheld the traditions of their office, which made them guardians of the "
        "dignity of the court when their lord was away.[[cite:f20c-lloyd2-ednyfed]]",
        "So the house of Ednyfed served three princes of Gwynedd in turn. Lloyd said that the greatness of Ednyfed cast a shade "
        "over all the lesser agents of Llywelyn the Great, and that from him sprang, by direct male descent, the House of Tudor, "
        "so that his stock might fairly have used the proud motto ‘Not we from kings, but kings from us’.[[cite:f20c-lloyd2-ednyfed]]",
    ],
    cy=[
        "## Sefyll gyda Dafydd",
        "Pan fu farw Llywelyn yn 1240, ni chamodd ei hen ddistain o’r neilltu. Ysgrifennodd Lloyd mai hawdd oedd camau cyntaf "
        "Dafydd fel tywysog, mor ofalus y paratowyd y ffordd, a bod ganddo gefnogaeth gref Ednyfed Fychan, esgob Llanelwy ac "
        "Einion Fychan.[[cite:f20c-lloyd2-ednyfed]]",
        "Ar 25 Gorffennaf 1240, yng Nghwnsyllt, rhoddodd Dafydd siarter i abaty Dinas Basing fel tywysog Gogledd Cymru, ac yr "
        "oedd y tri gydag ef: esgob Llanelwy, Ednyfed Fychan ac Einion Fychan.[[cite:f20c-lloyd2-ednyfed]]",
        "Costiodd y rhyfel hir â Harri III a ddilynodd yn ddrud i Ednyfed. Yn 1245, medd Lloyd, rhoddodd y Saeson garcharorion "
        "bonheddig i farwolaeth, ac yn eu plith yr oedd mab ifanc i Ednyfed Fychan. Ac eto, ym marn Lloyd, nid oedd y goron wedi ennill: yr oedd Dafydd "
        "wedi goresgyn ei anawsterau cynnar, a phe bai wedi byw nid oes reswm na allasai fod wedi ennill buddugoliaeth bendant.[[cite:f20c-lloyd2-ednyfed]]",
        "## Gwasanaeth olaf",
        "Bu farw Dafydd yn 1246, a gallasai Gwynedd fod wedi’i rhwygo rhwng ei neiaint, Owain a Llywelyn, meibion "
        "Gruffudd. Mae Lloyd yn adrodd sut y gwnaeth cynghorwyr doeth, a gellir efallai gyfrif Ednyfed Fychan yn eu plith, gan "
        "roi gwasanaeth olaf i’w wlad cyn ei farw, droi’r gwrthdaro a oedd ar ddod o’r neilltu a pherswadio’r ddau ŵr ifanc i "
        "rannu Gwynedd rhyngddynt.[[cite:f20c-lloyd2-ednyfed]]",
        "## Goronwy, colofn Gwynedd",
        "Parhaodd meibion Ednyfed ei waith dros y tywysog nesaf. Cyfrifai Lloyd hwy ymhlith cynghorwyr ffyddlon Llywelyn ap "
        "Gruffudd. Dilynodd yr hynaf, Goronwy, ei dad yn ddistain Gwynedd a bu’n gyson wrth ochr y tywysog, yn dyst i’r cytundeb "
        "â’r Albanwyr, i’r cyfamod â Gruffudd ap Gwenwynwyn, i Gytundeb Pipton ac i Heddwch Trefaldwyn. Ym mlynyddoedd y rhyfel "
        "ar y Mers arweiniodd lu Cymreig, gyda thywysogion y de, cyn belled â’r Fenni.[[cite:f20c-lloyd2-ednyfed]]",
        "Bu farw Goronwy ar 17 Hydref 1268. Galarodd y beirdd Bleddyn Fardd a’r Prydydd Bychan amdano, medd Lloyd, a’i golled yn "
        "tristáu pawb; yn ei drosiad Saesneg ef o’u galarnad, Goronwy oedd ‘the buttress of Gwynedd’, a ‘Hard it is to learn to be "
        "without him.’[[cite:f20c-lloyd2-ednyfed]]",
        "## Tudur ac anrhydedd y llys",
        "Dilynodd ei frawd Tudur, a fu’r un mor brysur yng ngwasanaeth y tywysog, ef fel ‘distain Cymru’, ac ef oedd prif "
        "gynghorydd Llywelyn ym mlwyddyn stormus 1277. Yn 1261 helpodd meibion Ednyfed, gydag esgob Llanelwy ac eraill, i wneud "
        "cytundeb yn yr anghydfod hir rhwng Llywelyn ac esgob Bangor ynghylch terfynau hawliau’r tywysog a’r esgob.[[cite:f20c-lloyd2-ednyfed]]",
        "Cynhaliodd Goronwy a Thudur ill dau, ysgrifennodd Lloyd, draddodiadau eu swydd yn deilwng, swydd a’u gwnâi’n "
        "warcheidwaid urddas y llys pan fyddai eu harglwydd i ffwrdd.[[cite:f20c-lloyd2-ednyfed]]",
        "Felly gwasanaethodd tŷ Ednyfed dri o dywysogion Gwynedd yn eu tro. Dywedodd Lloyd i fawredd Ednyfed fwrw cysgod dros "
        "holl gynorthwywyr llai Llywelyn Fawr, ac mai ohono ef, yn uniongyrchol drwy linach y tadau, y tarddodd Tŷ Tudur, fel y "
        "gallasai ei hil arddel yn deg yr arwyddair balch ‘Nid ni o frenhinoedd, ond brenhinoedd ohonom ni’.[[cite:f20c-lloyd2-ednyfed]]",
    ],
)

# ================================================================ people/jonathan-roose
_c("f20c-parys-tl", ("Parys Mountain timeline", "Llinell amser Mynydd Parys"),
   "Time line of events at Parys Mountain", ("Parys Underground Group / Amlwch Industrial Heritage Trust", "Parys Underground Group / Ymddiriedolaeth Treftadaeth Ddiwydiannol Amlwch"),
   ("The timeline records that Amlwch was said in 1766 to have only six houses, that in 1794 it had grown from four or five "
    "houses to over 100, and that the 1801 census showed 4,877 inhabitants in 1,025 houses; that St Eleth’s church was built "
    "in 1800 with £4,000 from the Parys Mine Company; Pennant’s visit of 1778 (8,000 people depending on the mine; ore cut "
    "out like stone from a quarry) and his figures for 1784; Ibbetson’s painting of 1785 and John Warwick Smith’s; Roose as "
    "mining engineer in 1778; the first Parys penny of 1787; the death of Rowland Pugh in 1786; the sale of 1811 and James "
    "Treweek’s pumping machinery; and Roose’s death and a new plan of the mine in 1815.",
    "Mae’r llinell amser yn cofnodi y dywedid yn 1766 nad oedd yn Amlwch ond chwe thŷ, iddi dyfu erbyn 1794 o bedwar neu bum "
    "tŷ i dros 100, ac i gyfrifiad 1801 ddangos 4,877 o drigolion mewn 1,025 o dai; i eglwys Eleth gael ei chodi yn 1800 gyda "
    "£4,000 gan Gwmni Mwynglawdd Parys; ymweliad Pennant yn 1778 (8,000 o bobl yn dibynnu ar y gwaith; y mwyn yn cael ei dorri "
    "fel carreg o chwarel) a’i ffigurau ar gyfer 1784; paentiad Ibbetson yn 1785 a phaentiad John Warwick Smith; Roose yn "
    "beiriannydd mwyngloddio yn 1778; ceiniog gyntaf Parys yn 1787; marw Rowland Pugh yn 1786; gwerthiant 1811 a pheiriannau "
    "pwmpio James Treweek; a marw Roose a chynllun newydd o’r gwaith yn 1815."),
   "https://parysmountain.co.uk/time-line/")

ADD["person:jonathan-roose"] = dict(
    en=[
        "## Amlwch Grows Around the Mine",
        "The monument that Roose’s verse foretold was not only the pit, but the town beneath it. When his men found the Great "
        "Lode, Amlwch was a small place: in 1766, the Parys Mountain timeline records, it was said to have only six houses. By "
        "1794 an army officer at the port was told that it had grown from four or five houses to more than a hundred since the "
        "mines opened, and the census of 1801 counted 4,877 people in 1,025 houses.[[cite:f20c-parys-tl]]",
        "The mine paid for a new church as well. In 1800 St Eleth’s church at Amlwch was built with £4,000 from the Parys Mine "
        "Company, the parish church where Roose would one day lie.[[cite:f20c-parys-tl]]",
        "## Visitors at the Great Pit",
        "The mountain soon drew writers and painters. Thomas Pennant came in 1778 and reckoned that 8,000 people depended on the "
        "mine. ‘The ore is not got out in the common manner of mining,’ he wrote, ‘but is cut out of the bed in the same manner "
        "as stone is cut from a quarry.’ In 1784 he counted 1,500 at work, in an opencast hole 100 yards long, 40 yards wide and "
        "24 yards deep.[[cite:f20c-parys-tl]]",
        "In 1785 Ibbetson painted The Parys Copper Mine of Anglesey, showing two-man windlasses lowering men in buckets from "
        "platforms that jutted over the pit, and John Warwick Smith painted the same kind of scene that year, with the "
        "opencast even deeper.[[cite:f20c-parys-tl]]",
        "## Roose the Mining Engineer",
        "In 1778 the records name Roose as the mining engineer, and those were the mountain’s greatest years. In 1787 the first "
        "Parys pennies were minted, to pay the workers at the mine, and that year is generally agreed to have been the height "
        "of copper production on Mynydd Parys.[[cite:f20c-parys-tl]]",
        "The miner whose pick had first struck the lode was well remembered. Rowland Pugh kept his cottage free of rent and his "
        "yearly bottle of brandy from the Plas Newydd estate until he died in 1786, and the cottage then passed to his wife, who "
        "lived there until her death in 1791.[[cite:f20c-parys-tl]]",
        "## The Last Years",
        "Roose lived to see the mountain change hands again. In 1811 the Williams brothers, sons of Thomas Williams, sold their "
        "share in the Mona and Parys mines to the Earl of Uxbridge, who joined with the Vivians of Swansea. James Treweek was "
        "sent to run the mine, and he put up pumping machinery to carry the workings deeper.[[cite:f20c-parys-tl]]",
        "By then the open pit was vast. In 1809 Walter Davies wrote that some of the excavations were 300 feet deep, and the "
        "copper water of the mountain was still being turned into copper mud in the precipitation ponds: a ton of iron, he "
        "found, would bring down nineteen and a half hundredweight of copper mud.[[cite:f20c-parys-tl]]",
        "Jonathan Roose died in 1815, and in that same year a new plan of the Parys mine was drawn. The captain who had heard the "
        "miners’ first shout of joy in 1768 had seen the mountain become the greatest copper mine of its age, and the little "
        "village below it become a busy town.[[cite:f20c-parys-tl]]",
    ],
    cy=[
        "## Amlwch yn tyfu o gwmpas y gwaith",
        "Nid y pwll yn unig oedd y gofeb a ragwelodd pennill Roose, ond y dref oddi tano hefyd. Pan gafodd ei ddynion y Wythïen "
        "Fawr, lle bach oedd Amlwch: yn 1766, yn ôl llinell amser Mynydd Parys, dywedid nad oedd ynddi ond chwe thŷ. Erbyn 1794 "
        "dywedwyd wrth swyddog yn y fyddin yn y porthladd ei bod wedi tyfu o bedwar neu bum tŷ i fwy na chant ers agor y "
        "gweithfeydd, a chyfrifodd cyfrifiad 1801 4,877 o bobl mewn 1,025 o dai.[[cite:f20c-parys-tl]]",
        "Talodd y gwaith am eglwys newydd hefyd. Yn 1800 codwyd eglwys Eleth yn Amlwch gyda £4,000 gan Gwmni Mwynglawdd Parys, "
        "yr eglwys blwyf lle câi Roose ei gladdu ryw ddydd.[[cite:f20c-parys-tl]]",
        "## Ymwelwyr wrth y pwll mawr",
        "Cyn hir denodd y mynydd ysgrifenwyr ac arlunwyr. Daeth Thomas Pennant yno yn 1778 a barnu bod 8,000 o bobl yn dibynnu "
        "ar y gwaith. Ysgrifennodd nad mewn ffordd gyffredin mwyngloddio y ceid y mwyn, ond ei fod yn cael ei dorri o’r gwely "
        "yn union fel y torrir carreg o chwarel. Yn 1784 cyfrifodd 1,500 wrth eu gwaith, mewn twll agored 100 llath o hyd, 40 "
        "llath o led a 24 llath o ddyfnder.[[cite:f20c-parys-tl]]",
        "Yn 1785 paentiodd Ibbetson The Parys Copper Mine of Anglesey, yn dangos wilsiau dau ddyn yn gollwng dynion mewn bwcedi "
        "o lwyfannau a ymestynnai dros y pwll, a phaentiodd John Warwick Smith olygfa debyg yr un flwyddyn, gyda’r gwaith agored "
        "yn ddyfnach fyth.[[cite:f20c-parys-tl]]",
        "## Roose y peiriannydd",
        "Yn 1778 mae’r cofnodion yn enwi Roose yn beiriannydd y gwaith, a dyna flynyddoedd mawr y mynydd. Yn 1787 bathwyd y "
        "ceiniogau Parys cyntaf, i dalu’r gweithwyr yn y gwaith, a chytunir yn gyffredinol mai’r flwyddyn honno oedd anterth "
        "cynhyrchu copr ar Fynydd Parys.[[cite:f20c-parys-tl]]",
        "Nid anghofiwyd y mwynwr y trawodd ei gaib y wythïen gyntaf. Cadwodd Rowland Pugh ei fwthyn yn ddi-rent a’i botel "
        "flynyddol o frandi gan stad Plas Newydd nes iddo farw yn 1786, ac yna aeth y bwthyn i’w wraig, a fu’n byw yno hyd ei "
        "marw yn 1791.[[cite:f20c-parys-tl]]",
        "## Y blynyddoedd olaf",
        "Bu Roose fyw i weld y mynydd yn newid dwylo eto. Yn 1811 gwerthodd y brodyr Williams, meibion Thomas Williams, eu cyfran "
        "yng ngweithfeydd Mona a Pharys i Iarll Uxbridge, a ymunodd â’r Vivians o Abertawe. Anfonwyd James Treweek i redeg y "
        "gwaith, a chododd beiriannau pwmpio i fynd â’r gweithfeydd yn ddyfnach.[[cite:f20c-parys-tl]]",
        "Erbyn hynny yr oedd y pwll agored yn anferth. Yn 1809 ysgrifennodd Walter Davies fod rhai o’r cloddiadau’n 300 troedfedd "
        "o ddyfnder, ac yr oedd dŵr copr y mynydd yn dal i gael ei droi’n llaid copr yn y pyllau gwaddodi: byddai tunnell o haearn, "
        "meddai, yn tynnu i lawr bedwar canpwys ar bymtheg a hanner o laid copr.[[cite:f20c-parys-tl]]",
        "Bu farw Jonathan Roose yn 1815, ac yn yr un flwyddyn lluniwyd cynllun newydd o waith Parys. Yr oedd y capten a glywodd "
        "floedd lawen gyntaf y mwynwyr yn 1768 wedi gweld y mynydd yn troi’n waith copr mwyaf ei oes, a’r pentref bach oddi tano’n "
        "troi’n dref brysur.[[cite:f20c-parys-tl]]",
    ],
)

# ================================================================ events/seren-gomer
_c("f20c-dwb-gomer", ("DWB", "Y Bywgraffiadur"),
   "Harris, Joseph (Gomer, 1773–1825), Baptist minister and man of letters", DWB,
   ("Baptized at Llangloffan about 1792/3; published a hymnbook in 1793 and Casgliad o Hymnau in 1796; came to Back Street "
    "in 1801 and then spent four months at Bristol Academy; published Bwyall Grist yng Nghoed Anghrist (1804) when "
    "Arminianism and Unitarianism were causing dissension in Swansea; his Traethawd ar Briodol Dduwdod ein Harglwydd Iesu "
    "Grist (1816–17) won the approval of Trinitarians of almost every denomination; he worked zealously for the Welsh "
    "language and congregational singing; his Casgliad o Hymnau of 1821, with many of his own hymns, was sold in his own "
    "bookshop; he also published Y Beibl Dwy-ieithawg.",
    "Bedyddiwyd yn Llangloffan tua 1792/3; cyhoeddodd lyfr emynau yn 1793 a Chasgliad o Hymnau yn 1796; daeth i Back Street "
    "yn 1801 ac yna treuliodd bedwar mis yn Athrofa Bryste; cyhoeddodd Bwyall Grist yng Nghoed Anghrist (1804) pan oedd "
    "Arminiaeth ac Undodiaeth yn achosi ymrafael yn Abertawe; enillodd ei Draethawd ar Briodol Dduwdod ein Harglwydd Iesu "
    "Grist (1816–17) gymeradwyaeth Trindodwyr o bron bob enwad; gweithiodd yn selog dros yr iaith Gymraeg a chanu "
    "cynulleidfaol; gwerthwyd ei Gasgliad o Hymnau (1821), gyda llawer o’i emynau ei hun, yn ei siop lyfrau ei hun; cyhoeddodd "
    "hefyd Y Beibl Dwy-ieithawg."),
   "https://biography.wales/article/s-HARR-JOS-1773")
_c("f20c-gower-seren", ("Gower Hidden History", "Gower Hidden History"),
   "Religious revival helped inspire first Welsh language newspaper", ("Gower Hidden History, October 2016", "Gower Hidden History, Hydref 2016"),
   ("After Joseph Harris died in 1825 the paper was sold to the Carmarthen publisher David Evans and became a quarterly "
    "Baptist magazine, which continued until 1983; Lewis Valentine, its editor from 1951 to 1975, was a founder of Plaid "
    "Cymru; Harris’s congregation later divided into Mount Pleasant (1827) and Bethesda (1831); Capel Gomer, opened in 1891, "
    "was destroyed in February 1941, and its congregation later moved to Craddock Street.",
    "Wedi marw Joseph Harris yn 1825 gwerthwyd y papur i’r cyhoeddwr David Evans o Gaerfyrddin a daeth yn gylchgrawn "
    "chwarterol i’r Bedyddwyr, a barhaodd hyd 1983; yr oedd Lewis Valentine, ei olygydd o 1951 hyd 1975, yn un o sefydlwyr "
    "Plaid Cymru; rhannodd cynulleidfa Harris yn ddiweddarach yn Mount Pleasant (1827) a Bethesda (1831); dinistriwyd Capel "
    "Gomer, a agorwyd yn 1891, ym mis Chwefror 1941, a symudodd ei gynulleidfa wedyn i Craddock Street."),
   "https://gowerhiddenhistory.blogspot.com/2016/10/religious-revival-helped-inspire-first.html")

_c("f20c-dwb-valentine", ("DWB", "Y Bywgraffiadur"),
   "Valentine, Lewis Edward (1893–1986), Baptist minister, author and Welsh nationalist", DWB,
   ("Born at Llanddulas in 1893; served with the Royal Army Medical Corps and was badly gassed at Passchendaele on 23 October "
    "1917 while treating the wounded; his war diary became the recollections ‘Dyddiadur Milwr’, published in Seren Gomer in "
    "1969–72; first president of Plaid Genedlaethol Cymru, launched at Pwllheli in August 1925; editor of the Baptists’ "
    "national quarterly, Seren Gomer, from 1951 to 1975.",
    "Ganwyd yn Llanddulas yn 1893; gwasanaethodd gyda’r Corfflu Meddygol a chafodd ei nwyo’n ddrwg yn Passchendaele ar 23 "
    "Hydref 1917 wrth drin y clwyfedigion; troes ei ddyddiadur rhyfel yn atgofion ‘Dyddiadur Milwr’, a gyhoeddwyd yn Seren "
    "Gomer yn 1969–72; llywydd cyntaf Plaid Genedlaethol Cymru, a lansiwyd ym Mhwllheli ym mis Awst 1925; golygydd cylchgrawn "
    "chwarterol cenedlaethol y Bedyddwyr, Seren Gomer, o 1951 hyd 1975."),
   "https://biography.wales/article/s11-VALE-EDW-1893")

ADD["event:Seren Gomer"] = dict(
    en=[
        "## A Preacher of the Revival",
        "The man behind the paper was first of all a preacher. The Dictionary of Welsh Biography says that Joseph Harris was "
        "baptized at Llangloffan about 1792 or 1793, and that he kept alive the tradition of the revival preachers all his life. "
        "He had published a hymnbook by 1793, and in 1796 he followed it with a supplement, Casgliad o Hymnau.[[cite:f20c-dwb-gomer]]",
        "After he came to the Back Street chapel in Swansea in 1801 he went for four months to the Baptist academy at Bristol. "
        "Those were years of argument in the chapels of the town, with Arminian views stirring at Back Street and Unitarian ones "
        "in the Old Meeting House, and to answer them he published Bwyall Grist yng Nghoed Anghrist in 1804.[[cite:f20c-dwb-gomer]]",
        "Seren Gomer was only one part of his work for Cymraeg. The Dictionary says that he worked zealously for the Welsh "
        "language and for congregational singing. In 1821 he brought out another Casgliad o Hymnau, which held many hymns of "
        "his own, and sold it in his own bookshop.[[cite:f20c-dwb-gomer]]",
        "His Traethawd ar Briodol Dduwdod ein Harglwydd Iesu Grist, a treatise on the true divinity of Christ published in "
        "1816 and 1817, left its mark on the thinking of many people, and won the approval of Trinitarians of almost every "
        "denomination. He also published Y Beibl Dwy-ieithawg, a Bible in two languages.[[cite:f20c-dwb-gomer]]",
        "## After Gomer",
        "When Gomer died in 1825, his star did not go out with him. The paper was sold to David Evans, a publisher of Carmarthen, "
        "and it became a quarterly magazine of the Baptists, which went on until 1983.[[cite:f20c-gower-seren]]",
        "So it was carried on by the chapels for more than a century and a half, and in the twentieth century it was in the "
        "hands of men who had given their lives to Wales. Lewis Valentine, its editor from 1951 to 1975, was one of the founders "
        "of Plaid Cymru.[[cite:f20c-gower-seren]]",
        "## A Soldier’s Diary",
        "Valentine was the first president of Plaid Genedlaethol Cymru when it was launched at Pwllheli in August 1925, and the "
        "Dictionary of Welsh Biography calls Seren Gomer in his day the national quarterly of the Baptists. In its pages he told "
        "his own story of the First World War.[[cite:f20c-dwb-valentine]]",
        "He had served with the Royal Army Medical Corps in France, and on 23 October 1917, at Passchendaele, he breathed in "
        "poison gas while treating the wounded. He kept a diary through the war, and from it he wrote the recollections called "
        "‘Dyddiadur Milwr’, A Soldier’s Diary, which Seren Gomer published from 1969 to 1972.[[cite:f20c-dwb-valentine]]",
        "## The Chapels of Gomer’s Swansea",
        "Gomer’s own flock in Swansea grew with the town. His congregation later divided into two chapels, one English and one "
        "Welsh: Mount Pleasant, opened in 1827, and Bethesda, opened in 1831.[[cite:f20c-gower-seren]]",
        "Capel Gomer, opened in 1891 and named after him, was destroyed in February 1941, during the Second World War, and its "
        "congregation later moved to Craddock Street. The chapels he served, the hymns he wrote and the paper he founded all "
        "carried his name forward, and so did the star that first rose over Swansea on 1 January 1814.[[cite:f20c-gower-seren]]",
    ],
    cy=[
        "## Pregethwr y diwygiad",
        "Pregethwr yn anad dim oedd y gŵr y tu ôl i’r papur. Dywed y Bywgraffiadur i Joseph Harris gael ei fedyddio yn "
        "Llangloffan tua 1792 neu 1793, ac iddo gadw’n fyw draddodiad pregethwyr y diwygiad ar hyd ei oes. Yr oedd wedi cyhoeddi "
        "llyfr emynau erbyn 1793, ac yn 1796 dilynodd ef ag atodiad, Casgliad o Hymnau.[[cite:f20c-dwb-gomer]]",
        "Wedi iddo ddod i gapel Back Street yn Abertawe yn 1801 aeth am bedwar mis i athrofa’r Bedyddwyr ym Mryste. Blynyddoedd "
        "o ddadlau yng nghapeli’r dref oedd y rheini, gyda syniadau Arminaidd yn cyffroi yn Back Street ac Undodaidd yn yr Hen "
        "Dŷ Cwrdd, ac i’w hateb cyhoeddodd Bwyall Grist yng Nghoed Anghrist yn 1804.[[cite:f20c-dwb-gomer]]",
        "Dim ond un rhan o’i waith dros y Gymraeg oedd Seren Gomer. Dywed y Bywgraffiadur iddo weithio’n selog dros yr iaith "
        "Gymraeg a thros ganu cynulleidfaol. Yn 1821 cyhoeddodd Gasgliad o Hymnau arall, a oedd yn cynnwys llawer o’i emynau ei "
        "hun, a’i werthu yn ei siop lyfrau ei hun.[[cite:f20c-dwb-gomer]]",
        "Gadawodd ei Draethawd ar Briodol Dduwdod ein Harglwydd Iesu Grist, a gyhoeddwyd yn 1816 ac 1817, ei ôl ar feddwl llawer "
        "o bobl, ac enillodd gymeradwyaeth Trindodwyr o bron bob enwad. Cyhoeddodd hefyd Y Beibl Dwy-ieithawg, Beibl mewn dwy "
        "iaith.[[cite:f20c-dwb-gomer]]",
        "## Wedi Gomer",
        "Pan fu farw Gomer yn 1825, ni ddiffoddodd ei seren gydag ef. Gwerthwyd y papur i David Evans, cyhoeddwr o Gaerfyrddin, "
        "a daeth yn gylchgrawn chwarterol i’r Bedyddwyr, a barhaodd hyd 1983.[[cite:f20c-gower-seren]]",
        "Felly fe’i cynhaliwyd gan y capeli am fwy na chanrif a hanner, ac yn yr ugeinfed ganrif yr oedd yng ngofal gwŷr a roddodd "
        "eu bywydau i Gymru. Yr oedd Lewis Valentine, ei olygydd o 1951 hyd 1975, yn un o sefydlwyr Plaid Cymru.[[cite:f20c-gower-seren]]",
        "## Dyddiadur milwr",
        "Valentine oedd llywydd cyntaf Plaid Genedlaethol Cymru pan lansiwyd hi ym Mhwllheli ym mis Awst 1925, ac mae’r "
        "Bywgraffiadur yn galw Seren Gomer yn ei ddydd ef yn gylchgrawn chwarterol cenedlaethol y Bedyddwyr. Yn ei thudalennau "
        "adroddodd ei hanes ei hun yn y Rhyfel Byd Cyntaf.[[cite:f20c-dwb-valentine]]",
        "Bu’n gwasanaethu gyda’r Corfflu Meddygol yn Ffrainc, ac ar 23 Hydref 1917, yn Passchendaele, anadlodd nwy gwenwynig wrth "
        "drin y clwyfedigion. Cadwodd ddyddiadur drwy’r rhyfel, ac ohono ysgrifennodd yr atgofion a elwir ‘Dyddiadur Milwr’, a "
        "gyhoeddodd Seren Gomer o 1969 hyd 1972.[[cite:f20c-dwb-valentine]]",
        "## Capeli Abertawe Gomer",
        "Tyfodd praidd Gomer ei hun yn Abertawe gyda’r dref. Rhannodd ei gynulleidfa’n ddiweddarach yn ddau gapel, un Saesneg ac "
        "un Cymraeg: Mount Pleasant, a agorwyd yn 1827, a Bethesda, a agorwyd yn 1831.[[cite:f20c-gower-seren]]",
        "Dinistriwyd Capel Gomer, a agorwyd yn 1891 ac a enwyd ar ei ôl, ym mis Chwefror 1941, yn ystod yr Ail Ryfel Byd, a "
        "symudodd ei gynulleidfa wedyn i Craddock Street. Cariodd y capeli a wasanaethodd, yr emynau a ysgrifennodd a’r papur a "
        "sefydlodd ei enw ymlaen, ac felly hefyd y seren a gododd gyntaf dros Abertawe ar 1 Ionawr 1814.[[cite:f20c-gower-seren]]",
    ],
)

# ================================================================ battles/doiran
_c("f20c-oh-macedonia2", ("Official history", "Yr hanes swyddogol"),
   "History of the Great War: Military Operations, Macedonia, vol. II, chapters V, IX–X and XIII (pp. 88–90, 168–182, 223–225)",
   ("Cyril Falls, History of the Great War based on Official Documents: Military Operations, Macedonia, vol. II, 1935",
    "Cyril Falls, History of the Great War based on Official Documents: Military Operations, Macedonia, cyf. II, 1935"),
   ("The raid by a company of the 11th Royal Welch Fusiliers on O.2 on the night of 6 May 1918 (body-shields, a concrete "
    "pill-box blown up, 81 casualties, over half the party); the 7th South Wales Borderers’ raid on O.3 on 29 May before the "
    "Greek attack on the Skra di Legen; what was left of the 67th Brigade after 18 September; the brigades ‘reduced to "
    "shadows’ on the 19th and the 22nd Division’s losses of 165 officers and 3,155 other ranks in two days; the Croix de "
    "Guerre shared by the 12th Argylls, the 12th Cheshire and the 7th South Wales Borderers; and the 8th South Wales "
    "Borderers’ attempts on the Signal Allemand on 24–25 September under Lieutenant-Colonel R. C. Dobbs.",
    "Cyrch cwmni o’r 11eg Ffiwsilwyr Cymreig Brenhinol ar O.2 ar noson 6 Mai 1918 (tarianau corff, pilbocs concrit wedi’i "
    "chwythu, 81 o golledion, dros hanner y fintai); cyrch y 7fed Gyffinwyr De Cymru ar O.3 ar 29 Mai cyn ymosodiad y Groegiaid "
    "ar y Skra di Legen; yr hyn oedd ar ôl o’r 67ain Frigâd wedi 18 Medi; y brigadau ‘reduced to shadows’ ar y 19eg a "
    "cholledion yr 22ain Adran o 165 o swyddogion a 3,155 o filwyr mewn deuddydd; y Croix de Guerre a rannwyd gan yr 12fed "
    "Argylls, yr 12fed Swydd Gaer a’r 7fed Gyffinwyr De Cymru; ac ymdrechion yr 8fed Gyffinwyr De Cymru ar y Signal Allemand "
    "ar 24–25 Medi dan yr Is-gyrnol R. C. Dobbs."),
   "https://archive.org/details/military-operations-macedonia-vol-2")

ADD["battle:doiran1918"] = dict(
    en=[
        "## The Raids of the Spring",
        "September was the end of many hard months for the Welsh brigade on the hills west of Lake Dojran. On the night of "
        "6 May 1918 a company of the 11th Royal Welch Fusiliers raided the Bulgarian strongpoint known as O.2. Every device of "
        "trench warfare was used: curtains of fire from field guns, trench mortars and machine guns were laid round the post, "
        "and the raiders wore body-shields, which were found useful.[[cite:f20c-oh-macedonia2]]",
        "They reached their main objective, a large concrete pill-box, and blew it up with gun-cotton. But, as so often on that "
        "front, the losses were very heavy: eighty-one men, more than half the raiding party.[[cite:f20c-oh-macedonia2]]",
        "On the morning of 29 May the 7th South Wales Borderers raided O.3. It was one of the bombardments and raids that kept "
        "the enemy guessing before the Greek attack of 30 May on the Skra di Legen, where the islanders of the Archipelago "
        "Division swarmed up the mountain and took it.[[cite:f20c-oh-macedonia2]]",
        "## What Was Left of the Brigade",
        "After 18 September the official history counted what remained of the three Welsh battalions. The 11th Royal Welch "
        "Fusiliers came out of action with three officers and a hundred other ranks unwounded. The 11th Welsh had its commanding "
        "officer and forty men left, almost all of them signallers and runners. The 7th South Wales Borderers had one officer, "
        "slightly wounded, and fifty-five other ranks, and thirty of those later went to hospital with gas poisoning.[[cite:f20c-oh-macedonia2]]",
        "The attack was renewed the next day, but the 66th and 67th Brigades were, in the history’s words, ‘reduced to "
        "shadows’, fit only to hold the line through which fresh troops passed. In the two days the 22nd Division and the "
        "troops attached to it lost 165 officers and 3,155 other ranks, and more than one battalion lost over seventy per cent "
        "of the men who went into action.[[cite:f20c-oh-macedonia2]]",
        "## A Rare Honour, Shared by Three",
        "The Croix de Guerre given to the 7th South Wales Borderers as a battalion was, in the words of the official history, ‘a "
        "signal and, for British troops, a very rare distinction’. It was shared with only two other battalions for the fighting "
        "at Dojran: the 12th Cheshire of the 66th Brigade, who had attacked beside the Welsh on 18 September, and the 12th Argyll "
        "and Sutherland Highlanders.[[cite:f20c-oh-macedonia2]]",
        "## The 8th Borderers in the Pursuit",
        "When the Bulgarians fell back, the British followed them into the mountains, and another Welsh battalion, the 8th "
        "South Wales Borderers, was in the pursuit. Just before midnight on 24 September a party of fifty of them tried to seize "
        "the height called the Signal Allemand by surprise in the dark, but they were seen by the enemy and forced to return.[[cite:f20c-oh-macedonia2]]",
        "Next day Lieutenant-Colonel R. C. Dobbs of the Borderers led a column of six platoons of his own battalion and a company "
        "of the 9th King’s Own up the spur that carried the Greek–Serbian frontier. Finding that the enemy’s guns had the track "
        "marked, he left it and led his men through the scrub beside it, keeping to cover and dead ground, so that the shellfire "
        "did them almost no harm.[[cite:f20c-oh-macedonia2]]",
        "In the evening they came out on the rocky heights a few hundred yards short of the Signal Allemand. It was strongly "
        "held, and Dobbs, bitterly disappointed, judged his force too weak to take it alone; with the other column, he was sure, "
        "he could have done it, ‘the opportunity of a lifetime’. From the raids of spring to that last climb, the Cymry of the "
        "22nd Division gave everything at Doiran.[[cite:f20c-oh-macedonia2]]",
    ],
    cy=[
        "## Cyrchoedd y gwanwyn",
        "Diwedd misoedd lawer o galedi i’r frigâd Gymreig ar y bryniau i’r gorllewin o Lyn Dojran oedd mis Medi. Ar noson 6 Mai "
        "1918 ymosododd cwmni o’r 11eg Ffiwsilwyr Cymreig Brenhinol ar gadarnle Bwlgaraidd a elwid yn O.2. Defnyddiwyd pob dyfais "
        "o ryfela’r ffosydd: gosodwyd llenni o dân o ynnau maes, morterau ffos a gynnau peiriant o gwmpas y safle, a gwisgai’r "
        "ymosodwyr darianau corff, a gafwyd yn ddefnyddiol.[[cite:f20c-oh-macedonia2]]",
        "Cyrhaeddasant eu prif nod, pilbocs concrit mawr, a’i chwythu â gwn-gotwm. Ond, fel mor aml ar y ffrynt honno, yr oedd y "
        "colledion yn drwm iawn: 81 o ddynion, mwy na hanner y fintai.[[cite:f20c-oh-macedonia2]]",
        "Ar fore 29 Mai ymosododd y 7fed Gyffinwyr De Cymru ar O.3. Yr oedd yn un o’r peledu a’r cyrchoedd a gadwai’r gelyn i "
        "ddyfalu cyn ymosodiad y Groegiaid ar 30 Mai ar y Skra di Legen, lle heidiodd ynyswyr Adran yr Archipelago i fyny’r mynydd "
        "a’i gipio.[[cite:f20c-oh-macedonia2]]",
        "## Yr hyn oedd ar ôl o’r frigâd",
        "Wedi 18 Medi cyfrifodd yr hanes swyddogol yr hyn oedd ar ôl o’r tri bataliwn Cymreig. Daeth yr 11eg Ffiwsilwyr Cymreig "
        "Brenhinol o’r frwydr gyda thri swyddog a chant o filwyr heb eu clwyfo. Yr oedd gan yr 11eg Gymreig ei swyddog arweiniol "
        "a deugain o ddynion ar ôl, bron bob un yn signalwyr a negeswyr. Yr oedd gan y 7fed Gyffinwyr De Cymru un swyddog, wedi’i "
        "glwyfo’n ysgafn, a phymtheg a deugain o filwyr, ac aeth deg ar hugain o’r rheini i’r ysbyty wedyn wedi’u gwenwyno gan "
        "nwy.[[cite:f20c-oh-macedonia2]]",
        "Adnewyddwyd yr ymosodiad drannoeth, ond yr oedd y 66ain a’r 67ain Frigâd, yng ngeiriau’r hanes, wedi’u ‘reduced to "
        "shadows’, ac nid oeddynt yn ffit ond i ddal y llinell y pasiai milwyr ffres drwyddi. Yn y deuddydd collodd yr 22ain Adran "
        "a’r milwyr ynghlwm wrthi 165 o swyddogion a 3,155 o filwyr, a chollodd mwy nag un bataliwn dros saith deg y cant o’r "
        "dynion a aeth i’r frwydr.[[cite:f20c-oh-macedonia2]]",
        "## Anrhydedd prin, rhwng tri",
        "Yr oedd y Croix de Guerre a roddwyd i’r 7fed Gyffinwyr De Cymru fel bataliwn, yng ngeiriau’r hanes swyddogol, yn ‘a "
        "signal and, for British troops, a very rare distinction’. Fe’i rhannwyd â dau fataliwn arall yn unig am yr ymladd yn "
        "Dojran: yr 12fed Swydd Gaer o’r 66ain Frigâd, a ymosododd wrth ochr y Cymry ar 18 Medi, a’r 12fed Argyll and "
        "Sutherland Highlanders.[[cite:f20c-oh-macedonia2]]",
        "## Yr 8fed Gyffinwyr yn yr ymlid",
        "Pan giliodd y Bwlgariaid, dilynodd y Prydeinwyr hwy i’r mynyddoedd, ac yr oedd bataliwn Cymreig arall, yr 8fed "
        "Gyffinwyr De Cymru, yn yr ymlid. Ychydig cyn hanner nos ar 24 Medi ceisiodd hanner cant ohonynt gipio’r copa a elwid y "
        "Signal Allemand drwy syndod yn y tywyllwch, ond fe’u gwelwyd gan y gelyn a bu’n rhaid iddynt droi’n ôl.[[cite:f20c-oh-macedonia2]]",
        "Drannoeth arweiniodd yr Is-gyrnol R. C. Dobbs o’r Cyffinwyr golofn o chwe phlatŵn o’i fataliwn ei hun a chwmni o’r 9fed "
        "King’s Own i fyny’r esgair a gariai’r ffin rhwng Groeg a Serbia. Gan weld bod gynnau’r gelyn wedi anelu at y llwybr, "
        "gadawodd ef ac arwain ei ddynion drwy’r prysgwydd wrth ei ochr, gan gadw at gysgod a thir marw, fel na wnaeth y tân "
        "fawr ddim niwed iddynt.[[cite:f20c-oh-macedonia2]]",
        "Gyda’r nos daethant allan ar yr uchelderau creigiog ychydig gannoedd o lathenni’n brin o’r Signal Allemand. Yr oedd "
        "wedi’i ddal yn gryf, a barnodd Dobbs, yn siomedig iawn, fod ei lu’n rhy wan i’w gipio ar ei ben ei hun; gyda’r golofn "
        "arall, yr oedd yn sicr, gallasai fod wedi gwneud, ‘the opportunity of a lifetime’. O gyrchoedd y gwanwyn hyd y dringo "
        "olaf hwnnw, rhoddodd Cymry’r 22ain Adran y cyfan yn Doiran.[[cite:f20c-oh-macedonia2]]",
    ],
)

# ================================================================ people/ceinwen
_c("f20c-lewis-llangeinwen", ("Lewis 1849", "Lewis 1849"),
   "Llangeinor and Llangeinwen, in A Topographical Dictionary of Wales (Llangammarch – Llangennech)", LEWIS,
   ("Llangeinwen lies on the Menai opposite Caernarfon, with a ferry from Tal-y-foel; it takes its name from the dedication of "
    "its church to St Ceinwen, ‘a female who was distinguished for the sanctity of her life’; the church keeps a font "
    "‘remarkable for its purity of design’. The rivers Ogmore and Garw run through the parish of Llangeinor, which has one of "
    "the ancient court-houses ‘now generally called church-houses’.",
    "Mae Llangeinwen ar lan y Fenai gyferbyn â Chaernarfon, gyda fferi o Dal-y-foel; mae’n cymryd ei henw o gysegru ei "
    "heglwys i Santes Ceinwen, ‘a female who was distinguished for the sanctity of her life’; ceidw’r eglwys fedyddfaen "
    "‘remarkable for its purity of design’. Mae afonydd Ogwr a Garw yn rhedeg drwy blwyf Llangeinor, lle mae un o’r hen "
    "dai llys ‘now generally called church-houses’."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp24-36")
_c("f20c-cadw-llangeinwen", ("Cadw", "Cadw"),
   "Church of St Ceinwen, Llangeinwen (listed building 20553)", ("Cadw", "Cadw"),
   ("The north and south walls of the nave are probably 12th-century and the chancel probably 14th–15th; a north transept "
    "and west tower were built in 1839, with part of a 9th–11th-century gravestone carved with a cross set into a buttress "
    "of the tower; the early 13th-century font is carved with pairs of incurving stalks ending in palmettes, alternating "
    "with fleurs-de-lis.",
    "Mae waliau gogledd a de corff yr eglwys yn perthyn i’r 12fed ganrif mae’n debyg a’r gangell i’r 14eg–15fed ganrif; "
    "codwyd croes ogleddol a thŵr gorllewinol yn 1839, a gosodwyd rhan o garreg fedd o’r 9fed–11eg ganrif â chroes arni mewn "
    "bwtres o’r tŵr; mae’r bedyddfaen o ddechrau’r 13eg ganrif wedi’i gerfio â pharau o goesau crwm yn gorffen mewn "
    "palmetau, bob yn ail â fflwr-dy-lis."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=20553")
_c("f20c-cadw-cerrig", ("Cadw", "Cadw"),
   "Church of St Ceinwen, Cerrigceinwen (listed building 21067)", ("Cadw", "Cadw"),
   ("A mid-19th-century church built on the site of a medieval one, in a hollow below the road, keeping some medieval "
    "masonry; over the door, as lintel, a tapering gravestone, probably 12th-century, with a cross of four petals in a "
    "circle; beside the door part of another of the 9th–11th century; a 12th-century round font of five panels, four "
    "carved with interlace; listed as particularly notable for keeping its early carved stonework.",
    "Eglwys o ganol y 19eg ganrif a godwyd ar safle un ganoloesol, mewn pant islaw’r ffordd, gan gadw peth o’r gwaith maen "
    "canoloesol; uwchben y drws, yn gapan, carreg fedd daprog, o’r 12fed ganrif mae’n debyg, â chroes pedwar petal mewn "
    "cylch; wrth y drws rhan o un arall o’r 9fed–11eg ganrif; bedyddfaen crwn o’r 12fed ganrif o bum panel, pedwar wedi’u "
    "cerfio â gwaith plethog; rhestredig yn arbennig am gadw ei gwaith cerrig cerfiedig cynnar."),
   "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=21067")
_c("f20c-lbs-cain", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, ‘S. Cain, Cain Wyry, Ceinwen, or Keyne, Virgin’, pp. 52–55",
   ("S. Baring-Gould and John Fisher, The Lives of the British Saints, 1908", "S. Baring-Gould a John Fisher, The Lives of the British Saints, 1908"),
   ("The authors say the saint Ceinwr of the Iolo manuscripts owes his existence to the parish name Llangeinwr, now "
    "Llangeinor, one document making him a son of Cedig ap Dyfnwal Hen and a saint of Llanilltud; and that St Keyne’s well, "
    "whose water gives the mastery to whichever of husband or wife drinks first after the wedding, is the subject of a "
    "ballad by Southey, ending ‘For she took a bottle to church!’",
    "Dywed yr awduron fod y sant Ceinwr yn llawysgrifau Iolo yn ddyledus am ei fodolaeth i enw’r plwyf, Llangeinwr, "
    "Llangeinor heddiw, un ddogfen yn ei wneud yn fab i Gedig ap Dyfnwal Hen ac yn sant yn Llanilltud; a bod ffynnon Keyne, "
    "y mae ei dŵr yn rhoi’r llaw uchaf i’r gŵr neu’r wraig a yfo gyntaf wedi’r briodas, yn destun baled gan Southey, sy’n "
    "gorffen ‘For she took a bottle to church!’"),
   "https://archive.org/details/livesofbritishsa02bariuoft")

ADD["person:ceinwen"] = dict(
    en=[
        "## Llangeinwen by the Menai",
        "Her feast was kept most faithfully in Môn, and her churches there still stand. Samuel Lewis, in 1849, described "
        "Llangeinwen as lying on the shore of the Menai opposite Caernarfon, to which a ferry ran from Tal-y-foel, and wrote that "
        "the parish took its name from the dedication of its church to St Ceinwen, ‘a female who was distinguished for the "
        "sanctity of her life’.[[cite:f20c-lewis-llangeinwen]]",
        "Cadw judges the north and south walls of its nave to be probably of the twelfth century, with the chancel added later, "
        "probably in the fourteenth or fifteenth. A transept and a west tower were built in 1839, and part of an old gravestone "
        "carved with a cross, of the ninth to the eleventh century, was set into the tower.[[cite:f20c-cadw-llangeinwen]]",
        "Its font, of the early thirteenth century, is carved with pairs of curving stalks ending in palmettes, between "
        "fleurs-de-lis. Lewis thought it remarkable for its purity of design.[[cite:f20c-cadw-llangeinwen]][[cite:f20c-lewis-llangeinwen]]",
        "## Cerrig Ceinwen",
        "Her second church in Môn, at Cerrig Ceinwen, lies in a hollow below the level of the road. The church that stands there "
        "now was built in the middle of the nineteenth century on the site of a medieval one, and some of the old masonry was "
        "built into its walls.[[cite:f20c-cadw-cerrig]]",
        "The old stones were kept with care. Over the door, as its lintel, is a tapering gravestone, probably of the twelfth "
        "century, cut with a cross of four petals in a circle, and beside the door is part of another, of the ninth to the "
        "eleventh century. At the west end stands a round font of the twelfth century with five panels, four of them carved "
        "with interlace. Cadw lists the church as one especially notable for keeping its early carved stonework.[[cite:f20c-cadw-cerrig]]",
        "## Llangeinor Above the Ogmore",
        "Her oldest church, in the fork of the rivers, stands in a hill parish of Glamorgan. Lewis wrote that the Ogmore and the "
        "Garw both run through the parish of Llangeinor, and that it held one of the old court-houses, which by his day were "
        "generally called church-houses.[[cite:f20c-lewis-llangeinwen]]",
        "The name of the parish once led later writers astray. From the form Llangeinwr they made a male saint called Ceinwr, "
        "and one late document even calls him a son of Cedig ap Dyfnwal Hen and a saint of Llanilltud. The historians of the "
        "British saints showed that he owes his whole existence to the name of the parish, which is truly the church of Cain the "
        "Virgin.[[cite:f20c-lbs-cain]]",
        "## Southey’s Ballad",
        "Her Cornish well became known far beyond Cornwall. The belief that the husband or wife who first drinks its water after "
        "the wedding will be master ever after is the subject of a ballad by Robert Southey, which ends with the husband’s "
        "lament:[[cite:f20c-lbs-cain]]",
        "‘I hasten’d as soon as the wedding was done, / And left my wife in the porch; / But, i’ faith, she had been wiser than "
        "me, / For she took a bottle to church!’[[cite:f20c-lbs-cain]]",
        "So from the fork of the Ogmore to the shore of the Menai and the wells of Cornwall, the daughter of Brychan is "
        "remembered in stone and in water, under the old name the Britons gave her: Cain Wyry, Cain the Virgin.[[cite:f20c-lbs-cain]]",
    ],
    cy=[
        "## Llangeinwen ar lan y Fenai",
        "Ym Môn y cadwyd ei gŵyl ffyddlonaf, ac mae ei heglwysi yno’n sefyll o hyd. Disgrifiodd Samuel Lewis, yn 1849, "
        "Langeinwen yn gorwedd ar lan y Fenai gyferbyn â Chaernarfon, gyda fferi’n rhedeg yno o Dal-y-foel, ac ysgrifennodd fod "
        "y plwyf yn cymryd ei enw o gysegru ei eglwys i Santes Ceinwen, ‘a female who was distinguished for the sanctity of her "
        "life’, yn ei eiriau ef.[[cite:f20c-lewis-llangeinwen]]",
        "Barn Cadw yw bod waliau gogledd a de corff yr eglwys yn perthyn i’r ddeuddegfed ganrif mae’n debyg, a’r gangell wedi’i "
        "hychwanegu’n ddiweddarach, yn y bedwaredd neu’r bymthegfed ganrif mae’n debyg. Codwyd croes a thŵr gorllewinol yn 1839, "
        "a gosodwyd rhan o hen garreg fedd â chroes arni, o’r nawfed i’r unfed ganrif ar ddeg, yn y tŵr.[[cite:f20c-cadw-llangeinwen]]",
        "Mae ei bedyddfaen, o ddechrau’r drydedd ganrif ar ddeg, wedi’i gerfio â pharau o goesau crwm yn gorffen mewn palmetau, "
        "rhwng fflwr-dy-lis. Barnai Lewis ei fod yn hynod am burdeb ei gynllun.[[cite:f20c-cadw-llangeinwen]][[cite:f20c-lewis-llangeinwen]]",
        "## Cerrig Ceinwen",
        "Mae ei hail eglwys ym Môn, yng Ngherrig Ceinwen, mewn pant islaw lefel y ffordd. Codwyd yr eglwys sy’n sefyll yno heddiw "
        "yng nghanol y bedwaredd ganrif ar bymtheg ar safle un ganoloesol, ac adeiladwyd peth o’r hen waith maen i’w muriau.[[cite:f20c-cadw-cerrig]]",
        "Cadwyd yr hen gerrig yn ofalus. Uwchben y drws, yn gapan iddo, mae carreg fedd daprog, o’r ddeuddegfed ganrif mae’n "
        "debyg, wedi’i thorri â chroes pedwar petal mewn cylch, ac wrth y drws mae rhan o un arall, o’r nawfed i’r unfed ganrif "
        "ar ddeg. Yn y pen gorllewinol saif bedyddfaen crwn o’r ddeuddegfed ganrif â phum panel, pedwar ohonynt wedi’u cerfio â "
        "gwaith plethog. Mae Cadw’n rhestru’r eglwys fel un arbennig am gadw ei gwaith cerrig cerfiedig cynnar.[[cite:f20c-cadw-cerrig]]",
        "## Llangeinor uwchben Ogwr",
        "Saif ei heglwys hynaf, yn fforch yr afonydd, mewn plwyf mynyddig ym Morgannwg. Ysgrifennodd Lewis fod Ogwr a Garw ill "
        "dwy’n rhedeg drwy blwyf Llangeinor, a bod ynddo un o’r hen dai llys, a elwid erbyn ei ddydd ef yn dai eglwys.[[cite:f20c-lewis-llangeinwen]]",
        "Arweiniodd enw’r plwyf awduron diweddarach ar gyfeiliorn unwaith. O’r ffurf Llangeinwr gwnaethant sant gwryw o’r enw "
        "Ceinwr, ac mae un ddogfen ddiweddar hyd yn oed yn ei alw’n fab i Gedig ap Dyfnwal Hen ac yn sant yn Llanilltud. Dangosodd "
        "haneswyr saint Prydain mai i enw’r plwyf yn unig y mae’n ddyledus am ei fodolaeth, a mai eglwys Cain Wyryf yw hi mewn "
        "gwirionedd.[[cite:f20c-lbs-cain]]",
        "## Baled Southey",
        "Daeth ei ffynnon yng Nghernyw yn adnabyddus ymhell y tu hwnt i Gernyw. Mae’r gred mai’r gŵr neu’r wraig a yfo ei dŵr "
        "gyntaf wedi’r briodas fydd y meistr am byth yn destun baled Saesneg gan Robert Southey, sy’n gorffen â chwyn y gŵr:[[cite:f20c-lbs-cain]]",
        "‘I hasten’d as soon as the wedding was done, / And left my wife in the porch; / But, i’ faith, she had been wiser than "
        "me, / For she took a bottle to church!’[[cite:f20c-lbs-cain]]",
        "Felly o fforch Ogwr i lan y Fenai a ffynhonnau Cernyw, cofir merch Brychan mewn carreg ac mewn dŵr, dan yr hen enw a "
        "roddodd y Brytaniaid iddi: Cain Wyry, Cain y Forwyn.[[cite:f20c-lbs-cain]]",
    ],
)

# ================================================================ battles/victory-at-leominster
_c("f20c-lloyd2-1052", ("Lloyd", "Lloyd"),
   "A History of Wales, vol. II, chapter XI, pp. 361–365 (the two Gruffudds, 1046–1055)", LLOYD,
   ("Lloyd tells how in 1046 Gruffudd ap Llywelyn went through south Wales with Earl Swegen, son of Godwine; how Swegen was "
    "forced to leave the realm with his kin and was replaced at Hereford by Ralph, son of the count of the Vexin and King "
    "Edward’s sister, who brought in Normans; that Gruffudd saw such neighbours as far more to be dreaded than the thegns "
    "and ceorls of Mercia, so that the foray of 1052 was probably as much defensive as offensive, and that his renown was "
    "enhanced by the victory; how Gruffudd ap Rhydderch in 1049 led thirty-six Danish ships to the Usk and Tidenham and "
    "surprised the English camp at dawn, and may have been behind the raid on Westbury in 1053; and how Ælfgar, outlawed on "
    "20 March 1055, allied with Gruffudd ap Llywelyn and marched with him on Hereford on 24 October.",
    "Mae Lloyd yn adrodd sut yr aeth Gruffudd ap Llywelyn drwy dde Cymru gyda’r Iarll Swegen, fab Godwine, yn 1046; sut y "
    "gorfodwyd Swegen i adael y deyrnas gyda’i dylwyth, a Ralph, mab iarll y Vexin a chwaer y Brenin Edward, yn cymryd ei le "
    "yn Henffordd ac yn dod â Normaniaid i mewn; i Ruffudd weld cymdogion o’r fath yn llawer mwy i’w hofni na thaeogion a "
    "ceorliaid Mersia, fel bod cyrch 1052 mae’n debyg gymaint i amddiffyn ag i ymosod, ac i’w enw da gynyddu drwy’r "
    "fuddugoliaeth; sut yr arweiniodd Gruffudd ap Rhydderch yn 1049 un llong ar bymtheg ar hugain o Ddaniaid at Wysg a "
    "Tidenham a synnu gwersyll y Saeson ar doriad gwawr, ac efallai iddo fod y tu ôl i’r cyrch ar Westbury yn 1053; a sut y "
    "gwnaeth Ælfgar, a waharddwyd ar 20 Mawrth 1055, gynghrair â Gruffudd ap Llywelyn a gorymdeithio gydag ef ar Henffordd ar "
    "24 Hydref."),
   "https://archive.org/details/historyofwalesfr02lloyuoft")

ADD["battle:leominster"] = dict(
    en=[
        "## Swegen, the Old Ally",
        "The raid that won so much had its roots in the changes of the years before, for Gruffudd knew the lords of "
        "Herefordshire well. In 1046, when Gruffudd ap Rhydderch was stirring up the south against him, Gruffudd ap Llywelyn had "
        "called on English help, and Earl Swegen, son of Godwine, whose earldom took in Herefordshire and Gloucestershire, rode "
        "with him through south Wales.[[cite:f20c-lloyd2-1052]]",
        "Then in 1051 Godwine and his sons were driven from England. Swegen, Gruffudd’s former ally, had to leave the realm with "
        "all his kin, and his place at Hereford was filled by Ralph, son of the count of the Vexin and of King Edward’s "
        "sister.[[cite:f20c-lloyd2-1052]]",
        "## A Blow at the New Neighbours",
        "With Ralph came others of the same alert and daring Norman race, and Lloyd thought that the rise of this new force on "
        "the border was the very reason for the blow of 1052. Gruffudd, he wrote, was keen enough to see that neighbours of this "
        "kind were far more to be feared than the thegns and ceorls of Mercia, and his foray was probably quite as much "
        "defensive as offensive in its purpose.[[cite:f20c-lloyd2-1052]]",
        "It worked. Gruffudd came home, Lloyd says, with his renown not a whit lessened, but rather enhanced by his victory over "
        "this new foe.[[cite:f20c-lloyd2-1052]]",
        "## The Other Gruffudd",
        "In those same years the south had its own king, Gruffudd ap Rhydderch, and he too was a fighter. Lloyd says that he "
        "showed in his short reign an abundant energy and something of the daring of his greater namesake. From 1047, Lloyd says, it is he who appears as king of Deheubarth for the next eight years.[[cite:f20c-lloyd2-1052]]",
        "In 1049, faced with a Danish fleet, he moved everything worth taking from the coast into the woods of the interior, and "
        "then he made common cause with the raiders and led their thirty-six ships to the mouth of the Usk, and across the Wye to "
        "the great English manor of Tidenham. Bishop Ealdred of Worcester called out the men of Herefordshire and "
        "Gloucestershire against him, but Gruffudd surprised the English camp in the early dawn of a summer’s day and scattered "
        "the force with great slaughter.[[cite:f20c-lloyd2-1052]]",
        "## Ælfgar’s Friend",
        "In 1055, after the death of Gruffudd ap Rhydderch, Gruffudd ap Llywelyn was king of Deheubarth once more, and within "
        "weeks English politics gave him a new ally. Ælfgar, son of the great Earl Leofric of Mercia, was outlawed at a council "
        "in London on 20 March 1055, on charges of treason that, Lloyd says, there are no means of testing. He sought help first from the Danes of Ireland, and soon had a fleet of eighteen ships "
        "carrying hired troops.[[cite:f20c-lloyd2-1052]]",
        "Then he struck a bargain with Gruffudd, and the two agreed that no blow would hurt King Edward more than one that shook "
        "the Norman settlement at Hereford to its foundations. On 24 October they marched on the city, and the troop that Earl "
        "Ralph put into the field a couple of miles away was soon scattered. The victory near Leominster had been Gruffudd’s "
        "first blow against Ralph’s Normans; Hereford was the second.[[cite:f20c-lloyd2-1052]]",
    ],
    cy=[
        "## Swegen, yr hen gynghreiriad",
        "Yr oedd gwreiddiau’r cyrch a enillodd gymaint yn newidiadau’r blynyddoedd cynt, oherwydd adwaenai Gruffudd arglwyddi "
        "Swydd Henffordd yn dda. Yn 1046, pan oedd Gruffudd ap Rhydderch yn codi’r de yn ei erbyn, galwodd Gruffudd ap Llywelyn "
        "am help o Loegr, a marchogodd yr Iarll Swegen, fab Godwine, yr oedd ei iarllaeth yn cynnwys Swydd Henffordd a Swydd "
        "Gaerloyw, gydag ef drwy dde Cymru.[[cite:f20c-lloyd2-1052]]",
        "Yna yn 1051 gyrrwyd Godwine a’i feibion o Loegr. Bu’n rhaid i Swegen, hen gynghreiriad Gruffudd, adael y deyrnas gyda’i "
        "holl dylwyth, a llanwyd ei le yn Henffordd gan Ralph, mab iarll y Vexin a chwaer y Brenin Edward.[[cite:f20c-lloyd2-1052]]",
        "## Ergyd at y cymdogion newydd",
        "Gyda Ralph daeth eraill o’r un hil Normanaidd effro a beiddgar, a thybiai Lloyd mai twf y grym newydd hwn ar y ffin "
        "oedd union achos ergyd 1052. Yr oedd Gruffudd, ysgrifennodd, yn ddigon craff i weld bod cymdogion o’r fath yn llawer mwy "
        "i’w hofni na thaeogion a cheorliaid Mersia, a bod ei gyrch mae’n debyg gymaint i amddiffyn ag i ymosod.[[cite:f20c-lloyd2-1052]]",
        "Llwyddodd. Daeth Gruffudd adref, medd Lloyd, heb i’w fri leihau dim, ond yn hytrach wedi cynyddu drwy ei fuddugoliaeth "
        "dros y gelyn newydd hwn.[[cite:f20c-lloyd2-1052]]",
        "## Y Gruffudd arall",
        "Yn yr un blynyddoedd yr oedd gan y de ei frenin ei hun, Gruffudd ap Rhydderch, ac ymladdwr oedd yntau. Dywed Lloyd iddo "
        "ddangos yn ei deyrnasiad byr egni helaeth a pheth o feiddgarwch ei gyfenw mwy. O 1047 ymlaen, medd Lloyd, ef sy’n ymddangos fel brenin Deheubarth am yr wyth mlynedd nesaf.[[cite:f20c-lloyd2-1052]]",
        "Yn 1049, ac yntau’n wynebu llynges o Ddaniaid, symudodd bopeth gwerth ei gymryd o’r arfordir i goedydd y tir mewnol, ac "
        "yna gwnaeth achos cyffredin â’r ysbeilwyr ac arwain eu chwe llong ar bymtheg ar hugain at aber Wysg, a thros Wy at "
        "faenor fawr Seisnig Tidenham. Galwodd yr Esgob Ealdred o Gaerwrangon wŷr Swydd Henffordd a Swydd Gaerloyw allan yn ei "
        "erbyn, ond synnodd Gruffudd wersyll y Saeson ar doriad gwawr diwrnod o haf a chwalu’r llu â lladdfa fawr.[[cite:f20c-lloyd2-1052]]",
        "## Cyfaill Ælfgar",
        "Yn 1055, wedi marw Gruffudd ap Rhydderch, yr oedd Gruffudd ap Llywelyn yn frenin Deheubarth unwaith eto, ac o fewn "
        "wythnosau rhoddodd gwleidyddiaeth Lloegr gynghreiriad newydd iddo. Gwaharddwyd Ælfgar, mab yr Iarll Leofric mawr o "
        "Fersia, mewn cyngor yn Llundain ar 20 Mawrth 1055, ar gyhuddiadau o frad nad oes modd, medd Lloyd, eu profi. Ceisiodd help yn gyntaf gan Ddaniaid Iwerddon, a chyn hir yr oedd "
        "ganddo lynges o ddeunaw llong yn cario milwyr cyflog.[[cite:f20c-lloyd2-1052]]",
        "Yna gwnaeth fargen â Gruffudd, a chytunodd y ddau na allai’r un ergyd frifo’r Brenin Edward yn fwy nag un a ysgydwai "
        "drefedigaeth y Normaniaid yn Henffordd i’w sail. Ar 24 Hydref gorymdeithiasant ar y ddinas, a chwalwyd yn fuan y fintai "
        "a osododd yr Iarll Ralph yn y maes ryw ddwy filltir i ffwrdd. Buddugoliaeth Llanllieni oedd ergyd gyntaf Gruffudd yn "
        "erbyn Normaniaid Ralph; Henffordd oedd yr ail.[[cite:f20c-lloyd2-1052]]",
    ],
)

# ================================================================ people/gwendoline-margaret-davies
_c("f20c-dwb-gwen", ("DWB", "Y Bywgraffiadur"),
   "Davies, Gwendoline Elizabeth (1882–1951), art collector and benefactress", DWB,
   ("Her mother Mary died in 1888 and three years later Edward Davies married her sister Elizabeth (d. 1942); the sisters’ "
    "way of life, ‘rooted in a strong Calvinistic background, was in no way conventionally aristocratic’; both were "
    "reticent and modest, Gwen the bolder, with a liking for luxuriance and variety, for instance in gardening; ‘Though "
    "unassuming, they had ideals, together with the means and will to realise them’; Gwen was an accomplished amateur "
    "violinist; the Gregynog organ was by Frederick Rothwell under Walford Davies; the sisters sang in the Gregynog Choir, "
    "welcomed conferences with their brother the first Lord Davies, and made very large bequests to musical, social, "
    "medical and educational institutions; many of the Gregynog Press books had a Welsh connection.",
    "Bu farw ei mam Mary yn 1888 a thair blynedd wedyn priododd Edward Davies ei chwaer Elizabeth (m. 1942); yr oedd ffordd o "
    "fyw y chwiorydd, wedi’i gwreiddio mewn cefndir Calfinaidd cryf, yn ddim byd tebyg i’r bendefigaeth arferol; yr oedd y "
    "ddwy’n swil a diymhongar, Gwen yn feiddgarach, yn hoff o gyfoeth ac amrywiaeth, er enghraifft yn yr ardd; er yn "
    "ddirodres, yr oedd ganddynt ddelfrydau, a’r modd a’r ewyllys i’w gwireddu; yr oedd Gwen yn feiolinydd amatur medrus; "
    "Frederick Rothwell a wnaeth organ Gregynog dan Walford Davies; canai’r chwiorydd yng Nghôr Gregynog, croesawent "
    "gynadleddau gyda’u brawd, yr Arglwydd Davies cyntaf, a gwnaethant gymynroddion mawr iawn i sefydliadau cerddorol, "
    "cymdeithasol, meddygol ac addysgol; yr oedd cysylltiad Cymreig gan lawer o lyfrau Gwasg Gregynog."),
   "https://biography.wales/article/s2-DAVI-ELI-1882")
_c("f20c-dwb-margaret", ("DWB", "Y Bywgraffiadur"),
   "Davies, Margaret Sidney (1884–1963), art collector and benefactress", DWB,
   ("Generally called ‘Miss Daisy’; an amateur painter of ability, rather more conventional in her tastes than her sister; "
    "bought work by contemporary British painters meaning to lay the foundations of a travelling exhibition after their "
    "bequest to the National Museum; gave Gregynog to the University in 1960 as a residential conference and artistic "
    "centre, and remained in the hall as a tenant until her death.",
    "Fe’i gelwid yn gyffredin yn ‘Miss Daisy’; arlunydd amatur galluog, braidd yn fwy confensiynol ei chwaeth na’i chwaer; "
    "prynodd waith gan arlunwyr Prydeinig cyfoes gan fwriadu gosod sylfeini arddangosfa deithiol wedi i’w cymynrodd fynd i’r "
    "Amgueddfa Genedlaethol; rhoddodd Gregynog i’r Brifysgol yn 1960 yn ganolfan gynadledda a chelfyddydol breswyl, ac arhosodd "
    "yn y plas yn denant hyd ei marw."),
   "https://biography.wales/article/s2-DAVI-SID-1884")

ADD["person:gwendoline-margaret-davies"] = dict(
    en=[
        "## The Top Sawyer’s Fortune",
        "The fortune the sisters gave to Wales had been made by hard work in their own valley. Their grandfather, David Davies, "
        "was born at Llandinam in 1818, the eldest of nine children. He left the village school at eleven to help his father "
        "with farming and sawing timber, and he was so good at it that in later life he boasted he was always ‘top sawyer’.[[cite:f20c-dwb-davies1818]]",
        "In 1846 he was asked to make the foundations and approaches for a bridge over the Severn at Llandinam, and that set him "
        "on the road as a contractor. He built railways across mid and west Wales, sank the Ocean pits in the upper Rhondda, and "
        "carried through the new dock at Barry, completed in 1889. A Calvinistic Methodist, he gave his wealth with a generous "
        "hand to religious and educational causes.[[cite:f20c-dwb-davies1818]]",
        "His only child was Edward, the sisters’ father, who died in 1898. Their mother, Mary, had died in 1888, and three years "
        "later Edward married her sister Elizabeth, who became the girls’ stepmother and lived until 1942.[[cite:f20c-dwb-davies1818]][[cite:f20c-dwb-gwen]]",
        "## Modest Women With Great Ideals",
        "The Dictionary of Welsh Biography says that the sisters’ way of life, rooted in a strong Calvinistic background, was in "
        "no way conventionally aristocratic. Both were reticent and modest. Gwen was the bolder and perhaps the more "
        "imaginative, with a liking for richness and variety, as in her gardening. ‘Though unassuming,’ the Dictionary says, "
        "‘they had ideals, together with the means and will to realise them.’[[cite:f20c-dwb-gwen]]",
        "Their giving went far beyond pictures, for their often very large gifts and bequests reached many musical, social, "
        "medical and educational institutions in Wales.[[cite:f20c-dwb-gwen]]",
        "## Music and Meetings at Gregynog",
        "At Gregynog the music grew from Gwen’s own playing, for she was an amateur violinist of real accomplishment. The organ "
        "in the new Music Room was built by Frederick Rothwell under the eye of Sir Walford Davies, and the sisters themselves "
        "sang in the Gregynog Choir at the festivals.[[cite:f20c-dwb-gwen]]",
        "Gregynog was a place of talk as well as music. The sisters welcomed many conferences there on the questions of the "
        "day, often together with their brother, David Davies, the first Lord Davies. The Gregynog Press served Wales too: "
        "besides its eight books in Cymraeg, a good number of its other books had a Welsh connection.[[cite:f20c-dwb-gwen]]",
        "## Miss Daisy",
        "Margaret was known to everyone as ‘Miss Daisy’. She was a painter of real ability herself, and rather more conventional "
        "in her tastes than her sister. After Gwen’s death she bought work by living British painters, meaning it to lay the "
        "foundations of a travelling exhibition once the collection had gone to the National Museum.[[cite:f20c-dwb-margaret]]",
        "When she gave Gregynog to the University of Wales in 1960, it was to be a residential centre for conferences and the "
        "arts, and she stayed on in the hall as a tenant until her death. So the granddaughters of the Top Sawyer gave back to "
        "Wales the fortune their grandfather had made there, in pictures, music, books and a great house for its university.[[cite:f20c-dwb-margaret]]",
    ],
    cy=[
        "## Ffortiwn y Top Sawyer",
        "Gwnaed y ffortiwn a roddodd y chwiorydd i Gymru drwy waith caled yn eu dyffryn eu hunain. Ganed eu taid, David Davies, "
        "yn Llandinam yn 1818, yr hynaf o naw o blant. Gadawodd ysgol y pentref yn un ar ddeg oed i helpu ei dad gyda’r ffermio "
        "a’r llifio coed, ac yr oedd mor dda wrthi nes iddo frolio’n ddiweddarach yn ei oes mai ef oedd y ‘top sawyer’ bob amser.[[cite:f20c-dwb-davies1818]]",
        "Yn 1846 gofynnwyd iddo wneud sylfeini a dynesfeydd pont dros Hafren yn Llandinam, a rhoddodd hynny ef ar y ffordd yn "
        "gontractwr. Adeiladodd reilffyrdd ar draws canolbarth a gorllewin Cymru, suddodd byllau’r Ocean yn y Rhondda Fawr uchaf, "
        "a chwblhaodd y doc newydd yn y Barri, a orffennwyd yn 1889. Methodist Calfinaidd ydoedd, a rhoddodd ei gyfoeth â llaw "
        "hael i achosion crefyddol ac addysgol.[[cite:f20c-dwb-davies1818]]",
        "Ei unig blentyn oedd Edward, tad y chwiorydd, a fu farw yn 1898. Bu farw eu mam, Mary, yn 1888, a thair blynedd wedyn "
        "priododd Edward ei chwaer Elizabeth, a ddaeth yn llysfam i’r merched ac a fu fyw hyd 1942.[[cite:f20c-dwb-davies1818]][[cite:f20c-dwb-gwen]]",
        "## Merched diymhongar â delfrydau mawr",
        "Dywed y Bywgraffiadur nad oedd ffordd o fyw y chwiorydd, wedi’i gwreiddio mewn cefndir Calfinaidd cryf, yn debyg o gwbl "
        "i fywyd arferol y bendefigaeth. Yr oedd y ddwy’n swil a diymhongar. Gwen oedd y feiddgarach a’r fwyaf dychmygus efallai, "
        "yn hoff o gyfoeth ac amrywiaeth, fel yn ei garddio. Er yn ddirodres, medd y Bywgraffiadur, yr oedd ganddynt ddelfrydau, "
        "a’r modd a’r ewyllys i’w gwireddu.[[cite:f20c-dwb-gwen]]",
        "Aeth eu rhoi ymhell y tu hwnt i luniau, oherwydd cyrhaeddodd eu rhoddion a’u cymynroddion, a fu’n fawr iawn yn aml, lawer "
        "o sefydliadau cerddorol, cymdeithasol, meddygol ac addysgol yng Nghymru.[[cite:f20c-dwb-gwen]]",
        "## Cerdd a chynadleddau yng Ngregynog",
        "Yng Ngregynog tyfodd y gerddoriaeth o chwarae Gwen ei hun, oherwydd yr oedd yn feiolinydd amatur gwirioneddol fedrus. "
        "Adeiladwyd yr organ yn yr Ystafell Gerdd newydd gan Frederick Rothwell dan lygad Syr Walford Davies, a chanai’r "
        "chwiorydd eu hunain yng Nghôr Gregynog yn y gwyliau.[[cite:f20c-dwb-gwen]]",
        "Yr oedd Gregynog yn lle i drafod yn ogystal ag i ganu. Croesawodd y chwiorydd lawer o gynadleddau yno ar gwestiynau’r "
        "dydd, yn aml ynghyd â’u brawd, David Davies, yr Arglwydd Davies cyntaf. Gwasanaethodd Gwasg Gregynog Gymru hefyd: "
        "heblaw ei hwyth llyfr Cymraeg, yr oedd cysylltiad Cymreig gan nifer dda o’i llyfrau eraill.[[cite:f20c-dwb-gwen]]",
        "## Miss Daisy",
        "Adwaenai pawb Margaret fel ‘Miss Daisy’. Yr oedd hi ei hun yn arlunydd gwirioneddol alluog, ac yn fwy confensiynol ei "
        "chwaeth na’i chwaer. Wedi marw Gwen prynodd waith gan arlunwyr Prydeinig byw, gan fwriadu iddo osod sylfeini arddangosfa "
        "deithiol unwaith y byddai’r casgliad wedi mynd i’r Amgueddfa Genedlaethol.[[cite:f20c-dwb-margaret]]",
        "Pan roddodd Gregynog i Brifysgol Cymru yn 1960, yr oedd i fod yn ganolfan breswyl i gynadleddau a’r celfyddydau, ac "
        "arhosodd hithau yn y plas yn denant hyd ei marw. Felly rhoddodd wyresau’r Top Sawyer yn ôl i Gymru y ffortiwn a wnaeth eu "
        "taid yno, mewn lluniau, cerddoriaeth, llyfrau a phlasty mawr i’w phrifysgol.[[cite:f20c-dwb-margaret]]",
    ],
)

# ================================================================ people/dogfael
_c("f20c-lbs-dogfael", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. II, ‘S. Dogfael or Dogwel, Confessor’, pp. 349–351",
   ("S. Baring-Gould and John Fisher, The Lives of the British Saints, 1908", "S. Baring-Gould a John Fisher, The Lives of the British Saints, 1908"),
   ("The earliest form of the name is Docmail (Harleian MS. 3859); St Dogmaels keeps the ‘fossil’ form of Dogfael, said "
    "colloquially Dogwael or Dogwel, and Llandudoch an Irish form (Sir John Rhŷs); he is not to be confused with Dogfael son "
    "of Cunedda, of Dogfeiling (Dyffryn Clwyd); the poem on St Tydecho by Dafydd Llwyd ap Llywelyn ap Gruffudd puts Tydecho "
    "and Tegfan with Dogfael at Llandudoch; Capel Degwel in Cwm Degwel was built for pilgrims on his feast; Llanddogwel in "
    "Anglesey, once a parish, is now joined to Llanfechell, named in the Valor of 1535, with remains of the churchyard wall "
    "and Llanddygwel Groes and Hir near its site; feasts of 31 October (Browne Willis) and 30 November (Nicholas Owen, "
    "1775); a former chapel near Liskeard; a seventeenth-century statue at Rospez shows him mitred with a crozier.",
    "Docmail yw ffurf gynharaf yr enw (Llsgr. Harley 3859); ceidw St Dogmaels ffurf ‘ffosil’ Dogfael, a ddywedir ar lafar yn "
    "Dogwael neu Dogwel, a Llandudoch ffurf Wyddelig (Syr John Rhŷs); nid yw i’w gymysgu â Dogfael fab Cunedda, o Ddogfeiling "
    "(Dyffryn Clwyd); mae’r gerdd ar Dydecho gan Ddafydd Llwyd ap Llywelyn ap Gruffudd yn gosod Tydecho a Thegfan gyda Dogfael "
    "yn Llandudoch; codwyd Capel Degwel yng Nghwm Degwel i bererinion ar ei ŵyl; mae Llanddogwel ym Môn, plwyf unwaith, yn awr "
    "ynghlwm wrth Lanfechell, a enwir yn y Valor yn 1535, gyda gweddillion wal y fynwent a Llanddygwel Groes a Hir ger ei "
    "safle; gwyliau 31 Hydref (Browne Willis) a 30 Tachwedd (Nicholas Owen, 1775); hen gapel ger Liskeard; mae cerflun o’r "
    "ail ganrif ar bymtheg yn Rospez yn ei ddangos â meitr a bagl."),
   "https://archive.org/details/livesofbritishsa02bariuoft")
_c("f20c-lewis-mynachlog", ("Lewis 1849", "Lewis 1849"),
   "Mynachlog-ddu, in A Topographical Dictionary of Wales (Moor – Mynwere)", LEWIS,
   ("A great part of the parish is taken up by Preseli mountain; the Eastern Cleddau rises there; there were two slate "
    "quarries, two mills and a small woollen factory, and the light soil bore barley and oats; the church, dedicated to St "
    "Dogmael, stands at the edge of the parish, was once connected with a monastery, and could hold 2,000 people.",
    "Mae rhan fawr o’r plwyf yn fynydd y Preseli; yno mae Cleddau Ddu yn tarddu; yr oedd yno ddwy chwarel lechi, dwy felin "
    "a ffatri wlân fechan, a dygai’r pridd ysgafn haidd a cheirch; mae’r eglwys, a gysegrwyd i Ddogfael, ar gwr y plwyf, bu "
    "unwaith ynghlwm wrth fynachlog, a gallai ddal 2,000 o bobl."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp238-242")

ADD["person:dogfael"] = dict(
    en=[
        "## The Name Dogfael",
        "So little is known of Dogfael’s life that even his name has much to tell. Its earliest written form is Docmail, in the "
        "Harleian genealogies. In the English name St Dogmaels, wrote the historians of the British saints, the old form "
        "survives like a fossil, while in Cymraeg it became Dogfael, said in everyday speech as Dogwael or Dogwel.[[cite:f20c-lbs-dogfael]]",
        "Llandudoch keeps yet another shape of the same name. Sir John Rhŷs explained that in Irish Dogfael would become "
        "Doch-mhál, and that, cut down to Doch and given the honorific prefix to-, it gave Tydoch, the name hidden in "
        "Llandudoch.[[cite:f20c-lbs-dogfael]]",
        "In the later genealogies his father is called Ithel Hael ap Cedig ap Ceredig, and late accounts make him a saint or monk of Llancarfan. He must not be confused with another Dogfael, the eighth son of Cunedda, who on the sharing of Wales was given the land "
        "named after him, Dogfeiling, later the cantref of Dyffryn Clwyd.[[cite:f20c-lbs-dogfael]]",
        "## Companions and Chapels",
        "Dogfael did not work alone. A fifteenth-century poem on St Tydecho, by Dafydd Llwyd ap Llywelyn ap Gruffudd, says that "
        "Tydecho and Tegfan spent some time with Dogfael at Llandudoch.[[cite:f20c-lbs-dogfael]]",
        "In his own parish, Capel Degwel in Cwm Degwel was a chapel built long ago for pilgrims to visit on his feast day. "
        "Llanddogwel in Môn, his one church in the north, was once a parish of its own but was later joined to Llanfechell. The "
        "Valor of 1535 names the chapel of Llan Dogwell, and though the chapel has gone, remains of its churchyard wall survive, "
        "with the places called Llanddygwel Groes and Llanddygwel Hir near its site.[[cite:f20c-lbs-dogfael]]",
        "Many Welsh calendars keep his feast on 31 October, and Browne Willis, in 1721, gave that day for the church in Môn, while "
        "Nicholas Owen, in 1775, gave 30 November. There was once a chapel of his near Liskeard in Cornwall too, and in Brittany a "
        "seventeenth-century statue at Rospez shows him with mitre and crozier.[[cite:f20c-lbs-dogfael]]",
        "## Mynachlog-ddu in the Preseli",
        "His church at Mynachlog-ddu stands high in the Preseli hills. Samuel Lewis wrote in 1849 that a great part of the parish "
        "was taken up by the Preseli mountain, and that the Eastern Cleddau has its source there, to be joined at the edge of the parish by two brooks called Glandy and Wern. The church, dedicated to St "
        "Dogmael, stood at the edge of the parish and had once been connected with a monastery, and Lewis said that it could "
        "hold 2,000 people.[[cite:f20c-lewis-mynachlog]]",
        "The people of the parish worked two slate quarries, two mills and a small woollen factory, and grew barley and oats on "
        "its light soil. There was a chapel of the Baptists too, and two Sunday schools, one kept by the Baptists and one by the Independents in a farmhouse.[[cite:f20c-lewis-mynachlog]]",
        "From the Preseli to the Teifi, and from Môn to Brittany, the churches and chapels of Dogfael still mark the road of the "
        "cousin of Dewi Sant, as the abbey ruins at Llandudoch mark his chief home.[[cite:f20c-lbs-dogfael]][[cite:f20c-lewis-mynachlog]]",
    ],
    cy=[
        "## Yr enw Dogfael",
        "Cyn lleied a wyddys am fywyd Dogfael fel bod hyd yn oed ei enw’n dweud llawer. Ei ffurf ysgrifenedig gynharaf yw "
        "Docmail, yn achau Harley. Yn yr enw Saesneg St Dogmaels, ysgrifennodd haneswyr saint Prydain, mae’r hen ffurf yn goroesi "
        "fel ffosil, tra yn y Gymraeg daeth yn Dogfael, a ddywedir ar lafar yn Dogwael neu Dogwel.[[cite:f20c-lbs-dogfael]]",
        "Ceidw Llandudoch ffurf arall eto ar yr un enw. Esboniodd Syr John Rhŷs y byddai Dogfael yn y Wyddeleg yn troi’n "
        "Doch-mhál, a bod hynny, wedi’i dorri’n Doch a chael y rhagddodiad anrhydeddus to-, wedi rhoi Tydoch, yr enw sydd ynghudd "
        "yn Llandudoch.[[cite:f20c-lbs-dogfael]]",
        "Yn yr achau diweddarach gelwir ei dad yn Ithel Hael ap Cedig ap Ceredig, ac mae hanesion diweddar yn ei wneud yn sant neu’n fynach yn Llancarfan. Nid yw i’w gymysgu â Dogfael arall, wythfed mab Cunedda, a gafodd, pan rannwyd Cymru, y tir a enwyd ar ei ôl, "
        "Dogfeiling, cantref Dyffryn Clwyd yn ddiweddarach.[[cite:f20c-lbs-dogfael]]",
        "## Cymdeithion a chapeli",
        "Nid ar ei ben ei hun y gweithiai Dogfael. Dywed cerdd o’r bymthegfed ganrif ar Sant Tydecho, gan Ddafydd Llwyd ap "
        "Llywelyn ap Gruffudd, i Dydecho a Thegfan dreulio peth amser gyda Dogfael yn Llandudoch.[[cite:f20c-lbs-dogfael]]",
        "Yn ei blwyf ei hun, capel a godwyd ers talwm i bererinion ymweld ag ef ar ddydd ei ŵyl oedd Capel Degwel yng Nghwm "
        "Degwel. Bu Llanddogwel ym Môn, ei unig eglwys yn y gogledd, yn blwyf ar ei ben ei hun unwaith ond fe’i hunwyd wedyn â "
        "Llanfechell. Mae Valor 1535 yn enwi capel Llan Dogwell, ac er bod y capel wedi mynd, erys gweddillion wal ei fynwent, "
        "gyda’r lleoedd a elwir Llanddygwel Groes a Llanddygwel Hir ger ei safle.[[cite:f20c-lbs-dogfael]]",
        "Mae llawer o galendrau Cymru’n cadw ei ŵyl ar 31 Hydref, a rhoddodd Browne Willis, yn 1721, y dydd hwnnw i’r eglwys ym Môn, tra "
        "rhoddodd Nicholas Owen, yn 1775, 30 Tachwedd. Bu capel iddo unwaith ger Liskeard yng Nghernyw hefyd, ac yn Llydaw mae "
        "cerflun o’r ail ganrif ar bymtheg yn Rospez yn ei ddangos â meitr a bagl.[[cite:f20c-lbs-dogfael]]",
        "## Mynachlog-ddu yn y Preseli",
        "Saif ei eglwys ym Mynachlog-ddu yn uchel ym mryniau’r Preseli. Ysgrifennodd Samuel Lewis yn 1849 fod rhan fawr o’r "
        "plwyf yn fynydd y Preseli, a bod Cleddau Ddu yn tarddu yno, i’w hymuno ar gwr y plwyf gan ddwy nant o’r enw Glandy a Wern. Safai’r eglwys, a gysegrwyd i Ddogfael, ar gwr y plwyf, a "
        "bu unwaith ynghlwm wrth fynachlog, a dywedodd Lewis y gallai ddal 2,000 o bobl.[[cite:f20c-lewis-mynachlog]]",
        "Gweithiai pobl y plwyf ddwy chwarel lechi, dwy felin a ffatri wlân fechan, a thyfent haidd a cheirch ar ei bridd "
        "ysgafn. Yr oedd yno gapel i’r Bedyddwyr hefyd, a dwy ysgol Sul, un gan y Bedyddwyr ac un gan yr Annibynwyr mewn ffermdy.[[cite:f20c-lewis-mynachlog]]",
        "O’r Preseli i Deifi, ac o Fôn i Lydaw, mae eglwysi a chapeli Dogfael yn dal i nodi ffordd cefnder Dewi Sant, fel y mae "
        "adfeilion yr abaty yn Llandudoch yn nodi ei brif gartref.[[cite:f20c-lbs-dogfael]][[cite:f20c-lewis-mynachlog]]",
    ],
)

# ================================================================ battles/the-siege-of-alt-clut-dumbarton-rock
_c("f20c-essh", ("Anderson", "Anderson"),
   "Early Sources of Scottish History, A.D. 500 to 1286, vol. I, pp. 303–305, 363–364, 480, 544–545 and 550–551",
   ("Alan Orr Anderson, Early Sources of Scottish History, A.D. 500 to 1286, 1922",
    "Alan Orr Anderson, Early Sources of Scottish History, A.D. 500 to 1286, 1922"),
   ("Olaf is last named in the Annals of Ulster in 871 and had ceased to be king by 873, when the same annals record ‘Ivar, "
    "king of the Northmen of all Ireland and Britain, ended his life’; the Chronicle of the Kings says ‘Eochaid, son of Run, "
    "the king of the Britons, grandson of Kenneth by his daughter, reigned for eleven years’, with Giric as his foster-father "
    "and guardian, an eclipse on St Cyricus’ day in his ninth year, and their expulsion (878–889); under 975 the Brut "
    "records that Dunguallaun, king of Strathclyde, went to Rome, and the Annals of Ulster that ‘Donald, Eogan’s son, king "
    "of the Britons, died in pilgrimage’, another Welsh text saying he ‘took the crown’ (was tonsured); Simeon of Durham "
    "calls Owen the Bald ‘king of the men of Strathclyde’ and puts him on Malcolm’s side at Carham in 1018, a victory that "
    "added Lothian to the Scottish king’s lands.",
    "Enwir Olaf am y tro olaf yn Annals of Ulster yn 871 ac nid oedd yn frenin erbyn 873, pan gofnodir yn yr un annals farw "
    "Ivar, ‘king of the Northmen of all Ireland and Britain’; dywed Cronicl y Brenhinoedd i Eochaid fab Rhun, brenin y "
    "Brytaniaid ac ŵyr i Kenneth drwy ei ferch, deyrnasu am un mlynedd ar ddeg, gyda Giric yn dad maeth a gwarcheidwad iddo, "
    "diffyg ar yr haul ar ddydd Ciricus yn ei nawfed flwyddyn, a’u gyrru allan (878–889); dan 975 cofnoda’r Brut i Ddyfnwal, "
    "brenin Ystrad Clud, fynd i Rufain, ac Annals of Ulster i ‘Donald, Eogan’s son, king of the Britons’ farw ar bererindod, "
    "testun Cymraeg arall yn dweud iddo gymryd y goron (ei dorri’n fynach); geilw Simeon o Durham Owain Foel yn ‘king of the "
    "men of Strathclyde’ a’i osod ar ochr Malcolm yn Carham yn 1018, buddugoliaeth a ychwanegodd Lothian at diroedd brenin yr Alban."),
   "https://archive.org/details/cu31924028144313")

_c("f20c-brut-760", ("Brut y Tywysogion", "Brut y Tywysogion"),
   "Brut y Tywysogion, the years 760 and 974 in the chronicle’s reckoning", BRUT_ITHEL,
   ("Under 760: the battle between the Britons and the Saxons at Hereford, and the death of Dyfnwal son of Tewdwr; under "
    "974: the death of Edgar, king of the Saxons, and Dunwallon, king of Strathclyde, going to Rome.",
    "Dan 760: y frwydr rhwng y Brytaniaid a’r Saeson yn Henffordd, a marw Dyfnwal fab Tewdwr; dan 974: marw Edgar, brenin y "
    "Saeson, a mynd o Ddyfnwal, brenin Ystrad Clud, i Rufain."),
   "https://archive.org/details/brutytywysogiono00cara")

ADD["battle:dumbarton870"] = dict(
    en=[
        "## Olaf and Ivar",
        "The two kings who broke the Rock did not long outlive their victory. Olaf is named for the last time in the Annals of "
        "Ulster in 871, and the historian A. O. Anderson showed that by 873 he had ceased to be king. In 873 the same annals "
        "record: ‘Ivar, king of the Northmen of all Ireland and Britain, ended his life.’ As for Olaf, Anderson noted that the Chronicle of the Kings has him fall in Scotland a short while before 875.[[cite:f20c-essh]]",
        "## Eochaid, Grandson of Kenneth",
        "The royal line of the Rock went on. Run, son of Artgal, had married a "
        "daughter of Kenneth son of Alpin, and the Chronicle of the Kings of Scotland counts their son among its kings: ‘And "
        "Eochaid, son of Run, the king of the Britons, grandson of Kenneth by his daughter, reigned for eleven years; although "
        "others say that Giric, the son of another, reigned at this time, because he became Eochaid’s foster-father and "
        "guardian.’[[cite:f20c-essh]]",
        "Anderson placed this reign in the years 878 to 889. The same chronicle says that in Eochaid’s second year Aed, son of Niall, died, and that in his ninth year, on the very "
        "day of St Cyricus, the sun was eclipsed, and that afterwards Eochaid and his foster-father were driven from the "
        "kingdom. Anderson thought that Giric’s name might be the same as that of St Cyricus himself.[[cite:f20c-essh]]",
        "## A King Goes to Rome",
        "A century after the siege, the Welsh chroniclers were still writing down the deeds of the kings of the northern "
        "Britons. They had long done so: under 760 the Brut records the death of Dyfnwal, son of Tewdwr, the Dumnagual son of Teudubr of the northern pedigree.[[cite:f20c-brut-760]] Under 975 Brut y Tywysogion, in the Red Book of Hergest, sets two notices side by side: the death of Edgar, "
        "king of England, and the going of Dunguallaun, king of Strathclyde, to Rome.[[cite:f20c-essh]]",
        "The Annals of Ulster tell the same end in their own words: ‘Donald, Eogan’s son, king of the Britons, died in "
        "pilgrimage.’ Another Welsh text says that at Rome he took the crown, which Anderson understood to mean that he was "
        "tonsured, ending his days as a man of the Church.[[cite:f20c-essh]]",
        "## Owen the Bald",
        "The kingdom of the northern Britons lived on into the eleventh century. The Durham chronicler Simeon calls Owen the Bald ‘king of "
        "the men of Strathclyde’, and says that he fought on the side of Malcolm, son of Kenneth, king of Scots, in the great battle of Carham "
        "against the English in 1018. If Simeon is right, Anderson added, Owen did not die before 1018. The victory at Carham, he wrote, added Lothian to the lands of the Scottish "
        "king.[[cite:f20c-essh]]",
        "So the Britons whose great rock on the Clyde was broken in 870, kin of the Cymry and named in the Welsh Annals beside the kings of Wales, "
        "kept kings of their very own until at least the year 1018, and one of them stood among the victors at Carham.[[cite:f20c-essh]]",
    ],
    cy=[
        "## Olaf ac Ivar",
        "Ni fu’r ddau frenin a dorrodd y Graig fyw’n hir wedi eu buddugoliaeth. Enwir Olaf am y tro olaf yn Annals of Ulster yn "
        "871, a dangosodd yr hanesydd A. O. Anderson nad oedd yn frenin mwyach erbyn 873. Yn 873 mae’r un annals yn cofnodi: "
        "‘Daeth Ivar, brenin Gwŷr y Gogledd drwy holl Iwerddon a Phrydain, i ddiwedd ei oes.’ Am Olaf, nododd Anderson fod Cronicl y Brenhinoedd yn dweud iddo syrthio yn yr Alban ychydig cyn 875.[[cite:f20c-essh]]",
        "## Eochaid, ŵyr Kenneth",
        "Parhaodd llinach frenhinol y Graig. Yr oedd Rhun, fab Artgal, wedi "
        "priodi merch i Kenneth fab Alpin, ac mae Cronicl Brenhinoedd yr Alban yn cyfrif eu mab ymhlith ei brenhinoedd: ‘Ac "
        "Eochaid, fab Rhun, brenin y Brytaniaid, ŵyr Kenneth drwy ei ferch, a deyrnasodd am un mlynedd ar ddeg; er bod eraill yn "
        "dweud mai Giric, mab gŵr arall, a deyrnasodd yr adeg hon, am iddo ddod yn dad maeth a gwarcheidwad i Eochaid.’[[cite:f20c-essh]]",
        "Gosododd Anderson y teyrnasiad hwn yn y blynyddoedd 878 hyd 889. Dywed yr un cronicl i Aed fab Niall farw yn ail flwyddyn Eochaid, ac i’r haul gael ei dywyllu yn "
        "nawfed flwyddyn Eochaid, ar union ddydd Sant Ciricus, ac i Eochaid a’i dad maeth gael eu gyrru o’r deyrnas wedi hynny. Tybiai Anderson y gallai enw Giric fod yr un ag enw Sant Ciricus ei hun.[[cite:f20c-essh]]",
        "## Brenin yn mynd i Rufain",
        "Ganrif wedi’r gwarchae, yr oedd croniclwyr Cymru’n dal i gofnodi hanes brenhinoedd Brytaniaid y Gogledd. Felly y buont ers tro: dan 760 mae’r Brut yn cofnodi marw Dyfnwal, fab Tewdwr, Dumnagual fab Teudubr ach y gogledd.[[cite:f20c-brut-760]] Dan 975 mae "
        "Brut y Tywysogion, yn Llyfr Coch Hergest, yn gosod dau gofnod ochr yn ochr: marw Edgar, brenin Lloegr, a mynd o "
        "Ddyfnwal, brenin Ystrad Clud, i Rufain.[[cite:f20c-essh]]",
        "Mae Annals of Ulster yn adrodd yr un diwedd yn eu geiriau eu hunain: ‘Bu farw Dyfnwal fab Owain, brenin y Brytaniaid, ar "
        "bererindod.’ Dywed testun Cymraeg arall iddo gymryd y goron yn Rhufain, a deallai Anderson hynny i olygu iddo gael ei "
        "dorri’n fynach, gan orffen ei ddyddiau’n ŵr eglwysig.[[cite:f20c-essh]]",
        "## Owain Foel",
        "Parhaodd teyrnas Brytaniaid y Gogledd i’r unfed ganrif ar ddeg. Mae Simeon, croniclydd Durham, yn galw Owain Foel yn ‘frenin gwŷr "
        "Ystrad Clud’, ac yn dweud iddo ymladd ar ochr Malcolm fab Kenneth, brenin yr Albanwyr, ym mrwydr fawr Carham yn erbyn y Saeson yn "
        "1018. Os yw Simeon yn iawn, ychwanegodd Anderson, ni fu Owain farw cyn 1018. Ychwanegodd y fuddugoliaeth yn Carham, ysgrifennodd, Lothian at diroedd brenin yr Alban.[[cite:f20c-essh]]",
        "Felly cadwodd y Brytaniaid y torrwyd eu craig fawr ar Glud yn 870, perthnasau’r Cymry a enwir yn Annales Cambriae wrth ochr "
        "brenhinoedd Cymru, frenhinoedd eu hunain hyd o leiaf 1018, a safodd un ohonynt ymhlith y "
        "buddugwyr yn Carham.[[cite:f20c-essh]]",
    ],
)
