"""Pictures for saint pages batch 7 (2 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "dyfrwyr": _p("St Teilo's Church, Llanddowror - geograph.org.uk - 5075547.jpg", "John Lord", _S2,
      "St Teilo's church at Llanddowror, the church of the Seven Saints", "Eglwys Teilo yn Llanddowror, eglwys y Saith Sant"),
 "usyllt": _p("St Issells Church Saundersfoot (geograph 4719073).jpg", "welshbabe", _S2,
      "St Issell's church near Saundersfoot, Llan Usyllt", "Eglwys Usyllt ger Saundersfoot"),
 "henwg": _p("Church of St John the Baptist, Llanhennock - geograph.org.uk - 1702733.jpg", "John Lord", _S2,
      "The church at Llanhennock, Llanhenwg, near Caerleon", "Yr eglwys yn Llanhenwg ger Caerllion"),
 "tyfrydog": _p("St Tyfrydog Church in Llandyfrydog - geograph.org.uk - 193473.jpg", "Nigel Williams", _S2,
      "St Tyfrydog's church at Llandyfrydog, Anglesey", "Eglwys Tyfrydog yn Llandyfrydog, Môn"),
 "gofor": _p("Llanover Church - geograph.org.uk - 1287703.jpg", "Philip Halling", _S2,
      "The church at Llanover, Gofor's old church in Gwent", "Yr eglwys yn Llanofer, hen eglwys Gofor yng Ngwent"),
 "tyfai": _p("Lamphey church - geograph.org.uk - 2610195.jpg", "Philip Halling", _S2,
      "The church of Lamphey, Llandyfái, in Pembrokeshire", "Eglwys Llandyfái yn Sir Benfro"),
 "celynin": _p("Llangelynin Old Church - geograph.org.uk - 6126073.jpg", "Chris Gunns", _S2,
      "Llangelynin old church in the hills above the Conwy valley", "Hen eglwys Llangelynin yn y bryniau uwch Dyffryn Conwy"),
 "cadfarch": _p("Church of St Cadfarch, Penegoes - geograph.org.uk - 5887395.jpg", "John Lucas", _S2,
      "St Cadfarch's church at Penegoes near Machynlleth", "Eglwys Cadfarch ym Mhenegoes ger Machynlleth"),
 "cywair": _p("Church of St. Cywair, Llangywer, Gwynedd, wales.JPG", "Llywelyn2000", _S3,
      "St Cywair's church at Llangower by Llyn Tegid", "Eglwys Cywair yn Llangywer ger Llyn Tegid"),
 "tybie": _p("Llandybie Church of St. Tybie from west.jpg", "Ken Day", _S4,
      "St Tybie's church at Llandybie", "Eglwys Tybïe yn Llandybïe"),
 "gwrnerth": _p("Welshpool, St Mary (geograph 4672837).jpg", "Dave Kelly", _S2,
      "St Mary's church at Welshpool, where Llywelyn and Gwrnerth had their chapel", "Eglwys y Santes Fair yn y Trallwng, lle bu capel Llywelyn a Gwrnerth"),
 "pedyr": _p("St Peter's Church, Lampeter - geograph.org.uk - 5075525.jpg", "John Lord", _S2,
      "St Peter's church at Lampeter", "Eglwys Bedr yn Llanbedr Pont Steffan"),
 "peithian": _p("St Eugrad's Church - geograph.org.uk - 4470883.jpg", "Chris Andrews", _S2,
      "St Eugrad's church at Llaneugrad, near Peithian's oratory", "Eglwys Eugrad yn Llaneugrad, ger tŷ gweddi Peithian"),
 "dogfan": _p("Church of St Dogfan, Llanrhaeadr-ym-Mochnant - geograph.org.uk - 6164901.jpg", "Richard Law", _S2,
      "St Dogfan's church at Llanrhaeadr-ym-Mochnant", "Eglwys Dogfan yn Llanrhaeadr-ym-Mochnant"),
 "maches": _p("St Dubritius, Llanvaches.jpg", "Richard Waller", _S4,
      "The church at Llanfaches in Gwent", "Yr eglwys yn Llanfaches yng Ngwent"),
 "deiniol-the-younger": _p("St Deiniol's church, Llanddeiniolen - geograph.org.uk - 4293083.jpg", "David Purchase", _S2,
      "St Deiniolen's church at Llanddeiniolen", "Eglwys Deiniolen yn Llanddeiniolen"),
 "cynwyd": _p("Llangynwyd, St Cynwyd (geograph 6372699).jpg", "Dave Kelly", _S2,
      "St Cynwyd's church at Llangynwyd", "Eglwys Cynwyd yn Llangynwyd"),
 "gwyddalus": _p("Eglwys St Vitalis, Dihewyd - geograph.org.uk - 5879120.jpg", "John Lord", _S2,
      "The church at Dihewyd in Ceredigion", "Yr eglwys yn Nihewyd, Ceredigion"),
 "dunwyd": _p("St. Donat's church - Wales.jpg", "Eggvert", _S4,
      "St Donat's church, Llanddunwyd, in the Vale of Glamorgan", "Eglwys Llanddunwyd ym Mro Morgannwg"),
 "eigen": _p("St Illtud's Church, Llantwit Major - geograph.org.uk - 5082437.jpg", "John Lord", _S2,
      "St Illtud's church at Llantwit Major, where Côr Eurgain stood", "Eglwys Illtud yn Llanilltud Fawr, lle safai Côr Eurgain"),
 "sadwrn-of-henllan": _p("The church of St Sadwrn at Henllan - geograph.org.uk - 5982850.jpg", "Peter Wood", _S2,
      "St Sadwrn's church at Henllan near Denbigh", "Eglwys Sadwrn yn Henllan ger Dinbych"),
}
