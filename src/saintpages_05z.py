"""Pictures for saint pages batch 5 (30 November 2026) (src/saintpages.py): each saint's own church or well from Wikimedia Commons, or a
picture already on the site where Commons has none."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_B2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0")
_B3 = ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")
_B4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")
_C0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0")
_PD = ("Public domain", "https://commons.wikimedia.org/wiki/Commons:Licensing")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "sadwrn-farchog": _p("St Sadwrn's Church Llansadwrn, Anglesey - geograph.org.uk - 6993565.jpg", "Brian Deegan", _S2,
      "The church of Saint Sadwrn at Llansadwrn, Môn, where his gravestone is kept", "Eglwys Sant Sadwrn yn Llansadwrn, Môn, lle cedwir ei garreg fedd"),
 "noethon": _p("St Jerome's Church, Llangwm - geograph.org.uk - 1234287.jpg", "Eirian Evans", _S2,
      "The church at Llangwm, near Dinmael, the parish of Noethon's chapel", "Yr eglwys yn Llangwm, ger Dinmael, plwyf capel Noethon"),
 "llonio": _p("St Llonio's Church, Llandinam - geograph.org.uk - 3092998.jpg", "John Lord", _S2,
      "The church of Saint Llonio at Llandinam, by the Hafren", "Eglwys Sant Llonio yn Llandinam, ger afon Hafren"),
 "cyfelach": _p("Llangyfelach Church (geograph 6059218).jpg", "Alan Hughes", _S2,
      "The church at Llangyfelach, north of Abertawe", "Yr eglwys yn Llangyfelach, i’r gogledd o Abertawe"),
 "ismael": _p("St. Ishmael's Parish Church, Pembrokeshire - geograph.org.uk - 2093719.jpg", "nick macneill", _S2,
      "The parish church of Saint Ismael at St Ishmael's, Sir Benfro", "Eglwys blwyf Sant Ismael yn Llanismel, Sir Benfro"),
 "sawyl": _p("St Sawyl's Church, Llansawel - geograph.org.uk - 6142873.jpg", "Chris Andrews", _S2,
      "The church of Saint Sawyl at Llansawel, Sir Gâr", "Eglwys Sant Sawyl yn Llansawel, Sir Gâr"),
 "sant-ab-ceredig": _p("River Teifi and Henllan Bridge - geograph.org.uk - 724320.jpg", "Marion Phillips", _S2,
      "The river Teifi at Henllan, in the land of Sant’s family", "Afon Teifi yn Henllan, yng ngwlad teulu Sant"),
 "caffo": _p("Sant Caffo - St Caffo's Church, Llangaffo, a village in Anglesey, Wales 17.jpg", "Llywelyn2000", _S4,
      "The church of Saint Caffo at Llangaffo, Môn", "Eglwys Sant Caffo yn Llangaffo, Môn"),
 "madrun": _p("St Madryn's Church, Trawsfynydd - geograph.org.uk - 1314881.jpg", "Eirian Evans", _S2,
      "The church of Saint Madrun at Trawsfynydd", "Eglwys y Santes Madrun yn Nhrawsfynydd"),
 "afan-buellt": _p("Llanafan Fawr Church.jpg", "Gammock", _S4,
      "The church of Saint Afan at Llanafan Fawr, Buellt", "Eglwys Sant Afan yn Llanafan Fawr, Buellt"),
 "ceidio": _p("Eglwys Ceidio Sant-St Ceidio's Church, Ceidio - geograph.org.uk - 1935433.jpg", "Eric Jones", _S2,
      "The church of Saint Ceidio at Ceidio, Llŷn", "Eglwys Sant Ceidio yng Ngheidio, Llŷn"),
 "peblig": _p("Eglwys Llanbeblig, Caernarfon - geograph.org.uk - 2540933.jpg", "Meirion", _S2,
      "The church of Saint Peblig at Llanbeblig, Caernarfon, beside Segontium", "Eglwys Sant Peblig yn Llanbeblig, Caernarfon, ger Segontium"),
 "saeran": _p("Eglwys Sant Saeran, Llanynys, Sir Ddinbych - Parish Church of St Saeran A Grade I Listed Building in Llanynys, Denbighshire, Wales 07.jpg", "Llywelyn2000", _S4,
      "The church of Saint Saeran at Llanynys, Dyffryn Clwyd", "Eglwys Sant Saeran yn Llanynys, Dyffryn Clwyd"),
 "llywelyn-sant": _p("Welshpool, St Mary (geograph 4672837).jpg", "Dave Kelly", _S2,
      "St Mary's church at Y Trallwng, near the site of Llywelyn's chapel", "Eglwys y Santes Fair yn y Trallwng, ger safle capel Llywelyn"),
 "elaeth": _p("St Eleth's Church, Amlwch - geograph.org.uk - 3996984.jpg", "Eirian Evans", _S2,
      "The church of Saint Elaeth at Amlwch, Môn", "Eglwys Sant Elaeth yn Amlwch, Môn"),
 "edwen": _p("St Edwen's church. Llanedwen - geograph.org.uk - 5236899.jpg", "David Purchase", _S2,
      "The church of Saint Edwen at Llanedwen, by the Menai", "Eglwys y Santes Edwen yn Llanedwen, ger y Fenai"),
 "cado": _p("Llancarfan, St Cadoc (35873785235).jpg", "The National Churches Trust", _B2,
      "The church at Llancarfan, among whose saints Cado is counted", "Yr eglwys yn Llancarfan, y cyfrifir Cado ymhlith ei saint"),
 "caemen": _p("St Margaret's Church at Eglwys Gymyn - geograph.org.uk - 4814822.jpg", "welshbabe", _S2,
      "The church at Eglwys Gymyn, Sir Gâr, Caemen's church", "Yr eglwys yn Eglwys Gymyn, Sir Gâr, eglwys Caemen"),
 "tegiwg": _p("St Beuno's church, Clynnog-fawr - geograph.org.uk - 4622520.jpg", "David Purchase", _S2,
      "The church of Saint Beuno at Clynnog Fawr, near Tegiwg's well", "Eglwys Sant Beuno yng Nghlynnog Fawr, ger ffynnon Tegiwg"),
 "cymorth": _p("The church of St Brynach, Nevern - geograph.org.uk - 3288769.jpg", "Dylan Moore", _S2,
      "The church of Saint Brynach at Nanhyfer, Cymorth's husband", "Eglwys Sant Brynach yn Nanhyfer, gŵr Cymorth"),
 "nefydd": _p("St Nefydd and St Mary, Llannefydd - geograph.org.uk - 784864.jpg", "Eirian Evans", _S2,
      "The church of Saint Nefydd and Saint Mary at Llannefydd", "Eglwys Sant Nefydd a’r Santes Fair yn Llannefydd"),
 "aelrhiw": _p("Eglwys S Aelrhiw Rhiw - geograph.org.uk - 568280.jpg", "Alan Fryer", _S2,
      "The church of Saint Aelrhiw at Rhiw, Llŷn", "Eglwys Sant Aelrhiw yn y Rhiw, Llŷn"),
 "merin": "g:place-enlli",
 "lleuci": "g:holy-llanbadarn",
}
