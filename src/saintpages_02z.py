"""Pictures for saint pages batch 2 (src/saintpages.py): each saint's own church from Wikimedia Commons, or a
picture already on the site where Commons has none of the church."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "ffraid": _p("St Bride's Church Cwmdaudwr, Powys, Wales - Eglwys y Santes Ffraid, Llansanffraid Cwmdeuddwr 20.jpg", "Llywelyn2000", _S4,
              "The church of Saint Ffraid at Llansanffraid Cwmdeuddwr, one of her many churches in Wales", "Eglwys y Santes Ffraid yn Llansanffraid Cwmdeuddwr, un o’i heglwysi niferus yng Nghymru"),
 "ciwa": _p("P1080007 The church of St James at Llangua, Monmouthshire.jpg", "Ceratostigma", _S4,
            "The church at Llangua, Llangiwa, the church of Saint Ciwa", "Yr eglwys yn Llangiwa, eglwys y Santes Ciwa"),
 "ffinan": _p("Eglwys Llanffinan - geograph.org.uk - 515595.jpg", "Eric Jones", _S2,
              "The small church of Llanffinan, near Ceint in Môn", "Eglwys fach Llanffinan, ger Ceint ym Môn"),
 "teyrnog": _p("The church of St Tyrnog and part of its burial ground at Llandyrnog - geograph.org.uk - 5981932.jpg", "Peter Wood", _S2,
               "The church of Saint Teyrnog at Llandyrnog", "Eglwys Sant Teyrnog yn Llandyrnog"),
 "ufelwy": "c:Liber Landavensis binding.png",
 "cyngar": _p("St Cynfarch and St Cyngar's Church, Hope, Flintshire (2).JPG", "Rept0n1x", _S3,
              "The church of Saints Cynfarch and Cyngar at Yr Hob (Hope)", "Eglwys Cynfarch a Chyngar yn yr Hob"),
 "lleuddad": _p("Bardsey Abbey - geograph.org.uk - 6234345.jpg", "Eirian Evans", _S2,
                "The ruins of the abbey on Ynys Enlli, where Lleuddad was abbot", "Adfeilion yr abaty ar Ynys Enlli, lle bu Lleuddad yn abad"),
 "elined": "g:holy-brecon",
 "amwn-ddu": "g:place-llanilltud",
 "ceinwen": _p("Gateway and St Ceinwen's Church, Llangeinwen, Ynys Mon, Wales 01.jpg", "Monsyn", _S4,
               "The gateway and church of Saint Ceinwen at Llangeinwen, Môn", "Porth ac eglwys y Santes Ceinwen yn Llangeinwen, Môn"),
 "cynidr": _p("Church of St Peter ^ St Cynidr, Glasbury - geograph.org.uk - 3651686.jpg", "John Lord", _S2,
              "The church of Saints Peter and Cynidr at Glasbury, Y Clas ar Wy", "Eglwys Pedr a Chynidr yn y Clas ar Wy"),
 "peulin": _p("St. Paulinus' Church, Llangors - geograph.org.uk - 5243959.jpg", "Gareth James", _S2,
              "The church of Saint Peulin at Llangors", "Eglwys Sant Peulin yn Llan-gors"),
}
