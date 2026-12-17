# The hill forts of Wales: from Tre'r Ceiri and Caer Caradog to the courts of the kings after Rome. The long read on the
# hill forts (story-hillforts.html, at /en/long-reads/hillforts and, with a Welsh name of its own,
# /cy/erthyglau/bryngaerau-cymru: CY_NAMES in src/routes.py), its pictures, sources and reading list. Asked for by Ifan
# on 19 November 2026 ("Do a page on the hill forts of Wales and include pictures"; "A page on Caer Ceradog (spelling?) and
# other stone forts, add pictures"), written the same night.
#
# Sources: most of the claims rest on records the site already cites and had checked (Coflein, Cadw, the Atlas of
# Hillforts, Heneb, the Dictionary of Welsh Biography, J. E. Lloyd, the Historia Brittonum, Brut y Tywysogion). The new
# ones below were read through web searches of the pages on 19 November 2026 (the cloud could not open them directly).
# Notes:
#  - The spelling is Caer Caradog (Coflein NPRN 303453; Cadw lists it as Pen-y-Gaer Camp (Caer Caradog)). Ifan called it
#    a stone fort; Coflein describes a massive rampart and ditch with a counterscarp bank, so the page says that. The
#    1963-64 digs found no gate and no houses; the page says so plainly. No source ties this hill to Caradog's last
#    battle, so the page only gives J. E. Lloyd's words on the name Caer Caradog.
#  - Garn Boduan: no trustworthy figure for its area was found, so none is given; about 170 huts and a small late- or
#    post-Roman fort on the summit (RCAHMW Caernarvonshire Inventory no. 1524; Hogg, Archaeological Journal, 1960).
#  - Carn Fadryn: Coflein says it can almost certainly be identified as the castle of the sons of Owain of 1188; the
#    page says "almost certainly".
#  - Pen y Gaer: a 2025 Archaeologia Cambrensis note says it is the only hill fort in north Wales known to have
#    chevaux-de-frise; its author could not be confirmed, so that claim is left out.
#  - Dinas Powys: Leslie Alcock called it the court of a "chieftain"; the site's rule is that kings are kings, so the
#    page says "a king's court" and does not quote him.
#  - "Why did people move from the towns to the hill forts?" (Ifan): the page answers with what the sources show: it was
#    the courts of the kings, not whole towns, that went up the hills; most people lived on farms. The AD 536 dust veil
#    page was still being written; a link goes in once it is live (links to unbuilt long reads are left out by the build).
#  - Gildas's words about Maelgwn are left out (nothing negative about the figures of Welsh history).
#  - No audio until every page is a 5-minute read (Ifan, 19 November 2026).

from hillforts_en import P as _EN
from hillforts_cy import P as _CY
from refs import P as _O, B as _B, W as _W

_C = "https://creativecommons.org/"
_SA2 = ("CC BY-SA 2.0", _C + "licenses/by-sa/2.0/")
_SA4 = ("CC BY-SA 4.0", _C + "licenses/by-sa/4.0/")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "ceiri-wall": _f("Gap in the main wall, Tre'r Ceiri hillfort - geograph.org.uk - 7264050.jpg", "Bill Harrison", _SA2,
                     "The great dry-stone wall of Tre’r Ceiri, still higher than a man after two thousand years",
                     "Mur sych mawr Tre’r Ceiri, yn dal yn uwch na dyn wedi dwy fil o flynyddoedd", 1280, 853),
    "boduan": _f("Garn Boduan Hillfort - geograph.org.uk - 276317.jpg", "John S Turner", _SA2,
                 "The stone wall of Garn Boduan above Nefyn, with the hills of Llŷn beyond",
                 "Mur cerrig Garn Boduan uwchben Nefyn, a bryniau Llŷn y tu hwnt", 480, 640),
    "fadryn": _f("The southeastern scree-covered slope of Garn Fadryn from the col - geograph.org.uk - 2002039.jpg", "Eric Jones", _SA2,
                 "Garn Fadryn in the heart of Llŷn: a hill fort on its summit, and on top of that the castle of the sons of Owain Gwynedd",
                 "Garn Fadryn yng nghanol Llŷn: bryngaer ar ei chopa, ac ar ben honno gastell meibion Owain Gwynedd", 1024, 768),
    "caerytwr": _f("Caerytwr.jpg", "Eric Jones", _SA2,
                   "The stone rampart of Caer y Tŵr on the top of Holyhead Mountain, looking out over the Irish Sea",
                   "Rhagfur cerrig Caer y Tŵr ar gopa Mynydd Twr, yn edrych dros Fôr Iwerddon", 640, 480),
    "drewyn": _f("Bryngaer Geltaidd Caer Drewyn Celtic Hillfort near Corwen, from the air; 2023 35.jpg", "Llywelyn2000", _SA4,
                 "Caer Drewyn above Corwen from the air: the great ring of tumbled stone that was once a wall four metres high",
                 "Caer Drewyn uwchben Corwen o’r awyr: y cylch mawr o gerrig a fu unwaith yn fur pedwar metr o uchder", 1280, 855),
    "penygaer": _f("Pen y Gaer, Llanbedr-y-cennin.jpg", "Ron Galliers", _SA2,
                   "Pen y Gaer above Llanbedr-y-cennin, looking over the Conwy valley",
                   "Pen y Gaer uwchben Llanbedr-y-cennin, yn edrych dros ddyffryn Conwy", 640, 480),
    "pencrug": _f("Hillfort ramparts, Pen-y-crug - geograph.org.uk - 5704763.jpg", "Jonathan Billinger", _SA2,
                  "The ramparts of Pen-y-crug above Brecon: ring within ring of banks and ditches",
                  "Rhagfuriau Pen-y-crug uwchben Aberhonddu: cylch o fewn cylch o gloddiau a ffosydd", 1280, 721),
    "llanymynech": _f("Llanymynech from Llanymynech Hill - geograph.org.uk - 526878.jpg", "John Haynes", _SA2,
                      "Looking down from Llanymynech Hill, one of the largest hill forts in Britain, on the border of Wales",
                      "Yr olygfa o Fryn Llanymynech, un o’r bryngaerau mwyaf ym Mhrydain, ar y ffin", 640, 480),
    "llanmelin": _f("Inside Llanmelin hillfort - geograph.org.uk - 3311300.jpg", "Jeremy Bolwell", _SA2,
                    "Inside Llanmelin, the fort of the Silures above Caerwent",
                    "Y tu mewn i Lanmelin, caer y Silwriaid uwchben Caer-went", 640, 480),
    "deganwy": _f("Castell Degannwy Deganwy Castle Sir Ddinbych Wales 09.JPG", "Llywelyn2000", _SA4,
                  "The twin hills of Deganwy, where Maelgwn Gwynedd held his court",
                  "Dau fryn Degannwy, lle cadwai Maelgwn Gwynedd ei lys", 1280, 809),
}
# The picture at the top of the page (PAGE and EXTRA in src/pictures.py): Tre'r Ceiri from Garn Ganol.
TOP = "Tre'r Ceir (best preserved hillfort in Europe, built 200 BC) from Garn Ganol; April 2022 07.jpg"
TOP_CREDIT = ("Llywelyn2000", "CC BY-SA 4.0", _SA4[1],
              "Tre’r Ceiri on Yr Eifl, seen from Garn Ganol: the ring of its wall, the huts inside, and Llŷn and the sea beyond",
              "Tre’r Ceiri ar yr Eifl, o Garn Ganol: cylch ei mur, y cytiau o’i fewn, a Llŷn a’r môr y tu hwnt")

STORY = dict(id="hillforts", era="ancient", art="fort", mins=14, figs=FIGS,
  people=["caratacus", "maelgwn-gwynedd", "thomas-pennant", "owain-gwynedd"],
  places=["trerceiri", "caerytwr", "caerdrewyn", "llanmelin", "castellhenllys", "dinasemrys", "deganwy", "dinasbran",
          "mynydd-y-gaer", "breiddin", "llanymynech-hill", "moel-y-gaer-rhosesmor", "foel-fenlli", "pen-dinas", "garn-boduan",
          "dinas-dinlle", "twmbarlwm", "sudbrook", "dinaspowys-fort", "dinorben",
          "moel-arthur", "penycloddiau", "moel-hiraddug", "pen-y-corddyn", "garn-fadryn", "braich-y-dinas", "pen-y-gaer-llanbedr", "craig-gwrtheyrn", "ffridd-faldwyn",
          "garn-goch", "carn-ingli", "foel-drygarn", "cefn-carnedd", "crug-hywel", "pen-y-crug", "coed-y-bwnydd", "y-bwlwarcau", "castell-odo", "dinas-dinorwig", "moel-y-gaer-llanbedr", "gaer-fawr-guilsfield"],
  events=["The hillfort tribes", "Tre’r Ceiri", "Castell Henllys"],
  links=[("event-the-hillfort-tribes.html", "The hillfort tribes", "Llwythau’r bryngaerau"),
         ("place-trerceiri.html", "Tre’r Ceiri", "Tre’r Ceiri"),
         ("place-caerytwr.html", "Caer y Tŵr, Holyhead Mountain", "Caer y Tŵr, Mynydd Twr"),
         ("place-caerdrewyn.html", "Caer Drewyn", "Caer Drewyn"),
         ("place-llanmelin.html", "Llanmelin Wood hillfort", "Bryngaer Coed Llanmelin"),
         ("place-castellhenllys.html", "Castell Henllys", "Castell Henllys"),
         ("place-dinasemrys.html", "Dinas Emrys", "Dinas Emrys"),
         ("place-deganwy.html", "Deganwy", "Degannwy"),
         ("place-mynydd-y-gaer.html", "Mynydd y Gaer, Caer Caradog", "Mynydd y Gaer, Caer Caradog"),
         ("place-breiddin.html", "The Breiddin", "Y Breiddin"),
         ("place-llanymynech-hill.html", "Llanymynech Hill", "Bryn Llanymynech"),
         ("place-moel-y-gaer-rhosesmor.html", "Moel y Gaer, Rhosesmor", "Moel y Gaer, Rhosesmor"),
         ("place-foel-fenlli.html", "Foel Fenlli", "Moel Fenlli"),
         ("place-pen-dinas.html", "Pen Dinas, Aberystwyth", "Pen Dinas, Aberystwyth"),
         ("place-garn-boduan.html", "Garn Boduan", "Garn Boduan"),
         ("place-dinas-dinlle.html", "Dinas Dinlle", "Dinas Dinlle"),
         ("place-twmbarlwm.html", "Twmbarlwm", "Twmbarlwm"),
         ("place-sudbrook.html", "Sudbrook Camp", "Caer Sudbrook"),
         ("place-dinaspowys-fort.html", "Dinas Powys", "Dinas Powys"),
         ("place-dinorben.html", "Dinorben", "Dinorben"),
         ("story-caerau-hillfort.html", "Caerau hillfort, Cardiff", "Bryngaer Caerau, Caerdydd"),
         ("place-moel-arthur.html", "Moel Arthur", "Moel Arthur"),
         ("place-penycloddiau.html", "Penycloddiau", "Penycloddiau"),
         ("place-moel-hiraddug.html", "Moel Hiraddug", "Moel Hiraddug"),
         ("place-pen-y-corddyn.html", "Pen y Corddyn", "Pen y Corddyn"),
         ("place-garn-fadryn.html", "Garn Fadryn", "Garn Fadryn"),
         ("place-braich-y-dinas.html", "Braich y Dinas, Penmaenmawr", "Braich y Dinas, Penmaen-mawr"),
         ("place-pen-y-gaer-llanbedr.html", "Pen y Gaer, Llanbedr-y-cennin", "Pen y Gaer, Llanbedr-y-cennin"),
         ("place-craig-gwrtheyrn.html", "Craig Gwrtheyrn", "Craig Gwrtheyrn"),
         ("place-ffridd-faldwyn.html", "Ffridd Faldwyn", "Ffridd Faldwyn"),
         ("place-garn-goch.html", "Garn Goch Hillforts", "Bryngaerau Garn Goch"),
         ("place-carn-ingli.html", "Carn Ingli", "Carn Ingli"),
         ("place-foel-drygarn.html", "Foel Drygarn", "Foel Drygarn"),
         ("place-cefn-carnedd.html", "Cefn Carnedd", "Cefn Carnedd"),
         ("place-crug-hywel.html", "Crug Hywel (Table Mountain), Crickhowell", "Crug Hywel (Mynydd y Bwrdd), Crucywel"),
         ("place-pen-y-crug.html", "Pen y Crug, Brecon", "Pen y Crug, Aberhonddu"),
         ("place-coed-y-bwnydd.html", "Coed y Bwnydd, Bettws Newydd", "Coed y Bwnydd, Betws Newydd"),
         ("place-y-bwlwarcau.html", "Y Bwlwarcau, Llangynwyd", "Y Bwlwarcau, Llangynwyd"),
         ("place-castell-odo.html", "Castell Odo", "Castell Odo"),
         ("place-dinas-dinorwig.html", "Dinas Dinorwig", "Dinas Dinorwig"),
         ("place-moel-y-gaer-llanbedr.html", "Moel y Gaer, Llanbedr Dyffryn Clwyd", "Moel y Gaer, Llanbedr Dyffryn Clwyd"),
         ("place-gaer-fawr-guilsfield.html", "Gaer Fawr, Guilsfield", "Gaer Fawr, Cegidfa"),
         ("story-caradog.html", "Caradog against Rome", "Caradog yn erbyn Rhufain"),
         ("story-dust-veil.html", "The year without a summer, AD 536", "Y flwyddyn heb haf, 536 OC")],
  en="The hill forts of Wales: from Tre’r Ceiri and Caer Caradog to the courts of the kings",
  cy="Bryngaerau Cymru: o Dre’r Ceiri a Chaer Caradog i lysoedd y brenhinoedd",
  sumEn="Walls of stone on the mountain tops of Llŷn, Môn and Eryri, great banks of earth on the border hills, the forts the Britons held against Rome, and the hills the kings of Gwynedd and Glywysing went back to after Rome.",
  sumCy="Muriau cerrig ar gopaon Llŷn, Môn ac Eryri, cloddiau mawr ar fryniau’r ffin, y caerau a ddaliodd y Brythoniaid yn erbyn Rhufain, a’r bryniau yr aeth brenhinoedd Gwynedd a Glywysing yn ôl iddynt wedi Rhufain.",
  pEn=_EN, pCy=_CY)

# ---------------------------------------------------------------- reading list
REFS = {
 "hillforts": dict(dwb=["maelgwn-gwynedd"], items=[
   (_O, "Gerald of Wales", "The Itinerary through Wales", "1191, translated by Sir Richard Colt Hoare",
    "Gerald’s journey of 1188, with the new stone castle of the sons of Owain on Carn Madryn.",
    "Taith Gerallt yn 1188, gyda chastell cerrig newydd meibion Owain ar Garn Fadryn.",
    "https://www.gutenberg.org/ebooks/1148"),
   (_O, "Historia Brittonum", "The History of the Britons, chapters 40–42", "early ninth century",
    "Gwrtheyrn’s fortress in Eryri, the boy Emrys and the red and white dragons.",
    "Caer Gwrtheyrn yn Eryri, y bachgen Emrys a’r ddraig goch a’r ddraig wen.",
    "https://sourcebooks.web.fordham.edu/basis/nennius-full.asp"),
   (_B, "Toby Driver", "The Hillforts of Iron Age Wales", "Logaston Press, 2023",
    "The hill forts of the whole of Wales, by the Royal Commission’s aerial archaeologist.",
    "Bryngaerau Cymru gyfan, gan archaeolegydd awyr y Comisiwn Brenhinol."),
   (_B, "Leslie Alcock", "Dinas Powys: An Iron Age, Dark Age and Early Medieval Settlement in Glamorgan", "University of Wales Press, Cardiff, 1963",
    "The report of the digs of 1954–58 on the hill above Dinas Powys.",
    "Adroddiad cloddio 1954–58 ar y bryn uwchben Dinas Powys."),
   (_B, "A. H. A. Hogg", "Garn Boduan and Tre’r Ceiri: excavations at two Caernarvonshire hill-forts", "Archaeological Journal, 1960",
    "The digs of the 1950s on the two great stone forts of Llŷn.",
    "Cloddio’r 1950au ar ddwy gaer gerrig fawr Llŷn."),
   (_B, "Ewan Campbell, Andy Seaman, Alan Lane and Gordon Noble", "A new chronology for the Welsh hillfort of Dinas Powys", "Antiquity 97 (2023), pp. 1548–1563",
    "New radiocarbon dates for the court on the hill: the sixth and seventh centuries.",
    "Dyddiadau radiocarbon newydd i’r llys ar y bryn: y chweched a’r seithfed ganrif.",
    "https://doi.org/10.15184/aqy.2023.156"),
   (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "Coflein", "the national record of the historic sites of Wales",
    "The records of every hill fort on this page, with plans and air photographs.",
    "Cofnodion pob bryngaer ar y dudalen hon, gyda chynlluniau a lluniau o’r awyr.",
    "https://coflein.gov.uk/"),
   (_W, "Gary Lock and Ian Ralston", "Atlas of Hillforts of Britain and Ireland", "University of Oxford, 2017",
    "The map of all 4,147 hill forts of Britain and Ireland.",
    "Y map o bob un o’r 4,147 o fryngaerau ym Mhrydain ac Iwerddon.",
    "https://hillforts.arch.ox.ac.uk/"),
 ]),
}

# ---------------------------------------------------------------- the sources beside the claims (cites.py adds them)


def _src(key, short_en, short_cy, t, by_en, by_cy, en, cy, url=None, lang="en"):
    return key, dict(short=(short_en, short_cy), t=t, by=(by_en, by_cy), note=(en, cy), url=url, lang=lang)


_RC = ("Royal Commission on the Ancient and Historical Monuments of Wales, Coflein",
       "Comisiwn Brenhinol Henebion Cymru, Coflein")
CITES = dict([
    _src("hf-coflein-caercaradog", "Coflein", "Coflein", "Caer Caradog (NPRN 303453)", *_RC,
         "A later prehistoric hillfort crowning an isolated mountain spur above the Cerrigydrudion valley basin (Conwy, formerly Denbighshire): an irregular oval enclosure defined by a massive rampart and ditch with a counterscarp bank beyond; partly excavated in 1963 and 1964, when no structures were found apart from the ramparts and no gateway, which raised doubts about calling it a hillfort as such; features may have been missed. Scheduled by Cadw as Pen-y-Gaer Camp (Caer Caradog).",
         "Bryngaer o ddiwedd y cyfnod cynhanesyddol ar ben ysbardun mynydd unig uwchben pant Cerrigydrudion (Conwy, Sir Ddinbych gynt): lloc hirgrwn afreolaidd â rhagfur a ffos anferth a chlawdd allanol y tu hwnt; cloddiwyd rhannau ohoni yn 1963 a 1964, ond ni chafwyd adeiladau heblaw’r rhagfuriau na phorth, a barodd amau a oedd yn fryngaer o gwbl; efallai i nodweddion gael eu methu. Heneb gofrestredig gan Cadw dan yr enw Pen-y-Gaer Camp (Caer Caradog).",
         url="https://coflein.gov.uk/en/site/303453"),
    _src("hf-coflein-boduan", "Coflein", "Coflein", "Garn Boduan (NPRN 95271)", *_RC,
         "A great hill-top enclosure above Nefyn defined by two successive stone-walled ramparts, with an inner ‘citadel’ on the summit; Cadw schedules it as a hillfort of at least three phases with an impressive number of round huts inside, and two more settlements on the east and south slopes.",
         "Lloc mawr ar ben bryn uwchben Nefyn wedi’i ffinio gan ddau ragfur â muriau cerrig, y naill ar ôl y llall, gyda ‘chadarnle’ mewnol ar y copa; mae Cadw yn ei chofrestru fel bryngaer o dri chyfnod o leiaf, â nifer drawiadol o gytiau crwn y tu mewn, a dau anheddiad arall ar y llethrau dwyreiniol a deheuol.",
         url="https://coflein.gov.uk/en/site/95271"),
    _src("hf-inv-boduan", "RCAHMW Inventory, no. 1524", "Rhestr y Comisiwn, rhif 1524", "(1524) Garn Boduan",
         "Royal Commission, Caernarvonshire Inventory, vol. III (1964), on crwydro.co.uk", "Y Comisiwn Brenhinol, Rhestr Sir Gaernarfon, cyf. III (1964), ar crwydro.co.uk",
         "The defences enclose about 170 round huts; a small fort on the summit, of late- or post-Roman date, its wall dated by excavation (Hogg, 1954) to late- or post-Roman times.",
         "Mae’r amddiffynfeydd yn amgáu tua 170 o gytiau crwn; caer fach ar y copa, o ddiwedd cyfnod y Rhufeiniaid neu wedi hynny, a’i mur wedi’i ddyddio drwy gloddio (Hogg, 1954) i ddiwedd cyfnod y Rhufeiniaid neu wedi hynny.",
         url="http://crwydro.co.uk/boduan/?page_id=52"),
    _src("hf-coflein-fadryn", "Coflein", "Coflein", "Carn Fadryn (NPRN 95275)", *_RC,
         "Crowning the summit are the remains of an Iron Age hillfort and a medieval castle; the castle can almost certainly be identified as the ‘castle of the sons of Owain’ mentioned in 1188 as newly built, one of a group of early stone castles of Gwynedd raised as an expression of a prince’s power and lordship in the unsettled years after the death of Owain Gwynedd in 1170.",
         "Ar y copa mae olion bryngaer o Oes yr Haearn a chastell canoloesol; gellir uniaethu’r castell bron yn sicr â ‘chastell meibion Owain’ y sonnir amdano yn 1188 fel castell newydd, un o grŵp o gestyll cerrig cynnar Gwynedd a godwyd i ddangos grym ac arglwyddiaeth tywysog yn y blynyddoedd ansefydlog wedi marw Owain Gwynedd yn 1170.",
         url="https://coflein.gov.uk/en/site/95275"),
    _src("hf-gerald-madryn", "Gerald, 1188", "Gerallt, 1188", "The Itinerary through Wales, book II, chapter 6",
         "Gerald of Wales, translated by Sir Richard Colt Hoare; Project Gutenberg", "Gerallt Gymro, cyfieithiad Syr Richard Colt Hoare; Project Gutenberg",
         "Near the Traeth Mawr and Traeth Bychan two stone castles had newly been built: Deudraeth, belonging to the sons of Conan, and Carn Madryn, ‘the property of the sons of Owen’, on the headland of Lleyn.",
         "Ger y Traeth Mawr a’r Traeth Bychan roedd dau gastell cerrig newydd eu codi: Deudraeth, eiddo meibion Cynan, a Charn Fadryn, ‘eiddo meibion Owain’, ar benrhyn Llŷn.",
         url="https://www.gutenberg.org/ebooks/1148"),
    _src("hf-her-penygaer", "Archwilio", "Archwilio", "Pen y Gaer Hillfort, Llanbedr y Cennin (PRN 663)",
         "Heneb, the Trust for Welsh Archaeology, Historic Environment Record", "Heneb, Ymddiriedolaeth Archaeoleg Cymru, y Cofnod Amgylchedd Hanesyddol",
         "A later prehistoric hillfort of the first millennium BC, a scheduled monument, whose complex defences show long use and more than one remodelling; up to three ramparts on the south and west, the inner built entirely of stone and enclosing the whole fort; outside the outer rampart on the south and west, and at the entrance, two areas set with pointed stones (chevaux-de-frise).",
         "Bryngaer o’r mileniwm cyntaf CC, heneb gofrestredig, a’i hamddiffynfeydd cymhleth yn dangos defnydd hir ac ailwampio fwy nag unwaith; hyd at dri rhagfur ar y de a’r gorllewin, y mewnol wedi’i godi’n gyfan gwbl o gerrig ac yn amgáu’r gaer gyfan; y tu allan i’r rhagfur allanol ar y de a’r gorllewin, ac wrth y fynedfa, dwy ardal o gerrig pigfain wedi’u gosod yn y ddaear (chevaux-de-frise).",
         url="https://archwilio.org.uk/her/chi3/report/page.php?watprn=GAT663"),
    _src("hf-amgueddfa-emrys", "Amgueddfa Cymru", "Amgueddfa Cymru", "Early medieval pottery from Dinas Emrys hillfort, Beddgelert",
         "Amgueddfa Cymru – Museum Wales, Collections Online", "Amgueddfa Cymru, Casgliadau Ar-lein",
         "Finds from the excavation of Dinas Emrys hillfort, 1954–1956: a wall sherd of a two-handled amphora in Mediterranean Bi(v) ware, and a roundel cut from a plate of Mediterranean type, stamped with a circular design including the Chi-Rho and the surviving omega of alpha and omega.",
         "Darganfyddiadau o gloddio bryngaer Dinas Emrys, 1954–1956: darn o ochr amffora ddwy ddolen o grochenwaith Bi(v) o Fôr y Canoldir, a chylch wedi’i dorri o blât o fath Môr y Canoldir, wedi’i stampio â chynllun crwn sy’n cynnwys y Chi-Rho a’r omega sydd ar ôl o’r alffa a’r omega.",
         url="https://museum.wales/collections/online/object/40fa783d-882e-33f0-bc81-21ce302b7fa7"),
    _src("hf-snyder-deganwy", "Internet Archaeology 3", "Internet Archaeology 3", "Gazetteer of sub-Roman sites: Degannwy",
         "Christopher Snyder, Internet Archaeology 3 (1997)", "Christopher Snyder, Internet Archaeology 3 (1997)",
         "Alcock’s digs of 1961–66 found coins from Gallienus (260–68) to Valens (364–78), fourth-century Roman pottery and imported pottery, which argues for occupation in the early sixth century.",
         "Cafodd cloddio Alcock yn 1961–66 ddarnau arian o Gallienus (260–68) hyd Valens (364–78), crochenwaith Rhufeinig o’r bedwaredd ganrif a chrochenwaith wedi’i fewnforio, sy’n awgrymu bod pobl yno yn gynnar yn y chweched ganrif.",
         url="https://intarch.ac.uk/journal/issue3/snyder/gaznew.html"),
    _src("hf-gat-deganwy", "Gwynedd Archaeological Trust", "Ymddiriedolaeth Archaeolegol Gwynedd", "Degannwy Castle, Degannwy, Conwy (Report 781)",
         "Gwynedd Archaeological Trust, now part of Heneb", "Ymddiriedolaeth Archaeolegol Gwynedd, rhan o Heneb bellach",
         "Alcock found traces of early medieval buildings under the thirteenth-century castle, especially on the western hill; Roman pottery may show very late Roman and post-Roman activity from the fourth into the fifth century; Deganwy is traditionally linked with Maelgwn Gwynedd, the sixth-century king of Gwynedd.",
         "Cafodd Alcock olion adeiladau o’r Oesoedd Canol cynnar dan y castell o’r drydedd ganrif ar ddeg, yn enwedig ar y bryn gorllewinol; gall crochenwaith Rhufeinig ddangos gweithgarwch o ddiwedd cyfnod y Rhufeiniaid ac wedi hynny, o’r bedwaredd ganrif i’r bumed; yn ôl traddodiad mae Degannwy yn gysylltiedig â Maelgwn Gwynedd, brenin Gwynedd yn y chweched ganrif.",
         url="http://www.walesher1974.org/her/groups/GAT/media/GAT_Reports/GATreport_781_compressed.pdf"),
    _src("hf-seaman-dinaspowys", "Antiquity, 2023", "Antiquity, 2023", "A new chronology for the Welsh hillfort of Dinas Powys",
         "Ewan Campbell, Andy Seaman, Alan Lane and Gordon Noble, Antiquity 97 (2023), with the Current Archaeology summary",
         "Ewan Campbell, Andy Seaman, Alan Lane a Gordon Noble, Antiquity 97 (2023), gyda chrynodeb Current Archaeology",
         "Dug by Leslie Alcock in 1953–58, Dinas Powys gave the largest group of post-Roman (fifth to seventh century) finds from Wales, among them Mediterranean pottery, glass from the Continent and signs of fine metalworking; the (re)occupation of hilltops was a distinctive feature of post-Roman Europe in the fifth to seventh centuries; all the new radiocarbon dates fall in the fifth to seventh centuries, the modelling placing the start of activity about 510–600 and its end about 590–680; the main defences are early medieval, not Norman; the strategic siting gave control over the land around.",
         "Wedi’i chloddio gan Leslie Alcock yn 1953–58, rhoddodd Dinas Powys y casgliad mwyaf o ddarganfyddiadau ôl-Rufeinig (y bumed i’r seithfed ganrif) yng Nghymru, yn eu plith grochenwaith o Fôr y Canoldir, gwydr o’r Cyfandir ac olion gwaith metel cain; roedd byw ar ben bryniau (eto) yn nodwedd arbennig o Ewrop wedi Rhufain yn y bumed i’r seithfed ganrif; mae pob dyddiad radiocarbon newydd yn y bumed i’r seithfed ganrif, gyda’r gweithgarwch yn dechrau tua 510–600 ac yn dod i ben tua 590–680; mae’r prif amddiffynfeydd yn perthyn i’r Oesoedd Canol cynnar, nid i’r Normaniaid; roedd ei safle yn rhoi rheolaeth dros y tir o’i chwmpas.",
         url="https://doi.org/10.15184/aqy.2023.156"),
])
