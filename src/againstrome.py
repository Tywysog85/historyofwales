# Wales against Rome: thirty years of war, and a lighter hold than you might think (story-wales-against-rome.html,
# /en/long-reads/wales-against-rome, /cy/erthyglau/cymru-yn-erbyn-rhufain: CY_NAMES in src/routes.py).
# Ifan asked, 19 November 2026: "Could the Romans have been in Wales less than is thought? Did the Cymry put up more
# of a resistance to them than is thought? Evidence?", and said yes to a page on it.
#
# Written mostly from sources already on the site (cites.S; their notes were checked when they were added): Tacitus
# (Annals XII and XIV, Agricola 14, 17, 18), J. E. Lloyd (1911), Cadw, Coflein, Heneb, Amgueddfa Cymru, RIB, the
# National Trust and OXREP. Checked by web search 19 November 2026 for the four new sources below:
#  - Amgueddfa Cymru blog: only two Roman towns are known in Wales, Carmarthen and Caerwent.
#  - Abermagwr: first Roman villa found in Ceredigion and along Cardigan Bay; cropmarks seen from the air in 2006.
#  - Internet Archaeology 23 (2007): most stone-walled Iron Age round houses in Wales carry on into the Roman period.
#  - Cadw on Din Lligwy: local Britons in round houses who took up much of the Roman way of life.
#  - Cheshire West and Chester: the legionary fortress of Deva founded in the 70s (AD 76).
# Left out: the "tribe all but exterminated" line of Agricola 18 (a hostile passage); the size of the lost cavalry unit
# (Tacitus gives none). The Ordovices' strike is dated "AD 77 or 78", since historians differ on Agricola's first year.
# House rules (EDITORIAL.md): Britons and the Cymry, never "Celts"; Caradog is a king; "AD" only before 1000.

from againstrome_en import P as _EN
from againstrome_cy import P as _CY
from refs import P as _P, B as _B, W as _W

_C = "https://creativecommons.org/"
_PD = ("Public domain", _C + "publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA3 = ("CC BY-SA 3.0", _C + "licenses/by-sa/3.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "llanmelin": _f("Inside Llanmelin hillfort - geograph.org.uk - 3311300.jpg", "Jeremy Bolwell", _SA2,
                    "Inside Llanmelin Wood hill fort above Caerwent, perhaps a chief centre of the Silures before Rome came",
                    "Y tu mewn i fryngaer Coed Llanmelin uwchben Caer-went, un o brif ganolfannau’r Silwriaid efallai cyn i Rufain ddod", 640, 480),
    "map": _f("Roman.Britain.campaigns.43.to.84.jpg", "Notuncurious", _SA3,
              "The Roman campaigns in Britain from AD 43 to 84. The war in Wales lasted from about AD 47 to 78.",
              "Ymgyrchoedd Rhufain ym Mhrydain o 43 hyd 84 OC. Parhaodd y rhyfel yng Nghymru o tua 47 hyd 78 OC.", 535, 1000),
    "menai": _f("Menai Strait - geograph.org.uk - 3689949.jpg", "Ian Capper", _SA2,
                "The Menai Strait, which the Roman army crossed to attack Ynys Môn in AD 60 or 61, and again in about AD 78",
                "Afon Menai, a groesodd byddin Rhufain i ymosod ar Ynys Môn yn 60 neu 61 OC, ac eto tua 78 OC", 800, 530),
    "segontium": _f("Segontium Roman Fort - geograph.org.uk - 1287434.jpg", "JThomas", _SA2,
                    "Segontium at Caernarfon, the fort built in AD 77 to hold the north-west after the Ordovices were beaten",
                    "Segontium yng Nghaernarfon, y gaer a godwyd yn 77 OC i ddal y gogledd-orllewin wedi trechu’r Ordoficiaid", 640, 480),
    "silurum": _f("The \"Civitas Silurum Stone\" - geograph.org.uk - 1160178.jpg", "Nick Smith", _SA2,
                  "The stone set up at Caerwent about AD 220 “by decree of the council, the state of the community of the Silures”",
                  "Y garreg a godwyd yng Nghaer-went tua 220 OC “trwy ddyfarniad y cyngor, gwladwriaeth cymuned y Silwriaid”", 480, 640),
    "moridunum": _f("Amphitheatre Moridunum - geograph.org.uk - 777546.jpg", "Marion Phillips", _SA2,
                    "The amphitheatre of Moridunum at Carmarthen, the town of the Demetae and one of only two Roman towns in Wales",
                    "Amffitheatr Moridunum yng Nghaerfyrddin, tref y Demetae ac un o ddim ond dwy dref Rufeinig yng Nghymru", 640, 480),
    "sarnhelen": _f("A section of Sarn Helen Roman road near Betws-y-Coed - geograph.org.uk - 2299120.jpg", "Jeremy Bolwell", _SA2,
                    "Sarn Helen, the Roman road near Betws-y-Coed. Roads like this joined the forts that held the hills.",
                    "Sarn Helen, y ffordd Rufeinig ger Betws-y-Coed. Roedd ffyrdd fel hon yn cysylltu’r caerau a ddaliai’r bryniau.", 640, 480),
    "caerleon": _f("Aerial view of Caerleon Roman amphitheatre.jpg", "Cadw", _SA3,
                   "The amphitheatre at Caerleon from the air, built for the soldiers of the Second Augustan Legion",
                   "Amffitheatr Caerllion o’r awyr, a godwyd i filwyr yr Ail Leng Awgwstaidd", 1024, 683),
    "dolaucothi": _f("Dolaucothi Gold Mine - geograph.org.uk - 41481.jpg", "Stephen McKay", _SA2,
                     "Dolaucothi near Pumsaint, the only Roman gold mine known in Britain",
                     "Dolau Cothi ger Pumsaint, yr unig fwynglawdd aur Rhufeinig a wyddys ym Mhrydain", 640, 432),
    "caergybi": _f("The north wall of Caer Gybi (Roman Fort) - geograph.org.uk - 5165623.jpg", "Jeff Buck", _SA2,
                   "The north wall of Caer Gybi at Holyhead, a late Roman fort guarding the coast against raiders from Ireland",
                   "Mur gogleddol Caer Gybi yng Nghaergybi, caer Rufeinig hwyr a warchodai’r arfordir rhag ysbeilwyr o Iwerddon", 1280, 853),
    "leaving": _f("Henry Marriott Paget - Roman soldiers leaving Britain.jpg", "Henry Marriott Paget, Cassell’s History of England, 1909", _PD,
                  "Roman soldiers leaving Britain, as Henry Marriott Paget pictured it in 1909",
                  "Milwyr Rhufeinig yn gadael Prydain, fel y darluniodd Henry Marriott Paget hynny yn 1909", 718, 1000),
}
TOP = "Tomenmur2.jpg"
TOP_CREDIT = ("Maxentius2", "CC BY-SA 3.0", _SA3[1],
              "Tomen y Mur, the Roman fort high on the moors above Trawsfynydd, built in Agricola’s campaign and abandoned by the middle of the 100s",
              "Tomen y Mur, y gaer Rufeinig yn uchel ar y rhostir uwchben Trawsfynydd, a godwyd yn ymgyrch Agricola ac a adawyd erbyn canol yr 100au")

STORY = dict(id="wales-against-rome", era="roman", art="sword", mins=12, figs=FIGS,
  people=["caratacus", "buddug", "macsen-wledig"],
  places=["caerleon", "caerwent", "segontium", "moridunum", "dinlligwy", "llanmelin", "tomenymur", "ygaer", "dolaucothi", "caergybi"],
  events=["Rome meets the Deceangli", "The Silures defeat a legion", "Môn is saved by Boudica", "Frontinus and the Silures", "The fort of Segontium"],
  links=[("story-caradog.html", "King Caradog: the Briton who stood against Rome", "Y Brenin Caradog: y Brython a safodd yn erbyn Rhufain"),
         ("story-druids.html", "The Druids", "Y Derwyddon"),
         ("story-macsen.html", "Macsen Wledig: the emperor from Britain", "Macsen Wledig: yr ymerawdwr o Brydain"),
         ("story-crymych-fort.html", "The Roman fort near Crymych", "Y gaer Rufeinig ger Crymych"),
         ("place-dinlligwy.html", "Din Lligwy", "Din Lligwy")],
  en="Wales against Rome: thirty years of war, and a lighter hold than you might think",
  cy="Cymru yn erbyn Rhufain: deng mlynedd ar hugain o ryfel, a gafael ysgafnach nag y tybiwch",
  sumEn="Rome took the lowlands of Britain in four years, and needed more than thirty for Wales. The Silures who wore out a governor, the Ordovices who struck in Agricola’s year, Môn attacked twice, and how lightly Rome held most of Wales once the fighting was done.",
  sumCy="Cipiodd Rhufain iseldiroedd Prydain mewn pedair blynedd, ac roedd angen mwy na deng mlynedd ar hugain arni i gipio Cymru. Y Silwriaid a lethodd lywodraethwr, yr Ordoficiaid a drawodd ym mlwyddyn Agricola, Môn dan ymosodiad ddwywaith, a pha mor ysgafn y daliodd Rhufain y rhan fwyaf o Gymru wedi i’r ymladd ddod i ben.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "wales-against-rome": dict(items=[
   (_P, "Tacitus", "The Annals", "translated by Alfred John Church and William Jackson Brodribb, Macmillan, 1876",
    "Books XII and XIV tell of Caradog, the war with the Silures and the first attack on Môn.",
    "Mae llyfrau XII a XIV yn adrodd am Garadog, y rhyfel gyda’r Silwriaid a’r ymosodiad cyntaf ar Fôn.",
    "https://classics.mit.edu/Tacitus/annals.8.xii.html"),
   (_P, "Tacitus", "The Life of Cnaeus Julius Agricola", "translated by Alfred John Church and William Jackson Brodribb, 1877",
    "Chapters 14 to 18: Frontinus and the Silures, the Ordovices’ strike and the fall of Môn.",
    "Penodau 14 i 18: Frontinus a’r Silwriaid, ergyd yr Ordoficiaid a chwymp Môn.",
    "https://sourcebooks.web.fordham.edu/ancient/tacitus-agricola.asp"),
   (_B, "John Edward Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest", "Longmans, Green, London, 1911",
    "Volume I tells the Roman conquest of Wales and the Roman occupation, free to read online.",
    "Mae’r gyfrol gyntaf yn adrodd concwest Rufeinig Cymru a’r meddiant Rhufeinig, am ddim i’w darllen ar-lein.",
    "https://archive.org/details/historyofwalesfr01lloyuoft"),
   (_B, "Barry C. Burnham and Jeffrey L. Davies (editors)", "Roman Frontiers in Wales and the Marches", "Royal Commission on the Ancient and Historical Monuments of Wales, Aberystwyth, 2010",
    "The full modern survey of every Roman fort, camp and road in Wales.",
    "Yr arolwg modern llawn o bob caer, gwersyll a ffordd Rufeinig yng Nghymru."),
   (_B, "Graham Webster", "Rome against Caratacus: The Roman Campaigns in Britain AD 48–58", "Batsford, London, 1981",
    "The first years of the war in Wales, told by a soldier-historian.",
    "Blynyddoedd cyntaf y rhyfel yng Nghymru, wedi’u hadrodd gan hanesydd a fu’n filwr."),
   (_W, "Cadw", "Caerleon Roman Fortress and Baths", "cadw.gov.wales",
    "Visiting the fortress, the barracks, the baths and the amphitheatre.",
    "Ymweld â’r gaer, y barics, y baddonau a’r amffitheatr.",
    "https://cadw.gov.wales/visit/places-to-visit/caerleon-roman-baths"),
   (_W, "Cadw", "Din Lligwy Hut Group", "cadw.gov.wales",
    "The village of the Britons of Môn in the late Roman years.",
    "Pentref Brythoniaid Môn ym mlynyddoedd olaf Rhufain.",
    "https://cadw.gov.wales/more-about-din-lligwy-hut-group"),
 ]),
}

# ---------------------------------------------------------------- new sources beside the claims (added to cites.py)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


CITES = dict([
    _src("rr-mw-twotowns", "Amgueddfa Cymru", "Amgueddfa Cymru", "The Grand Forum-basilica at Caerwent",
         "Amgueddfa Cymru – Museum Wales", "Amgueddfa Cymru",
         "Only two Roman towns are known to have existed in Wales: Carmarthen (Moridunum) and Caerwent (Venta Silurum); the forum-basilica at Caerwent was the heart of the town of the Silures.",
         "Dim ond dwy dref Rufeinig y gwyddys iddynt fodoli yng Nghymru: Caerfyrddin (Moridunum) a Chaer-went (Venta Silurum); y fforwm-basilica yng Nghaer-went oedd calon tref y Silwriaid.",
         url="https://museum.wales/blog/1394/The-Grand-Forum-basilica-at-Caerwent/"),
    _src("rr-abermagwr", "Driver and Davies, Archaeologia Cambrensis", "Driver a Davies, Archaeologia Cambrensis",
         "Abermagwr Roman villa, Ceredigion", "Toby Driver and Jeffrey L. Davies, Archaeologia Cambrensis 160 (2011); RCAHMW, Coflein",
         "Toby Driver a Jeffrey L. Davies, Archaeologia Cambrensis 160 (2011); CBHC, Coflein",
         "Cropmarks seen from the air in the drought summer of 2006 led to the first Roman villa found in Ceredigion and along the whole sweep of Cardigan Bay, a small winged-corridor villa dug in 2010–11 and 2015, in a region long thought to lie outside the Welsh villa belt.",
         "Arweiniodd olion cnydau a welwyd o’r awyr yn haf sych 2006 at y fila Rufeinig gyntaf a ganfuwyd yng Ngheredigion ac ar hyd Bae Ceredigion i gyd, fila fach â choridor ac esgyll a gloddiwyd yn 2010–11 a 2015, mewn ardal y tybid ers tro ei bod y tu allan i wregys filâu Cymru.",
         url="https://coflein.gov.uk/en/site/405315/"),
    _src("rr-roundhouse", "Internet Archaeology, 2007", "Internet Archaeology, 2007",
         "Characterising the Welsh Roundhouse: chronology, inhabitation and landscape",
         "Eric Ghey, Nancy Edwards, Robert Johnston and Rachel Pope, Internet Archaeology 23 (2007)",
         "Eric Ghey, Nancy Edwards, Robert Johnston a Rachel Pope, Internet Archaeology 23 (2007)",
         "A study of the round houses of Wales: settlements first enclosed in the first millennium BC were, by the Roman period, both open and enclosed; the north-west has mostly stone- and clay-built houses, and most stone-walled houses of Iron Age date probably carry on into the Roman period.",
         "Astudiaeth o dai crwn Cymru: erbyn y cyfnod Rhufeinig roedd aneddiadau a gaewyd gyntaf yn y mileniwm cyntaf CC yn agored ac yn gaeedig; tai o gerrig a chlai sydd fwyaf yn y gogledd-orllewin (Gwynedd), a pharhaodd y rhan fwyaf o dai muriau cerrig Oes yr Haearn i’r cyfnod Rhufeinig yn ôl pob tebyg.",
         url="https://intarch.ac.uk/journal/issue23/1/4.html"),
    _src("rr-cadw-dinlligwy", "Cadw", "Cadw", "More about Din Lligwy Hut Group", "Cadw, Welsh Government", "Cadw, Llywodraeth Cymru",
         "A Romano-British enclosure of stone-built huts, with coins and pottery of the third and fourth centuries; its people were local Britons who lived in round houses while taking up much of the Roman way of life.",
         "Lloc Brythonig-Rufeinig o gytiau cerrig, gyda darnau arian a chrochenwaith o’r drydedd a’r bedwaredd ganrif; Brythoniaid lleol oedd ei phobl, a oedd yn byw mewn tai crwn tra’n mabwysiadu llawer o’r ffordd Rufeinig o fyw.",
         url="https://cadw.gov.wales/more-about-din-lligwy-hut-group"),
    _src("rr-chester", "Cheshire West and Chester Council", "Cyngor Gorllewin Swydd Gaer a Chaer", "A brief history of Chester",
         "Cheshire West and Chester Council", "Cyngor Gorllewin Swydd Gaer a Chaer",
         "The Roman legionary fortress of Deva at Chester was founded in AD 76.",
         "Sefydlwyd caer lleng Rufeinig Deva yng Nghaer yn 76 OC.",
         url="https://www.cheshirewestandchester.gov.uk/documents/planning-and-building-consultancy/total-environment/PRDG/2.3-Brief-history-of-Chester-1.0.pdf"),
])
