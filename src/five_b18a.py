"""Five-minute top-ups, batch b18a (Ifan, 23 November 2026: every page at least a 5-minute read)."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_NMW = ("Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein")
_HANS = ("Hansard, House of Commons, UK Parliament", "Hansard, Tŷ’r Cyffredin, Senedd y Deyrnas Unedig")

# ================================================================ thomas-jones-pencerrig
_c("f18a-ads-radnor", ("Archaeology Data Service", "Archaeology Data Service"), "Conservation Data from ‘View in Radnorshire’ by Thomas Jones, 2002–2014 (archive released November 2026)",
   ("Archaeology Data Service, Collections History 2026", "Archaeology Data Service, Hanes y Casgliadau 2026"),
   ("High-resolution images and textual documentation of Thomas Jones’s ‘View in Radnorshire’, from a conservation and restoration project by Amgueddfa Cymru – National Museum Wales, 2002–2014; before its loan the painting also had a full condition assessment.",
    "Lluniau manwl a dogfennau ar ‘View in Radnorshire’ gan Thomas Jones, o brosiect cadwraeth ac adfer gan Amgueddfa Cymru, 2002–2014; cyn ei fenthyg cafodd y llun hefyd asesiad llawn o’i gyflwr."),
   "https://archaeologydataservice.ac.uk/archive/collectionsHistory.xhtml")
_c("f18a-nmw-radnor", ("Museum Wales", "Amgueddfa Cymru"), "Thomas Jones, A view in Radnorshire (NMW A 86)", _NMW,
   ("As early as 1772 Jones was painting oil sketches outdoors around his home in Radnorshire, a revolutionary technique "
    "when almost all oil painting was done indoors from studies; this sketch of broken clouds dappling the fields with sun "
    "probably dates from 1776, the year he left for Italy; such private studies, free of painting to please the public, let "
    "him respond to nature directly and by instinct.",
    "Mor gynnar â 1772 roedd Jones yn peintio brasluniau olew yn yr awyr agored o gwmpas ei gartref yn Sir Faesyfed, dull "
    "chwyldroadol pan wneid bron pob peintio olew dan do o astudiaethau; mae’n debyg fod y braslun hwn o gymylau toredig a’r "
    "haul yn britho’r caeau yn dyddio o 1776, y flwyddyn yr aeth i’r Eidal; gadawai astudiaethau preifat o’r fath iddo ymateb "
    "i natur yn uniongyrchol ac o reddf."),
   "https://museum.wales/collections/online/object/ed630e34-4028-3378-8645-2e5da2ef2c60/")
_c("f18a-nmw-wye", ("Museum Wales", "Amgueddfa Cymru"), "Thomas Jones, View on the Wye (NMW A 24960)", _NMW,
   ("A small oil sketch of figures in boats on the Wye under a cloud-filled sky; Jones was drawn to the Wye before Gilpin’s "
    "Observations on the River Wye (1782) made it a Picturesque hot-spot, painted it several times and later paid homage to "
    "it in his poem Petraeia (1795); probably painted in 1772 while visiting Pencerrig before he went to Italy, one of his "
    "earliest known paintings of the river, and probably a composite view; discovered and researched by Miles Wynn Cato, its "
    "date and attribution confirmed by Greg Smith, co-editor of the 2003 Thomas Jones catalogue; bought in 2020 with the "
    "Alan Thomas bequest.",
    "Braslun olew bach o ffigurau mewn cychod ar afon Gwy dan awyr llawn cymylau; denwyd Jones at Wy cyn i Observations on the "
    "River Wye gan Gilpin (1782) ei gwneud yn fan poblogaidd y Pictiwrésg, peintiodd hi sawl gwaith a thalu teyrnged iddi’n "
    "ddiweddarach yn ei gerdd Petraeia (1795); peintiwyd yn 1772 mae’n debyg, ar ymweliad â Phencerrig cyn mynd i’r Eidal, un "
    "o’i luniau cynharaf hysbys o’r afon, a golygfa gyfansawdd mae’n debyg; darganfuwyd ac ymchwiliwyd gan Miles Wynn Cato, a "
    "chadarnhawyd ei ddyddiad a’i briodoli gan Greg Smith, cyd-olygydd catalog Thomas Jones 2003; prynwyd yn 2020 gyda "
    "chymynrodd Alan Thomas."),
   "https://museum.wales/collections/online/object/c6441fb4-1dbc-3d56-a2c4-c8163378892a/")

ADD["person:thomas-jones-pencerrig"] = dict(
    en=[
        "## The Harper Behind The Bard",
        "The poem behind his best-known picture had itself been stirred by Welsh music. In May 1757 the blind harper John "
        "Parry came to Cambridge, and Thomas Gray wrote to a friend that Parry had ‘scratch’d out such ravishing blind Harmony, "
        "such tunes of a thousand year old’ that the whole learned body was set dancing. It was Parry, Gray said, who ‘put "
        "Odikle in motion again’, and with the letter he sent the new stanzas of his ode, The Bard, which ends with the bard "
        "plunging from the mountain’s height into the roaring tide.[[cite:g61-gray-parry]]",
        "Parry, blind from birth, is known as the father of modern harpists. He was harpist to George III and to Sir Watkin "
        "Williams Wynn of Wynnstay, he published three collections of traditional Welsh airs, and he was an early member of "
        "the Society of Cymmrodorion. His son William, a pupil of Joshua Reynolds, painted his portrait, and the National "
        "Museum keeps it, with William’s pencil drawing of his father at the harp.[[cite:g61-nmw-parry]]",
        "When Thomas Jones painted the scene in 1774, he set behind the bard a circle of standing stones, to show how ancient "
        "the order of bards was: they were held in high regard and thought to descend from the druids. The Museum bought the "
        "painting in 1965.[[cite:g61-nmw-bard]]",
        "## Wild Wales and the Sublime",
        "The Bard belongs to the wild Wales that his master had taught Britain to see. Richard Wilson of Montgomeryshire, often "
        "called the father of British landscape, first trained as a portrait painter, and he was the first major artist to "
        "make pictures of Wales that went beyond an exact record of the place.[[cite:g61-nmw-wilson]]",
        "Wilson painted Llyn-y-Cau on Cader Idris, a rugged, uncultivated scene of the kind that the new taste for the sublime "
        "had taught people to admire, where before it would have seemed raw and disorderly. He was one of the first to bring "
        "the rules of landscape painting to such scenery, and he was a great influence on later artists, among them "
        "Turner.[[cite:f10b-tate-llyncau]] His pupil carried that lesson home to Radnorshire, and there he went a step further "
        "than his master.",
        "## Painting in the Open Air",
        "As early as 1772 Thomas Jones was painting small oil sketches out of doors around his home in Radnorshire. By the "
        "standards of the day this was revolutionary, for almost all oil painting was then done indoors, from "
        "studies.[[cite:f18a-nmw-radnor]]",
        "In A View in Radnorshire, which probably dates from 1776, the year he left for Italy, he follows the lines of broken "
        "cloud as the sun flashes across the fields. These were private studies, not pictures made to please the public, and "
        "they let him answer nature directly and by instinct.[[cite:f18a-nmw-radnor]]",
        "The little sketch has been cared for as the treasure it is. Between 2002 and 2014 the conservators of Amgueddfa Cymru "
        "examined and restored it, and gave it a full check of its condition before it went out on loan. In November 2026 the "
        "Archaeology Data Service published the records of that work, with high-resolution images, so that anyone can now "
        "study how a Radnorshire squire’s son painted the clouds over his home in the open air, at a time when almost every "
        "painter still worked indoors, and how his work has been kept safe since." "[[cite:f18a-ads-radnor]]",
        "## Down the River Wye",
        "The river below his home drew him too. In a small oil sketch, figures in boats sail down the Wye under a sky full of "
        "cloud. Jones may have painted it in 1772, while visiting Pencerrig before he went to Italy, which would make it one of "
        "his earliest known paintings of the river; it is probably made up of parts of different places rather than one single "
        "view.[[cite:f18a-nmw-wye]]",
        "Jones loved the Wye before it became the fashion. Only in 1782 did William Gilpin publish his Observations on the River "
        "Wye, calling it an example of the Picturesque, ‘the kind of beauty which is agreeable in a picture’, and soon the "
        "valley was full of tourists. Jones painted the river several times, and late in life he paid homage to it in a poem, "
        "Petraeia, of 1795.[[cite:f18a-nmw-wye]]",
        "The sketch was found and researched by Miles Wynn Cato, and Greg Smith, co-editor of the 2003 catalogue of Jones’s "
        "work, confirmed its probable date and that it is by his hand. The National Museum bought it in 2020 with the Alan "
        "Thomas bequest, and so one of the first views that the boy of Radnorshire painted of his own river now hangs in the "
        "nation’s collection beside The Bard.[[cite:f18a-nmw-wye]]",
    ],
    cy=[
        "## Y telynor y tu ôl i’r Bardd",
        "Roedd y gerdd y tu ôl i’w lun enwocaf wedi’i deffro gan gerddoriaeth Gymreig. Ym Mai 1757 daeth y telynor dall John "
        "Parry i Gaergrawnt, ac ysgrifennodd Thomas Gray at gyfaill fod Parry wedi ‘scratch’d out such ravishing blind Harmony, "
        "such tunes of a thousand year old’ nes bod y gymdeithas ddysgedig i gyd yn dawnsio. Parry, meddai Gray, a ‘put Odikle "
        "in motion again’, a chyda’r llythyr anfonodd benillion newydd ei awdl, The Bard, sy’n gorffen â’r bardd yn plymio o "
        "uchder y mynydd i’r llif rhuadwy.[[cite:g61-gray-parry]]",
        "Mae Parry, a oedd yn ddall o’i eni, yn cael ei gofio fel tad telynorion modern. Bu’n delynor i Siôr III ac i Syr Watkin "
        "Williams Wynn o Wynnstay, cyhoeddodd dri chasgliad o alawon Cymreig traddodiadol, ac roedd yn un o aelodau cynnar "
        "Cymdeithas y Cymmrodorion. Peintiodd ei fab William, disgybl i Joshua Reynolds, ei bortread, ac mae’r Amgueddfa "
        "Genedlaethol yn ei gadw, gyda llun pensil William o’i dad wrth y delyn.[[cite:g61-nmw-parry]]",
        "Pan beintiodd Thomas Jones yr olygfa yn 1774, gosododd gylch o feini hirion y tu ôl i’r bardd, i ddangos mor hynafol "
        "oedd urdd y beirdd: roedd parch mawr iddynt, a chredid eu bod yn disgyn o’r derwyddon. Prynodd yr Amgueddfa’r llun yn "
        "1965.[[cite:g61-nmw-bard]]",
        "## Cymru wyllt a’r aruchel",
        "Mae’r Bardd yn perthyn i’r Gymru wyllt yr oedd ei athro wedi dysgu Prydain i’w gweld. Hyfforddodd Richard Wilson o "
        "Sir Drefaldwyn, a elwir yn aml yn dad tirlun Prydain, fel peintiwr portreadau i ddechrau, ac ef oedd yr artist mawr "
        "cyntaf i wneud lluniau o Gymru a âi y tu hwnt i gofnod manwl o’r lle.[[cite:g61-nmw-wilson]]",
        "Peintiodd Wilson Lyn y Cau ar Gadair Idris, golygfa arw, ddiwyll o’r math yr oedd y chwaeth newydd am yr aruchel wedi "
        "dysgu pobl i’w hedmygu, lle cyn hynny byddai wedi ymddangos yn amrwd ac yn anhrefnus. Roedd ymhlith y cyntaf i ddwyn "
        "rheolau peintio tirlun at y fath olygfeydd, a bu’n ddylanwad mawr ar artistiaid diweddarach, Turner yn eu "
        "plith.[[cite:f10b-tate-llyncau]] Aeth ei ddisgybl â’r wers honno adref i Sir Faesyfed, ac yno aeth gam ymhellach na’i "
        "athro.",
        "## Peintio yn yr awyr agored",
        "Mor gynnar â 1772 roedd Thomas Jones yn peintio brasluniau olew bach yn yr awyr agored o gwmpas ei gartref yn Sir "
        "Faesyfed. Yn ôl safonau’r oes roedd hyn yn chwyldroadol, oherwydd gwneid bron pob peintio olew bryd hynny dan do, o "
        "astudiaethau.[[cite:f18a-nmw-radnor]]",
        "Yn A View in Radnorshire, sy’n dyddio o 1776 mae’n debyg, y flwyddyn yr aeth i’r Eidal, mae’n dilyn llinellau’r "
        "cymylau toredig wrth i’r haul fflachio dros y caeau. Astudiaethau preifat oedd y rhain, nid lluniau i blesio’r cyhoedd, "
        "ac roeddent yn gadael iddo ymateb i natur yn uniongyrchol ac o reddf.[[cite:f18a-nmw-radnor]]",
        "Cafodd y braslun bach ofal fel y trysor ydyw. Rhwng 2002 a 2014 bu cadwraethwyr Amgueddfa Cymru yn ei archwilio a’i "
        "adfer, a rhoi archwiliad llawn i’w gyflwr cyn iddo fynd allan ar fenthyg. Ym mis Tachwedd 2026 cyhoeddodd y "
        "Archaeology Data Service gofnodion y gwaith hwnnw, gyda lluniau manwl, fel y gall unrhyw un bellach astudio sut y "
        "peintiodd mab sgweier o Sir Faesyfed y cymylau dros ei gartref yn yr awyr agored, mewn oes pan weithiai bron pob "
        "arlunydd dan do, a sut y cadwyd ei waith yn ddiogel ers hynny." "[[cite:f18a-ads-radnor]]",
        "## I lawr afon Gwy",
        "Denwyd ef hefyd gan yr afon islaw ei gartref. Mewn braslun olew bach, mae ffigurau mewn cychod yn hwylio i lawr afon "
        "Gwy dan awyr llawn cymylau. Efallai i Jones ei beintio yn 1772, ar ymweliad â Phencerrig cyn iddo fynd i’r Eidal, a "
        "byddai hynny’n ei wneud yn un o’i luniau cynharaf hysbys o’r afon; mae’n debyg ei fod wedi’i lunio o rannau o "
        "wahanol leoedd yn hytrach nag un olygfa.[[cite:f18a-nmw-wye]]",
        "Roedd Jones yn caru Gwy cyn iddi ddod yn ffasiwn. Dim ond yn 1782 y cyhoeddodd William Gilpin ei Observations on the "
        "River Wye, gan ei galw’n enghraifft o’r Pictiwrésg, ‘the kind of beauty which is agreeable in a picture’, ac yn fuan "
        "roedd y dyffryn yn llawn ymwelwyr. Peintiodd Jones yr afon sawl gwaith, ac yn hwyr yn ei oes talodd deyrnged iddi "
        "mewn cerdd, Petraeia, yn 1795.[[cite:f18a-nmw-wye]]",
        "Darganfuwyd y braslun ac ymchwiliwyd iddo gan Miles Wynn Cato, a chadarnhaodd Greg Smith, cyd-olygydd catalog 2003 o "
        "waith Jones, ei ddyddiad tebygol a’i fod o’i law. Prynodd yr Amgueddfa Genedlaethol ef yn 2020 gyda chymynrodd Alan "
        "Thomas, ac felly mae un o’r golygfeydd cyntaf a beintiodd bachgen Sir Faesyfed o’i afon ei hun bellach yng "
        "nghasgliad y genedl ochr yn ochr â’r Bardd.[[cite:f18a-nmw-wye]]",
    ],
)

# ================================================================ meilyr-brydydd
ADD["person:meilyr-brydydd"] = dict(
    en=[
        "## The King He Served",
        "The king whose elegy Meilyr sang had lived one of the most remarkable lives of any Welsh ruler. Gruffudd ap Cynan was "
        "born in Dublin in 1054 or 1055 and fostered at Swords. His father Cynan had found refuge in the Danish kingdom of "
        "Dublin and married Ragnhildr, a granddaughter of King Sitric of the Silken Beard. No one of his house had ruled north "
        "Wales since his grandfather Iago ab Idwal was killed in 1039.[[cite:bk3-lloyd-gruffudd]]",
        "In 1081 he landed at Porth Clais in Dyfed, joined forces with Rhys ap Tewdwr, and at Mynydd Carn Trahaearn was slain "
        "and Gruffudd became king of Gwynedd again: the battle that the third poem put to Meilyr’s name remembers. Later he was "
        "taken by the Normans at Rhug near Corwen and held prisoner at Chester, but he was free by 1094. From 1099 he ruled "
        "Anglesey, and in time all Gwynedd above the Conwy. He died blind in 1137 and was buried at Bangor.[[cite:k3-gcynan-dwb]]",
        "Gruffudd is the only Welsh prince of the Middle Ages whose biography has come down to us. It was written in the reign "
        "of his son Owain, near enough to his own time to be a valuable record, and the historian J. E. Lloyd used its evidence "
        "without hesitation.[[cite:bk3-lloyd-gruffudd]] Its oldest copy in Welsh, Peniarth MS 17, of the second half of the "
        "thirteenth century, is in the National Library of Wales.[[cite:nlw-pen17]]",
        "## The Son Who Sang On",
        "As Meilyr had sung to Gruffudd, so his son sang to Gruffudd’s sons. Gwalchmai ap Meilyr was singing before 1132. He "
        "sang to Owain Gwynedd and his brothers, to Owain’s sons Dafydd and Rhodri, and to Madog ap Maredudd of Powys. One of "
        "his odes to Owain tells of his campaigns of 1136 to 1138 in Ceredigion and Pembroke, and another of the battle of Tal "
        "Moelfre in 1157.[[cite:g04-dwb-gwalchmai]]",
        "Gwalchmai named his father proudly in a poem to Owain: ‘Arddwyrews fy nhad [e]i fraisg frenhindad’, my father sang "
        "the praises of his powerful royal father.[[cite:d1p-gwalchmai-dwb,g2a-dwb-gwalchmai]] His Gorhoffedd, a blend of "
        "nature poetry, love poetry and boast, is one of the masterpieces of Welsh poetry of its century, and the Record of "
        "Caernarvon links Gwalchmai and his sons with Trewalchmai on Anglesey.[[cite:g04-dwb-gwalchmai]]",
        "## Found in a Wardrobe",
        "The poems of the family were saved for us by one great book. The Hendregadredd Manuscript is the earliest witness of "
        "the poems of the Gogynfeirdd. It was probably copied at Strata Florida after 1282, and a poem added about 1330 may be "
        "in Dafydd ap Gwilym’s own hand.[[cite:t3e-nlw-hendregadredd]] One main scribe began it, and nearly forty other hands "
        "added to it into the middle of the fourteenth century.[[cite:lt-nlw-hendre]]",
        "For centuries it was lost to scholars. It came to light in a wardrobe at Hendregadredd near Cricieth, and its "
        "discovery in 1910 changed the study of medieval Welsh poetry. The Davies sisters of Gregynog bought it for the "
        "National Library at auction in 1923.[[cite:t3e-nlw-hendregadredd]]",
        "## Owain Myfyr and the Myvyrian",
        "Long before that discovery, a London Welshman had already put Meilyr’s poems into print. Owen Jones, Owain Myfyr, was "
        "born at Llanfihangel Glyn Myfyr in Denbighshire in 1741, went to London as a skinner’s apprentice, and grew rich in "
        "the trade. With Robin Ddu o Fôn he founded the Gwyneddigion Society, and for over twenty years he was its guiding "
        "force.[[cite:pv-myfyr-dwb]]",
        "In 1801 came two large volumes of The Myvyrian Archaiology of Wales, with the work of the Cynfeirdd, the Gogynfeirdd "
        "and the Bruts, and a third followed in 1807. Owain Myfyr spent thousands of pounds of his own on the poets and "
        "writers of Wales, and he is ranked among the chief benefactors of Welsh scholarship.[[cite:pv-myfyr-dwb]] Through his "
        "generosity the voice first heard in the hall at Aberffraw, the first of the Poets of the Princes, could be read again "
        "all over Wales.",
    ],
    cy=[
        "## Y brenin a wasanaethodd",
        "Roedd y brenin y canodd Meilyr ei farwnad wedi byw un o fywydau mwyaf rhyfeddol unrhyw un o reolwyr Cymru. Ganed "
        "Gruffudd ap Cynan yn Nulyn yn 1054 neu 1055, a’i fagu yn Swords. Roedd ei dad Cynan wedi cael lloches yn nheyrnas "
        "Ddanaidd Dulyn ac wedi priodi Ragnhildr, wyres i’r Brenin Sitric Farf Sidan. Nid oedd neb o’i dylwyth wedi rheoli "
        "gogledd Cymru ers lladd ei daid Iago ab Idwal yn 1039.[[cite:bk3-lloyd-gruffudd]]",
        "Yn 1081 glaniodd ym Mhorth Clais yn Nyfed, ymunodd â Rhys ap Tewdwr, ac ym Mynydd Carn lladdwyd Trahaearn a daeth "
        "Gruffudd yn frenin Gwynedd eto: y frwydr a gofir gan y drydedd gerdd a roddir i Feilyr. Yn ddiweddarach daliwyd ef gan "
        "y Normaniaid yn y Rhug ger Corwen a’i gadw’n garcharor yng Nghaer, ond roedd yn rhydd erbyn 1094. O 1099 bu’n rheoli "
        "Môn, ac ymhen amser Wynedd gyfan uwch Conwy. Bu farw’n ddall yn 1137 a’i gladdu ym Mangor.[[cite:k3-gcynan-dwb]]",
        "Gruffudd yw’r unig dywysog Cymreig o’r Oesoedd Canol y mae ei fuchedd wedi dod i lawr atom. Fe’i hysgrifennwyd yn "
        "nheyrnasiad ei fab Owain, yn ddigon agos at ei amser ei hun i fod yn gofnod gwerthfawr, a defnyddiodd yr hanesydd J. "
        "E. Lloyd ei dystiolaeth heb oedi.[[cite:bk3-lloyd-gruffudd]] Mae ei gopi Cymraeg hynaf, Llawysgrif Peniarth 17, o ail "
        "hanner y drydedd ganrif ar ddeg, yn Llyfrgell Genedlaethol Cymru.[[cite:nlw-pen17]]",
        "## Y mab a ganodd ymlaen",
        "Fel y canodd Meilyr i Ruffudd, felly y canodd ei fab i feibion Gruffudd. Roedd Gwalchmai ap Meilyr yn canu cyn 1132. "
        "Canodd i Owain Gwynedd a’i frodyr, i Ddafydd a Rhodri, meibion Owain, ac i Fadog ap Maredudd o Bowys. Mae un o’i "
        "awdlau i Owain yn sôn am ei ymgyrchoedd yng Ngheredigion a Phenfro rhwng 1136 a 1138, ac un arall am frwydr Tal "
        "Moelfre yn 1157.[[cite:g04-dwb-gwalchmai]]",
        "Enwodd Gwalchmai ei dad yn falch mewn cerdd i Owain: ‘Arddwyrews fy nhad [e]i fraisg frenhindad’, sef i’w dad ganu "
        "mawl i dad brenhinol nerthol Owain.[[cite:d1p-gwalchmai-dwb,g2a-dwb-gwalchmai]] Mae ei Orhoffedd, cyfuniad o ganu "
        "natur, canu serch ac ymffrost, yn un o gampweithiau barddoniaeth Gymraeg ei ganrif, ac mae Cofnod Caernarfon yn cysylltu "
        "Gwalchmai a’i feibion â Threwalchmai ym Môn.[[cite:g04-dwb-gwalchmai]]",
        "## Ei chael mewn cwpwrdd dillad",
        "Un llyfr mawr a achubodd gerddi’r teulu i ni. Llawysgrif Hendregadredd yw’r tyst cynharaf i gerddi’r Gogynfeirdd. Mae’n "
        "debyg iddi gael ei chopïo yn Ystrad Fflur ar ôl 1282, ac efallai fod cerdd a ychwanegwyd tua 1330 yn llaw Dafydd ap "
        "Gwilym ei hun.[[cite:t3e-nlw-hendregadredd]] Dechreuwyd hi gan un prif gopïydd, ac ychwanegodd bron i ddeugain llaw "
        "arall ati hyd ganol y bedwaredd ganrif ar ddeg.[[cite:lt-nlw-hendre]]",
        "Am ganrifoedd roedd ar goll i ysgolheigion. Daeth i’r golwg mewn cwpwrdd dillad yn Hendregadredd ger Cricieth, a "
        "newidiodd ei darganfod yn 1910 astudiaeth barddoniaeth Gymraeg yr Oesoedd Canol. Prynodd chwiorydd Davies Gregynog hi "
        "i’r Llyfrgell Genedlaethol mewn arwerthiant yn 1923.[[cite:t3e-nlw-hendregadredd]]",
        "## Owain Myfyr a’r Myvyrian",
        "Ymhell cyn y darganfyddiad hwnnw, roedd Cymro yn Llundain eisoes wedi rhoi cerddi Meilyr mewn print. Ganed Owen Jones, "
        "Owain Myfyr, yn Llanfihangel Glyn Myfyr yn Sir Ddinbych yn 1741, aeth i Lundain yn brentis i grwynwr, a daeth yn "
        "gyfoethog yn y grefft. Gyda Robin Ddu o Fôn sefydlodd Gymdeithas y Gwyneddigion, ac am dros ugain mlynedd ef oedd ei "
        "grym arweiniol.[[cite:pv-myfyr-dwb]]",
        "Yn 1801 daeth dwy gyfrol fawr The Myvyrian Archaiology of Wales, gyda gwaith y Cynfeirdd, y Gogynfeirdd a’r Brutiau, a "
        "dilynodd trydedd yn 1807. Gwariodd Owain Myfyr filoedd o bunnoedd o’i boced ei hun ar feirdd a llenorion Cymru, ac fe’i "
        "rhestrir ymhlith prif noddwyr ysgolheictod Cymraeg.[[cite:pv-myfyr-dwb]] Drwy ei haelioni gellid darllen eto ledled "
        "Cymru y llais a glywyd gyntaf yn y neuadd yn Aberffraw, y cyntaf o Feirdd y Tywysogion.",
    ],
)

# ================================================================ dafydd-wigley
_c("f18a-hans-wigley-maiden", ("Hansard", "Hansard"), "Economic Situation, 18 March 1974 (maiden speech of Mr Dafydd Wigley)",
   _HANS,
   ("In his maiden speech Wigley praised his predecessor Goronwy Roberts, MP for Caernarvon for over 28 years, and named "
    "Sir Goronwy Owen and David Lloyd George among earlier members; the seat had moved from Liberal through Labour to Plaid "
    "Cymru in less than a generation; its three main centres were Caernarvon, Pwllheli and Porthmadog, with Eryri and a coast "
    "including Criccieth, Abersoch, Aberdaron and Nefyn; over 85 per cent spoke Welsh; slate had been the main industry; "
    "school leavers had to leave to find work; unemployment was two to three times the UK average; he quoted Professor Edward "
    "Nevin that the Welsh economy drifted ‘because the boat has no engine, and the navigator has no map’, drew on his ten "
    "years in industry as a financial controller, called for a Welsh economic plan and development authority, and called an "
    "elected assembly ‘a start, a step in the right direction’; he spoke of ‘a new young generation which will not stand "
    "idly by, spectators at their own funeral’.",
    "Yn ei araith forwynol canmolodd Wigley ei ragflaenydd Goronwy Roberts, AS Caernarfon am dros 28 mlynedd, ac enwi Syr "
    "Goronwy Owen a David Lloyd George ymhlith aelodau cynharach; roedd y sedd wedi symud o’r Rhyddfrydwyr drwy Lafur i Blaid "
    "Cymru mewn llai na chenhedlaeth; ei thair prif ganolfan oedd Caernarfon, Pwllheli a Phorthmadog, gydag Eryri ac arfordir "
    "yn cynnwys Cricieth, Abersoch, Aberdaron a Nefyn; roedd dros 85 y cant yn siarad Cymraeg; llechi fu’r prif ddiwydiant; "
    "roedd rhaid i bobl ifanc adael i gael gwaith; roedd diweithdra ddwy i dair gwaith cyfartaledd y DU; dyfynnodd yr Athro "
    "Edward Nevin fod economi Cymru’n drifftio ‘because the boat has no engine, and the navigator has no map’, tynnodd ar ei "
    "ddeng mlynedd mewn diwydiant fel rheolwr ariannol, galwodd am gynllun economaidd ac awdurdod datblygu i Gymru, a galw "
    "cynulliad etholedig yn ‘a start, a step in the right direction’; soniodd am ‘a new young generation which will not stand "
    "idly by, spectators at their own funeral’."),
   "https://api.parliament.uk/historic-hansard/commons/1974/mar/18/economic-situation")

ADD["person:dafydd-wigley"] = dict(
    en=[
        "## A Maiden Speech for Caernarfon",
        "Those three causes, the quarries, the language and Tryweryn, rang through the first speech he made in the Commons, on "
        "18 March 1974. He began by praising the man he followed, Goronwy Roberts, member for Caernarfon for over twenty-eight "
        "years, and he named Sir Goronwy Owen and David Lloyd George among those who had held the seat before. In less than "
        "one generation, he said, it had moved from Liberal, through Labour, to Plaid Cymru.[[cite:f18a-hans-wigley-maiden]]",
        "He painted his constituency for the House: three main centres, Caernarfon, Pwllheli and Porthmadog; the mountains of "
        "Eryri, and a coast that ran by Criccieth, Abersoch, Aberdaron and Nefyn. Over 85 per cent of the people spoke "
        "Cymraeg, and it was the language of the home, the market and business. Slate had been the main industry until "
        "recently, and its decline had left hard times behind it.[[cite:f18a-hans-wigley-maiden]]",
        "Generation after generation of school leavers, he said, had had to leave the area to look for work, and unemployment "
        "stood at two to three times the United Kingdom average. He quoted the economist Edward Nevin, that the Welsh economy "
        "was drifting not because the crew were asleep, ‘but because the boat has no engine, and the navigator has no map’. "
        "Drawing on his ten years in industry as a financial controller, he called for a Welsh economic plan and a Welsh "
        "development authority.[[cite:f18a-hans-wigley-maiden]]",
        "An elected assembly for Wales, he told the House, was ‘a start, a step in the right direction’. He ended with the "
        "young people of Wales: ‘a new young generation which will not stand idly by, spectators at their own "
        "funeral’.[[cite:f18a-hans-wigley-maiden]]",
        "## Questions for the Cob",
        "From that first speech on, the everyday needs of his constituents filled his questions. In July 1976 he asked the "
        "Secretary of State for Wales by what law Tremadog Estates were allowed to charge tolls on motor vehicles crossing the "
        "Cob at Porthmadog on the A487, and the minister, Barry Jones, said the matter was being looked at.[[cite:g41-hansard-cob-1976]]",
        "More than twenty years later he was still watching over the same road: in December 1998 Peter Hain told him that the "
        "Welsh Office was talking with the Rebecca Trust, which owned the walls on either side of the Cob.[[cite:g41-hansard-cob-1998]] "
        "His last recorded words in the Commons came on 11 May 2001.[[cite:g58-hansard-wigley]]",
        "## The Slate That Roofed the World",
        "The slate whose decline he had mourned in 1974 became, in the end, his proudest work for his own corner of Wales. By "
        "the 1890s the Welsh slate industry had employed about 17,000 workers and produced nearly 500,000 tonnes a year; in "
        "1830 half the buildings of New York had Welsh slate roofs, and it covers Westminster Hall in London, the Royal "
        "Exhibition Building in Melbourne and Copenhagen City Hall.[[cite:tx-slt-museum]]",
        "For over five years Lord Wigley chaired the Wales Slate Partnership Steering Group. When the slate landscape became "
        "the fourth World Heritage Site in Wales, he said: “Partners have worked tirelessly over more than a decade to reach "
        "this important milestone.”[[cite:tx-slt-museum]] He spoke to the World Heritage Committee from the National Slate "
        "Museum at Llanberis, and called it a source of great pride for the communities of north Wales and a celebration of "
        "what they had given the world.[[cite:g13-bbc-slatewhs]] So the quarries that had first brought a young man of "
        "Bontnewydd into politics were honoured, decades later, by the whole world.",
    ],
    cy=[
        "## Araith forwynol dros Gaernarfon",
        "Roedd y tri achos hynny, y chwareli, yr iaith a Thryweryn, yn atseinio drwy’r araith gyntaf a wnaeth yn Nhŷ’r "
        "Cyffredin, ar 18 Mawrth 1974. Dechreuodd drwy ganmol y gŵr a ddilynai, Goronwy Roberts, aelod Caernarfon am dros wyth "
        "mlynedd ar hugain, ac enwodd Syr Goronwy Owen a David Lloyd George ymhlith y rhai a fu’n dal y sedd o’i flaen. Mewn "
        "llai nag un genhedlaeth, meddai, roedd wedi symud o’r Rhyddfrydwyr, drwy Lafur, i Blaid Cymru.[[cite:f18a-hans-wigley-maiden]]",
        "Disgrifiodd ei etholaeth i’r Tŷ: tair prif ganolfan, Caernarfon, Pwllheli a Phorthmadog; mynyddoedd Eryri, ac arfordir "
        "heibio i Gricieth, Abersoch, Aberdaron a Nefyn. Roedd dros 85 y cant o’r bobl yn siarad Cymraeg, a hi oedd iaith y "
        "cartref, y farchnad a busnes. Llechi fu’r prif ddiwydiant tan yn ddiweddar, ac roedd ei ddirywiad wedi gadael "
        "amseroedd caled ar ei ôl.[[cite:f18a-hans-wigley-maiden]]",
        "Roedd cenhedlaeth ar ôl cenhedlaeth o bobl ifanc, meddai, wedi gorfod gadael yr ardal i chwilio am waith, ac roedd "
        "diweithdra ddwy i dair gwaith cyfartaledd y Deyrnas Unedig. Dyfynnodd yr economegydd Edward Nevin, fod economi Cymru’n "
        "drifftio nid am fod y criw’n cysgu, ‘but because the boat has no engine, and the navigator has no map’. Gan dynnu ar "
        "ei ddeng mlynedd mewn diwydiant fel rheolwr ariannol, galwodd am gynllun economaidd i Gymru ac awdurdod datblygu "
        "Cymreig.[[cite:f18a-hans-wigley-maiden]]",
        "Roedd cynulliad etholedig i Gymru, meddai wrth y Tŷ, yn ‘a start, a step in the right direction’. Gorffennodd gydag "
        "ieuenctid Cymru: ‘a new young generation which will not stand idly by, spectators at their own "
        "funeral’.[[cite:f18a-hans-wigley-maiden]]",
        "## Cwestiynau am y Cob",
        "O’r araith gyntaf honno ymlaen, anghenion beunyddiol ei etholwyr oedd yn llenwi ei gwestiynau. Yng Ngorffennaf 1976 "
        "gofynnodd i Ysgrifennydd Gwladol Cymru dan ba gyfraith y câi Ystad Tremadog godi tollau ar gerbydau modur a groesai’r "
        "Cob ym Mhorthmadog ar yr A487, a dywedodd y gweinidog, Barry Jones, fod y mater yn cael ei ystyried.[[cite:g41-hansard-cob-1976]]",
        "Dros ugain mlynedd yn ddiweddarach roedd yn dal i wylio’r un ffordd: yn Rhagfyr 1998 dywedodd Peter Hain wrtho fod y "
        "Swyddfa Gymreig yn trafod gydag Ymddiriedolaeth Rebecca, a oedd yn berchen ar y waliau bob ochr i’r Cob.[[cite:g41-hansard-cob-1998]] "
        "Daeth ei eiriau olaf a gofnodwyd yn Nhŷ’r Cyffredin ar 11 Mai 2001.[[cite:g58-hansard-wigley]]",
        "## Y llechi a doeodd y byd",
        "Daeth y llechi y bu’n galaru am eu dirywiad yn 1974, yn y diwedd, yn waith balchaf iddo dros ei gornel ei hun o Gymru. "
        "Erbyn y 1890au roedd diwydiant llechi Cymru wedi cyflogi tua 17,000 o weithwyr a chynhyrchu bron i 500,000 tunnell y "
        "flwyddyn; yn 1830 roedd gan hanner adeiladau Efrog Newydd doeau o lechi Cymru, ac maent ar Neuadd San Steffan yn "
        "Llundain, Adeilad yr Arddangosfa Frenhinol ym Melbourne a Neuadd y Ddinas yng Nghopenhagen.[[cite:tx-slt-museum]]",
        "Am dros bum mlynedd bu’r Arglwydd Wigley’n cadeirio Grŵp Llywio Partneriaeth Llechi Cymru. Pan ddaeth tirwedd y llechi "
        "yn bedwerydd Safle Treftadaeth y Byd yng Nghymru, meddai: “Partners have worked tirelessly over more than a decade to "
        "reach this important milestone.”[[cite:tx-slt-museum]] Siaradodd â Phwyllgor Treftadaeth y Byd o’r Amgueddfa Lechi "
        "Genedlaethol yn Llanberis, a’i alw’n destun balchder mawr i gymunedau gogledd Cymru ac yn ddathliad o’r hyn a roesant "
        "i’r byd.[[cite:g13-bbc-slatewhs]] Felly anrhydeddwyd y chwareli a dynnodd ŵr ifanc o’r Bontnewydd i wleidyddiaeth "
        "gyntaf, ddegawdau’n ddiweddarach, gan y byd i gyd.",
    ],
)

# ================================================================ ken-follett
_c("f18a-follett-giants", ("Follett, Fall of Giants", "Follett, Fall of Giants"), "Fall of Giants (The Century Trilogy, book one)",
   ("Ken Follett, Macmillan, 2010", "Ken Follett, Macmillan, 2010"),
   ("The first book of a trilogy, on the First World War and the Russian Revolution, published worldwide on 28 September "
    "2010; it opens: ‘On the day King George V was crowned at Westminster Abbey in London, Billy Williams went down the pit "
    "in Aberowen, South Wales’, the thirteen-year-old’s first day underground.",
    "Llyfr cyntaf trioleg, am y Rhyfel Byd Cyntaf a Chwyldro Rwsia, a gyhoeddwyd ledled y byd ar 28 Medi 2010; mae’n agor: "
    "‘On the day King George V was crowned at Westminster Abbey in London, Billy Williams went down the pit in Aberowen, "
    "South Wales’, diwrnod cyntaf y bachgen tair ar ddeg oed dan ddaear."),
   "https://www.abebooks.com/9781611763423/Fall-Giants-Century-Trilogy-Follett-1611763428/plp")

ADD["person:ken-follett"] = dict(
    en=[
        "## Cathedral Builders of His Own Country",
        "The cathedral of Kingsbridge was an English one, but the age it belongs to was a great age of building in Wales too, "
        "and in Ken’s own city. At Llandaff, where there had been a Christian church since at least the sixth century, Bishop "
        "Urban, a Welshman, brought the remains of Saint Dyfrig from Bardsey about 1120, and the present cathedral dates from "
        "that time.[[cite:g80-llandaff-history]] Urban set out to rebuild on a far greater scale in 1120, and the first "
        "building was complete about 1170.[[cite:g04-cadw-llandaf]]",
        "Like a churchman in a Follett novel, Urban fought hard for his church. He had been consecrated at Canterbury on 11 "
        "August 1107, and he struggled with the bishops of St Davids and Hereford over the bounds of their dioceses until the "
        "day of his death. He took the case to Rome in person in 1128 and 1129, and died at Pisa in the autumn of 1133, on "
        "his third journey there.[[cite:g07-lloyd-urban]]",
        "At the far end of the south, St Davids Cathedral was rising in the same century. It is substantially the work of "
        "Bishop Peter de Leia, built between 1180 and 1220, and it is one of the earliest British examples of a combined "
        "triforium and clerestory. Its builders knew disaster as well as triumph, for the central tower fell in 1220, and "
        "the choir and transepts had to be rebuilt by 1250.[[cite:g11-cadw-stdavids]]",
        "## Llandaff Through the Ages",
        "Llandaff went on growing long after Urban. Henry of Abergavenny built the early Gothic west front and the nave, the "
        "Chapter House was added by the middle of the thirteenth century, and William de Braose, bishop until 1287, built the "
        "Lady Chapel.[[cite:g80-llandaff-history]] The Victorian restoration begun in the 1840s by John Prichard and John "
        "Pollard Seddon ended with the new south-west tower, the Prichard Tower, in 1867–69.[[cite:g80-llandaff-history]]",
        "Then, on 2 January 1941, a German parachute mine fell on the south side, and Llandaff became the most damaged "
        "cathedral of the Second World War after Coventry. George Pace restored it, and Queen Elizabeth II came to the "
        "service in 1960. So the city where Ken was born has its own story of a cathedral built, lost and raised again, of "
        "the kind he made famous.[[cite:g80-llandaff-history]]",
        "## Aberowen and the Coalfield",
        "When Ken came to write his history of the twentieth century, he began it in a Welsh pit village. The first book of "
        "his Century Trilogy, Fall of Giants, on the First World War and the Russian Revolution, was published worldwide in "
        "September 2010. It opens: ‘On the day King George V was crowned at Westminster Abbey in London, Billy Williams went "
        "down the pit in Aberowen, South Wales.’[[cite:f18a-follett-giants]]",
        "Aberowen is a town of the novel, but the coalfield around it was real, and at its height. In 1913 the South Wales "
        "coalfield reached its peak of production: 56 million tons, raised by 232,800 men.[[cite:ic-agor-time]] Before "
        "the First World War Welsh coal was in unprecedented demand, most of it to fuel the battleships of the Royal "
        "Navy.[[cite:g09-aber-universal]]",
        "It was dangerous work. At ten past eight on the morning of 14 October 1913, as the 950 men of the day shift began "
        "work at the Universal Colliery, Senghenydd, a huge explosion tore through the workings; by 20 October the toll had "
        "reached 440, one of them a rescuer, the worst disaster in the history of the British coalfields.[[cite:g09-mw-senghenydd]] "
        "The coal that made Ken’s Cardiff the greatest coal port in the world was won at that cost, and the man who began "
        "his working life on the Echo gave the miners of the coalfield the opening pages of his story of the century.",
    ],
    cy=[
        "## Adeiladwyr eglwysi cadeiriol ei wlad ei hun",
        "Un Seisnig oedd eglwys gadeiriol Kingsbridge, ond roedd yr oes y perthyn iddi yn oes fawr o adeiladu yng Nghymru "
        "hefyd, ac yn ninas Ken ei hun. Yn Llandaf, lle bu eglwys Gristnogol ers y chweched ganrif o leiaf, daeth yr Esgob "
        "Urban, Cymro, ag olion Sant Dyfrig o Enlli tua 1120, ac mae’r eglwys gadeiriol bresennol yn dyddio o’r adeg "
        "honno.[[cite:g80-llandaff-history]] Aeth Urban ati i ailadeiladu ar raddfa lawer mwy yn 1120, ac roedd yr adeilad "
        "cyntaf wedi’i orffen tua 1170.[[cite:g04-cadw-llandaf]]",
        "Fel gŵr eglwysig mewn nofel gan Follett, ymladdodd Urban yn galed dros ei eglwys. Cysegrwyd ef yng Nghaergaint ar 11 "
        "Awst 1107, a bu’n ymryson ag esgobion Tyddewi a Henffordd ynghylch ffiniau eu hesgobaethau hyd ddydd ei farw. Aeth "
        "â’r achos i Rufain ei hun yn 1128 a 1129, a bu farw yn Pisa yn hydref 1133, ar ei drydedd daith yno.[[cite:g07-lloyd-urban]]",
        "Ym mhen pellaf y de, roedd Eglwys Gadeiriol Tyddewi’n codi yn yr un ganrif. Gwaith yr Esgob Peter de Leia ydyw gan "
        "mwyaf, a adeiladwyd rhwng 1180 a 1220, ac mae’n un o’r enghreifftiau Prydeinig cynharaf o drifforiwm a chlerestori "
        "ynghyd. Gwyddai ei hadeiladwyr am drychineb yn ogystal â buddugoliaeth, oherwydd syrthiodd y tŵr canol yn 1220, a "
        "bu rhaid ailadeiladu’r gangell a’r croesfeydd erbyn 1250.[[cite:g11-cadw-stdavids]]",
        "## Llandaf drwy’r oesoedd",
        "Daliodd Llandaf i dyfu ymhell ar ôl Urban. Adeiladodd Henry o’r Fenni y ffrynt gorllewinol Gothig cynnar a chorff yr "
        "eglwys, ychwanegwyd y Cabidyldy erbyn canol y drydedd ganrif ar ddeg, ac adeiladodd William de Braose, esgob hyd "
        "1287, Gapel Mair.[[cite:g80-llandaff-history]] Daeth yr adferiad Fictoraidd a ddechreuwyd yn y 1840au gan John "
        "Prichard a John Pollard Seddon i ben gyda’r tŵr de-orllewinol newydd, Tŵr Prichard, yn 1867–69.[[cite:g80-llandaff-history]]",
        "Yna, ar 2 Ionawr 1941, syrthiodd ffrwydryn parasiwt Almaenig ar yr ochr ddeheuol, a daeth Llandaf yr eglwys "
        "gadeiriol a ddifrodwyd fwyaf yn yr Ail Ryfel Byd ar ôl Coventry. Adferwyd hi gan George Pace, a daeth y Frenhines "
        "Elizabeth II i’r gwasanaeth yn 1960. Felly mae gan y ddinas lle ganed Ken ei stori ei hun am eglwys gadeiriol a "
        "adeiladwyd, a gollwyd ac a godwyd eto, o’r math a wnaeth ef yn enwog.[[cite:g80-llandaff-history]]",
        "## Aberowen a’r maes glo",
        "Pan ddaeth Ken i ysgrifennu ei hanes o’r ugeinfed ganrif, dechreuodd mewn pentref glofaol yng Nghymru. Cyhoeddwyd "
        "llyfr cyntaf ei Century Trilogy, Fall of Giants, am y Rhyfel Byd Cyntaf a Chwyldro Rwsia, ledled y byd ym Medi 2010. "
        "Mae’n agor: ‘On the day King George V was crowned at Westminster Abbey in London, Billy Williams went down the pit in "
        "Aberowen, South Wales.’[[cite:f18a-follett-giants]]",
        "Tref yn y nofel yw Aberowen, ond roedd y maes glo o’i chwmpas yn real, ac ar ei anterth. Yn 1913 cyrhaeddodd maes glo "
        "de Cymru ei uchafbwynt o ran cynnyrch: 56 miliwn tunnell, wedi’u codi gan 232,800 o ddynion.[[cite:ic-agor-time]] Cyn y "
        "Rhyfel Byd Cyntaf roedd galw digynsail am lo Cymru, y rhan fwyaf ohono i yrru llongau rhyfel y Llynges "
        "Frenhinol.[[cite:g09-aber-universal]]",
        "Roedd yn waith peryglus. Am ddeng munud wedi wyth fore 14 Hydref 1913, wrth i 950 o ddynion y shifft ddydd ddechrau "
        "gweithio yng Nglofa’r Universal, Senghennydd, rhwygodd ffrwydrad anferth drwy’r gweithfeydd; erbyn 20 Hydref roedd y "
        "doll wedi cyrraedd 440, un ohonynt yn achubwr, y drychineb waethaf yn hanes meysydd glo Prydain.[[cite:g09-mw-senghenydd]] "
        "Ar y gost honno yr enillwyd y glo a wnaeth Gaerdydd Ken yn borthladd glo mwyaf y byd, a rhoddodd y gŵr a "
        "ddechreuodd ei yrfa ar yr Echo dudalennau agoriadol ei stori am y ganrif i lowyr y maes glo.",
    ],
)

# ================================================================ taron-egerton
ADD["person:taron-egerton"] = dict(
    en=[
        "## The Village of the Long Name",
        "Before Aberystwyth, Taron’s home for ten years was the Anglesey village of Llanfairpwllgwyngyll, where he lived from "
        "the age of two until he was twelve.[[cite:g68-bbc-tege-home]] Samuel Lewis explained its name in 1849: it comes "
        "from the church of St Mary and from Pwllgwyngyll, for the village stands nearly opposite the whirlpool made by the "
        "Swelly rocks in the Menai, Pwll Ceris, which he called the Scylla and Charybdis of Welsh mariners.[[cite:g23-lewis-llanfairpwll]]",
        "The village is famous across the world for the longer form of its name. With 58 letters it is the longest place-name "
        "in Europe, and it means ‘the church of St Mary in the hollow of the white hazel near the rapid whirlpool and the "
        "church of St Tysilio near a red cave’; in the Middle Ages the place was simply Pwllgwyngyll.[[cite:t3a-dailypost-llanfairpg]] "
        "The scholar Sir John Morris-Jones said that a clever local tailor made up the long name for the railway station in "
        "1869 to bring visitors to the village, though he never revealed the tailor’s name.[[cite:fin3-dp-llanfair]]",
        "Sir John knew the village well, for his family had moved there in 1868, when he was a small boy, and in 1897 he "
        "married Mary Hughes of Siglan, Llanfair-pwll. He became professor of Welsh at Bangor and was knighted in "
        "1918, and his versions of thirty-eight poems of Heine made the lyric the chief form of Welsh poets for many "
        "years.[[cite:pm-jmj-dwb]]",
        "## Church, Column and Quarry",
        "In Lewis’s day the parish had 617 people. They worked partly on the land and partly in large quarries of a good, "
        "compact schist, shipped from a roomy wharf on the Menai.[[cite:t3a-lewis-llanfairpwll]] A tall column on a crag "
        "honoured Henry William, Marquess of Anglesey, for his deeds in Spain and at Waterloo, and the church, with its round "
        "apse, was unlike any other on Anglesey; its chancel was thought to be older than the Norman conquest.[[cite:g23-lewis-llanfairpwll]]",
        "Outside St Mary’s Church stands a memorial to those who died building the Britannia Bridge across the strait, with "
        "the names of two men who died in its rebuilding in the 1970s. The bridge workers lived close by, on both sides of "
        "the water, in a community known as Britannia Bridge, where couples married and children were born.[[cite:tm5-hp-builders]]",
        "## The First Women’s Institute",
        "The village gave Britain one of its best-loved movements. In June 1915 Mrs Madge Watt spoke in Bangor on the work of "
        "the Women’s Institutes in Canada, at the invitation of Colonel Stapleton Cotton, who then arranged the first meeting "
        "at Llanfairpwll. On 16 September 1915 the women there resolved to form a Women’s Institute, the first in the United "
        "Kingdom.[[cite:f10a-pcw-wi]]",
        "They met in the summerhouse at the Graig, where they went on meeting for their first five years. Wounded soldiers "
        "came to the first meeting and a harp was played, and the first official meeting, on 25 September, talked of "
        "preserving fruit and vegetables, at a time when food had to be grown to feed the nation. From Anglesey the movement "
        "spread across the whole country.[[cite:f10a-pcw-wi]] The branch is still the oldest in Britain.[[cite:llanfair-coflein]]",
        "It was in this village, going to primary school on the island, that the boy who grew up to play Elton John first "
        "lived among the choirs and songs of Wales.[[cite:g68-bbc-tege-rocket]]",
    ],
    cy=[
        "## Pentref yr enw hir",
        "Cyn Aberystwyth, cartref Taron am ddeng mlynedd oedd pentref Llanfairpwllgwyngyll ym Môn, lle bu’n byw o ddwyflwydd "
        "oed nes ei fod yn ddeuddeg.[[cite:g68-bbc-tege-home]] Esboniodd Samuel Lewis ei enw yn 1849: daw o eglwys y Santes "
        "Fair ac o Bwllgwyngyll, oherwydd saif y pentref bron gyferbyn â’r trobwll a wneir gan greigiau’r Swelly yn y Fenai, "
        "Pwll Ceris, a alwai ef yn Scylla a Charybdis morwyr Cymru.[[cite:g23-lewis-llanfairpwll]]",
        "Mae’r pentref yn enwog drwy’r byd am ffurf hwy ei enw. Gyda 58 o lythrennau dyma’r enw lle hiraf yn Ewrop, ac mae’n "
        "golygu ‘eglwys y Santes Fair yn y pant cyll gwyn ger y trobwll chwyrn ac eglwys Sant Tysilio ger yr ogof goch’; yn yr "
        "Oesoedd Canol Pwllgwyngyll yn unig oedd y lle.[[cite:t3a-dailypost-llanfairpg]] Dywedodd yr ysgolhaig Syr John "
        "Morris-Jones mai teiliwr lleol clyfar a luniodd yr enw hir i’r orsaf reilffordd yn 1869 i ddenu ymwelwyr i’r pentref, "
        "er na ddatgelodd erioed enw’r teiliwr.[[cite:fin3-dp-llanfair]]",
        "Roedd Syr John yn adnabod y pentref yn dda, oherwydd symudodd ei deulu yno yn 1868, pan oedd yn fachgen bach, ac yn "
        "1897 priododd Mary Hughes o Siglan, Llanfair-pwll. Daeth yn athro Cymraeg ym Mangor a chafodd ei urddo’n farchog yn "
        "1918, a gwnaeth ei fersiynau o ddeunaw ar hugain o gerddi Heine y delyneg yn brif ffurf beirdd Cymru am flynyddoedd "
        "lawer.[[cite:pm-jmj-dwb]]",
        "## Eglwys, colofn a chwarel",
        "Yn nyddiau Lewis roedd 617 o bobl yn y plwyf. Gweithient yn rhannol ar y tir ac yn rhannol mewn chwareli mawr o "
        "sgist dda, gryno, a gludid o lanfa eang ar y Fenai.[[cite:t3a-lewis-llanfairpwll]] Roedd colofn uchel ar graig yn "
        "anrhydeddu Henry William, Ardalydd Môn, am ei gampau yn Sbaen ac yn Waterloo, ac roedd yr eglwys, gyda’i hapse crwn, "
        "yn wahanol i bob un arall ym Môn; credid bod ei changell yn hŷn na’r goncwest Normanaidd.[[cite:g23-lewis-llanfairpwll]]",
        "Y tu allan i Eglwys y Santes Fair saif cofeb i’r rhai a fu farw’n adeiladu Pont Britannia dros y culfor, gydag enwau "
        "dau ddyn a fu farw wrth ei hailadeiladu yn y 1970au. Roedd gweithwyr y bont yn byw gerllaw, bob ochr i’r dŵr, mewn "
        "cymuned a elwid Britannia Bridge, lle priododd cyplau a ganed plant.[[cite:tm5-hp-builders]]",
        "## Sefydliad y Merched cyntaf",
        "Rhoddodd y pentref un o’i fudiadau mwyaf annwyl i Brydain. Ym Mehefin 1915 siaradodd Mrs Madge Watt ym Mangor am "
        "waith Sefydliadau’r Merched yng Nghanada, ar wahoddiad y Cyrnol Stapleton Cotton, a drefnodd wedyn y cyfarfod cyntaf "
        "yn Llanfairpwll. Ar 16 Medi 1915 penderfynodd y merched yno ffurfio Sefydliad y Merched, y cyntaf yn y Deyrnas "
        "Unedig.[[cite:f10a-pcw-wi]]",
        "Roeddent yn cyfarfod yn y tŷ haf yn y Graig, lle buont yn cyfarfod am eu pum mlynedd cyntaf. Daeth milwyr clwyfedig "
        "i’r cyfarfod cyntaf a chwaraewyd y delyn, a bu’r cyfarfod swyddogol cyntaf, ar 25 Medi, yn trafod cadw ffrwythau a "
        "llysiau, ar adeg pan oedd rhaid tyfu bwyd i fwydo’r genedl. O Fôn lledodd y mudiad drwy’r wlad i gyd.[[cite:f10a-pcw-wi]] "
        "Y gangen yw’r hynaf ym Mhrydain o hyd.[[cite:llanfair-coflein]]",
        "Yn y pentref hwn, wrth fynd i’r ysgol gynradd ar yr ynys, y bu’r bachgen a dyfodd i chwarae Elton John yn byw gyntaf "
        "ymhlith corau a chaneuon Cymru.[[cite:g68-bbc-tege-rocket]]",
    ],
)

# ================================================================ porthcawl
_c("f18a-lewis-newton", ("Lewis 1849", "Lewis 1849"), "Newton-Nottage and Nottage, in A Topographical Dictionary of Wales (1849)",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("Newton-Nottage parish, 4½ miles WSW of Bridgend, 792 people, 325 of them in Newton; the sea had encroached and much "
    "land once good sheep pasture within living memory was covered with sand; ironstone on Newton Down, lead-ore and "
    "manganese in the limestone; the Llynvi railway began at Porthcawl harbour and ran by Nottage, Cornelly and Pyle to "
    "Cefn Cribwr and up the Llynfi to Blaen-Llynvi, seventeen miles, and an act had lately passed to make it a locomotive "
    "line; the decayed bathing village of Newton was improving, Sir J. Guest having bought the property and begun new "
    "houses; the church of St John the Baptist has a massive square tower and a pulpit of one solid stone carved with the "
    "Scourging; a new day school finished in 1848; traces of the Julia Strata Maritima on Newton Down; near the church a well, "
    "noticed by Camden, full at low water and empty at high; Nottage township had 467 people, and at Ty Mawr, restored by "
    "Mr Knight of Neath, Ann Boleyn is said to have lived for a short time.",
    "Plwyf Drenewydd yn Notais, 4½ milltir i’r gorllewin-de-orllewin o Ben-y-bont, 792 o bobl, 325 ohonynt yn y Drenewydd; "
    "roedd y môr wedi llyncu tir, a llawer o dir a fu’n borfa dda i ddefaid o fewn cof wedi’i gladdu dan dywod; mwyn haearn "
    "ar Fro’r Drenewydd, mwyn plwm a manganîs yn y garreg galch; cychwynnai rheilffordd Llynfi yn harbwr Porthcawl a rhedeg "
    "heibio i Notais, Corneli a’r Pîl i Gefn Cribwr ac i fyny’r Llynfi i Flaen Llynfi, dwy filltir ar bymtheg, ac roedd deddf "
    "newydd ei phasio i’w gwneud yn rheilffordd locomotifau; roedd pentref ymdrochi dirywiedig y Drenewydd yn gwella, Syr J. "
    "Guest wedi prynu’r eiddo a dechrau codi tai newydd; mae gan eglwys Sant Ioan Fedyddiwr dŵr sgwâr cadarn a phulpud o un "
    "garreg solet wedi’i cherfio â’r Fflangellu; ysgol ddyddiol newydd wedi’i gorffen yn 1848; olion y Julia Strata Maritima "
    "ar y Fro; ger yr eglwys ffynnon, a nodwyd gan Camden, yn llawn ar drai ac yn wag ar lanw; roedd 467 o bobl yn nhreflan "
    "Notais, ac yn Nhŷ Mawr, a adferwyd gan Mr Knight o Gastell-nedd, dywedir i Ann Boleyn fyw am gyfnod byr."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp255-271")

ADD["town:town-porthcawl"] = dict(
    en=[
        "## The Rising Seaport",
        "When the docks were still young, Samuel Lewis described Porthcawl in 1849 as a rising seaport in the parish of "
        "Newton Nottage, about five miles west-south-west of Bridgend, the natural outlet of the Llynfi valley and the other "
        "valleys of coal and ironstone. Some twenty-five years before, he wrote, scarcely any business had been done there. "
        "In 1827 a breakwater was built for the coal trade, and the tramway, made about the same time at a cost of £92,000, "
        "ran seventeen miles inland.[[cite:f11a-lewis-porthcawl]]",
        "The trade grew fast. In 1847 the port shipped 36,705 tons of pig iron and 18,340 tons of coal, and thirteen blast "
        "furnaces were at work near the line. The harbour, made by two strong arms of masonry, could hold twenty ships, and "
        "already the beach was good for bathing, with two inns and several new lodging houses.[[cite:f11a-lewis-porthcawl]]",
        "The money behind it had come from far away. In 1825 Thomas Jones and his brothers Charles and William of Abergavenny "
        "bought mineral leases cheaply from the farms of the Llynfi and took them to the City of London to find investors, "
        "so that most of the capital for the Dyffryn Llynfi and Porthcawl Railway came from the London wool trade; after "
        "Thomas died, Charles carried the work on.[[cite:t3c-maesteg200-history]]",
        "## Newton and Nottage",
        "Lewis also described the two old villages of the parish. Newton Nottage then had 792 people, 325 of them in Newton. "
        "The sea had eaten into the shore, and much land that people still living remembered as good sheep pasture was now "
        "buried under sand. Ironstone was dug on Newton Down, and lead and manganese had been found in the white "
        "limestone.[[cite:f18a-lewis-newton]]",
        "The railway, he wrote, began at Porthcawl harbour and ran by Nottage, Cornelly and Pyle to the ironworks at Cefn "
        "Cribwr, then up beside the Llynfi to Blaen-Llynfi, and an act had lately been passed to turn it from a tramroad into "
        "a line for locomotives. The old bathing village of Newton was being improved, for Sir John Guest had bought the "
        "property and begun to build new houses.[[cite:f18a-lewis-newton]]",
        "He noticed the stone pulpit of Newton church, carved with the Scourging of Christ, a new day school finished in 1848, "
        "and traces of the Roman road, the Julia Strata Maritima, on Newton Down. Near the church was a well, noticed long "
        "before by Camden, that was full at low tide and empty at high. At Nottage, a township of 467 people, stood Ty Mawr, "
        "the great house, where it was said that Anne Boleyn had lived for a short time.[[cite:f18a-lewis-newton]]",
        "## The Miners’ Town by the Sea",
        "The Pavilion that welcomed Paul Robeson’s voice in 1957 stayed a meeting place for the miners. It was at a delegate "
        "conference of the South Wales lodges at Porthcawl that the miners agreed there would be no work in the coalfield "
        "from Monday 12 March 1984. The strike stayed solid in South Wales through 1984, and early in 1985, when over half of "
        "Britain’s miners were back at work, more than 95 per cent of the South Wales men were still loyal to their union. "
        "On 3 March 1985 another delegate conference decided on the return to work.[[cite:g36-nmrs-strike]]",
        "## A School for Comedians",
        "The seaside town has also given Wales some of its best-loved entertainers. Rob Brydon, raised in Baglan near Port "
        "Talbot, first took an interest in acting at Porthcawl Comprehensive, under its drama teacher Roger "
        "Burnel.[[cite:g66-bbc-brydon-hof]] Ruth Jones was in school musicals there with him, before she went on to "
        "co-create Gavin and Stacey and Stella.[[cite:g66-bbc-rjones-did]]",
        "In 2025, for the town’s two hundredth year, she showed her friend the actor Steve Speirs round Porthcawl for BBC "
        "Cymru Wales, revisiting the places and people of her childhood and wanting to show ‘the history of this beautiful "
        "seaside oasis’.[[cite:f11a-sbn-porthcawl]] Two hundred years after the Act that brought the tramroad down to Pwll "
        "Cawl, the little port of iron and coal had become a town proud of its own story.",
    ],
    cy=[
        "## Y porthladd ar gynnydd",
        "Pan oedd y dociau’n dal yn ifanc, disgrifiodd Samuel Lewis Borthcawl yn 1849 fel porthladd ar gynnydd ym mhlwyf "
        "Drenewydd yn Notais, tua phum milltir i’r gorllewin-de-orllewin o Ben-y-bont ar Ogwr, allfa naturiol cwm Llynfi a’r "
        "cymoedd eraill o lo a mwyn haearn. Rhyw bum mlynedd ar hugain ynghynt, meddai, prin y gwnaed unrhyw fusnes yno. Yn "
        "1827 codwyd morglawdd ar gyfer y fasnach lo, ac roedd y dramffordd, a wnaed tua’r un pryd am £92,000, yn rhedeg dwy "
        "filltir ar bymtheg i’r tir.[[cite:f11a-lewis-porthcawl]]",
        "Tyfodd y fasnach yn gyflym. Yn 1847 allforiodd y porthladd 36,705 tunnell o haearn crai a 18,340 tunnell o lo, ac "
        "roedd tair ffwrnais chwyth ar ddeg yn gweithio ger y lein. Gallai’r harbwr, a wnaed gan ddwy fraich gref o waith "
        "maen, ddal ugain o longau, ac eisoes roedd y traeth yn dda i ymdrochi, gyda dwy dafarn a sawl llety newydd.[[cite:f11a-lewis-porthcawl]]",
        "O bell y daeth yr arian y tu ôl iddo. Yn 1825 prynodd Thomas Jones a’i frodyr Charles a William o’r Fenni brydlesi "
        "mwynau’n rhad gan ffermydd y Llynfi a mynd â nhw i Ddinas Llundain i chwilio am fuddsoddwyr, fel y daeth y rhan "
        "fwyaf o gyfalaf Rheilffordd Dyffryn Llynfi a Phorthcawl o fasnach wlân Llundain; wedi marw Thomas, aeth Charles â’r "
        "gwaith yn ei flaen.[[cite:t3c-maesteg200-history]]",
        "## Y Drenewydd a Notais",
        "Disgrifiodd Lewis hefyd ddau hen bentref y plwyf. Roedd gan Drenewydd yn Notais bryd hynny 792 o bobl, 325 ohonynt "
        "yn y Drenewydd. Roedd y môr wedi bwyta i mewn i’r lan, a llawer o dir a gofiai pobl a oedd yn dal yn fyw fel porfa "
        "dda i ddefaid bellach wedi’i gladdu dan dywod. Cloddid mwyn haearn ar Fro’r Drenewydd, a chafwyd plwm a manganîs yn "
        "y garreg galch wen.[[cite:f18a-lewis-newton]]",
        "Roedd y rheilffordd, meddai, yn cychwyn yn harbwr Porthcawl ac yn rhedeg heibio i Notais, Corneli a’r Pîl i’r "
        "gwaith haearn yng Nghefn Cribwr, yna i fyny ar lan y Llynfi i Flaen Llynfi, ac roedd deddf newydd ei phasio i’w "
        "throi o dramffordd yn lein i locomotifau. Roedd hen bentref ymdrochi’r Drenewydd yn cael ei wella, oherwydd roedd "
        "Syr John Guest wedi prynu’r eiddo a dechrau codi tai newydd.[[cite:f18a-lewis-newton]]",
        "Sylwodd ar bulpud carreg eglwys y Drenewydd, wedi’i gerfio â Fflangellu Crist, ysgol ddyddiol newydd a orffennwyd yn "
        "1848, ac olion y ffordd Rufeinig, y Julia Strata Maritima, ar Fro’r Drenewydd. Ger yr eglwys roedd ffynnon, a nodwyd "
        "ymhell cynt gan Camden, a oedd yn llawn ar drai ac yn wag ar benllanw. Yn Notais, treflan o 467 o bobl, safai Tŷ "
        "Mawr, lle dywedid i Anne Boleyn fyw am gyfnod byr.[[cite:f18a-lewis-newton]]",
        "## Tref y glowyr ar lan y môr",
        "Arhosodd y Pafiliwn a groesawodd lais Paul Robeson yn 1957 yn fan cyfarfod i’r glowyr. Mewn cynhadledd o gynrychiolwyr "
        "cyfrinfeydd de Cymru ym Mhorthcawl y cytunodd y glowyr na fyddai gwaith yn y maes glo o ddydd Llun 12 Mawrth 1984. "
        "Safodd y streic yn gadarn yn ne Cymru drwy 1984, ac yn gynnar yn 1985, pan oedd dros hanner glowyr Prydain yn ôl yn "
        "y gwaith, roedd dros 95 y cant o ddynion de Cymru’n dal yn ffyddlon i’w hundeb. Ar 3 Mawrth 1985 penderfynodd "
        "cynhadledd arall ddychwelyd i’r gwaith.[[cite:g36-nmrs-strike]]",
        "## Ysgol i ddigrifwyr",
        "Mae’r dref glan môr hefyd wedi rhoi rhai o’i diddanwyr mwyaf annwyl i Gymru. Dechreuodd Rob Brydon, a fagwyd ym "
        "Maglan ger Port Talbot, ymddiddori mewn actio yn Ysgol Gyfun Porthcawl, dan ei hathro drama Roger "
        "Burnel.[[cite:g66-bbc-brydon-hof]] Roedd Ruth Jones mewn sioeau cerdd ysgol yno gydag ef, cyn iddi fynd ymlaen i "
        "gyd-greu Gavin and Stacey a Stella.[[cite:g66-bbc-rjones-did]]",
        "Yn 2025, i nodi deucanmlwyddiant y dref, aeth Ruth Jones â’i ffrind yr actor Steve Speirs o amgylch Porthcawl mewn rhaglen i BBC Cymru Wales. "
        "Ailymwelodd â lleoedd ac â phobl yr oedd yn eu hadnabod yn ei phlentyndod, gan ddymuno dangos ‘the history of this beautiful seaside "
        "oasis’.[[cite:f11a-sbn-porthcawl]] Dau gan mlynedd ar ôl y Ddeddf a ddaeth â’r dramffordd i lawr i Bwll Cawl, roedd y "
        "porthladd bach haearn a glo wedi dod yn dref sy’n falch o’i stori ei hun.",
    ],
)

# ================================================================ dyfi-furnace
_c("f18a-cadw-dyfi-sam", ("Cadw", "Cadw"), "Dyfi Blast Furnace and Charcoal Store (scheduled monument CD128)",
   ("Cadw, Scheduled Monuments – Full Report", "Cadw, Henebion Cofrestredig – Adroddiad Llawn"),
   ("Built about 1755 by Vernon, Kendall and Co. for local charcoal and the water of the Afon Einion; pig iron for forges in "
    "the Midlands and nearby; the main building held the blast furnace, charging platform, bellows, water wheel and "
    "casthouse, and a separate building to the south stored iron ore and charcoal, tipped into the furnace from the charging "
    "platform on the upper floor; two bellows on the ground floor, driven by a wheel fed by a leat, gave the draught; the "
    "present wheel is later but in the same position; the water returned to the river by an underground tailrace; molten "
    "iron ran into moulds or ‘pigs’ in sand beds in the casting house, whose footings have recently been excavated; in use "
    "about 50 years, abandoned by 1810, later a sawmill; of national importance for the development of the iron industry.",
    "Codwyd tua 1755 gan Vernon, Kendall a’i Gwmni ar gyfer siarcol lleol a dŵr afon Einion; haearn crai i efeiliau "
    "Canolbarth Lloegr a’r cyffiniau; yn y prif adeilad roedd y ffwrnais chwyth, y llwyfan llwytho, y megin, yr olwyn ddŵr "
    "a’r tŷ castio, ac mewn adeilad ar wahân i’r de cedwid mwyn haearn a siarcol, a deflid i’r ffwrnais o’r llwyfan ar y "
    "llawr uchaf; rhoddai dwy fegin ar y llawr isaf, a yrrid gan olwyn a fwydid gan ffrwd, y drafft; mae’r olwyn bresennol "
    "yn ddiweddarach ond yn yr un man; dychwelai’r dŵr i’r afon drwy ffos dan ddaear; rhedai’r haearn tawdd i fowldiau neu "
    "‘pigs’ mewn gwelyau tywod yn y tŷ castio, y cloddiwyd ei sylfeini’n ddiweddar; ar waith tua 50 mlynedd, wedi’i "
    "adael erbyn 1810, melin lifio wedyn; o bwysigrwydd cenedlaethol i hanes y diwydiant haearn."),
   "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?id=2571")

ADD["place:dyfi-furnace"] = dict(
    en=[
        "## A Day in Blast",
        "The building that stands by the bridge was laid out for one purpose: to keep the fire roaring. The main building "
        "held the blast furnace itself, the charging platform, the bellows, the water wheel and the casthouse, while a "
        "separate building to the south held the stores of iron ore and charcoal.[[cite:f18a-cadw-dyfi-sam]]",
        "When the furnace was in blast, the ore and charcoal were carried from the store and tipped into the top of the "
        "furnace from the charging platform on the upper floor. Down below, two great bellows gave the draught that made the "
        "fire hot enough to smelt the iron. They were driven by the water wheel, fed by a leat that brought water from the "
        "river, and the water ran back into the Einion from the wheel pit through an underground tailrace.[[cite:f18a-cadw-dyfi-sam]]",
        "At the bottom of the furnace the molten iron ran out into moulds, called ‘pigs’, in beds of sand in the casting "
        "house. Only the footings of the casthouse walls survive, and they have lately been dug out, on the side of the "
        "building opposite the wheel; the larger arched opening beside the furnace is the door of the room that held the "
        "two bellows.[[cite:f18a-cadw-dyfi-sam]] Cadw holds the site to be of national importance for what it can show of "
        "the growth of the iron industry.[[cite:f18a-cadw-dyfi-sam]]",
        "## An Artist’s Sketch of 1804",
        "The furnace caught the eye of travellers as well as ironmasters. It appears in a sketch of 1804 by the painter P. J. "
        "de Loutherbourg, with its wheel hidden in a lean-to.[[cite:g81-cadw-dyfilisted]]",
        "That wheel was later rebuilt when the building became a sawmill, and the wooden wheel turning today is a "
        "reconstruction of it, in the same place as the wheel that once worked the bellows.[[cite:g81-cadw-dyfilisted,f18a-cadw-dyfi-sam]] "
        "Restored for Cadw in 1986, the furnace is listed at Grade II* as one of the outstanding industrial monuments of "
        "eighteenth-century Wales.[[cite:g81-cadw-dyfilisted]] Travellers still find it beside the road to Machynlleth, twelve "
        "miles north of Aberystwyth.[[cite:g81-aberorg-dyfi]]",
        "## Charcoal and Coal",
        "While the Kendalls were smelting with charcoal on the Einion, the iron trade of the north-east was taking another "
        "road. In 1753 Isaac Wilkinson leased the Bersham furnace near Wrexham, and his son John joined him. Using ironstone "
        "from Llwyn Einion and coal from Ponciau, the firm made all manner of iron goods, and munitions were made there for "
        "the government on a large scale.[[cite:mix5-dwb-wilkinson]]",
        "John Wilkinson, ‘the father of the iron trade’, patented a way of boring cannon in 1774 that also gave him a near "
        "monopoly of boring the cylinders of Boulton and Watt’s steam engines. In 1792 he bought the Brymbo Hall estate, set "
        "up blast furnaces there with the latest machinery, and sank deep for coal.[[cite:mix5-dwb-wilkinson]]",
        "The future lay with coal, and with furnaces like Brymbo’s. Dyfi, fed by the woods of the valley and the falling "
        "water of the Einion, belonged to the older world of the iron trade, and by 1810 it had gone cold.[[cite:f18a-cadw-dyfi-sam]] "
        "That is why it matters so much today: it is one of the few places left in Wales where the way iron was made before "
        "the age of coal can still be seen, whole, beside the stream that drove it.",
    ],
    cy=[
        "## Diwrnod yn chwythu",
        "Cynlluniwyd yr adeilad sy’n sefyll ger y bont at un diben: cadw’r tân i ruo. Yn y prif adeilad roedd y ffwrnais "
        "chwyth ei hun, y llwyfan llwytho, y fegin, yr olwyn ddŵr a’r tŷ castio, tra cedwid y mwyn haearn a’r siarcol mewn "
        "adeilad ar wahân i’r de.[[cite:f18a-cadw-dyfi-sam]]",
        "Pan oedd y ffwrnais yn chwythu, cludid y mwyn a’r siarcol o’r stôr a’u taflu i ben y ffwrnais o’r llwyfan llwytho ar "
        "y llawr uchaf. Islaw, rhoddai dwy fegin fawr y drafft a wnâi’r tân yn ddigon poeth i doddi’r haearn. Fe’u gyrrid gan "
        "yr olwyn ddŵr, a fwydid gan ffrwd a ddygai ddŵr o’r afon, a rhedai’r dŵr yn ôl i’r Einion o bwll yr olwyn drwy ffos "
        "dan ddaear.[[cite:f18a-cadw-dyfi-sam]]",
        "Ar waelod y ffwrnais rhedai’r haearn tawdd allan i fowldiau, a elwid yn ‘pigs’, mewn gwelyau o dywod yn y tŷ castio. "
        "Dim ond sylfeini waliau’r tŷ castio sydd wedi goroesi, a chawsant eu cloddio’n ddiweddar, ar yr ochr gyferbyn â’r "
        "olwyn; y bwa mwyaf wrth ochr y ffwrnais yw drws yr ystafell a ddaliai’r ddwy fegin.[[cite:f18a-cadw-dyfi-sam]] Mae "
        "Cadw’n ystyried y safle o bwysigrwydd cenedlaethol am yr hyn y gall ei ddangos o dwf y diwydiant haearn.[[cite:f18a-cadw-dyfi-sam]]",
        "## Braslun arlunydd o 1804",
        "Daliodd y ffwrnais lygad teithwyr yn ogystal â meistri haearn. Mae’n ymddangos mewn braslun o 1804 gan yr arlunydd "
        "P. J. de Loutherbourg, gyda’i holwyn wedi’i chuddio mewn sied bwys.[[cite:g81-cadw-dyfilisted]]",
        "Ailadeiladwyd yr olwyn honno’n ddiweddarach pan ddaeth yr adeilad yn felin lifio, ac mae’r olwyn bren sy’n troi heddiw "
        "yn atgynhyrchiad ohoni, yn yr un man â’r olwyn a fu unwaith yn gweithio’r fegin.[[cite:g81-cadw-dyfilisted,f18a-cadw-dyfi-sam]] "
        "Wedi’i hadfer i Cadw yn 1986, mae’r ffwrnais wedi’i rhestru’n Radd II* fel un o henebion diwydiannol rhagorol Cymru’r "
        "ddeunawfed ganrif.[[cite:g81-cadw-dyfilisted]] Mae teithwyr yn dal i’w chael wrth y ffordd i Fachynlleth, ddeuddeng "
        "milltir i’r gogledd o Aberystwyth.[[cite:g81-aberorg-dyfi]]",
        "## Siarcol a glo",
        "Tra oedd y Kendaliaid yn toddi â siarcol ar yr Einion, roedd diwydiant haearn y gogledd-ddwyrain yn dilyn ffordd "
        "arall. Yn 1753 cymerodd Isaac Wilkinson brydles ar ffwrnais Bersham ger Wrecsam, ac ymunodd ei fab John ag ef. Gan "
        "ddefnyddio mwyn haearn o Lwyn Einion a glo o’r Ponciau, gwnâi’r cwmni bob math o nwyddau haearn, a gwnaed arfau yno "
        "i’r llywodraeth ar raddfa fawr.[[cite:mix5-dwb-wilkinson]]",
        "Cafodd John Wilkinson, ‘tad y fasnach haearn’, batent yn 1774 ar ffordd o durio canonau a roddodd iddo hefyd bron yr "
        "unig hawl i durio silindrau peiriannau stêm Boulton a Watt. Yn 1792 prynodd ystad Neuadd Brymbo, codi ffwrneisi "
        "chwyth yno gyda’r peiriannau diweddaraf, a suddo’n ddwfn am lo.[[cite:mix5-dwb-wilkinson]]",
        "Gyda glo yr oedd y dyfodol, a chyda ffwrneisi fel rhai Brymbo. Perthynai Dyfi, a fwydid gan goedwigoedd y dyffryn a "
        "dŵr disgynnol yr Einion, i hen fyd y fasnach haearn, ac erbyn 1810 roedd wedi oeri.[[cite:f18a-cadw-dyfi-sam]] Dyna "
        "pam mae mor bwysig heddiw: mae’n un o’r ychydig leoedd sydd ar ôl yng Nghymru lle gellir gweld o hyd, yn gyfan, y "
        "ffordd y gwneid haearn cyn oes y glo, wrth ymyl y nant a’i gyrrai.",
    ],
)

# ================================================================ d-j-williams
_c("f18a-lewis-llansawel", ("Lewis 1849", "Lewis 1849"), "Llansawel, in A Topographical Dictionary of Wales (1849)",
   ("Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)",
    "Samuel Lewis, A Topographical Dictionary of Wales, 1849 (British History Online)"),
   ("Llansawel, 11 miles north of Llandeilo on the road to Lampeter, with the hamlets of Edwinsford, Genol, Glyn and Wen and "
    "982 people, on the small river Cothi and a tributary, each with a neat bridge; the land mostly enclosed and well farmed; "
    "Edwinsford, in Welsh Rhyd Odyn, seat of Sir James Hamlyn Williams, on the east bank of the Cothi with a stately avenue; "
    "the old market long given up, but four fairs a year; a polling-station; a Calvinistic Methodist chapel with a Sunday "
    "school and a church day school in the churchyard; John Thomas Philipps, tutor to William, Duke of Cumberland, and author "
    "of Latin epistles, was a native, and meant to leave £60 a year for a school for the poor children, but died before his "
    "will was signed.",
    "Llansawel, 11 milltir i’r gogledd o Landeilo ar y ffordd i Lanbedr Pont Steffan, gyda threfi Edwinsford, Genol, Glyn a "
    "Wen a 982 o bobl, ar afon fach Cothi ac un o’i llednentydd, pob un â phont dwt; y tir gan mwyaf wedi’i amgáu a’i "
    "ffermio’n dda; Edwinsford, Rhyd Odyn yn Gymraeg, plas Syr James Hamlyn Williams, ar lan ddwyreiniol y Cothi gyda rhodfa "
    "urddasol; yr hen farchnad wedi hen beidio, ond pedair ffair y flwyddyn; man pleidleisio; capel y Methodistiaid Calfinaidd "
    "gydag ysgol Sul ac ysgol ddyddiol eglwys yn y fynwent; brodor oedd John Thomas Philipps, athro William, Dug Cumberland, "
    "ac awdur llythyrau Lladin, a fwriadai adael £60 y flwyddyn i ysgol i blant tlawd, ond bu farw cyn llofnodi ei ewyllys."),
   "https://www.british-history.ac.uk/topographical-dict/wales/pp85-98")

ADD["person:d-j-williams"] = dict(
    en=[
        "## The Long Road Back to School",
        "The road from the coalface to Oxford was a long one, and he walked every step of it. In 1906 he went back to school "
        "at Stephens’ School in Llanybydder, and from 1908 to 1910 he was a pupil-teacher at Llandrillo in Edeyrnion, before "
        "going on to the Old College School in Carmarthen. After graduating at Aberystwyth he won a Meyricke Scholarship in "
        "1916 to Jesus College.[[cite:pm-djw-dwb]]",
        "At Fishguard he taught English and physical education from 1919 to 1936, and from 1937 until he retired in 1945 he "
        "taught Welsh.[[cite:pm-djw-dwb]]",
        "## The Parish of Llansawel",
        "The square mile of his stories lay in the old parish of Llansawel, where he was born. Samuel Lewis described it in "
        "1849: a parish eleven miles north of Llandeilo on the road to Lampeter, with 982 people (from the census of 1841) in the hamlets of Edwinsford, "
        "Genol, Glyn and Wen. It lay pleasantly on the little river Cothi and one of its streams, each crossed by a neat "
        "bridge, and its land was for the most part enclosed and well farmed.[[cite:f18a-lewis-llansawel]]",
        "The old market had long been given up, but four fairs were still held every year, and the parish had a chapel of the "
        "Calvinistic Methodists with its Sunday school, and a church day school in a building in the churchyard. Lewis "
        "remembered a son of the parish, John Thomas Philipps, tutor to William, Duke of Cumberland, who had meant to leave "
        "£60 a year for a school for the poor children of his home, but died before his will was signed.[[cite:f18a-lewis-llansawel]]",
        "The great house of the parish was Edwinsford, Rhyd Odyn in Cymraeg, the seat of the Williams family on the east bank "
        "of the Cothi, approached by a stately avenue of trees.[[cite:f18a-lewis-llansawel]] Its oldest part is a square block "
        "built about 1635, a Renaissance plan rare in Wales, and the family held it until they sold it in 1970, the year "
        "D. J. died.[[cite:tc10-cadw-edwinsford]]",
        "## Gwenallt’s Rhydcymerau",
        "Rhydcymerau gave Wales a second great writer at one remove. The father of the poet Gwenallt, Thomas ‘Ehedydd’ Jones, "
        "was a native of Rhydcymerau, and in 1894 he moved with his wife Mary to the Pontardawe area, where he worked first as "
        "a gardener to the Gilbertson family and soon as a pitman in one of their works.[[cite:t3c-swansea-gwenallt2,g53-swansea-gwenallt]]",
        "Gwenallt was born at Pontardawe in 1899, but he spent most of his school holidays with his family in "
        "Carmarthenshire.[[cite:g53-swansea-gwenallt]] His sense of his roots was a great part of the man, as his essay on "
        "Rhydcymerau shows.[[cite:pm-gwen-dwb]] So the same small community that D. J. Williams painted in Hen Dŷ Ffarm also "
        "shaped one of the finest poets of the industrial valleys.",
        "## Fishguard and the French",
        "The town where D. J. made his home for over forty years had its own proud place in history. On 22 February 1797 a "
        "French force of 1,400 men under William Tate landed by night at Carregwastad, three miles west of Fishguard, and the "
        "people of the district rushed into the town with whatever weapons they had. Lord Cawdor came with 600 men, and on "
        "24 February, with the townspeople watching, Tate surrendered without conditions on Goodwick Sands.[[cite:g03-wo-tate]]",
        "Jemima Nicholas, a cobbler’s wife of forty-seven, rounded up twelve French soldiers with a pitchfork and locked them "
        "in a church; she was given a pension of £5 a year for life, and her gravestone in St Mary’s churchyard calls her ‘The "
        "Welsh heroine who boldly marched to meet the French invaders’.[[cite:g03-guardian-jemima]] The Castlemartin Troop of "
        "the Pembroke Yeomanry won for it ‘Fishguard’, the only battle honour in the British Army won on home "
        "soil.[[cite:t3b-ww1-pembyeo]] It was a fitting home for a man who loved his country as fiercely as D. J. Williams.",
    ],
    cy=[
        "## Y ffordd hir yn ôl i’r ysgol",
        "Roedd y ffordd o’r talcen glo i Rydychen yn un hir, a cherddodd bob cam ohoni. Yn 1906 aeth yn ôl i’r ysgol yn Ysgol "
        "Stephens yn Llanybydder, ac o 1908 i 1910 bu’n ddisgybl-athro yn Llandrillo yn Edeirnion, cyn mynd ymlaen i Ysgol yr "
        "Hen Goleg yng Nghaerfyrddin. Wedi graddio yn Aberystwyth enillodd Ysgoloriaeth Meyricke yn 1916 i Goleg yr "
        "Iesu.[[cite:pm-djw-dwb]]",
        "Yn Abergwaun bu’n dysgu Saesneg ac addysg gorfforol o 1919 i 1936, ac o 1937 nes iddo ymddeol yn 1945 bu’n dysgu "
        "Cymraeg.[[cite:pm-djw-dwb]]",
        "## Plwyf Llansawel",
        "Yn hen blwyf Llansawel, lle cafodd ei eni, yr oedd milltir sgwâr ei straeon. Disgrifiodd Samuel Lewis ef yn 1849: "
        "plwyf un filltir ar ddeg i’r gogledd o Landeilo ar y ffordd i Lanbedr Pont Steffan, gyda 982 o bobl (yn ôl cyfrifiad 1841) yn nhrefi "
        "Edwinsford, Genol, Glyn a Wen. Gorweddai’n braf ar afon fach Cothi ac un o’i nentydd, pob un â phont dwt drosti, ac "
        "roedd ei dir gan mwyaf wedi’i amgáu a’i ffermio’n dda.[[cite:f18a-lewis-llansawel]]",
        "Roedd yr hen farchnad wedi hen beidio, ond cynhelid pedair ffair bob blwyddyn o hyd, ac roedd gan y plwyf gapel y "
        "Methodistiaid Calfinaidd gyda’i ysgol Sul, ac ysgol ddyddiol eglwys mewn adeilad yn y fynwent. Cofiodd Lewis am un o "
        "feibion y plwyf, John Thomas Philipps, athro William, Dug Cumberland, a fwriadai adael £60 y flwyddyn i ysgol i blant "
        "tlawd ei fro, ond bu farw cyn i’w ewyllys gael ei llofnodi.[[cite:f18a-lewis-llansawel]]",
        "Plasty mawr y plwyf oedd Edwinsford, Rhyd Odyn yn Gymraeg, cartref teulu Williams ar lan ddwyreiniol y Cothi, a "
        "rhodfa urddasol o goed yn arwain ato.[[cite:f18a-lewis-llansawel]] Ei ran hynaf yw bloc sgwâr a godwyd tua 1635, "
        "cynllun Dadeni prin yng Nghymru, a chadwodd y teulu ef nes ei werthu yn 1970, y flwyddyn y bu farw D. J.[[cite:tc10-cadw-edwinsford]]",
        "## Rhydcymerau Gwenallt",
        "Rhoddodd Rhydcymerau ail lenor mawr i Gymru o hirbell. Brodor o Rydcymerau oedd tad y bardd Gwenallt, Thomas "
        "‘Ehedydd’ Jones, ac yn 1894 symudodd gyda’i wraig Mary i ardal Pontardawe, lle bu’n gweithio’n gyntaf fel garddwr i "
        "deulu Gilbertson ac yn fuan fel gweithiwr yn un o’u gweithfeydd.[[cite:t3c-swansea-gwenallt2,g53-swansea-gwenallt]]",
        "Ganed Gwenallt ym Mhontardawe yn 1899, ond treuliodd y rhan fwyaf o’i wyliau ysgol gyda’i deulu yn Sir "
        "Gaerfyrddin.[[cite:g53-swansea-gwenallt]] Roedd ei ymdeimlad â’i wreiddiau yn rhan fawr o’r dyn, fel y dengys ei ysgrif "
        "ar Rydcymerau.[[cite:pm-gwen-dwb]] Felly fe luniodd yr un gymdeithas fach a beintiodd D. J. Williams yn Hen Dŷ Ffarm "
        "un o feirdd gorau’r cymoedd diwydiannol hefyd.",
        "## Abergwaun a’r Ffrancwyr",
        "Roedd gan y dref lle gwnaeth D. J. ei gartref am dros ddeugain mlynedd ei lle balch ei hun mewn hanes. Ar 22 Chwefror "
        "1797 glaniodd llu Ffrengig o 1,400 o ddynion dan William Tate liw nos yng Ngharreg Wastad, dair milltir i’r gorllewin "
        "o Abergwaun, a rhuthrodd pobl yr ardal i’r dref gyda pha arfau bynnag oedd ganddynt. Daeth yr Arglwydd Cawdor gyda 600 "
        "o ddynion, ac ar 24 Chwefror, a phobl y dref yn gwylio, ildiodd Tate yn ddiamod ar Draeth Wdig.[[cite:g03-wo-tate]]",
        "Casglodd Jemima Nicholas, gwraig crydd saith a deugain oed, ddeuddeg o filwyr Ffrengig ynghyd â phicfforch a’u cloi "
        "mewn eglwys; cafodd bensiwn o £5 y flwyddyn am oes, ac mae ei charreg fedd ym mynwent y Santes Fair yn ei galw’n ‘The "
        "Welsh heroine who boldly marched to meet the French invaders’.[[cite:g03-guardian-jemima]] Enillodd Mintai Castellmartin "
        "o Iwmyn Penfro ‘Fishguard’ iddi, yr unig anrhydedd brwydr ym Myddin Prydain a enillwyd ar dir cartref.[[cite:t3b-ww1-pembyeo]] "
        "Roedd yn gartref addas i ŵr a garai ei wlad mor angerddol â D. J. Williams.",
    ],
)

# ================================================================ tysilio
ADD["person:tysilio"] = dict(
    en=[
        "## Cynddelw’s Song of Tysilio",
        "Centuries after Tysilio, the princes of Powys still looked to him as their own saint. The great poet "
        "Cynddelw Brydydd Mawr, chief poet of Madog ap Maredudd, made his Canu Tysilio in the last years of Madog’s reign, "
        "about 1156 to 1160, probably at the king’s wish.[[cite:g1a-saints-tysilio]]",
        "In 1156 Madog rebuilt the church of Meifod in the newest style, with a new dedication to the Virgin Mary, and built "
        "a castle at Mathrafal close by, perhaps to make the two together a centre of power for his son Llywelyn. Madog was "
        "buried at Meifod in 1160, and Cynddelw calls its graveyard the burial place of kings.[[cite:g1a-saints-tysilio]] The "
        "Brut records the consecration of the church in 1156, and its churchyard, of nine acres, is unusually large.[[cite:g06-cadw-lb-meifod]]",
        "J. E. Lloyd wrote that Cynddelw sang to many princes of north and south, but gave his muse above all to ‘the land of "
        "Tysilio’, its warriors, its saints and its own rights.[[cite:g50-lloyd2-cynddelw]]",
        "## The Church at Meifod Today",
        "The church that stands at Meifod today still carries the marks of that age. The first foundation there was probably "
        "a clas, a mother church of priests from which the country around was brought to the faith, and Bishop Tanner once "
        "saw the remains of an early church about a hundred metres from the present one.[[cite:t3e-cadw-meifod-detail]]",
        "The twelfth-century church probably followed a bequest of 1137 by Gruffudd ap Cynan, king of Gwynedd. At its west "
        "end it keeps bays of the wide Romanesque nave, with round columns of red sandstone and round arches, and its west "
        "tower, of the 1400s, has gargoyles beneath its battlements.[[cite:t3e-cadw-meifod-detail]]",
        "Its greatest treasure is a carved slab of about the 800s, showing a crucifix against a ring-cross set over a long "
        "Latin cross, with knots and interlace in which the scholar Nash-Williams saw the work of many lands.[[cite:t3e-cadw-meifod-detail]] "
        "It was found in the nineteenth century in the foundations of the chancel arch, and it may have marked a princely "
        "grave.[[cite:g06-cadw-lb-meifod]]",
        "## Church Island on the Menai",
        "Far to the north, the island where the young Tysilio first lived as a hermit still has his church. St Tysilio’s "
        "stands on Church Island, in the shadow of the Menai bridges, beside the Belgian Promenade; the hermitage he founded "
        "there is dated to about AD 630. The present church is of the early fifteenth century, much restored in the 1890s, "
        "with its old roof timbers and an eight-sided font of the fourteenth century.[[cite:p5-ah-tysilio]]",
        "Samuel Lewis wrote in 1849 that the church stood on a rocky peninsula cut off by every tide, which could not be "
        "reached at all at spring tides with a north-west wind. The parish of Llandysilio then had 871 people, at the "
        "northern end of the new suspension bridge, and as the little town of Menai Bridge grew a new church was being "
        "planned.[[cite:p5-lewis-llandysilio]]",
        "## Beuno at Meifod",
        "Meifod under Tysilio was a place where other saints found shelter. The Life of Saint Beuno records that when Beuno "
        "heard an Englishman across the river urging his dogs after a hare, he left that place with his disciples, came to "
        "Meifod, and stayed there with Tysilio for forty days and forty nights.[[cite:sp-llorcan-wyddel-beuno]]",
        "Then Beuno went to King Cynan, son of Brochwel, Tysilio’s own brother, and asked for a place to pray for his soul "
        "and those of his friends, and the king gave him Gwyddelwern, where Beuno built a church.[[cite:sp-llorcan-wyddel-beuno]] "
        "So the prince who would not be king made his abbey a home for the saints of Wales, and through his brother’s gift "
        "the faith spread further still across the land of Powys.",
    ],
    cy=[
        "## Canu Tysilio Cynddelw",
        "Ganrifoedd ar ôl Tysilio, roedd tywysogion Powys yn dal i edrych arno fel eu sant eu hunain. Lluniodd y bardd "
        "mawr Cynddelw Brydydd Mawr, pencerdd Madog ap Maredudd, ei Ganu Tysilio ym mlynyddoedd olaf teyrnasiad Madog, tua "
        "1156 i 1160, ar gais y brenin mae’n debyg.[[cite:g1a-saints-tysilio]]",
        "Yn 1156 ailadeiladodd Madog eglwys Meifod yn y dull diweddaraf, gyda chysegriad newydd i’r Forwyn Fair, a chodi "
        "castell ym Mathrafal gerllaw, efallai i wneud y ddau gyda’i gilydd yn ganolfan grym i’w fab Llywelyn. Claddwyd Madog "
        "ym Meifod yn 1160, ac mae Cynddelw’n galw ei mynwent yn fan claddu brenhinoedd.[[cite:g1a-saints-tysilio]] Mae’r Brut "
        "yn cofnodi cysegru’r eglwys yn 1156, ac mae ei mynwent, naw erw, yn anarferol o fawr.[[cite:g06-cadw-lb-meifod]]",
        "Ysgrifennodd J. E. Lloyd fod Cynddelw wedi canu i lawer o dywysogion y gogledd a’r de, ond iddo roi ei awen yn "
        "anad dim i ‘wlad Tysilio’, ei rhyfelwyr, ei seintiau a’i breintiau ei hun.[[cite:g50-lloyd2-cynddelw]]",
        "## Eglwys Meifod heddiw",
        "Mae’r eglwys sy’n sefyll ym Meifod heddiw yn dal i gario olion yr oes honno. Clas oedd y sefydliad cyntaf yno mae’n "
        "debyg, mam-eglwys o offeiriaid y dygwyd y wlad o’i chwmpas at y ffydd ohoni, a gwelodd yr Esgob Tanner unwaith olion "
        "eglwys gynnar tua chan metr o’r un bresennol.[[cite:t3e-cadw-meifod-detail]]",
        "Mae’n debyg i eglwys y ddeuddegfed ganrif ddilyn cymynrodd yn 1137 gan Ruffudd ap Cynan, brenin Gwynedd. Yn ei phen "
        "gorllewinol mae’n cadw rhannau o gorff llydan Romanésg, gyda cholofnau crwn o dywodfaen coch a bwâu crwn, ac mae gan "
        "ei thŵr gorllewinol, o’r 1400au, gargoeliau dan ei fylchfuriau.[[cite:t3e-cadw-meifod-detail]]",
        "Ei thrysor pennaf yw slab cerfiedig o tua’r 800au, yn dangos croeslun yn erbyn croes gylch dros groes Ladin hir, gyda "
        "chlymau a phlethwaith y gwelodd yr ysgolhaig Nash-Williams ynddynt waith llawer gwlad.[[cite:t3e-cadw-meifod-detail]] "
        "Fe’i cafwyd yn y bedwaredd ganrif ar bymtheg yn sylfeini bwa’r gangell, ac efallai iddo nodi bedd "
        "tywysog.[[cite:g06-cadw-lb-meifod]]",
        "## Ynys Tysilio ar y Fenai",
        "Ymhell i’r gogledd, mae gan yr ynys lle bu’r Tysilio ifanc yn byw gyntaf fel meudwy ei eglwys o hyd. Saif eglwys Sant "
        "Tysilio ar Ynys yr Eglwys, yng nghysgod pontydd y Fenai, ger y Promenâd Belgaidd; dyddir y meudwyfa a sefydlodd yno i "
        "tua 630 OC. Mae’r eglwys bresennol o ddechrau’r bymthegfed ganrif, wedi’i hadfer yn helaeth yn y 1890au, gyda’i hen "
        "goed to a bedyddfaen wythochrog o’r bedwaredd ganrif ar ddeg.[[cite:p5-ah-tysilio]]",
        "Ysgrifennodd Samuel Lewis yn 1849 fod yr eglwys yn sefyll ar benrhyn creigiog a dorrid i ffwrdd gan bob llanw, na "
        "ellid ei gyrraedd o gwbl ar benllanw mawr gyda gwynt o’r gogledd-orllewin. Roedd gan blwyf Llandysilio bryd hynny 871 "
        "o bobl, ym mhen gogleddol y bont grog newydd, ac wrth i dref fach Porthaethwy dyfu roedd eglwys newydd yn cael ei "
        "chynllunio.[[cite:p5-lewis-llandysilio]]",
        "## Beuno ym Meifod",
        "Roedd Meifod dan Dysilio yn lle y câi seintiau eraill loches. Mae Buchedd Sant Beuno yn adrodd i Feuno, pan glywodd "
        "Sais yr ochr draw i’r afon yn annog ei gŵn ar ôl ysgyfarnog, adael y lle hwnnw gyda’i ddisgyblion, dod i Feifod, ac "
        "aros yno gyda Thysilio am ddeugain diwrnod a deugain nos.[[cite:sp-llorcan-wyddel-beuno]]",
        "Yna aeth Beuno at y Brenin Cynan fab Brochwel, brawd Tysilio ei hun, a gofyn am le i weddïo dros ei enaid ac eneidiau "
        "ei gyfeillion, a rhoddodd y brenin Wyddelwern iddo, lle cododd Beuno eglwys.[[cite:sp-llorcan-wyddel-beuno]] Felly "
        "gwnaeth y tywysog na fynnai fod yn frenin ei abaty’n gartref i seintiau Cymru, a thrwy rodd ei frawd lledodd y ffydd "
        "ymhellach eto ar draws gwlad Powys.",
    ],
)

# ================================================================ mike-peters
ADD["person:mike-peters"] = dict(
    en=[
        "## The Highest Concert on Earth",
        "The Everest concert was the high point, in every sense, of his work for Love Hope Strength. Before it, he had played "
        "on the summit of Snowdon at Snowdon Rocks, raising money for Glan Clwyd and Ysbyty Gwynedd, the hospitals that had "
        "cared for him. Then he and a party of about forty, among them the musician Glenn Tilbrook, trekked for ten days to "
        "Everest base camp, raising money for the Bhaktapur cancer hospital in Nepal.[[cite:g60-bbc-everest]]",
        "They played on Kala Patthar, near Everest base camp, at 18,500 feet, at the time the highest concert ever held on land, and the money helped fund the first "
        "mammography machine at the Bhaktapur Cancer Centre in Nepal.[[cite:g60-alarm-peters]]",
        "## Farewell at Dyserth",
        "When he died on 29 April 2025, thousands gathered in Dyserth, the village he had made his home, for his funeral. "
        "Dafydd Iwan sang Yma o Hyd, and Rhys Meirion sang Anfonaf Angel.[[cite:g60-dp-peters-funeral]] It was a farewell "
        "in the songs of his own country to a singer who had carried the name of north Wales round the world.",
        "## The Castle on the Rock",
        "The village where he lived has a history as proud as Prestatyn’s. In August 1241 Henry III invaded Tegeingl in a "
        "summer of great drought, when the marshes dried up and his army crossed the great marsh of Rhuddlan with ease. On 29 "
        "August Dafydd ap Llywelyn made terms with him at Gwern Eigron on the Elwy, and afterwards a new castle was built on "
        "the rock above the church of Diserth.[[cite:rh-lloyd2-1241]] The Brut records that the king fortified the castle of "
        "Diserth that year and took hostages from Dafydd.[[cite:cr-brut-1241]]",
        "It did not stand long. At the end of 1256 the men of the Four Cantrefs rose and called Llywelyn ap Gruffudd to their "
        "aid, and within one week he had extended Gwynedd to its old bounds, leaving the castles of Diserth and Degannwy "
        "islanded in what was now purely Welsh country.[[cite:rh-lloyd2-1256]]",
        "In the summer of 1263 Llywelyn, aided by Gruffudd ap Madog, besieged Diserth from about 1 July, took it by storm on "
        "4 August and utterly destroyed it, ending its short history of twenty-two years. On 28 September the starving "
        "garrison of Degannwy opened its gates, ‘and not a foot of land remained to Edward any longer in North "
        "Wales’.[[cite:b3g-lloyd-1263]] The Brut remembers it simply: Llywelyn destroyed the castles of Degannwy and Caer "
        "Faelan.[[cite:b3g-brut-1263]]",
        "## The Village by the Waterfall",
        "Samuel Lewis found 892 people (from the census of 1841) in Dyserth in 1849. The few remains of the castle crowned a limestone rock half a mile "
        "from the village, with a wide view over the Irish Sea and the Vale of Clwyd, and in the siege Einion, son of Rhirid "
        "Flaidd, was slain; a cross was raised where he fell, and its carved shaft was later built into a stile of the "
        "churchyard.[[cite:t3d-lewis-dyserth]]",
        "There was a beautiful waterfall near the church, fed from Ffynnon Asaph in Cwm, though the stream had been turned "
        "aside to work the mines, and the Talargoch lead mine produced nearly a thousand tons of ore in 1847. In the "
        "churchyard, among fine yews, stood an ancient pillar from which, it was said, the early princes gave judgement, and "
        "Bishop Parry of St Asaph died at Dyserth in 1623.[[cite:t3d-lewis-dyserth]]",
        "From the castle rock where Llywelyn’s men won back Tegeingl, the view runs to the coast where a boy from the Crescent "
        "on Edward Henry Street first dreamed of a band: a fitting last home for one of the proudest voices of north Wales.",
    ],
    cy=[
        "## Y cyngerdd uchaf ar y ddaear",
        "Cyngerdd Everest oedd uchafbwynt, ym mhob ystyr, ei waith dros Love Hope Strength. Cyn hynny, roedd wedi canu ar gopa’r "
        "Wyddfa yn Snowdon Rocks, gan godi arian i Ysbyty Glan Clwyd ac Ysbyty Gwynedd, yr ysbytai a fu’n gofalu amdano. Yna "
        "cerddodd ef a pharti o tua deugain, yn eu plith y cerddor Glenn Tilbrook, am ddeng niwrnod i wersyll sylfaen Everest, "
        "gan godi arian i ysbyty canser Bhaktapur yn Nepal.[[cite:g60-bbc-everest]]",
        "Canasant ar Kala Patthar, ger gwersyll sylfaen Everest, ar uchder o 18,500 troedfedd, y cyngerdd uchaf ar dir hyd hynny, a helpodd yr arian i brynu’r "
        "peiriant mamograffeg cyntaf yng Nghanolfan Ganser Bhaktapur yn Nepal.[[cite:g60-alarm-peters]]",
        "## Ffarwél yn Nyserth",
        "Pan fu farw ar 29 Ebrill 2025, ymgasglodd miloedd yn Nyserth, y pentref a wnaeth yn gartref iddo, ar gyfer ei "
        "angladd. Canodd Dafydd Iwan Yma o Hyd, a chanodd Rhys Meirion Anfonaf Angel.[[cite:g60-dp-peters-funeral]] Ffarwél "
        "yng nghaneuon ei wlad ei hun ydoedd i ganwr a gariodd enw gogledd Cymru o amgylch y byd.",
        "## Y castell ar y graig",
        "Mae gan y pentref lle bu’n byw hanes mor falch â Phrestatyn. Yn Awst 1241 goresgynnodd Harri III Degeingl mewn haf o "
        "sychder mawr, pan sychodd y corsydd a chroesodd ei fyddin gors fawr Rhuddlan yn rhwydd. Ar 29 Awst gwnaeth Dafydd ap "
        "Llywelyn delerau ag ef yng Ngwern Eigron ar yr Elwy, ac wedyn codwyd castell newydd ar y graig uwchben eglwys "
        "Diserth.[[cite:rh-lloyd2-1241]] Mae’r Brut yn adrodd i’r brenin gadarnhau castell Diserth y flwyddyn honno a chymryd "
        "gwystlon gan Ddafydd.[[cite:cr-brut-1241]]",
        "Ni safodd yn hir. Ar ddiwedd 1256 cododd gwŷr y Berfeddwlad a galw Llywelyn ap Gruffudd i’w cynorthwyo, ac o fewn "
        "wythnos roedd wedi estyn Gwynedd i’w hen derfynau, gan adael cestyll Diserth a Degannwy fel ynysoedd mewn gwlad a oedd "
        "bellach yn gwbl Gymreig.[[cite:rh-lloyd2-1256]]",
        "Yn haf 1263 gwarchaeodd Llywelyn, gyda chymorth Gruffudd ap Madog, ar Ddiserth o tua 1 Gorffennaf, ei gymryd drwy "
        "ymosod ar 4 Awst a’i ddinistrio’n llwyr, gan roi terfyn ar ei hanes byr o ddwy flynedd ar hugain. Ar 28 Medi agorodd "
        "garsiwn newynog Degannwy ei byrth, ‘and not a foot of land remained to Edward any longer in North "
        "Wales’.[[cite:b3g-lloyd-1263]] Mae’r Brut yn ei gofio’n syml: dinistriodd Llywelyn gestyll Degannwy a Chaer "
        "Faelan.[[cite:b3g-brut-1263]]",
        "## Y pentref wrth y rhaeadr",
        "Cafodd Samuel Lewis 892 o bobl (yn ôl cyfrifiad 1841) yn Nyserth yn 1849. Coronai ychydig olion y castell graig galch hanner milltir o’r "
        "pentref, gyda golygfa eang dros Fôr Iwerddon a Dyffryn Clwyd, ac yn y gwarchae lladdwyd Einion fab Rhirid Flaidd; "
        "codwyd croes lle syrthiodd, ac yn ddiweddarach adeiladwyd ei choes gerfiedig i mewn i gamfa’r fynwent.[[cite:t3d-lewis-dyserth]]",
        "Roedd rhaeadr hardd ger yr eglwys, a fwydid o Ffynnon Asaph yng Nghwm, er bod y nant wedi’i throi o’r neilltu i "
        "weithio’r mwyngloddiau, a chynhyrchodd mwynglawdd plwm Talargoch bron i fil o dunelli o fwyn yn 1847. Yn y fynwent, "
        "ymhlith coed yw hardd, safai hen golofn y dywedid i’r tywysogion cynnar roi barn oddi arni, a bu’r Esgob Parry o Lanelwy "
        "farw yn Nyserth yn 1623.[[cite:t3d-lewis-dyserth]]",
        "O graig y castell lle’r enillodd gwŷr Llywelyn Degeingl yn ôl, mae’r olygfa’n ymestyn at yr arfordir lle breuddwydiodd "
        "bachgen o’r Crescent yn Edward Henry Street am fand gyntaf: cartref olaf addas i un o leisiau balchaf gogledd Cymru.",
    ],
)

# ================================================================ owain-tudur
ADD["person:owain-tudur"] = dict(
    en=[
        "## Penmynydd, the Summit of the Mountain",
        "The Tudor story that ended in triumph at Bosworth began on a hill in Anglesey. Samuel Lewis wrote in 1849 that the "
        "name Penmynydd, ‘the summit of the mountain’, came from the church’s place on a high hill, that the lordship had "
        "belonged to the forefathers of Owain ap Maredudd ap Tudur, and that Owain was born there.[[cite:g23-lewis-penmynydd]] "
        "The parish lay two miles east of Llangefni and six west of Beaumaris, on the old Holyhead road between the rivers "
        "Braint and Ceint.[[cite:f14b-lewis-penm]]",
        "From Goronwy, who died in 1382, the estate passed from father to son for seven generations, and Goronwy’s grandson "
        "Owain was the first of that branch to take the surname Tudor. The senior line of the family stayed among the squires "
        "of Anglesey until the early eighteenth century.[[cite:g20-dwb-tudorpen]]",
        "## Plas Penmynydd",
        "Plas Penmynydd is known as the home of the Tudors. The house that stands today was built in 1576 for Richard Owen "
        "Tudor, and a stone set into its walls bears the date and his initials, 1576 R. O. T.; above the old north doorway is "
        "a stone carved with the Tudor arms. The estate was sold in 1722 to Lord Bulkeley of Baron Hill.[[cite:g20-cadw-plaspenmynydd]]",
        "In recent years its owner, Richard Cuthbertson, spent more than six years restoring the house and its outbuildings "
        "to their old state.[[cite:g20-bbc-plaspenmynydd]] Close by stand the almshouses of Penmynydd, built about 1620 under "
        "the will of Lewis Rogers, which have sheltered local people for four hundred years and keep their great stone "
        "chimneys, stone mullions and leaded windows.[[cite:g80-s4c-elusendai]]",
        "## The Tudor Chapel",
        "The family church of the Tudors is St Gredifael’s, on the hill. Its chancel and nave were built about 1400, and the "
        "north chapel, the Tudor Chapel, was added early in the fifteenth century. In it lies a fine alabaster tomb of the "
        "late fourteenth century, with the figures of Gronw Fychan and his wife, thought to have come from the friary church "
        "at Llanfaes after the dissolution.[[cite:g23-cadw-penmynydd-church]]",
        "Lewis described the knight in armour and his lady, with angels at their heads and lions at their feet, and noted "
        "that Queen Victoria gave £50 for the Tudor chapel.[[cite:f14b-lewis-penm]] Gronw was great-uncle of Henry "
        "VII.[[cite:g80-bbc-gredifael]] The chapel window, of the early fifteenth century, shows a Tudor rose with a motto "
        "that plays on the family name: ‘Undeb fel rhosyn yw ar lan afonydd ac fel tŷ dur ar ben y mynydd’, union is like a "
        "rose on a river bank and like a house of steel on a mountain top.[[cite:g23-cadw-penmynydd-church]]",
        "## The Poets and the Red Dragon",
        "The Tudors of Penmynydd were patrons of the greatest poets of Wales. Iolo Goch sang an elegy on Tudur Fychan, who "
        "died in 1367, and another on Tudur’s sons Ednyfed and Gronwy.[[cite:fin2-dwb-iologoch]]",
        "After Owain’s death at Hereford, the poets turned their hopes to his sons. Robin Ddu, the Anglesey poet, in an ode "
        "to Owen Tudor soon after Mortimer’s Cross, looked to Jasper and foretold ‘the victory of the red dragon over the "
        "dishonoured white’: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. The historian H. T. Evans saw in "
        "Henry Tudor the fulfilment of the old Welsh belief that a Welshman would one day sit on the throne of "
        "Britain.[[cite:f13a-evans-reddragon]] So the line of the hill above the Ceint, sung by the bards, "
        "came at last to the crown.",
    ],
    cy=[
        "## Penmynydd, copa’r mynydd",
        "Dechreuodd stori’r Tuduriaid a ddaeth i ben mewn buddugoliaeth ym Mosworth ar fryn ym Môn. Ysgrifennodd Samuel Lewis "
        "yn 1849 fod yr enw Penmynydd, ‘copa’r mynydd’, yn dod o le’r eglwys ar fryn uchel, fod yr arglwyddiaeth wedi perthyn i "
        "hynafiaid Owain ap Maredudd ap Tudur, ac mai yno y ganed Owain.[[cite:g23-lewis-penmynydd]] Gorweddai’r plwyf ddwy "
        "filltir i’r dwyrain o Langefni a chwech i’r gorllewin o Fiwmares, ar yr hen ffordd i Gaergybi rhwng afonydd Braint a "
        "Cheint.[[cite:f14b-lewis-penm]]",
        "O Oronwy, a fu farw yn 1382, aeth yr ystad o dad i fab am saith cenhedlaeth, ac ŵyr Goronwy, Owain, oedd y cyntaf o’r "
        "gangen honno i gymryd y cyfenw Tudur. Arhosodd prif linach y teulu ymhlith sgweieriaid Môn tan ddechrau’r ddeunawfed "
        "ganrif.[[cite:g20-dwb-tudorpen]]",
        "## Plas Penmynydd",
        "Adwaenir Plas Penmynydd fel cartref y Tuduriaid. Codwyd y tŷ sy’n sefyll heddiw yn 1576 i Richard Owen Tudor, ac mae "
        "carreg yn ei furiau’n dwyn y dyddiad a’i lythrennau, 1576 R. O. T.; uwchben yr hen ddrws gogleddol mae carreg wedi’i "
        "cherfio ag arfau’r Tuduriaid. Gwerthwyd yr ystad yn 1722 i’r Arglwydd Bulkeley o Baron Hill.[[cite:g20-cadw-plaspenmynydd]]",
        "Yn y blynyddoedd diwethaf treuliodd ei berchennog, Richard Cuthbertson, dros chwe blynedd yn adfer y tŷ a’i adeiladau "
        "allan i’w hen gyflwr.[[cite:g20-bbc-plaspenmynydd]] Gerllaw saif elusendai Penmynydd, a godwyd tua 1620 dan ewyllys "
        "Lewis Rogers, sydd wedi rhoi cysgod i bobl leol am bedwar can mlynedd ac sy’n cadw eu simneiau mawr o gerrig, eu "
        "myliynau cerrig a’u ffenestri plwm.[[cite:g80-s4c-elusendai]]",
        "## Capel y Tuduriaid",
        "Eglwys deulu’r Tuduriaid yw eglwys Sant Gredifael, ar y bryn. Codwyd ei changell a’i chorff tua 1400, ac ychwanegwyd "
        "y capel gogleddol, Capel y Tuduriaid, yn gynnar yn y bymthegfed ganrif. Ynddo gorwedd beddrod alabastr cain o ddiwedd "
        "y bedwaredd ganrif ar ddeg, gyda delwau Gronw Fychan a’i wraig, y credir iddo ddod o eglwys y brodyr yn Llan-faes ar "
        "ôl y diddymu.[[cite:g23-cadw-penmynydd-church]]",
        "Disgrifiodd Lewis y marchog mewn arfwisg a’i arglwyddes, gydag angylion wrth eu pennau a llewod wrth eu traed, a nododd "
        "i’r Frenhines Victoria roi £50 i gapel y Tuduriaid.[[cite:f14b-lewis-penm]] Roedd Gronw’n hen ewythr i Harri "
        "VII.[[cite:g80-bbc-gredifael]] Mae ffenestr y capel, o ddechrau’r bymthegfed ganrif, yn dangos rhosyn Tuduraidd gydag "
        "arwyddair sy’n chwarae ar enw’r teulu: ‘Undeb fel rhosyn yw ar lan afonydd ac fel tŷ dur ar ben y mynydd’.[[cite:g23-cadw-penmynydd-church]]",
        "## Y beirdd a’r ddraig goch",
        "Roedd Tuduriaid Penmynydd yn noddwyr i feirdd mwyaf Cymru. Canodd Iolo Goch farwnad i Dudur Fychan, a fu farw yn 1367, "
        "ac un arall i feibion Tudur, Ednyfed a Gronwy.[[cite:fin2-dwb-iologoch]]",
        "Wedi marw Owain yn Henffordd, trodd y beirdd eu gobeithion at ei feibion. Yn ei awdl i Owain Tudur yn fuan ar ôl "
        "Mortimer’s Cross, edrychodd Robin Ddu, bardd o Fôn, at Siasbar a phroffwydo buddugoliaeth y ddraig goch dros y wen "
        "ddianrhydedd: ‘Draig wen ddibarch yn gwarchae / A draig goch a dyr y cae’. Gwelodd yr hanesydd H. T. Evans yn Harri "
        "Tudur gyflawni’r hen gred Gymreig y byddai Cymro ryw ddydd yn eistedd ar orsedd Prydain.[[cite:f13a-evans-reddragon]] "
        "Felly daeth llinach y bryn uwchben y Ceint, a ganwyd gan y beirdd, i’r goron o’r diwedd.",
    ],
)

# ================================================================ pencader1041
ADD["battle:pencader1041"] = dict(
    en=[
        "## The South Would Not Be Tamed",
        "Even after Hywel fell in 1044, Gruffudd’s hold on the south was never easy. The next year a new rival rose, Gruffudd "
        "ap Rhydderch ab Iestyn, of a house of Erging and Gwent Uchaf, who could call on the memory of a father who had ruled "
        "gloriously. In 1047 the uchelwyr of Ystrad Tywi, ‘now as ever untamable in their independence’, as Lloyd wrote, slew "
        "140 men of Gruffudd ap Llywelyn’s war band, and for eight years Gruffudd ap Rhydderch was king of "
        "Deheubarth.[[cite:f14b-lloyd2-hywel]]",
        "The Brut sets the story down year by year: the battle of Pen Cadeir; Hywel’s victory over the raiders at Pwll "
        "Dyfach; his fall at Aber Tywi after a cruel battle; and a great snow that fell on the first of January and lay until "
        "Saint Patrick’s day.[[cite:b3d-brut-1039]]",
        "## The Dean Who Ate Grass",
        "Pencader’s second great day came in 1163. Henry II passed through Carmarthen and, crossing the narrow valleys of the "
        "Gwili, came upon Rhys ap Gruffudd at Pencader, on the borders of Ceredigion, where Rhys gave himself up without a "
        "fight.[[cite:t3e-lloyd-pencader-1163]]",
        "Gerald of Wales tells what followed. After Rhys had been carried into England, the king sent a Breton knight, guided "
        "by Guaidanus, dean of Cantref Mawr, to spy out the castle of Dinefwr and the strength of the country. The dean led "
        "him by the hardest and roughest paths, and in the woods he stopped to eat grass, saying that the people of the land "
        "lived on herbs and roots in time of need. The knight told the king that the country was impossible to live in or to "
        "reach, and in the end the king set Rhys free, bound by oaths and hostages.[[cite:t3e-gerald-pencader]]",
        "Lloyd saw a lasting change in that meeting. From then on, he wrote, England gave up its attempts on the independence "
        "of its ancient foe and was content to see Rhys grow strong, rich and powerful, perhaps because Henry had taken to "
        "heart the words of the wise old Welshman of Pencader.[[cite:t3e-lloyd-pencader-1163]]",
        "## Pencader in 1849",
        "Samuel Lewis described Pencader in 1849 as a chapelry in the parish of Llanfihangel-ar-Arth, ten and a quarter "
        "miles north of Carmarthen. Its name, he said, meant ‘the head chair’. It lay in a vale on the banks of the Tâfwili, "
        "a stream that falls into the Teifi, and the road from Carmarthen to Lampeter ran through the village, close to the "
        "line of a Roman road between the same two towns.[[cite:f10c-lewis-pencader]]",
        "He remembered that Henry II had come there with his army in 1163, and after a settlement had gone back to England "
        "with nephews of Rhys as hostages. The old chapel had been in ruins for over a hundred years, but its graveyard was "
        "still kept.[[cite:f10c-lewis-pencader]]",
        "In the mother parish he noted the church of St Michael on a hill above the Teifi, with a carved stone in its "
        "churchyard reading ‘Hic Jacet Ulcacinus Filius Senomacili’, and a British school opened at Pencader in 1846. Near "
        "the village, he wrote, were the remains of an ancient camp, probably thrown up by Hywel in his battle with Gruffudd "
        "ap Llywelyn.[[cite:f10c-lewis-llanfihangel]]",
        "## Pencader Junction",
        "In the age of steam the meeting place of three old lands became a meeting place of railways. The southern section of "
        "the Manchester and Milford Railway opened all the way from Pencader Junction to Aberystwyth on 12 August 1867, and it "
        "closed in stages between 1964 and 1973.[[cite:g03-coflein-mmr]] So, from Gruffudd’s battle to the trains, Pencader "
        "has always been the place where the roads of the south meet.",
    ],
    cy=[
        "## Ni fynnai’r de ei ddofi",
        "Hyd yn oed wedi i Hywel syrthio yn 1044, nid oedd gafael Gruffudd ar y de byth yn hawdd. Y flwyddyn ganlynol cododd "
        "cystadleuydd newydd, Gruffudd ap Rhydderch ab Iestyn, o dylwyth o Erging a Gwent Uwch Coed, a allai alw ar gof tad a "
        "fu’n teyrnasu’n ogoneddus. Yn 1047 lladdodd uchelwyr Ystrad Tywi, ‘now as ever untamable in their independence’, fel "
        "yr ysgrifennodd Lloyd, 140 o wŷr teulu Gruffudd ap Llywelyn, ac am wyth mlynedd Gruffudd ap Rhydderch oedd brenin "
        "Deheubarth.[[cite:f14b-lloyd2-hywel]]",
        "Mae’r Brut yn cofnodi’r stori flwyddyn wrth flwyddyn: gwaith Pen Cadeir; buddugoliaeth Hywel dros yr ysbeilwyr ym "
        "Mhwll Dyfach; ei gwymp yn Aber Tywi wedi brwydr greulon; ac eira mawr a ddisgynnodd ar y cyntaf o Ionawr ac a "
        "orweddodd hyd ddydd Gŵyl Badrig.[[cite:b3d-brut-1039]]",
        "## Y deon a fwytaodd laswellt",
        "Daeth ail ddiwrnod mawr Pencader yn 1163. Aeth Harri II drwy Gaerfyrddin a, chan groesi culffyrdd y Gwili, daeth ar "
        "draws Rhys ap Gruffudd ym Mhencader, ar ffiniau Ceredigion, lle ildiodd Rhys heb ymladd.[[cite:t3e-lloyd-pencader-1163]]",
        "Mae Gerallt Gymro’n adrodd yr hyn a ddilynodd. Wedi i Rys gael ei gludo i Loegr, anfonodd y brenin farchog o Lydaw, "
        "dan arweiniad Guaidanus, deon Cantref Mawr, i ysbïo ar gastell Dinefwr a chryfder y wlad. Arweiniodd y deon ef ar hyd "
        "y llwybrau caletaf a garwaf, ac yn y coed arhosodd i fwyta glaswellt, gan ddweud bod pobl y wlad yn byw ar lysiau a "
        "gwreiddiau mewn adeg o angen. Dywedodd y marchog wrth y brenin na ellid byw yn y wlad na’i chyrraedd, ac yn y diwedd "
        "rhyddhaodd y brenin Rys, wedi’i rwymo â llwon a gwystlon.[[cite:t3e-gerald-pencader]]",
        "Gwelodd Lloyd newid parhaol yn y cyfarfod hwnnw. O hynny ymlaen, meddai, rhoddodd Lloegr y gorau i’w hymdrechion yn "
        "erbyn annibyniaeth ei hen elyn a bodlonodd ar weld Rhys yn tyfu’n gryf, yn gyfoethog ac yn rymus, efallai am fod Harri "
        "wedi cymryd at ei galon eiriau hen ŵr doeth Pencader.[[cite:t3e-lloyd-pencader-1163]]",
        "## Pencader yn 1849",
        "Disgrifiodd Samuel Lewis Bencader yn 1849 fel capeliaeth ym mhlwyf Llanfihangel-ar-Arth, deng milltir a chwarter i’r "
        "gogledd o Gaerfyrddin. Ystyr ei enw, meddai, oedd ‘y gadair bennaf’. Gorweddai mewn dyffryn ar lannau’r Tâf-wili, nant "
        "sy’n llifo i’r Teifi, ac roedd y ffordd o Gaerfyrddin i Lanbedr Pont Steffan yn rhedeg drwy’r pentref, yn agos at lein "
        "ffordd Rufeinig rhwng yr un ddwy dref.[[cite:f10c-lewis-pencader]]",
        "Cofiodd i Harri II ddod yno gyda’i fyddin yn 1163, a mynd yn ôl i Loegr ar ôl cytundeb gyda neiaint Rhys yn wystlon. "
        "Roedd yr hen gapel wedi bod yn adfail ers dros gan mlynedd, ond cedwid ei fynwent o hyd.[[cite:f10c-lewis-pencader]]",
        "Yn y fam-blwyf nododd eglwys Sant Mihangel ar fryn uwchben y Teifi, gyda charreg arysgrifedig yn ei mynwent yn darllen "
        "‘Hic Jacet Ulcacinus Filius Senomacili’, ac ysgol Frutanaidd a agorwyd ym Mhencader yn 1846. Ger y pentref, meddai, "
        "roedd olion hen wersyll, a godwyd mae’n debyg gan Hywel yn ei frwydr â Gruffudd ap Llywelyn.[[cite:f10c-lewis-llanfihangel]]",
        "## Cyffordd Pencader",
        "Yn oes y stêm daeth man cyfarfod tair hen wlad yn fan cyfarfod rheilffyrdd. Agorodd rhan ddeheuol Rheilffordd "
        "Manceinion ac Aberdaugleddau yr holl ffordd o Gyffordd Pencader i Aberystwyth ar 12 Awst 1867, a chaeodd fesul cam "
        "rhwng 1964 a 1973.[[cite:g03-coflein-mmr]] Felly, o frwydr Gruffudd hyd y trenau, Pencader fu’r man erioed lle mae "
        "ffyrdd y de yn cwrdd.",
    ],
)

# ================================================================ porthmadog
ADD["town:town-porthmadog"] = dict(
    en=[
        "## Before the Port",
        "Before Porthmadog, the slate of Ffestiniog took a slower road to the sea. It was carted down to quays along the "
        "Dwyryd, below Maentwrog at the highest navigable point of the river, and boated down to Ynys Cyngar, where it was "
        "loaded on to sea-going ships. The opening of the railway from the quarries to the sea in 1836 largely brought that "
        "system to an end.[[cite:g34-heneb-ffestiniog]]",
        "It was the Cob itself that made the new harbour. Once Madocks had shut out the sea from the Traeth Mawr, the "
        "diverted Glaslyn scoured out a natural harbour deep enough for small ocean-going sailing ships.[[cite:g23-coflein-porthmadog]] "
        "The port thrived until the First World War cost it the German market for slate and its trade "
        "was all but ended.[[cite:g23-coflein-porthmadog]]",
        "## The Railway Saved",
        "Its railway nearly went the same way. Gravity slate trains ran on the line until the Second World War, and with the "
        "demand for slate fallen away the Ffestiniog closed suddenly on 1 August 1946. In 1951 a small group met in Bristol to "
        "see whether it could be saved, and three years later a board of volunteers and a small paid staff set about "
        "rebuilding it.[[cite:g42-dailypost-ffr2005]]",
        "On 23 July 1955 trains ran again between Porthmadog and Boston Lodge, behind the petrol engine Mary Ann, built in "
        "Bedford in 1917 for service in the First World War. Two weeks later steam came back, when Prince, one of the first "
        "engines delivered in 1863, took the trains across the Cob.[[cite:g42-dailypost-ffr2005]]",
        "When the reservoir of a new power station drowned the old route, the railway built the Deviation, begun in 1965, "
        "with a spiral at Dduallt to gain height and a new tunnel of 275 yards, largely by the work of "
        "volunteers.[[cite:g42-frheritage]] The line reopened all the way to Blaenau Ffestiniog in 1982.[[cite:g42-dailypost-ffr2005]] "
        "Among its treasures was Little Wonder, the Ffestiniog Railway’s first double Fairlie, with a central boiler on swivelling powered bogies "
        "at each end, which had twice the power and could still take the tight curves.[[cite:g42-frheritage]]",
        "## The Welsh Highland Comes Home",
        "In 2011 a second line reached the harbour. The rebuilt Welsh Highland Railway had reopened in stages from Caernarfon "
        "from 1997, reached Beddgelert in 2009 and in 2011 ran through to Porthmadog, making the 26-mile line the longest "
        "heritage railway in the United Kingdom.[[cite:g25-festrail-whr]]",
        "## Tolls on the Cob",
        "The Cob that Madocks built has always been a private road as well as a public one. In July 1976 Dafydd Wigley, the "
        "member for Caernarfon, asked the Secretary of State for Wales by what law Tremadog Estates could charge tolls on "
        "motor vehicles crossing the Cob on the A487.[[cite:g41-hansard-cob-1976]] In 1998 Peter Hain told him that the Welsh "
        "Office was in talks with the Rebecca Trust, which owned the walls on either side of the Cob.[[cite:g41-hansard-cob-1998]]",
        "## Gorffwysfa",
        "Tremadog, only a mile from Porthmadog, has one more famous son. T. E. Lawrence was born in 1888 in a house then called "
        "Gorffwysfa, Cymraeg for ‘resting place’, which is now Snowdon Lodge, listed at Grade II, with a small plaque. His "
        "family moved on when he was just over a year old, but years later his birthplace won him a Welsh scholarship at Jesus "
        "College, Oxford.[[cite:g52-telsoc-tremadog]] So the town won from the sea gave the world a slate port, the oldest "
        "independent railway company of them all, and the boy who became Lawrence of Arabia.",
    ],
    cy=[
        "## Cyn y porthladd",
        "Cyn Porthmadog, roedd llechi Ffestiniog yn dilyn ffordd arafach i’r môr. Fe’u cludid mewn certi i lawr i geiau ar hyd "
        "y Ddwyryd, islaw Maentwrog, man uchaf yr afon y gellid ei mordwyo, a’u cario mewn cychod i Ynys Cyngar, lle’u "
        "llwythid ar longau’r môr. Daeth agor y rheilffordd o’r chwareli i’r môr yn 1836 â’r drefn honno i ben fwy neu "
        "lai.[[cite:g34-heneb-ffestiniog]]",
        "Y Cob ei hun a greodd yr harbwr newydd. Unwaith i Madocks gau’r môr allan o’r Traeth Mawr, sgwriodd y Glaslyn a "
        "drowyd o’i chwrs harbwr naturiol digon dwfn i longau hwylio bach a groesai’r cefnfor.[[cite:g23-coflein-porthmadog]] "
        "Ffynnodd y porthladd nes i’r Rhyfel Byd Cyntaf gostio iddo farchnad yr Almaen am lechi a dod â’i "
        "fasnach bron i ben.[[cite:g23-coflein-porthmadog]]",
        "## Achub y rheilffordd",
        "Bu bron i’w rheilffordd fynd yr un ffordd. Rhedodd trenau llechi disgyrchiant ar y lein hyd yr Ail Ryfel Byd, a chyda’r "
        "galw am lechi wedi diflannu caeodd y Ffestiniog yn sydyn ar 1 Awst 1946. Yn 1951 cyfarfu grŵp bach ym Mryste i weld a "
        "ellid ei hachub, a thair blynedd yn ddiweddarach aeth bwrdd o wirfoddolwyr a staff cyflogedig bach ati i’w "
        "hailadeiladu.[[cite:g42-dailypost-ffr2005]]",
        "Ar 23 Gorffennaf 1955 rhedodd trenau eto rhwng Porthmadog a Boston Lodge, y tu ôl i’r injan betrol Mary Ann, a "
        "adeiladwyd yn Bedford yn 1917 ar gyfer y Rhyfel Byd Cyntaf. Bythefnos yn ddiweddarach daeth y stêm yn ôl, pan aeth "
        "Prince, un o’r injans cyntaf a gyrhaeddodd yn 1863, â’r trenau dros y Cob.[[cite:g42-dailypost-ffr2005]]",
        "Pan foddodd cronfa ddŵr gorsaf bŵer newydd yr hen lwybr, adeiladodd y rheilffordd y Gwyriad, a ddechreuwyd yn 1965, "
        "gyda throell yn Nduallt i ennill uchder a thwnnel newydd 275 llath, drwy waith gwirfoddolwyr gan mwyaf.[[cite:g42-frheritage]] "
        "Ailagorodd y lein yr holl ffordd i Flaenau Ffestiniog yn 1982.[[cite:g42-dailypost-ffr2005]] Ymhlith ei thrysorau roedd "
        "Little Wonder, Fairlie dwbl cyntaf Rheilffordd Ffestiniog, gyda boeler canolog ar bogis pŵer troellog ym mhob pen, a oedd â dwywaith y "
        "nerth ac a allai ddal i gymryd y troeon tyn.[[cite:g42-frheritage]]",
        "## Rheilffordd Eryri’n dod adref",
        "Yn 2011 cyrhaeddodd ail lein yr harbwr. Roedd Rheilffordd Eryri wedi’i hailadeiladu a’i hailagor fesul cam o "
        "Gaernarfon o 1997, cyrhaeddodd Feddgelert yn 2009 ac yn 2011 rhedodd drwodd i Borthmadog, gan wneud y lein 26 milltir "
        "y rheilffordd dreftadaeth hiraf yn y Deyrnas Unedig.[[cite:g25-festrail-whr]]",
        "## Tollau ar y Cob",
        "Bu’r Cob a gododd Madocks erioed yn ffordd breifat yn ogystal ag un gyhoeddus. Yng Ngorffennaf 1976 gofynnodd Dafydd "
        "Wigley, aelod Caernarfon, i Ysgrifennydd Gwladol Cymru dan ba gyfraith y câi Ystad Tremadog godi tollau ar gerbydau "
        "modur a groesai’r Cob ar yr A487.[[cite:g41-hansard-cob-1976]] Yn 1998 dywedodd Peter Hain wrtho fod y Swyddfa Gymreig "
        "yn trafod gydag Ymddiriedolaeth Rebecca, a oedd yn berchen ar y waliau bob ochr i’r Cob.[[cite:g41-hansard-cob-1998]]",
        "## Gorffwysfa",
        "Mae gan Dremadog, filltir yn unig o Borthmadog, un mab enwog arall. Ganed T. E. Lawrence yn 1888 mewn tŷ a elwid bryd "
        "hynny’n Gorffwysfa, sydd bellach yn Snowdon Lodge, wedi’i restru’n Radd II, gyda phlac bach. Symudodd ei deulu pan oedd "
        "ychydig dros flwydd oed, ond flynyddoedd wedyn enillodd ei fan geni ysgoloriaeth Gymreig iddo yng Ngholeg yr Iesu, "
        "Rhydychen.[[cite:g52-telsoc-tremadog]] Felly rhoddodd y dref a enillwyd o’r môr borthladd llechi i’r byd, y cwmni "
        "rheilffordd annibynnol hynaf ohonynt i gyd, a’r bachgen a ddaeth yn Lawrence of Arabia.",
    ],
)

# ================================================================ richard-amerike
ADD["person:richard-amerike"] = dict(
    en=[
        "## The Letters Patent of 1496",
        "The voyage that Richard ap Meurig backed began with a royal grant. Given at Westminster on 5 March 1496, Henry VII’s "
        "first letters patent allowed John Cabot, citizen of Venice, and his sons Lewis, Sebastian and Sancio to sail with five "
        "ships, at their own cost, to find lands unknown to all Christians, and to set up the king’s banners there.[[cite:g26-bris-patent]]",
        "The grant tied the venture firmly to Richard’s city. On every voyage Cabot and his sons were bound to come back only "
        "to the port of Bristol, and to pay the king a fifth of their gains, free of customs on the goods they brought "
        "home.[[cite:g26-bris-patent]] The king’s share would be gathered by the king’s customs officers at Bristol, and Richard "
        "was one of them.",
        "## The Voyage of the Matthew",
        "When Cabot first came to Bristol in 1495, the group of businessmen he was introduced to was led by Richard, and it "
        "was Richard who arranged for him to meet the king. On 20 May 1497 the Matthew sailed from the mouth of the Avon with "
        "a crew of eighteen, and after thirty-four days at sea they sighted a ‘New Found Land’.[[cite:g26-bbc-macdonald]]",
        "Cabot’s voyage of 1497 was not a lone adventure. Bristol’s merchants had been funding and leading voyages of "
        "discovery for many decades, and the Venetian, Zuan Chabotto, led three expeditions from the port.[[cite:g26-bris-cabotbook]]",
        "## The Cabot Roll",
        "The proof of Richard’s part lies in the king’s own accounts. Henry VII granted Cabot his pension of £20 a year on 13 "
        "December 1497, and the warrant was issued on 22 February 1498.[[cite:g26-bris-cabotroll]] The customs roll of the port "
        "of Bristol for 1496 to 1499, found among the records of the Chapter House at Westminster Abbey, shows the money paid "
        "between Michaelmas 1497 and Michaelmas 1499.[[cite:g68-hudd-cabotroll]]",
        "Each year’s account is given by Arthur Kemys and Richard ap Meryke, collectors of the king’s customs and subsidies "
        "at Bristol, and among the payments is one written ‘pro Johanne Cabot, xx li’, twenty pounds for John "
        "Cabot.[[cite:g68-hudd-cabotroll]] The Bristol antiquary Alfred Hudd printed the roll in 1897, in only 150 "
        "copies, for the sake of its record of the payments of Cabot’s pension in 1497–8 and 1498–9.[[cite:g26-bris-cabotroll]]",
        "## Oaks of the Wye",
        "Richard gave more than money. Because no good timber was close at hand, oaks from his family’s estate were floated "
        "down the Wye from Ross to Chepstow, across the Severn and up the Avon to the Bristol dockyard, to build the "
        "Matthew.[[cite:g26-bbc-macdonald]] He held land in Wales, served twice as sheriff of Bristol and twice as the king’s "
        "customs officer, and the Bristol historians Hudd and Broome both name him as a chief backer of the voyage, giving the "
        "largest share of the money.[[cite:g68-beacon-amerike]]",
        "## The Map of 1507",
        "The name itself first appears on a map in 1507, on Waldseemüller’s map of the world; no earlier map shows it, and "
        "Waldseemüller left it off his Carta Marina of 1513.[[cite:g68-beacon-amerike]] Whatever the answer to the old "
        "question, the Cabot Roll keeps the name of a Welshman, Richard ap Meryke, at the head of the accounts of the voyage "
        "that first reached the mainland of North America from Britain.",
    ],
    cy=[
        "## Breinlythyrau 1496",
        "Dechreuodd y fordaith a gefnogodd Richard ap Meurig â grant brenhinol. Wedi’u rhoi yn San Steffan ar 5 Mawrth 1496, "
        "caniataodd breinlythyrau cyntaf Harri VII i John Cabot, dinesydd Fenis, a’i feibion Lewis, Sebastian a Sancio hwylio "
        "gyda phum llong, ar eu cost eu hunain, i ddarganfod tiroedd anhysbys i bob Cristion, a chodi baneri’r brenin "
        "yno.[[cite:g26-bris-patent]]",
        "Clymodd y grant y fenter yn dynn wrth ddinas Richard. Ar bob mordaith roedd rhaid i Cabot a’i feibion ddod yn ôl i "
        "borthladd Bryste yn unig, a thalu i’r brenin un rhan o bump o’u henillion, yn rhydd o dollau ar y nwyddau a ddygent "
        "adref.[[cite:g26-bris-patent]] Câi cyfran y brenin ei chasglu gan swyddogion tollau’r brenin ym Mryste, ac roedd "
        "Richard yn un ohonynt.",
        "## Mordaith y Matthew",
        "Pan ddaeth Cabot i Fryste gyntaf yn 1495, Richard oedd yn arwain y grŵp o fasnachwyr y cyflwynwyd ef iddynt, a Richard "
        "a drefnodd iddo gwrdd â’r brenin. Ar 20 Mai 1497 hwyliodd y Matthew o aber yr Afon gyda chriw o ddeunaw, ac ar ôl "
        "pedwar diwrnod ar ddeg ar hugain ar y môr gwelsant ‘New Found Land’.[[cite:g26-bbc-macdonald]]",
        "Nid antur unig oedd mordaith Cabot yn 1497. Bu masnachwyr Bryste’n ariannu ac yn arwain mordeithiau darganfod am "
        "ddegawdau lawer, ac arweiniodd y Fenisiad, Zuan Chabotto, dair ymgyrch o’r porthladd.[[cite:g26-bris-cabotbook]]",
        "## Rhòl Cabot",
        "Yng nghyfrifon y brenin ei hun y mae prawf rhan Richard. Rhoddodd Harri VII ei bensiwn o £20 y flwyddyn i Cabot ar 13 "
        "Rhagfyr 1497, a chyhoeddwyd y warant ar 22 Chwefror 1498.[[cite:g26-bris-cabotroll]] Mae rhòl tollau porthladd Bryste "
        "am 1496 i 1499, a gafwyd ymhlith cofnodion Tŷ’r Cabidwl yn Abaty San Steffan, yn dangos yr arian a dalwyd rhwng Gŵyl "
        "Fihangel 1497 a Gŵyl Fihangel 1499.[[cite:g68-hudd-cabotroll]]",
        "Rhoddir cyfrif pob blwyddyn gan Arthur Kemys a Richard ap Meryke, casglwyr tollau a chymorthdaliadau’r brenin ym "
        "Mryste, ac ymhlith y taliadau mae un a ysgrifennwyd ‘pro Johanne Cabot, xx li’, ugain punt i John Cabot.[[cite:g68-hudd-cabotroll]] "
        "Argraffodd yr hynafiaethydd o Fryste Alfred Hudd y rhòl yn 1897, mewn 150 o gopïau yn unig, er mwyn ei chofnod o "
        "daliadau pensiwn Cabot yn 1497–8 a 1498–9.[[cite:g26-bris-cabotroll]]",
        "## Derw Gwy",
        "Rhoddodd Richard fwy nag arian. Gan nad oedd coed da wrth law, arnofiwyd derw o ystad ei deulu i lawr afon Gwy o Ross "
        "i Gas-gwent, ar draws Hafren ac i fyny’r Afon i iard longau Bryste, i adeiladu’r Matthew.[[cite:g26-bbc-macdonald]] "
        "Daliai dir yng Nghymru, bu’n siryf Bryste ddwywaith ac yn swyddog tollau’r brenin ddwywaith, ac mae haneswyr Bryste "
        "Hudd a Broome ill dau’n ei enwi’n un o brif gefnogwyr y fordaith, a roddodd y gyfran fwyaf o’r arian.[[cite:g68-beacon-amerike]]",
        "## Map 1507",
        "Mae’r enw ei hun yn ymddangos gyntaf ar fap yn 1507, ar fap y byd Waldseemüller; nid oes map cynharach yn ei ddangos, "
        "a gadawodd Waldseemüller ef oddi ar ei Carta Marina yn 1513.[[cite:g68-beacon-amerike]] Beth bynnag yw’r ateb i’r hen "
        "gwestiwn, mae Rhòl Cabot yn cadw enw Cymro, Richard ap Meryke, ar ben cyfrifon y fordaith a gyrhaeddodd dir mawr "
        "Gogledd America gyntaf o Brydain.",
    ],
)

# ================================================================ george-douglas-pennant
ADD["person:george-douglas-pennant"] = dict(
    en=[
        "## The Greatest Slate Quarry in the World",
        "The quarry he inherited had been growing for over a century. Penrhyn was once the largest and most productive slate "
        "quarry in the world, and the first to be capitalised for world markets. Large-scale quarrying began there in 1770 "
        "under Richard Pennant, and over the next hundred years it became the largest slate workings anywhere, with a "
        "workforce of about 3,000 and a main pit almost a mile long.[[cite:g34-coflein-penrhyn]]",
        "The system of benched galleries brought in at Penrhyn at the end of the eighteenth century and the start of the "
        "nineteenth is now used in quarries all over the world.[[cite:g34-coflein-penrhyn]] A tramway was built to Port "
        "Penrhyn in 1801, and the world’s first circular stone-cutting saws were put in at Felin Fawr in 1802; the quarry still "
        "produces the finest slate in the world.[[cite:g18-llechi-ogwen]] Port Penrhyn, just outside Bangor, had been "
        "developed for the export trade in 1790, and steam engines came to it in 1874.[[cite:g13-mw-slatetimeline]]",
        "## Bethesda, the Quarrymen’s Town",
        "The men who worked the quarry built their own town. Bethesda was begun by quarrymen and their families on the "
        "Cefnfaes freehold, outside the Penrhyn estate, and took its name from the Independent chapel of about 1821, built "
        "where Telford’s new post road entered the freehold. It grew into the centre of the Ogwen valley, with its long High "
        "Street of inns and shop fronts and its great chapels, Capel Bethesda and Capel Jerusalem.[[cite:g12-coflein-bethesda]]",
        "The quarrying communities were overwhelmingly Cymraeg-speaking, Nonconformist and radical, and their pennies built "
        "chapels and helped to found the University of Wales.[[cite:g45-bbc-legacies-slate]]",
        "## A Town That Stood Together",
        "In the long dispute of 1900 to 1903, Bethesda held together. Cards were given to the striking quarrymen to put in "
        "the windows of their homes, reading ‘Nid oes Bradwr yn y ty hwn’, there is no traitor in this house, and most of "
        "them stayed in the windows of Bethesda for more than two years.[[cite:pd-pcw-card]]",
        "Help came from right across Britain, among it a Christmas pudding of two and a half tonnes from a company in "
        "Ashton-under-Lyne, and three Welsh choirs went on tour to raise money for the families at "
        "home.[[cite:pd-tuc]] Touring groups such as the Penrhyn Welsh Ladies’ Choir raised large sums, and the chapels of "
        "Bethesda organised relief and kept up the spirit of the community through the winters.[[cite:pd-bangoraye]] On 21 "
        "November 1901 a concert for the Penrhyn Quarrymen’s Distress Fund was held at the Tabernacle Chapel in "
        "Morriston.[[cite:pd-pcw-concert]] In 1903 a co-operative company, North Wales Quarries Limited, set out to take over "
        "three quarries around Bethesda, Pantdreiniog, Moel Faban and Tanybwlch, to give work to the men.[[cite:g45-bangor-coopquarries]]",
        "## Remembering the Great Strike",
        "The strikers decided to go back at Neuadd Ogwen on 14 November 1903. A hundred years later a memorial service was "
        "held there, the Penrhyn Male Voice Choir sang, and a blue slate plaque was unveiled.[[cite:g45-bbc-strikers2003]] A "
        "memorial at Jerusalem Chapel in Bethesda remembers the men who stood out in the lock-out.[[cite:g45-bbc-legacies-slate]]",
        "The story lives on in the literature of Wales. T. Rowland Hughes made it the subject of his novel Chwalfa, and in "
        "2016 Theatr Genedlaethol Cymru staged it at Pontio in Bangor, with a professional cast and a large company of local "
        "people.[[cite:g22-guardian-chwalfa]] The quarry that made the fortune of Penrhyn Castle is remembered today above all "
        "for the men of Bethesda and their three years of standing together.",
    ],
    cy=[
        "## Chwarel lechi fwyaf y byd",
        "Roedd y chwarel a etifeddodd wedi bod yn tyfu ers dros ganrif. Chwarel y Penrhyn oedd unwaith y chwarel lechi fwyaf a "
        "mwyaf cynhyrchiol yn y byd, a’r gyntaf i gael ei chyfalafu ar gyfer marchnadoedd y byd. Dechreuodd chwarela ar raddfa "
        "fawr yno yn 1770 dan Richard Pennant, a thros y can mlynedd nesaf daeth yn weithfeydd llechi mwyaf unrhyw le, gyda "
        "gweithlu o tua 3,000 a phrif bwll bron i filltir o hyd.[[cite:g34-coflein-penrhyn]]",
        "Mae’r drefn o bonciau a gyflwynwyd yn y Penrhyn ar ddiwedd y ddeunawfed ganrif a dechrau’r bedwaredd ar bymtheg bellach "
        "yn cael ei defnyddio mewn chwareli ledled y byd.[[cite:g34-coflein-penrhyn]] Adeiladwyd tramffordd i Borth Penrhyn yn "
        "1801, a gosodwyd llifiau cylch cyntaf y byd i dorri cerrig yn y Felin Fawr yn 1802; mae’r chwarel yn dal i gynhyrchu "
        "llechi gorau’r byd.[[cite:g18-llechi-ogwen]] Roedd Porth Penrhyn, ychydig y tu allan i Fangor, wedi’i ddatblygu ar "
        "gyfer y fasnach allforio yn 1790, a daeth injans stêm iddo yn 1874.[[cite:g13-mw-slatetimeline]]",
        "## Bethesda, tref y chwarelwyr",
        "Adeiladodd y dynion a weithiai’r chwarel eu tref eu hunain. Dechreuwyd Bethesda gan chwarelwyr a’u teuluoedd ar "
        "rydd-ddaliad Cefnfaes, y tu allan i ystad y Penrhyn, a chafodd ei henw o gapel yr Annibynwyr tua 1821, a godwyd lle’r "
        "oedd ffordd bost newydd Telford yn cyrraedd y rhydd-ddaliad. Tyfodd yn ganolfan Dyffryn Ogwen, gyda’i Stryd Fawr hir "
        "o dafarndai a blaenau siopau a’i chapeli mawr, Capel Bethesda a Chapel Jerwsalem.[[cite:g12-coflein-bethesda]]",
        "Roedd y cymunedau chwarelyddol yn llethol Gymraeg eu hiaith, yn Anghydffurfiol ac yn radical, a’u ceiniogau hwy a "
        "gododd gapeli ac a helpodd i sefydlu Prifysgol Cymru.[[cite:g45-bbc-legacies-slate]]",
        "## Tref a safodd gyda’i gilydd",
        "Yn yr anghydfod hir o 1900 i 1903, daliodd Bethesda gyda’i gilydd. Rhoddwyd cardiau i’r chwarelwyr ar streic i’w "
        "gosod yn ffenestri eu cartrefi, yn darllen ‘Nid oes Bradwr yn y ty hwn’, ac arhosodd y rhan fwyaf ohonynt yn ffenestri "
        "Bethesda am dros ddwy flynedd.[[cite:pd-pcw-card]]",
        "Daeth cymorth o bob cwr o Brydain, yn eu plith bwdin Nadolig dwy dunnell a hanner gan gwmni yn Ashton-under-Lyne, ac "
        "aeth tri chôr Cymreig ar daith i godi arian i’r teuluoedd gartref.[[cite:pd-tuc]] Cododd grwpiau teithiol fel Côr "
        "Merched Cymreig y Penrhyn symiau mawr, a threfnodd capeli Bethesda gymorth a chadw ysbryd y gymuned drwy’r "
        "gaeafau.[[cite:pd-bangoraye]] Ar 21 Tachwedd 1901 cynhaliwyd cyngerdd at Gronfa Gyfyngder Chwarelwyr y Penrhyn yng "
        "Nghapel y Tabernacl, Treforys.[[cite:pd-pcw-concert]] Yn 1903 aeth cwmni cydweithredol, North Wales Quarries Limited, "
        "ati i gymryd tair chwarel o gwmpas Bethesda, Pantdreiniog, Moel Faban a Thanybwlch, i roi gwaith i’r "
        "dynion.[[cite:g45-bangor-coopquarries]]",
        "## Cofio’r Streic Fawr",
        "Penderfynodd y streicwyr fynd yn ôl yn Neuadd Ogwen ar 14 Tachwedd 1903. Gan mlynedd yn ddiweddarach cynhaliwyd "
        "gwasanaeth coffa yno, canodd Côr Meibion y Penrhyn, a dadorchuddiwyd plac o lechen las.[[cite:g45-bbc-strikers2003]] "
        "Mae cofeb yng Nghapel Jerwsalem ym Methesda yn cofio’r dynion a safodd allan yn y cloi allan.[[cite:g45-bbc-legacies-slate]]",
        "Mae’r stori’n fyw yn llenyddiaeth Cymru. Gwnaeth T. Rowland Hughes hi’n destun ei nofel Chwalfa, ac yn 2016 llwyfannodd "
        "Theatr Genedlaethol Cymru hi ym Mhontio, Bangor, gyda chast proffesiynol a chwmni mawr o bobl leol.[[cite:g22-guardian-chwalfa]] "
        "Am ddynion Bethesda a’u tair blynedd o sefyll gyda’i gilydd y cofir y chwarel a wnaeth ffortiwn Castell Penrhyn heddiw "
        "yn anad dim.",
    ],
)
