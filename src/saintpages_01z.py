"""Pictures for saint pages batch 1 (src/saintpages.py): each saint's own church, from Wikimedia Commons."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_B4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "cynog": _p("The Defynnog Yew & St Cynog's Church, Powys, Wales.jpg", "Rosser1954", _B4,
             "The church of Saint Cynog at Defynnog, with its ancient yew", "Eglwys Sant Cynog yn Nefynnog, gyda’i hywen hynafol"),
 "collen": _p("St. Collen's Church, Llangollen.jpg", "Meirion", _S2,
              "The church of Saint Collen at Llangollen", "Eglwys Sant Collen yn Llangollen"),
 "curig": _p("Church of St. Curig, Llangurig - geograph.org.uk - 5412907.jpg", "Martin Southwood", _S2,
             "The church of Saint Curig at Llangurig", "Eglwys Sant Curig yn Llangurig"),
 "ursula": _p("St Ursula's Church, Llangwyryfon - geograph.org.uk - 3609827.jpg", "John Lord", _S2,
              "The church of Saint Ursula at Llangwyryfon, ‘the church of the virgins’", "Eglwys y Santes Wrswla yn Llangwyryfon, ‘eglwys y gwyryfon’"),
 "tegla": _p("The Church of St Tegla in Llandegla - geograph.org.uk - 5793712.jpg", "Peter Wood", _S2,
             "The church of Saint Tegla at Llandegla", "Eglwys y Santes Tegla yn Llandegla"),
 "twrog": _p("Eglwys Sant Twrog, Maentwrog St Twrog's church, Maentwrog, Gwynedd, Cymru, Wales 10.JPG", "Llywelyn2000", _S4,
             "The church of Saint Twrog at Maentwrog", "Eglwys Sant Twrog ym Maentwrog"),
 "tydecho": _p("St Tydechos Church, Mallwyd (geograph 2406369).jpg", "Bill Boaden", _S2,
               "The church of Saint Tydecho at Mallwyd", "Eglwys Sant Tydecho ym Mallwyd"),
 "derfel": _p("St Derfels Church, Llandderfel (geograph 5877243).jpg", "John Lord", _S2,
              "The church of Saint Derfel at Llandderfel", "Eglwys Sant Derfel yn Llandderfel"),
 "maelog": _p("Llanfaelog.jpg", "Prosiect Wici Môn", _S4,
              "The church of Saint Maelog at Llanfaelog, Anglesey", "Eglwys Sant Maelog yn Llanfaelog, Môn"),
 "ystyffan": _p("Llansteffan, St Ystyffan - geograph.org.uk - 5438752.jpg", "Dave Kelly", _S2,
                "The church of Saint Ystyffan at Llansteffan", "Eglwys Sant Ystyffan yn Llansteffan"),
 "gwynog": _p("Churchyard of Llanwnog parish church, Powys - geograph.org.uk - 1912493.jpg", "nick macneill", _S2,
              "The churchyard and church of Llanwnog, Saint Gwynog’s church", "Mynwent ac eglwys Llanwnog, eglwys Sant Gwynog"),
 "sulien-sant": _p("The church of St Sulien at Silian - geograph.org.uk - 4455259.jpg", "John Baker", _S2,
              "The church of Saint Sulien at Silian", "Eglwys Sant Sulien yn Silian"),
}
