"""More text for the place pages of Modern Wales, second part (3-minute pages, Ifan, 17 November 2026: "places").
GROW[place id] = the new text, added after the text in src/place_long*.py (or, for places whose text lives elsewhere,
in src/long.py). Loaded by src/place_long.py."""
from person_long_common import wp

CITES = {}
GROW = {}

CITES["pg-llanystumdwyv-wiki"] = wp("Llanystumdwy", "Llanystumdwy",
    "Llanystumdwy, a predominantly Welsh-speaking village; the community had 2,080 people in 2011 and 1,919 in 2021, in 825 households; Clough Williams-Ellis designed Lloyd George’s grave and the village chapel, Capel Moriah, and the Lloyd George Museum is his art deco building, with an audio-visual theatre and a Victorian schoolroom; the three-arched bridge over the Afon Dwyfor, of the late 17th or early 18th century, is Grade II listed, and the initials ‘D LL G’ on its downstream parapet are claimed to be Lloyd George’s work; William George, Lloyd George’s nephew, wrote the poem on the memorial gate; the historian Jan Morris lived there for over fifty years until her death in November 2020; the playwright Wil Sam Jones is associated with the village inn, Tafarn y Plu.",
    "Llanystumdwy, pentref Cymraeg ei iaith yn bennaf; roedd gan y gymuned 2,080 o bobl yn 2011 a 1,919 yn 2021, mewn 825 o aelwydydd; cynlluniodd Clough Williams-Ellis fedd Lloyd George a chapel y pentref, Capel Moriah, ac adeilad art deco ganddo yw Amgueddfa Lloyd George, gyda theatr glyweled ac ystafell ysgol Fictoraidd; mae’r bont dri bwa dros afon Dwyfor, o ddiwedd yr 17eg ganrif neu ddechrau’r 18fed, yn rhestredig Gradd II, a honnir mai gwaith Lloyd George yw’r llythrennau ‘D LL G’ ar ei pharapet isaf; William George, nai Lloyd George, a ysgrifennodd y gerdd ar y giât goffa; bu’r hanesydd Jan Morris yn byw yno am dros hanner can mlynedd hyd ei marw yn Nhachwedd 2020; mae’r dramodydd Wil Sam Jones yn gysylltiedig â thafarn y pentref, Tafarn y Plu.")
CITES["pg-tynewydd-wiki"] = wp("Tŷ Newydd", "T%C5%B7_Newydd",
    "Tŷ Newydd, Llanystumdwy, once a farm; David Lloyd George and his wife Frances bought it in 1942 and moved in in 1944; he asked for his bed to be moved to the library and died in that room in 1945, aged 82; Clough Williams-Ellis renovated the house from the 1940s, adding the library window and a library extension of local stone, whitewashed; since 1990 it has housed the National Writing Centre of Wales, an idea first put forward by Sally Baker, and Robert Minhinnick and Gillian Clarke were tutors on its first course; courses are given in Welsh and English; listed Grade II* on 19 October 1971.",
    "Tŷ Newydd, Llanystumdwy, fferm ar un adeg; prynodd David Lloyd George a’i wraig Frances y tŷ yn 1942 a symud i mewn yn 1944; gofynnodd am symud ei wely i’r llyfrgell a bu farw yn yr ystafell honno yn 1945, yn 82 oed; adnewyddodd Clough Williams-Ellis y tŷ o’r 1940au, gan ychwanegu ffenestr y llyfrgell ac estyniad i’r llyfrgell o gerrig lleol, wedi’i wyngalchu; er 1990 mae’n gartref i Ganolfan Ysgrifennu Genedlaethol Cymru, syniad a gynigiwyd gyntaf gan Sally Baker, a Robert Minhinnick a Gillian Clarke oedd tiwtoriaid ei chwrs cyntaf; cynhelir cyrsiau yn Gymraeg ac yn Saesneg; rhestredig Gradd II* ar 19 Hydref 1971.")

GROW["llanystumdwy"] = dict(en=[
    "## A Welsh village",
    "Welsh is the everyday language of Llanystumdwy, and the community had 2,080 people in 2011 and 1,919 in 2021, in 825 households.[[cite:pg-llanystumdwyv-wiki]]",
    "## The bridge over the Dwyfor",
    "The three-arched bridge over the Dwyfor dates from the late 17th or early 18th century and is listed Grade II. The initials D LL G cut in its downstream parapet are said to be the work of the young Lloyd George himself.[[cite:pg-llanystumdwyv-wiki]]",
    "## Clough Williams-Ellis",
    "The architect Clough Williams-Ellis, the creator of Portmeirion, designed Lloyd George’s grave above the river, the village chapel, Capel Moriah, and the museum building in the art deco style. The poem on the memorial gate was written by Lloyd George’s nephew, William George.[[cite:pg-llanystumdwyv-wiki,pm-cwe-wiki]]",
    "## Tŷ Newydd",
    "Lloyd George and his wife Frances bought Tŷ Newydd, an old farmhouse in the village, in 1942 and moved in in 1944. He asked for his bed to be carried into the library, and there he died in 1945, aged 82.[[cite:pg-tynewydd-wiki]]",
    "Since 1990 Tŷ Newydd has been the National Writing Centre of Wales, with courses in Welsh and English; the poets Gillian Clarke and Robert Minhinnick taught its very first course. The house is listed Grade II*.[[cite:pg-tynewydd-wiki]]",
    "## People of the village",
    "The historian Jan Morris lived in the parish for more than fifty years, until her death in November 2020, and the playwright Wil Sam Jones is remembered at the village inn, Tafarn y Plu. Besides Highgate, the museum has a Victorian schoolroom and its own small theatre.[[cite:pg-llanystumdwyv-wiki]]",
], cy=[
    "## Pentref Cymraeg",
    "Cymraeg yw iaith bob dydd Llanystumdwy, ac roedd gan y gymuned 2,080 o bobl yn 2011 a 1,919 yn 2021, mewn 825 o aelwydydd.[[cite:pg-llanystumdwyv-wiki]]",
    "## Y bont dros y Ddwyfor",
    "Mae’r bont dri bwa dros afon Dwyfor yn dyddio o ddiwedd yr 17eg ganrif neu ddechrau’r 18fed ac yn rhestredig Gradd II. Dywedir mai gwaith y Lloyd George ifanc ei hun yw’r llythrennau D LL G a dorrwyd yn ei pharapet isaf.[[cite:pg-llanystumdwyv-wiki]]",
    "## Clough Williams-Ellis",
    "Cynlluniodd y pensaer Clough Williams-Ellis, crëwr Portmeirion, fedd Lloyd George uwchben yr afon, capel y pentref, Capel Moriah, ac adeilad yr amgueddfa yn null art deco. Nai Lloyd George, William George, a ysgrifennodd y gerdd ar y giât goffa.[[cite:pg-llanystumdwyv-wiki,pm-cwe-wiki]]",
    "## Tŷ Newydd",
    "Prynodd Lloyd George a’i wraig Frances Dŷ Newydd, hen ffermdy yn y pentref, yn 1942 a symud i mewn yn 1944. Gofynnodd am gario’i wely i’r llyfrgell, ac yno y bu farw yn 1945, yn 82 oed.[[cite:pg-tynewydd-wiki]]",
    "Er 1990 Tŷ Newydd yw Canolfan Ysgrifennu Genedlaethol Cymru, gyda chyrsiau yn Gymraeg ac yn Saesneg; y beirdd Gillian Clarke a Robert Minhinnick a ddysgodd ei chwrs cyntaf un. Mae’r tŷ yn rhestredig Gradd II*.[[cite:pg-tynewydd-wiki]]",
    "## Pobl y pentref",
    "Bu’r hanesydd Jan Morris yn byw yn y plwyf am dros hanner can mlynedd, hyd ei marw yn Nhachwedd 2020, a chofir y dramodydd Wil Sam Jones yn nhafarn y pentref, Tafarn y Plu. Yn ogystal â Highgate, mae gan yr amgueddfa ystafell ysgol Fictoraidd a’i theatr fach ei hun.[[cite:pg-llanystumdwyv-wiki]]",
])

CITES["pg-bethlehemvillage-wiki"] = wp("Bethlehem, Carmarthenshire", "Bethlehem,_Carmarthenshire",
    "Bethlehem, Carmarthenshire, in the Tywi valley north-east of Llandeilo and south-west of Llangadog; posting Christmas cards from the village first gained national attention in about 1965; Dinefwr Castle, capital of Deheubarth, and Carreg Cennen are each about 6 miles away; the A40, from London to Haverfordwest, runs across the river from the village; the band Strangelove lived just outside the village through much of 1996 and wrote their third and final album there, and their singer Patrick Duff composed songs sitting on the stones on top of Carn Goch and became great friends with the village postmaster.",
    "Bethlehem, sir Gaerfyrddin, yn nyffryn Tywi i’r gogledd-ddwyrain o Landeilo ac i’r de-orllewin o Langadog; denodd postio cardiau Nadolig o’r pentref sylw cenedlaethol gyntaf tua 1965; mae Castell Dinefwr, prifddinas Deheubarth, a Charreg Cennen tua 6 milltir i ffwrdd; mae’r A40, o Lundain i Hwlffordd, yn rhedeg yr ochr draw i’r afon o’r pentref; bu’r band Strangelove yn byw ychydig y tu allan i’r pentref am ran helaeth o 1996 ac ysgrifennu eu trydydd albwm a’u olaf yno, a chyfansoddodd eu canwr Patrick Duff ganeuon yn eistedd ar gerrig copa Carn Goch a dod yn gyfaill mawr i bostfeistr y pentref.")
CITES["pg-garngoch-wiki"] = wp("Garn Goch", "Garn_Goch",
    "Y Garn Goch, ‘the red cairn’, a hill in the national park near Bethlehem, three miles south-west of Llangadog and four miles east of Llandeilo, on the south side of the Tywi valley; made of coarse sandstones of the Ffairfach Grit Formation, of the early Ordovician; the valley below was filled by the Tywi glacier in the last ice age; part of the Fforest Fawr Geopark; two Iron Age hillforts, Y Gaer Fawr, the big fort, and Y Gaer Fach, the little fort, together the largest in southern Wales; owned and managed by the Bannau Brycheiniog National Park Authority; the whole hill is registered common land, open to walkers, and the Beacons Way passes over it from west to east towards the Black Mountain and Abergavenny.",
    "Y Garn Goch, ‘y garn goch’, bryn yn y parc cenedlaethol ger Bethlehem, tair milltir i’r de-orllewin o Langadog a phedair milltir i’r dwyrain o Landeilo, ar ochr ddeheuol dyffryn Tywi; o dywodfeini bras Ffurfiant Grut Ffair-fach, o ddechrau’r cyfnod Ordofigaidd; llanwyd y dyffryn islaw gan rewlif Tywi yn yr oes iâ olaf; rhan o Geoparc y Fforest Fawr; dwy fryngaer o Oes yr Haearn, Y Gaer Fawr a’r Gaer Fach, gyda’i gilydd y mwyaf yn ne Cymru; yn eiddo i Awdurdod Parc Cenedlaethol Bannau Brycheiniog a than ei ofal; mae’r bryn i gyd yn dir comin cofrestredig, yn agored i gerddwyr, ac mae Ffordd y Bannau yn mynd drosto o’r gorllewin i’r dwyrain tua’r Mynydd Du a’r Fenni.")

GROW["bethlehem"] = dict(en=[
    "## The red cairn",
    "Garn Goch means the red cairn. The hill stands on the south side of the Tywi valley, three miles from Llangadog and four from Llandeilo, made of coarse sandstones laid down in the early Ordovician, and in the last ice age the Tywi glacier filled the valley below.[[cite:pg-garngoch-wiki]]",
    "## Two forts",
    "On its summit are two forts of the Iron Age, Y Gaer Fawr, the big fort, and Y Gaer Fach, the little fort, which together make the largest hillfort in southern Wales. The whole hill is common land, cared for by the Bannau Brycheiniog National Park, and the Beacons Way crosses it on its road to the Black Mountain and Abergavenny.[[cite:pg-garngoch-wiki]]",
    "## Princes’ castles",
    "Bethlehem lies in the heart of the old kingdom of Deheubarth. Dinefwr Castle, its capital, and the castle of Carreg Cennen are each about six miles from the village, and across the river runs the A40, the old road west.[[cite:pg-bethlehemvillage-wiki]]",
    "## Songs on the hill",
    "For much of 1996 the band Strangelove lived just outside the village and wrote their third album here. Their singer, Patrick Duff, wrote songs sitting on the stones on top of Carn Goch, and became a great friend of the village postmaster.[[cite:pg-bethlehemvillage-wiki]]",
    "## A Christmas tradition",
    "Posting Christmas cards from Bethlehem first won the attention of the whole country in about 1965, and the custom has carried on ever since.[[cite:pg-bethlehemvillage-wiki]]",
], cy=[
    "## Y garn goch",
    "Ystyr Garn Goch yw’r garn goch. Saif y bryn ar ochr ddeheuol dyffryn Tywi, tair milltir o Langadog a phedair o Landeilo, o dywodfeini bras a osodwyd yn nechrau’r cyfnod Ordofigaidd, ac yn yr oes iâ olaf llanwodd rhewlif Tywi y dyffryn islaw.[[cite:pg-garngoch-wiki]]",
    "## Dwy gaer",
    "Ar ei gopa mae dwy gaer o Oes yr Haearn, Y Gaer Fawr a’r Gaer Fach, sydd gyda’i gilydd yn gwneud y fryngaer fwyaf yn ne Cymru. Mae’r bryn i gyd yn dir comin, dan ofal Parc Cenedlaethol Bannau Brycheiniog, ac mae Ffordd y Bannau yn ei groesi ar ei ffordd i’r Mynydd Du a’r Fenni.[[cite:pg-garngoch-wiki]]",
    "## Cestyll y tywysogion",
    "Saif Bethlehem yng nghalon hen deyrnas Deheubarth. Mae Castell Dinefwr, ei phrifddinas, a chastell Carreg Cennen tua chwe milltir yr un o’r pentref, a’r ochr draw i’r afon mae’r A40, yr hen ffordd tua’r gorllewin.[[cite:pg-bethlehemvillage-wiki]]",
    "## Caneuon ar y bryn",
    "Am ran helaeth o 1996 bu’r band Strangelove yn byw ychydig y tu allan i’r pentref ac ysgrifennu eu trydydd albwm yma. Ysgrifennodd eu canwr, Patrick Duff, ganeuon yn eistedd ar y cerrig ar gopa Carn Goch, a daeth yn gyfaill mawr i bostfeistr y pentref.[[cite:pg-bethlehemvillage-wiki]]",
    "## Traddodiad y Nadolig",
    "Enillodd postio cardiau Nadolig o Fethlehem sylw’r wlad gyfan gyntaf tua 1965, ac mae’r arfer wedi parhau byth ers hynny.[[cite:pg-bethlehemvillage-wiki]]",
])

CITES["pg-penygwryd-wiki"] = wp("Pen-y-Gwryd", "Pen-y-Gwryd",
    "Pen-y-Gwryd, a pass near the foot of Snowdon, about a mile from the head of the Llanberis Pass, at the junction of the A4086 and the A498; the Roman marching camp at the head of Dyffryn Mymbyr had a ditch about 5 ft wide and 2 ft deep and a rampart 8–9 ft wide, may have been a waypoint between Deva (Chester) and Segontium (Caernarfon), and was first excavated in 1960 by A-level history students from a London school; Caer Llugwy, an auxiliary fort of about AD 90, lies about 5.5 miles east; John Roberts of Llanberis made the farmhouse an inn and sold it in 1840 before emigrating to America; Mrs Hughes took over in 1843 and Henry Owen in 1847; Henry Owen was born at Beddgelert on 2 April 1822 and owned the freehold by 1858; in the 1920s the Lockwoods made Llyn Lockwood, a small trout lake opposite the hotel; in the Second World War Lake House School from Bexhill-on-Sea took over the hotel; the Society of Welsh Rabbits, founded in 1870, explored Snowdonia in winter; visitors included Charles and Henry Kingsley, Gladstone, Thomas Huxley and George Mallory, in 1914; the PYG track from Pen-y-Pass may be named from the hotel’s initials, though older maps call it the Pig Track, from Bwlch y Moch.",
    "Pen-y-Gwryd, bwlch wrth droed yr Wyddfa, tua milltir o ben Bwlch Llanberis, lle mae’r A4086 a’r A498 yn cwrdd; roedd gan wersyll ymdaith y Rhufeiniaid ym mhen Dyffryn Mymbyr ffos tua 5 troedfedd o led a 2 droedfedd o ddyfnder a rhagfur 8–9 troedfedd o led, efallai ei fod yn arhosfan rhwng Deva (Caer) a Segontium (Caernarfon), a’i gloddio gyntaf yn 1960 gan fyfyrwyr hanes Lefel A o ysgol yn Llundain; mae Caer Llugwy, caer gynorthwyol o tua 90 OC, tua 5.5 milltir i’r dwyrain; gwnaeth John Roberts o Lanberis y ffermdy’n dafarn a’i werthu yn 1840 cyn ymfudo i America; cymerodd Mrs Hughes drosodd yn 1843 a Henry Owen yn 1847; ganed Henry Owen ym Meddgelert ar 2 Ebrill 1822 ac roedd y rhydd-ddaliad yn eiddo iddo erbyn 1858; yn y 1920au gwnaeth y Lockwoods Lyn Lockwood, llyn brithyll bach gyferbyn â’r gwesty; yn yr Ail Ryfel Byd cymerodd Ysgol Lake House o Bexhill-on-Sea y gwesty; bu Cymdeithas y Welsh Rabbits, a sefydlwyd yn 1870, yn crwydro Eryri yn y gaeaf; ymhlith yr ymwelwyr roedd Charles a Henry Kingsley, Gladstone, Thomas Huxley a George Mallory, yn 1914; efallai fod llwybr PYG o Ben-y-Pass wedi’i enwi ar ôl llythrennau’r gwesty, er bod hen fapiau’n ei alw’n Llwybr y Moch, o Fwlch y Moch.")

GROW["penygwryd"] = dict(en=[
    "## The first innkeepers",
    "John Roberts of Llanberis made the old farmhouse an inn, and in 1840 he sold it and sailed for America. Mrs Hughes took it on in 1843, and in 1847 it passed to Henry Owen, born at Beddgelert on 2 April 1822, who owned the freehold by 1858.[[cite:pg-penygwryd-wiki]]",
    "## Famous guests",
    "Long before Everest, the inn welcomed the writers Charles and Henry Kingsley, the statesman Gladstone and the scientist Thomas Huxley, and George Mallory stayed here in 1914. In 1870 the Society of Welsh Rabbits was founded to explore the mountains of Eryri in winter.[[cite:pg-penygwryd-wiki]]",
    "## Llyn Lockwood",
    "In the 1920s the Lockwoods, who then kept the hotel, made Llyn Lockwood, the little trout lake opposite. In the Second World War a school from Bexhill-on-Sea, Lake House, moved into the hotel.[[cite:pg-penygwryd-wiki]]",
    "## The Roman camp dug again",
    "The ditch of the Roman camp was about five feet wide and its rampart eight or nine feet wide, and it may have been a halt on the road between Chester and Segontium at Caernarfon. It was first dug in 1960 by sixth-form history students from a London school.[[cite:pg-penygwryd-wiki]]",
    "## The PYG track",
    "The PYG track up Yr Wyddfa from Pen-y-Pass may take its name from the initials of the hotel, but older maps call it the Pig Track, from Bwlch y Moch, the pass of the pigs.[[cite:pg-penygwryd-wiki]]",
], cy=[
    "## Y tafarnwyr cyntaf",
    "Gwnaeth John Roberts o Lanberis yr hen ffermdy’n dafarn, ac yn 1840 fe’i gwerthodd a hwylio am America. Cymerodd Mrs Hughes hi yn 1843, ac yn 1847 aeth i Henry Owen, a aned ym Meddgelert ar 2 Ebrill 1822, ac roedd y rhydd-ddaliad yn eiddo iddo erbyn 1858.[[cite:pg-penygwryd-wiki]]",
    "## Gwesteion enwog",
    "Ymhell cyn Everest, croesawodd y dafarn yr awduron Charles a Henry Kingsley, y gwladweinydd Gladstone a’r gwyddonydd Thomas Huxley, ac arhosodd George Mallory yma yn 1914. Yn 1870 sefydlwyd Cymdeithas y Welsh Rabbits i grwydro mynyddoedd Eryri yn y gaeaf.[[cite:pg-penygwryd-wiki]]",
    "## Llyn Lockwood",
    "Yn y 1920au gwnaeth y Lockwoods, a gadwai’r gwesty bryd hynny, Lyn Lockwood, y llyn brithyll bach gyferbyn. Yn yr Ail Ryfel Byd symudodd ysgol o Bexhill-on-Sea, Lake House, i’r gwesty.[[cite:pg-penygwryd-wiki]]",
    "## Cloddio’r gwersyll Rhufeinig eto",
    "Roedd ffos y gwersyll Rhufeinig tua phum troedfedd o led a’i ragfur wyth neu naw troedfedd o led, ac efallai ei fod yn arhosfan ar y ffordd rhwng Caer a Segontium yng Nghaernarfon. Fe’i cloddiwyd gyntaf yn 1960 gan fyfyrwyr hanes y chweched dosbarth o ysgol yn Llundain.[[cite:pg-penygwryd-wiki]]",
    "## Llwybr PYG",
    "Efallai fod llwybr PYG i fyny’r Wyddfa o Ben-y-Pass yn cael ei enw o lythrennau’r gwesty, ond mae hen fapiau’n ei alw’n Llwybr y Moch, o Fwlch y Moch.[[cite:pg-penygwryd-wiki]]",
])
