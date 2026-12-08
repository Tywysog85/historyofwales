# Water and the drowned valleys: from Vyrnwy and Cwm Elan to Capel Celyn: the long read on the reservoirs of Wales
# (story-drowned-valleys.html, at /en/long-reads/drowned-valleys and, with a Welsh name of its own,
# /cy/erthyglau/y-cymoedd-boddedig: CY_NAMES in src/routes.py), its pictures, sources and reading list, two new person
# pages (James Mansergh, Meic Stephens), three new places on the map (Lake Vyrnwy, the Elan Valley dams, the Cofiwch
# Dryweryn wall) and two new timeline events (Llanwddyn 1888, the Elan Valley water 1904).
# Ifan's draft (written with another AI tool) of 18 November 2026. It tells Vyrnwy and Elan in full and Capel Celyn
# briefly, linking to the long reads that already tell Tryweryn (src/tryweryn.py), MAC and the Free Wales Army
# (src/mac.py). Fuller pages: person_long_industrial_i.py, place_long_industrial_d.py, event_long_industrial_e.py.
#
# Checked against the sources, 18 November 2026, and corrected where the record differs (Ifan was told each one):
#  - Llanwddyn: about forty houses, three inns, a corn mill and St John's church (Coflein); the water company's count of
#    37 houses, ten farmhouses and two chapels is given too. The draft's "five-mile lake" is left out.
#  - The Vyrnwy dam was designed by Thomas Hawksley and finished by G. F. Deacon (Cadw), not Deacon alone; it is of local
#    stone, not "giant slate blocks", and 358 m long. Water reached Liverpool in 1892.
#  - Elan: the aqueduct falls on average 1 in 2,300 (about 2.3 feet a mile), not "sixteen inches every mile". The Elan
#    Valley Trust counts 44 homes lost, 18 of them farms, with a school and a church, not "eighteen cottages, a school, a
#    chapel". No source for "more than a thousand navvies" under Mansergh's "strict rules", so that is left out.
#  - Shelley stayed at Cwm Elan in 1811 (with his cousin Thomas Grove); Nantgwyllt was the house he tried to rent in 1812.
#  - Capel Celyn: the march to Liverpool was led by Gwynfor Evans; there is no source that the villagers' leaders were
#    "shouted down" in the council chamber, so that is left out. The council voted 95 to 1.
#  - 3 July 1957: second reading carried by 166 to 117 (Daily Post); 35 of the 36 members for Wales opposed it and none
#    voted for it (the draft's "not a single one of thirty-six voted in favour" is true; "36 voted against" is not).
#  - 1963: the three men planted the charge on the night of 9 to 10 February; nobody was hurt; Emyr Llywelyn Jones was
#    jailed for a year (WalesOnline). The draft's "before their arrest and imprisonment" of all three is simplified.
#  - 21 October 1965: no source for the Union Jack being cut down or Hen Wlad Fy Nhadau being sung, so the text keeps to
#    what the National Library records (cut microphone wires, a ceremony of under three minutes).
#  - Clywedog and Brianne "drowned no village": left out (Clywedog took farms).
#  - Wales Act 2017: it provided for the Senedd's water powers to follow the border and removed the intervention power of
#    ministers in London; the alignment section has not yet been brought into force, so "finally passed to the Senedd"
#    is not said. The typo "finalmente" is gone.
#  - Reading list: Owen Roberts, "The Politics of Welsh Water" (Welsh History Review, 2006) and Mansergh's 1904 "Short
#    History" could not be found and are left out; Wyn Thomas's Hands Off Wales is kept (University of Wales Press 2022
#    edition, as on the MAC page). Einion Thomas's Capel Celyn (2007) is kept.
#  - Map: the Cofiwch Dryweryn wall stands at about 52.3205 N, 4.1281 W (GPS of a Commons photograph), north of
#    Llanrhystud, not 52.290 N, 4.156 W as in the draft. Llyn Celyn was already on the map (place-celyn).
#  - Ifan's "debate" notes (historians who say the Victorian dams were welcomed, or that the 1960s campaigners harmed their
#    cause) are not used: the long read tells what happened, proudly and plainly.
# Pictures: Wikimedia Commons, November 2026 (looked up with the Commons API; credits below).

from drowned_en import P as _EN
from drowned_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the Cofiwch Dryweryn wall at Llanrhystud.
TOP = "Cofiwch Dryweryn (after 2019 repair) Llanrhystud.jpg 01.jpg"
TOP_CREDIT = ("Peter Brown", _SA4[0], _SA4[1],
              "The Cofiwch Dryweryn wall beside the A487 at Llanrhystud, Ceredigion, repainted after it was rebuilt in 2019",
              "Mur Cofiwch Dryweryn ger yr A487 yn Llanrhystud, Ceredigion, wedi’i ailbaentio ar ôl ei ailgodi yn 2019")

FIGS = {
    "llanwddyn": _f("Llanwddyn NLW3363546.jpg", "John Thomas, National Library of Wales", _PD,
                    "Llanwddyn about 1885, before the water came: a glass plate photograph by John Thomas",
                    "Llanwddyn tua 1885, cyn i’r dŵr ddod: ffotograff plât gwydr gan John Thomas", 602, 430),
    "building": _f("Building the dam, Llanwddyn NLW3361920.jpg", "John Thomas, National Library of Wales", _PD,
                   "Building the Vyrnwy dam at Llanwddyn, about 1885, photographed by John Thomas",
                   "Codi argae Efyrnwy yn Llanwddyn, tua 1885, ffotograff gan John Thomas", 592, 443),
    "vyrnwy": _f("Lake Vyrnwy Dam into the sun.jpg", "Sterim64", _SA4,
                 "The Vyrnwy dam, the first large masonry dam in Britain, with its road on stone arches",
                 "Argae Efyrnwy, yr argae maen mawr cyntaf ym Mhrydain, a’i ffordd ar fwâu cerrig", 5848, 3824),
    "tower": _f("Vyrnwy Straining Tower.jpg", "JulesBywater", _SA4,
                "The straining tower standing in Lake Vyrnwy, where Liverpool’s water begins its journey",
                "Y tŵr hidlo yn sefyll yn Llyn Efyrnwy, lle mae dŵr Lerpwl yn dechrau ei daith", 2157, 1971),
    "caban-coch": _f("Caban Coch Dam - geograph.org.uk - 2481228.jpg", "Phillip Perry", _SA2,
                     "Caban Coch, the lowest of the Elan Valley dams, below which the water sets out for Birmingham",
                     "Caban Coch, yr isaf o argaeau Cwm Elan, y mae’r dŵr yn cychwyn oddi tano am Birmingham", 4000, 3000),
    "garreg-ddu": _f("Garreg Ddu Viaduct and submerged dam - geograph.org.uk - 4353115.jpg", "Ian Capper", _SA2,
                     "The Garreg Ddu viaduct over the submerged dam; the house of Cwm Elan, where Shelley stayed, lies under this water",
                     "Traphont Garreg Ddu dros yr argae dan y dŵr; mae tŷ Cwm Elan, lle’r arhosodd Shelley, dan y dŵr hwn", 800, 530),
    "mansergh": _f("James Mansergh.jpg", "William Mainwaring Palin", _PD,
                   "James Mansergh, engineer of the Elan Valley water, painted by William Mainwaring Palin in 1903 (Lancaster Town Hall)",
                   "James Mansergh, peiriannydd dŵr Cwm Elan, wedi’i baentio gan William Mainwaring Palin yn 1903 (Neuadd y Dref Caerhirfryn)", 700, 944),
    "wall-2008": _f("Cofiwch Dryweryn - Remember Tryweryn - geograph.org.uk - 889023.jpg", "Ceri Thomas", _SA2,
                    "The Cofiwch Dryweryn wall at Llanrhystud in 2008, a landmark for travellers between north and south for decades",
                    "Mur Cofiwch Dryweryn yn Llanrhystud yn 2008, tirnod i deithwyr rhwng y gogledd a’r de ers degawdau", 640, 461),
    "wall-wide": _f("Wider view of Cofiwch Dryweryn memorial (after 2019 repair) Llanrhystud.jpg", "Peter Brown", _SA4,
                    "The ruined cottage of Troed-y-rhiw and its painted wall by the A487, after the repair of 2019",
                    "Adfail bwthyn Troed-y-rhiw a’i fur wedi’i baentio ger yr A487, ar ôl atgyweirio 2019", 4640, 3480),
}

STORY = dict(id="drowned-valleys", era="industrial", art="sunken", mins=10, figs=FIGS,
  people=["james-mansergh", "gwynfor-evans", "meic-stephens", "saunders-lewis", "john-barnard-jenkins", "cayo-evans"],
  places=["vyrnwy", "elan", "celyn", "cofiwch-dryweryn"],
  events=["Llanwddyn drowned for Liverpool", "The Elan Valley water opens", "The march to Liverpool", "The Tryweryn Act",
          "MAC strikes at Tryweryn", "Tryweryn", "Gwynfor Evans elected", "Liverpool says sorry", "Cofiwch Dryweryn across Wales"],
  links=[("story-llanwddyn.html", "The Drowning of Llanwddyn and Lake Vyrnwy", "Boddi Llanwddyn a Llyn Efyrnwy"),
         ("story-tryweryn.html", "Cofiwch Dryweryn: the drowning of Capel Celyn", "Cofiwch Dryweryn: boddi Capel Celyn"),
         ("story-mac.html", "MAC: the Movement for the Defence of Wales", "MAC: Mudiad Amddiffyn Cymru"),
         ("story-fwa.html", "The Free Wales Army", "Byddin Rhyddid Cymru"),
         ("place-vyrnwy.html", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn"),
         ("place-elan.html", "The Elan Valley dams", "Argaeau Cwm Elan"),
         ("place-celyn.html", "Capel Celyn", "Capel Celyn"),
         ("place-cofiwch-dryweryn.html", "The Cofiwch Dryweryn wall", "Mur Cofiwch Dryweryn"),
         ("person-gwynfor-evans.html", "Gwynfor Evans", "Gwynfor Evans"),
         ("person-meic-stephens.html", "Meic Stephens, who painted the wall", "Meic Stephens, a baentiodd y mur"),
         ("person-james-mansergh.html", "James Mansergh, engineer of the Elan dams", "James Mansergh, peiriannydd argaeau Elan"),
         ("person-john-barnard-jenkins.html", "John Jenkins, leader of MAC", "John Jenkins, arweinydd MAC"),
         ("person-cayo-evans.html", "Cayo Evans of the Free Wales Army", "Cayo Evans o Fyddin Rhyddid Cymru"),
         ("story-epynt.html", "Cofiwch Epynt: the clearing of the mountain, 1940", "Cofiwch Epynt: clirio’r mynydd, 1940")],
  en="Water and the drowned valleys: from Vyrnwy and Cwm Elan to Capel Celyn",
  cy="Dŵr a’r cymoedd a foddwyd: o Efyrnwy a Chwm Elan i Gapel Celyn",
  sumEn="For eighty years the cities of England dammed the valleys of Wales for water: Llanwddyn under Lake Vyrnwy in 1888, the farms and houses of Cwm Elan for Birmingham in 1904, and Capel Celyn in 1965, the drowning that woke a nation.",
  sumCy="Am bedwar ugain mlynedd cronnodd dinasoedd Lloegr gymoedd Cymru am ddŵr: Llanwddyn dan Lyn Efyrnwy yn 1888, ffermydd a thai Cwm Elan i Birmingham yn 1904, a Chapel Celyn yn 1965, y boddi a ddeffrodd genedl.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; their fuller pages
# are in src/person_long_industrial_i.py)
from people2a import P as _P
PEOPLE = [
 _P("james-mansergh", "industrial", "1834–1905", "James Mansergh", "James Mansergh", "Engineer of the Elan Valley dams", "Peiriannydd argaeau Cwm Elan", "", "science",
    "The civil engineer who built the Elan Valley dams for Birmingham, opened in 1904, with an aqueduct that carries Welsh water 73 miles by gravity alone.",
    "Y peiriannydd sifil a gododd argaeau Cwm Elan i Birmingham, a agorwyd yn 1904, â thraphont ddŵr sy’n cludo dŵr Cymru 73 milltir drwy rym disgyrchiant yn unig.",
    ["James Mansergh was the engineer of the Elan Valley water scheme, which Birmingham Corporation won from Parliament in 1892. He planned the chain of dams above Rhaeadr Gwy and the aqueduct that carries the water to Frankley, falling on average one foot in every 2,300, so that it flows by gravity alone.",
     "King Edward VII and Queen Alexandra opened the works on 21 July 1904. Mansergh died the next year, in 1905."],
    ["James Mansergh oedd peiriannydd cynllun dŵr Cwm Elan, a enillodd Corfforaeth Birmingham gan y Senedd yn 1892. Cynlluniodd y gadwyn o argaeau uwchben Rhaeadr Gwy a’r draphont sy’n cludo’r dŵr i Frankley, gan ddisgyn ar gyfartaledd un droedfedd ym mhob 2,300, fel ei fod yn llifo drwy rym disgyrchiant yn unig.",
     "Agorodd y Brenin Edward VII a’r Frenhines Alexandra y gwaith ar 21 Gorffennaf 1904. Bu farw Mansergh y flwyddyn wedyn, yn 1905."]),
 _P("meic-stephens", "modern", "1938–2018", "Meic Stephens", "Meic Stephens", "Writer who painted Cofiwch Dryweryn", "Yr awdur a baentiodd Cofiwch Dryweryn", "", "words",
    "Writer, poet and editor from Treforest, founder of Poetry Wales and editor of the Companion to the Literature of Wales, who painted the first Cofiwch Dryweryn on the wall at Llanrhystud.",
    "Awdur, bardd a golygydd o Drefforest, sylfaenydd Poetry Wales a golygydd y Cydymaith i Lenyddiaeth Cymru, a baentiodd y Cofiwch Dryweryn cyntaf ar y mur yn Llanrhystud.",
    ["Meic Stephens was born in Treforest in 1938 and learned Welsh as a young man. He founded the magazine Poetry Wales in 1965, served the literature of Wales for many years at the Welsh Arts Council, and edited the great Companion to the Literature of Wales.",
     "In the 1960s, angry at the drowning of Capel Celyn, he painted two words on a ruined wall beside the coast road at Llanrhystud: Cofiwch Dryweryn. The wall became a national memorial. He died in 2018."],
    ["Ganed Meic Stephens yn Nhrefforest yn 1938 a dysgodd Gymraeg yn ŵr ifanc. Sefydlodd y cylchgrawn Poetry Wales yn 1965, gwasanaethodd lenyddiaeth Cymru am flynyddoedd lawer yng Nghyngor Celfyddydau Cymru, a golygodd y Cydymaith mawr i Lenyddiaeth Cymru.",
     "Yn y 1960au, yn ddig at foddi Capel Celyn, paentiodd ddau air ar fur adfail ger ffordd yr arfordir yn Llanrhystud: Cofiwch Dryweryn. Daeth y mur yn gofeb genedlaethol. Bu farw yn 2018."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("vyrnwy", "Lake Vyrnwy and Llanwddyn", "Llyn Efyrnwy a Llanwddyn", "industrial", 52.7568, -3.4625, "1888", "arches", "",
  "Liverpool’s reservoir in the hills of Maldwyn, behind the first large masonry dam in Britain, built 1881 to 1890; the old village of Llanwddyn lies under the water, and the new one stands below the dam.",
  "Cronfa ddŵr Lerpwl ym mryniau Maldwyn, y tu ôl i’r argae maen mawr cyntaf ym Mhrydain, a godwyd rhwng 1881 a 1890; mae hen bentref Llanwddyn dan y dŵr, a’r un newydd yn sefyll islaw’r argae."),
 ("elan", "The Elan Valley dams", "Argaeau Cwm Elan", "industrial", 52.2706, -3.5740, "1904", "arches", "",
  "The chain of Victorian dams above Rhaeadr Gwy that has sent Welsh water to Birmingham by gravity since 1904; forty-four properties, among them farms, a school and a church, went under the lakes.",
  "Y gadwyn o argaeau Fictoraidd uwchben Rhaeadr Gwy sydd wedi anfon dŵr Cymru i Birmingham drwy rym disgyrchiant er 1904; aeth pedwar deg pedwar o eiddo, yn eu plith ffermydd, ysgol ac eglwys, dan y llynnoedd."),
 ("cofiwch-dryweryn", "The Cofiwch Dryweryn wall", "Mur Cofiwch Dryweryn", "modern", 52.3205, -4.1281, "1960s", "stone", "",
  "The ruined cottage wall beside the A487 north of Llanrhystud, on the road to Aberystwyth, where Meic Stephens painted Cofiwch Dryweryn in the 1960s: the best known memorial in Wales.",
  "Mur y bwthyn adfail ger yr A487 i’r gogledd o Lanrhystud, ar y ffordd i Aberystwyth, lle paentiodd Meic Stephens Cofiwch Dryweryn yn y 1960au: y gofeb fwyaf adnabyddus yng Nghymru."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages are
# in src/event_long_industrial_e.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY, key,
# place, Wikipedia title)
EVENTS = [
 ("industrial", 1888, 0, 0, "11-28", "Llanwddyn drowned for Liverpool", "Boddi Llanwddyn i Lerpwl",
  "The valves of Liverpool’s new dam on the Efyrnwy are closed, and Lake Vyrnwy begins to rise over the village of Llanwddyn, its homes, inns and church.",
  "Caeir falfiau argae newydd Lerpwl ar afon Efyrnwy, a dechreua Llyn Efyrnwy godi dros bentref Llanwddyn, ei gartrefi, ei dafarnau a’i eglwys.",
  0, "vyrnwy", ""),
 ("industrial", 1904, 0, 0, "07-21", "The Elan Valley water opens", "Agor dŵr Cwm Elan",
  "King Edward VII opens Birmingham’s dams in Cwm Elan, which send Welsh water 73 miles to the city by gravity alone; forty-four properties, among them farms, a school and a church, were lost.",
  "Mae’r Brenin Edward VII yn agor argaeau Birmingham yng Nghwm Elan, sy’n anfon dŵr Cymru 73 milltir i’r ddinas drwy rym disgyrchiant yn unig; collwyd pedwar deg pedwar o eiddo, yn eu plith ffermydd, ysgol ac eglwys.",
  0, "elan", ""),
]

# ---------------------------------------------------------------- reading list
from mac import _WYN_HANDS
EINION = (_B, "Einion Thomas", "Capel Celyn: Deng Mlynedd o Chwalu / Ten Years of Destruction, 1955–1965", "Cyhoeddiadau Barddas and Gwynedd Council, 2007",
          "The archivist’s bilingual history of the valley’s last ten years, with the photographs and papers of the time.",
          "Hanes dwyieithog yr archifydd am ddeng mlynedd olaf y cwm, gyda lluniau a phapurau’r cyfnod.")
REFS = {
 "drowned-valleys": dict(dwb=["gwynfor-evans", "saunders-lewis", "cayo-evans"], items=[
   (_O, "House of Commons", "Hansard: Liverpool Corporation Bill [Lords], 3 July 1957", "Parliamentary Debates, fifth series, volume 572",
    "T. W. Jones, member for Meirionnydd, moves that the House refuse a bill to uproot an entire community.",
    "T. W. Jones, aelod Meirionnydd, yn cynnig bod y Tŷ yn gwrthod mesur i ddiwreiddio cymuned gyfan.",
    "https://api.parliament.uk/historic-hansard/commons/1957/jul/03/liverpool-corporation-bill-lords-by-order"),
   (_O, "National Library of Wales", "The Geoff Charles photographic collection", "Aberystwyth",
    "Charles’s photographs of Capel Celyn in its last years, of the march and of the opening of Llyn Celyn.",
    "Lluniau Charles o Gapel Celyn yn ei flynyddoedd olaf, o’r orymdaith ac o agoriad Llyn Celyn."),
   (_O, "National Library of Wales", "The John Thomas photographs", "Aberystwyth",
    "Glass plate photographs of Llanwddyn and the building of the Vyrnwy dam in the 1880s.",
    "Ffotograffau plât gwydr o Lanwddyn ac o godi argae Efyrnwy yn yr 1880au."),
   EINION, _WYN_HANDS,
   (_W, "Cadw", "Lake Vyrnwy Dam, listed building 15621", "cadw.gov.wales",
    "The Grade I listing of the dam, with its history and builders.", "Rhestriad Gradd I yr argae, gyda’i hanes a’i adeiladwyr.",
    "https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=15621"),
   (_W, "Elan Valley Trust", "The Lost Valleys", "elanvalley.org.uk",
    "The homes, farms, school and church that went under the Elan lakes, and the houses Shelley knew.",
    "Y cartrefi, y ffermydd, yr ysgol a’r eglwys a aeth dan lynnoedd Elan, a’r tai yr adwaenai Shelley.",
    "https://www.elanvalley.org.uk/discover/reservoirs-dams/lost-valleys"),
   (_W, "People’s Collection Wales", "Reservoirs of Wales", "peoplescollection.wales",
    "Photographs and the story of the reservoirs of Wales, from Vyrnwy to Llyn Celyn.",
    "Lluniau a hanes cronfeydd dŵr Cymru, o Efyrnwy i Lyn Celyn.",
    "https://www.peoplescollection.wales/content/reservoirs-wales"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("dw-dailypost-1957", "Daily Post", "Daily Post", "Tryweryn: Government’s ‘imperious’ handling of flooding of Snowdonia valley questioned",
         "North Wales Live (Daily Post)", "North Wales Live (Daily Post)",
         "The Liverpool scheme’s second reading in the Commons in July 1957 was carried by 166 votes to 117; none of the 36 MPs for Wales voted for the bill.",
         "Cariwyd ail ddarlleniad cynllun Lerpwl yn Nhŷ’r Cyffredin ym mis Gorffennaf 1957 o 166 o bleidleisiau i 117; ni phleidleisiodd yr un o 36 AS Cymru dros y mesur.",
         url="https://www.dailypost.co.uk/news/north-wales-news/tryweryn-governments-imperious-handling-flooding-10266102"),
    _src("dw-walesonline-1963", "WalesOnline", "WalesOnline", "Tryweryn bomber recounts his role in the attempt to stop the flooding",
         "WalesOnline", "WalesOnline",
         "On 9 February 1963 Owain Williams, Emyr Llewelyn Jones and John Albert Jones planted a charge at the electricity transformer powering the Tryweryn works, timed for the early hours so that no one was hurt; Emyr Llewelyn Jones, who would not name the others, was jailed for a year.",
         "Ar 9 Chwefror 1963 gosododd Owain Williams, Emyr Llewelyn Jones a John Albert Jones ffrwydryn wrth y trawsnewidydd trydan a bwerai waith Tryweryn, wedi’i amseru at oriau mân y bore fel na châi neb niwed; carcharwyd Emyr Llewelyn Jones, na fynnai enwi’r lleill, am flwyddyn.",
         url="https://www.walesonline.co.uk/news/wales-news/tryweryn-bomber-recounts-role-attempt-11113708"),
    _src("dw-walesact-2017", "Wales Act 2017", "Deddf Cymru 2017", "Wales Act 2017, Part 2: water",
         "legislation.gov.uk", "legislation.gov.uk",
         "Section 48 provides for the Senedd’s power over water and sewerage to follow the border of Wales; section 50 sets up a water protocol between the two governments; section 52 repeals the powers of ministers in London to intervene to protect water resources, supply or quality in England.",
         "Mae adran 48 yn darparu i rym y Senedd dros ddŵr a charthffosiaeth ddilyn ffin Cymru; mae adran 50 yn sefydlu protocol dŵr rhwng y ddwy lywodraeth; mae adran 52 yn diddymu grym gweinidogion yn Llundain i ymyrryd i ddiogelu adnoddau, cyflenwad neu ansawdd dŵr yn Lloegr.",
         url="https://www.legislation.gov.uk/ukpga/2017/4/part/2/crossheading/water-etc"),
])
