"""Five-minute top-ups, batch b32a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


# ================================================================ event: The National Eisteddfod
ADD["event:The National Eisteddfod"] = dict(
    en=[
        "## The Gwyneddigion and Corwen",
        "The National of 1861 had deep roots, and the first of them was planted at Corwen. In May 1789 Thomas Jones of Corwen "
        "asked the Gwyneddigion, the Welsh society in London, to sponsor an eisteddfod at the Owain Glyndŵr Hotel in the town. "
        "The poets Jonathan Hughes, Twm o’r Nant and Gwallter Mechain made verses on subjects given on the day, and Gwallter "
        "Mechain won the silver medal, made in Chester. At Bala that September the Gwyneddigion were patrons for the first time. "
        "They chose the judges and set the subject of the chair, and the poets competed under pen names, a pattern the "
        "eisteddfod has followed ever since. Amgueddfa Cymru calls 1789 the beginning of the modern period for the "
        "Eisteddfod.[[cite:rv-1789-museum]]",
        "## Iolo and the Ivy Bush",
        "The wars with Napoleon halted the Gwyneddigion’s eisteddfodau,[[cite:k8-pebbles-museum]] and the next step came from a "
        "circle of clergymen. At Kerry, near Newtown, in 1818, the Rev. John Jenkins, Ifor Ceri, and his friends began to plan "
        "a revival, and the first provincial eisteddfod met at Carmarthen in 1819. Iolo Morganwg, then seventy-two, came from "
        "Merthyr, and on the lawn of the Ivy Bush he traced the Gorsedd circle and invested bards and druids, among them Bishop "
        "Thomas Burgess of St Davids. St Fagans still holds the sword Iolo used that day. Denbigh, in 1828, was the first "
        "eisteddfod to be called a National Eisteddfod.[[cite:k8-provincial-museum]]",
        "## Railways and the First Nationals",
        "It was the railway that made a truly national festival possible. By the 1850s trains ran the length and breadth of "
        "Wales, and Ab Ithel saw what they could do. At his Llangollen eisteddfod of 1858 the young Ceiriog made his first "
        "public appearance, coming from Manchester to take his prize for ‘Myfanwy Fychan of Dinas Brân’. After Aberdare in 1861 "
        "the National went to Caernarfon, Swansea, Llandudno, Aberystwyth, Chester, Carmarthen and Ruthin, each year with a "
        "pavilion for eight to ten thousand people. At Swansea in 1863 two choirs of miners and their families met, and H. F. "
        "Chorley of the Athenaeum could think of no more than six choral societies in England to match "
        "them.[[cite:ei-mw-national]]",
        "## The Gorsedd Takes Its Shape",
        "The Gorsedd that came to Aberdare grew grander with the years. T. H. Thomas, Arlunydd Pen-y-garn, Herald Bard from "
        "1895, designed the Gorsedd Banner and the Stone Circle. Cynan, Recorder from 1935 and twice Archdruid, created the "
        "Floral Dance in 1936 with teachers of the Machynlleth area, and brought the Gorsedd and the Eisteddfod Council together "
        "in one body, the Court of the Eisteddfod.[[cite:ei-gorsedd-museum]] Its fame spread overseas: visitors from Brittany "
        "came to the Cardiff Eisteddfod in 1899, and a Breton Gorsedd was founded the next year.[[cite:ic-gorseddau-museum]] "
        "So the circle that Iolo once laid out on a hotel lawn became the heart of the festival that still moves, summer by "
        "summer, between north and south.",
    ],
    cy=[
        "## Y Gwyneddigion a Chorwen",
        "Roedd gwreiddiau dwfn i Eisteddfod Genedlaethol 1861, a phlannwyd y cyntaf ohonynt yng Nghorwen. Ym mis Mai 1789 "
        "gofynnodd Thomas Jones o Gorwen i’r Gwyneddigion, cymdeithas y Cymry yn Llundain, noddi eisteddfod yng Ngwesty Owain "
        "Glyndŵr yn y dref. Canodd y beirdd Jonathan Hughes, Twm o’r Nant a Gwallter Mechain ar destunau a roddwyd ar y dydd, ac "
        "enillodd Gwallter Mechain y fedal arian, a wnaed yng Nghaer. Yn y Bala y mis Medi hwnnw roedd y Gwyneddigion yn noddwyr "
        "am y tro cyntaf. Hwy a ddewisodd y beirniaid a gosod testun y gadair, a chystadlodd y beirdd dan enwau cudd, patrwm y "
        "mae’r eisteddfod wedi’i ddilyn byth oddi ar hynny. Yn ôl Amgueddfa Cymru, 1789 oedd dechrau cyfnod modern yr "
        "Eisteddfod.[[cite:rv-1789-museum]]",
        "## Iolo a’r Llwyn Iorwg",
        "Daeth rhyfeloedd Napoleon ag eisteddfodau’r Gwyneddigion i ben,[[cite:k8-pebbles-museum]] a daeth y cam nesaf gan "
        "gylch o glerigwyr. Yng Ngheri, ger y Drenewydd, yn 1818, dechreuodd y Parchedig John Jenkins, Ifor Ceri, a’i gyfeillion "
        "gynllunio adfywiad, a chyfarfu’r eisteddfod daleithiol gyntaf yng Nghaerfyrddin yn 1819. Daeth Iolo Morganwg, yn "
        "ddeuddeg a thrigain oed, o Ferthyr, ac ar lawnt y Llwyn Iorwg (yr Ivy Bush) olrheiniodd gylch yr Orsedd ac urddo beirdd a "
        "derwyddon, yn eu plith yr Esgob Thomas Burgess o Dyddewi. Mae Sain Ffagan yn cadw o hyd y cleddyf a ddefnyddiodd Iolo y "
        "diwrnod hwnnw. Dinbych, yn 1828, oedd yr eisteddfod gyntaf i’w galw’n Eisteddfod Genedlaethol."
        "[[cite:k8-provincial-museum]]",
        "## Y rheilffyrdd a’r eisteddfodau cenedlaethol cyntaf",
        "Y rheilffordd a wnaeth ŵyl wirioneddol genedlaethol yn bosibl. Erbyn y 1850au roedd trenau’n rhedeg ar hyd a lled "
        "Cymru, a gwelodd Ab Ithel beth y gallent ei wneud. Yn ei eisteddfod yn Llangollen yn 1858 ymddangosodd y Ceiriog ifanc "
        "yn gyhoeddus am y tro cyntaf, gan ddod o Fanceinion i gipio’i wobr am ‘Myfanwy Fychan o Gastell Dinas Brân’. Ar ôl "
        "Aberdâr yn 1861 aeth y Genedlaethol i Gaernarfon, Abertawe, Llandudno, Aberystwyth, Caer, Caerfyrddin a Rhuthun, a "
        "phob blwyddyn roedd pafiliwn i wyth i ddeng mil o bobl. Yn Abertawe yn 1863 cyfarfu dau gôr o lowyr a’u teuluoedd, ac ni "
        "allai H. F. Chorley o’r Athenaeum feddwl am fwy na chwe chymdeithas gorawl yn Lloegr a allai eu "
        "cyfateb.[[cite:ei-mw-national]]",
        "## Yr Orsedd yn cael ei ffurf",
        "Tyfodd yr Orsedd a ddaeth i Aberdâr yn fwy ysblennydd gyda’r blynyddoedd. T. H. Thomas, Arlunydd Pen-y-garn, Arwyddfardd "
        "o 1895, a gynlluniodd Faner yr Orsedd a’r Cylch Cerrig. Cynan, Cofiadur o 1935 a dwywaith yn Archdderwydd, a greodd y "
        "Ddawns Flodau yn 1936 gydag athrawon ardal Machynlleth, a dug yr Orsedd a Chyngor yr Eisteddfod ynghyd yn un corff, Llys "
        "yr Eisteddfod.[[cite:ei-gorsedd-museum]] Lledodd ei henw dros y môr: daeth ymwelwyr o Lydaw i Eisteddfod Caerdydd yn "
        "1899, a sefydlwyd Gorsedd Lydewig y flwyddyn ganlynol.[[cite:ic-gorseddau-museum]] Felly daeth y cylch a osododd Iolo "
        "unwaith ar lawnt gwesty yn galon i’r ŵyl sy’n dal i symud, haf ar ôl haf, rhwng y gogledd a’r de.",
    ],
)


# ================================================================ event: William at St Davids
ADD["event:William at St Davids"] = dict(
    en=[
        "## Porth Clais and Mynydd Carn",
        "William did not come to a quiet land. Earlier in that same year of 1081 Rhys ap Tewdwr had been driven to take sanctuary "
        "at St Davids, and Gruffudd ap Cynan sailed from Waterford harbour with Danes bearing two-edged axes and Irish footmen, "
        "and joined him at Porth Clais, the little harbour below the cathedral. The host marched out from St Davids with the "
        "blessing of Bishop Sulien, and at the close of the day it came upon the enemy’s camp at Mynydd Carn. Trahaearn, Meilyr "
        "and Caradog all fell, and the victory set Rhys firmly upon his throne.[[cite:g34-lloyd-carn]] Lloyd notes that Meilyr "
        "Brydydd’s poem on the battle is the earliest piece of Welsh verse whose date can be fixed by its "
        "history.[[cite:bt-carn-lloyd]]",
        "## The House of Sulien",
        "So the king who rode into St Davids met a bishop who had just blessed a Welsh army. Sulien, born at Llanbadarn Fawr, "
        "had studied five years in the schools of Scotland and thirteen in Ireland, and won great fame for his teaching. He was "
        "bishop of St Davids from 1072 or 1073 to 1078, and again from 1080 to 1085, and he guided the learning of his four "
        "sons, Rhygyfarch, Arthen, Daniel and Ieuan.[[cite:ki-sulien-dwb]] About 1090 Rhygyfarch wrote his Life of Saint David, "
        "which argued that St Davids was the mother church of Wales and owed nothing to Canterbury.[[cite:ki-rhyg-dwb]] Sulien’s "
        "successor, Wilfrid, was the last independent bishop of St Davids.[[cite:k3-sulien2-dwb]]",
        "## Rhys After the Conqueror",
        "The peace made at St Davids held for the rest of William’s reign, and Rhys needed it, for his own princes gave him no "
        "rest. In 1088 the sons of Bleddyn drove him to seek refuge in Ireland, but he came back and, with Danish help, won a "
        "decisive victory. In 1091 he beat the men who had tried to make Gruffudd ap Maredudd king at Llandudoch on the Teifi. "
        "In 1093 he fell near Brecon, resisting the Norman advance into Brycheiniog, virtually the last of the ancient kings of "
        "Deheubarth.[[cite:g11-dwb-rhys1959]] He was remembered as a pious man, and the hermit Caradog came from his "
        "court.[[cite:g11-dwb-rhys]] His line was not lost: his grandson, the Lord Rhys, raised the dynasty "
        "again,[[cite:g11-dwb-rhys1959]] and so the meeting at the shrine of Dewi in 1081 stands near the start of a story "
        "that runs on through the greatest days of Deheubarth.",
    ],
    cy=[
        "## Porth Clais a Mynydd Carn",
        "Nid i wlad dawel y daeth Gwilym. Yn gynharach yn yr un flwyddyn, 1081, roedd Rhys ap Tewdwr wedi gorfod ceisio nawdd "
        "yn Nhyddewi, a hwyliodd Gruffudd ap Cynan o harbwr Waterford gyda Daniaid yn cario bwyeill daufiniog a gwŷr traed o "
        "Iwerddon, ac ymuno ag ef ym Mhorth Clais, yr harbwr bach islaw’r eglwys gadeiriol. Cychwynnodd y llu o Dyddewi gyda "
        "bendith yr Esgob Sulien, ac ar ddiwedd y dydd daeth ar wersyll y gelyn ym Mynydd Carn. Syrthiodd Trahaearn, Meilyr a "
        "Charadog oll, a gosododd y fuddugoliaeth Rhys yn gadarn ar ei orsedd.[[cite:g34-lloyd-carn]] Mae Lloyd yn nodi mai "
        "cerdd Meilyr Brydydd ar y frwydr yw’r darn cynharaf o farddoniaeth Gymraeg y gellir pennu ei dyddiad drwy ei "
        "hanes.[[cite:bt-carn-lloyd]]",
        "## Tŷ Sulien",
        "Felly cyfarfu’r brenin a farchogodd i Dyddewi ag esgob a oedd newydd fendithio byddin Gymreig. Roedd Sulien, a aned "
        "yn Llanbadarn Fawr, wedi astudio bum mlynedd yn ysgolion yr Alban a thair blynedd ar ddeg yn Iwerddon, ac enillodd "
        "fri mawr am ei ddysgu. Bu’n esgob Tyddewi o 1072 neu 1073 hyd 1078, ac eto o 1080 hyd 1085, a thywysodd addysg ei "
        "bedwar mab, Rhygyfarch, Arthen, Daniel ac Ieuan.[[cite:ki-sulien-dwb]] Tua 1090 ysgrifennodd Rhygyfarch ei Fuchedd "
        "Dewi Sant, a ddadleuai mai Tyddewi oedd mam-eglwys Cymru ac nad oedd arni ddim i Gaergaint.[[cite:ki-rhyg-dwb]] "
        "Olynydd Sulien, Wilfrid, oedd esgob annibynnol olaf Tyddewi.[[cite:k3-sulien2-dwb]]",
        "## Rhys wedi dyddiau’r Concwerwr",
        "Parhaodd yr heddwch a wnaed yn Nhyddewi am weddill teyrnasiad Gwilym, ac roedd ei angen ar Rhys, oherwydd ni roddai ei "
        "dywysogion ei hun ddim llonydd iddo. Yn 1088 gyrrodd meibion Bleddyn ef i geisio lloches yn Iwerddon, ond daeth yn ôl "
        "a, gyda chymorth Daniaid, ennill buddugoliaeth bendant. Yn 1091 trechodd y gwŷr a fu’n ceisio gwneud Gruffudd ap "
        "Maredudd yn frenin yn Llandudoch ar lan Teifi. Yn 1093 syrthiodd ger Aberhonddu, wrth wrthsefyll y Normaniaid yn "
        "ymwthio i Frycheiniog, bron yr olaf o hen frenhinoedd Deheubarth.[[cite:g11-dwb-rhys1959]] Cofid ef fel gŵr duwiol, "
        "ac o’i lys ef y daeth Caradog y meudwy.[[cite:g11-dwb-rhys]] Ni chollwyd ei linach: cododd ei ŵyr, yr Arglwydd Rhys, "
        "y llinach eto,[[cite:g11-dwb-rhys1959]] ac felly saif y cyfarfod wrth gysegrfa Dewi yn 1081 yn agos at ddechrau stori "
        "sy’n rhedeg ymlaen drwy ddyddiau mwyaf Deheubarth.",
    ],
)


# ================================================================ event: A bigger Senedd
ADD["event:A bigger Senedd"] = dict(
    en=[
        "## A Bigger Chamber",
        "Ninety-six Members needed room to sit, and so the building in Cardiff Bay was changed before polling day. While the "
        "work went on, the Members met in the old debating chamber in Tŷ Hywel, where the Assembly had sat from 1999 to 2006, "
        "and the mace, of gold, silver and brass, a gift from the Parliament of New South Wales for the opening of the Senedd "
        "building in 2006, went with them.[[cite:g17-bbc-mace-2025]] The Siambr was enlarged for 96 Members, reusing the Welsh "
        "oak of the first Members’ desks and the old oak doors, with slate from the same Welsh quarry that had served the "
        "building in 2006.[[cite:g08-senedd-siambr]]",
        "## The Count",
        "When the votes were counted, the new system gave a result unlike any before it. Plaid Cymru won 35.4 per cent of the "
        "vote and 43 seats, Reform UK 29.3 per cent and 34, Welsh Labour 11.1 per cent and 9, the Welsh Conservatives 10.7 per "
        "cent and 7, the Wales Green Party 6.7 per cent and 2, and the Welsh Liberal Democrats 4.5 per cent and "
        "1.[[cite:g18-senres-election2026]] It was the first time that Labour had not been the largest party in the "
        "Senedd.[[cite:g18-ifg-senedd2026]] With 49 seats needed for a majority, Plaid Cymru’s leader, Rhun ap Iorwerth, called "
        "it ‘a moment 100 years in the making’, remembering the party’s founding in 1925.[[cite:g18-guardian-plaid-wins]]",
        "## A New First Minister",
        "The bigger Senedd’s first great task was to choose who would lead the government. Rhun ap Iorwerth was confirmed as "
        "First Minister, the leader of the first Welsh government not led by Labour, and called it ‘the greatest privilege of "
        "my life’. When the King had confirmed the royal warrant, he made his affirmation before the High Court judge Mrs "
        "Justice Stacey that evening, and said that after waiting 100 years for his party to lead a government, a few more "
        "hours was something he could deal with.[[cite:g18-bbc-fm-live]]",
        "## The Class of 2026",
        "The new chamber was full of new faces: 66 of the Members were elected for the first time.[[cite:g18-senres-election2026]] "
        "Women made up 46 per cent of the Senedd, more than at Westminster or Holyrood.[[cite:g17-nation-class2026]] That carried "
        "on a proud record, for in 2003 the Assembly had been the first parliament in the world to reach gender "
        "parity.[[cite:g17-senedd-research-diversity]] So the bigger Senedd that the reformers planned, with more Members to "
        "examine laws and spending, began its life in a larger Siambr, full of younger faces and new "
        "voices.",
    ],
    cy=[
        "## Siambr fwy",
        "Roedd angen lle i eistedd ar naw deg chwech o Aelodau, ac felly newidiwyd yr adeilad ym Mae Caerdydd cyn diwrnod y "
        "pleidleisio. Tra oedd y gwaith ar droed, cyfarfu’r Aelodau yn yr hen siambr drafod yn Nhŷ Hywel, lle bu’r Cynulliad yn "
        "eistedd o 1999 hyd 2006, ac aeth y byrllysg, o aur, arian a phres, rhodd gan Senedd De Cymru Newydd i nodi agor adeilad "
        "y Senedd yn 2006, gyda hwy.[[cite:g17-bbc-mace-2025]] Ehangwyd y Siambr i 96 o Aelodau, gan ailddefnyddio derw Cymreig "
        "desgiau’r Aelodau cyntaf a’r hen ddrysau derw, gyda llechi o’r un chwarel Gymreig a wasanaethodd yr adeilad yn "
        "2006.[[cite:g08-senedd-siambr]]",
        "## Y cyfrif",
        "Pan gyfrifwyd y pleidleisiau, rhoddodd y drefn newydd ganlyniad yn wahanol i bob un o’i flaen. Enillodd Plaid Cymru 35.4 "
        "y cant o’r bleidlais a 43 o seddau, Reform UK 29.3 y cant a 34, Llafur Cymru 11.1 y cant a 9, y Ceidwadwyr Cymreig 10.7 "
        "y cant a 7, Plaid Werdd Cymru 6.7 y cant a 2, a Democratiaid Rhyddfrydol Cymru 4.5 y cant ac "
        "1.[[cite:g18-senres-election2026]] Dyma’r tro cyntaf i Lafur beidio â bod y blaid fwyaf yn y "
        "Senedd.[[cite:g18-ifg-senedd2026]] Gyda 49 o seddau’n angenrheidiol i gael mwyafrif, galwodd arweinydd Plaid Cymru, Rhun "
        "ap Iorwerth, hyn yn foment a fu 100 mlynedd yn y gwneud, gan gofio sefydlu’r blaid yn "
        "1925.[[cite:g18-guardian-plaid-wins]]",
        "## Prif Weinidog newydd",
        "Tasg fawr gyntaf y Senedd fwy oedd dewis pwy fyddai’n arwain y llywodraeth. Cadarnhawyd Rhun ap Iorwerth yn Brif "
        "Weinidog, arweinydd y llywodraeth Gymreig gyntaf nad oedd Llafur yn ei harwain, a galwodd hyn yn fraint fwyaf ei "
        "fywyd. Wedi i’r Brenin gadarnhau’r warant frenhinol, gwnaeth ei gadarnhad gerbron barnwr yr Uchel Lys, Mrs Ustus "
        "Stacey, y noson honno, a dywedodd, ar ôl aros 100 mlynedd i’w blaid arwain llywodraeth, y gallai ymdopi ag ychydig "
        "oriau eto.[[cite:g18-bbc-fm-live]]",
        "## Dosbarth 2026",
        "Roedd y siambr newydd yn llawn wynebau newydd: etholwyd 66 o’r Aelodau am y tro cyntaf.[[cite:g18-senres-election2026]] "
        "Roedd menywod yn 46 y cant o’r Senedd, mwy nag yn San Steffan neu Holyrood.[[cite:g17-nation-class2026]] Roedd hynny’n "
        "parhau record falch, oherwydd yn 2003 y Cynulliad oedd y senedd gyntaf yn y byd i gyrraedd cydraddoldeb rhwng y "
        "rhywiau.[[cite:g17-senedd-research-diversity]] Felly dechreuodd y Senedd fwy a gynlluniodd y diwygwyr, gyda rhagor o "
        "Aelodau i graffu ar gyfreithiau a gwariant, ei bywyd mewn Siambr fwy, yn llawn wynebau iau a lleisiau "
        "newydd.",
    ],
)


# ================================================================ person: Meurig ap Tewdrig
ADD["person:meurig-ap-tewdrig"] = dict(
    en=[
        "## A Bishop Welcomed Home",
        "The charters of Llandaff do more than list Meurig’s gifts; they let us see him at the great moments of his church. When "
        "Euddogwy was chosen bishop, the witnesses among the laity were King Meurig and his sons Athrwys and Idnerth, with all "
        "the princes of the diocese. When Euddogwy came home from his consecration, King Meurig, with his two sons, his wife "
        "Onbrawst and the abbots of the three monasteries, received him with joy, and they went round the bounds of the church’s "
        "land with the king holding the four Gospels in his hand.[[cite:mth-llandaf-meurig]] Euddogwy was himself a nephew of "
        "Saint Teilo, the son of Buddig, a Breton prince, and of Teilo’s sister Anauued, and he followed his uncle as "
        "bishop.[[cite:ps-euddogwy]]",
        "## The Daughters of Meurig",
        "Meurig’s family reached far beyond his own court, for his daughters were mothers of saints. Gwenonwy was the wife of "
        "Saint Gwyndaf Hen and the mother of Saint Meugant and Saint Henwyn. Her brothers and sisters were Athrwys, king of Gwent, "
        "Comereg, bishop of Llandaff, Ffriog and Idnerth, Anna and Afrella. The Book of Llandaff keeps two records of the gift "
        "of a villa called Guennonoe to the church, near the marsh of Meurig, Pwll Meurig.[[cite:sp-meugan-gwyndaf]] Her son "
        "Meugant, Baring-Gould and Fisher note, is the Maucannus of the Life of Saint David, and in his old age he went to "
        "Bardsey, where he lies buried.[[cite:sp-meugan-lbs]]",
        "## Tydecho of Mawddwy",
        "Another daughter, Anna, married Amwn Ddu, son of Emyr Llydaw, and so became the mother of Saint Samson and of Saint "
        "Tydecho. Tydecho is remembered in a cywydd by the fifteenth-century bard Dafydd Llwyd of Mathafarn, who calls him "
        "the guardian of Mawddwy, one of Heaven’s warriors, an abbot and a relative of King Arthur. His churches are "
        "Llanymawddwy, Mallwyd, Garthbeibio and Cemaes, and most Welsh calendars keep his feast on 17 "
        "December.[[cite:sp-tydecho-lbs]] So in the hills of Meirionnydd, far from Gwent, a grandson of Meurig was honoured as "
        "Arthur’s kinsman, and the bards of a later age remembered the house of Tewdrig in the same breath as the king "
        "whose father, in Welsh tradition, Meurig was.",
    ],
    cy=[
        "## Croesawu esgob adref",
        "Mae siarteri Llandaf yn gwneud mwy na rhestru rhoddion Meurig; maent yn gadael inni ei weld ar adegau mawr ei eglwys. "
        "Pan ddewiswyd Euddogwy yn esgob, y tystion o blith y lleygwyr oedd y Brenin Meurig a’i feibion Athrwys ac Idnerth, "
        "gyda holl dywysogion yr esgobaeth. Pan ddaeth Euddogwy adref o’i gysegru, derbyniodd y Brenin Meurig, gyda’i ddau "
        "fab, ei wraig Onbrawst ac abadau’r tair mynachlog, ef yn llawen, ac aethant o amgylch terfynau tir yr eglwys gyda’r "
        "brenin yn dal y pedair Efengyl yn ei law.[[cite:mth-llandaf-meurig]] Roedd Euddogwy ei hun yn nai i Sant Teilo, yn "
        "fab i Fuddig, tywysog o Lydaw, ac i Anauued, chwaer Teilo, a dilynodd ei ewythr yn esgob.[[cite:ps-euddogwy]]",
        "## Merched Meurig",
        "Cyrhaeddai teulu Meurig ymhell y tu hwnt i’w lys ei hun, oherwydd roedd ei ferched yn famau i seintiau. Gwenonwy oedd "
        "gwraig Sant Gwyndaf Hen a mam Sant Meugant a Sant Henwyn. Ei brodyr a’i chwiorydd oedd Athrwys, brenin Gwent, "
        "Comereg, esgob Llandaf, Ffriog ac Idnerth, Anna ac Afrella. Mae Llyfr Llandaf yn cadw dau gofnod o roi fila o’r enw "
        "Guennonoe i’r eglwys, ger cors Meurig, Pwll Meurig.[[cite:sp-meugan-gwyndaf]] Ei mab Meugant, medd Baring-Gould a "
        "Fisher, yw Maucannus Buchedd Dewi Sant, ac yn ei henaint aeth i Enlli, lle mae wedi’i gladdu.[[cite:sp-meugan-lbs]]",
        "## Tydecho o Fawddwy",
        "Priododd merch arall, Anna, ag Amwn Ddu, mab Emyr Llydaw, a daeth felly’n fam i Sant Samson ac i Sant Tydecho. Cofir "
        "Tydecho mewn cywydd gan fardd o’r bymthegfed ganrif, Dafydd Llwyd o Fathafarn, sy’n ei alw’n warcheidwad Mawddwy, yn "
        "un o ryfelwyr y Nef, yn abad ac yn berthynas i’r Brenin Arthur. Ei eglwysi yw Llanymawddwy, Mallwyd, Garthbeibio a "
        "Chemaes, ac mae’r rhan fwyaf o’r calendrau Cymreig yn cadw ei ŵyl ar 17 Rhagfyr.[[cite:sp-tydecho-lbs]] Felly ym "
        "mryniau Meirionnydd, ymhell o Went, anrhydeddwyd ŵyr i Feurig fel câr i Arthur, a chofiai beirdd oes ddiweddarach dŷ "
        "Tewdrig yn yr un anadl â’r brenin yr oedd Meurig, yn ôl traddodiad Cymru, yn dad iddo.",
    ],
)


# ================================================================ place: Blaenavon
ADD["place:blaenavon"] = dict(
    en=[
        "## Families of Stack Square",
        "The houses beside the furnaces tell of the people who came to work them. Stack Square was first called Shop Square, "
        "and took its new name when a boiler stack was built in the middle of it in 1853.[[cite:te-stack-coflein]] Cadw has "
        "furnished two cottages in Engine Row as the homes of working families. Number 1 is set out as in 1790, the home of an "
        "experienced ironworker from Ironbridge in Shropshire, drawn by housing that was good for its time, with his wife and "
        "baby. Number 2 is set out as about 1841, when the census found the Macarthy family, emigrants from County Cork, in a "
        "cottage in the row: four adults, four children and a baby, with Timothy Macarthy and his sons Timothy and Thomas "
        "working as fillers. Irish newspapers line its walls, and a Welsh carthen, probably from the Tregaron area, lies on "
        "the bed.[[cite:te-blaen-cadw]]",
        "## The Pit on the Hill",
        "As the age of iron gave way to the age of coal, the town’s life moved up the hill to Big Pit. Its shaft was sunk about "
        "1860 and deepened in 1880, and its steel headframe replaced a wooden one in 1921.[[cite:g76-coflein-bigpit]] Big Pit was "
        "the town’s most important colliery: more than a thousand people worked there in 1910 and more than 1,300 at its peak, "
        "raising over a quarter of a million tons of coal a year.[[cite:f19b-gac-bigpit]] Horses worked below ground too, about "
        "300 in Blaenafon’s mines and 72 at Big Pit at the start of the twentieth century, mostly Welsh Cobs; the last "
        "underground horse at Big Pit came up in 1972.[[cite:f19b-nmw-horses]]",
        "## A Mine That Became a Museum",
        "The shaft wound coal until 1973 and carried the miners until 1976, and Big Pit reopened as a museum in 1983. Cadw lists "
        "it at Grade II* as the most complete mine of its kind left in south Wales.[[cite:g76-cadw-bigpit]] In 2005 it won the "
        "Gulbenkian prize.[[cite:g76-guardian-gulbenkian]] The town around it has kept its story alive in words as well: the "
        "novelist Alexander Cordell settled in 1950 around Blaenafon, Ebbw Vale and Tredegar, now known as Cordell country, and "
        "gave a huge lift to popular interest in the history of industrial south Wales.[[cite:f22c-ind-cordell]] Once home to "
        "25,000 people, Blaenafon had about 6,000 when it became a book town in 2003,[[cite:g72-bbc-booktown]] and its "
        "furnaces, terraces and pit still stand together as one of the finest landscapes of iron and coal in the "
        "world.[[cite:g09-cadw-blaenavon-whs]]",
    ],
    cy=[
        "## Teuluoedd Stack Square",
        "Mae’r tai wrth ymyl y ffwrneisi’n sôn am y bobl a ddaeth i’w gweithio. Shop Square oedd enw cyntaf Stack Square, a "
        "chafodd ei enw newydd pan godwyd simnai boeler yn ei ganol yn 1853.[[cite:te-stack-coflein]] Mae Cadw wedi dodrefnu "
        "dau fwthyn yn Engine Row fel cartrefi teuluoedd gwaith. Mae rhif 1 wedi’i osod fel yn 1790, cartref gweithiwr haearn "
        "profiadol o Ironbridge yn Swydd Amwythig, a ddenwyd gan dai a oedd yn dda yn eu hoes, gyda’i wraig a’u baban. Mae "
        "rhif 2 wedi’i osod fel tua 1841, pan gafodd y cyfrifiad deulu Macarthy, ymfudwyr o Swydd Corc, mewn bwthyn yn y rhes: "
        "pedwar oedolyn, pedwar plentyn a baban, gyda Timothy Macarthy a’i feibion Timothy a Thomas yn gweithio’n llenwyr. Mae "
        "papurau newydd Gwyddelig ar ei waliau, a charthen Gymreig, o ardal Tregaron yn ôl pob tebyg, ar y "
        "gwely.[[cite:te-blaen-cadw]]",
        "## Y pwll ar y bryn",
        "Wrth i oes yr haearn ildio i oes y glo, symudodd bywyd y dref i fyny’r bryn i’r Pwll Mawr. Suddwyd ei siafft tua 1860 "
        "a’i dyfnhau yn 1880, a daeth ffrâm ddur yn lle’r hen un bren yn 1921.[[cite:g76-coflein-bigpit]] Y Pwll Mawr oedd "
        "glofa bwysicaf y dref: roedd dros fil o bobl yn gweithio yno yn 1910 a thros 1,300 ar ei anterth, yn codi dros chwarter "
        "miliwn tunnell o lo y flwyddyn.[[cite:f19b-gac-bigpit]] Gweithiai ceffylau dan ddaear hefyd, tua 300 ym mhyllau "
        "Blaenafon a 72 yn y Pwll Mawr ar ddechrau’r ugeinfed ganrif, Cobiau Cymreig gan mwyaf; daeth y ceffyl tanddaear olaf "
        "i fyny o’r Pwll Mawr yn 1972.[[cite:f19b-nmw-horses]]",
        "## Pwll a ddaeth yn amgueddfa",
        "Bu’r siafft yn codi glo hyd 1973 ac yn cario’r glowyr hyd 1976, ac ailagorodd y Pwll Mawr yn amgueddfa yn 1983. Mae "
        "Cadw yn ei restru’n Radd II* fel y pwll mwyaf cyflawn o’i fath sydd ar ôl yn ne Cymru.[[cite:g76-cadw-bigpit]] Yn 2005 "
        "enillodd wobr Gulbenkian.[[cite:g76-guardian-gulbenkian]] Mae’r dref o’i gwmpas wedi cadw’i stori’n fyw mewn geiriau "
        "hefyd: ymgartrefodd y nofelydd Alexander Cordell yn 1950 o gwmpas Blaenafon, Glynebwy a Thredegar, a elwir bellach yn "
        "wlad Cordell, a rhoddodd hwb mawr i ddiddordeb pobl yn hanes diwydiannol de Cymru.[[cite:f22c-ind-cordell]] Ar un "
        "adeg roedd 25,000 o bobl yn byw ym Mlaenafon; roedd tua 6,000 pan ddaeth yn dref lyfrau yn 2003,"
        "[[cite:g72-bbc-booktown]] ac mae ei ffwrneisi, ei rhesi a’i phwll yn dal i sefyll gyda’i gilydd fel un o dirweddau "
        "haearn a glo gorau’r byd.[[cite:g09-cadw-blaenavon-whs]]",
    ],
)


# ================================================================ battle: Rebecca Riots
ADD["battle:rebecca"] = dict(
    en=[
        "## The Four Gates of Whitland",
        "The first blow at Efail-wen grew out of a quarrel over new gates on the parish roads. By March 1839 four extra gates "
        "had been finished near Whitland, at Cefnbralam crossroads, Llanfallteg, Cwmfelinboeth and Pantycaws near Efail-wen. "
        "The farmers now had to pay heavy tolls to haul lime and culm, the ordinary fuel of the district, over roads they had "
        "kept up themselves and which had always been free. When their petitions went unheard, they formed a league. Henry "
        "Tobit Evans, writing in 1910, tells how at Efail-wen and Whitland it was decided that the men would wear women’s "
        "dresses, blacken their faces and put fern in their white caps, and that their leader, called ‘Rebecca’, would always "
        "ride on horseback.[[cite:td2711a-evans-rebecca]]",
        "## The Farmers’ Demands",
        "By the summer of 1843 Rebecca spoke for far more than the price of a gate. When the crowd marched on Carmarthen on 19 "
        "June, a band led the way, and some carried brooms ‘with which to sweep the foundations of the toll-houses and the "
        "Workhouse’, with about 300 farmers on horseback in the rear. Outside the town they read out their complaints: all the "
        "turnpike gates in the county to go, the tithe to be abolished, the Poor Law to be wholly changed, church rates to end "
        "and rents to be fairly set.[[cite:rr-spectator-1843]]",
        "## Rebecca in the Hills",
        "From the south-west the movement spread as far as Radnorshire. On 22 September 1843 the Pen-y-pistyll gate on the north "
        "road from Rhayader was attacked, and two days later the Llangurig gates were destroyed. At about one in the morning on "
        "29 September forty or fifty people in women’s clothes sawed off the gateposts of the bridge gates at Cwmdeuddwr, "
        "smashed the gates and threw the pieces into the river. Many said they knew who Rebecca was, but nobody told.[[cite:t10t3-powys-rebecca]]",
        "## A Gate Kept for Ever",
        "One gate of the kind Rebecca fought now stands safe for all to see. The tollhouse from Penparcau, near Aberystwyth, "
        "was built in 1771 for £40, and its first gatekeeper was David Jones of Dihewid. It took about a quarter of all the "
        "tolls in the county and stayed open until 1889. It was moved to St Fagans in 1962 and opened there in "
        "1968.[[cite:rr-tollhouse]] The story lived on in other ways too: Dylan Thomas wrote a screenplay, Rebecca’s Daughters, "
        "filmed with Peter O’Toole and released in 1992.[[cite:g41-empire-rebecca]] So the farmers who rode out by night "
        "from Efail-wen are remembered still, in museum, on screen and in the fairer roads that followed.",
    ],
    cy=[
        "## Pedair tollborth Hendy-gwyn",
        "Tyfodd yr ergyd gyntaf yn Efail-wen o ffrae am dollbyrth newydd ar ffyrdd y plwyf. Erbyn mis Mawrth 1839 roedd pedair "
        "tollborth ychwanegol wedi’u gorffen ger Hendy-gwyn, yng nghroesffordd Cefnbralam, Llanfallteg, Cwmfelinboeth a "
        "Phantycaws ger Efail-wen. Bellach roedd rhaid i’r ffermwyr dalu tollau trwm i gludo calch a chwlwm, tanwydd arferol yr "
        "ardal, ar hyd ffyrdd yr oeddent wedi’u cynnal eu hunain ac a fu erioed yn rhydd. Pan anwybyddwyd eu deisebau, "
        "ffurfiwyd cynghrair ganddynt. Mae Henry Tobit Evans, yn ysgrifennu yn 1910, yn adrodd sut y penderfynwyd yn "
        "Efail-wen a Hendy-gwyn y byddai’r dynion yn gwisgo dillad merched, yn duo’u hwynebau ac yn rhoi rhedyn yn eu capiau "
        "gwyn, ac y byddai eu harweinydd, a elwid yn ‘Rebecca’, bob amser ar gefn ceffyl.[[cite:td2711a-evans-rebecca]]",
        "## Gofynion y ffermwyr",
        "Erbyn haf 1843 roedd Rebecca’n siarad dros lawer mwy na phris tollborth. Pan orymdeithiodd y dyrfa ar Gaerfyrddin ar "
        "19 Mehefin, roedd band ar y blaen, a rhai’n cario ysgubau i ysgubo sylfeini’r tollai a’r Wyrcws, gyda thua 300 o "
        "ffermwyr ar gefn ceffylau yn y cefn. Y tu allan i’r dref darllenwyd eu cwynion: dileu holl dollbyrth y sir, diddymu’r "
        "degwm, newid Deddf y Tlodion yn llwyr, rhoi terfyn ar drethi’r eglwys a gosod rhenti’n deg.[[cite:rr-spectator-1843]]",
        "## Rebecca yn y bryniau",
        "O’r de-orllewin lledodd y mudiad mor bell â Sir Faesyfed. Ar 22 Medi 1843 ymosodwyd ar dollborth Pen-y-pistyll ar y "
        "ffordd ogleddol o Raeadr Gwy, a deuddydd yn ddiweddarach dinistriwyd tollbyrth Llangurig. Tua un o’r gloch y bore ar "
        "29 Medi llifiodd deugain neu hanner cant o bobl mewn dillad merched byst tollbyrth y bont yng Nghwmdeuddwr, malu’r "
        "gatiau a thaflu’r darnau i’r afon. Dywedai llawer eu bod yn gwybod pwy oedd Rebecca, ond ni ddywedodd neb."
        "[[cite:t10t3-powys-rebecca]]",
        "## Tollborth a gadwyd am byth",
        "Mae un dollborth o’r math y bu Rebecca’n ei hymladd bellach yn ddiogel i bawb ei gweld. Codwyd tollty Penparcau, ger "
        "Aberystwyth, yn 1771 am £40, a’i geidwad cyntaf oedd David Jones o Ddihewyd. Câi tua chwarter holl dollau’r sir, a bu "
        "ar agor hyd 1889. Symudwyd ef i Sain Ffagan yn 1962 a’i agor yno yn 1968.[[cite:rr-tollhouse]] Bu’r stori fyw mewn "
        "ffyrdd eraill hefyd: ysgrifennodd Dylan Thomas sgript ffilm, Rebecca’s Daughters, a ffilmiwyd gyda Peter O’Toole ac a "
        "ryddhawyd yn 1992.[[cite:g41-empire-rebecca]] Felly cofir o hyd y ffermwyr a farchogodd allan liw nos o Efail-wen, "
        "mewn amgueddfa, ar sgrin ac yn y ffyrdd tecach a ddilynodd.",
    ],
)


# ================================================================ event: S4C goes on air
ADD["event:S4C goes on air"] = dict(
    en=[
        "## The Long Road to the Fourth Channel",
        "That first evening was the end of a long campaign. In 1977 the Annan Committee had backed a Welsh service that would "
        "‘lead to social and cultural harmony in Wales’.[[cite:g16-tbs-s4c]] In the 1979 election the Conservatives promised "
        "plainly to set up a Welsh-language channel, but within months the Home Secretary, William Whitelaw, changed his mind, "
        "and Welsh programmes were to stay split between a BBC channel and a commercial one. Gwynfor Evans announced that unless "
        "the plan was restored he would fast to the death. The Archbishop of Wales, Lord Cledwyn and Sir Goronwy Daniel went to "
        "the government and asked for the first scheme to be brought back, and S4C was born.[[cite:g16-guardian-gwynfor]] In "
        "October 1980 the government announced its new plans.[[cite:g16-tbs-s4c]]",
        "## How the Channel Was Built",
        "The new channel was given its own authority, the Welsh Fourth Channel Authority, answerable to Parliament like the IBA "
        "and the BBC. It was to show its Welsh programmes mainly at peak hours, with as many Channel 4 programmes as possible "
        "around them. The BBC and HTV, which between them had made more than fifteen hours a week of Welsh programmes, supplied "
        "most of the new hours, with independent producers beside them. S4C began with 22 hours a week and grew to 25, and "
        "its first director, Owen Edwards, said its programmes would have to win viewers on their merit. It brought on new "
        "talent and more than forty independent companies.[[cite:g16-tbs-s4c]] On the first night, Euryn Ogwen Williams, its "
        "first head of programmes, remembered, about 200,000 people watched, more than were watching BBC2.[[cite:g16-cst-euryn]]",
        "## Stories on the Screen",
        "Those independent companies soon brought the books of Wales to the screen. Caradog Prichard’s novel Un Nos Ola Leuad, "
        "published in 1961 and later a Penguin Classic translated into eight languages, was adapted by Endaf Emlyn and Gwenlyn "
        "Parry, and in 1991 the film was shown on S4C.[[cite:g54-walesonline-cprc]] More than forty years after the first "
        "evening the channel is still making new things in Cymraeg: Y Llais, its own version of The Voice, came to the screen "
        "in 2025 with Sir Bryn Terfel among its coaches.[[cite:g60-at-yllais]] So the channel that a nation fought for in 1980 "
        "has gone on doing what its makers hoped, putting the life of Wales on the screen in its own language.",
    ],
    cy=[
        "## Y ffordd hir at y bedwaredd sianel",
        "Roedd y noson gyntaf honno’n ddiwedd ymgyrch hir. Yn 1977 roedd Pwyllgor Annan wedi cefnogi gwasanaeth Cymraeg a "
        "fyddai’n arwain at gytgord cymdeithasol a diwylliannol yng Nghymru.[[cite:g16-tbs-s4c]] Yn etholiad 1979 addawodd y "
        "Ceidwadwyr yn glir sefydlu sianel Gymraeg, ond o fewn misoedd newidiodd yr Ysgrifennydd Cartref, William Whitelaw, ei "
        "feddwl, ac roedd rhaglenni Cymraeg i aros ar wasgar rhwng sianel y BBC ac un fasnachol. Cyhoeddodd Gwynfor Evans, oni "
        "bai fod y cynllun yn cael ei adfer, y byddai’n ymprydio hyd angau. Aeth Archesgob Cymru, yr Arglwydd Cledwyn a Syr "
        "Goronwy Daniel at y llywodraeth a gofyn am adfer y cynllun cyntaf, a ganed S4C.[[cite:g16-guardian-gwynfor]] Ym mis "
        "Hydref 1980 cyhoeddodd y llywodraeth ei chynlluniau newydd.[[cite:g16-tbs-s4c]]",
        "## Sut yr adeiladwyd y sianel",
        "Rhoddwyd awdurdod ei hun i’r sianel newydd, Awdurdod Sianel Pedwar Cymru, yn atebol i’r Senedd fel yr IBA a’r BBC. "
        "Roedd i ddangos ei rhaglenni Cymraeg yn bennaf yn yr oriau brig, gyda chymaint o raglenni Channel 4 ag oedd modd o’u "
        "cwmpas. Y BBC a HTV, a oedd rhyngddynt wedi gwneud dros bymtheg awr yr wythnos o raglenni Cymraeg, a gyflenwodd y rhan "
        "fwyaf o’r oriau newydd, gyda chynhyrchwyr annibynnol wrth eu hochr. Dechreuodd S4C gyda 22 awr yr wythnos a thyfu i 25, "
        "a dywedodd ei chyfarwyddwr cyntaf, Owen Edwards, y byddai’n rhaid i’w rhaglenni ennill gwylwyr ar eu teilyngdod. Daeth "
        "â thalent newydd a dros ddeugain o gwmnïau annibynnol.[[cite:g16-tbs-s4c]] Ar y noson gyntaf, cofiai Euryn Ogwen "
        "Williams, ei phennaeth rhaglenni cyntaf, roedd tua 200,000 o bobl yn gwylio, mwy nag a oedd yn gwylio BBC2."
        "[[cite:g16-cst-euryn]]",
        "## Straeon ar y sgrin",
        "Cyn hir daeth y cwmnïau annibynnol hynny â llyfrau Cymru i’r sgrin. Addaswyd nofel Caradog Prichard, Un Nos Ola Leuad, "
        "a gyhoeddwyd yn 1961 ac a ddaeth wedyn yn Glasur Penguin wedi’i chyfieithu i wyth iaith, gan Endaf Emlyn a Gwenlyn "
        "Parry, ac yn 1991 dangoswyd y ffilm ar S4C.[[cite:g54-walesonline-cprc]] Dros ddeugain mlynedd ar ôl y noson gyntaf "
        "mae’r sianel yn dal i greu pethau newydd yn Gymraeg: daeth Y Llais, ei fersiwn hi o The Voice, i’r sgrin yn 2025 gyda "
        "Syr Bryn Terfel ymhlith yr hyfforddwyr.[[cite:g60-at-yllais]] Felly mae’r sianel yr ymladdodd cenedl drosti yn 1980 "
        "wedi dal ati i wneud yr hyn a obeithiai ei chrewyr, gan roi bywyd Cymru ar y sgrin yn ei hiaith ei hun.",
    ],
)


# ================================================================ person: Sir John Owen
_c("f32a-dwb-maurice", ("DWB", "Y Bywgraffiadur"), "MAURICE, Sir WILLIAM (1542–1622), politician",
   ("Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
   ("By A. H. Dodd. Sir William Maurice of Clenennau (house built about 1550) built up the largest compact freehold estate "
    "in south Caernarfonshire; his first marriage brought in Porkington (Brogyntyn); in James I’s first parliament he spoke "
    "for union with Scotland as Great Britain, which appealed to him as a Welsh patriot; the bard Richard Owen called him "
    "‘penn plaid brytaniaid’; he died 10 August 1622 and his tombstone is in Penmorfa church; his granddaughter Elin, widow "
    "of John Owen of Bodsilin, Walsingham’s secretary, was mother of Sir John Owen (1600–1666), heir to Clenennau, and "
    "William Owen (1607–1670), heir to Porkington; the Clenennau Letters and Papers are in the Brogyntyn collection at the "
    "National Library (calendar, 1947).",
    "Gan A. H. Dodd. Adeiladodd Syr William Maurice o Glenennau (codwyd y tŷ tua 1550) yr ystad rydd-ddaliad gryno fwyaf yn "
    "ne Sir Gaernarfon; daeth Porkington (Brogyntyn) drwy ei briodas gyntaf; yn senedd gyntaf Iago I siaradodd dros uno â’r "
    "Alban dan yr enw Prydain Fawr, a apeliai ato fel gwladgarwr Cymreig; galwodd y bardd Richard Owen ef yn ‘penn plaid "
    "brytaniaid’; bu farw 10 Awst 1622 ac mae ei garreg fedd yn eglwys Penmorfa; ei wyres Elin, gweddw John Owen o Fodsilin, "
    "ysgrifennydd Walsingham, oedd mam Syr John Owen (1600–1666), etifedd Clenennau, a William Owen (1607–1670), etifedd "
    "Porkington; mae Llythyrau a Phapurau Clenennau yng nghasgliad Brogyntyn yn y Llyfrgell Genedlaethol (calendr, 1947)."),
   "https://biography.wales/article/s-MAUR-WIL-1542")

ADD["person:sir-john-owen"] = dict(
    en=[
        "## The House He Was Born To",
        "The loyalty that carried Sir John Owen to Bristol and Conwy was bred in him at Clenennau. The house was built about "
        "1550, and his great-grandfather, Sir William Maurice, made its lands the largest compact freehold estate in south "
        "Caernarfonshire. In the last years of Elizabeth the running of the shire was all but shared between Gwydir and "
        "Clenennau. In the first parliament of James I, Sir William spoke for the union with Scotland under the name of Great "
        "Britain, which appealed to him as a Welsh patriot, and the bard Richard Owen called him ‘penn plaid brytaniaid’, head "
        "of the party of the Britons. He died on 10 August 1622 and lies in Penmorfa church, where his great-grandson would one "
        "day be remembered too.[[cite:f32a-dwb-maurice]]",
        "## Two Brothers, Two Castles",
        "Sir William’s heiress was his granddaughter Elin, the widow of John Owen of Bodsilin in Anglesey, secretary to Sir "
        "Francis Walsingham. Her sons were John, heir to Clenennau, and William, born in 1607, heir to Porkington, now "
        "Brogyntyn.[[cite:f32a-dwb-maurice]] In the war both brothers held castles for the king. In the spring of 1646, after "
        "Chester fell, Harlech was safe in the keeping of Colonel William Owen of Brogyntyn, and Conwy, Denbigh, Rhuddlan and "
        "Harlech were the last places held for the king in north Wales.[[cite:ha-phil-1646]] William held Harlech even after his "
        "brother left Conwy. When its little garrison, with 28 common soldiers, surrendered on 15 March 1647, Harlech was the "
        "last royalist stronghold of all to fall, and its fall marked the end of the war.[[cite:ha-tay-civil]]",
        "## Friends at Denbigh",
        "Two years later Sir John was in arms again. ‘In Carnarvonshire,’ wrote John Roland Phillips, ‘the restless spirit of "
        "Sir John Owen was once more roused.’ The fight of 5 June 1648 was on the plain near the seaside between Aber and "
        "Bangor, and from there Sir John was taken to Denbigh Castle, where Major Dolben, Captain Parry, Captain Chambres and "
        "others tried to rescue him.[[cite:bt4-phillips1-1648]] The rescue failed, but such friends tell of the loyalty he "
        "drew from the men of the north. The letters of his house, the Clenennau Letters and Papers, are kept today in the "
        "Brogyntyn collection at the National Library of Wales,[[cite:f32a-dwb-maurice]] where the story of the king’s "
        "soldier of Gwynedd can still be read in his family’s own hands.",
    ],
    cy=[
        "## Y tŷ y ganed ef iddo",
        "Magwyd ynddo yng Nghlenennau y teyrngarwch a aeth â Syr John Owen i Fryste ac i Gonwy. Codwyd y tŷ tua 1550, a "
        "gwnaeth ei hen daid, Syr William Maurice, ei diroedd yn ystad rydd-ddaliad gryno fwyaf de Sir Gaernarfon. Ym "
        "mlynyddoedd olaf Elisabeth roedd llywodraeth y sir bron wedi’i rhannu rhwng Gwydir a Chlenennau. Yn senedd gyntaf "
        "Iago I siaradodd Syr William dros uno â’r Alban dan yr enw Prydain Fawr, a apeliai ato fel gwladgarwr Cymreig, a "
        "galwodd y bardd Richard Owen ef yn ‘penn plaid brytaniaid’. Bu farw ar 10 Awst 1622 ac mae’n gorwedd yn eglwys "
        "Penmorfa, lle byddai ei or-ŵyr hefyd yn cael ei gofio un dydd.[[cite:f32a-dwb-maurice]]",
        "## Dau frawd, dau gastell",
        "Etifeddes Syr William oedd ei wyres Elin, gweddw John Owen o Fodsilin ym Môn, ysgrifennydd Syr Francis Walsingham. Ei "
        "meibion oedd John, etifedd Clenennau, a William, a aned yn 1607, etifedd Porkington, sef Brogyntyn heddiw."
        "[[cite:f32a-dwb-maurice]] Yn y rhyfel daliodd y ddau frawd gestyll dros y brenin. Yng ngwanwyn 1646, wedi i Gaer "
        "syrthio, roedd Harlech yn ddiogel yng ngofal y Cyrnol William Owen o Frogyntyn, a Chonwy, Dinbych, Rhuddlan a Harlech "
        "oedd y lleoedd olaf a ddelid dros y brenin yn y gogledd.[[cite:ha-phil-1646]] Daliodd William Harlech hyd yn oed wedi "
        "i’w frawd adael Conwy. Pan ildiodd ei garsiwn bychan, gyda 28 o filwyr cyffredin, ar 15 Mawrth 1647, Harlech oedd yr "
        "olaf o holl gadarnleoedd y brenin i syrthio, a’i chwymp a nododd ddiwedd y rhyfel.[[cite:ha-tay-civil]]",
        "## Cyfeillion yn Ninbych",
        "Ddwy flynedd yn ddiweddarach roedd Syr John dan arfau eto. Yn Sir Gaernarfon, ysgrifennodd John Roland Phillips, "
        "cynhyrfwyd ysbryd aflonydd Syr John Owen unwaith eto. Bu’r frwydr ar 5 Mehefin 1648 ar y gwastad ger glan y môr "
        "rhwng Aber a Bangor, ac oddi yno aed â Syr John i Gastell Dinbych, lle ceisiodd yr Uwchgapten Dolben, y Capten Parry, "
        "y Capten Chambres ac eraill ei achub.[[cite:bt4-phillips1-1648]] Methodd yr ymgais, ond mae cyfeillion o’r fath yn "
        "dangos y teyrngarwch a enynnai ymhlith gwŷr y gogledd. Cedwir llythyrau ei dŷ, Llythyrau a Phapurau Clenennau, heddiw "
        "yng nghasgliad Brogyntyn yn Llyfrgell Genedlaethol Cymru,[[cite:f32a-dwb-maurice]] lle gellir darllen o hyd stori "
        "milwr y brenin yng Ngwynedd yn llaw ei deulu ei hun.",
    ],
)


# ================================================================ person: Teyrnon
ADD["person:teyrnon"] = dict(
    en=[
        "## Nant Teyrnon",
        "Teyrnon rode home to Gwent, and Gwent may have kept his name ever since. Sir John Edward Lloyd tells how Strata Florida "
        "sent out its first colony of monks to Nant Teyrnon, a couple of miles from Caerleon, where they founded the house known "
        "as the abbey of Caerleon or of Llantarnam, set up, it seems, in 1179 by the bounty of a Welsh prince, Hywel ab Iorwerth "
        "of Caerleon. Nant Teyrnon, Lloyd adds, perhaps took its name from Teyrnon Twrf Liant, lord of Gwent Is Coed in the "
        "Mabinogion.[[cite:f21a-lloyd2-llantarnam]] Monastic Wales gives the day of the founding as 22 July 1179, and records "
        "that the community stood with Owain Glyndŵr in his rising.[[cite:g09-monwales-llantarnam]]",
        "## A Book Written Near His Home",
        "If Lloyd is right, the valley of Teyrnon may also have been a place where the old poetry of Wales was copied. The "
        "Book of Taliesin, now Peniarth MS 2 at the National Library of Wales, was written on vellum by a single scribe in the "
        "first half of the fourteenth century, and Marged Haycock suggests that it came from a monastic scriptorium, possibly "
        "Llantarnam or Cwm Hir.[[cite:cg-wag-book]] Among its poems is one called Kadeir Teyrnon, ‘the chair of the "
        "prince’,[[cite:f21a-wcd-elffin]] whose title carries the same old word, teyrnon, a great lord, that is Teyrnon’s own "
        "name.",
        "## The Fame of His Foster-Son",
        "The boy Teyrnon raised at his door went on to great fame in the poems and pedigrees. As Peter Bartrum gathers in his "
        "Welsh Classical Dictionary, the name Teyrnon gave him, Gwri Wallt Euryn, appears in Culhwch and Olwen as Gware Gwallt "
        "Eurin among the men of Arthur’s court. A triad remembers him as one of the Three Powerful Swineherds of the Island of "
        "Britain, for he kept the swine of Pendaran Dyfed, his other foster-father, in Glyn Cuch in Emlyn. The Stanzas of the "
        "Graves in the Black Book of Carmarthen say that ‘at Aber Gwenoli is the grave of Pryderi’, and Dafydd ap Gwilym could "
        "call all Dyfed ‘Pryderi dir’, Pryderi’s land.[[cite:f30c-wcd-pryderi]] All that fame began on the night Teyrnon kept "
        "watch over his mare, and with the honest choice he made to give the boy back.",
    ],
    cy=[
        "## Nant Teyrnon",
        "Marchogodd Teyrnon adref i Went, ac efallai i Went gadw’i enw byth oddi ar hynny. Mae Syr John Edward Lloyd yn adrodd "
        "sut yr anfonodd Ystrad Fflur ei nythfa gyntaf o fynaich i Nant Teyrnon, ryw ddwy filltir o Gaerllion, lle sefydlasant y "
        "tŷ a adwaenid fel abaty Caerllion neu Lantarnam, a godwyd, mae’n debyg, yn 1179 drwy haelioni tywysog o Gymro, Hywel ab "
        "Iorwerth o Gaerllion. Efallai, ychwanega Lloyd, i Nant Teyrnon gael ei enw oddi wrth Teyrnon Twrf Liant, arglwydd Gwent "
        "Is Coed yn y Mabinogion.[[cite:f21a-lloyd2-llantarnam]] Mae Mynachlogydd Cymru yn rhoi dydd y sefydlu fel 22 Gorffennaf "
        "1179, ac yn cofnodi i’r gymuned sefyll gydag Owain Glyndŵr yn ei wrthryfel.[[cite:g09-monwales-llantarnam]]",
        "## Llyfr a ysgrifennwyd ger ei gartref",
        "Os yw Lloyd yn iawn, efallai fod dyffryn Teyrnon hefyd yn lle y copïwyd hen farddoniaeth Cymru. Ysgrifennwyd Llyfr "
        "Taliesin, sef Llawysgrif Peniarth 2 yn Llyfrgell Genedlaethol Cymru heddiw, ar femrwn gan un copïydd yn hanner cyntaf y "
        "bedwaredd ganrif ar ddeg, ac mae Marged Haycock yn awgrymu iddo ddod o ysgrifdy mynachlog, Llantarnam neu Gwm Hir efallai."
        "[[cite:cg-wag-book]] Ymhlith ei gerddi mae un o’r enw Kadeir Teyrnon, cadair y teyrn,[[cite:f21a-wcd-elffin]] y mae "
        "ei theitl yn cario’r un hen air, teyrnon, arglwydd mawr, sef enw Teyrnon ei hun.",
        "## Bri ei fab maeth",
        "Aeth y bachgen a fagodd Teyrnon ar ôl ei gael wrth y drws ymlaen i fri mawr yn y cerddi a’r achau. Fel y casgla Peter "
        "Bartrum yn ei Welsh Classical Dictionary, mae’r enw a roddodd Teyrnon iddo, Gwri Wallt Euryn, yn ymddangos yn Culhwch ac "
        "Olwen fel Gware Gwallt Eurin ymhlith gwŷr llys Arthur. Mae triawd yn ei gofio fel un o Dri Gwrddfeichiad Ynys "
        "Prydain, oherwydd cadwodd foch Pendaran Dyfed, ei dad maeth arall, yng Nglyn Cuch yn Emlyn. Dywed Englynion y Beddau yn "
        "Llyfr Du Caerfyrddin mai yn Aber Gwenoli y mae bedd Pryderi, a gallai Dafydd ap Gwilym alw Dyfed gyfan yn ‘Pryderi "
        "dir’.[[cite:f30c-wcd-pryderi]] Dechreuodd yr holl fri hwnnw ar y noson y gwyliodd Teyrnon dros ei gaseg, a chyda’r "
        "dewis gonest a wnaeth i roi’r bachgen yn ôl.",
    ],
)


# ================================================================ person: Eigr
ADD["person:eigr"] = dict(
    en=[
        "## Another Sister’s Saints",
        "Eigr’s family reached into the church as well as into Arthur’s court. Goleuddydd and Rieingulid were not her only "
        "sisters. The Descent of the Saints of Wales names another daughter of Amlawdd Wledig, the mother of a whole house of "
        "saints: ‘Tyfrydawg, and Dier, and Tyrnawg, and Tudyr were sons of Arwystl gloff; and Marchell their sister was of "
        "Diwanedd; the daughter of Amlawdd Wledig was their mother.’[[cite:sp-marchell-bonedd]] The older genealogies call her "
        "Tywanwedd. Baring-Gould and Fisher write that Marchell is the patron of Whitchurch, the old parish church of Denbigh, "
        "once called Llanfarchell, and that her brothers Teyrnog and Deifer are the patrons of the next parishes, Llandyrnog and "
        "Bodfari, where the three, it may be believed, settled in the Vale of Clwyd to lead the life of "
        "hermits.[[cite:sp-marchell-lbs]] So the nephews and niece of Arthur’s mother are still honoured in the churches of the "
        "north-east.",
        "## Uthr Before Geoffrey",
        "Eigr’s husband was known to the Welsh long before Geoffrey of Monmouth wrote. In the Black Book poem that begins ‘Who is "
        "the porter’, Mabon son of Modron is the ‘servant of Uthr Bendragon’. An early triad counts the Enchantment of Uthr "
        "Bendragon one of the Three Great Enchantments of the Island of Britain, and the Book of Taliesin keeps an elegy, "
        "Marwnat Vthyr Pen, which speaks of ‘a ninth share in Arthur’s valour’. Peter Bartrum points out that a poem which owes "
        "nothing to Geoffrey calls Eliwlod, son of Madog son of Uthr, the nephew of Arthur, which shows that Uthr was held to be "
        "Arthur’s father before Geoffrey wrote.[[cite:g45-wcd-uthr]]",
        "## The Daughters of Eigr",
        "The Welsh text Arthur a Kaledvwlch, whose copy in the manuscript Llanstephan 4 was written about 1400, gives Eigr a "
        "larger family still. It tells of Uthr’s marriage feast, and of the two daughters Eigr had borne to Gwrleis, Gwyar and "
        "Dioneta. Gwyar married Lleu son of Cynfarch, and their sons were Gwalchmai and Medrawd. Dioneta was put to learning in "
        "Ynys Afallach and became the most skilled woman of her age in the seven arts. To Uthr, Eigr bore a daughter, "
        "Anna.[[cite:te2711t-mj-end]] So through her children and her sisters’ children, Eigr stands at the heart of the "
        "family of Arthur, joining the court of the king to the saints of Wales.",
    ],
    cy=[
        "## Seintiau chwaer arall",
        "Cyrhaeddai teulu Eigr i’r eglwys yn ogystal ag i lys Arthur. Nid Goleuddydd a Rhiainwylydd oedd ei hunig chwiorydd. Mae "
        "Bonedd y Saint yn enwi merch arall i Amlawdd Wledig, mam i dŷ cyfan o seintiau: yn ôl y Bonedd, Tyfrydog, Diheufyr, "
        "Teyrnog a Thudur oedd meibion Arwystl Gloff, a Marchell oedd eu chwaer, a merch Amlawdd Wledig oedd eu "
        "mam.[[cite:sp-marchell-bonedd]] Mae’r achau hŷn yn ei galw’n Tywanwedd. Mae Baring-Gould a Fisher yn ysgrifennu mai "
        "Marchell yw nawddsant yr Eglwys Wen, hen eglwys blwyf Dinbych, a elwid unwaith yn Llanfarchell, ac mai ei brodyr Teyrnog "
        "a Deifer yw nawddseintiau’r plwyfi nesaf, Llandyrnog a Bodfari, lle, gellir credu, yr ymsefydlodd y tri yn Nyffryn "
        "Clwyd i fyw bywyd meudwyaid.[[cite:sp-marchell-lbs]] Felly anrhydeddir neiaint a nith mam Arthur o hyd yn eglwysi’r "
        "gogledd-ddwyrain.",
        "## Uthr cyn Sieffre",
        "Roedd y Cymry’n adnabod gŵr Eigr ymhell cyn i Sieffre o Fynwy ysgrifennu. Yng ngherdd Llyfr Du Caerfyrddin sy’n dechrau "
        "‘Pa gur yv y porthaur’, mae Mabon fab Modron yn was i Uthr Bendragon. Mae triawd cynnar yn cyfrif Hud Uthr Bendragon "
        "yn un o Dri Phrif Hud Ynys Prydain, ac mae Llyfr Taliesin yn cadw marwnad, Marwnat Vthyr Pen, sy’n sôn am nawfed ran "
        "o wrhydri Arthur. Mae Peter Bartrum yn nodi bod cerdd nad oes arni ddim i Sieffre yn galw Eliwlod, mab Madog fab Uthr, "
        "yn nai i Arthur, sy’n dangos y credid mai Uthr oedd tad Arthur cyn i Sieffre ysgrifennu.[[cite:g45-wcd-uthr]]",
        "## Merched Eigr",
        "Mae’r testun Cymraeg Arthur a Kaledvwlch, yr ysgrifennwyd ei gopi yn llawysgrif Llanstephan 4 tua 1400, yn rhoi teulu "
        "mwy fyth i Eigr. Mae’n sôn am wledd briodas Uthr, ac am y ddwy ferch a ganodd Eigr i Wrleis, Gwyar a Dioneta. Priododd "
        "Gwyar â Lleu fab Cynfarch, a’u meibion oedd Gwalchmai a Medrawd. Rhoddwyd Dioneta i ddysgu yn Ynys Afallach, a daeth yn "
        "fenyw fwyaf medrus ei hoes yn y saith gelfyddyd. I Uthr, ganodd Eigr ferch, Anna.[[cite:te2711t-mj-end]] Felly drwy ei "
        "phlant a phlant ei chwiorydd, saif Eigr wrth galon teulu Arthur, gan uno llys y brenin â seintiau Cymru.",
    ],
)


# ================================================================ person: Carnhuanawc
ADD["person:carnhuanawc"] = dict(
    en=[
        "## Keeper of the Book of Aneirin",
        "The schoolboy who drew for Theophilus Jones came in time to hold one of the greatest treasures of Wales. The manuscript "
        "of the Book of Aneirin, once part of the Hengwrt collection, came to Theophilus Jones from Thomas Bacon, ‘who bought it "
        "from a person at Aberdar’, and from Jones it passed to Carnhuanawc. In 1861 it went to Sir Thomas Phillipps, and from "
        "his library at Middle Hill it was bought for the Cardiff Free Library, where it became number one of its collection "
        "of Welsh manuscripts.[[cite:tb10-evans-1908]] For some years, then, the oldest copy of Y Gododdin was kept safe in the "
        "vicar’s study in Breconshire.",
        "## The Lives of the Saints",
        "Carnhuanawc did not only keep old books; he worked to bring them to print. The Lives of the Cambro British Saints, "
        "published in 1853 with English translations of Latin Lives copied from manuscripts in the British Museum and "
        "elsewhere, had been partly prepared for the press by ‘the late Revd Thomas Price, Carnhuanawc’, before its editor "
        "copied the texts again and checked them against the originals.[[cite:bk3-rees-1853]] He travelled widely too, in "
        "Europe in 1825, in Ireland and Scotland, and in Cornwall in 1839, and he won prizes for his essays at Welshpool in 1824 "
        "and Liverpool in 1840.[[cite:pi-carn-dwb]]",
        "## Abergavenny and the Triple Harp",
        "His greatest stage was at Abergavenny. When the provincial eisteddfodau ended at Cardiff in 1834, the eisteddfodau of "
        "Cymreigyddion y Fenni took their place from 1835. Lady Llanover was their sponsor, helped by her husband Sir Benjamin "
        "Hall, by Carnhuanawc and by Tegid. Together they made ten eisteddfodau at Abergavenny, with very large prizes and a "
        "hall of their own. Lady Llanover kept harpists and dancers at Llanover and gave some three dozen new triple harps, made "
        "by Bassett Jones of Cardiff, as prizes. Without them, Amgueddfa Cymru says, the triple harp might have disappeared from "
        "Wales,[[cite:g47-mw-abergavenny]] and so the instrument that Carnhuanawc loved all his life was saved.",
        "## Jane Williams and His Memory",
        "His memory was kept by a friend of the same circle. Jane Williams, Ysgafell, spent the first half of her life at "
        "Neuadd Felen near Talgarth, where she learnt Cymraeg and met Lady Llanover. She edited The Literary Remains of the Rev. "
        "Thomas Price in 1854 and 1855, and her own History of Wales of 1869 was not surpassed until Sir John Edward Lloyd’s "
        "researches.[[cite:f24a-dwb-janewilliams]] She carried on the work her friend began in Hanes Cymru, telling the story "
        "of the nation he loved from his home in the vale of Cwm-du.",
    ],
    cy=[
        "## Ceidwad Llyfr Aneirin",
        "Daeth y bachgen ysgol a dynnai luniau i Theophilus Jones ymhen amser i ddal un o drysorau mwyaf Cymru. Daeth llawysgrif "
        "Llyfr Aneirin, a fu unwaith yn rhan o gasgliad Hengwrt, i Theophilus Jones oddi wrth Thomas Bacon, a’i prynodd, meddai, "
        "gan rywun yn Aberdâr, ac oddi wrth Jones aeth i Garnhuanawc. Yn 1861 aeth i Syr Thomas Phillipps, ac o’i lyfrgell yn "
        "Middle Hill fe’i prynwyd i Lyfrgell Rydd Caerdydd, lle daeth yn rhif un ei chasgliad o lawysgrifau Cymraeg."
        "[[cite:tb10-evans-1908]] Am rai blynyddoedd, felly, cedwid copi hynaf Y Gododdin yn ddiogel yn stydi’r ficer yn Sir "
        "Frycheiniog.",
        "## Bucheddau’r saint",
        "Nid cadw hen lyfrau’n unig a wnâi Carnhuanawc; gweithiodd i’w dwyn i’r wasg. Roedd Lives of the Cambro British Saints, a "
        "gyhoeddwyd yn 1853 gyda chyfieithiadau Saesneg o Fucheddau Lladin a gopïwyd o lawysgrifau yn yr Amgueddfa Brydeinig a "
        "mannau eraill, wedi’i baratoi’n rhannol i’r wasg gan y diweddar Barchedig Thomas Price, Carnhuanawc, cyn i’w olygydd "
        "gopïo’r testunau eto a’u gwirio yn erbyn y rhai gwreiddiol.[[cite:bk3-rees-1853]] Teithiodd yn eang hefyd, yn Ewrop yn "
        "1825, yn Iwerddon a’r Alban, ac yng Nghernyw yn 1839, ac enillodd wobrau am ei draethodau yn y Trallwng yn 1824 ac yn "
        "Lerpwl yn 1840.[[cite:pi-carn-dwb]]",
        "## Y Fenni a’r delyn deires",
        "Yn y Fenni yr oedd ei lwyfan mwyaf. Pan ddaeth yr eisteddfodau taleithiol i ben yng Nghaerdydd yn 1834, cymerodd "
        "eisteddfodau Cymreigyddion y Fenni eu lle o 1835. Arglwyddes Llanofer oedd eu noddwr, gyda chymorth ei gŵr Syr Benjamin "
        "Hall, Carnhuanawc a Thegid. Gyda’i gilydd gwnaethant ddeg eisteddfod yn y Fenni, gyda gwobrau mawr iawn a neuadd eu hun. "
        "Cadwai Arglwyddes Llanofer delynorion a dawnswyr yn Llanofer a rhoddodd ryw dri dwsin o delynau teires newydd, a wnaed "
        "gan Bassett Jones o Gaerdydd, yn wobrau. Hebddynt, medd Amgueddfa Cymru, efallai y byddai’r delyn deires wedi diflannu "
        "o Gymru,[[cite:g47-mw-abergavenny]] ac felly achubwyd yr offeryn a garodd Carnhuanawc ar hyd ei oes.",
        "## Jane Williams a’i goffadwriaeth",
        "Cadwyd ei goffadwriaeth gan gyfaill o’r un cylch. Treuliodd Jane Williams, Ysgafell, hanner cyntaf ei hoes yn Neuadd "
        "Felen ger Talgarth, lle dysgodd Gymraeg a chyfarfod ag Arglwyddes Llanofer. Golygodd The Literary Remains of the Rev. "
        "Thomas Price yn 1854 a 1855, ac ni ragorwyd ar ei History of Wales hi ei hun, o 1869, hyd ymchwil Syr John Edward "
        "Lloyd.[[cite:f24a-dwb-janewilliams]] Daliodd ati â’r gwaith a ddechreuodd ei chyfaill yn Hanes Cymru, gan adrodd stori’r "
        "genedl a garai o’i gartref yng nghwm Cwm-du.",
    ],
)


# ================================================================ event: The Council at Ludlow falls silent
ADD["event:The Council at Ludlow falls silent"] = dict(
    en=[
        "## Princes at Ludlow",
        "The Council that fell silent in 1642 had begun with a royal child. In 1473 Edward IV sent his son Edward, Prince of "
        "Wales, to live at Ludlow, and set up the Council of the Marches around him.[[cite:t29b-ludlow]] Two decades later "
        "another prince came. When Prince Arthur, the eldest son of Henry VII, was sent to Ludlow Castle in 1492, aged six, Sir "
        "Rhys ap Thomas was made his guardian, and Rhys’s son Griffith became the prince’s close friend and his Master of the "
        "Horse. Griffith came back to Ludlow with Arthur and his bride, Catherine of Aragon, and when the prince died there in "
        "1502, it was Griffith who rode at the head of the procession to Worcester with the prince’s "
        "banner.[[cite:g39-cms-griffith]]",
        "## The Great Presidents",
        "Under the Tudors the household of a prince became the government of a country. Caroline Skeel, the historian of the "
        "Council, shows how it linked London with the shires, keeping watch over sheriffs and justices of the peace, and so "
        "helped the new order that Henry VIII made for Wales to work. Of all its presidents she counts Rowland Lee and Sir Henry "
        "Sidney, who held the office from 1559 to 1586, the most distinguished. Lee wrote in 1536 that good rule prevailed, "
        "‘for one cow keeps another, which was never before’.[[cite:t29b-skeel]] Welsh scholars served there too: John Jones of "
        "Gellilyfdy, whose hand copied more than a hundred volumes of Welsh manuscripts, worked at the Council in "
        "1609.[[cite:g1a-dwb-gellilyfdy]]",
        "## The Last Presidents",
        "After 1660 the revived Council kept its grandeur for a while. Milton’s Comus had been acted in the room still called "
        "the Comus Room, and after the Restoration Samuel Butler wrote Hudibras while he was steward of the "
        "castle.[[cite:t29b-skeel]] Henry Somerset, later the first Duke of Beaufort, was President of the Council of Wales and "
        "the Marches when in 1673 he built Great Castle House at Monmouth, which still stands.[[cite:mm-cadw-gch]] But when the "
        "Council was abolished in 1689 power was gathered in London, and the castle at Ludlow was abandoned and fell into "
        "ruin.[[cite:t29b-ludlow]] So the silence that began in 1642 became lasting, and the great hall where Wales was once "
        "governed stands empty above the Teme.",
    ],
    cy=[
        "## Tywysogion yn Llwydlo",
        "Dechreuodd y Cyngor a dawodd yn 1642 gyda phlentyn brenhinol. Yn 1473 anfonodd Edward IV ei fab Edward, Tywysog Cymru, "
        "i fyw yn Llwydlo, a sefydlu Cyngor y Mers o’i gwmpas.[[cite:t29b-ludlow]] Ugain mlynedd yn ddiweddarach daeth tywysog "
        "arall. Pan anfonwyd y Tywysog Arthur, mab hynaf Harri VII, i Gastell Llwydlo yn 1492, yn chwech oed, gwnaed Syr Rhys ap "
        "Thomas yn warcheidwad iddo, a daeth Gruffudd, mab Rhys, yn gyfaill agos i’r tywysog ac yn Feistr y Meirch iddo. Daeth "
        "Gruffudd yn ôl i Lwydlo gydag Arthur a’i briod, Catrin o Aragón, a phan fu farw’r tywysog yno yn 1502, Gruffudd a "
        "farchogodd ar flaen yr orymdaith i Gaerwrangon gyda baner y tywysog.[[cite:g39-cms-griffith]]",
        "## Y llywyddion mawr",
        "Dan y Tuduriaid daeth llys tywysog yn llywodraeth gwlad. Mae Caroline Skeel, hanesydd y Cyngor, yn dangos sut y cysylltai "
        "Lundain â’r siroedd, gan gadw golwg ar siryfion ac ynadon heddwch, a thrwy hynny helpu’r drefn newydd a wnaeth Harri VIII "
        "i Gymru i weithio. O’i holl lywyddion mae’n cyfrif Rowland Lee a Syr Henry Sidney, a ddaliodd y swydd o 1559 hyd 1586, "
        "yn fwyaf nodedig. Ysgrifennodd Lee yn 1536 fod trefn dda yn teyrnasu, ‘for one cow keeps another, which was never "
        "before’.[[cite:t29b-skeel]] Gwasanaethai ysgolheigion Cymraeg yno hefyd: bu John Jones o Gellilyfdy, y copïodd ei law "
        "dros gant o gyfrolau o lawysgrifau Cymraeg, yn gweithio yn y Cyngor yn 1609.[[cite:g1a-dwb-gellilyfdy]]",
        "## Y llywyddion olaf",
        "Wedi 1660 cadwodd y Cyngor a adferwyd ei urddas am gyfnod. Actiwyd Comus Milton yn yr ystafell a elwir o hyd yn Ystafell "
        "Comus, ac wedi’r Adferiad ysgrifennodd Samuel Butler Hudibras tra oedd yn stiward y castell.[[cite:t29b-skeel]] Henry "
        "Somerset, Dug cyntaf Beaufort yn ddiweddarach, oedd Llywydd Cyngor Cymru a’r Mers pan gododd Great Castle House yn "
        "Nhrefynwy yn 1673, sy’n dal i sefyll.[[cite:mm-cadw-gch]] Ond pan ddiddymwyd y Cyngor yn 1689 casglwyd grym yn Llundain, "
        "a gadawyd castell Llwydlo i fynd yn adfail.[[cite:t29b-ludlow]] Felly daeth y tawelwch a ddechreuodd yn 1642 yn barhaol, "
        "ac mae’r neuadd fawr lle llywodraethwyd Cymru unwaith yn sefyll yn wag uwchben afon Tefeidiad.",
    ],
)


# ================================================================ battle: Ewloe
ADD["battle:ewloe"] = dict(
    en=[
        "## The Fleet and the Men of Môn",
        "The news that reached Owain at Tal Llwyn Pina came from his own island. Henry’s fleet should have met the army at "
        "Rhuddlan or Degannwy, but it went to Anglesey instead.[[cite:rh-lloyd2-1157]] The king’s men ravaged Môn, and the men "
        "of the island, fewer and badly armed, defeated them completely, as Paul Barbier tells in The Age of Owain "
        "Gwynedd.[[cite:g73-barbier-1157]] A note of Moses Williams, printed from Powel’s annals, says that these were the "
        "forces Henry sent into Môn in 1157, and that they plundered the churches of St Mary and St Peter in the east of the "
        "island.[[cite:t28c-evans-spec]]",
        "## Gwalchmai’s Ode",
        "The poets of Gwynedd kept the memory of the summer of 1157 alive. Evan Evans, who printed the old court poetry in "
        "Some Specimens of the Poetry of the Antient Welsh Bards in 1764, set the year 1157 over an ode to Owain Gwynedd by "
        "Gwalchmai ap Meilyr. In Evans’s English it begins, ‘I will extol the generous hero descended from the race of Roderic, "
        "the bulwark of his country’, and tells how ‘Three fleets arrived, vessels of the main, three powerful fleets of the first "
        "rate, furiously to attack him on a sudden’. ‘Blood raised the tide of the Menai,’ the ode says, and it ends with the "
        "glory of the prince’s sword sung ‘in an hundred languages’. Evans thought the invaders ‘met with a very warm reception, "
        "from the prince and his sons’.[[cite:t28c-evans-spec]]",
        "## Rhuddlan a Royal Fortress",
        "The peace that followed changed the border for a time. Owain gave up Tegeingl, Rhuddlan Castle became a border "
        "fortress again in the keeping of Hugh of Beauchamp, and Basingwerk was fortified. Henry also set up a house of the "
        "Templars between Rhuddlan and Basingwerk, of which no trace remains.[[cite:rh-lloyd2-1157]] Owain’s men would win it "
        "all back in 1167.",
        "## The Wood Remembered",
        "The princes of Gwynedd remembered the wood too. Ewloe was the site of their family’s manor, and the castle there "
        "may stand where Owain Gwynedd or Llywelyn ab Iorwerth first raised an earth and timber stronghold. Llywelyn ap Gruffudd "
        "built in stone after he took much of Flintshire from the English Crown in 1257, with local yellow sandstone on a narrow ridge above the "
        "Wepre Brook.[[cite:g04-coflein-ewloe]] In recent years a plaque set in sandstone has been unveiled to the battle, near the "
        "ruins of the castle, to remember the day when Owain’s men nearly took the king of England in "
        "those woods.[[cite:g07-bbc-ewloe-plaque]]",
    ],
    cy=[
        "## Y llynges a gwŷr Môn",
        "O’i ynys ei hun y daeth y newydd a gyrhaeddodd Owain yn Nhal Llwyn Pina. Dylai llynges Harri fod wedi cwrdd â’r fyddin "
        "yn Rhuddlan neu yn Negannwy, ond aeth i Fôn yn lle hynny.[[cite:rh-lloyd2-1157]] Anrheithiodd gwŷr y brenin Fôn, a "
        "threchodd gwŷr yr ynys hwy’n llwyr, er eu bod yn llai eu nifer ac yn brin o arfau, fel yr adrodd Paul Barbier yn The "
        "Age of Owain Gwynedd.[[cite:g73-barbier-1157]] Mae nodyn gan Moses Williams, a argraffwyd o groniclau Powel, yn dweud "
        "mai’r rhain oedd y lluoedd a anfonodd Harri i Fôn yn 1157, ac iddynt ysbeilio eglwysi’r Santes Fair a Sant Pedr yn "
        "nwyrain yr ynys.[[cite:t28c-evans-spec]]",
        "## Awdl Gwalchmai",
        "Ni adawodd beirdd Gwynedd i haf 1157 fynd yn angof. Gosododd Evan Evans, a argraffodd hen farddoniaeth y llys yn Some "
        "Specimens of the Poetry of the Antient Welsh Bards yn 1764, y flwyddyn 1157 uwchben awdl i Owain Gwynedd gan Walchmai ap "
        "Meilyr. Yn Saesneg Evans mae’n dechrau, ‘I will extol the generous hero descended from the race of Roderic, the bulwark "
        "of his country’, ac yn adrodd sut y daeth tair llynges gref i ymosod arno’n ddisymwth. Mae’r awdl yn sôn am waed yn "
        "codi llanw’r Fenai, ac yn diweddu gyda gogoniant cleddyf y tywysog yn cael ei ganu mewn cant o ieithoedd. Credai Evans "
        "i’r goresgynwyr gael ‘a very warm reception, from the prince and his sons’.[[cite:t28c-evans-spec]]",
        "## Rhuddlan yn gaer frenhinol",
        "Newidiodd yr heddwch a ddilynodd y ffin am gyfnod. Ildiodd Owain Degeingl, daeth Castell Rhuddlan yn gaer ar y ffin eto "
        "yng ngofal Hugh de Beauchamp, a chodwyd amddiffynfeydd ym Masing. Sefydlodd Harri hefyd dŷ o Farchogion y Deml rhwng "
        "Rhuddlan a Basing, nad oes dim olion ohono’n aros.[[cite:rh-lloyd2-1157]] Byddai gwŷr Owain yn ennill y cyfan yn ôl yn "
        "1167.",
        "## Cofio’r goedwig",
        "Cofiai tywysogion Gwynedd y goedwig hefyd. Yn Ewloe yr oedd maenor eu teulu, ac efallai fod y castell yno’n "
        "sefyll lle cododd Owain Gwynedd neu Lywelyn ab Iorwerth amddiffynfa o bridd a phren gyntaf. Adeiladodd Llywelyn ap "
        "Gruffudd mewn carreg wedi iddo gipio llawer o Sir y Fflint oddi ar Goron Lloegr yn 1257, gyda thywodfaen melyn lleol ar grib gul "
        "uwchben nant Wepre.[[cite:g04-coflein-ewloe]] Yn ddiweddar dadorchuddiwyd plac wedi’i osod mewn tywodfaen i’r frwydr, "
        "ger adfeilion y castell, i gofio’r dydd pan fu gwŷr Owain bron â dal brenin Lloegr yn y coed hynny."
        "[[cite:g07-bbc-ewloe-plaque]]",
    ],
)


# ================================================================ event: The Lord Rhys dies
ADD["event:The Lord Rhys dies"] = dict(
    en=[
        "## Justice of South Wales",
        "The prince mourned in 1197 had once been the right hand of a king. In 1171 the Lord Rhys made friends with Henry II, "
        "promising him three hundred horses, four thousand oxen and twenty-four hostages, and at Pembroke the king gave him "
        "Ceredigion and the Vale of Tywi, Ystlwyf and Efelffre. That summer Rhys built the castle of Aberteifi ‘with stone and "
        "mortar’, and in 1172 the king met him at Talacharn and, before sailing for France, made ‘the lord Rhys to be justice "
        "over the whole of South Wales’.[[cite:g07-brut-1171]] In July 1175, ‘the most beloved friend of the king at that time’, "
        "he led the princes of the south to Henry at Gloucester.[[cite:b3f-lloyd-1175]]",
        "## The Archbishop’s Host",
        "His greatest days of peace came in 1188, when Archbishop Baldwin and Gerald of Wales crossed the land to preach the "
        "crusade. Rhys met the archbishop with every respect, ‘entertained him bountifully at his castle of Aberteifi and was all "
        "but persuaded to take the cross’.[[cite:ct-lloyd-1188]] Gerald remembered the prince’s jester, John Spang, telling his "
        "master: ‘You owe a great debt, O Rhys, to your kinsman, the archdeacon, who has taken a hundred or so of your men to "
        "serve the Lord; for if he had only spoken in Welsh, you would not have had a soul left.’[[cite:ct-gerald-spang]] Rhys "
        "rode with the travellers through all Ceredigion, and turned home only at the Dyfi, which divides north Wales from "
        "south.[[cite:f13a-gerald-dyfi]]",
        "## Lloyd’s Verdict",
        "When he died in 1197 Rhys was about sixty-five years old. Sir John Edward Lloyd, writing in 1911, gave him a judgement "
        "worthy of the chronicle’s own: ‘His name will live in Welsh history as that of the greatest of the princes of "
        "Deheubarth, whose long and persistent struggle against the Anglo-Norman power was the chief means of keeping alive in "
        "South Wales the idea of Welsh nationality and independence.’ He was, Lloyd wrote, ‘always the firm and immovable "
        "patriot’.[[cite:td2611l-lloyd-1196]] So the lament of the Brut for ‘the head and shield and strength of the South’ "
        "has been echoed by the historians, and the small tomb at St Davids holds one of the great men of Wales.",
    ],
    cy=[
        "## Ustus De Cymru",
        "Bu’r tywysog a alarwyd yn 1197 unwaith yn llaw dde i frenin. Yn 1171 gwnaeth yr Arglwydd Rhys heddwch â Harri II, gan "
        "addo iddo dri chant o geffylau, pedair mil o ychen a phedwar ar hugain o wystlon, ac ym Mhenfro rhoddodd y brenin iddo "
        "Geredigion ac Ystrad Tywi, Ystlwyf ac Efelffre. Yr haf hwnnw cododd Rhys gastell Aberteifi o garreg a morter, ac yn "
        "1172 cyfarfu’r brenin ag ef yn Nhalacharn a, chyn hwylio i Ffrainc, ei wneud yn ustus dros Dde Cymru gyfan."
        "[[cite:g07-brut-1171]] Ym mis Gorffennaf 1175, ac yntau’n gyfaill anwylaf y brenin yr amser hwnnw, arweiniodd dywysogion y de "
        "at Harri yng Nghaerloyw.[[cite:b3f-lloyd-1175]]",
        "## Gwesteiwr yr archesgob",
        "Daeth ei ddyddiau mwyaf o heddwch yn 1188, pan groesodd yr Archesgob Baldwin a Gerallt Gymro’r wlad i bregethu’r "
        "groesgad. Croesawodd Rhys yr archesgob gyda phob parch, rhoddodd wledd hael iddo yn ei gastell yn Aberteifi a bu "
        "bron â chael ei berswadio i gymryd y groes.[[cite:ct-lloyd-1188]] Cofiai Gerallt ffŵl y tywysog, John Spang, yn "
        "dweud wrth ei feistr fod arno ddyled fawr i’w gâr, yr archddiacon, a oedd wedi mynd â rhyw gant o’i wŷr i wasanaethu’r "
        "Arglwydd; petai ond wedi siarad Cymraeg, meddai, ni fyddai gan Rhys un enaid ar ôl.[[cite:ct-gerald-spang]] Marchogodd "
        "Rhys gyda’r teithwyr drwy Geredigion gyfan, a throi adref dim ond wrth afon Dyfi, sy’n rhannu gogledd Cymru oddi wrth y "
        "de.[[cite:f13a-gerald-dyfi]]",
        "## Barn Lloyd",
        "Pan fu farw yn 1197 roedd Rhys tua phump a thrigain oed. Rhoddodd Syr John Edward Lloyd, yn ysgrifennu yn 1911, farn "
        "deilwng o eiddo’r cronicl ei hun: bydd ei enw’n byw yn hanes Cymru, meddai, fel enw’r mwyaf o dywysogion Deheubarth, "
        "y bu ei frwydr hir a dyfal yn erbyn grym yr Eingl-Normaniaid yn brif foddion i gadw’n fyw yn Ne Cymru y syniad o "
        "genedligrwydd ac annibyniaeth Gymreig. Roedd, ysgrifennodd Lloyd, bob amser yn wladgarwr cadarn a diysgog."
        "[[cite:td2611l-lloyd-1196]] Felly mae galarnad y Brut am ben a tharian a chadernid y De wedi’i hadleisio gan yr "
        "haneswyr, ac mae’r bedd bychan yn Nhyddewi yn dal un o wŷr mawr Cymru.",
    ],
)


# ================================================================ event: Victory at Llandudoch
ADD["event:Victory at Llandudoch"] = dict(
    en=[
        "## Two Branches of One House",
        "The battle at Llandudoch was fought between two princes of the same royal blood. Rhys ap Tewdwr was a descendant of "
        "Hywel Dda.[[cite:g11-dwb-rhys]] So was his rival. After 1063 the line of Hywel had been restored in Deheubarth in "
        "Maredudd ab Owain ab Edwin, Gruffudd’s father, and in 1072 Caradog ap Gruffudd of Gwynllŵg, bringing Normans to help "
        "him, slew Maredudd in a battle on the banks of the Rhymni. Deheubarth then passed to Maredudd’s brother, Rhys ab "
        "Owain.[[cite:b3e-lloyd-376]] Caradog killed Rhys ab Owain too, in 1078, and it was Caradog whom Rhys ap Tewdwr crushed "
        "at Mynydd Carn in 1081.[[cite:k3-caradog-dwb]] By 1091, then, Gruffudd ap Maredudd stood for one branch of Hywel’s "
        "house, and Rhys ap Tewdwr for the other.",
        "## The Saint of the Teifi",
        "The place where they met was the home of a saint whose name was known far beyond the Teifi. Baring-Gould and Fisher "
        "write that Dogfael’s life in Wales was spent almost wholly in Pembrokeshire, where all but one of his churches stand: "
        "Llandudoch, St Dogwells near Fishguard, Mynachlog-ddu and Meline, with Capel Degwel in Cwm Degwel, a chapel of "
        "pilgrims. The one beyond the county is Llanddogwel in Anglesey. Saint Tydecho and Saint Tegfan were said to have been "
        "with him at Llandudoch, and many Welsh calendars keep his feast on 31 October. He passed into Brittany too: he is the "
        "patron of Saint-Domineuc, and at his chapels at Rospez and Pommerit-Jaudy he is asked to help little children to "
        "walk.[[cite:g62-lbs-dogfael]]",
        "## After the Victory",
        "Rhys did not live long to enjoy his victory. In 1093, the chronicle says, ‘Rhys, son of Tewdwr, king of South Wales, "
        "was killed by the French, who inhabited Brecheiniog; and then fell the kingdom of the Britons’, and about the calends of "
        "July the French came into Dyfed and Ceredigion and fortified the castles.[[cite:bt5-brut-1093]] At Llandudoch the "
        "Norman lord of Cemais, Robert fitz Martin, gave Dogfael’s old church to the abbey of Tiron about 1113, and the house "
        "that grew there had daughter houses on Caldey, at Pill and at Glascarreg in Wexford.[[cite:t3e-monasticwales-stdogmaels]] "
        "Yet the house of Tewdwr rose again: within a lifetime Rhys’s grandson, the Lord Rhys, built the castle of Aberteifi in "
        "stone and mortar, just up the estuary from the field of his grandfather’s victory.[[cite:g07-brut-1171]]",
    ],
    cy=[
        "## Dwy gangen o’r un tŷ",
        "Ymladdwyd y frwydr yn Llandudoch rhwng dau dywysog o’r un gwaed brenhinol. Roedd Rhys ap Tewdwr yn un o ddisgynyddion "
        "Hywel Dda.[[cite:g11-dwb-rhys]] Felly hefyd ei wrthwynebydd. Wedi 1063 adferwyd llinach Hywel yn Neheubarth ym "
        "Maredudd ab Owain ab Edwin, tad Gruffudd, ac yn 1072 lladdodd Caradog ap Gruffudd o Wynllŵg, gyda Normaniaid i’w helpu, "
        "Faredudd mewn brwydr ar lan afon Rhymni. Aeth Deheubarth wedyn i frawd Maredudd, Rhys ab Owain.[[cite:b3e-lloyd-376]] "
        "Lladdodd Caradog Rhys ab Owain hefyd, yn 1078, a Charadog a drechodd Rhys ap Tewdwr ym Mynydd Carn yn 1081."
        "[[cite:k3-caradog-dwb]] Erbyn 1091, felly, safai Gruffudd ap Maredudd dros un gangen o dŷ Hywel, a Rhys ap Tewdwr dros "
        "y llall.",
        "## Sant y Teifi",
        "Roedd y lle y cyfarfuont yn gartref i sant yr oedd ei enw’n hysbys ymhell y tu hwnt i’r Teifi. Mae Baring-Gould a Fisher "
        "yn ysgrifennu i Ddogfael dreulio’i fywyd yng Nghymru bron yn gyfan gwbl yn Sir Benfro, lle saif pob un ond un o’i "
        "eglwysi: Llandudoch, Llandudwal ger Abergwaun, Mynachlog-ddu a Meline, gyda Chapel Degwel yng Nghwm Degwel, capel "
        "pererinion. Yr un y tu hwnt i’r sir yw Llanddogwel ym Môn. Dywedid bod Sant Tydecho a Sant Tegfan gydag ef yn "
        "Llandudoch, ac mae llawer o’r calendrau Cymreig yn cadw’i ŵyl ar 31 Hydref. Aeth i Lydaw hefyd: ef yw nawddsant "
        "Saint-Domineuc, ac yn ei gapeli yn Rospez a Pommerit-Jaudy gofynnir iddo helpu plant bach i gerdded."
        "[[cite:g62-lbs-dogfael]]",
        "## Wedi’r fuddugoliaeth",
        "Ni chafodd Rhys fyw’n hir i fwynhau ei fuddugoliaeth. Yn 1093, medd y cronicl, lladdwyd Rhys ap Tewdwr, brenin y De, "
        "gan y Ffrancod a oedd yn byw ym Mrycheiniog, ac yna y syrthiodd teyrnas y Brytaniaid, a thua chalan Gorffennaf daeth y "
        "Ffrancod i Ddyfed a Cheredigion a chadarnhau’r cestyll.[[cite:bt5-brut-1093]] Yn Llandudoch rhoddodd arglwydd Normanaidd "
        "Cemais, Robert fitz Martin, hen eglwys Dogfael i abaty Tiron tua 1113, ac roedd gan y tŷ a dyfodd yno dai merch ar Ynys "
        "Bŷr, ym Mhill ac yn Glascarreg yn Wexford.[[cite:t3e-monasticwales-stdogmaels]] Ond cododd tŷ Tewdwr eto: o "
        "fewn oes cododd ŵyr Rhys, yr Arglwydd Rhys, gastell Aberteifi o garreg a morter, ychydig i fyny’r aber o faes "
        "buddugoliaeth ei daid.[[cite:g07-brut-1171]]",
    ],
)


# ================================================================ person: Lleu
ADD["person:lleu"] = dict(
    en=[
        "## What His Name Means",
        "The name his mother gave him at Caer Arianrhod is older than the story itself. Peter Bartrum notes that the Welsh word "
        "lleu, ‘light’, went out of use very early, and that Llaw Gyffes means ‘skilful hand’. In his reading of the Fourth "
        "Branch, Gwydion nursed the boy for a time at Dinas Dinlleu, and after finding him as an eagle in Nantlleu he took him "
        "to Math’s court at Caer Dathyl, where he was made whole; Lleu then ruled the land prosperously as lord over "
        "Gwynedd.[[cite:lg3-wcd-lleu]] Will Parker points out that the word mab means both ‘boy’ and ‘son’, and that the sharp "
        "exchanges between Gwydion and Arianrhod about the child play on that double meaning.[[cite:g11-parker-math]]",
        "## The Grave Under the Sea",
        "Lleu’s story did not end with the Fourth Branch. The Stanzas of the Graves in the Black Book of Carmarthen remember "
        "‘the grave of Lleu Llawgyffes under cover of the sea’. His rival’s name stayed on the land too: Robert Vaughan of "
        "Hengwrt wrote that a hill on the east bank of the Dee near Llyn Tegid bore the name of Gronw Pebr of "
        "Penllyn.[[cite:lg3-wcd-lleu]]",
        "## Mur Castell",
        "Lleu’s court stood in a place already old when the story was written. The fort at Tomen y Mur, where four Roman roads "
        "meet, was probably built in AD 77 or 78 during Agricola’s campaign, made smaller and rebuilt in stone under Hadrian, "
        "and given up by about the middle of the second century. The motte raised on it later gave it the name Tomen y Mur, "
        "but ‘the fort is referred to as Mur y Castell in the Mabinogion’.[[cite:g01-heneb-tomen]]",
        "## Lleu on the Stage",
        "In the twentieth century the story of Lleu, Blodeuwedd and Gronw found a new life on the stage. Saunders Lewis, ‘above "
        "all a dramatist’, made it the matter of his play Blodeuwedd, one of a line of plays that ran on to Siwan, Brad and "
        "Cymru Fydd.[[cite:g07-bbc-saunders]] So the boy who won his name with one skilful shot at a wren has gone on living in "
        "the poetry, the place-names and the theatre of Wales, from Dinas Dinlle to the hills of Ardudwy.",
    ],
    cy=[
        "## Ystyr ei enw",
        "Mae’r enw a roddodd ei fam iddo yng Nghaer Arianrhod yn hŷn na’r stori ei hun. Mae Peter Bartrum yn nodi i’r gair Cymraeg lleu, ‘goleuni’, fynd yn "
        "angof yn gynnar iawn, ac mai ystyr Llaw Gyffes yw ‘llaw fedrus’. Yn ei ddarlleniad ef o’r Bedwaredd Gainc, magodd "
        "Gwydion y bachgen am gyfnod yn Ninas Dinlleu, ac wedi ei gael yn eryr yn Nantlleu aeth ag ef i lys Math yng Nghaer "
        "Dathyl, lle’i gwnaed yn holliach; yna bu Lleu’n llywodraethu’r wlad yn llwyddiannus yn arglwydd ar "
        "Wynedd.[[cite:lg3-wcd-lleu]] Mae Will Parker yn nodi bod y gair mab yn golygu ‘bachgen’ a ‘mab’ fel ei gilydd, a bod y "
        "geiriau llym rhwng Gwydion ac Arianrhod am y plentyn yn chwarae ar yr ystyr ddwbl honno.[[cite:g11-parker-math]]",
        "## Y bedd dan y môr",
        "Ni ddaeth hanes Lleu i ben gyda’r Bedwaredd Gainc. Mae Englynion y Beddau yn Llyfr Du Caerfyrddin yn cofio bedd Lleu "
        "Llaw Gyffes dan gudd y môr. Arhosodd enw ei wrthwynebydd ar y tir hefyd: ysgrifennodd Robert Vaughan o Hengwrt fod "
        "bryn ar lan ddwyreiniol afon Dyfrdwy ger Llyn Tegid yn dwyn enw Gronw Pebr o Benllyn.[[cite:lg3-wcd-lleu]]",
        "## Mur Castell",
        "Safai llys Lleu mewn lle a oedd eisoes yn hen pan ysgrifennwyd y stori. Mae’n debyg i’r gaer yn Nhomen y Mur, lle mae "
        "pedair ffordd Rufeinig yn cwrdd, gael ei chodi yn 77 neu 78 OC yn ystod ymgyrch Agricola, ei gwneud yn llai a’i "
        "hailadeiladu mewn carreg dan Hadrian, a’i gadael erbyn tua chanol yr ail ganrif. Y domen a godwyd arni wedyn a roddodd "
        "yr enw Tomen y Mur iddi, ond Mur y Castell yw ei henw yn y Mabinogion.[[cite:g01-heneb-tomen]]",
        "## Lleu ar y llwyfan",
        "Yn yr ugeinfed ganrif cafodd hanes Lleu, Blodeuwedd a Gronw fywyd newydd ar y llwyfan. Gwnaeth Saunders Lewis, a oedd "
        "yn anad dim yn ddramodydd, ef yn destun ei ddrama Blodeuwedd, un mewn cyfres o ddramâu a redodd ymlaen at Siwan, Brad a "
        "Cymru Fydd.[[cite:g07-bbc-saunders]] Felly mae’r bachgen a enillodd ei enw ag un ergyd fedrus at y dryw wedi dal i fyw "
        "ym marddoniaeth, enwau lleoedd a theatr Cymru, o Ddinas Dinlle i fryniau Ardudwy.",
    ],
)


# ================================================================ place: Tinkinswood
ADD["place:tinkinswood"] = dict(
    en=[
        "## The Farmers Who Came",
        "The people who raised the great stone were among the first farmers of the island. A study of ancient genomes in "
        "Nature Ecology and Evolution found that farming reached Britain about 4000 BC, brought mainly by farmers who came "
        "from the continent, and that the early farming people of Britain were close kin to those of Iberia, descended from "
        "farmers who had followed the Mediterranean route from the Aegean.[[cite:fb-brace]] Their tombs, like this one, were "
        "built to last.",
        "## Before the Dig of 1914",
        "Tinkinswood had drawn the eye of antiquaries long before it was dug. In the late eighteenth century the capstone lay "
        "almost at ground level and the chamber was partly buried, and much of the heap of stones on the mound was carted away "
        "in the nineteenth century. Inside the cairn the diggers found rows of small upright slabs whose purpose is still "
        "unknown, and an unusual stone-lined pit holding animal bones.[[cite:g40-cadw-tinkinswood]] Coflein notes that the "
        "capstone is pitched gently upward and thickens to the east, to make the front of the tomb more striking, and it counts "
        "the bones of at least fifty people, already scattered even where the deposits lay untouched.[[cite:g40-coflein-tinkinswood]]",
        "## An Ancestral Bone Pile",
        "Those scattered bones tell how the tomb was used. The National Museum sees in them ‘the creation of an ancestral bone "
        "pile’; few grave goods were laid with the dead, and the ceremonies for them were probably held outside the chamber, in "
        "the forecourt.[[cite:e3-tink-wm]] The tomb went on being visited for thousands of years: an Iron Age bone die and "
        "Roman and medieval pottery have been found there.[[cite:g40-coflein-tinkinswood]] Cadw judges that there is a strong "
        "chance that untouched deposits of burial and ritual still lie within it.[[cite:g40-cadw-tinkinswood]]",
        "## A Cousin in Gower",
        "Tinkinswood has a close cousin to the west. Parc le Breos in Gower, named after the medieval deer park around it, is a "
        "wedge-shaped cairn about twenty-two metres long, with a gallery and two pairs of side chambers. Its radiocarbon dates, "
        "the fullest for any chambered tomb in Wales, show that it was used for as long as 800 years from 3800 BC, or for as "
        "little as 300, and at least forty people were laid there, mostly as bones after their bodies had lain in the open "
        "elsewhere.[[cite:lp-parclebreos-coflein]] Together the two tombs show how the first farmers of the south honoured "
        "their dead, and why the great stone at Tinkinswood has been a place of wonder for more than five thousand years.",
    ],
    cy=[
        "## Y ffermwyr a ddaeth",
        "Roedd y bobl a gododd y garreg fawr ymhlith ffermwyr cyntaf yr ynys. Canfu astudiaeth o enomau hynafol yn Nature Ecology "
        "and Evolution i ffermio gyrraedd Prydain tua 4000 CC, yn bennaf gyda ffermwyr a ddaeth o’r cyfandir, ac mai perthnasau "
        "agos i bobl Iberia oedd ffermwyr cynnar Prydain, yn disgyn o ffermwyr a ddilynodd lwybr Môr y Canoldir o’r Aegean."
        "[[cite:fb-brace]] Codwyd eu beddrodau, fel hwn, i bara.",
        "## Cyn cloddio 1914",
        "Roedd Tinkinswood wedi denu sylw hynafiaethwyr ymhell cyn ei gloddio. Ar ddiwedd y ddeunawfed ganrif gorweddai’r maen "
        "capan bron ar lefel y ddaear ac roedd y siambr wedi’i chladdu’n rhannol, a chariwyd llawer o’r pentwr cerrig ar y "
        "domen ymaith yn y bedwaredd ganrif ar bymtheg. Y tu mewn i’r garnedd cafodd y cloddwyr resi o slabiau bach unionsyth "
        "nad yw eu diben yn hysbys o hyd, a phwll anarferol wedi’i leinio â cherrig yn dal esgyrn anifeiliaid."
        "[[cite:g40-cadw-tinkinswood]] Mae Coflein yn nodi bod y maen capan yn codi’n raddol tua’r dwyrain ac yn tewhau yno, i "
        "wneud blaen y beddrod yn fwy trawiadol, ac mae’n cyfrif esgyrn o leiaf hanner cant o bobl, wedi’u gwasgaru eisoes hyd "
        "yn oed lle na chyffyrddwyd â’r dyddodion.[[cite:g40-coflein-tinkinswood]]",
        "## Pentwr esgyrn yr hynafiaid",
        "Mae’r esgyrn gwasgaredig hynny’n dangos sut y defnyddid y beddrod. Mae’r Amgueddfa Genedlaethol yn gweld ynddynt greu "
        "pentwr esgyrn i’r hynafiaid; ychydig o nwyddau a roddwyd gyda’r meirw, ac mae’n debyg mai y tu allan i’r siambr, yn y "
        "blaengwrt, y cynhelid y defodau drostynt.[[cite:e3-tink-wm]] Daliwyd i ymweld â’r beddrod am filoedd o flynyddoedd: "
        "cafwyd yno ddis asgwrn o Oes yr Haearn a chrochenwaith Rhufeinig a chanoloesol.[[cite:g40-coflein-tinkinswood]] Barn "
        "Cadw yw bod siawns gref fod dyddodion claddu a defod heb eu cyffwrdd yn dal i orwedd ynddo.[[cite:g40-cadw-tinkinswood]]",
        "## Cefnder yng Ngŵyr",
        "Mae gan Tinkinswood gefnder agos i’r gorllewin. Carnedd ar ffurf lletem tua dau fetr ar hugain o hyd yw Parc le Breos "
        "yng Ngŵyr, a enwyd ar ôl y parc ceirw canoloesol o’i chwmpas, gydag oriel a dau bâr o siambrau ochr. Mae ei dyddiadau "
        "radiocarbon, y llawnaf i unrhyw siambr gladdu yng Nghymru, yn dangos iddi gael ei defnyddio am gymaint ag 800 mlynedd o "
        "3800 CC, neu am gyn lleied â 300, a gosodwyd o leiaf ddeugain o bobl yno, gan mwyaf fel esgyrn wedi i’w cyrff orwedd yn "
        "yr awyr agored mewn man arall.[[cite:lp-parclebreos-coflein]] Gyda’i gilydd mae’r ddau feddrod yn dangos sut yr "
        "anrhydeddai ffermwyr cyntaf y de eu meirw, a pham y bu’r maen mawr yn Tinkinswood yn rhyfeddod ers dros bum mil o "
        "flynyddoedd.",
    ],
)


# ================================================================ event: Iron at Merthyr
ADD["event:Iron at Merthyr"] = dict(
    en=[
        "## Lady Charlotte at Dowlais",
        "The works that the partners of 1759 began had, by the 1830s, a remarkable woman at its heart. Charlotte married John "
        "Guest in 1833, at the age of twenty-one, and kept the accounts of the Dowlais works by double entry. She had learned "
        "French, German and Italian, and studied Greek, Latin, Hebrew and Persian. With the help of Tegid, who copied each story "
        "for her in modern spelling, and of Carnhuanawc, her chief helper, she translated the Mabinogion, printed by W. Rees of "
        "Llandovery in seven parts between 1838 and 1849.[[cite:g13-phillips-guest]] In 1837 she laid the first stone of the "
        "Taff Vale Railway’s viaduct over the Rhondda at Pontypridd, the line that carried Dowlais iron to the "
        "sea.[[cite:g41-coflein-tvr-pontypridd]]",
        "## Stables, Schools and a Library",
        "The Guests built for their workpeople as well as for their furnaces. The stables of the works, put up for Josiah John "
        "Guest in 1820, have a great cast-iron clock face in the pediment and an eight-sided timber lantern, and their large "
        "upper rooms were a school for boys until the Dowlais Schools were built in 1854–5.[[cite:k8-dowlais-stables]] When "
        "Sir John died, the workmen of Dowlais agreed in March 1854 to raise a memorial to him and gathered £2,200. The Guest "
        "Memorial Library and reading room, probably designed by Sir Charles Barry, opened in 1863, and the workmen’s money paid "
        "for scholarships each year for children of the Dowlais schools.[[cite:k8-dowlais-library]]",
        "## After Sir John",
        "The works did not falter when its master was gone. After 1852 it was run by his trustees, G. T. Clark and Henry Austin "
        "Bruce, later the first Lord Aberdare. In 1869 the steelworks cast a block of seventy tons for a steam hammer, and the "
        "metal stayed molten for more than twelve hours. From 1882 Edward Pritchard Martin was general manager for twenty years, "
        "and Thomas F. Harvey of the works designed new hot blast stoves.[[cite:k8-dowlais-graces]] On 9 July 1900 the Dowlais "
        "Iron Company joined with Arthur Keen’s company to form Guest, Keen and Co.,[[cite:fin4-graces-gkn]] and the Blast Engine "
        "House of 1905–7, built to blow the new furnaces, still stands, listed at Grade II*.[[cite:it-cadw-dowlais-engine]] It "
        "is the last great witness on the hill of the iron that nine partners first smelted at Dowlais in 1759.",
    ],
    cy=[
        "## Arglwyddes Charlotte yn Nowlais",
        "Erbyn y 1830au roedd gwraig ryfeddol wrth galon y gwaith a ddechreuodd partneriaid 1759. Priododd Charlotte â John Guest "
        "yn 1833, yn un ar hugain oed, a chadwai gyfrifon gwaith Dowlais drwy gofnodi dwbl. Roedd wedi dysgu Ffrangeg, Almaeneg "
        "ac Eidaleg, ac astudio Groeg, Lladin, Hebraeg a Pherseg. Gyda chymorth Tegid, a gopïai bob stori iddi mewn orgraff "
        "fodern, a Charnhuanawc, ei phrif gynorthwywr, cyfieithodd y Mabinogion, a argraffwyd gan W. Rees o Lanymddyfri mewn "
        "saith rhan rhwng 1838 a 1849.[[cite:g13-phillips-guest]] Yn 1837 gosododd garreg gyntaf traphont Rheilffordd Cwm Taf dros "
        "afon Rhondda ym Mhontypridd, y lein a gludai haearn Dowlais i’r môr.[[cite:g41-coflein-tvr-pontypridd]]",
        "## Stablau, ysgolion a llyfrgell",
        "Adeiladai teulu Guest i’w gweithwyr yn ogystal ag i’w ffwrneisi. Mae gan stablau’r gwaith, a godwyd i Josiah John Guest "
        "yn 1820, wyneb cloc mawr o haearn bwrw yn y pediment a llusern bren wythochrog, a bu eu hystafelloedd mawr i fyny’r "
        "grisiau’n ysgol i fechgyn nes codi Ysgolion Dowlais yn 1854–5.[[cite:k8-dowlais-stables]] Pan fu farw Syr John, "
        "cytunodd gweithwyr Dowlais ym mis Mawrth 1854 i godi cofeb iddo a chasglu £2,200. Agorodd Llyfrgell Goffa Guest a’i "
        "hystafell ddarllen, a gynlluniwyd yn ôl pob tebyg gan Syr Charles Barry, yn 1863, a thalai arian y gweithwyr am "
        "ysgoloriaethau bob blwyddyn i blant ysgolion Dowlais.[[cite:k8-dowlais-library]]",
        "## Wedi dyddiau Syr John",
        "Ni phallodd y gwaith pan aeth ei feistr. Wedi 1852 fe’i rhedwyd gan ei ymddiriedolwyr, G. T. Clark a Henry Austin Bruce, "
        "yr Arglwydd Aberdâr cyntaf yn ddiweddarach. Yn 1869 bwriodd y gwaith dur floc o saith deg tunnell i ordd stêm, ac arhosodd "
        "y metel yn dawdd am dros ddeuddeg awr. O 1882 bu Edward Pritchard Martin yn rheolwr cyffredinol am ugain mlynedd, a "
        "chynlluniodd Thomas F. Harvey o’r gwaith stofau chwyth poeth newydd.[[cite:k8-dowlais-graces]] Ar 9 Gorffennaf 1900 "
        "ymunodd Cwmni Haearn Dowlais â chwmni Arthur Keen i ffurfio Guest, Keen and Co.,[[cite:fin4-graces-gkn]] ac mae Tŷ’r "
        "Injan Chwyth o 1905–7, a godwyd i chwythu’r ffwrneisi newydd, yn dal i sefyll, wedi’i restru’n Radd II*."
        "[[cite:it-cadw-dowlais-engine]] Dyma’r tyst mawr olaf ar y bryn i’r haearn a doddodd naw partner gyntaf yn Nowlais yn "
        "1759.",
    ],
)


# ================================================================ person: Glewlwyd
ADD["person:glewlwyd"] = dict(
    en=[
        "## The Book That Keeps His Gate",
        "Glewlwyd’s oldest words have come down to us in a single book, and its own story is worth the telling. The Black Book "
        "of Carmarthen was written by men of Deheubarth, whose accent may still be heard near its first home, the Priory of St "
        "John, founded for the Black Canons about 1148 at the east end of Carmarthen.[[cite:g3a-evans-bbc]] It was the work of "
        "one scribe, writing at different times of his life before and about the year 1250. The treasurer of St Davids gave it "
        "to Sir John Price, it passed to Hengwrt and then to Peniarth, and in 1904 Sir John Williams bought it for "
        "£5,500.[[cite:nlw-black]] The scholar Jasper Gryffyth, warden of Ruthin Hospital, who died in 1614, once owned it and "
        "wrote his name in it in Hebrew letters.[[cite:g3a-nlw-bbc]]",
        "## The Earliest Arthurian Story",
        "From the poem at the gate Glewlwyd walked into the oldest long story of Arthur in any language. Peter Bartrum calls "
        "Culhwch and Olwen ‘the earliest full-length Arthurian story’, put into its final form about 1100, well before Geoffrey "
        "of Monmouth wrote.[[cite:g65-wcd-culhwch]] A complete copy is kept in the Red Book of Hergest and part of another in "
        "the White Book of Rhydderch, and it is one of the oldest prose texts in Cymraeg.[[cite:g44-bbc-culhwch]] So the porter "
        "of Arthur stands at the door both in the oldest Arthurian poem of the Black Book and in the oldest Arthurian prose.",
        "## Arthur’s Father at the Gate",
        "The roll of heroes that Arthur gives at Glewlwyd’s gate reaches back a generation. In the same poem Mabon son of "
        "Modron is called the ‘servant of Uthr Bendragon’, and Bartrum notes that Uthr was known to the Welsh in this way long "
        "before Geoffrey made him famous.[[cite:g45-wcd-uthr]] Glewlwyd, then, kept the gate of a court whose memory ran from "
        "Arthur’s father to Arthur’s nephews. From the Black Book to the Red Book, and on to the later romances of Caerllion, "
        "the strong grey porter of the mighty grasp was always the first face a stranger saw at Arthur’s door.",
    ],
    cy=[
        "## Y llyfr sy’n cadw’i borth",
        "Daeth geiriau hynaf Glewlwyd i lawr atom mewn un llyfr, ac mae ei hanes ei hun yn werth ei adrodd. Ysgrifennwyd Llyfr "
        "Du Caerfyrddin gan wŷr o Ddeheubarth, y gellir clywed eu hacen o hyd ger ei gartref cyntaf, Priordy Sant Ioan, a "
        "sefydlwyd i’r Canoniaid Duon tua 1148 ym mhen dwyreiniol Caerfyrddin.[[cite:g3a-evans-bbc]] Gwaith un copïydd ydoedd, "
        "yn ysgrifennu ar wahanol adegau yn ei fywyd cyn y flwyddyn 1250 ac oddeutu hynny. Rhoddodd trysorydd Tyddewi ef i Syr "
        "John Prys, aeth i Hengwrt ac yna i Beniarth, ac yn 1904 prynodd Syr John Williams ef am £5,500.[[cite:nlw-black]] Bu’n "
        "eiddo unwaith i’r ysgolhaig Jasper Gryffyth, warden Ysbyty Rhuthun, a fu farw yn 1614, ac ysgrifennodd ef ei enw ynddo "
        "mewn llythrennau Hebraeg.[[cite:g3a-nlw-bbc]]",
        "## Y stori Arthuraidd gynharaf",
        "O’r gerdd wrth y porth cerddodd Glewlwyd i mewn i’r stori hir hynaf am Arthur mewn unrhyw iaith. Mae Peter Bartrum yn "
        "galw Culhwch ac Olwen yn ‘the earliest full-length Arthurian story’, a gafodd ei ffurf derfynol tua 1100, ymhell cyn i "
        "Sieffre o Fynwy ysgrifennu.[[cite:g65-wcd-culhwch]] Cedwir copi cyflawn yn Llyfr Coch Hergest a rhan o un arall yn "
        "Llyfr Gwyn Rhydderch, ac mae’n un o’r testunau rhyddiaith hynaf yn Gymraeg.[[cite:g44-bbc-culhwch]] Felly mae porthor "
        "Arthur yn sefyll wrth y drws yn y gerdd Arthuraidd hynaf yn y Llyfr Du ac yn y rhyddiaith Arthuraidd hynaf hefyd.",
        "## Tad Arthur wrth y porth",
        "Mae’r rhestr o arwyr a rydd Arthur wrth borth Glewlwyd yn cyrraedd yn ôl genhedlaeth. Yn yr un gerdd gelwir Mabon fab "
        "Modron yn was i Uthr Bendragon, ac mae Bartrum yn nodi bod y Cymry’n adnabod Uthr fel hyn ymhell cyn i Sieffre ei wneud "
        "yn enwog.[[cite:g45-wcd-uthr]] Roedd Glewlwyd, felly, yn cadw porth llys yr oedd ei gof yn rhedeg o dad Arthur i neiaint "
        "Arthur. O’r Llyfr Du i’r Llyfr Coch, ac ymlaen i ramantau diweddarach Caerllion, y porthor llwyd cryf, gafaelfawr oedd "
        "yr wyneb cyntaf a welai dieithryn wrth ddrws Arthur bob amser.",
    ],
)


# ================================================================ event: The Tryweryn Act
ADD["event:The Tryweryn Act"] = dict(
    en=[
        "## From a Newspaper to the Streets of Liverpool",
        "The fight against the Act began more than a year before it reached the Commons. The people of the valley first read "
        "of the scheme in the Liverpool Daily Post of 22 December 1955,[[cite:nlw-tryweryn]] and on 23 March 1956 they formed "
        "the Capel Celyn Defence Committee, with Dafydd Roberts as chairman and Elizabeth Watkin Jones as "
        "secretary.[[cite:dwb-watkin-jones]] On 21 November 1956 all but five of the people of Cwm Tryweryn marched through the "
        "streets of Liverpool with banners against the plan,[[cite:mx-celyn-nlw2]] led by Gwynfor Evans.[[cite:dwb-watkin-jones]]",
        "## The Votes of 1957",
        "When the bill came to its second reading in July 1957 it was carried by 166 votes to 117, and not one of the 36 members "
        "for Wales voted for it.[[cite:dw-dailypost-1957]] So the bill was carried without the "
        "vote of a single member for Wales.",
        "## Llyn Celyn",
        "Work began in 1960, and by 1965 the valley was gone. Llyn Celyn was built as a regulating reservoir in the Dee "
        "catchment, to give Liverpool a steady supply of water. Some 320 hectares were drowned under 81 million cubic metres of "
        "water, with the village of Capel Celyn and twelve farms.[[cite:g15-coflein-celyn]] At the opening on 21 October 1965 "
        "hundreds of people from all over Wales came to protest, the wires of the microphones had been cut, and the ceremony "
        "lasted less than three minutes.[[cite:g15-dailypost-opening]] Beside the lake stands the memorial chapel designed by "
        "the sculptor R. L. Gapper of Aberystwyth, built of stone from the lost farm of Gwern Delwau and from the old chapel "
        "itself. Gapper meant it to look like a boat, a sign that the culture and faith of the valley outlived the "
        "flood.[[cite:lp-celyn-cadw]]",
        "## Cofiwch Dryweryn",
        "The valley’s name was soon written on the walls of Wales. In the autumn of 1963 or 1964 Meic Stephens painted "
        "‘Cofiwch Tryweryn’ in white paint on the wall of an old barn about a mile north of Llanrhystud, and other hands later "
        "put in the correct mutation, ‘Dryweryn’.[[cite:g15-bbc-meicstephens]] When the wall was attacked in 2019, more than a "
        "hundred new murals were painted across Wales.[[cite:pcw-cofiwch]] The Act of 1957 drowned a village, but the words on "
        "the wall have made sure that Wales still remembers it.",
    ],
    cy=[
        "## O bapur newydd i strydoedd Lerpwl",
        "Dechreuodd y frwydr yn erbyn y Ddeddf fwy na blwyddyn cyn iddi gyrraedd Tŷ’r Cyffredin. Darllenodd pobl y cwm am y "
        "cynllun gyntaf yn y Liverpool Daily Post ar 22 Rhagfyr 1955,[[cite:nlw-tryweryn]] ac ar 23 Mawrth 1956 ffurfiwyd "
        "Pwyllgor Amddiffyn Capel Celyn, gyda Dafydd Roberts yn gadeirydd ac Elizabeth Watkin Jones yn "
        "ysgrifennydd.[[cite:dwb-watkin-jones]] Ar 21 Tachwedd 1956 gorymdeithiodd pawb ond pump o bobl Cwm Tryweryn drwy "
        "strydoedd Lerpwl gyda baneri yn erbyn y cynllun,[[cite:mx-celyn-nlw2]] dan arweiniad Gwynfor Evans.[[cite:dwb-watkin-jones]]",
        "## Pleidleisiau 1957",
        "Pan ddaeth y mesur i’w ail ddarlleniad ym mis Gorffennaf 1957 fe’i pasiwyd o 166 o bleidleisiau i 117, ac ni phleidleisiodd "
        "yr un o’r 36 aelod dros Gymru drosto.[[cite:dw-dailypost-1957]] Felly pasiwyd y mesur heb "
        "bleidlais yr un aelod dros Gymru.",
        "## Llyn Celyn",
        "Dechreuodd y gwaith yn 1960, ac erbyn 1965 roedd y cwm wedi mynd. Codwyd Llyn Celyn yn gronfa reoleiddio yn nalgylch "
        "afon Dyfrdwy, i roi cyflenwad cyson o ddŵr i Lerpwl. Boddwyd tua 320 hectar dan 81 miliwn metr ciwbig o ddŵr, gyda "
        "phentref Capel Celyn a deuddeg fferm.[[cite:g15-coflein-celyn]] Yn yr agoriad ar 21 Hydref 1965 daeth cannoedd o bobl o "
        "bob rhan o Gymru i brotestio, roedd gwifrau’r meicroffonau wedi’u torri, a pharodd y seremoni lai na thri munud."
        "[[cite:g15-dailypost-opening]] Ger y llyn saif y capel coffa a gynlluniwyd gan y cerflunydd R. L. Gapper o Aberystwyth, "
        "wedi’i godi o gerrig fferm goll Gwern Delwau ac o’r hen gapel ei hun. Bwriad Gapper oedd iddo edrych fel cwch, arwydd i "
        "ddiwylliant a ffydd y cwm oroesi’r llif.[[cite:lp-celyn-cadw]]",
        "## Cofiwch Dryweryn",
        "Cyn hir ysgrifennwyd enw’r cwm ar furiau Cymru. Yn hydref 1963 neu 1964 paentiodd Meic Stephens ‘Cofiwch Tryweryn’ mewn "
        "paent gwyn ar wal hen ysgubor tua milltir i’r gogledd o Lanrhystud, a rhoddodd dwylo eraill y treiglad cywir, "
        "‘Dryweryn’, i mewn wedyn.[[cite:g15-bbc-meicstephens]] Pan ymosodwyd ar y wal yn 2019, paentiwyd dros gant o furluniau "
        "newydd ledled Cymru.[[cite:pcw-cofiwch]] Boddodd Deddf 1957 bentref, ond mae’r geiriau ar y wal wedi sicrhau bod Cymru’n "
        "dal i’w gofio.",
    ],
)


# ================================================================ event: Copperopolis
ADD["event:Copperopolis"] = dict(
    en=[
        "## Before Swansea",
        "Copper came to the valleys of the south long before the Hafod was built. In 1584 the Mines Royal Society built a "
        "copper smelting works at Aberdulais, near Neath, with ore from Cornish mines such as St Ives and St Just. The skill was "
        "brought by German craftsmen, and the first manager was Ulrich Frosse; later the work moved down the valley to Neath "
        "Abbey.[[cite:k6-neathcopper]] The first Swansea works was at Landore, begun in 1717 by John Lane of "
        "Bristol.[[cite:cx-llangyfelach]] After it came the Cambrian in 1720, White Rock in 1737, Middle Bank and Upper Bank in "
        "1755–57, another at Landore in 1793, the Hafod in 1808–09 and the Morfa, a rolling mill from 1828 and a smelter from "
        "1835; about 1837 the Vivians began the workers’ suburb of Trevivian.[[cite:op-cadw]]",
        "## Ore from Every Ocean",
        "As the works multiplied, ships brought ore from the ends of the earth. Changes to Britain’s tariffs in the late 1820s let "
        "Swansea fetch ore from any port, and in the 1830s and 1840s its furnaces made more than 40 per cent of all the "
        "smelted copper in the world. In 1848 the Hafod smelted ore from Cornwall and Devon, from Cuba and from the Burra Burra "
        "‘Monster Mine’ of South Australia, and the French engineer Le Play wrote that Swansea took ore from Cuba, Mexico, "
        "Colombia, Peru, Chile, Australia and New Zealand.[[cite:op-commodities]] The last copper barque from Chile sailed into "
        "Swansea in 1902.[[cite:cu-capehorners]]",
        "## The Metallurgical Centre of the World",
        "The Vivians made Swansea more than a copper town. Henry Hussey Vivian, born at Singleton in 1821, managed the Hafod for "
        "his father from 1845 and took full control in 1855. He drew many by-products from copper and took out patents for "
        "spelter, gold, silver, nickel and cobalt, and from 1864 he began to win sulphuric acid from the copper smoke. Under his "
        "influence, the Dictionary of Welsh Biography says, Swansea became ‘the metallurgical centre of the world’, and in 1893 "
        "he was made the first Baron Swansea.[[cite:op-hhv]] His father’s work had already drawn Michael Faraday, who wrote that "
        "he was anxious to see Vivian’s ‘magnificent flue’ at the Hafod.[[cite:cu-faraday-letter]] So the valley that began with "
        "one works at Landore came to lead the world in the science of metals as well as in copper.",
    ],
    cy=[
        "## Cyn Abertawe",
        "Daeth copr i gymoedd y de ymhell cyn codi’r Hafod. Yn 1584 cododd Cymdeithas y Mwynfeydd Brenhinol waith toddi copr yn "
        "Aberdulais, ger Castell-nedd, gyda mwyn o fwyngloddiau Cernyw megis St Ives a St Just. Crefftwyr o’r Almaen a ddaeth â’r "
        "sgil, a’r rheolwr cyntaf oedd Ulrich Frosse; yn ddiweddarach symudodd y gwaith i lawr y dyffryn i Fynachlog "
        "Nedd.[[cite:k6-neathcopper]] Yng Nglandŵr yr oedd gwaith cyntaf Abertawe, a ddechreuwyd yn 1717 gan John Lane o "
        "Fryste.[[cite:cx-llangyfelach]] Ar ei ôl daeth y Cambrian yn 1720, White Rock yn 1737, Middle Bank ac Upper Bank yn "
        "1755–57, un arall yng Nglandŵr yn 1793, yr Hafod yn 1808–09 a’r Morfa, melin rolio o 1828 a gwaith toddi o 1835; tua "
        "1837 dechreuodd teulu Vivian faestref y gweithwyr, Trevivian.[[cite:op-cadw]]",
        "## Mwyn o bob cefnfor",
        "Wrth i’r gweithfeydd amlhau, dôi llongau â mwyn o bellafoedd byd. Gadawodd newidiadau i dollau Prydain ddiwedd y 1820au "
        "i Abertawe gyrchu mwyn o unrhyw borthladd, ac yn y 1830au a’r 1840au gwnâi ei ffwrneisi dros 40 y cant o holl gopr "
        "tawdd y byd. Yn 1848 toddai’r Hafod fwyn o Gernyw a Dyfnaint, o Giwba ac o ‘Monster Mine’ Burra Burra yn Ne Awstralia, "
        "ac ysgrifennodd y peiriannydd Ffrengig Le Play fod Abertawe’n derbyn mwyn o Giwba, Mecsico, Colombia, Periw, Chile, "
        "Awstralia a Seland Newydd.[[cite:op-commodities]] Hwyliodd y barc copr olaf o Chile i Abertawe yn 1902."
        "[[cite:cu-capehorners]]",
        "## Canolfan feteleg y byd",
        "Gwnaeth teulu Vivian Abertawe’n fwy na thref gopr. Bu Henry Hussey Vivian, a aned yn Singleton yn 1821, yn rheoli’r Hafod "
        "i’w dad o 1845 a chymryd rheolaeth lawn yn 1855. Tynnodd lawer o sgil-gynhyrchion o gopr a chymryd patentau am sbelter, "
        "aur, arian, nicel a chobalt, ac o 1864 dechreuodd gael asid sylffwrig o fwg y copr. Dan ei ddylanwad, medd y "
        "Bywgraffiadur, daeth Abertawe’n ganolfan feteleg y byd, ac yn 1893 fe’i gwnaed yn Farwn Abertawe cyntaf.[[cite:op-hhv]] "
        "Roedd gwaith ei dad eisoes wedi denu Michael Faraday, a ysgrifennodd ei fod yn awyddus i weld ‘magnificent flue’ Vivian "
        "yn yr Hafod.[[cite:cu-faraday-letter]] Felly daeth y cwm a ddechreuodd gydag un gwaith yng Nglandŵr i arwain y byd yng "
        "ngwyddor metelau yn ogystal â mewn copr.",
    ],
)


# ================================================================ person: Gwyn ap Nudd
ADD["person:gwyn-ap-nudd"] = dict(
    en=[
        "## Collen on the Tor",
        "The meeting of Gwyn and Collen was set on one of the most famous hills in Britain. The Victoria County History of "
        "Somerset tells how Saint Collen settled at the foot of Glastonbury Tor, and on its summit met and overcame Gwyn ap Nudd, "
        "Prince of the Lower World, and hallowed the place by building a chapel to Saint Michael.[[cite:g82-vch-collen]] The "
        "Welsh Life of Collen, whose oldest copy is in a manuscript of 1536, tells of Gwyn’s messenger dressed in red and blue, "
        "and the saint’s answer that the red on one side meant burning and the blue on the other meant cold. Collen is the saint "
        "of Llangollen, and all but one of the Welsh calendars keep his feast on 21 May.[[cite:sp-collen-lbs]]",
        "## Lludd and Gwythyr",
        "The May Day fight bound Gwyn to some of the great names of the island. Creiddylad’s father was Lludd Llaw Ereint, Lludd of "
        "the Silver Hand, and Bartrum notes that John Rhŷs saw Nodens of Lydney, the Irish Nuadu and the Welsh Nudd as one, and held "
        "that Nudd became Lludd through the pattern of names with matching sounds.[[cite:g69-wcd-lludd]] Gwyn’s rival, Gwythyr son "
        "of Greidawl, was no lesser man: the Triads name among the Three Great Queens of Arthur ‘Gwenhwyfar daughter of Gwythyr "
        "son of Greidiawl’.[[cite:g65-tri-gwenhwyfar]] So the warrior Gwyn fought every first of May was, in the Triads, the father "
        "of Arthur’s queen.",
        "## Among the Fair Folk",
        "As king of the Tylwyth Teg, Gwyn ruled a whole people of Welsh lore. Wirt Sikes, who "
        "gathered it in his book British Goblins, sorted the fairies of Wales into five kinds: the Ellyllon or elves, the "
        "Coblynau of the mines, the Bwbachod of the house, the Gwragedd Annwn of the lakes and streams, and the Gwyllion of the "
        "mountains. He writes that they were also called Bendith y Mamau, and that Craig y Ddinas in the Vale of Neath was long "
        "their stronghold, where the court of the last fairies seen in Wales was held.[[cite:g44-sikes-goblins]] The poet Elfed "
        "made Gwyn the subject of one of his best-loved nature lyrics,[[cite:g65-dwb-elfed]] and so the lord of Annwn rides on, "
        "from the Black Book of Carmarthen to the hymn-writer’s song.",
    ],
    cy=[
        "## Collen ar y Tor",
        "Gosodwyd cyfarfod Gwyn a Collen ar un o fryniau enwocaf Prydain. Mae Victoria County History Gwlad yr Haf yn adrodd sut "
        "yr ymsefydlodd Sant Collen wrth droed Tor Glastonbury, ac ar ei gopa cyfarfod â Gwyn ap Nudd, Tywysog yr Is-fyd, a’i "
        "drechu, a sancteiddio’r lle drwy godi capel i Sant Mihangel.[[cite:g82-vch-collen]] Mae Buchedd Collen, y mae ei chopi "
        "hynaf mewn llawysgrif o 1536, yn sôn am negesydd Gwyn wedi’i wisgo mewn coch a glas, ac ateb y sant mai llosgi oedd "
        "ystyr y coch ar un ochr ac oerni oedd ystyr y glas ar y llall. Collen yw sant Llangollen, ac mae pob un ond un o’r "
        "calendrau Cymreig yn cadw’i ŵyl ar 21 Mai.[[cite:sp-collen-lbs]]",
        "## Lludd a Gwythyr",
        "Clymodd ymladdfa Calan Mai Wyn wrth rai o enwau mawr yr ynys. Tad Creiddylad oedd Lludd Llaw Ereint, ac mae Bartrum yn "
        "nodi i John Rhŷs weld Nodens o Lydney, Nuadu Iwerddon a Nudd y Cymry yn un, a chredu i Nudd droi’n Lludd drwy batrwm "
        "enwau â seiniau cyfatebol.[[cite:g69-wcd-lludd]] Nid oedd gwrthwynebydd Gwyn, Gwythyr fab Greidawl, yn llai o ŵr: mae’r "
        "Trioedd yn enwi ymhlith Tair Prif Frenhines Arthur Gwenhwyfar ferch Gwythyr fab Greidiawl.[[cite:g65-tri-gwenhwyfar]] "
        "Felly roedd y rhyfelwr yr ymladdai Gwyn ag ef bob Calan Mai, yn y Trioedd, yn dad i frenhines Arthur.",
        "## Ymhlith y Tylwyth Teg",
        "Fel brenin y Tylwyth Teg, rheolai Gwyn bobl gyfan o draddodiad Cymru. Rhannodd Wirt Sikes, a’u "
        "casglodd yn ei lyfr British Goblins, dylwyth teg Cymru yn bum math: yr Ellyllon, Coblynau’r mwynfeydd, "
        "Bwbachod y tŷ, Gwragedd Annwn y llynnoedd a’r nentydd, a Gwyllion y mynyddoedd. Mae’n dweud y gelwid hwy hefyd yn "
        "Fendith y Mamau, ac mai Craig y Ddinas yng Nghwm Nedd fu eu cadarnle’n hir, lle cynhaliwyd llys y tylwyth teg olaf a "
        "welwyd yng Nghymru.[[cite:g44-sikes-goblins]] Gwnaeth y bardd Elfed Wyn yn destun un o’i delynegion natur mwyaf "
        "poblogaidd,[[cite:g65-dwb-elfed]] ac felly mae arglwydd Annwn yn dal i farchogaeth, o Lyfr Du Caerfyrddin i gân yr "
        "emynydd.",
    ],
)


# ================================================================ event: Footprints in the Severn mud
ADD["event:Footprints in the Severn mud"] = dict(
    en=[
        "## A Sea That Kept Rising",
        "The families of Goldcliff lived on a coast that was moving under their feet. Eighteen thousand years ago the seas "
        "around northern Europe were some 400 feet lower than today, and Britain was joined to the continent by a wide plain "
        "that archaeologists call Doggerland. At its fastest the sea rose three to six feet in a century, and on flat land a rise "
        "of six feet could move the shore inland by miles. National Geographic reported that at Goldcliff Martin Bell’s team "
        "found 39 footprints of three or four people on the edge of what had been an island 8,000 years "
        "ago.[[cite:g40-ngm-doggerland]] By 6100 BC the last land bridge was gone, and Britain had become an "
        "island.[[cite:g40-bbc-island]]",
        "## Six Metres of Mud",
        "The same rising water that drowned the land also saved its story. At Goldcliff the footprints lie in six metres of "
        "layered silts between two drowned forests.[[cite:gold-past]] Around them grew the woods of the Middle Stone Age, of "
        "birch, hazel, pine, oak and elm, where red deer, roe deer, wild cattle and pigs ran.[[cite:mw-afterice]]",
        "## Neighbours Along the Coast",
        "The walkers in the Severn mud were not alone in Wales. The known camps of the Middle Stone Age cluster on the coasts, at "
        "Prestatyn, Rhuddlan, Rhyl, Trwyn Du, Burry Holms, Lydstep and Goldcliff, with hunting camps in the uplands at Waun "
        "Fignen Felen and Llyn Brenig. The earliest dated site in Wales is The Nab Head in Pembrokeshire, about 10,500 years "
        "old.[[cite:heneb-meso]] Beads of shale were made there, and a small carved figure found at The Nab Head is the most "
        "discussed piece of Middle Stone Age carving in Britain.[[cite:nab-intarch]]",
        "## The Cranes Come Home",
        "The world of the Goldcliff families came to an end about 6,000 years ago, when new people came to these shores in boats, "
        "bringing sheep, cattle and grain.[[cite:g40-ngm-doggerland]] Yet one of their neighbours has come back. Cranes, whose "
        "prints lie beside the children’s, bred on the Gwent Levels in 2016 for the first time in Wales for some four hundred "
        "years.[[cite:wt-crane-gwent]] So on the same wide shore where children once ran beside their parents to the fish traps, "
        "the cranes walk again on the mud of the Severn.",
    ],
    cy=[
        "## Môr a oedd yn dal i godi",
        "Roedd teuluoedd Allteuryn yn byw ar arfordir a oedd yn symud dan eu traed. Ddeunaw mil o flynyddoedd yn ôl roedd y moroedd "
        "o gwmpas gogledd Ewrop tua 400 troedfedd yn is nag heddiw, ac roedd Prydain ynghlwm wrth y cyfandir gan wastadedd eang "
        "y mae archaeolegwyr yn ei alw’n Doggerland. Ar ei gyflymaf codai’r môr dair i chwe throedfedd mewn canrif, ac ar dir "
        "gwastad gallai codiad o chwe throedfedd symud y lan filltiroedd i mewn i’r tir. Adroddodd National Geographic i dîm "
        "Martin Bell gael yn Allteuryn 39 o olion traed tri neu bedwar o bobl ar ymyl yr hyn a fu’n ynys 8,000 o flynyddoedd "
        "yn ôl.[[cite:g40-ngm-doggerland]] Erbyn 6100 CC roedd y bont dir olaf wedi mynd, a Phrydain wedi dod yn "
        "ynys.[[cite:g40-bbc-island]]",
        "## Chwe metr o laid",
        "Yr un dŵr a gododd ac a foddodd y tir a achubodd ei stori hefyd. Yn Allteuryn mae’r olion traed yn gorwedd mewn chwe "
        "metr o haenau silt rhwng dwy goedwig dan ddŵr.[[cite:gold-past]] O’u cwmpas tyfai coedwigoedd Oes Ganol y Cerrig, o "
        "fedw, cyll, pinwydd, derw a llwyfen, lle rhedai ceirw coch, iyrchod, gwartheg gwyllt a moch.[[cite:mw-afterice]]",
        "## Cymdogion ar hyd yr arfordir",
        "Nid oedd y cerddwyr yn llaid Hafren ar eu pen eu hunain yng Nghymru. Mae gwersylloedd hysbys Oes Ganol y Cerrig yn "
        "clystyru ar yr arfordiroedd, ym Mhrestatyn, Rhuddlan, y Rhyl, Trwyn Du, Burry Holms, Lydstep ac Allteuryn, gyda "
        "gwersylloedd hela yn yr ucheldir yn Waun Fignen Felen a Llyn Brenig. Y safle cynharaf a ddyddiwyd yng Nghymru yw The "
        "Nab Head yn Sir Benfro, tua 10,500 o flynyddoedd oed.[[cite:heneb-meso]] Gwnaed gleiniau o siâl yno, ac mae ffigur bach "
        "cerfiedig a gafwyd yn The Nab Head yn un o’r darnau o gerfio o Oes Ganol y Cerrig y trafodir fwyaf arnynt ym "
        "Mhrydain.[[cite:nab-intarch]]",
        "## Y garanod yn dod adref",
        "Daeth byd teuluoedd Allteuryn i ben tua 6,000 o flynyddoedd yn ôl, pan ddaeth pobl newydd i’r glannau hyn mewn cychod, "
        "gyda defaid, gwartheg a grawn.[[cite:g40-ngm-doggerland]] Eto mae un o’u cymdogion wedi dod yn ôl. Bu’r garanod, y mae "
        "olion eu traed yn gorwedd wrth ymyl rhai’r plant, yn nythu ar Wastadeddau Gwent yn 2016 am y tro cyntaf yng Nghymru ers "
        "rhyw bedwar can mlynedd.[[cite:wt-crane-gwent]] Felly ar yr un lan lydan lle rhedai plant unwaith wrth ochr eu rhieni "
        "at y trapiau pysgod, mae’r garanod yn cerdded eto ar laid Hafren.",
    ],
)


# ================================================================ person: Madog ap Maredudd
ADD["person:madog-ap-maredudd"] = dict(
    en=[
        "## Mathrafal, Seat of Kings",
        "Madog’s power had its home above Meifod. Sir John Edward Lloyd describes Mathrafal as the chief seat of Powys and one "
        "of the three royal seats of Wales, with the rolling hills of the great commote of Caereinion behind it, the heart of "
        "southern Powys, where its princes could find refuge in their direst need.[[cite:t3b-lloyd-caereinion]] Coflein records "
        "there a banked and ditched enclosure about a hundred metres square beside the river Banwy, with a mound nearly five "
        "metres high at one corner, dug in 1989.[[cite:lp-mathrafal-coflein]] In 1156 Madog rebuilt the church of Meifod in the "
        "newest style, with a new dedication to the Virgin Mary, and built a castle at Mathrafal, perhaps to make the two a "
        "centre of power for his son Llywelyn.[[cite:g1a-saints-tysilio]]",
        "## Cynddelw’s Song for Tysilio",
        "In those last years his chief poet gave Powys a song for its own saint. Cynddelw’s Canu Tysilio was made about 1156–60, "
        "probably at Madog’s wish, in praise of Tysilio, a son of Brochfael of the royal line of Powys, and it calls the "
        "graveyard of Meifod the burial place of kings.[[cite:g1a-saints-tysilio]] When Madog died, Cynddelw mourned him in "
        "words that Lloyd put into English: ‘Poet’s friend, poet’s bond, who spoke right well, / He was a stedfast anchor in the "
        "waste of the wide sea’.[[cite:g3a-lloyd-powys]]",
        "## The Sons of Madog",
        "His sons carried his name into the next age. Among them were Gruffydd, Owain Fychan, Owain Brogyntyn and Cynwrig "
        "Efell.[[cite:g3a-dwb-madog]] Owain Fychan was lord of Mechain, Cynllaith and Mochnant Is Rhaeadr, and in 1163 he and "
        "his cousin Owain Cyfeiliog stormed and destroyed the royal castle of Carreghofa; Cynddelw sang of him ‘Leading his host "
        "mid the uproar of battle — / A roar as of torrents falling into the full sea’.[[cite:f8c-lloyd2-owainfychan]] When "
        "Gruffydd, called Gruffudd Maelor, died in 1191, the chronicle called him ‘the most generous of all the princes of "
        "Wales’, and he was buried at Meifod beside his father.[[cite:ch3-brut-1191]] His son, Madog ap Gruffudd Maelor, founded "
        "the great abbey of Valle Crucis near Llangollen in 1201,[[cite:lp-vallecrucis-coflein]] so the line of the last king "
        "of all Powys went on building and giving to the church as Madog had done.",
    ],
    cy=[
        "## Mathrafal, llys brenhinoedd",
        "Roedd cartref grym Madog uwchben Meifod. Mae Syr John Edward Lloyd yn disgrifio Mathrafal fel prif lys Powys ac un o "
        "dair prif lys brenhinol Cymru, gyda bryniau tonnog cwmwd mawr Caereinion y tu ôl iddo, calon de Powys, lle gallai ei "
        "thywysogion gael lloches yn eu hangen mwyaf.[[cite:t3b-lloyd-caereinion]] Mae Coflein yn cofnodi yno gaeadle â chlawdd "
        "a ffos tua 100 metr wrth 100 metr ar lan afon Banwy, gyda thomen bron bum metr o uchder yn un gornel, a gloddiwyd yn 1989."
        "[[cite:lp-mathrafal-coflein]] Yn 1156 ailadeiladodd Madog eglwys Meifod yn yr arddull newyddaf, gyda chysegriad newydd i’r "
        "Forwyn Fair, a chododd gastell ym Mathrafal, efallai i wneud y ddau’n ganolfan grym i’w fab Llywelyn."
        "[[cite:g1a-saints-tysilio]]",
        "## Canu Tysilio Cynddelw",
        "Yn y blynyddoedd olaf hynny rhoddodd ei brif fardd gân i Bowys i’w sant ei hun. Lluniwyd Canu Tysilio Cynddelw tua "
        "1156–60, yn ôl pob tebyg ar ddymuniad Madog, i foli Tysilio, mab Brochfael o linach frenhinol Powys, ac mae’n galw "
        "mynwent Meifod yn gladdfa brenhinoedd.[[cite:g1a-saints-tysilio]] Pan fu farw Madog, galarodd Cynddelw amdano mewn "
        "geiriau a roddodd Lloyd yn Saesneg: ‘Poet’s friend, poet’s bond, who spoke right well, / He was a stedfast anchor in the "
        "waste of the wide sea’.[[cite:g3a-lloyd-powys]]",
        "## Meibion Madog",
        "Dug ei feibion ei enw i’r oes nesaf. Yn eu plith roedd Gruffudd, Owain Fychan, Owain Brogyntyn a Chynwrig "
        "Efell.[[cite:g3a-dwb-madog]] Owain Fychan oedd arglwydd Mechain, Cynllaith a Mochnant Is Rhaeadr, ac yn 1163 ymosododd ef "
        "a’i gefnder Owain Cyfeiliog ar gastell brenhinol Carreghwfa a’i ddinistrio; canodd Cynddelw amdano yn arwain ei lu yng "
        "nghanol twrw’r frwydr fel rhuo llifeiriant yn syrthio i’r môr llawn.[[cite:f8c-lloyd2-owainfychan]] Pan fu farw Gruffudd, "
        "a elwid yn Ruffudd Maelor, yn 1191, galwodd y cronicl ef yn haelaf o holl dywysogion Cymru, a chladdwyd ef ym Meifod wrth "
        "ochr ei dad.[[cite:ch3-brut-1191]] Sefydlodd ei fab, Madog ap Gruffudd Maelor, abaty mawr Glyn y Groes ger Llangollen "
        "yn 1201,[[cite:lp-vallecrucis-coflein]] felly aeth llinach brenin olaf Powys gyfan ymlaen i adeiladu a rhoi i’r eglwys "
        "fel y gwnaethai Madog.",
    ],
)


# ================================================================ event: Welsh Language Act
ADD["event:Welsh Language Act"] = dict(
    en=[
        "## The Petition of 1941",
        "The Act of 1967 had a long road behind it. In October 1941, after the greatest campaign of Undeb Cymru Fydd, a petition "
        "was presented to Parliament asking for Cymraeg to stand on an equal footing with English in the public services and "
        "courts of Wales.[[cite:mx-petition-tynged]] What came of it was the Welsh Courts Act of 1942, and under it the rules of "
        "1943 gave Welsh forms of the oaths and affirmations and made provision for interpreters.[[cite:mx-wcourts-hansard70]]",
        "## The Beasleys and the Bridge",
        "It took the courage of ordinary people to carry the cause further. From 1952 to 1960 Trefor and Eileen Beasley of "
        "Llangennech refused to pay rate demands written only in English, and the bailiffs took their furniture, their piano and "
        "their food. Saunders Lewis praised them in Tynged yr Iaith.[[cite:wn-beasley]] After that lecture, Cymdeithas yr Iaith "
        "Gymraeg was formed when a motion was passed at a Plaid Cymru summer school at Pontarddulais on 4 August "
        "1962,[[cite:g08-bbc-cymdeithas]] and its first protest was a sit-down on Trefechan Bridge in Aberystwyth on 2 February "
        "1963, where Welsh speakers and their friends stopped the traffic to call for official status for the "
        "language.[[cite:dv-trefechan]]",
        "## Putting the Act to Work",
        "Once the Act was law, it had to reach the courtrooms. In 1970 the Attorney-General told Parliament that its provisions "
        "had been brought to the attention of every court in Wales and Monmouthshire when it came into force, and that rules "
        "made in 1969 gave Welsh texts of 86 of the forms used in the magistrates’ courts.[[cite:mx-wcourts-hansard70]] In the "
        "same year as the Act a Gazetteer of Welsh Place-Names was published, and after the campaigns of the 1960s against "
        "road signs in English only, bilingual signs began to appear across the country.[[cite:pn-wlc-standard]]",
        "## From a Board to a Commissioner",
        "The Act of 1993 that followed set up a Welsh Language Board on 21 December 1993, to promote the use of Welsh and to see "
        "that public bodies drew up schemes treating Welsh and English as equals. Under the Welsh Language (Wales) Measure 2011 "
        "the Board came to an end on 31 March 2012, and its work passed to the Welsh Government and to the first Welsh Language "
        "Commissioner, Meri Huws.[[cite:g16-wlb-accounts2012]] Each step stood on the one before it, and the first firm step was "
        "taken in 1967.",
    ],
    cy=[
        "## Deiseb 1941",
        "Roedd ffordd hir y tu ôl i Ddeddf 1967. Ym mis Hydref 1941, wedi ymgyrch fwyaf Undeb Cymru Fydd, cyflwynwyd deiseb i’r "
        "Senedd yn gofyn i’r Gymraeg sefyll yn gyfartal â’r Saesneg yng ngwasanaethau cyhoeddus a llysoedd Cymru."
        "[[cite:mx-petition-tynged]] Yr hyn a ddaeth ohoni oedd Deddf Llysoedd Cymru 1942, a than honno rhoddodd rheolau 1943 "
        "ffurfiau Cymraeg ar y llwon a’r cadarnhadau a darparu ar gyfer cyfieithwyr.[[cite:mx-wcourts-hansard70]]",
        "## Y Beasleys a’r bont",
        "Roedd angen dewrder pobl gyffredin i ddwyn yr achos ymhellach. O 1952 hyd 1960 gwrthododd Trefor ac Eileen Beasley o "
        "Langennech dalu biliau’r dreth a oedd yn Saesneg yn unig, ac aeth y beilïaid â’u dodrefn, eu piano a’u bwyd. Canmolodd "
        "Saunders Lewis hwy yn Tynged yr Iaith.[[cite:wn-beasley]] Wedi’r ddarlith honno, ffurfiwyd Cymdeithas yr Iaith Gymraeg "
        "pan basiwyd cynnig yn ysgol haf Plaid Cymru ym Mhontarddulais ar 4 Awst 1962,[[cite:g08-bbc-cymdeithas]] a’i phrotest "
        "gyntaf oedd eistedd ar Bont Trefechan yn Aberystwyth ar 2 Chwefror 1963, lle rhwystrodd siaradwyr Cymraeg a’u cyfeillion "
        "y traffig i alw am statws swyddogol i’r iaith.[[cite:dv-trefechan]]",
        "## Rhoi’r Ddeddf ar waith",
        "Wedi i’r Ddeddf ddod yn gyfraith, roedd rhaid iddi gyrraedd y llysoedd. Yn 1970 dywedodd y Twrnai Cyffredinol wrth y "
        "Senedd fod ei darpariaethau wedi’u dwyn i sylw pob llys yng Nghymru a Mynwy pan ddaeth i rym, a bod rheolau a wnaed yn "
        "1969 yn rhoi testunau Cymraeg o 86 o’r ffurflenni a ddefnyddid yn y llysoedd ynadon.[[cite:mx-wcourts-hansard70]] Yn yr "
        "un flwyddyn â’r Ddeddf cyhoeddwyd Rhestr o Enwau Lleoedd, ac wedi ymgyrchoedd y 1960au yn erbyn arwyddion ffyrdd "
        "Saesneg yn unig, dechreuodd arwyddion dwyieithog ymddangos ledled y wlad.[[cite:pn-wlc-standard]]",
        "## O Fwrdd i Gomisiynydd",
        "Sefydlodd Deddf 1993 a ddilynodd Fwrdd yr Iaith Gymraeg ar 21 Rhagfyr 1993, i hybu’r defnydd o’r Gymraeg ac i sicrhau "
        "bod cyrff cyhoeddus yn llunio cynlluniau yn trin y Gymraeg a’r Saesneg yn gyfartal. Dan Fesur y Gymraeg (Cymru) 2011 "
        "daeth y Bwrdd i ben ar 31 Mawrth 2012, ac aeth ei waith i Lywodraeth Cymru ac i Gomisiynydd y Gymraeg cyntaf, Meri "
        "Huws.[[cite:g16-wlb-accounts2012]] Safai pob cam ar yr un o’i flaen, a chymerwyd y cam cadarn cyntaf yn 1967.",
    ],
)
