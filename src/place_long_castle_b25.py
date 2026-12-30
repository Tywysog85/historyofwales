"""Seven group C castles, one shorter (five-minute) page each (Ifan, 7 December 2026: one shorter page for each group C
castle, English and Cymraeg). File b25: Castell Deudraeth by Portmeirion (new place "castell-deudraeth"), Castell Du at
Sennybridge, also called Rhyd-y-briw (new place "castell-du-sennybridge"), Castell Glas at Maesglas, Newport (new place
"castell-glas"), Castell Gronw by Bala (new place "castell-gronw"), Castell Gwallter at Llanfihangel Genau'r Glyn (new
place "castell-gwallter"), Castell Llanddeiniolen (new place "castell-llanddeiniolen") and Castell Llwyn Bedw at
Llanfihangel-ar-Arth (new place "castell-llwyn-bedw"). None of the seven had a place page, LONG, GROW or ADD entry before,
so nothing was taken out of other files. Same format as src/place_long.py.

New sources, prefix cb25-, each opened and read on 8 December 2026: Cadw's scheduled monument reports (RecordNumber ids
1761, 2414, 2469, 1826, 3489, 2096 and 2097); the Gatehouse gazetteer records 40, 94, 136, 199, 507, 508 and 546, which
quote Coflein, the Welsh archaeological trusts' records and Cadw; J. E. Lloyd, A History of Wales (1911), vols. I and II;
Brut y Tywysogion, ed. John Williams ab Ithel (1860); Gerald of Wales, The Itinerary and Description of Wales (Everyman,
1908); Samuel Lewis, A Topographical Dictionary of Wales (1849, British History Online); William Coxe, An Historical Tour
in Monmouthshire (1801); Theophilus Jones, A History of the County of Brecknock (1909 edition); John Lloyd, The Great
Forest of Brecknock (1905). Older checked keys reused: g23-cadw-castelldeudraeth and g23-portmeirion.
Left out for want of a source that could be opened: the RCAHMW county inventories for Merioneth (1921), Carmarthenshire
(1917) and Caernarvonshire (1960), the Brycheiniog papers of D. J. C. King on Castell Du, and the Littere Wallie letters
of Einion Sais (known here only through Coflein's summary on Gatehouse).
"""
from person_long_common import src

LONG, CITES = {}, {}

_AO = "https://archive.org/details/"
_BHO = "https://www.british-history.ac.uk/topographical-dict/wales/"
_GH = "https://www.gatehouse-gazetteer.info/Welshsites/"
_SAM = "https://cadwpublic-api.azurewebsites.net/reports/sam/FullReport?lang=en&id="


def _s(key, short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url):
    CITES[key] = src(short_en, short_cy, title, by_en, by_cy, note_en, note_cy, url=url)


_LLOYD = ("J. E. Lloyd (London: Longmans, Green, 1911); Internet Archive", "J. E. Lloyd (Llundain: Longmans, Green, 1911); Internet Archive")
_LEWIS = ("Samuel Lewis (London, 1849); British History Online", "Samuel Lewis (Llundain, 1849); British History Online")
_BRUT = ("ed. and trans. John Williams ab Ithel (London: Longman, 1860); Internet Archive",
         "gol. a chyf. John Williams ab Ithel (Llundain: Longman, 1860); Internet Archive")
_GER = ("Gerald of Wales, trans. Sir Richard Colt Hoare (Everyman’s Library, 1908); Internet Archive",
        "Gerallt Gymro, cyf. Syr Richard Colt Hoare (Everyman’s Library, 1908); Internet Archive")
_CADW = ("Cadw, scheduled monument report", "Cadw, adroddiad heneb gofrestredig")
_GHBY = ("Philip Davis, The Gatehouse gazetteer of medieval castles", "Philip Davis, gasetïr cestyll canoloesol Gatehouse")
_L1 = "https://archive.org/stream/historyofwalesfr01lloyuoft/historyofwalesfr01lloyuoft_djvu.txt"
_L2 = "https://archive.org/stream/historyofwalesfr02lloyuoft/historyofwalesfr02lloyuoft_djvu.txt"
_BT = _AO + "brutytywysogiono00cara"
_GI = _AO + "itinerarythroug00girauoft"

# ---------- shared ----------
_s("cb25-lloyd-1262", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 730–731: Llywelyn ap Gruffudd in Maelienydd and Brycheiniog, 1262–3", *_LLOYD,
   "At the end of 1262 the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys (29 November); before Christmas "
   "Llywelyn had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne; ‘Llywelyn then pushed on for "
   "Brecknock and soon had the whole lordship at his feet’, even in Ystrad Yw, ‘until his border was but a few miles from "
   "Abergavenny’; at the end of February 1263 Peter of Montfort resisted at Abergavenny ‘a Welsh host, led by Gronw ab "
   "Ednyfed and the princes of South Wales’.",
   "Ar ddiwedd 1262 cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefnllys (29 Tachwedd); cyn y Nadolig roedd "
   "Llywelyn wedi cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras; ‘aeth Llywelyn ymlaen wedyn am Frycheiniog’ a "
   "chyn hir roedd yr arglwyddiaeth gyfan wrth ei draed, hyd yn oed yn Ystrad Yw, ‘nes nad oedd ei ffin ond ychydig filltiroedd "
   "o’r Fenni’; ar ddiwedd Chwefror 1263 gwrthsafodd Peter de Montfort yn y Fenni ‘lu Cymreig dan arweiniad Gronw ab Ednyfed a "
   "thywysogion y De’.", _L2)

# ---------- Castell Gwallter ----------
_s("cb25-cadw-gwallter", "Cadw, Castell Gwallter", "Cadw, Castell Gwallter", "Castell Gwallter (scheduled monument CD005)", *_CADW,
   "A motte and bailey castle: a circular flat-topped motte with fine views to the east, 32–33 m across and about 4.5 m high, "
   "with a U-shaped ditch 8 m wide and a counterscarp bank; it would have been crowned by a great timber tower; a small bailey "
   "about 38 m by 28 m on the north, the site of the lord’s hall; signs of a much larger court on the east, roughly 80–100 m by "
   "126–135 m, which ‘would suit the dignity of the main castle of a lordship’ and held assemblies of lesser lords; established "
   "by the Anglo-Normans about 1110 as the centre of the lordship of the commote of Geneu’r Glyn; destroyed in 1135 and last "
   "heard of in 1153; perhaps replaced by Domen Las, the castle of Abereinion; some 50 m south-west of St Michael’s Church.",
   "Castell mwnt a beili: mwnt crwn â phen gwastad a golygfeydd braf tua’r dwyrain, 32–33 m ar draws a thua 4.5 m o uchder, gyda "
   "ffos ar ffurf U 8 m o led a chlawdd allanol; byddai tŵr pren mawr ar ei ben; beili bach tua 38 m wrth 28 m ar y gogledd, safle "
   "neuadd yr arglwydd; olion cwrt llawer mwy ar y dwyrain, tua 80–100 m wrth 126–135 m, a fyddai’n gweddu i urddas prif gastell "
   "arglwyddiaeth ac a ddaliai gynulliadau o fân arglwyddi; fe’i codwyd gan yr Eingl-Normaniaid tua 1110 yn ganolfan arglwyddiaeth "
   "cwmwd Genau’r Glyn; fe’i dinistriwyd yn 1135 a chlywir amdano ddiwethaf yn 1153; efallai i Domen Las, castell Abereinion, gymryd "
   "ei le; tua 50 m i’r de-orllewin o Eglwys Sant Mihangel.", _SAM + "1826")
_s("cb25-lloyd-penweddig", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, pp. 257–258: Penweddig and its commotes", *_LLOYD,
   "Penweddig, also called ‘Y Cantref Gwarthaf’, the uppermost cantref of Ceredigion, had the Ystwyth as its southern border and "
   "held three commotes: Geneu’r Glyn north of the Clarach, Perfedd between the Clarach and the Rheidol, and Creuddyn between "
   "the Rheidol and the Ystwyth; ‘Forts and castles of all ages were dotted over this border land between North and South "
   "Wales’.",
   "Roedd gan Benweddig, a elwid hefyd ‘Y Cantref Gwarthaf’, cantref uchaf Ceredigion, afon Ystwyth yn ffin ddeheuol, a thri "
   "chwmwd ynddo: Genau’r Glyn i’r gogledd o’r Clarach, Perfedd rhwng y Clarach a’r Rheidol, a Chreuddyn rhwng y Rheidol a’r "
   "Ystwyth; roedd caerau a chestyll o bob oes yn britho’r gororau hyn rhwng y Gogledd a’r De.", _L1)
_s("cb25-lloyd-debec", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 426–427 and notes: Gilbert fitz Richard and his castles in Ceredigion", *_LLOYD,
   "Henry I gave Gilbert fitz Richard his opportunity in 1110, and Gilbert took the whole of the four cantrefs and built two castles, ‘the one … over against Llanbadarn, near the mouth of the river called the Ystwyth, and the other near the mouth of the Teifi’, at Cardigan; ‘at the end of "
   "the reign Walter de Bec had a castle in Geneu’r Glyn, near the church of Llanfihangel’; Richard de la Mare, Humphrey and "
   "Stephen had others; ‘to no quarter of Wales did the title of “a land of castles” more truly appertain than to Ceredigion’. "
   "Note: the Annales Cambriae (MS. B) under 1136 name ‘castello Walteri de Bek’; the parish’s other name, Llanfihangel Castell "
   "Gwallter, shows where it stood; ‘Walterus de Beco’ appears in the Pipe Roll of 31 Henry I, and he held land under Earl "
   "Ferrers.",
   "Rhoddodd Harri I ei gyfle i Gilbert fitz Richard yn 1110, a chymerodd Gilbert y pedwar cantref i gyd a chodi dau gastell, un gyferbyn â Llanbadarn ger aber afon Ystwyth a’r llall ger aber afon Teifi, yn Aberteifi; ar ddiwedd y "
   "deyrnasiad roedd gan Walter de Bec gastell yng Ngenau’r Glyn, ger eglwys Llanfihangel; roedd gan Richard de la Mare, Humphrey "
   "a Stephen rai eraill; ni pherthynai’r teitl ‘gwlad y cestyll’ yn well i unrhyw ran o Gymru nag i Geredigion. Nodyn: mae "
   "Annales Cambriae (llsgr. B) dan 1136 yn enwi ‘castello Walteri de Bek’; mae enw arall y plwyf, Llanfihangel Castell Gwallter, "
   "yn dangos ble safai; mae ‘Walterus de Beco’ yn Rhôl Bib 31 Harri I, a daliai dir dan yr Iarll Ferrers.", _L2)
_s("cb25-brut-1135", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, the year 1135, pp. 158–159", *_BRUT,
   "Richard son of Gilbert was slain by Morgan son of Owain; then Owain and Cadwaladr, sons of Gruffudd ap Cynan, led a large "
   "army into Ceredigion, ‘two noble and two generous kings; two dauntless ones; two brave lions … the defenders of the poor; "
   "the slayers of the foes’; ‘They on the first onset burned the castle of Walter de Bec’ (Welsh text: ‘alosgassant gastell "
   "Gwallter’), then burned the castle of Aberystwyth, and with Hywel ap Maredudd, Madog ab Idnerth and the two sons of Hywel "
   "burned the castles of Richard de la Mare, Dinerth and Caerwedros; at the close of the year they came again with about six "
   "thousand foot and two thousand one hundred horsemen in armour.",
   "Lladdwyd Richard fab Gilbert gan Forgan ab Owain; yna arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan, lu mawr i "
   "Geredigion, ‘deu arderchawc vrenhin a deu haelon … deu lew dewron … amdiffynnwyr y tlodyon; llofrudyon y gelynyon’; ‘ar "
   "yruthur gyntaf a losgassant gastell Gwallter’, yna llosgi castell Aberystwyth, a chyda Hywel ap Maredudd, Madog ab Idnerth a "
   "dau fab Hywel llosgi cestyll Richard de la Mare, Dinerth a Chaerwedros; ar ddiwedd y flwyddyn daethant eto gyda thua chwe "
   "mil o wŷr traed a dwy fil a chant o farchogion arfog.", _BT)
_s("cb25-lloyd-1151", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, p. 504 and note: Hywel ab Owain and his castle at Llanfihangel", *_LLOYD,
   "The conquests of Owain and Cadwaladr left Ceredigion with the house of Gwynedd; Cadwaladr held it between the Aeron and the "
   "Dyfi and Hywel ab Owain between the Aeron and the Teifi; in 1150 Hywel took his cousin Cadfan’s land and castle and was lord "
   "of the whole province; Cadell, Maredudd and Rhys, sons of Gruffudd ap Rhys, took from him all south of the Aeron, and in "
   "1151 won most of northern Ceredigion and rebuilt Ystrad Meurig, but ‘did not succeed at this time in capturing Hywel’s "
   "chief castle at Llanfihangel’. Note: the Brut’s ‘Castell a oed ympenn gwern yn llan vihangel’; Pen y Wern is close to the "
   "village of Llanfihangel Geneu’r Glyn.",
   "Gadawodd concwestau Owain a Chadwaladr Geredigion yn nwylo tŷ Gwynedd; daliai Cadwaladr y tir rhwng Aeron a Dyfi a Hywel ab "
   "Owain y tir rhwng Aeron a Theifi; yn 1150 cymerodd Hywel dir a chastell ei gefnder Cadfan a bu’n arglwydd y dalaith gyfan; "
   "cymerodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, bopeth i’r de o Aeron oddi arno, ac yn 1151 enillasant y rhan "
   "fwyaf o ogledd Ceredigion ac ailgodi Ystrad Meurig, ond ni lwyddasant y pryd hwnnw i gipio prif gastell Hywel yn "
   "Llanfihangel. Nodyn: ‘Castell a oed ympenn gwern yn llan vihangel’ y Brut; mae Pen y Wern yn agos at bentref Llanfihangel "
   "Genau’r Glyn.", _L2)
_s("cb25-brut-1150", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, the year 1150, p. 179", *_BRUT,
   "‘Cadell and Maredudd and Rhys, the sons of Gruffudd, son of Rhys, took the whole of Ceredigion from Howel, son of Owain, "
   "except one castle that was at Pengwern in Llanvihangel’; then they took the castle of Llanrhystud after long fighting.",
   "Cymerodd Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, Geredigion gyfan oddi ar Hywel ab Owain ‘eithr un castell a oedd "
   "ym Mhengwern yn Llanfihangel’; yna cipio castell Llanrhystud wedi ymladd hir.", _BT)
_s("cb25-lewis-genaurglyn", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "Llanvihangel-Geneu’r-Glyn, or Llanvihangel-Castell-Gwalter", *_LEWIS,
   "A parish 5 miles north-east of Aberystwyth on the shore, bounded on the north by the Dyfi, which divides Cardiganshire from "
   "Merioneth and North from South Wales; the causeway Sarn Cynfelyn runs out into the bay; a small fort on a lofty eminence "
   "near the church, called Castell Gwalter, ‘from which the parish derives a portion of its second name’, was destroyed by "
   "Cadwaladr and Owain Gwynedd, sons of Gruffudd ap Cynan, who also took Aberystwyth; ‘the earthworks of which are almost "
   "uninjured’; the parish is supposed to be the burial place of the bard Taliesin, in a cist-vaen on Pen Sarn Ddu called Gwely "
   "Taliesin, ‘Taliesin’s bed’.",
   "Plwyf 5 milltir i’r gogledd-ddwyrain o Aberystwyth ar lan y môr, a’r Dyfi yn ffin iddo ar y gogledd, yn gwahanu sir Aberteifi "
   "a Meirionnydd a’r Gogledd a’r De; mae Sarn Cynfelyn yn rhedeg allan i’r bae; caer fechan ar fryn uchel ger yr eglwys, o’r enw "
   "Castell Gwallter, y daw rhan o ail enw’r plwyf ohoni, a ddinistriwyd gan Gadwaladr ac Owain Gwynedd, meibion Gruffudd ap Cynan, "
   "a gipiodd Aberystwyth hefyd; mae’r gwrthgloddiau bron yn gyfan; tybir mai yn y plwyf y claddwyd y bardd Taliesin, mewn cist "
   "faen ar Ben Sarn Ddu o’r enw Gwely Taliesin.", _BHO + "pp129-147")

LONG["castell-gwallter"] = dict(
    en=[
        "Castell Gwallter, ‘Walter’s Castle’, is a great castle mound on a hill beside the church of Llanfihangel Genau’r Glyn, a few miles north of Aberystwyth.[[cite:cb25-cadw-gwallter,cb25-lewis-genaurglyn]] It was raised about 1110 as the head of the commote of Genau’r Glyn.[[cite:cb25-cadw-gwallter]] In 1136 the sons of Gruffudd ap Cynan burned it in the first rush of their great campaign in Ceredigion, and its name has stayed with the parish ever since.[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "|| Stands | On a hill some 50 metres south-west of St Michael’s Church, Llanfihangel Genau’r Glyn[[cite:cb25-cadw-gwallter]]",
        "|| Commote | Genau’r Glyn, in the cantref of Penweddig[[cite:cb25-lloyd-penweddig,cb25-cadw-gwallter]]",
        "|| Raised | About 1110[[cite:cb25-cadw-gwallter]]",
        "|| Burned | 1136, by Owain and Cadwaladr, sons of Gruffudd ap Cynan[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "|| Protected | Scheduled monument CD005[[cite:cb25-cadw-gwallter]]",
        "## The Commote Between the Clarach and the Dyfi",
        "The old cantref of Penweddig was the northern end of Ceredigion. Its southern border was the river Ystwyth, and it held three commotes. Genau’r Glyn lay north of the Clarach, Perfedd lay between the Clarach and the Rheidol, and Creuddyn between the Rheidol and the Ystwyth.[[cite:cb25-lloyd-penweddig]] J. E. Lloyd wrote that forts and castles of all ages were dotted over this border land between North and South Wales.[[cite:cb25-lloyd-penweddig]]",
        "Genau’r Glyn is a parish of sea and mountain. Samuel Lewis described it in 1849 as lying on the shore, with the Dyfi on its northern side. That river divides Cardiganshire from Merioneth, and it was the boundary between North and South Wales.[[cite:cb25-lewis-genaurglyn]] Out in the bay runs the long causeway of stones called Sarn Cynfelyn.[[cite:cb25-lewis-genaurglyn]]",
        "The parish was proud of an older name, too. Lewis wrote that it was held to be the resting place of the great poet Taliesin, in a stone chest on the mountain of Pen Sarn Ddu called Gwely Taliesin, ‘Taliesin’s Bed’.[[cite:cb25-lewis-genaurglyn]] So the castle stands in a land of poets as well as soldiers.",
        "-> person-taliesin.html | Taliesin, chief of bards",
        "## Gilbert’s Land of Castles",
        "In 1110 King Henry I gave Ceredigion to Gilbert fitz Richard, of the family later known as the Clares. Gilbert took all four cantrefs and brought many followers with him, and he gave them lordships of their own.[[cite:cb25-lloyd-debec]] To hold his prize he built two castles of his own, one near the mouth of the Ystwyth over against Llanbadarn, and the other at the mouth of the Teifi, at Cardigan.[[cite:cb25-lloyd-debec]] One of his followers was Walter de Bec, who had a castle in Genau’r Glyn near the church of Llanfihangel.[[cite:cb25-lloyd-debec]] A man called ‘Walterus de Beco’ appears in the royal accounts of the time, and he held land in England under Earl Ferrers.[[cite:cb25-lloyd-debec]]",
        "Other lords built in the same way. Richard de la Mare had a castle in the middle of the county, a certain Humphrey had one in the valley of the Cletwr, and a certain Stephen had another.[[cite:cb25-lloyd-debec]] Lloyd judged that no part of Wales deserved the name ‘a land of castles’ more than Ceredigion in those years.[[cite:cb25-lloyd-debec]]",
        "The castle took its name from Walter, and the parish took it in turn. Its church is dedicated to St Michael, and the parish was long known as Llanfihangel Castell Gwallter as well as Llanfihangel Genau’r Glyn.[[cite:cb25-lloyd-debec,cb25-lewis-genaurglyn]] That second name is how historians know where Walter’s castle stood.[[cite:cb25-lloyd-debec]]",
        "## A Mound for a Timber Tower",
        "What survives is a fine earthwork castle. The mound is round and flat-topped, 32 to 33 metres across and about 4.5 metres high, with fine views to the east.[[cite:cb25-cadw-gwallter]] A U-shaped ditch 8 metres wide runs round it, with a bank outside the ditch.[[cite:cb25-cadw-gwallter]] In its day a great timber tower would have stood on the top, with a strong fence of timber along the outer bank.[[cite:cb25-cadw-gwallter]]",
        "On the north side lies a small court, or bailey, about 38 by 28 metres, closed by a bank with traces of a ditch beyond it. Here the lord’s hall and its offices would have stood.[[cite:cb25-cadw-gwallter]] East of the mound there are signs of a much larger court, roughly 80 to 100 metres one way and 126 to 135 metres the other, marked mostly by slopes in the ground.[[cite:cb25-cadw-gwallter]]",
        "Cadw’s report says that so large an enclosure would suit the dignity of the chief castle of a lordship, and that it could have held gatherings of the lesser lords of the district.[[cite:cb25-cadw-gwallter]] The church is only about 50 metres away, and the two may be of the same age.[[cite:cb25-cadw-gwallter]]",
        "## The Sons of Gruffudd ap Cynan, 1136",
        "In 1136 the whole of Wales rose. Richard, the son of Gilbert, was killed by Morgan ab Owain, and then Owain and Cadwaladr, the sons of Gruffudd ap Cynan of Gwynedd, led a great army into Ceredigion.[[cite:cb25-brut-1135]] The Welsh chronicle sets these events under 1135, and the Latin annals under 1136, the year historians follow.[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "Brut y Tywysogion, the Chronicle of the Princes, praises the two brothers in some of its proudest words. They were ‘two noble and two generous kings; two dauntless ones; two brave lions’, and ‘the defenders of the poor; the slayers of the foes’.[[cite:cb25-brut-1135]]",
        "Then the chronicle tells what they did first. ‘They on the first onset burned the castle of Walter de Bec.’[[cite:cb25-brut-1135]] In the Welsh text the words are ‘a losgassant gastell Gwallter’, the very name the place still bears.[[cite:cb25-brut-1135]] Next they fought against the castle of Aberystwyth and burned it.[[cite:cb25-brut-1135]]",
        "With Hywel ap Maredudd, Madog ab Idnerth and the two sons of Hywel, they burned the castles of Richard de la Mare, of Dinerth and of Caerwedros, and went home.[[cite:cb25-brut-1135]] At the close of the year they came back with about six thousand foot soldiers and two thousand one hundred horsemen in armour, and Gruffudd ap Rhys joined them.[[cite:cb25-brut-1135]] That second campaign brought the great Welsh victory at Crug Mawr, near Cardigan, where only the castle of Cardigan itself held out.[[cite:ct-lloyd-1136]]",
        "-> battle-crug-mawr.html | The battle of Crug Mawr, 1136",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Prince of Gwynedd",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, King of Gwynedd",
        "## Hywel ab Owain’s Castle at Llanfihangel",
        "After 1136 Ceredigion was held by the house of Gwynedd. Cadwaladr ruled the land between the Aeron and the Dyfi, and Hywel ab Owain Gwynedd, the warrior poet, ruled the land between the Aeron and the Teifi.[[cite:cb25-lloyd-1151]] In 1150 Hywel took over his cousin Cadfan’s land and castle, and so became lord of the whole province.[[cite:cb25-lloyd-1151]]",
        "Then the princes of Deheubarth claimed their own. The brothers Cadell, Maredudd and Rhys, sons of Gruffudd ap Rhys, took from Hywel all that he held south of the Aeron, and then won most of the north as well.[[cite:cb25-lloyd-1151]] The chronicle says that they took the whole of Ceredigion from Hywel ‘except one castle that was at Pengwern in Llanvihangel’.[[cite:cb25-brut-1150]]",
        "Lloyd called this Hywel’s chief castle at Llanfihangel, and he noted that Pen y Wern lies close to the village of Llanfihangel Genau’r Glyn.[[cite:cb25-lloyd-1151]] Cadw’s record of Castell Gwallter says that the castle is last heard of in 1153.[[cite:cb25-cadw-gwallter]] The youngest of those three brothers was Rhys ap Gruffudd, who grew up to be the Lord Rhys, the greatest prince of the south.",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, the warrior poet",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "## Castell Gwallter Today",
        "The castle may have been replaced later by Domen Las, the castle of Abereinion near the Dyfi.[[cite:cb25-cadw-gwallter]] Its own mound was left on the hill above the church. Lewis wrote in 1849 that its earthworks were almost uninjured.[[cite:cb25-lewis-genaurglyn]]",
        "Today it is a scheduled monument, protected by law as a castle of national importance.[[cite:cb25-cadw-gwallter]] It is a well-preserved earthwork castle, and its story is told in two languages at once. A Norman lord gave it his name, and the Welsh chronicle remembers the princes who burned it.",
        "## More to Read",
        "-> town-aberystwyth.html | Aberystwyth",
        "-> event-victory-at-crug-mawr.html | Victory at Crug Mawr",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Twmpath castell mawr ar fryn wrth ymyl eglwys Llanfihangel Genau’r Glyn, ychydig filltiroedd i’r gogledd o Aberystwyth, yw Castell Gwallter.[[cite:cb25-cadw-gwallter,cb25-lewis-genaurglyn]] Fe’i codwyd tua 1110 yn bencadlys cwmwd Genau’r Glyn.[[cite:cb25-cadw-gwallter]] Yn 1136 llosgodd meibion Gruffudd ap Cynan ef yn rhuthr cyntaf eu hymgyrch fawr yng Ngheredigion, ac mae ei enw wedi aros gyda’r plwyf byth oddi ar hynny.[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "|| Saif | Ar fryn tua 50 metr i’r de-orllewin o Eglwys Sant Mihangel, Llanfihangel Genau’r Glyn[[cite:cb25-cadw-gwallter]]",
        "|| Cwmwd | Genau’r Glyn, yng nghantref Penweddig[[cite:cb25-lloyd-penweddig,cb25-cadw-gwallter]]",
        "|| Codwyd | Tua 1110[[cite:cb25-cadw-gwallter]]",
        "|| Llosgwyd | 1136, gan Owain a Chadwaladr, meibion Gruffudd ap Cynan[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "|| Gwarchodaeth | Heneb gofrestredig CD005[[cite:cb25-cadw-gwallter]]",
        "## Y Cwmwd Rhwng y Clarach a’r Dyfi",
        "Hen gantref Penweddig oedd pen gogleddol Ceredigion. Afon Ystwyth oedd ei ffin ddeheuol, ac roedd tri chwmwd ynddo. Roedd Genau’r Glyn i’r gogledd o’r Clarach, Perfedd rhwng y Clarach a’r Rheidol, a Chreuddyn rhwng y Rheidol a’r Ystwyth.[[cite:cb25-lloyd-penweddig]] Ysgrifennodd J. E. Lloyd fod caerau a chestyll o bob oes yn britho’r gororau hyn rhwng y Gogledd a’r De.[[cite:cb25-lloyd-penweddig]]",
        "Plwyf y môr a’r mynydd yw Genau’r Glyn. Disgrifiodd Samuel Lewis ef yn 1849 fel plwyf ar lan y môr, a’r Dyfi ar ei ochr ogleddol. Mae’r afon honno’n gwahanu sir Aberteifi a Meirionnydd, a hi oedd y ffin rhwng y Gogledd a’r De.[[cite:cb25-lewis-genaurglyn]] Allan yn y bae mae sarn hir o gerrig o’r enw Sarn Cynfelyn.[[cite:cb25-lewis-genaurglyn]]",
        "Roedd y plwyf yn falch o enw hŷn hefyd. Ysgrifennodd Lewis y credid mai yno y gorweddai’r bardd mawr Taliesin, mewn cist faen ar fynydd Pen Sarn Ddu o’r enw Gwely Taliesin.[[cite:cb25-lewis-genaurglyn]] Felly saif y castell mewn gwlad beirdd yn ogystal â milwyr.",
        "-> person-taliesin.html | Taliesin, pen beirdd",
        "## Gwlad Cestyll Gilbert",
        "Yn 1110 rhoddodd y Brenin Harri I Geredigion i Gilbert fitz Richard, o’r teulu a adwaenid wedyn fel y Clariaid. Cymerodd Gilbert y pedwar cantref i gyd a daeth â llawer o ddilynwyr gydag ef, a rhoddodd iddynt arglwyddiaethau eu hunain.[[cite:cb25-lloyd-debec]] I ddal ei ennill cododd ddau gastell ei hun, un ger aber yr Ystwyth gyferbyn â Llanbadarn, a’r llall yn aber y Teifi, yn Aberteifi.[[cite:cb25-lloyd-debec]] Un o’i ddilynwyr oedd Walter de Bec, a chanddo gastell yng Ngenau’r Glyn ger eglwys Llanfihangel.[[cite:cb25-lloyd-debec]] Mae gŵr o’r enw ‘Walterus de Beco’ yng nghyfrifon y brenin yr adeg honno, a daliai dir yn Lloegr dan yr Iarll Ferrers.[[cite:cb25-lloyd-debec]]",
        "Cododd arglwyddi eraill yn yr un modd. Roedd gan Richard de la Mare gastell yng nghanol y sir, gan ryw Humphrey un yn nyffryn y Cletwr, a chan ryw Stephen un arall.[[cite:cb25-lloyd-debec]] Barnai Lloyd nad oedd unrhyw ran o Gymru’n haeddu’r enw ‘gwlad y cestyll’ yn fwy na Cheredigion yn y blynyddoedd hynny.[[cite:cb25-lloyd-debec]]",
        "Cafodd y castell ei enw gan Walter, a’r plwyf ei enw gan y castell. Mae’r eglwys wedi’i chysegru i Sant Mihangel, a bu’r plwyf yn cael ei alw’n Llanfihangel Castell Gwallter yn ogystal â Llanfihangel Genau’r Glyn am amser maith.[[cite:cb25-lloyd-debec,cb25-lewis-genaurglyn]] Yr ail enw hwnnw sy’n dangos i haneswyr ble safai castell Walter.[[cite:cb25-lloyd-debec]]",
        "## Twmpath i Dŵr Pren",
        "Yr hyn sy’n aros yw castell pridd gwych. Mae’r twmpath yn grwn a’i ben yn wastad, 32 i 33 metr ar draws a thua 4.5 metr o uchder, gyda golygfeydd braf tua’r dwyrain.[[cite:cb25-cadw-gwallter]] Mae ffos ar ffurf U, 8 metr o led, yn rhedeg o’i amgylch, gyda chlawdd y tu allan i’r ffos.[[cite:cb25-cadw-gwallter]] Yn ei ddydd byddai tŵr pren mawr wedi sefyll ar y pen, gyda ffens gref o bren ar hyd y clawdd allanol.[[cite:cb25-cadw-gwallter]]",
        "Ar yr ochr ogleddol mae cwrt bach, neu feili, tua 38 wrth 28 metr, wedi’i gau gan glawdd gydag olion ffos y tu hwnt iddo. Yma y safai neuadd yr arglwydd a’i swyddfeydd.[[cite:cb25-cadw-gwallter]] I’r dwyrain o’r twmpath mae olion cwrt llawer mwy, tua 80 i 100 metr un ffordd a 126 i 135 metr y ffordd arall, wedi’i nodi gan lethrau yn y tir gan mwyaf.[[cite:cb25-cadw-gwallter]]",
        "Dywed adroddiad Cadw y byddai lloc mor fawr yn gweddu i urddas prif gastell arglwyddiaeth, ac y gallai ddal cynulliadau o fân arglwyddi’r fro.[[cite:cb25-cadw-gwallter]] Dim ond tua 50 metr i ffwrdd mae’r eglwys, ac efallai fod y ddau o’r un oed.[[cite:cb25-cadw-gwallter]]",
        "## Meibion Gruffudd ap Cynan, 1136",
        "Yn 1136 cododd Cymru gyfan. Lladdwyd Richard, mab Gilbert, gan Forgan ab Owain, ac yna arweiniodd Owain a Chadwaladr, meibion Gruffudd ap Cynan o Wynedd, lu mawr i Geredigion.[[cite:cb25-brut-1135]] Mae’r cronicl Cymraeg yn gosod y digwyddiadau hyn dan 1135, a’r blwyddnodion Lladin dan 1136, y flwyddyn a ddilynir gan haneswyr.[[cite:cb25-brut-1135,cb25-lloyd-debec]]",
        "Mae Brut y Tywysogion yn canmol y ddau frawd yn rhai o’i eiriau balchaf. Roeddynt yn ‘deu arderchawc vrenhin a deu haelon’, yn ‘deu lew dewron’, ac yn ‘amdiffynnwyr y tlodyon; llofrudyon y gelynyon’.[[cite:cb25-brut-1135]]",
        "Yna mae’r cronicl yn adrodd beth a wnaethant gyntaf. ‘Ar yruthur gyntaf a losgassant gastell Gwallter.’[[cite:cb25-brut-1135]] Dyna’r union enw sydd ar y lle o hyd.[[cite:cb25-brut-1135]] Nesaf ymladdasant yn erbyn castell Aberystwyth a’i losgi.[[cite:cb25-brut-1135]]",
        "Gyda Hywel ap Maredudd, Madog ab Idnerth a dau fab Hywel, llosgasant gestyll Richard de la Mare, Dinerth a Chaerwedros, a mynd adref.[[cite:cb25-brut-1135]] Ar ddiwedd y flwyddyn daethant yn ôl gyda thua chwe mil o wŷr traed a dwy fil a chant o farchogion arfog, ac ymunodd Gruffudd ap Rhys â hwy.[[cite:cb25-brut-1135]] Dyna’r ail ymgyrch a ddaeth â buddugoliaeth fawr y Cymry yng Nghrug Mawr, ger Aberteifi, lle mai dim ond castell Aberteifi ei hun a ddaliodd allan.[[cite:ct-lloyd-1136]]",
        "-> battle-crug-mawr.html | Brwydr Crug Mawr, 1136",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Tywysog Gwynedd",
        "-> person-gruffudd-ap-cynan.html | Gruffudd ap Cynan, Brenin Gwynedd",
        "## Castell Hywel ab Owain yn Llanfihangel",
        "Wedi 1136 daliwyd Ceredigion gan dŷ Gwynedd. Rheolai Cadwaladr y tir rhwng Aeron a Dyfi, a Hywel ab Owain Gwynedd, y tywysog-fardd, y tir rhwng Aeron a Theifi.[[cite:cb25-lloyd-1151]] Yn 1150 cymerodd Hywel dir a chastell ei gefnder Cadfan, a daeth felly’n arglwydd y dalaith gyfan.[[cite:cb25-lloyd-1151]]",
        "Yna hawliodd tywysogion Deheubarth eu tir eu hunain. Cymerodd y brodyr Cadell, Maredudd a Rhys, meibion Gruffudd ap Rhys, bopeth a ddaliai Hywel i’r de o Aeron, ac yna ennill y rhan fwyaf o’r gogledd hefyd.[[cite:cb25-lloyd-1151]] Dywed y cronicl iddynt gymryd Ceredigion gyfan oddi ar Hywel ‘eithr un castell a oedd ym Mhengwern yn Llanfihangel’.[[cite:cb25-brut-1150]]",
        "Galwodd Lloyd hwn yn brif gastell Hywel yn Llanfihangel, a nododd fod Pen y Wern yn agos at bentref Llanfihangel Genau’r Glyn.[[cite:cb25-lloyd-1151]] Dywed cofnod Cadw am Gastell Gwallter mai yn 1153 y clywir amdano ddiwethaf.[[cite:cb25-cadw-gwallter]] Yr ieuengaf o’r tri brawd hynny oedd Rhys ap Gruffudd, a dyfodd i fod yn Arglwydd Rhys, tywysog mwyaf y De.",
        "-> person-hywel-ab-owain.html | Hywel ab Owain Gwynedd, y tywysog-fardd",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "## Castell Gwallter Heddiw",
        "Efallai i Domen Las, castell Abereinion ger y Dyfi, gymryd lle’r castell yn ddiweddarach.[[cite:cb25-cadw-gwallter]] Gadawyd ei dwmpath ei hun ar y bryn uwchben yr eglwys. Ysgrifennodd Lewis yn 1849 fod ei wrthgloddiau bron yn gyfan.[[cite:cb25-lewis-genaurglyn]]",
        "Heddiw mae’n heneb gofrestredig, wedi’i gwarchod gan y gyfraith fel castell o bwys cenedlaethol.[[cite:cb25-cadw-gwallter]] Mae’n gastell pridd sydd wedi’i gadw’n dda, ac adroddir ei stori mewn dwy iaith ar unwaith. Rhoddodd arglwydd Normanaidd ei enw iddo, ac mae’r cronicl Cymraeg yn cofio’r tywysogion a’i llosgodd.",
        "## Rhagor i’w Ddarllen",
        "-> town-aberystwyth.html | Aberystwyth",
        "-> event-victory-at-crug-mawr.html | Buddugoliaeth Crug Mawr",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Deudraeth ----------
_s("cb25-gerald-deudraeth", "Gerald of Wales, 1188", "Gerallt Gymro, 1188", "The Itinerary through Wales, book II, chapter VI (Everyman edition, p. 115)", *_GER,
   "‘We continued our journey over the Traeth Mawr, and Traeth Bachan, that is, the greater and the smaller arm of the sea, "
   "where two stone castles have newly been erected; one called Deudraeth, belonging to the sons of Conan, situated in "
   "Evionyth, towards the northern mountains; the other named Carn Madryn, the property of the sons of Owen, built on the other "
   "side of the river towards the sea, on the head-land Lleyn.’ ‘Traeth, in the Welsh language, signifies a tract of sand "
   "flooded by the tides, and left bare when the sea ebbs.’ That night they slept at Nefyn, on the eve of Palm Sunday.",
   "‘Aethom ymlaen ar ein taith dros y Traeth Mawr a’r Traeth Bychan, sef y fraich fwy a’r fraich lai o’r môr, lle codwyd dau "
   "gastell carreg o’r newydd; un o’r enw Deudraeth, eiddo meibion Cynan, yn Eifionydd, tua’r mynyddoedd gogleddol; a’r llall o’r "
   "enw Carn Fadryn, eiddo meibion Owain, ar ochr arall yr afon tua’r môr, ar benrhyn Llŷn.’ Mae ‘traeth’ yn Gymraeg yn golygu "
   "tir tywod a orlifir gan y llanw ac a adewir yn noeth pan dry’r trai. Y noson honno cysgasant yn Nefyn, noswyl Sul y Blodau.", _GI)
_s("cb25-gerald-cynan", "Gerald of Wales, 1188", "Gerallt Gymro, 1188", "The Itinerary through Wales, book II, chapter V (Everyman edition, pp. 113–114)", *_GER,
   "Crossing the Dyfi, ‘we entered the land of the sons of Conan, or Merionyth’; they slept at Tywyn, and early next morning "
   "‘Gruffydd son of Conan came to meet us, humbly and devoutly asking pardon for having so long delayed his attention to the "
   "archbishop’; they lay at Llanfair in Ardudwy; ‘The next morning, the youngest son of Conan, named Meredyth, met us at the "
   "passage of a bridge, attended by his people’, and seeing that a young friend’s cloak was too thin for the cross to be sewn "
   "on, ‘with a flood of tears, threw him down his own’. The editor’s note: this Gruffydd was son of Cynan ab Owain Gwynedd; "
   "he died in 1200 and was buried in a monk’s cowl in the abbey of Conwy.",
   "Wedi croesi’r Dyfi, ‘daethom i dir meibion Cynan, sef Meirionnydd’; cysgasant yn Nhywyn, a’r bore wedyn daeth Gruffudd ap "
   "Cynan i’w cyfarfod, gan ofyn yn ostyngedig am faddeuant am oedi cyhyd cyn talu sylw i’r archesgob; arosasant yn Llanfair yn "
   "Ardudwy; y bore wedyn cyfarfu mab ieuengaf Cynan, Maredudd, â hwy wrth groesi pont, gyda’i bobl, a chan weld bod clogyn "
   "cyfaill ifanc yn rhy denau i wnïo’r groes arno, taflodd ei glogyn ei hun ato ‘gyda llif o ddagrau’. Nodyn y golygydd: mab "
   "Cynan ab Owain Gwynedd oedd y Gruffudd hwn; bu farw yn 1200 a’i gladdu mewn cwcwll mynach yn abaty Conwy.", _GI)
_s("cb25-lloyd-cynan", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 588–589: the sons of Cynan and the young Llywelyn", *_LLOYD,
   "About 1190 the sons of Cynan drove Rhodri out of Anglesey; in 1193 he returned with men from Man, but before the year was "
   "out the sons of Cynan had ejected him again; in 1194 Llywelyn ‘had the friendly aid of Gruffydd and Maredudd ap Cynan’, "
   "and together they defeated David in a hard battle at the mouth of the Conwy; afterwards ‘Gruffydd, the elder of the two "
   "sons of Cynan, bore rule in Anglesey, Arfon, Arllechwedd and Lleyn’, while ‘the younger brother, Maredudd, no doubt "
   "received Meirionydd and lands to the north’.",
   "Tua 1190 gyrrodd meibion Cynan Rodri o Fôn; yn 1193 dychwelodd gyda gwŷr o Fanaw, ond cyn diwedd y flwyddyn roedd meibion "
   "Cynan wedi’i fwrw allan eto; yn 1194 cafodd Llywelyn gymorth cyfeillgar Gruffudd a Maredudd ap Cynan, a gyda’i gilydd "
   "trechasant Ddafydd mewn brwydr galed yn aber Conwy; wedyn rheolai Gruffudd, yr hynaf o feibion Cynan, ym Môn, Arfon, "
   "Arllechwedd a Llŷn, tra cafodd y brawd iau, Maredudd, Feirionnydd a thiroedd i’r gogledd.", _L2)
_s("cb25-lloyd-1200", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 612–613: Llywelyn ab Iorwerth and the sons of Cynan, 1200–1202", *_LLOYD,
   "‘In 1200 his cousin Gruffydd ap Cynan died, having in his last hours … donned the habit of a monk in the new Cistercian "
   "abbey of Aberconwy’; Llywelyn took Arfon, Anglesey and Arllechwedd; the next year he took Lleyn, held by Maredudd ap Cynan, "
   "who was driven to his southern lordship of Meirionydd; ‘In 1202 he lost even this, being supplanted by his nephew, Hywel ap "
   "Gruffydd’, and Llywelyn held full authority ‘from the Dovey to the Dee’.",
   "Yn 1200 bu farw ei gefnder Gruffudd ap Cynan, wedi gwisgo abid mynach yn ei oriau olaf yn abaty Sistersaidd newydd Aberconwy; "
   "cymerodd Llywelyn Arfon, Môn ac Arllechwedd; y flwyddyn wedyn cymerodd Lŷn, a ddelid gan Faredudd ap Cynan, a yrrwyd i’w "
   "arglwyddiaeth ddeheuol ym Meirionnydd; yn 1202 collodd hyd yn oed honno i’w nai, Hywel ap Gruffudd, a daliai Llywelyn awdurdod "
   "llawn o’r Dyfi i’r Ddyfrdwy.", _L2)
_s("cb25-gh-aberia", "Gatehouse, Castell Aber Iâ", "Gatehouse, Castell Aber Iâ", "Castell Gwain Goch, Penrhyndeudraeth (The Gatehouse Record, no. 508)", *_GHBY,
   "Quoting Coflein (Louise Barker, RCAHMW, 2008): the scant remains of Castell Aber Iâ stand at the south-western tip of a "
   "rocky ridge in the woodland called Y Gwyllt, west of Portmeirion village; a level rock platform some 20 m by 26 m on which a "
   "stone tower once stood, with crags 6–7 m high on three sides and a rock-cut ditch and counterscarp bank on the north; small "
   "lengths of dry-stone walling suggest a curtain wall and a gate reached by a bridge; demolished in the mid-nineteenth century "
   "by a tenant of the Aber Iâ estate; the tower was described as semicircular and some 4 m across; the Campanile in Portmeirion "
   "bears a plaque recording that it was built of the castle’s stone; the site is now ‘Castle Rock’, with battlemented walling "
   "by Clough Williams-Ellis in the 1960s and a gazebo of 1983; often associated with Gerald’s Deudraeth; likely one of a "
   "cluster of early stone castles in Gwynedd at the end of the twelfth century, with Carn Fadryn and Dinas Emrys, built ‘as an "
   "expression of a Prince’s power and lordship’ after the death of Owain Gwynedd in 1170.",
   "Gan ddyfynnu Coflein (Louise Barker, CBHC, 2008): saif olion prin Castell Aber Iâ ar ben de-orllewinol crib greigiog yn y coed "
   "o’r enw Y Gwyllt, i’r gorllewin o bentref Portmeirion; llwyfan craig gwastad tua 20 m wrth 26 m lle safai tŵr carreg gynt, gyda "
   "chreigiau 6–7 m o uchder ar dair ochr a ffos wedi’i thorri yn y graig a chlawdd allanol ar y gogledd; mae darnau bach o waliau "
   "sych yn awgrymu llenfur a phorth a gyrhaeddid dros bont; fe’i chwalwyd yng nghanol y bedwaredd ganrif ar bymtheg gan denant "
   "ystad Aber Iâ; disgrifiwyd y tŵr yn hanner crwn a thua 4 m ar draws; mae plac ar y Campanile ym Mhortmeirion yn cofnodi iddo "
   "gael ei godi o gerrig y castell; ‘Castle Rock’ yw’r safle bellach, gyda muriau bylchog gan Clough Williams-Ellis yn y 1960au a "
   "gasebo o 1983; fe’i cysylltir yn aml â Deudraeth Gerallt; un, yn ôl pob tebyg, o glwstwr o gestyll carreg cynnar yng Ngwynedd "
   "ar ddiwedd y ddeuddegfed ganrif, gyda Charn Fadryn a Dinas Emrys, a godwyd i fynegi grym ac arglwyddiaeth tywysog wedi marw "
   "Owain Gwynedd yn 1170.", _GH + "508.html")
_s("cb25-lewis-traethau", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "Llanvihangel-y-Traethau", *_LEWIS,
   "The parish takes its name from its church and from its place on the Traeth Bach, the estuary of the Dwyryd; it includes a "
   "tract on the north side called Penrhyn-Deudraeth, ‘which is very thickly inhabited’; ‘In that part of the parish called "
   "Penrhyn-Deudraeth is said to have stood a castle belonging to one of the sons of Owain Gwynedd’; in the churchyard is a "
   "stone inscribed ‘Hic est sepulcrum Wleder matris Odelev, qui primum edificavit hanc ecclesiam, in tempore Wini regis’.",
   "Daw enw’r plwyf o’i eglwys ac o’i le ar y Traeth Bach, aber y Ddwyryd; mae’n cynnwys darn ar yr ochr ogleddol o’r enw "
   "Penrhyndeudraeth, a oedd yn boblog iawn; ‘yn y rhan o’r plwyf a elwir Penrhyn-Deudraeth dywedir y safai castell a berthynai i "
   "un o feibion Owain Gwynedd’; yn y fynwent mae carreg ac arni’r arysgrif ‘Hic est sepulcrum Wleder matris Odelev, qui primum "
   "edificavit hanc ecclesiam, in tempore Wini regis’.", _BHO + "pp129-147")

LONG["castell-deudraeth"] = dict(
    en=[
        "Castell Deudraeth, ‘the castle of the two beaches’, takes its name from the headland between the Traeth Mawr and the Traeth Bach, where Portmeirion stands today.[[cite:cb25-gerald-deudraeth,g23-portmeirion]] In 1188 Gerald of Wales saw a stone castle of that name, newly built by the sons of Cynan ab Owain Gwynedd.[[cite:cb25-gerald-deudraeth]] Its stones were carried away long ago, but its name lives on in a castellated Victorian mansion on the Portmeirion estate.[[cite:cb25-gh-aberia,g23-cadw-castelldeudraeth]]",
        "|| First named | 1188, by Gerald of Wales[[cite:cb25-gerald-deudraeth]]",
        "|| Built by | The sons of Cynan ab Owain Gwynedd[[cite:cb25-gerald-deudraeth,cb25-gerald-cynan]]",
        "|| The castle rock | Castell Aber Iâ, in the woods west of Portmeirion village[[cite:cb25-gh-aberia]]",
        "|| The mansion | Castell Deudraeth, listed building 4841, Grade II[[cite:g23-cadw-castelldeudraeth]]",
        "## Two Sands and a Headland",
        "Two great estuaries meet the sea below Eryri here. The Traeth Mawr, the great sands, and the Traeth Bach, the little sands, are tidal flats that fill with the sea and empty again twice a day.[[cite:cb25-gerald-deudraeth]] Gerald explained the word for his readers: ‘Traeth, in the Welsh language, signifies a tract of sand flooded by the tides, and left bare when the sea ebbs.’[[cite:cb25-gerald-deudraeth]]",
        "Between them runs the headland of Penrhyndeudraeth, ‘the headland of the two beaches’. In 1849 Samuel Lewis counted it as part of the parish of Llanfihangel-y-Traethau, which took its name from its church of St Michael and from the sands of the Traeth Bach.[[cite:cb25-lewis-traethau]] He noted that this part of the parish was ‘very thickly inhabited’.[[cite:cb25-lewis-traethau]]",
        "-> town-penrhyndeudraeth.html | Penrhyndeudraeth",
        "## Gerald Crosses the Sands, 1188",
        "In Lent 1188 Archbishop Baldwin and Gerald of Wales rode north through Wales to win men for the crusade. Crossing the Dyfi, Gerald wrote, ‘we entered the land of the sons of Conan, or Merionyth’.[[cite:cb25-gerald-cynan]] They slept at Tywyn, and early the next morning ‘Gruffydd son of Conan came to meet us, humbly and devoutly asking pardon for having so long delayed his attention to the archbishop’.[[cite:cb25-gerald-cynan]]",
        "That night they lay at Llanfair in Ardudwy. The next morning ‘the youngest son of Conan, named Meredyth, met us at the passage of a bridge, attended by his people’.[[cite:cb25-gerald-cynan]] One of his young friends took the cross, and Maredudd saw that the friend’s cloak was too thin and plain for the cross to be sewn on it. ‘With a flood of tears’, Gerald wrote, he ‘threw him down his own’.[[cite:cb25-gerald-cynan]]",
        "Then they came to the sands. ‘We continued our journey over the Traeth Mawr, and Traeth Bachan,’ Gerald wrote, ‘where two stone castles have newly been erected; one called Deudraeth, belonging to the sons of Conan, situated in Evionyth, towards the northern mountains; the other named Carn Madryn, the property of the sons of Owen, built on the other side of the river towards the sea, on the head-land Lleyn.’[[cite:cb25-gerald-deudraeth]] That night they slept at Nefyn, on the eve of Palm Sunday.[[cite:cb25-gerald-deudraeth]]",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "## The Sons of Cynan",
        "Cynan was a son of Owain Gwynedd, the great prince of Gwynedd who died in 1170. His sons were Gruffudd and Maredudd, the two men Gerald met on the road.[[cite:cb25-gerald-cynan,cb25-gh-aberia]] In the years after 1188 they were among the strongest men in Gwynedd. About 1190 they drove their uncle Rhodri out of Anglesey, and when he came back with help from the Isle of Man in 1193, they turned him out again before the year was over.[[cite:cb25-lloyd-cynan]]",
        "In 1194 the young Llywelyn ab Iorwerth, their cousin, rose to win his share of Gwynedd. J. E. Lloyd wrote that he ‘had the friendly aid of Gruffydd and Maredudd ap Cynan’, and together they beat Dafydd ab Owain in a hard-fought battle at the mouth of the Conwy.[[cite:cb25-lloyd-cynan]] After that victory Gruffudd ruled Anglesey, Arfon, Arllechwedd and Llŷn, and Maredudd held Meirionnydd and the lands to the north of it.[[cite:cb25-lloyd-cynan]]",
        "Gruffudd ap Cynan died in 1200. In his last hours he put on the habit of a monk in the new Cistercian abbey of Aberconwy, and he was buried there.[[cite:cb25-lloyd-1200,cb25-gerald-cynan]] Llywelyn then took Arfon, Anglesey and Arllechwedd, and the next year he took Llŷn from Maredudd. In 1202 Maredudd’s nephew Hywel ap Gruffudd took Meirionnydd, and Llywelyn’s rule ran from the Dyfi to the Dee.[[cite:cb25-lloyd-1200]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Prince of Gwynedd",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Stone Castles of the Welsh Princes",
        "Deudraeth was one of the first stone castles built by the Welsh. Coflein’s record places it in a small group of early stone castles raised in Gwynedd at the end of the twelfth century, with Carn Fadryn in Llŷn and Dinas Emrys in Eryri.[[cite:cb25-gh-aberia]] These were not built to keep out an enemy from outside. They showed a prince’s power and lordship in the years after the death of Owain Gwynedd, when his kingdom was shared among his sons and grandsons.[[cite:cb25-gh-aberia]]",
        "Samuel Lewis knew the tradition too. In the part of the parish called Penrhyndeudraeth, he wrote, ‘is said to have stood a castle belonging to one of the sons of Owain Gwynedd’.[[cite:cb25-lewis-traethau]]",
        "-> place-dinasemrys.html | Dinas Emrys",
        "## The Castle Rock at Aber Iâ",
        "The place most often linked with Gerald’s castle is a rock in the woods of Y Gwyllt, west of Portmeirion village, at the end of a short rocky ridge.[[cite:cb25-gh-aberia]] It was known as Castell Aber Iâ. On the top is a level platform of rock, some 20 by 26 metres, where a stone tower once stood.[[cite:cb25-gh-aberia]]",
        "Crags 6 to 7 metres high guard three sides of it. On the north, where the ridge runs on, a ditch was cut through the rock, with a bank beyond it.[[cite:cb25-gh-aberia]] Short lengths of dry-stone walling suggest that a curtain wall closed that side, and that the gate was there, reached by a bridge over the ditch.[[cite:cb25-gh-aberia]]",
        "In the nineteenth century the tower was described as half-round and about 4 metres across.[[cite:cb25-gh-aberia]] Then, in the middle of that century, a tenant of the Aber Iâ estate pulled the castle down.[[cite:cb25-gh-aberia]]",
        "## From Aber Iâ to Portmeirion",
        "In 1925 the architect Clough Williams-Ellis bought the Aber Iâ estate and renamed it Portmeirion, ‘Port’ for the coast and ‘Meirion’ for the county.[[cite:g23-portmeirion]] He did not forget the old castle. The Campanile in Portmeirion village carries a plaque recording that it was built from the castle’s stone.[[cite:cb25-gh-aberia]]",
        "The rock itself is now called Castle Rock and is a viewing point. Clough added lengths of battlemented wall at the tip of the ridge in the 1960s, and a round gazebo was set on the eastern edge of the platform in 1983.[[cite:cb25-gh-aberia]]",
        "-> place-portmeirion.html | Portmeirion, the village and its gardens",
        "## The House Called Castell Deudraeth",
        "The name passed to a house as well. About a mile and a quarter north-east of Portmeirion village stands a mansion called Castell Deudraeth, named after the lost castle of the late twelfth century.[[cite:g23-cadw-castelldeudraeth]] It began as an older house, enlarged early in the nineteenth century and then called Bron Eryri.[[cite:g23-cadw-castelldeudraeth]]",
        "In 1841 it was bought by David Williams (1799–1869), a lawyer and landowner who became the first Liberal Member of Parliament for Merioneth. He enlarged it in the 1840s and 1850s, gave it battlements and towers, and renamed it Castell Deudraeth.[[cite:g23-cadw-castelldeudraeth]]",
        "Clough Williams-Ellis bought the house and its parkland after 1931, from the trustees of his uncle, Sir Osmond Williams. He hoped to make it part of Portmeirion, and after years of neglect it was restored and opened as a hotel and restaurant in 2001, seventy-five years after Hotel Portmeirion opened.[[cite:g23-cadw-castelldeudraeth]] In its entrance hall a carved stone fireplace has a knight on one side and a bard on the other.[[cite:g23-cadw-castelldeudraeth]]",
        "## What Deudraeth Tells Us",
        "So the name of one of the first stone castles of the Welsh princes has come down through eight centuries. Gerald saw it new in 1188, Lewis heard of it in 1849, and Portmeirion keeps its memory in stone and in a name.[[cite:cb25-gerald-deudraeth,cb25-lewis-traethau,cb25-gh-aberia]]",
        "## More to Read",
        "-> person-gruffudd-ap-cynan.html | The elder Gruffudd ap Cynan, King of Gwynedd, father of Owain Gwynedd",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Mae Castell Deudraeth yn cael ei enw o’r penrhyn rhwng y Traeth Mawr a’r Traeth Bach, lle saif Portmeirion heddiw.[[cite:cb25-gerald-deudraeth,g23-portmeirion]] Yn 1188 gwelodd Gerallt Gymro gastell carreg o’r enw hwnnw, newydd ei godi gan feibion Cynan ab Owain Gwynedd.[[cite:cb25-gerald-deudraeth]] Cariwyd ei gerrig ymaith ers talwm, ond mae ei enw’n fyw mewn plasty Fictoraidd castellog ar ystad Portmeirion.[[cite:cb25-gh-aberia,g23-cadw-castelldeudraeth]]",
        "|| Enwyd gyntaf | 1188, gan Gerallt Gymro[[cite:cb25-gerald-deudraeth]]",
        "|| Codwyd gan | Feibion Cynan ab Owain Gwynedd[[cite:cb25-gerald-deudraeth,cb25-gerald-cynan]]",
        "|| Craig y castell | Castell Aber Iâ, yn y coed i’r gorllewin o bentref Portmeirion[[cite:cb25-gh-aberia]]",
        "|| Y plasty | Castell Deudraeth, adeilad rhestredig 4841, Gradd II[[cite:g23-cadw-castelldeudraeth]]",
        "## Dau Draeth a Phenrhyn",
        "Mae dwy aber fawr yn cyfarfod â’r môr islaw Eryri yma. Gwastadeddau llanw yw’r Traeth Mawr a’r Traeth Bach, sy’n llenwi â’r môr ac yn gwagio eto ddwywaith y dydd.[[cite:cb25-gerald-deudraeth]] Esboniodd Gerallt y gair i’w ddarllenwyr: mae ‘traeth’ yn Gymraeg, meddai, yn dir tywod a orlifir gan y llanw ac a adewir yn noeth pan dry’r trai.[[cite:cb25-gerald-deudraeth]]",
        "Rhyngddynt mae penrhyn Penrhyndeudraeth, ‘penrhyn y ddau draeth’. Yn 1849 cyfrifai Samuel Lewis ef yn rhan o blwyf Llanfihangel-y-traethau, a gafodd ei enw o’i eglwys i Sant Mihangel ac o dywod y Traeth Bach.[[cite:cb25-lewis-traethau]] Nododd fod y rhan hon o’r plwyf yn boblog iawn.[[cite:cb25-lewis-traethau]]",
        "-> town-penrhyndeudraeth.html | Penrhyndeudraeth",
        "## Gerallt yn Croesi’r Traethau, 1188",
        "Yng Ngrawys 1188 marchogodd yr Archesgob Baldwin a Gerallt Gymro tua’r gogledd drwy Gymru i ennill gwŷr i’r groesgad. Wedi croesi’r Dyfi, ysgrifennodd Gerallt, ‘daethom i dir meibion Cynan, sef Meirionnydd’.[[cite:cb25-gerald-cynan]] Cysgasant yn Nhywyn, a’r bore wedyn daeth Gruffudd ap Cynan i’w cyfarfod, gan ofyn yn ostyngedig am faddeuant am oedi cyhyd cyn talu sylw i’r archesgob.[[cite:cb25-gerald-cynan]]",
        "Y noson honno arosasant yn Llanfair yn Ardudwy. Y bore wedyn cyfarfu mab ieuengaf Cynan, Maredudd, â hwy wrth groesi pont, a’i bobl gydag ef.[[cite:cb25-gerald-cynan]] Cymerodd un o’i gyfeillion ifanc y groes, a gwelodd Maredudd fod clogyn ei gyfaill yn rhy denau a chyffredin i wnïo’r groes arno. ‘Gyda llif o ddagrau’, meddai Gerallt, taflodd ei glogyn ei hun ato.[[cite:cb25-gerald-cynan]]",
        "Yna daethant at y traethau. ‘Aethom ymlaen ar ein taith dros y Traeth Mawr a’r Traeth Bychan,’ ysgrifennodd Gerallt, ‘lle codwyd dau gastell carreg o’r newydd; un o’r enw Deudraeth, eiddo meibion Cynan, yn Eifionydd, tua’r mynyddoedd gogleddol; a’r llall o’r enw Carn Fadryn, eiddo meibion Owain, ar ochr arall yr afon tua’r môr, ar benrhyn Llŷn.’[[cite:cb25-gerald-deudraeth]] Y noson honno cysgasant yn Nefyn, noswyl Sul y Blodau.[[cite:cb25-gerald-deudraeth]]",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "## Meibion Cynan",
        "Mab i Owain Gwynedd, tywysog mawr Gwynedd a fu farw yn 1170, oedd Cynan. Ei feibion oedd Gruffudd a Maredudd, y ddau ŵr a gyfarfu Gerallt ar y ffordd.[[cite:cb25-gerald-cynan,cb25-gh-aberia]] Yn y blynyddoedd wedi 1188 roeddynt ymhlith gwŷr cryfaf Gwynedd. Tua 1190 gyrasant eu hewythr Rhodri o Fôn, a phan ddaeth yn ôl gyda chymorth o Ynys Manaw yn 1193, bwriasant ef allan eto cyn diwedd y flwyddyn.[[cite:cb25-lloyd-cynan]]",
        "Yn 1194 cododd y Llywelyn ab Iorwerth ifanc, eu cefnder, i ennill ei gyfran o Wynedd. Ysgrifennodd J. E. Lloyd iddo gael cymorth cyfeillgar Gruffudd a Maredudd ap Cynan, a gyda’i gilydd trechasant Ddafydd ab Owain mewn brwydr galed yn aber Conwy.[[cite:cb25-lloyd-cynan]] Wedi’r fuddugoliaeth honno rheolai Gruffudd Fôn, Arfon, Arllechwedd a Llŷn, a daliai Maredudd Feirionnydd a’r tiroedd i’r gogledd ohono.[[cite:cb25-lloyd-cynan]]",
        "Bu farw Gruffudd ap Cynan yn 1200. Yn ei oriau olaf gwisgodd abid mynach yn abaty Sistersaidd newydd Aberconwy, ac yno y’i claddwyd.[[cite:cb25-lloyd-1200,cb25-gerald-cynan]] Yna cymerodd Llywelyn Arfon, Môn ac Arllechwedd, a’r flwyddyn wedyn cymerodd Lŷn oddi ar Faredudd. Yn 1202 cymerodd nai Maredudd, Hywel ap Gruffudd, Feirionnydd, ac ymestynnai teyrnas Llywelyn o’r Dyfi i’r Ddyfrdwy.[[cite:cb25-lloyd-1200]]",
        "-> person-owain-gwynedd.html | Owain Gwynedd, Tywysog Gwynedd",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Cestyll Carreg y Tywysogion",
        "Roedd Deudraeth yn un o’r cestyll carreg cyntaf a godwyd gan y Cymry. Mae cofnod Coflein yn ei osod mewn grŵp bach o gestyll carreg cynnar a godwyd yng Ngwynedd ar ddiwedd y ddeuddegfed ganrif, gyda Charn Fadryn yn Llŷn a Dinas Emrys yn Eryri.[[cite:cb25-gh-aberia]] Ni chodwyd y rhain i gadw gelyn o’r tu allan draw. Dangos grym ac arglwyddiaeth tywysog a wnaent yn y blynyddoedd wedi marw Owain Gwynedd, pan rannwyd ei deyrnas rhwng ei feibion a’i wyrion.[[cite:cb25-gh-aberia]]",
        "Roedd Samuel Lewis yn gwybod am y traddodiad hefyd. Yn y rhan o’r plwyf a elwir Penrhyndeudraeth, ysgrifennodd, dywedir y safai castell a berthynai i un o feibion Owain Gwynedd.[[cite:cb25-lewis-traethau]]",
        "-> place-dinasemrys.html | Dinas Emrys",
        "## Craig y Castell yn Aber Iâ",
        "Y lle a gysylltir amlaf â chastell Gerallt yw craig yng nghoed Y Gwyllt, i’r gorllewin o bentref Portmeirion, ar ben crib greigiog fer.[[cite:cb25-gh-aberia]] Castell Aber Iâ oedd ei enw. Ar ei phen mae llwyfan gwastad o graig, tua 20 wrth 26 metr, lle safai tŵr carreg gynt.[[cite:cb25-gh-aberia]]",
        "Mae creigiau 6 i 7 metr o uchder yn gwarchod tair ochr iddi. Ar y gogledd, lle mae’r grib yn parhau, torrwyd ffos drwy’r graig, gyda chlawdd y tu hwnt iddi.[[cite:cb25-gh-aberia]] Mae darnau byr o waliau sych yn awgrymu bod llenfur yn cau’r ochr honno, a bod y porth yno, a gyrhaeddid ar bont dros y ffos.[[cite:cb25-gh-aberia]]",
        "Yn y bedwaredd ganrif ar bymtheg disgrifiwyd y tŵr yn hanner crwn a thua 4 metr ar draws.[[cite:cb25-gh-aberia]] Yna, yng nghanol y ganrif honno, tynnodd tenant ystad Aber Iâ y castell i lawr.[[cite:cb25-gh-aberia]]",
        "## O Aber Iâ i Bortmeirion",
        "Yn 1925 prynodd y pensaer Clough Williams-Ellis ystad Aber Iâ a’i hailenwi’n Portmeirion, ‘Port’ am yr arfordir a ‘Meirion’ am y sir.[[cite:g23-portmeirion]] Nid anghofiodd yr hen gastell. Mae plac ar y Campanile ym mhentref Portmeirion yn cofnodi iddo gael ei godi o gerrig y castell.[[cite:cb25-gh-aberia]]",
        "‘Castle Rock’ yw enw’r graig ei hun bellach, ac mae’n fan i fwynhau’r olygfa. Ychwanegodd Clough ddarnau o fur bylchog ar ben y grib yn y 1960au, a gosodwyd gasebo crwn ar ymyl ddwyreiniol y llwyfan yn 1983.[[cite:cb25-gh-aberia]]",
        "-> place-portmeirion.html | Portmeirion, y pentref a’i erddi",
        "## Y Tŷ o’r Enw Castell Deudraeth",
        "Aeth yr enw i dŷ hefyd. Tua milltir a chwarter i’r gogledd-ddwyrain o bentref Portmeirion saif plasty o’r enw Castell Deudraeth, a enwyd ar ôl y castell coll o ddiwedd y ddeuddegfed ganrif.[[cite:g23-cadw-castelldeudraeth]] Dechreuodd fel tŷ hŷn, a helaethwyd ar ddechrau’r bedwaredd ganrif ar bymtheg ac a elwid bryd hynny’n Bron Eryri.[[cite:g23-cadw-castelldeudraeth]]",
        "Yn 1841 fe’i prynwyd gan David Williams (1799–1869), cyfreithiwr a thirfeddiannwr a ddaeth yn Aelod Seneddol Rhyddfrydol cyntaf Meirionnydd. Helaethodd ef yn y 1840au a’r 1850au, rhoi bylchfuriau a thyrau iddo, a’i ailenwi’n Gastell Deudraeth.[[cite:g23-cadw-castelldeudraeth]]",
        "Prynodd Clough Williams-Ellis y tŷ a’i barcdir wedi 1931, gan ymddiriedolwyr ei ewythr, Syr Osmond Williams. Gobeithiai ei wneud yn rhan o Bortmeirion, ac wedi blynyddoedd o esgeulustod fe’i hadferwyd a’i agor yn westy a bwyty yn 2001, 75 mlynedd ar ôl agor Gwesty Portmeirion.[[cite:g23-cadw-castelldeudraeth]] Yn ei gyntedd mae lle tân carreg cerfiedig, gyda marchog ar un ochr a bardd ar y llall.[[cite:g23-cadw-castelldeudraeth]]",
        "## Yr Hyn a Ddywed Deudraeth Wrthym",
        "Felly mae enw un o gestyll carreg cyntaf tywysogion Cymru wedi dod i lawr drwy wyth canrif. Gwelodd Gerallt ef yn newydd yn 1188, clywodd Lewis amdano yn 1849, ac mae Portmeirion yn cadw’r cof amdano mewn carreg ac mewn enw.[[cite:cb25-gerald-deudraeth,cb25-lewis-traethau,cb25-gh-aberia]]",
        "## Rhagor i’w Ddarllen",
        "-> person-gruffudd-ap-cynan.html | Yr hen Ruffudd ap Cynan, Brenin Gwynedd, tad Owain Gwynedd",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Du, Sennybridge ----------
_s("cb25-cadw-du", "Cadw, Castell Du", "Cadw, Castell Du", "Castell-Du, Sennybridge (scheduled monument BR126)", *_CADW,
   "Castell Du, also known as Rhyd y Briw, on the south-west side of Sennybridge, commands the crossing of the river Senni at "
   "its junction with the Usk; a stone wall 26 m long running east-north-east to west-south-west with a D-shaped tower "
   "projecting from its centre, 6 m in diameter and up to 6 m high; most of the facing stone lost; turf-covered walling to the "
   "west, probably a range, one part 2 m high beside a narrow stone passage into a Second World War pillbox, one of two built "
   "on the site with masonry to mimic the castle walls; ‘thought to have been constructed by Llywelyn ab Gruffudd around "
   "1262’ and possibly the ‘new castle beyond Brecon’ destroyed by the Lord Edward in 1265; the surviving work may belong to a "
   "later castle, as records show the use of Rhyd y Briw into the 1270s.",
   "Saif Castell Du, a elwir hefyd Rhyd y Briw, ar ochr dde-orllewinol Pontsenni, yn rheoli croesfan afon Senni lle mae’n "
   "ymuno â’r Wysg; mur carreg 26 m o hyd yn rhedeg o’r dwyrain-ogledd-ddwyrain i’r gorllewin-de-orllewin gyda thŵr siâp D yn "
   "ymwthio o’i ganol, 6 m ar draws a hyd at 6 m o uchder; collwyd y rhan fwyaf o’r cerrig wyneb; muriau dan dywarch i’r "
   "gorllewin, rhes o adeiladau yn ôl pob tebyg, un rhan 2 m o uchder ger tramwyfa gul o gerrig sy’n arwain i focs pils o’r Ail "
   "Ryfel Byd, un o ddau a godwyd ar y safle â cherrig i ddynwared muriau’r castell; credir iddo gael ei godi gan Lywelyn ap "
   "Gruffudd tua 1262, ac efallai mai ef oedd y ‘castell newydd y tu hwnt i Aberhonddu’ a ddinistriwyd gan yr Arglwydd Edward yn "
   "1265; gall fod y gwaith sy’n aros yn perthyn i gastell diweddarach, gan fod cofnodion yn dangos defnyddio Rhyd y Briw hyd y "
   "1270au.", _SAM + "1761")
_s("cb25-gh-du", "Gatehouse, Castell Du", "Gatehouse, Castell Du", "Castell Du, Sennybridge (The Gatehouse Record, no. 40)", *_GHBY,
   "Quoting Coflein (John Wiles, RCAHMW, 2007): the scanty remains of what is thought to be a thirteenth-century castle "
   "overlooking Sennybridge; a ruinous wall about 26 m long, perhaps part of the southern side of the enclosure, with a D-shaped "
   "tower about 8.5 m across with walls 1.8 m thick, which stood up to 7.6 m high in 1973; perhaps built by Llywelyn ap "
   "Gruffudd from 1262; ‘Einion Sais, a local Welsh lord or prince, dated letters from Rhyd-y-briw in 1271’; its form can be "
   "compared to Dolforwyn and Dinas Brân, ‘both castles built by Welsh princes which feature projecting D-plan towers’; two "
   "south-facing Second World War pillboxes were built into it and camouflaged as the castle remains.",
   "Gan ddyfynnu Coflein (John Wiles, CBHC, 2007): olion prin castell o’r drydedd ganrif ar ddeg, yn ôl pob tebyg, uwchben "
   "Pontsenni; mur adfeiliedig tua 26 m o hyd, rhan o ochr ddeheuol y lloc efallai, gyda thŵr siâp D tua 8.5 m ar draws a’i furiau "
   "1.8 m o drwch, a safai hyd at 7.6 m o uchder yn 1973; efallai i Lywelyn ap Gruffudd ei godi o 1262; dyddiodd Einion Sais, "
   "arglwydd neu dywysog Cymreig lleol, lythyrau o Ryd-y-briw yn 1271; gellir cymharu ei ffurf â Dolforwyn a Dinas Brân, dau "
   "gastell a godwyd gan dywysogion Cymru â thyrau siâp D yn ymwthio allan; codwyd dau focs pils o’r Ail Ryfel Byd yn ei furiau, "
   "wedi’u cuddio fel olion y castell.", _GH + "40.html")
_s("cb25-lewis-devynock", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "Devynock (Defynog)", *_LEWIS,
   "A parish 9 miles west of Brecon, with the townships of Cray, Glyn, Maescar, Senni and Glyn-Tawe, once part of the Great "
   "Forest; the manor of the Great Forest was held by the lords of Brecknock under the crown, and its tenants had to grind their "
   "corn at the lord’s mills, one of them at Senni; ‘On the banks of the river Senni was anciently a small castle, from which "
   "the farm whereon it stood is still called Castell Dû, or “the Black Castle”’, supposed to be the residence of the constable "
   "of the forest and a prison for mountain robbers and offenders against the forest laws; during the rising of Owain Glyndŵr "
   "Henry IV ‘is said to have stayed for some time at the castle’, and a proclamation of pardon was signed at Devynock on 15 "
   "September 1403; the people kept fine flocks of sheep, Welsh ponies and native black cattle on the forest.",
   "Plwyf 9 milltir i’r gorllewin o Aberhonddu, gyda threfgorddau Crai, Glyn, Maes-car, Senni a Glyntawe, a fu’n rhan o’r Fforest "
   "Fawr; daliai arglwyddi Brycheiniog faenor y Fforest Fawr dan y goron, a rhaid oedd i’w thenantiaid falu eu hŷd ym melinau’r "
   "arglwydd, un ohonynt yn Senni; ‘ar lan afon Senni gynt roedd castell bach, ac oddi wrtho gelwir y fferm lle safai yn Gastell "
   "Du hyd heddiw’, a chredid mai cartref cwnstabl y fforest ydoedd a charchar i ladron y mynydd ac i droseddwyr yn erbyn "
   "cyfreithiau’r fforest; yn ystod gwrthryfel Owain Glyndŵr dywedir i Harri IV aros yno am beth amser, ac arwyddwyd cyhoeddiad o "
   "bardwn yn Nefynnog ar 15 Medi 1403; cadwai’r bobl ddiadelloedd braf o ddefaid, merlod Cymreig a gwartheg duon cynhenid ar y "
   "fforest.", _BHO + "pp304-317")
_s("cb25-jones-rhydybriw", "Theophilus Jones, Brecknock", "Theophilus Jones, Brycheiniog", "A History of the County of Brecknock (1909 edition), vol. II, pp. 26–27: the roads of Breconshire", 
   "Theophilus Jones, enlarged by Joseph Russell Bailey, Baron Glanusk (Brecknock: Blissett, Davies, 1909); Internet Archive",
   "Theophilus Jones, wedi’i helaethu gan Joseph Russell Bailey, Barwn Glanusk (Aberhonddu: Blissett, Davies, 1909); Internet Archive",
   "The Roman road, the Julia Strata, ran from Brecon past the Gaer and Aberbran ‘to Rhyd-y-briw, eight miles above Brecon, "
   "where instead of recrossing the Usk it passed the Senni near its fall into the former river’; in the reign of Edward III "
   "the road through the great forest was perhaps newly planned, ‘and perhaps about this time the little fortress of "
   "Rhyd-y-briw was built for the protection of passengers, and garrisoned by some troops of the lord of Brecknock’.",
   "Rhedai’r ffordd Rufeinig, y Julia Strata, o Aberhonddu heibio i’r Gaer ac Aberbrân ‘i Ryd-y-briw, wyth milltir uwchben "
   "Aberhonddu’, lle croesai’r Senni ger ei chymer â’r Wysg; yn nheyrnasiad Edward III efallai i’r ffordd drwy’r fforest fawr gael "
   "ei hailgynllunio, ‘ac efallai tua’r adeg hon y codwyd caer fach Rhyd-y-briw i amddiffyn teithwyr’, gyda milwyr arglwydd "
   "Brycheiniog ynddi.", _AO + "b31366727")
_s("cb25-jlloyd-forest", "John Lloyd, The Great Forest", "John Lloyd, Y Fforest Fawr", "The Great Forest of Brecknock (1905): the forest bounds and the tramroad", 
   "John Lloyd (London: Bedford Press, 1905); Internet Archive", "John Lloyd (Llundain: Bedford Press, 1905); Internet Archive",
   "Theophilus Jones’s note on the bounds of the Great Forest: from the fall of the Camlais into the Usk it ran up the Usk to "
   "its source, ‘being intersected opposite Rhyd y briw by the manor of the little forest’; ‘The tramway from the Drim "
   "Colliery by Penwylt Limestone to Castle Dhu Wharf at Senny bridge was made by Mr. John Christie in 1823’; after Christie’s "
   "failure in 1827 it passed to Thomas Arnott and Robert Mercer, who leased the road ‘between the Drim Colliery and Castell Du "
   "Wharf’ and the limesheds at Castell Du in 1828.",
   "Nodyn Theophilus Jones ar derfynau’r Fforest Fawr: o gymer y Camlais â’r Wysg rhedai i fyny’r Wysg i’w tharddiad, a maenor y "
   "fforest fach yn torri ar ei thraws gyferbyn â Rhyd y briw; gwnaed y dramffordd o lofa’r Drum heibio i galchfaen Penwyllt i "
   "Lanfa Castell Du ym Mhontsenni gan John Christie yn 1823; wedi methiant Christie yn 1827 aeth i Thomas Arnott a Robert Mercer, "
   "a osododd y ffordd rhwng glofa’r Drum a Glanfa Castell Du, a’r siediau calch yng Nghastell Du, ar brydles yn 1828.",
   _AO + "greatforestbrec00lloygoog")

LONG["castell-du-sennybridge"] = dict(
    en=[
        "Castell Du, ‘the Black Castle’, is a broken stone wall and a half-round tower on the south-west side of Sennybridge, above the place where the river Senni runs into the Usk.[[cite:cb25-cadw-du,cb25-lewis-devynock]] Its other name is Rhyd y Briw.[[cite:cb25-cadw-du]] It is thought to have been built by Llywelyn ap Gruffudd, Prince of Wales, around 1262, when his banner was carried through Brycheiniog.[[cite:cb25-cadw-du,cb25-lloyd-1262]]",
        "|| Stands | South-west of Sennybridge, at the meeting of the Senni and the Usk[[cite:cb25-cadw-du]]",
        "|| Other name | Rhyd y Briw[[cite:cb25-cadw-du]]",
        "|| Built | Thought to be about 1262, by Llywelyn ap Gruffudd[[cite:cb25-cadw-du]]",
        "|| Letters dated here | 1271, by Einion Sais[[cite:cb25-gh-du]]",
        "|| Protected | Scheduled monument BR126[[cite:cb25-cadw-du]]",
        "## The Ford Above Brecon",
        "The castle guards a crossing. Cadw’s report says that it commands the crossing of the river Senni where it joins the Usk.[[cite:cb25-cadw-du]] The road had come this way for a very long time. Theophilus Jones, the historian of Breconshire, traced the old Roman road west from Brecon, past the Gaer and Aberbrân, ‘to Rhyd-y-briw, eight miles above Brecon’.[[cite:cb25-jones-rhydybriw]] There, he wrote, it crossed the Senni near its fall into the Usk.[[cite:cb25-jones-rhydybriw]]",
        "To the south lay the Great Forest of Brecknock, the wide upland of the lords of Brecknock. Its boundary ran up the Usk, and opposite Rhyd y Briw it met the manor of the Little Forest.[[cite:cb25-jlloyd-forest]] Samuel Lewis wrote that the whole parish of Defynnog was once part of the Great Forest, and that its people kept fine flocks of sheep, Welsh ponies and native black cattle on the hills.[[cite:cb25-lewis-devynock]]",
        "The forest was a lordship of its own. Lewis explained that the manor of the Great Forest was held by the lords of Brecknock directly under the crown, and that it lay under the forest laws.[[cite:cb25-lewis-devynock]] Its tenants had to bring their corn to be ground at the lord’s mills, and one of those mills stood at Senni, close to the castle.[[cite:cb25-lewis-devynock]] The parish of Defynnog held the townships of Cray, Glyn, Maescar, Senni and Glyntawe, a great stretch of hill and valley on the north side of the forest.[[cite:cb25-lewis-devynock]]",
        "-> town-brecon.html | Brecon",
        "## Llywelyn in Brycheiniog, 1262",
        "In the winter of 1262 Llywelyn ap Gruffudd was at the height of his power. At the end of November the men of Maelienydd took Roger Mortimer’s new castle at Cefnllys, and before Christmas Llywelyn had taken the castles of Bleddfa, Knucklas, Knighton, Norton and Presteigne.[[cite:cb25-lloyd-1262]]",
        "Then, J. E. Lloyd wrote, ‘Llywelyn then pushed on for Brecknock and soon had the whole lordship at his feet’. Even in the far corner of Ystrad Yw his banner was triumphant, ‘until his border was but a few miles from Abergavenny’.[[cite:cb25-lloyd-1262]] Early in 1263 a Welsh host led by Gronw ab Ednyfed and the princes of the south came as far as Abergavenny itself.[[cite:cb25-lloyd-1262]] Gronw was a son of Ednyfed Fychan, and as steward of Gwynedd he was constantly at the prince’s side.[[cite:cb25-lloyd-goronwy]]",
        "Cadw’s report says that Castell Du is thought to have been built by Llywelyn around 1262, in those very years.[[cite:cb25-cadw-du]] A castle at the ford of the Senni would hold the road west from Brecon into the heart of the country he had won.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "-> place-cefnllys-castle.html | Cefnllys Castle",
        "-> place-castell-gronw.html | Castell Gronw, near Bala",
        "## The New Castle Beyond Brecon",
        "The records speak of a ‘new castle beyond Brecon’ that the Lord Edward, the king’s son who later became Edward I, destroyed in 1265. Cadw’s report says that Castell Du may possibly be that castle.[[cite:cb25-cadw-du]] If so, Llywelyn’s new stronghold stood for only two or three years before the English prince’s men threw it down.",
        "Yet the place was not given up. The report adds that the stone walls standing today may belong to a later castle on the same spot, for the records show that Rhyd y Briw was still in use into the 1270s.[[cite:cb25-cadw-du]]",
        "## Einion Sais, 1271",
        "One name comes down from those years. Coflein’s record says that Einion Sais, a local Welsh lord, dated letters from Rhyd-y-briw in 1271.[[cite:cb25-gh-du]] Those letters, written from the ford of the Senni, show a Welsh lord holding his court here in the years when Llywelyn was Prince of Wales.",
        "## A Tower in the Welsh Style",
        "What is left is one wall, about 26 metres long, running from east-north-east to west-south-west. From its middle a D-shaped tower juts out.[[cite:cb25-cadw-du]] Cadw gives the tower as 6 metres across and up to 6 metres high, while Coflein measured it at about 8.5 metres across, with walls 1.8 metres thick, standing up to 7.6 metres high in 1973.[[cite:cb25-cadw-du,cb25-gh-du]]",
        "That D-shaped tower is the mark of the Welsh princes. Coflein’s record compares Castell Du with Dolforwyn and Dinas Brân, ‘both castles built by Welsh princes which feature projecting D-plan towers’.[[cite:cb25-gh-du]] Dolforwyn was Llywelyn’s own castle above the Severn, built in 1273, and when Edward I forbade the work, Llywelyn answered that he needed no king’s leave to build on his own land.[[cite:g02-cadw-dolforwyn]]",
        "Most of the facing stone has gone, leaving the rubble core of the walls showing, though a stretch of good facing survives on the west side.[[cite:cb25-cadw-du]] West of the tower a turf-covered wall marks what was probably a range of buildings, and one part of it still stands 2 metres high.[[cite:cb25-cadw-du]] Most of that walling is hidden under the grass and bushes. Below the tower on the east side, a great block of fallen masonry lies on its side among scattered stones.[[cite:cb25-cadw-du]]",
        "-> place-dolforwyn.html | Dolforwyn Castle",
        "-> place-dinasbran.html | Castell Dinas Brân",
        "## The Black Castle of the Forest",
        "In 1849 Samuel Lewis told a different story of the place. He wrote that ‘on the banks of the river Senni was anciently a small castle, from which the farm whereon it stood is still called Castell Dû, or “the Black Castle”’.[[cite:cb25-lewis-devynock]] In his time it was believed to have been the house of the constable of the forest, and a prison for men who broke the forest laws.[[cite:cb25-lewis-devynock]]",
        "Lewis also recorded that during the rising of Owain Glyndŵr, King Henry IV ‘is said to have stayed for some time at the castle’, and that a proclamation of pardon was signed at Defynnog on 15 September 1403.[[cite:cb25-lewis-devynock]]",
        "Theophilus Jones believed that the ‘little fortress of Rhyd-y-briw’ was built later still, in the fourteenth century, to protect travellers on the road through the forest.[[cite:cb25-jones-rhydybriw]] The Cadw report, with the records of the thirteenth century, links the castle on this spot to Llywelyn, about 1262.[[cite:cb25-cadw-du]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Prince of Wales",
        "## Wharf, Tramroad and Pillbox",
        "The castle gave its name to the busy wharf of the Brecon Forest Tramroad. In 1823 John Christie made a horse-drawn tramway from the Drum colliery, past the limestone at Penwyllt, to ‘Castle Dhu Wharf at Senny bridge’.[[cite:cb25-jlloyd-forest]] When the road was let in 1828, the lease named the line ‘between the Drim Colliery and Castell Du Wharf’ and the limesheds at Castell Du.[[cite:cb25-jlloyd-forest]]",
        "In the Second World War the old walls were made to serve again. Two pillboxes were built on the site, with masonry made to look like the castle walls. One is reached by a narrow stone passage beside the western wall, and the other now stands in a neighbouring garden.[[cite:cb25-cadw-du]] Coflein notes that both faced south and were camouflaged as castle ruins.[[cite:cb25-gh-du]]",
        "-> story-brecon-forest-tramroad.html | The Brecon Forest Tramroad",
        "## Castell Du Today",
        "Today Castell Du is a scheduled monument, protected by law as a castle of national importance.[[cite:cb25-cadw-du]] It stands on the south-west side of the village, still looking over the crossing of the Senni that it was built to guard.[[cite:cb25-cadw-du]] Its single wall and tower are linked by Cadw and Coflein to Llywelyn ap Gruffudd, the last native Prince of Wales.[[cite:cb25-cadw-du,cb25-gh-du]]",
        "## More to Read",
        "-> story-epynt.html | Epynt",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Mur carreg drylliedig a thŵr hanner crwn ar ochr dde-orllewinol Pontsenni yw Castell Du, uwchben y man lle mae afon Senni’n llifo i’r Wysg.[[cite:cb25-cadw-du,cb25-lewis-devynock]] Ei enw arall yw Rhyd y Briw.[[cite:cb25-cadw-du]] Credir iddo gael ei godi gan Lywelyn ap Gruffudd, Tywysog Cymru, tua 1262, pan gariwyd ei faner drwy Frycheiniog.[[cite:cb25-cadw-du,cb25-lloyd-1262]]",
        "|| Saif | I’r de-orllewin o Bontsenni, lle mae’r Senni a’r Wysg yn cwrdd[[cite:cb25-cadw-du]]",
        "|| Enw arall | Rhyd y Briw[[cite:cb25-cadw-du]]",
        "|| Codwyd | Tua 1262 yn ôl y gred, gan Lywelyn ap Gruffudd[[cite:cb25-cadw-du]]",
        "|| Llythyrau a ddyddiwyd yma | 1271, gan Einion Sais[[cite:cb25-gh-du]]",
        "|| Gwarchodaeth | Heneb gofrestredig BR126[[cite:cb25-cadw-du]]",
        "## Y Rhyd Uwchben Aberhonddu",
        "Mae’r castell yn gwarchod croesfan. Dywed adroddiad Cadw ei fod yn rheoli croesfan afon Senni lle mae’n ymuno â’r Wysg.[[cite:cb25-cadw-du]] Roedd y ffordd wedi dod y ffordd hon ers amser maith iawn. Olrheiniodd Theophilus Jones, hanesydd sir Frycheiniog, yr hen ffordd Rufeinig tua’r gorllewin o Aberhonddu, heibio i’r Gaer ac Aberbrân, ‘i Ryd-y-briw, wyth milltir uwchben Aberhonddu’.[[cite:cb25-jones-rhydybriw]] Yno, meddai, croesai’r Senni ger ei chymer â’r Wysg.[[cite:cb25-jones-rhydybriw]]",
        "I’r de roedd Fforest Fawr Brycheiniog, ucheldir eang arglwyddi Brycheiniog. Rhedai ei ffin i fyny’r Wysg, a gyferbyn â Rhyd y Briw cyfarfyddai â maenor y Fforest Fach.[[cite:cb25-jlloyd-forest]] Ysgrifennodd Samuel Lewis fod plwyf Defynnog i gyd unwaith yn rhan o’r Fforest Fawr, a bod ei bobl yn cadw diadelloedd braf o ddefaid, merlod Cymreig a gwartheg duon cynhenid ar y bryniau.[[cite:cb25-lewis-devynock]]",
        "Arglwyddiaeth ar ei phen ei hun oedd y fforest. Esboniodd Lewis fod maenor y Fforest Fawr yn cael ei dal gan arglwyddi Brycheiniog yn uniongyrchol dan y goron, a’i bod dan gyfreithiau’r fforest.[[cite:cb25-lewis-devynock]] Rhaid oedd i’w thenantiaid ddod â’u hŷd i’w falu ym melinau’r arglwydd, ac roedd un o’r melinau hynny yn Senni, yn agos at y castell.[[cite:cb25-lewis-devynock]] Roedd plwyf Defynnog yn cynnwys trefgorddau Crai, Glyn, Maes-car, Senni a Glyntawe, darn mawr o fryn a dyffryn ar ochr ogleddol y fforest.[[cite:cb25-lewis-devynock]]",
        "-> town-brecon.html | Aberhonddu",
        "## Llywelyn ym Mrycheiniog, 1262",
        "Yng ngaeaf 1262 roedd Llywelyn ap Gruffudd ar anterth ei rym. Ddiwedd Tachwedd cipiodd gwŷr Maelienydd gastell newydd Roger Mortimer yng Nghefnllys, a chyn y Nadolig roedd Llywelyn wedi cipio cestyll Bleddfa, Cnwclas, Trefyclo, Norton a Llanandras.[[cite:cb25-lloyd-1262]]",
        "Yna, ysgrifennodd J. E. Lloyd, aeth Llywelyn ymlaen am Frycheiniog, a chyn hir roedd yr arglwyddiaeth gyfan wrth ei draed. Hyd yn oed ym mhen draw Ystrad Yw roedd ei faner yn fuddugol, ‘nes nad oedd ei ffin ond ychydig filltiroedd o’r Fenni’.[[cite:cb25-lloyd-1262]] Yn gynnar yn 1263 daeth llu Cymreig dan arweiniad Gronw ab Ednyfed a thywysogion y De cyn belled â’r Fenni ei hun.[[cite:cb25-lloyd-1262]] Mab i Ednyfed Fychan oedd Gronw, ac fel distain Gwynedd roedd wrth ochr y tywysog yn gyson.[[cite:cb25-lloyd-goronwy]]",
        "Dywed adroddiad Cadw y credir i Gastell Du gael ei godi gan Lywelyn tua 1262, yn yr union flynyddoedd hynny.[[cite:cb25-cadw-du]] Byddai castell wrth ryd y Senni yn dal y ffordd tua’r gorllewin o Aberhonddu i galon y wlad a enillasai.",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "-> place-cefnllys-castle.html | Castell Cefnllys",
        "-> place-castell-gronw.html | Castell Gronw, ger y Bala",
        "## Y Castell Newydd y Tu Hwnt i Aberhonddu",
        "Mae’r cofnodion yn sôn am ‘gastell newydd y tu hwnt i Aberhonddu’ a ddinistriwyd yn 1265 gan yr Arglwydd Edward, mab y brenin a ddaeth wedyn yn Edward I. Dywed adroddiad Cadw mai Castell Du, efallai, oedd y castell hwnnw.[[cite:cb25-cadw-du]] Os felly, dim ond am ddwy neu dair blynedd y safodd cadarnle newydd Llywelyn cyn i wŷr y tywysog o Sais ei fwrw i lawr.",
        "Eto ni roddwyd y lle heibio. Ychwanega’r adroddiad y gall mai i gastell diweddarach ar yr un safle y perthyn y muriau carreg sy’n sefyll heddiw, oherwydd dengys y cofnodion fod Rhyd y Briw yn dal i gael ei ddefnyddio hyd y 1270au.[[cite:cb25-cadw-du]]",
        "## Einion Sais, 1271",
        "Daw un enw i lawr o’r blynyddoedd hynny. Dywed cofnod Coflein fod Einion Sais, arglwydd Cymreig lleol, wedi dyddio llythyrau o Ryd-y-briw yn 1271.[[cite:cb25-gh-du]] Mae’r llythyrau hynny, a ysgrifennwyd o ryd y Senni, yn dangos arglwydd Cymreig yn cadw ei lys yma yn y blynyddoedd pan oedd Llywelyn yn Dywysog Cymru.",
        "## Tŵr yn y Dull Cymreig",
        "Yr hyn sydd ar ôl yw un mur, tua 26 metr o hyd, yn rhedeg o’r dwyrain-ogledd-ddwyrain i’r gorllewin-de-orllewin. O’i ganol mae tŵr siâp D yn ymwthio allan.[[cite:cb25-cadw-du]] Rhydd Cadw’r tŵr yn 6 metr ar draws a hyd at 6 metr o uchder, tra mesurodd Coflein ef yn tua 8.5 metr ar draws, a’i furiau’n 1.8 metr o drwch, yn sefyll hyd at 7.6 metr o uchder yn 1973.[[cite:cb25-cadw-du,cb25-gh-du]]",
        "Nod tywysogion Cymru yw’r tŵr siâp D hwnnw. Mae cofnod Coflein yn cymharu Castell Du â Dolforwyn a Dinas Brân, dau gastell a godwyd gan dywysogion Cymru â thyrau siâp D yn ymwthio allan.[[cite:cb25-gh-du]] Dolforwyn oedd castell Llywelyn ei hun uwchben afon Hafren, a godwyd yn 1273, a phan waharddodd Edward I y gwaith, atebodd Llywelyn nad oedd arno angen caniatâd brenin i godi ar ei dir ei hun.[[cite:g02-cadw-dolforwyn]]",
        "Mae’r rhan fwyaf o’r cerrig wyneb wedi mynd, gan adael craidd rwbel y muriau yn y golwg, er bod darn o wyneb da yn aros ar yr ochr orllewinol.[[cite:cb25-cadw-du]] I’r gorllewin o’r tŵr mae mur dan dywarch yn nodi rhes o adeiladau yn ôl pob tebyg, ac mae un rhan ohono’n dal i sefyll 2 fetr o uchder.[[cite:cb25-cadw-du]] Mae’r rhan fwyaf o’r muriau hynny ynghudd dan y glaswellt a’r llwyni. Islaw’r tŵr ar yr ochr ddwyreiniol mae talp mawr o waith maen wedi syrthio ac yn gorwedd ar ei ochr ymhlith cerrig gwasgaredig.[[cite:cb25-cadw-du]]",
        "-> place-dolforwyn.html | Castell Dolforwyn",
        "-> place-dinasbran.html | Castell Dinas Brân",
        "## Castell Du y Fforest",
        "Yn 1849 adroddodd Samuel Lewis stori wahanol am y lle. Ysgrifennodd fod castell bach gynt ar lan afon Senni, ac mai oddi wrtho y gelwir y fferm lle safai yn Gastell Du hyd heddiw.[[cite:cb25-lewis-devynock]] Yn ei amser ef credid mai cartref cwnstabl y fforest ydoedd, a charchar i wŷr a dorrai gyfreithiau’r fforest.[[cite:cb25-lewis-devynock]]",
        "Cofnododd Lewis hefyd i’r Brenin Harri IV, yn ystod gwrthryfel Owain Glyndŵr, aros yn y castell am beth amser yn ôl y sôn, ac i gyhoeddiad o bardwn gael ei arwyddo yn Nefynnog ar 15 Medi 1403.[[cite:cb25-lewis-devynock]]",
        "Credai Theophilus Jones i ‘gaer fach Rhyd-y-briw’ gael ei chodi’n ddiweddarach fyth, yn y bedwaredd ganrif ar ddeg, i amddiffyn teithwyr ar y ffordd drwy’r fforest.[[cite:cb25-jones-rhydybriw]] Mae adroddiad Cadw, gyda chofnodion y drydedd ganrif ar ddeg, yn cysylltu’r castell ar y safle hwn â Llywelyn, tua 1262.[[cite:cb25-cadw-du]]",
        "-> person-owain-glyndwr.html | Owain Glyndŵr, Tywysog Cymru",
        "## Glanfa, Tramffordd a Bocs Pils",
        "Rhoddodd y castell ei enw i lanfa brysur Tramffordd Fforest Brycheiniog. Yn 1823 gwnaeth John Christie dramffordd geffylau o lofa’r Drum, heibio i’r calchfaen ym Mhenwyllt, i Lanfa Castell Du ym Mhontsenni.[[cite:cb25-jlloyd-forest]] Pan osodwyd y ffordd ar brydles yn 1828, enwai’r brydles y llinell rhwng glofa’r Drum a Glanfa Castell Du, a’r siediau calch yng Nghastell Du.[[cite:cb25-jlloyd-forest]]",
        "Yn yr Ail Ryfel Byd gwnaed i’r hen furiau wasanaethu eto. Codwyd dau focs pils ar y safle, â cherrig wedi’u gosod i edrych fel muriau’r castell. Cyrhaeddir un ar hyd tramwyfa gul o gerrig wrth ymyl y mur gorllewinol, ac mae’r llall bellach mewn gardd gyfagos.[[cite:cb25-cadw-du]] Noda Coflein fod y ddau’n wynebu’r de ac wedi’u cuddio fel adfeilion castell.[[cite:cb25-gh-du]]",
        "-> story-brecon-forest-tramroad.html | Tramffordd Fforest Brycheiniog",
        "## Castell Du Heddiw",
        "Heddiw mae Castell Du yn heneb gofrestredig, wedi’i gwarchod gan y gyfraith fel castell o bwys cenedlaethol.[[cite:cb25-cadw-du]] Saif ar ochr dde-orllewinol y pentref, yn dal i edrych dros groesfan y Senni y codwyd ef i’w gwarchod.[[cite:cb25-cadw-du]] Mae Cadw a Coflein yn cysylltu ei un mur a’i dŵr â Llywelyn ap Gruffudd, Tywysog brodorol olaf Cymru.[[cite:cb25-cadw-du,cb25-gh-du]]",
        "## Rhagor i’w Ddarllen",
        "-> story-epynt.html | Epynt",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Gronw ----------
_s("cb25-cadw-gronw", "Cadw, Castell Gronw", "Cadw, Castell Gronw", "Castell Gronw Castle Mound (scheduled monument ME067)", *_CADW,
   "A motte in the private garden of Pen y Bont cottage, community of Llangywer: 23 m in diameter at the base, 4–4.5 m high and 10 m "
   "across the top; retaining walls over 1 m high on the north and east; a concrete pad 2.5 m by 2 m on the top; a wooded area "
   "to the west, bounded by a stream in a gully 2 m deep, is thought to be the bailey; a slight scarp or ditch runs south-west "
   "from the motte; ‘The castle was located to control movement along the Dee Valley and in particular the crossing of the "
   "river at the north-east end of Llyn Tegid’, with views north-west along and across the Dee valley.",
   "Mwnt yng ngardd breifat bwthyn Pen y Bont, cymuned Llangywer: 23 m ar draws wrth ei waelod, 4–4.5 m o uchder a 10 m ar draws ei ben; "
   "waliau cynnal dros 1 m o uchder ar y gogledd a’r dwyrain; llawr concrit 2.5 m wrth 2 m ar y pen; credir mai coedlan i’r "
   "gorllewin, a nant mewn ceunant 2 m o ddyfnder yn ffin iddi, yw’r beili; mae llethr neu ffos fach yn rhedeg i’r de-orllewin "
   "o’r mwnt; codwyd y castell i reoli’r ffordd ar hyd Dyffryn Dyfrdwy, yn enwedig y groesfan dros yr afon ym mhen gogledd-"
   "ddwyreiniol Llyn Tegid, gyda golygfeydd i’r gogledd-orllewin ar hyd ac ar draws y dyffryn.", _SAM + "2469")
_s("cb25-gh-gronw", "Gatehouse, Castell Gronw", "Gatehouse, Castell Gronw", "Castell Gronw, Bala (The Gatehouse Record, no. 507)", *_GHBY,
   "Quoting Coflein (John Wiles, 2007): a mound on the south bank of the Dee where it leaves Bala Lake; roughly 20–23 m across "
   "and 4.5 m high, with a level summit some 9 m across; a curving boundary ditch to the south-west is thought to mark a bailey "
   "25–35 m deep, though ‘nowhere else in the county has a bailey attached to a castle mound been identified’; ‘The name has "
   "been linked to Goronwy ab Ednyfed Fychan, steward to Llywelyn ap Gruffudd, who died in 1268’; the main castle of Penllyn "
   "was across the river at Bala.",
   "Gan ddyfynnu Coflein (John Wiles, 2007): twmpath ar lan ddeheuol y Ddyfrdwy lle mae’n gadael Llyn Tegid; tua 20–23 m ar "
   "draws a 4.5 m o uchder, gyda phen gwastad tua 9 m ar draws; credir bod ffos derfyn grom i’r de-orllewin yn nodi beili 25–35 m "
   "o ddyfnder, er na nodwyd beili ynghlwm wrth dwmpath castell yn unman arall yn y sir; cysylltwyd yr enw â Goronwy ab Ednyfed "
   "Fychan, distain Llywelyn ap Gruffudd, a fu farw yn 1268; roedd prif gastell Penllyn yr ochr draw i’r afon yn y Bala.", _GH + "507.html")
_s("cb25-lewis-llangower", "Lewis, Topographical Dictionary", "Lewis, Topographical Dictionary", "Llangower, or Llangywair", *_LEWIS,
   "A parish in the hundred of Penllyn, 3 miles south by west of Bala, on the south-eastern side of Bala Lake, reaching into the "
   "Berwyn range, with views of the lake and of the Aran and Arenig mountains; the church is dedicated to St Gwyr, or Cywair, "
   "whose feast is on 11 July; ‘At the north-eastern extremity of the lake are two mounds of earth, one of which bears the name "
   "of Castell Gronw Bevr o Benllyn, “the castle of Goronow the Fair of Penllyn,” from its having been the site of a stronghold "
   "occupied by’ him, ‘said to have lived in the time of Maelgwyn Gwynedd’; near it is Ffynnon Gwyr, a holy well.",
   "Plwyf yng nghwmwd Penllyn, 3 milltir i’r de wrth orllewin o’r Bala, ar ochr dde-ddwyreiniol Llyn Tegid, yn ymestyn i fryniau’r "
   "Berwyn, gyda golygfeydd o’r llyn ac o’r Aran a’r Arenig; mae’r eglwys wedi’i chysegru i Sant Gwyr, neu Gywair, a’i ŵyl ar 11 "
   "Gorffennaf; ‘ym mhen gogledd-ddwyreiniol y llyn mae dau dwmpath o bridd, ac un ohonynt yn dwyn yr enw Castell Gronw Befr o "
   "Benllyn’, am mai yno y safai ei gadarnle, a dywedir iddo fyw yn amser Maelgwn Gwynedd; gerllaw mae Ffynnon Gwyr, ffynnon "
   "sanctaidd.", _BHO + "pp47-55")
_s("cb25-lloyd-penllyn", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, pp. 245–246: the cantref of Penllyn", *_LLOYD,
   "West of Edeirnion lay the border cantref of Penllyn, ‘of which the centre was Llyn Tegid or Pimblemere, now Bala Lake’; "
   "it fell to Gwynedd in the days of Llywelyn ab Iorwerth; encircled by lofty mountains; ‘It was the realm of Gronw the "
   "Radiant’; Llywarch Hen is said to have lived there and held his court on the mound near Llanfor church which bears his "
   "name; Caer Gai was the home of Cynyr, Arthur’s foster-father, and of the young Cai; Caer Gai may have been the royal seat "
   "from which the district took the name Penllyn, ‘Lakehead’, ‘although in later times Y Bala, which signifies “The Outlet,” "
   "was the seat of the chief stronghold of the region’.",
   "I’r gorllewin o Edeirnion roedd cantref ffin Penllyn, a’i ganol yn Llyn Tegid; syrthiodd i Wynedd yn nyddiau Llywelyn ab "
   "Iorwerth; amgylchynid ef gan fynyddoedd uchel; teyrnas Gronw Pebr ydoedd; dywedir i Lywarch Hen fyw yno a chadw ei lys ar y "
   "twmpath ger eglwys Llanfor sy’n dwyn ei enw; Caer Gai oedd cartref Cynyr, tad maeth Arthur, a’r Cai ifanc; efallai mai Caer "
   "Gai oedd y llys brenhinol a roes i’r fro ei henw Penllyn, er mai’r Bala, sef ‘yr allfa’, oedd sedd prif gadarnle’r fro yn "
   "ddiweddarach.", _L1)
_s("cb25-lloyd-1202", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 613–614: Llywelyn ab Iorwerth takes Penllyn, 1202", *_LLOYD,
   "In August 1202 Llywelyn called the princes of North Wales to march against Gwenwynwyn, and all came except Elise ap Madog, "
   "lord of Penllyn; peace was made by the clergy, and Llywelyn turned on Elise: ‘He dispossessed him of Penllyn and its castle "
   "of Bala’, leaving him only the castle of Crogen and a few trefs; note: ‘The well-known “Tomen y Bala” is, no doubt, the "
   "castle mound’.",
   "Ym mis Awst 1202 galwodd Llywelyn dywysogion y Gogledd i ymgyrchu yn erbyn Gwenwynwyn, a daeth pawb ond Elise ap Madog, "
   "arglwydd Penllyn; gwnaed heddwch gan y clerigwyr, a throdd Llywelyn ar Elise: cymerodd Benllyn a’i gastell yn y Bala oddi "
   "arno, gan adael iddo ddim ond castell Crogen ac ychydig drefi; nodyn: Tomen y Bala, yn ddiau, yw twmpath y castell.", _L2)
_s("cb25-lloyd-goronwy", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, p. 743: Goronwy and Tudur, sons of Ednyfed Fychan", *_LLOYD,
   "‘Two sons of the great Ednyfed Fychan were much engaged in his affairs; the elder, Goronwy, succeeded his father as "
   "seneschal or “distain” of Gwynedd, and was constantly with the prince’, witnessing the Scottish agreement, the compact with "
   "Gruffydd ap Gwenwynwyn, the Treaty of Pipton and the Peace of Montgomery; ‘He died on 17th October, 1268, mourned by "
   "Bleddyn Fardd and the Little Poet as “the buttress of Gwynedd,” the loss of whom made all men sad — Hard it is to learn to "
   "be without him’; his brother Tudur followed him as ‘steward of Wales’ and was the prince’s chief adviser in the stormy year 1277; both ‘would seem to have worthily upheld the traditions of their office, which made them guardians of the dignity of the court in the absence of their lord’.",
   "Roedd dau fab i Ednyfed Fychan fawr yn brysur yn ei waith; yr hynaf, Goronwy, a olynodd ei dad yn ddistain Gwynedd, ac roedd "
   "gyda’r tywysog yn gyson, yn dyst i’r cytundeb â’r Alban, y cytundeb â Gruffudd ap Gwenwynwyn, Cytundeb Pipton a Heddwch "
   "Trefaldwyn; bu farw ar 17 Hydref 1268, a galarodd Bleddyn Fardd a’r Prydydd Bychan amdano fel ‘ateg Gwynedd’, a’i golled yn "
   "tristáu pawb; dilynodd ei frawd Tudur ef yn ‘ddistain Cymru’ a bu’n brif gynghorwr y tywysog ym mlwyddyn dymhestlog 1277; cynhaliodd y ddau draddodiadau eu swydd yn deilwng, swydd a’u gwnâi’n warcheidwaid urddas y llys yn absenoldeb eu harglwydd.", _L2)
_s("cb25-brut-1268", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, or The Chronicle of the Princes, the year 1268, p. 357", *_BRUT,
   "‘In the ensuing year died Goronwy, son of Ednyved, steward of the prince’s household, on the eve of St. Luke the "
   "Evangelist, a man illustrious in arms, and generous in gifts, wise in council, and upright in deed’; the abbot of Strata "
   "Florida died the same year.",
   "Y flwyddyn honno bu farw Goronwy ab Ednyfed, distain llys y tywysog, ar noswyl Sant Luc yr Efengylydd, gŵr enwog mewn arfau, "
   "hael ei roddion, doeth ei gyngor a chyfiawn ei weithred; bu farw abad Ystrad Fflur yr un flwyddyn.", _BT)
_s("cb25-lloyd-ednyfed", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 684–685: Ednyfed Fychan", *_LLOYD,
   "Of the able ministers who seconded Llywelyn, ‘Chief among them was Ednyfed Fychan’, who succeeded Gwyn ab Ednywain about 1215 as ‘distain’ or seneschal and ‘henceforward takes the first place "
   "among the counsellors and envoys of Llywelyn’; he first appears in connection with the Peace of Worcester in 1218, and from 1229 onwards is constantly engaged in the prince’s business; he served two lords of Aberffraw until his death in 1246; his wife "
   "Gwenllian was a daughter of the Lord Rhys; ‘from him sprang, by direct male descent, the puissant House of Tudor’.",
   "Pennaf o weinidogion galluog Llywelyn oedd Ednyfed Fychan, a olynodd Wyn ab Ednywain tua 1215 yn ddistain, ac o hynny ymlaen ef oedd y blaenaf o gynghorwyr a "
   "chenhadon Llywelyn; mae’n ymddangos gyntaf adeg Heddwch Caerwrangon yn 1218, ac o 1229 ymlaen roedd yn brysur gyda gwaith y tywysog yn gyson; gwasanaethodd ddau arglwydd Aberffraw hyd ei farw yn 1246; merch i’r Arglwydd Rhys oedd ei wraig "
   "Gwenllian; ohono ef, mewn llinach wrywaidd uniongyrchol, y daeth tŷ nerthol y Tuduriaid.", _L2)

LONG["castell-gronw"] = dict(
    en=[
        "Castell Gronw is a castle mound on the south bank of the river Dee, just where it leaves Llyn Tegid (Bala Lake), across the river from the town of Bala.[[cite:cb25-gh-gronw,cb25-cadw-gronw]] It was raised to watch the road along the Dee valley and the crossing of the river at the head of the lake.[[cite:cb25-cadw-gronw]] Its name has been linked with two men called Gronw: Gronw Pebr, lord of Penllyn in the Mabinogi, and Goronwy ab Ednyfed, the steward of Llywelyn ap Gruffudd.[[cite:cb25-lewis-llangower,cb25-gh-gronw]]",
        "|| Stands | In the private garden of Pen y Bont cottage, community of Llangywer[[cite:cb25-cadw-gronw]]",
        "|| Guards | The crossing of the Dee at the north-east end of Llyn Tegid[[cite:cb25-cadw-gronw]]",
        "|| Cantref | Penllyn[[cite:cb25-lloyd-penllyn,cb25-lewis-llangower]]",
        "|| Name linked to | Goronwy ab Ednyfed, died 17 October 1268[[cite:cb25-gh-gronw,cb25-lloyd-goronwy]]",
        "|| Protected | Scheduled monument ME067[[cite:cb25-cadw-gronw]]",
        "## Penllyn, the Land at the Head of the Lake",
        "Penllyn means ‘the head of the lake’. It was a border cantref whose centre was Llyn Tegid, with Ardudwy and Meirionnydd to the west and Edeirnion to the east.[[cite:cb25-lloyd-penllyn]] J. E. Lloyd described it as a land encircled by lofty mountains, which wrap the broad waters of the lake and their fringe of meadows like a girdle.[[cite:cb25-lloyd-penllyn]]",
        "It is a land rich in old memories. Llywarch Hen, the warrior poet, is said to have lived there and held his court on the mound near Llanfor church that bears his name.[[cite:cb25-lloyd-penllyn]] Welsh tradition made Caer Gai, at the head of the lake, the home of Cynyr, the foster-father of King Arthur, and of the young Cai, Arthur’s companion.[[cite:cb25-lloyd-penllyn]]",
        "Caer Gai may have been the royal seat that gave the district its name. In later times, though, the chief stronghold of the region was at Y Bala, ‘the outlet’, where the Dee flows out of the lake.[[cite:cb25-lloyd-penllyn]]",
        "-> town-bala.html | Bala",
        "## The Castle of Gronw the Fair",
        "The Fourth Branch of the Mabinogi makes this the realm of Gronw Pebr, Gronw the Radiant, the lord of Penllyn.[[cite:cb25-lloyd-penllyn]] In 1849 Samuel Lewis wrote that at the north-eastern end of the lake there were two mounds of earth, and that one of them bore the name Castell Gronw Befr o Benllyn, ‘the castle of Goronow the Fair of Penllyn’.[[cite:cb25-lewis-llangower]]",
        "Lewis wrote that the mound took that name from having been the site of Gronw’s stronghold, and that Gronw was said to have lived in the time of Maelgwn Gwynedd.[[cite:cb25-lewis-llangower]] So the mound by the river carried the name of one of the lords of the Mabinogi down to the nineteenth century.",
        "-> person-gronw-pebr.html | Gronw Pebr, Lord of Penllyn",
        "-> mabinogi-math.html | Math son of Mathonwy, the Fourth Branch",
        "## Llywelyn Fawr Takes Penllyn, 1202",
        "Penllyn fell to Gwynedd in the days of Llywelyn ab Iorwerth.[[cite:cb25-lloyd-penllyn]] In August 1202 Llywelyn called the princes of North Wales to march with him against Gwenwynwyn of Powys. All came except Elise ap Madog, lord of Penllyn.[[cite:cb25-lloyd-1202]]",
        "Peace was made between the two great princes by the clergy, and Llywelyn turned on Elise. He took from him Penllyn and its castle of Bala, and left him only the castle of Crogen and a few townships for his keep.[[cite:cb25-lloyd-1202]] Lloyd added that the well-known Tomen y Bala is, no doubt, the mound of that castle.[[cite:cb25-lloyd-1202]]",
        "Coflein’s record says that the main castle of Penllyn was this one across the river at Bala.[[cite:cb25-gh-gronw]] Castell Gronw stood on the other bank, at the crossing just below the lake.[[cite:cb25-gh-gronw,cb25-cadw-gronw]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Goronwy ab Ednyfed, Steward of Gwynedd",
        "Coflein’s record links the name of the castle with another Gronw: Goronwy ab Ednyfed Fychan, steward to Llywelyn ap Gruffudd. Goronwy died in 1268.[[cite:cb25-gh-gronw]] He was a son of Ednyfed Fychan, chief among the ministers of the princes of Gwynedd.[[cite:cb25-lloyd-ednyfed]]",
        "His father, Ednyfed Fychan, became distain, or steward, to Llywelyn ab Iorwerth about 1215, and from then on he took the first place among the prince’s counsellors and envoys until his death in 1246.[[cite:cb25-lloyd-ednyfed]] He first appears at the Peace of Worcester in 1218, and from 1229 he was constantly busy in the prince’s affairs.[[cite:cb25-lloyd-ednyfed]] His wife Gwenllian was a daughter of the Lord Rhys, and from Ednyfed, Lloyd wrote, ‘sprang, by direct male descent, the puissant House of Tudor’.[[cite:cb25-lloyd-ednyfed]]",
        "Goronwy was the elder of Ednyfed’s two sons who served the younger Llywelyn. He followed his father as distain of Gwynedd and was constantly with the prince.[[cite:cb25-lloyd-goronwy]] His name stands as a witness on the great agreements of Llywelyn’s reign: the agreement with the Scots, the compact with Gruffudd ap Gwenwynwyn, the Treaty of Pipton and the Peace of Montgomery.[[cite:cb25-lloyd-goronwy]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, Llywelyn’s distain",
        "## Gronw in the Field, 1263",
        "Goronwy was a soldier as well as a counsellor. At the end of 1262 Llywelyn swept through Maelienydd and Brycheiniog, and early in 1263 ‘a Welsh host, led by Gronw ab Ednyfed and the princes of South Wales’ came down on Abergavenny.[[cite:cb25-lloyd-1262]] Only a stout defence of the town kept it from sweeping over the fields of Gwent.[[cite:cb25-lloyd-1262]]",
        "-> place-castell-du-sennybridge.html | Castell Du, Sennybridge",
        "## ‘The Buttress of Gwynedd’",
        "Goronwy died on 17 October 1268, the eve of St Luke the Evangelist.[[cite:cb25-lloyd-goronwy,cb25-brut-1268]] The Chronicle of the Princes gave him a fine farewell. He was, it said, ‘a man illustrious in arms, and generous in gifts, wise in council, and upright in deed’.[[cite:cb25-brut-1268]]",
        "Two court poets, Bleddyn Fardd and the Little Poet, mourned him as ‘the buttress of Gwynedd’. His loss made all men sad, and one of them wrote, ‘Hard it is to learn to be without him’.[[cite:cb25-lloyd-goronwy]] His brother Tudur took his place, as ‘steward of Wales’.[[cite:cb25-lloyd-goronwy]] Tudur was the prince’s chief adviser in the stormy year 1277. Lloyd judged that both brothers worthily upheld the traditions of their office, which made them the guardians of the dignity of the court when their lord was away.[[cite:cb25-lloyd-goronwy]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Prince of Wales",
        "## The Mound by the Bridge",
        "The mound is about 23 metres across at the base and 4 to 4.5 metres high, with a flat top about 10 metres across.[[cite:cb25-cadw-gronw]] A tower of timber would once have stood on that top. Today the mound is in the private garden of Pen y Bont cottage. Its north and east sides are held by walls more than a metre high, and it is planted with shrubs and grass.[[cite:cb25-cadw-gronw]]",
        "West of the mound is a wood thought to be the site of the bailey, the court where the stables and service buildings stood. A stream in a gully 2 metres deep bounds it on the west and south.[[cite:cb25-cadw-gronw]] A slight bank or ditch runs south-west from the mound, but turns south before it reaches the gully, and Coflein traced a curving boundary ditch that may mark a court some 25 to 35 metres deep.[[cite:cb25-cadw-gronw,cb25-gh-gronw]] Coflein’s record notes that no other castle mound in Merioneth has been found with a bailey beside it, which makes Castell Gronw unusual in its county.[[cite:cb25-gh-gronw]]",
        "The views from the top run north-west along and across the Dee valley.[[cite:cb25-cadw-gronw]] Whoever held it could see every traveller who came down the valley or crossed the river below the lake.",
        "## The Parish of Llangywer",
        "The castle stands in the parish of Llangywer, which runs along the south-eastern side of the lake into the Berwyn hills.[[cite:cb25-lewis-llangower]] Its church is dedicated to St Gwyr, or Cywair, whose feast falls on 11 July, and near the castle was Ffynnon Gwyr, the saint’s holy well.[[cite:cb25-lewis-llangower]] From the higher ground there are views over the lake to the Aran and the Arenig mountains.[[cite:cb25-lewis-llangower]]",
        "Castell Gronw is a scheduled monument today.[[cite:cb25-cadw-gronw]] It is small, but it holds two Welsh names at once: the lord of Penllyn in the Mabinogi, and the steward who stood beside the last Prince of Wales.",
        "## More to Read",
        "-> person-lleu.html | Lleu Llaw Gyffes",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Twmpath castell ar lan ddeheuol afon Dyfrdwy yw Castell Gronw, yn union lle mae’n gadael Llyn Tegid, yr ochr draw i’r afon o dref y Bala.[[cite:cb25-gh-gronw,cb25-cadw-gronw]] Fe’i codwyd i wylio’r ffordd ar hyd Dyffryn Dyfrdwy a’r groesfan dros yr afon ym mhen y llyn.[[cite:cb25-cadw-gronw]] Cysylltwyd ei enw â dau ŵr o’r enw Gronw: Gronw Pebr, arglwydd Penllyn yn y Mabinogi, a Goronwy ab Ednyfed, distain Llywelyn ap Gruffudd.[[cite:cb25-lewis-llangower,cb25-gh-gronw]]",
        "|| Saif | Yng ngardd breifat bwthyn Pen y Bont, cymuned Llangywer[[cite:cb25-cadw-gronw]]",
        "|| Gwarchod | Y groesfan dros y Ddyfrdwy ym mhen gogledd-ddwyreiniol Llyn Tegid[[cite:cb25-cadw-gronw]]",
        "|| Cantref | Penllyn[[cite:cb25-lloyd-penllyn,cb25-lewis-llangower]]",
        "|| Cysylltir yr enw â | Goronwy ab Ednyfed, bu farw 17 Hydref 1268[[cite:cb25-gh-gronw,cb25-lloyd-goronwy]]",
        "|| Gwarchodaeth | Heneb gofrestredig ME067[[cite:cb25-cadw-gronw]]",
        "## Penllyn, y Wlad ym Mhen y Llyn",
        "Ystyr Penllyn yw ‘pen y llyn’. Cantref ar y ffin ydoedd a’i ganol yn Llyn Tegid, gydag Ardudwy a Meirionnydd i’r gorllewin ac Edeirnion i’r dwyrain.[[cite:cb25-lloyd-penllyn]] Disgrifiodd J. E. Lloyd ef fel gwlad a amgylchynir gan fynyddoedd uchel, sy’n lapio dyfroedd llydan y llyn a’u hymyl o ddolydd fel gwregys.[[cite:cb25-lloyd-penllyn]]",
        "Mae’n wlad sy’n gyfoethog o hen atgofion. Dywedir i Lywarch Hen, y bardd a’r rhyfelwr, fyw yno a chadw ei lys ar y twmpath ger eglwys Llanfor sy’n dwyn ei enw.[[cite:cb25-lloyd-penllyn]] Yn ôl traddodiad Cymru, Caer Gai, ym mhen y llyn, oedd cartref Cynyr, tad maeth y Brenin Arthur, a’r Cai ifanc, cydymaith Arthur.[[cite:cb25-lloyd-penllyn]]",
        "Efallai mai Caer Gai oedd y llys brenhinol a roes i’r fro ei henw. Yn ddiweddarach, fodd bynnag, roedd prif gadarnle’r fro yn y Bala, ‘yr allfa’, lle mae’r Ddyfrdwy’n llifo allan o’r llyn.[[cite:cb25-lloyd-penllyn]]",
        "-> town-bala.html | Y Bala",
        "## Castell Gronw Befr",
        "Mae Pedwaredd Gainc y Mabinogi yn gwneud y fro hon yn deyrnas Gronw Pebr, arglwydd Penllyn.[[cite:cb25-lloyd-penllyn]] Yn 1849 ysgrifennodd Samuel Lewis fod dau dwmpath o bridd ym mhen gogledd-ddwyreiniol y llyn, a bod un ohonynt yn dwyn yr enw Castell Gronw Befr o Benllyn.[[cite:cb25-lewis-llangower]]",
        "Ysgrifennodd Lewis i’r twmpath gael yr enw hwnnw am mai yno y safai cadarnle Gronw, a bod sôn i Gronw fyw yn amser Maelgwn Gwynedd.[[cite:cb25-lewis-llangower]] Felly cariodd y twmpath ger yr afon enw un o arglwyddi’r Mabinogi i lawr hyd y bedwaredd ganrif ar bymtheg.",
        "-> person-gronw-pebr.html | Gronw Pebr, Arglwydd Penllyn",
        "-> mabinogi-math.html | Math fab Mathonwy, y Bedwaredd Gainc",
        "## Llywelyn Fawr yn Cymryd Penllyn, 1202",
        "Syrthiodd Penllyn i Wynedd yn nyddiau Llywelyn ab Iorwerth.[[cite:cb25-lloyd-penllyn]] Ym mis Awst 1202 galwodd Llywelyn dywysogion y Gogledd i ymgyrchu gydag ef yn erbyn Gwenwynwyn o Bowys. Daeth pawb ond Elise ap Madog, arglwydd Penllyn.[[cite:cb25-lloyd-1202]]",
        "Gwnaed heddwch rhwng y ddau dywysog mawr gan y clerigwyr, a throdd Llywelyn ar Elise. Cymerodd Benllyn a’i gastell yn y Bala oddi arno, a gadael iddo ddim ond castell Crogen ac ychydig drefi i’w gynnal.[[cite:cb25-lloyd-1202]] Ychwanegodd Lloyd mai Tomen y Bala adnabyddus, yn ddiau, yw twmpath y castell hwnnw.[[cite:cb25-lloyd-1202]]",
        "Dywed cofnod Coflein mai hwn, yr ochr draw i’r afon yn y Bala, oedd prif gastell Penllyn.[[cite:cb25-gh-gronw]] Safai Castell Gronw ar y lan arall, wrth y groesfan ychydig islaw’r llyn.[[cite:cb25-gh-gronw,cb25-cadw-gronw]]",
        "-> person-llywelyn-fawr.html | Llywelyn Fawr",
        "## Goronwy ab Ednyfed, Distain Gwynedd",
        "Mae cofnod Coflein yn cysylltu enw’r castell â Gronw arall: Goronwy ab Ednyfed Fychan, distain Llywelyn ap Gruffudd. Bu farw Goronwy yn 1268.[[cite:cb25-gh-gronw]] Roedd yn fab i Ednyfed Fychan, pennaf gweinidogion tywysogion Gwynedd.[[cite:cb25-lloyd-ednyfed]]",
        "Daeth ei dad, Ednyfed Fychan, yn ddistain i Lywelyn ab Iorwerth tua 1215, ac o hynny ymlaen ef oedd y blaenaf o gynghorwyr a chenhadon y tywysog hyd ei farw yn 1246.[[cite:cb25-lloyd-ednyfed]] Mae’n ymddangos gyntaf adeg Heddwch Caerwrangon yn 1218, ac o 1229 ymlaen roedd yn brysur gyda gwaith y tywysog yn gyson.[[cite:cb25-lloyd-ednyfed]] Merch i’r Arglwydd Rhys oedd ei wraig Gwenllian, ac o Ednyfed, ysgrifennodd Lloyd, y daeth tŷ nerthol y Tuduriaid mewn llinach wrywaidd uniongyrchol.[[cite:cb25-lloyd-ednyfed]]",
        "Goronwy oedd yr hynaf o ddau fab Ednyfed a wasanaethodd y Llywelyn iau. Olynodd ei dad yn ddistain Gwynedd ac roedd gyda’r tywysog yn gyson.[[cite:cb25-lloyd-goronwy]] Mae ei enw’n dyst ar gytundebau mawr teyrnasiad Llywelyn: y cytundeb â’r Albanwyr, y cytundeb â Gruffudd ap Gwenwynwyn, Cytundeb Pipton a Heddwch Trefaldwyn.[[cite:cb25-lloyd-goronwy]]",
        "-> person-ednyfed-fychan.html | Ednyfed Fychan, distain Llywelyn",
        "## Gronw yn y Maes, 1263",
        "Roedd Goronwy yn filwr yn ogystal â chynghorwr. Ar ddiwedd 1262 ysgubodd Llywelyn drwy Faelienydd a Brycheiniog, ac yn gynnar yn 1263 disgynnodd ‘llu Cymreig dan arweiniad Gronw ab Ednyfed a thywysogion y De’ ar y Fenni.[[cite:cb25-lloyd-1262]] Dim ond amddiffyniad cadarn y dref a’i cadwodd rhag ysgubo dros feysydd Gwent.[[cite:cb25-lloyd-1262]]",
        "-> place-castell-du-sennybridge.html | Castell Du, Pontsenni",
        "## ‘Ateg Gwynedd’",
        "Bu farw Goronwy ar 17 Hydref 1268, noswyl Sant Luc yr Efengylydd.[[cite:cb25-lloyd-goronwy,cb25-brut-1268]] Rhoddodd Brut y Tywysogion ffarwél hardd iddo. Roedd, meddai, yn ŵr enwog mewn arfau, hael ei roddion, doeth ei gyngor a chyfiawn ei weithred.[[cite:cb25-brut-1268]]",
        "Galarodd dau o feirdd y llys, Bleddyn Fardd a’r Prydydd Bychan, amdano fel ‘ateg Gwynedd’. Roedd ei golled yn tristáu pawb, ac meddai un ohonynt, anodd yw dysgu byw hebddo.[[cite:cb25-lloyd-goronwy]] Cymerodd ei frawd Tudur ei le, yn ‘ddistain Cymru’.[[cite:cb25-lloyd-goronwy]] Tudur oedd prif gynghorwr y tywysog ym mlwyddyn dymhestlog 1277. Barnai Lloyd i’r ddau frawd gynnal traddodiadau eu swydd yn deilwng, swydd a’u gwnâi’n warcheidwaid urddas y llys pan fyddai eu harglwydd i ffwrdd.[[cite:cb25-lloyd-goronwy]]",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd, Tywysog Cymru",
        "## Y Twmpath Wrth y Bont",
        "Mae’r twmpath tua 23 metr ar draws wrth ei waelod a 4 i 4.5 metr o uchder, gyda phen gwastad tua 10 metr ar draws.[[cite:cb25-cadw-gronw]] Byddai tŵr pren wedi sefyll ar y pen hwnnw gynt. Heddiw mae’r twmpath yng ngardd breifat bwthyn Pen y Bont. Cynhelir ei ochrau gogleddol a dwyreiniol gan furiau dros fetr o uchder, ac mae llwyni a glaswellt arno.[[cite:cb25-cadw-gronw]]",
        "I’r gorllewin o’r twmpath mae coedlan y credir mai hi yw safle’r beili, y cwrt lle safai’r stablau a’r adeiladau gwasanaeth. Mae nant mewn ceunant 2 fetr o ddyfnder yn ffin iddi ar y gorllewin a’r de.[[cite:cb25-cadw-gronw]] Mae clawdd neu ffos fach yn rhedeg i’r de-orllewin o’r twmpath, ond mae’n troi tua’r de cyn cyrraedd y ceunant, a dilynodd Coflein ffos derfyn grom a all nodi cwrt rhyw 25 i 35 metr o ddyfnder.[[cite:cb25-cadw-gronw,cb25-gh-gronw]] Noda cofnod Coflein na chafwyd hyd i dwmpath castell arall ym Meirionnydd â beili wrth ei ymyl, sy’n gwneud Castell Gronw yn anarferol yn ei sir.[[cite:cb25-gh-gronw]]",
        "Mae’r golygfeydd o’r pen yn ymestyn i’r gogledd-orllewin ar hyd ac ar draws Dyffryn Dyfrdwy.[[cite:cb25-cadw-gronw]] Gallai pwy bynnag a’i daliai weld pob teithiwr a ddeuai i lawr y dyffryn neu a groesai’r afon islaw’r llyn.",
        "## Plwyf Llangywer",
        "Saif y castell ym mhlwyf Llangywer, sy’n rhedeg ar hyd ochr dde-ddwyreiniol y llyn i fryniau’r Berwyn.[[cite:cb25-lewis-llangower]] Mae ei eglwys wedi’i chysegru i Sant Gwyr, neu Gywair, a’i ŵyl ar 11 Gorffennaf, a ger y castell roedd Ffynnon Gwyr, ffynnon sanctaidd y sant.[[cite:cb25-lewis-llangower]] O’r tir uwch ceir golygfeydd dros y llyn i’r Aran a’r Arenig.[[cite:cb25-lewis-llangower]]",
        "Mae Castell Gronw yn heneb gofrestredig heddiw.[[cite:cb25-cadw-gronw]] Bychan ydyw, ond mae’n dal dau enw Cymreig ar unwaith: arglwydd Penllyn yn y Mabinogi, a’r distain a safai wrth ochr Tywysog olaf Cymru.",
        "## Rhagor i’w Ddarllen",
        "-> person-lleu.html | Lleu Llaw Gyffes",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Glas ----------
_s("cb25-cadw-glas", "Cadw, Castell Glas", "Cadw, Castell Glas", "Castell Glas Castle Mound (scheduled monument MM190)", *_CADW,
   "The mutilated remains of a medieval motte on almost level ground on the west bank of the Ebbw, overlooking its lowest "
   "crossing point; now about 1.5 m high and 35 m by 25 m, its ditch filled in; an early twentieth-century sketch by Dowman "
   "shows the motte ditch and a bailey reaching south-east towards the river; Maesglas or Greenfield lay in the medieval manor "
   "of Ebboth, in the lordship of Gwynllŵg (later Newport); it may be the Castell Behan or Bychan named by Leland; in 1586 "
   "Thomas Churchyard gave two stanzas to ‘Greenefield’ in his Worthiness of Wales, ‘A goodly seate, a tower, a princely pile’; "
   "it was a country retreat of the Duchy of Lancaster in the fifteenth century, and Jasper Tudor was introduced to his "
   "future wife at Maesglas; sold in 1622, and by 1645 said to have ‘disappeared’; Coxe in 1800 saw the ‘high’ mound and a "
   "medieval range with a square tower and a possible hall with ‘a fine Gothic entrance’, ‘a large fireplace’ and ‘several "
   "Gothic doors’ built into a farm; Dowman saw them as late as 1911 and W. H. Greene drew a door; these buildings, over 100 m "
   "north-west of the mound on the site of the school, were levelled without record for the Maesglas estate by the 1930s.",
   "Olion anafus mwnt canoloesol ar dir bron yn wastad ar lan orllewinol afon Ebwy, yn edrych dros ei chroesfan isaf; tua 1.5 m "
   "o uchder bellach a 35 m wrth 25 m, a’i ffos wedi’i llenwi; mae braslun gan Dowman o ddechrau’r ugeinfed ganrif yn dangos ffos "
   "y mwnt a beili’n ymestyn tua’r de-ddwyrain at yr afon; roedd Maesglas neu Greenfield ym maenor ganoloesol Ebboth, yn "
   "arglwyddiaeth Gwynllŵg (Casnewydd yn ddiweddarach); efallai mai hwn yw’r Castell Behan neu Bychan a enwyd gan Leland; yn 1586 "
   "rhoddodd Thomas Churchyard ddau bennill i ‘Greenefield’ yn ei Worthiness of Wales; bu’n encil gwledig i Ddugiaeth Caerhirfryn "
   "yn y bymthegfed ganrif, a chyflwynwyd Siasbar Tudur i’w ddarpar wraig ym Maesglas; fe’i gwerthwyd yn 1622, a dywedid erbyn "
   "1645 ei fod wedi ‘diflannu’; gwelodd Coxe yn 1800 y twmpath ‘uchel’ a rhes ganoloesol gyda thŵr sgwâr a neuadd bosibl, a "
   "mynedfa Gothig hardd, lle tân mawr a sawl drws Gothig, wedi’u hymgorffori mewn fferm; gwelodd Dowman hwy mor ddiweddar â 1911 "
   "a thynnodd W. H. Greene lun drws; chwalwyd yr adeiladau hyn, dros 100 m i’r gogledd-orllewin o’r twmpath ar safle’r ysgol, heb "
   "gofnod ar gyfer ystad Maesglas erbyn y 1930au.", _SAM + "2414")
_s("cb25-gh-glas", "Gatehouse, Castell Glas", "Gatehouse, Castell Glas", "Castell Glas (The Gatehouse Record, no. 546)", *_GHBY,
   "Quoting Coflein: the castle mound is flat-topped and trapezoidal, 33 m by 25 m on the north-east and 20 m on the "
   "south-west; up to 1.8 m high on the south-east but only 0.6 m on the north-west; turf-covered, though probing suggests it "
   "holds a good deal of stone; ‘now set in a children’s playground’; D. J. C. King described ‘remains of a low motte, formerly "
   "associated with some masonry’.",
   "Gan ddyfynnu Coflein: mae twmpath y castell yn wastad ei ben ac ar ffurf trapesiwm, 33 m wrth 25 m ar y gogledd-ddwyrain ac "
   "20 m ar y de-orllewin; hyd at 1.8 m o uchder ar y de-ddwyrain ond dim ond 0.6 m ar y gogledd-orllewin; dan dywarch, er bod "
   "procio’n awgrymu bod llawer o gerrig ynddo; mae bellach mewn maes chwarae i blant; disgrifiodd D. J. C. King olion mwnt isel "
   "a fu gynt ynghlwm wrth rywfaint o waith maen.", _GH + "546.html")
_s("cb25-coxe-glas", "Coxe, Monmouthshire, 1801", "Coxe, Sir Fynwy, 1801", "An Historical Tour in Monmouthshire, part I, chapter 9, pp. 71–73: the Level of Wentloog and Greenfield Castle",
   "William Coxe (London: Cadell and Davies, 1801); Internet Archive", "William Coxe (Llundain: Cadell a Davies, 1801); Internet Archive",
   "‘A mile and a half to the south-west of Newport, in the level of Mendalgyf, are the ruins of Castell Glas, or Green Castle, "
   "which stand on the left bank of the Ebwy, not far from its confluence with the Usk; it was formerly a castle belonging to "
   "the duke of Lancaster, and esteemed a place of strength and security in the civil wars. It is neither mentioned by Leland or Camden, but is described by Churchyard in the reign of Elizabeth’; the remains: a building used as a cattle stable, a square tower with a spiral staircase, a stone "
   "building of several rooms, one with ‘a large fire-place, with a fine gothic entrance’ and ‘several gothic doors’, faced "
   "with hewn limestone; ‘At a small distance is a circular mound, surrounded with a foss, and overgrown with thickets; this "
   "was probably the site of the ancient keep’; within the tenant’s memory a stone wall about five feet high by the river where "
   "vessels unloaded; the estate once part of the Duchy of Lancaster, now the Tredegar family’s, ‘and the farm is called "
   "Greenfield’; Churchyard’s verses in a note: ‘A goodly seate, a tower, a princely pyle … By river stands, from Neawport not "
   "three myle … This house was made, when many a bloodie broyle, In Wales, God wot, destroy’d that publicke state … Here saftie stood, for many things in deede, That sought safe-guard, and did some sucker neede … The name thereof, the nature shewes a right, Greenefield it is, full gay and goodly sure … Sayth any prince may buyld a pallace heere’; the level of Wentloog between the Usk and the Rumney is saved from the sea by sea walls built wholly of earth, their length given by parish, St Woolos 1,676 perches; of the level: ‘The natives are in general Welsh, and many of them scarcely understand English; consequently "
   "the churches are served in the Welsh language.’",
   "‘Filltir a hanner i’r de-orllewin o Gasnewydd, yng ngwastadedd Mendalgyf, mae adfeilion Castell Glas, neu Green Castle, ar "
   "lan chwith afon Ebwy, nid nepell o’i chymer â’r Wysg; bu gynt yn gastell i ddug Caerhirfryn’; yr olion: adeilad a ddefnyddid "
   "yn stabl i wartheg, tŵr sgwâr â grisiau tro, adeilad carreg o sawl ystafell, ac yn un ohonynt le tân mawr a mynedfa Gothig "
   "hardd a sawl drws Gothig, wedi’u hwynebu â chalchfaen nadd; ‘ychydig bellter i ffwrdd mae twmpath crwn, a ffos o’i amgylch’, "
   "safle’r hen gadarnle yn ôl pob tebyg; o fewn cof y tenant roedd mur carreg tua phum troedfedd o uchder wrth yr afon lle "
   "dadlwythai llongau; bu’r ystad yn rhan o Ddugiaeth Caerhirfryn, mae bellach yn eiddo teulu Tredegar, a gelwir y fferm yn "
   "Greenfield; penillion Churchyard mewn nodyn; achubwyd gwastadedd Gwynllŵg rhwng Wysg a Rhymni rhag y môr gan forgloddiau o bridd yn unig, a rhoddir eu hyd fesul plwyf, Sant Gwynllyw 1,676 o bolion; am y gwastadedd: Cymry yw’r brodorion gan mwyaf, prin fod llawer ohonynt yn deall "
   "Saesneg, ac felly gwasanaethir yr eglwysi yn Gymraeg.", _AO + "historicaltourin00coxe")
_s("cb25-lloyd-gwynllwg", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, p. 278: the cantref of Gwynllŵg", *_LLOYD,
   "The remaining cantref of the old realm of King Glywys lay between the Rhymni and the Usk; ‘it took from his son Gwynllyw "
   "the name of Gwynllwg which, in the form Wentloog, has survived to the present day’; on a height near the mouth of the Usk "
   "was the church of Gwynllyw (now St Woolos), served by a clas; Bassaleg was the mother church of most of the land between "
   "the Rhymni and the Ebbw.",
   "Gorweddai cantref olaf hen deyrnas y Brenin Glywys rhwng Rhymni a Wysg; cafodd gan ei fab Gwynllyw yr enw Gwynllŵg, sydd wedi "
   "goroesi hyd heddiw ar ffurf Wentloog; ar fryn ger aber yr Wysg safai eglwys Gwynllyw (Sant Gwynllyw heddiw), a gwasanaethid hi "
   "gan glas; Basaleg oedd mam-eglwys y rhan fwyaf o’r tir rhwng Rhymni ac Ebwy.", _L1)
_s("cb25-lloyd-newport", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, p. 442: Gwynllŵg and the New Castle on Usk", *_LLOYD,
   "The cantref of Gwynllwg, from the Rhymney to the Usk, was a member of the lordship of Glamorgan, held under Robert fitz "
   "Hamon by Robert of Hay but afterwards vested in the chief lord; below the height of St Woolos ‘was set up the principal "
   "castle of Gwynllwg, which the Welsh called “Y Castell (or, in shorter form, Y Cas) Newydd ar Wysg,” but which the English "
   "styled, from the settlement at its foot, New Port or New Borough’.",
   "Roedd cantref Gwynllŵg, o Rymni i Wysg, yn aelod o arglwyddiaeth Morgannwg, a ddelid dan Robert fitz Hamon gan Robert of Hay "
   "ond a aeth wedyn i’r prif arglwydd; islaw bryn Sant Gwynllyw codwyd prif gastell Gwynllŵg, a alwai’r Cymry ‘Y Castell (neu’n "
   "fyrrach, Y Cas) Newydd ar Wysg’, ond a alwai’r Saeson, o’r dreflan wrth ei droed, New Port neu New Borough.", _L2)

_s("cb25-lloyd-morgan", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 477–478 and 507: Morgan ab Owain of Gwynllŵg and Caerleon", *_LLOYD,
   "In the valley of the lower Usk, in the time of the rising of 1136 and after, ‘Morgan ab Owain was bold and aggressive; he "
   "seized the castle of Usk and contrived in the confusion of the time to make himself lord of Caerleon’; p. 507 calls him "
   "‘Morgan ab Owain of Gwynllwg and Caerleon’; after him his brother Iorwerth held Caerleon.",
   "Yn nyffryn isaf yr Wysg, adeg gwrthryfel 1136 ac wedyn, roedd Morgan ab Owain yn eofn ac yn ymosodol; cipiodd gastell Brynbuga "
   "a llwyddo yn nryswch y cyfnod i’w wneud ei hun yn arglwydd Caerllion; ar d. 507 fe’i gelwir yn ‘Morgan ab Owain o Wynllŵg a "
   "Chaerllion’; wedi ef daliodd ei frawd Iorwerth Gaerllion.", _L2)

LONG["castell-glas"] = dict(
    en=[
        "Castell Glas, ‘the Green Castle’, is a low castle mound at Maesglas, on the west bank of the river Ebbw in Newport, overlooking the lowest crossing of the river.[[cite:cb25-cadw-glas]] For centuries a fine house stood beside it, called Greenfield, the Cymraeg name turned into English. In 1586 a poet praised it as ‘A goodly seate, a tower, a princely pile’.[[cite:cb25-cadw-glas,cb25-coxe-glas]] Today the mound is all that is left, beside a children’s playground on the Maesglas estate.[[cite:cb25-gh-glas]]",
        "|| Stands | Maesglas, Newport, on the west bank of the Ebbw[[cite:cb25-cadw-glas]]",
        "|| Medieval manor | Ebboth, in the lordship of Gwynllŵg[[cite:cb25-cadw-glas]]",
        "|| Praised | 1586, by Thomas Churchyard[[cite:cb25-cadw-glas,cb25-coxe-glas]]",
        "|| Seen by Coxe | 1800: a mound, a square tower and a hall with Gothic doors[[cite:cb25-cadw-glas,cb25-coxe-glas]]",
        "|| Protected | Scheduled monument MM190[[cite:cb25-cadw-glas]]",
        "## Gwynllŵg, the Land of Gwynllyw",
        "Castell Glas stands in the old cantref of Gwynllŵg, the land between the rivers Rhymni and Usk. J. E. Lloyd wrote that it was the last cantref of the old kingdom of King Glywys, and that it took its name from his son Gwynllyw.[[cite:cb25-lloyd-gwynllwg]] The name lives on in English as Wentloog.[[cite:cb25-lloyd-gwynllwg]]",
        "On a height near the mouth of the Usk stood the church of Gwynllyw, now St Woolos, Newport’s cathedral, served by a clas of clergy.[[cite:cb25-lloyd-gwynllwg]] The other great church of the cantref was Bassaleg, the mother church of most of the land between the Rhymni and the Ebbw, the very land where Castell Glas was built.[[cite:cb25-lloyd-gwynllwg]]",
        "When the Normans came, Gwynllŵg became part of the lordship of Glamorgan.[[cite:cb25-lloyd-newport]] Below St Woolos they raised the chief castle of the cantref. The Cymry called it ‘Y Castell Newydd ar Wysg’, the New Castle on Usk, or Y Cas Newydd for short, and the English named it New Port, from the little town at its foot.[[cite:cb25-lloyd-newport]]",
        "## The Welsh Lords of Gwynllŵg",
        "The Cymry did not forget their old cantref. In the great rising of 1136 the Welsh chronicle names Morgan, son of Owain, as the man who slew Richard fitz Gilbert, the lord of Ceredigion.[[cite:cb25-brut-1135]] J. E. Lloyd wrote that in the valley of the lower Usk Morgan ab Owain was bold and aggressive. He seized the castle of Usk and made himself lord of Caerleon.[[cite:cb25-lloyd-morgan]] Lloyd called him ‘Morgan ab Owain of Gwynllwg and Caerleon’, and after him his brother Iorwerth held Caerleon.[[cite:cb25-lloyd-morgan]] So Welsh lords ruled again in the land of Gwynllyw, within sight of the Ebbw.",
        "-> place-newport-cathedral.html | St Woolos Cathedral, Newport",
        "-> place-newport-castle-gwent.html | Newport Castle",
        "## A Mound by the Ebbw",
        "Castell Glas lay in the medieval manor of Ebboth, within the lordship of Gwynllŵg.[[cite:cb25-cadw-glas]] Its mound was raised on almost level ground on the west bank of the Ebbw, just where the river could first be crossed above its mouth.[[cite:cb25-cadw-glas]]",
        "It is a small mound now, cut down to about 1.5 metres high and 35 by 25 metres across, and its ditch has been filled in.[[cite:cb25-cadw-glas]] Coflein describes it as flat-topped and four-sided, up to 1.8 metres high on the south-east but only 0.6 metres on the north-west. Probing has shown that it holds a good deal of stone.[[cite:cb25-gh-glas]]",
        "An early twentieth-century sketch by Dowman shows the ditch round the mound and a bailey, an outer court, reaching south-east towards the river.[[cite:cb25-cadw-glas]] It may be the ‘Castell Behan’ or ‘Castell Bychan’, the little castle, that the Tudor traveller John Leland named.[[cite:cb25-cadw-glas]]",
        "## ‘A Goodly Seate, a Tower, a Princely Pile’",
        "In the later Middle Ages a fine house grew up beside the mound. In the fifteenth century it was used as a country retreat by the Duchy of Lancaster.[[cite:cb25-cadw-glas]] Cadw’s report adds that Jasper Tudor was introduced to his future wife at Maesglas.[[cite:cb25-cadw-glas]]",
        "In 1586 the poet Thomas Churchyard gave two verses to ‘Greenefield’ in his book The Worthines of Wales.[[cite:cb25-cadw-glas]] He wrote:",
        "‘A goodly seate, a tower, a princely pyle, / Built as a watch, or saftie for the soyle, / By river stands, from Neawport not three myle.’[[cite:cb25-coxe-glas]]",
        "Churchyard went on to say that the house was made when many a bloody broil in Wales had broken the peace, and that here ‘safetie stood’ for all who sought safeguard and needed help.[[cite:cb25-coxe-glas]] Then he turned to its name: ‘The name thereof, the nature shewes a right, / Greenefield it is, full gay and goodly sure’.[[cite:cb25-coxe-glas]] He praised its green pastures, its woods and its clear water, and its air so pure that, as he put it, ‘any prince may buyld a pallace heere’.[[cite:cb25-coxe-glas]] The house was sold in 1622, and by 1645 it was said to have ‘disappeared’.[[cite:cb25-cadw-glas]]",
        "-> person-jasper-tudor.html | Jasper Tudor, Earl of Pembroke",
        "## William Coxe at Greenfield, 1800",
        "Yet much still stood when the historian William Coxe came in 1800. He wrote that ‘a mile and a half to the south-west of Newport, in the level of Mendalgyf, are the ruins of Castell Glas, or Green Castle, which stand on the left bank of the Ebwy, not far from its confluence with the Usk’.[[cite:cb25-coxe-glas]] It had once belonged to the duke of Lancaster, and it was held to be a place of strength and safety in the civil wars.[[cite:cb25-coxe-glas]] Coxe thought that neither Leland nor Camden had mentioned it, but that Churchyard had described it in the reign of Elizabeth.[[cite:cb25-coxe-glas]]",
        "Coxe found a building used as a cattle stable, a square tower with a spiral staircase, and a stone building of several rooms.[[cite:cb25-coxe-glas]] One room had a large fireplace and a fine Gothic entrance, and there were several Gothic doors inside. The walls were faced with cut limestone from a quarry close by.[[cite:cb25-coxe-glas]]",
        "‘At a small distance’, he went on, ‘is a circular mound, surrounded with a foss, and overgrown with thickets; this was probably the site of the ancient keep’.[[cite:cb25-coxe-glas]] The tenant remembered a stone wall about five feet high along the river bank, where boats coming up the Ebbw used to unload. By then the estate belonged to the Tredegar family, ‘and the farm is called Greenfield’.[[cite:cb25-coxe-glas]]",
        "## The People of the Level",
        "The level of Wentloog is the flat land between the Usk and the Rhymni, saved from the sea by long banks of earth called sea walls.[[cite:cb25-coxe-glas]] Coxe gave their length parish by parish, and the longest stretch, 1,676 perches, lay in St Woolos, Newport’s own parish.[[cite:cb25-coxe-glas]] Coxe also wrote about the people of these flat lands around Castell Glas. ‘The natives are in general Welsh,’ he said, ‘and many of them scarcely understand English; consequently the churches are served in the Welsh language.’[[cite:cb25-coxe-glas]] In 1800 the services in the churches of the level, within a few miles of Newport, were still held in Cymraeg.",
        "## Lost in the 1930s",
        "The old buildings lasted more than a century after Coxe. Dowman saw them as late as 1911, and the artist W. H. Greene drew one of the doors.[[cite:cb25-cadw-glas]] Early Ordnance Survey maps show a long range with a porch or tower.[[cite:cb25-cadw-glas]]",
        "Those buildings stood over 100 metres north-west of the mound, where the school stands now. They were levelled without any record when the Maesglas housing estate was built, by the 1930s.[[cite:cb25-cadw-glas]] Only the mound was left.",
        "## Castell Glas Today",
        "Today the mound stands beside a children’s playground.[[cite:cb25-gh-glas]] It is a scheduled monument, and Cadw counts it of national importance for what it may still teach about the homes and defences of the Middle Ages.[[cite:cb25-cadw-glas]] Under the turf, its stone and the ground around it may hold the story of the green castle that Churchyard thought fit for a prince.[[cite:cb25-cadw-glas]]",
        "## More to Read",
        "-> town-newport.html | Newport",
        "-> castles.html | The castles of Wales",
    ],
    cy=[
        "Twmpath castell isel ym Maesglas, ar lan orllewinol afon Ebwy yng Nghasnewydd, yn edrych dros groesfan isaf yr afon, yw Castell Glas.[[cite:cb25-cadw-glas]] Am ganrifoedd safai tŷ hardd wrth ei ymyl o’r enw Greenfield, sef yr enw Cymraeg wedi’i droi i’r Saesneg. Yn 1586 canmolodd bardd ef fel ‘A goodly seate, a tower, a princely pile’.[[cite:cb25-cadw-glas,cb25-coxe-glas]] Heddiw dim ond y twmpath sydd ar ôl, wrth ymyl maes chwarae i blant ar ystad Maesglas.[[cite:cb25-gh-glas]]",
        "|| Saif | Maesglas, Casnewydd, ar lan orllewinol afon Ebwy[[cite:cb25-cadw-glas]]",
        "|| Maenor ganoloesol | Ebboth, yn arglwyddiaeth Gwynllŵg[[cite:cb25-cadw-glas]]",
        "|| Canmolwyd | 1586, gan Thomas Churchyard[[cite:cb25-cadw-glas,cb25-coxe-glas]]",
        "|| Gwelwyd gan Coxe | 1800: twmpath, tŵr sgwâr a neuadd â drysau Gothig[[cite:cb25-cadw-glas,cb25-coxe-glas]]",
        "|| Gwarchodaeth | Heneb gofrestredig MM190[[cite:cb25-cadw-glas]]",
        "## Gwynllŵg, Gwlad Gwynllyw",
        "Saif Castell Glas yn hen gantref Gwynllŵg, y tir rhwng afonydd Rhymni a Wysg. Ysgrifennodd J. E. Lloyd mai hwn oedd cantref olaf hen deyrnas y Brenin Glywys, ac iddo gael ei enw gan ei fab Gwynllyw.[[cite:cb25-lloyd-gwynllwg]] Mae’r enw’n fyw yn Saesneg fel Wentloog.[[cite:cb25-lloyd-gwynllwg]]",
        "Ar fryn ger aber yr Wysg safai eglwys Gwynllyw, eglwys gadeiriol Casnewydd heddiw, a gwasanaethid hi gan glas o glerigwyr.[[cite:cb25-lloyd-gwynllwg]] Eglwys fawr arall y cantref oedd Basaleg, mam-eglwys y rhan fwyaf o’r tir rhwng Rhymni ac Ebwy, yr union dir lle codwyd Castell Glas.[[cite:cb25-lloyd-gwynllwg]]",
        "Pan ddaeth y Normaniaid, aeth Gwynllŵg yn rhan o arglwyddiaeth Morgannwg.[[cite:cb25-lloyd-newport]] Islaw Sant Gwynllyw codwyd prif gastell y cantref. Galwai’r Cymry ef ‘Y Castell Newydd ar Wysg’, neu’r Cas Newydd yn fyr, a’r Saeson New Port, o’r dref fach wrth ei droed.[[cite:cb25-lloyd-newport]]",
        "## Arglwyddi Cymreig Gwynllŵg",
        "Nid anghofiodd y Cymry eu hen gantref. Yng ngwrthryfel mawr 1136 mae’r cronicl Cymraeg yn enwi Morgan ab Owain fel y gŵr a laddodd Richard fitz Gilbert, arglwydd Ceredigion.[[cite:cb25-brut-1135]] Ysgrifennodd J. E. Lloyd fod Morgan ab Owain yn eofn ac yn ymosodol yn nyffryn isaf yr Wysg. Cipiodd gastell Brynbuga a’i wneud ei hun yn arglwydd Caerllion.[[cite:cb25-lloyd-morgan]] Galwodd Lloyd ef yn ‘Morgan ab Owain o Wynllŵg a Chaerllion’, ac wedi ef daliodd ei frawd Iorwerth Gaerllion.[[cite:cb25-lloyd-morgan]] Felly roedd arglwyddi Cymreig yn rheoli eto yng ngwlad Gwynllyw, o fewn golwg i’r Ebwy.",
        "-> place-newport-cathedral.html | Eglwys Gadeiriol Sant Gwynllyw, Casnewydd",
        "-> place-newport-castle-gwent.html | Castell Casnewydd",
        "## Twmpath Wrth yr Ebwy",
        "Roedd Castell Glas ym maenor ganoloesol Ebboth, o fewn arglwyddiaeth Gwynllŵg.[[cite:cb25-cadw-glas]] Codwyd ei dwmpath ar dir bron yn wastad ar lan orllewinol yr Ebwy, yn union lle gellid croesi’r afon gyntaf uwchben ei haber.[[cite:cb25-cadw-glas]]",
        "Twmpath bach ydyw bellach, wedi’i dorri i lawr i tua 1.5 metr o uchder a 35 wrth 25 metr ar draws, a’i ffos wedi’i llenwi.[[cite:cb25-cadw-glas]] Disgrifia Coflein ef yn wastad ei ben ac yn bedairochrog, hyd at 1.8 metr o uchder ar y de-ddwyrain ond dim ond 0.6 metr ar y gogledd-orllewin. Dengys procio fod llawer o gerrig ynddo.[[cite:cb25-gh-glas]]",
        "Mae braslun gan Dowman o ddechrau’r ugeinfed ganrif yn dangos y ffos o amgylch y twmpath a beili, cwrt allanol, yn ymestyn tua’r de-ddwyrain at yr afon.[[cite:cb25-cadw-glas]] Efallai mai hwn yw’r ‘Castell Behan’ neu’r ‘Castell Bychan’ a enwyd gan y teithiwr Tuduraidd John Leland.[[cite:cb25-cadw-glas]]",
        "## ‘A Goodly Seate, a Tower, a Princely Pile’",
        "Yn yr Oesoedd Canol diweddar tyfodd tŷ hardd wrth ymyl y twmpath. Yn y bymthegfed ganrif fe’i defnyddid yn encil gwledig gan Ddugiaeth Caerhirfryn.[[cite:cb25-cadw-glas]] Ychwanega adroddiad Cadw i Siasbar Tudur gael ei gyflwyno i’w ddarpar wraig ym Maesglas.[[cite:cb25-cadw-glas]]",
        "Yn 1586 rhoddodd y bardd Thomas Churchyard ddau bennill i ‘Greenefield’ yn ei lyfr The Worthines of Wales.[[cite:cb25-cadw-glas]] Ysgrifennodd:",
        "‘A goodly seate, a tower, a princely pyle, / Built as a watch, or saftie for the soyle, / By river stands, from Neawport not three myle.’[[cite:cb25-coxe-glas]]",
        "Aeth Churchyard ymlaen i ddweud i’r tŷ gael ei godi pan oedd llawer o helyntion gwaedlyd yng Nghymru wedi torri’r heddwch, a bod lloches yma i bawb a geisiai nawdd ac a oedd mewn angen.[[cite:cb25-coxe-glas]] Yna trodd at ei enw: ‘The name thereof, the nature shewes a right, / Greenefield it is, full gay and goodly sure’.[[cite:cb25-coxe-glas]] Canmolodd ei borfeydd gwyrdd, ei goed a’i ddŵr clir, a’i awyr mor bur, meddai, fel y gallai unrhyw dywysog godi plas yno.[[cite:cb25-coxe-glas]] Gwerthwyd y tŷ yn 1622, ac erbyn 1645 dywedid ei fod wedi ‘diflannu’.[[cite:cb25-cadw-glas]]",
        "-> person-jasper-tudor.html | Siasbar Tudur, Iarll Penfro",
        "## William Coxe yn Greenfield, 1800",
        "Eto roedd llawer yn dal i sefyll pan ddaeth yr hanesydd William Coxe yn 1800. Ysgrifennodd fod adfeilion Castell Glas, neu Green Castle, filltir a hanner i’r de-orllewin o Gasnewydd yng ngwastadedd Mendalgyf, ar lan chwith afon Ebwy, nid nepell o’i chymer â’r Wysg.[[cite:cb25-coxe-glas]] Bu unwaith yn eiddo i ddug Caerhirfryn, a chyfrifid ef yn lle cadarn a diogel yn y rhyfeloedd cartref.[[cite:cb25-coxe-glas]] Tybiai Coxe nad oedd Leland na Camden wedi sôn amdano, ond bod Churchyard wedi’i ddisgrifio yn nheyrnasiad Elisabeth.[[cite:cb25-coxe-glas]]",
        "Cafodd Coxe adeilad a ddefnyddid yn stabl i wartheg, tŵr sgwâr â grisiau tro, ac adeilad carreg o sawl ystafell.[[cite:cb25-coxe-glas]] Roedd lle tân mawr a mynedfa Gothig hardd mewn un ystafell, a sawl drws Gothig y tu mewn. Wynebwyd y muriau â chalchfaen nadd o chwarel gerllaw.[[cite:cb25-coxe-glas]]",
        "Ychydig bellter i ffwrdd, aeth ymlaen, roedd twmpath crwn, a ffos o’i amgylch a drysni drosto, safle’r hen gadarnle yn ôl pob tebyg.[[cite:cb25-coxe-glas]] Cofiai’r tenant fur carreg tua phum troedfedd o uchder ar hyd glan yr afon, lle byddai cychod a ddeuai i fyny’r Ebwy’n dadlwytho. Erbyn hynny roedd yr ystad yn eiddo i deulu Tredegar, a gelwid y fferm yn Greenfield.[[cite:cb25-coxe-glas]]",
        "## Pobl y Gwastadedd",
        "Gwastadedd Gwynllŵg yw’r tir gwastad rhwng Wysg a Rhymni, a achubwyd rhag y môr gan gloddiau hir o bridd a elwir yn forgloddiau.[[cite:cb25-coxe-glas]] Rhoddodd Coxe eu hyd fesul plwyf, ac roedd y darn hiraf, 1,676 o bolion, yn Sant Gwynllyw, plwyf Casnewydd ei hun.[[cite:cb25-coxe-glas]] Ysgrifennodd Coxe hefyd am bobl y tiroedd gwastad hyn o amgylch Castell Glas. Cymry oedd y brodorion gan mwyaf, meddai, a phrin fod llawer ohonynt yn deall Saesneg, ac felly gwasanaethid yr eglwysi yn Gymraeg.[[cite:cb25-coxe-glas]] Yn 1800 roedd y gwasanaethau yn eglwysi’r gwastadedd, o fewn ychydig filltiroedd i Gasnewydd, yn dal i gael eu cynnal yn Gymraeg.",
        "## Ar Goll yn y 1930au",
        "Parhaodd yr hen adeiladau am fwy na chanrif wedi Coxe. Gwelodd Dowman hwy mor ddiweddar â 1911, a thynnodd yr arlunydd W. H. Greene lun un o’r drysau.[[cite:cb25-cadw-glas]] Mae mapiau cynnar yr Arolwg Ordnans yn dangos rhes hir gyda chyntedd neu dŵr.[[cite:cb25-cadw-glas]]",
        "Safai’r adeiladau hynny dros 100 metr i’r gogledd-orllewin o’r twmpath, lle mae’r ysgol heddiw. Fe’u chwalwyd heb unrhyw gofnod pan godwyd ystad dai Maesglas, erbyn y 1930au.[[cite:cb25-cadw-glas]] Dim ond y twmpath a adawyd.",
        "## Castell Glas Heddiw",
        "Heddiw saif y twmpath wrth ymyl maes chwarae i blant.[[cite:cb25-gh-glas]] Mae’n heneb gofrestredig, ac mae Cadw’n ei gyfrif o bwys cenedlaethol am yr hyn y gall ei ddysgu eto am gartrefi ac amddiffynfeydd yr Oesoedd Canol.[[cite:cb25-cadw-glas]] O dan y tywarch, gall ei gerrig a’r tir o’i amgylch ddal stori’r castell glas y tybiai Churchyard ei fod yn deilwng o dywysog.[[cite:cb25-cadw-glas]]",
        "## Rhagor i’w Ddarllen",
        "-> town-newport.html | Casnewydd",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Llanddeiniolen ----------
_s("cb25-cadw-llandd", "Cadw, Castell Llanddeiniolen", "Cadw, Castell Llanddeiniolen", "Castell Llanddeiniolen (scheduled monument CN197)", *_CADW,
   "Designated 25 September 1987; a defensive site which resembles a medieval ringwork, although it may be prehistoric in "
   "origin, on a hill of glacial drift c. 7.5 m to 9 m above the road on its north side; the top oval, c. 27.5 m by 33.5 m; "
   "the north and north-west slopes steep, the east and south gentler and scarped to form a ditch and outer bank; stone at "
   "the south edge of the top and a slight terrace below; the sunken track on the east, with a retaining wall over 1 m high, "
   "may be the line of a ditch; a later field wall on the south and west; a gravel pit on the north-east has encroached "
   "nearly to the summit; of national importance for prehistoric or medieval settlement and defence.",
   "Dynodwyd 25 Medi 1987; safle amddiffynnol sy’n debyg i gylchfur canoloesol, er y gall fod yn gynhanesyddol, ar fryn o "
   "ddrifft rhewlifol tua 7.5 m i 9 m uwchben y ffordd ar ei ochr ogleddol; y copa’n hirgrwn, tua 27.5 m wrth 33.5 m; y "
   "llethrau gogleddol a gogledd-orllewinol yn serth, y rhai dwyreiniol a deheuol yn fwy graddol ac wedi’u naddu’n ffos a "
   "chlawdd allanol; cerrig ar ymyl ddeheuol y copa a theras bychan islaw; gall y lôn suddedig ar y dwyrain, gyda wal gynnal "
   "dros 1 m o uchder, ddilyn llinell ffos; wal cae ddiweddarach ar y de a’r gorllewin; mae pwll graean ar y gogledd-ddwyrain "
   "wedi cyrraedd bron at y copa; o bwys cenedlaethol i anheddu ac amddiffyn cynhanesyddol neu ganoloesol.", _SAM + "3489")
_s("cb25-gh-llandd", "Gatehouse, Castell Llanddeiniolen", "Gatehouse, Castell Llanddeiniolen", "Castell Llanddeiniolen (The Gatehouse Record, no. 94)", *_GHBY,
   "Also known as Tymawr; quotes the RCAHMW (25–30 ft high, top c. 90 ft by 110 ft, ditch and bank faint on the south-east) and "
   "the Gwynedd Archaeological Trust HER: the natural hill clearly scarped in places; a quarry on the north-west shows coarse "
   "sand and gravel, natural there; ‘not entirely typical’ of a motte, ‘bearing some similarity to Irish raised raths and small "
   "Iron Age forts’, so some doubt about its period; comment: a farmstead site rather than a settlement, though some farmsteads "
   "held by military service had small mottes, and an Iron Age site may have been reused in the Middle Ages.",
   "Gelwir hefyd yn Tymawr; yn dyfynnu’r Comisiwn Brenhinol (25–30 troedfedd o uchder, copa tua 90 wrth 110 troedfedd, y ffos "
   "a’r clawdd yn wan ar y de-ddwyrain) a chofnod Ymddiriedolaeth Archaeolegol Gwynedd: y bryn naturiol wedi’i naddu mewn "
   "mannau; chwarel ar y gogledd-orllewin yn dangos tywod bras a graean naturiol; nid mwnt nodweddiadol, ond tebyg i raths "
   "uchel Iwerddon a bryngaerau bychain yr Oes Haearn; sylw: safle fferm yn hytrach na phentref, er bod gan rai ffermydd a "
   "ddelid trwy wasanaeth milwrol fwnt bychan, a gallai safle o’r Oes Haearn fod wedi’i ailddefnyddio yn yr Oesoedd Canol.",
   _GH + "94.html")
_s("cb25-lewis-llanddeiniolen", "Lewis, Llandeiniolen", "Lewis, Llanddeiniolen", "A Topographical Dictionary of Wales: Llandeiniolen", *_LEWIS,
   "Hundred of Isgorvai, 5 miles NE by E of Caernarfon on the Bangor road; 4,202 inhabitants; about 7 miles by 3; bounded "
   "by Llyn Padarn and the Seiont; Moel Rhiwen, where ‘a battle is said to have been fought at some remote period’, with "
   "hillocks thought to be warriors’ graves; the camp half a mile SE of the church, once Dinas Dinorwig, now Pen Dinas; "
   "slate quarries; church of St Deiniolen, ‘said to have been the son of Deiniol’, early 7th century; a yew 28 ft 4 in "
   "round; Dinorwig British school of 1844 set up by the quarrymen; eleven Sunday schools; Llys Dinorwig, ‘formerly the "
   "residence of Prince Llewelyn ab Grufydd’, given by Edward I to Griffith Lloyd of Tregarnedd; later the Vaenol estate; "
   "stone inscribed IMP. Q. DECIO found near it; Ffynnon Cegin Arthur; Ffynnon Deiniolen at Rhyd-fawr; Margaret ach Evan.",
   "Hwndrwd Is Gwyrfai, 5 milltir i’r gogledd-ddwyrain o Gaernarfon ar ffordd Bangor; 4,202 o drigolion; tua 7 milltir wrth 3; "
   "Llyn Padarn ac afon Seiont yn ffin; Moel Rhiwen, lle dywedir i frwydr gael ei hymladd gynt, a’r twmpathau’n feddau; y "
   "gaer hanner milltir i’r de-ddwyrain o’r eglwys, Dinas Dinorwig gynt, Pen Dinas bellach; chwareli llechi; eglwys Sant "
   "Deiniolen, mab Deiniol yn ôl y sôn, dechrau’r seithfed ganrif; ywen 28 troedfedd 4 modfedd o gwmpas; ysgol Frutanaidd "
   "Dinorwig 1844 gan y chwarelwyr; Llys Dinorwig, cartref y Tywysog Llywelyn ap Gruffudd gynt, a roddwyd gan Edward I i "
   "Ruffudd Llwyd o Dregarnedd; carreg IMP. Q. DECIO; Ffynnon Cegin Arthur; Ffynnon Deiniolen; Marged ferch Ifan.",
   _BHO + "pp511-524")
_s("cb25-lloyd-arfon", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, pp. 233–235: the cantref of Arfon", *_LLOYD,
   "Arfon as Breuddwyd Macsen describes it; four belts rising to Snowdonia; ‘a race of great independence of spirit’; the "
   "men of Arfon claimed to lead the van in the hostings of Gwynedd, to fish the three chief rivers and to sleep in the hall "
   "with the royal heir; divided by the Gwyrfai into Uwch and Is Gwyrfai; Caernarfon, Segontium, on the hill of Llanbeblig, "
   "‘eclipsed in importance by Dolbadarn’; note 32: the tenants of Is Gwyrfai joined in maintaining the manor of Dolbadarn.",
   "Arfon fel y’i disgrifir ym Mreuddwyd Macsen; pedair llain yn codi at Eryri; pobl annibynnol iawn eu hysbryd; hawliai gwŷr "
   "Arfon flaen y gad yn lluoedd Gwynedd, pysgota’r tair prif afon a chysgu yn y neuadd gyda’r edling; rhannwyd gan afon "
   "Gwyrfai yn Uwch ac Is Gwyrfai; Caernarfon, Segontium, ar fryn Llanbeblig, a Dolbadarn yn ei chysgodi’n ddiweddarach; "
   "nodyn 32: tenantiaid Is Gwyrfai yn cynnal maenor Dolbadarn.", _L1)
_s("cb25-lloyd-rhun", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, pp. 167–168: Rhun ap Maelgwn and the men of Arfon", *_LLOYD,
   "From the oldest copy of the Gwynedd laws: Elidyr the Bounteous slain by the men of Arfon; the men of the North gave Arfon "
   "to fire and sword; Rhun’s counter-expedition carried the arms of Gwynedd ‘as far as the Forth’; told to support the claim "
   "of Arfon to lead the van; ‘the tradition probably rests on a basis of fact’.",
   "O’r copi hynaf o gyfreithiau Gwynedd: lladdwyd Elidyr Mwynfawr gan wŷr Arfon; llosgodd gwŷr y Gogledd Arfon; aeth Rhun "
   "â lluoedd Gwynedd hyd at afon Forth; adroddwyd i gefnogi hawl Arfon i flaen y gad; mae’r traddodiad yn debyg o "
   "orffwys ar ffaith.", _L1)
_s("cb25-lloyd-decius", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, p. 67: Roman milestones and Segontium", *_LLOYD,
   "A milestone of Decius (AD 249–251) near Llanddeiniolen; Segontium on the higher ground within the curve of the Saint, "
   "where Llanbeblig church stands, covering about 6 acres.",
   "Carreg filltir Decius (249–251 OC) ger Llanddeiniolen; Segontium ar y tir uwch o fewn tro afon Saint, lle saif eglwys "
   "Llanbeblig, tua 6 erw.", _L1)
_s("cb25-lloyd-dinorwig", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, p. 119: the Ordovices and Dinorwig", *_LLOYD,
   "Following Sir John Rhys: Rhyd Orddwy near Rhyl, Cantref Orddwyf and Dinorwig ‘seem to mark their progress’ (of the "
   "Ordovices) into the north-west.",
   "Gan ddilyn Syr John Rhys: mae Rhyd Orddwy ger y Rhyl, Cantref Orddwyf a Dinorwig fel petaent yn nodi cynnydd yr "
   "Ordoficiaid tua’r gogledd-orllewin.", _L1)

LONG["castell-llanddeiniolen"] = dict(
    en=[
        "Castell Llanddeiniolen is a small hill of glacial drift in the parish of Llanddeiniolen, in Arfon, whose top was shaped long ago into a stronghold.[[cite:cb25-cadw-llandd]] Cadw lists it as a motte of the Middle Ages, yet its own report says it looks more like a ringwork, and may be far older.[[cite:cb25-cadw-llandd]] No chronicle names it and no builder is known. What it does have is a parish rich in history: a Roman milestone, a great hillfort, a court of Prince Llywelyn ap Gruffudd and a saint’s well. I tell here what the records say of the mound and of the land of Arfon around it.",
        "|| Stands | Llanddeiniolen, Arfon, above the road on its north side[[cite:cb25-cadw-llandd]]",
        "|| Height | About 7.5 to 9 metres above the road[[cite:cb25-cadw-llandd]]",
        "|| Top | Oval, about 27.5 by 33.5 metres[[cite:cb25-cadw-llandd]]",
        "|| Also known as | Tymawr[[cite:cb25-gh-llandd]]",
        "|| Protected | Scheduled monument CN197, since 1987[[cite:cb25-cadw-llandd]]",
        "## The Mound Called Castell",
        "The castle is a hill of glacial drift that rises 7.5 to 9 metres above the road running along its north side. Its top is an oval about 27.5 by 33.5 metres.[[cite:cb25-cadw-llandd]] The north and north-west slopes are steep. The east and south slopes are gentler, and there they were cut back to make a ditch with a bank outside it.[[cite:cb25-cadw-llandd]]",
        "On the south side there is some stone at the edge of the flat top, and a slight terrace a little lower down, again with stone along its edge.[[cite:cb25-cadw-llandd]] The track on the east side is sunken, with a retaining wall over a metre high on its west side. Cadw thinks this may follow the line of a ditch that guarded the easiest approach.[[cite:cb25-cadw-llandd]] A later field wall runs round the south and west.[[cite:cb25-cadw-llandd]]",
        "The Royal Commission measured the hill at 25 to 30 feet high, with a top of about 90 by 110 feet, and noted that the ditch and bank are faint where they cross the easiest way in, on the south-east.[[cite:cb25-gh-llandd]] A gravel pit on the north-east has eaten nearly to the summit.[[cite:cb25-cadw-llandd]] A quarry on the north-west has shown that the mound is mostly coarse sand and gravel, natural at that point.[[cite:cb25-gh-llandd]]",
        "## Motte, Ringwork or Hillfort?",
        "The name Castell shows that people long thought of it as a castle, and the Cadw record files it as a medieval motte.[[cite:cb25-cadw-llandd]] Yet Cadw’s own description says that the site resembles a medieval ringwork, although it may be prehistoric in origin.[[cite:cb25-cadw-llandd]]",
        "The Gwynedd Archaeological Trust went further. It found that the mound does not seem a typical motte, and compared it with the raised raths of Ireland and with small forts of the Iron Age, so that its age and type remain in some doubt.[[cite:cb25-gh-llandd]] It noted too that the natural hill had clearly been scarped in places to make the most of its position.[[cite:cb25-gh-llandd]]",
        "Philip Davis, of the Gatehouse gazetteer, points out that the spot suits a farmstead more than a village. He adds that some farms held for military service did have small mottes, and that an Iron Age site may well have been used again in the Middle Ages.[[cite:cb25-gh-llandd]] Cadw holds the mound to be of national importance for what it can still teach about settlement and defence, whether prehistoric or medieval.[[cite:cb25-cadw-llandd]]",
        "## Arfon, the Land of the Van",
        "Llanddeiniolen lay in Arfon, the cantref between the Menai Strait and Eryri. J. E. Lloyd wrote that the author of Breuddwyd Macsen Wledig described it as a land where the seaboard ran beside the open country, and the woodland beside the mountain.[[cite:cb25-lloyd-arfon]] It rose in four belts, from the shore through the farmland and the forest to the high ground of Eryri.[[cite:cb25-lloyd-arfon]]",
        "Lloyd called it a rich and varied country that nourished a people of great independence of spirit. The men of Arfon claimed the right to lead the van in the hosts of Gwynedd, to fish its three chief rivers, and to sleep in the king’s hall beside the royal heir when they came to court.[[cite:cb25-lloyd-arfon]]",
        "A story in the oldest copy of the laws of Gwynedd gave the reason. After the men of Arfon slew Elidyr the Bounteous, princes of the North came and gave Arfon to fire and sword. Then Rhun, son of Maelgwn Gwynedd, led a great counter-expedition that carried the arms of Gwynedd as far as the Forth, and a message from Gwynedd settled the matter in favour of the men of Arfon.[[cite:cb25-lloyd-rhun]] Lloyd thought that the tradition probably rests on a basis of fact.[[cite:cb25-lloyd-rhun]]",
        "In time the cantref was split along the river Gwyrfai into two commotes, Uwch Gwyrfai and Is Gwyrfai.[[cite:cb25-lloyd-arfon]] Llanddeiniolen lay in Is Gwyrfai, which Lewis spelt Isgorvai.[[cite:cb25-lewis-llanddeiniolen]] The old centre of the cantref was the fort at Caernarfon, but in later times it was eclipsed by Dolbadarn, and the tenants of Is Gwyrfai helped to keep up the manor of Dolbadarn.[[cite:cb25-lloyd-arfon]]",
        "## Rome and the Ordovices",
        "The Romans knew this country well. Their fort of Segontium stood on the higher ground within the curve of the river Seiont, where Llanbeblig church stands now.[[cite:cb25-lloyd-decius]] Lloyd lists among the Roman milestones of the north-west one of the emperor Decius, who reigned AD 249–251, found near Llanddeiniolen.[[cite:cb25-lloyd-decius]] Lewis gives its words, IMP. Q. DECIO, and says it was found about half a century before he wrote, near the ruins of Llys Dinorwig.[[cite:cb25-lewis-llanddeiniolen]]",
        "Half a mile south-east of the church, Lewis wrote, lay an extensive camp of British making. It was defended by a rampart of small stones backed by a stronger one, with two wide, deep ditches. It was once called Dinas Dinorwig and in his day Pen Dinas, and some thought that the Romans had held it afterwards as an outpost of Segontium.[[cite:cb25-lewis-llanddeiniolen]]",
        "The name Dinorwig may itself be very old. Lloyd noted the view of Sir John Rhys that it recalls the Ordovices, like Rhyd Orddwy near Rhyl, and marks their coming into the north-west.[[cite:cb25-lloyd-dinorwig]]",
        "## Llys Dinorwig and Prince Llywelyn",
        "Not far from Llyn Padarn, Lewis wrote, stood the remains of Llys Dinorwig, an ancient palace, once the home of Prince Llywelyn ap Gruffudd.[[cite:cb25-lewis-llanddeiniolen]] After the conquest Edward I gave it, with the manor of Dinorwig, to Gruffudd Llwyd of Tregarnedd in Anglesey. He was said to have been knighted for bringing Edward the news that his son had been born at Caernarfon.[[cite:cb25-lewis-llanddeiniolen]] The manor later passed to the Williams family of Y Faenol, and by Lewis’s day the house was a ruin.[[cite:cb25-lewis-llanddeiniolen]]",
        "Lewis also named the hills of the parish, with Moel Rhiwen to the south. Near it, he wrote, a battle is said to have been fought long ago, and the many hillocks on the hillside were thought to be the graves of the warriors who fell there.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Saint Deiniolen and the Wells",
        "The church is dedicated to St Deiniolen, said to have been a son of Deiniol, who founded the college at Bangor, and to have flourished early in the seventh century.[[cite:cb25-lewis-llanddeiniolen]] In Lewis’s time the churchyard held several fine yews, one of them 28 feet 4 inches round.[[cite:cb25-lewis-llanddeiniolen]] About a mile south of the church, at Rhyd-fawr, was Ffynnon Deiniolen, St Deiniolen’s well, whose water was once highly valued as a cure for rheumatism.[[cite:cb25-lewis-llanddeiniolen]]",
        "Two miles south of the church rises the river Cegin, from a spring called Ffynnon Cegin Arthur, ‘the well of Arthur’s kitchen’. The river flows on through Llandegai to the Menai Strait at Port Penrhyn.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Slate and the Quarrymen",
        "In the upper part of the parish lay great slate quarries, and the boundary with Llanberis ran almost through the middle of the quarry.[[cite:cb25-lewis-llanddeiniolen]] In 1844 the quarrymen of Dinorwig set up their own British school for the children of Llanddeiniolen and Llanberis, paid for by the children’s pence and by the quarrymen themselves.[[cite:cb25-lewis-llanddeiniolen]] Lewis counted 4,202 people in a parish about seven miles long and three broad, with eleven Sunday schools.[[cite:cb25-lewis-llanddeiniolen]]",
        "Near Penllyn lived Margaret ach Evan, whom Pennant called ‘the Queen of the Lakes’. She lived to more than ninety, kept a boat on the lakes to carry copper ore from the mines, and was said to be the greatest hunter, shooter and fisher of her day, and an excellent musician.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Castell Llanddeiniolen Today",
        "The mound stands beside a sunken track, and it has been a scheduled monument, protected by law, since 25 September 1987.[[cite:cb25-cadw-llandd]] Who first shaped it, a family of the Iron Age or a lord of Arfon in the Middle Ages, the records do not say.[[cite:cb25-gh-llandd]] But it stands in a parish where Rome, the princes of Gwynedd and the quarrymen of Dinorwig all left their mark, and I count it among the strongholds of Arfon.",
        "## Read More",
        "-> place-dolbadarn.html | Dolbadarn Castle",
        "-> place-segontium.html | Segontium",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> person-deiniol.html | Saint Deiniol",
        "-> place-dinorwig.html | Dinorwig",
        "-> town-llanberis.html | Llanberis",
        "-> mabinogi-macsen.html | The Dream of Macsen Wledig",
        "-> castles.html | The Castles of Wales",
    ],
    cy=[
        "Bryn bychan o ddrifft rhewlifol ym mhlwyf Llanddeiniolen, yn Arfon, yw Castell Llanddeiniolen, a naddwyd ei gopa’n amddiffynfa amser maith yn ôl.[[cite:cb25-cadw-llandd]] Mae Cadw yn ei restru’n fwnt o’r Oesoedd Canol, ond dywed ei adroddiad ei hun ei fod yn debycach i gylchfur, ac y gall fod yn llawer hŷn.[[cite:cb25-cadw-llandd]] Nid oes cronicl yn ei enwi ac ni wyddys pwy a’i cododd. Ond mae o’i gwmpas blwyf llawn hanes: carreg filltir Rufeinig, bryngaer fawr, llys y Tywysog Llywelyn ap Gruffudd a ffynnon sant. Dyma a ddywed y cofnodion am y twmpath ac am wlad Arfon o’i gwmpas.",
        "|| Lleoliad | Llanddeiniolen, Arfon, uwchben y ffordd ar ei ochr ogleddol[[cite:cb25-cadw-llandd]]",
        "|| Uchder | Tua 7.5 i 9 metr uwchben y ffordd[[cite:cb25-cadw-llandd]]",
        "|| Copa | Hirgrwn, tua 27.5 wrth 33.5 metr[[cite:cb25-cadw-llandd]]",
        "|| Enw arall | Tymawr[[cite:cb25-gh-llandd]]",
        "|| Gwarchodaeth | Heneb gofrestredig CN197, ers 1987[[cite:cb25-cadw-llandd]]",
        "## Y Twmpath a Elwir Castell",
        "Bryn o ddrifft rhewlifol yw’r castell, sy’n codi 7.5 i 9 metr uwchben y ffordd ar hyd ei ochr ogleddol. Mae ei gopa’n hirgrwn, tua 27.5 wrth 33.5 metr.[[cite:cb25-cadw-llandd]] Mae’r llethrau gogleddol a gogledd-orllewinol yn serth. Mae’r llethrau dwyreiniol a deheuol yn fwy graddol, ac yno fe’u naddwyd i wneud ffos â chlawdd y tu allan iddi.[[cite:cb25-cadw-llandd]]",
        "Ar yr ochr ddeheuol mae ychydig o gerrig ar ymyl y copa gwastad, a theras bychan ychydig yn is, eto â cherrig ar hyd ei ymyl.[[cite:cb25-cadw-llandd]] Mae’r lôn ar yr ochr ddwyreiniol yn suddedig, gyda wal gynnal dros fetr o uchder ar ei hochr orllewinol. Tybia Cadw y gall hon ddilyn llinell ffos a warchodai’r ffordd hawsaf i mewn.[[cite:cb25-cadw-llandd]] Mae wal cae ddiweddarach yn rhedeg o amgylch y de a’r gorllewin.[[cite:cb25-cadw-llandd]]",
        "Mesurodd y Comisiwn Brenhinol y bryn yn 25 i 30 troedfedd o uchder, a’i gopa tua 90 wrth 110 troedfedd, a nododd fod y ffos a’r clawdd yn wan lle croesant y ffordd hawsaf i mewn, ar y de-ddwyrain.[[cite:cb25-gh-llandd]] Mae pwll graean ar y gogledd-ddwyrain wedi bwyta bron at y copa.[[cite:cb25-cadw-llandd]] Dangosodd chwarel ar y gogledd-orllewin mai tywod bras a graean yw’r twmpath gan mwyaf, a’r rheini’n naturiol yn y fan honno.[[cite:cb25-gh-llandd]]",
        "## Mwnt, Cylchfur ynteu Bryngaer?",
        "Mae’r enw Castell yn dangos i bobl ei ystyried yn gastell ers tro, ac mae cofnod Cadw yn ei restru’n fwnt canoloesol.[[cite:cb25-cadw-llandd]] Eto i gyd, dywed disgrifiad Cadw ei hun fod y safle’n debyg i gylchfur canoloesol, er y gall fod yn gynhanesyddol.[[cite:cb25-cadw-llandd]]",
        "Aeth Ymddiriedolaeth Archaeolegol Gwynedd ymhellach. Barnodd nad yw’r twmpath yn fwnt nodweddiadol, a’i gymharu â raths uchel Iwerddon ac â bryngaerau bychain yr Oes Haearn, fel bod peth amheuaeth o hyd am ei oed a’i fath.[[cite:cb25-gh-llandd]] Nododd hefyd fod y bryn naturiol yn amlwg wedi’i naddu mewn mannau i wneud y gorau o’i safle.[[cite:cb25-gh-llandd]]",
        "Sylwa Philip Davis, o gasetïr Gatehouse, fod y fan yn gweddu i fferm yn hytrach na phentref. Ychwanega fod gan rai ffermydd a ddelid trwy wasanaeth milwrol fwnt bychan, ac y gallai safle o’r Oes Haearn fod wedi’i ddefnyddio eto yn yr Oesoedd Canol.[[cite:cb25-gh-llandd]] Barna Cadw fod y twmpath o bwys cenedlaethol am yr hyn y gall ei ddysgu eto am anheddu ac amddiffyn, boed gynhanesyddol neu ganoloesol.[[cite:cb25-cadw-llandd]]",
        "## Arfon, Gwlad Blaen y Gad",
        "Roedd Llanddeiniolen yn Arfon, y cantref rhwng y Fenai ac Eryri. Ysgrifennodd J. E. Lloyd fod awdur Breuddwyd Macsen Wledig yn ei disgrifio fel gwlad lle’r oedd glan y môr cyhyd â’r maestir, a’r coed cyhyd â’r mynydd.[[cite:cb25-lloyd-arfon]] Codai mewn pedair llain, o’r glannau trwy’r tir âr a’r coedwigoedd i ucheldir Eryri.[[cite:cb25-lloyd-arfon]]",
        "Galwodd Lloyd hi’n wlad gyfoethog ac amrywiol a fagai bobl annibynnol iawn eu hysbryd. Hawliai gwŷr Arfon yr hawl i fod ar flaen y gad yn lluoedd Gwynedd, i bysgota ei thair prif afon, ac i gysgu yn neuadd y brenin wrth ochr yr edling pan ddeuent i’r llys.[[cite:cb25-lloyd-arfon]]",
        "Rhoddai stori yn y copi hynaf o gyfreithiau Gwynedd y rheswm. Wedi i wŷr Arfon ladd Elidyr Mwynfawr, daeth tywysogion y Gogledd a rhoi Arfon i dân a chleddyf. Yna arweiniodd Rhun fab Maelgwn Gwynedd fyddin fawr a aeth ag arfau Gwynedd hyd at afon Forth, a setlodd neges o Wynedd y mater o blaid gwŷr Arfon.[[cite:cb25-lloyd-rhun]] Credai Lloyd fod y traddodiad yn debyg o orffwys ar ffaith.[[cite:cb25-lloyd-rhun]]",
        "Ymhen amser rhannwyd y cantref ar hyd afon Gwyrfai yn ddau gwmwd, Uwch Gwyrfai ac Is Gwyrfai.[[cite:cb25-lloyd-arfon]] Roedd Llanddeiniolen yn Is Gwyrfai, a sillafai Lewis yn Isgorvai.[[cite:cb25-lewis-llanddeiniolen]] Hen ganolfan y cantref oedd y gaer yng Nghaernarfon, ond yn ddiweddarach daeth Dolbadarn yn bwysicach, a helpai tenantiaid Is Gwyrfai i gynnal maenor Dolbadarn.[[cite:cb25-lloyd-arfon]]",
        "## Rhufain a’r Ordoficiaid",
        "Roedd y Rhufeiniaid yn adnabod y wlad hon yn dda. Safai eu caer, Segontium, ar y tir uwch o fewn tro afon Seiont, lle mae eglwys Llanbeblig heddiw.[[cite:cb25-lloyd-decius]] Ymhlith cerrig milltir Rhufeinig y gogledd-orllewin mae Lloyd yn rhestru un o eiddo’r ymerawdwr Decius, a deyrnasodd 249–251 OC, a gafwyd ger Llanddeiniolen.[[cite:cb25-lloyd-decius]] Rhydd Lewis ei geiriau, IMP. Q. DECIO, a dywed iddi gael ei chanfod tua hanner canrif cyn iddo ysgrifennu, ger adfeilion Llys Dinorwig.[[cite:cb25-lewis-llanddeiniolen]]",
        "Hanner milltir i’r de-ddwyrain o’r eglwys, meddai Lewis, roedd gwersyll helaeth o waith y Brythoniaid. Fe’i hamddiffynnid gan ragfur o gerrig mân â rhagfur cryfach y tu ôl iddo, a dwy ffos lydan a dwfn. Dinas Dinorwig oedd ei enw gynt a Phen Dinas yn ei ddydd ef, a thybiai rhai i’r Rhufeiniaid ei ddal wedyn fel gwylfa i Segontium.[[cite:cb25-lewis-llanddeiniolen]]",
        "Gall yr enw Dinorwig ei hun fod yn hen iawn. Nododd Lloyd farn Syr John Rhŷs ei fod yn cofio’r Ordoficiaid, fel Rhyd Orddwy ger y Rhyl, ac yn nodi eu dyfodiad i’r gogledd-orllewin.[[cite:cb25-lloyd-dinorwig]]",
        "## Llys Dinorwig a’r Tywysog Llywelyn",
        "Heb fod ymhell o Lyn Padarn, meddai Lewis, safai olion Llys Dinorwig, hen balas a fu unwaith yn gartref i’r Tywysog Llywelyn ap Gruffudd.[[cite:cb25-lewis-llanddeiniolen]] Wedi’r goresgyniad rhoddodd Edward I y llys, gyda maenor Dinorwig, i Ruffudd Llwyd o Dregarnedd ym Môn. Dywedid iddo gael ei urddo’n farchog am ddwyn i Edward y newydd fod ei fab wedi’i eni yng Nghaernarfon.[[cite:cb25-lewis-llanddeiniolen]] Aeth y faenor wedyn i deulu Williams y Faenol, ac erbyn dydd Lewis roedd y tŷ’n adfail.[[cite:cb25-lewis-llanddeiniolen]]",
        "Enwodd Lewis hefyd fryniau’r plwyf, a Moel Rhiwen i’r de. Gerllaw iddi, meddai, dywedir i frwydr gael ei hymladd amser maith yn ôl, a chredid mai beddau’r rhyfelwyr a syrthiodd yno oedd y twmpathau niferus ar lethr y bryn.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Sant Deiniolen a’r Ffynhonnau",
        "Cysegrwyd yr eglwys i Sant Deiniolen, mab Deiniol, sylfaenydd y coleg ym Mangor, yn ôl y sôn, a fu’n blodeuo ddechrau’r seithfed ganrif.[[cite:cb25-lewis-llanddeiniolen]] Yn nydd Lewis roedd sawl ywen hardd yn y fynwent, ac un ohonynt yn 28 troedfedd 4 modfedd o gwmpas.[[cite:cb25-lewis-llanddeiniolen]] Tua milltir i’r de o’r eglwys, yn Rhyd-fawr, roedd Ffynnon Deiniolen, a bu mawr fri ar ei dŵr gynt at wella cryd cymalau.[[cite:cb25-lewis-llanddeiniolen]]",
        "Ddwy filltir i’r de o’r eglwys mae afon Cegin yn tarddu, o ffynnon a elwir Ffynnon Cegin Arthur. Llifa’r afon ymlaen trwy Landygái i’r Fenai ym Mhorth Penrhyn.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Llechi a’r Chwarelwyr",
        "Yn rhan uchaf y plwyf roedd chwareli llechi mawr, a rhedai’r ffin â Llanberis bron trwy ganol y chwarel.[[cite:cb25-lewis-llanddeiniolen]] Yn 1844 sefydlodd chwarelwyr Dinorwig eu hysgol Frutanaidd eu hunain i blant Llanddeiniolen a Llanberis, a dalwyd gan geiniogau’r plant a chan y chwarelwyr eu hunain.[[cite:cb25-lewis-llanddeiniolen]] Cyfrifodd Lewis 4,202 o bobl mewn plwyf tua saith milltir o hyd a thair o led, gydag un ar ddeg o ysgolion Sul.[[cite:cb25-lewis-llanddeiniolen]]",
        "Ger Penllyn roedd Marged ferch Ifan yn byw, a alwodd Pennant yn ‘Frenhines y Llynnoedd’. Bu fyw i fod dros ei naw deg, cadwai gwch ar y llynnoedd i gludo mwyn copr o’r gweithfeydd, a dywedid mai hi oedd heliwr, saethwr a physgotwr gorau ei hoes, a cherddor rhagorol.[[cite:cb25-lewis-llanddeiniolen]]",
        "## Castell Llanddeiniolen Heddiw",
        "Saif y twmpath wrth ymyl lôn suddedig, ac mae wedi bod yn heneb gofrestredig, dan warchodaeth y gyfraith, ers 25 Medi 1987.[[cite:cb25-cadw-llandd]] Ni ddywed y cofnodion pwy a’i naddodd gyntaf, ai teulu o’r Oes Haearn ai arglwydd o Arfon yn yr Oesoedd Canol.[[cite:cb25-gh-llandd]] Ond saif mewn plwyf lle gadawodd Rhufain, tywysogion Gwynedd a chwarelwyr Dinorwig eu hôl, ac rwy’n ei gyfrif ymhlith amddiffynfeydd Arfon.",
        "## Rhagor i’w Ddarllen",
        "-> place-dolbadarn.html | Castell Dolbadarn",
        "-> place-segontium.html | Segontium",
        "-> person-llywelyn-ap-gruffudd.html | Llywelyn ap Gruffudd",
        "-> person-deiniol.html | Sant Deiniol",
        "-> place-dinorwig.html | Dinorwig",
        "-> town-llanberis.html | Llanberis",
        "-> mabinogi-macsen.html | Breuddwyd Macsen Wledig",
        "-> castles.html | Cestyll Cymru",
    ],
)

# ---------- Castell Llwyn Bedw ----------
_s("cb25-cadw-llwynbedw", "Cadw, Castle Llwyn Bedw", "Cadw, Castell Llwyn Bedw", "Castle Llwyn Bedw (scheduled monument CM021)", *_CADW,
   "In the community of Llanfihangel-ar-Arth; a small medieval motte, 200 ft in diameter at the base and 12 ft high, at the "
   "north-east end of a low ridge running out into a swamp; the neck of the ridge on the south-west cut by a ditch 20 ft wide "
   "and 4 ft deep; no ditch elsewhere; the south side slightly disturbed; ‘said to have been lowered recently’; in rough "
   "pasture with a hedge on the north and east; of national importance for medieval defensive practices.",
   "Yng nghymuned Llanfihangel-ar-Arth; mwnt canoloesol bychan, 200 troedfedd ar draws ei waelod a 12 troedfedd o uchder, ar "
   "ben gogledd-ddwyreiniol cefnen isel sy’n rhedeg i gors; ffos 20 troedfedd o led a 4 troedfedd o ddyfnder ar draws gwddf y "
   "gefnen ar y de-orllewin; dim ffos mewn mannau eraill; yr ochr ddeheuol wedi’i tharfu ychydig; dywedir iddo gael ei ostwng; "
   "mewn porfa arw â gwrych ar y gogledd a’r dwyrain; o bwys cenedlaethol.", _SAM + "2096")
_s("cb25-gh-llwynbedw", "Gatehouse, Castell Llwyn Bedw", "Gatehouse, Castell Llwyn Bedw", "Castell Llwyn Bedw (The Gatehouse Record, no. 199)", *_GHBY,
   "Also recorded as Llwynbedw and Lwm Bwa; D. J. C. King: ‘damaged weak shapeless motte in marshy ground’; Coflein: an oval, "
   "flat-topped, ditched mound about 30 m by 24 m, mutilated by an excavation trench; Hughes (1967): below its original height, "
   "a trench 24 ft by 6 ft, a broken bailey in marshland running up a slight slope; ‘a very early and simple example’, probably "
   "later ‘an outpost’ of Pencader and later still a manorial centre for taxes and disputes; comment: overlooked on all sides, "
   "notably by an Iron Age hillfort 500 m north; neither as weak nor as damaged as King suggests; perhaps a simple manorial centre.",
   "Fe’i cofnodir hefyd fel Llwynbedw a Lwm Bwa; D. J. C. King: mwnt gwan, di-siâp, wedi’i ddifrodi, mewn tir corsiog; Coflein: "
   "twmpath hirgrwn, gwastad ei ben, â ffos, tua 30 m wrth 24 m, wedi’i anafu gan ffos gloddio; Hughes (1967): yn is na’i uchder "
   "gwreiddiol, beili toredig yn y gors; enghraifft gynnar a syml iawn, efallai’n allbost i Bencader wedyn ac yn ganolfan maenor "
   "yn ddiweddarach; sylw: mae tir uwch o’i gwmpas ym mhob man, yn enwedig bryngaer o’r Oes Haearn 500 m i’r gogledd.",
   _GH + "199.html")
_s("cb25-cadw-gwrtheyrn", "Cadw, Craig Gwrtheyrn", "Cadw, Craig Gwrtheyrn", "Craig-Gwrtheyrn (scheduled monument CM023)", *_CADW,
   "An Iron Age hillfort in Llanfihangel-ar-Arth covering 5½ acres; a rough stone enclosure with vestiges of hut circles and "
   "circular hollows inside; the entrance on the gentlest slope, to the south-west, covered by two additional ramparts, "
   "sunken and walled on either side, with traces of a cobbled floor.",
   "Bryngaer o’r Oes Haearn yn Llanfihangel-ar-Arth, 5½ erw; clostir o gerrig garw ag olion cytiau crynion a phantiau crwn "
   "y tu mewn; y fynedfa ar y llethr mwyaf graddol, i’r de-orllewin, dan warchodaeth dau ragfur ychwanegol, yn suddedig ac "
   "â waliau o boptu, ag olion llawr cerrig crynion.", _SAM + "2097")
_s("cb25-lloyd-gwrtheyrn", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, p. 261, note 190: the fortress of Gwrtheyrn", *_LLOYD,
   "Historia Brittonum c. 47 names ‘arcem Guorthigirni quae est in regione Demetorum iuxta flumen Teibi’; ‘The reference is, "
   "no doubt, to the fortified Craig Gwrtheyrn which stands near Llandysul, but on the south side of the river and therefore in "
   "the later Cantref Mawr.’",
   "Mae Historia Brittonum, pennod 47, yn enwi caer Gwrtheyrn yng ngwlad Dyfed ger afon Teifi; meddai Lloyd, cyfeiria’n "
   "ddiau at Graig Gwrtheyrn ger Llandysul, ar ochr ddeheuol yr afon, ac felly yn y Cantref Mawr diweddarach.", _L1)
_s("cb25-lloyd-cantrefmawr", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. I, p. 267: Cantref Mawr and Mabudryd", *_LLOYD,
   "Dense scrub made ‘Y Cantref Mawr a stronghold of Welsh independence’ after the coming of the Normans; seven commotes; "
   "Mabelfyw and Mabudryd lay along the Teifi, ‘the former including Pencarreg, the later Pencader’.",
   "Gwnaeth y prysgwydd trwchus y Cantref Mawr yn gadarnle annibyniaeth y Cymry wedi dyfodiad y Normaniaid; saith cwmwd; "
   "Mabelfyw a Mabudryd ar hyd y Teifi, a Phencader ym Mabudryd.", _L1)
_s("cb25-lloyd-1041", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 359–360: Pencader, 1041", *_LLOYD,
   "Hywel ab Edwin met Gruffudd ap Llywelyn in battle in 1041 at Pencader, ‘near the spot where Dyfed, Ceredigion and Ystrad "
   "Tywi meet’; ‘the king of Gwynedd was the victor’ and carried off Hywel’s wife; Hywel was still lord of Dyfed and Ystrad "
   "Tywi in 1042.",
   "Cyfarfu Hywel ab Edwin â Gruffudd ap Llywelyn mewn brwydr yn 1041 ym Mhencader, ger y fan lle cyfarfydd Dyfed, Ceredigion "
   "ac Ystrad Tywi; brenin Gwynedd a orfu, a dygodd wraig Hywel; roedd Hywel yn dal yn arglwydd Dyfed ac Ystrad Tywi yn 1042.", _L2)
_s("cb25-lloyd-mabudryd", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 501–502: Earl Gilbert’s castle in Mabudryd", *_LLOYD,
   "In 1145 Earl Gilbert rebuilt Carmarthen castle and built a castle in the commote of Mabudryd, ‘at Pencader or in its "
   "neighbourhood’; in 1146 Cadell, with Maredudd and Rhys, ‘attacked … the new castle of Mabudryd, took it by storm and slew "
   "the garrison’; note: the castle in Mabudryd is taken to be Dinweileir, ‘in the absence of any other indication’.",
   "Yn 1145 ailgododd Iarll Gilbert gastell Caerfyrddin a chododd gastell yng nghwmwd Mabudryd, ym Mhencader neu gerllaw; yn "
   "1146 ymosododd Cadell, gyda Maredudd a Rhys, ar gastell newydd Mabudryd, a’i gipio a lladd y gwarchodlu; nodyn: tybir mai "
   "Dinweileir oedd castell Mabudryd.", _L2)
_s("cb25-brut-1146", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 169: Cadell takes Dinweileir", *_BRUT,
   "‘Cadell, son of Gruffudd, reduced the castle of Dinweileir, which had been erected by earl Gilbert.’",
   "Darostyngodd Cadell ap Gruffudd gastell Dinweileir, a godwyd gan iarll Gilbert.", _BT)
_s("cb25-lloyd-1163", "Lloyd, History of Wales", "Lloyd, History of Wales", "A History of Wales, vol. II, pp. 512–513: Henry II at Pencader, 1163", *_LLOYD,
   "In 1163 Henry II crossed the Gwili ‘and at last came upon his foe at Pencader, on the confines of Ceredigion’; Rhys, "
   "‘offering no resistance, surrendered himself to the king’ and went with him to England.",
   "Yn 1163 croesodd Harri II afon Gwili a chyfarfod â’i elyn ym Mhencader, ar ffiniau Ceredigion; ildiodd Rhys heb wrthsefyll "
   "ac aeth gydag ef i Loegr.", _L2)
_s("cb25-brut-1163", "Brut y Tywysogion", "Brut y Tywysogion", "Brut y Tywysogion, p. 199: the king at Pencader", *_BRUT,
   "The king ‘moved an army against South Wales; and he came to Pencader; and after Rhys had delivered hostages to him, he "
   "returned to England’; then Rhys took possession of Cantref Mawr and the castle of Dinefwr.",
   "Arweiniodd y brenin fyddin yn erbyn Deheubarth a daeth i Bencader; wedi i Rys roi gwystlon iddo, dychwelodd i Loegr; yna "
   "meddiannodd Rhys y Cantref Mawr a chastell Dinefwr.", _BT)
_s("cb25-gerald-pencader", "Gerald, Itinerary I.10", "Gerallt, Hynt I.10", "The Itinerary through Wales, book I, chapter 10 (p. 74)", *_GER,
   "At ‘Pencadair, that is, the head of the chair’, Rhys ap Gruffudd ‘was more by stratagem than force compelled to surrender’; "
   "Henry II then sent a Breton knight, guided by Guaidanus, dean of Cantref Mawr, to spy out Dinefwr.",
   "Ym Mhencader, ‘pen y gadair’, gorfodwyd Rhys ap Gruffudd i ildio trwy ddichell yn fwy na thrwy rym; yna anfonodd Harri II "
   "farchog o Lydaw, dan arweiniad Guaidanus, deon y Cantref Mawr, i chwilio llwybrau Dinefwr.", _GI)
_s("cb25-gerald-oldman", "Gerald, Description II.10", "Gerallt, Disgrifiad II.10", "The Description of Wales, book II, chapter 10 (p. 205)", *_GER,
   "The old Welshman of Pencadair, asked by Henry II about the war: ‘This nation, O king, may now, as in former times, be "
   "harassed … but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur. Nor do I "
   "think, that any other nation than this of Wales, or any other language … shall … answer for this corner of the earth.’",
   "Hen ŵr Pencader, pan holodd Harri II ef am y rhyfel: gellir aflonyddu ar y genedl hon, ond ni chaiff fyth ei llwyr "
   "ddarostwng gan lid dyn oni bydd llid Duw gydag ef; ac ni chred y bydd unrhyw genedl ond hon, nac unrhyw iaith, yn ateb "
   "dros y gornel hon o’r ddaear ar Ddydd y Farn.", _GI)
_s("cb25-lewis-llanfihangel", "Lewis, Llanvihangel-ar-Arth", "Lewis, Llanfihangel-ar-Arth", "A Topographical Dictionary of Wales: Llanvihangel-ar-Arth", *_LEWIS,
   "Hundred of Cathinog, 12 miles N by E of Carmarthen; 1,993 inhabitants; nearly 8 miles by 7, 17,020 acres; on the Teifi, "
   "crossed by a stone bridge; church of St Michael on an eminence on the south bank; stone inscribed ‘Hic Jacet Ulcacinus "
   "Filius Senomacili’; the chapel of Pencader in ruins about a century; British school at Pencader, 1846; an ancient "
   "encampment near the village; a lofty embankment on the Teifi near Llanllwni, ‘the history of which is unknown’; three "
   "tumuli; fairs on 12 May and 10 October.",
   "Hwndrwd Catheiniog, 12 milltir i’r gogledd o Gaerfyrddin; 1,993 o drigolion; bron 8 milltir wrth 7, 17,020 erw; ar y "
   "Teifi, â phont gerrig; eglwys Sant Mihangel ar fryn ar y lan ddeheuol; carreg ag arysgrif ‘Hic Jacet Ulcacinus Filius "
   "Senomacili’; capel Pencader yn adfail ers tua chanrif; ysgol Frutanaidd ym Mhencader, 1846; gwersyll hynafol ger y pentref; "
   "clawdd uchel ar y Teifi ger Llanllwni; tair tomen; ffeiriau 12 Mai a 10 Hydref.", _BHO + "pp129-147")

LONG["castell-llwyn-bedw"] = dict(
    en=[
        "Castell Llwyn Bedw is a small castle mound in the parish of Llanfihangel-ar-Arth, in the valley of the Teifi in Carmarthenshire.[[cite:cb25-cadw-llwynbedw]] It stands at the end of a low ridge running out into marshland, and it has been lowered and dug into, yet it is still a scheduled monument of national importance.[[cite:cb25-cadw-llwynbedw,cb25-gh-llwynbedw]] No chronicle names it. But it lies in the commote of Mabudryd, close to Pencader, where a king of Gwynedd won a battle, a Norman castle was stormed by the sons of Gruffudd, and an old man of the parish gave Henry II the proudest answer in Welsh history.[[cite:cb25-lloyd-cantrefmawr,cb25-lloyd-1041,cb25-lloyd-mabudryd,cb25-gerald-oldman]]",
        "|| Stands | Llanfihangel-ar-Arth, Carmarthenshire[[cite:cb25-cadw-llwynbedw]]",
        "|| Mound | About 200 feet across at the base and 12 feet high[[cite:cb25-cadw-llwynbedw]]",
        "|| Also recorded as | Llwynbedw; Lwm Bwa[[cite:cb25-gh-llwynbedw]]",
        "|| Commote | Mabudryd, in Cantref Mawr[[cite:cb25-lloyd-cantrefmawr]]",
        "|| Protected | Scheduled monument CM021[[cite:cb25-cadw-llwynbedw]]",
        "## The Mound in the Marsh",
        "Cadw describes a small motte, 200 feet across at the base and 12 feet high. It stands at the north-east end of a low ridge that runs out into a swamp.[[cite:cb25-cadw-llwynbedw]] The builders cut across the neck of the ridge on the south-west with a ditch 20 feet wide and 4 feet deep. Elsewhere the mound rises straight from the ground around it, with no trace of a ditch.[[cite:cb25-cadw-llwynbedw]]",
        "The mound is said to have been lowered, and its south side has been slightly disturbed. It stands now in rough pasture, with a hedge creeping onto its north and east sides.[[cite:cb25-cadw-llwynbedw]] The Royal Commission’s record gives it as an oval, flat-topped mound with a ditch, about 30 by 24 metres, cut into by an excavation trench.[[cite:cb25-gh-llwynbedw]]",
        "## Early Motte or Manor?",
        "The castle historian D. J. C. King called it a damaged, weak and shapeless motte in marshy ground.[[cite:cb25-gh-llwynbedw]] Hughes, who wrote of it in 1967, saw more. He found the motte still well preserved though below its first height, with the remains of a trench 24 feet by 6 feet in its south-west side.[[cite:cb25-gh-llwynbedw]] Round it, in the marsh, he traced a broken bailey that ran up a gentle slope, so that its end was hard to find.[[cite:cb25-gh-llwynbedw]]",
        "Hughes thought it a very early and simple motte and bailey. He suggested that it was later used as an outpost of the castle at Pencader, and later still as the centre of a manor, where taxes were gathered and disputes settled.[[cite:cb25-gh-llwynbedw]]",
        "Philip Davis, of the Gatehouse gazetteer, is not sure it was ever meant for war. Higher ground overlooks it on every side, above all an Iron Age hillfort 500 metres to the north.[[cite:cb25-gh-llwynbedw]] He finds it neither as weak nor as damaged as King said, and thinks it may be a simple manor centre, built in an old and cheap fashion.[[cite:cb25-gh-llwynbedw]]",
        "## Craig Gwrtheyrn, the Fortress of Gwrtheyrn",
        "That hillfort is Craig Gwrtheyrn, and it is far grander than the motte below. It covers 5½ acres inside a rough stone rampart, with the traces of round huts and circular hollows within.[[cite:cb25-cadw-gwrtheyrn]] Its gateway is on the gentlest slope, to the south-west, where two more ramparts guard the road up. The entrance is sunken and walled on either side, with traces of a cobbled floor.[[cite:cb25-cadw-gwrtheyrn]]",
        "The Historia Brittonum speaks of a fortress of Gwrtheyrn in the land of the Demetae, beside the river Teifi. J. E. Lloyd wrote that the reference is no doubt to Craig Gwrtheyrn, near Llandysul but on the south side of the river, in what became Cantref Mawr.[[cite:cb25-lloyd-gwrtheyrn]] So the little motte of Llwyn Bedw stands in the shadow of a stronghold that carries the name of Gwrtheyrn.",
        "## Mabudryd and Cantref Mawr",
        "Llanfihangel-ar-Arth lay in Cantref Mawr, the great cantref of Ystrad Tywi. Lloyd wrote that its dense scrub gave cover to fugitives and war bands, and made Cantref Mawr a stronghold of Welsh independence after the Normans came.[[cite:cb25-lloyd-cantrefmawr]]",
        "Of its seven commotes, Mabelfyw and Mabudryd lay along the Teifi, Mabudryd taking in Pencader.[[cite:cb25-lloyd-cantrefmawr]] Pencader lay within this parish, for Lewis wrote of the chapel of Pencader, in ruins for about a century, and of a British school opened there in 1846.[[cite:cb25-lewis-llanfihangel]]",
        "## The Battle of Pencader, 1041",
        "In 1041 Gruffudd ap Llywelyn, king of Gwynedd, met Hywel ab Edwin in battle at Pencader, near the spot where Dyfed, Ceredigion and Ystrad Tywi meet.[[cite:cb25-lloyd-1041]] Gruffudd was the victor and carried off Hywel’s wife. Even so, Hywel was still lord of Dyfed and Ystrad Tywi the next year.[[cite:cb25-lloyd-1041]]",
        "Lewis, writing in 1849, placed the battle in this parish, and thought that an ancient camp near the village was thrown up by Hywel at the time.[[cite:cb25-lewis-llanfihangel]]",
        "## Earl Gilbert’s Castle Stormed, 1146",
        "In 1145 Earl Gilbert, of the house of Clare, came to rebuild Carmarthen castle, which the Cymry had taken in 1137. To win back Ceredigion he also raised a castle in the commote of Mabudryd, at Pencader or near it.[[cite:cb25-lloyd-mabudryd]]",
        "He soon learned how weak Norman power had become. In 1146 Cadell ap Gruffudd, with his young brothers Maredudd and Rhys, attacked the new castle of Mabudryd, took it by storm and slew the garrison.[[cite:cb25-lloyd-mabudryd]] The Welsh chronicle says that Cadell took the castle of Dinweileir, which Earl Gilbert had built, and Lloyd took the two to be the same.[[cite:cb25-brut-1146,cb25-lloyd-mabudryd]] Rhys was the future Lord Rhys, prince of Deheubarth.",
        "## The King at Pencader, 1163",
        "In 1163 Henry II marched into south Wales with a great army. He passed through Carmarthen and crossed the Gwili, and at last found Rhys at Pencader, on the border of Ceredigion.[[cite:cb25-lloyd-1163]] Rhys gave hostages, and the king went back to England.[[cite:cb25-brut-1163]] Gerald of Wales, who called the place Pencadair, ‘the head of the chair’, wrote that Rhys was forced to yield more by trickery than by force.[[cite:cb25-gerald-pencader]]",
        "On that campaign the king asked an old man of Pencader, who had stood by him, what he thought of the war. Gerald kept his answer: ‘This nation, O king, may now, as in former times, be harassed, and in a great measure weakened and destroyed by your and other powers, and it will often prevail by its laudable exertions; but it can never be totally subdued through the wrath of man, unless the wrath of God shall concur.’[[cite:cb25-gerald-oldman]]",
        "And he went on: ‘Nor do I think, that any other nation than this of Wales, or any other language, whatever may hereafter come to pass, shall, in the day of severe examination before the Supreme Judge, answer for this corner of the earth.’[[cite:cb25-gerald-oldman]] Soon afterwards, the chronicle says, Rhys took Cantref Mawr and the castle of Dinefwr.[[cite:cb25-brut-1163]]",
        "## The Parish by the Teifi",
        "Lewis described Llanfihangel-ar-Arth as a parish of 1,993 people on the Teifi, nearly eight miles long and seven broad.[[cite:cb25-lewis-llanfihangel]] Its church of St Michael stands on a height on the south bank, with a wide view over the river. In its churchyard was an old memorial stone in Latin, inscribed Hic Jacet Ulcacinus Filius Senomacili, ‘Here lies Ulcacinus, son of Senomacilus’.[[cite:cb25-lewis-llanfihangel]]",
        "He also noted a lofty bank on the Teifi near the border of Llanllwni, whose history was unknown, and three burial mounds, and fairs held each year on 12 May and 10 October.[[cite:cb25-lewis-llanfihangel]]",
        "## Llwyn Bedw Today",
        "The mound lies in rough pasture, overlooked by Craig Gwrtheyrn. It is a scheduled monument that Cadw holds to be well preserved and of national importance.[[cite:cb25-cadw-llwynbedw]] Whether it was an early castle or the seat of a manor, it belongs to the land of Pencader, where the old man told a king that no nation and no language but this would answer for this corner of the earth.",
        "## Read More",
        "-> battle-pencader.html | The Battle of Pencader, 1041",
        "-> town-pencader.html | Pencader",
        "-> person-gwrtheyrn.html | Gwrtheyrn",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn",
        "-> person-yr-arglwydd-rhys.html | The Lord Rhys",
        "-> person-gerallt-gymro.html | Gerald of Wales",
        "-> town-llandysul.html | Llandysul",
        "-> castles.html | The Castles of Wales",
    ],
    cy=[
        "Twmpath castell bychan ym mhlwyf Llanfihangel-ar-Arth, yn nyffryn Teifi yn Sir Gaerfyrddin, yw Castell Llwyn Bedw.[[cite:cb25-cadw-llwynbedw]] Saif ar ben cefnen isel sy’n rhedeg i gors, ac er iddo gael ei ostwng a’i gloddio, mae’n dal yn heneb gofrestredig o bwys cenedlaethol.[[cite:cb25-cadw-llwynbedw,cb25-gh-llwynbedw]] Nid oes cronicl yn ei enwi. Ond saif yng nghwmwd Mabudryd, yn ymyl Pencader, lle enillodd brenin Gwynedd frwydr, lle cipiwyd castell Normanaidd gan feibion Gruffudd, a lle rhoddodd hen ŵr o’r plwyf yr ateb balchaf yn hanes Cymru i Harri II.[[cite:cb25-lloyd-cantrefmawr,cb25-lloyd-1041,cb25-lloyd-mabudryd,cb25-gerald-oldman]]",
        "|| Lleoliad | Llanfihangel-ar-Arth, Sir Gaerfyrddin[[cite:cb25-cadw-llwynbedw]]",
        "|| Twmpath | Tua 200 troedfedd ar draws ei waelod a 12 troedfedd o uchder[[cite:cb25-cadw-llwynbedw]]",
        "|| Enwau eraill | Llwynbedw; Lwm Bwa[[cite:cb25-gh-llwynbedw]]",
        "|| Cwmwd | Mabudryd, yn y Cantref Mawr[[cite:cb25-lloyd-cantrefmawr]]",
        "|| Gwarchodaeth | Heneb gofrestredig CM021[[cite:cb25-cadw-llwynbedw]]",
        "## Y Twmpath yn y Gors",
        "Mae Cadw yn disgrifio mwnt bychan, 200 troedfedd ar draws ei waelod a 12 troedfedd o uchder. Saif ar ben gogledd-ddwyreiniol cefnen isel sy’n rhedeg allan i gors.[[cite:cb25-cadw-llwynbedw]] Torrodd yr adeiladwyr ar draws gwddf y gefnen ar y de-orllewin â ffos 20 troedfedd o led a 4 troedfedd o ddyfnder. Mewn mannau eraill mae’r twmpath yn codi’n syth o’r tir o’i gwmpas, heb ôl ffos.[[cite:cb25-cadw-llwynbedw]]",
        "Dywedir i’r twmpath gael ei ostwng, a tharfwyd ychydig ar ei ochr ddeheuol. Saif bellach mewn porfa arw, a gwrych yn ymledu dros ei ochrau gogleddol a dwyreiniol.[[cite:cb25-cadw-llwynbedw]] Mae cofnod y Comisiwn Brenhinol yn ei roi’n dwmpath hirgrwn, gwastad ei ben, â ffos, tua 30 wrth 24 metr, a ffos gloddio wedi’i thorri iddo.[[cite:cb25-gh-llwynbedw]]",
        "## Mwnt Cynnar ynteu Maenor?",
        "Galwodd yr hanesydd cestyll D. J. C. King ef yn fwnt gwan, di-siâp, wedi’i ddifrodi, mewn tir corsiog.[[cite:cb25-gh-llwynbedw]] Gwelodd Hughes, a ysgrifennodd amdano yn 1967, fwy. Cafodd y mwnt mewn cyflwr da o hyd er ei fod yn is na’i uchder cyntaf, ag olion ffos 24 troedfedd wrth 6 troedfedd yn ei ochr dde-orllewinol.[[cite:cb25-gh-llwynbedw]] O’i gwmpas, yn y gors, olrheiniodd feili toredig a redai i fyny llethr esmwyth, fel ei bod yn anodd canfod ei ben draw.[[cite:cb25-gh-llwynbedw]]",
        "Credai Hughes ei fod yn fwnt a beili cynnar a syml iawn. Awgrymodd iddo gael ei ddefnyddio wedyn yn allbost i’r castell ym Mhencader, ac yn ddiweddarach eto’n ganolfan maenor, lle cesglid trethi a setlid anghydfodau.[[cite:cb25-gh-llwynbedw]]",
        "Nid yw Philip Davis, o gasetïr Gatehouse, yn siŵr iddo erioed gael ei fwriadu at ryfel. Mae tir uwch yn edrych drosto ar bob ochr, yn anad dim fryngaer o’r Oes Haearn 500 metr i’r gogledd.[[cite:cb25-gh-llwynbedw]] Nid yw mor wan nac mor ddifrodedig ag y dywedodd King, meddai, a gall fod yn ganolfan maenor syml, wedi’i chodi mewn dull hen a rhad.[[cite:cb25-gh-llwynbedw]]",
        "## Craig Gwrtheyrn, Caer Gwrtheyrn",
        "Craig Gwrtheyrn yw’r fryngaer honno, ac mae’n llawer mwy mawreddog na’r mwnt islaw. Mae’n cwmpasu 5½ erw o fewn rhagfur o gerrig garw, ag olion cytiau crynion a phantiau crwn y tu mewn.[[cite:cb25-cadw-gwrtheyrn]] Mae ei phorth ar y llethr mwyaf graddol, i’r de-orllewin, lle mae dau ragfur arall yn gwarchod y ffordd i fyny. Mae’r fynedfa’n suddedig ac â waliau o boptu, ag olion llawr o gerrig crynion.[[cite:cb25-cadw-gwrtheyrn]]",
        "Sonia’r Historia Brittonum am gaer Gwrtheyrn yng ngwlad y Demetae, ger afon Teifi. Ysgrifennodd J. E. Lloyd mai Craig Gwrtheyrn a olygir yn ddiau, ger Llandysul ond ar ochr ddeheuol yr afon, yn yr hyn a ddaeth yn Gantref Mawr.[[cite:cb25-lloyd-gwrtheyrn]] Felly saif mwnt bychan Llwyn Bedw yng nghysgod amddiffynfa sy’n dwyn enw Gwrtheyrn.",
        "## Mabudryd a’r Cantref Mawr",
        "Roedd Llanfihangel-ar-Arth yn y Cantref Mawr, cantref mawr Ystrad Tywi. Ysgrifennodd Lloyd fod ei brysgwydd trwchus yn gysgod i ffoaduriaid a mintai ryfel, ac iddo wneud y Cantref Mawr yn gadarnle annibyniaeth y Cymry wedi i’r Normaniaid ddod.[[cite:cb25-lloyd-cantrefmawr]]",
        "O’i saith cwmwd, roedd Mabelfyw a Mabudryd ar hyd y Teifi, a Mabudryd yn cynnwys Pencader.[[cite:cb25-lloyd-cantrefmawr]] Roedd Pencader o fewn y plwyf hwn, oherwydd ysgrifennodd Lewis am gapel Pencader, yn adfail ers tua chanrif, ac am ysgol Frutanaidd a agorwyd yno yn 1846.[[cite:cb25-lewis-llanfihangel]]",
        "## Brwydr Pencader, 1041",
        "Yn 1041 cyfarfu Gruffudd ap Llywelyn, brenin Gwynedd, â Hywel ab Edwin mewn brwydr ym Mhencader, ger y fan lle cyfarfydd Dyfed, Ceredigion ac Ystrad Tywi.[[cite:cb25-lloyd-1041]] Gruffudd a orfu, a dygodd wraig Hywel. Er hynny, roedd Hywel yn dal yn arglwydd Dyfed ac Ystrad Tywi y flwyddyn ganlynol.[[cite:cb25-lloyd-1041]]",
        "Gosododd Lewis, yn ysgrifennu yn 1849, y frwydr yn y plwyf hwn, a thybiai mai Hywel a gododd hen wersyll ger y pentref ar y pryd.[[cite:cb25-lewis-llanfihangel]]",
        "## Cipio Castell Iarll Gilbert, 1146",
        "Yn 1145 daeth Iarll Gilbert, o dŷ Clare, i ailgodi castell Caerfyrddin, a gipiwyd gan y Cymry yn 1137. Er mwyn ennill Ceredigion yn ôl cododd hefyd gastell yng nghwmwd Mabudryd, ym Mhencader neu gerllaw.[[cite:cb25-lloyd-mabudryd]]",
        "Buan y dysgodd mor wan oedd grym y Normaniaid. Yn 1146 ymosododd Cadell ap Gruffudd, gyda’i frodyr ifanc Maredudd a Rhys, ar gastell newydd Mabudryd, ei gipio trwy ruthr a lladd y gwarchodlu.[[cite:cb25-lloyd-mabudryd]] Dywed y Brut i Gadell gipio castell Dinweileir, a godwyd gan Iarll Gilbert, a thybiai Lloyd mai’r un castell oeddent.[[cite:cb25-brut-1146,cb25-lloyd-mabudryd]] Rhys oedd yr Arglwydd Rhys yn nes ymlaen, tywysog Deheubarth.",
        "## Y Brenin ym Mhencader, 1163",
        "Yn 1163 daeth Harri II i Ddeheubarth â byddin fawr. Aeth trwy Gaerfyrddin a chroesi afon Gwili, a chafodd Rhys o’r diwedd ym Mhencader, ar ffin Ceredigion.[[cite:cb25-lloyd-1163]] Rhoddodd Rhys wystlon, ac aeth y brenin yn ôl i Loegr.[[cite:cb25-brut-1163]] Ysgrifennodd Gerallt Gymro, a alwai’r lle yn Pencadair, ‘pen y gadair’, i Rys gael ei orfodi i ildio trwy ddichell yn fwy na thrwy rym.[[cite:cb25-gerald-pencader]]",
        "Ar yr ymgyrch honno gofynnodd y brenin i hen ŵr o Bencader, a fu’n ffyddlon iddo, beth a feddyliai am y rhyfel. Cadwodd Gerallt ei ateb: gellir aflonyddu ar y genedl hon, O frenin, fel yn yr hen amser, a’i gwanhau a’i difa i raddau mawr gan dy rym di a grymoedd eraill, a bydd yn aml yn trechu trwy ei hymdrechion clodwiw; ond ni chaiff fyth ei llwyr ddarostwng gan lid dyn, oni bydd llid Duw gydag ef.[[cite:cb25-gerald-oldman]]",
        "Ac aeth ymlaen: ni thybiaf y bydd unrhyw genedl ond hon o Gymry, nac unrhyw iaith arall, beth bynnag a ddigwydd, yn ateb dros y gornel hon o’r ddaear ar ddydd y farn fawr gerbron y Barnwr Goruchaf.[[cite:cb25-gerald-oldman]] Yn fuan wedyn, medd y Brut, meddiannodd Rhys y Cantref Mawr a chastell Dinefwr.[[cite:cb25-brut-1163]]",
        "## Y Plwyf ar Lan Teifi",
        "Disgrifiodd Lewis Lanfihangel-ar-Arth fel plwyf o 1,993 o bobl ar afon Teifi, bron wyth milltir o hyd a saith o led.[[cite:cb25-lewis-llanfihangel]] Saif eglwys Sant Mihangel ar fryn ar y lan ddeheuol, â golygfa eang dros yr afon. Yn y fynwent roedd hen garreg goffa Ladin ag arni’r geiriau Hic Jacet Ulcacinus Filius Senomacili, ‘Yma y gorwedd Ulcacinus fab Senomacilus’.[[cite:cb25-lewis-llanfihangel]]",
        "Nododd hefyd glawdd uchel ar y Teifi ger ffin Llanllwni, nad oedd neb yn gwybod ei hanes, a thair tomen gladdu, a ffeiriau a gynhelid bob blwyddyn ar 12 Mai a 10 Hydref.[[cite:cb25-lewis-llanfihangel]]",
        "## Llwyn Bedw Heddiw",
        "Saif y twmpath mewn porfa arw, a Chraig Gwrtheyrn yn edrych drosto. Mae’n heneb gofrestredig y barna Cadw ei bod mewn cyflwr da ac o bwys cenedlaethol.[[cite:cb25-cadw-llwynbedw]] Boed yn gastell cynnar neu’n llys maenor, mae’n perthyn i wlad Pencader, lle dywedodd yr hen ŵr wrth frenin na fyddai yr un genedl nac iaith ond hon yn ateb dros y gornel hon o’r ddaear.",
        "## Rhagor i’w Ddarllen",
        "-> battle-pencader.html | Brwydr Pencader, 1041",
        "-> town-pencader.html | Pencader",
        "-> person-gwrtheyrn.html | Gwrtheyrn",
        "-> person-gruffudd-ap-llywelyn.html | Gruffudd ap Llywelyn",
        "-> person-yr-arglwydd-rhys.html | Yr Arglwydd Rhys",
        "-> person-gerallt-gymro.html | Gerallt Gymro",
        "-> town-llandysul.html | Llandysul",
        "-> castles.html | Cestyll Cymru",
    ],
)


PLACES = [
    ("castell-deudraeth", "Castell Deudraeth", "Castell Deudraeth", "medieval", 52.9136, -4.10121, "by 1188", "castle", "",
     "The stone castle between the Traeth Mawr and the Traeth Bach that Gerald of Wales saw in 1188, newly built by the sons of Cynan ab Owain Gwynedd.",
     "Y castell carreg rhwng y Traeth Mawr a’r Traeth Bach a welodd Gerallt Gymro yn 1188, newydd ei godi gan feibion Cynan ab Owain Gwynedd."),
    ("castell-du-sennybridge", "Castell Du, Sennybridge", "Castell Du, Pontsenni", "medieval", 51.94358, -3.5732, "c. 1262", "castle", "",
     "The stone castle of Rhyd y Briw where the Senni meets the Usk at Sennybridge, thought to have been built by Llywelyn ap Gruffudd about 1262.",
     "Castell carreg Rhyd y Briw lle cyferfydd afon Senni â’r Wysg ym Mhontsenni, y tybir i Lywelyn ap Gruffudd ei godi tua 1262."),
    ("castell-glas", "Castell Glas", "Castell Glas", "medieval", 51.56652, -3.00871, "Middle Ages", "castle", "",
     "The low castle mound at Maesglas, Newport, by the lowest crossing of the Ebbw, once beside the house of Greenfield praised by Thomas Churchyard.",
     "Y twmpath castell isel ym Maesglas, Casnewydd, ger croesfan isaf afon Ebwy, a fu unwaith wrth ymyl plas Greenfield a ganmolwyd gan Thomas Churchyard."),
    ("castell-gronw", "Castell Gronw", "Castell Gronw", "medieval", 52.90202, -3.59208, "Middle Ages", "castle", "",
     "A castle mound on the south bank of the Dee where it leaves Llyn Tegid, near Bala, whose name has been linked with Gronw Pebr of Penllyn.",
     "Twmpath castell ar lan ddeheuol y Ddyfrdwy lle mae’n gadael Llyn Tegid, ger y Bala, y cysylltwyd ei enw â Gronw Pebr o Benllyn."),
    ("castell-gwallter", "Castell Gwallter", "Castell Gwallter", "medieval", 52.46154, -4.02965, "c. 1110", "castle", "",
     "The great motte of Walter de Bec beside the church of Llanfihangel Genau’r Glyn, burned by the sons of Gruffudd ap Cynan in 1136.",
     "Mwnt mawr Walter de Bec ger eglwys Llanfihangel Genau’r Glyn, a losgwyd gan feibion Gruffudd ap Cynan yn 1136."),
    ("castell-llanddeiniolen", "Castell Llanddeiniolen", "Castell Llanddeiniolen", "medieval", 53.16765, -4.14141, "Middle Ages or earlier", "castle", "",
     "A scarped hill of glacial drift in Arfon, called a motte but perhaps a ringwork or an older fort, in a parish of Llys Dinorwig and the slate quarries.",
     "Bryn o ddrifft rhewlifol wedi’i naddu yn Arfon, a elwir yn fwnt ond a all fod yn gylchfur neu’n gaer hŷn, mewn plwyf sy’n cynnwys Llys Dinorwig a’r chwareli llechi."),
    ("castell-llwyn-bedw", "Castell Llwyn Bedw", "Castell Llwyn Bedw", "medieval", 52.03368, -4.28857, "Middle Ages", "castle", "",
     "A small motte in the marsh at Llanfihangel-ar-Arth, below the hillfort of Craig Gwrtheyrn and close to Pencader.",
     "Mwnt bychan yn y gors yn Llanfihangel-ar-Arth, islaw bryngaer Craig Gwrtheyrn ac yn ymyl Pencader."),
]

PHOTOS = {
    "castell-deudraeth": ("Castell Deudraeth - geograph.org.uk - 6370937.jpg", "Castell Deudraeth, the mansion that keeps the old castle’s name",
                          "Castell Deudraeth, y plas sy’n cadw enw’r hen gastell", "Arthur C Harris, CC BY-SA 2.0"),
    "castell-du-sennybridge": ("Houses near Castell Du Sennybridge - geograph.org.uk - 4863028.jpg", "Houses near Castell Du, Sennybridge",
                               "Tai ger Castell Du, Pontsenni", "Nigel Mykura, CC BY-SA 2.0"),
    "castell-glas": ("Small mound at the SE edge of Maesglas, Newport - geograph.org.uk - 2534082.jpg", "The small mound at the edge of Maesglas, Newport",
                     "Y twmpath bychan ar ymyl Maesglas, Casnewydd", "Jaggery, CC BY-SA 2.0"),
    "castell-gronw": ("Old building near Castell Gronw, near Bala - geograph.org.uk - 4498233.jpg", "An old building near Castell Gronw, near Bala",
                      "Hen adeilad ger Castell Gronw, ger y Bala", "Jeremy Bolwell, CC BY-SA 2.0"),
    "castell-gwallter": ("Castell Gwallter - geograph.org.uk - 1142857.jpg", "The top of the motte of Castell Gwallter",
                         "Pen mwnt Castell Gwallter", "Chris Denny, CC BY-SA 2.0"),
    "castell-llanddeiniolen": ("Earthworks at Castell - geograph.org.uk - 4535511.jpg", "The earthworks of Castell, Llanddeiniolen",
                               "Gwrthgloddiau Castell, Llanddeiniolen", "Eric Jones, CC BY-SA 2.0"),
    "castell-llwyn-bedw": ("Churchyard, Llanfihangel-ar-Arth - geograph.org.uk - 4124529.jpg", "The churchyard of Llanfihangel-ar-Arth, the parish of Llwyn Bedw",
                           "Mynwent Llanfihangel-ar-Arth, plwyf Llwyn Bedw", "John Lord, CC BY-SA 2.0"),
}
