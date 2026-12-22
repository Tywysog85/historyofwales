# Silver in the hills: the 'Welsh Potosi' and the King's Mint at Aberystwyth: the long read on the lead and silver mines
# of mid Wales (story-silver-and-lead.html, at /en/long-reads/silver-and-lead and, with a Welsh name of its own,
# /cy/erthyglau/arian-a-phlwm: CY_NAMES in src/routes.py), its pictures, sources and reading list, two new person pages
# (Thomas Bushell and Sir Carbery Pryse), four new places on the map and two new timeline events.
# Written by Ifan himself and sent in full, 17 November 2026 ("add this in english and welsh"). The words are his, in
# src/silver_en.py, with the Welsh translation in src/silver_cy.py (paragraph for paragraph).
# features.py adds STORY; cites.py adds CITES; build.py adds REFS; people2.py adds PEOPLE; places3.py adds PLACES;
# data.py adds EVENTS (their fuller pages are in event_long_tudor_b.py); the person pages are in person_long_tudor_e.py.
#
# Checked against the sources, 17 November 2026, and corrected quietly where the record differs (Ifan was told each one):
#  - Copa Hill was a copper mine: the Bronze Age miners dug copper ore (chalcopyrite), not lead (Timberlake).
#  - The Banc Tynddol disc is dated about 2450–2150 BC: "more than four thousand years ago".
#  - Myddelton's lease of 1617 was of Cwmsymlog and the Darren (NMRS), not Cwmystwyth; 100 oz was per ton of ore
#    (Smiles, from Bushell's own claim, as is the £2,000 a month).
#  - Bushell was Bacon's servant (seal-bearer) rather than his secretary; he bought the lease from Myddelton's widow.
#  - The Aberystwyth mint struck coins down to halfpennies, not only half-groats.
#  - The mint left the castle in September 1642 for Shrewsbury and then Oxford, so it did not end with the surrender;
#    the castle was taken in April 1646 and blown up (slighted) in 1649, not at the surrender.
#  - Dyfi Furnace was built about 1755, not by Mackworth; silver and lead had been worked on the site in the 1600s.
#  - Lewis Morris became the Crown's deputy steward in Cardiganshire in the 1740s (1746), not 1752; the Cymmrodorion
#    was founded by the Morris brothers (Richard its first president); the Esgair Mwyn raid was led by Herbert Lloyd of
#    Peterwell with William Powell of Nanteos, with "several hundred" men.
#  - John Taylor and Sons ran Frongoch and the Lisburne mines (1834–78), not all the mines of mid Wales.
#  - Cheap foreign lead undercut Wales from the late 1870s; Australian lead came later still.
#  - Postcodes: Dyfi Furnace SY20 8PH (Cadw), Ceredigion Museum SY23 2AQ.
# The half-crown named in Ifan's text could not be found on Wikimedia Commons, so the page uses an Aberystwyth shilling
# from a hoard recorded by the British Museum (CC BY 2.0), with the feathers and Bushell's open book on both sides.
# Pictures: Wikimedia Commons (tools/commons_research.py on GitHub), November 2026.

from silver_en import P as _EN
from silver_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_BY2 = ("CC BY 2.0", _C + "by/2.0")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): a shilling of the Aberystwyth mint.
TOP = ("Silver shilling of Charles I with Prince of Wales feathers, once on obverse in front of Charles' nose and then "
       "again on rv, above royal crest. Aberystwyth open book mark also on ob & rv. (FindID 898361-1012273).jpg")
TOP_CREDIT = ("The British Museum, Pippa Pearce", "CC BY 2.0", _C + "by/2.0",
              "A silver shilling of Charles I struck at the Aberystwyth mint: the Prince of Wales’s feathers in front of the King’s face and again above the shield, and Thomas Bushell’s open book at the top of both sides (British Museum, from a hoard recorded by the Portable Antiquities Scheme)",
              "Swllt arian Siarl I a fathwyd ym mathdy Aberystwyth: plu Tywysog Cymru o flaen wyneb y Brenin ac eto uwchben y darian, a llyfr agored Thomas Bushell ar frig y ddwy ochr (Yr Amgueddfa Brydeinig, o gelc a gofnodwyd gan y Cynllun Hynafiaethau Cludadwy)")

FIGS = {
    "cwmystwyth": _f("Cwmystwyth Mine m01.jpg", "Mike Evans", _SA4,
                     "The ruins of the lead mine at Cwmystwyth in 2003, below the hillside where Bronze Age miners first dug for copper",
                     "Adfeilion y fwynfa blwm yng Nghwmystwyth yn 2003, islaw’r llethr lle bu mwynwyr Oes yr Efydd yn cloddio am gopr gyntaf", 1600, 1200),
    "cwmsymlog": _f("Gogerddan estate maps 37 f.64r Cwmsymlog mineworks.jpg", "Thomas Lewis, National Library of Wales", _PD,
                    "The mine works at Cwmsymlog, the richest of Myddelton’s silver mines, on a map of the Gogerddan estate drawn in 1790",
                    "Gweithfeydd mwyn Cwmsymlog, y gyfoethocaf o fwynfeydd arian Myddelton, ar fap o ystad Gogerddan a luniwyd yn 1790", 1642, 2390),
    "threepence": _f("Charles I Threepence (FindID 974558).jpg", "The Portable Antiquities Scheme, Megan Gard", _BY2,
                     "A silver threepence struck at the Aberystwyth mint between 1638 and 1642: the King with the feathers before his face, and the shield with the feathers above it, each side marked with Bushell’s open book",
                     "Darn tair ceiniog arian a fathwyd ym mathdy Aberystwyth rhwng 1638 a 1642: y Brenin â’r plu o flaen ei wyneb, a’r darian â’r plu uwch ei phen, a llyfr agored Bushell ar y ddwy ochr", 1991, 1190),
    "castle": _f("Aberystwyth Castle 2018 02.jpg", "Jopparn", _SA4,
                 "The ruins of Aberystwyth Castle, where the King’s Mint worked from 1637 to 1642; its towers were blown up in 1649",
                 "Adfeilion Castell Aberystwyth, lle bu Bathdy’r Brenin yn gweithio o 1637 hyd 1642; chwythwyd ei dyrau i fyny yn 1649", 6000, 4000),
    "llywernog": _f("Llywernog Silver-Lead Mine Museum- waterwheels (geograph 5725660).jpg", "Martin Bodman", _SA2,
                    "Waterwheels at the Llywernog silver-lead mine near Ponterwyd, now the Silver Mountain Experience: the nearer wheel, all iron, was cast at the Woodward foundry in Cardigan",
                    "Olwynion dŵr ym mwynfa arian a phlwm Llywernog ger Ponterwyd, Profiad y Mynydd Arian heddiw: bwriwyd yr olwyn agosaf, o haearn i gyd, yn ffowndri Woodward yn Aberteifi", 1600, 1075),
    "furnace": _f("Dyfi furnace waterwheel - geograph.org.uk - 4106916.jpg", "Rob Farrow", _SA2,
                  "The waterwheel of Dyfi Furnace, beside the falls of the Einion at Furnace, near Machynlleth",
                  "Olwyn ddŵr Ffwrnais Dyfi, wrth raeadr afon Einion yn Ffwrnais, ger Machynlleth", 1000, 1238),
    "clywedog": _f("Clywedog Dam - geograph.org.uk - 2040363.jpg", "Nigel Davies", _SA2,
                   "The Clywedog dam near Llanidloes; the stone ruins of the Bryn-tail lead and barytes works stand in the valley beneath it",
                   "Argae Clywedog ger Llanidloes; saif adfeilion carreg gwaith plwm a barytau Bryn-tail yn y cwm islaw", 2100, 1400),
}

STORY = dict(id="silver-and-lead", era="tudor", art="pit", mins=11, figs=FIGS,
  people=["hugh-myddelton", "thomas-bushell", "carbery-pryse", "lewis-morris"],
  places=["cwmystwyth", "aberystwyth-castle", "dyfi-furnace", "llywernog"],
  events=["The Banc Tynddol sun-disc", "The New River", "The King’s Mint at Aberystwyth", "The Mines Royal Act frees the mines of Wales"],
  links=[("person-hugh-myddelton.html", "Sir Hugh Myddelton", "Syr Huw Myddelton"),
         ("person-thomas-bushell.html", "Thomas Bushell", "Thomas Bushell"),
         ("person-carbery-pryse.html", "Sir Carbery Pryse of Gogerddan", "Syr Carbery Pryse o Ogerddan"),
         ("person-lewis-morris.html", "Lewis Morris", "Lewis Morris"),
         ("town-aberystwyth.html", "Aberystwyth", "Aberystwyth"),
         ("place-cwmystwyth.html", "Cwmystwyth and Copa Hill", "Cwmystwyth a Bryn Copa"),
         ("event-the-banc-tynddol-sun-disc.html", "The Banc Tynddol sun-disc", "Disg haul Banc Tynddol"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol"),
         ("era-tudor.html", "Tudor and Stuart Wales", "Cymru’r Tuduriaid a’r Stiwartiaid")],
  en="Silver in the hills: the ‘Welsh Potosi’ and the King’s Mint at Aberystwyth",
  cy="Arian yn y bryniau: ‘Potosí Cymru’ a Bathdy’r Brenin yn Aberystwyth",
  sumEn="Four thousand years of lead and silver in the hills of mid Wales: the Bronze Age miners of Copa Hill, Hugh Myddelton’s silver, Thomas Bushell’s mint in Aberystwyth Castle that coined money for the King’s war, Sir Carbery Pryse and ‘the Welsh Potosi’, and the great waterwheels of the nineteenth century.",
  sumCy="Pedair mil o flynyddoedd o blwm ac arian ym mryniau canolbarth Cymru: mwynwyr Oes yr Efydd ar Fryn Copa, arian Hugh Myddelton, bathdy Thomas Bushell yng Nghastell Aberystwyth a fathodd arian i ryfel y Brenin, Syr Carbery Pryse a ‘Photosí Cymru’, ac olwynion dŵr mawr y bedwaredd ganrif ar bymtheg.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; their fuller pages
# are in src/person_long_tudor_e.py, their pictures in PERSON_PHOTOS_MORE in src/photos2.py)
from people2a import P as _P
PEOPLE = [
 _P("thomas-bushell", "tudor", "c. 1594–1674", "Thomas Bushell", "Thomas Bushell", "Master of the King’s Mint at Aberystwyth", "Meistr Bathdy’r Brenin yn Aberystwyth", "Thomas_Bushell_(mining_engineer)", "enterprise",
    "The mining engineer who drained the silver mines of Cardiganshire, set up the King’s Mint in Aberystwyth Castle in 1637, and coined Welsh silver for Charles I in the Civil War.",
    "Y peiriannydd mwyngloddio a sychodd fwynfeydd arian Sir Aberteifi, a sefydlodd Fathdy’r Brenin yng Nghastell Aberystwyth yn 1637, ac a fathodd arian Cymru i Siarl I yn y Rhyfel Cartref.",
    ["Thomas Bushell was born about 1594 at Cleeve Prior in Worcestershire and served the philosopher Sir Francis Bacon in his youth. In 1636 he bought the lease of the royal mines of Cardiganshire from the widow of Sir Hugh Myddelton, and drained the drowned workings by driving long tunnels into the hills.",
     "In 1637 Charles I let him set up a mint in Aberystwyth Castle, whose coins carried the Prince of Wales’s feathers and his own open book. In the Civil War he took the mint to Shrewsbury and Oxford for the King, and later held Lundy for him. He died in 1674 and lies in the cloisters of Westminster Abbey."],
    ["Ganed Thomas Bushell tua 1594 yn Cleeve Prior yn Swydd Gaerwrangon, a bu’n gwasanaethu’r athronydd Syr Francis Bacon yn ei ieuenctid. Yn 1636 prynodd brydles mwynfeydd brenhinol Sir Aberteifi gan weddw Syr Hugh Myddelton, a sychodd y gweithfeydd boddedig drwy yrru twneli hir i’r bryniau.",
     "Yn 1637 caniataodd Siarl I iddo sefydlu bathdy yng Nghastell Aberystwyth, a dygai ei ddarnau arian blu Tywysog Cymru a’i lyfr agored ef ei hun. Yn y Rhyfel Cartref aeth â’r bathdy i’r Amwythig a Rhydychen dros y Brenin, ac yn ddiweddarach daliodd Ynys Wair drosto. Bu farw yn 1674 ac mae’n gorwedd yng nghlwysty Abaty Westminster."]),
 _P("carbery-pryse", "tudor", "d. 1694", "Sir Carbery Pryse of Gogerddan", "Syr Carbery Pryse o Ogerddan", "The squire who freed the mines of Wales", "Y sgweier a ryddhaodd fwynfeydd Cymru", "Pryse_baronets", "enterprise",
    "The squire of Gogerddan, near Aberystwyth, who found a great vein of lead on Esgair Hir in 1690, fought the Crown’s mining monopoly and won the Act of 1693 that let the landowners of Wales work their own mines.",
    "Sgweier Gogerddan, ger Aberystwyth, a ddaeth o hyd i wythïen fawr o blwm ar Esgair Hir yn 1690, a ymladdodd fonopoli mwyngloddio’r Goron ac a enillodd Ddeddf 1693 a ganiataodd i dirfeddianwyr Cymru weithio eu mwynfeydd eu hunain.",
    ["Sir Carbery Pryse, fourth baronet, inherited Gogerddan in 1682 and sat in Parliament for Cardiganshire. In 1690 a rich vein of lead was found on his land at Esgair Hir, and he formed a company to work it, the mines that came to be called the Welsh Potosi.",
     "When the Society of Mines Royal claimed the mine for the Crown, he fought them at law, and the Act of 1693 ended their hold on the lead mines of Wales. He died in 1694, the last of the Pryse baronets."],
    ["Etifeddodd Syr Carbery Pryse, y pedwerydd barwnig, Ogerddan yn 1682 ac eisteddodd yn y Senedd dros Sir Aberteifi. Yn 1690 cafwyd gwythïen gyfoethog o blwm ar ei dir yn Esgair Hir, a ffurfiodd gwmni i’w gweithio, y mwynfeydd a ddaeth i’w galw’n Botosí Cymru.",
     "Pan hawliodd Cymdeithas y Mwynfeydd Brenhinol y fwynfa i’r Goron, ymladdodd yn eu herbyn yn y llys, a rhoddodd Deddf 1693 ddiwedd ar eu gafael ar fwynfeydd plwm Cymru. Bu farw yn 1694, yr olaf o farwnigion Pryse."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("cwmystwyth", "Cwmystwyth and Copa Hill", "Cwmystwyth a Bryn Copa", "britons", 52.357, -3.768, "c. 2100 BC", "mtn", "Cwmystwyth_Mines",
  "The lead mines of the upper Ystwyth valley, below Bronze Age copper workings. On Copa Hill above them Bronze Age miners dug copper ore with fire and stone hammers, and the gold sun-disc of Banc Tynddol was buried close by.",
  "Mwynfeydd plwm blaenau dyffryn Ystwyth, islaw olion mwyngloddio copr o Oes yr Efydd. Ar Fryn Copa uwch eu pennau bu mwynwyr Oes yr Efydd yn cloddio mwyn copr â thân a morthwylion carreg, a chladdwyd disg haul aur Banc Tynddol gerllaw."),
 ("aberystwyth-castle", "Aberystwyth Castle and the King’s Mint", "Castell Aberystwyth a Bathdy’r Brenin", "tudor", 52.4133, -4.0895, "1637", "castle", "Aberystwyth_Castle",
  "The castle on the headland at Aberystwyth, where Thomas Bushell’s mint struck Welsh silver for Charles I from 1637 to 1642. It held out for the King until April 1646 and was blown up in 1649.",
  "Y castell ar y pentir yn Aberystwyth, lle bathodd bathdy Thomas Bushell arian Cymru i Siarl I o 1637 hyd 1642. Daliodd dros y Brenin hyd fis Ebrill 1646 a chwythwyd ef i fyny yn 1649."),
 ("dyfi-furnace", "Dyfi Furnace", "Ffwrnais Dyfi", "revival", 52.5382, -3.9403, "c. 1755", "wheel", "Dyfi_Furnace",
  "A charcoal blast furnace of about 1755 beside the falls of the Einion, on a site where silver and lead had been worked in the 1600s. Its great waterwheel still turns, and Cadw keeps it open free.",
  "Ffwrnais chwyth golosg o tua 1755 wrth raeadr afon Einion, ar safle lle gweithid arian a phlwm yn yr 1600au. Mae ei holwyn ddŵr fawr yn dal i droi, ac mae Cadw yn ei chadw ar agor am ddim."),
 ("llywernog", "Llywernog silver-lead mine", "Mwynfa arian a phlwm Llywernog", "industrial", 52.4097, -3.8617, "1700s", "wheel", "Llywernog_Mine",
  "A silver-lead mine beside the A44 near Ponterwyd, worked in the eighteenth and nineteenth centuries. Its waterwheels, dressing floors and levels are kept today as the Silver Mountain Experience.",
  "Mwynfa arian a phlwm wrth yr A44 ger Ponterwyd, a weithiwyd yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg. Cedwir ei holwynion dŵr, ei lloriau trin a’i lefelau heddiw fel Profiad y Mynydd Arian."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages are
# in src/event_long_tudor_b.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY, key, place,
# Wikipedia title)
EVENTS = [
 ("tudor", 1637, 0, 0, "07-30", "The King’s Mint at Aberystwyth", "Bathdy’r Brenin yn Aberystwyth",
  "Charles I lets Thomas Bushell set up a mint in Aberystwyth Castle, to coin the silver of the Cardiganshire mines where it is dug.",
  "Mae Siarl I yn caniatáu i Thomas Bushell sefydlu bathdy yng Nghastell Aberystwyth, i fathu arian mwynfeydd Sir Aberteifi lle y’i cloddir.",
  0, "aberystwyth-castle", "Aberystwyth_Castle"),
 ("tudor", 1693, 0, 0, "", "The Mines Royal Act frees the mines of Wales", "Deddf y Mwynfeydd Brenhinol yn rhyddhau mwynfeydd Cymru",
  "After Sir Carbery Pryse’s fight over Esgair Hir, an Act of Parliament confirms that the landowners of Wales may work their own lead and copper mines, the Crown keeping only the right to buy the ore at set prices.",
  "Wedi brwydr Syr Carbery Pryse dros Esgair Hir, mae Deddf Seneddol yn cadarnhau y caiff tirfeddianwyr Cymru weithio eu mwynfeydd plwm a chopr eu hunain, a’r Goron yn cadw dim ond yr hawl i brynu’r mwyn am brisiau penodol.",
  0, "", "Society_of_Mines_Royal"),
]

# ---------------------------------------------------------------- reading list
LEWIS = (_B, "W. J. Lewis", "Lead Mining in Wales", "University of Wales Press, 1967",
         "The standard history of the industry, from Roman times to the twentieth century.",
         "Yr hanes safonol o’r diwydiant, o oes y Rhufeiniaid hyd yr ugeinfed ganrif.")
BOON = (_B, "George C. Boon", "Cardiganshire Silver and the Aberystwyth Mint in Peace and War", "National Museum of Wales, 1981",
        "The fullest study of Thomas Bushell’s mines and the coins of his mint.",
        "Yr astudiaeth lawnaf o fwynfeydd Thomas Bushell a darnau arian ei fathdy.")
TIMBERLAKE = (_B, "Simon Timberlake", "Excavations on Copa Hill, Cwmystwyth (1986–1999): An Early Bronze Age Copper Mine within the Uplands of Central Wales",
              "British Archaeological Reports, British Series 348, 2003",
              "The dig that proved Bronze Age mining in mid Wales.", "Y cloddio a brofodd fwyngloddio yn Oes yr Efydd yng nghanolbarth Cymru.")
PETTUS = (_O, "Sir John Pettus", "Fodinae Regales: Or, the History, Laws and Places of the Chief Mines and Mineral Works in England, Wales, and the English Pale in Ireland",
          "London, 1670", "The mines royal and their laws, written thirty years after Bushell’s mint.",
          "Y mwynfeydd brenhinol a’u cyfreithiau, a ysgrifennwyd ddeng mlynedd ar hugain wedi bathdy Bushell.")
WALLER = (_O, "William Waller", "An Essay on the Value of the Mines, Late of Sir Carbery Price", "London, 1698",
          "The pamphlet that called the Pryse mines ‘the Welsh Potosi’.", "Y pamffled a alwodd fwynfeydd Pryse yn ‘Potosí Cymru’.")
REFS = {
 "silver-and-lead": dict(dwb=["lewis-morris"], items=[
   PETTUS, WALLER,
   (_O, "National Library of Wales", "The Gogerddan and Nanteos estate papers, and the letters of the Morris brothers", "Aberystwyth",
    "The Pryse family’s mining leases, the papers of Nanteos, and Lewis Morris’s letters from the Crown mines.",
    "Prydlesi mwyngloddio teulu Pryse, papurau Nanteos, a llythyrau Lewis Morris o fwynfeydd y Goron."),
   LEWIS, BOON, TIMBERLAKE,
   (_W, "Cadw", "Dyfi Furnace", "cadw.gov.wales",
    "The furnace and its waterwheel; check here before visiting.", "Y ffwrnais a’i holwyn ddŵr; gwiriwch yma cyn ymweld.",
    "https://cadw.gov.wales/visit/places-to-visit/dyfi-furnace"),
   (_W, "Northern Mine Research Society", "The mines of central Wales", "nmrs.org.uk",
    "Mine by mine: the Darren, Cwmsymlog, Esgair Hir, Frongoch and the rest, with their histories.",
    "Fesul mwynfa: y Darren, Cwmsymlog, Esgair Hir, Frongoch a’r gweddill, gyda’u hanes.",
    "https://nmrs.org.uk/mines-map/metal/central-wales-mines/"),
   (_W, "The Silver Mountain Experience", "Llywernog mine", "silvermountainexperience.co.uk",
    "The silver-lead mine near Ponterwyd, kept as a visitor attraction; temporarily closed in December 2026, so check the operator’s website for reopening news.",
    "Y fwynfa arian a phlwm ger Ponterwyd, a gedwir yn atyniad i ymwelwyr; ar gau dros dro ym mis Rhagfyr 2026, felly gwiriwch wefan y gweithredwr am newyddion am ailagor.",
    None),   # 21 Dec 2026: the site's certificate is for another host, so it is not linked
 ]),
}


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
_WP = "https://en.wikipedia.org/wiki/"


def _wp(key, title, slug, en, cy):
    return key, dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia", "Wikipedia"), note=(en, cy), url=_WP + slug, lang="en")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("sv-copa", "Proceedings of the Prehistoric Society", "Proceedings of the Prehistoric Society",
         "An archaeological investigation of early mineworkings on Copa Hill, Cwmystwyth: new evidence for prehistoric mining",
         "Simon Timberlake and Roy Switsur, Proceedings of the Prehistoric Society", "Simon Timberlake a Roy Switsur, Proceedings of the Prehistoric Society",
         "The copper ore (chalcopyrite) was quarried from an open pit, using fire-setting to weaken the rock, which was then attacked with stone hammers; radiocarbon dates place the work in the Bronze Age.",
         "Cloddiwyd y mwyn copr (calcopyrit) o bwll agored, gan ddefnyddio tân i wanhau’r graig, a ymosodwyd arni wedyn â morthwylion carreg; mae dyddiadau radiocarbon yn gosod y gwaith yn Oes yr Efydd.",
         url="https://www.cambridge.org/core/journals/proceedings-of-the-prehistoric-society/article/an-archaeological-investigation-of-early-mineworkings-on-copa-hill-cwmystwyth-new-evidence-for-prehistoric-mining/B423F99D3E1E85FD9D48C76C119A7BD7"),
    _wp("sv-minesroyal", "Society of Mines Royal", "Society_of_Mines_Royal",
        "One of two mining monopolies incorporated by royal charter on 28 May 1568, the same day as the Company of Mineral and Battery Works; its monopoly was ended by the Mines Royal Act of 1688 (royal assent 1689), followed by the Act of 1693 ‘to prevent disputes and controversies concerning royal mines’, which let landowners work their mines and left the Crown only the right to buy the ore at fixed prices.",
        "Un o ddau fonopoli mwyngloddio a gorfforwyd drwy siarter frenhinol ar 28 Mai 1568, yr un diwrnod â’r Company of Mineral and Battery Works; daeth ei fonopoli i ben gyda Deddf y Mwynfeydd Brenhinol 1688 (cydsyniad brenhinol 1689), ac yna Ddeddf 1693 ‘i atal anghydfod ynghylch mwynfeydd brenhinol’, a adawodd i dirfeddianwyr weithio eu mwynfeydd a gadael i’r Goron ddim ond yr hawl i brynu’r mwyn am brisiau penodol."),
    _wp("sv-cwm-wiki", "Cwmystwyth Mines", "Cwmystwyth_Mines",
        "The earliest mining at Cwmystwyth was in the Early Bronze Age, when copper was dug from the Comet lode in an opencast on Copa Hill; in the Middle Ages the mines were worked under the Cistercian abbey of Strata Florida, whose Cwmystwyth grange took in the valley; intensive mining began with the Society of Mines Royal under Elizabeth I; the mines were the largest of the many in the district, worked for lead, silver and later zinc, with their greatest output in the eighteenth and nineteenth centuries and a decline in the late nineteenth and early twentieth; the last company stopped work in the twentieth century; the site is a scheduled monument.",
        "Bu’r mwyngloddio cynharaf yng Nghwmystwyth yn Oes yr Efydd Gynnar, pan gloddiwyd copr o wythïen Comet mewn pwll agored ar Copa Hill; yn yr Oesoedd Canol gweithid y mwynfeydd dan abaty Sistersaidd Ystrad Fflur, yr oedd ei faenor yng Nghwmystwyth yn cynnwys y cwm; dechreuodd mwyngloddio dwys gyda Chymdeithas y Mwynfeydd Brenhinol dan Elisabeth I; y mwynfeydd hyn oedd y mwyaf o’r llu yn yr ardal, a gweithid hwy am blwm, arian ac yn ddiweddarach sinc, a’u cynnyrch mwyaf yn y ddeunawfed a’r bedwaredd ganrif ar bymtheg a dirywiad ar ddiwedd y bedwaredd ganrif ar bymtheg a dechrau’r ugeinfed; rhoddodd y cwmni olaf y gorau iddi yn yr ugeinfed ganrif; mae’r safle’n heneb gofrestredig."),
    _wp("sv-dyfi-wiki", "Dyfi Furnace", "Dyfi_Furnace",
        "A charcoal-fired blast furnace near Machynlleth, built about 1755 on the site of a silver mill of the Society of Mines Royal (excavated by James Dinn in 1982–87, Post-medieval Archaeology 22, 1988), and in use for some fifty years until about 1810; the blast came from bellows worked by a waterwheel fed by a leat from the river Einion; a large charcoal store stands beside it; it gave its name to the hamlet of Furnace (Ffwrnais); later a sawmill; restored by Cadw, Grade II* listed and a scheduled monument.",
        "Ffwrnais chwyth golosg ger Machynlleth, a godwyd tua 1755 ar safle melin arian Cymdeithas y Mwynfeydd Brenhinol (a gloddiwyd gan James Dinn yn 1982–87, Post-medieval Archaeology 22, 1988), ac a fu’n gweithio am ryw hanner can mlynedd hyd tua 1810; deuai’r chwythwynt o fegin a weithid gan olwyn ddŵr a borthid gan ffrwd o afon Einion; saif storfa olosg fawr wrth ei hymyl; rhoddodd ei henw i bentrefan Ffwrnais; melin lifio wedyn; adferwyd gan Cadw, rhestredig Gradd II* ac yn heneb gofrestredig."),
    _src("sv-dyfi-listed", "Cadw listed building record", "Cofnod adeilad rhestredig Cadw", "Dyfi Furnace, Ysgubor-y-coed (record 9822)",
         "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "Blast furnace built about 1755 to smelt iron ore brought from Cumbria, using charcoal from local forests and water power; established by the West Midlands firm of Vernon, Kendall and Co., wholly owned by the Kendalls from 1774, in use until about 1810; later converted to a sawmill, for which the large waterwheel now on the site was put in.",
         "Ffwrnais chwyth a godwyd tua 1755 i doddi mwyn haearn a ddygwyd o Cumbria, gan ddefnyddio golosg o goedwigoedd lleol a grym dŵr; fe’i sefydlwyd gan gwmni Vernon, Kendall and Co. o Orllewin Canolbarth Lloegr, roedd yn eiddo i’r Kendalliaid yn llwyr o 1774, ac yn cael ei defnyddio hyd tua 1810; fe’i troswyd yn felin lifio yn ddiweddarach, a dyna pryd y gosodwyd yr olwyn ddŵr fawr sydd ar y safle heddiw.",
         url="https://cadwpublic-api.azurewebsites.net/reports/listedbuilding/FullReport?id=9822"),
    _src("sv-dyfi-visit", "Visit Wales", "Croeso Cymru", "Dyfi Furnace (Cadw)",
         "Visit Wales, Welsh Government", "Croeso Cymru, Llywodraeth Cymru",
         "Excavation in the 1980s found evidence that the furnace may have been built on the site of a seventeenth-century silver and lead works; it has been suggested, without proof, that the Royal Mint in Aberystwyth Castle was secretly moved here during the Civil War of 1642–48.",
         "Cafodd cloddio yn yr 1980au dystiolaeth y gallai’r ffwrnais fod wedi’i chodi ar safle gwaith arian a phlwm o’r ail ganrif ar bymtheg; awgrymwyd, heb brawf, i’r Bathdy Brenhinol yng Nghastell Aberystwyth gael ei symud yma’n ddirgel yn ystod Rhyfel Cartref 1642–48.",
         url="https://www.visitwales.com/attraction/historic-site/dyfi-furnace-cadw-1232305"),
    _wp("sv-llyw-wiki", "Llywernog Mine", "Llywernog_Mine",
        "The first vein of galena at Llywernog was found about 1742; the mine was leased to the poet Lewis Morris in 1749, though there is no sign of work before his death in 1765; the pumping troubles were solved by a 40-foot waterwheel bought from Bodcoll mine in 1861, and the wheel pit was raised for a 50-foot wheel in 1874–75; the mine worked on and off from 1882 to 1891 and was reopened in 1907, when zinc was raised until 1911; in 1973 Peter Lloyd Harvey and others formed Mid Wales Mining Museum Ltd and took a lease of the site, which opened to the public as a museum; a scheduled monument with listed buildings.",
        "Cafwyd y wythïen gyntaf o galena yn Llywernog tua 1742; rhoddwyd y fwynfa ar brydles i’r bardd Lewis Morris yn 1749, er nad oes arwydd o waith cyn ei farw yn 1765; datryswyd y trafferthion pwmpio gan olwyn ddŵr 40 troedfedd a brynwyd gan fwynfa Bodcoll yn 1861, a chodwyd pwll yr olwyn ar gyfer olwyn 50 troedfedd yn 1874–75; gweithiodd y fwynfa yn awr ac yn y man o 1882 hyd 1891 ac fe’i hailagorwyd yn 1907, pan godwyd sinc hyd 1911; yn 1973 ffurfiodd Peter Lloyd Harvey ac eraill Mid Wales Mining Museum Ltd a chymryd prydles ar y safle, a agorodd i’r cyhoedd yn amgueddfa; heneb gofrestredig ag adeiladau rhestredig."),
    _wp("sv-pryse-wiki", "Pryse baronets", "Pryse_baronets",
        "The Pryse baronetcy of Gogerddan, created in 1641; Sir Carbery Pryse, fourth baronet, succeeded his uncle in 1682, sat in Parliament for Cardiganshire and died unmarried in 1694 (the Dictionary of Welsh Biography gives 1695), when the baronetcy came to an end; after his death Sir Humphrey Mackworth bought up his shares in the mines.",
        "Barwnigiaeth Pryse o Ogerddan, a grëwyd yn 1641; olynodd Syr Carbery Pryse, y pedwerydd barwnig, ei ewythr yn 1682, eisteddodd yn y Senedd dros Sir Aberteifi a bu farw’n ddibriod yn 1694 (rhydd y Bywgraffiadur 1695), pan ddaeth y farwnigiaeth i ben; wedi ei farw prynodd Syr Humphrey Mackworth ei gyfranddaliadau yn y mwynfeydd."),

    _src("sv-darren", "Northern Mine Research Society", "Northern Mine Research Society", "The Darren mines",
         "Northern Mine Research Society", "Northern Mine Research Society",
         "Darren was leased by the Society of Mines Royal from 1583, but left unworked until 1617, when it and the nearby Cwmsymlog mine were leased to Sir Hugh Myddelton.",
         "Roedd y Darren ar brydles gan Gymdeithas y Mwynfeydd Brenhinol o 1583, ond ni weithiwyd hi hyd 1617, pan roddwyd hi a mwynfa Cwmsymlog gerllaw ar brydles i Syr Hugh Myddelton.",
         url="https://nmrs.org.uk/mines-map/metal/central-wales-mines/the-darren-mines/"),
    _src("sv-genuki", "GENUKI", "GENUKI", "Cardiganshire: an outline history of mineral mining",
         "GENUKI: UK and Ireland Genealogy", "GENUKI",
         "Myddelton’s success in trade as a citizen and goldsmith of London enabled him to farm the principal lead and silver mine in Cardiganshire under the governor and company of mines royal, at a yearly rent of four hundred pounds.",
         "Galluogodd llwyddiant Myddelton fel masnachwr a gof aur yn Llundain ef i gymryd prif fwynfa plwm ac arian Sir Aberteifi gan lywodraethwr a chwmni’r mwynfeydd brenhinol, am rent o bedwar cant o bunnau’r flwyddyn.",
         url="https://www.genuki.org.uk/big/wal/CGN/Mines"),
    _src("sv-smiles", "Samuel Smiles", "Samuel Smiles", "Lives of the Engineers: Sir Hugh Myddelton",
         "Samuel Smiles, Lives of the Engineers (1861)", "Samuel Smiles, Lives of the Engineers (1861)",
         "A ton of the lead ore is said to have yielded about a hundred ounces of silver, and at one time Myddelton’s profits were alleged by Bushell to have amounted to at least two thousand pounds a month.",
         "Dywedir i dunnell o’r mwyn plwm roi tua chant o owns o arian, ac ar un adeg honnodd Bushell fod elw Myddelton yn o leiaf dwy fil o bunnau’r mis.",
         url="https://minorvictorianwriters.org.uk/smiles/c_brindley_2.htm"),
    _wp("sv-bushell-wiki", "Thomas Bushell (mining engineer)", "Thomas_Bushell_(mining_engineer)",
        "Born about 1593 at Cleeve Prior; a servant of Francis Bacon who became a mining engineer; granted the royal mines in Wales in January 1637; the Aberystwyth mint established in July 1637 with Bushell as warden and master-worker; the Shrewsbury mint lasted no more than three months before Charles moved it to Oxford; held Lundy for the King and surrendered it with royal leave on 24 February 1647; died 1674.",
        "Ganed tua 1593 yn Cleeve Prior; gwas i Francis Bacon a ddaeth yn beiriannydd mwyngloddio; cafodd fwynfeydd brenhinol Cymru ym mis Ionawr 1637; sefydlwyd bathdy Aberystwyth ym mis Gorffennaf 1637 gyda Bushell yn warden ac yn feistr; ni pharhaodd bathdy’r Amwythig fwy na thri mis cyn i Siarl ei symud i Rydychen; daliodd Ynys Wair dros y Brenin a’i hildio â chaniatâd brenhinol ar 24 Chwefror 1647; bu farw 1674."),
    _src("sv-journal", "Welsh Journals", "Cylchgronau Cymru", "Thomas Bushell and the mines royal of Cardiganshire",
         "Welsh Journals, National Library of Wales", "Cylchgronau Cymru, Llyfrgell Genedlaethol Cymru",
         "On 14 October Bushell bought the lease of the mines from Dame Elizabeth, widow of Sir Hugh; the mines worked by Sir Hugh were ‘drowned by water’, but Bushell had discovered how to drain them by way of adit; after some correspondence and argument his petition was granted on 30 July 1637, authorising him to establish a mint in Aberystwyth castle.",
         "Ar 14 Hydref prynodd Bushell brydles y mwynfeydd gan y Fonesig Elizabeth, gweddw Syr Hugh; roedd y mwynfeydd a weithiwyd gan Syr Hugh ‘wedi’u boddi gan ddŵr’, ond roedd Bushell wedi darganfod sut i’w sychu drwy lefel; wedi peth gohebiaeth a dadlau caniatawyd ei ddeiseb ar 30 Gorffennaf 1637, gan ei awdurdodi i sefydlu bathdy yng nghastell Aberystwyth.",
         url="https://journals.library.wales/view/1277425/1280045/5"),
    _src("sv-coincraft", "Coincraft", "Coincraft", "The Aberystwyth Mint",
         "Coincraft, London", "Coincraft, Llundain",
         "The mint struck halfcrowns, shillings, sixpences, groats, threepences, halfgroats, pennies and halfpennies, with the Welsh plumes and Bushell’s privy mark of an open book; it worked until September 1642, when it was moved to Shrewsbury at the King’s summons.",
         "Bathodd y bathdy hanner coronau, sylltau, chwecheiniogau, grotiau, darnau tair ceiniog, hanner grotiau, ceiniogau a dimeiau, â’r plu Cymreig a nod cyfrin Bushell, llyfr agored; gweithiodd hyd fis Medi 1642, pan symudwyd ef i’r Amwythig ar wŷs y Brenin.",
         url="https://coincraft.com/aberystwyth-mint"),
    _src("sv-oxford", "Oxford Numismatic Society", "Cymdeithas Nwmismatig Rhydychen", "The Oxford mint",
         "Oxford Numismatic Society", "Oxford Numismatic Society",
         "Bushell, who had run the King’s mint at Shrewsbury, was summoned to bring it to Oxford in December 1642 and set it up in New Inn Hall in the first days of January 1643; he is recorded as having clothed the King’s army at Oxford.",
         "Galwyd Bushell, a fu’n rhedeg bathdy’r Brenin yn yr Amwythig, i ddod ag ef i Rydychen ym mis Rhagfyr 1642, a’i osod yn New Inn Hall yn nyddiau cyntaf Ionawr 1643; cofnodir iddo ddilladu byddin y Brenin yn Rhydychen.",
         url="https://oxfordnumismaticsociety.blogspot.com/2012/01/oxford-mint.html"),
    _wp("sv-castle", "Aberystwyth Castle", "Aberystwyth_Castle",
        "Begun in 1277 for Edward I after his first war against Llywelyn ap Gruffudd, a diamond-shaped concentric castle; taken and burned by the Welsh in 1282 while still unfinished; completed in 1289; besieged in the rising of Madog ap Llywelyn in 1294–95, when it held out because it could be supplied by sea; taken by Owain Glyndŵr in 1404 and held until 1408, when Prince Henry won it back; a royal mint under Charles I, coining the silver of the Welsh mines; a Royalist stronghold besieged in the Civil War and surrendered to Parliament in 1646 (a letter of Major-General Laugharne of 14 April 1646 reports its taking); slighted in 1649.",
        "Dechreuwyd yn 1277 i Edward I wedi ei ryfel cyntaf yn erbyn Llywelyn ap Gruffudd, castell consentrig ar ffurf diemwnt; cipiwyd a llosgwyd gan y Cymry yn 1282 pan oedd heb ei orffen; gorffennwyd yn 1289; gwarchaewyd arno yng ngwrthryfel Madog ap Llywelyn yn 1294–95, pan ddaliodd allan am y gellid dod â chyflenwadau iddo dros y môr; cipiwyd gan Owain Glyndŵr yn 1404 a’i ddal hyd 1408, pan enillodd y Tywysog Harri ef yn ôl; bathdy brenhinol dan Siarl I, yn bathu arian mwynfeydd Cymru; cadarnle Brenhinol y gwarchaewyd arno yn y Rhyfel Cartref ac a ildiwyd i’r Senedd yn 1646 (mae llythyr gan yr Uwchfrigadydd Laugharne ar 14 Ebrill 1646 yn adrodd ei gipio); fe’i drylliwyd yn 1649."),
    _src("sv-esgairhir", "Northern Mine Research Society", "Northern Mine Research Society", "Esgair Hir and Esgair Fraith mines",
         "Northern Mine Research Society", "Northern Mine Research Society",
         "On or about 10 March 1690 a mine rich in silver ore was discovered on the common called Esgair Hir, in the parish of Llanfihangel Genau’r Glyn; Pryse’s fight to work it broke the monopoly of the Mines Royal, which had hindered mining through the seventeenth century (Marilyn Palmer).",
         "Ar neu tua 10 Mawrth 1690 darganfuwyd mwynfa gyfoethog mewn mwyn arian ar y comin a elwir Esgair Hir, ym mhlwyf Llanfihangel Genau’r Glyn; torrodd brwydr Pryse i’w gweithio fonopoli’r Mwynfeydd Brenhinol, a fu’n llesteirio mwyngloddio drwy’r ail ganrif ar bymtheg (Marilyn Palmer).",
         url="https://nmrs.org.uk/mines-map/metal/central-wales-mines/esgair-hir-esgair-fraith-mines/"),
    _src("sv-pryse-dwb", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Pryse family, of Gogerddan, Cardiganshire",
         "Dictionary of Welsh Biography, National Library of Wales", "Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru",
         "Sir Carbery Pryse, fourth baronet, succeeded his uncle in 1682; in 1690 lead was found on his estate at Bwlch yr Esgair Hir and he formed a company to work it, the ‘Welsh Potosi’ mines as they came to be called; the company did not do as well as hoped and was in debt at his death; as he died unmarried the baronetcy ended, and the estates passed to Edward Pryse and then to Lewis Pryse (1684–1720), member of Parliament for Cardiganshire.",
         "Olynodd Syr Carbery Pryse, y pedwerydd barwnig, ei ewythr yn 1682; yn 1690 cafwyd plwm ar ei ystad ym Mwlch yr Esgair Hir a ffurfiodd gwmni i’w weithio, mwynfeydd ‘Potosí Cymru’ fel y daethant i’w galw; ni lwyddodd y cwmni cystal â’r gobaith ac roedd mewn dyled pan fu farw; gan iddo farw’n ddibriod daeth y farwnigiaeth i ben, ac aeth yr ystadau i Edward Pryse ac yna i Lewis Pryse (1684–1720), aelod seneddol Sir Aberteifi.",
         url="https://biography.wales/article/s-PRYS-GOG-1500"),
    _src("sv-dyfi", "Cadw", "Cadw", "Dyfi Furnace",
         "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "A charcoal-fired blast furnace built around 1755 and worked for about fifty years to smelt iron ore, with its waterwheel beside the falls; excavation in the 1980s showed it stands on the site of a seventeenth-century silver and lead works; free entry.",
         "Ffwrnais chwyth golosg a godwyd tua 1755 ac a weithiwyd am tua hanner can mlynedd i doddi mwyn haearn, gyda’i holwyn ddŵr wrth y rhaeadr; dangosodd cloddio yn yr 1980au ei bod yn sefyll ar safle gwaith arian a phlwm o’r ail ganrif ar bymtheg; mynediad am ddim.",
         url="https://cadw.gov.wales/visit/places-to-visit/dyfi-furnace"),
    _src("sv-nanteos", "Nanteos history", "Hanes Nanteos", "A history of Nanteos",
         "Nanteos Mansion", "Plasty Nanteos",
         "In 1753 Herbert Lloyd of Peterwell and William Powell of Nanteos, both magistrates, led an armed mob of several hundred people to the Esgair Mwyn mines, held a pistol to Lewis Morris’s head and made him give up the mine; Morris was put in Cardigan gaol.",
         "Yn 1753 arweiniodd Herbert Lloyd o Peterwell a William Powell o Nanteos, y ddau’n ynadon, dyrfa arfog o rai cannoedd o bobl at fwynfeydd Esgair Mwyn, dal pistol at ben Lewis Morris a’i orfodi i ildio’r fwynfa; rhoddwyd Morris yng ngharchar Aberteifi.",
         url="https://www.nanteoshistory.co.uk/a-history-of-nanteos"),
    _src("sv-plwm", "Powys lost mines", "Mwynfeydd coll Powys", "Esgair Mwyn mine",
         "plwm.org.uk", "plwm.org.uk",
         "The raid on Esgair Mwyn in February 1753; Lewis Morris was kept in close confinement until 4 April; in the end the Crown kept the mine but did not prosecute the leaders of the raid.",
         "Y cyrch ar Esgair Mwyn ym mis Chwefror 1753; cadwyd Lewis Morris dan glo hyd 4 Ebrill; yn y diwedd cadwodd y Goron y fwynfa ond nid erlynodd arweinwyr y cyrch.",
         url="http://www.plwm.org.uk/index.php?q=mine%2Fesgair-mwyn-mine"),
    _src("sv-frongoch", "Northern Mine Research Society", "Northern Mine Research Society", "Frongoch mine",
         "Northern Mine Research Society", "Northern Mine Research Society",
         "Frongoch was the largest of Cardiganshire’s lead mines; it was held by the Williams family of Scorrier from 1825 to 1834 and by John Taylor and Sons, as the Lisburne Mines, from 1834 to 1878, often making more than 1,500 tons of lead concentrates a year.",
         "Frongoch oedd y fwyaf o fwynfeydd plwm Sir Aberteifi; fe’i daliwyd gan deulu Williams o Scorrier o 1825 hyd 1834 a chan John Taylor and Sons, fel Mwynfeydd Lisburne, o 1834 hyd 1878, gan gynhyrchu dros 1,500 tunnell o fwyn plwm y flwyddyn yn aml.",
         url="https://nmrs.org.uk/mines-map/metal/central-wales-mines/frongoch-mine/"),
    _src("sv-rheidol", "Environmental Pollution", "Environmental Pollution", "The partial recovery of the metal polluted River Rheidol",
         "Scientific study of the Rheidol", "Astudiaeth wyddonol o’r Rheidol",
         "The Rheidol and Ystwyth have a long history of pollution from the lead and zinc mines of their valleys, studied from the 1920s (Carpenter, 1924 and 1925).",
         "Mae hanes hir o lygredd yn afonydd Rheidol ac Ystwyth o fwynfeydd plwm a sinc eu cymoedd, a astudiwyd o’r 1920au (Carpenter, 1924 a 1925).",
         url="https://www.literature.wolkersdorfer.info/literature/The%20partial%20recovery%20of%20the%20metal%20polluted%20River%20Rheidol.pdf"),
    _src("sv-nature1874", "Nature", "Nature", "The Rivers Pollution Commission",
         "Nature, 1874", "Nature, 1874",
         "The Commission’s report of 1874 on pollution from mining and metal works: the commissioners had visited and reported on the waste water of mills, mines and works of many kinds.",
         "Adroddiad y Comisiwn yn 1874 ar lygredd o fwyngloddio a gweithfeydd metel: roedd y comisiynwyr wedi ymweld ac adrodd ar ddŵr gwastraff melinau, mwynfeydd a gweithfeydd o bob math.",
         url="https://www.nature.com/articles/009197a0"),
    _src("lr3-nmrs-cwm", "Northern Mine Research Society", "Northern Mine Research Society", "Cwmystwyth mine",
         "Northern Mine Research Society", "Northern Mine Research Society",
         "Cwmystwyth was worked on a large scale in the monastic period under Strata Florida Abbey; John Leland, about 1537, saw ‘a great digging for leade’ there and wrote that the smelting ‘hath destroid the woodes’.",
         "Gweithiwyd Cwmystwyth ar raddfa fawr yn y cyfnod mynachaidd dan Abaty Ystrad Fflur; gwelodd John Leland, tua 1537, ‘a great digging for leade’ yno ac ysgrifennodd fod y toddi ‘hath destroid the woodes’.",
         url="https://nmrs.org.uk/mines-map/metal/central-wales-mines/cwmystwyth-mine/"),
    _src("lr3-nmrs-van", "Northern Mine Research Society", "Northern Mine Research Society", "Van mine",
         "Northern Mine Research Society", "Northern Mine Research Society",
         "The Van, two miles NNW of Llanidloes, sold its first ore in 1866; the company was floated in 1869, output averaged 4,265 tons of lead ore a year from 1868 to 1884, a railway reached Caersws in 1871, rock drills came in 1883, methane was a problem, and the mine closed in December 1890 because of low lead prices.",
         "Gwerthodd y Fan, ddwy filltir i’r gogledd-gogledd-orllewin o Lanidloes, ei mwyn cyntaf yn 1866; lansiwyd y cwmni yn 1869, cododd 4,265 tunnell o fwyn plwm y flwyddyn ar gyfartaledd rhwng 1868 ac 1884, cyrhaeddodd rheilffordd Gaersws yn 1871, daeth driliau aer yn 1883, roedd methan yn broblem, a chaeodd y fwynfa ym mis Rhagfyr 1890 oherwydd pris isel plwm.",
         url="https://nmrs.org.uk/mines-map/metal/central-wales-mines/van-mine/"),
    _src("lr3-dwb-hmyddelton", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Myddelton family",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Hugh Myddelton, youngest son of Richard Myddelton of Denbigh, helped secure the borough’s charter of 1596, was its alderman and recorder and its MP 1603–28, gave cups of Cardiganshire silver to Denbigh and Ruthin, and was made a baronet on 19 October 1622.",
         "Helpodd Hugh Myddelton, mab ieuengaf Richard Myddelton o Ddinbych, i sicrhau siarter y fwrdeistref yn 1596; bu’n henadur a chofiadur iddi ac yn aelod seneddol 1603–28, rhoddodd gwpanau o arian Sir Aberteifi i Ddinbych a Rhuthun, a gwnaed ef yn farwnig ar 19 Hydref 1622.",
         url="https://biography.wales/article/s-MYDD-ELT-1207"),
    _src("lr3-dwb-lmorris", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Lewis Morris (1701–1765)",
         "Dictionary of Welsh Biography", "Y Bywgraffiadur",
         "Lewis Morris came to Cardiganshire as early as 1742 to prospect for lead and never returned to Anglesey; his Plans of Harbours appeared in 1748; he became a JP in 1760 and died on 11 April 1765, buried at Llanbadarn Fawr; an exceptionally patriotic Welshman and one of the foremost benefactors of his people.",
         "Daeth Lewis Morris i Sir Aberteifi mor gynnar ag 1742 i chwilio am blwm ac ni ddychwelodd i Fôn; cyhoeddwyd ei Plans of Harbours yn 1748; daeth yn ynad heddwch yn 1760 a bu farw ar 11 Ebrill 1765, a’i gladdu yn Llanbadarn Fawr; Cymro eithriadol o wladgarol ac un o brif gymwynaswyr ei bobl.",
         url="https://biography.wales/article/s-MORR-LEW-1701"),
    _src("lr3-nrw-mines", "Natural Resources Wales", "Cyfoeth Naturiol Cymru", "Metal mine water pollution",
         "Natural Resources Wales", "Cyfoeth Naturiol Cymru",
         "Wales has some 1,300 abandoned metal mines; the industry peaked in the nineteenth century and most mining had stopped by the 1920s. Over 500 tonnes of zinc, lead, cadmium and iron reach Welsh rivers each year, and 6% of rivers (nearly 435 miles) fail good status.",
         "Mae tua 1,300 o fwynfeydd metel segur yng Nghymru; roedd y diwydiant ar ei anterth yn y bedwaredd ganrif ar bymtheg ac roedd y rhan fwyaf o fwyngloddio wedi dod i ben erbyn yr 1920au. Mae dros 500 tunnell o sinc, plwm, cadmiwm a haearn yn cyrraedd afonydd Cymru bob blwyddyn, ac mae 6% o afonydd (bron i 435 milltir) yn methu statws da.",
         url="https://naturalresourceswales.gov.uk/about-us/what-we-do/our-roles-and-responsibilities/water/metal-mine-water-pollution/?lang=en"),
])
