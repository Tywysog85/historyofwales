"""Eight new people (Ifan said yes on 29 November 2026), added two a day in the week of 30 November 2026:
Zephaniah Williams and Dafydd Gam (Monday), then Gareth Jones, Paul Robeson and the Welsh miners, Sir Thomas Picton,
Gwladus Ddu, Arthur Prince of Wales and Sir John Wynn of Gwydir. The person entries (people2.py adds PEOPLE) and the
pictures on their pages (FIGS: Commons file, maker, licence, licence link, caption EN, caption CY, width, height; TOP:
the picture at the top of each page). The ten-minute pages are in src/person_long_eight.py.
The id "gwladys" is the saint, daughter of Brychan, so Llywelyn the Great's daughter will be "gwladus-ddu".
Pictures found on Wikimedia Commons through the PC's built-in browser, 30 November 2026.
House rules (EDITORIAL.md): proud, nothing negative about Welsh figures, sources beside claims, no Wikipedia.
"""
from people2a import P as _P

PEOPLE = [
    _P("zephaniah-williams", "industrial", "1795–1874", "Zephaniah Williams", "Zephaniah Williams", "Chartist leader of the Newport Rising", "Arweinydd Siartaidd Gwrthryfel Casnewydd", "", "politics",
       "Master collier and innkeeper of Blaina who led the men of the northern valleys to Newport in November 1839, and who, sent to Tasmania for life, found coal there and opened its coalfields.",
       "Meistr glo a thafarnwr o Flaenau a arweiniodd wŷr y cymoedd gogleddol i Gasnewydd ym mis Tachwedd 1839, ac a gafodd, wedi’i alltudio am oes i Tasmania, lo yno ac agor ei meysydd glo.",
       ["Zephaniah Williams was born at Argoed in the parish of Bedwellty in 1795. He became a master collier and mineral agent at Blaina, kept the Royal Oak at Coalbrookvale, and defended his own views in print. The Working Men’s Association of the valley met in his house.",
        "On the night of 3 November 1839 he led the column from Nant-y-glo and Blaina towards Newport. Condemned to death for high treason with John Frost and William Jones, he was sent to Van Diemen’s Land for life, where he discovered coal, opened mines on the Mersey and built homes for Welsh colliers. He died at Launceston in 1874."],
       ["Ganed Zephaniah Williams yn Argoed ym mhlwyf Bedwellte yn 1795. Daeth yn feistr glo ac yn asiant mwynau ym Mlaenau, cadwodd y Royal Oak yn Coalbrookvale, ac amddiffynnodd ei farn ei hun mewn print. Cyfarfu Cymdeithas y Gweithwyr y cwm yn ei dŷ.",
        "Ar noson 3 Tachwedd 1839 arweiniodd y golofn o Nant-y-glo a Blaenau tua Chasnewydd. Wedi’i ddedfrydu i farwolaeth am deyrnfradwriaeth gyda John Frost a William Jones, fe’i halltudiwyd am oes i Dir Van Diemen, lle darganfu lo, agor pyllau ar afon Mersey a chodi tai i lowyr o Gymru. Bu farw yn Launceston yn 1874."]),
    _P("dafydd-gam", "medieval", "died 1415", "Dafydd Gam", "Dafydd Gam", "The Welsh hero of Agincourt", "Arwr Cymreig Agincourt", "", "heroes",
       "Squire of Brecknock, of the line of Einion Sais, who fought for his lord Henry of Lancaster all his life and fell at Agincourt in 1415 fighting for Henry V; Welsh tradition holds he was knighted on the field. He was the forefather of the Herberts and the Games.",
       "Yswain o Frycheiniog, o linach Einion Sais, a ymladdodd dros ei arglwydd Harri o Lancaster ar hyd ei oes ac a syrthiodd yn Agincourt yn 1415 yn ymladd dros Harri V; mae traddodiad Cymru’n dal iddo gael ei urddo’n farchog ar y maes. Ef oedd hynafiad yr Herbertiaid a’r Gemiaid.",
       ["Dafydd ap Llywelyn ap Hywel, called Gam, was the son of a landowner of Pen-pont on the Usk and of Peytyn Gwyn near Brecon. The lordship of Brecon belonged to Henry Bolingbroke, and Dafydd was his man: a king’s esquire from 1400, and loyal to the house of Lancaster to the end.",
        "He went to France with Henry V in 1415 and was among the few on the English side who fell at Agincourt, knighted, tradition says, as he lay dying. Through his daughter Gwladys he was forefather of the Herberts, Earls of Pembroke, and his sons’ line, the Games, led Brecknock for two and a half centuries."],
       ["Roedd Dafydd ap Llywelyn ap Hywel, a elwid yn Gam, yn fab i dirfeddiannwr o Ben-pont ar afon Wysg ac o Beytyn Gwyn ger Aberhonddu. Eiddo Harri Bolingbroke oedd arglwyddiaeth Aberhonddu, a’i ŵr ef oedd Dafydd: ysgwier y brenin o 1400, ac yn deyrngar i dŷ Lancaster hyd y diwedd.",
        "Aeth i Ffrainc gyda Harri V yn 1415 ac roedd ymhlith yr ychydig ar ochr Lloegr a syrthiodd yn Agincourt, wedi’i urddo’n farchog, yn ôl y traddodiad, wrth iddo orwedd yn marw. Drwy ei ferch Gwladys roedd yn hynafiad i’r Herbertiaid, Ieirll Penfro, a bu llinach ei feibion, y Gemiaid, yn arwain Brycheiniog am ddwy ganrif a hanner."]),
]

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA3 = ("CC BY-SA 3.0", _C + "by-sa/3.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    # Zephaniah Williams
    "zw-portrait": _f("Zephaniah Williams - Illustrated Australian News (1874).jpg", "Illustrated Australian News, 13 July 1874", _PD,
                      "Zephaniah Williams, from the portrait printed in the Illustrated Australian News in July 1874, two months after his death at Launceston",
                      "Zephaniah Williams, o’r portread a argraffwyd yn yr Illustrated Australian News ym mis Gorffennaf 1874, ddeufis wedi ei farw yn Launceston", 4063, 4882),
    "zw-blaina": _f("Blaina from Bryncelyn.jpg", "Andy Dolman", _SA2,
                    "Blaina in the valley of the Ebwy Fach, where Zephaniah Williams was a master collier and kept the Royal Oak, the meeting place of the Chartists of the valley",
                    "Blaenau yng nghwm Ebwy Fach, lle bu Zephaniah Williams yn feistr glo ac yn cadw’r Royal Oak, man cyfarfod Siartwyr y cwm", 640, 480),
    "zw-westgate": _f("Newport, Westgate Hotel (geograph 5040411).jpg", "Mike Faherty", _SA2,
                      "The Westgate Hotel, Newport, where the marchers of 4 November 1839 met the soldiers’ fire",
                      "Gwesty’r Westgate, Casnewydd, lle wynebodd gorymdeithwyr 4 Tachwedd 1839 dân y milwyr", 1024, 750),
    "zw-sculpture": _f("Newport - Chartist Sculpture.jpg", "Sumit Surai", _SA4,
                       "The Chartist sculpture before the Westgate Hotel in Newport, raised to the men who marched for the vote",
                       "Cerflun y Siartwyr o flaen Gwesty’r Westgate yng Nghasnewydd, a godwyd i’r dynion a orymdeithiodd dros y bleidlais", 5731, 3888),
    "zw-launceston": _f("Launceston-Tasmania-Australia05.JPG", "Diego Delso", _SA3,
                        "Launceston in northern Tasmania, where Zephaniah Williams died on 8 May 1874, in his eightieth year",
                        "Launceston yng ngogledd Tasmania, lle bu farw Zephaniah Williams ar 8 Mai 1874, yn ei bedwar ugeinfed flwyddyn", 3888, 2592),
    # Dafydd Gam
    "dg-penpont": _f("Pen Pont - Brecknockshire.jpeg", "John Preston Neale, engraved by Thomas Higham, 1822", _PD,
                     "Pen-pont on the Usk above Brecon, engraved in 1822; near here stood Castell Einion Sais, home of Dafydd Gam’s forefathers",
                     "Pen-pont ar afon Wysg uwchlaw Aberhonddu, wedi’i ysgythru yn 1822; gerllaw safai Castell Einion Sais, cartref hynafiaid Dafydd Gam", 900, 668),
    "dg-garth": _f("St Davids Church, Garthbrengy (geograph 3451810).jpg", "Philip Halling", _SA2,
                   "St David’s Church, Garthbrengy, the parish above the Honddu where Dafydd Gam’s father bought the farms of Peytyn",
                   "Eglwys Dewi Sant, Garthbrengi, y plwyf uwchben afon Honddu lle prynodd tad Dafydd Gam ffermydd Peytyn", 1024, 680),
    "dg-arms": _f("Arms of Sir Dafydd Gam.jpg", "From Thomas Pennant’s own extra-illustrated Tour in Wales (National Library of Wales)", _PD,
                  "The arms of Sir Dafydd Gam, drawn for Thomas Pennant’s own copy of his Tour in Wales",
                  "Arfbais Syr Dafydd Gam, a dynnwyd ar gyfer copi Thomas Pennant ei hun o’i Tour in Wales", 609, 676),
    "dg-agincourt": _f("Battle of Agincourt, St. Alban's Chronicle by Thomas Walsingham.jpg", "St Albans Chronicle, fifteenth century (Lambeth Palace Library)", _PD,
                       "The battle of Agincourt, 25 October 1415, painted in a fifteenth-century copy of the St Albans Chronicle",
                       "Brwydr Agincourt, 25 Hydref 1415, wedi’i phaentio mewn copi o’r bymthegfed ganrif o Gronicl St Albans", 1500, 1249),
    "dg-gwladys": _f("Abergavenny, St. Mary's Priory Church, Sir William ap Thomas (d.1446) and his wife, Gwladys memorial - geograph.org.uk - 7056808.jpg", "Michael Garlick", _SA2,
                     "Gwladys, daughter of Dafydd Gam, lies beside her second husband, Sir William ap Thomas of Raglan, in St Mary’s Priory Church, Abergavenny",
                     "Gorwedd Gwladys, merch Dafydd Gam, wrth ochr ei hail ŵr, Syr Wiliam ap Thomas o Raglan, yn Eglwys Priordy’r Santes Fair, y Fenni", 7815, 5210),
    "dg-games": _f("Brecon Cathedral, The Games Monument - geograph.org.uk - 7050774.jpg", "Michael Garlick", _SA2,
                   "The Games monument in Brecon Cathedral, raised about 1555 to the Games of Aberbrân, Dafydd Gam’s descendants",
                   "Cofeb y Gemiaid yn Eglwys Gadeiriol Aberhonddu, a godwyd tua 1555 i Gemiaid Aberbrân, disgynyddion Dafydd Gam", 6087, 4058),
}
TOP = {
    "zephaniah-williams": "Zephaniah Williams - Illustrated Australian News (1874).jpg",
    "dafydd-gam": "Pen Pont - Brecknockshire.jpeg",
}
