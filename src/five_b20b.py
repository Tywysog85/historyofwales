"""Five-minute top-ups, batch b20b (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_LLOYD1 = ("John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, vol. I (London: Longmans, Green, 1911); Internet Archive",
           "John Edward Lloyd, A History of Wales from the Earliest Times to the Edwardian Conquest, cyf. I (Llundain: Longmans, Green, 1911); Internet Archive")

_c("f20b-lloyd1-mercia", ("Lloyd, 1911", "Lloyd, 1911"),
   "A History of Wales, vol. I, chapter VII, pp. 201–202: Offa’s successors and the Welsh", _LLOYD1,
   ("By Offa’s action the border between Welsh and English was largely fixed, but the forays into the heart of Wales went on; "
    "in 796, the year of Offa’s death, a battle was fought at Rhuddlan; under his successor Cenwulf the English in 816 harried "
    "Rhufoniog and the region of Snowdon itself, and in 818 penetrated into Dyfed; Cenwulf died in 821 at Basingwerk, perhaps on "
    "a new campaign against the Welsh; in 822 the Welsh fortress of Degannwy, once the stronghold of Maelgwn Gwynedd, was "
    "destroyed and Powys overrun; shortly afterwards the supremacy of Britain passed from Mercia to Wessex, and the Welsh were "
    "able to breathe more freely.",
    "Trwy waith Offa gosodwyd y ffin rhwng Cymry a Saeson i raddau helaeth, ond aeth y cyrchoedd i galon Cymru yn eu blaen; "
    "yn 796, blwyddyn marw Offa, ymladdwyd brwydr yn Rhuddlan; dan Cenwulf, ei olynydd, anrheithiodd y Saeson Rufoniog a "
    "bro Eryri ei hun yn 816, ac yn 818 treiddio i Ddyfed; bu farw Cenwulf yn 821 ym Masingwerk, efallai ar ymgyrch newydd yn "
    "erbyn y Cymry; yn 822 dinistriwyd caer Gymreig Degannwy, a fu unwaith yn gadarnle Maelgwn Gwynedd, a goresgynnwyd Powys; "
    "yn fuan wedyn aeth goruchafiaeth Prydain o Fersia i Wessex, a chafodd y Cymry anadlu’n rhyddach."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f20b-lloyd1-elfoddw", ("Lloyd, 1911", "Lloyd, 1911"),
   "A History of Wales, vol. I, chapter VII, pp. 202–204: Elfoddw and the Easter of 768", _LLOYD1,
   ("In 768, says the sole authentic record of the event, ‘Easter was altered among the Britons, the reform being the work of "
    "that man of God, Elbodugus’; Elfodd, as the modern Welsh form of the name would be, was probably a monk, and tradition makes "
    "him a member of the community of Caer Gybi or Holyhead; he lived more than forty years after the change and died in 809 "
    "with the title of ‘chief bishop in the land of Gwynedd’; Nennius in the next generation calls himself ‘disciple of Elfodd’ "
    "and elsewhere styles him ‘most saintly of bishops’; it was his learning and devotion, Lloyd thought, that won the day, not "
    "any authority of office.",
    "Yn 768, medd yr unig gofnod dilys o’r digwyddiad, ‘newidiwyd y Pasg ymhlith y Brytaniaid, a’r diwygiad yn waith y gŵr "
    "Duw hwnnw, Elbodugus’; mynach oedd Elfodd, fel y byddai ffurf Gymraeg ddiweddar yr enw, yn ôl pob tebyg, a’r traddodiad "
    "yn ei wneud yn aelod o gymuned Caergybi; bu fyw dros ddeugain mlynedd wedi’r newid a bu farw yn 809 â’r teitl ‘prif esgob "
    "yng ngwlad Gwynedd’; geilw Nennius ei hun, yn y genhedlaeth nesaf, yn ‘ddisgybl Elfodd’, a’i alw mewn man arall yn "
    "‘sancteiddiaf o’r esgobion’; ei ddysg a’i ddefosiwn, ym marn Lloyd, a enillodd y dydd, nid unrhyw awdurdod swydd."),
   "https://archive.org/details/historyofwalesfr01lloyuoft")

_c("f20b-lbs1-beuno", ("Lives of the British Saints", "Lives of the British Saints"),
   "The Lives of the British Saints, vol. I, pp. 211–219: S. Beuno, Abbot, Confessor",
   ("S. Baring-Gould and John Fisher (London: Honourable Society of Cymmrodorion, 1907); Internet Archive",
    "S. Baring-Gould a John Fisher (Llundain: Anrhydeddus Gymdeithas y Cymmrodorion, 1907); Internet Archive"),
   ("Beuno did not long remain at Gwyddelwern: grandsons of Cynan, sons of Selyf, came there demanding food for themselves and "
    "their party; the young men claimed food and shelter as a right, such as they could demand of any lay householder, a claim "
    "from which the churchmen held themselves exempt; Beuno went to the banks of the Dee to seek a place to pray, then to Temic "
    "son of Eliud, who gave him a township for ever, where he built a church; he was now in Flintshire, in the kingdom of Gwynedd, "
    "and is associated with S. Winefred at Holywell. Churches of Beuno: Aberffraw and Trefdraeth in Anglesey; Clynnog, Penmorfa, "
    "Botwnnog (land given by Cadell son of Rhodri Mawr), Carngiwch (land given by Merfyn Frych) and Pistyll (land given by Rhodri "
    "Mawr) in Caernarfonshire; Llanycil and Gwyddelwern in Merionethshire; Berriew and Betws Cedewain in Montgomeryshire; "
    "Llanfeuno in Herefordshire. Near Gwyddelwern church are Gwern Feuno, an alder-grown piece of land, and Ffynnon Feuno, whence "
    "water for baptism was brought; a Survey of the Lordship of Ruthin (1737) mentions ‘a big stone called Carreg Beuno’, "
    "apparently a mere-stone of the parish; a Ffynnon Feuno, once famous, near the church of Betws Gwerful Goch, and Ffynnon Feuno "
    "and Acer Feuno at Llanycil. An old tradition affirmed that he had raised six persons to life and would some day raise a "
    "seventh, referred to by medieval bards; his festival is 21 April in all the Welsh calendars.",
    "Nid arhosodd Beuno’n hir yng Ngwyddelwern: daeth wyrion Cynan, meibion Selyf, yno gan hawlio bwyd iddynt eu hunain a’u "
    "cwmni; hawliai’r gwŷr ifainc fwyd a llety fel hawl, fel y gallent ei hawlio gan unrhyw ddeiliad lleyg, hawl yr ystyriai’r "
    "eglwyswyr eu hunain yn rhydd ohoni; aeth Beuno i lannau’r Ddyfrdwy i geisio lle i weddïo, ac yna at Temic fab Eliud, a "
    "roddodd iddo dref am byth, lle cododd eglwys; yr oedd yn awr yn Sir y Fflint, yn nheyrnas Gwynedd, a chysylltir ef â "
    "Gwenfrewi yn Nhreffynnon. Eglwysi Beuno: Aberffraw a Threfdraeth ym Môn; Clynnog, Penmorfa, Botwnnog (tir a roddwyd gan "
    "Gadell fab Rhodri Mawr), Carngiwch (gan Ferfyn Frych) a Phistyll (gan Rodri Mawr) yn Sir Gaernarfon; Llanycil a "
    "Gwyddelwern ym Meirionnydd; Aberriw a Betws Cedewain yn Sir Drefaldwyn; Llanfeuno yn Swydd Henffordd. Ger eglwys "
    "Gwyddelwern mae Gwern Feuno, darn o dir gwernog, a Ffynnon Feuno, y dygid dŵr bedydd ohoni; sonia Arolwg o Arglwyddiaeth "
    "Rhuthun (1737) am ‘garreg fawr a elwir Carreg Beuno’, carreg derfyn y plwyf yn ôl pob golwg; Ffynnon Feuno, enwog unwaith, "
    "ger eglwys Betws Gwerful Goch, a Ffynnon Feuno ac Acer Feuno yn Llanycil. Haerai hen draddodiad iddo godi chwech o bobl yn "
    "fyw ac y codai seithfed ryw ddydd, y cyfeiria beirdd yr Oesoedd Canol ato; ei ŵyl yw 21 Ebrill yn holl galendrau Cymru."),
   "https://archive.org/details/livesofbritishsa01bariuoft")

_c("f20b-dwb-tgj", ("DWB", "Y Bywgraffiadur"),
   "JONES, THOMAS GWYNN (1871 – 1949), poet, writer, translator and scholar",
   ("Arthur ap Gwynn and Francis Wynn Jones, Dictionary of Welsh Biography (2001), National Library of Wales",
    "Arthur ap Gwynn a Francis Wynn Jones, Y Bywgraffiadur Cymreig (2001), Llyfrgell Genedlaethol Cymru"),
   ("He left Denbigh in 1893 for Y Cymro in Liverpool under Isaac Foulkes, returned in 1895 as sub-editor of Y Faner, and went "
    "to Caernarfon in 1898; in 1905 he spent some time in Egypt, doing free-lance work in English, and returned in 1906; in 1907 "
    "he edited Y Cymro at Mold, and in 1908 went back to Caernarfon and then to Y Genedl Gymreig; he married Margaret Jane Davies "
    "in June 1899, and they had a daughter and two sons; early in his career he was influenced by Emrys ap Iwan, who inspired him "
    "to look beyond the 19th century for the foundations of Welsh literature, strengthened his interest in languages and woke in "
    "him the desire to look further than England; he was also influenced by Daniel Rees, as his memorial essay in Cymeriadau "
    "(1933) shows, and wrote the introduction to Rees’s Dwyfol Gân Dante (1903); his interest in Ireland, awoken perhaps by his "
    "sympathy with the Irish struggle for Home Rule in the 1880s, deepened on visits in 1892, 1908 and 1913, and is reflected in "
    "Iwerddon (1919), Peth nas lleddir (1921) and Awen y Gwyddyl (1922); his satire ‘Gwlad y Gân’ appeared in Cymru (1896, 1897) "
    "and Papur Pawb (1898), and W. J. Gruffydd recalled its effect on him as a thunderbolt; ‘Ymadawiad Arthur’ was published in "
    "1910 in Ymadawiad Arthur a Chaniadau Eraill; the Gregynog Press Detholiad o Ganiadau came out in 1926; his main works were "
    "collected in six volumes by Hughes & Son, Wrexham, 1932–1937; he wrote a travel book, Y Môr Canoldir a’r Aifft (1913), "
    "reminiscences, Brithgofion (1944), and children’s verse, Llyfr Gwion Bach (1924) and Llyfr Nia Fach (1932); he was a "
    "regular adjudicator at the National Eisteddfod from 1908.",
    "Gadawodd Ddinbych yn 1893 am Y Cymro yn Lerpwl dan Isaac Foulkes, dychwelodd yn 1895 yn is-olygydd Y Faner, ac aeth i "
    "Gaernarfon yn 1898; yn 1905 treuliodd gyfnod yn yr Aifft yn gwneud gwaith llawrydd yn Saesneg, a dychwelodd yn 1906; yn "
    "1907 golygodd Y Cymro yn yr Wyddgrug, ac yn 1908 aeth yn ôl i Gaernarfon ac yna at Y Genedl Gymreig; priododd Margaret "
    "Jane Davies ym Mehefin 1899, a chawsant ferch a dau fab; yn gynnar yn ei yrfa dylanwadodd Emrys ap Iwan arno, gan ei "
    "ysbrydoli i edrych y tu hwnt i’r 19eg ganrif am seiliau llenyddiaeth Gymraeg, cryfhau ei ddiddordeb mewn ieithoedd a deffro "
    "ynddo’r awydd i edrych ymhellach na Lloegr; dylanwadodd Daniel Rees arno hefyd, fel y dengys ei ysgrif goffa yn Cymeriadau "
    "(1933), ac ysgrifennodd y rhagymadrodd i Dwyfol Gân Dante Rees (1903); dyfnhaodd ei ddiddordeb yn Iwerddon, a ddeffrowyd "
    "efallai gan ei gydymdeimlad â brwydr yr Iwerddon am Ymreolaeth yn yr 1880au, ar ymweliadau yn 1892, 1908 ac 1913, ac fe’i "
    "gwelir yn Iwerddon (1919), Peth nas lleddir (1921) ac Awen y Gwyddyl (1922); ymddangosodd ei ddychan ‘Gwlad y Gân’ yn Cymru "
    "(1896, 1897) a Papur Pawb (1898), a chofiai W. J. Gruffydd ei effaith arno fel taranfollt; cyhoeddwyd ‘Ymadawiad Arthur’ yn "
    "1910 yn Ymadawiad Arthur a Chaniadau Eraill; daeth Detholiad o Ganiadau Gwasg Gregynog allan yn 1926; casglwyd ei brif "
    "weithiau yn chwe chyfrol gan Hughes a’i Fab, Wrecsam, 1932–1937; ysgrifennodd lyfr taith, Y Môr Canoldir a’r Aifft (1913), "
    "atgofion, Brithgofion (1944), a cherddi plant, Llyfr Gwion Bach (1924) a Llyfr Nia Fach (1932); bu’n beirniadu’n gyson yn "
    "yr Eisteddfod Genedlaethol o 1908."),
   "https://biography.wales/article/s2-JONE-GWY-1871", lang=None)

_c("f20b-gatehouse-caergwrle", ("Gatehouse Gazetteer", "Gatehouse Gazetteer"),
   "Caergwrle Castle (Hope), with the Coflein and Cadw listed building descriptions",
   ("Philip Davis, The Gatehouse: the comprehensive gazetteer and bibliography of the medieval castles of England and Wales",
    "Philip Davis, The Gatehouse: rhestr a llyfryddiaeth gyflawn o gestyll canoloesol Cymru a Lloegr"),
   ("Granted by Edward I to his ally Dafydd ap Gruffydd, brother of Llywelyn, in 1277; from the Coflein text, ‘Caergwrle Castle "
    "was erected by Dafydd ap Gruffydd in about 1278, and was thus the last native Welsh stone built castle’; the castle was "
    "damaged by fire following its grant by King Edward to Queen Eleanor in 1283 and appears to have been little used "
    "afterwards; the fragmentary inner curtain, of irregular plan, is of local rubble with squared freestone facing, with the "
    "remains of projecting elongated D-shaped towers to the north and south-east; evidence for a newel stair and a latrine "
    "chamber in the thickness of the curtain just west of the north tower; defended on the north and east by a rock-cut ditch "
    "and counterscarp bank; a thirteenth-century bread oven in the south-east corner, 4 m square externally and 1 m high.",
    "Rhoddwyd gan Edward I i’w gynghreiriad Dafydd ap Gruffudd, brawd Llywelyn, yn 1277; o destun Coflein, codwyd Castell "
    "Caergwrle gan Ddafydd ap Gruffudd tua 1278, a hwn felly oedd y castell carreg olaf a godwyd gan Gymro brodorol; difrodwyd "
    "y castell gan dân ar ôl i’r Brenin Edward ei roi i’r Frenhines Eleanor yn 1283, ac ymddengys na ddefnyddiwyd fawr arno "
    "wedyn; mae’r llenfur mewnol drylliog, o gynllun afreolaidd, o rwbel lleol â wyneb o garreg nadd sgwâr, gydag olion tyrau "
    "hirion ar ffurf D i’r gogledd a’r de-ddwyrain; olion grisiau tro a geudy yn nhrwch y llenfur ychydig i’r gorllewin o’r tŵr "
    "gogleddol; ffos wedi’i thorri yn y graig a chlawdd y tu hwnt iddi yn ei amddiffyn i’r gogledd a’r dwyrain; popty bara o’r "
    "drydedd ganrif ar ddeg yn y gornel dde-ddwyreiniol, 4 m sgwâr a 1 m o uchder."),
   "https://gatehouse-gazetteer.info/Welshsites/304.html")

_c("f20b-measure2011", ("Measure 2011", "Mesur 2011"),
   "Welsh Language (Wales) Measure 2011, section 1: Official status of the Welsh language",
   ("National Assembly for Wales; legislation.gov.uk", "Cynulliad Cenedlaethol Cymru; legislation.gov.uk"),
   ("‘(1) The Welsh language has official status in Wales.’ The official status is given legal effect by enactments about duties "
    "on bodies to use Welsh, the treatment of Welsh no less favourably than English, the validity of its use, its promotion, the "
    "freedom of people to use it with one another and the creation of the Welsh Language Commissioner; they include a duty on "
    "the Welsh Ministers to adopt a strategy setting out how they propose to promote and facilitate the use of Welsh, and "
    "standards of conduct in delivering services, making policy and keeping records.",
    "‘(1) Mae statws swyddogol i’r Gymraeg yng Nghymru.’ Rhoddir effaith gyfreithiol i’r statws swyddogol gan ddeddfiadau "
    "ynghylch dyletswyddau ar gyrff i ddefnyddio’r Gymraeg, trin y Gymraeg yn ddim llai ffafriol na’r Saesneg, dilysrwydd ei "
    "defnyddio, ei hybu, rhyddid pobl i’w defnyddio gyda’i gilydd a chreu Comisiynydd y Gymraeg; maent yn cynnwys dyletswydd ar "
    "Weinidogion Cymru i fabwysiadu strategaeth sy’n dangos sut y bwriadant hybu a hwyluso defnyddio’r Gymraeg, a safonau "
    "ymddygiad wrth ddarparu gwasanaethau, llunio polisi a chadw cofnodion."),
   "https://www.legislation.gov.uk/mwa/2011/1/section/1", lang=None)

_c("f20b-lrb-rwpoems", ("Carcanet, 2021", "Carcanet, 2021"),
   "Rowan Williams, Collected Poems (Carcanet Press, 25 November 2021)",
   ("Publisher’s description, London Review Bookshop", "Disgrifiad y cyhoeddwr, London Review Bookshop"),
   ("The book gathers his previously published poetry with a significant body of new work and his celebrated translations from "
    "Welsh, German and Russian poetry; his earlier collections held poems inspired by the landscape and literature of West "
    "Wales; the Collected adds a sequence commissioned for the fiftieth anniversary of the Aberfan disaster.",
    "Mae’r llyfr yn casglu ei farddoniaeth a gyhoeddwyd eisoes ynghyd â chorff sylweddol o waith newydd a’i gyfieithiadau "
    "clodwiw o farddoniaeth Gymraeg, Almaeneg a Rwseg; roedd yn ei gasgliadau cynharach gerddi a ysbrydolwyd gan dirwedd a "
    "llenyddiaeth gorllewin Cymru; ychwanega’r Collected gyfres a gomisiynwyd ar gyfer hanner canmlwyddiant trychineb Aberfan."),
   "https://londonreviewbookshop.co.uk/stock/collected-poems-rowan-williams")

_c("f20b-gov-iccf", ("Welsh Government", "Llywodraeth Cymru"),
   "Independent Commission on the Constitutional Future of Wales",
   ("Welsh Government, gov.wales", "Llywodraeth Cymru, llyw.cymru"),
   ("The commission’s co-chairs were Professor Laura McAllister and the Rt Revd and Rt Hon Dr Rowan Williams; it presented its "
    "final report to the Welsh Government on 18 January 2024, and closed on that date.",
    "Cyd-gadeiryddion y comisiwn oedd yr Athro Laura McAllister a’r Gwir Barchedig a’r Gwir Anrhydeddus Dr Rowan Williams; "
    "cyflwynodd ei adroddiad terfynol i Lywodraeth Cymru ar 18 Ionawr 2024, a daeth i ben y diwrnod hwnnw."),
   "https://www.gov.wales/independent-commission-constitutional-future-wales", lang=None)

_c("f20b-nmrs-1913", ("NMRS", "NMRS"),
   "Universal Colliery Explosion, Senghenydd, 1913: the rescue and the inquiry",
   ("Northern Mine Research Society, mines map: accidents and disasters", "Northern Mine Research Society, map y pyllau: damweiniau a thrychinebau"),
   ("The colliery had a trained rescue brigade, and breathing apparatus came from the Porth Rescue Station; a committee of mining "
    "engineers was formed on the Wednesday to direct the rescue, and shifts of six hours cleared debris and advanced against the fire; "
    "the inquiry was led by R. A. S. Redmayne, Chief Inspector of Mines, lasted almost a month and filled two large volumes of evidence; "
    "he concluded that the explosion most likely began in the Mafeking Incline after heavy falls released a large volume of gas, "
    "probably lit by sparks from the electric signalling or by rocks brought down by the fall, and he praised the manager's conduct "
    "during the rescue; the coroner, David Rees, held the inquest from 5 January 1914.",
    "Roedd gan y lofa frigâd achub hyfforddedig, a daeth offer anadlu o Orsaf Achub y Porth; ffurfiwyd pwyllgor o beirianwyr mwyngloddio "
    "ar y dydd Mercher i gyfarwyddo’r achub, a chliriodd sifftiau chwe awr y rwbel gan wthio ymlaen yn erbyn y tân; arweiniwyd yr "
    "ymchwiliad gan R. A. S. Redmayne, Prif Arolygydd y Pyllau, a pharhaodd bron fis gan lenwi dwy gyfrol fawr o dystiolaeth; daeth i’r "
    "casgliad mai yn y Mafeking Incline y dechreuodd y ffrwydrad yn fwyaf tebyg, wedi i gwympiadau trwm ollwng llawer o nwy, a’i fod "
    "wedi’i gynnau gan wreichion o’r signalau trydan neu gan gerrig a ddaeth i lawr gyda’r cwymp, a chanmolodd ymddygiad y rheolwr yn "
    "ystod yr achub; cynhaliodd y crwner, David Rees, y cwest o 5 Ionawr 1914."),
   "https://nmrs.org.uk/mines-map/accidents-disasters/glamorganshire/universal-colliery-explosion-senghenydd-1913/")

# ================================================================ Maes Hyfaidd
ADD["battle:maeshyfaidd991"] = dict(
    en=[
        "## The Years of the Black Host",
        "The raid on Radnor was struck in hard years at home. In AD 986, by the Brut’s reckoning, Godfrey son of Harold came with the black host and laid waste Môn; two thousand men were taken captive, and Maredudd led the rest of the people away with him to Ceredigion and Dyfed.[[cite:b3d-brut-985]] The next year the heathens laid waste Llanbadarn, Mynyw, Llanilltud, Llancarfan and Llandudoch, and in AD 988 Maredudd paid the black heathens a penny for each person.[[cite:b3d-brut-985]]",
        "Lloyd explains what that payment meant. The Danes were traders as well as raiders, and the trade in slaves was one of the most flourishing branches of their business, so Maredudd bought back very many of his own people from slavery at a penny a head.[[cite:b3d-lloyd1-norse]] The Welsh of Maredudd’s age, Lloyd wrote, had no more persistent or pitiless foe than Godfrey Haroldson.[[cite:b3d-lloyd1-norse]]",
        "## Rivals for Gwynedd",
        "Danger came from inside Wales too, and the raid on Maes Hyfaidd was only one move in a long struggle. Maredudd’s reign, Lloyd wrote, was troubled by foreign attacks and by movements in favour of his nephew Edwin ab Einion and of the sons of Meurig ab Idwal, who sought to win Gwynedd back for the old line of its kings.[[cite:b3d-lloyd1-maredudd]]",
        "The Brut tells it year by year. The sons of Meurig made an inroad into Gwynedd, and Môn was laid waste by the heathens on Ascension Thursday. Then came a great famine in the land of Maredudd, and a battle near Llangwm between the sons of Meurig and Maredudd, which the sons of Meurig won; there Tewdwr son of Einion was slain.[[cite:b3d-brut-990]] Two years later, the Brut adds, Idwal son of Meurig was slain in his turn.[[cite:b3d-brut-990]]",
        "Through all of it Maredudd held his ground. For thirteen years, Lloyd wrote, he held both North and South Wales.[[cite:b3d-lloyd1-maredudd]]",
        "## The Most Celebrated King of the Britons",
        "His last years were no quieter. Mynyw was laid waste by the heathens once more and its bishop, Morgeneu, was killed by them, and in the same year, the Brut records, Maredudd son of Owain died, ‘the most celebrated king of the Britons’.[[cite:b3d-brut-998]] In the chronicle’s own Cymraeg he was ‘y clotuorussaf vrenhin y Brytanyeit’.[[cite:b3d-brut-998]] The Dictionary of Welsh Biography gives the year of his death as 999.[[cite:k3-maredudd-dwb]]",
        "He had done again what his grandfather Hywel Dda had done, uniting Gwynedd and Deheubarth, and he held the two together for the rest of his reign.[[cite:k3-maredudd-dwb]] After his death Cynan ap Hywel ab Ieuaf ruled Gwynedd.[[cite:b3d-lloyd1-maredudd]]",
        "## From Maredudd to Gruffudd",
        "The raid on Radnor reached further than Maredudd could have known. He is perhaps best remembered, the Dictionary of Welsh Biography says, as the grandfather of Gruffudd ap Llywelyn, through his daughter Angharad.[[cite:k3-maredudd-dwb]] It was in that grandson’s time, as told above, that the villages around Radnor passed to the Cymry and the land of the raid became Welsh ground.[[cite:b3d-lloyd2-hereford]]",
        "Radnor stayed on the edge of the two peoples for centuries more. In 1188 Archbishop Baldwin came to Radnor on Ash Wednesday to preach the crusade, and there Rhys son of Gruffudd, prince of South Wales, met him, and Gerald of Wales was the first to take the cross.[[cite:me-gerald-itin,gerald-itin]] So long after Maredudd’s raid it was again a prince of the south, the lord of Deheubarth, who stood in the field of Hyfaidd.[[cite:gerald-itin,k3-maredudd-dwb]]",
    ],
    cy=[
        "## Blynyddoedd y Llu Du",
        "Mewn blynyddoedd caled gartref y trawyd y cyrch ar Faesyfed. Yn 986 OC, yn ôl cyfrif y Brut, daeth Godfrey fab Harold gyda’r llu du ac anrheithio Môn; dygwyd dwy fil o wŷr yn gaethion, ac arweiniodd Maredudd weddill y bobl gydag ef i Geredigion a Dyfed.[[cite:b3d-brut-985]] Y flwyddyn wedyn anrheithiodd y paganiaid Lanbadarn, Mynyw, Llanilltud, Llancarfan a Llandudoch, ac yn 988 OC talodd Maredudd geiniog am bob person i’r paganiaid duon.[[cite:b3d-brut-985]]",
        "Esbonia Lloyd beth oedd ystyr y taliad hwnnw. Masnachwyr yn ogystal ag ysbeilwyr oedd y Daniaid, ac un o ganghennau mwyaf llewyrchus eu busnes oedd masnach caethweision, felly prynodd Maredudd lawer iawn o’i bobl ei hun yn ôl o gaethiwed am geiniog y pen.[[cite:b3d-lloyd1-norse]] Nid oedd gan Gymry oes Maredudd, ysgrifennodd Lloyd, elyn mwy dyfal na didrugarog na Godfrey fab Harold.[[cite:b3d-lloyd1-norse]]",
        "## Ymgeiswyr am Wynedd",
        "Deuai perygl o’r tu mewn i Gymru hefyd, ac un symudiad yn unig mewn brwydr hir oedd y cyrch ar Faes Hyfaidd. Tarfwyd ar deyrnasiad Maredudd, ysgrifennodd Lloyd, gan ymosodiadau o’r tu allan a chan fudiadau o blaid ei nai Edwin ab Einion a meibion Meurig ab Idwal, a geisiai ennill Gwynedd yn ôl i hen linach ei brenhinoedd.[[cite:b3d-lloyd1-maredudd]]",
        "Mae’r Brut yn adrodd yr hanes flwyddyn wrth flwyddyn. Gwnaeth meibion Meurig gyrch i Wynedd, ac anrheithiwyd Môn gan y paganiaid ar Ddydd Iau Dyrchafael. Yna daeth newyn mawr yng ngwlad Maredudd, a brwydr ger Llangwm rhwng meibion Meurig a Maredudd, a enillwyd gan feibion Meurig; yno lladdwyd Tewdwr fab Einion.[[cite:b3d-brut-990]] Ddwy flynedd yn ddiweddarach, ychwanega’r Brut, lladdwyd Idwal fab Meurig yntau.[[cite:b3d-brut-990]]",
        "Trwy’r cyfan daliodd Maredudd ei dir. Am dair blynedd ar ddeg, ysgrifennodd Lloyd, daliodd y Gogledd a’r De ill dau.[[cite:b3d-lloyd1-maredudd]]",
        "## Clodforusaf frenin y Brytaniaid",
        "Nid oedd ei flynyddoedd olaf yn dawelach. Anrheithiwyd Mynyw gan y paganiaid unwaith eto a lladdwyd ei hesgob, Morgeneu, ganddynt, ac yn yr un flwyddyn, medd y Brut, bu farw Maredudd fab Owain, ‘y clodforusaf frenin y Brytaniaid’.[[cite:b3d-brut-998]] Yng Nghymraeg y cronicl ei hun yr oedd ‘y clotuorussaf vrenhin y Brytanyeit’.[[cite:b3d-brut-998]] Rhydd y Bywgraffiadur Cymreig 999 yn flwyddyn ei farw.[[cite:k3-maredudd-dwb]]",
        "Gwnaethai eto yr hyn a wnaeth ei daid Hywel Dda, gan uno Gwynedd a Deheubarth, a daliodd y ddwy ynghyd am weddill ei deyrnasiad.[[cite:k3-maredudd-dwb]] Wedi ei farw bu Cynan ap Hywel ab Ieuaf yn rheoli Gwynedd.[[cite:b3d-lloyd1-maredudd]]",
        "## O Faredudd i Ruffudd",
        "Cyrhaeddodd y cyrch ar Faesyfed ymhellach nag y gallai Maredudd fod wedi’i wybod. Efallai mai fel taid Gruffudd ap Llywelyn, trwy ei ferch Angharad, y cofir ef orau, medd y Bywgraffiadur Cymreig.[[cite:k3-maredudd-dwb]] Yn amser yr ŵyr hwnnw, fel yr adroddwyd uchod, yr aeth y pentrefi o gwmpas Maesyfed i’r Cymry ac y daeth tir y cyrch yn dir Cymreig.[[cite:b3d-lloyd2-hereford]]",
        "Arhosodd Maesyfed ar ymyl y ddwy bobl am ganrifoedd wedyn. Yn 1188 daeth yr Archesgob Baldwin i Faesyfed ar Ddydd Mercher y Lludw i bregethu’r groesgad, ac yno daeth Rhys fab Gruffudd, tywysog Deheubarth, i’w gyfarfod, a Gerallt Gymro oedd y cyntaf i gymryd y groes.[[cite:me-gerald-itin,gerald-itin]] Felly, ymhell wedi cyrch Maredudd, tywysog o’r de, arglwydd Deheubarth, a safai unwaith eto ym maes Hyfaidd.[[cite:gerald-itin,k3-maredudd-dwb]]",
    ],
)

# ================================================================ Hereford 1055
ADD["battle:hereford"] = dict(
    en=[
        "## The Bishop Who Took the Field",
        "Hereford had been humbled, but the border war was not over, and this time, Lloyd thought, the English seem to have been the ones who began it. Bishop Athelstan of Hereford died in February 1056 after forty-four years, and Harold’s chaplain Leofgar followed him.[[cite:b3d-lloyd2-glasbury]] The English chronicler says that Leofgar ‘marched to the field against Griffin the Welsh king’.[[cite:b3d-asc-1056]]",
        "The armies met in the valley of the Machawy, some way above Glasbury, and on 16 June Gruffudd won a brilliant victory; the bishop and the sheriff Ælfnoth were among the slain.[[cite:b3d-lloyd2-glasbury]] Leofgar had held his bishopric for eleven weeks and four days.[[cite:b3d-asc-1056]] The chronicler wrote of ‘the marching and the fatigue, the fall of men, and of horses also’, until Earl Leofric, Earl Harold and Bishop Ealdred made peace, and Gruffudd swore to be a faithful under-king to King Edward.[[cite:b3d-asc-1056]] Lloyd adds that he kept his conquests.[[cite:b3d-lloyd2-glasbury]]",
        "## The King in the Ferry-Boat",
        "Walter Map tells of a meeting of the two kings beside the Severn. Neither would cross to the other first, until Edward stepped into the ferry-boat; then Gruffudd, won over, waded into the water, embraced the boat and carried the king ashore on his shoulders.[[cite:b3d-lloyd2-glasbury]] If it happened, Lloyd thought, it was most likely at this peace, at Beachley and Aust.[[cite:b3d-lloyd2-glasbury]]",
        "The friendship with Ælfgar held too. In 1057 Ælfgar became earl of Mercia, and Gruffudd married his daughter Ealdgyth; their daughter Nest was a pledge of friendship between Gwynedd and Mercia.[[cite:b3d-lloyd2-glasbury]] When Ælfgar was banished again in 1058, the English chronicle says, ‘he soon came in again by force, through Griffin’s assistance’.[[cite:b3d-asc-1058]]",
        "## Head and Shield of the Britons",
        "With Ælfgar as his ally, Lloyd wrote, Gruffudd was safe from attack until the end of 1062. Straight after the Christmas feast at Gloucester, Earl Harold rode to Chester with a small force and made a dash for Rhuddlan; but Gruffudd had warning in time, boarded one of his ships below the ramparts and slipped out through the seaward ford of the Clwyd.[[cite:b3d-lloyd2-fall]]",
        "In the spring Harold came by sea round Wales and his brother Tostig by land, and Gruffudd was driven from one hiding place to another, until he fell on 5 August 1063 through a plot.[[cite:b3d-lloyd2-fall,b3d-asc-1063]] The English chronicler wrote that he was ‘king over all the Welsh nation’.[[cite:b3d-asc-1063]] The Brut calls him ‘the head and shield, and defender of the Britons’, the man ‘who had been hitherto invincible’.[[cite:b3d-brut-1050]]",
        "## Hereford Again",
        "Hereford had not seen the last of the Cymry. King Edward gave Gwynedd and Powys to Bleddyn and Rhiwallon, sons of Cynfyn and of Angharad, widow of Llywelyn ap Seisyll.[[cite:b3d-asc-1063,b3d-lloyd2-fall]] In the summer of 1067 the two brothers joined the great Mercian landowner Eadric the Wild in an attack on Herefordshire and on Hereford castle, and for the first time, Lloyd wrote, Mercians and Welsh worked together.[[cite:b3d-lloyd2-march]] The English chronicle says that Eadric and the Britons ‘fought with the castlemen at Hereford, and did them much harm’.[[cite:b3d-asc-1067]]",
        "Gruffudd founded no dynasty, Lloyd wrote, but he left the Welsh people ‘the priceless legacy of a revived national spirit; in his vigour and daring the nation felt its youth renewed’.[[cite:b3d-lloyd2-fall]] Twelve years after the burning of Hereford, men of the next generation stood before its castle once more.[[cite:b3d-lloyd2-march]]",
    ],
    cy=[
        "## Yr esgob a aeth i’r maes",
        "Darostyngwyd Henffordd, ond nid oedd rhyfel y ffin ar ben, a’r tro hwn, ym marn Lloyd, mae’n ymddangos mai’r Saeson a’i dechreuodd. Bu farw Athelstan, esgob Henffordd, yn Chwefror 1056 wedi pedair blynedd a deugain, a’i ddilyn gan Leofgar, caplan Harold.[[cite:b3d-lloyd2-glasbury]] Dywed y croniclydd Seisnig i Leofgar ‘fynd i’r maes yn erbyn Griffin, brenin y Cymry’.[[cite:b3d-asc-1056]]",
        "Cyfarfu’r byddinoedd yng nghwm Machawy, beth ffordd uwchben y Clas-ar-Wy, ac ar 16 Mehefin enillodd Gruffudd fuddugoliaeth ddisglair; roedd yr esgob a’r siryf Ælfnoth ymhlith y lladdedigion.[[cite:b3d-lloyd2-glasbury]] Bu Leofgar yn esgob am un wythnos ar ddeg a phedwar diwrnod.[[cite:b3d-asc-1056]] Ysgrifennodd y croniclydd am ‘yr ymdeithio a’r lludded, cwymp gwŷr, a meirch hefyd’, nes i’r Iarll Leofric, yr Iarll Harold a’r Esgob Ealdred wneud heddwch, a thyngodd Gruffudd i fod yn isfrenin ffyddlon i’r Brenin Edward.[[cite:b3d-asc-1056]] Ychwanega Lloyd iddo gadw ei goncwestau.[[cite:b3d-lloyd2-glasbury]]",
        "## Y brenin yn y cwch fferi",
        "Adrodd Walter Map am gyfarfod y ddau frenin ar lan Hafren. Ni fynnai’r naill groesi at y llall yn gyntaf, nes i Edward gamu i’r cwch fferi; yna cerddodd Gruffudd, wedi’i ennill, i’r dŵr, cofleidio’r cwch a chario’r brenin i’r lan ar ei ysgwyddau.[[cite:b3d-lloyd2-glasbury]] Os digwyddodd, tybiai Lloyd mai yn yr heddwch hwn y bu, rhwng Beachley ac Aust yn fwyaf tebyg.[[cite:b3d-lloyd2-glasbury]]",
        "Daliodd y cyfeillgarwch ag Ælfgar hefyd. Yn 1057 daeth Ælfgar yn iarll Mersia, a phriododd Gruffudd ei ferch Ealdgyth; roedd eu merch Nest yn wystl cyfeillgarwch rhwng Gwynedd a Mersia.[[cite:b3d-lloyd2-glasbury]] Pan alltudiwyd Ælfgar eto yn 1058, medd y cronicl Seisnig, ‘daeth yn ôl yn fuan trwy rym, gyda chymorth Griffin’.[[cite:b3d-asc-1058]]",
        "## Pen a tharian y Brytaniaid",
        "Gydag Ælfgar yn gynghreiriad, ysgrifennodd Lloyd, roedd Gruffudd yn ddiogel rhag ymosodiad hyd ddiwedd 1062. Yn union wedi gwledd y Nadolig yng Nghaerloyw, marchogodd yr Iarll Harold i Gaer gyda llu bychan a rhuthro am Ruddlan; ond cafodd Gruffudd rybudd mewn pryd, aeth ar fwrdd un o’i longau islaw’r rhagfuriau a llithro allan trwy ryd fôr Clwyd.[[cite:b3d-lloyd2-fall]]",
        "Yn y gwanwyn daeth Harold ar y môr o gwmpas Cymru a’i frawd Tostig dros y tir, a gyrrwyd Gruffudd o un lloches i’r llall, nes iddo syrthio ar 5 Awst 1063 trwy gynllwyn.[[cite:b3d-lloyd2-fall,b3d-asc-1063]] Ysgrifennodd y croniclydd Seisnig ei fod yn ‘frenin ar holl genedl y Cymry’.[[cite:b3d-asc-1063]] Geilw’r Brut ef yn ‘ben a tharian ac amddiffynnwr y Brytaniaid’, y gŵr ‘a fuasai hyd hynny yn anorchfygol’.[[cite:b3d-brut-1050]]",
        "## Henffordd eto",
        "Nid oedd Henffordd wedi gweld y Cymry am y tro olaf. Rhoddodd y Brenin Edward Wynedd a Phowys i Fleddyn a Rhiwallon, meibion Cynfyn ac Angharad, gweddw Llywelyn ap Seisyll.[[cite:b3d-asc-1063,b3d-lloyd2-fall]] Yn haf 1067 ymunodd y ddau frawd ag Eadric Wyllt, y tirfeddiannwr mawr o Fersia, mewn ymosodiad ar Swydd Henffordd ac ar gastell Henffordd, ac am y tro cyntaf, ysgrifennodd Lloyd, cydweithiodd y Mersiaid a’r Cymry.[[cite:b3d-lloyd2-march]] Dywed y cronicl Seisnig i Eadric a’r Brytaniaid ‘ymladd â gwŷr y castell yn Henffordd, a gwneud llawer o niwed iddynt’.[[cite:b3d-asc-1067]]",
        "Ni sefydlodd Gruffudd linach, ysgrifennodd Lloyd, ond gadawodd i’r Cymry ‘etifeddiaeth amhrisiadwy ysbryd cenedlaethol adfywiedig; yn ei egni a’i feiddgarwch teimlodd y genedl ei hieuenctid yn cael ei adnewyddu’.[[cite:b3d-lloyd2-fall]] Ddeuddeng mlynedd wedi llosgi Henffordd, safai gwŷr y genhedlaeth nesaf o flaen ei chastell unwaith eto.[[cite:b3d-lloyd2-march]]",
    ],
)

# ================================================================ Hywel and Cynan
ADD["battle:hywelcynan813"] = dict(
    en=[
        "## Gwynedd Between Two Fires",
        "The war of Hywel and Cynan was fought in a dangerous age for Gwynedd. Under Offa of Mercia the border between Welsh and English had largely been fixed, but the forays into the heart of Wales went on, and in AD 796, the year of Offa’s death, a battle was fought at Rhuddlan.[[cite:f20b-lloyd1-mercia]] Two years later, the annals say, Caradog king of Gwynedd was killed by the Saxons.[[cite:b3b-ac-hywelcynan]]",
        "Under Offa’s successor Cenwulf the English harried Rhufoniog and the country of Snowdon itself in AD 816, the year of Cynan’s death, and in AD 818 they pushed into Dyfed.[[cite:f20b-lloyd1-mercia,b3b-ac-hywelcynan]] Cenwulf died in AD 821 at Basingwerk, perhaps on a new campaign against the Welsh, and in AD 822 the fortress of Degannwy, once the stronghold of Maelgwn Gwynedd, was destroyed and Powys was overrun.[[cite:f20b-lloyd1-mercia]] Soon afterwards, Lloyd wrote, the mastery of Britain passed from Mercia to Wessex, and the Welsh were able to breathe more freely.[[cite:f20b-lloyd1-mercia]]",
        "## Elfoddw, Chief Bishop of Gwynedd",
        "In those same years the church of Gwynedd had a great teacher. In AD 768, says the only true record of it, ‘Easter was altered among the Britons, the reform being the work of that man of God, Elbodugus’.[[cite:f20b-lloyd1-elfoddw]] Lloyd gives his name in its later Cymraeg form, Elfodd, and tradition makes him a member of the community of Caergybi, Holyhead.[[cite:f20b-lloyd1-elfoddw]]",
        "He lived more than forty years after the change and died in AD 809 with the title of ‘chief bishop in the land of Gwynedd’, only four years before Hywel and Cynan first met in battle.[[cite:f20b-lloyd1-elfoddw,b3b-ac-hywelcynan]] Lloyd thought it was his learning and devotion that won the day for him, not any power of office.[[cite:f20b-lloyd1-elfoddw]] Nennius, in the next generation, proudly called himself ‘disciple of Elfodd’, and named him ‘most saintly of bishops’.[[cite:f20b-lloyd1-elfoddw]]",
        "## The Man from Manaw",
        "It was the Historia Brittonum of that disciple that was put together in the fourth year of King Merfyn, and Merfyn himself came to Gwynedd from outside.[[cite:b3b-wcd-merfyn,f20b-lloyd1-elfoddw]] By bardic tradition he came ‘from the land of Manaw’, and in 1896 a cross of about the ninth century was found in the Isle of Man bearing the words ‘Crux Guriat’, the Cross of Gwriad; Gwriad was the name of Merfyn’s father.[[cite:g10-lloyd-sea,b3b-wcd-merfyn]]",
        "His mother was Ethyllt, a princess of Gwynedd, and when Hywel died in AD 825, her uncle, Merfyn became king in Môn; later he seems to have won the mainland cantrefs too.[[cite:g10-dwb-merfyn]] He married Nest, daughter of Cadell ap Brochwel of Powys, and Rhodri Mawr was their son.[[cite:g10-dwb-merfyn]] It was through his mother Nest, the Dictionary of Welsh Biography says, that Rhodri probably came to rule Powys as well, when its old royal line ended.[[cite:pk-cyngen-dwb]]",
        "## Llan-faes After the War",
        "The field of Llan-faes, where the war of Hywel and Cynan ended, kept its place in the story of Gwynedd. It was the prince’s royal township in the commote of Dindaethwy, and when Joan, wife of Llywelyn ap Iorwerth, died at Aber in 1237, she was buried in a consecrated enclosure on the shore of Môn there, where Llywelyn founded a house of Franciscans at his own cost for her soul.[[cite:g05-gat-llanfaes]]",
        "In 1254 the church of Llan-faes was the richest in Môn, and the friary was the burial place of many notable people for three hundred years.[[cite:g05-gat-llanfaes]] So the shore where Hywel and Cynan fought became the resting place of a princess of the royal house that rose out of their war.[[cite:g05-gat-llanfaes,g10-dwb-merfyn]]",
    ],
    cy=[
        "## Gwynedd rhwng dau dân",
        "Mewn oes beryglus i Wynedd yr ymladdwyd rhyfel Hywel a Chynan. Dan Offa o Fersia gosodwyd y ffin rhwng Cymry a Saeson i raddau helaeth, ond aeth y cyrchoedd i galon Cymru yn eu blaen, ac yn 796 OC, blwyddyn marw Offa, ymladdwyd brwydr yn Rhuddlan.[[cite:f20b-lloyd1-mercia]] Ddwy flynedd yn ddiweddarach, medd yr annalau, lladdwyd Caradog brenin Gwynedd gan y Saeson.[[cite:b3b-ac-hywelcynan]]",
        "Dan Cenwulf, olynydd Offa, anrheithiodd y Saeson Rufoniog a gwlad Eryri ei hun yn 816 OC, blwyddyn marw Cynan, ac yn 818 OC treiddio i Ddyfed.[[cite:f20b-lloyd1-mercia,b3b-ac-hywelcynan]] Bu farw Cenwulf yn 821 OC ym Masingwerk, efallai ar ymgyrch newydd yn erbyn y Cymry, ac yn 822 OC dinistriwyd caer Degannwy, a fu unwaith yn gadarnle Maelgwn Gwynedd, a goresgynnwyd Powys.[[cite:f20b-lloyd1-mercia]] Yn fuan wedyn, ysgrifennodd Lloyd, aeth goruchafiaeth Prydain o Fersia i Wessex, a chafodd y Cymry anadlu’n rhyddach.[[cite:f20b-lloyd1-mercia]]",
        "## Elfoddw, prif esgob Gwynedd",
        "Yn yr un blynyddoedd roedd gan eglwys Gwynedd athro mawr. Yn 768 OC, medd yr unig gofnod dilys ohono, ‘newidiwyd y Pasg ymhlith y Brytaniaid, a’r diwygiad yn waith y gŵr Duw hwnnw, Elbodugus’.[[cite:f20b-lloyd1-elfoddw]] Rhydd Lloyd ei enw yn ei ffurf Gymraeg ddiweddarach, Elfodd, ac mae’r traddodiad yn ei wneud yn aelod o gymuned Caergybi.[[cite:f20b-lloyd1-elfoddw]]",
        "Bu fyw dros ddeugain mlynedd wedi’r newid a bu farw yn 809 OC â’r teitl ‘prif esgob yng ngwlad Gwynedd’, bedair blynedd yn unig cyn i Hywel a Chynan gyfarfod gyntaf mewn brwydr.[[cite:f20b-lloyd1-elfoddw,b3b-ac-hywelcynan]] Tybiai Lloyd mai ei ddysg a’i ddefosiwn a enillodd y dydd iddo, nid unrhyw rym swydd.[[cite:f20b-lloyd1-elfoddw]] Galwodd Nennius, yn y genhedlaeth nesaf, ei hun yn falch yn ‘ddisgybl Elfodd’, a’i enwi’n ‘sancteiddiaf o’r esgobion’.[[cite:f20b-lloyd1-elfoddw]]",
        "## Y gŵr o Fanaw",
        "Historia Brittonum y disgybl hwnnw a luniwyd ym mhedwaredd flwyddyn y Brenin Merfyn, a daeth Merfyn ei hun i Wynedd o’r tu allan.[[cite:b3b-wcd-merfyn,f20b-lloyd1-elfoddw]] Yn ôl traddodiad y beirdd daeth ‘o dir Manaw’, ac yn 1896 cafwyd croes o tua’r nawfed ganrif yn Ynys Manaw a’r geiriau ‘Crux Guriat’ arni, Croes Gwriad; Gwriad oedd enw tad Merfyn.[[cite:g10-lloyd-sea,b3b-wcd-merfyn]]",
        "Ei fam oedd Ethyllt, tywysoges o Wynedd, a phan fu farw Hywel yn 825 OC, ei hewythr, daeth Merfyn yn frenin ym Môn; yn ddiweddarach mae’n ymddangos iddo ennill cantrefi’r tir mawr hefyd.[[cite:g10-dwb-merfyn]] Priododd Nest, merch Cadell ap Brochwel o Bowys, a Rhodri Mawr oedd eu mab.[[cite:g10-dwb-merfyn]] Trwy ei fam Nest, medd y Bywgraffiadur Cymreig, y daeth Rhodri yn ôl pob tebyg i reoli Powys hefyd, pan ddaeth ei hen linach frenhinol i ben.[[cite:pk-cyngen-dwb]]",
        "## Llan-faes wedi’r rhyfel",
        "Cadwodd maes Llan-faes, lle daeth rhyfel Hywel a Chynan i ben, ei le yn hanes Gwynedd. Hi oedd maerdref y tywysog yng nghwmwd Dindaethwy, a phan fu farw Siwan, gwraig Llywelyn ap Iorwerth, yn Aber yn 1237, claddwyd hi mewn mynwent gysegredig ar lan Môn yno, lle sefydlodd Llywelyn dŷ o Ffransisiaid ar ei draul ei hun er mwyn ei henaid.[[cite:g05-gat-llanfaes]]",
        "Yn 1254 eglwys Llan-faes oedd y gyfoethocaf ym Môn, a bu’r brodordy yn fan claddu llawer o bobl nodedig am dri chan mlynedd.[[cite:g05-gat-llanfaes]] Felly daeth y lan lle ymladdodd Hywel a Chynan yn orffwysfa i dywysoges o’r tŷ brenhinol a gododd o’u rhyfel.[[cite:g05-gat-llanfaes,g10-dwb-merfyn]]",
    ],
)

# ================================================================ Llorcan Wyddel
ADD["person:llorcan-wyddel"] = dict(
    en=[
        "## Beuno Leaves Gwyddelwern",
        "Beuno did not stay long at Gwyddelwern after the Irishman was raised there. The Life tells how young princes of Powys, grandsons of King Cynan and sons of Selyf, came to Gwyddelwern and demanded food for themselves and their company.[[cite:f20b-lbs1-beuno]] The Lives of the British Saints explains what lay behind it: the young men claimed food and shelter as a right, as they might of any lay householder, but that was the very claim from which the churchmen held themselves to be free.[[cite:f20b-lbs1-beuno]]",
        "So Beuno left the place and went to the banks of the Dee to seek somewhere to pray, and then to Temic son of Eliud, who gave him a township for ever, where Beuno built a church. He was now, the Lives says, in the kingdom of Gwynedd, and there his name is joined with that of Gwenfrewi at Holywell.[[cite:f20b-lbs1-beuno]]",
        "## Beuno’s Wells by the Church",
        "Gwyddelwern kept Beuno’s memory in its fields and springs. Near the church are Gwern Feuno, a piece of land grown with alders, and Ffynnon Feuno, from which water for baptism was brought.[[cite:f20b-lbs1-beuno]] A survey of the lordship of Ruthin made in 1737 speaks of ‘a big stone called Carreg Beuno’, which seems to have been one of the boundary stones of the parish.[[cite:f20b-lbs1-beuno]]",
        "Another Ffynnon Feuno, once famous, lies near the church of Betws Gwerful Goch, and at Llanycil, the mother church of Bala, there are a Ffynnon Feuno and an Acer Feuno.[[cite:f20b-lbs1-beuno]] The alder-grove runs through the place-names here: in Gwern Feuno beside the church, as in Gwyddelwern itself, the Irishman’s alder-grove.[[cite:f20b-lbs1-beuno,sp-llorcan-wyddel-lbs]]",
        "## Six Raised and a Seventh",
        "Llorcan was the first of a famous company. An old tradition, the Lives of the British Saints says, held that in his lifetime Beuno raised six people to life and that he would one day raise a seventh, and the medieval poets speak of it.[[cite:f20b-lbs1-beuno]] Two old Welsh lists of them survive: the older, in Harleian MS 3325, names seven, among them Gwenfrewi and Aelhaearn; the other, in Additional MS 31,055 and Peniarth MS 75, names six, again with Aelhaearn and Gwenfrewi.[[cite:g29-lbs-beuno-raised]]",
        "Gwenfrewi was Beuno’s niece and the best known of them all. By her Lives, a young man struck off her head at the door of Beuno’s chapel; where it fell the rock opened and a spring bubbled up, and Beuno set her head back, so that she lived on, keeping always a scar.[[cite:g63-lbs-gwenfrewi]] Every year after he left her, she sent him a cloak of her own weaving, set on a stone in the well, and the stream carried it dry and unharmed down to the shore near the place where he lived.[[cite:g83-lbs-gwenfrewi-cloak]]",
        "## The Churches of Beuno",
        "Llorcan’s story belongs to a wide country of Beuno’s churches. The Lives of the British Saints lists them: Aberffraw and Trefdraeth in Môn; Clynnog, Penmorfa, Botwnnog, Carngiwch and Pistyll in Caernarfonshire; Llanycil and Gwyddelwern in Merionethshire; Berriew and Betws Cedewain in Montgomeryshire; and Llanfeuno in Herefordshire.[[cite:f20b-lbs1-beuno]] The land for three of them, it says, was given by Cadell son of Rhodri Mawr, by Merfyn Frych and by Rhodri Mawr himself.[[cite:f20b-lbs1-beuno]]",
        "Beuno’s feast is 21 April in all the Welsh calendars.[[cite:f20b-lbs1-beuno]] Of all those churches, Gwyddelwern is the one whose very name, the Life says, came from the Irishman whom Beuno raised there, and so wherever the story of Beuno is told, Llorcan stands at the head of it.[[cite:sp-llorcan-wyddel-beuno,sp-llorcan-wyddel-lbs]]",
    ],
    cy=[
        "## Beuno’n gadael Gwyddelwern",
        "Nid arhosodd Beuno’n hir yng Ngwyddelwern wedi i’r Gwyddel gael ei godi yno. Adrodda’r Fuchedd fel y daeth tywysogion ifainc o Bowys, wyrion y Brenin Cynan a meibion Selyf, i Wyddelwern gan hawlio bwyd iddynt eu hunain a’u cwmni.[[cite:f20b-lbs1-beuno]] Esbonia’r Lives of the British Saints beth oedd y tu ôl i hyn: hawliai’r gwŷr ifainc fwyd a llety fel hawl, fel y gallent gan unrhyw ddeiliad lleyg, ond dyna’r union hawl yr ystyriai’r eglwyswyr eu hunain yn rhydd ohoni.[[cite:f20b-lbs1-beuno]]",
        "Felly gadawodd Beuno’r lle ac aeth i lannau’r Ddyfrdwy i geisio man i weddïo, ac yna at Temic fab Eliud, a roddodd iddo dref am byth, lle cododd Beuno eglwys. Yr oedd yn awr, medd y Lives, yn nheyrnas Gwynedd, ac yno cysylltir ei enw ag enw Gwenfrewi yn Nhreffynnon.[[cite:f20b-lbs1-beuno]]",
        "## Ffynhonnau Beuno ger yr eglwys",
        "Cadwodd Gwyddelwern gof am Feuno yn ei chaeau a’i ffynhonnau. Ger yr eglwys mae Gwern Feuno, darn o dir a gwern yn tyfu arno, a Ffynnon Feuno, y dygid dŵr bedydd ohoni.[[cite:f20b-lbs1-beuno]] Sonia arolwg o arglwyddiaeth Rhuthun a wnaed yn 1737 am ‘garreg fawr a elwir Carreg Beuno’, a oedd, mae’n debyg, yn un o gerrig terfyn y plwyf.[[cite:f20b-lbs1-beuno]]",
        "Mae Ffynnon Feuno arall, enwog unwaith, ger eglwys Betws Gwerful Goch, ac yn Llanycil, mam-eglwys y Bala, mae Ffynnon Feuno ac Acer Feuno.[[cite:f20b-lbs1-beuno]] Rhed y wernen trwy enwau’r fro: yng Ngwern Feuno ger yr eglwys, fel yng Ngwyddelwern ei hun, gwern y Gwyddel.[[cite:f20b-lbs1-beuno,sp-llorcan-wyddel-lbs]]",
        "## Chwech a godwyd a’r seithfed",
        "Llorcan oedd y cyntaf o gwmni enwog. Haerai hen draddodiad, medd y Lives of the British Saints, i Feuno godi chwech o bobl yn fyw yn ystod ei oes ac y codai seithfed ryw ddydd, ac mae beirdd yr Oesoedd Canol yn sôn am hynny.[[cite:f20b-lbs1-beuno]] Mae dwy hen restr Gymraeg ohonynt wedi goroesi: mae’r hynaf, yn Llawysgrif Harley 3325, yn enwi saith, yn eu plith Gwenfrewi ac Aelhaearn; mae’r llall, yn Llawysgrif Ychwanegol 31,055 a Llawysgrif Peniarth 75, yn enwi chwech, eto gydag Aelhaearn a Gwenfrewi.[[cite:g29-lbs-beuno-raised]]",
        "Gwenfrewi, nith Beuno, oedd yr enwocaf ohonynt i gyd. Yn ôl ei Bucheddau, trawodd gŵr ifanc ei phen i ffwrdd wrth ddrws capel Beuno; lle syrthiodd agorodd y graig a byrlymodd ffynnon, a gosododd Beuno ei phen yn ôl, fel y bu hi fyw, gan gadw craith am byth.[[cite:g63-lbs-gwenfrewi]] Bob blwyddyn wedi iddo ei gadael, anfonai hi iddo fantell o’i gwehyddu ei hun, wedi’i gosod ar garreg yn y ffynnon, a chariai’r nant hi’n sych a dianaf i lawr i’r lan ger y man lle trigai.[[cite:g83-lbs-gwenfrewi-cloak]]",
        "## Eglwysi Beuno",
        "Perthyn hanes Llorcan i wlad eang o eglwysi Beuno. Mae’r Lives of the British Saints yn eu rhestru: Aberffraw a Threfdraeth ym Môn; Clynnog, Penmorfa, Botwnnog, Carngiwch a Phistyll yn Sir Gaernarfon; Llanycil a Gwyddelwern ym Meirionnydd; Aberriw a Betws Cedewain yn Sir Drefaldwyn; a Llanfeuno yn Swydd Henffordd.[[cite:f20b-lbs1-beuno]] Rhoddwyd y tir i dair ohonynt, medd, gan Gadell fab Rhodri Mawr, gan Ferfyn Frych a chan Rodri Mawr ei hun.[[cite:f20b-lbs1-beuno]]",
        "Gŵyl Beuno yw 21 Ebrill yn holl galendrau Cymru.[[cite:f20b-lbs1-beuno]] O’r holl eglwysi hynny, Gwyddelwern yw’r un y daeth ei henw ei hun, medd y Fuchedd, oddi wrth y Gwyddel a gododd Beuno yno, ac felly lle bynnag yr adroddir hanes Beuno, saif Llorcan ar ei ddechrau.[[cite:sp-llorcan-wyddel-beuno,sp-llorcan-wyddel-lbs]]",
    ],
)

# ================================================================ Llangollen
ADD["town:town-llangollen"] = dict(
    en=[
        "## Saint Collen",
        "Long before the flannel mills, the town took its name from its saint. There is a Welsh Life of Collen, its oldest copy in Hafod MS 19 of 1536, which makes him a descendant of Caradog Freichfras, and his mother Ethni Wyddeles the daughter of an Irish lord.[[cite:sp-collen-lbs]] He lived in the seventh century, the Lives of the British Saints says, and his feast is 21 May.[[cite:g78-lbs-collen]]",
        "The Life takes him far from the Dee: eight years at Orléans, and then Glastonbury, where he became abbot and later lived in a cell under a rock on the Tor.[[cite:sp-collen-lbs]] On the summit of the Tor, the history of Glastonbury says, he met and overcame Gwyn ap Nudd, and hallowed the place with a chapel to Saint Michael.[[cite:g82-vch-collen]]",
        "Back in the vale, the Life tells of the giantess of Bwlch Rhiwfelen, whom Collen slew, washing off her blood in the well still called Ffynnon Gollen.[[cite:g78-lbs-collen]] A report of 1749 speaks of ‘the Old Church, in which the tutelar saint Collen lies’, a building beside the church tower.[[cite:sp-collen-lbs,g78-lbs-collen]]",
        "## The Poets of Glyn y Groes",
        "Collen’s vale became a home of Welsh learning. Among the poets who found a welcome at the abbey of Glyn y Groes was Guto’r Glyn, one of the masters of praise poetry, who once urged William Herbert to bring all Wales together into one: ‘Gwna’n un o Gonwy i Nedd’.[[cite:pg-gutorglyn-dwb]] Guto died at the abbey about 1493, and the abbot, Dafydd ab Ieuan, who had cared for him tenderly in his old age, saw to his funeral and the feast that followed it.[[cite:pg-gutorglyn-dwb]]",
        "Gutun Owain, poet and scholar, wrote many poems to the same abbot.[[cite:pg-gutun-dwb]] The Black Book of Basingwerk, with its copies of the Brut y Brenhinedd and the chronicle of the princes, was copied at Glyn y Groes, and a large part of it is in Gutun Owain’s own hand.[[cite:nlw-basingwerk]]",
        "## Myfanwy of Dinas Brân",
        "Up on the hill, the castle of the princes had its own poet. In 1390, Samuel Lewis wrote, Castell Dinas Brân was the home of Myfanwy Fychan, of the line of Tudur Trefor, praised in an ode that still survives by her poet suitor, Einion Lygliw.[[cite:f1b-lewis-llangollen]] The castle was fought over in Glyndŵr’s time, and Leland found it in ruins; its hill rises 1,045 feet, and the ruins fill a summit about 190 feet by 140.[[cite:f1b-lewis-llangollen]]",
        "Myfanwy came back to Llangollen nearly five hundred years later. In September 1858 John Williams ab Ithel held an eisteddfod at Llangollen, complete with a Gorsedd, and there the young Ceiriog made his first public appearance, coming from Manchester to take the prize for ‘Myfanwy Fychan of Dinas Brân’, which was an instant hit.[[cite:ei-mw-national]] Two years later, at Denbigh, a national body was set up to hold a National Eisteddfod in north and south in turn.[[cite:ei-mw-national]]",
        "## Owain at Glyndyfrdwy",
        "Up the valley from the town lies Glyndyfrdwy, and there the line of the princes of Powys had its greatest day. Owain Glyndŵr was the son and heir of Gruffudd Fychan, lord of Glyndyfrdwy and Cynllaith, of the line of Madog ap Maredudd, the last king of all Powys.[[cite:gl-owain-dwb]] On 16 September 1400 he was proclaimed Prince of Wales at his manor of Glyndyfrdwy, which was probably the square moated site across the field from the mound now called Owain Glyndŵr’s Mount.[[cite:ct-castlewales-glyn]]",
        "The Dictionary of Welsh Biography calls him the outstanding figure of Welsh history before the Methodist Revival.[[cite:gl-owain-dwb]] So the valley that holds the pillar of Eliseg and the abbey of Madog ap Gruffudd Maelor saw a prince of the blood of Powys raise the banner of Wales once more.[[cite:gl-owain-dwb,lp-vallecrucis-coflein]]",
    ],
    cy=[
        "## Sant Collen",
        "Ymhell cyn y melinau gwlanen, cafodd y dref ei henw oddi wrth ei sant. Mae Buchedd Gymraeg i Gollen, a’i chopi hynaf yn Llawysgrif Hafod 19 o 1536, sy’n ei wneud yn un o ddisgynyddion Caradog Freichfras, a’i fam Ethni Wyddeles yn ferch i arglwydd o Iwerddon.[[cite:sp-collen-lbs]] Yn y seithfed ganrif y bu fyw, medd y Lives of the British Saints, a’i ŵyl yw 21 Mai.[[cite:g78-lbs-collen]]",
        "Mae’r Fuchedd yn ei gludo ymhell o’r Ddyfrdwy: wyth mlynedd yn Orléans, ac yna Ynys Wydrin, lle daeth yn abad ac yn ddiweddarach byw mewn cell dan graig ar y Tor.[[cite:sp-collen-lbs]] Ar gopa’r Tor, medd hanes Ynys Wydrin, cyfarfu â Gwyn ap Nudd a’i orchfygu, a sancteiddio’r lle â chapel i Sant Mihangel.[[cite:g82-vch-collen]]",
        "Yn ôl yn y dyffryn, mae’r Fuchedd yn adrodd am gawres Bwlch Rhiwfelen, a laddwyd gan Gollen, a olchodd ei gwaed oddi arno yn y ffynnon a elwir o hyd yn Ffynnon Gollen.[[cite:g78-lbs-collen]] Sonia adroddiad o 1749 am ‘yr Hen Eglwys, lle gorwedd Collen, y sant nawdd’, adeilad wrth ymyl tŵr yr eglwys.[[cite:sp-collen-lbs,g78-lbs-collen]]",
        "## Beirdd Glyn y Groes",
        "Daeth dyffryn Collen yn gartref i ddysg Gymraeg. Ymhlith y beirdd a gafodd groeso yn abaty Glyn y Groes roedd Guto’r Glyn, un o feistri’r canu mawl, a anogodd William Herbert unwaith i ddwyn Cymru gyfan ynghyd: ‘Gwna’n un o Gonwy i Nedd’.[[cite:pg-gutorglyn-dwb]] Bu farw Guto yn yr abaty tua 1493, a gofalodd yr abad, Dafydd ab Ieuan, a fu’n ei ymgeleddu mor dyner yn ei henaint, am ei angladd a’r wledd a’i dilynodd.[[cite:pg-gutorglyn-dwb]]",
        "Canodd Gutun Owain, bardd ac ysgolhaig, lawer o gerddi i’r un abad.[[cite:pg-gutun-dwb]] Copïwyd Llyfr Du Basing, gyda’i gopïau o Frut y Brenhinedd a chronicl y tywysogion, yng Nglyn y Groes, ac mae rhan fawr ohono yn llaw Gutun Owain ei hun.[[cite:nlw-basingwerk]]",
        "## Myfanwy Dinas Brân",
        "Ar y bryn, roedd gan gastell y tywysogion ei fardd ei hun. Yn 1390, ysgrifennodd Samuel Lewis, Castell Dinas Brân oedd cartref Myfanwy Fychan, o linach Tudur Trefor, a folwyd mewn awdl sydd wedi goroesi gan ei bardd o gariad, Einion Lygliw.[[cite:f1b-lewis-llangollen]] Ymladdwyd am y castell yn amser Glyndŵr, a chafodd Leland ef yn adfail; cyfyd ei fryn 1,045 o droedfeddi, ac mae’r adfeilion yn llenwi copa tua 190 troedfedd wrth 140.[[cite:f1b-lewis-llangollen]]",
        "Daeth Myfanwy yn ôl i Langollen bron i bum can mlynedd yn ddiweddarach. Ym Medi 1858 cynhaliodd John Williams ab Ithel eisteddfod yn Llangollen, a Gorsedd gyda hi, ac yno gwnaeth y Ceiriog ifanc ei ymddangosiad cyhoeddus cyntaf, gan ddod o Fanceinion i dderbyn y wobr am ‘Myfanwy Fychan o Ddinas Brân’, a fu’n llwyddiant ar unwaith.[[cite:ei-mw-national]] Ddwy flynedd yn ddiweddarach, yn Ninbych, sefydlwyd corff cenedlaethol i gynnal Eisteddfod Genedlaethol yn y gogledd a’r de bob yn ail.[[cite:ei-mw-national]]",
        "## Owain yng Nglyndyfrdwy",
        "I fyny’r dyffryn o’r dref mae Glyndyfrdwy, ac yno y cafodd llinach tywysogion Powys ei dydd mwyaf. Owain Glyndŵr oedd mab ac etifedd Gruffudd Fychan, arglwydd Glyndyfrdwy a Chynllaith, o linach Madog ap Maredudd, brenin olaf Powys gyfan.[[cite:gl-owain-dwb]] Ar 16 Medi 1400 cyhoeddwyd ef yn Dywysog Cymru yn ei faenor yng Nglyndyfrdwy, a oedd yn ôl pob tebyg y safle sgwâr a ffos o’i amgylch ar draws y cae o’r domen a elwir heddiw yn Domen Owain Glyndŵr.[[cite:ct-castlewales-glyn]]",
        "Geilw’r Bywgraffiadur Cymreig ef y ffigur mwyaf yn hanes Cymru cyn y Diwygiad Methodistaidd.[[cite:gl-owain-dwb]] Felly gwelodd y dyffryn sy’n dal colofn Eliseg ac abaty Madog ap Gruffudd Maelor dywysog o waed Powys yn codi baner Cymru unwaith eto.[[cite:gl-owain-dwb,lp-vallecrucis-coflein]]",
    ],
)

# ================================================================ Llangeitho (place)
ADD["place:llangeitho"] = dict(
    en=[
        "## The Five Saints",
        "Long before Rowland, Llangeitho belonged to its saint. Ceitho was one of the Five Saints, the Lives of the British Saints says: five brothers born at one birth, sons of Cynyr Farfwyn of Cynwyl Gaio, named Gwyn, Gwyno, Gwynoro, Celynin and Ceitho.[[cite:t3b-lbs-pumsaint]] The Demetian Calendar sets the feast of the Five Saints on All Saints’ Day, and Ceitho has his own feast on 5 August.[[cite:t3b-lbs-pumsaint]] The church of Llanpumsaint is theirs, and Lewis Glyn Cothi names four of them in his ode to Caio.[[cite:t3b-lbs-pumsaint]]",
        "There was a second saint here too. Capel Gwenfyl, the chapel of Gwenfyl, said to be a daughter of Brychan, stood in the village; marriages were held in it and it had its own burial ground, until it was allowed to fall down in the 1600s.[[cite:t3e-lbs-ceitho-gwenfyl]] The township across the Aeron was called Gwynfyl, and the great chapel of the Methodists in the village bears the name Capel Gwynfil.[[cite:t3e-lbs-ceitho-gwenfyl,g06-cadw-lb-gwynfil]]",
        "## The White Book of Rhydderch",
        "The parish had its patrons of learning centuries before the revival. Rhydderch ab Ieuan Llwyd, son of Ieuan Llwyd of Glyn Aeron near Llangeitho, was descended from the royal line of Ceredigion and from the Lord Rhys, and he served as a lawman between 1380 and 1392.[[cite:g11-dwb-rhydderch]] About the middle of the fourteenth century he had the scribes, most likely of Strata Florida, make the book called Llyfr Gwyn Rhydderch, the White Book of Rhydderch, which holds the earliest complete texts of the Mabinogi.[[cite:g11-dwb-rhydderch]] It is kept today in two parts in the National Library of Wales, as Peniarth MS 4 and Peniarth MS 5.[[cite:g11-dwb-rhydderch]]",
        "His family had long kept the poets. Ieuan Llwyd, Rhydderch and probably Rhydderch’s son owned the Hendregadredd Manuscript, which holds most of the surviving poetry of the Poets of the Princes and Dafydd ap Gwilym’s elegy for Rhydderch’s mother.[[cite:g46-dwb-rhydderch]] So the Aeron valley that gave Wales the White Book later gave it the Cwrtmawr manuscripts as well.[[cite:g46-dwb-rhydderch,ma-petition-dwb]]",
        "## A Parish of Fairs and Drovers",
        "Samuel Lewis, writing in 1849, found a parish of 431 people (from the census of 1841) and about 3,000 acres, where most of the farmers owned the land they farmed, and the village held five fairs a year.[[cite:f10c-lewis-llangeitho]] The church of Saint Ceitho, rebuilt in 1819, stood on a lonely wooded spot, cut off from the village by the Aeron, and Rowland lay in its churchyard, with a plain stone to him on the outside wall of the church.[[cite:f10c-lewis-llangeitho]]",
        "In 1777, Lewis wrote, £600, believed to be the gift of Mary Griffiths of Talley, bought the farm of Gellyddewi in Pencarreg, 133 acres, for the poor of the Calvinistic Methodists of Llangeitho, Talley, Llansawel, Caeo and Llanfynydd, and for education.[[cite:f10c-lewis-llangeitho]] On the Square stands a house that the Gwynfil tithe map of 1842 marks as an inn, the Drovers Arms.[[cite:lr3-cadw-llangeitho]]",
        "Boys came here for their schooling too. Henry Richard of Tregaron, who became secretary of the Peace Society and member for Merthyr Tydfil, was at school at Llangeitho before he was apprenticed to a draper at Carmarthen in 1826.[[cite:pi-hrich-dwb]]",
        "## A Boy at the Village Shop",
        "Rowland’s village went on making preachers. In the spring of 1906 the family of Martyn Lloyd-Jones moved from Cardiff to Llangeitho to keep a general store, and the boys learned Cymraeg there; after a year Martyn told a friend, ‘Speak Welsh to me – I’m a Welshman now!’[[cite:pm-mllj-dwb]]",
        "In 1913 he was enchanted by the preaching at the Calvinistic Methodist Summer Association held at Llangeitho for the two hundredth anniversary of Daniel Rowland’s birth.[[cite:pm-mllj-dwb]] By the end of the Second World War some two thousand people filled his chapel in London every Sunday, and his Welsh heroes, the Dictionary of Welsh Biography says, were Howel Harris, Daniel Rowland and William Williams Pantycelyn.[[cite:pm-mllj-dwb]]",
    ],
    cy=[
        "## Y pum sant",
        "Ymhell cyn Rowland, i’w sant y perthynai Llangeitho. Roedd Ceitho yn un o’r Pum Sant, medd y Lives of the British Saints: pum brawd a anwyd ar un enedigaeth, meibion Cynyr Farfwyn o Gynwyl Gaeo, sef Gwyn, Gwyno, Gwynoro, Celynin a Cheitho.[[cite:t3b-lbs-pumsaint]] Mae Calendr Dyfed yn gosod gŵyl y Pum Sant ar Ddydd Gŵyl yr Holl Saint, ac mae gan Geitho ei ŵyl ei hun ar 5 Awst.[[cite:t3b-lbs-pumsaint]] Eu heiddo hwy yw eglwys Llanpumsaint, ac mae Lewys Glyn Cothi yn enwi pedwar ohonynt yn ei awdl i Gaeo.[[cite:t3b-lbs-pumsaint]]",
        "Roedd ail sant yma hefyd. Safai Capel Gwenfyl, capel Gwenfyl, y dywedir ei bod yn ferch i Frychan, yn y pentref; cynhelid priodasau ynddo ac roedd ganddo ei fynwent ei hun, nes iddo gael syrthio yn yr 1600au.[[cite:t3e-lbs-ceitho-gwenfyl]] Gwynfyl oedd enw’r drefgordd dros yr Aeron, ac enw capel mawr y Methodistiaid yn y pentref yw Capel Gwynfil.[[cite:t3e-lbs-ceitho-gwenfyl,g06-cadw-lb-gwynfil]]",
        "## Llyfr Gwyn Rhydderch",
        "Roedd gan y plwyf noddwyr dysg ganrifoedd cyn y diwygiad. Roedd Rhydderch ab Ieuan Llwyd, mab Ieuan Llwyd o Lyn Aeron ger Llangeitho, yn disgyn o linach frenhinol Ceredigion ac o’r Arglwydd Rhys, a bu’n ddosbarthwr cyfraith rhwng 1380 a 1392.[[cite:g11-dwb-rhydderch]] Tua chanol y bedwaredd ganrif ar ddeg cafodd ysgrifwyr, o Ystrad Fflur yn fwyaf tebyg, i lunio’r llyfr a elwir Llyfr Gwyn Rhydderch, sy’n dal y testunau cyflawn cynharaf o’r Mabinogi.[[cite:g11-dwb-rhydderch]] Fe’i cedwir heddiw mewn dwy ran yn Llyfrgell Genedlaethol Cymru, yn Llawysgrif Peniarth 4 a Llawysgrif Peniarth 5.[[cite:g11-dwb-rhydderch]]",
        "Bu ei deulu’n noddi’r beirdd ers tro. Ieuan Llwyd, Rhydderch, a mab Rhydderch yn ôl pob tebyg, oedd perchnogion Llawysgrif Hendregadredd, sy’n dal y rhan fwyaf o farddoniaeth Beirdd y Tywysogion sydd wedi goroesi a marwnad Dafydd ap Gwilym i fam Rhydderch.[[cite:g46-dwb-rhydderch]] Felly rhoddodd dyffryn Aeron, a roddodd Lyfr Gwyn Rhydderch i Gymru, lawysgrifau Cwrtmawr iddi hefyd yn nes ymlaen.[[cite:g46-dwb-rhydderch,ma-petition-dwb]]",
        "## Plwyf y ffeiriau a’r porthmyn",
        "Cafodd Samuel Lewis, yn ysgrifennu yn 1849, blwyf o 431 o bobl (yn ôl cyfrifiad 1841) a thua 3,000 o erwau, lle roedd y rhan fwyaf o’r ffermwyr yn berchen ar y tir a ffermient, a chynhaliai’r pentref bum ffair y flwyddyn.[[cite:f10c-lewis-llangeitho]] Safai eglwys Sant Ceitho, a ailadeiladwyd yn 1819, mewn llecyn coediog unig, wedi’i gwahanu oddi wrth y pentref gan yr Aeron, a gorweddai Rowland yn ei mynwent, gyda charreg blaen iddo ar fur allanol yr eglwys.[[cite:f10c-lewis-llangeitho]]",
        "Yn 1777, ysgrifennodd Lewis, prynodd £600, rhodd Mary Griffiths o Dalyllychau yn ôl y gred, fferm Gellyddewi ym Mhencarreg, 133 o erwau, er budd tlodion y Methodistiaid Calfinaidd yn Llangeitho, Talyllychau, Llansawel, Caeo a Llanfynydd, ac er addysg.[[cite:f10c-lewis-llangeitho]] Ar y Sgwâr saif tŷ y mae map degwm Gwynfil o 1842 yn ei nodi’n dafarn, y Drovers Arms.[[cite:lr3-cadw-llangeitho]]",
        "Deuai bechgyn yma i’r ysgol hefyd. Bu Henry Richard o Dregaron, a ddaeth yn ysgrifennydd y Gymdeithas Heddwch ac yn aelod dros Ferthyr Tudful, yn yr ysgol yn Llangeitho cyn ei brentisio gyda dilledydd yng Nghaerfyrddin yn 1826.[[cite:pi-hrich-dwb]]",
        "## Bachgen yn siop y pentref",
        "Daliodd pentref Rowland i godi pregethwyr. Yng ngwanwyn 1906 symudodd teulu Martyn Lloyd-Jones o Gaerdydd i Langeitho i gadw siop gyffredinol, a dysgodd y bechgyn Gymraeg yno; ymhen blwyddyn dywedodd Martyn wrth gyfaill, ‘Siarad Gymraeg â mi – Cymro ydw i nawr!’[[cite:pm-mllj-dwb]]",
        "Yn 1913 fe’i swynwyd gan y pregethu yng Nghymdeithasfa Haf y Methodistiaid Calfinaidd a gynhaliwyd yn Llangeitho i ddathlu daucanmlwyddiant geni Daniel Rowland.[[cite:pm-mllj-dwb]] Erbyn diwedd yr Ail Ryfel Byd llenwai tua dwy fil o bobl ei gapel yn Llundain bob Sul, a’i arwyr Cymreig, medd y Bywgraffiadur Cymreig, oedd Hywel Harris, Daniel Rowland a William Williams Pantycelyn.[[cite:pm-mllj-dwb]]",
    ],
)

# ================================================================ Daniel Rowland
ADD["person:daniel-rowland"] = dict(
    en=[
        "## The First Association",
        "Rowland’s work never stood alone. When he and Howel Harris began to work together in 1737, the Dictionary of Welsh Biography says, among their earliest converts were Howel Davies and William Williams of Pantycelyn, and in 1742 they formed themselves and their societies into an Association.[[cite:pv-harris-dwb]] Harris and Rowland were each brought to faith in 1735, and their joining of forces in 1737 was the real beginning of the revival.[[cite:g36-bbc-hymnwriters]]",
        "For some years Harris went his own way, settling at Trefeca in 1752, but in 1762, the year of the great revival at Llangeitho, he rejoined his old companions and preached again.[[cite:pv-harris-dwb,g06-tci-1762]]",
        "Between them the three men shaped the faith of Wales for much of the eighteenth century. Wherever Williams travelled he left local Methodist fellowships behind him, so that his people could go on meeting and worshipping after he had moved on, and it was such societies that the leaders gathered into their Association.[[cite:g12-bbc-pantycelyn,pv-harris-dwb]]",
        "## Williams and the Revival of 1762",
        "That revival began, by the account of Robert Jones of Rhos-lan, on the day William Williams brought his new hymn book, Caniadau y rhai sydd ar y Môr o Wydr, to Llangeitho.[[cite:g06-tci-1762]] Williams defended its singing and rejoicing in two pamphlets, Llythyr Martha Philopur and Ateb Philo-Evangelius, and Rowland substantially agreed with him.[[cite:g06-tci-1762]]",
        "Scholars see in the Llangeitho revival the start of the long bond in Wales between the power of hymn-singing and religious revival, and the model that later revivals sought to make again.[[cite:g06-aber-ysbrydcanu]] Williams, the chief hymn-writer of the awakening, wrote an elegy for Rowland, as he did for Howel Harris.[[cite:g12-dwb-pantycelyn]]",
        "## The Lord’s Gift to the North",
        "Rowland lived to see the work pass into new hands. In 1785 he called the young Thomas Charles ‘the Lord’s gift to the North’.[[cite:t3e-cardiff-rowland-charles]] Charles, a clergyman whose evangelical views had closed the curacies of Wales to him, had joined the Methodist society at Bala on 2 July 1784.[[cite:pv-charles-dwb]]",
        "Charles went on to train travelling teachers, to set the Welsh Sunday schools on a firm footing, and to plead for more Welsh Bibles, a plea that led to the founding of the British and Foreign Bible Society.[[cite:pv-charles-dwb]] After the deaths of Daniel Rowland and William Williams, it was Charles who became the chief leader of their connexion.[[cite:t3e-dwb-charles-leader]]",
        "Those teachers stayed six or nine months in a place, teaching the people to read and teaching them the faith, and they were paid £10 a year from collections in the Methodist societies of the north; in time the schools came to meet on Sundays.[[cite:pv-charles-dwb]]",
        "## In Marble at Llangeitho",
        "Llangeitho has kept his memory bright. The New Church he built was followed in 1813–15 by the present Capel Gwynfil, remodelled in 1861–3, and Cadw lists it as one of the historic centres of Welsh Methodism, for its link with Rowland.[[cite:g06-cadw-lb-gwynfil]] In its forecourt stands a near life-size statue of him in white marble, made in 1883 by Edward Griffiths of Chester.[[cite:ag-lb-rowland]]",
        "There the preacher stands still, before the chapel of the village that he made, for so many years, the Mecca of the Welsh Methodists, where thousands came from every part of Wales on Communion Sunday.[[cite:pt-rowland-dwb]]",
        "His memory still drew the crowds more than a century after his death. In 1913 the Calvinistic Methodists held their Summer Association at Llangeitho to mark two hundred years since his birth, and a boy of the village, Martyn Lloyd-Jones, whose family kept the general store, was enchanted by the preaching he heard there.[[cite:pm-mllj-dwb]] In 1926 that boy left a career in medicine to become a minister of the Presbyterian Church of Wales, and so the pulpit of Rowland’s village sent out one more preacher.[[cite:pm-mllj-dwb]]",
    ],
    cy=[
        "## Y Gymdeithasfa gyntaf",
        "Ni safodd gwaith Rowland ar ei ben ei hun erioed. Pan ddechreuodd ef a Hywel Harris gydweithio yn 1737, medd y Bywgraffiadur Cymreig, ymhlith eu dychweledigion cynharaf roedd Howel Davies a William Williams Pantycelyn, ac yn 1742 ffurfiasant eu hunain a’u seiadau yn Gymdeithasfa.[[cite:pv-harris-dwb]] Cafodd Harris a Rowland ill dau ffydd yn 1735, a’u huno yn 1737 oedd gwir ddechrau’r diwygiad.[[cite:g36-bbc-hymnwriters]]",
        "Am rai blynyddoedd aeth Harris ei ffordd ei hun, gan ymsefydlu yn Nhrefeca yn 1752, ond yn 1762, blwyddyn y diwygiad mawr yn Llangeitho, ailymunodd â’i hen gymdeithion a phregethu eto.[[cite:pv-harris-dwb,g06-tci-1762]]",
        "Rhyngddynt, y tri gŵr hyn a luniodd ffydd Cymru am ran helaeth o’r ddeunawfed ganrif. Lle bynnag y teithiai Williams gadawai seiadau Methodistaidd lleol ar ei ôl, fel y gallai ei bobl ddal i gyfarfod ac addoli wedi iddo symud ymlaen, a seiadau felly a gasglodd yr arweinwyr ynghyd yn eu Cymdeithasfa.[[cite:g12-bbc-pantycelyn,pv-harris-dwb]]",
        "## Williams a diwygiad 1762",
        "Dechreuodd y diwygiad hwnnw, yn ôl hanes Robert Jones, Rhos-lan, ar y diwrnod y daeth William Williams â’i lyfr emynau newydd, Caniadau y rhai sydd ar y Môr o Wydr, i Langeitho.[[cite:g06-tci-1762]] Amddiffynnodd Williams ei ganu a’i orfoledd mewn dau bamffled, Llythyr Martha Philopur ac Ateb Philo-Evangelius, ac roedd Rowland at ei gilydd yn cytuno ag ef.[[cite:g06-tci-1762]]",
        "Gwêl ysgolheigion yn niwygiad Llangeitho ddechrau’r cwlwm hir yng Nghymru rhwng grym canu emynau a diwygiad crefyddol, a’r patrwm y ceisiodd diwygiadau diweddarach ei ail-greu.[[cite:g06-aber-ysbrydcanu]] Ysgrifennodd Williams, prif emynydd y deffroad, farwnad i Rowland, fel y gwnaeth i Hywel Harris.[[cite:g12-dwb-pantycelyn]]",
        "## Rhodd yr Arglwydd i’r Gogledd",
        "Bu Rowland fyw i weld y gwaith yn mynd i ddwylo newydd. Yn 1785 galwodd y Thomas Charles ifanc yn ‘rhodd yr Arglwydd i’r Gogledd’.[[cite:t3e-cardiff-rowland-charles]] Roedd Charles, clerigwr y caeodd ei syniadau efengylaidd guradiaethau Cymru iddo, wedi ymuno â seiat y Methodistiaid yn y Bala ar 2 Gorffennaf 1784.[[cite:pv-charles-dwb]]",
        "Aeth Charles ymlaen i hyfforddi athrawon teithiol, i osod ysgolion Sul Cymru ar sail gadarn, ac i ddadlau dros ragor o Feiblau Cymraeg, dadl a arweiniodd at sefydlu Cymdeithas y Beibl Frytanaidd a Thramor.[[cite:pv-charles-dwb]] Wedi marw Daniel Rowland a William Williams, Charles a ddaeth yn brif arweinydd eu cyfundeb.[[cite:t3e-dwb-charles-leader]]",
        "Arhosai’r athrawon hynny chwe mis neu naw mis mewn lle, yn dysgu’r bobl i ddarllen ac yn eu dysgu yn y ffydd, a thelid £10 y flwyddyn iddynt o gasgliadau seiadau Methodistaidd y gogledd; ymhen amser dechreuodd yr ysgolion gyfarfod ar y Sul.[[cite:pv-charles-dwb]]",
        "## Mewn marmor yn Llangeitho",
        "Mae Llangeitho wedi cadw’i goffadwriaeth yn fyw. Dilynwyd yr Eglwys Newydd a gododd gan y Capel Gwynfil presennol yn 1813–15, a ailwampiwyd yn 1861–3, ac mae Cadw yn ei restru’n un o ganolfannau hanesyddol Methodistiaeth Cymru, am ei gysylltiad â Rowland.[[cite:g06-cadw-lb-gwynfil]] Yn ei flaengwrt saif cerflun ohono mewn marmor gwyn, bron yn faint llawn, a wnaed yn 1883 gan Edward Griffiths o Gaer.[[cite:ag-lb-rowland]]",
        "Yno y saif y pregethwr o hyd, o flaen capel y pentref a wnaeth, am gynifer o flynyddoedd, yn Fecca’r Methodistiaid Cymreig, lle deuai miloedd o bob rhan o Gymru ar Sul y Cymun.[[cite:pt-rowland-dwb]]",
        "Roedd ei goffadwriaeth yn dal i dynnu’r tyrfaoedd fwy na chanrif wedi ei farw. Yn 1913 cynhaliodd y Methodistiaid Calfinaidd eu Cymdeithasfa Haf yn Llangeitho i nodi dau gan mlynedd ers ei eni, a chafodd bachgen o’r pentref, Martyn Lloyd-Jones, y cadwai ei deulu’r siop gyffredinol, ei swyno gan y pregethu a glywodd yno.[[cite:pm-mllj-dwb]] Yn 1926 gadawodd y bachgen hwnnw yrfa mewn meddygaeth i fod yn weinidog gydag Eglwys Bresbyteraidd Cymru, ac felly anfonodd pulpud pentref Rowland un pregethwr arall allan.[[cite:pm-mllj-dwb]]",
    ],
)

# ================================================================ T. Gwynn Jones
ADD["person:t-gwynn-jones"] = dict(
    en=[
        "## Emrys ap Iwan and Daniel Rees",
        "Looking back over that long life of work, two men stand out who shaped him while he was young. Early in his career, the Dictionary of Welsh Biography says, he was influenced by Emrys ap Iwan, who inspired him to look beyond the nineteenth century for the foundations of Welsh literature, strengthened his love of languages and woke in him the wish to look further than England for books to read and study.[[cite:f20b-dwb-tgj]]",
        "Emrys ap Iwan’s aim was to give back to the Welsh nation its self-respect and confidence, and his influence grew after T. Gwynn Jones wrote his life in 1912.[[cite:pi-emrys-dwb]] Before the end of the century he came under the influence of Daniel Rees too, and his memorial essay in Cymeriadau of 1933 shows how close the two men were; he wrote the introduction to Rees’s Cymraeg translation of Dante, Dwyfol Gân Dante, in 1903.[[cite:f20b-dwb-tgj]]",
        "## The Long Road to Aberystwyth",
        "His years as a journalist took him all over the north. He left Denbigh in 1893 for Y Cymro in Liverpool under Isaac Foulkes, came back in 1895 as sub-editor of Y Faner, and went to Caernarfon in 1898; in June 1899 he married Margaret Jane Davies, and they had a daughter and two sons.[[cite:f20b-dwb-tgj]]",
        "In 1905 he went to Egypt for a time, doing free-lance work there in English, and came home in 1906; out of that journey came his travel book Y Môr Canoldir a’r Aifft of 1913.[[cite:f20b-dwb-tgj]] In 1907 he was editing Y Cymro at Mold, and in 1908 he was back in Caernarfon, before joining Y Genedl Gymreig, and the next year he went to the National Library.[[cite:f20b-dwb-tgj]]",
        "## Ireland",
        "From his early years he also looked west across the sea. His interest in Ireland was woken, the Dictionary says, perhaps by his sympathy with the Irish struggle for Home Rule in the 1880s, and it grew deeper on three visits, in 1892, 1908 and 1913, the last two bringing him friendships with scholars and writers there.[[cite:f20b-dwb-tgj]]",
        "Those friendships live on in his books Iwerddon (1919), Peth nas Lleddir (1921) and Awen y Gwyddyl (1922), and in many essays.[[cite:f20b-dwb-tgj]] So when he retired, it was the University of Wales and the National University of Ireland, the two closest to his heart, that honoured him together.[[cite:pm-tgj-dwb]]",
        "## Gwlad y Gân and the Books of a Lifetime",
        "His first long poem was a satire, ‘Gwlad y Gân’, which came out in Cymru in 1896 and 1897 and in Papur Pawb in 1898; W. J. Gruffydd remembered its effect on him as a thunderbolt.[[cite:f20b-dwb-tgj]] The chair poem of 1902 was printed in 1910 as Ymadawiad Arthur a Chaniadau Eraill, and the Gregynog Press brought out a selection of his poems, Detholiad o Ganiadau, in 1926.[[cite:f20b-dwb-tgj]] Hughes and Son of Wrexham gathered his chief works in six volumes between 1932 and 1937.[[cite:f20b-dwb-tgj]]",
        "He wrote for children as well, in Llyfr Gwion Bach (1924) and Llyfr Nia Fach (1932), and his memories, Brithgofion, came out in 1944.[[cite:f20b-dwb-tgj]] From 1908 he was a regular adjudicator at the National Eisteddfod, the festival where his Arthur had first made his name.[[cite:f20b-dwb-tgj,pm-tgj-dwb]]",
    ],
    cy=[
        "## Emrys ap Iwan a Daniel Rees",
        "O edrych yn ôl dros oes hir o waith, mae dau ŵr yn sefyll allan a’i lluniodd pan oedd yn ifanc. Yn gynnar yn ei yrfa, medd y Bywgraffiadur Cymreig, dylanwadodd Emrys ap Iwan arno, gan ei ysbrydoli i edrych y tu hwnt i’r bedwaredd ganrif ar bymtheg am seiliau llenyddiaeth Gymraeg, cryfhau ei gariad at ieithoedd a deffro ynddo’r awydd i edrych ymhellach na Lloegr am lyfrau i’w darllen a’u hastudio.[[cite:f20b-dwb-tgj]]",
        "Nod Emrys ap Iwan oedd rhoi’n ôl i’r genedl Gymreig ei hunan-barch a’i hyder, a thyfodd ei ddylanwad wedi i T. Gwynn Jones ysgrifennu ei gofiant yn 1912.[[cite:pi-emrys-dwb]] Cyn diwedd y ganrif daeth dan ddylanwad Daniel Rees hefyd, ac mae ei ysgrif goffa yn Cymeriadau (1933) yn dangos mor agos oedd y ddau; ysgrifennodd y rhagymadrodd i gyfieithiad Cymraeg Rees o Dante, Dwyfol Gân Dante, yn 1903.[[cite:f20b-dwb-tgj]]",
        "## Y ffordd hir i Aberystwyth",
        "Aeth ei flynyddoedd yn newyddiadurwr ag ef ar hyd a lled y gogledd. Gadawodd Ddinbych yn 1893 am Y Cymro yn Lerpwl dan Isaac Foulkes, daeth yn ôl yn 1895 yn is-olygydd Y Faner, ac aeth i Gaernarfon yn 1898; ym Mehefin 1899 priododd Margaret Jane Davies, a chawsant ferch a dau fab.[[cite:f20b-dwb-tgj]]",
        "Yn 1905 aeth i’r Aifft am gyfnod, gan wneud gwaith llawrydd yno yn Saesneg, a daeth adref yn 1906; o’r daith honno daeth ei lyfr taith Y Môr Canoldir a’r Aifft yn 1913.[[cite:f20b-dwb-tgj]] Yn 1907 roedd yn golygu Y Cymro yn yr Wyddgrug, ac yn 1908 roedd yn ôl yng Nghaernarfon, cyn ymuno â’r Genedl Gymreig, a’r flwyddyn wedyn aeth i’r Llyfrgell Genedlaethol.[[cite:f20b-dwb-tgj]]",
        "## Iwerddon",
        "O’i flynyddoedd cynnar edrychai hefyd tua’r gorllewin dros y môr. Deffrowyd ei ddiddordeb yn Iwerddon, medd y Bywgraffiadur, efallai gan ei gydymdeimlad â brwydr yr Iwerddon am Ymreolaeth yn yr 1880au, a dyfnhaodd ar dri ymweliad, yn 1892, 1908 ac 1913, a’r ddau olaf yn dod â chyfeillgarwch ag ysgolheigion a llenorion yno.[[cite:f20b-dwb-tgj]]",
        "Mae’r cyfeillgarwch hwnnw’n fyw yn ei lyfrau Iwerddon (1919), Peth nas Lleddir (1921) ac Awen y Gwyddyl (1922), ac mewn llawer ysgrif.[[cite:f20b-dwb-tgj]] Felly pan ymddeolodd, Prifysgol Cymru a Phrifysgol Genedlaethol Iwerddon, y ddwy agosaf at ei galon, a’i hanrhydeddodd gyda’i gilydd.[[cite:pm-tgj-dwb]]",
        "## Gwlad y Gân a Llyfrau Oes",
        "Dychan oedd ei gerdd hir gyntaf, ‘Gwlad y Gân’, a ymddangosodd yn Cymru yn 1896 ac 1897 ac yn Papur Pawb yn 1898; cofiai W. J. Gruffydd ei heffaith arno fel taranfollt.[[cite:f20b-dwb-tgj]] Argraffwyd awdl y gadair yn 1910 yn Ymadawiad Arthur a Chaniadau Eraill, a chyhoeddodd Gwasg Gregynog ddetholiad o’i gerddi, Detholiad o Ganiadau, yn 1926.[[cite:f20b-dwb-tgj]] Casglodd Hughes a’i Fab, Wrecsam, ei brif weithiau mewn chwe chyfrol rhwng 1932 a 1937.[[cite:f20b-dwb-tgj]]",
        "Ysgrifennodd i blant hefyd, yn Llyfr Gwion Bach (1924) a Llyfr Nia Fach (1932), a daeth ei atgofion, Brithgofion, allan yn 1944.[[cite:f20b-dwb-tgj]] O 1908 bu’n beirniadu’n gyson yn yr Eisteddfod Genedlaethol, yr ŵyl lle gwnaeth ei Arthur ei enw gyntaf.[[cite:f20b-dwb-tgj,pm-tgj-dwb]]",
    ],
)

# ================================================================ Caergwrle
ADD["town:town-caergwrle"] = dict(
    en=[
        "## A Hill of Watchers",
        "Hope and Caergwrle face each other across the Alyn, and the hill above them had been a place of guard long before any prince built there. J. E. Lloyd counted Caergwrle among the Roman forts that watched over the Ordovices, the people of the country that became the Powys of a later age.[[cite:g43-lloyd-ordovices]] The tiles of the Twentieth Legion found here in 1606 are a sign of that time.[[cite:t3a-lewis-hope]]",
        "## Dafydd’s Lordship of Hope",
        "The castle came out of the peace of 1277. In that year Edward I granted the country to his ally Dafydd ap Gruffudd, brother of Llywelyn, and about 1278 Dafydd began to build here.[[cite:f20b-gatehouse-caergwrle]]",
        "The ground had been taken from Powys, and the castle that Dafydd raised on it was the last ever built by a native Welsh prince; from here, Cadw notes, he set out to attack the garrison at Hawarden.[[cite:g24-cadw-caergwrle]]",
        "The peace did not last. Lloyd wrote that the war of 1282 sprang from the oppressive rule of the royal officials, and that Dafydd, deeply dissatisfied in his lordships of Denbigh and Hope, ‘first threw down the gage of battle’ on the eve of Palm Sunday by taking the castle of Hawarden.[[cite:dw-lloyd-1282]] Morris, from the king’s own records, gives the day as 21 March 1282, when Dafydd ‘swooped down on Hawarden’.[[cite:fl2-morris-1282b]] In the week after, by a plan made before, the leaders of the south struck at Aberystwyth, Llandovery and Carreg Cennen, and ‘the whole country was aflame’.[[cite:dw-lloyd-1282]]",
        "The war spread far and fast. On 16 June the Earl of Gloucester was beaten near Llandeilo Fawr, and on 6 November the knights who had crossed the bridge of boats near Bangor were overwhelmed; Llywelyn turned down Archbishop Peckham’s offer of an English estate worth £1,000 a year.[[cite:dw-lloyd-1282]]",
        "## The Walls on the Rock",
        "What Dafydd built can still be read in the ruins. The inner ward has a curtain wall of irregular plan, of local rubble faced with squared stone, with long D-shaped towers to the north and the south-east; in the thickness of the wall just west of the north tower are the signs of a newel stair and a latrine.[[cite:f20b-gatehouse-caergwrle]]",
        "A ditch cut into the rock, with a bank beyond it, guarded the north and east, where the slope was gentlest. In the south-east corner stands a bread oven of the thirteenth century, about four metres square, where bread was baked for Dafydd’s garrison.[[cite:f20b-gatehouse-caergwrle]]",
        "## The Queen’s Fire",
        "Dafydd held out after his brother fell, until in 1283 he was taken on the mountain of Bera, near the princes’ court at Aber.[[cite:ct-coflein-aber]] That same year King Edward granted Caergwrle to his queen, Eleanor, and after the grant the castle was damaged by fire; it seems to have been little used again.[[cite:f20b-gatehouse-caergwrle]]",
        "Aber had been a place of note long before, guarding the crossing to Môn over the Lafan Sands, and it was the seat of Llywelyn, where his daughter Gwenllian was born and where his wife Eleanor died in 1282.[[cite:ct-coflein-aber]]",
        "So the last castle of a native Welsh prince was never finished by the king who took it, and it stands on its hill still, in Cadw’s care and open all through the year.[[cite:g24-cadw-caergwrle]] From its walls the view runs far over Cheshire, as it did when Dafydd rode out to Hawarden.[[cite:g24-bbc-caergwrle]]",
    ],
    cy=[
        "## Bryn y gwylwyr",
        "Mae’r Hob a Chaergwrle’n wynebu ei gilydd dros afon Alun, a bu’r bryn uwch eu pennau yn fan gwylio ymhell cyn i unrhyw dywysog godi yno. Cyfrifai J. E. Lloyd Gaergwrle ymhlith y caerau Rhufeinig a wyliai dros yr Ordoficiaid, pobl y wlad a ddaeth yn Bowys oes ddiweddarach.[[cite:g43-lloyd-ordovices]] Mae teils yr Ugeinfed Leng a gafwyd yma yn 1606 yn arwydd o’r oes honno.[[cite:t3a-lewis-hope]]",
        "## Arglwyddiaeth Dafydd yn yr Hob",
        "O heddwch 1277 y daeth y castell. Y flwyddyn honno rhoddodd Edward I y wlad i’w gynghreiriad Dafydd ap Gruffudd, brawd Llywelyn, a thua 1278 dechreuodd Dafydd godi yma.[[cite:f20b-gatehouse-caergwrle]]",
        "O dir Powys y cymerwyd y tir, a’r castell a gododd Dafydd arno oedd yr olaf erioed i’w godi gan un o dywysogion brodorol Cymru; oddi yma, medd Cadw, yr aeth allan i ymosod ar y garsiwn ym Mhenarlâg.[[cite:g24-cadw-caergwrle]]",
        "Ni pharhaodd yr heddwch. Ysgrifennodd Lloyd mai o lywodraeth ormesol swyddogion y brenin y tarddodd rhyfel 1282, ac mai Dafydd, yn anfodlon iawn yn ei arglwyddiaethau yn Ninbych a’r Hob, a ‘daflodd i lawr her y frwydr gyntaf’ ar noswyl Sul y Blodau trwy gipio castell Penarlâg.[[cite:dw-lloyd-1282]] Rhydd Morris, o gofnodion y brenin ei hun, y dyddiad 21 Mawrth 1282, pan ‘ruthrodd Dafydd ar Benarlâg’.[[cite:fl2-morris-1282b]] Yn yr wythnos wedyn, yn ôl cynllun a wnaed ymlaen llaw, trawodd arweinwyr y de yn Aberystwyth, Llanymddyfri a Charreg Cennen, ac ‘roedd y wlad gyfan ar dân’.[[cite:dw-lloyd-1282]]",
        "Lledodd y rhyfel yn bell ac yn gyflym. Ar 16 Mehefin trechwyd Iarll Caerloyw ger Llandeilo Fawr, ac ar 6 Tachwedd gorchfygwyd y marchogion a oedd wedi croesi’r bont gychod ger Bangor; gwrthododd Llywelyn gynnig yr Archesgob Peckham o ystad yn Lloegr gwerth £1,000 y flwyddyn.[[cite:dw-lloyd-1282]]",
        "## Y muriau ar y graig",
        "Gellir darllen yr hyn a gododd Dafydd yn yr adfeilion o hyd. Mae gan y ward fewnol lenfur o gynllun afreolaidd, o rwbel lleol â wyneb o garreg sgwâr, gyda thyrau hirion ar ffurf D i’r gogledd a’r de-ddwyrain; yn nhrwch y mur ychydig i’r gorllewin o’r tŵr gogleddol mae olion grisiau tro a geudy.[[cite:f20b-gatehouse-caergwrle]]",
        "Gwarchodai ffos wedi’i thorri yn y graig, a chlawdd y tu hwnt iddi, y gogledd a’r dwyrain, lle roedd y llethr esmwythaf. Yn y gornel dde-ddwyreiniol saif popty bara o’r drydedd ganrif ar ddeg, tua phedwar metr sgwâr, lle pobid bara i garsiwn Dafydd.[[cite:f20b-gatehouse-caergwrle]]",
        "## Tân y frenhines",
        "Daliodd Dafydd ati wedi cwymp ei frawd, nes ei ddal yn 1283 ar fynydd y Bera, ger llys y tywysogion yn Aber.[[cite:ct-coflein-aber]] Yr un flwyddyn rhoddodd y Brenin Edward Gaergwrle i’w frenhines, Eleanor, ac wedi’r rhodd difrodwyd y castell gan dân; ymddengys na ddefnyddiwyd fawr arno wedyn.[[cite:f20b-gatehouse-caergwrle]]",
        "Bu Aber yn lle o bwys ers amser maith, yn gwarchod y groesfan i Fôn dros Draeth Lafan, ac yno roedd llys Llywelyn, lle ganed ei ferch Gwenllian a lle bu farw ei wraig Elinor yn 1282.[[cite:ct-coflein-aber]]",
        "Felly ni orffennwyd castell olaf tywysog brodorol o Gymro gan y brenin a’i cipiodd, ac mae’n sefyll ar ei fryn o hyd, yng ngofal Cadw ac ar agor drwy gydol y flwyddyn.[[cite:g24-cadw-caergwrle]] O’i furiau mae’r olygfa’n ymestyn ymhell dros Swydd Gaer, fel y gwnâi pan farchogodd Dafydd allan i Benarlâg.[[cite:g24-bbc-caergwrle]]",
    ],
)

# ================================================================ A Welsh prime minister
ADD["event:A Welsh prime minister"] = dict(
    en=[
        "## The Boy from Llanystumdwy",
        "The man who led Britain through the war had begun far from Downing Street. He was born in Manchester on 17 January 1863, son of William George of Tre-coed in Pembrokeshire, and after his father’s death in 1864 his mother took her children to Llanystumdwy, to live with her brother Richard Lloyd.[[cite:pm-dlg-dwb]] He went to the village school, passed his final law examination with honours in 1884, and began to practise as a solicitor at Cricieth in 1885, where he won a name as a fearless advocate and an eloquent speaker.[[cite:pm-dlg-dwb]]",
        "He came to the notice of all Wales in 1888 as solicitor for the defence in the Llanfrothen burial case, which he won on appeal, and on 24 January that year he married Margaret Owen of Mynydd Ednyfed, Cricieth.[[cite:pm-dlg-dwb]] On 10 April 1890 he was returned for the Caernarfon Boroughs by a majority of eighteen.[[cite:pm-dlg-dwb]]",
        "## The People’s Chancellor",
        "Before the war he had already changed the lives of ordinary people. As President of the Board of Trade from 1905 he showed a rare gift for settling industrial disputes, and in 1907 he averted a stoppage of the railways.[[cite:pm-dlg-dwb]] As Chancellor of the Exchequer from April 1908 he steered the Old Age Pensions Bill through the Commons, and his Budget of 1909 was made to pay for social reform; when the Lords threw it out, the end of the struggle was the Parliament Act of 1911.[[cite:pm-dlg-dwb]]",
        "On 4 May 1911 he brought in the National Insurance Bill, for insurance against sickness and unemployment, and it became law that December; the Budget of 1911 brought in payment for members of Parliament.[[cite:pm-dlg-dwb]] The British government’s own history calls him one of the great reforming chancellors of the twentieth century, who brought in state pensions for the first time and declared a war on poverty.[[cite:t3a-govuk-lloyd-george]]",
        "## A Welsh Army",
        "When war came he called on Wales by name. On 28 September 1914, at Cardiff, he explained the aims of forming a Welsh Army Corps, to be raised in Wales and Monmouthshire and among the Cymry living in London, Liverpool and Manchester.[[cite:bt2-38th-hist]] The history of the 38th (Welsh) Division says that it was born of a spontaneous desire of the people of Wales to take part in the Great War.[[cite:bt2-38th-hist]] David Davies of Llandinam, who raised and led the 14th Battalion of the Royal Welch Fusiliers, became his parliamentary secretary in 1916.[[cite:pz-dwb-lorddavies]]",
        "## After Downing Street",
        "After the peace he carried the Irish Treaty in December 1921, and he resigned in October 1922.[[cite:pm-dlg-dwb]] He kept on working for new ideas: the Liberal Industrial Enquiry of 1926, a ‘New Deal’ set out at Bangor in January 1934, and his War Memoirs of 1933 to 1936.[[cite:pm-dlg-dwb]] He had been given the Order of Merit in 1919, and from 1908 he was Constable of Caernarfon Castle.[[cite:pm-dlg-dwb]]",
        "In 1945 he was made Earl Lloyd-George of Dwyfor. He died at his home, Tŷ Newydd, Llanystumdwy, on 26 March 1945, and by his own wish he was buried on the wooded slope above the river Dwyfor near his home.[[cite:pm-dlg-dwb]] So the only prime minister whose first language was Cymraeg lies in the village where he learned it.[[cite:t3a-govuk-lloyd-george,pm-dlg-dwb]]",
    ],
    cy=[
        "## Y bachgen o Lanystumdwy",
        "Ymhell o Downing Street y dechreuodd y gŵr a arweiniodd Brydain trwy’r rhyfel. Fe’i ganed ym Manceinion ar 17 Ionawr 1863, yn fab i William George o Dre-coed yn Sir Benfro, ac wedi marw ei dad yn 1864 aeth ei fam â’i phlant i Lanystumdwy, i fyw gyda’i brawd Richard Lloyd.[[cite:pm-dlg-dwb]] Aeth i ysgol y pentref, pasiodd ei arholiad cyfraith terfynol gydag anrhydedd yn 1884, a dechreuodd weithio’n gyfreithiwr yng Nghricieth yn 1885, lle enillodd enw fel eiriolwr di-ofn a siaradwr huawdl.[[cite:pm-dlg-dwb]]",
        "Daeth i sylw Cymru gyfan yn 1888 fel cyfreithiwr yr amddiffyniad yn achos claddu Llanfrothen, a enillodd ar apêl, ac ar 24 Ionawr y flwyddyn honno priododd Margaret Owen o Fynydd Ednyfed, Cricieth.[[cite:pm-dlg-dwb]] Ar 10 Ebrill 1890 etholwyd ef dros Fwrdeistrefi Caernarfon â mwyafrif o ddeunaw.[[cite:pm-dlg-dwb]]",
        "## Canghellor y bobl",
        "Cyn y rhyfel roedd eisoes wedi newid bywydau pobl gyffredin. Fel Llywydd y Bwrdd Masnach o 1905 dangosodd ddawn brin i setlo anghydfodau diwydiannol, ac yn 1907 rhwystrodd streic ar y rheilffyrdd.[[cite:pm-dlg-dwb]] Fel Canghellor y Trysorlys o Ebrill 1908 llywiodd Fesur Pensiynau’r Henoed trwy Dŷ’r Cyffredin, a lluniwyd ei Gyllideb yn 1909 i dalu am ddiwygio cymdeithasol; pan wrthododd yr Arglwyddi hi, Deddf y Senedd 1911 fu diwedd y frwydr.[[cite:pm-dlg-dwb]]",
        "Ar 4 Mai 1911 cyflwynodd Fesur Yswiriant Gwladol, yswiriant rhag salwch a diweithdra, a daeth yn gyfraith y mis Rhagfyr hwnnw; daeth Cyllideb 1911 â chyflog i aelodau seneddol.[[cite:pm-dlg-dwb]] Mae hanes llywodraeth Prydain ei hun yn ei alw’n un o gangellorion diwygiadol mawr yr ugeinfed ganrif, a ddaeth â phensiynau’r wladwriaeth am y tro cyntaf ac a gyhoeddodd ryfel ar dlodi.[[cite:t3a-govuk-lloyd-george]]",
        "## Byddin Gymreig",
        "Pan ddaeth y rhyfel galwodd ar Gymru wrth ei henw. Ar 28 Medi 1914, yng Nghaerdydd, esboniodd amcanion ffurfio Corfflu Byddin Gymreig, i’w godi yng Nghymru a Sir Fynwy ac ymhlith y Cymry a drigai yn Llundain, Lerpwl a Manceinion.[[cite:bt2-38th-hist]] Dywed hanes y 38ain Adran (Gymreig) iddi gael ei geni o awydd digymell pobl Cymru i gymryd rhan yn y Rhyfel Mawr.[[cite:bt2-38th-hist]] Daeth David Davies o Landinam, a gododd ac a arweiniodd 14eg Bataliwn y Ffiwsilwyr Cymreig Brenhinol, yn ysgrifennydd seneddol iddo yn 1916.[[cite:pz-dwb-lorddavies]]",
        "## Wedi Downing Street",
        "Wedi’r heddwch cariodd y Cytundeb Gwyddelig yn Rhagfyr 1921, ac ymddiswyddodd yn Hydref 1922.[[cite:pm-dlg-dwb]] Daliodd ati i weithio dros syniadau newydd: Ymchwiliad Diwydiannol y Rhyddfrydwyr yn 1926, ‘Bargen Newydd’ a osodwyd allan ym Mangor yn Ionawr 1934, a’i Atgofion Rhyfel rhwng 1933 a 1936.[[cite:pm-dlg-dwb]] Cawsai’r Urdd Teilyngdod yn 1919, ac o 1908 ef oedd Cwnstabl Castell Caernarfon.[[cite:pm-dlg-dwb]]",
        "Yn 1945 fe’i gwnaed yn Iarll Lloyd-George o Ddwyfor. Bu farw yn ei gartref, Tŷ Newydd, Llanystumdwy, ar 26 Mawrth 1945, ac yn ôl ei ddymuniad ei hun claddwyd ef ar y llethr coediog uwchben afon Dwyfor ger ei gartref.[[cite:pm-dlg-dwb]] Felly mae’r unig brif weinidog a’i iaith gyntaf yn Gymraeg yn gorwedd yn y pentref lle dysgodd hi.[[cite:t3a-govuk-lloyd-george,pm-dlg-dwb]]",
    ],
)

# ================================================================ A million Welsh speakers
ADD["event:A million Welsh speakers"] = dict(
    en=[
        "## Where the Count Began",
        "The target of a million has a long story behind it, and the census tells it. The census of 1891 asked whether each person ‘speaks Welsh only, or both Welsh and English’.[[cite:k8-census1891-vob]] It showed that 54 per cent of the people of Wales aged two and over could speak Cymraeg.[[cite:ic-agor-lang]] Of every thousand people counted, 304 spoke Cymraeg only and 241 spoke both languages.[[cite:k8-census1891-vob]]",
        "Cymraeg was the main language in five counties, Merioneth, Caernarfon, Anglesey, Carmarthen and Cardigan, and in Merioneth 746 people in every thousand spoke Cymraeg alone.[[cite:k8-census1891-vob]] Many of those speakers left the countryside for work in the coalfield, and they carried the language with them into the valleys.[[cite:ic-agor-lang]]",
        "## Status in Law",
        "The language had a long way to go in the law of the land. The Act of 1535 had laid down that ‘no Person or Persons that use the Welsh Speech or Language shall have or enjoy any Manner Office or Fees’.[[cite:mx-wcourts-lj]] On 2 February 1963 Cymdeithas yr Iaith held its first protest, a sit-down on Trefechan Bridge in Aberystwyth, to press for official status for Cymraeg.[[cite:dv-trefechan]]",
        "The Welsh Language Act of 1993 set up a board to promote the use of the language, and gave effect to the principle that ‘the English and Welsh languages should be treated on a basis of equality’.[[cite:wr-act1993]] On 21 December 1993 it repealed the old Act of Henry VIII.[[cite:wn-act1536]]",
        "The Welsh Language (Wales) Measure 2011 went further still. Its first words are: ‘The Welsh language has official status in Wales.’[[cite:f20b-measure2011]] It created the Welsh Language Commissioner, set standards for the use of Cymraeg in services and in making policy, and laid a duty on the Welsh Ministers to adopt a strategy showing how they would promote the language and help people to use it.[[cite:f20b-measure2011]]",
        "The Measure spells out what that status means. Cymraeg is to be treated no less favourably than English, its use is valid in law, and people who wish to use it with one another are free to do so; there is a right to speak it in legal proceedings in Wales, and the Welsh and English texts of the Assembly’s Measures and Acts have equal standing.[[cite:f20b-measure2011]] The Commissioner was given the work of promoting the language, holding inquiries and looking into any interference with the freedom to use it.[[cite:f20b-measure2011]]",
        "## The Census of 2021",
        "The census also shows how far there is to go. In 2011 some 562,000 people aged three and over, 19.0 per cent, could speak Cymraeg; in 2021 the census counted about 538,000, or 17.8 per cent.[[cite:wr-census2021]] That is why the Welsh Government spoke of almost doubling the number of speakers when it launched Cymraeg 2050.[[cite:tb-c2050-gov]]",
        "The plan sets a goal for the classroom too: by 2050 at least 70 per cent of learners should say that they can speak Cymraeg when they leave school. It also looks for a regional approach to the economy, so that every part of Wales shares in prosperity and young people can stay to use the language where they grew up.[[cite:tx-c2050b-gov]]",
        "The plan does not rest on schools alone. It promised to review the laws that stand behind the language, to bring Cymraeg into language technology, and to help everyone understand what it means to live with two languages.[[cite:tx-c2050b-gov]] From the 54 per cent of 1891 to the million of 2050, the aim, in Alun Davies’s words, is ‘a living language for all that unites us as a nation’.[[cite:ic-agor-lang,tx-c2050b-gov]]",
    ],
    cy=[
        "## Lle dechreuodd y cyfrif",
        "Mae stori hir y tu ôl i’r targed o filiwn, a’r cyfrifiad sy’n ei hadrodd. Gofynnodd cyfrifiad 1891 a oedd pob person yn ‘siarad Cymraeg yn unig, neu Gymraeg a Saesneg’.[[cite:k8-census1891-vob]] Dangosodd fod 54 y cant o bobl Cymru dwy oed a hŷn yn gallu siarad Cymraeg.[[cite:ic-agor-lang]] O bob mil o bobl a gyfrifwyd, siaradai 304 Gymraeg yn unig a 241 y ddwy iaith.[[cite:k8-census1891-vob]]",
        "Y Gymraeg oedd y brif iaith mewn pum sir, Meirionnydd, Caernarfon, Môn, Caerfyrddin ac Aberteifi, ac ym Meirionnydd siaradai 746 o bob mil Gymraeg yn unig.[[cite:k8-census1891-vob]] Gadawodd llawer o’r siaradwyr hynny gefn gwlad am waith yn y maes glo, a chludo’r iaith gyda hwy i’r cymoedd.[[cite:ic-agor-lang]]",
        "## Statws yn y gyfraith",
        "Roedd gan yr iaith ffordd bell i fynd yng nghyfraith y wlad. Roedd Deddf 1535 wedi gosod na châi ‘unrhyw berson neu bersonau sy’n arfer yr ymadrodd neu’r iaith Gymraeg’ ddal na mwynhau unrhyw fath o swydd na ffioedd.[[cite:mx-wcourts-lj]] Ar 2 Chwefror 1963 cynhaliodd Cymdeithas yr Iaith ei phrotest gyntaf, eistedd i lawr ar Bont Trefechan yn Aberystwyth, i bwyso am statws swyddogol i’r Gymraeg.[[cite:dv-trefechan]]",
        "Sefydlodd Deddf yr Iaith Gymraeg 1993 fwrdd i hybu defnyddio’r iaith, a rhoi effaith i’r egwyddor y dylid ‘trin y Gymraeg a’r Saesneg ar sail cydraddoldeb’.[[cite:wr-act1993]] Ar 21 Rhagfyr 1993 diddymodd hen Ddeddf Harri VIII.[[cite:wn-act1536]]",
        "Aeth Mesur y Gymraeg (Cymru) 2011 ymhellach eto. Ei eiriau cyntaf yw: ‘Mae statws swyddogol i’r Gymraeg yng Nghymru.’[[cite:f20b-measure2011]] Creodd Gomisiynydd y Gymraeg, gosod safonau ar gyfer defnyddio’r Gymraeg mewn gwasanaethau ac wrth lunio polisi, a rhoi dyletswydd ar Weinidogion Cymru i fabwysiadu strategaeth yn dangos sut y byddent yn hybu’r iaith ac yn helpu pobl i’w defnyddio.[[cite:f20b-measure2011]]",
        "Mae’r Mesur yn egluro beth yw ystyr y statws hwnnw. Nid yw’r Gymraeg i’w thrin yn llai ffafriol na’r Saesneg, mae ei defnydd yn ddilys yn y gyfraith, ac mae rhyddid i bobl sy’n dymuno ei defnyddio gyda’i gilydd wneud hynny; mae hawl i’w siarad mewn achosion cyfreithiol yng Nghymru, ac mae statws cyfartal i destunau Cymraeg a Saesneg Mesurau a Deddfau’r Cynulliad.[[cite:f20b-measure2011]] Rhoddwyd i’r Comisiynydd y gwaith o hybu’r iaith, cynnal ymchwiliadau ac ymchwilio i unrhyw ymyrryd â’r rhyddid i’w defnyddio.[[cite:f20b-measure2011]]",
        "## Cyfrifiad 2021",
        "Mae’r cyfrifiad hefyd yn dangos pa mor bell sydd i fynd. Yn 2011 gallai tua 562,000 o bobl tair oed a hŷn, 19.0 y cant, siarad Cymraeg; yn 2021 cyfrifodd y cyfrifiad tua 538,000, neu 17.8 y cant.[[cite:wr-census2021]] Dyna pam y soniodd Llywodraeth Cymru am bron ddyblu nifer y siaradwyr wrth lansio Cymraeg 2050.[[cite:tb-c2050-gov]]",
        "Mae’r cynllun yn gosod nod i’r ystafell ddosbarth hefyd: erbyn 2050 dylai o leiaf 70 y cant o ddysgwyr ddweud eu bod yn gallu siarad Cymraeg pan fyddant yn gadael yr ysgol. Mae hefyd yn ceisio dull rhanbarthol o ddatblygu’r economi, fel bod pob rhan o Gymru yn rhannu yn y ffyniant a bod pobl ifanc yn gallu aros i ddefnyddio’r iaith lle cawsant eu magu.[[cite:tx-c2050b-gov]]",
        "Nid ar ysgolion yn unig y mae’r cynllun yn pwyso. Addawodd adolygu’r deddfau sydd y tu ôl i’r iaith, dod â’r Gymraeg i fyd technoleg iaith, a helpu pawb i ddeall beth yw byw gyda dwy iaith.[[cite:tx-c2050b-gov]] O 54 y cant 1891 i filiwn 2050, y nod, yng ngeiriau Alun Davies, yw ‘iaith fyw i bawb sy’n ein huno fel cenedl’.[[cite:ic-agor-lang,tx-c2050b-gov]]",
    ],
)

# ================================================================ Schools for every county
ADD["event:Schools for every county"] = dict(
    en=[
        "## The Men Behind the Report",
        "The teachers who came out of the county schools owed their chance to a handful of people. The committee of 1880 had Lord Aberdare as chairman, with Viscount Emlyn, Prebendary Robinson, Henry Richard, Professor Rhys and Lewis Morris, and a review written soon after its report said that the call for better education in Wales had already led to the college at Aberystwyth and then to the committee itself.[[cite:g21-churchman-1882]] Its report was before Parliament in 1881.[[cite:bb-aberdare]]",
        "That report, the Dictionary of Welsh Biography says, also stirred the movement for university education in Wales. Lord Aberdare became the first president of the college at Cardiff in 1883, and he lived to be chosen first chancellor of the University of Wales, dying a fortnight later, on 25 February 1895.[[cite:g21-dwb-aberdare]] Henry Richard, who sat on the committee, had himself been a schoolboy at Llangeitho.[[cite:pi-hrich-dwb]]",
        "## Hugh Owen and Frances Hoggan",
        "The road had been opened long before. Hugh Owen of Llangeinwen in Môn, a civil servant in London, wrote his Letter to the Welsh People on day schools in 1843, and he gave himself to a university for Wales and to intermediate education, which came with the Act of 1889; he died in 1881, before it passed.[[cite:bb-dwb-owen]]",
        "Girls had their champions too. Frances Hoggan of Brecon, the first Welsh woman to qualify as a doctor, was a leading figure in the campaign for girls’ education in Wales in the early 1880s.[[cite:pi-fhog-dwb]] The new schools answered that call, for in 1897 nearly half their pupils were girls.[[cite:k8-statesman1899]]",
        "## Viriamu Jones",
        "John Viriamu Jones, principal of the college at Cardiff from 1883, worked both for a Welsh university and for a system of secondary schools.[[cite:g21-dwb-viriamu]] He had a large share in framing the university’s charter and was its first vice-chancellor, in 1895–6, and he was the first vice-chairman of the Central Welsh Board; he was made a Fellow of the Royal Society in 1894.[[cite:g21-dwb-viriamu]] So the county schools and the University of Wales grew up side by side.[[cite:g21-dwb-viriamu,g21-dwb-aberdare]]",
        "## Children of the County Schools",
        "Through those schools came many of the great names of modern Wales. The poet R. Williams Parry was at Caernarfon county school from 1896 to 1898 and then at Pen-y-groes.[[cite:pm-rwp-dwb]] The composer Morfydd Owen went to Pontypridd county school, and Cynan to the county school at Pwllheli.[[cite:pm-mowe-dwb,pm-cyna-dwb]] The poet Gwenallt went to Ystalyfera County School, where for a short time Kate Roberts was his teacher.[[cite:pm-gwen-dwb]]",
        "Kate Roberts of Rhosgadfan won a scholarship to the County School in Caernarfon in 1904, where nearly all the teaching was in English; from 1917 she taught Cymraeg at Aberdare County School for Girls, and later she was one of the first to campaign for schools that taught through Cymraeg.[[cite:pm-krob-dwb]] Waldo Williams went from Narberth County School to Aberystwyth, and Thomas Parry, later Librarian of the National Library, from the County School at Pen-y-groes to Bangor in 1922.[[cite:pm-wald-dwb,f11a-dwb-tparry]]",
        "The physicist Evan James Williams, a stonemason’s son from Cwmsychbant, went from Llandysul County School to Swansea, Manchester and Cambridge, and worked with Niels Bohr in Copenhagen.[[cite:pm-ejw-dwb]] Each of them climbed the step that the Act of 1889 had built, between the village school and the university.[[cite:g21-bbc-intermediate]]",
    ],
    cy=[
        "## Y gwŷr y tu ôl i’r adroddiad",
        "Roedd yr athrawon a ddaeth o’r ysgolion sir yn ddyledus am eu cyfle i ddyrnaid o bobl. Cadeirydd pwyllgor 1880 oedd yr Arglwydd Aberdâr, gyda’r Is-iarll Emlyn, y Prebendari Robinson, Henry Richard, yr Athro Rhys a Lewis Morris, a dywedodd adolygiad a ysgrifennwyd yn fuan wedi’r adroddiad fod yr alwad am well addysg yng Nghymru eisoes wedi arwain at y coleg yn Aberystwyth ac yna at y pwyllgor ei hun.[[cite:g21-churchman-1882]] Roedd ei adroddiad gerbron y Senedd yn 1881.[[cite:bb-aberdare]]",
        "Cynhyrfodd yr adroddiad hwnnw, medd y Bywgraffiadur Cymreig, y mudiad dros addysg prifysgol yng Nghymru hefyd. Daeth yr Arglwydd Aberdâr yn llywydd cyntaf y coleg yng Nghaerdydd yn 1883, a bu fyw i’w ddewis yn ganghellor cyntaf Prifysgol Cymru, gan farw bythefnos yn ddiweddarach, ar 25 Chwefror 1895.[[cite:g21-dwb-aberdare]] Bu Henry Richard, a eisteddai ar y pwyllgor, ei hun yn ddisgybl ysgol yn Llangeitho.[[cite:pi-hrich-dwb]]",
        "## Hugh Owen a Frances Hoggan",
        "Agorwyd y ffordd ymhell cyn hynny. Ysgrifennodd Hugh Owen o Langeinwen ym Môn, gwas sifil yn Llundain, ei Lythyr at y Cymry ar ysgolion dyddiol yn 1843, a rhoddodd ei hun i brifysgol i Gymru ac i addysg ganolradd, a ddaeth gyda Deddf 1889; bu farw yn 1881, cyn ei phasio.[[cite:bb-dwb-owen]]",
        "Roedd gan y merched eu hyrwyddwyr hefyd. Roedd Frances Hoggan o Aberhonddu, y Gymraes gyntaf i gymhwyso’n feddyg, yn un o arweinwyr yr ymgyrch dros addysg merched yng Nghymru yn yr 1880au cynnar.[[cite:pi-fhog-dwb]] Atebodd yr ysgolion newydd yr alwad honno, oherwydd yn 1897 roedd bron hanner eu disgyblion yn ferched.[[cite:k8-statesman1899]]",
        "## Viriamu Jones",
        "Gweithiodd John Viriamu Jones, prifathro’r coleg yng Nghaerdydd o 1883, dros brifysgol i Gymru a thros gyfundrefn o ysgolion uwchradd.[[cite:g21-dwb-viriamu]] Bu ganddo ran fawr yn llunio siarter y brifysgol a bu’n is-ganghellor cyntaf iddi, yn 1895–6, ac ef oedd is-gadeirydd cyntaf y Bwrdd Canol Cymreig; fe’i gwnaed yn Gymrawd o’r Gymdeithas Frenhinol yn 1894.[[cite:g21-dwb-viriamu]] Felly tyfodd yr ysgolion sir a Phrifysgol Cymru ochr yn ochr.[[cite:g21-dwb-viriamu,g21-dwb-aberdare]]",
        "## Plant yr ysgolion sir",
        "Trwy’r ysgolion hynny daeth llawer o enwau mawr y Gymru fodern. Bu’r bardd R. Williams Parry yn ysgol sir Caernarfon o 1896 i 1898 ac yna ym Mhen-y-groes.[[cite:pm-rwp-dwb]] Aeth y gyfansoddwraig Morfydd Owen i ysgol sir Pontypridd, a Chynan i’r ysgol sir ym Mhwllheli.[[cite:pm-mowe-dwb,pm-cyna-dwb]] Aeth y bardd Gwenallt i Ysgol Sir Ystalyfera, lle bu Kate Roberts yn athrawes iddo am gyfnod byr.[[cite:pm-gwen-dwb]]",
        "Enillodd Kate Roberts o Rosgadfan ysgoloriaeth i’r Ysgol Sir yng Nghaernarfon yn 1904, lle roedd bron y cyfan o’r dysgu yn Saesneg; o 1917 bu’n dysgu Cymraeg yn Ysgol Sir y Merched yn Aberdâr, ac yn nes ymlaen roedd yn un o’r cyntaf i ymgyrchu dros ysgolion a ddysgai drwy’r Gymraeg.[[cite:pm-krob-dwb]] Aeth Waldo Williams o Ysgol Sir Arberth i Aberystwyth, a Thomas Parry, Llyfrgellydd y Llyfrgell Genedlaethol yn ddiweddarach, o’r Ysgol Sir ym Mhen-y-groes i Fangor yn 1922.[[cite:pm-wald-dwb,f11a-dwb-tparry]]",
        "Aeth y ffisegydd Evan James Williams, mab saer maen o Gwmsychbant, o Ysgol Sir Llandysul i Abertawe, Manceinion a Chaergrawnt, a gweithio gyda Niels Bohr yn Copenhagen.[[cite:pm-ejw-dwb]] Dringodd pob un ohonynt y ris a gododd Deddf 1889, rhwng ysgol y pentref a’r brifysgol.[[cite:g21-bbc-intermediate]]",
    ],
)

# ================================================================ Rowan Williams
ADD["person:rowan-williams"] = dict(
    en=[
        "## The First Welsh-Speaking Archbishop",
        "Christian Aid was one more step in a life that had always reached far beyond Wales without ever leaving it behind. When his name first came forward for Canterbury in 2002, the Irish Times noted that he would almost certainly be the first Welsh-speaking Archbishop of Canterbury.[[cite:fin1-it-rowan]] The office he took up goes back to Augustine, appointed in AD 597.[[cite:p3d-aru-rwilliams]]",
        "He came to it already a leader of the wider church. As Archbishop of Wales he had been one of the thirty-eight primates of the Anglican Communion.[[cite:p3d-gresham-rwilliams]] Before that he had been a lecturer in divinity at Cambridge from 1983, and at Oxford a canon of Christ Church as well as professor.[[cite:p3d-gresham-rwilliams]]",
        "## A Poet of Three Tongues",
        "Through all his offices he kept on writing poems. His Collected Poems, published by Carcanet on 25 November 2021, gather his earlier books together with new work and his translations from Welsh, German and Russian poetry.[[cite:f20b-lrb-rwpoems]] His earlier collections held poems drawn from the landscape and literature of West Wales, and the Collected adds a sequence commissioned for the fiftieth anniversary of the Aberfan disaster.[[cite:f20b-lrb-rwpoems]]",
        "That sequence looks back to the morning of 21 October 1966, when 109 children and five of their teachers died in the school at Aberfan, and 144 people in all.[[cite:aberfan-gov,aberfan-bar]] So the poet of West Wales gave his voice to the grief of the valleys.[[cite:f20b-lrb-rwpoems]]",
        "## The Pilgrims’ Way of the North",
        "He has lent his name to the pilgrims of Wales as well. He is patron of Taith Pererin Gogledd Cymru, the North Wales Pilgrim’s Way, whose own website, in Cymraeg and English, offers its walkers routes and maps, guide books and a pilgrim’s passport.[[cite:fin3-nwpw-site]]",
        "## The Future of Wales",
        "In his later years Wales called on him in another way. With Professor Laura McAllister he co-chaired the Independent Commission on the Constitutional Future of Wales, which presented its final report to the Welsh Government on 18 January 2024.[[cite:f20b-gov-iccf]] The report found that enhanced devolution, a federal United Kingdom and an independent Wales were all viable options for the country.[[cite:g66-gov-commission-foreword]]",
        "The two co-chairs wrote that they began their work by starting a conversation with the people of Wales, through many kinds of engagement that went on for more than twelve months, and that from the start they placed the people of Wales ‘front and centre’. Citizens, they found, made ‘thoughtful, measured and insightful contributions’.[[cite:g66-gov-commission-foreword]]",
        "From 2010 he was also one of the founding fellows of the Learned Society of Wales, the national academy of the country, in theology.[[cite:g66-lsw-rwilliams]] So the Swansea boy who went to Canterbury came home to help Wales think about its own future.[[cite:f20b-gov-iccf,g66-bbccy-rwilliams-lords]]",
        "They wrote that Wales has the potential to become ‘an expansive democracy’, and they called for urgent steps to put the settlement of devolution on a stable and secure footing. It was not their task, they said, to choose one of the three options as the best for Wales; their hope was that the people of Wales would use the findings of the report ‘to raise their voices’.[[cite:g66-gov-commission-foreword]]",
    ],
    cy=[
        "## Yr archesgob cyntaf a siaradai Gymraeg",
        "Cam arall oedd Cymorth Cristnogol mewn bywyd a estynnodd ymhell y tu hwnt i Gymru heb ei gadael ar ôl erioed. Pan ddaeth ei enw ymlaen gyntaf ar gyfer Caergaint yn 2002, nododd yr Irish Times mai ef, bron yn sicr, fyddai’r Archesgob Caergaint cyntaf i siarad Cymraeg.[[cite:fin1-it-rowan]] Mae’r swydd a gymerodd yn mynd yn ôl at Awstin, a benodwyd yn 597 OC.[[cite:p3d-aru-rwilliams]]",
        "Daeth ati eisoes yn un o arweinwyr yr eglwys ehangach. Fel Archesgob Cymru bu’n un o dri deg ac wyth o archesgobion y Cymundeb Anglicanaidd.[[cite:p3d-gresham-rwilliams]] Cyn hynny bu’n ddarlithydd mewn diwinyddiaeth yng Nghaergrawnt o 1983, ac yn Rhydychen yn ganon Eglwys Crist yn ogystal ag yn athro.[[cite:p3d-gresham-rwilliams]]",
        "## Bardd tair iaith",
        "Trwy ei holl swyddi daliodd ati i ysgrifennu cerddi. Mae ei Collected Poems, a gyhoeddwyd gan Carcanet ar 25 Tachwedd 2021, yn casglu ei lyfrau cynharach ynghyd â gwaith newydd a’i gyfieithiadau o farddoniaeth Gymraeg, Almaeneg a Rwseg.[[cite:f20b-lrb-rwpoems]] Roedd yn ei gasgliadau cynharach gerddi a dynnwyd o dirwedd a llenyddiaeth gorllewin Cymru, ac mae’r Collected yn ychwanegu cyfres a gomisiynwyd ar gyfer hanner canmlwyddiant trychineb Aberfan.[[cite:f20b-lrb-rwpoems]]",
        "Mae’r gyfres honno’n edrych yn ôl at fore 21 Hydref 1966, pan fu farw 109 o blant a phump o’u hathrawon yn yr ysgol yn Aberfan, a 144 o bobl i gyd.[[cite:aberfan-gov,aberfan-bar]] Felly rhoddodd bardd gorllewin Cymru ei lais i alar y cymoedd.[[cite:f20b-lrb-rwpoems]]",
        "## Ffordd pererinion y Gogledd",
        "Rhoddodd ei enw i bererinion Cymru hefyd. Ef yw noddwr Taith Pererin Gogledd Cymru, y mae ei gwefan ei hun, yn Gymraeg ac yn Saesneg, yn cynnig i’w cherddwyr lwybrau a mapiau, llyfrau tywys a phasbort pererin.[[cite:fin3-nwpw-site]]",
        "## Dyfodol Cymru",
        "Yn ei flynyddoedd diweddarach galwodd Cymru arno mewn ffordd arall. Gyda’r Athro Laura McAllister bu’n gyd-gadeirydd y Comisiwn Annibynnol ar Ddyfodol Cyfansoddiadol Cymru, a gyflwynodd ei adroddiad terfynol i Lywodraeth Cymru ar 18 Ionawr 2024.[[cite:f20b-gov-iccf]] Canfu’r adroddiad fod datganoli estynedig, Teyrnas Unedig ffederal a Chymru annibynnol i gyd yn opsiynau ymarferol i’r wlad.[[cite:g66-gov-commission-foreword]]",
        "Ysgrifennodd y ddau gyd-gadeirydd iddynt ddechrau eu gwaith drwy gychwyn sgwrs â phobl Cymru, drwy sawl math o ymgysylltu a barhaodd am fwy na deuddeg mis, a’u bod o’r dechrau wedi rhoi pobl Cymru yn y canol, ar y blaen. Gwelsant fod dinasyddion yn cyfrannu’n feddylgar, yn bwyllog ac yn graff.[[cite:g66-gov-commission-foreword]]",
        "O 2010 roedd hefyd yn un o gymrodyr sefydlu Cymdeithas Ddysgedig Cymru, academi genedlaethol y wlad, mewn diwinyddiaeth.[[cite:g66-lsw-rwilliams]] Felly daeth bachgen Abertawe a aeth i Gaergaint adref i helpu Cymru i feddwl am ei dyfodol ei hun.[[cite:f20b-gov-iccf,g66-bbccy-rwilliams-lords]]",
        "Ysgrifenasant y gallai Cymru ddod yn ddemocratiaeth eang, a galwasant am gamau brys i roi trefniant datganoli ar sail sefydlog a diogel. Nid eu gwaith hwy, meddent, oedd dewis un o’r tri opsiwn yn orau i Gymru; eu gobaith oedd y byddai pobl Cymru yn defnyddio canfyddiadau’r adroddiad i godi eu lleisiau.[[cite:g66-gov-commission-foreword]]",
    ],
)

# ================================================================ Beaumaris
ADD["town:town-beaumaris"] = dict(
    en=[
        "## Porth Wgyr",
        "The bathing town stands on very old ground. Biwmares was anciently called Porth Wgyr, Samuel Lewis wrote, and long before Edward’s castle it was counted one of the three chief ports of the Isle of Britain.[[cite:bm-lewis-beaumaris]] The Romans first crossed the Menai in AD 61, probably close to where Biwmares stands, and Tacitus left an account of the crossing.[[cite:b3a-menai-timeline]]",
        "Lewis tells too of a battle fought nearby in AD 818, when Egbert of the West Saxons took the island, but Merfyn Frych harried him until, with a hard winter, the Saxons gave it up.[[cite:bm-lewis-beaumaris]]",
        "## Building the Castle",
        "The castle rose at a great speed and a great cost. Three letters of February 1296 tell the Exchequer that the work had cost £250 a week all winter: four hundred masons were at work, some cutting and others laying the stones, with a thousand less skilled workmen, two hundred carters, thirty smiths and carpenters, 160 carts and wagons and thirty boats bringing up the stone.[[cite:g75-morris-beaumaris]] The walls already stood 20 to 28 feet high, and a ship of forty tons, fully laden, would be able to sail at high tide up to the biggest gate.[[cite:g75-morris-beaumaris]]",
        "The stone came from Penmon, grit and limestone, dark grey but so varied that it looks like chequerwork, and by 1298 the castle had cost over £7,000.[[cite:bm-guide]]",
        "The first governor was Sir William Pickmore of Gascony. Even so the work was never wholly done: the great hall of the inner ward, the inner part of the south gatehouse and the upper storeys of all the towers were never finished, though between about 1306 and 1313 the north gatehouse was built up and the moat made deeper.[[cite:bm-guide]]",
        "## Keepers of the Castle",
        "Over the centuries men of Môn held the castle too. Richard II granted its keeping for life to Gronow ab Tudor.[[cite:bm-lewis-beaumaris]] In the Civil War the zeal of Thomas Bulkeley of Baron Hill made Biwmares Castle ‘a tower of strength’ for the king, and on 14 June 1646 articles were signed there giving it up, the people having the good sense to come to terms before they were forced by the sword.[[cite:bm-phillips-1]] After the Restoration Viscount Bulkeley became constable, and his family held the office until the death of the last Viscount in 1822.[[cite:bm-lewis-beaumaris]]",
        "The town remembers a man of faith as well. Sir William Davies, a priest from Croes-yn-Eirias in Colwyn, was brought to Biwmares and gave his life there for his faith on 27 July 1593; a chapel was built to his memory in the town in 1909, and Gwilym Pue called him ‘Syr William, seren ei wlad’, the star of his country.[[cite:g75-dwb-wdavies]]",
        "## The Eisteddfod of 1832",
        "In the years of the bathing town the castle found a new use. In August 1832 a congress of bards, a royal eisteddfod, was held in its inner court under the patronage of Sir Richard Bulkeley; most of the gentry of the neighbouring counties came, and it was honoured by the presence of Princess Victoria and the Duchess of Kent, who were staying near by that summer.[[cite:g75-lewis-beaumaris-1832]] So the walls built to hold Môn for an English king rang with the poetry of the Cymry, a few miles from Llan-faes where Siwan lies remembered.[[cite:g75-lewis-beaumaris-1832,g23-cadw-beaumaris-church]]",
    ],
    cy=[
        "## Porth Wgyr",
        "Ar dir hen iawn y saif y dref ymdrochi. Porth Wgyr oedd hen enw Biwmares, ysgrifennodd Samuel Lewis, ac ymhell cyn castell Edward fe’i cyfrifid yn un o dri phrif borthladd Ynys Prydain.[[cite:bm-lewis-beaumaris]] Croesodd y Rhufeiniaid y Fenai gyntaf yn 61 OC, yn agos at y fan lle saif Biwmares yn ôl pob tebyg, a gadawodd Tacitus hanes y croesi.[[cite:b3a-menai-timeline]]",
        "Adrodda Lewis hefyd am frwydr a ymladdwyd gerllaw yn 818 OC, pan gipiodd Egbert o’r Sacsoniaid Gorllewinol yr ynys, ond poenodd Merfyn Frych ef nes i’r Saeson, gyda gaeaf caled, ei rhoi i fyny.[[cite:bm-lewis-beaumaris]]",
        "## Codi’r castell",
        "Cododd y castell ar gyflymder mawr ac am gost fawr. Dywed tri llythyr o Chwefror 1296 wrth y Trysorlys fod y gwaith wedi costio £250 yr wythnos drwy’r gaeaf: roedd pedwar cant o seiri maen wrth eu gwaith, rhai’n naddu ac eraill yn gosod y cerrig, gyda mil o weithwyr llai medrus, dau gant o gertwyr, deg ar hugain o ofaint a seiri coed, 160 o gertiau a wagenni a deg ar hugain o gychod yn dod â’r cerrig.[[cite:g75-morris-beaumaris]] Safai’r muriau eisoes 20 i 28 troedfedd o uchder, a gallai llong o ddeugain tunnell, yn llawn llwyth, hwylio ar lanw uchel hyd at y porth mwyaf.[[cite:g75-morris-beaumaris]]",
        "O Benmon y daeth y garreg, grut a chalchfaen, llwyd tywyll ond mor amrywiol nes edrych fel gwaith sieciau, ac erbyn 1298 roedd y castell wedi costio dros £7,000.[[cite:bm-guide]]",
        "Y llywodraethwr cyntaf oedd Syr William Pickmore o Gasgwyn. Er hynny ni orffennwyd y gwaith yn llwyr: ni chwblhawyd y neuadd fawr yn y ward fewnol, rhan fewnol y porthdy deheuol na lloriau uchaf y tyrau i gyd, er i’r porthdy gogleddol gael ei godi’n uwch ac i’r ffos gael ei dyfnhau rhwng tua 1306 a 1313.[[cite:bm-guide]]",
        "## Ceidwaid y castell",
        "Dros y canrifoedd daliodd gwŷr Môn y castell hefyd. Rhoddodd Rhisiart II ei geidwadaeth am oes i Ronw ab Tudur.[[cite:bm-lewis-beaumaris]] Yn y Rhyfel Cartref gwnaeth sêl Thomas Bulkeley o Baron Hill Gastell Biwmares yn ‘dŵr cadarn’ i’r brenin, ac ar 14 Mehefin 1646 llofnodwyd telerau yno i’w ildio, a’r bobl yn ddigon call i ddod i delerau cyn eu gorfodi gan y cleddyf.[[cite:bm-phillips-1]] Wedi’r Adferiad daeth yr Is-iarll Bulkeley yn gwnstabl, a daliodd ei deulu’r swydd hyd farw’r Is-iarll olaf yn 1822.[[cite:bm-lewis-beaumaris]]",
        "Mae’r dref yn cofio gŵr ffydd hefyd. Daethpwyd â Syr William Davies, offeiriad o Groes-yn-Eirias yng Ngholwyn, i Fiwmares, a rhoddodd ei fywyd yno dros ei ffydd ar 27 Gorffennaf 1593; codwyd capel er cof amdano yn y dref yn 1909, a galwodd Gwilym Pue ef yn ‘Syr William, seren ei wlad’.[[cite:g75-dwb-wdavies]]",
        "## Eisteddfod 1832",
        "Ym mlynyddoedd y dref ymdrochi cafodd y castell ddefnydd newydd. Yn Awst 1832 cynhaliwyd cynulliad o feirdd, eisteddfod frenhinol, yn ei ward fewnol dan nawdd Syr Richard Bulkeley; daeth y rhan fwyaf o fonedd y siroedd cyfagos, a chafodd yr anrhydedd o bresenoldeb y Dywysoges Victoria a Duges Caint, a arhosai gerllaw yr haf hwnnw.[[cite:g75-lewis-beaumaris-1832]] Felly atseiniodd y muriau a godwyd i ddal Môn i frenin o Sais â barddoniaeth y Cymry, ychydig filltiroedd o Lan-faes lle cofir Siwan.[[cite:g75-lewis-beaumaris-1832,g23-cadw-beaumaris-church]]",
    ],
)

# ================================================================ Senghenydd
ADD["event:Senghenydd"] = dict(
    en=[
        "## Brought Out Alive",
        "Even in the worst hours there were men brought back. The rescuers found the shackler Ernest Moss alive behind some empty trams near the Lancaster Pit, and by the early hours of the Wednesday eighteen men had been rescued alive.[[cite:t3c-nmrs-senghenydd]] On 16 October the rescue worker William John, aged thirty-one, was killed by a falling stone while he was handing timber forward; eleven bodies were left in the mine under falls, bringing the toll to 440.[[cite:t3c-nmrs-senghenydd]]",
        "Those lives were won by hard and steady work. The colliery had its own trained rescue brigade, and breathing apparatus was brought from the rescue station at Porth; on the Wednesday a committee of mining engineers was formed to direct the work, and the rescuers went in shifts of six hours, clearing the debris and pushing forward against the fire.[[cite:f20b-nmrs-1913]]",
        "## The Law and the Inquiry",
        "The inquiry that followed found that the Coal Mines Act of 1911 had been broken.[[cite:g22-mw-enquiry]] Besides the fine on the manager, the owners were fined £10, with £5.25 in costs.[[cite:g22-mw-enquiry]] The safety measures recommended after the explosion of 1901 had never been carried out.[[cite:g22-wo-oneill]]",
        "The inquiry was led by R. A. S. Redmayne, the Chief Inspector of Mines; it sat for almost a month and filled two large volumes of evidence. He judged that the explosion most likely began in the Mafeking Incline, where heavy falls had let out a great volume of gas, lit perhaps by sparks from the electric signalling or by rocks brought down in the fall.[[cite:f20b-nmrs-1913]] He praised the manager’s conduct during the rescue, and the coroner, David Rees, opened the inquest on 5 January 1914.[[cite:f20b-nmrs-1913]]",
        "## A Fund for the Families",
        "The families left behind needed help for years to come. In January 1914 delegates from the colliery disaster relief funds, the Senghenydd Relief Fund among them, met at the Mansion House in London under the Lord Mayor, and agreed on a plan for a national fund to help the families of men killed in mining disasters.[[cite:g72-llaislafur-1914]]",
        "## The Bells of the Coalfield",
        "Senghenydd was the worst of many. Down the years the bells tolled for mining villages from Ferndale, where 178 men and boys died in 1867, to Cilfynydd, where 290 died in 1894, and in later times for the 45 who died at Six Bells in 1960 and the 31 at the Cambrian Colliery, Clydach Vale, in 1965.[[cite:t3e-wo-oneill]] About 6,000 men were killed in pit accidents in Wales from the late 1800s, yet the great disasters made up only 17 per cent of all the deaths in the mines.[[cite:t3e-bbc-aberfan]]",
        "The year of Senghenydd was also the peak of the coalfield, with 56 million tons of coal and 232,800 men at work.[[cite:ic-agor-time]] The Universal itself closed on Friday 30 March 1928, and its 2,500 workers and officials were given one day’s notice.[[cite:g22-wo-oneill]]",
        "Today a six-mile heritage trail runs around Senghenydd and Abertridwr. In the churchyard of Saint Ilan lie many of the miners killed in 1901 and 1913, and from the hill can be seen the ‘Four Terraces’ of Senghenydd, where it is said every home lost someone in the explosion.[[cite:g22-aber-trail]] They are remembered now, with every mining disaster of Wales, in the national garden that stands at the head of the valley.[[cite:g09-cadw-senghenydd]]",
    ],
    cy=[
        "## Eu dwyn allan yn fyw",
        "Hyd yn oed yn yr oriau gwaethaf daethpwyd â dynion yn ôl. Cafodd yr achubwyr y siaclwr Ernest Moss yn fyw y tu ôl i rai tramiau gwag ger Pwll Lancaster, ac erbyn oriau mân y bore Mercher roedd deunaw o ddynion wedi’u hachub yn fyw.[[cite:t3c-nmrs-senghenydd]] Ar 16 Hydref lladdwyd yr achubwr William John, un ar ddeg ar hugain oed, gan garreg yn syrthio wrth iddo estyn coed ymlaen; gadawyd un ar ddeg o gyrff yn y pwll dan gwympiadau, gan ddwyn y cyfanswm i 440.[[cite:t3c-nmrs-senghenydd]]",
        "Enillwyd y bywydau hynny drwy waith caled a chyson. Roedd gan y lofa ei brigâd achub hyfforddedig ei hun, a daethpwyd ag offer anadlu o’r orsaf achub yn y Porth; ar y dydd Mercher ffurfiwyd pwyllgor o beirianwyr mwyngloddio i gyfarwyddo’r gwaith, ac âi’r achubwyr i mewn mewn sifftiau chwe awr, gan glirio’r rwbel a gwthio ymlaen yn erbyn y tân.[[cite:f20b-nmrs-1913]]",
        "## Y gyfraith a’r ymchwiliad",
        "Canfu’r ymchwiliad a ddilynodd fod Deddf y Pyllau Glo 1911 wedi’i thorri.[[cite:g22-mw-enquiry]] Yn ogystal â dirwy’r rheolwr, dirwywyd y perchnogion £10, gyda £5.25 o gostau.[[cite:g22-mw-enquiry]] Ni weithredwyd erioed y mesurau diogelwch a argymhellwyd wedi ffrwydrad 1901.[[cite:g22-wo-oneill]]",
        "Arweiniwyd yr ymchwiliad gan R. A. S. Redmayne, Prif Arolygydd y Pyllau; eisteddodd am bron fis a llenwi dwy gyfrol fawr o dystiolaeth. Barnodd mai yn y Mafeking Incline y dechreuodd y ffrwydrad yn fwyaf tebyg, lle roedd cwympiadau trwm wedi gollwng llawer iawn o nwy, wedi’i gynnau efallai gan wreichion o’r signalau trydan neu gan gerrig a ddaeth i lawr yn y cwymp.[[cite:f20b-nmrs-1913]] Canmolodd ymddygiad y rheolwr yn ystod yr achub, ac agorodd y crwner, David Rees, y cwest ar 5 Ionawr 1914.[[cite:f20b-nmrs-1913]]",
        "## Cronfa i’r teuluoedd",
        "Roedd angen help ar y teuluoedd a adawyd ar ôl am flynyddoedd. Yn Ionawr 1914 cyfarfu cynrychiolwyr cronfeydd cymorth trychinebau glofaol, Cronfa Gymorth Senghennydd yn eu plith, yn y Mansion House yn Llundain dan yr Arglwydd Faer, a chytuno ar gynllun am gronfa genedlaethol i helpu teuluoedd dynion a laddwyd mewn trychinebau glofaol.[[cite:g72-llaislafur-1914]]",
        "## Clychau’r maes glo",
        "Senghennydd oedd y gwaethaf o lawer. Dros y blynyddoedd canodd y clychau dros bentrefi glofaol o’r Glynrhedynog, lle bu farw 178 o ddynion a bechgyn yn 1867, i Gilfynydd, lle bu farw 290 o ddynion a bechgyn ar 23 Mehefin 1894, ac yn fwy diweddar dros y 45 a fu farw yn Six Bells yn 1960 a’r 31 yng Nglofa’r Cambrian, Cwm Clydach, yn 1965.[[cite:t3e-wo-oneill]] Lladdwyd tua 6,000 o ddynion mewn damweiniau yn y pyllau yng Nghymru o ddiwedd yr 1800au, ac eto dim ond 17 y cant o’r holl farwolaethau yn y pyllau oedd y trychinebau mawr.[[cite:t3e-bbc-aberfan]]",
        "Blwyddyn Senghennydd oedd anterth y maes glo hefyd, gyda 56 miliwn tunnell o lo a 232,800 o ddynion wrth eu gwaith.[[cite:ic-agor-time]] Caeodd y Universal ei hun ddydd Gwener 30 Mawrth 1928, a chafodd ei 2,500 o weithwyr a swyddogion ddiwrnod o rybudd.[[cite:g22-wo-oneill]]",
        "Heddiw mae llwybr treftadaeth chwe milltir o amgylch Senghennydd ac Abertridwr. Ym mynwent Sant Ilan gorwedd llawer o’r glowyr a laddwyd yn 1901 ac 1913, ac o’r bryn gellir gweld ‘Pedair Teras’ Senghennydd, lle dywedir i bob cartref golli rhywun yn y ffrwydrad.[[cite:g22-aber-trail]] Fe’u cofir heddiw, gyda phob trychineb glofaol yng Nghymru, yn yr ardd genedlaethol sy’n sefyll ym mhen y cwm.[[cite:g09-cadw-senghenydd]]",
    ],
)
