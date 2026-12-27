# The Copper Kingdom: Anglesey's red mountain and the furnaces of Swansea: the long read on the copper of Wales
# (story-copper-kingdom.html, at /en/long-reads/copper-kingdom and, with a Welsh name of its own,
# /cy/erthyglau/teyrnas-y-copr: CY_NAMES in src/routes.py), its pictures, sources and reading list, two new person pages
# (John Henry Vivian and Jonathan Roose), two new places on the map (Amlwch Port, the National Waterfront Museum) and
# three new timeline events (the copper bolts of 1783, the Parys pennies of 1787, the copper smoke trial of 1833).
# Written by Ifan himself and sent in full, 17 November 2026, "in the same format as the other long reads". The words are
# his, in src/copper_en.py, with the Welsh translation in src/copper_cy.py (paragraph for paragraph).
# features.py adds STORY; cites.py adds CITES; build.py adds REFS; people2.py adds PEOPLE; places3.py adds PLACES;
# data.py adds EVENTS. Fuller pages: person_long_revival_d.py, place_long_revival_b.py, event_long_revival_b.py.
#
# Checked against the sources, 17 November 2026, and corrected where the record differs (Ifan was told each one):
#  - The 1833 smoke trial was at the Carmarthen Assizes (the table said Swansea; his own text said Carmarthen). It was
#    held there because no Glamorgan jury was thought likely to convict a copper smelter.
#  - Roman working at Parys is likely but not proven: Roman copper cakes stamped in Latin were found nearby.
#  - The Great Lode was found near a stream on the hill (not at the highest point), by the miner Rowland Pugh, one of
#    Jonathan Roose's gangs; Roose was the mine captain of Charles Roe and Company.
#  - The women who broke the ore were the Copr Ladis (copper ladies), not "copr-merched".
#  - The lawsuit was over the western half of the mountain, Parys farm, shared by Bayly and the Revd Edward Hughes (a
#    young clergyman, whose wife Mary was of the Lewis family of Llys Dulas); John Dawes was not a landowner pushed out,
#    he took Bayly's share on lease in 1778 and joined Hughes and Williams in the Parys Mine Company.
#  - Williams did not buy out the Cornish mines: he made an agreement with the Cornish Metal Company in 1785 and ran it
#    from 1787 to 1792. His smelting works were at Swansea and in Lancashire; in Flintshire he had copper mills.
#  - Amlwch's harbour was a natural rock inlet; the Williams companies built a new pier and quays (pier 1782, Act 1793).
#  - The 1783 bolts were patented by two of his men, Westwood and Collins; the Admiralty ordered them in 1784.
#  - Trafalgar: "much of it from Anglesey" (Parys was the largest supplier, not the only one).
#  - Coal: "about three tons" (the sources say three or more), not "nearly three".
#  - Faraday was not hired for the 1833 trial: he visited the Hafod in 1819 and followed Vivian's flues in the 1820s.
#  - The cattle: the farmers' evidence was of lameness and overgrown teeth.
#  - "Ledger books held in Bangor and Swansea" could not be confirmed, so the text says "the records of the trade".
#  - The Copper Kingdom museum at Amlwch Port (Copper Bin and Sail Loft) closed in late 2022; a new centre is planned on
#    the mountain. The Hafod-Morfa postcode SA1 2FA could not be confirmed and is left out.
# No painting of Parys by John 'Warwick' Smith is on Wikimedia Commons, so the top picture is the engraving of the
# Parys mine after Julius Caesar Ibbetson, about 1790 (National Library of Wales, public domain).
# Pictures: Wikimedia Commons (tools/commons_research.py on GitHub), November 2026.

from copper_en import P as _EN
from copper_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_BY3 = ("CC BY 3.0", _C + "by/3.0")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): the great pit of the Parys mine about 1790.
TOP = "Paris Mine.jpeg"
TOP_CREDIT = ("Julius Caesar Ibbetson, National Library of Wales", "Public domain", "https://creativecommons.org/publicdomain/mark/1.0/",
              "The Parys mine about 1790, after Julius Caesar Ibbetson: miners at the windlasses on the cliff edge above the great open pit, and men breaking ore at the bottom (National Library of Wales)",
              "Mwynfa Parys tua 1790, ar ôl Julius Caesar Ibbetson: mwynwyr wrth y winshis ar ymyl y clogwyn uwchben y pwll agored mawr, a dynion yn torri mwyn ar y gwaelod (Llyfrgell Genedlaethol Cymru)")

FIGS = {
    "orme": _f("Great Orme Copper Mines - geograph.org.uk - 2427624.jpg", "David Dixon", _SA2,
               "The opencast Bronze Age copper workings of the Great Orme mines above Llandudno",
               "Gweithfeydd copr agored Oes yr Efydd ym mwyngloddiau’r Gogarth uwchben Llandudno", 1280, 960),
    "pit": _f("Parys mountain.jpg", "Mark.murphy", _SA3,
              "The great open pit of Mynydd Parys today, its rock stained red, yellow and purple",
              "Pwll agored mawr Mynydd Parys heddiw, ei graig wedi’i staenio’n goch, yn felyn ac yn borffor", 1080, 810),
    "pugh": _f("Paris Mines in the year 1800.jpeg", "Edward Pugh, National Library of Wales", _PD,
               "The Parys mines in 1800, drawn by Edward Pugh: miners on the rock pinnacles and windlasses high on the walls of the pit",
               "Mwynfeydd Parys yn 1800, wedi’u darlunio gan Edward Pugh: mwynwyr ar bigynnau’r graig a winshis yn uchel ar furiau’r pwll", 900, 757),
    "williams": _f("Thomas Williams of Llanidan.jpeg", "Thomas Lawrence", _PD,
                   "Thomas Williams of Llanidan, Twm Chwarae Teg, the Copper King, after Thomas Lawrence",
                   "Thomas Williams o Lanidan, Twm Chwarae Teg, Brenin y Copr, ar ôl Thomas Lawrence", 359, 448),
    "token": _f("Parys Mining Company Token-Druid's Head (FindID 471407).jpg", "The Portable Antiquities Scheme, Dot Boughton", _SA2,
                "A Parys Mine Company penny of 1787 to 1793, with the hooded head of a druid in a wreath of oak leaves",
                "Ceiniog Cwmni Mwynfa Parys o 1787–1793, â phen derwydd â chwfl arno mewn torch o ddail derw", 3727, 2000),
    "penny": _f("Penny token 1787 Parys Mine Company, Anglesey 1787 barcode 800000092875.jpg", "Ghent University Library", _CC0,
                "A Parys Mine Company penny of 1787, with the company’s initials on the back",
                "Ceiniog Cwmni Mwynfa Parys o 1787, â llythrennau’r cwmni ar y cefn", 3655, 3655),
    "hafod": _f("James Harris Senior (1810-1887) - Hafod Copper Works, River Tawy, Swansea - GV 1956.1324 - Glynn Vivian Art Gallery.jpg", "James Harris", _PD,
                "The Hafod copper works of the Vivians on the River Tawe, painted by James Harris (Glynn Vivian Art Gallery)",
                "Gwaith copr yr Hafod, eiddo’r Vivianiaid, ar afon Tawe, wedi’i baentio gan James Harris (Oriel Gelf Glynn Vivian)", 1200, 756),
    "engine": _f("Musgrave engine house and flywheel, Hafod-Morfa, Swansea.JPG", "RobinLeicester", _SA4,
                 "The Musgrave engine house and its flywheel at the Hafod-Morfa copperworks today",
                 "Tŷ injan Musgrave a’i olwyn dro yng ngwaith copr yr Hafod-Morfa heddiw", 2000, 1500),
    "vivian": _f("John Henry Vivian statue, Ferrara Square, Swansea.JPG", "Stu’s Images", _SA3,
                 "The statue of John Henry Vivian in Swansea",
                 "Cerflun John Henry Vivian yn Abertawe", 3456, 5184),
    "amlwch1890": _f("Amlwch 1890.jpg", "National Library of Wales", _CC0,
                     "Amlwch Port about 1890, its narrow harbour lined with quays",
                     "Porth Amlwch tua 1890, ei harbwr cul â cheiau ar hyd ei ochrau", 1409, 921),
    "kinmel": _f("Kinmael, 1794.jpg", "John Ingleby, National Library of Wales", _PD,
                 "Kinmel in 1794, drawn by John Ingleby: the house that Edward Hughes bought in 1786 (National Library of Wales)",
                 "Cinmel yn 1794, wedi’i ddarlunio gan John Ingleby: y tŷ a brynodd Edward Hughes yn 1786 (Llyfrgell Genedlaethol Cymru)", 811, 587),
    "pier": _f("Pier Amlwch - panoramio.jpg", "Tanya Dedyukhina", _BY3,
               "The pier at the mouth of Amlwch harbour",
               "Y pier wrth geg harbwr Amlwch", 1408, 1056),
}

STORY = dict(id="copper-kingdom", era="revival", art="pit", mins=11, figs=FIGS,
  people=["thomas-williams-llanidan", "jonathan-roose", "john-henry-vivian"],
  places=["parys", "amlwch-port", "hafod", "orme", "waterfront-museum"],
  events=["Copper from the Great Orme", "Copper at Parys Mountain", "The great copper lode at Parys", "Copper bolts for the navy",
          "The Parys Druid pennies", "Copperopolis", "The great copper smoke trial"],
  links=[("story-amlwch-riots-1817.html", "The Amlwch riots of 1817", "Terfysg Amlwch 1817"),
         ("person-thomas-williams-llanidan.html", "Thomas Williams of Llanidan, the Copper King", "Thomas Williams o Lanidan, Brenin y Copr"),
         ("person-jonathan-roose.html", "Jonathan Roose", "Jonathan Roose"),
         ("person-john-henry-vivian.html", "John Henry Vivian", "John Henry Vivian"),
         ("place-parys.html", "Mynydd Parys", "Mynydd Parys"),
         ("place-amlwch-port.html", "Amlwch Port", "Porth Amlwch"),
         ("place-hafod.html", "The Hafod-Morfa copperworks", "Gwaith copr yr Hafod-Morfa"),
         ("place-orme.html", "The Great Orme Mines", "Mwyngloddiau’r Gogarth"),
         ("town-amlwch.html", "Amlwch", "Amlwch"),
         ("town-swansea.html", "Swansea", "Abertawe"),
         ("story-silver-and-lead.html", "Silver in the hills: the ‘Welsh Potosi’ and the King’s Mint at Aberystwyth", "Arian yn y bryniau: ‘Potosí Cymru’ a Bathdy’r Brenin yn Aberystwyth"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol")],
  en="The Copper Kingdom: Anglesey’s red mountain and the furnaces of Swansea",
  cy="Teyrnas y Copr: mynydd coch Môn a ffwrneisi Abertawe",
  sumEn="How a windswept hill on Anglesey became the greatest copper mine on earth and Swansea became Copperopolis: the Bronze Age miners of the Great Orme, the Great Lode of 1768, Twm Chwarae Teg and the copper-bottomed navy, the Parys pennies, the smoke of the Tawe, and the human price of Welsh copper.",
  sumCy="Sut y daeth bryn gwyntog ym Môn yn fwynfa gopr fwyaf y ddaear ac Abertawe yn Copperopolis: mwynwyr Oes yr Efydd ar y Gogarth, Gwythïen Fawr 1768, Twm Chwarae Teg a’r llynges â’i gwaelodion copr, ceiniogau Parys, mwg y Tawe, a phris dynol copr Cymru.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; their fuller pages
# are in src/person_long_revival_d.py, their pictures in PERSON_PHOTOS_MORE in src/photos2.py)
from people2a import P as _P
PEOPLE = [
 _P("jonathan-roose", "industrial", "d. 1815", "Jonathan Roose", "Jonathan Roose", "Mine captain of Mynydd Parys", "Capten mwynfeydd Mynydd Parys", "Parys_Mountain", "enterprise",
    "The mine captain whose gangs struck the Great Lode of Mynydd Parys on 2 March 1768, and who guided the work of the great copper mine for close on fifty years.",
    "Capten y mwynfeydd y trawodd ei fintai Wythïen Fawr Mynydd Parys ar 2 Mawrth 1768, ac a lywiodd waith y fwynfa gopr fawr am bron hanner can mlynedd.",
    ["Jonathan Roose came to Anglesey as the mine captain of Charles Roe and Company of Macclesfield, who leased the eastern end of Mynydd Parys from Sir Nicholas Bayly in 1764. When the search for copper seemed hopeless, he split his men into gangs and set them digging near a stream on the hill, and on 2 March 1768 one of them, Rowland Pugh, struck the Great Lode.",
     "Roose stayed on the mountain for the rest of his working life, guiding the great opencast in the years of Thomas Williams. He died on 6 February 1815, and his gravestone in Amlwch church says that he first drew the mountain’s mineral riches from the ground."],
    ["Daeth Jonathan Roose i Fôn yn gapten mwynfeydd Charles Roe and Company o Macclesfield, a gymerodd ben dwyreiniol Mynydd Parys ar brydles gan Syr Nicholas Bayly yn 1764. Pan oedd y chwilio am gopr yn ymddangos yn anobeithiol, rhannodd ei ddynion yn fintai a’u gosod i gloddio ger nant ar y bryn, ac ar 2 Mawrth 1768 trawodd un ohonynt, Rowland Pugh, yr Wythïen Fawr.",
     "Arhosodd Roose ar y mynydd am weddill ei oes waith, gan lywio’r gwaith agored mawr ym mlynyddoedd Thomas Williams. Bu farw ar 6 Chwefror 1815, ac mae ei garreg fedd yn eglwys Amlwch yn dweud mai ef a dynnodd gyfoeth mwynol y mynydd o’r ddaear gyntaf."]),
 _P("john-henry-vivian", "industrial", "1785–1855", "John Henry Vivian", "John Henry Vivian", "The copper master of the Hafod", "Meistr copr yr Hafod", "John_Henry_Vivian", "enterprise",
    "The copper master of the Hafod works in Swansea, the largest copperworks in the world, Member of Parliament for Swansea for more than twenty years and a Fellow of the Royal Society.",
    "Meistr copr gwaith yr Hafod yn Abertawe, y gwaith copr mwyaf yn y byd, Aelod Seneddol dros Abertawe am fwy nag ugain mlynedd ac yn Gymrawd o’r Gymdeithas Frenhinol.",
    ["John Henry Vivian was born at Truro in Cornwall on 9 August 1785, son of the copper smelter John Vivian. He managed the family’s works at Penclawdd by 1806, and from 1810 he ran the new Hafod works on the Tawe, which grew into the largest copperworks in the world.",
     "He studied the science of smelting, built long flues to carry off the copper smoke, and became a Fellow of the Royal Society; the mineral vivianite is named after him. He sat in Parliament for Swansea from 1832 until his death on 10 February 1855, and his statue stands in the city today."],
    ["Ganed John Henry Vivian yn Truro yng Nghernyw ar 9 Awst 1785, yn fab i’r toddwr copr John Vivian. Roedd yn rheoli gwaith y teulu ym Mhen-clawdd erbyn 1806, ac o 1810 rhedodd waith newydd yr Hafod ar y Tawe, a dyfodd yn waith copr mwyaf y byd.",
     "Astudiodd wyddoniaeth toddi, cododd ffliwiau hirion i gludo mwg y copr ymaith, a daeth yn Gymrawd o’r Gymdeithas Frenhinol; enwyd y mwyn vivianite ar ei ôl. Eisteddodd yn y Senedd dros Abertawe o 1832 hyd ei farw ar 10 Chwefror 1855, ac mae ei gerflun yn sefyll yn y ddinas heddiw."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy)
PLACES = [
 ("amlwch-port", "Amlwch Port", "Porth Amlwch", "industrial", 53.4183, -4.3330, "1782", "ship", "Amlwch_Port",
  "The narrow rock harbour below Mynydd Parys, given a pier in 1782 and enlarged by Act of Parliament in 1793, from which the copper of Anglesey sailed to Swansea, Lancashire and the world.",
  "Yr harbwr creigiog cul islaw Mynydd Parys, a gafodd bier yn 1782 ac a helaethwyd drwy Ddeddf Seneddol yn 1793, ac y hwyliodd copr Môn ohono i Abertawe, Swydd Gaerhirfryn a’r byd."),
 ("waterfront-museum", "National Waterfront Museum", "Amgueddfa Genedlaethol y Glannau", "today", 51.6169, -3.9395, "2005", "wheel", "National_Waterfront_Museum",
  "The museum of industry and innovation in Wales, on the old docks of Swansea, opened in 2005: a building of slate and glass joined to an old dock warehouse, free to visit.",
  "Amgueddfa diwydiant a dyfeisgarwch Cymru, ar hen ddociau Abertawe, a agorwyd yn 2005: adeilad o lechi a gwydr ynghlwm wrth hen warws y dociau, am ddim i ymweld â hi."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages are
# in src/event_long_revival_b.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY, key, place,
# Wikipedia title)
EVENTS = [
 ("revival", 1783, 0, 0, "", "Copper bolts for the navy", "Bolltau copr i’r llynges",
  "Two of Thomas Williams’s men patent hardened copper bolts that do not rot in salt water, and the next year the Admiralty orders them for every new ship.",
  "Mae dau o ddynion Thomas Williams yn patentu bolltau copr caled na phydrant mewn dŵr hallt, a’r flwyddyn wedyn mae’r Morlys yn eu gorchymyn i bob llong newydd.",
  0, "parys", "Copper_sheathing"),
 ("revival", 1787, 0, 0, "", "The Parys Druid pennies", "Ceiniogau Derwydd Parys",
  "With small change scarce, the Parys Mine Company strikes its own copper pennies, with the head of a druid, to pay its workers.",
  "A newid mân yn brin, mae Cwmni Mwynfa Parys yn bathu ei geiniogau copr ei hun, â phen derwydd arnynt, i dalu ei weithwyr.",
  0, "parys", "Parys_Mountain"),
 ("industrial", 1833, 0, 0, "", "The great copper smoke trial", "Achos mawr mwg y copr",
  "Farmers of Llansamlet take the Vivians of the Hafod works to the Carmarthen Assizes over the copper smoke that is poisoning their land.",
  "Mae ffermwyr Llansamlet yn mynd â Vivianiaid gwaith yr Hafod i Frawdlys Caerfyrddin oherwydd y mwg copr sy’n gwenwyno eu tir.",
  0, "hafod", "Vivian_%26_Sons"),
]

# ---------------------------------------------------------------- reading list (the works Ifan named, checked)
PENNANT = (_O, "Thomas Pennant", "A Tour in Wales", "London, 1778–1783",
           "Pennant visited the mines in 1778; his account of the great opencast and the vitriol works of Mynydd Parys is one of the earliest.",
           "Ymwelodd Pennant â’r mwynfeydd yn 1778; mae ei hanes am y gwaith agored mawr a gweithfeydd fitriol Mynydd Parys ymhlith y cynharaf.")
HARRIS = (_B, "J. R. Harris", "The Copper King: A Biography of Thomas Williams of Llanidan", "Liverpool University Press, 1964",
          "The classic study of Twm Chwarae Teg and the eighteenth-century copper trade.",
          "Yr astudiaeth glasurol o Twm Chwarae Teg a masnach gopr y ddeunawfed ganrif.")
REES = (_B, "Ronald Rees", "King Copper: South Wales and the Copper Trade, 1584–1895", "University of Wales Press, 2000",
        "A clear history of Swansea’s rise as Copperopolis.", "Hanes clir o dwf Abertawe’n Copperopolis.")
EVANS = (_B, "Chris Evans", "Slave Wales: The Welsh and Atlantic Slavery, 1660–1850", "University of Wales Press, 2010",
         "Welsh copper, brass and iron in the Atlantic slave trade.", "Copr, pres a haearn Cymru ym masnach gaethweision yr Iwerydd.")
REFS = {
 "copper-kingdom": dict(items=[
   PENNANT,
   (_O, "Bangor University Archives and Special Collections", "The Mona Mine papers and the Plas Newydd papers", "Bangor",
    "The records of the Parys and Mona mines: the 1768 strike, wages, and Thomas Williams’s management.",
    "Cofnodion mwynfeydd Parys a Mona: darganfyddiad 1768, cyflogau, a rheolaeth Thomas Williams."),
   (_O, "Richard Burton Archives, Swansea University", "The Vivian and Sons papers", "Swansea",
    "The records of the Vivians’ copper works, with the papers of the copper smoke trial of 1833.",
    "Cofnodion gweithfeydd copr y Vivianiaid, gyda phapurau achos mwg y copr yn 1833."),
   HARRIS, REES, EVANS,
   (_W, "Great Orme Mines", "The Bronze Age copper mine", "greatormemines.info",
    "The mine you can walk through; check opening times before you go.", "Y fwynfa y gallwch gerdded drwyddi; gwiriwch yr amseroedd agor cyn mynd.",
    "https://www.greatormemines.info/"),
   (_W, "Amlwch Industrial Heritage Trust", "Copper Kingdom", "copperkingdom.co.uk",
    "The trust that cares for the story of Mynydd Parys, and its plans for a new centre on the mountain.",
    "Yr ymddiriedolaeth sy’n gofalu am hanes Mynydd Parys, a’i chynlluniau ar gyfer canolfan newydd ar y mynydd.",
    "https://www.copperkingdom.co.uk/"),
   (_W, "Amgueddfa Cymru", "National Waterfront Museum", "museum.wales",
    "The museum of industry in Swansea; free entry.", "Amgueddfa diwydiant yn Abertawe; mynediad am ddim.",
    "https://museum.wales/swansea/"),
 ]),
}


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
_WP = "https://en.wikipedia.org/wiki/"


def _wp(key, title, slug, en, cy):
    return key, dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia", "Wikipedia"), note=(en, cy), url=_WP + slug, lang="en")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_PM = "https://parysmountain.co.uk/"
CITES = dict([
    _wp("cu-parys-wiki", "Parys Mountain", "Parys_Mountain",
        "Mined for copper in the early Bronze Age; the eighteenth-century miners linked older workings to copper ingots with Roman inscriptions found locally, though conclusive proof of Roman mining has not been found; Sir Nicholas Bayly let Alexander Frazer search in 1762 and Charles Roe of Macclesfield in 1764; after much spending they decided to stop, but a last attempt succeeded when Rowland Pugh, a local miner, found the Great Lode on 2 March 1768, only 7 feet down, and 2 March was kept as a festival until at least 1858; the Parys and Mona companies dominated the world copper market in the 1780s, when the mine was the largest in Europe; a pier was built at Amlwch in 1782 and the port enlarged by Act of Parliament in 1793; copper was taken from the drainage water with scrap iron in purpose-built ponds; in response to a national shortage of small change, the Parys Mine Company struck its own pennies and halfpennies from 1787 to 1793, around ten million of them, used to pay its workers and by people at large; underground mining ended in 1904.",
        "Cloddiwyd am gopr yn Oes yr Efydd gynnar; cysylltodd mwynwyr y ddeunawfed ganrif hen weithfeydd ag ingotau copr ag arysgrifau Rhufeinig a gafwyd yn lleol, er na chafwyd prawf pendant o fwyngloddio Rhufeinig; caniataodd Syr Nicholas Bayly i Alexander Frazer chwilio yn 1762 ac i Charles Roe o Macclesfield yn 1764; wedi gwario llawer penderfynasant roi’r gorau iddi, ond llwyddodd un cynnig olaf pan gafodd Rowland Pugh, mwynwr lleol, yr Wythïen Fawr ar 2 Mawrth 1768, ddim ond 7 troedfedd i lawr, a chadwyd 2 Mawrth yn ŵyl hyd o leiaf 1858; cwmnïau Parys a Mona oedd yn rheoli marchnad gopr y byd yn y 1780au, pan oedd y fwynfa fwyaf yn Ewrop; codwyd pier yn Amlwch yn 1782 a helaethwyd y porthladd drwy Ddeddf Seneddol yn 1793; tynnid copr o’r dŵr draenio â hen haearn mewn pyllau pwrpasol; oherwydd prinder newid mân drwy’r wlad, bathodd Cwmni Mwynfa Parys ei geiniogau a’i dimeiau ei hun o 1787 hyd 1793, tua deg miliwn ohonynt, i dalu ei weithwyr ac at ddefnydd pobl yn gyffredinol; daeth mwyngloddio dan ddaear i ben yn 1904."),
    _src("cu-parys-timeline", "Parys Mountain history", "Hanes Mynydd Parys", "Time line of events at Parys Mountain",
         "parysmountain.co.uk", "parysmountain.co.uk",
         "Bronze Age working about 2040–1690 BC; probable Roman working, from copper ingots found in the district; 1764: Bayly leases the eastern end (the Mona mine) to Charles Roe and Co. for 21 years; 1765: Parys farm passes by marriage to Edward Hughes; 2 March 1768: ore found by Jonathan Roose’s men, the miner Roland Puw credited; 1772: first scrap iron delivered for the precipitation pits; Hughes takes Bayly to court, with Thomas Williams as his lawyer; 1778: Bayly leases his share to John Dawes, a London banker, who joins Hughes and Williams in the Parys Mine Company.",
         "Gwaith Oes yr Efydd tua 2040–1690 CC; gwaith Rhufeinig tebygol, o ingotau copr a gafwyd yn yr ardal; 1764: Bayly yn rhoi’r pen dwyreiniol (mwynfa Mona) ar brydles i Charles Roe a’i Gwmni am 21 mlynedd; 1765: fferm Parys yn mynd drwy briodas i Edward Hughes; 2 Mawrth 1768: dynion Jonathan Roose yn cael y mwyn, a’r mwynwr Roland Puw yn cael y clod; 1772: yr hen haearn cyntaf ar gyfer y pyllau gwaddodi; Hughes yn mynd â Bayly i’r llys, â Thomas Williams yn gyfreithiwr iddo; 1778: Bayly yn rhoi ei gyfran ar brydles i John Dawes, bancer o Lundain, sy’n ymuno â Hughes a Williams yng Nghwmni Mwynfa Parys.",
         url=_PM + "time-line/"),
    _src("cu-roose", "Parys Mountain history", "Hanes Mynydd Parys", "Jonathan Roose",
         "parysmountain.co.uk", "parysmountain.co.uk",
         "Roose was the mining supervisor whose men rediscovered ore in quantity on 2 March 1768; he divided them into crews and set each to dig close to a stream; the miner who found the ore was Rowland Pugh, given a bottle of brandy, an annual chairing and a rent-free cottage for life; Roose stayed many years, supervising the great opencast under Thomas Williams; he died on 6 February 1815 and his gravestone is in Amlwch parish church.",
         "Roose oedd goruchwyliwr y gwaith y cafodd ei ddynion fwyn mewn swm mawr eto ar 2 Mawrth 1768; rhannodd hwy’n fintai a gosod pob un i gloddio ger nant; y mwynwr a gafodd y mwyn oedd Rowland Pugh, a gafodd botel o frandi, cadeirio blynyddol a bwthyn di-rent am ei oes; arhosodd Roose am flynyddoedd lawer, gan oruchwylio’r gwaith agored mawr dan Thomas Williams; bu farw ar 6 Chwefror 1815 ac mae ei garreg fedd yn eglwys blwyf Amlwch.",
         url=_PM + "roose/"),
    _src("cu-bolts", "Parys Mountain history", "Hanes Mynydd Parys", "Copper bolts and sheathing of ships",
         "parysmountain.co.uk", "parysmountain.co.uk",
         "The navy began to sheath ships with copper in 1761; iron bolts holding the sheathing corroded where they met the copper and rotted the timbers; Thomas Williams had Westwood work on hardening bolts with grooved rollers and Collins on making them; after trials from August 1783 the Admiralty ordered in 1784 that all new ships use the patented copper bolts, and the iron bolts of old ships were to be replaced; Nelson’s Victory was one of the ships sheathed with copper.",
         "Dechreuodd y llynges orchuddio llongau â chopr yn 1761; cyrydai’r bolltau haearn a ddaliai’r copr lle cyffyrddent ag ef a phydru’r coed; cafodd Thomas Williams Westwood i weithio ar galedu bolltau â rholeri rhychog, a Collins ar eu gwneud; wedi profion o Awst 1783 gorchmynnodd y Morlys yn 1784 fod pob llong newydd i ddefnyddio’r bolltau copr patent, a bod bolltau haearn hen longau i’w newid; roedd Victory Nelson yn un o’r llongau a orchuddiwyd â chopr.",
         url=_PM + "bolts/"),
    _src("cu-leeds", "Writing Industry, University of Leeds", "Writing Industry, Prifysgol Leeds", "Greenfield Valley: an industrial landscape",
         "Writing Industry, University of Leeds", "Writing Industry, Prifysgol Leeds",
         "Thomas Williams represented the Revd Edward Hughes in a long dispute to stop Sir Nicholas Bayly’s and Charles Roe’s men mining copper on land owned by Hughes and his wife, then formed the Parys Mine Company with Hughes and John Dawes; in 1783 two of his employees, Westwood and Collins, patented processes to make copper bolts strong enough to use with copper sheathing, since the iron bolts used before corroded where they touched the copper, and demand came from the Royal Navy, merchant shipbuilders and foreign navies; in 1784 French metal experts visited the Greenfield rolling works; copper discs for coins and tokens, including the first Druid coinage and John Wilkinson’s penny tokens, were made beside the rolling mill; much of the Greenfield mills’ output went to the Africa trade: copper rods, manillas, pans and sheet.",
         "Bu Thomas Williams yn cynrychioli’r Parchedig Edward Hughes mewn anghydfod hir i atal dynion Syr Nicholas Bayly a Charles Roe rhag cloddio copr ar dir Hughes a’i wraig, ac yna ffurfiodd Gwmni Mwynfa Parys gyda Hughes a John Dawes; yn 1783 patentodd dau o’i weithwyr, Westwood a Collins, ddulliau o wneud bolltau copr digon cryf i’w defnyddio gyda gorchudd copr, gan fod y bolltau haearn a ddefnyddid cynt yn cyrydu lle cyffyrddent â’r copr, a daeth galw gan y Llynges Frenhinol, adeiladwyr llongau masnach a llyngesau tramor; yn 1784 ymwelodd arbenigwyr metel o Ffrainc â gwaith rholio Greenfield; gwnaed disgiau copr ar gyfer darnau arian a thocynnau, gan gynnwys y bathiad Derwydd cyntaf a thocynnau ceiniog John Wilkinson, wrth ymyl y felin rolio; âi llawer o gynnyrch melinau Greenfield i fasnach Affrica: gwiail copr, manillas, padelli a llenni.",
         url="https://writingindustry.leeds.ac.uk/essays/greenfield-valley-an-industrial-landscape/"),
    _src("cu-graces", "Grace’s Guide", "Grace’s Guide", "Thomas Williams (1737–1802) and the Parys Mine Co.",
         "Grace’s Guide to British Industrial History", "Grace’s Guide to British Industrial History",
         "1782–83: Williams breaks the smelters’ cartel with works at Ravenhead in Lancashire and Middle Bank and Upper Bank in Swansea, and mills near Holywell making cold-rolled copper bolts and sheathing nails; 1785: he becomes the active partner in the Mona mine, and the Cornish Metal Company agrees with him not to compete; 1787: on its failure he takes over its running, until his power wanes in 1792; by 1808 only 120 men were employed at the Parys and Mona mines.",
         "1782–83: Williams yn torri cartél y toddwyr â gweithfeydd yn Ravenhead yn Swydd Gaerhirfryn a Middle Bank ac Upper Bank yn Abertawe, a melinau ger Treffynnon yn gwneud bolltau copr wedi’u rholio’n oer a hoelion gorchuddio; 1785: daw’n bartner gweithredol ym mwynfa Mona, ac mae’r Cornish Metal Company yn cytuno ag ef i beidio â chystadlu; 1787: wedi ei methiant mae’n cymryd ei rheolaeth, hyd nes i’w rym bylu yn 1792; erbyn 1808 dim ond 120 o ddynion a weithiai ym mwynfeydd Parys a Mona.",
         url="https://www.gracesguide.co.uk/Thomas_Williams_(1737-1802)"),
    _wp("cu-sheathing-wiki", "Copper sheathing", "Copper_sheathing",
        "Wooden hulls were attacked by shipworm and slowed by weed; copper sheathing kept them off, but the copper reacted with the iron bolts of the ships; each ship needed on average about 15 tonnes of copper in some 300 plates; all of it was supplied by British mines, the largest being Parys Mountain in Anglesey.",
        "Ymosodai pryfed llongau ar gyrff pren ac arafai chwyn hwy; cadwai gorchudd copr hwy draw, ond adweithiai’r copr â bolltau haearn y llongau; roedd angen tua 15 tunnell o gopr ar bob llong ar gyfartaledd mewn rhyw 300 o blatiau; daeth y cyfan o fwynfeydd Prydain, a’r fwyaf ohonynt oedd Mynydd Parys ym Môn."),
    _wp("cu-lsv-wiki", "Lower Swansea Valley", "Lower_Swansea_Valley",
        "Smelting needed more than three parts of coal to every part of ore, so it paid to bring the ore to Swansea’s coal; the first copper smelter was set up at Landore in 1717; by 1800 nine copper smelters worked in the valley, and Swansea became known as Copperopolis; by 1860 the valley smelted two-thirds of the copper ore imported into Britain; the industry left a legacy of contaminated land and water.",
        "Roedd toddi’n gofyn am fwy na thair rhan o lo i bob rhan o fwyn, felly talai dod â’r mwyn at lo Abertawe; codwyd y doddfa gopr gyntaf yng Nglandŵr yn 1717; erbyn 1800 gweithiai naw toddfa gopr yn y cwm, a daeth Abertawe’n adnabyddus fel Copperopolis; erbyn 1860 toddai’r cwm ddwy ran o dair o’r mwyn copr a fewnforid i Brydain; gadawodd y diwydiant dir a dŵr llygredig ar ei ôl."),
    _src("cu-capehorners", "Visit Swansea Bay", "Croeso Bae Abertawe", "Have you heard of Swansea’s Cape Horners?",
         "Visit Swansea Bay", "Croeso Bae Abertawe",
         "Hundreds of sailors set out from Swansea in the copper barques, laden with coal, for Chile, round Cape Horn, and came home with copper ore for the smelters; the last copper barque from Chile came in 1902.",
         "Hwyliai cannoedd o forwyr o Abertawe yn y barciau copr, yn llawn glo, am Chile, heibio Penrhyn yr Horn, a dod adref â mwyn copr i’r toddfeydd; daeth y barc copr olaf o Chile yn 1902.",
         url="https://www.visitswanseabay.com/blog/post/discover-with-jo-a-cape-horners-life-at-sea/"),
    _src("cu-newell", "Environment and History", "Environment and History", "The environmental impact of industrialisation in South Wales in the nineteenth century: ‘copper smoke’ and the Llanelli Copper Company",
         "Edmund Newell and Simon Watts, Environment and History 2 (1996)", "Edmund Newell a Simon Watts, Environment and History 2 (1996)",
         "The social, economic and legal history of the copper smoke problem and the technology used to control it; the deposition of sulphur and heavy metals from the works was high, and the industry was a major polluter at its mid- to late-nineteenth-century peak.",
         "Hanes cymdeithasol, economaidd a chyfreithiol problem mwg y copr a’r dechnoleg a ddefnyddiwyd i’w reoli; roedd gwaddod sylffwr a metelau trwm o’r gweithfeydd yn uchel, a’r diwydiant yn llygrwr mawr ar ei anterth yng nghanol a diwedd y bedwaredd ganrif ar bymtheg.",
         url="https://www.environmentandsociety.org/mml/environmental-impact-industrialisation-south-wales-nineteenth-century-copper-smoke-and-llanelli"),
    _src("cu-smoke-farmers", "South Wales Evening Post", "South Wales Evening Post", "The copper smoke and the farmers",
         "South Wales Evening Post, 25 May 2019", "South Wales Evening Post, 25 Mai 2019",
         "The farmers said the smoke had made their cattle lame and unable to eat, their teeth growing long and over one another; horses’ teeth blackened and decayed; one farmer told how after the Hafod works was enlarged his cattle’s bones grew brittle and lumps appeared on their knees.",
         "Dywedodd y ffermwyr fod y mwg wedi gwneud eu gwartheg yn gloff ac yn methu bwyta, a’u dannedd yn tyfu’n hir a thros ei gilydd; duodd a phydrodd dannedd y ceffylau; dywedodd un ffermwr i esgyrn ei wartheg fynd yn frau a lympiau ymddangos ar eu pengliniau wedi helaethu gwaith yr Hafod.",
         url="https://www.pressreader.com/uk/south-wales-evening-post/20190525/281479277887204"),
    _src("cu-trial-gallery", "Richard Burton Archives", "Archifau Richard Burton", "Richard Burton Archives: image gallery",
         "History Collections blog, School of Advanced Study, 2021", "Blog History Collections, yr Ysgol Astudiaethau Uwch, 2021",
         "The ‘Great Copper Trial’ of David v Vivian at the Carmarthen Assizes: Thomas David represented eleven tenant farmers of Llansamlet who, with the Merthyr solicitor William Meyrick, had formed a club to indict Vivian and Sons for public nuisance; the judge held that the distress of a handful of farmers was not the public nuisance an indictment needed, and the jury found not guilty (the page dates the trial 1834; the defence brief is dated 1833).",
         "‘Achos Mawr y Copr’, David v Vivian ym Mrawdlys Caerfyrddin: cynrychiolai Thomas David un ar ddeg o ffermwyr tenant Llansamlet a oedd, gyda’r cyfreithiwr William Meyrick o Ferthyr, wedi ffurfio clwb i gyhuddo Vivian a’i Feibion o niwsans cyhoeddus; dyfarnodd y barnwr nad oedd trallod llond llaw o ffermwyr yn niwsans cyhoeddus fel yr oedd ei angen, a chafwyd y Vivianiaid yn ddieuog (mae’r dudalen yn dyddio’r achos yn 1834; dyddiad y briff amddiffyn yw 1833).",
         url="https://historycollections.blogs.sas.ac.uk/2021/10/25/richard-burton-archives-image-gallery/"),
    _src("cu-trial-brief", "Richard Burton Archives", "Archifau Richard Burton", "Brief for the defence: copper smoke nuisance indictment",
         "Richard Burton Archives, Swansea University, LAC/126/D/1", "Archifau Richard Burton, Prifysgol Abertawe, LAC/126/D/1",
         "Brief for the defence of J. H. Vivian and Sir R. H. Vivian, indicted for nuisance from copper smoke on the complaint of Thomas David, 1833.",
         "Briff i amddiffyn J. H. Vivian a Syr R. H. Vivian, a gyhuddwyd o niwsans mwg copr ar gŵyn Thomas David, 1833.",
         url="https://archives.swansea.ac.uk/rdf/catalog/LAC/126/D/1"),
    _wp("cu-faraday-wiki", "Michael Faraday", "Michael_Faraday",
        "Among his practical work, Faraday investigated industrial pollution at Swansea, air pollution at the Royal Mint, and the foul state of the Thames.",
        "Ymhlith ei waith ymarferol, ymchwiliodd Faraday i lygredd diwydiannol yn Abertawe, llygredd aer yn y Bathdy Brenhinol, a chyflwr budr afon Tafwys."),
    _src("cu-faraday-letter", "Faraday’s letters", "Llythyrau Faraday", "Michael Faraday to John Henry Vivian, 11 September 1826",
         "Epsilon: the correspondence of Michael Faraday", "Epsilon: gohebiaeth Michael Faraday",
         "Faraday writes that he is particularly anxious to see Vivian’s ‘magnificent flue’, and asks for his printed account of the measures taken at the Hafod against copper smoke (1823).",
         "Mae Faraday yn ysgrifennu ei fod yn arbennig o awyddus i weld ‘ffliw godidog’ Vivian, ac yn gofyn am ei adroddiad printiedig o’r camau a gymerwyd yn yr Hafod yn erbyn mwg copr (1823).",
         url="https://epsilon.ac.uk/view/faraday/letters/Faraday0305"),
    _wp("cu-williams-wiki", "Thomas Williams of Llanidan", "Thomas_Williams_of_Llanidan",
        "He emerged from the Parys dispute as managing partner with the Revd Edward Hughes and John Dawes in the Parys Mine Company; to beat the smelters’ cartel he set up his own smelting works, warehouses, copper manufacturing and finishing works, and even a mint; he built copper works at Flint and Penclawdd making copper and brass goods, many of them for the African slave trade, exported to pay for enslaved people taken to the West Indies; he campaigned against the abolition of the slave trade.",
        "Daeth allan o anghydfod Parys yn bartner rheoli gyda’r Parchedig Edward Hughes a John Dawes yng Nghwmni Mwynfa Parys; i guro cartél y toddwyr sefydlodd ei weithfeydd toddi, ei stordai a’i weithfeydd gwneud a gorffen copr ei hun, a hyd yn oed fathdy; cododd weithfeydd copr yn y Fflint a Phen-clawdd yn gwneud nwyddau copr a phres, llawer ohonynt ar gyfer masnach gaethweision Affrica, a allforid i dalu am bobl gaeth a gludid i India’r Gorllewin; ymgyrchodd yn erbyn diddymu’r fasnach gaethweision."),
    _wp("cu-manilla-wiki", "Manilla (money)", "Manilla_(money)",
        "Manillas, usually horseshoe-shaped rings of brass, bronze or copper, were a form of money in West Africa, made in great numbers in Europe, and are particularly associated with the Atlantic slave trade.",
        "Roedd manillas, modrwyau ar ffurf pedol o bres, efydd neu gopr gan amlaf, yn fath o arian yng Ngorllewin Affrica, a wnaed yn eu miloedd yn Ewrop, ac a gysylltir yn arbennig â masnach gaethweision yr Iwerydd."),
    _src("cu-orme-mines", "Historic UK", "Historic UK", "The Great Orme Mines",
         "Historic UK", "Historic UK",
         "The Bronze Age miners worked with stone hammers and tools of bone and antler; some of the tunnels are so narrow that they are thought to have been dug by children.",
         "Gweithiai mwynwyr Oes yr Efydd â morthwylion carreg ac offer asgwrn a chorn carw; mae rhai o’r twneli mor gul fel y credir mai plant a’u cloddiodd.",
         url="https://www.historic-uk.com/HistoryUK/HistoryofWales/The-Great-Orme-Mines/"),
    _wp("cu-vivian-wiki", "John Henry Vivian", "John_Henry_Vivian",
        "Born 9 August 1785, son of John Vivian of Truro; owned copper mining, smelting and trading businesses in Swansea (Vivian and Sons), Liverpool, Birmingham and London; Member of Parliament for Swansea District from 1832 to 1855; Fellow of the Royal Society; married Sarah Jones of Reigate in 1816, and their eight children included Henry Vivian, first Baron Swansea, and Glynn Vivian; died 10 February 1855; the mineral vivianite is named after him.",
        "Ganed 9 Awst 1785, yn fab i John Vivian o Truro; roedd yn berchen ar fusnesau mwyngloddio, toddi a masnachu copr yn Abertawe (Vivian a’i Feibion), Lerpwl, Birmingham a Llundain; Aelod Seneddol dros Ardal Abertawe o 1832 hyd 1855; Cymrawd o’r Gymdeithas Frenhinol; priododd Sarah Jones o Reigate yn 1816, ac ymhlith eu hwyth plentyn roedd Henry Vivian, Barwn Abertawe cyntaf, a Glynn Vivian; bu farw 10 Chwefror 1855; enwyd y mwyn vivianite ar ei ôl."),
    _wp("cu-waterfront-wiki", "National Waterfront Museum", "National_Waterfront_Museum",
        "Part of Amgueddfa Cymru – Museum Wales and an anchor point of the European Route of Industrial Heritage; designed by Wilkinson Eyre with exhibitions by Land Design Studio; it cost £33.5 million, with £11 million from the Heritage Lottery Fund, and opened in October 2005; a slate and glass building joined to a Grade II listed dock warehouse, once the Swansea Industrial and Maritime Museum; it tells the story of industry and innovation in Wales, with multilingual voiceovers and sign language on its interactive displays.",
        "Rhan o Amgueddfa Cymru ac yn bwynt angori ar Lwybr Treftadaeth Ddiwydiannol Ewrop; fe’i cynlluniwyd gan Wilkinson Eyre a’r arddangosfeydd gan Land Design Studio; costiodd £33.5 miliwn, gydag £11 miliwn gan Gronfa Dreftadaeth y Loteri, ac fe’i hagorwyd ym mis Hydref 2005; adeilad o lechi a gwydr ynghlwm wrth warws doc rhestredig Gradd II, a fu’n Amgueddfa Ddiwydiannol a Morol Abertawe; mae’n adrodd hanes diwydiant a dyfeisgarwch Cymru, gyda throsleisio amlieithog ac iaith arwyddion ar ei harddangosion rhyngweithiol."),
    _src("cu-waterfront", "Amgueddfa Cymru", "Amgueddfa Cymru", "National Waterfront Museum",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Oystermouth Road, Maritime Quarter, Swansea SA1 3RD; free admission; open 10am to 4pm.",
         "Heol Ystumllwynarth, y Cwarter Morol, Abertawe SA1 3RD; mynediad am ddim; ar agor 10am hyd 4pm.",
         url="https://museum.wales/swansea/"),
    _src("cu-copperkingdom", "Copper Kingdom", "Teyrnas y Copr", "Welcome to the new era of the Copper Kingdom",
         "Amlwch Industrial Heritage Trust", "Ymddiriedolaeth Treftadaeth Ddiwydiannol Amlwch",
         "For more than a decade the Copper Kingdom museum was housed in the Copper Bin and Sail Loft at Amlwch Port; after the pandemic and structural problems with the buildings it closed in late 2022, and the trust is planning a new visitor and learning centre on Parys Mountain, whose mining history stretches back 4,000 years.",
         "Am fwy na degawd roedd amgueddfa Teyrnas y Copr yn y Bin Copr a’r Llofft Hwyliau ym Mhorth Amlwch; wedi’r pandemig a phroblemau strwythurol gyda’r adeiladau caeodd ddiwedd 2022, ac mae’r ymddiriedolaeth yn cynllunio canolfan ymwelwyr a dysgu newydd ar Fynydd Parys, y mae ei hanes mwyngloddio’n ymestyn yn ôl 4,000 o flynyddoedd.",
         url="https://www.copperkingdom.co.uk/"),
])


# ---------------------------------------------------------------- more for the Copper Kingdom (17 November 2026)
# Ifan sent a list of extras ("use this if it helps"): Edward Hughes of Kinmel, the first Swansea copperworks of 1717 and
# the copper mills of the Greenfield Valley, each checked against the sources below before it went in. His dates for
# Edward Hughes (1730) and Jonathan Roose (1730–1805) are not what the record says: Hughes lived 1738–1815 (Dictionary of
# Welsh Biography) and Roose died in 1815 (his gravestone). Hughes bought Kinmel in 1786; the Kinmel Hall that stands
# today was built in 1871–76 for his grandson, so the page does not say he built it. Fuller pages:
# person_long_revival_d.py (Hughes), event_long_revival_b.py (1717), place_long_revival_b.py (Greenfield).
PEOPLE.append(
 _P("edward-hughes-kinmel", "industrial", "1738–1815", "Edward Hughes of Kinmel", "Edward Hughes, Cinmel", "Owner of the Parys mine", "Perchennog mwynfa Parys", "", "enterprise",
    "The young Anglesey curate who married into the western half of Mynydd Parys, became the principal owner of the great copper mine with Thomas Williams as his partner, and bought the Kinmel estate in 1786.",
    "Y curad ifanc o Fôn a ddaeth, drwy briodas, yn berchen ar hanner gorllewinol Mynydd Parys, a ddaeth yn brif berchennog y fwynfa gopr fawr gyda Thomas Williams yn bartner iddo, ac a brynodd ystad Cinmel yn 1786.",
    ["Edward Hughes was born in 1738, the eldest son of Hugh Hughes of Lleiniog in Anglesey. As a young curate he married Mary Lewis of Llys Dulas, and through her came the western half of Mynydd Parys, the farm where copper was struck in 1768.",
     "He took on the Anglesey lawyer Thomas Williams to fight for his share of the copper, and in 1778 the two men, with the London banker John Dawes, formed the Parys Mine Company. The mine made him one of the richest men in Wales. He bought Kinmel, near Abergele, in 1786, and died in 1815."],
    ["Ganed Edward Hughes yn 1738, yn fab hynaf i Hugh Hughes o Leiniog ym Môn. Yn gurad ifanc priododd Mary Lewis o Lys Dulas, a thrwyddi hi daeth hanner gorllewinol Mynydd Parys iddo, y fferm lle y trawyd y copr yn 1768.",
     "Cyflogodd y cyfreithiwr o Fôn Thomas Williams i ymladd am ei gyfran o’r copr, ac yn 1778 ffurfiodd y ddau, gyda’r banciwr o Lundain John Dawes, Gwmni Mwynfa Parys. Gwnaeth y fwynfa ef yn un o wŷr cyfoethocaf Cymru. Prynodd Ginmel, ger Abergele, yn 1786, a bu farw yn 1815."]))

PLACES.append(
 ("greenfield", "Greenfield Valley copper mills", "Melinau copr Maes-glas", "industrial", 53.2814, -3.2171, "1783", "wheel", "",
  "The valley below Holywell where Thomas Williams’s Parys Mine Company rolled Anglesey copper into sheets and made the copper bolts and sheathing of the navy; its mills and the Battery Works stand in the Greenfield Valley Heritage Park.",
  "Y cwm islaw Treffynnon lle y rholiai Cwmni Mwynfa Parys Thomas Williams gopr Môn yn llenni a gwneud bolltau a gorchudd copr y llynges; saif ei felinau a’r Battery Works ym Mharc Treftadaeth Dyffryn Maes-glas."))

EVENTS.append(
 ("revival", 1717, 0, 0, "", "The first copper works at Swansea", "Gwaith copr cyntaf Abertawe",
  "John Lane of Bristol opens the Llangyfelach copperworks at Landore, the first of the Swansea copperworks, where the coal of the Tawe meets the sea.",
  "Mae John Lane o Fryste yn agor gwaith copr Llangyfelach yng Nglandŵr, y cyntaf o weithfeydd copr Abertawe, lle mae glo’r Tawe yn cwrdd â’r môr.",
  0, "", ""))

STORY["people"] = STORY["people"] + ["edward-hughes-kinmel"]
STORY["places"] = STORY["places"] + ["greenfield"]
STORY["events"] = STORY["events"][:2] + ["The first copper works at Swansea"] + STORY["events"][2:]
STORY["links"] = STORY["links"][:3] + [("person-edward-hughes-kinmel.html", "Edward Hughes of Kinmel", "Edward Hughes, Cinmel"),
                                       ("place-greenfield.html", "The Greenfield Valley copper mills", "Melinau copr Maes-glas")] + STORY["links"][3:]

_DWB = "https://biography.wales/article/"
_COF = "https://coflein.gov.uk/en/site/"


def _dwb(key, t, author, en, cy, art):
    return key, dict(short=("Dictionary of Welsh Biography", "Y Bywgraffiadur"), t=t,
                     by=(f"{author}, Dictionary of Welsh Biography, National Library of Wales", f"{author}, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru"),
                     note=(en, cy), url=_DWB + art, url_cy="https://bywgraffiadur.cymru/article/" + art, lang="en")


def _cof(key, t, nprn, en, cy):
    return _src(key, "Coflein", "Coflein", t, "Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
                "Comisiwn Brenhinol Henebion Cymru, Coflein", en, cy, url=_COF + nprn + "/")


CITES.update(dict([
    _dwb("cx-hughes-dwb", "Hughes, Hugh Robert (1827–1911), of Kinmel and Dinorben, genealogist", "Emyr Gwynne Jones (1959)",
         "His grandfather, the Revd Edward Hughes, M.A. (1738–1815), was the first of the family to settle at Kinmel, an ancient seat of the Holland family, buying the estate at the end of the 18th century; he was the son of Hugh Hughes of Lleiniog, Anglesey (1705/6–1773/4), secretary and agent to Dr Edward Wynne of Bodewryd; Edward, the eldest son, married Mary, daughter and co-heiress of Robert Lewis of Llys Dulas, chancellor of Bangor, and in right of his wife came into the western half of Parys mountain and its rich copper; as principal proprietor of the Parys Mine he drew considerable profits; his son William Lewis Hughes (1767–1852), MP for Wallingford 1802–26 and 1830–31, was created Baron Dinorben in 1831.",
         "Ei daid, y Parchedig Edward Hughes, M.A. (1738–1815), oedd y cyntaf o’r teulu i ymsefydlu yng Nghinmel, hen gartref teulu Holland, gan brynu’r ystad ar ddiwedd y 18fed ganrif; roedd yn fab i Hugh Hughes o Leiniog, Môn (1705/6–1773/4), ysgrifennydd ac asiant Dr Edward Wynne o Fodewryd; priododd Edward, y mab hynaf, Mary, merch a chyd-aeres Robert Lewis o Lys Dulas, canghellor Bangor, a thrwy hawl ei wraig daeth hanner gorllewinol Mynydd Parys a’i gopr cyfoethog iddo; fel prif berchennog Mwynfa Parys cafodd elw mawr; crëwyd ei fab William Lewis Hughes (1767–1852), AS dros Wallingford 1802–26 a 1830–31, yn Farwn Dinorben yn 1831.",
         "s-HUGH-ROB-1827"),
    _dwb("cx-michael-dwb", "Hughes, Michael (1752–1825), industrialist", "William Llewelyn Davies (1959)",
         "Born 13 May 1752, youngest of the three sons of Hugh Hughes of Lleiniog; brother of the Revd Edward Hughes, who became owner through his wife of part of the land of the Parys copper mine; by 1780 general manager of the Stanley and Ravenhead works in Lancashire, with a salary from the Parys Company, later a partner in it and a shareholder in the Greenfield Copper and Brass Company; a partner of Thomas Williams and a friend of John Wilkinson; died 2 May 1825.",
         "Ganed 13 Mai 1752, yr ieuengaf o dri mab Hugh Hughes o Leiniog; brawd y Parchedig Edward Hughes, a ddaeth drwy ei wraig yn berchen ar ran o dir mwynfa gopr Parys; erbyn 1780 yn rheolwr cyffredinol gweithfeydd Stanley a Ravenhead yn Swydd Gaerhirfryn, â chyflog gan Gwmni Parys, yn bartner ynddo wedyn ac yn gyfranddaliwr yng Nghwmni Copr a Phres Maes-glas; partner i Thomas Williams a chyfaill i John Wilkinson; bu farw 2 Mai 1825.",
         "s-HUGH-MIC-1752"),
    _src("cx-kinmel", "Kinmel Estate", "Ystad Cinmel", "History of the Kinmel Estate", "The Kinmel Estate", "Ystad Cinmel",
         "Bought in 1786 by the Revd Edward Hughes; as a young curate in Anglesey he had married Mary Lewis, daughter of the Rector of Trefdraeth, to whom Llys Dulas and a ‘barren hill’ nearby had come: Parys Mountain, owned by Edward Hughes and Sir Nicholas Bayly; at its height the mine employed 1,500 miners and the Hugheses and the Baylys divided upwards of £300,000 a year; on his death in 1815 he was followed by his son William Lewis Hughes, Lord Dinorben from 1831, who founded a free school for girls in the park in 1830; the present Kinmel Hall was built by W. E. Nesfield in 1871–76 for Hugh Robert Hughes.",
         "Prynwyd yn 1786 gan y Parchedig Edward Hughes; yn gurad ifanc ym Môn priododd Mary Lewis, merch Rheithor Trefdraeth, y daeth Llys Dulas a ‘bryn diffaith’ gerllaw iddi: Mynydd Parys, eiddo Edward Hughes a Syr Nicholas Bayly; ar ei anterth cyflogai’r fwynfa 1,500 o fwynwyr, a rhannai’r Hughesiaid a’r Baylyaid fwy na £300,000 y flwyddyn; pan fu farw yn 1815 dilynwyd ef gan ei fab William Lewis Hughes, Arglwydd Dinorben o 1831, a sefydlodd ysgol rad i ferched yn y parc yn 1830; codwyd Neuadd Cinmel heddiw gan W. E. Nesfield yn 1871–76 i Hugh Robert Hughes.",
         url="https://www.kinmel-estate.co.uk/history"),
    _src("cx-managers", "Parys Mountain history", "Hanes Mynydd Parys", "Mine managers", "parysmountain.co.uk", "parysmountain.co.uk",
         "The Revd Edward Hughes: owner of Parys farm after the death of William Lewis in 1761; it was he who hired Thomas Williams in his legal battle with Sir Nicholas Bayly.",
         "Y Parchedig Edward Hughes: perchennog fferm Parys wedi marw William Lewis yn 1761; ef a gyflogodd Thomas Williams yn ei frwydr gyfreithiol yn erbyn Syr Nicholas Bayly.",
         url=_PM + "mine-managers/"),
    _src("cx-dinorben", "Amlwch History", "Hanes Amlwch", "The Dinorben dynasty", "amlwchhistory.co.uk", "amlwchhistory.co.uk",
         "William Lewis Hughes, 1st Baron Dinorben (1767–1852), was made a baron in 1831; when he visited Mynydd Parys in 1825 two hundred men pulled his carriage through the streets and a band led him down to Amlwch for a feast; the family seat was Llys Dulas, demolished about 1975, whose Grand Lodge and entrance walls still stand.",
         "Gwnaed William Lewis Hughes, Barwn Dinorben cyntaf (1767–1852), yn farwn yn 1831; pan ymwelodd â Mynydd Parys yn 1825 tynnodd dau gant o ddynion ei gerbyd drwy’r strydoedd ac arweiniodd band ef i lawr i Amlwch i wledd; cartref y teulu oedd Llys Dulas, a ddymchwelwyd tua 1975, ond saif ei Phorthordy Mawr a’i waliau mynediad o hyd.",
         url="https://amlwchhistory.co.uk/?p=1009"),
    _cof("cx-greenfield-mills", "Greenfield Mills; Greenfield Copper and Brass Company, Greenfield Valley, Holywell", "41173",
         "Thomas Williams and the Revd Edward Hughes formed the Parys Mine Company (the record gives 1774) and, with a London banker’s help, sent Anglesey ore to Ravenhead and Swansea to be smelted and then, as ingots, to Greenfield to be made into goods; in 1783 a new process was patented for copper bolts; at Greenfield a hammer mill was built in 1783, a rolling mill in 1787 and in 1788 a mill for copper rollers to print cloth (Meadow Mill); 46 men melted ingots, cast plates, cut strips and rolled them into sheets; a 1790 directory lists two rolling mills, a brass works and foundry, a battery mill, a wire mill and a forge; from 1787 to 1792 Williams had virtual control of Britain’s copper industry; after his death in 1802 his son Owen carried on with Pascoe Grenfell; the Dee channels silted and the concerns were reorganised in 1814, Swansea growing in importance.",
         "Ffurfiodd Thomas Williams a’r Parchedig Edward Hughes Gwmni Mwynfa Parys (1774 yn ôl y cofnod) a, chyda help banciwr o Lundain, anfon mwyn Môn i Ravenhead ac Abertawe i’w doddi ac yna, yn ingotau, i Faes-glas i’w wneud yn nwyddau; yn 1783 patentwyd ffordd newydd o wneud bolltau copr; ym Maes-glas codwyd melin forthwyl yn 1783, melin rolio yn 1787 ac yn 1788 felin i wneud rholeri copr i argraffu brethyn (Meadow Mill); toddai 46 o ddynion ingotau, castio platiau, torri stribedi a’u rholio’n llenni; rhestra cyfeirlyfr 1790 ddwy felin rolio, gwaith pres a ffowndri, melin fatri, melin wifren a gefail; o 1787 hyd 1792 roedd gan Williams reolaeth bron yn llwyr ar ddiwydiant copr Prydain; wedi ei farw yn 1802 daliodd ei fab Owen ati gyda Pascoe Grenfell; llenwodd sianeli’r Ddyfrdwy a newidiwyd trefn y busnes yn 1814, ac Abertawe’n tyfu mewn pwysigrwydd."),
    _cof("cx-battery", "Greenfield Mills; Battery Works, Greenfield Valley", "40437",
         "Part of the Greenfield Mills complex: sandstone foundations, a wheel, battery and annealing pits, and later rolling mills; the main products were copper sheets, and the copper bolts that fixed them, for bottoming wooden ships against weed and boring molluscs.",
         "Rhan o gyfadail Melinau Maes-glas: sylfeini tywodfaen, olwyn, pyllau batri ac anelio, a melinau rholio diweddarach; y prif gynnyrch oedd llenni copr, a’r bolltau copr a’u daliai, i orchuddio gwaelodion llongau pren rhag chwyn a molysgiaid tyllu."),
    _src("cx-greenfield-cadw", "Cadw", "Cadw", "Industrial heritage: Greenfield Valley resource", "Cadw (2022)", "Cadw (2022)",
         "Water running down from the hills at Holywell to the Dee drove about twenty factories at one time, copper and cotton the chief of them; by 1753 Thomas Patten of the Warrington Company had copper and brass mills in the valley, making household goods, ships’ sheathing and manillas; the noise of the hammers gave the Battery Works its name; the Meadow Mill, built in 1788 to make printing rollers for the textile trade, had stamping machinery for the Parys Mine Company’s Druid tokens and made many copper coins for Holland.",
         "Gyrrai’r dŵr a redai o’r bryniau yn Nhreffynnon i lawr i’r Ddyfrdwy tua ugain o ffatrïoedd ar y tro, copr a chotwm yn bennaf; erbyn 1753 roedd gan Thomas Patten o Gwmni Warrington felinau copr a phres yn y cwm, yn gwneud nwyddau i’r tŷ, gorchudd llongau a manillas; sŵn y morthwylion a roddodd ei enw i’r Battery Works; roedd gan y Meadow Mill, a godwyd yn 1788 i wneud rholeri argraffu i’r fasnach decstilau, beiriannau bathu i docynnau Derwydd Cwmni Mwynfa Parys, a gwnaeth lawer o ddarnau arian copr i’r Iseldiroedd.",
         url="https://cadw.gov.wales/sites/default/files/2022-02/Industrial%20Heritage%20-%20Greenfield%20valley%20resource%20-%20English.pdf"),
    _src("cx-greenfield-park", "Greenfield Valley Heritage Park", "Parc Treftadaeth Dyffryn Maes-glas", "Greenfield Valley Heritage Park",
         "Greenfield Valley Heritage Park", "Parc Treftadaeth Dyffryn Maes-glas",
         "Seventy acres of woodland with 2,000 years of history, lakes, streams, ancient monuments and historic factories, a museum and farm; Basingwerk House, Greenfield, Holywell CH8 7GR; tickets on sale, open seven days a week from March to November.",
         "Saith deg erw o goedwig a 2,000 o flynyddoedd o hanes, llynnoedd, nentydd, henebion a hen ffatrïoedd, amgueddfa a fferm; Tŷ Basingwerk, Maes-glas, Treffynnon CH8 7GR; tocynnau ar werth, ar agor saith diwrnod yr wythnos o fis Mawrth hyd fis Tachwedd.",
         url="https://www.greenfieldvalley.com/"),
    _src("cx-berg", "Writing Industry, University of Leeds", "Writing Industry, Prifysgol Leeds", "Copper, iron, Wales and slavery",
         "Maxine Berg, Writing Industry, University of Leeds", "Maxine Berg, Writing Industry, Prifysgol Leeds",
         "Greenfield began as a refining and battery works and was part of Thomas Patten’s Warrington Company from 1717; Thomas Pennant wrote that the first brass was made there on 20 August 1766 and that from January 1786 the works were Thomas Williams’s, as the Greenfield Copper and Brass Company, finishing goods for Africa, America and most other markets: brass pans, kettles, copper rods and manillas; the plantations and Africa took about 90% of British copper and brass exports; Greenfield made much of the copper sheathing and most of the copper bolts until the early nineteenth century; in 1798 Richard Warner found 600 people at work in the copper mills.",
         "Dechreuodd Maes-glas fel gwaith puro a gwaith batri, a bu’n rhan o Gwmni Warrington Thomas Patten o 1717; ysgrifennodd Thomas Pennant y gwnaed y pres cyntaf yno ar 20 Awst 1766 ac mai Thomas Williams a’i piau o fis Ionawr 1786, fel Cwmni Copr a Phres Maes-glas, yn gorffen nwyddau i Affrica, America a’r rhan fwyaf o farchnadoedd eraill: padelli pres, tegelli, gwiail copr a manillas; âi tua 90% o allforion copr a phres Prydain i’r planhigfeydd ac i Affrica; gwnâi Maes-glas lawer o’r gorchudd copr a’r rhan fwyaf o’r bolltau copr hyd ddechrau’r bedwaredd ganrif ar bymtheg; yn 1798 cafodd Richard Warner 600 o bobl yn gweithio yn y melinau copr.",
         url="https://writingindustry.leeds.ac.uk/essays/copper-iron-wales-and-slavery/"),
    _cof("cx-parys-coflein", "Parys Mountain Copper Mines", "33752",
         "The largest of the North Wales copper mines; copper ingots with Roman inscriptions have long been known from nearby, and a radiocarbon date has led to claims of Early Bronze Age working; large-scale production developed only after the discovery of a rich lode in 1768; developed by Thomas Williams, the first ‘Copper King’, by the 1780s the Parys Mountain mines were the largest in the world; the ore was shipped from Amlwch to Swansea, then the world centre of copper smelting, and was famous for sheathing the hulls of Nelson’s ships; the industry declined rapidly in the early nineteenth century.",
         "Y fwyaf o fwyngloddiau copr Gogledd Cymru; mae ingotau copr ag arysgrifau Rhufeinig wedi’u hadnabod o’r cyffiniau ers tro, ac arweiniodd dyddiad radiocarbon at honiadau o waith o ddechrau Oes yr Efydd; dim ond wedi darganfod gwythïen gyfoethog yn 1768 y datblygodd cynhyrchu ar raddfa fawr; wedi’u datblygu gan Thomas Williams, y ‘Brenin Copr’ cyntaf, erbyn yr 1780au mwyngloddiau Mynydd Parys oedd y mwyaf yn y byd; cludid y mwyn o Amlwch i Abertawe, canolfan toddi copr y byd bryd hynny, a daeth yn enwog am orchuddio cyrff llongau Nelson; dirywiodd y diwydiant yn gyflym ddechrau’r bedwaredd ganrif ar bymtheg."),
    _src("cx-pm-history", "Parys Mountain history", "Hanes Mynydd Parys", "General history of Parys and Mona copper mines", "parysmountain.co.uk", "parysmountain.co.uk",
         "By 1764 Bayly had almost given up on copper and leased the eastern end to Roe and Company of Macclesfield; copper found at Cerrig y Bleiddia was always in difficult, wet veins, and one last exploration was begun in February 1768 under Jonathan Roose, which found a rich vein on 2 March 1768; by 1770 the vein ran into the Parys farm land, half owned by the Revd Edward Hughes, which led to bitter legal disputes; in 1772–73 large amounts of scrap iron came from London for the precipitation pits; Thomas Williams’s legal work led to the formation of the Parys Mine Company.",
         "Erbyn 1764 roedd Bayly bron â rhoi’r gorau i gopr, a rhoes y pen dwyreiniol ar brydles i Roe a’i Gwmni o Macclesfield; roedd y copr a gafwyd yng Ngherrig y Bleiddia bob amser mewn gwythiennau anodd, gwlyb, a dechreuwyd un chwiliad olaf ym mis Chwefror 1768 dan Jonathan Roose, a gafodd wythïen gyfoethog ar 2 Mawrth 1768; erbyn 1770 rhedai’r wythïen i dir fferm Parys, hanner eiddo i’r Parchedig Edward Hughes, gan arwain at ymrafael cyfreithiol chwerw; yn 1772–73 daeth llawer o hen haearn o Lundain i’r pyllau gwaddodi; arweiniodd gwaith cyfreithiol Thomas Williams at ffurfio Cwmni Mwynfa Parys.",
         url=_PM + "history/"),
    _cof("cx-llangyfelach", "Llangyfelach Copperworks, Landore, Swansea", "34094",
         "Llangyfelach Copperworks was the first of the Swansea copperworks, established in 1717 by John Lane of Bristol; nothing survives above ground, and the site is now the junction of Cwm Level Road and Neath Road, north of the Landore viaduct (after Stephen Hughes and Paul Reynolds, A Guide to the Industrial Archaeology of the Swansea Region, 1989).",
         "Gwaith Copr Llangyfelach oedd y cyntaf o weithfeydd copr Abertawe, a sefydlwyd yn 1717 gan John Lane o Fryste; nid oes dim ar ôl uwchben y ddaear, a’r safle heddiw yw cyffordd Heol Cwm Level a Heol Castell-nedd, i’r gogledd o draphont Glandŵr (ar ôl Stephen Hughes a Paul Reynolds, A Guide to the Industrial Archaeology of the Swansea Region, 1989)."),
]))
