"""More fuller event pages of the Industrial age: the two timeline events of the long read Water and the drowned valleys
(src/drowned.py, 18 November 2026): Llanwddyn drowned for Liverpool (1888) and the opening of the Elan Valley water
(21 July 1904). See src/event_long.py for the format. Every source was read before it went in (EDITORIAL.md, "Sources
beside the claims"); the dv-* chips are in src/place_long_industrial_d.py and src/person_long_industrial_i.py, the g02-*
and g06-* chips are the site's. Nothing negative about the figures of Welsh history; no Wikipedia.
"""
from refs import JOHN_DAVIES
from refs2 import ENCYC

CITES = {}

_PCW = ("w", "Claire Parry", "Reservoirs of Wales", "People’s Collection Wales, 2011",
        "Vyrnwy, Elan and Tryweryn, and what their drowning meant to Wales.",
        "Efyrnwy, Elan a Thryweryn, a’r hyn a olygodd eu boddi i Gymru.",
        "https://www.peoplescollection.wales/content/reservoirs-wales")
_ACT92 = ("p", "Parliament", "Birmingham Corporation Water Act 1892", "55 & 56 Vict. c. clxxiii",
          "The Act that let Birmingham take the water of the Elan and the Claerwen.",
          "Y Ddeddf a roddodd hawl i Birmingham gymryd dŵr Elan a Chlaerwen.")

LONG = {}

LONG["Llanwddyn drowned for Liverpool"] = dict(
    en=[
        "In November 1888 the engineers of Liverpool closed the valves at the foot of their new dam across the valley of the Efyrnwy, in Montgomeryshire, and the water began to rise over the village of Llanwddyn. Its old church, its inns and its homes went under the lake that the English call Lake Vyrnwy and the Welsh Llyn Efyrnwy.[[cite:dv-lakevyrnwy,dv-coflein-llanwddyn]]",
        "|| When | November 1888[[cite:dv-lakevyrnwy,dv-shropstar-vyrnwy]]",
        "|| Where | Llanwddyn, in the valley of the Efyrnwy, Montgomeryshire[[cite:dv-coflein-llanwddyn]]",
        "|| For | Liverpool Corporation, under the Act of 1880[[cite:dv-lakevyrnwy]]",
        "|| Lost | a church, two chapels, three inns, ten farms and about forty houses[[cite:g06-pcw-reservoirs,dv-coflein-llanwddyn]]",
        "|| Water to Liverpool | from 1892[[cite:g06-cadw-lb-vyrnwydam]]",
        "## Liverpool looks to Wales",
        "In the late 1870s Liverpool, a great port growing fast, knew that it needed far more water than its own district could give, and its engineers began to look at the valley of the Efyrnwy in the hills of the Berwyn.[[cite:g06-pcw-reservoirs]] In 1880 Parliament passed the Liverpool Corporation Waterworks Act, and the Corporation bought ten farms and the whole village of Llanwddyn.[[cite:dv-lakevyrnwy,g06-pcw-reservoirs]]",
        "Llanwddyn was a living village, with its church of St John, two chapels, three inns, a corn mill, shops and a post office, and some forty houses.[[cite:dv-coflein-llanwddyn,g06-pcw-reservoirs]]",
        "## The wall across the valley",
        "In 1881 Lord Powis laid the foundation stone of the dam. The engineers were Thomas Hawksley and George Frederick Deacon, Liverpool’s water engineer, who took full charge when Hawksley retired in 1885. Their dam, 358 m long and 44 m high, was the first large masonry dam in Britain and the first with drainage tunnels in its base, and the lake it held back was the largest reservoir in Europe.[[cite:g06-cadw-lb-vyrnwydam]]",
        "## A new village below the dam",
        "As the dam rose, Liverpool built a new Llanwddyn for the people of the valley, below the dam, and their houses still stand there.[[cite:g06-pcw-reservoirs]] It also built them a new church, dedicated to St Wddyn, with a turret to hold the bell of the old church of St John.[[cite:dv-coflein-llanwddyn]]",
        "The dead of the old village were moved as well. More than two thousand of them were taken from the old churchyard, and most lie together in the new cemetery; only six were buried again on their own elsewhere. In recent years the people of Llanwddyn have raised a memorial to them.[[cite:dv-mywelshpool-graves]]",
        "## The valves close",
        "The new church was consecrated in November 1888. The very next day the valves at the base of the dam were closed, and the river began to fill the valley behind it.[[cite:dv-lakevyrnwy,dv-shropstar-vyrnwy]] The old houses, the inns and the church of St John disappeared under the water, and by November 1889 the lake was pouring over the top of the dam.[[cite:dv-coflein-llanwddyn,dv-shropstar-vyrnwy]]",
        "In 1892 the first water from Llyn Efyrnwy reached Liverpool, drawn off at the straining tower in the lake and carried about 68 miles through the aqueduct. It was the first of the long-distance water schemes of Victorian Britain.[[cite:g06-cadw-lb-vyrnwytower,g06-cadw-lb-vyrnwydam]]",
        "## What followed",
        "Llanwddyn was not the last. Birmingham soon looked to Cwm Elan, and in the 1950s and 1960s Liverpool came back to Wales for the valley of Capel Celyn. The loss of these Welsh-speaking farming communities, between the 1880s and the 1960s, became bound up with the rise of the Welsh national movement.[[cite:g06-pcw-reservoirs,nlw-tryweryn]]",
        "Today the lake is a nature reserve loved by walkers and bird watchers, and in dry summers the walls of old Llanwddyn come up out of the water for a while.[[cite:g06-rspb-vyrnwy,dv-shropstar-vyrnwy]] The whole story, from Llanwddyn to Cwm Elan and Capel Celyn, is told in my long read Water and the drowned valleys.",
    ],
    cy=[
        "Ym mis Tachwedd 1888 caeodd peirianwyr Lerpwl y falfiau wrth droed eu hargae newydd ar draws cwm Efyrnwy, yn Sir Drefaldwyn, a dechreuodd y dŵr godi dros bentref Llanwddyn. Aeth ei hen eglwys, ei dafarndai a’i gartrefi dan y llyn a elwir yn Lake Vyrnwy gan y Saeson ac yn Llyn Efyrnwy gan y Cymry.[[cite:dv-lakevyrnwy,dv-coflein-llanwddyn]]",
        "|| Pryd | Tachwedd 1888[[cite:dv-lakevyrnwy,dv-shropstar-vyrnwy]]",
        "|| Ble | Llanwddyn, yng nghwm Efyrnwy, Sir Drefaldwyn[[cite:dv-coflein-llanwddyn]]",
        "|| I bwy | Corfforaeth Lerpwl, dan Ddeddf 1880[[cite:dv-lakevyrnwy]]",
        "|| Collwyd | eglwys, dau gapel, tair tafarn, deg fferm a rhyw ddeugain o dai[[cite:g06-pcw-reservoirs,dv-coflein-llanwddyn]]",
        "|| Dŵr i Lerpwl | o 1892[[cite:g06-cadw-lb-vyrnwydam]]",
        "## Lerpwl yn troi at Gymru",
        "Ar ddiwedd y 1870au gwyddai Lerpwl, porthladd mawr a oedd yn tyfu’n gyflym, fod arni angen llawer mwy o ddŵr nag y gallai ei hardal ei hun ei roi, a dechreuodd ei pheirianwyr edrych ar gwm Efyrnwy ym mryniau’r Berwyn.[[cite:g06-pcw-reservoirs]] Yn 1880 pasiodd y Senedd Ddeddf Gweithfeydd Dŵr Corfforaeth Lerpwl, a phrynodd y Gorfforaeth ddeg fferm a phentref Llanwddyn i gyd.[[cite:dv-lakevyrnwy,g06-pcw-reservoirs]]",
        "Roedd Llanwddyn yn bentref byw, gyda’i eglwys Sant Ioan, dau gapel, tair tafarn, melin ŷd, siopau a swyddfa bost, a rhyw ddeugain o dai.[[cite:dv-coflein-llanwddyn,g06-pcw-reservoirs]]",
        "## Y mur ar draws y cwm",
        "Yn 1881 gosododd Arglwydd Powis garreg sylfaen yr argae. Y peirianwyr oedd Thomas Hawksley a George Frederick Deacon, peiriannydd dŵr Lerpwl, a gymerodd ofal llawn pan ymddeolodd Hawksley yn 1885. Eu hargae, 358 m o hyd a 44 m o uchder, oedd yr argae maen mawr cyntaf ym Mhrydain a’r cyntaf â thwneli draenio yn ei sylfaen, a’r llyn a ddaliai’n ôl oedd y gronfa ddŵr fwyaf yn Ewrop.[[cite:g06-cadw-lb-vyrnwydam]]",
        "## Pentref newydd islaw’r argae",
        "Wrth i’r argae godi, adeiladodd Lerpwl Lanwddyn newydd i bobl y cwm, islaw’r argae, ac mae eu tai yn sefyll yno o hyd.[[cite:g06-pcw-reservoirs]] Cododd hefyd eglwys newydd iddynt, wedi’i chysegru i Sant Wddyn, gyda thyred i ddal cloch hen eglwys Sant Ioan.[[cite:dv-coflein-llanwddyn]]",
        "Symudwyd meirw’r hen bentref hefyd. Codwyd mwy na dwy fil ohonynt o’r hen fynwent, ac mae’r rhan fwyaf yn gorwedd gyda’i gilydd yn y fynwent newydd; dim ond chwech a ailgladdwyd ar eu pennau eu hunain mewn mannau eraill. Yn y blynyddoedd diwethaf mae pobl Llanwddyn wedi codi cofeb iddynt.[[cite:dv-mywelshpool-graves]]",
        "## Cau’r falfiau",
        "Cysegrwyd yr eglwys newydd ym mis Tachwedd 1888. Drannoeth caewyd y falfiau ar waelod yr argae, a dechreuodd yr afon lenwi’r cwm y tu ôl iddo.[[cite:dv-lakevyrnwy,dv-shropstar-vyrnwy]] Diflannodd yr hen dai, y tafarndai ac eglwys Sant Ioan dan y dŵr, ac erbyn Tachwedd 1889 roedd y llyn yn llifo dros ben yr argae.[[cite:dv-coflein-llanwddyn,dv-shropstar-vyrnwy]]",
        "Yn 1892 cyrhaeddodd y dŵr cyntaf o Lyn Efyrnwy Lerpwl, wedi’i dynnu yn y tŵr hidlo yn y llyn a’i gludo tua 68 milltir drwy’r draphont ddŵr. Hwn oedd y cyntaf o gynlluniau dŵr pell Prydain Oes Victoria.[[cite:g06-cadw-lb-vyrnwytower,g06-cadw-lb-vyrnwydam]]",
        "## Yr hyn a ddilynodd",
        "Nid Llanwddyn oedd yr olaf. Cyn hir trodd Birmingham at Gwm Elan, ac yn y 1950au a’r 1960au daeth Lerpwl yn ôl i Gymru am gwm Capel Celyn. Daeth colli’r cymunedau ffermio Cymraeg hyn, rhwng yr 1880au a’r 1960au, yn rhan annatod o dwf y mudiad cenedlaethol Cymreig.[[cite:g06-pcw-reservoirs,nlw-tryweryn]]",
        "Heddiw mae’r llyn yn warchodfa natur a gerir gan gerddwyr a gwylwyr adar, ac mewn hafau sych mae muriau’r hen Lanwddyn yn codi o’r dŵr am ychydig.[[cite:g06-rspb-vyrnwy,dv-shropstar-vyrnwy]] Adroddir yr hanes cyfan, o Lanwddyn i Gwm Elan a Chapel Celyn, yn fy stori hir Dŵr a’r cymoedd a foddwyd.",
    ],
    refs=[
        ("p", "George Frederick Deacon", "The Vyrnwy Works for the Water Supply of Liverpool", "Minutes of Proceedings of the Institution of Civil Engineers, 1896",
         "The engineer’s own account of the dam, the tower and the aqueduct.",
         "Hanes y peiriannydd ei hun am yr argae, y tŵr a’r draphont."),
        ("w", "Coflein", "Llanwddyn Village (NPRN 33185)", "Royal Commission on the Ancient and Historical Monuments of Wales",
         "The national record of the drowned village.",
         "Cofnod cenedlaethol y pentref a foddwyd.",
         "https://coflein.gov.uk/en/site/33185/"),
        _PCW, JOHN_DAVIES, ENCYC,
    ],
)

LONG["The Elan Valley water opens"] = dict(
    en=[
        "On 21 July 1904 King Edward VII and Queen Alexandra came to Cwm Elan, in the hills west of Rhaeadr Gwy, to open the great water scheme that the city of Birmingham had built there. A week later the water of the Elan began to flow, without a break and without a pump, along an aqueduct of about 73 miles to Birmingham, as it still does today.[[cite:dv-evt-building,dv-pcw-elan]]",
        "|| When | 21 July 1904[[cite:dv-evt-building,dv-graces-mansergh]]",
        "|| Where | Cwm Elan, near Rhaeadr Gwy, Radnorshire[[cite:g02-powys-elan]]",
        "|| Opened by | King Edward VII and Queen Alexandra[[cite:dv-evt-building]]",
        "|| Engineer | James Mansergh[[cite:dv-graces-mansergh]]",
        "|| Water to Birmingham | without a break from about a week later[[cite:dv-evt-building]]",
        "## Birmingham’s thirst",
        "Birmingham grew enormously in the nineteenth century, and its people and its works needed clean water. As early as 1870 the engineer James Mansergh had pointed the city to the high, wet valleys of the Elan and the Claerwen, and in 1890 he advised them again.[[cite:dv-graces-mansergh]] In 1892 Parliament passed the Birmingham Corporation Water Act, and building began the next year.[[cite:dv-act-1892,g02-powys-elan]]",
        "## A valley given up",
        "The water came at a price that Cwm Elan paid. About a hundred people had to leave their homes, and only those who owned land were paid for it.[[cite:dv-pcw-elan]] Forty-four properties went under the water, among them eighteen farms, a school and the little church of the valley, and two houses where the poet Shelley had stayed, Cwm Elan and Nantgwyllt. Birmingham built a new church on the hillside, Nantgwyllt Church.[[cite:dv-evt-lost]] Shelley had loved this valley: he stayed at Cwm Elan with his cousin Thomas Grove in 1811, and a year later tried to make Nantgwyllt his home with his wife Harriet. Both houses now lie under the lakes, Cwm Elan beneath Garreg Ddu and Nantgwyllt beneath Caban Coch.[[cite:dv-evt-lost]]",
        "## Eleven years of work",
        "Thousands of workers built the dams.[[cite:g02-powys-elan]] A railway was laid from Rhaeadr up the valley, and the men lived in a village of wooden huts with a hospital, a school, a library, and a lodging house where every newcomer was bathed and checked before he could join the camp. Four dams rose one above the other up the valley: Caban Coch, Garreg Ddu, Pen-y-garreg and Craig Goch.[[cite:dv-evt-building]]",
        "The dam of Garreg Ddu was built to lie hidden under the water, so that from above it looks like a viaduct. The camp of huts where the builders lived did not vanish when the work was done: it became Elan Village, which still stands below the lowest dam.[[cite:dv-pcw-elan,dv-evt-building]]",
        "## The royal day",
        "When the King and Queen came on 21 July 1904, it was James Mansergh who showed them over the works.[[cite:dv-graces-mansergh]] The opening was a great day for Birmingham, and it marked the end of more than ten years of labour in the hills of Wales.[[cite:dv-evt-building,g02-powys-elan]]",
        "About a week later the first continuous flow of water set off for the city. From the Foel tower at Caban Coch it runs to Frankley reservoir in Birmingham on a gentle fall of 1 in 2,300 on average, by gravity alone. The last of the works were finished about 1906.[[cite:dv-evt-building,dv-pcw-elan]]",
        "## After 1904",
        "The valleys gave still more. Between 1948 and 1952 a fifth dam, 56 m high, was built across the Claerwen, doubling the scheme, and Queen Elizabeth II opened it on 23 October 1952.[[cite:dv-pcw-elan,dv-evt-building]] Today the estate belongs to Dŵr Cymru, Welsh Water, and the lakes, rich in wildlife, draw visitors from all over.[[cite:dv-pcw-elan]]",
        "Cwm Elan stands between Llanwddyn, drowned for Liverpool in 1888, and Capel Celyn, drowned for Liverpool again in 1965. The story of all three is told in my long read Water and the drowned valleys.",
    ],
    cy=[
        "Ar 21 Gorffennaf 1904 daeth y Brenin Edward VII a’r Frenhines Alexandra i Gwm Elan, yn y bryniau i’r gorllewin o Raeadr Gwy, i agor y cynllun dŵr mawr a gododd dinas Birmingham yno. Wythnos yn ddiweddarach dechreuodd dŵr Elan lifo, yn ddi-dor a heb bwmp, ar hyd traphont o tua 73 milltir i Birmingham, fel y mae’n dal i wneud heddiw.[[cite:dv-evt-building,dv-pcw-elan]]",
        "|| Pryd | 21 Gorffennaf 1904[[cite:dv-evt-building,dv-graces-mansergh]]",
        "|| Ble | Cwm Elan, ger Rhaeadr Gwy, Sir Faesyfed[[cite:g02-powys-elan]]",
        "|| Agorwyd gan | y Brenin Edward VII a’r Frenhines Alexandra[[cite:dv-evt-building]]",
        "|| Peiriannydd | James Mansergh[[cite:dv-graces-mansergh]]",
        "|| Dŵr i Birmingham | yn ddi-dor o ryw wythnos yn ddiweddarach[[cite:dv-evt-building]]",
        "## Syched Birmingham",
        "Tyfodd Birmingham yn aruthrol yn y bedwaredd ganrif ar bymtheg, ac roedd ar ei phobl a’i gweithfeydd angen dŵr glân. Mor gynnar ag 1870 roedd y peiriannydd James Mansergh wedi cyfeirio’r ddinas at gymoedd uchel, gwlyb Elan a Chlaerwen, ac yn 1890 rhoddodd yr un cyngor eto.[[cite:dv-graces-mansergh]] Yn 1892 pasiodd y Senedd Ddeddf Dŵr Corfforaeth Birmingham, a dechreuodd y gwaith adeiladu y flwyddyn ganlynol.[[cite:dv-act-1892,g02-powys-elan]]",
        "## Cwm a roddwyd i fyny",
        "Daeth y dŵr am bris a dalwyd gan Gwm Elan. Bu’n rhaid i tua chant o bobl adael eu cartrefi, a dim ond y rhai a oedd yn berchen ar dir a gafodd dâl amdano.[[cite:dv-pcw-elan]] Aeth pedwar ar ddeg a deugain o eiddo dan y dŵr, yn eu plith deunaw fferm, ysgol ac eglwys fach y cwm, a dau dŷ lle bu’r bardd Shelley yn aros, Cwm Elan a Nantgwyllt. Cododd Birmingham eglwys newydd ar y llethr, Eglwys Nantgwyllt.[[cite:dv-evt-lost]] Roedd Shelley wedi caru’r cwm hwn: arhosodd yng Nghwm Elan gyda’i gefnder Thomas Grove yn 1811, a blwyddyn yn ddiweddarach ceisiodd wneud Nantgwyllt yn gartref iddo ef a’i wraig Harriet. Mae’r ddau dŷ bellach dan y llynnoedd, Cwm Elan dan Garreg Ddu a Nantgwyllt dan Gaban Coch.[[cite:dv-evt-lost]]",
        "## Un mlynedd ar ddeg o waith",
        "Miloedd o weithwyr a gododd yr argaeau.[[cite:g02-powys-elan]] Gosodwyd rheilffordd o Raeadr i fyny’r cwm, ac roedd y dynion yn byw mewn pentref o gytiau pren gydag ysbyty, ysgol, llyfrgell, a llety lle câi pob newydd-ddyfodiad ei olchi a’i archwilio cyn cael ymuno â’r gwersyll. Cododd pedwar argae y naill uwchben y llall i fyny’r cwm: Caban Coch, Garreg Ddu, Pen-y-garreg a Chraig Goch.[[cite:dv-evt-building]]",
        "Codwyd argae Garreg Ddu i orwedd ynghudd dan y dŵr, fel ei fod yn edrych oddi uchod fel traphont. Ni ddiflannodd gwersyll y cytiau lle’r oedd yr adeiladwyr yn byw pan ddaeth y gwaith i ben: daeth yn Bentref Elan, sy’n sefyll o hyd islaw’r argae isaf.[[cite:dv-pcw-elan,dv-evt-building]]",
        "## Y diwrnod brenhinol",
        "Pan ddaeth y Brenin a’r Frenhines ar 21 Gorffennaf 1904, James Mansergh a’u tywysodd o amgylch y gweithfeydd.[[cite:dv-graces-mansergh]] Roedd yr agoriad yn ddiwrnod mawr i Birmingham, a nododd ddiwedd mwy na deng mlynedd o lafur ym mryniau Cymru.[[cite:dv-evt-building,g02-powys-elan]]",
        "Ryw wythnos yn ddiweddarach cychwynnodd y llif di-dor cyntaf o ddŵr am y ddinas. O dŵr y Foel yng Nghaban Coch mae’n rhedeg i gronfa Frankley yn Birmingham ar oledd ysgafn o 1 mewn 2,300 ar gyfartaledd, drwy ddisgyrchiant yn unig. Gorffennwyd y gwaith olaf tua 1906.[[cite:dv-evt-building,dv-pcw-elan]]",
        "## Wedi 1904",
        "Rhoddodd y cymoedd fwy eto. Rhwng 1948 a 1952 codwyd pumed argae, 56 m o uchder, ar draws Claerwen, gan ddyblu’r cynllun, ac agorodd y Frenhines Elizabeth II ef ar 23 Hydref 1952.[[cite:dv-pcw-elan,dv-evt-building]] Heddiw mae’r ystâd yn eiddo i Dŵr Cymru, ac mae’r llynnoedd, sy’n gyfoethog mewn bywyd gwyllt, yn denu ymwelwyr o bob man.[[cite:dv-pcw-elan]]",
        "Saif Cwm Elan rhwng Llanwddyn, a foddwyd i Lerpwl yn 1888, a Chapel Celyn, a foddwyd i Lerpwl eto yn 1965. Adroddir hanes y tri yn fy stori hir Dŵr a’r cymoedd a foddwyd.",
    ],
    refs=[
        _ACT92,
        ("w", "Elan Valley Trust", "Building of the Dams", "elanvalley.org.uk",
         "How the dams, the railway and Elan Village were built, and the royal opening.",
         "Sut y codwyd yr argaeau, y rheilffordd a Phentref Elan, a’r agoriad brenhinol.",
         "https://elanvalley.org.uk/heritage/reservoir-dams/building-of-the-dams/"),
        ("w", "Elan Valley Trust", "The Lost Valleys", "elanvalley.org.uk",
         "The farms, the school, the church and the houses that went under the water.",
         "Y ffermydd, yr ysgol, yr eglwys a’r tai a aeth dan y dŵr.",
         "https://www.elanvalley.org.uk/discover/reservoirs-dams/lost-valleys"),
        _PCW, JOHN_DAVIES, ENCYC,
    ],
)
