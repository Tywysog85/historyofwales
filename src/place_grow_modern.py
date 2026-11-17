"""More text for the place pages of Modern Wales (3-minute pages, Ifan, 17 November 2026: "places").
GROW[place id] = the new text, added after the text in src/place_long*.py (or, for places whose text lives elsewhere,
in src/long.py). Loaded by src/place_long.py."""
from person_long_common import wp

CITES = {}
GROW = {}

CITES["pg-llyncelyn-wiki"] = wp("Llyn Celyn", "Llyn_Celyn",
    "Llyn Celyn, built between 1960 and 1965 in the Tryweryn valley; 320 hectares, about 2.5 miles long and a mile wide, up to 140 ft deep, holding 71,200,000 cubic metres; it was first to be called Llyn Tryweryn Mawr, and in September 1964 Liverpool Corporation agreed to change the name after a letter from the Tryweryn Defence Committee; the private bill was presented in January 1957; the 36th Welsh MP, David Llywelyn, abstained; the official opening in October 1965 lasted under three minutes, as protesters cut the microphone wires and chanting drowned the speeches; the reservoir supports the flow of the Dee under the Dee Regulation Scheme, the water taken out downstream, at Huntington near Chester among other places; the dam is a rock gravity dam between Arenig Fawr and Arenig Fach; most of the water released passes through a hydro-electric plant of four turbines, run by Dŵr Cymru, generating 4.38 MW; the river below the dam is home to Canolfan Tryweryn, the National White Water Centre; the reservoir contributed to the closure of the Bala to Blaenau Ffestiniog line, passenger trains ending in 1960.",
    "Llyn Celyn, a godwyd rhwng 1960 a 1965 yng nghwm Tryweryn; 320 hectar, tua 2.5 milltir o hyd a milltir o led, hyd at 140 troedfedd o ddyfnder, yn dal 71,200,000 metr ciwbig; roedd i’w alw’n Llyn Tryweryn Mawr ar y dechrau, ac ym Medi 1964 cytunodd Corfforaeth Lerpwl i newid yr enw wedi llythyr gan Bwyllgor Amddiffyn Tryweryn; cyflwynwyd y mesur preifat yn Ionawr 1957; ymataliodd y 36ain aelod seneddol Cymreig, David Llywelyn; parhaodd yr agoriad swyddogol yn Hydref 1965 lai na thri munud, wrth i brotestwyr dorri gwifrau’r meicroffon ac i’r llafarganu foddi’r areithiau; mae’r gronfa’n cynnal llif afon Dyfrdwy dan Gynllun Rheoli’r Ddyfrdwy, a’r dŵr yn cael ei godi i lawr yr afon, yn Huntington ger Caer ymhlith mannau eraill; argae disgyrchiant o graig yw’r argae, rhwng Arenig Fawr ac Arenig Fach; mae’r rhan fwyaf o’r dŵr a ollyngir yn mynd drwy waith trydan dŵr o bedwar tyrbin, a redir gan Ddŵr Cymru, yn cynhyrchu 4.38 MW; ar yr afon islaw’r argae mae Canolfan Tryweryn, y Ganolfan Dŵr Gwyn Genedlaethol; cyfrannodd y gronfa at gau lein y Bala i Flaenau Ffestiniog, a’r trenau teithwyr yn dod i ben yn 1960.")
CITES["pg-capelcelyn-wiki"] = wp("Capel Celyn", "Capel_Celyn",
    "Capel Celyn, a rural community north-west of Bala in the Tryweryn valley; ‘capel’ is Welsh for chapel and ‘celyn’ for holly; the villagers formed the Capel Celyn Defence Committee, which campaigned through newspapers, radio and television, and marched twice to Liverpool in 1956; Elizabeth May Watkin Jones was born in Capel Celyn, where her family kept the post office, and led the protest alongside Dafydd Roberts.",
    "Capel Celyn, cymuned wledig i’r gogledd-orllewin o’r Bala yng nghwm Tryweryn; ystyr ‘capel’ yw capel a ‘celyn’ yw’r goeden gelyn; ffurfiodd y pentrefwyr Bwyllgor Amddiffyn Capel Celyn, a ymgyrchodd drwy’r papurau newydd, y radio a’r teledu, a gorymdeithio ddwywaith i Lerpwl yn 1956; ganed Elizabeth May Watkin Jones yng Nghapel Celyn, lle cadwai ei theulu’r swyddfa bost, ac arweiniodd y brotest ochr yn ochr â Dafydd Roberts.")

GROW["celyn"] = dict(en=[
    "## The holly chapel",
    "The name means the chapel of the holly. The people of the valley spoke for themselves through the newspapers, the radio and television, and in 1956 they marched to Liverpool twice; Elizabeth Watkin Jones, whose family kept the post office, was born in the village.[[cite:pg-capelcelyn-wiki]]",
    "## A lake with a Welsh name",
    "Llyn Celyn was built between 1960 and 1965. It was to have been called Llyn Tryweryn Mawr, but in September 1964, after a letter from the Tryweryn Defence Committee, Liverpool Corporation agreed to change the name.[[cite:pg-llyncelyn-wiki]]",
    "The lake covers 320 hectares, about two and a half miles long and a mile wide, and is up to 140 feet deep. Its dam stands between Arenig Fawr and Arenig Fach.[[cite:pg-llyncelyn-wiki]]",
    "## Three minutes in October",
    "At the official opening in October 1965 the people of Wales made their voice heard. Protesters cut the wires of the microphones, the chanting drowned the speeches, and the ceremony was over in less than three minutes.[[cite:pg-llyncelyn-wiki]]",
    "## The water today",
    "The lake feeds the Dee, and the water is taken out far downstream, at Huntington near Chester among other places. Most of what is let out passes through four turbines run by Dŵr Cymru, and the river below the dam is home to Canolfan Tryweryn, the National White Water Centre.[[cite:pg-llyncelyn-wiki]]",
], cy=[
    "## Capel y celyn",
    "Ystyr yr enw yw capel y celyn. Siaradodd pobl y cwm drostynt eu hunain drwy’r papurau newydd, y radio a’r teledu, ac yn 1956 aethant i orymdeithio i Lerpwl ddwywaith; ganed Elizabeth Watkin Jones, a’i theulu’n cadw’r swyddfa bost, yn y pentref.[[cite:pg-capelcelyn-wiki]]",
    "## Llyn ag enw Cymraeg",
    "Codwyd Llyn Celyn rhwng 1960 a 1965. Roedd i fod i’w alw’n Llyn Tryweryn Mawr, ond ym Medi 1964, wedi llythyr gan Bwyllgor Amddiffyn Tryweryn, cytunodd Corfforaeth Lerpwl i newid yr enw.[[cite:pg-llyncelyn-wiki]]",
    "Mae’r llyn yn 320 hectar, tua dwy filltir a hanner o hyd a milltir o led, a hyd at 140 troedfedd o ddyfnder. Saif ei argae rhwng Arenig Fawr ac Arenig Fach.[[cite:pg-llyncelyn-wiki]]",
    "## Tri munud ym mis Hydref",
    "Yn yr agoriad swyddogol yn Hydref 1965 gwnaeth pobl Cymru i’w llais gael ei glywed. Torrodd protestwyr wifrau’r meicroffonau, boddodd y llafarganu’r areithiau, ac roedd y seremoni ar ben mewn llai na thri munud.[[cite:pg-llyncelyn-wiki]]",
    "## Y dŵr heddiw",
    "Mae’r llyn yn bwydo afon Dyfrdwy, a chodir y dŵr ymhell i lawr yr afon, yn Huntington ger Caer ymhlith mannau eraill. Mae’r rhan fwyaf o’r hyn a ollyngir yn mynd drwy bedwar tyrbin a redir gan Ddŵr Cymru, ac ar yr afon islaw’r argae mae Canolfan Tryweryn, y Ganolfan Dŵr Gwyn Genedlaethol.[[cite:pg-llyncelyn-wiki]]",
])

CITES["pg-aberfanvillage-wiki"] = wp("Aberfan", "Aberfan",
    "Aberfan, a former coal-mining village in the Taff valley; until 23 August 1869, when John Nixon and his partners began the Merthyr Vale Colliery, it was two cottages and an inn used by farmers and bargemen; Bethania Welsh Independent Chapel was built in 1876, rebuilt in 1885, demolished in 1967, and a new chapel built in 1970; the Calvinistic Methodist chapel of 1876, in an Italianate style, was listed Grade II in August 1999; the former Smyrna Baptist chapel of 1877 is now a community centre; Zion Methodist chapel on Bridge Street was built in 1891; Ysgol Gynradd Gymraeg Rhyd y Grug, a Welsh-medium school, moved into the former Ynysowen Primary building; the Taff Trail passes through the village.",
    "Aberfan, cyn-bentref glofaol yng nghwm Taf; hyd 23 Awst 1869, pan ddechreuodd John Nixon a’i bartneriaid Lofa Merthyr Vale, dau fwthyn a thafarn a ddefnyddid gan ffermwyr a badwyr oedd yno; codwyd Capel Annibynnol Cymraeg Bethania yn 1876, ei ailgodi yn 1885, ei ddymchwel yn 1967, a chodwyd capel newydd yn 1970; rhestrwyd capel y Methodistiaid Calfinaidd o 1876, yn null yr Eidal, yn Radd II yn Awst 1999; mae hen gapel Bedyddwyr Smyrna o 1877 yn ganolfan gymunedol bellach; codwyd capel Methodistaidd Seion ar Bridge Street yn 1891; symudodd Ysgol Gynradd Gymraeg Rhyd y Grug i hen adeilad Ysgol Gynradd Ynysowen; mae Llwybr Taf yn mynd drwy’r pentref.")
CITES["pg-aberfandisaster-wiki"] = wp("Aberfan disaster", "Aberfan_disaster",
    "The Aberfan disaster, 21 October 1966; the slide began at 9.15 in the morning; 240 pupils attended Pantglas Junior School; a mass funeral on 27 October was attended by about 10,000 people; the Queen and the Duke of Edinburgh visited on 29 October 1966; in May 1997 they planted a tree at the memorial garden; for the fiftieth anniversary in October 2016 the Prince of Wales represented the Queen; in 2007 the Welsh Government gave £1.5 million to the Aberfan Memorial Charity and £500,000 to the Aberfan Education Charity; in August 2021 a memorial sculpture by Nathan Wyburn was placed at the Rhondda Heritage Museum; in February 2022 the cemetery, the memorial garden and the former tip area were added to the Cadw/ICOMOS register at Grade II*; the episode ‘Aberfan’ of The Crown.",
    "Trychineb Aberfan, 21 Hydref 1966; dechreuodd y llithriad am 9.15 y bore; roedd 240 o ddisgyblion yn Ysgol Iau Pantglas; mynychodd tua 10,000 o bobl angladd torfol ar 27 Hydref; ymwelodd y Frenhines a Dug Caeredin ar 29 Hydref 1966; ym Mai 1997 plannodd y ddau goeden yn yr ardd goffa; ar yr hanner canmlwyddiant yn Hydref 2016 cynrychiolodd Tywysog Cymru’r Frenhines; yn 2007 rhoddodd Llywodraeth Cymru £1.5 miliwn i Elusen Goffa Aberfan a £500,000 i Elusen Addysg Aberfan; yn Awst 2021 gosodwyd cerflun coffa gan Nathan Wyburn yn Amgueddfa Treftadaeth y Rhondda; yn Chwefror 2022 ychwanegwyd y fynwent, yr ardd goffa a hen safle’r domen at gofrestr Cadw/ICOMOS yn Radd II*; pennod ‘Aberfan’ The Crown.")

GROW["aberfan"] = dict(en=[
    "## Two cottages and an inn",
    "Until 23 August 1869 Aberfan was two cottages and an inn where farmers and bargemen called. On that day John Nixon and his partners began the Merthyr Vale Colliery, and the village grew around it.[[cite:pg-aberfanvillage-wiki]]",
    "## The chapels of Aberfan",
    "Bethania, the Welsh Independent chapel, was built in 1876 and rebuilt in 1885, and a new Bethania was built in 1970. The Calvinistic Methodist chapel of 1876 is listed Grade II, the old Smyrna Baptist chapel of 1877 is now a community centre, and Zion on Bridge Street dates from 1891.[[cite:pg-aberfanvillage-wiki]]",
    "## That morning",
    "The slide began at a quarter past nine on the morning of 21 October 1966, when 240 children were at Pantglas Junior School. On 27 October about 10,000 people came to the funeral of many of the children, and on 29 October the Queen and the Duke of Edinburgh came to Aberfan.[[cite:pg-aberfandisaster-wiki]]",
    "## Remembering",
    "In May 1997 the Queen and the Duke came back and planted a tree in the memorial garden. In 2007 the Welsh Government gave £1.5 million to the Aberfan Memorial Charity and £500,000 to the Aberfan Education Charity, and at the fiftieth anniversary the Prince of Wales represented the Queen. The television series The Crown told the story in an episode called Aberfan.[[cite:pg-aberfandisaster-wiki]]",
    "In February 2022 the cemetery, the memorial garden and the land where the tip stood were added at Grade II* to the register of historic parks and gardens in Wales. A sculpture by the Welsh artist Nathan Wyburn was placed at the Rhondda Heritage Museum in 2021.[[cite:pg-aberfandisaster-wiki]]",
    "## Aberfan today",
    "Children of the village now learn through Welsh at Ysgol Gynradd Gymraeg Rhyd y Grug, in the old Ynysowen school, and the Taff Trail for walkers and cyclists runs through the village.[[cite:pg-aberfanvillage-wiki]]",
], cy=[
    "## Dau fwthyn a thafarn",
    "Hyd 23 Awst 1869 dau fwthyn a thafarn lle galwai ffermwyr a badwyr oedd Aberfan. Y diwrnod hwnnw dechreuodd John Nixon a’i bartneriaid Lofa Merthyr Vale, a thyfodd y pentref o’i chwmpas.[[cite:pg-aberfanvillage-wiki]]",
    "## Capeli Aberfan",
    "Codwyd Bethania, capel yr Annibynwyr Cymraeg, yn 1876 a’i ailgodi yn 1885, a chodwyd Bethania newydd yn 1970. Mae capel y Methodistiaid Calfinaidd o 1876 yn rhestredig Gradd II, mae hen gapel Bedyddwyr Smyrna o 1877 yn ganolfan gymunedol bellach, ac mae Seion ar Bridge Street yn dyddio o 1891.[[cite:pg-aberfanvillage-wiki]]",
    "## Y bore hwnnw",
    "Dechreuodd y llithriad am chwarter wedi naw fore 21 Hydref 1966, pan oedd 240 o blant yn Ysgol Iau Pantglas. Ar 27 Hydref daeth tua 10,000 o bobl i angladd llawer o’r plant, ac ar 29 Hydref daeth y Frenhines a Dug Caeredin i Aberfan.[[cite:pg-aberfandisaster-wiki]]",
    "## Cofio",
    "Ym Mai 1997 daeth y Frenhines a’r Dug yn ôl a phlannu coeden yn yr ardd goffa. Yn 2007 rhoddodd Llywodraeth Cymru £1.5 miliwn i Elusen Goffa Aberfan a £500,000 i Elusen Addysg Aberfan, ac ar yr hanner canmlwyddiant cynrychiolodd Tywysog Cymru’r Frenhines. Adroddodd y gyfres deledu The Crown yr hanes mewn pennod o’r enw Aberfan.[[cite:pg-aberfandisaster-wiki]]",
    "Yn Chwefror 2022 ychwanegwyd y fynwent, yr ardd goffa a’r tir lle safai’r domen yn Radd II* at gofrestr parciau a gerddi hanesyddol Cymru. Gosodwyd cerflun gan yr arlunydd Cymreig Nathan Wyburn yn Amgueddfa Treftadaeth y Rhondda yn 2021.[[cite:pg-aberfandisaster-wiki]]",
    "## Aberfan heddiw",
    "Mae plant y pentref yn dysgu drwy’r Gymraeg bellach yn Ysgol Gynradd Gymraeg Rhyd y Grug, yn hen ysgol Ynysowen, ac mae Llwybr Taf i gerddwyr a beicwyr yn rhedeg drwy’r pentref.[[cite:pg-aberfanvillage-wiki]]",
])

CITES["pg-epynt-wiki"] = wp("Mynydd Epynt", "Mynydd_Epynt",
    "Mynydd Epynt, an upland in Powys between the upper Usk valley to the south, the Irfon valley to the north and the Wye valley to the east; a plateau between 400 and 450 m, its highest point 478 m; the Cilieni, Nant Brân, Ysgir and Honddu flow south to the Usk, and the Duhonw north-east to the Wye; made largely of Old Red Sandstone, its northern and western escarpment of Ludlow (late Silurian) rocks, with glacial till below and peat gathered in post-glacial times; in 1809 Theophilus Jones described its enclosures, cairns and stone circles; surveyed sites include Ynys Hir, Cornelau Uchaf and Twyn y Post, many of Bronze Age origin, and there are preserved medieval field systems; the four droving inns on its northern side were the Griffin Inn, Tafarn y Mynydd, the Spite Inn and the Drovers Arms; the community was Welsh-speaking, with a school, church, chapels, eisteddfodau and a Gymanfa Ganu, and a white sheet hung out told the neighbours that a family needed help; sheep still graze under communal grazing and letting licences; Disgwylfa reopened in 2009 as Canolfan Epynt; in 2004 the MOD created the Epynt Way for walkers, riders and cyclists; motorcycle road races were held here from 1948 to 1953; Gruff Rhys has a song ‘Epynt’; in June 2020 Angharad Tomos wrote of the clearing of Epynt eighty years on.",
    "Mynydd Epynt, ucheldir ym Mhowys rhwng dyffryn uchaf Wysg i’r de, dyffryn Irfon i’r gogledd a dyffryn Gwy i’r dwyrain; llwyfandir rhwng 400 a 450 m, a’i fan uchaf yn 478 m; mae’r Cilieni, Nant Brân, Ysgir a Honddu yn llifo tua’r de i Wysg, a’r Dihonw tua’r gogledd-ddwyrain i Wy; o’r Hen Dywodfaen Coch yn bennaf, a’i sgarp ogleddol a gorllewinol o greigiau Ludlow (diwedd y cyfnod Silwraidd), gyda thil rhewlifol oddi tano a mawn a gasglodd wedi’r oes iâ; yn 1809 disgrifiodd Theophilus Jones ei gaeau, ei garneddau a’i gylchoedd cerrig; mae’r safleoedd a arolygwyd yn cynnwys Ynys Hir, Cornelau Uchaf a Thwyn y Post, llawer ohonynt yn tarddu o Oes yr Efydd, ac mae systemau caeau canoloesol wedi goroesi; pedair tafarn y porthmyn ar ei ochr ogleddol oedd y Griffin, Tafarn y Mynydd, y Spite a’r Drovers Arms; Cymraeg oedd iaith y gymuned, gydag ysgol, eglwys, capeli, eisteddfodau a Chymanfa Ganu, a dywedai cynfas wen ar y lein wrth y cymdogion fod teulu angen help; mae defaid yn dal i bori dan drwyddedau pori cymunol a gosod; ailagorodd Disgwylfa yn 2009 fel Canolfan Epynt; yn 2004 creodd y Weinyddiaeth Amddiffyn Ffordd Epynt i gerddwyr, marchogion a beicwyr; cynhaliwyd rasys beiciau modur ar y ffordd yma o 1948 hyd 1953; mae gan Gruff Rhys gân ‘Epynt’; ym Mehefin 2020 ysgrifennodd Angharad Tomos am glirio Epynt bedwar ugain mlynedd yn ddiweddarach.")
CITES["pg-senta-wiki"] = wp("Sennybridge Training Area", "Sennybridge_Training_Area",
    "Sennybridge Training Area, on Mynydd Epynt near Sennybridge, Powys; about 31,000 acres of Ministry of Defence freehold land, with 6,000 acres more leased from Forest Enterprise; the third largest military training area in the United Kingdom; about 12 miles from south-west to north-east and 5 miles across.",
    "Maes Hyfforddi Pontsenni, ar Fynydd Epynt ger Pontsenni, Powys; tua 31,000 erw o dir rhydd-ddaliad y Weinyddiaeth Amddiffyn, a 6,000 erw arall ar brydles gan Forest Enterprise; y trydydd maes hyfforddi milwrol mwyaf yn y Deyrnas Unedig; tua 12 milltir o’r de-orllewin i’r gogledd-ddwyrain a 5 milltir ar draws.")

GROW["epynt"] = dict(en=[
    "## Rivers of the plateau",
    "Epynt is a plateau between 400 and 450 metres high, rising to 478 metres, built largely of Old Red Sandstone. From it the Cilieni, Nant Brân, Ysgir and Honddu run south to the Usk, and the Duhonw runs north-east to the Wye. Its northern and western edge is a steep escarpment of older rocks of the late Silurian, and peat gathered on the high ground after the Ice Age.[[cite:pg-epynt-wiki]]",
    "## Cairns and old fields",
    "In 1809 the historian Theophilus Jones described the enclosures, cairns and stone circles of the mountain. Surveys have found sites such as Ynys Hir, Cornelau Uchaf and Twyn y Post, many of them of the Bronze Age, and medieval field systems that survive to this day.[[cite:pg-epynt-wiki]]",
    "## The drovers’ inns",
    "The four droving inns on the northern side of the mountain were the Griffin Inn, Tafarn y Mynydd, the Spite Inn and the Drovers Arms, on the roads that carried the cattle of Wales to the markets of England.[[cite:pg-epynt-wiki,ep-coflein-drovers]]",
    "## A Welsh community",
    "The people of Epynt had their school, their church and chapels, their eisteddfodau and their Gymanfa Ganu, and all spoke Welsh. When a family needed help, a white sheet hung out told the neighbours, and they came.[[cite:pg-epynt-wiki]]",
    "## The range today",
    "The Sennybridge Training Area covers about 31,000 acres of the mountain, with 6,000 acres more leased, some twelve miles long and five across, the third largest military training area in the United Kingdom. Sheep still graze it under licences for communal grazing, and the old roads of the mountain carried motorcycle road races from 1948 to 1953.[[cite:pg-senta-wiki,pg-epynt-wiki]]",
    "## Remembering Epynt",
    "The Epynt Way, made by the Ministry of Defence in 2004, lets walkers, riders and cyclists go round the range, and Canolfan Epynt, the Epynt Centre, opened at Disgwylfa in 2009. Gruff Rhys sang of the mountain in his song Epynt, and in June 2020, eighty years on, Angharad Tomos wrote of the clearing.[[cite:pg-epynt-wiki]]",
], cy=[
    "## Afonydd y llwyfandir",
    "Llwyfandir rhwng 400 a 450 metr o uchder yw Epynt, yn codi i 478 metr, o’r Hen Dywodfaen Coch gan mwyaf. Ohono mae’r Cilieni, Nant Brân, Ysgir a Honddu yn rhedeg tua’r de i Wysg, a’r Dihonw tua’r gogledd-ddwyrain i Wy. Mae ei ymyl ogleddol a gorllewinol yn sgarp serth o greigiau hŷn o ddiwedd y cyfnod Silwraidd, a chasglodd mawn ar y tir uchel wedi Oes yr Iâ.[[cite:pg-epynt-wiki]]",
    "## Carneddau a hen gaeau",
    "Yn 1809 disgrifiodd yr hanesydd Theophilus Jones gaeau, carneddau a chylchoedd cerrig y mynydd. Mae arolygon wedi cael safleoedd fel Ynys Hir, Cornelau Uchaf a Thwyn y Post, llawer ohonynt o Oes yr Efydd, a systemau caeau canoloesol sydd wedi goroesi hyd heddiw.[[cite:pg-epynt-wiki]]",
    "## Tafarnau’r porthmyn",
    "Pedair tafarn y porthmyn ar ochr ogleddol y mynydd oedd y Griffin, Tafarn y Mynydd, y Spite a’r Drovers Arms, ar y ffyrdd a gariai wartheg Cymru i farchnadoedd Lloegr.[[cite:pg-epynt-wiki,ep-coflein-drovers]]",
    "## Cymuned Gymraeg",
    "Roedd gan bobl Epynt eu hysgol, eu heglwys a’u capeli, eu heisteddfodau a’u Cymanfa Ganu, a Chymraeg oedd iaith pawb. Pan oedd teulu angen help, dywedai cynfas wen ar y lein wrth y cymdogion, a deuent.[[cite:pg-epynt-wiki]]",
    "## Y maes tanio heddiw",
    "Mae Maes Hyfforddi Pontsenni yn cwmpasu tua 31,000 erw o’r mynydd, a 6,000 erw arall ar brydles, tua deuddeng milltir o hyd a phump ar draws, y trydydd maes hyfforddi milwrol mwyaf yn y Deyrnas Unedig. Mae defaid yn dal i’w bori dan drwyddedau pori cymunol, a chariodd hen ffyrdd y mynydd rasys beiciau modur o 1948 hyd 1953.[[cite:pg-senta-wiki,pg-epynt-wiki]]",
    "## Cofio Epynt",
    "Mae Ffordd Epynt, a wnaed gan y Weinyddiaeth Amddiffyn yn 2004, yn gadael i gerddwyr, marchogion a beicwyr fynd o amgylch y maes, ac agorodd Canolfan Epynt yn Nisgwylfa yn 2009. Canodd Gruff Rhys am y mynydd yn ei gân Epynt, ac ym Mehefin 2020, bedwar ugain mlynedd yn ddiweddarach, ysgrifennodd Angharad Tomos am y clirio.[[cite:pg-epynt-wiki]]",
])

CITES["pg-llangollentown-wiki"] = wp("Llangollen", "Llangollen",
    "Llangollen, a town on the Dee in Denbighshire; 3,603 people in 2021; the railway from Ruabon reached the town by 1865, closed to passengers early in 1965 and to goods in April 1969, and ten miles from Llangollen to Corwen are now a heritage railway, where the Rainhill trials were staged again in 2002; the Ladies of Llangollen, Sarah Ponsonby (1755–1831) and Eleanor Butler (1739–1829), and their maid Mary Carryl share a memorial in the church; the canal runs unusually fast for an artificial waterway, up to 2 miles an hour, and the 1.7 miles from the wharf to the Horseshoe Falls can be travelled only by a horse-drawn boat; Castell Dinas Brân stands on the north side of the town above the Eglwyseg Rocks; the Llangollen Fringe is an independent arts festival held in July in the town hall; its people include the poets Huw Morus (1622–1709), Eos Ceiriog, and Gruffudd Hiraethog (d. 1564).",
    "Llangollen, tref ar afon Dyfrdwy yn sir Ddinbych; 3,603 o bobl yn 2021; cyrhaeddodd y rheilffordd o Riwabon y dref erbyn 1865, caeodd i deithwyr yn gynnar yn 1965 ac i nwyddau yn Ebrill 1969, ac mae deng milltir o Langollen i Gorwen bellach yn rheilffordd dreftadaeth, lle llwyfannwyd treialon Rainhill eto yn 2002; mae Merched Llangollen, Sarah Ponsonby (1755–1831) ac Eleanor Butler (1739–1829), a’u morwyn Mary Carryl yn rhannu cofeb yn yr eglwys; mae’r gamlas yn llifo’n anarferol o gyflym i ddyfrffordd wneud, hyd at 2 filltir yr awr, a dim ond cwch a dynnir gan geffyl a all deithio’r 1.7 milltir o’r lanfa i Raeadr y Bedol; saif Castell Dinas Brân ar ochr ogleddol y dref uwchben Creigiau Eglwyseg; gŵyl gelfyddydau annibynnol yw Ffrinj Llangollen, a gynhelir ym mis Gorffennaf yn neuadd y dref; ymhlith ei phobl mae’r beirdd Huw Morus (1622–1709), Eos Ceiriog, a Gruffudd Hiraethog (m. 1564).")

GROW["llangollen"] = dict(en=[
    "## Poets of the Dee",
    "Llangollen had 3,603 people in 2021. Among the poets linked with the town are Gruffudd Hiraethog, who died in 1564, and Huw Morus, Eos Ceiriog, who lived from 1622 to 1709.[[cite:pg-llangollentown-wiki]]",
    "## The Ladies and their maid",
    "Sarah Ponsonby and Eleanor Butler lived together at Plas Newydd for half a century, Eleanor dying in 1829 and Sarah in 1831. They share a memorial in the parish church with their faithful maid, Mary Carryl.[[cite:pg-llangollentown-wiki]]",
    "## A canal that runs",
    "For a waterway made by hand, the canal here runs unusually fast, at up to two miles an hour. The last 1.7 miles from the wharf to the Horseshoe Falls can be travelled only by a boat drawn by a horse.[[cite:pg-llangollentown-wiki]]",
    "## The railway brought back",
    "The railway from Ruabon reached the town by 1865, and it closed to passengers in 1965 and to goods in 1969. Volunteers brought ten miles of it back to life between Llangollen and Corwen, and in 2002 the famous Rainhill trials of 1829 were staged again on the line.[[cite:pg-llangollentown-wiki]]",
    "## Above the Eglwyseg Rocks",
    "Castell Dinas Brân stands on the north side of the town, above the limestone cliffs of the Eglwyseg Rocks. Each July the town hall also holds the Llangollen Fringe, an independent arts festival of its own.[[cite:pg-llangollentown-wiki]]",
], cy=[
    "## Beirdd y Ddyfrdwy",
    "Roedd gan Langollen 3,603 o bobl yn 2021. Ymhlith y beirdd sy’n gysylltiedig â’r dref mae Gruffudd Hiraethog, a fu farw yn 1564, a Huw Morus, Eos Ceiriog, a fu fyw o 1622 hyd 1709.[[cite:pg-llangollentown-wiki]]",
    "## Y Merched a’u morwyn",
    "Bu Sarah Ponsonby ac Eleanor Butler yn byw gyda’i gilydd ym Mhlas Newydd am hanner canrif, Eleanor yn marw yn 1829 a Sarah yn 1831. Maent yn rhannu cofeb yn eglwys y plwyf gyda’u morwyn ffyddlon, Mary Carryl.[[cite:pg-llangollentown-wiki]]",
    "## Camlas sy’n llifo",
    "I ddyfrffordd a wnaed â llaw, mae’r gamlas yma’n llifo’n anarferol o gyflym, hyd at ddwy filltir yr awr. Dim ond cwch a dynnir gan geffyl a all deithio’r 1.7 milltir olaf o’r lanfa i Raeadr y Bedol.[[cite:pg-llangollentown-wiki]]",
    "## Y rheilffordd yn ôl",
    "Cyrhaeddodd y rheilffordd o Riwabon y dref erbyn 1865, a chaeodd i deithwyr yn 1965 ac i nwyddau yn 1969. Daeth gwirfoddolwyr â deng milltir ohoni’n ôl yn fyw rhwng Llangollen a Chorwen, ac yn 2002 llwyfannwyd treialon enwog Rainhill 1829 eto ar y lein.[[cite:pg-llangollentown-wiki]]",
    "## Uwchben Creigiau Eglwyseg",
    "Saif Castell Dinas Brân ar ochr ogleddol y dref, uwchben clogwyni calchfaen Creigiau Eglwyseg. Bob Gorffennaf mae neuadd y dref hefyd yn cynnal Ffrinj Llangollen, gŵyl gelfyddydau annibynnol ei hun.[[cite:pg-llangollentown-wiki]]",
])

CITES["pg-trawsfynydd-wiki"] = wp("Trawsfynydd", "Trawsfynydd",
    "Trawsfynydd, Gwynedd; 973 people in 2011, more than 81% of them fluent Welsh speakers, one of the five most Welsh-speaking communities in Gwynedd; Tomen y Mur, a large Roman fort and settlement, was set up in the first century AD; Llyn Trawsfynydd was made between 1924 and 1928 to supply water to the Maentwrog hydro-electric station; the nuclear power station, finished in 1965, used the lake for cooling; the parish church of St Madryn was badly damaged by fire in 1978 and reopened in 1981; St John Roberts (1577–1610), baptised in the parish church, was canonised in 1970.",
    "Trawsfynydd, Gwynedd; 973 o bobl yn 2011, dros 81% ohonynt yn siarad Cymraeg yn rhugl, un o bum cymuned fwyaf Cymraeg Gwynedd; sefydlwyd Tomen y Mur, caer a thref Rufeinig fawr, yn y ganrif gyntaf OC; gwnaed Llyn Trawsfynydd rhwng 1924 a 1928 i gyflenwi dŵr i orsaf drydan dŵr Maentwrog; defnyddiai’r atomfa, a orffennwyd yn 1965, y llyn i oeri; difrodwyd eglwys plwyf Sant Madryn yn ddrwg gan dân yn 1978 ac ailagorodd yn 1981; cafodd Sant John Roberts (1577–1610), a fedyddiwyd yn eglwys y plwyf, ei ganoneiddio yn 1970.")
CITES["pg-heddwynfilm-wiki"] = wp("Hedd Wyn (film)", "Hedd_Wyn_(film)",
    "Hedd Wyn (1992), directed by Paul Turner, written by Alan Llwyd, with Huw Garmon as Ellis Humphrey Evans; a Welsh-language film made for S4C; nominated for the Academy Award for Best Foreign Language Film, the first Welsh-language film to be nominated; it won the Royal Television Society award for best single drama in 1992 and BAFTA Cymru awards.",
    "Hedd Wyn (1992), a gyfarwyddwyd gan Paul Turner, a ysgrifennwyd gan Alan Llwyd, gyda Huw Garmon yn Ellis Humphrey Evans; ffilm Gymraeg a wnaed i S4C; enwebwyd hi am Wobr yr Academi am y Ffilm Orau mewn Iaith Dramor, y ffilm Gymraeg gyntaf i’w henwebu; enillodd wobr y Gymdeithas Deledu Frenhinol am y ddrama unigol orau yn 1992 a gwobrau BAFTA Cymru.")

GROW["yrysgwrn"] = dict(en=[
    "## Trawsfynydd",
    "Yr Ysgwrn belongs to Trawsfynydd, which had 973 people in 2011, more than four in five of them fluent in Welsh. It is one of the five most Welsh-speaking communities in Gwynedd.[[cite:pg-trawsfynydd-wiki]]",
    "## Romans and saints",
    "Near the village stands Tomen y Mur, a great Roman fort and settlement of the first century AD. In the parish church of St Madryn, rebuilt after a fire in 1978, was baptised John Roberts, born in 1577, who was made a saint in 1970.[[cite:pg-trawsfynydd-wiki]]",
    "## The lake",
    "Below the hills lies Llyn Trawsfynydd, made between 1924 and 1928 to feed the hydro-electric station at Maentwrog. Later it cooled the nuclear power station built on its shore, which was finished in 1965.[[cite:pg-trawsfynydd-wiki]]",
    "## Hedd Wyn on the screen",
    "In 1992 the story of the shepherd poet came to the screen in Hedd Wyn, written by Alan Llwyd, directed by Paul Turner and made for S4C, with Huw Garmon as the poet. It became the first film in Welsh ever to be nominated for an Oscar.[[cite:pg-heddwynfilm-wiki]]",
    "The film won the Royal Television Society’s award for the best single drama of 1992, and awards from BAFTA Cymru too, and it carried the story of Yr Ysgwrn and the Black Chair to audiences far beyond Wales.[[cite:pg-heddwynfilm-wiki]]",
], cy=[
    "## Trawsfynydd",
    "Mae’r Ysgwrn yn rhan o Drawsfynydd, a oedd â 973 o bobl yn 2011, mwy na phedwar o bob pump ohonynt yn rhugl yn y Gymraeg. Mae’n un o bum cymuned fwyaf Cymraeg Gwynedd.[[cite:pg-trawsfynydd-wiki]]",
    "## Rhufeiniaid a seintiau",
    "Ger y pentref saif Tomen y Mur, caer a thref Rufeinig fawr o’r ganrif gyntaf OC. Yn eglwys plwyf Sant Madryn, a ailgodwyd wedi tân yn 1978, bedyddiwyd John Roberts, a aned yn 1577, a wnaed yn sant yn 1970.[[cite:pg-trawsfynydd-wiki]]",
    "## Y llyn",
    "Islaw’r bryniau mae Llyn Trawsfynydd, a wnaed rhwng 1924 a 1928 i fwydo’r orsaf drydan dŵr ym Maentwrog. Yn ddiweddarach bu’n oeri’r atomfa a godwyd ar ei lan, a orffennwyd yn 1965.[[cite:pg-trawsfynydd-wiki]]",
    "## Hedd Wyn ar y sgrin",
    "Yn 1992 daeth hanes y bardd bugail i’r sgrin yn Hedd Wyn, a ysgrifennwyd gan Alan Llwyd, a gyfarwyddwyd gan Paul Turner ac a wnaed i S4C, gyda Huw Garmon yn y bardd. Hon oedd y ffilm Gymraeg gyntaf erioed i’w henwebu am Oscar.[[cite:pg-heddwynfilm-wiki]]",
    "Enillodd y ffilm wobr y Gymdeithas Deledu Frenhinol am ddrama unigol orau 1992, a gwobrau BAFTA Cymru hefyd, a chariodd hanes yr Ysgwrn a’r Gadair Ddu i gynulleidfaoedd ymhell y tu hwnt i Gymru.[[cite:pg-heddwynfilm-wiki]]",
])

CITES["pg-penyberth2-wiki"] = wp("Penyberth", "Penyberth",
    "Penyberth, a farmhouse at Penrhos near Pwllheli, destroyed in 1936 for RAF Penrhos, an airfield and an air observer, gunnery and bombing school; the government chose Llŷn after similar sites in Northumberland and Dorset met with protests; many Welsh people were angered by the judge’s scornful treatment of the Welsh language and by the move of the trial to London; Dafydd Glyn Jones called the fire the first time in five centuries that Wales struck back at England with a measure of violence; it is known in Welsh as Llosgi’r Ysgol Fomio or Tân yn Llŷn; Penyberth was home to the Wakestock music festival from 2000 to 2014.",
    "Penyberth, ffermdy ym Mhenrhos ger Pwllheli, a ddinistriwyd yn 1936 ar gyfer RAF Penrhos, maes awyr ac ysgol arsylwyr, saethu a bomio; dewisodd y llywodraeth Lŷn wedi i safleoedd tebyg yn Northumberland a Dorset gael eu gwrthwynebu; digiodd llawer o Gymry at agwedd wawdlyd y barnwr at y Gymraeg ac at symud yr achos i Lundain; galwodd Dafydd Glyn Jones y tân y tro cyntaf ers pum canrif i Gymru daro’n ôl yn erbyn Lloegr gyda mesur o drais; fe’i gelwir yn Gymraeg yn Llosgi’r Ysgol Fomio neu Dân yn Llŷn; Penyberth fu cartref gŵyl gerddoriaeth Wakestock o 2000 hyd 2014.")
CITES["pg-valentine-wiki"] = wp("Lewis Valentine", "Lewis_Valentine",
    "Lewis Valentine, born at Llanddulas on 1 June 1893; his studies for the Baptist ministry at Bangor were cut short by the First World War; first president of Plaid Cymru, 1925–1926, followed by Saunders Lewis; Baptist pastor at Llandudno; his hymn ‘Gweddi dros Gymru’ is usually sung to Sibelius’s Finlandia; editor of the Baptist quarterly Seren Gomer from 1951 to 1975; his Dyddiadur Milwr, a soldier’s diary, appeared in 1988; he died on 1 March 1986, aged 92.",
    "Lewis Valentine, a aned yn Llanddulas ar 1 Mehefin 1893; torrwyd ar draws ei astudiaethau ar gyfer y weinidogaeth gyda’r Bedyddwyr ym Mangor gan y Rhyfel Byd Cyntaf; llywydd cyntaf Plaid Cymru, 1925–1926, a Saunders Lewis yn ei ddilyn; gweinidog gyda’r Bedyddwyr yn Llandudno; cenir ei emyn ‘Gweddi dros Gymru’ fel arfer ar Finlandia Sibelius; golygydd chwarterolyn y Bedyddwyr, Seren Gomer, o 1951 hyd 1975; ymddangosodd ei Ddyddiadur Milwr yn 1988; bu farw ar 1 Mawrth 1986, yn 92 oed.")
CITES["pg-djwilliams-wiki"] = wp("D. J. Williams (Welsh nationalist)", "D._J._Williams_(Welsh_nationalist)",
    "D. J. Williams, born on 26 June 1885 at Pen-rhiw near Llansawel, Carmarthenshire; in 1891 the family moved to Abernant, near Rhydcymerau; from 1902 he spent four years in the south Wales coalfield; he studied at Aberystwyth and at Jesus College, Oxford, and taught English at the grammar school in Fishguard for most of his life; one of the founders of Plaid Cymru in 1925; his books include Storïau’r Tir (1936, 1941, 1949), Hen Dŷ Ffarm (1953), translated into English by Waldo Williams, and Yn Chwech ar Hugain Oed (1959); he died at Rhydcymerau on 4 January 1970.",
    "D. J. Williams, a aned ar 26 Mehefin 1885 ym Mhen-rhiw ger Llansawel, sir Gaerfyrddin; yn 1891 symudodd y teulu i Abernant, ger Rhydcymerau; o 1902 treuliodd bedair blynedd ym maes glo’r de; astudiodd yn Aberystwyth ac yng Ngholeg Iesu, Rhydychen, a dysgodd Saesneg yn ysgol ramadeg Abergwaun am y rhan fwyaf o’i oes; un o sylfaenwyr Plaid Cymru yn 1925; mae ei lyfrau’n cynnwys Storïau’r Tir (1936, 1941, 1949), Hen Dŷ Ffarm (1953), a gyfieithwyd i’r Saesneg gan Waldo Williams, ac Yn Chwech ar Hugain Oed (1959); bu farw yn Rhydcymerau ar 4 Ionawr 1970.")
CITES["pg-saunders-wiki"] = wp("Saunders Lewis", "Saunders_Lewis",
    "Saunders Lewis, born at Wallasey on 15 October 1893; a founder of Plaid Genedlaethol Cymru on 5 August 1925 and its president from 1926 to 1939; his plays include Blodeuwedd and Siwan (1956); his radio lecture Tynged yr Iaith (1962) is credited with prompting the founding of Cymdeithas yr Iaith Gymraeg later that year; nominated for the Nobel Prize in Literature in 1970; he died in Cardiff on 1 September 1985.",
    "Saunders Lewis, a aned yn Wallasey ar 15 Hydref 1893; un o sylfaenwyr Plaid Genedlaethol Cymru ar 5 Awst 1925 a’i llywydd o 1926 hyd 1939; mae ei ddramâu’n cynnwys Blodeuwedd a Siwan (1956); credir i’w ddarlith radio Tynged yr Iaith (1962) ysgogi sefydlu Cymdeithas yr Iaith Gymraeg yn ddiweddarach y flwyddyn honno; enwebwyd ef am Wobr Nobel am Lenyddiaeth yn 1970; bu farw yng Nghaerdydd ar 1 Medi 1985.")

GROW["penyberth"] = dict(en=[
    "## Why Llŷn",
    "The government turned to Llŷn after plans for similar schools in Northumberland and Dorset had met with protests there. At the trial, the judge’s scorn for the Welsh language, and the moving of the case to London, angered many in Wales.[[cite:pg-penyberth2-wiki]]",
    "Dafydd Glyn Jones called the fire the first time in five centuries that Wales had struck back. In Welsh it is remembered as Llosgi’r Ysgol Fomio, the burning of the bombing school, or simply Tân yn Llŷn.[[cite:pg-penyberth2-wiki]]",
    "## Saunders Lewis",
    "Saunders Lewis was a founder of Plaid Genedlaethol Cymru on 5 August 1925 and its president from 1926 to 1939. He wrote the plays Blodeuwedd and Siwan, his radio lecture Tynged yr Iaith in 1962 led to the founding of Cymdeithas yr Iaith Gymraeg, and in 1970 he was nominated for the Nobel Prize in Literature.[[cite:pg-saunders-wiki]]",
    "## Lewis Valentine",
    "Lewis Valentine, born at Llanddulas on 1 June 1893, was the first president of Plaid Cymru and a Baptist minister at Llandudno. His hymn Gweddi dros Gymru is usually sung to the tune of Sibelius’s Finlandia, and he edited the Baptist quarterly Seren Gomer from 1951 to 1975. His soldier’s diary, Dyddiadur Milwr, appeared in 1988.[[cite:pg-valentine-wiki]]",
    "## D. J. Williams",
    "D. J. Williams, born in 1885 near Llansawel, worked four years in the coalfield before going to Aberystwyth and Oxford, and taught English at Fishguard for most of his life. His Hen Dŷ Ffarm of 1953, about his boyhood at Rhydcymerau, was put into English by Waldo Williams.[[cite:pg-djwilliams-wiki]]",
], cy=[
    "## Pam Llŷn",
    "Trodd y llywodraeth at Lŷn wedi i gynlluniau am ysgolion tebyg yn Northumberland a Dorset gael eu gwrthwynebu yno. Yn y llys, digiodd gwawd y barnwr at y Gymraeg, a symud yr achos i Lundain, lawer yng Nghymru.[[cite:pg-penyberth2-wiki]]",
    "Galwodd Dafydd Glyn Jones y tân y tro cyntaf ers pum canrif i Gymru daro’n ôl. Yn Gymraeg fe’i cofir fel Llosgi’r Ysgol Fomio, neu’n syml Tân yn Llŷn.[[cite:pg-penyberth2-wiki]]",
    "## Saunders Lewis",
    "Roedd Saunders Lewis yn un o sylfaenwyr Plaid Genedlaethol Cymru ar 5 Awst 1925 ac yn llywydd arni o 1926 hyd 1939. Ysgrifennodd y dramâu Blodeuwedd a Siwan, arweiniodd ei ddarlith radio Tynged yr Iaith yn 1962 at sefydlu Cymdeithas yr Iaith Gymraeg, ac yn 1970 fe’i henwebwyd am Wobr Nobel am Lenyddiaeth.[[cite:pg-saunders-wiki]]",
    "## Lewis Valentine",
    "Lewis Valentine, a aned yn Llanddulas ar 1 Mehefin 1893, oedd llywydd cyntaf Plaid Cymru a gweinidog gyda’r Bedyddwyr yn Llandudno. Cenir ei emyn Gweddi dros Gymru fel arfer ar dôn Finlandia Sibelius, a golygodd chwarterolyn y Bedyddwyr, Seren Gomer, o 1951 hyd 1975. Ymddangosodd ei ddyddiadur milwr, Dyddiadur Milwr, yn 1988.[[cite:pg-valentine-wiki]]",
    "## D. J. Williams",
    "Bu D. J. Williams, a aned yn 1885 ger Llansawel, yn gweithio bedair blynedd yn y maes glo cyn mynd i Aberystwyth a Rhydychen, a dysgodd Saesneg yn Abergwaun am y rhan fwyaf o’i oes. Rhoddwyd ei Hen Dŷ Ffarm o 1953, am ei fachgendod yn Rhydcymerau, yn Saesneg gan Waldo Williams.[[cite:pg-djwilliams-wiki]]",
])

CITES["pg-laugharne-wiki"] = wp("Laugharne", "Laugharne",
    "Laugharne, on the Taf estuary; Dylan Thomas called it a ‘timeless, mild, beguiling island of a town’; Brut y Tywysogion says Robert Courtemain built a castle here in 1116; in 1644 the castle was garrisoned for the king and taken for Parliament by Rowland Laugharne; the 14th-century parish church of St Martin was built by Guido de Brian, first dedicated to St Michael; the portreeve wears a gold chain of cockle shells, one added by each portreeve; the 76 senior burgesses each hold a strip of land on Hugden for life; the corporation holds a court leet twice a year and a court baron every fortnight; Dylan Thomas’s Birthday Walk is the setting of ‘Poem in October’; Laugharne is generally accepted as the model for Llareggub in Under Milk Wood; the Laugharne Weekend, a three-day arts festival, was first held in 2007; Roman bath remains were found at Island House, and a hoard of over 2,000 coins in 2006; Coygan Cave, excavated five times between 1865 and 1965, sheltered hunter-gatherers over 50,000 years ago; Mary Wollstonecraft lived here as a child, Kingsley Amis wrote The Old Devils, a Booker Prize winner, at Cliff House, and Peter Williams was born here; scenes of Keeping Faith (Un Bore Mercher) were filmed here, the town called Abercorran in the series.",
    "Talacharn, ar aber Taf; galwodd Dylan Thomas hi’n ‘ynys o dref ddi-amser, fwyn, hudolus’; dywed Brut y Tywysogion i Robert Courtemain godi castell yma yn 1116; yn 1644 daliwyd y castell dros y brenin a’i gipio dros y Senedd gan Rowland Laugharne; codwyd eglwys plwyf Sant Martin, o’r 14eg ganrif, gan Guido de Brian, a’i chysegru gyntaf i Sant Mihangel; mae’r porthfaer yn gwisgo cadwyn aur o gregyn cocos, ac mae pob porthfaer yn ychwanegu un; mae’r 76 bwrdais hynaf yn dal llain o dir ar Hugden am oes; mae’r gorfforaeth yn cynnal llys lît ddwywaith y flwyddyn a llys barwn bob pythefnos; Taith Penblwydd Dylan Thomas yw cefndir ‘Poem in October’; derbynnir yn gyffredinol mai Talacharn yw patrwm Llareggub yn Under Milk Wood; cynhaliwyd Penwythnos Talacharn, gŵyl gelfyddydau tridiau, gyntaf yn 2007; cafwyd olion baddon Rhufeinig yn Island House, a chelc o dros 2,000 o ddarnau arian yn 2006; bu Ogof Coygan, a gloddiwyd bum gwaith rhwng 1865 a 1965, yn gysgod i helwyr-gasglwyr dros 50,000 o flynyddoedd yn ôl; bu Mary Wollstonecraft yn byw yma’n blentyn, ysgrifennodd Kingsley Amis The Old Devils, enillydd Gwobr Booker, yn Cliff House, a ganed Peter Williams yma; ffilmiwyd golygfeydd Un Bore Mercher (Keeping Faith) yma, a’r dref yn Abercorran yn y gyfres.")

GROW["talacharn"] = dict(en=[
    "## Island of a town",
    "Dylan Thomas called Laugharne a ‘timeless, mild, beguiling island of a town’. It is generally taken to be the model for Llareggub in Under Milk Wood, and the path now called his Birthday Walk is the setting of his Poem in October.[[cite:pg-laugharne-wiki]]",
    "## Long before Dylan",
    "Coygan Cave nearby, dug five times between 1865 and 1965, sheltered hunters more than 50,000 years ago, the remains of a Roman bath were found at Island House, and a hoard of more than 2,000 coins came to light in 2006. Brut y Tywysogion names Robert Courtemain as the builder of the first castle in 1116.[[cite:pg-laugharne-wiki]]",
    "In 1644 the castle was held for the king, and it was taken for Parliament by Rowland Laugharne. The parish church of St Martin was built in the 14th century by Guido de Brian, and was first dedicated to St Michael.[[cite:pg-laugharne-wiki]]",
    "## A chain of cockle shells",
    "The portreeve wears a gold chain of cockle shells, and each new portreeve adds a shell to it. The 76 senior burgesses each hold a strip of land on Hugden for life, and the Corporation still holds a court leet twice a year and a court baron every fortnight.[[cite:pg-laugharne-wiki]]",
    "## Writers and festivals",
    "Peter Williams was born here, Mary Wollstonecraft lived here as a child, and Kingsley Amis wrote The Old Devils, winner of the Booker Prize, at Cliff House. Since 2007 the town has held the Laugharne Weekend, a three-day festival of the arts, and it became Abercorran in the television drama Un Bore Mercher.[[cite:pg-laugharne-wiki]]",
], cy=[
    "## Ynys o dref",
    "Galwodd Dylan Thomas Dalacharn yn ‘ynys o dref ddi-amser, fwyn, hudolus’. Fe’i derbynnir yn gyffredinol fel patrwm Llareggub yn Under Milk Wood, a’r llwybr a elwir bellach yn Daith ei Benblwydd yw cefndir ei Poem in October.[[cite:pg-laugharne-wiki]]",
    "## Ymhell cyn Dylan",
    "Bu Ogof Coygan gerllaw, a gloddiwyd bum gwaith rhwng 1865 a 1965, yn gysgod i helwyr dros 50,000 o flynyddoedd yn ôl, cafwyd olion baddon Rhufeinig yn Island House, a daeth celc o dros 2,000 o ddarnau arian i’r golwg yn 2006. Mae Brut y Tywysogion yn enwi Robert Courtemain fel codwr y castell cyntaf yn 1116.[[cite:pg-laugharne-wiki]]",
    "Yn 1644 daliwyd y castell dros y brenin, a’i gipio dros y Senedd gan Rowland Laugharne. Codwyd eglwys plwyf Sant Martin yn y 14eg ganrif gan Guido de Brian, a’i chysegru gyntaf i Sant Mihangel.[[cite:pg-laugharne-wiki]]",
    "## Cadwyn o gregyn cocos",
    "Mae’r porthfaer yn gwisgo cadwyn aur o gregyn cocos, ac mae pob porthfaer newydd yn ychwanegu cragen ati. Mae’r 76 bwrdais hynaf yn dal llain o dir ar Hugden am oes, ac mae’r Gorfforaeth yn dal i gynnal llys lît ddwywaith y flwyddyn a llys barwn bob pythefnos.[[cite:pg-laugharne-wiki]]",
    "## Awduron a gwyliau",
    "Ganed Peter Williams yma, bu Mary Wollstonecraft yn byw yma’n blentyn, ac ysgrifennodd Kingsley Amis The Old Devils, enillydd Gwobr Booker, yn Cliff House. Er 2007 mae’r dref yn cynnal Penwythnos Talacharn, gŵyl dridiau’r celfyddydau, a hi oedd Abercorran yn y ddrama deledu Un Bore Mercher.[[cite:pg-laugharne-wiki]]",
])
