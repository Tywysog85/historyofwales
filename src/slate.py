# How Welsh Slate Roofed the World – and Why Bethesda Walked Out for Three Years: the flagship long read on the slate
# industry (story-slate-roofing-the-world.html, at /en/long-reads/slate-roofing-the-world and
# /cy/erthyglau/slate-roofing-the-world), its pictures, sources and reading list, three new person pages (Richard
# Pennant, the second Lord Penrhyn and Arafon), two new places on the map (the Penrhyn quarry and Llechwedd) and seven
# new timeline events.
# Asked for by Ifan, 16 November 2026: "a dedicated Long Read on the Welsh Slate Industry and the Great Penrhyn
# Lockout ... tying North Wales's primary natural resource, its cultural infrastructure (the caban), and its defining
# industrial struggle together", from his own plan (quick facts, Splitting the Mountain, the Bargain and the Caban, the
# Great Lockout, people, facts and interpretations, places to visit, books, seven milestones, three map pins).
# The words are in src/slate_en.py and src/slate_cy.py (paragraph for paragraph). features.py adds STORY; cites.py adds
# CITES; build.py adds REFS; people2.py adds PEOPLE; places3.py adds PLACES; data.py adds EVENTS (their fuller pages
# are in event_long_industrial_d.py); the person pages are in person_long_industrial_h.py.
# The Great Strike's own documents are read in the companion long read, src/penrhyn_dispute.py; this one does not
# repeat them, and the two link to each other.
# Checked against the sources, November 2026: Ifan's plan said W. J. Williams (1849–1922) was the union's secretary
# in the lock-outs, but W. J. Williams was general secretary from 1876 and others held the post by 1897–98, so the page
# for the quarrymen's own leader in 1896 and 1900–03 is William Hugh Williams, Arafon (Dictionary of Welsh Biography).
# The plan's 485,000 tons for 1898 could not be checked; the page says "about half a million tons". Segontium's slate is
# in its later levels, not dated to AD 77–100, so it is in the text and the chronology, not on the timeline.
# House rules (EDITORIAL.md): proud of the quarrymen and their community; nothing negative about the figures of Welsh
# history; the owners are described by what they did and what the records say.
# Pictures: Wikimedia Commons (tools/commons_research.py on GitHub), November 2026; Geoff Charles's photographs are the
# National Library of Wales's, free to use under CC BY-SA 4.0.

from slate_en import P as _EN
from slate_cy import P as _CY
from penrhyn_dispute import FIGS as _PDF
from gallery_photos import GALLERY as _G
from refs import P as _O, B as _B, W as _W, JOHN_DAVIES
from refs2 import QUARRY

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")
_BY2 = ("CC BY 2.0", _C + "by/2.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Dinorwig from the air.
TOP = "Chwarel Dinorwig World Heritage Site, from a drone 02.jpg"

FIGS = {
    "engraving": _PDF["engraving"],
    "braich": _PDF["braich"],
    "parry": _PDF["parry"],
    "window": _PDF["window"],
    "bangor": _G["buil-bangor-uni"],
    "museum": _G["indu-gilfach-ddu"],
    "ffr": _f("Merddin Emrys up train by Minffordd 1961.jpg", "jeffowenphotos", _BY2,
              "The Ffestiniog Railway’s double engine Merddin Emrys, built in 1879, climbs past Minffordd in 1961, beside a long rake of the little slate wagons",
              "Injan ddwbl Rheilffordd Ffestiniog, Merddin Emrys, a adeiladwyd yn 1879, yn dringo heibio i Finffordd yn 1961, wrth ymyl rhes hir o’r wagenni llechi bach", 2256, 3344),
    "porthmadog": _f("Portmadoc.jpeg", "J. Newman & Co., National Library of Wales", _PD,
                     "Porthmadog harbour about 1870: slates stacked on the quays and sailing ships waiting to carry them to the world",
                     "Harbwr Porthmadog tua 1870: llechi wedi’u pentyrru ar y cei a llongau hwylio’n aros i’w cludo i’r byd", 900, 702),
    "llechwedd": _f("Copy of an old photograph of Llechwedd Quarry, Blaenau Ffestiniog (1570249).jpg", "Geoff Charles, National Library of Wales", _SA4,
                    "The Llechwedd quarry at Blaenau Ffestiniog in its working days: the slate mills, the tramways and the tips below the mountain, from an old photograph copied by Geoff Charles in 1976",
                    "Chwarel Llechwedd, Blaenau Ffestiniog, yn ei hanterth: y melinau llechi, y tramffyrdd a’r tomenni dan y mynydd, o hen ffotograff a gopïwyd gan Geoff Charles yn 1976", 1828, 1200),
    "splitting": _f("Life at y Caban at Oakley Quarry, Blaenau Ffestiniog (1586896).jpg", "Geoff Charles, National Library of Wales", _SA4,
                    "A quarryman at Blaenau Ffestiniog sits among stacks of new slates, trimming each one to size with his long knife: a printed photograph copied by Geoff Charles for his series on life in the caban at the Oakeley quarry, May 1974",
                    "Chwarelwr ym Mlaenau Ffestiniog yn eistedd ymysg pentyrrau o lechi newydd, yn naddu pob un i’w maint â’i gyllell hir: ffotograff printiedig a gopïwyd gan Geoff Charles i’w gyfres ar fywyd y caban yn chwarel yr Oakeley, Mai 1974", 1828, 1200),
    "caban": _f("Life at y Caban at Oakley Quarry, Blaenau Ffestiniog (1586839).jpg", "Geoff Charles, National Library of Wales", _SA4,
                "Dinner time in an underground caban at Blaenau Ffestiniog: quarrymen in their helmets sit at the long tables with their mugs and a kettle, a printed photograph copied by Geoff Charles at the Oakeley quarry, May 1974",
                "Awr ginio mewn caban dan ddaear ym Mlaenau Ffestiniog: chwarelwyr yn eu helmedau wrth y byrddau hir gyda’u mygiau a thegell, ffotograff printiedig a gopïwyd gan Geoff Charles yn chwarel yr Oakeley, Mai 1974", 1828, 1200),
    "dinorwig": _f("A World heritage Site in Wales - Chwarel Llanberis Quarry (sometimes 'Dinorwic Quarry'); Awyrlun Mehefin 2023 - aerial view June 2023 16.jpg",
                   "Llywelyn2000", _SA4,
                   "Dinorwig from the air in June 2023: the galleries, inclines and tips of the quarry above Llanberis, now part of the World Heritage Site",
                   "Dinorwig o’r awyr ym Mehefin 2023: ponciau, incleins a thomenni’r chwarel uwchben Llanberis, rhan o Safle Treftadaeth y Byd bellach", 3840, 2160),
}

STORY = dict(id="slate-roofing-the-world", era="industrial", art="terrace", mins=20, figs=FIGS,
  people=["w-j-parry", "arafon", "richard-pennant", "george-douglas-pennant", "kate-roberts", "t-rowland-hughes", "caradog-prichard"],
  places=["dinorwig", "penrhyn-quarry", "llechwedd", "penrhyn"],
  events=["Penrhyn quarry opens at Caebraichycafn", "The slate tax abolished", "The Ffestiniog Railway opens",
          "The quarrymen’s union is founded", "Welsh slate at its peak", "The Penrhyn lockout", "Dinorwig quarry closes",
          "The slate museum opens at Llanberis", "The slate landscape, World Heritage"],
  links=[("story-penrhyn-dispute.html", "Slate, solidarity and survival: reading the Penrhyn dispute", "Llechi, undod a goroesi: darllen anghydfod y Penrhyn"),
         ("person-w-j-parry.html", "William John Parry of Coetmor", "William John Parry, Coetmor"),
         ("person-arafon.html", "William Hugh Williams, Arafon", "William Hugh Williams, Arafon"),
         ("person-richard-pennant.html", "Richard Pennant, first Lord Penrhyn", "Richard Pennant, Arglwydd Penrhyn cyntaf"),
         ("person-george-douglas-pennant.html", "George Sholto Douglas-Pennant, second Lord Penrhyn", "George Sholto Douglas-Pennant, ail Arglwydd Penrhyn"),
         ("town-bethesda.html", "Bethesda", "Bethesda"),
         ("place-dinorwig.html", "The Slate Landscape", "Tirwedd Llechi"),
         ("story-industry.html", "How Wales moved the world: the industrial revolution", "Sut y symudodd Cymru’r byd: y chwyldro diwydiannol"),
         ("era-industrial.html", "The Industrial Age", "Yr Oes Ddiwydiannol")],
  en="How Welsh Slate Roofed the World – and Why Bethesda Walked Out for Three Years",
  cy="Sut y Toeodd Llechi Cymru’r Byd – a Pham y Cerddodd Bethesda Allan am Dair Blynedd",
  sumEn="The flagship story of Welsh slate: the ancient rock of Eryri, the galleries and railways that carried it to the sea, the ships that took it to the roofs of the world, the bargain and the caban that made the quarrymen craftsmen and scholars, their union, and the three years when Bethesda stood out for the right to speak for itself.",
  sumCy="Prif stori llechi Cymru: hen graig Eryri, y ponciau a’r rheilffyrdd a’i cludodd i’r môr, y llongau a aeth â hi i doeau’r byd, y fargen a’r caban a wnaeth y chwarelwyr yn grefftwyr ac yn ysgolheigion, eu hundeb, a’r tair blynedd pan safodd Bethesda dros yr hawl i siarad drosti ei hun.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- the people (people2.py adds PEOPLE; their fuller pages
# are in src/person_long_industrial_h.py, their pictures in PERSON_PHOTOS_MORE in src/photos2.py)
from people2a import P as _P
PEOPLE = [
 _P("richard-pennant", "industrial", "1737–1808", "Richard Pennant, first Lord Penrhyn", "Richard Pennant, Arglwydd Penrhyn cyntaf", "Opener of the Penrhyn quarry", "Agorwr chwarel y Penrhyn", "Richard_Pennant,_1st_Baron_Penrhyn", "enterprise",
    "The owner of the Penrhyn estate who took the slate quarries into his own hands in 1782, opened the great quarry above Bethesda, and built the railway and harbour that carried its slate to the world.",
    "Perchennog ystad y Penrhyn a gymerodd y chwareli llechi i’w ddwylo ei hun yn 1782, a agorodd y chwarel fawr uwchben Bethesda, ac a gododd y rheilffordd a’r porthladd a gludodd ei llechi i’r byd.",
    ["Richard Pennant came of a Liverpool merchant family with lands in Jamaica, and through his marriage in 1765 and a purchase in 1785 he came to own the whole Penrhyn estate near Bangor. In 1782 he opened a new quarry at Caebraichycafn, the Penrhyn quarry.",
     "He laid a tramway to the sea in 1798, replaced by the Penrhyn Quarry Railway in 1801, and built Port Penrhyn. He was the absentee owner of sugar plantations in Jamaica worked by enslaved Africans. He died in 1808."],
    ["Daeth Richard Pennant o deulu o fasnachwyr yn Lerpwl a chanddynt diroedd yn Jamaica, a thrwy ei briodas yn 1765 a phryniant yn 1785 daeth yn berchen ar ystad gyfan y Penrhyn ger Bangor. Yn 1782 agorodd chwarel newydd yng Nghaebraichycafn, chwarel y Penrhyn.",
     "Gosododd dramffordd i’r môr yn 1798, a Rheilffordd Chwarel y Penrhyn yn ei lle yn 1801, a chododd Borth Penrhyn. Roedd yn berchennog absennol ar blanhigfeydd siwgr yn Jamaica a weithid gan Affricanwyr caeth. Bu farw yn 1808."]),
 _P("george-douglas-pennant", "industrial", "1836–1907", "George Sholto Douglas-Pennant, second Lord Penrhyn", "George Sholto Douglas-Pennant, ail Arglwydd Penrhyn", "Owner of the Penrhyn quarry in the Great Strike", "Perchennog chwarel y Penrhyn adeg y Streic Fawr", "George_Douglas-Pennant,_2nd_Baron_Penrhyn", "enterprise",
    "The owner of the Penrhyn quarry, then the largest slate quarry in the world, through the stoppage of 1896–97 and the Great Strike at Bethesda of 1900–1903.",
    "Perchennog chwarel y Penrhyn, chwarel lechi fwyaf y byd bryd hynny, drwy’r anghydfod yn 1896–97 a Streic Fawr Bethesda yn 1900–1903.",
    ["George Sholto Douglas-Pennant was born in 1836 and was member of Parliament for Caernarfonshire in 1866–68 and 1874–80. He was given full charge of the Penrhyn quarry in 1885 and became the second Lord Penrhyn in 1886.",
     "He would deal with his quarrymen only one by one, not through their union, and the quarry was shut by the long disputes of 1896–97 and 1900–1903. He died in London in 1907."],
    ["Ganed George Sholto Douglas-Pennant yn 1836 a bu’n aelod seneddol dros Sir Gaernarfon yn 1866–68 ac 1874–80. Cafodd awdurdod llawn dros chwarel y Penrhyn yn 1885 a daeth yn ail Arglwydd Penrhyn yn 1886.",
     "Mynnai ymdrin â’i chwarelwyr un wrth un yn unig, nid drwy eu hundeb, a chaewyd y chwarel gan anghydfodau hir 1896–97 a 1900–1903. Bu farw yn Llundain yn 1907."]),
 _P("arafon", "industrial", "1848–1917", "William Hugh Williams (Arafon)", "William Hugh Williams (Arafon)", "Leader of the Penrhyn quarrymen", "Arweinydd chwarelwyr y Penrhyn", "", "politics",
    "The quarrymen’s leader from Mynydd Llandygái who led the Penrhyn men in the stoppage of 1896 and stood beside them as their adviser through the Great Strike of 1900–1903.",
    "Arweinydd y chwarelwyr o Fynydd Llandygái a arweiniodd ddynion y Penrhyn yn anghydfod 1896 ac a safodd wrth eu hochr yn gynghorwr drwy Streic Fawr 1900–1903.",
    ["William Hugh Williams, known by his bardic name Arafon, was born at Mynydd Llandygái on 8 August 1848. He led the strikers at the Penrhyn quarry in 1896 and was the quarrymen’s unofficial adviser in the Great Strike of 1900–1903.",
     "He became financial secretary of the North Wales Quarrymen’s Union. The Dictionary of Welsh Biography calls him ‘a cultured man and a sane leader’. He died at Mynydd Llandygái on 24 November 1917."],
    ["Ganed William Hugh Williams, a adwaenid wrth ei enw barddol Arafon, ym Mynydd Llandygái ar 8 Awst 1848. Arweiniodd y streicwyr yn chwarel y Penrhyn yn 1896 a bu’n gynghorwr answyddogol i’r chwarelwyr yn Streic Fawr 1900–1903.",
     "Daeth yn ysgrifennydd ariannol Undeb Chwarelwyr Gogledd Cymru. Mae’r Bywgraffiadur yn ei gofio fel gŵr diwylliedig ac arweinydd call. Bu farw ym Mynydd Llandygái ar 24 Tachwedd 1917."]),
]

# ---------------------------------------------------------------- the map (places3.py adds these with its P())
# (id, en, cy, era, lat, lon, year, ill, wiki, dEn, dCy). The Penrhyn quarry's position is the one in Ifan's plan and on
# the Welsh Wikipedia; Llechwedd's is the quarry on the A470 just north of Blaenau, close, not exact.
PLACES = [
 ("penrhyn-quarry", "Penrhyn Quarry, Bethesda", "Chwarel y Penrhyn, Bethesda", "industrial", 53.167, -4.067, "1782", "slate", "Penrhyn_Quarry",
  "The great slate quarry above Bethesda, opened in 1782 and by 1900 the largest in the world, nearly a mile long and 1,200 feet deep. Its men stood out for three years in the Great Strike of 1900 to 1903, and it still makes slate today.",
  "Y chwarel lechi fawr uwchben Bethesda, a agorwyd yn 1782 ac erbyn 1900 y fwyaf yn y byd, bron i filltir o hyd a 1,200 troedfedd o ddyfnder. Safodd ei dynion allan am dair blynedd yn Streic Fawr 1900 i 1903, ac mae’n dal i gynhyrchu llechi heddiw."),
 ("llechwedd", "Llechwedd, Blaenau Ffestiniog", "Llechwedd, Blaenau Ffestiniog", "industrial", 53.004, -3.937, "1846", "slate", "Llechwedd_quarry",
  "The slate mine where John Whitehead Greaves struck the Old Vein in 1846–47. Its slate went down the Ffestiniog Railway to Porthmadog, and today you can go down into its caverns to see how Ffestiniog slate was won from the dark.",
  "Y gloddfa lechi lle trawodd John Whitehead Greaves ar yr Hen Wythïen yn 1846–47. Aeth ei llechi i lawr Rheilffordd Ffestiniog i Borthmadog, a heddiw gallwch fynd i lawr i’w cheudyllau i weld sut yr enillwyd llechi Ffestiniog o’r tywyllwch."),
]

# ---------------------------------------------------------------- the timeline (data.py adds EVENTS; the fuller pages are
# in src/event_long_industrial_d.py). (age, year, circa, end year, "MM-DD", title EN, title CY, short EN, short CY,
# key, place, Wikipedia title). Only dates the sources give are used; Dinorwig's closing day in July 1969 is not.
EVENTS = [
 ("industrial", 1782, 0, 0, "", "Penrhyn quarry opens at Caebraichycafn", "Agor chwarel y Penrhyn yng Nghaebraichycafn",
  "Richard Pennant takes the slate quarries of his estate into his own hands and opens a new quarry above the future Bethesda, soon the largest in the world.",
  "Mae Richard Pennant yn cymryd chwareli llechi ei ystad i’w ddwylo ei hun ac yn agor chwarel newydd uwchben y Fethesda a fyddai, a hi’n fuan y fwyaf yn y byd.",
  0, "penrhyn-quarry", "Penrhyn_Quarry"),
 ("industrial", 1831, 0, 0, "", "The slate tax abolished", "Diddymu’r dreth ar lechi",
  "The tax of 1794 on slate carried by sea is abolished, and the Welsh slate industry leaps forward.",
  "Diddymir treth 1794 ar lechi a gludid ar y môr, ac mae diwydiant llechi Cymru’n llamu ymlaen.",
  0, "dinorwig", "Slate_industry_in_Wales"),
 ("industrial", 1836, 0, 0, "04-20", "The Ffestiniog Railway opens", "Agor Rheilffordd Ffestiniog",
  "The slate railway from Blaenau Ffestiniog to Porthmadog opens. Loaded wagons travel downhill by gravity on much of the route, with two inclines carrying the line over the Moelwyn ridge.",
  "Mae’r rheilffordd lechi o Flaenau Ffestiniog i Borthmadog yn agor. Mae’r wagenni llwythog yn rhedeg i lawr drwy ddisgyrchiant ar ran helaeth o’r daith, a dau inclein yn cario’r lein dros esgair y Moelwyn.",
  0, "llechwedd", "Ffestiniog_Railway"),
 ("industrial", 1874, 0, 0, "04-27", "The quarrymen’s union is founded", "Sefydlu undeb y chwarelwyr",
  "At the Queen’s Hotel in Caernarfon the quarrymen found Undeb Chwarelwyr Gogledd Cymru, the North Wales Quarrymen’s Union.",
  "Yng Ngwesty’r Queen’s yng Nghaernarfon mae’r chwarelwyr yn sefydlu Undeb Chwarelwyr Gogledd Cymru.",
  0, "dinorwig", "North_Wales_Quarrymen's_Union"),
 ("industrial", 1898, 0, 0, "", "Welsh slate at its peak", "Llechi Cymru ar eu hanterth",
  "Some 17,000 men make about half a million tons of slate this year, the highest output the industry ever recorded.",
  "Mae tua 17,000 o ddynion yn cynhyrchu tua hanner miliwn tunnell o lechi eleni, y cynnyrch uchaf a gofnodwyd erioed yn y diwydiant.",
  0, "penrhyn-quarry", "Slate_industry_in_Wales"),
 ("modern", 1969, 0, 0, "", "Dinorwig quarry closes", "Cau chwarel Dinorwig",
  "Dinorwig Quarry above Llanberis closes on 22 August 1969. Its last 350 workers lose their jobs.",
  "Mae’r chwarel fawr uwchben Llanberis yn cau ar 22 Awst 1969, ac mae 350 o chwarelwyr yn colli eu gwaith.",
  0, "dinorwig", "Dinorwic_Quarry"),
 ("modern", 1972, 0, 0, "05-25", "The slate museum opens at Llanberis", "Agor yr amgueddfa lechi yn Llanberis",
  "The Victorian workshops of Dinorwig at Gilfach Ddu open as a museum, its craftsmen showing the skills of the quarry.",
  "Mae gweithdai Fictoraidd Dinorwig yng Ngilfach Ddu yn agor yn amgueddfa, a’i chrefftwyr yn dangos sgiliau’r chwarel.",
  0, "dinorwig", "National_Slate_Museum"),
]


# ---------------------------------------------------------------- reading list
LINDSAY_SLATE = (_B, "Jean Lindsay", "A History of the North Wales Slate Industry", "David & Charles, 1974",
                 "The whole industry, from the first quarries to the decline, quarry by quarry.",
                 "Y diwydiant cyfan, o’r chwareli cyntaf i’r dirywiad, chwarel wrth chwarel.")
GWYN_SLATE = (_B, "David Gwyn", "Welsh Slate: Archaeology and History of an Industry", "Royal Commission on the Ancient and Historical Monuments of Wales, 2015",
              "The quarries, mills, railways and villages as they survive in the landscape, richly illustrated.",
              "Y chwareli, y melinau, y rheilffyrdd a’r pentrefi fel y maent wedi goroesi yn y dirwedd, gyda llu o luniau.")
LINDSAY_STRIKE = (_B, "Jean Lindsay", "The Great Strike: A History of the Penrhyn Quarry Dispute of 1900–1903", "David and Charles, 1987",
                  "The whole dispute, month by month.", "Yr anghydfod cyfan, fis wrth fis.")
PARRY_CHWARELI = (_O, "W. J. Parry", "Chwareli a Chwarelwyr", "Caernarfon, 1896",
                  "The quarries and the quarrymen, written in Welsh by the union’s first secretary.",
                  "Y chwareli a’r chwarelwyr, yn Gymraeg gan ysgrifennydd cyntaf yr undeb.")
REFS = {
 "slate-roofing-the-world": dict(dwb=["w-j-parry", "arafon", "kate-roberts", "t-rowland-hughes"], items=[
   QUARRY, LINDSAY_SLATE, GWYN_SLATE, LINDSAY_STRIKE, PARRY_CHWARELI,
   (_B, "Kate Roberts", "Traed mewn Cyffion", "Gwasg Aberystwyth, 1936",
    "A quarrying family of Rhosgadfan between 1880 and 1914, by a quarryman’s daughter.",
    "Teulu chwarelyddol yn Rhosgadfan rhwng 1880 a 1914, gan ferch i chwarelwr."),
   JOHN_DAVIES,
   (_W, "UNESCO World Heritage Centre", "The Slate Landscape of Northwest Wales", "whc.unesco.org",
    "Why the slate landscape was inscribed in 2021, and its six parts.",
    "Pam yr arysgrifiwyd tirwedd y llechi yn 2021, a’i chwe rhan.",
    "https://whc.unesco.org/en/list/1633/"),
   (_W, "Amgueddfa Cymru", "National Slate Museum", "museum.wales",
    "The museum in the Dinorwig workshops at Llanberis; check here before visiting.",
    "Yr amgueddfa yng ngweithdai Dinorwig yn Llanberis; gwiriwch yma cyn ymweld.",
    "https://museum.wales/slate/"),
   (_W, "Llechi Cymru", "The caban", "llechi.cymru",
    "The World Heritage Site’s own pages on the quarrymen’s cabin and what went on there.",
    "Tudalennau Safle Treftadaeth y Byd ei hun ar gaban y chwarelwyr a’r hyn a ddigwyddai yno.",
    "https://www.llechi.cymru/node/228"),
   (_W, "National Library of Wales", "Geoff Charles photographic collection", "library.wales",
    "Thousands of photographs of Welsh life, among them the quarrymen of Dinorwig, Penrhyn and Blaenau.",
    "Miloedd o ffotograffau o fywyd Cymru, yn eu plith chwarelwyr Dinorwig, y Penrhyn a Blaenau.",
    "https://www.library.wales/discover-learn/digital-exhibitions/photographs/geoff-charles"),
 ]),
}


# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)
_WP = "https://en.wikipedia.org/wiki/"


def _wp(key, title, slug, en, cy):
    return key, dict(short=("Wikipedia", "Wikipedia"), t=title, by=("Wikipedia", "Wikipedia"), note=(en, cy), url=_WP + slug, lang="en")


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _wp("sl-wiki-early", "Slate industry in Wales: early history and expansion", "Slate_industry_in_Wales",
        "Slate used at Segontium from the Roman period, from Cilgwyn some five miles away; Cilgwyn worked from the 12th century; 1413 rent-roll of Gwilym ap Gruffudd (5,000 slates at 10d); Guto’r Glyn’s poem; exports from Beaumaris and Caernarfon to Ireland in the 1500s; 415,000 slates to Dublin in 1713; the Duchesses, Countesses, Ladies, Doubles and Singles named 1730–40; Methusalem Jones and Diffwys in the 1760s; Pennant’s new quarry of 1782, 500 men and 15,000 tons by 1792, Greenfield’s galleries of 1799; the Dinorwig lease of 1787 and Assheton Smith’s management from 1809; 26,000 of 45,000 tons in 1793; the 20 per cent duty of July 1794 on coastwise slate, abolished in 1831; tramways and railways to Port Penrhyn (1801), Y Felinheli (1824) and Caernarfon (1828); the Ffestiniog Railway worked by gravity with dandy wagons; Hamburg after the fire of 1842; 350,000 tons by the late 1860s, 450,000 by the late 1870s, 92 per cent of United Kingdom output in 1882; the Old Vein at Llechwedd in 1846; Ffestiniog parish 732 people in 1801 and 11,274 in 1881; De Winton’s workshop and wheel of 1870.",
        "Defnyddiwyd llechi yn Segontium o’r cyfnod Rhufeinig, o Gilgwyn tua phum milltir i ffwrdd; gweithid Cilgwyn o’r 12fed ganrif; rhestr rent Gwilym ap Gruffudd 1413 (5,000 o lechi am 10c); cerdd Guto’r Glyn; allforio o Fiwmares a Chaernarfon i Iwerddon yn yr 1500au; 415,000 o lechi i Ddulyn yn 1713; enwi’r Duchesses, Countesses, Ladies, Doubles a Singles 1730–40; Methusalem Jones a’r Diffwys yn yr 1760au; chwarel newydd Pennant 1782, 500 o ddynion a 15,000 tunnell erbyn 1792, ponciau Greenfield 1799; prydles Dinorwig 1787 a rheolaeth Assheton Smith o 1809; 26,000 o 45,000 tunnell yn 1793; treth 20 y cant Gorffennaf 1794 ar lechi ar hyd yr arfordir, a ddiddymwyd yn 1831; tramffyrdd a rheilffyrdd i Borth Penrhyn (1801), Y Felinheli (1824) a Chaernarfon (1828); Rheilffordd Ffestiniog yn rhedeg drwy ddisgyrchiant gyda wagenni’r ceffylau; Hamburg wedi tân 1842; 350,000 tunnell erbyn diwedd yr 1860au, 450,000 erbyn diwedd yr 1870au, 92 y cant o gynnyrch y Deyrnas Unedig yn 1882; yr Hen Wythïen yn Llechwedd yn 1846; plwyf Ffestiniog 732 o bobl yn 1801 ac 11,274 yn 1881; gweithdy ac olwyn De Winton 1870."),
    _wp("sl-wiki-workers", "Slate industry in Wales: workers", "Slate_industry_in_Wales",
        "Bargain gangs of three to eight men, typically two rockmen, a splitter and a dresser, with the rybelwr learning the trade; the bargain let by the setting steward on the first Monday of the month with ‘poundage’ paid on each pound’s worth of slate made, higher for poor rock; the men bought their own tools and drew a weekly advance until the ‘big pay’; the system let them regard themselves as independent contractors; grievances over bargains, holidays and days off; the North Wales Quarrymen’s Union founded in April 1874 after meetings of the Dinorwig men; victories at Dinorwig and Penrhyn that year; 8,368 members by May 1878.",
        "Gangiau bargen o dri i wyth dyn, fel arfer dau greigiwr, holltwr a naddwr, gyda’r rybelwr yn dysgu’r grefft; y fargen yn cael ei gosod gan y stiward gosod ar y Llun cyntaf o’r mis gyda ‘phwndej’ am bob punt o werth o lechi a wnaed, yn uwch am graig wael; prynai’r dynion eu hoffer eu hunain a chael tâl ymlaen bob wythnos hyd y ‘cyflog mawr’; y drefn yn gadael iddynt ystyried eu hunain yn gontractwyr annibynnol; cwynion am fargeinion, gwyliau a dyddiau rhydd; sefydlu Undeb Chwarelwyr Gogledd Cymru yn Ebrill 1874 wedi cyfarfodydd dynion Dinorwig; buddugoliaethau yn Ninorwig a’r Penrhyn y flwyddyn honno; 8,368 o aelodau erbyn Mai 1878."),
    _wp("sl-wiki-culture", "Slate industry in Wales: the quarrying communities", "Slate_industry_in_Wales",
        "A Welsh-speaking industry, its men drawn almost wholly from the surrounding countryside; the caban as a place of debate, recitation and competition, its proceedings often minuted, some published in Y Caban; the Llechwedd caban minutes of 1908–10 on disestablishment and tariff reform; eisteddfodau and quarry bands, the Oakeley band among the best known; Burn’s count of some fifty quarrymen in the Dictionary of Welsh Biography; Y Chwarelwr (1935), the first film in Welsh.",
        "Diwydiant Cymraeg ei iaith, a’i ddynion bron i gyd o’r wlad o gwmpas; y caban yn fan dadlau, adrodd a chystadlu, a’i drafodion yn aml mewn cofnodion, rhai wedi’u cyhoeddi yn Y Caban; cofnodion caban Llechwedd 1908–10 ar ddatgysylltu a diwygio tollau; eisteddfodau a bandiau chwarel, band yr Oakeley ymysg yr enwocaf; cyfrif Burn o ryw hanner cant o chwarelwyr yn y Bywgraffiadur; Y Chwarelwr (1935), y ffilm gyntaf yn Gymraeg."),
    _wp("sl-wiki-decline", "Slate industry in Wales: labour disputes and decline", "Slate_industry_in_Wales",
        "Penrhyn and Dinorwig the two largest slate quarries in the world; owners and managers English-speaking, Anglican and Conservative, the men Welsh-speaking, Nonconformist and Liberal, with interpreters often needed; Lord Penrhyn’s abolition of the men’s committee and the appointment of E. A. Young; the suspension of 57 committee members and 17 others in September 1896 and the eleven-month stoppage ended in August 1897; the dispute of 1900–1903 over union collections, contracting and dismissals; French slate imports up from 40,000 tons in 1898 to 105,000 in 1902; tiles, foreign tariffs and the building slump after 1903; eight Ffestiniog quarries closed 1908–13; the war cut off the German market; quarrying a non-essential industry in 1917; 7,589 men in 1939 and 3,520 in 1945; the death rate underground higher than in coal mines (1893 inquiry); silicosis.",
        "Y Penrhyn a Dinorwig y ddwy chwarel lechi fwyaf yn y byd; perchnogion a rheolwyr Saesneg eu hiaith, Anglicanaidd a Cheidwadol, y dynion yn Gymraeg, yn Anghydffurfwyr ac yn Rhyddfrydwyr, gyda chyfieithwyr yn aml yn angenrheidiol; diddymu pwyllgor y dynion gan yr Arglwydd Penrhyn a phenodi E. A. Young; atal 57 o aelodau’r pwyllgor ac 17 arall ym Medi 1896 a’r anghydfod un mis ar ddeg a ddaeth i ben yn Awst 1897; anghydfod 1900–1903 ar gasglu’r undeb, contractio a diswyddo; mewnforion llechi Ffrainc o 40,000 tunnell yn 1898 i 105,000 yn 1902; teils, tollau tramor a’r cwymp mewn adeiladu wedi 1903; cau wyth chwarel yn Ffestiniog 1908–13; y rhyfel yn torri’r farchnad Almaenig; chwarela’n ddiwydiant dianghenraid yn 1917; 7,589 o ddynion yn 1939 a 3,520 yn 1945; y gyfradd marwolaeth dan ddaear yn uwch nag mewn pyllau glo (ymchwiliad 1893); silicosis."),
    _wp("sl-wiki-endgame", "Slate industry in Wales: since 1945", "Slate_industry_in_Wales",
        "Dinorwig closed in 1969; silicosis recognised for compensation in 1979; Penrhyn still working and in 1995 producing almost half of United Kingdom slate output; the National Slate Museum in the Dinorwig workshops; the Slate Landscape of Northwest Wales inscribed as a World Heritage Site in July 2021, in six parts; Welsh slate on the Senedd and in the bands of the Wales Millennium Centre, from Penrhyn, Cwt-y-Bugail, Nantlle, Llechwedd and Corris.",
        "Caeodd Dinorwig yn 1969; cydnabod silicosis ar gyfer iawndal yn 1979; y Penrhyn yn dal i weithio ac yn 1995 yn cynhyrchu bron i hanner llechi’r Deyrnas Unedig; Amgueddfa Lechi Cymru yng ngweithdai Dinorwig; arysgrifio Tirwedd Llechi Gogledd-orllewin Cymru yn Safle Treftadaeth y Byd yng Ngorffennaf 2021, mewn chwe rhan; llechi Cymru ar y Senedd ac ym mandiau Canolfan Mileniwm Cymru, o’r Penrhyn, Cwt-y-Bugail, Nantlle, Llechwedd a Chorris."),
    _wp("sl-wiki-dinorwic", "Dinorwic Quarry", "Dinorwic_Quarry",
        "The second largest slate quarry in the world after Penrhyn, employing more than 3,000 men at its height; galleries in two great sections joined by inclines; the Padarn Railway to Y Felinheli; closed in July 1969 with the loss of some 300 jobs; the Gilfach Ddu workshops became the National Slate Museum.",
        "Yr ail chwarel lechi fwyaf yn y byd wedi’r Penrhyn, yn cyflogi dros 3,000 o ddynion yn ei hanterth; ponciau mewn dwy ran fawr wedi’u cysylltu gan incleins; Rheilffordd Padarn i’r Felinheli; caeodd yng Ngorffennaf 1969 a chollwyd tua 300 o swyddi; daeth gweithdai Gilfach Ddu yn Amgueddfa Lechi Cymru."),
    _wp("sl-wiki-ffr", "Ffestiniog Railway", "Ffestiniog_Railway",
        "Authorised by Act of Parliament in 1832 and opened on 20 April 1836 from the quarries of Blaenau Ffestiniog to the harbour at Porthmadog, about 13½ miles; graded so that loaded slate trains ran down by gravity, with horses riding down in dandy wagons to haul the empties back; steam from 1863; Fairlie’s double engines.",
        "Awdurdodwyd gan Ddeddf Seneddol yn 1832 ac agorwyd ar 20 Ebrill 1836 o chwareli Blaenau Ffestiniog i harbwr Porthmadog, tua 13½ milltir; graddiant a adawai i drenau llechi llwythog redeg i lawr drwy ddisgyrchiant, gyda’r ceffylau’n teithio i lawr mewn wagenni ‘dandy’ i dynnu’r rhai gwag yn ôl; stêm o 1863; injans dwbl Fairlie."),
    _wp("sl-wiki-blaenau", "Blaenau Ffestiniog", "Blaenau_Ffestiniog",
        "The slate town at the head of the Ffestiniog valley, where the slate lies deep and was mined underground; it grew from a few farms into the second largest town in north Wales; the quarries of Diffwys, Llechwedd and Oakeley; the slump after 1903 and the closures of the twentieth century.",
        "Y dref lechi ym mhen dyffryn Ffestiniog, lle gorwedd y llechi’n ddwfn ac y’u cloddiwyd dan ddaear; tyfodd o ychydig o ffermydd yn ail dref fwyaf gogledd Cymru; chwareli’r Diffwys, Llechwedd a’r Oakeley; y dirwasgiad wedi 1903 a’r cau yn yr ugeinfed ganrif."),
    _wp("sl-wiki-porthmadog", "Porthmadog", "Porthmadog",
        "Grew around the harbour built after W. A. Madocks’s Cob; the slate port of the Ffestiniog quarries; its yards built 201 ships between 1836 and 1880, and in 1873 it shipped 116,000 tons of slate.",
        "Tyfodd o gwmpas yr harbwr a godwyd wedi Cob W. A. Madocks; porthladd llechi chwareli Ffestiniog; adeiladodd ei iardiau 201 o longau rhwng 1836 a 1880, ac yn 1873 allforiodd 116,000 tunnell o lechi."),
    _wp("sl-wiki-bethesda", "Bethesda, Gwynedd", "Bethesda,_Gwynedd",
        "The town grew up around the Penrhyn quarry, opened in 1782; it took its name from Bethesda chapel, built in 1820; the centre of the Great Strike of 1900–1903.",
        "Tyfodd y dref o gwmpas chwarel y Penrhyn, a agorwyd yn 1782; cafodd ei henw o gapel Bethesda, a godwyd yn 1820; canolfan Streic Fawr 1900–1903."),
    _wp("sl-wiki-castle", "Penrhyn Castle", "Penrhyn_Castle",
        "The neo-Norman castle built for the Pennants between about 1820 and 1837, now the National Trust’s; Richard Pennant’s Jamaican plantations and the enslaved people who worked them; the exhibitions that now tell the story of the plantations and of the quarry beside that of the family.",
        "Y castell neo-Normanaidd a godwyd i’r Pennantiaid rhwng tua 1820 a 1837, eiddo’r Ymddiriedolaeth Genedlaethol bellach; planhigfeydd Jamaica Richard Pennant a’r bobl gaeth a’u gweithiai; yr arddangosfeydd sy’n adrodd hanes y planhigfeydd a’r chwarel ochr yn ochr â hanes y teulu."),
    _wp("sl-wiki-museum", "National Slate Museum", "National_Slate_Museum",
        "Opened on 25 May 1972 in the Gilfach Ddu workshops of the Dinorwig quarry at Llanberis, part of Amgueddfa Cymru; the De Winton water-wheel, 50 ft 5 in across, the largest working water-wheel in mainland Britain; quarrymen’s houses from Tanygrisiau rebuilt on the site; the Vivian incline.",
        "Agorwyd ar 25 Mai 1972 yng ngweithdai Gilfach Ddu chwarel Dinorwig yn Llanberis, yn rhan o Amgueddfa Cymru; olwyn ddŵr De Winton, 50 troedfedd 5 modfedd ar ei thraws, yr olwyn ddŵr weithredol fwyaf ar dir mawr Prydain; tai chwarelwyr o Danygrisiau wedi’u hailgodi ar y safle; inclên Vivian."),
    _wp("sl-wiki-bangor", "Bangor University: origins", "Bangor_University",
        "The University College of North Wales opened on 18 October 1884 in the old Penrhyn Arms hotel; quarrymen of the Penrhyn and other quarries subscribed more than £1,200, and some 3,000 quarrymen marched in the opening procession.",
        "Agorodd Coleg Prifysgol Gogledd Cymru ar 18 Hydref 1884 yn hen westy’r Penrhyn Arms; cyfrannodd chwarelwyr y Penrhyn a chwareli eraill dros £1,200, a gorymdeithiodd tua 3,000 o chwarelwyr yn y seremoni agor."),
    _wp("sl-wiki-nwqu", "North Wales Quarrymen’s Union", "North_Wales_Quarrymen%27s_Union",
        "Founded in 1874; general secretaries W. J. Parry (1874), W. J. Williams (1876), J. E. Williams (1897) and William H. Williams (1898); affiliated to the Transport and General Workers’ Union in 1923 but kept a separate identity until 1960.",
        "Sefydlwyd yn 1874; ysgrifenyddion cyffredinol W. J. Parry (1874), W. J. Williams (1876), J. E. Williams (1897) a William H. Williams (1898); ymgysylltodd ag Undeb y Gweithwyr Cludiant a Chyffredinol yn 1923 ond cadwodd ei hunaniaeth ei hun hyd 1960."),
    _wp("sl-wiki-richard-pennant", "Richard Pennant, 1st Baron Penrhyn", "Richard_Pennant,_1st_Baron_Penrhyn",
        "Born 1737, died 21 January 1808; MP for Petersfield and Liverpool between 1761 and 1790; an Irish peerage as Baron Penrhyn in 1783; owner of the Penrhyn estate, half through his wife Ann Susannah Warburton; absentee owner of six sugar plantations in Jamaica worked by over six hundred enslaved Africans, whose wealth he put into roads, docks and the Penrhyn quarry; in Parliament he opposed the abolition of the slave trade; his estates passed to George Hay Dawkins, later Dawkins-Pennant.",
        "Ganed 1737, bu farw 21 Ionawr 1808; AS dros Petersfield a Lerpwl rhwng 1761 a 1790; arglwyddiaeth Wyddelig yn Farwn Penrhyn yn 1783; perchennog ystad y Penrhyn, hanner drwy ei wraig Ann Susannah Warburton; perchennog absennol ar chwe phlanhigfa siwgr yn Jamaica a weithid gan dros chwe chant o Affricanwyr caeth, a rhoddodd eu cyfoeth mewn ffyrdd, dociau a chwarel y Penrhyn; yn y Senedd gwrthwynebodd ddileu’r fasnach gaethweision; aeth ei ystadau i George Hay Dawkins, Dawkins-Pennant wedyn."),
    _wp("sl-wiki-lordpenrhyn2", "George Douglas-Pennant, 2nd Baron Penrhyn", "George_Douglas-Pennant,_2nd_Baron_Penrhyn",
        "Born 30 September 1836 at Linton Spring, Yorkshire, died 10 March 1907 in London; educated at Eton and Christ Church; Conservative MP for Caernarvonshire 1866–68 and 1874–80; given full power over the quarry administration in 1885 and set aside the workmen’s committee; succeeded his father in 1886; the stoppages of 1896–97 and 1900–1903; won £500 libel damages against W. J. Parry in 1903; a county councillor for Llandygái.",
        "Ganed 30 Medi 1836 yn Linton Spring, Swydd Efrog, bu farw 10 Mawrth 1907 yn Llundain; addysg yn Eton a Christ Church; AS Ceidwadol dros Sir Gaernarfon 1866–68 ac 1874–80; cafodd awdurdod llawn dros weinyddu’r chwarel yn 1885 a rhoi pwyllgor y gweithwyr o’r neilltu; olynodd ei dad yn 1886; anghydfodau 1896–97 a 1900–1903; enillodd £500 o iawndal enllib gan W. J. Parry yn 1903; cynghorydd sir dros Landygái."),
    _wp("sl-wiki-parry", "W. J. Parry", "W._J._Parry",
        "Labour leader, politician and author of Bethesda, died 1 September 1927; trained as an accountant; secretary of the Bethesda Cymreigyddion 1863–68; deacon of Bethesda chapel from 1866; first general secretary of the North Wales Quarrymen’s Union in 1874 and later its president for nine years; visited slate quarries in the United States for the union; on the first Caernarfonshire County Council in 1889 and its chairman 1892–93; led the purchase of the Pantdreiniog quarry in 1896; CBE in 1920; his papers at Bangor University.",
        "Arweinydd llafur, gwleidydd ac awdur o Fethesda, bu farw 1 Medi 1927; hyfforddodd yn gyfrifydd; ysgrifennydd Cymreigyddion Bethesda 1863–68; diacon yng nghapel Bethesda o 1866; ysgrifennydd cyffredinol cyntaf Undeb Chwarelwyr Gogledd Cymru yn 1874 ac yn ddiweddarach ei lywydd am naw mlynedd; ymwelodd â chwareli llechi’r Unol Daleithiau dros yr undeb; ar Gyngor Sir cyntaf Caernarfon yn 1889 a’i gadeirydd 1892–93; arweiniodd brynu chwarel Pantdreiniog yn 1896; CBE yn 1920; ei bapurau ym Mhrifysgol Bangor."),
    _wp("sl-wiki-llechwedd", "Llechwedd quarry", "Llechwedd_quarry",
        "Opened in 1846 by John Whitehead Greaves, who struck the Old Vein in 1847; an incline to the Ffestiniog Railway completed on 30 June 1848; 2,900 tons in 1851, 7,620 in 1863, and 23,788 tons with 513 men at its peak in 1884; the first quarry in the Ffestiniog area to use electric power, from 1890; still makes slate, and home of the Llechwedd Slate Caverns.",
        "Agorwyd yn 1846 gan John Whitehead Greaves, a drawodd ar yr Hen Wythïen yn 1847; inclên i Reilffordd Ffestiniog wedi’i gorffen ar 30 Mehefin 1848; 2,900 tunnell yn 1851, 7,620 yn 1863, a 23,788 tunnell gyda 513 o ddynion yn ei hanterth yn 1884; y chwarel gyntaf yn ardal Ffestiniog i ddefnyddio pŵer trydan, o 1890; yn dal i gynhyrchu llechi, a chartref Ceudyllau Llechi Llechwedd."),
    _src("sl-cadw-segontium", "Cadw", "Cadw", "Segontium Roman Fort",
         "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "The Roman fort at Caernarfon, founded in AD 77 by Agricola and held for most of the Roman period; the foundations of its buildings are laid out on the hill above the town; free entry.",
         "Y gaer Rufeinig yng Nghaernarfon, a sefydlwyd yn OC 77 gan Agricola ac a ddaliwyd am y rhan fwyaf o’r cyfnod Rhufeinig; mae sylfeini ei hadeiladau i’w gweld ar y bryn uwchben y dref; mynediad am ddim.",
         url="https://cadw.gov.wales/visit/places-to-visit/segontium-roman-fort"),
    _src("sl-museum", "Amgueddfa Cymru", "Amgueddfa Cymru", "National Slate Museum",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "The museum in the Victorian workshops of the Dinorwig quarry at Gilfach Ddu, Llanberis; closed for a major redevelopment; the museum’s work on the links between slate, the Penrhyn estate and Jamaica.",
         "Yr amgueddfa yng ngweithdai Fictoraidd chwarel Dinorwig yng Ngilfach Ddu, Llanberis; ar gau ar gyfer ailddatblygiad mawr; gwaith yr amgueddfa ar y cysylltiadau rhwng llechi, ystad y Penrhyn a Jamaica.",
         url="https://museum.wales/slate/"),
    _src("sl-unesco", "UNESCO", "UNESCO", "The Slate Landscape of Northwest Wales (World Heritage List 1633)",
         "UNESCO World Heritage Centre", "Canolfan Treftadaeth y Byd UNESCO",
         "Inscribed in 2021; six component parts; ‘an outstanding example of an industrial landscape’; internationally significant ‘not only for the export of slates, but also for the export of technology and skilled workers’; it ‘constituted a model for other slate quarries in different parts of the world’.",
         "Arysgrifiwyd yn 2021; chwe rhan; ‘enghraifft ragorol o dirwedd ddiwydiannol’; o bwys rhyngwladol ‘nid yn unig am allforio llechi, ond hefyd am allforio technoleg a gweithwyr medrus’; ‘yn batrwm i chwareli llechi eraill mewn gwahanol rannau o’r byd’.",
         url="https://whc.unesco.org/en/list/1633/"),
    _src("sl-dwb-arafon", "Dictionary of Welsh Biography", "Y Bywgraffiadur", "Williams, William Hugh (Arafon; 1848–1917), trade union leader",
         "David Thomas, Dictionary of Welsh Biography, National Library of Wales (1959)", "David Thomas, Y Bywgraffiadur Cymreig, Llyfrgell Genedlaethol Cymru (1959)",
         "Born 8 August 1848 at Mynydd Llandygái, his mother a sister of William Owen, Prysgol; leader of the strikers at the Penrhyn quarry in 1896 and unofficial adviser of the quarrymen in the great strike of 1900–03; financial secretary of the North Wales Quarrymen’s Union; ‘a cultured man and a sane leader’; died 24 November 1917 at Mynydd Llandygái.",
         "Ganed 8 Awst 1848 ym Mynydd Llandygái, a’i fam yn chwaer i William Owen, Prysgol; arweinydd y streicwyr yn chwarel y Penrhyn yn 1896 a chynghorwr answyddogol y chwarelwyr yn streic fawr 1900–03; ysgrifennydd ariannol Undeb Chwarelwyr Gogledd Cymru; gŵr diwylliedig ac arweinydd call; bu farw 24 Tachwedd 1917 ym Mynydd Llandygái.",
         url="https://biography.wales/article/s-WILL-HUG-1848"),
    _src("sl-llechi-caban", "Llechi Cymru", "Llechi Cymru", "Y caban",
         "Llechi Cymru, the Slate Landscape of Northwest Wales World Heritage Site", "Llechi Cymru, Safle Treftadaeth y Byd Tirwedd Llechi Gogledd-orllewin Cymru",
         "The caban, the quarrymen’s cabin, where the men ate their dinner and held debates, discussed politics and the news, and ran competitions in poetry and recitation; a centre of self-education.",
         "Y caban, cwt y chwarelwyr, lle bwytai’r dynion eu cinio a chynnal dadleuon, trafod gwleidyddiaeth a’r newyddion, a chynnal cystadlaethau barddoni ac adrodd; canolfan hunan-addysg.",
         url="https://www.llechi.cymru/node/228"),
    _src("sl-uwp-mjones", "University of Wales Press", "Gwasg Prifysgol Cymru", "R. Merfyn Jones, The North Wales Quarrymen, 1874–1922",
         "University of Wales Press (Studies in Welsh History)", "Gwasg Prifysgol Cymru (Studies in Welsh History)",
         "On a Saturday morning in November 1865, between 1,200 and 1,500 men gathered above Bethesda to launch the United Society of Welsh Quarrymen, the first recorded attempt to organise a union; it failed almost at once, but ‘an idea had been planted’; the book follows the quarrymen’s struggle to combine, above all in the Penrhyn quarries, with chapters on the bargain, the lock-outs of 1896–97 and 1900–1903 and their aftermath.",
         "Ar fore Sadwrn ym mis Tachwedd 1865 ymgasglodd rhwng 1,200 a 1,500 o ddynion uwchben Bethesda i lansio Cymdeithas Unedig Chwarelwyr Cymru, yr ymgais gyntaf a gofnodwyd i drefnu undeb; methodd bron ar unwaith, ond ‘roedd syniad wedi’i blannu’; dilyna’r llyfr ymdrech y chwarelwyr i uno, yn enwedig yn chwareli’r Penrhyn, gyda phenodau ar y fargen, cloeon allan 1896–97 a 1900–1903 a’u canlyniadau.",
         url="https://www.uwp.co.uk/book/the-north-wales-quarrymen-1874-1922/"),
])
