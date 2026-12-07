"""Pictures for saint pages batch 12 (7 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons, or a picture already on the site."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "lluan": _p("Capel Llanlluan (geograph 7065881).jpg", "Alan Hughes", _S2,
      "Capel Llanlluan, Carmarthenshire", "Capel Llanlluan, Sir Gaerfyrddin"),
 "cedwyn": _p("Llangedwyn , St Cedwyn's Church - geograph.org.uk - 7815554.jpg", "Lewis Clarke", _S2,
      "St Cedwyn's church at Llangedwyn", "Eglwys Cedwyn yn Llangedwyn"),
 "llyr-merini": _p("Parish Church of St Llyr, Llanyre - geograph.org.uk - 3088255.jpg", "John Lord", _S2,
      "St Llŷr's church at Llanyre, Radnorshire", "Eglwys Llŷr yn Llanllŷr, Maesyfed"),
 "erfyl": _p("St Erfyl's church, Llanerfyl - geograph.org.uk - 1594259.jpg", "Richard Law", _S2,
      "St Erfyl's church at Llanerfyl", "Eglwys Erfyl yn Llanerfyl"),
 "ceneu": "g:holy-brecon",
 "gwenasedd": "g:holy-st-asaph",
 "llwyddog": "g:holy-st-davids-bishops",
}
