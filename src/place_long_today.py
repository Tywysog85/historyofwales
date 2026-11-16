"""The fuller place pages of the Age of Today (src/place_long.py explains the format). House rules
(EDITORIAL.md): kings are kings; nothing negative about the figures of Welsh history; Britons and Cymry. Every source
in CITES was read before it went in; chips from other files (ta-*, tb-*, gl-*, ib-*, pd-*) are shared across the site.
"""
from person_long_common import wp, src

CITES = {}

LONG = {}

LONG["senedd"] = dict(
    en=[
        "The Senedd building stands on the waterfront of Cardiff Bay. It is the home of Senedd Cymru, the Welsh Parliament, where Welsh and English are both official languages, and it was opened by Queen Elizabeth II on St David’s Day, 1 March 2006.[[cite:ta-seneddbldg-wiki,tb-senedd-wiki]]",
        "|| Opened | 1 March 2006[[cite:ta-seneddbldg-wiki]]",
        "|| Architects | Richard Rogers Partnership[[cite:ta-seneddbldg-wiki]]",
        "|| Members | 96, from 2026[[cite:tb-senedd-wiki]]",
        "## The parliament of Owain",
        "On 21 June 1404 Owain Glyndŵr held his first parliament at Machynlleth, and near the Parliament House he was crowned Prince of Wales, with leaders from Scotland, France and Spain present.[[cite:gl-ogs-1404,gl-mach-wiki]]",
        "## Yes for Wales",
        "On 18 September 1997 the people of Wales voted for an Assembly by a majority of 6,721. The Government of Wales Act became law on 31 July 1998 and created the National Assembly for Wales, with sixty members.[[cite:ta-yes97-wiki,ta-gowa-wiki]]",
        "## Slate, oak and light",
        "About a thousand tonnes of Welsh slate went into the building, and the members’ desks and the seats of the public gallery are of Welsh oak. A wind-driven cowl above the roof turns to air the round debating chamber, the Siambr, and the architects aimed for an open, transparent building.[[cite:ta-seneddbldg-wiki]]",
        "## A parliament that makes laws",
        "In the referendum of 3 March 2011, 63.49 per cent voted for the Assembly to make laws in all its fields. From 6 May 2020 it took the name Senedd Cymru, the Welsh Parliament. In the election of 6 May 2021 sixteen- and seventeen-year-olds voted for the first time, and from 2026 its 96 members are elected in sixteen constituencies of six members each.[[cite:ta-11-wiki,tb-senedd-wiki,tb-21-wiki]]",
        "## Visiting",
        "The first and second floors of the Senedd are open to the public, and visitors can watch the members at work in the Siambr.[[cite:ta-seneddbldg-wiki]]",
    ],
    cy=[
        "Saif adeilad y Senedd ar lan y dŵr ym Mae Caerdydd. Dyma gartref Senedd Cymru, lle mae’r Gymraeg a’r Saesneg ill dwy yn ieithoedd swyddogol, ac fe’i hagorwyd gan y Frenhines Elisabeth II ar Ddydd Gŵyl Dewi, 1 Mawrth 2006.[[cite:ta-seneddbldg-wiki,tb-senedd-wiki]]",
        "|| Agorwyd | 1 Mawrth 2006[[cite:ta-seneddbldg-wiki]]",
        "|| Penseiri | Richard Rogers Partnership[[cite:ta-seneddbldg-wiki]]",
        "|| Aelodau | 96, o 2026[[cite:tb-senedd-wiki]]",
        "## Senedd Owain",
        "Ar 21 Mehefin 1404 cynhaliodd Owain Glyndŵr ei senedd gyntaf ym Machynlleth, a ger y Senedd-dy fe’i coronwyd yn Dywysog Cymru, gydag arweinwyr o’r Alban, Ffrainc a Sbaen yn bresennol.[[cite:gl-ogs-1404,gl-mach-wiki]]",
        "## Ie dros Gymru",
        "Ar 18 Medi 1997 pleidleisiodd pobl Cymru dros Gynulliad o fwyafrif o 6,721. Daeth Deddf Llywodraeth Cymru yn gyfraith ar 31 Gorffennaf 1998 gan greu Cynulliad Cenedlaethol Cymru, â thrigain aelod.[[cite:ta-yes97-wiki,ta-gowa-wiki]]",
        "## Llechi, derw a goleuni",
        "Aeth tua mil o dunelli o lechi Cymru i’r adeilad, ac mae desgiau’r aelodau a seddau’r oriel gyhoeddus o dderw Cymru. Mae cwfl uwchben y to yn troi yn y gwynt i awyru’r siambr drafod gron, y Siambr, a nod y penseiri oedd adeilad agored, tryloyw.[[cite:ta-seneddbldg-wiki]]",
        "## Senedd sy’n deddfu",
        "Yn refferendwm 3 Mawrth 2011, pleidleisiodd 63.49 y cant i’r Cynulliad gael deddfu ym mhob un o’i feysydd. O 6 Mai 2020 cymerodd yr enw Senedd Cymru. Yn etholiad 6 Mai 2021 pleidleisiodd pobl ifanc un ar bymtheg a dwy ar bymtheg oed am y tro cyntaf, ac o 2026 etholir ei 96 aelod mewn un ar bymtheg o etholaethau o chwe aelod yr un.[[cite:ta-11-wiki,tb-senedd-wiki,tb-21-wiki]]",
        "## Ymweld",
        "Mae llawr cyntaf ac ail lawr y Senedd ar agor i’r cyhoedd, a gall ymwelwyr wylio’r aelodau wrth eu gwaith yn y Siambr.[[cite:ta-seneddbldg-wiki]]",
    ],
)

CITES["lp-stadiwm-wiki"] = wp("Millennium Stadium", "Millennium_Stadium",
                          "The Millennium Stadium (Stadiwm y Mileniwm), since 2016 the Principality Stadium, the national stadium of Wales in Cardiff, with a retractable roof and a usual capacity of 73,931, the largest stadium in Wales, beside the River Taff, owned by Millennium Stadium plc, a subsidiary of the Welsh Rugby Union; home of the Wales national rugby union team; built on the site of the National Stadium at Cardiff Arms Park for the 1999 Rugby World Cup, in which Wales was the main host and seven of the 41 matches, including the final, were played there; the design team was led by Rod Sheard, and the roof was designed by Mike Otlet of WS Atkins; it cost £121 million, £46 million from the Millennium Commission, after which it was named; first used on 26 June 1999, when Wales beat South Africa 29–19 before 29,000, the first time Wales had ever beaten the Springboks; renamed on 22 January 2016, the new name written bilingually, ‘Stadiwm Principality Stadium’; the record attendance is just over 78,000; the lower tier holds 23,154, the middle 15,626 and the upper 35,151.",
                          "Stadiwm y Mileniwm, Stadiwm Principality ers 2016, stadiwm cenedlaethol Cymru yng Nghaerdydd, â tho y gellir ei gau a lle i 73,931 fel arfer, y stadiwm mwyaf yng Nghymru, ar lan afon Taf, yn eiddo i Millennium Stadium plc, is-gwmni i Undeb Rygbi Cymru; cartref tîm rygbi’r undeb Cymru; codwyd ar safle’r Stadiwm Cenedlaethol ym Mharc yr Arfau ar gyfer Cwpan Rygbi’r Byd 1999, pan oedd Cymru’n brif wlad letyol a chwaraewyd saith o’r 41 gêm yno, gan gynnwys y rownd derfynol; Rod Sheard a arweiniodd y tîm cynllunio, a Mike Otlet o WS Atkins a gynlluniodd y to; costiodd £121 miliwn, £46 miliwn gan Gomisiwn y Mileniwm, a’i henwyd ar ei ôl; defnyddiwyd gyntaf ar 26 Mehefin 1999, pan gurodd Cymru Dde Affrica 29–19 o flaen 29,000, y tro cyntaf erioed i Gymru guro’r Springboks; ailenwyd ar 22 Ionawr 2016, a’r enw newydd yn ddwyieithog, ‘Stadiwm Principality Stadium’; mae’r dorf fwyaf ychydig dros 78,000; mae’r haen isaf yn dal 23,154, y ganol 15,626 a’r uchaf 35,151.")
LONG["stadiwm"] = dict(
    en=[
        "Stadiwm y Mileniwm, the national stadium of Wales, stands beside the Taf in the heart of Cardiff. It is the home of the Wales rugby team and the largest stadium in Wales, and its roof can close over the pitch.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "|| Opened | 26 June 1999[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "|| Seats | 73,931[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "|| Name since 2016 | Stadiwm Principality[[cite:lp-stadiwm-wiki]]",
        "## Cardiff Arms Park",
        "The stadium was built on the site of the old National Stadium at Cardiff Arms Park, and turned from west–east to north–south. It was raised for the 1999 Rugby World Cup, when Wales was the main host, and seven of its matches, the final among them, were played here.[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "## The first match",
        "On 26 June 1999 the stadium opened with Wales against South Africa before a crowd of 29,000. Wales won 29–19, the first time Wales had ever beaten the Springboks.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "## The roof",
        "The retractable roof, designed by Mike Otlet of WS Atkins, made it the second stadium in Europe with a roof that could close. The stadium cost £121 million, £46 million of it from the Millennium Commission, after which it was named.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "## The rugby of Wales",
        "The Welsh Rugby Union was founded by eleven clubs at the Castle Hotel in Neath on 12 March 1881, and the stadium belongs to a company of the WRU. From 2001 to 2006 it also held the FA Cup finals while Wembley was rebuilt.[[cite:ib-wru-wiki,ta-stadium-wiki,lp-stadiwm-wiki]]",
        "## Visiting",
        "Since 22 January 2016 the stadium has carried the bilingual name Stadiwm Principality Stadium. On big days its three tiers hold more than seventy thousand people.[[cite:lp-stadiwm-wiki]]",
    ],
    cy=[
        "Saif Stadiwm y Mileniwm, stadiwm cenedlaethol Cymru, ar lan afon Taf yng nghanol Caerdydd. Dyma gartref tîm rygbi Cymru a’r stadiwm mwyaf yng Nghymru, a gall ei do gau dros y cae.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "|| Agorwyd | 26 Mehefin 1999[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "|| Seddau | 73,931[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "|| Enw ers 2016 | Stadiwm Principality[[cite:lp-stadiwm-wiki]]",
        "## Parc yr Arfau",
        "Codwyd y stadiwm ar safle’r hen Stadiwm Cenedlaethol ym Mharc yr Arfau, a’i throi o’r gorllewin–dwyrain i’r gogledd–de. Fe’i codwyd ar gyfer Cwpan Rygbi’r Byd 1999, pan oedd Cymru’n brif wlad letyol, a chwaraewyd saith o’i gemau, gan gynnwys y rownd derfynol, yma.[[cite:ta-stadium-wiki,lp-stadiwm-wiki]]",
        "## Y gêm gyntaf",
        "Ar 26 Mehefin 1999 agorodd y stadiwm gyda Chymru yn erbyn De Affrica o flaen torf o 29,000. Enillodd Cymru 29–19, y tro cyntaf erioed i Gymru guro’r Springboks.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "## Y to",
        "Gwnaeth y to a gynlluniwyd gan Mike Otlet o WS Atkins hwn yr ail stadiwm yn Ewrop â tho y gellid ei gau. Costiodd y stadiwm £121 miliwn, £46 miliwn ohono gan Gomisiwn y Mileniwm, a’i henwyd ar ei ôl.[[cite:lp-stadiwm-wiki,ta-stadium-wiki]]",
        "## Rygbi Cymru",
        "Sefydlwyd Undeb Rygbi Cymru gan un ar ddeg o glybiau yng Ngwesty’r Castell yng Nghastell-nedd ar 12 Mawrth 1881, ac mae’r stadiwm yn eiddo i gwmni sy’n perthyn i’r Undeb. O 2001 hyd 2006 cynhaliodd hefyd rowndiau terfynol Cwpan yr FA tra ailgodwyd Wembley.[[cite:ib-wru-wiki,ta-stadium-wiki,lp-stadiwm-wiki]]",
        "## Ymweld",
        "Ers 22 Ionawr 2016 mae’r stadiwm yn dwyn yr enw dwyieithog Stadiwm Principality Stadium. Ar ddiwrnodau mawr mae ei thair haen yn dal dros saith deg mil o bobl.[[cite:lp-stadiwm-wiki]]",
    ],
)

CITES["lp-wmc-wiki"] = wp("Wales Millennium Centre", "Wales_Millennium_Centre",
                          "Wales Millennium Centre (Canolfan Mileniwm Cymru), the national arts centre of Wales in Cardiff Bay; phase 1 opened over the weekend of 26–28 November 2004, and phase 2 on 22 January 2009 with an opening concert; it houses the BBC National Orchestra and Chorus of Wales and opera, dance, theatre and literature companies, eight arts organisations in all; the Donald Gordon Theatre has 1,896 seats, BBC Hoddinott Hall 350 and the Weston Studio 250; the Urdd has a hostel there for 153 people; designed by Jonathan Adams of Percy Thomas Architects to express ‘Welshness’ and be instantly recognisable, with the Welsh materials of slate, metal, wood and glass; construction began on 25 February 2002; the slate front, with narrow windows like the strata of sea cliffs, was inspired by the cliffs of Ogmore and Southerndown; the stainless steel of the dome was made near Pontypool; the inscription above the entrance by Gwyneth Lewis is formed by windows and lit from within at night.",
                          "Canolfan Mileniwm Cymru, canolfan gelfyddydau genedlaethol Cymru ym Mae Caerdydd; agorodd y cam cyntaf dros benwythnos 26–28 Tachwedd 2004, a’r ail gam ar 22 Ionawr 2009 gyda chyngerdd agoriadol; mae’n gartref i Gerddorfa a Chorws Cenedlaethol Cymru’r BBC a chwmnïau opera, dawns, theatr a llenyddiaeth, wyth sefydliad celfyddydol i gyd; mae gan Theatr Donald Gordon 1,896 o seddau, Neuadd Hoddinott y BBC 350 a Stiwdio Weston 250; mae gan yr Urdd hostel yno i 153 o bobl; fe’i cynlluniwyd gan Jonathan Adams o Percy Thomas Architects i fynegi ‘Cymreictod’ ac i’w adnabod ar unwaith, gyda deunyddiau Cymreig llechen, metel, pren a gwydr; dechreuwyd adeiladu ar 25 Chwefror 2002; ysbrydolwyd y ffrynt llechi, â ffenestri cul fel haenau clogwyni’r môr, gan glogwyni Aberogwr a Southerndown; gwnaed dur gwrthstaen y gromen ger Pont-y-pŵl; mae arysgrif Gwyneth Lewis uwchben y fynedfa wedi’i ffurfio gan ffenestri ac yn cael ei goleuo o’r tu mewn gyda’r nos.")
LONG["wmc"] = dict(
    en=[
        "Canolfan Mileniwm Cymru, the Wales Millennium Centre, is the national arts centre of Wales in Cardiff Bay. Above its doors Gwyneth Lewis, the first National Poet of Wales, set two lines in letters of light: Creu gwir fel gwydr o ffwrnais awen, and In these stones horizons sing.[[cite:lp-wmc-wiki,ta-wmc-wiki,pd-glew-wiki]]",
        "|| Opened | 26–28 November 2004[[cite:lp-wmc-wiki,ta-wmc-wiki]]",
        "|| Architect | Jonathan Adams, Percy Thomas Architects[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "|| Donald Gordon Theatre | 1,896 seats[[cite:lp-wmc-wiki]]",
        "## A building of Wales",
        "Jonathan Adams set out to make a building that expressed Wales and could be known at once, from the Welsh materials of slate, metal, wood and glass. Building began on 25 February 2002.[[cite:lp-wmc-wiki]]",
        "## Slate from every quarry",
        "Its walls are of Welsh slate in many colours: purple from Penrhyn, blue from Cwt y Bugail, green from Nantlle, grey from Llechwedd and black from Corris. Their narrow windows were made to look like the strata of the sea cliffs at Ogmore and Southerndown, and the stainless steel of the dome was made near Pontypool.[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "## Inspiration’s furnace",
        "Gwyneth Lewis called the inscription her ‘biggest poem’. The Welsh means ‘creating truth like glass from inspiration’s furnace’, and the English, she said, ‘should not simply be a translation of the Welsh’: the slate reminded her of the horizons beyond Penarth Head.[[cite:ta-wmc-lewis]]",
        "## Home of the arts of Wales",
        "The Centre is home to Welsh National Opera, the BBC National Orchestra of Wales, National Dance Company Wales, Literature Wales and the Urdd, which keeps a hostel here for 153 people.[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "## Visiting",
        "The Centre is on Bute Place in Cardiff Bay. At night the letters of Gwyneth Lewis’s lines are lit from within.[[cite:pl-wmc-building,lp-wmc-wiki]]",
    ],
    cy=[
        "Canolfan Mileniwm Cymru yw canolfan gelfyddydau genedlaethol Cymru ym Mae Caerdydd. Uwchben ei drysau gosododd Gwyneth Lewis, Bardd Cenedlaethol cyntaf Cymru, ddwy linell mewn llythrennau o oleuni: Creu gwir fel gwydr o ffwrnais awen, ac In these stones horizons sing.[[cite:lp-wmc-wiki,ta-wmc-wiki,pd-glew-wiki]]",
        "|| Agorwyd | 26–28 Tachwedd 2004[[cite:lp-wmc-wiki,ta-wmc-wiki]]",
        "|| Pensaer | Jonathan Adams, Percy Thomas Architects[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "|| Theatr Donald Gordon | 1,896 o seddau[[cite:lp-wmc-wiki]]",
        "## Adeilad o Gymru",
        "Nod Jonathan Adams oedd gwneud adeilad a fynegai Gymru ac y gellid ei adnabod ar unwaith, o ddeunyddiau Cymreig llechen, metel, pren a gwydr. Dechreuwyd adeiladu ar 25 Chwefror 2002.[[cite:lp-wmc-wiki]]",
        "## Llechi o bob chwarel",
        "Mae ei waliau o lechi Cymru o sawl lliw: porffor o’r Penrhyn, glas o Gwt y Bugail, gwyrdd o Nantlle, llwyd o Lechwedd a du o Gorris. Gwnaed eu ffenestri cul i edrych fel haenau clogwyni’r môr yn Aberogwr a Southerndown, a gwnaed dur gwrthstaen y gromen ger Pont-y-pŵl.[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "## Ffwrnais awen",
        "Galwodd Gwyneth Lewis yr arysgrif yn ‘gerdd fwyaf’ iddi. Ni ddylai’r Saesneg, meddai, fod yn gyfieithiad o’r Gymraeg yn unig: atgoffai’r llechi hi o’r gorwelion y tu hwnt i Benarth.[[cite:ta-wmc-lewis]]",
        "## Cartref celfyddydau Cymru",
        "Mae’r Ganolfan yn gartref i Opera Cenedlaethol Cymru, Cerddorfa Genedlaethol Gymreig y BBC, Cwmni Dawns Cenedlaethol Cymru, Llenyddiaeth Cymru a’r Urdd, sy’n cadw hostel yma i 153 o bobl.[[cite:ta-wmc-wiki,lp-wmc-wiki]]",
        "## Ymweld",
        "Mae’r Ganolfan yn Stryd Bute ym Mae Caerdydd. Gyda’r nos mae llythrennau llinellau Gwyneth Lewis yn cael eu goleuo o’r tu mewn.[[cite:pl-wmc-building,lp-wmc-wiki]]",
    ],
)

CITES["lp-botanic-wiki"] = wp("National Botanic Garden of Wales", "National_Botanic_Garden_of_Wales",
                          "The National Botanic Garden of Wales (Gardd Fotaneg Genedlaethol Cymru) at Llanarthney in the Tywi valley, Carmarthenshire, a visitor attraction and a centre for botanical research and conservation, with the world’s largest single-span glasshouse; the Middleton family built a mansion here in the early 17th century; in 1789 Sir William Paxton bought the estate for £40,000 and made a water park of lakes, ponds, streams, dams, sluices, bridges and cascades, with spring water piped to the house; Samuel Pepys Cockerell designed his new Middleton Hall and Paxton’s Tower, finished in 1809 in honour of Lord Nelson and now owned by the National Trust; the park is registered Grade II*; the mansion burned in 1931; in 1978 local walkers began to raise money to revive the grounds; the Great Glasshouse by Foster and Partners stands almost on the site of Cockerell’s mansion and won the Gold Medal for Architecture at the National Eisteddfod of 2000; the garden opened to the public on 24 May 2000 and was officially opened on 21 July 2000; it covers 568 acres; its plants include the rare whitebeam Sorbus leyana; a tropical glasshouse by the Welsh architect John Belle opened in 2007; a collection of Welsh apple varieties was planted in 2015; the Waun Las national nature reserve, about 150 hectares of wildflower meadows and pastures, is reached from the garden; about 160,000 visitors in 2019.",
                          "Gardd Fotaneg Genedlaethol Cymru yn Llanarthne yn Nyffryn Tywi, Sir Gaerfyrddin, atyniad i ymwelwyr a chanolfan ymchwil a chadwraeth fotanegol, gyda thŷ gwydr un-rhychwant mwyaf y byd; cododd teulu Middleton blasty yma ddechrau’r 17eg ganrif; yn 1789 prynodd Syr William Paxton yr ystad am £40,000 a gwneud parc dŵr o lynnoedd, pyllau, nentydd, argaeau, llifddorau, pontydd a rhaeadrau, gyda dŵr ffynnon wedi’i bibellu i’r tŷ; cynlluniodd Samuel Pepys Cockerell ei Neuadd Middleton newydd a Thŵr Paxton, a orffennwyd yn 1809 er anrhydedd i’r Arglwydd Nelson ac sydd bellach yn eiddo i’r Ymddiriedolaeth Genedlaethol; mae’r parc wedi’i gofrestru’n Radd II*; llosgodd y plasty yn 1931; yn 1978 dechreuodd cerddwyr lleol godi arian i adfywio’r tiroedd; saif y Tŷ Gwydr Mawr gan Foster and Partners bron ar safle plasty Cockerell, ac enillodd y Fedal Aur am Bensaernïaeth yn Eisteddfod Genedlaethol 2000; agorodd yr ardd i’r cyhoedd ar 24 Mai 2000 a’i hagor yn swyddogol ar 21 Gorffennaf 2000; mae’n ymestyn dros 568 erw; ymhlith ei phlanhigion mae’r gerddinen wen brin Sorbus leyana; agorodd tŷ gwydr trofannol gan y pensaer o Gymro John Belle yn 2007; plannwyd casgliad o fathau o afalau Cymreig yn 2015; cyrhaeddir gwarchodfa natur genedlaethol Waun Las, tua 150 hectar o ddolydd blodau gwyllt a phorfeydd, o’r ardd; tua 160,000 o ymwelwyr yn 2019.")
LONG["botanic"] = dict(
    en=[
        "Gardd Fotaneg Genedlaethol Cymru, the National Botanic Garden of Wales, lies at Llanarthne in the Tywi valley. Its Great Glasshouse is the largest single-span glasshouse in the world, and the garden is a centre for the study and care of plants as well as a place to visit.[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "|| Opened | 24 May 2000[[cite:lp-botanic-wiki]]",
        "|| Size | 568 acres[[cite:lp-botanic-wiki]]",
        "|| Great Glasshouse | Foster and Partners[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "## Middleton Hall",
        "The Middleton family built a mansion here early in the 17th century. In 1789 Sir William Paxton bought the estate and made a water park of lakes, streams, dams, bridges and cascades, and Samuel Pepys Cockerell built him a new Middleton Hall.[[cite:lp-botanic-wiki]]",
        "## Paxton’s Tower",
        "On a hilltop above the valley Paxton raised a tower in honour of Lord Nelson, finished in 1809 and now cared for by the National Trust. The mansion itself burned in 1931, but the park is registered at Grade II*.[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "## A garden for the nation",
        "In 1978 local walkers began raising money to bring the old grounds back to life. The garden opened to the public on 24 May 2000, and Foster and Partners won the Gold Medal for Architecture at that year’s National Eisteddfod for the Great Glasshouse, which stands almost where the mansion stood.[[cite:lp-botanic-wiki]]",
        "## Plants of Wales",
        "Among the garden’s rare plants is the whitebeam Sorbus leyana, and in 2015 a collection of Welsh apple varieties was planted. A tropical glasshouse by the Welsh architect John Belle opened in 2007.[[cite:lp-botanic-wiki]]",
        "## Visiting",
        "From the garden visitors can walk into the Waun Las national nature reserve, some 150 hectares of wildflower meadows and pastures, and about 160,000 people visited in 2019.[[cite:lp-botanic-wiki]]",
    ],
    cy=[
        "Saif Gardd Fotaneg Genedlaethol Cymru yn Llanarthne yn Nyffryn Tywi. Ei Thŷ Gwydr Mawr yw’r tŷ gwydr un-rhychwant mwyaf yn y byd, ac mae’r ardd yn ganolfan i astudio a gwarchod planhigion yn ogystal â lle i ymweld ag ef.[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "|| Agorwyd | 24 Mai 2000[[cite:lp-botanic-wiki]]",
        "|| Maint | 568 erw[[cite:lp-botanic-wiki]]",
        "|| Y Tŷ Gwydr Mawr | Foster and Partners[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "## Neuadd Middleton",
        "Cododd teulu Middleton blasty yma ddechrau’r 17eg ganrif. Yn 1789 prynodd Syr William Paxton yr ystad a gwneud parc dŵr o lynnoedd, nentydd, argaeau, pontydd a rhaeadrau, a chododd Samuel Pepys Cockerell Neuadd Middleton newydd iddo.[[cite:lp-botanic-wiki]]",
        "## Tŵr Paxton",
        "Ar ben bryn uwchben y dyffryn cododd Paxton dŵr er anrhydedd i’r Arglwydd Nelson, a orffennwyd yn 1809 ac sydd bellach dan ofal yr Ymddiriedolaeth Genedlaethol. Llosgodd y plasty ei hun yn 1931, ond mae’r parc wedi’i gofrestru’n Radd II*.[[cite:lp-botanic-wiki,pl-wiki-botanic]]",
        "## Gardd i’r genedl",
        "Yn 1978 dechreuodd cerddwyr lleol godi arian i ddod â’r hen diroedd yn ôl yn fyw. Agorodd yr ardd i’r cyhoedd ar 24 Mai 2000, ac enillodd Foster and Partners y Fedal Aur am Bensaernïaeth yn Eisteddfod Genedlaethol y flwyddyn honno am y Tŷ Gwydr Mawr, sy’n sefyll bron lle safai’r plasty.[[cite:lp-botanic-wiki]]",
        "## Planhigion Cymru",
        "Ymhlith planhigion prin yr ardd mae’r gerddinen wen Sorbus leyana, ac yn 2015 plannwyd casgliad o fathau o afalau Cymreig. Agorodd tŷ gwydr trofannol gan y pensaer o Gymro John Belle yn 2007.[[cite:lp-botanic-wiki]]",
        "## Ymweld",
        "O’r ardd gall ymwelwyr gerdded i warchodfa natur genedlaethol Waun Las, tua 150 hectar o ddolydd blodau gwyllt a phorfeydd, ac ymwelodd tua 160,000 o bobl yn 2019.[[cite:lp-botanic-wiki]]",
    ],
)
