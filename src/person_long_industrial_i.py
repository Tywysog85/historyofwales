"""The fuller person pages of the Industrial age, part nine: the two people of the long read Water and the drowned valleys
(src/drowned.py, 18 November 2026): James Mansergh, the engineer of the Elan Valley water scheme for Birmingham, and
Meic Stephens, the writer who painted the first Cofiwch Dryweryn on the wall at Llanrhystud.
See src/person_long.py for the format. Sources read November 2026 (web searches; no Wikipedia): Grace's Guide on James
Mansergh and his son Walter (the 1905 obituary), the Institution of Civil Engineers' list of its presidents, the Elan
Valley Trust; the Dictionary of Welsh Biography, Aberystwyth University, the Learned Society of Wales and the obituaries
in The Guardian and The Daily Telegraph on Meic Stephens. The dv-* chips of the places and events are in
src/place_long_industrial_d.py. Nothing negative about the figures of Welsh history.
"""
from person_long_common import src
from refs import JOHN_DAVIES
from refs2 import DWB, ENCYC

CITES = {}
LONG = {}

CITES["dv-graces-mansergh"] = src("Grace’s Guide", "Grace’s Guide", "James Mansergh",
    "Grace’s Guide to British Industrial History, with his obituary of 1905", "Grace’s Guide to British Industrial History, gyda’i ysgrif goffa o 1905",
    "Born at Lancaster in 1834; began in railway work, then designed sewerage and water schemes for many towns, among them Lancaster, Lincoln, Stockton, Middlesbrough, Rotherham, Southport and Burton-on-Trent, and Melbourne in Australia; in 1870, with Robert Rawlinson, reported on the water supply of Birmingham and recommended the scheme for the valleys of the Elan and Claerwen that was adopted twenty years later; consulted again by Birmingham in 1890, when he reported once more in favour of it; President of the Institution of Civil Engineers in 1900 and a Fellow of the Royal Society in 1901; showed the King and Queen over the Elan works when they opened the supply on 21 July 1904; died at his home in Hampstead on 15 June 1905, aged seventy-one.",
    "Ganed yng Nghaerhirfryn yn 1834; dechreuodd ym myd y rheilffyrdd, yna cynlluniodd garthffosiaeth a chyflenwadau dŵr i lawer o drefi, yn eu plith Caerhirfryn, Lincoln, Stockton, Middlesbrough, Rotherham, Southport a Burton-on-Trent, a Melbourne yn Awstralia; yn 1870, gyda Robert Rawlinson, adroddodd ar gyflenwad dŵr Birmingham ac argymell y cynllun ar gyfer cymoedd Elan a Chlaerwen a fabwysiadwyd ugain mlynedd yn ddiweddarach; ymgynghorodd Birmingham ag ef eto yn 1890, a chymeradwyodd y cynllun unwaith yn rhagor; Llywydd Sefydliad y Peirianwyr Sifil yn 1900 a Chymrawd y Gymdeithas Frenhinol yn 1901; tywysodd y Brenin a’r Frenhines o amgylch gweithfeydd Elan pan agorwyd y cyflenwad ar 21 Gorffennaf 1904; bu farw yn ei gartref yn Hampstead ar 15 Mehefin 1905, yn un ar ddeg a thrigain oed.",
    url="https://www.gracesguide.co.uk/James_Mansergh")
CITES["dv-graces-wlmansergh"] = src("Grace’s Guide", "Grace’s Guide", "Walter Leahy Mansergh",
    "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
    "James Mansergh’s son, who with his brother Ernest became a senior partner of the firm after his father’s death: from 1894 an assistant in his father’s office, working on the Lancaster and Elan supply waterworks and the Colombo sewerage, and going with his father to inspect water and drainage works at Toronto, Colombo and Budapest.",
    "Mab James Mansergh, a ddaeth gyda’i frawd Ernest yn uwch-bartner yn y cwmni wedi marw ei dad: o 1894 yn gynorthwyydd yn swyddfa ei dad, yn gweithio ar gyflenwadau dŵr Caerhirfryn ac Elan a charthffosiaeth Colombo, ac yn mynd gyda’i dad i archwilio gweithfeydd dŵr a draenio yn Toronto, Colombo a Budapest.",
    url="https://www.gracesguide.co.uk/Walter_Leahy_Mansergh")
CITES["dv-ice-presidents"] = src("Institution of Civil Engineers", "Sefydliad y Peirianwyr Sifil", "The President of the Institution of Civil Engineers",
    "Institution of Civil Engineers", "Sefydliad y Peirianwyr Sifil",
    "The list of the Institution’s presidents: Sir Douglas Fox in 1899–1900, James Mansergh in 1900–1901, Charles Hawksley after him.",
    "Rhestr llywyddion y Sefydliad: Syr Douglas Fox yn 1899–1900, James Mansergh yn 1900–1901, a Charles Hawksley ar ei ôl.",
    url="https://www.ice.org.uk/about-us/who-we-are/our-governance/president")
CITES["dv-toronto-1896"] = src("Canadiana", "Canadiana", "The water supply of the city of Toronto, Canada",
    "James Mansergh, Westminster, 1896; on Canadiana", "James Mansergh, Westminster, 1896; ar Canadiana",
    "Mansergh’s own report on the water supply of Toronto, published in 1896.",
    "Adroddiad Mansergh ei hun ar gyflenwad dŵr Toronto, a gyhoeddwyd yn 1896.",
    url="https://www.canadiana.ca/view/oocihm.37239")

CITES["dv-dwb-stephens"] = dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"),
    t="STEPHENS, MICHAEL (Meic) (1938–2018), writer and literature administrator",
    by=("Desmond Clifford, Dictionary of Welsh Biography, National Library of Wales", "Desmond Clifford, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
    note=("Born on 23 July 1938 at 50 Meadow Street, Treforest; took part in the first protest of Cymdeithas yr Iaith at Pont Trefechan, Aberystwyth, in 1963; literature director of the Welsh Arts Council from 1967 to 1990; died in Cardiff on 2 July 2018.",
          "Ganed ar 23 Gorffennaf 1938 yn 50 Meadow Street, Trefforest; cymerodd ran ym mhrotest gyntaf Cymdeithas yr Iaith ar Bont Trefechan, Aberystwyth, yn 1963; cyfarwyddwr llenyddiaeth Cyngor Celfyddydau Cymru o 1967 hyd 1990; bu farw yng Nghaerdydd ar 2 Gorffennaf 2018."),
    url="https://biography.wales/article/s14-STEP-MEI-1938", url_cy="https://bywgraffiadur.cymru/article/s14-STEP-MEI-1938")
CITES["dv-aber-stephens"] = src("Aberystwyth University", "Prifysgol Aberystwyth", "Professor Meic Stephens (1938–2018)",
    "Aberystwyth University, alumni obituaries", "Prifysgol Aberystwyth, ysgrifau coffa’r cyn-fyfyrwyr",
    "A former student of Aberystwyth; the young rebel was on Trefechan Bridge in 1963 for the first protest of Cymdeithas yr Iaith, which he joined about that time; he stood for Plaid Cymru in Merthyr Tydfil in 1966; rumour had it that he painted Cofiwch Dryweryn at Llanrhystud; the Oxford Companion to the Literature of Wales the crown of his work.",
    "Cyn-fyfyriwr yn Aberystwyth; roedd y gwrthryfelwr ifanc ar Bont Trefechan yn 1963 ar gyfer protest gyntaf Cymdeithas yr Iaith, ac ymunodd â hi tua’r adeg honno; safodd dros Blaid Cymru ym Merthyr Tudful yn 1966; yn ôl y sôn ef a baentiodd Cofiwch Dryweryn yn Llanrhystud; Cydymaith i Lenyddiaeth Cymru yn goron ar ei waith.",
    url="https://www.aber.ac.uk/en/development/alumni/obituaries/obituary-profiles/meic-stephens")
CITES["dv-lsw-stephens"] = src("Learned Society of Wales", "Cymdeithas Ddysgedig Cymru", "Professor Meic Stephens",
    "Learned Society of Wales, its fellows", "Cymdeithas Ddysgedig Cymru, ei chymrodyr",
    "Professor Meic Stephens, Fellow of the Society, writer, editor and teacher of the literature of Wales; died in Cardiff on 2 July 2018, aged seventy-nine.",
    "Yr Athro Meic Stephens, Cymrawd y Gymdeithas, awdur, golygydd ac athro llenyddiaeth Cymru; bu farw yng Nghaerdydd ar 2 Gorffennaf 2018, yn naw a thrigain oed.",
    url="https://www.learnedsociety.wales/fellow/meic-stephens/")
CITES["dv-guardian-stephens"] = src("The Guardian, 2018", "The Guardian, 2018", "Meic Stephens obituary",
    "Sam Adams, The Guardian, 5 July 2018", "Sam Adams, The Guardian, 5 Gorffennaf 2018",
    "One of the most productive and influential figures in Welsh writing in English; founded his own imprint, Triskel Press, in the early 1960s while still teaching, and launched Poetry Wales in 1965; literature director of the Welsh Arts Council for twenty-three years; editor of the Oxford Companion to the Literature of Wales (1986).",
    "Un o ffigurau mwyaf cynhyrchiol a dylanwadol llên Saesneg Cymru; sefydlodd ei wasg ei hun, Gwasg Triskel, ar ddechrau’r 1960au tra oedd yn dal i ddysgu, a lansiodd Poetry Wales yn 1965; cyfarwyddwr llenyddiaeth Cyngor Celfyddydau Cymru am dair blynedd ar hugain; golygydd The Oxford Companion to the Literature of Wales (1986).")
CITES["dv-telegraph-stephens"] = src("The Daily Telegraph, 2018", "The Daily Telegraph, 2018", "Meic Stephens",
    "Obituary, The Daily Telegraph, 15 August 2018", "Ysgrif goffa, The Daily Telegraph, 15 Awst 2018",
    "He was not born into a Welsh-speaking family and spent many years mastering the language; as a young man he joined the demonstrations of the time, among them the protest on Trefechan bridge.",
    "Ni chafodd ei eni i deulu Cymraeg a threuliodd flynyddoedd lawer yn meistroli’r iaith; yn ŵr ifanc ymunodd ag ymgyrchoedd y cyfnod, yn eu plith y brotest ar Bont Trefechan.")
CITES["dv-trefechan"] = src("Visit Wales", "Croeso Cymru", "Pont Trefechan, Aberystwyth",
    "Land of Legends, Visit Wales", "Gwlad y Chwedlau, Croeso Cymru",
    "Cymdeithas yr Iaith’s first protest was a sit-down on Trefechan Bridge in Aberystwyth on 2 February 1963, where Welsh speakers and others came together to press for official status for the language and stopped the traffic.",
    "Protest gyntaf Cymdeithas yr Iaith oedd eistedd i lawr ar Bont Trefechan yn Aberystwyth ar 2 Chwefror 1963, lle daeth siaradwyr Cymraeg ac eraill ynghyd i bwyso am statws swyddogol i’r iaith ac atal y drafnidiaeth.",
    url="https://www.landoflegends.wales/location/pont-trefechan-aberystwyth")

# ---------------------------------------------------------------- James Mansergh
LONG["james-mansergh"] = dict(
    en=[
        "James Mansergh was the engineer who brought the water of Cwm Elan, in the hills west of Rhaeadr Gwy, seventy-three miles to Birmingham. His dams still stand, the lakes behind them are among the loveliest in Wales, and the water still runs to the city through his aqueduct without a single pump.[[cite:dv-graces-mansergh,dv-evt-building]]",
        "|| Born | 1834, Lancaster[[cite:dv-graces-mansergh]]",
        "|| Work | Civil engineer of water supply and sewerage[[cite:dv-graces-mansergh]]",
        "|| Great work | The Elan Valley water scheme for Birmingham, opened 21 July 1904[[cite:dv-graces-mansergh,dv-evt-building]]",
        "|| Honours | President of the Institution of Civil Engineers, 1900–1901; Fellow of the Royal Society, 1901[[cite:dv-ice-presidents,dv-graces-mansergh]]",
        "|| Died | 15 June 1905, Hampstead[[cite:dv-graces-mansergh]]",
        "## An engineer of clean water",
        "Mansergh was born in Lancaster in 1834. He began in the building of railways, but he made his name in the work that kept the growing towns of Victorian Britain healthy: clean water in, and dirty water out. He designed sewerage and water schemes for town after town, among them Lancaster, Lincoln, Stockton, Middlesbrough, Rotherham, Southport and Burton-on-Trent, and even Melbourne in Australia.[[cite:dv-graces-mansergh]]",
        "His reputation travelled. In 1896 he published a report on the water supply of Toronto, and with his son Walter he went to inspect water and drainage works in Toronto, Colombo and Budapest.[[cite:dv-toronto-1896,dv-graces-wlmansergh]]",
        "## Twenty years of patience",
        "Birmingham had been growing fast all through the nineteenth century, and its wells and rivers could not keep up. In 1870 Mansergh worked with Robert Rawlinson on a report on the city’s water, and he pointed to the high, wet valleys of the Elan and the Claerwen in Radnorshire. The idea was too big for its time. Twenty years later, in 1890, Birmingham came back to him, and once more he advised the Elan.[[cite:dv-graces-mansergh]]",
        "In 1892 Parliament passed the Birmingham Corporation Water Act, which gave the city power to take water from the Elan and the Claerwen. Work began in 1893.[[cite:dv-act-1892,g02-powys-elan]]",
        "## Four dams and a railway",
        "Mansergh’s plan was a chain of dams up the Elan: Caban Coch, Garreg Ddu, Pen-y-garreg and Craig Goch. A railway was laid from Rhaeadr to carry stone and men, and a village of huts was built for the workers, with a hospital, a school, a library, and a lodging house where every newcomer was bathed and checked before he was let in.[[cite:dv-evt-building]]",
        "The price was paid by the valley. Its farms, a school, a church, and the two houses where the poet Shelley had stayed, Cwm Elan and Nantgwyllt, went under the water, and about a hundred people had to leave.[[cite:dv-evt-lost,dv-pcw-elan]]",
        "## Water by gravity alone",
        "The cleverest part of the scheme cannot be seen. From the Foel tower at Caban Coch the water sets off for Frankley reservoir on the edge of Birmingham, some seventy-three miles away, through tunnels and pipes. Mansergh laid the whole aqueduct on a gentle fall, on average 1 in 2,300, so that the water flows the whole way by gravity alone. More than a century later it still does.[[cite:dv-evt-building,dv-pcw-elan]]",
        "On 21 July 1904 King Edward VII and Queen Alexandra came to the Elan to open the supply, and it was Mansergh who showed them over the works. About a week later the water began to flow to Birmingham without a break.[[cite:dv-graces-mansergh,dv-evt-building]]",
        "## His last years",
        "By then Mansergh was at the top of his profession. He had been President of the Institution of Civil Engineers in 1900–1901, and in 1901 he was made a Fellow of the Royal Society. He died at his home in Hampstead on 15 June 1905, aged seventy-one, and his sons carried on his firm.[[cite:dv-ice-presidents,dv-graces-mansergh,dv-graces-wlmansergh]]",
        "The lakes he made in Cwm Elan are now loved by walkers and bird watchers, but the old valley is remembered too. Its story, and the story of Llanwddyn and Capel Celyn, is told in my long read Water and the drowned valleys.[[cite:dv-evt-lost]]",
    ],
    cy=[
        "James Mansergh oedd y peiriannydd a ddaeth â dŵr Cwm Elan, yn y bryniau i’r gorllewin o Raeadr Gwy, dair milltir a saith deg i Birmingham. Mae ei argaeau’n sefyll o hyd, mae’r llynnoedd y tu ôl iddynt ymhlith y prydferthaf yng Nghymru, ac mae’r dŵr yn dal i redeg i’r ddinas drwy ei draphont heb un pwmp.[[cite:dv-graces-mansergh,dv-evt-building]]",
        "|| Ganed | 1834, Caerhirfryn[[cite:dv-graces-mansergh]]",
        "|| Gwaith | Peiriannydd sifil cyflenwadau dŵr a charthffosiaeth[[cite:dv-graces-mansergh]]",
        "|| Ei gamp fawr | Cynllun dŵr Cwm Elan i Birmingham, a agorwyd 21 Gorffennaf 1904[[cite:dv-graces-mansergh,dv-evt-building]]",
        "|| Anrhydeddau | Llywydd Sefydliad y Peirianwyr Sifil, 1900–1901; Cymrawd y Gymdeithas Frenhinol, 1901[[cite:dv-ice-presidents,dv-graces-mansergh]]",
        "|| Bu farw | 15 Mehefin 1905, Hampstead[[cite:dv-graces-mansergh]]",
        "## Peiriannydd dŵr glân",
        "Ganed Mansergh yng Nghaerhirfryn yn 1834. Dechreuodd ym myd adeiladu rheilffyrdd, ond gwnaeth ei enw yn y gwaith a gadwai drefi cynyddol Prydain Oes Victoria yn iach: dŵr glân i mewn, a dŵr budr allan. Cynlluniodd garthffosiaeth a chyflenwadau dŵr i dref ar ôl tref, yn eu plith Caerhirfryn, Lincoln, Stockton, Middlesbrough, Rotherham, Southport a Burton-on-Trent, a hyd yn oed Melbourne yn Awstralia.[[cite:dv-graces-mansergh]]",
        "Teithiodd ei enw da. Yn 1896 cyhoeddodd adroddiad ar gyflenwad dŵr Toronto, a gyda’i fab Walter aeth i archwilio gweithfeydd dŵr a draenio yn Toronto, Colombo a Budapest.[[cite:dv-toronto-1896,dv-graces-wlmansergh]]",
        "## Ugain mlynedd o amynedd",
        "Roedd Birmingham wedi tyfu’n gyflym drwy gydol y bedwaredd ganrif ar bymtheg, ac ni allai ei ffynhonnau a’i hafonydd ddal i fyny. Yn 1870 bu Mansergh yn gweithio gyda Robert Rawlinson ar adroddiad ar ddŵr y ddinas, a chyfeiriodd at gymoedd uchel, gwlyb Elan a Chlaerwen yn Sir Faesyfed. Roedd y syniad yn rhy fawr i’w oes. Ugain mlynedd yn ddiweddarach, yn 1890, daeth Birmingham yn ôl ato, ac unwaith eto cynghorodd Elan.[[cite:dv-graces-mansergh]]",
        "Yn 1892 pasiodd y Senedd Ddeddf Dŵr Corfforaeth Birmingham, a roddodd hawl i’r ddinas gymryd dŵr o Elan a Chlaerwen. Dechreuodd y gwaith yn 1893.[[cite:dv-act-1892,g02-powys-elan]]",
        "## Pedwar argae a rheilffordd",
        "Cynllun Mansergh oedd cadwyn o argaeau i fyny Cwm Elan: Caban Coch, Garreg Ddu, Pen-y-garreg a Chraig Goch. Gosodwyd rheilffordd o Raeadr i gludo cerrig a dynion, a chodwyd pentref o gytiau i’r gweithwyr, gydag ysbyty, ysgol, llyfrgell, a llety lle câi pob newydd-ddyfodiad ei olchi a’i archwilio cyn cael dod i mewn.[[cite:dv-evt-building]]",
        "Y cwm a dalodd y pris. Aeth ei ffermydd, ysgol, eglwys, a’r ddau dŷ lle bu’r bardd Shelley yn aros, Cwm Elan a Nantgwyllt, dan y dŵr, a bu’n rhaid i tua chant o bobl adael.[[cite:dv-evt-lost,dv-pcw-elan]]",
        "## Dŵr drwy ddisgyrchiant yn unig",
        "Ni ellir gweld rhan glyfraf y cynllun. O dŵr y Foel yng Nghaban Coch mae’r dŵr yn cychwyn am gronfa Frankley ar gyrion Birmingham, tua thair milltir a saith deg i ffwrdd, drwy dwneli a phibellau. Gosododd Mansergh y draphont gyfan ar oledd ysgafn, 1 mewn 2,300 ar gyfartaledd, fel bod y dŵr yn llifo yr holl ffordd drwy ddisgyrchiant yn unig. Dros ganrif yn ddiweddarach mae’n dal i wneud hynny.[[cite:dv-evt-building,dv-pcw-elan]]",
        "Ar 21 Gorffennaf 1904 daeth y Brenin Edward VII a’r Frenhines Alexandra i Gwm Elan i agor y cyflenwad, a Mansergh a’u tywysodd o amgylch y gweithfeydd. Ryw wythnos yn ddiweddarach dechreuodd y dŵr lifo i Birmingham yn ddi-dor.[[cite:dv-graces-mansergh,dv-evt-building]]",
        "## Ei flynyddoedd olaf",
        "Erbyn hynny roedd Mansergh ar frig ei broffesiwn. Bu’n Llywydd Sefydliad y Peirianwyr Sifil yn 1900–1901, ac yn 1901 fe’i gwnaed yn Gymrawd y Gymdeithas Frenhinol. Bu farw yn ei gartref yn Hampstead ar 15 Mehefin 1905, yn un ar ddeg a thrigain oed, a chariodd ei feibion ei gwmni yn ei flaen.[[cite:dv-ice-presidents,dv-graces-mansergh,dv-graces-wlmansergh]]",
        "Mae cerddwyr a gwylwyr adar yn caru’r llynnoedd a wnaeth yng Nghwm Elan heddiw, ond cofir yr hen gwm hefyd. Adroddir ei hanes, a hanes Llanwddyn a Chapel Celyn, yn fy stori hir Dŵr a’r cymoedd a foddwyd.[[cite:dv-evt-lost]]",
    ],
    refs=[
        ("p", "Parliament", "Birmingham Corporation Water Act 1892", "55 & 56 Vict. c. clxxiii",
         "The Act that let Birmingham take the water of the Elan and the Claerwen.",
         "Y Ddeddf a roddodd hawl i Birmingham gymryd dŵr Elan a Chlaerwen."),
        ("p", "James Mansergh", "The water supply of the city of Toronto, Canada", "Westminster, 1896",
         "Mansergh’s own report for Toronto, an example of his work far from home.",
         "Adroddiad Mansergh ei hun i Toronto, enghraifft o’i waith ymhell o gartref.",
         "https://www.canadiana.ca/view/oocihm.37239"),
        ("w", "Grace’s Guide", "James Mansergh", "gracesguide.co.uk",
         "His life and works, with his obituary of 1905.",
         "Ei fywyd a’i waith, gyda’i ysgrif goffa o 1905.",
         "https://www.gracesguide.co.uk/James_Mansergh"),
        ("w", "Elan Valley Trust", "Building of the Dams", "elanvalley.org.uk",
         "How the dams, the railway and Elan Village were built.",
         "Sut y codwyd yr argaeau, y rheilffordd a Phentref Elan.",
         "https://elanvalley.org.uk/heritage/reservoir-dams/building-of-the-dams/"),
        JOHN_DAVIES, ENCYC,
    ],
)

# ---------------------------------------------------------------- Meic Stephens
LONG["meic-stephens"] = dict(
    en=[
        "Meic Stephens was a writer, poet and editor who did more than almost anyone of his time to give the literature of Wales, in both its languages, a home and a public. He is remembered too for two words he painted on a ruined wall by the coast road at Llanrhystud, which became the cry of a nation: Cofiwch Dryweryn, Remember Tryweryn.[[cite:dv-guardian-stephens,pcw-cofiwch]]",
        "|| Born | 23 July 1938, Treforest[[cite:dv-dwb-stephens]]",
        "|| Founded | Poetry Wales, 1965[[cite:dv-guardian-stephens]]",
        "|| Literature director | Welsh Arts Council, 1967–1990[[cite:dv-dwb-stephens]]",
        "|| Edited | The Oxford Companion to the Literature of Wales, 1986[[cite:dv-guardian-stephens,dv-aber-stephens]]",
        "|| Died | 2 July 2018, Cardiff[[cite:dv-dwb-stephens,dv-lsw-stephens]]",
        "## A boy from Treforest",
        "Meic Stephens was born on 23 July 1938 at 50 Meadow Street, Treforest, near Pontypridd.[[cite:dv-dwb-stephens]] His family did not speak Welsh, and he gave many years to mastering the language, until he wrote and spoke it as his own. He studied at Aberystwyth.[[cite:dv-telegraph-stephens,dv-aber-stephens]]",
        "In the early 1960s, while he was still teaching, he set up his own small press, Triskel, and in 1965 he launched the magazine Poetry Wales, which gave a new generation of poets of Wales a place to be read.[[cite:dv-guardian-stephens]]",
        "## Cofiwch Dryweryn",
        "In the 1960s Liverpool was drowning the valley of Capel Celyn, near Bala, against the will of almost every voice in Wales. Meic Stephens drove round Wales with a friend looking for a wall that every passer-by would see. He found one in the ruins of the cottage of Troed-y-rhiw, beside the coast road at Llanrhystud, and in fifteen or twenty minutes he painted on it the words that became a national cry.[[cite:pcw-cofiwch,nlw-tryweryn]]",
        "He first wrote ‘Cofiwch Tryweryn’; later hands gave it the mutation that Welsh grammar asks for, ‘Cofiwch Dryweryn’. The wall has been painted again and again ever since, and its words are now on walls all over Wales.[[cite:pcw-cofiwch,dv-coflein-cofiwch]]",
        "## Standing up for Welsh",
        "He stood up for Wales in other ways too. On 2 February 1963 he was on Pont Trefechan in Aberystwyth for the first protest of Cymdeithas yr Iaith Gymraeg, when the young members of the new society sat down in the road to ask for official status for the Welsh language.[[cite:dv-dwb-stephens,dv-aber-stephens,dv-trefechan]] In 1966 he stood for Plaid Cymru in Merthyr Tydfil.[[cite:dv-aber-stephens]]",
        "## The champion of the literature of Wales",
        "In 1967 he became literature director of the Welsh Arts Council, and for twenty-three years, until 1990, he helped writers, magazines and publishers in both Welsh and English across the land.[[cite:dv-dwb-stephens,dv-guardian-stephens]]",
        "His greatest single work was The Oxford Companion to the Literature of Wales, which he edited and which appeared in 1986: a great book of reference to the writers, books and traditions of Wales over fifteen centuries. It came out later in a new edition as The New Companion to the Literature of Wales.[[cite:dv-guardian-stephens,dv-aber-stephens]] Later he taught at the University of Glamorgan, where he became a professor, and he was made a Fellow of the Learned Society of Wales.[[cite:dv-lsw-stephens,dv-aber-stephens]]",
        "## His memorial",
        "Meic Stephens died in Cardiff on 2 July 2018, at the age of seventy-nine.[[cite:dv-dwb-stephens,dv-lsw-stephens]] The Guardian called him one of the most productive and influential figures in the writing of Wales.[[cite:dv-guardian-stephens]]",
        "His shelves of books are one memorial. The other stands by the road at Llanrhystud, red and white, painted fresh by people who never met him. When the wall was knocked down in April 2019, volunteers rebuilt it the next day, and within weeks more than a hundred copies of his two words had been painted across Wales and beyond.[[cite:pcw-cofiwch]] The story of the wall, and of the drowned valleys behind it, is told in my long read Water and the drowned valleys.[[cite:pcw-cofiwch]]",
    ],
    cy=[
        "Awdur, bardd a golygydd oedd Meic Stephens, a wnaeth fwy na bron neb yn ei oes i roi cartref a chynulleidfa i lenyddiaeth Cymru, yn ei dwy iaith. Fe’i cofir hefyd am ddau air a baentiodd ar wal adfail ger ffordd yr arfordir yn Llanrhystud, a ddaeth yn gri cenedl: Cofiwch Dryweryn.[[cite:dv-guardian-stephens,pcw-cofiwch]]",
        "|| Ganed | 23 Gorffennaf 1938, Trefforest[[cite:dv-dwb-stephens]]",
        "|| Sefydlodd | Poetry Wales, 1965[[cite:dv-guardian-stephens]]",
        "|| Cyfarwyddwr llenyddiaeth | Cyngor Celfyddydau Cymru, 1967–1990[[cite:dv-dwb-stephens]]",
        "|| Golygodd | The Oxford Companion to the Literature of Wales, 1986[[cite:dv-guardian-stephens,dv-aber-stephens]]",
        "|| Bu farw | 2 Gorffennaf 2018, Caerdydd[[cite:dv-dwb-stephens,dv-lsw-stephens]]",
        "## Bachgen o Drefforest",
        "Ganed Meic Stephens ar 23 Gorffennaf 1938 yn 50 Meadow Street, Trefforest, ger Pontypridd.[[cite:dv-dwb-stephens]] Nid oedd ei deulu’n siarad Cymraeg, a rhoddodd flynyddoedd lawer i feistroli’r iaith, nes ei bod yn eiddo iddo ar lafar ac ar bapur. Bu’n astudio yn Aberystwyth.[[cite:dv-telegraph-stephens,dv-aber-stephens]]",
        "Ar ddechrau’r 1960au, tra oedd yn dal i ddysgu, sefydlodd ei wasg fach ei hun, Triskel, ac yn 1965 lansiodd y cylchgrawn Poetry Wales, a roddodd i genhedlaeth newydd o feirdd Cymru le i gael eu darllen.[[cite:dv-guardian-stephens]]",
        "## Cofiwch Dryweryn",
        "Yn y 1960au roedd Lerpwl yn boddi cwm Capel Celyn, ger y Bala, yn erbyn ewyllys bron pob llais yng Nghymru. Gyrrodd Meic Stephens o amgylch Cymru gyda chyfaill yn chwilio am wal y byddai pob teithiwr yn ei gweld. Cafodd hyd i un yn adfeilion bwthyn Troed-y-rhiw, ger ffordd yr arfordir yn Llanrhystud, a mewn pymtheg neu ugain munud paentiodd arni’r geiriau a ddaeth yn gri cenedlaethol.[[cite:pcw-cofiwch,nlw-tryweryn]]",
        "‘Cofiwch Tryweryn’ a ysgrifennodd gyntaf; rhoddodd dwylo diweddarach iddo’r treiglad y mae gramadeg y Gymraeg yn ei ofyn, ‘Cofiwch Dryweryn’. Mae’r wal wedi’i hailbaentio dro ar ôl tro byth oddi ar hynny, ac mae ei geiriau bellach ar waliau ledled Cymru.[[cite:pcw-cofiwch,dv-coflein-cofiwch]]",
        "## Sefyll dros y Gymraeg",
        "Safodd dros Gymru mewn ffyrdd eraill hefyd. Ar 2 Chwefror 1963 roedd ar Bont Trefechan yn Aberystwyth ar gyfer protest gyntaf Cymdeithas yr Iaith Gymraeg, pan eisteddodd aelodau ifanc y gymdeithas newydd yn y ffordd i ofyn am statws swyddogol i’r Gymraeg.[[cite:dv-dwb-stephens,dv-aber-stephens,dv-trefechan]] Yn 1966 safodd dros Blaid Cymru ym Merthyr Tudful.[[cite:dv-aber-stephens]]",
        "## Hyrwyddwr llenyddiaeth Cymru",
        "Yn 1967 daeth yn gyfarwyddwr llenyddiaeth Cyngor Celfyddydau Cymru, ac am dair blynedd ar hugain, hyd 1990, bu’n helpu awduron, cylchgronau a chyhoeddwyr yn Gymraeg ac yn Saesneg ledled y wlad.[[cite:dv-dwb-stephens,dv-guardian-stephens]]",
        "Ei gamp fwyaf oedd The Oxford Companion to the Literature of Wales, a olygodd ac a ymddangosodd yn 1986: cyfrol gyfeirio fawr am awduron, llyfrau a thraddodiadau Cymru dros bymtheg canrif. Daeth allan yn ddiweddarach mewn argraffiad newydd fel The New Companion to the Literature of Wales.[[cite:dv-guardian-stephens,dv-aber-stephens]] Yn ddiweddarach bu’n dysgu ym Mhrifysgol Morgannwg, lle daeth yn athro, ac fe’i gwnaed yn Gymrawd Cymdeithas Ddysgedig Cymru.[[cite:dv-lsw-stephens,dv-aber-stephens]]",
        "## Ei gofeb",
        "Bu farw Meic Stephens yng Nghaerdydd ar 2 Gorffennaf 2018, yn naw a thrigain oed.[[cite:dv-dwb-stephens,dv-lsw-stephens]] Galwodd The Guardian ef yn un o ffigurau mwyaf cynhyrchiol a dylanwadol llên Cymru.[[cite:dv-guardian-stephens]]",
        "Mae ei silffoedd llyfrau’n un gofeb. Mae’r llall yn sefyll wrth y ffordd yn Llanrhystud, yn goch a gwyn, wedi’i phaentio’n ffres gan bobl na chwrddon nhw ag ef erioed. Pan fwriwyd y wal i lawr ym mis Ebrill 2019, fe’i hailgodwyd gan wirfoddolwyr drannoeth, ac o fewn wythnosau roedd mwy na chant o gopïau o’i ddau air wedi’u paentio ledled Cymru a thu hwnt.[[cite:pcw-cofiwch]] Adroddir hanes y wal, a’r cymoedd a foddwyd y tu ôl iddi, yn fy stori hir Dŵr a’r cymoedd a foddwyd.[[cite:pcw-cofiwch]]",
    ],
    refs=[
        ("b", "Meic Stephens (ed.)", "The Oxford Companion to the Literature of Wales", "Oxford University Press, 1986",
         "His great guide to the writers and books of Wales, in both languages.",
         "Ei arweinlyfr mawr i awduron a llyfrau Cymru, yn y ddwy iaith."),
        ("b", "Meic Stephens (ed.)", "The New Companion to the Literature of Wales", "University of Wales Press, 1998",
         "The revised edition of the Companion.",
         "Argraffiad diwygiedig y Cydymaith.",
         "https://uwp.co.uk/book/the-new-companion-to-the-literature-of-wales"),
        ("b", "Einion Thomas", "Capel Celyn: Deng Mlynedd o Chwalu / Ten Years of Destruction, 1955–1965", "Cyhoeddiadau Barddas and Gwynedd Council, 2007",
         "The bilingual history of the drowned valley that his wall remembers.",
         "Hanes dwyieithog y cwm a foddwyd y mae ei wal yn ei gofio."),
        ("w", "Desmond Clifford", "STEPHENS, MICHAEL (Meic) (1938–2018)", "Dictionary of Welsh Biography",
         "His life in the national biography of Wales.",
         "Ei fywyd yng nghofiant cenedlaethol Cymru.",
         "https://biography.wales/article/s14-STEP-MEI-1938"),
        DWB,
    ],
)
