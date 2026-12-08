"""Pictures for saint pages batch 13 (8 December 2026) (src/saintpages.py): each saint's own church or holy place
from Wikimedia Commons."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "cynyr": _p("Capel y Santes Non, Tyddewi, Sir Benfro - St Non's Chapel, St Davids, Wales 15.jpg", "Llywelyn2000", _S4,
      "St Non's chapel above St Non's Bay, St Davids, where Cynyr's daughter Non bore Dewi",
      "Capel Non uwchben Bae Santes Non, Tyddewi, lle ganwyd Dewi i Non ferch Cynyr"),
 "gnawan": _p("Manorowen Church - geograph.org.uk - 1729815.jpg", "Martyn Harries", _S2,
      "The church at Manorowen, Pembrokeshire", "Yr eglwys ym Maenor Owen, Sir Benfro"),
 "tudclyd": _p("Parish Church of St Tudclud, Penmachno, Gwynedd, Wales; Eglwys Sant Tudclud, Penmachno 84.jpg", "Llywelyn2000", _S4,
      "St Tudclud's church at Penmachno", "Eglwys Sant Tudclud, Penmachno"),
 "egwad": _p("Eglwys Llanegwad, Llanegwad Church (geograph 6578976).jpg", "Alan Richards", _S2,
      "The church of Llanegwad in the Tywi valley", "Eglwys Llanegwad yn nyffryn Tywi"),
 "bugi": _p("Church of St Agatha in Llanymynech.jpg", "Rtenny", _S4,
      "The church at Llanymynech, on the Severn borderland where Bugi lived", "Yr eglwys yn Llanymynech, ar y ffin ger Hafren lle bu Bugi'n byw"),
}
