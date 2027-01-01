"""Dams and Reservoirs of Wales (Ifan, 28 November 2026: "Add ... Dams and Reservoirs" to the Menu, under Places and Maps).
The hub page dams-and-reservoirs.html: the dam and reservoir place pages as cards at the top, the long reads beside them,
and the story of Welsh water below (hub rule: cards at top, story below). Each new dam page joins by adding its place id
to PLACES here (its map entry is in src/dams.py, or src/drowned.py for the first three). The list of pages still to
write is notes/dams-reservoirs-todo.md. Cites are the site's own chips (dv-, g06-, nlw-, hansard-, dw-, br-).
"""
g = {}


def setup(build_globals):
    g.update(build_globals)


PLACES = ["taf-fechan", "lliw-reservoirs", "llanishen-lisvane", "vyrnwy", "lluest-wen", "taf-fawr", "neuadd-reservoirs", "elan", "crai-reservoir", "eigiau", "llyn-fawr", "ystradfellte-reservoir", "llyn-y-fan-fach-reservoir", "alwen-reservoir", "trawsfynydd", "grwyne-fawr", "talybont-reservoir", "claerwen", "usk-reservoir", "aled-isaf-reservoir", "eglwys-nunydd", "ffestiniog-stwlan", "nant-y-moch", "llandegfedd", "celyn", "clywedog", "llys-y-fran", "brianne", "brenig", "electric-mountain", "cardiff-bay-barrage"]   # oldest first

READS = [  # (link, label EN, label CY, title EN, title CY, line EN, line CY)
    ("story-llanwddyn.html", "Long read", "Erthygl", "The Drowning of Llanwddyn and Lake Vyrnwy", "Boddi Llanwddyn a Llyn Efyrnwy",
     "The first Welsh village drowned for an English city, and the great stone dam Liverpool built below it in the 1880s.",
     "Y pentref Cymreig cyntaf a foddwyd i ddinas yn Lloegr, a’r argae maen mawr a gododd Lerpwl islaw iddo yn yr 1880au."),
    ("story-drowned-valleys.html", "Long read", "Erthygl", "Water and the drowned valleys", "Dŵr a’r cymoedd a foddwyd",
     "From Llanwddyn and Cwm Elan to Capel Celyn: the Welsh valleys drowned to give water to the cities of England.",
     "O Lanwddyn a Chwm Elan i Gapel Celyn: y cymoedd Cymreig a foddwyd i roi dŵr i ddinasoedd Lloegr."),
    ("story-tryweryn.html", "Long read", "Erthygl", "Cofiwch Dryweryn: the drowning of Capel Celyn", "Cofiwch Dryweryn: boddi Capel Celyn",
     "The village near Bala that Liverpool drowned in 1965, and how its loss changed Wales.",
     "Y pentref ger y Bala a foddodd Lerpwl yn 1965, a sut y newidiodd ei golli Gymru."),
    ("place-cofiwch-dryweryn.html", "Place", "Lle", "The Cofiwch Dryweryn wall", "Mur Cofiwch Dryweryn",
     "The ruined wall at Llanrhystud where two painted words became a national memorial.",
     "Y mur adfail yn Llanrhystud lle daeth dau air wedi’u paentio yn gofeb genedlaethol."),
]

STORY_EN = [
    "## Water From the Hills of Wales",
    "Wales is a land of rain and hills, and for a century and a half its valleys have been turned into lakes to give water to the cities. Some of those lakes now feel as if they had always been there, ringed with forest and loved by walkers and bird watchers. But under several of them lie farms, chapels and whole villages, and the story of how they were made is one of the great stories of modern Wales. On this page I gather every dam and reservoir on the site, oldest first, and below I tell how the waters came.",
    "## The Victorian Cities Look West",
    "In the nineteenth century the great cities of England grew faster than their own rivers and wells could serve them. Disease spread through crowded streets, and clean water became a matter of life and death. Their engineers looked west, to the high, wet hills of Wales, where the rain falls heavily and the valleys are deep and narrow enough to hold a lake behind a single wall.[[cite:g06-pcw-reservoirs]]",
    "Liverpool came first. In 1880 Parliament passed the Liverpool Corporation Waterworks Act, and the Corporation bought ten farms and the whole village of Llanwddyn in the hills of the Berwyn.[[cite:dv-lakevyrnwy,g06-pcw-reservoirs]] Its engineers, Thomas Hawksley and George Frederick Deacon, raised the first large masonry dam in Britain across the valley of the Efyrnwy, and when it was finished the lake behind it was the largest reservoir in Europe.[[cite:g06-cadw-lb-vyrnwydam]] The new church at Llanwddyn was consecrated in November 1888, and the next day the valves at the foot of the dam were closed. The old village, with its church, its inns and some forty houses, went under the water.[[cite:dv-lakevyrnwy,dv-coflein-llanwddyn]]",
    "Birmingham followed in the valley of the Elan, above Rhaeadr Gwy. Between 1893 and 1904 its engineers built a chain of dams, Caban Coch, Garreg Ddu, Pen-y-garreg and Craig Goch, and an aqueduct 73 miles long that carries the water to the city by gravity alone.[[cite:dv-evt-building]] Forty-four properties were lost, among them eighteen farms, a school and a church, and the houses of Cwm Elan and Nantgwyllt where the poet Shelley had stayed.[[cite:dv-evt-lost]] King Edward VII opened the works on 21 July 1904, and the Claerwen dam, opened by Queen Elizabeth II in 1952, later doubled the scheme.[[cite:dv-pcw-elan]]",
    "## Tryweryn and the Turning of Wales",
    "By the 1950s the Welsh language was giving ground in many parts of the country, and every Cymraeg-speaking community felt precious. On 22 December 1955 the people of Capel Celyn, near Bala, read in the Liverpool Daily Post that their valley was to be drowned for a new reservoir. Nobody had asked them.[[cite:nlw-tryweryn]] The whole village marched through Liverpool, led by Gwynfor Evans, but the city went on.[[cite:nlw-tryweryn]]",
    "On 3 July 1957 the House of Commons passed the Tryweryn bill at its second reading by 166 votes to 117, and not one member for Wales voted for it.[[cite:dw-dailypost-1957,hansard-tryweryn]] Llyn Celyn was opened on 21 October 1965, while hundreds of people from all over Wales stood on the hillside with their banners and sang the speeches down.[[cite:nlw-tryweryn]] Two words painted on a wall at Llanrhystud, Cofiwch Dryweryn, remember Tryweryn, and the drowning of Capel Celyn helped to set Wales on the road to a Parliament of its own.[[cite:nlw-tryweryn]]",
    "## The Reservoirs Built for Wales",
    "Not every Welsh reservoir was made for England. Through the nineteenth and twentieth centuries the towns of Wales built their own: the reservoirs of the Brecon Beacons for Cardiff, Merthyr and Newport, the lakes of the hills above Swansea, and the reservoirs of the valleys and of Anglesey. As the works of south Wales grew after the Second World War, they needed far more water than the old reservoirs could give.",
    "The answer for Swansea was Llyn Brianne, at the head of the Tywi. Built between 1968 and 1972 by the West Glamorgan Water Board, it holds back the river behind a hill of rock with a clay core, and since it was raised by a metre in 1995 and 1996 it has been the tallest dam in Britain, 91 m high.[[cite:br-coflein,br-et]] It does not send its water down a pipe. Instead the Board lets water out into the Tywi in dry weather, and the river itself carries it down the valley to Nantgaredig, near Carmarthen, where it is taken for the treatment works at Felindre.[[cite:br-coflein-nantgaredig,br-et]] At its head stands Soar-y-Mynydd, the remotest chapel in Wales.[[cite:br-soar-cn]]",
    "## Water That Makes Power",
    "The hills of Wales hold power as well as water. In the twentieth century dams were built in Eryri and mid Wales to turn falling water into electricity, and in the great pumped storage schemes the water is pumped up to a high lake at night and let down again through the turbines when the country needs power in a hurry. Even Llyn Brianne now makes electricity from the water it lets out for Swansea, through a small station built at the foot of the dam in 1996.[[cite:br-et]]",
    "## The Lakes Today",
    "Today most of the dams of Wales are cared for by Dŵr Cymru, Welsh Water, and many of the lakes are places to visit: the RSPB reserve round Llyn Efyrnwy, the visitor centre and the trails of Cwm Elan, the hillside chapel above Llyn Celyn, and the dark skies over Llyn Brianne.[[cite:g06-rspb-vyrnwy,br-abchron]] In very dry summers the old walls of Llanwddyn and Capel Celyn still come up out of the water for a while, and people go to look at the homes that were lost.[[cite:dv-shropstar-vyrnwy]]",
    "I am adding every big and historic dam and reservoir of Wales to the site, one by one, each as a full page in English and Cymraeg: the reservoirs of the Beacons and the valleys, the dams of the hydro schemes, the Cardiff Bay barrage and the lakes of the north and of Anglesey. As each one is written, it joins the cards at the top of this page.",
]

STORY_CY = [
    "## Dŵr o Fryniau Cymru",
    "Gwlad glaw a bryniau yw Cymru, ac ers canrif a hanner mae ei chymoedd wedi’u troi’n llynnoedd i roi dŵr i’r dinasoedd. Mae rhai o’r llynnoedd hynny bellach yn teimlo fel petaent wedi bod yno erioed, gyda choedwigoedd o’u cwmpas, ac yn annwyl gan gerddwyr a gwylwyr adar. Ond oddi tan sawl un ohonynt mae ffermydd, capeli a phentrefi cyfan, ac mae’r hanes am sut y’u gwnaed yn un o straeon mawr Cymru fodern. Ar y dudalen hon rwy’n casglu pob argae a chronfa ddŵr ar y wefan, yr hynaf yn gyntaf, ac isod rwy’n adrodd sut y daeth y dyfroedd.",
    "## Dinasoedd Oes Victoria yn Edrych tua’r Gorllewin",
    "Yn y bedwaredd ganrif ar bymtheg tyfodd dinasoedd mawr Lloegr yn gyflymach nag y gallai eu hafonydd a’u ffynhonnau eu hunain eu gwasanaethu. Lledodd afiechyd drwy’r strydoedd gorlawn, a daeth dŵr glân yn fater o fyw a marw. Edrychodd eu peirianwyr tua’r gorllewin, at fryniau uchel, gwlyb Cymru, lle mae’r glaw yn drwm a’r cymoedd yn ddigon dwfn a chul i ddal llyn y tu ôl i un mur.[[cite:g06-pcw-reservoirs]]",
    "Lerpwl oedd gyntaf. Yn 1880 pasiodd y Senedd Ddeddf Gweithfeydd Dŵr Corfforaeth Lerpwl, a phrynodd y Gorfforaeth ddeg fferm a phentref Llanwddyn i gyd ym mryniau’r Berwyn.[[cite:dv-lakevyrnwy,g06-pcw-reservoirs]] Cododd ei pheirianwyr, Thomas Hawksley a George Frederick Deacon, yr argae maen mawr cyntaf ym Mhrydain ar draws cwm Efyrnwy, a phan orffennwyd ef y llyn y tu ôl iddo oedd y gronfa ddŵr fwyaf yn Ewrop.[[cite:g06-cadw-lb-vyrnwydam]] Cysegrwyd yr eglwys newydd yn Llanwddyn ym mis Tachwedd 1888, a thrannoeth caewyd y falfiau wrth droed yr argae. Aeth yr hen bentref, gyda’i eglwys, ei dafarndai a rhyw ddeugain o dai, dan y dŵr.[[cite:dv-lakevyrnwy,dv-coflein-llanwddyn]]",
    "Dilynodd Birmingham yng nghwm Elan, uwchben Rhaeadr Gwy. Rhwng 1893 a 1904 cododd ei pheirianwyr gadwyn o argaeau, Caban Coch, Garreg Ddu, Pen-y-garreg a Chraig Goch, a thraphont 73 milltir o hyd sy’n cludo’r dŵr i’r ddinas drwy ddisgyrchiant yn unig.[[cite:dv-evt-building]] Collwyd pedwar deg pedwar o eiddo, yn eu plith deunaw fferm, ysgol ac eglwys, a thai Cwm Elan a Nantgwyllt lle bu’r bardd Shelley yn aros.[[cite:dv-evt-lost]] Agorodd y Brenin Edward VII y gwaith ar 21 Gorffennaf 1904, a dyblodd argae Claerwen, a agorwyd gan y Frenhines Elizabeth II yn 1952, y cynllun yn ddiweddarach.[[cite:dv-pcw-elan]]",
    "## Tryweryn a Throi Cymru",
    "Erbyn y 1950au roedd y Gymraeg yn colli tir mewn sawl rhan o’r wlad, ac roedd pob cymuned Gymraeg yn teimlo’n werthfawr. Ar 22 Rhagfyr 1955 darllenodd pobl Capel Celyn, ger y Bala, yn y Liverpool Daily Post fod eu cwm i’w foddi ar gyfer cronfa ddŵr newydd. Ni ofynnodd neb iddynt.[[cite:nlw-tryweryn]] Gorymdeithiodd y pentref cyfan drwy Lerpwl, dan arweiniad Gwynfor Evans, ond aeth y ddinas yn ei blaen.[[cite:nlw-tryweryn]]",
    "Ar 3 Gorffennaf 1957 pasiodd Tŷ’r Cyffredin fesur Tryweryn yn ei ail ddarlleniad o 166 pleidlais i 117, ac ni phleidleisiodd yr un aelod dros Gymru drosto.[[cite:dw-dailypost-1957,hansard-tryweryn]] Agorwyd Llyn Celyn ar 21 Hydref 1965, tra safai cannoedd o bobl o bob rhan o Gymru ar y llethr gyda’u baneri a chanu dros yr areithiau.[[cite:nlw-tryweryn]] Mae dau air wedi’u paentio ar fur yn Llanrhystud, Cofiwch Dryweryn, yn cofio Tryweryn, a helpodd boddi Capel Celyn i osod Cymru ar y ffordd i Senedd ei hun.[[cite:nlw-tryweryn]]",
    "## Y Cronfeydd a Godwyd i Gymru",
    "Ni wnaed pob cronfa ddŵr yng Nghymru i Loegr. Drwy’r bedwaredd ganrif ar bymtheg a’r ugeinfed ganrif cododd trefi Cymru eu rhai eu hunain: cronfeydd Bannau Brycheiniog i Gaerdydd, Merthyr a Chasnewydd, llynnoedd y bryniau uwchben Abertawe, a chronfeydd y cymoedd ac Ynys Môn. Wrth i weithfeydd de Cymru dyfu ar ôl yr Ail Ryfel Byd, roedd arnynt angen llawer mwy o ddŵr nag y gallai’r hen gronfeydd ei roi.",
    "Yr ateb i Abertawe oedd Llyn Brianne, ym mlaenau’r Tywi. Fe’i codwyd rhwng 1968 a 1972 gan Fwrdd Dŵr Gorllewin Morgannwg, ac mae’n dal yr afon yn ôl y tu ôl i fryn o graig â chraidd o glai, ac ers ei godi fetr yn 1995 a 1996 dyma’r argae talaf ym Mhrydain, 91 m o uchder.[[cite:br-coflein,br-et]] Nid yw’n anfon ei ddŵr i lawr pibell. Yn hytrach mae’r Bwrdd yn gollwng dŵr i’r Tywi mewn tywydd sych, ac mae’r afon ei hun yn ei gludo i lawr y cwm i Nantgaredig, ger Caerfyrddin, lle caiff ei gymryd i’r gwaith trin yn Felindre.[[cite:br-coflein-nantgaredig,br-et]] Yn ei ben saif Soar-y-Mynydd, y capel mwyaf anghysbell yng Nghymru.[[cite:br-soar-cn]]",
    "## Dŵr Sy’n Gwneud Pŵer",
    "Mae bryniau Cymru yn dal pŵer yn ogystal â dŵr. Yn yr ugeinfed ganrif codwyd argaeau yn Eryri a chanolbarth Cymru i droi dŵr sy’n disgyn yn drydan, ac yn y cynlluniau storio drwy bwmpio mawr pwmpir y dŵr i fyny i lyn uchel yn y nos a’i ollwng i lawr eto drwy’r tyrbinau pan fydd ar y wlad angen pŵer ar frys. Mae hyd yn oed Llyn Brianne bellach yn gwneud trydan o’r dŵr y mae’n ei ollwng i Abertawe, drwy orsaf fach a godwyd wrth droed yr argae yn 1996.[[cite:br-et]]",
    "## Y Llynnoedd Heddiw",
    "Heddiw mae’r rhan fwyaf o argaeau Cymru yng ngofal Dŵr Cymru, ac mae llawer o’r llynnoedd yn lleoedd i ymweld â nhw: gwarchodfa’r RSPB o amgylch Llyn Efyrnwy, canolfan ymwelwyr a llwybrau Cwm Elan, y capel ar y llethr uwchben Llyn Celyn, a’r awyr dywyll dros Lyn Brianne.[[cite:g06-rspb-vyrnwy,br-abchron]] Mewn hafau sych iawn mae hen furiau Llanwddyn a Chapel Celyn yn dal i godi o’r dŵr am ychydig, ac mae pobl yn mynd i edrych ar y cartrefi a gollwyd.[[cite:dv-shropstar-vyrnwy]]",
    "Rwy’n ychwanegu pob argae a chronfa ddŵr fawr a hanesyddol yng Nghymru at y wefan, fesul un, pob un yn dudalen lawn yn Saesneg a Chymraeg: cronfeydd y Bannau a’r cymoedd, argaeau’r cynlluniau trydan dŵr, morglawdd Bae Caerdydd a llynnoedd y gogledd ac Ynys Môn. Wrth i bob un gael ei hysgrifennu, mae’n ymuno â’r cardiau ar frig y dudalen hon.",
]


def _place_cards():
    D, bi, e = g["D"], g["bi"], g["e"]
    place = {p["id"]: p for p in D.PLACES}
    out = []
    for k in PLACES:
        p = place.get(k)
        if p:
            out.append(f'<a href="place-{k}.html" data-era="{p["era"]}">{g["see_pic"]([f"place-{k}.html"])}<b>{bi(p["en"], p["cy"])}</b>'
                       f'<span class="dt">{e(p.get("year", ""))}</span><span class="d">{bi(p["dEn"], p["dCy"])}</span></a>')
    return f'<div class="tp-people">{"".join(out)}</div>'


def page():
    bi, section = g["bi"], g["section"]
    reads = "".join(f'<a href="{h}"><span class="n">{bi(le, lc)}</span><b>{bi(te, tc)}</b><span class="d">{bi(de, dc)}</span></a>'
                    for h, le, lc, te, tc, de, dc in READS)
    main = (g["hero"]("industrial", f'<a href="index.html">{g["SITE"]}</a> / <a href="explore-places.html">{bi("Places Overview", "Trosolwg o’r Lleoedd")}</a>', "book",
                      "Places", "Lleoedd", "Dams and Reservoirs", "Argaeau a Chronfeydd Dŵr",
                      "Every dam and reservoir of Wales on the site, from Llyn Efyrnwy to Llyn Brianne, the tallest dam in Britain, and the story of the valleys under the water.",
                      "Pob argae a chronfa ddŵr yng Nghymru ar y wefan, o Lyn Efyrnwy i Lyn Brianne, yr argae talaf ym Mhrydain, a hanes y cymoedd dan y dŵr.", art="arches")
            + section(_place_cards(), "The Dams and Reservoirs", "Yr Argaeau a’r Cronfeydd Dŵr", top=True)
            + section(f'<div class="ref-desk tp-reads">{reads}</div>', "Read the Stories", "Darllen y Straeon")
            + section(g["prose_bi"](STORY_EN, STORY_CY, "story prose"), "The Story of Welsh Water", "Hanes Dŵr Cymru"))
    return g["page"]("dams-and-reservoirs.html", "Dams and reservoirs of Wales · History of Wales",
                     "Every Welsh dam and reservoir on the site: Lake Vyrnwy, the Elan Valley, Llyn Celyn and Llyn Brianne, the tallest dam in Britain, and the story of the drowned valleys.",
                     main, era="industrial", og_type="website", ld=g["RP"].ld_article("Dams and reservoirs of Wales", "The dams and reservoirs of Wales and the valleys under the water"),
                     track="page:dams-and-reservoirs")
