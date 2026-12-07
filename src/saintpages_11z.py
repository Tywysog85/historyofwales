"""Pictures for saint pages batch 11 (7 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons, or a picture already on the site."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "gwynio": _p("St Gwinio's Church at Llanwinio - geograph.org.uk - 3475557.jpg", "Peter Wood", _S2,
      "St Gwynio's church at Llanwinio, Carmarthenshire", "Eglwys Gwynio yn Llanwynio, Sir Gaerfyrddin"),
 "eurgain": _p("Church Of St Eurgain And St Peter, Northop.jpg", "Pete Rigby", _S4,
      "The church of St Eurgain and St Peter at Northop, Flintshire", "Eglwys Eurgain a Phedr yn Llaneurgain, Sir y Fflint"),
 "gwynhoedl": _p("St Gwynhoedl's Church, Llangwnnadl, east side and church yard.jpg", "TuK Bassler", _S4,
      "St Gwynhoedl's church at Llangwnnadl in Llŷn", "Eglwys Gwynhoedl yn Llangwnnadl, Llŷn"),
 "gwyddelan": _p("St Gwyddelan's Church, Dolwyddelan - geograph.org.uk - 1568435.jpg", "Eirian Evans", _S2,
      "St Gwyddelan's church at Dolwyddelan", "Eglwys Gwyddelan yn Nolwyddelan"),
 "gwrddelw": "g:place-caerleon",
 "meirion": "g:cast-criccieth",
 "arianell": "g:holy-llandaff",
}
