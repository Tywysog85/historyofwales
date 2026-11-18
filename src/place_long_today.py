"""The fuller place pages of the Age of Today (src/place_long.py explains the format). House rules
(EDITORIAL.md): kings are kings; nothing negative about the figures of Welsh history; Britons and Cymry. Every source
in CITES was read before it went in; chips from other files (ta-*, tb-*, gl-*, ib-*, pd-*) are shared across the site.
"""
from person_long_common import wp, src

CITES = {}

LONG = {}

LONG["senedd"] = dict(
    en=[
        "The Senedd building stands on the waterfront of Cardiff Bay. It is the home of Senedd Cymru, the Welsh Parliament, where Welsh and English are both official languages, and it was opened by Queen Elizabeth II on St David’s Day, 1 March 2006.[[cite:g17-senedd-history,g08-senedd-siambr,g17-bbc-measure-vote]]",
        "|| Opened | 1 March 2006[[cite:g08-senedd-siambr,g17-senedd-history]]",
        "|| Architects | Richard Rogers and Ivan Harbour, Richard Rogers Partnership[[cite:g17-senedd-facts,g17-senedd-design]]",
        "|| Members | 96, from 2026[[cite:g08-senedd-siambr]]",
        "## The parliament of Owain",
        "On 21 June 1404 Owain Glyndŵr held his first parliament at Machynlleth, and there, by tradition near the Parliament House, he was crowned Prince of Wales, with envoys from Scotland, France and Castile present.[[cite:gl-ogs-1404,g02-bbc-wales-ch10,g02-cadw-senedddy]]",
        "## Yes for Wales",
        "On 18 September 1997 the people of Wales voted for an Assembly by a majority of 6,721. Parliament then passed the Government of Wales Act 1998, which created the National Assembly for Wales, and its first members were elected on 6 May 1999.[[cite:g17-leg-ref1997,g17-senedd-20quotes,g17-leg-gowa1998]]",
        "## Slate, oak and light",
        "Welsh slate went into the building, and the members’ desks are of Welsh oak. A funnel clad in red cedar brings daylight and fresh air down into the round debating chamber, the Siambr, and the cowl on top, inspired by ancient Persian building, turns with the wind. The building won the RIBA National Award.[[cite:g08-senedd-siambr,g17-senedd-facts]]",
        "## A parliament that makes laws",
        "In the referendum of 3 March 2011, 63.5 per cent voted for the Assembly to make laws in all its fields. In 2020 it took the name Senedd Cymru, the Welsh Parliament, and in the election of 2021 sixteen- and seventeen-year-olds voted for the first time. From 2026 its 96 members are elected every four years.[[cite:g17-bbc-ref2011,g17-senedd-ref2011-results,g17-senedd-history,tx-v16-senedd,tx-big-sen,g08-senedd-siambr]]",
        "## Visiting",
        "The Senedd is open to visitors, and more than a million people came through its doors in its first eleven years.[[cite:g17-senedd-20quotes]]",
    ],
    cy=[
        "Saif adeilad y Senedd ar lan y dŵr ym Mae Caerdydd. Dyma gartref Senedd Cymru, lle mae’r Gymraeg a’r Saesneg ill dwy yn ieithoedd swyddogol, ac fe’i hagorwyd gan y Frenhines Elisabeth II ar Ddydd Gŵyl Dewi, 1 Mawrth 2006.[[cite:g17-senedd-history,g08-senedd-siambr,g17-bbc-measure-vote]]",
        "|| Agorwyd | 1 Mawrth 2006[[cite:g08-senedd-siambr,g17-senedd-history]]",
        "|| Penseiri | Richard Rogers ac Ivan Harbour, Richard Rogers Partnership[[cite:g17-senedd-facts,g17-senedd-design]]",
        "|| Aelodau | 96, o 2026[[cite:g08-senedd-siambr]]",
        "## Senedd Owain",
        "Ar 21 Mehefin 1404 cynhaliodd Owain Glyndŵr ei senedd gyntaf ym Machynlleth, ac yno, yn ôl traddodiad ger y Senedd-dy, fe’i coronwyd yn Dywysog Cymru, gyda chenhadon o’r Alban, Ffrainc a Chastîl yn bresennol.[[cite:gl-ogs-1404,g02-bbc-wales-ch10,g02-cadw-senedddy]]",
        "## Ie dros Gymru",
        "Ar 18 Medi 1997 pleidleisiodd pobl Cymru dros Gynulliad o fwyafrif o 6,721. Yna pasiodd y Senedd yn Llundain Ddeddf Llywodraeth Cymru 1998, a greodd Gynulliad Cenedlaethol Cymru, ac etholwyd ei aelodau cyntaf ar 6 Mai 1999.[[cite:g17-leg-ref1997,g17-senedd-20quotes,g17-leg-gowa1998]]",
        "## Llechi, derw a goleuni",
        "Aeth llechi Cymru i’r adeilad, ac mae desgiau’r aelodau o dderw Cymru. Mae twndis wedi’i orchuddio â chedrwydd coch yn dod â golau dydd ac awyr iach i lawr i’r siambr drafod gron, y Siambr, ac mae’r cwfl ar ei ben, a ysbrydolwyd gan hen grefft adeiladu Persia, yn troi gyda’r gwynt. Enillodd yr adeilad Wobr Genedlaethol RIBA.[[cite:g08-senedd-siambr,g17-senedd-facts]]",
        "## Senedd sy’n deddfu",
        "Yn refferendwm 3 Mawrth 2011, pleidleisiodd 63.5 y cant i’r Cynulliad gael deddfu ym mhob un o’i feysydd. Yn 2020 cymerodd yr enw Senedd Cymru, ac yn etholiad 2021 pleidleisiodd pobl ifanc un ar bymtheg a dwy ar bymtheg oed am y tro cyntaf. O 2026 etholir ei 96 aelod bob pedair blynedd.[[cite:g17-bbc-ref2011,g17-senedd-ref2011-results,g17-senedd-history,tx-v16-senedd,tx-big-sen,g08-senedd-siambr]]",
        "## Ymweld",
        "Mae’r Senedd ar agor i ymwelwyr, a daeth mwy na miliwn o bobl drwy ei drysau yn ei un mlynedd ar ddeg gyntaf.[[cite:g17-senedd-20quotes]]",
    ],
)

CITES["lp-stadiwm-wiki"] = wp("Millennium Stadium", "Millennium_Stadium",
                          "The Millennium Stadium (Stadiwm y Mileniwm), since 2016 the Principality Stadium, the national stadium of Wales in Cardiff, with a retractable roof and a usual capacity of 73,931, the largest stadium in Wales, beside the River Taff, owned by Millennium Stadium plc, a subsidiary of the Welsh Rugby Union; home of the Wales national rugby union team; built on the site of the National Stadium at Cardiff Arms Park for the 1999 Rugby World Cup, in which Wales was the main host and seven of the 41 matches, including the final, were played there; the design team was led by Rod Sheard, and the roof was designed by Mike Otlet of WS Atkins; it cost £121 million, £46 million from the Millennium Commission, after which it was named; first used on 26 June 1999, when Wales beat South Africa 29–19 before 29,000, the first time Wales had ever beaten the Springboks; renamed on 22 January 2016, the new name written bilingually, ‘Stadiwm Principality Stadium’; the record attendance is just over 78,000; the lower tier holds 23,154, the middle 15,626 and the upper 35,151.",
                          "Stadiwm y Mileniwm, Stadiwm Principality ers 2016, stadiwm cenedlaethol Cymru yng Nghaerdydd, â tho y gellir ei gau a lle i 73,931 fel arfer, y stadiwm mwyaf yng Nghymru, ar lan afon Taf, yn eiddo i Millennium Stadium plc, is-gwmni i Undeb Rygbi Cymru; cartref tîm rygbi’r undeb Cymru; codwyd ar safle’r Stadiwm Cenedlaethol ym Mharc yr Arfau ar gyfer Cwpan Rygbi’r Byd 1999, pan oedd Cymru’n brif wlad letyol a chwaraewyd saith o’r 41 gêm yno, gan gynnwys y rownd derfynol; Rod Sheard a arweiniodd y tîm cynllunio, a Mike Otlet o WS Atkins a gynlluniodd y to; costiodd £121 miliwn, £46 miliwn gan Gomisiwn y Mileniwm, a’i henwyd ar ei ôl; defnyddiwyd gyntaf ar 26 Mehefin 1999, pan gurodd Cymru Dde Affrica 29–19 o flaen 29,000, y tro cyntaf erioed i Gymru guro’r Springboks; ailenwyd ar 22 Ionawr 2016, a’r enw newydd yn ddwyieithog, ‘Stadiwm Principality Stadium’; mae’r dorf fwyaf ychydig dros 78,000; mae’r haen isaf yn dal 23,154, y ganol 15,626 a’r uchaf 35,151.")
LONG["stadiwm"] = dict(
    en=[
        "Stadiwm y Mileniwm, the national stadium of Wales, stands in the heart of Cardiff. Owned by the Welsh Rugby Union, it is the home of Welsh rugby, and it has the only fully retractable roof on a stadium in the United Kingdom.[[cite:g17-bbc-principality,g17-stadium-history]]",
        "|| Opened | 26 June 1999[[cite:g17-bbc-stadium-1999,g17-stadium-history]]",
        "|| Seats | 74,500[[cite:g17-bbc-principality,g17-bbc-stadium-2013]]",
        "|| Name since 2016 | Stadiwm Principality[[cite:g17-bbc-principality,g17-stadium-logo]]",
        "## Cardiff Arms Park",
        "The stadium was built on the site of the old National Stadium at Cardiff Arms Park, turned through ninety degrees, after Wales won in 1995 the right to host the 1999 Rugby World Cup. Building ran late and there were plans to hold the final elsewhere, but the WRU chairman Glanmor Griffiths said the stadium would be ready, and he was right.[[cite:g17-stadium-history,g17-bbc-principality,g17-bbc-stadium-1999]]",
        "## The first match",
        "On 26 June 1999 the stadium, three-quarters complete, opened with Wales against South Africa, the world champions, before a crowd of some 27,500. Mark Taylor scored the opening try, and Wales won, the first time Wales had ever beaten the Springboks.[[cite:g17-bbc-stadium-1999,g17-stadium-history]]",
        "## The roof",
        "When it was built, the only other stadium in Europe with a roof that could close was the Amsterdam Arena. The stadium cost £121 million, £46 million of it from the Millennium Commission, after which it was named.[[cite:g17-stadium-history,g17-bbc-principality]]",
        "## The rugby of Wales",
        "The Welsh Rugby Union was founded by eleven clubs at the Castle Hotel in Neath on 12 March 1881, and the union owns the stadium. From 2001 to 2006 it also held the FA Cup finals.[[cite:g21-wru-about,g08-castlehotel-wru,g17-bbc-principality]]",
        "## Visiting",
        "Since January 2016 the stadium has carried the name Principality Stadium, with a bilingual logo, Stadiwm and Stadium. On big days its 74,500 seats are full.[[cite:g17-bbc-principality,g17-stadium-logo]]",
    ],
    cy=[
        "Saif Stadiwm y Mileniwm, stadiwm cenedlaethol Cymru, yng nghanol Caerdydd. Yn eiddo i Undeb Rygbi Cymru, dyma gartref rygbi Cymru, a dyma’r unig stadiwm yn y Deyrnas Unedig â tho y gellir ei dynnu’n ôl yn llwyr.[[cite:g17-bbc-principality,g17-stadium-history]]",
        "|| Agorwyd | 26 Mehefin 1999[[cite:g17-bbc-stadium-1999,g17-stadium-history]]",
        "|| Seddau | 74,500[[cite:g17-bbc-principality,g17-bbc-stadium-2013]]",
        "|| Enw ers 2016 | Stadiwm Principality[[cite:g17-bbc-principality,g17-stadium-logo]]",
        "## Parc yr Arfau",
        "Codwyd y stadiwm ar safle’r hen Stadiwm Cenedlaethol ym Mharc yr Arfau, wedi’i throi naw deg gradd, ar ôl i Gymru ennill yn 1995 yr hawl i gynnal Cwpan Rygbi’r Byd 1999. Roedd yr adeiladu ar ei hôl hi ac roedd cynlluniau i gynnal y rownd derfynol yn rhywle arall, ond dywedodd cadeirydd yr Undeb, Glanmor Griffiths, y byddai’r stadiwm yn barod, ac roedd yn llygad ei le.[[cite:g17-stadium-history,g17-bbc-principality,g17-bbc-stadium-1999]]",
        "## Y gêm gyntaf",
        "Ar 26 Mehefin 1999 agorodd y stadiwm, a hithau’n dri chwarter gorffenedig, gyda Chymru yn erbyn De Affrica, pencampwyr y byd, o flaen torf o tua 27,500. Sgoriodd Mark Taylor y cais cyntaf, ac enillodd Cymru, y tro cyntaf erioed i Gymru guro’r Springboks.[[cite:g17-bbc-stadium-1999,g17-stadium-history]]",
        "## Y to",
        "Pan godwyd hi, yr unig stadiwm arall yn Ewrop â tho y gellid ei gau oedd Arena Amsterdam. Costiodd y stadiwm £121 miliwn, £46 miliwn ohono gan Gomisiwn y Mileniwm, a’i henwyd ar ei ôl.[[cite:g17-stadium-history,g17-bbc-principality]]",
        "## Rygbi Cymru",
        "Sefydlwyd Undeb Rygbi Cymru gan un ar ddeg o glybiau yng Ngwesty’r Castell yng Nghastell-nedd ar 12 Mawrth 1881, a’r Undeb biau’r stadiwm. O 2001 hyd 2006 cynhaliodd hefyd rowndiau terfynol Cwpan yr FA.[[cite:g21-wru-about,g08-castlehotel-wru,g17-bbc-principality]]",
        "## Ymweld",
        "Ers Ionawr 2016 mae’r stadiwm yn dwyn yr enw Stadiwm Principality, gyda logo dwyieithog, Stadiwm a Stadium. Ar ddiwrnodau mawr mae ei 74,500 o seddau’n llawn.[[cite:g17-bbc-principality,g17-stadium-logo]]",
    ],
)

CITES["lp-wmc-wiki"] = wp("Wales Millennium Centre", "Wales_Millennium_Centre",
                          "Wales Millennium Centre (Canolfan Mileniwm Cymru), the national arts centre of Wales in Cardiff Bay; phase 1 opened over the weekend of 26–28 November 2004, and phase 2 on 22 January 2009 with an opening concert; it houses the BBC National Orchestra and Chorus of Wales and opera, dance, theatre and literature companies, eight arts organisations in all; the Donald Gordon Theatre has 1,896 seats, BBC Hoddinott Hall 350 and the Weston Studio 250; the Urdd has a hostel there for 153 people; designed by Jonathan Adams of Percy Thomas Architects to express ‘Welshness’ and be instantly recognisable, with the Welsh materials of slate, metal, wood and glass; construction began on 25 February 2002; the slate front, with narrow windows like the strata of sea cliffs, was inspired by the cliffs of Ogmore and Southerndown; the stainless steel of the dome was made near Pontypool; the inscription above the entrance by Gwyneth Lewis is formed by windows and lit from within at night.",
                          "Canolfan Mileniwm Cymru, canolfan gelfyddydau genedlaethol Cymru ym Mae Caerdydd; agorodd y cam cyntaf dros benwythnos 26–28 Tachwedd 2004, a’r ail gam ar 22 Ionawr 2009 gyda chyngerdd agoriadol; mae’n gartref i Gerddorfa a Chorws Cenedlaethol Cymru’r BBC a chwmnïau opera, dawns, theatr a llenyddiaeth, wyth sefydliad celfyddydol i gyd; mae gan Theatr Donald Gordon 1,896 o seddau, Neuadd Hoddinott y BBC 350 a Stiwdio Weston 250; mae gan yr Urdd hostel yno i 153 o bobl; fe’i cynlluniwyd gan Jonathan Adams o Percy Thomas Architects i fynegi ‘Cymreictod’ ac i’w adnabod ar unwaith, gyda deunyddiau Cymreig llechen, metel, pren a gwydr; dechreuwyd adeiladu ar 25 Chwefror 2002; ysbrydolwyd y ffrynt llechi, â ffenestri cul fel haenau clogwyni’r môr, gan glogwyni Aberogwr a Southerndown; gwnaed dur gwrthstaen y gromen ger Pont-y-pŵl; mae arysgrif Gwyneth Lewis uwchben y fynedfa wedi’i ffurfio gan ffenestri ac yn cael ei goleuo o’r tu mewn gyda’r nos.")
LONG["wmc"] = dict(
    en=[
        "Canolfan Mileniwm Cymru, the Wales Millennium Centre, is the national arts centre of Wales in Cardiff Bay. Above its doors Gwyneth Lewis, the first National Poet of Wales, set two lines in letters of light: Creu gwir fel gwydr o ffwrnais awen, and In these stones horizons sing.[[cite:g17-wmc-residents-2009,g66-bbc-glewis-arts,ta-wmc-lewis]]",
        "|| Opened | 26–28 November 2004[[cite:g17-gordon-gift,g17-am-wmc-2004]]",
        "|| Architect | Jonathan Adams[[cite:g17-bbc-adams]]",
        "|| Main auditorium | About 1,900 seats[[cite:g17-am-wmc-2004]]",
        "## A building of Wales",
        "Jonathan Adams began his designs in the spring of 1998 with photographs of the sea cliffs of south Wales, their great layered forms standing for the endurance of the nation through the ages. The Centre was built of Welsh steel, slate and wood, took two and a half years and cost £106 million.[[cite:g17-bbc-adams,g17-am-wmc-2004,g17-wmc-building]]",
        "## Slate and steel",
        "Its walls carry 2,000 tonnes of recycled Welsh slate, reclaimed from the spoil heaps of the quarries and laid in bands like the strata of the sea cliffs at Southerndown, over 4,500 tonnes of steel. The copper-coloured roof of treated stainless steel is known locally as the armadillo.[[cite:g17-wmc-building,g17-bbc-adams,pl-wmc-building]]",
        "## Inspiration’s furnace",
        "Gwyneth Lewis called the inscription her ‘biggest poem’. The Welsh means ‘creating truth like glass from inspiration’s furnace’, and the English, she said, ‘should not simply be a translation of the Welsh’: the slate reminded her of the horizons beyond Penarth Head.[[cite:ta-wmc-lewis]]",
        "## Home of the arts of Wales",
        "The Centre was built as a home for the arts of Wales, and its resident companies have included Welsh National Opera, the BBC National Orchestra of Wales, the dance company Diversions, Academi, now Literature Wales, Tŷ Cerdd and the Urdd.[[cite:g38-wmc-residents]]",
        "## Visiting",
        "The Centre is on Bute Place in Cardiff Bay, and the letters of Gwyneth Lewis’s lines are windows cut through its steel front.[[cite:pl-wmc-building,ta-wmc-lewis]]",
    ],
    cy=[
        "Canolfan Mileniwm Cymru yw canolfan gelfyddydau genedlaethol Cymru ym Mae Caerdydd. Uwchben ei drysau gosododd Gwyneth Lewis, Bardd Cenedlaethol cyntaf Cymru, ddwy linell mewn llythrennau o oleuni: Creu gwir fel gwydr o ffwrnais awen, ac In these stones horizons sing.[[cite:g17-wmc-residents-2009,g66-bbc-glewis-arts,ta-wmc-lewis]]",
        "|| Agorwyd | 26–28 Tachwedd 2004[[cite:g17-gordon-gift,g17-am-wmc-2004]]",
        "|| Pensaer | Jonathan Adams[[cite:g17-bbc-adams]]",
        "|| Prif awditoriwm | Tua 1,900 o seddau[[cite:g17-am-wmc-2004]]",
        "## Adeilad o Gymru",
        "Dechreuodd Jonathan Adams ei gynlluniau yng ngwanwyn 1998 gyda lluniau o glogwyni môr de Cymru, a’u ffurfiau haenog mawr yn cynrychioli dyfalbarhad y genedl ar hyd yr oesoedd. Codwyd y Ganolfan o ddur, llechi a phren Cymru, mewn dwy flynedd a hanner, ar gost o £106 miliwn.[[cite:g17-bbc-adams,g17-am-wmc-2004,g17-wmc-building]]",
        "## Llechi a dur",
        "Ar ei waliau mae 2,000 tunnell o lechi Cymru wedi’u hailgylchu, a gasglwyd o domenni’r chwareli a’u gosod mewn haenau fel strata clogwyni’r môr yn Southerndown, dros 4,500 tunnell o ddur. Gelwir y to lliw copr o ddur gwrthstaen yn armadilo gan bobl leol.[[cite:g17-wmc-building,g17-bbc-adams,pl-wmc-building]]",
        "## Ffwrnais awen",
        "Galwodd Gwyneth Lewis yr arysgrif yn ‘gerdd fwyaf’ iddi. Ni ddylai’r Saesneg, meddai, fod yn gyfieithiad o’r Gymraeg yn unig: atgoffai’r llechi hi o’r gorwelion y tu hwnt i Benarth.[[cite:ta-wmc-lewis]]",
        "## Cartref celfyddydau Cymru",
        "Codwyd y Ganolfan yn gartref i gelfyddydau Cymru, ac ymysg ei chwmnïau preswyl bu Opera Cenedlaethol Cymru, Cerddorfa Genedlaethol Gymreig y BBC, y cwmni dawns Diversions, yr Academi, Llenyddiaeth Cymru heddiw, Tŷ Cerdd a’r Urdd.[[cite:g38-wmc-residents]]",
        "## Ymweld",
        "Mae’r Ganolfan yn Stryd Bute ym Mae Caerdydd, ac mae llythrennau llinellau Gwyneth Lewis yn ffenestri drwy ei blaen dur.[[cite:pl-wmc-building,ta-wmc-lewis]]",
    ],
)

CITES["lp-botanic-wiki"] = wp("National Botanic Garden of Wales", "National_Botanic_Garden_of_Wales",
                          "The National Botanic Garden of Wales (Gardd Fotaneg Genedlaethol Cymru) at Llanarthney in the Tywi valley, Carmarthenshire, a visitor attraction and a centre for botanical research and conservation, with the world’s largest single-span glasshouse; the Middleton family built a mansion here in the early 17th century; in 1789 Sir William Paxton bought the estate for £40,000 and made a water park of lakes, ponds, streams, dams, sluices, bridges and cascades, with spring water piped to the house; Samuel Pepys Cockerell designed his new Middleton Hall and Paxton’s Tower, finished in 1809 in honour of Lord Nelson and now owned by the National Trust; the park is registered Grade II*; the mansion burned in 1931; in 1978 local walkers began to raise money to revive the grounds; the Great Glasshouse by Foster and Partners stands almost on the site of Cockerell’s mansion and won the Gold Medal for Architecture at the National Eisteddfod of 2000; the garden opened to the public on 24 May 2000 and was officially opened on 21 July 2000; it covers 568 acres; its plants include the rare whitebeam Sorbus leyana; a tropical glasshouse by the Welsh architect John Belle opened in 2007; a collection of Welsh apple varieties was planted in 2015; the Waun Las national nature reserve, about 150 hectares of wildflower meadows and pastures, is reached from the garden; about 160,000 visitors in 2019.",
                          "Gardd Fotaneg Genedlaethol Cymru yn Llanarthne yn Nyffryn Tywi, Sir Gaerfyrddin, atyniad i ymwelwyr a chanolfan ymchwil a chadwraeth fotanegol, gyda thŷ gwydr un-rhychwant mwyaf y byd; cododd teulu Middleton blasty yma ddechrau’r 17eg ganrif; yn 1789 prynodd Syr William Paxton yr ystad am £40,000 a gwneud parc dŵr o lynnoedd, pyllau, nentydd, argaeau, llifddorau, pontydd a rhaeadrau, gyda dŵr ffynnon wedi’i bibellu i’r tŷ; cynlluniodd Samuel Pepys Cockerell ei Neuadd Middleton newydd a Thŵr Paxton, a orffennwyd yn 1809 er anrhydedd i’r Arglwydd Nelson ac sydd bellach yn eiddo i’r Ymddiriedolaeth Genedlaethol; mae’r parc wedi’i gofrestru’n Radd II*; llosgodd y plasty yn 1931; yn 1978 dechreuodd cerddwyr lleol godi arian i adfywio’r tiroedd; saif y Tŷ Gwydr Mawr gan Foster and Partners bron ar safle plasty Cockerell, ac enillodd y Fedal Aur am Bensaernïaeth yn Eisteddfod Genedlaethol 2000; agorodd yr ardd i’r cyhoedd ar 24 Mai 2000 a’i hagor yn swyddogol ar 21 Gorffennaf 2000; mae’n ymestyn dros 568 erw; ymhlith ei phlanhigion mae’r gerddinen wen brin Sorbus leyana; agorodd tŷ gwydr trofannol gan y pensaer o Gymro John Belle yn 2007; plannwyd casgliad o fathau o afalau Cymreig yn 2015; cyrhaeddir gwarchodfa natur genedlaethol Waun Las, tua 150 hectar o ddolydd blodau gwyllt a phorfeydd, o’r ardd; tua 160,000 o ymwelwyr yn 2019.")
LONG["botanic"] = dict(
    en=[
        "Gardd Fotaneg Genedlaethol Cymru, the National Botanic Garden of Wales, lies at Llanarthne in the Tywi valley. When it opened, its Great Glasshouse, designed by Norman Foster, was the largest single-span glasshouse in the world.[[cite:fin2-tes-glasshouse]] The garden counts itself a centre for the study and care of plants as well as a place to visit.[[cite:g80-bbc-botanic20]]",
        "|| Opened | May 2000[[cite:g80-bbc-botanic20]]",
        "|| Size | 568 acres[[cite:g80-bbc-botanic20]]",
        "|| Great Glasshouse | Norman Foster[[cite:fin2-tes-glasshouse]]",
        "## Middleton Hall",
        "Around 1789 Sir William Paxton, with a fortune made in India, bought the Middleton Hall estate, and Samuel Pepys Cockerell built him a grand new neo-classical mansion, Middleton Hall.[[cite:g06-walesonline-paxton,g06-cadw-lb-paxton]]",
        "## Paxton’s Tower",
        "On a hilltop above the valley Paxton raised a tower in honour of Lord Nelson and his victories, built in 1805–09 by Cockerell with inscriptions in English, Latin and Welsh, and now cared for by the National Trust. Paxton’s Tower is a registered historic park and garden at Grade II*, and his old estate is now the National Botanic Garden.[[cite:g06-cadw-lb-paxton,g06-cadw-pg-paxton,g06-walesonline-paxton]]",
        "## A garden for the nation",
        "Built at a cost of £43m on Paxton’s old estate, the garden opened its doors in May 2000.[[cite:g80-bbc-botanic20]] The Great Glasshouse is an elliptical canopy covering 4,800 square metres, given over to plants from lands with a Mediterranean climate.[[cite:fin2-tes-glasshouse]]",
        "## Plants and science",
        "The garden’s seed bank holds over two million specimens of vulnerable plants, and its staff helped save 270 species threatened by the Australian wildfires early in 2020. Its Wallace Garden, laid out like the double helix of DNA, honours the Usk-born naturalist Alfred Russel Wallace.[[cite:g80-bbc-botanic20,g06-nbgw-wallace]]",
        "## Visiting",
        "The garden drew 240,000 visitors in its first year, and about 160,000 people came in 2019.[[cite:g80-bbc-botanic20]]",
    ],
    cy=[
        "Saif Gardd Fotaneg Genedlaethol Cymru yn Llanarthne yn Nyffryn Tywi. Pan agorodd, ei Thŷ Gwydr Mawr, a gynlluniwyd gan Norman Foster, oedd y tŷ gwydr un-rhychwant mwyaf yn y byd.[[cite:fin2-tes-glasshouse]] Mae’r ardd yn ei chyfrif ei hun yn ganolfan i astudio a gwarchod planhigion yn ogystal â lle i ymweld ag ef.[[cite:g80-bbc-botanic20]]",
        "|| Agorwyd | Mai 2000[[cite:g80-bbc-botanic20]]",
        "|| Maint | 568 erw[[cite:g80-bbc-botanic20]]",
        "|| Y Tŷ Gwydr Mawr | Norman Foster[[cite:fin2-tes-glasshouse]]",
        "## Neuadd Middleton",
        "Tua 1789 prynodd Syr William Paxton, a wnaeth ei ffortiwn yn India, ystad Neuadd Middleton, a chododd Samuel Pepys Cockerell blasty neo-glasurol mawreddog newydd iddo, Neuadd Middleton.[[cite:g06-walesonline-paxton,g06-cadw-lb-paxton]]",
        "## Tŵr Paxton",
        "Ar ben bryn uwchben y dyffryn cododd Paxton dŵr er anrhydedd i’r Arglwydd Nelson a’i fuddugoliaethau, a godwyd yn 1805–09 gan Cockerell gydag arysgrifau yn Saesneg, Lladin a Chymraeg, ac sydd bellach dan ofal yr Ymddiriedolaeth Genedlaethol. Mae Tŵr Paxton yn barc a gardd hanesyddol gofrestredig Gradd II*, a’i hen ystad bellach yw’r Ardd Fotaneg Genedlaethol.[[cite:g06-cadw-lb-paxton,g06-cadw-pg-paxton,g06-walesonline-paxton]]",
        "## Gardd i’r genedl",
        "Wedi’i chodi am £43m ar hen ystad Paxton, agorodd yr ardd ei drysau ym mis Mai 2000.[[cite:g80-bbc-botanic20]] Canopi hirgrwn dros 4,800 metr sgwâr yw’r Tŷ Gwydr Mawr, wedi’i roi i blanhigion o wledydd â hinsawdd Môr y Canoldir.[[cite:fin2-tes-glasshouse]]",
        "## Planhigion a gwyddoniaeth",
        "Mae banc hadau’r ardd yn dal dros ddwy filiwn o samplau o blanhigion bregus, a helpodd ei staff i achub 270 o rywogaethau dan fygythiad tanau gwyllt Awstralia ddechrau 2020. Mae ei Gardd Wallace, a osodwyd fel helics dwbl DNA, yn anrhydeddu’r naturiaethwr Alfred Russel Wallace, a aned ym Mrynbuga.[[cite:g80-bbc-botanic20,g06-nbgw-wallace]]",
        "## Ymweld",
        "Denodd yr ardd 240,000 o ymwelwyr yn ei blwyddyn gyntaf, a daeth tua 160,000 o bobl yn 2019.[[cite:g80-bbc-botanic20]]",
    ],
)
