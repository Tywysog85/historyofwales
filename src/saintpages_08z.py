"""Pictures for saint pages batch 8 (3 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons, or a picture already on the site where Commons has none (Gwynen, Cynheiddon)."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_B4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")
_C0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "hywel-sant": _p("St. Hywel's Church, Llanhowell - geograph.org.uk - 6906167.jpg", "Jeff Gogarty", _S2,
      "St Hywel's church at Llanhowell near St Davids", "Eglwys Hywel yn Llanhywel ger Tyddewi"),
 "eigion": _p("St Eigon Llanigon - geograph.org.uk - 8146229.jpg", "Bill Nicholls", _S2,
      "St Eigon's church at Llanigon near Hay", "Eglwys Eigion yn Llanigon ger y Gelli"),
 "cyndeyrn-ab-cyngar": _p("Llangyndeyrn Parish Church - geograph.org.uk - 978330.jpg", "Dylan Moore", _S2,
      "The parish church of Llangyndeyrn in the Gwendraeth valley", "Eglwys plwyf Llangyndeyrn yng Nghwm Gwendraeth"),
 "maethlu": _p("Eglwys Sant Maethlu, Llanfaethlu - geograph.org.uk - 2638433.jpg", "John Firth", _S2,
      "St Maethlu's church at Llanfaethlu, Anglesey", "Eglwys Maethlu yn Llanfaethlu, Môn"),
 "teulyddog": _p("St Peter's Church, Carmarthen - geograph.org.uk - 5522701.jpg", "Stephen McKay", _S2,
      "St Peter's church at Carmarthen, where Teulyddog's monastery stood", "Eglwys Bedr yng Nghaerfyrddin, lle safai mynachlog Teulyddog"),
 "gwyddyn": _p("St Wddyn Church, Llanwddyn, Wales.jpg", "Rosser1954", _B4,
      "St Wddyn's church at Llanwddyn above Lake Vyrnwy", "Eglwys Wddyn yn Llanwddyn uwchben Llyn Efyrnwy"),
 "gredfyw": _p("St Rhedyw's Church, Llanllyfni - geograph.org.uk - 6995086.jpg", "Chris Andrews", _S2,
      "St Rhedyw's church at Llanllyfni, Arfon", "Eglwys Rhedyw yn Llanllyfni, Arfon"),
 "gwynen": "g:holy-llanbadarn",
 "gredifael": _p("Eglwys Credifael, Penmynydd, 2007.jpg", "GeraintTudur2", _S3,
      "St Gredifael's church at Penmynydd, Anglesey", "Eglwys Gredifael ym Mhenmynydd, Môn"),
 "cynheiddon": "g:holy-brecon",
 "iddon": _p("St. Teilo's church, Llantilio Crossenny (geograph 6270148).jpg", "Jonathan Thacker", _S2,
      "St Teilo's church at Llantilio Crossenny, Iddon's gift to Teilo", "Eglwys Teilo yn Llandeilo Gresynni, rhodd Iddon i Deilo"),
 "cynbryd": _p("St Cynbryd's Church, Llanddulas.jpg", "Sojourner in the earth", _C0,
      "St Cynbryd's church at Llanddulas", "Eglwys Cynbryd yn Llanddulas"),
 "cynddylig": _p("Church of St Rhystyd.jpg", "Jason.nlw", _S3,
      "The church of Llanrhystud, Ceredigion", "Eglwys Llanrhystud, Ceredigion"),
 "dingad-ab-brychan": _p("St Dingat's Church, Llandovery - geograph.org.uk - 3158337.jpg", "Jaggery", _S2,
      "St Dingat's church at Llandovery", "Eglwys Dingad yn Llanymddyfri"),
 "llywel": _p("St David's church, Llywel (geograph 3461310 cropped).jpg", "Philip Halling", _S2,
      "The church of Llywel in Brycheiniog", "Eglwys Llywel ym Mrycheiniog"),
 "tegai": _p("St. Tegais Church, Llandegai (geograph 2164946).jpg", "Meirion", _S2,
      "St Tegai's church at Llandegai near Bangor", "Eglwys Tegai yn Llandygái ger Bangor"),
 "cathan": _p("Church of St Cathen, Llangathen, Carmarthenshire.jpg", "Ken Day", _S4,
      "St Cathen's church at Llangathen in the Tywi valley", "Eglwys Cathan yn Llangathen yn Nyffryn Tywi"),
 "heilin": _p("St. Cyngar's Parish Church, Llangefni - geograph.org.uk - 2720930.jpg", "Meirion", _S2,
      "St Cyngar's church at Llangefni, near Heilin's chapel at Trefollwyn", "Eglwys Cyngar yn Llangefni, ger capel Heilin yn Nhrefollwyn"),
 "clydwyn": _p("St Cledwyns Church Llanglydwen.jpg", "Karen Sawyer", _S4,
      "St Cledwyn's church at Llanglydwen on the Taf", "Eglwys Clydwyn yn Llanglydwen ar lan Taf"),
 "saints-of-north-pembrokeshire": _p("St Cristiolus Church Eglwyswrw - geograph.org.uk - 3005944.jpg", "Dave Spicer", _S2,
      "The church of Eglwyswrw, once the church of Saint Gwrw", "Eglwys Eglwyswrw, eglwys Gwrw gynt"),
}
