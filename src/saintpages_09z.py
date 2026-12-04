"""Pictures for saint pages batch 9 (4 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
_B4 = ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "emyr-llydaw": _p("Pendoylan church - geograph.org.uk - 2084952.jpg", "Gareth James", _S2,
      "The church at Pendoylan in the Vale of Glamorgan", "Yr eglwys ym Mhendeulwyn ym Mro Morgannwg"),
 "cynfelyn-ab-bleiddud": _p("Llangynfelyn Church - geograph.org.uk - 6271295.jpg", "Ian Rob", _S2,
      "St Cynfelyn's church at Llangynfelyn, north Ceredigion", "Eglwys Cynfelyn yn Llangynfelyn, gogledd Ceredigion"),
 "boda-and-bodfan": _p("Church of St Bodfan, Abergwyngregyn - geograph.org.uk - 6110981.jpg", "Eirian Evans", _S2,
      "St Bodfan's church at Abergwyngregyn", "Eglwys Bodfan yn Abergwyngregyn"),
 "fflewyn": _p("Eglwys St Fflewin Church, Llanfflewin, Mynydd Mechell.jpg", "Eric Jones", _S2,
      "St Fflewyn's church at Llanfflewyn, Anglesey", "Eglwys Fflewyn yn Llanfflewyn, Môn"),
 "macmoil": _p("South side of St Gwynog's Church, Llangennech - geograph.org.uk - 4630346.jpg", "Jaggery", _S2,
      "The parish church of Llangennech", "Eglwys plwyf Llangennech"),
 "marcan": _p("Saint-Marcan (35) Église Saint-Marcan - Extérieur - 02.jpg", "GO69", _B4,
      "The church of Saint-Marcan near Dol in Brittany", "Eglwys Saint-Marcan ger Dol yn Llydaw"),
 "mygnach": _p("St Cybi's Church, Holyhead - geograph.org.uk - 5165576.jpg", "Jeff Buck", _S2,
      "St Cybi's church within the Roman walls of Holyhead", "Eglwys Cybi o fewn muriau Rhufeinig Caergybi"),
 "tenoi": _p("St Winifred's Church, Gwytherin - geograph.org.uk - 1160661.jpg", "Eirian Evans", _S2,
      "The church at Gwytherin, where Tenoi's son Eleri served", "Yr eglwys yng Ngwytherin, lle bu Eleri fab Tenoi"),
}
