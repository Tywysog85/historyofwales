"""More for the Bronze Age and Iron Age timeline pages (3-minute pages, Ifan, 16 November 2026). Loaded by src/event_long.py."""
from person_long_common import wp, src

CITES = {
    "e3-cader-perrin": src("The Guardian", "The Guardian", "Country diary: what sights were seen from this magnificent cairn?", "Jim Perrin, The Guardian",
        "Jim Perrin, The Guardian",
        "Bryn Cader Faner in the Rhinog mountains, which the archaeologist Frances Lynch called the finest Bronze Age monument in Britain; the ancient trackway beside it runs from Mochras, Shell Island, on the Ardudwy coast, across the northern Rhinogydd, and may have gone on by the Dee; shell middens at Mochras.",
        "Bryn Cader Faner yn y Rhinogydd, a alwyd gan yr archaeolegydd Frances Lynch yn heneb orau Oes yr Efydd ym Mhrydain; mae’r hen lwybr wrth ei hymyl yn rhedeg o Fochras, Ynys Fochras, ar arfordir Ardudwy, dros ogledd y Rhinogydd, ac efallai iddo fynd ymlaen ar hyd y Ddyfrdwy; tomenni cregyn ym Mochras.",
        url="https://www.inkl.com/news/country-diary-what-sights-were-seen-from-this-magnificent-cairn"),
    "e3-orme-wiki": wp("Great Orme", "Great_Orme",
        "The Great Orme headland above Llandudno; the Great Orme Mines site opened to the public in April 1991, with paths and viewing platforms over the surface workings; a bridge over Vivian’s Shaft in 1996; the visitor centre extended in 2014, with mining tools, bronze axes and displays on life and death in the Bronze Age.",
        "Penrhyn y Gogarth uwchben Llandudno; agorwyd safle Mwyngloddiau’r Gogarth i’r cyhoedd ym mis Ebrill 1991, gyda llwybrau a llwyfannau gwylio dros y gweithfeydd ar yr wyneb; pont dros Siafft Vivian yn 1996; estynnwyd y ganolfan ymwelwyr yn 2014, gydag offer mwyngloddio, bwyeill efydd ac arddangosfeydd ar fywyd a marwolaeth yn Oes yr Efydd."),
    "e3-crb-wiki": wp("Christianity in Roman Britain", "Christianity_in_Roman_Britain",
        "Christianity in Roman Britain from at least the third century; about 200 Tertullian, and Origen too, wrote that it had reached Britain; at the Council of Arles in 314 three British bishops were present, Eborius of York, Restitutus of London and Adelfius; the Romano-British church existed continuously in Wales.",
        "Cristnogaeth ym Mhrydain Rufeinig o’r drydedd ganrif o leiaf; tua 200 ysgrifennodd Tertullian, ac Origen hefyd, ei bod wedi cyrraedd Prydain; yng Nghyngor Arles yn 314 roedd tri esgob o Brydain yn bresennol, Eborius o Efrog, Restitutus o Lundain ac Adelfius; parhaodd yr eglwys Frythonig-Rufeinig yn ddi-dor yng Nghymru."),
}

ADD = {}

ADD["The Banc Tynddol sun-disc"] = dict(en=[
    "## A valley of miners",
    "The hills around Cwmystwyth have been mined for lead and copper for more than four thousand years, almost from the very beginning of metalworking in Britain. The dig of 2002 had come to study works of Roman times, in the first century AD, and of the early Middle Ages, between the ninth and twelfth centuries. The disc was older than any of them by more than two thousand years.[[cite:banc-wiki]]",
    "## The gold of these islands",
    "The disc is made of very pure gold, with a little silver and almost no copper. Its exact source cannot be found, but the metal fits the gold that is washed out of the rivers of Ireland, Scotland and Wales.[[cite:banc-wiki]] Of the discs of its kind, 21 have been found in Ireland, six in Scotland and five in England, and this is the first from Wales. The way it was finished, with the lines pressed in from the back and then sharpened from the front, exactly matches the gold ornaments of the richest burials of its time.[[cite:banc-wiki]]",
], cy=[
    "## Dyffryn o fwynwyr",
    "Mae’r bryniau o gwmpas Cwmystwyth wedi’u cloddio am blwm a chopr ers mwy na phedair mil o flynyddoedd, bron o ddechrau gweithio metel ym Mhrydain. Roedd cloddiad 2002 wedi dod i astudio gweithfeydd o oes y Rhufeiniaid, yn y ganrif gyntaf OC, ac o’r Oesoedd Canol cynnar, rhwng y nawfed a’r ddeuddegfed ganrif. Roedd y ddisgen yn hŷn na’r un ohonynt o fwy na dwy fil o flynyddoedd.[[cite:banc-wiki]]",
    "## Aur yr ynysoedd hyn",
    "Mae’r ddisgen wedi’i gwneud o aur pur iawn, gydag ychydig o arian a bron dim copr. Ni ellir dod o hyd i’w union ffynhonnell, ond mae’r metel yn cyfateb i’r aur a olchir allan o afonydd Iwerddon, yr Alban a Chymru.[[cite:banc-wiki]] O’r disgiau o’i bath, cafwyd 21 yn Iwerddon, chwech yn yr Alban a phump yn Lloegr, a dyma’r gyntaf o Gymru. Mae’r ffordd y’i gorffennwyd, gyda’r llinellau wedi’u gwasgu i mewn o’r cefn ac yna’u miniogi o’r blaen, yn cyfateb yn union i addurniadau aur claddedigaethau cyfoethocaf ei hoes.[[cite:banc-wiki]]",
])

ADD["Copper from the Great Orme"] = dict(en=[
    "## Opened to the world",
    "Only four years after the tunnels were found, in April 1991, the Great Orme Mines were opened to the public, with paths and viewing platforms built over the surface workings. A bridge was put over the top of Vivian’s Shaft in 1996.[[cite:e3-orme-wiki]] In 2014 the visitor centre was made bigger, and it now shows the miners’ tools and bronze axes, with displays on life and death in the Bronze Age.[[cite:e3-orme-wiki]]",
    "The rock itself is limestone about 330 million years old, and it is in its cracks that the copper ores formed.[[cite:orme-geol]]",
], cy=[
    "## Ar agor i’r byd",
    "Dim ond pedair blynedd wedi darganfod y twneli, ym mis Ebrill 1991, agorwyd Mwyngloddiau’r Gogarth i’r cyhoedd, gyda llwybrau a llwyfannau gwylio wedi’u codi dros y gweithfeydd ar yr wyneb. Rhoddwyd pont dros ben Siafft Vivian yn 1996.[[cite:e3-orme-wiki]] Yn 2014 estynnwyd y ganolfan ymwelwyr, ac mae bellach yn dangos offer y mwynwyr a bwyeill efydd, gydag arddangosfeydd ar fywyd a marwolaeth yn Oes yr Efydd.[[cite:e3-orme-wiki]]",
    "Calchfaen tua 330 miliwn o flynyddoedd oed yw’r graig ei hun, ac yn ei holltau y ffurfiodd mwynau’r copr.[[cite:orme-geol]]",
])

ADD["Bryn Cader Faner"] = dict(en=[
    "## The finest in Britain",
    "The archaeologist Frances Lynch called Bryn Cader Faner the finest Bronze Age monument in Britain.[[cite:e3-cader-perrin]] It stands in the Rhinog mountains, on a ridge where its slanting stones stand out against the sky.",
    "## The road from the sea",
    "The trackway beside the cairn begins on the coast of Ardudwy at Mochras, Shell Island, and climbs across the northern Rhinogydd, the roughest hills in Eryri. It may have run on by the valley of the Dee towards the lands to the east.[[cite:e3-cader-perrin]] At Mochras, heaps of shells left by people who gathered food on the shore show how long people have lived on this coast, perhaps at the same time as the cairn was raised.[[cite:e3-cader-perrin]]",
    "To come over the hill on that road and see the crown of stones on the skyline was to know that this land had its honoured dead, and a people who honoured them.",
], cy=[
    "## Y gorau ym Mhrydain",
    "Galwodd yr archaeolegydd Frances Lynch Fryn Cader Faner yn heneb orau Oes yr Efydd ym Mhrydain.[[cite:e3-cader-perrin]] Saif yn y Rhinogydd, ar grib lle mae ei meini gogwydd yn sefyll allan yn erbyn yr awyr.",
    "## Y ffordd o’r môr",
    "Mae’r llwybr wrth ymyl y garnedd yn dechrau ar arfordir Ardudwy ym Mochras, Ynys Fochras, ac yn dringo dros ogledd y Rhinogydd, bryniau garwaf Eryri. Efallai iddo redeg ymlaen ar hyd dyffryn y Ddyfrdwy tua’r tiroedd i’r dwyrain.[[cite:e3-cader-perrin]] Ym Mochras, mae tomenni o gregyn a adawyd gan bobl a gasglai fwyd ar y traeth yn dangos ers pa hyd y mae pobl wedi byw ar yr arfordir hwn, efallai yr un pryd ag y codwyd y garnedd.[[cite:e3-cader-perrin]]",
    "Dod dros y bryn ar y ffordd honno a gweld coron y meini ar y gorwel oedd gwybod bod gan y wlad hon ei meirw anrhydeddus, a phobl a’u hanrhydeddai.",
])

ADD["The Mold gold cape"] = dict(en=[
    "## Worn and treasured",
    "The cape was not made only for the grave. It shows signs of wear, and it seems to have had a lining of leather. Sixteen pieces of sheet bronze lay with it, probably the backing for the gold, and two gold straps.[[cite:lp-moldcape-wiki]] Its makers have been linked by scholars with the copper mine of the Great Orme, then the largest in north-west Europe.[[cite:lp-moldcape-wiki]]",
    "## A treasure of the world",
    "In 2003 it was placed sixth in the BBC’s Our Top Ten Treasures, and in 2010 it was chosen as object 19 in A History of the World in 100 Objects.[[cite:lp-moldcape-wiki]] Back in Mold, fragments of the cape can be seen at the Daniel Owen Centre.[[cite:lp-moldcape-wiki]]",
], cy=[
    "## Wedi’i wisgo a’i drysori",
    "Ni wnaed y clogyn ar gyfer y bedd yn unig. Mae ôl traul arno, ac mae’n ymddangos bod ganddo leinin o ledr. Roedd un ar bymtheg o ddarnau o efydd tenau gydag ef, cefn i’r aur yn ôl pob tebyg, a dau strap aur.[[cite:lp-moldcape-wiki]] Mae ysgolheigion wedi cysylltu ei wneuthurwyr â mwynglawdd copr y Gogarth, y mwyaf yng ngogledd-orllewin Ewrop bryd hynny.[[cite:lp-moldcape-wiki]]",
    "## Trysor y byd",
    "Yn 2003 fe’i gosodwyd yn chweched yn rhaglen y BBC, Our Top Ten Treasures, ac yn 2010 fe’i dewiswyd yn wrthrych 19 yn A History of the World in 100 Objects.[[cite:lp-moldcape-wiki]] Yn ôl yn yr Wyddgrug, gellir gweld darnau o’r clogyn yng Nghanolfan Daniel Owen.[[cite:lp-moldcape-wiki]]",
])

ADD["Copper at Parys Mountain"] = dict(en=[
    "## The mountain’s names",
    "Mynydd Parys is a hill 147 metres high, just south of Amlwch. Its old name was Mynydd Trysglwyn, from trwsgl and llwyn, and the farms of Trysglwyn Fawr and Trysglwyn Isaf to the south still carry it. The name changed early in the fifteenth century, when the land was given to Robert Parys the younger.[[cite:lp-parys-cy]] In 2002 more debris from the Bronze Age mine was found, nearly four thousand years old.[[cite:lp-parys-wiki]]",
    "## The second age of copper",
    "On 2 March 1768 a local miner, Rowland Pugh, found the Great Lode only seven feet down. He was given a bottle of whisky and a house rent-free for life, and the day was kept as a festival in Amlwch until at least 1858.[[cite:lp-parys-wiki]] Under Thomas Williams of Llanidan, Mynydd Parys led the copper trade of the world, and its copper sheathed the warships of the navy. The rock was broken by hand by the women of the mine, the Copr Ladis, and at its height the mine gave work to more than a thousand people.[[cite:lp-parys-cy]]",
], cy=[
    "## Enwau’r mynydd",
    "Bryn 147 metr o uchder yw Mynydd Parys, ychydig i’r de o Amlwch. Ei hen enw oedd Mynydd Trysglwyn, o trwsgl a llwyn, ac mae ffermydd Trysglwyn Fawr a Thrysglwyn Isaf i’r de yn ei gadw o hyd. Newidiodd yr enw yn gynnar yn y bymthegfed ganrif, pan roddwyd y tir i Robert Parys yr ieuengaf.[[cite:lp-parys-cy]] Yn 2002 cafwyd rhagor o weddillion mwynglawdd Oes yr Efydd, bron i bedair mil o flynyddoedd oed.[[cite:lp-parys-wiki]]",
    "## Ail oes y copr",
    "Ar 2 Mawrth 1768 cafodd mwynwr lleol, Rowland Pugh, y Wythïen Fawr dim ond saith troedfedd i lawr. Cafodd botel o wisgi a thŷ yn ddi-rent am oes, a chadwyd y diwrnod yn ŵyl yn Amlwch tan o leiaf 1858.[[cite:lp-parys-wiki]] Dan Thomas Williams o Lanidan, Mynydd Parys oedd ar flaen masnach gopr y byd, a’i gopr a orchuddiai longau rhyfel y llynges. Torrid y graig â llaw gan fenywod y gwaith, y Copr Ladis, ac ar ei anterth rhoddai’r gwaith waith i fwy na mil o bobl.[[cite:lp-parys-cy]]",
])

ADD["The Caergwrle bowl"] = dict(en=[
    "## The ship of the sun",
    "Why make a boat of shale and gold? Many scholars think the bowl shows the ship that carried the sun across the sky and the sea, a belief of the Bronze Age across much of Europe.[[cite:caergwrle-wiki]] The little gold boats of Nors in Denmark carry round sun signs like those on the bowl, and the later gold boat of Broighter in Ireland is of the same family. The gold lunulae of the early Bronze Age, some of them found in Wales, have also been read as boats of the sun.[[cite:caergwrle-wiki]]",
    "The zigzag waves on the bowl look like the patterns on some of the Beaker pots of the early Bronze Age. Far to the south, the poets and painters of ancient Greece pictured the sun’s vessel as a golden bowl or cup sailing across the sea. Gold bowls from the Eberswalde hoard in Germany, and from the lands of the north, carry the same round signs of the sun.[[cite:caergwrle-wiki]]",
    "The bowl may be small, but it shows that the people of north-east Wales shared in the greatest ideas of the Bronze Age world, and made one of its most beautiful things.",
    "## The castle hill",
    "The castle on the hill above the field was begun in 1277 by Dafydd ap Gruffudd, who held the lordship of Hope, and from its walls there are views far into Cheshire.[[cite:tw-caergwrle-wiki]] Since 2024 Cadw has used its Welsh name, Castell Caergwrle, in English too.[[cite:tw-caergwrle-wiki]]",
], cy=[
    "## Llong yr haul",
    "Pam gwneud cwch o siâl ac aur? Mae llawer o ysgolheigion yn credu bod y bowlen yn dangos y llong a gariai’r haul ar draws yr awyr a’r môr, cred o Oes yr Efydd ar draws llawer o Ewrop.[[cite:caergwrle-wiki]] Mae cychod aur bychain Nors yn Nenmarc yn dwyn arwyddion crwn o’r haul fel y rhai ar y bowlen, ac mae cwch aur diweddarach Broighter yn Iwerddon o’r un teulu. Mae lunulae aur Oes yr Efydd gynnar, rhai ohonynt wedi’u cael yng Nghymru, hefyd wedi’u darllen fel cychod yr haul.[[cite:caergwrle-wiki]]",
    "Mae’r tonnau igam-ogam ar y bowlen yn debyg i’r patrymau ar rai o botiau Biceri Oes yr Efydd gynnar. Ymhell i’r de, darluniai beirdd ac arlunwyr Groeg yr hen fyd lestr yr haul fel bowlen neu gwpan aur yn hwylio dros y môr. Mae bowlenni aur o gelc Eberswalde yn yr Almaen, ac o diroedd y gogledd, yn dwyn yr un arwyddion crwn o’r haul.[[cite:caergwrle-wiki]]",
    "Efallai fod y bowlen yn fach, ond mae’n dangos bod pobl gogledd-ddwyrain Cymru yn rhannu syniadau mwyaf byd Oes yr Efydd, ac wedi gwneud un o’i bethau harddaf.",
    "## Bryn y castell",
    "Dechreuwyd y castell ar y bryn uwchben y cae yn 1277 gan Ddafydd ap Gruffudd, a ddaliai arglwyddiaeth yr Hôb, ac o’i furiau ceir golygfeydd ymhell i mewn i Swydd Gaer.[[cite:tw-caergwrle-wiki]] Ers 2024 mae Cadw wedi defnyddio ei enw Cymraeg, Castell Caergwrle, yn Saesneg hefyd.[[cite:tw-caergwrle-wiki]]",
])

ADD["Brutus comes to the Island of Britain"] = dict(en=[
    "## A story that spoke for a nation",
    "The story of Brutus was not only told for pleasure. In November 1282, when the archbishop of Canterbury pressed Llywelyn ap Gruffudd to give up his land, the prince’s council answered that the cantrefs had been his people’s “since the time of Camber, son of Brutus”.[[cite:senedd-peckham-1282]] In 1401 Owain Glyndŵr wrote to Robert III, king of Scots, calling on their shared descent from Brutus and his sons Albanact, Locrinus and Camber.[[cite:otd-adam-usk]] And in about 1553 Sir John Prise of Brecon wrote a whole book, the Historiae Britannicae Defensio, in defence of the old history of the Britons.[[cite:bk-prise-wiki]]",
], cy=[
    "## Stori a lefarai dros genedl",
    "Nid er mwyn difyrrwch yn unig yr adroddid stori Brutus. Ym mis Tachwedd 1282, pan bwysodd archesgob Caergaint ar Lywelyn ap Gruffudd i ildio ei dir, atebodd cyngor y tywysog fod y cantrefi wedi bod yn eiddo i’w bobl “er amser Camber fab Brutus”.[[cite:senedd-peckham-1282]] Yn 1401 ysgrifennodd Owain Glyndŵr at Robert III, brenin yr Alban, gan alw ar eu tras gyffredin o Brutus a’i feibion Albanact, Locrinus a Chamber.[[cite:otd-adam-usk]] A thua 1553 ysgrifennodd Syr Siôn ap Rhys o Aberhonddu lyfr cyfan, yr Historiae Britannicae Defensio, i amddiffyn hen hanes y Brythoniaid.[[cite:bk-prise-wiki]]",
])

ADD["The first iron"] = dict(en=[
    "## A lake in a mountain bowl",
    "Llyn Fawr means “the big lake”. It lies in one of a row of hollows scooped out by glaciers along the northern edge of the high ground of the South Wales coalfield, looking down on the heads of the Vale of Neath and the Cynon valley. It sits under Craig y Llyn, a mountain protected for its wildlife and rocks, and in the next hollow to the west lies its little sister, Llyn Fach.[[cite:llynfawr-wiki]] The headwaters of the Rhondda Fawr and the Rhondda Fach rise less than a kilometre away.[[cite:llynfawr-wiki]]",
    "## Water for the Rhondda",
    "The hoard came to light because the Rhondda was growing so fast. Its people had grown from 951 in 1851 to 113,735 in 1901, and its own river could no longer give them water enough. In 1909 the Rhondda Urban District Council set builders to turn Llyn Fawr into a reservoir, with a dam 25 feet high and a deeper bed, finished in 1913.[[cite:llynfawr-wiki]]",
    "The water still runs from the lake through a tunnel a mile and a quarter long under Craig y Llyn to the treatment works at Tynewydd, and it gives most of the Rhondda its water to this day.[[cite:llynfawr-wiki]] The lake that kept the first iron of Wales for 2,600 years now serves the valleys below it.",
], cy=[
    "## Llyn mewn powlen o fynydd",
    "Ystyr Llyn Fawr yw “y llyn mawr”. Mae’n gorwedd yn un o res o bantiau a naddwyd gan rewlifoedd ar hyd ymyl ogleddol tir uchel maes glo’r De, yn edrych i lawr ar flaenau Cwm Nedd a Chwm Cynon. Saif dan Graig y Llyn, mynydd a warchodir am ei fywyd gwyllt a’i greigiau, ac yn y pant nesaf i’r gorllewin mae ei chwaer fach, Llyn Fach.[[cite:llynfawr-wiki]] Mae blaenau Rhondda Fawr a Rhondda Fach yn codi lai na chilometr i ffwrdd.[[cite:llynfawr-wiki]]",
    "## Dŵr i’r Rhondda",
    "Daeth y celc i’r golwg am fod y Rhondda yn tyfu mor gyflym. Roedd ei phobl wedi cynyddu o 951 yn 1851 i 113,735 yn 1901, ac ni allai ei hafon ei hun roi digon o ddŵr iddynt mwyach. Yn 1909 gosododd Cyngor Dosbarth Trefol y Rhondda adeiladwyr i droi Llyn Fawr yn gronfa ddŵr, gydag argae 25 troedfedd o uchder a gwely dyfnach, a orffennwyd yn 1913.[[cite:llynfawr-wiki]]",
    "Mae’r dŵr yn dal i redeg o’r llyn drwy dwnnel milltir a chwarter o hyd dan Graig y Llyn i’r gwaith trin yn Nhynewydd, ac mae’n rhoi i’r rhan fwyaf o’r Rhondda ei dŵr hyd heddiw.[[cite:llynfawr-wiki]] Mae’r llyn a gadwodd haearn cyntaf Cymru am 2,600 o flynyddoedd bellach yn gwasanaethu’r cymoedd islaw.",
])

ADD["The hillfort tribes"] = dict(en=[
    "## Forts across the land",
    "Each people had its own forts. In the north-east the Deceangli lived in a chain of hillforts running along the Clwydian Range.[[cite:ro-deceangli-wiki]] In the south-east the Silures built forts such as Llanmelin near Caerwent and Sudbrook on the Severn, but they also lived in roundhouses on the lower ground, at Gwehelog, at Thornwell by Chepstow, and on the shore at Goldcliff.[[cite:silures-wiki]] Some archaeologists think the Silures were not one kingdom ruled from a single centre but a network of groups who shared a way of life.[[cite:silures-wiki]]",
    "In the north-west, Tre’r Ceiri on Yr Eifl covers about two and a half hectares, with the remains of about 150 round houses inside its walls.[[cite:lp-trerceiri-cy]] In the south-west, the people of Castell Henllys kept a store of several thousand sling stones behind their rampart, ready for any attack.[[cite:lp-henllys-coflein]]",
], cy=[
    "## Caerau ar draws y wlad",
    "Roedd gan bob pobl ei chaerau ei hun. Yn y gogledd-ddwyrain roedd y Deceangli yn byw mewn cadwyn o fryngaerau ar hyd Bryniau Clwyd.[[cite:ro-deceangli-wiki]] Yn y de-ddwyrain cododd y Silwriaid gaerau fel Llanmelin ger Caer-went a Sudbrook ar lan Hafren, ond roeddent hefyd yn byw mewn tai crwn ar y tir is, yng Ngwehelog, yn Thornwell ger Cas-gwent, ac ar y lan yn Allteuryn.[[cite:silures-wiki]] Mae rhai archaeolegwyr yn credu nad un deyrnas a reolid o un canolfan oedd y Silwriaid, ond rhwydwaith o grwpiau a rannai ffordd o fyw.[[cite:silures-wiki]]",
    "Yn y gogledd-orllewin, mae Tre’r Ceiri ar yr Eifl yn ymestyn dros tua dau hectar a hanner, gydag olion tua 150 o dai crwn o fewn ei muriau.[[cite:lp-trerceiri-cy]] Yn y de-orllewin, cadwai pobl Castell Henllys stôr o filoedd o gerrig tafl y tu ôl i’w rhagfur, yn barod ar gyfer unrhyw ymosodiad.[[cite:lp-henllys-coflein]]",
])

ADD["Castell Henllys"] = dict(en=[
    "## Built by master craftsmen",
    "The great gateway was a long passage walled with stone between pairs of huge timber posts, which held a large gate and probably a bridge or tower above it, with two pairs of guard chambers. The archaeologists thought it was built by craftsmen who came from elsewhere to do the work.[[cite:lp-henllys-coflein]] The upright stones outside the gate, like those at the fort of Carn Alw, were replaced about 300 BC by a bank and ditch, and behind the rampart lay a store of several thousand sling stones.[[cite:lp-henllys-coflein]]",
    "## Building a house the old way",
    "The roundhouses are rebuilt with the materials and methods of the Iron Age. The largest of them took 30 coppiced oaks, 90 coppiced hazels, 2,000 bundles of water reed and two miles of rope and twine of hemp.[[cite:lp-henllys-coflein]] Four roundhouses and a granary now stand on their original foundations, the only place in Britain where this has been done.[[cite:lp-henllys-wiki]]",
    "## Lost and found",
    "Life inside the fort came to an end about the turn of the era, and in time the place was lost under trees and scrub, until it was named on an estate map late in the eighteenth century.[[cite:lp-henllys-coflein]] It stands on a low hill above the Duad, a stream that runs into the Nevern, and every summer young archaeologists learn their craft there.[[cite:lp-henllys-wiki]]",
], cy=[
    "## Gwaith meistri crefft",
    "Roedd y porth mawr yn gyntedd hir â muriau o gerrig rhwng parau o byst pren anferth, a ddaliai lidiart mawr a phont neu dŵr uwch ei ben yn ôl pob tebyg, gyda dau bâr o gelloedd gwarchod. Credai’r archaeolegwyr iddo gael ei godi gan grefftwyr a ddaeth o rywle arall i wneud y gwaith.[[cite:lp-henllys-coflein]] Disodlwyd y meini unionsyth y tu allan i’r porth, fel y rhai yng nghaer Carn Alw, tua 300 CC gan glawdd a ffos, a thu ôl i’r rhagfur roedd stôr o filoedd o gerrig tafl.[[cite:lp-henllys-coflein]]",
    "## Codi tŷ yn yr hen ffordd",
    "Mae’r tai crwn wedi’u hailgodi â deunyddiau a dulliau Oes yr Haearn. Galwodd y mwyaf ohonynt am 30 o goed derw prysgoed, 90 o goed cyll prysgoed, 2,000 o sypiau o gyrs a dwy filltir o raff a llinyn cywarch.[[cite:lp-henllys-coflein]] Mae pedwar tŷ crwn ac ysgubor bellach yn sefyll ar eu sylfeini gwreiddiol, yr unig le ym Mhrydain lle gwnaed hyn.[[cite:lp-henllys-wiki]]",
    "## Ar goll ac wedi’i chael",
    "Daeth bywyd y tu mewn i’r gaer i ben tua throad yr oes, ac ymhen amser collwyd y lle dan goed a phrysgwydd, nes iddo gael ei enwi ar fap ystad yn niwedd y ddeunawfed ganrif.[[cite:lp-henllys-coflein]] Saif ar fryn isel uwchben y Duad, nant sy’n rhedeg i’r Nyfer, a phob haf mae archaeolegwyr ifanc yn dysgu eu crefft yno.[[cite:lp-henllys-wiki]]",
])

ADD["Offerings at Llyn Cerrig Bach"] = dict(en=[
    "## The lake and the bog",
    "Llyn Cerrig Bach is a small lake of about 1.8 acres between Rhosneigr and Valley. The peat came from Cors yr Ynys, the bog on its southern edge. The gang chain alone weighs 6.66 kilograms.[[cite:lp-cerrigbach-wiki]] Some of the iron bars in the hoard may have been used as a kind of money.[[cite:lp-cerrigbach-cy]]",
    "None of the objects shows any direct Roman influence: these were the treasures of the Britons themselves. The National Museum in Cardiff holds all but four of them.[[cite:lp-cerrigbach-wiki]]",
], cy=[
    "## Y llyn a’r gors",
    "Llyn bach o tua 1.8 erw rhwng Rhosneigr a’r Fali yw Llyn Cerrig Bach. Daeth y mawn o Gors yr Ynys, y gors ar ei ymyl ddeheuol. Mae’r gadwyn gaethion ei hun yn pwyso 6.66 cilogram.[[cite:lp-cerrigbach-wiki]] Efallai fod rhai o’r barrau haearn yn y celc wedi’u defnyddio fel math o arian.[[cite:lp-cerrigbach-cy]]",
    "Nid oes ôl dylanwad Rhufeinig uniongyrchol ar yr un o’r gwrthrychau: trysorau’r Brythoniaid eu hunain oedd y rhain. Mae’r Amgueddfa Genedlaethol yng Nghaerdydd yn dal pob un ond pedwar ohonynt.[[cite:lp-cerrigbach-wiki]]",
])

ADD["Tre’r Ceiri"] = dict(en=[
    "## What the visitors said",
    "Thomas Pennant, who came here in the eighteenth century, called Tre’r Ceiri “the most perfect and magnificent, as well as the most artfully constructed British post I ever beheld”. In 1960 the archaeologist A. H. A. Hogg wrote that “in its present form the fortress is probably unique”.[[cite:lp-trerceiri-coflein]]",
    "Toby Driver of the Royal Commission writes that the original name was Tre’r Caeri, “the town of the fortresses”, and that the reading “town of the giants” came from the word cewri.[[cite:lp-trerceiri-coflein]] In 1903 Baring-Gould and Burnard cleared 32 of the huts, and in 1906 Harold Hughes cleared 32 more.[[cite:lp-trerceiri-coflein]] Most of the later D-shaped buildings held pottery of the Roman age, and it seems that Rome left the fort to the local people, the Gangani.[[cite:lp-trerceiri-coflein,lp-trerceiri-cy]]",
], cy=[
    "## Yr hyn a ddywedodd yr ymwelwyr",
    "Galwodd Thomas Pennant, a ddaeth yma yn y ddeunawfed ganrif, Dre’r Ceiri “y gaer Frythonig berffeithiaf a mwyaf godidog, a’r un a godwyd yn fwyaf celfydd, a welais erioed”. Yn 1960 ysgrifennodd yr archaeolegydd A. H. A. Hogg fod y gaer “yn ei ffurf bresennol yn unigryw, mae’n debyg”.[[cite:lp-trerceiri-coflein]]",
    "Mae Toby Driver o’r Comisiwn Brenhinol yn ysgrifennu mai Tre’r Caeri, “tref y caerau”, oedd yr enw gwreiddiol, ac mai o’r gair cewri y daeth y darlleniad “tref y cewri”.[[cite:lp-trerceiri-coflein]] Yn 1903 cliriodd Baring-Gould a Burnard 32 o’r cytiau, ac yn 1906 cliriodd Harold Hughes 32 arall.[[cite:lp-trerceiri-coflein]] Roedd crochenwaith oes y Rhufeiniaid yn y rhan fwyaf o’r adeiladau siâp D diweddarach, ac mae’n ymddangos i Rufain adael y gaer i’r bobl leol, y Gangani.[[cite:lp-trerceiri-coflein,lp-trerceiri-cy]]",
])

ADD["The peoples of Wales"] = dict(en=[
    "## The council of the Silures",
    "Under Rome the Silures ran their own district from Caerwent, through their council, the ordo. Its walls still stand, and digs have found a forum, a temple, baths, shops and comfortable houses with mosaic floors. Their own god Ocelus was matched with Mars.[[cite:silures-wiki]] When Rome left, the lands of the Silures grew into the kingdoms of Gwent, Brycheiniog and Gwynllŵg, and the kings of Gwent remembered the hero Caradog by giving his name to their sons.[[cite:silures-wiki]] Fifteen hundred years later the poet Henry Vaughan, born by the Usk, called himself “the Silurist” out of love for his land.[[cite:tu-vaughan-wiki]]",
    "## Names that lasted",
    "The other peoples were remembered too. In the Roman age the Demetae had their own town, Moridunum, “the sea fort”, which became Caerfyrddin, Carmarthen.[[cite:lp-moridunum-wiki]] The Deceangli gave their name to Tegeingl in the north-east.[[cite:ro-deceangli-wiki]] And at Penbryn in Ceredigion a stone of the early Christian centuries marks the grave of Corbalengus, proudly named as one of the Ordovices, long after Rome had gone.[[cite:st-corbalengus]]",
], cy=[
    "## Cyngor y Silwriaid",
    "Dan Rufain rheolai’r Silwriaid eu hardal eu hunain o Gaer-went, drwy eu cyngor, yr ordo. Mae ei muriau’n sefyll o hyd, ac mae cloddiadau wedi cael fforwm, teml, baddonau, siopau a thai cysurus â lloriau mosaig. Cysylltwyd eu duw eu hunain, Ocelus, â Mawrth.[[cite:silures-wiki]] Pan adawodd Rhufain, tyfodd tiroedd y Silwriaid yn deyrnasoedd Gwent, Brycheiniog a Gwynllŵg, a chofiai brenhinoedd Gwent yr arwr Caradog drwy roi ei enw i’w meibion.[[cite:silures-wiki]] Bymtheg can mlynedd yn ddiweddarach galwodd y bardd Henry Vaughan, a aned ar lan Wysg, ei hun yn “the Silurist” o gariad at ei fro.[[cite:tu-vaughan-wiki]]",
    "## Enwau a barhaodd",
    "Cofiwyd y bobloedd eraill hefyd. Yn oes y Rhufeiniaid roedd gan y Demetae eu tref eu hunain, Moridunum, “caer y môr”, a ddaeth yn Gaerfyrddin.[[cite:lp-moridunum-wiki]] Rhoddodd y Deceangli eu henw i Degeingl yn y gogledd-ddwyrain.[[cite:ro-deceangli-wiki]] Ac ym Mhenbryn yng Ngheredigion mae carreg o’r canrifoedd Cristnogol cynnar yn nodi bedd Corbalengus, a enwir yn falch yn un o’r Ordoficiaid, ymhell wedi i Rufain fynd.[[cite:st-corbalengus]]",
])

ADD["Caswallon against Caesar"] = dict(en=[
    "## Caesar’s Britain",
    "Caesar wrote down what he saw of the land he had come to conquer. He found the people countless and “their buildings exceedingly numerous”, with tin found inland and iron by the sea.[[cite:caesar-v]] He watched the British charioteers race into battle, leap down to fight on foot, and spring back to their chariots again.[[cite:caesar-v]]",
    "## The house of Beli",
    "In Welsh tradition Caswallon belonged to the house of Beli Mawr, son of Manogan, the forefather of the royal lines of Wales and the Old North. His brothers were Lludd, Nynnio and Llefelys.[[cite:pb-beli]] The peace with Caesar was made through Commius, a king from Gaul.[[cite:caswallon-wiki]]",
], cy=[
    "## Prydain Cesar",
    "Ysgrifennodd Cesar yr hyn a welodd o’r wlad yr oedd wedi dod i’w choncro. Cafodd fod y bobl yn ddirifedi a’u hadeiladau’n “niferus dros ben”, gyda thun i’w gael yn y tir a haearn ger y môr.[[cite:caesar-v]] Gwyliodd gerbydwyr y Brythoniaid yn rhuthro i’r frwydr, yn neidio i lawr i ymladd ar droed, ac yn llamu’n ôl i’w cerbydau eto.[[cite:caesar-v]]",
    "## Tŷ Beli",
    "Yn nhraddodiad Cymru perthynai Caswallon i dŷ Beli Mawr fab Manogan, cyndad llinachau brenhinol Cymru a’r Hen Ogledd. Ei frodyr oedd Lludd, Nynnio a Llefelys.[[cite:pb-beli]] Gwnaed yr heddwch â Chesar drwy Commius, brenin o Âl.[[cite:caswallon-wiki]]",
])

ADD["The druids of Môn"] = dict(en=[
    "## Twenty years of learning",
    "The Druids’ learning was long and hard. Caesar wrote that some of their pupils stayed with them for twenty years, learning by heart a great number of verses, for they would not write their teaching down. In their other business, public and private, they used Greek letters. They judged almost all disputes, and one Druid stood over all the rest.[[cite:dr-caesar]]",
], cy=[
    "## Ugain mlynedd o ddysg",
    "Roedd dysg y Derwyddon yn hir ac yn galed. Ysgrifennodd Cesar fod rhai o’u disgyblion yn aros gyda hwy am ugain mlynedd, yn dysgu ar gof nifer fawr o benillion, gan na fynnent ysgrifennu eu dysgeidiaeth. Yn eu materion eraill, cyhoeddus a phreifat, defnyddient lythrennau Groeg. Barnent bron bob anghydfod, a safai un Derwydd uwchlaw’r lleill i gyd.[[cite:dr-caesar]]",
])

ADD["The faith of Christ reaches Britain"] = dict(en=[
    "## The first bishops",
    "Two writers of about AD 200 bear witness: Tertullian of Carthage, and Origen too, wrote that the faith had reached Britain.[[cite:e3-crb-wiki]] A century later the church of Britain was strong enough to send its bishops abroad. At the Council of Arles in 314, the first church council called by a Roman emperor, three British bishops took their seats: Eborius of York, Restitutus of London and Adelfius.[[cite:e3-crb-wiki]]",
    "Wales had its own martyrs: Bede tells of Aaron and Julius, “citizens of the City of Legions”, Caerleon.[[cite:ro-bede]] And in Wales the church of the Britons never died out. When the faith faded in the east of the island under the Anglo-Saxons, it lived on without a break in Wales.[[cite:e3-crb-wiki]]",
], cy=[
    "## Yr esgobion cyntaf",
    "Mae dau awdur o tua 200 OC yn dyst: ysgrifennodd Tertullian o Garthago, ac Origen hefyd, fod y ffydd wedi cyrraedd Prydain.[[cite:e3-crb-wiki]] Ganrif yn ddiweddarach roedd eglwys Prydain yn ddigon cryf i anfon ei hesgobion dramor. Yng Nghyngor Arles yn 314, y cyngor eglwysig cyntaf a alwyd gan ymerawdwr Rhufeinig, cymerodd tri esgob o Brydain eu seddau: Eborius o Efrog, Restitutus o Lundain ac Adelfius.[[cite:e3-crb-wiki]]",
    "Roedd gan Gymru ei merthyron ei hun: mae Beda’n sôn am Aaron a Julius, “dinasyddion Dinas y Llengoedd”, Caerllion.[[cite:ro-bede]] Ac yng Nghymru ni ddarfu eglwys y Brythoniaid erioed. Pan bylodd y ffydd yn nwyrain yr ynys dan yr Eingl-Sacsoniaid, parhaodd yn ddi-dor yng Nghymru.[[cite:e3-crb-wiki]]",
])
