"""Pictures for saint pages batch 15 (14 December 2026) (src/saintpages.py): pictures already on the site,
each tied to the saints' church, parish or district."""
PEOPLE = []
_B2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0")
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "saints-of-llandeilo-fawr": _p("St.Teilo's parish Church, Llandeilo - geograph.org.uk - 383965.jpg", "Gerry Lewis", _S2,
      "St Teilo's parish church at Llandeilo, the mother church of the district", "Eglwys blwyf Sant Teilo yn Llandeilo, mam eglwys yr ardal"),
 "saints-of-dyffryn-clwyd": _p("St Peter's Square, Ruthin, North Wales.jpg", "Jim Linwood", _B2,
      "St Peter's Square, Ruthin, the old market town of Dyffryn Clwyd", "Sgwâr San Pedr, Rhuthun, hen dref farchnad Dyffryn Clwyd"),
 "idloes": _p("Llanidloes Great Oak Street.jpg", "firstjaytee", _S2,
      "Great Oak Street in Llanidloes, the town that bears Idloes's name", "Stryd y Dderwen Fawr yn Llanidloes, y dref sy’n dwyn enw Idloes"),
 "saints-of-brycheiniog": _p("Llangammarch Wells Church - geograph.org.uk - 230357.jpg", "Philip Halling", _S2,
      "The church at Llangammarch Wells, on the Camarch in Brycheiniog", "Yr eglwys yn Llangamarch, ar y Camarch ym Mrycheiniog"),
}
