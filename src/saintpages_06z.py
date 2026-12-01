"""Pictures for saint pages batch 6 (1 December 2026) (src/saintpages.py): each saint's own church or well from Wikimedia
Commons, or a picture already on the site where Commons has none."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
_C0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "cynllo": _p("Llangunllo church - geograph.org.uk - 4661655.jpg", "Dave Kelly", _S2,
      "The church of Saint Cynllo at Llangynllo, Maelienydd", "Eglwys Sant Cynllo yn Llangynllo, Maelienydd"),
 "tegwyn": _p("Llandecwyn Church, Gwynedd (2).jpg", "Talsarnau Times", _S3,
      "The church of Saint Tegwyn at Llandecwyn, Ardudwy", "Eglwys Sant Tegwyn yn Llandecwyn, Ardudwy"),
 "erbin": _p("St Hilary's Church, Erbistock - geograph.org.uk - 6291328.jpg", "Richard Hoare", _S2,
      "The church at Erbistock by the Dee, once Erbin's church", "Yr eglwys yn Erbistog ger afon Dyfrdwy, eglwys Erbin gynt"),
 "cwyfen": _p("St Cwyfan's Church-in-the-Sea - geograph.org.uk - 3455491.jpg", "Ian Paterson", _S2,
      "The church of Saint Cwyfen on its island in the sea near Aberffraw, Môn", "Eglwys Sant Cwyfen ar ei hynys yn y môr ger Aberffraw, Môn"),
 "cynfor": _p("Llandeilo Ferwallt Bishopston Church - geograph.org.uk - 3843187.jpg", "Alan Richards", _S2,
      "The church at Llandeilo Ferwallt (Bishopston), Gower", "Yr eglwys yn Llandeilo Ferwallt, Gŵyr"),
 "bach-sant": _p("St Martin's Church, Eglwysbach - geograph.org.uk - 7528539.jpg", "Chris Andrews", _S2,
      "The church at Eglwys-bach in Dyffryn Conwy, Bach's church", "Yr eglwys yn Eglwys-bach yn Nyffryn Conwy, eglwys Bach"),
 "gwyndaf-hen": _p("St Gwyndaf's church Llanwnda - geograph.org.uk - 5161732.jpg", "Gordon Hatton", _S2,
      "The church of Saint Gwyndaf at Llanwnda", "Eglwys Sant Gwyndaf yn Llanwnda"),
 "efrddyl": _p("Madley church - geograph.org.uk - 317012.jpg", "Jonathan Billinger", _S2,
      "The church at Madle in Erging, where Efrddyl's son Dyfrig was born", "Yr eglwys ym Madle yn Erging, lle ganed Dyfrig, mab Efrddyl"),
 "serigi": _p("Eglwys y Bedd, Holyhead (geograph 5165600).jpg", "Jeff Buck", _S2,
      "Eglwys y Bedd within the walls of Caergybi", "Eglwys y Bedd o fewn muriau Caergybi"),
 "rhychwyn": _p("Llanrhychwyn Church - geograph.org.uk - 1821449.jpg", "Eirian Evans", _S2,
      "The old church of Saint Rhychwyn at Llanrhychwyn, above Trefriw", "Hen eglwys Sant Rhychwyn yn Llanrhychwyn, uwchben Trefriw"),
 "cynfran": _p("St Cynfran's Church, Llysfaen.jpg", "Sojourner in the earth", _C0,
      "The church of Saint Cynfran at Llysfaen", "Eglwys Sant Cynfran yn Llysfaen"),
 "peirio": _p("Eglwys Rhosbeirio Church.jpg", "Eric Jones", _S2,
      "The church of Saint Peirio at Rhosbeirio, Môn", "Eglwys Sant Peirio yn Rhosbeirio, Môn"),
 "gwenfaen": _p("St Gwenfaen's Church, Rhoscolyn - geograph.org.uk - 5457695.jpg", "Gordon Hatton", _S2,
      "The church of Saint Gwenfaen at Rhoscolyn, Môn", "Eglwys y Santes Gwenfaen yn Rhoscolyn, Môn"),
 "tyfodwg": _p("St Tyfodwg's Church, Glynogwr - geograph.org.uk - 2721038.jpg", "John Finch", _S2,
      "The church of Saint Tyfodwg at Llandyfodwg, Glynogwr", "Eglwys Sant Tyfodwg yn Llandyfodwg, Glynogwr"),
 "madog-ab-gildas": _p("The church of St Madoc, Llanmadoc - geograph.org.uk - 2684630.jpg", "Richard Law", _S2,
      "The church of Saint Madog at Llanmadog, Gower", "Eglwys Sant Madog yn Llanmadog, Gŵyr"),
 "gwynin": _p("St. Gwynan's Church, Dwygyfylchi - geograph.org.uk - 6596620.jpg", "Kevin Williams", _S2,
      "The church of Saint Gwynin at Dwygyfylchi", "Eglwys Sant Gwynin yn Nwygyfylchi"),
 "bleiddian": _p("Church of St John the Baptist, Llanblethian - geograph.org.uk - 2238180.jpg", "John Lord", _S2,
      "The church at Llanfleiddan (Llanblethian), near Cowbridge", "Yr eglwys yn Llanfleiddan, ger y Bont-faen"),
 "glywys-cernyw": "g:holy-llandaff",
 "alleccus": "g:holy-penmon",
}
