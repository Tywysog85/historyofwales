"""Five-minute top-ups, batch gsd4d (Ifan, 23 and 25 November 2026: every page people search for at least a 5-minute
read). Sources only: the new text itself is in src/ref_topics_gsd.py (topic guides), src/visit_gsd.py (days out),
src/ages_gsd.py (the Stone Age) and src/mabinogi_gsd.py (Peredur). Most of their sources are already on the site."""
CITES = {}
ADD = {}


def _c(key, short, t, by, note, url, lang="en"):
    CITES[key] = dict(short=short, t=t, by=by, note=note, url=url, lang=lang)


_CADW = ("Cadw, Welsh Government", "Cadw, Llywodraeth Cymru")

_c("g4d-cadw-conwy", ("Cadw", "Cadw"), "Conwy Castle", _CADW,
   ("Edward I and his architect Master James of St George built the castle and the town walls in ‘a barely believable four "
    "years between 1283 and 1287’; the castle has eight lofty towers and the most intact set of medieval royal apartments "
    "in Wales, and the town is still enclosed by an unbroken 1,400-yard (0.8 miles) ring of walls; part of the World Heritage "
    "Site of the castles of Edward I.",
    "Cododd Edward I a’i bensaer Meistr James o St George y castell a muriau’r dref mewn pedair blynedd ryfeddol rhwng 1283 "
    "a 1287; mae gan y castell wyth tŵr uchel a’r set fwyaf cyflawn o fflatiau brenhinol canoloesol yng Nghymru, ac mae "
    "cylch di-dor o furiau 1,400 llath (0.8 milltir) yn amgylchynu’r dref o hyd; rhan o Safle Treftadaeth y Byd cestyll Edward I."),
   "https://cadw.gov.wales/visit/places-to-visit/conwy-castle")

_c("g4d-cadw-whitecastle", ("Cadw", "Cadw"), "White Castle", _CADW,
   ("The best preserved and most imposing of the Three Castles of Monmouthshire with Grosmont and Skenfrith, built to control "
    "the border; first of earth and timber, later rebuilt in stone; its medieval name may come from the white rendering on "
    "its masonry; the Lord Edward, later Edward I, took possession of the Three Castles in 1254, and it was his first Welsh castle.",
    "Y gorau ei gyflwr a’r mwyaf mawreddog o Dri Chastell Sir Fynwy gyda’r Grysmwnt ac Ynysgynwraidd, a godwyd i reoli’r "
    "ffin; o bridd a phren i ddechrau, ac wedyn o garreg; efallai mai’r rendr gwyn ar ei furiau a roddodd ei enw canoloesol "
    "iddo; cymerodd yr Arglwydd Edward, Edward I wedyn, y Tri Chastell yn 1254, a hwn oedd ei gastell Cymreig cyntaf."),
   "https://cadw.gov.wales/visit/places-to-visit/white-castle")

_c("g4d-cadw-skenfrith", ("Cadw", "Cadw"), "Skenfrith Castle", _CADW,
   ("One of the Three Castles of Gwent, on the banks of the River Monnow above a main route between Wales and England; the "
    "ruins seen today are of the later fortress built in the thirteenth century by Hubert de Burgh, its walls round a "
    "central round tower like the keeps of Bronllys and Tretower.",
    "Un o Dri Chastell Gwent, ar lan afon Mynwy uwchben un o’r prif ffyrdd rhwng Cymru a Lloegr; adfeilion y gaer "
    "ddiweddarach a gododd Hubert de Burgh yn y drydedd ganrif ar ddeg a welir heddiw, a’i muriau o amgylch tŵr crwn "
    "canolog fel gorthwr Bronllys a Thretŵr."),
   "https://cadw.gov.wales/visit/places-to-visit/skenfrith-castle")
