"""Pictures for saint pages batch 16 (15 December 2026) (src/saintpages.py): pictures already on the site,
each tied to the saints' church, parish or district."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_PD = ("Public domain", "https://commons.wikimedia.org/wiki/Commons:Licensing")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "saints-of-ceredigion": _p("Eglwys Llanwenog - geograph.org.uk - 735635.jpg", "Liz Tipping", _S2,
    "The church of Llanwenog, Gwenog's parish in the Teifi valley",
    "Eglwys Llanwenog, plwyf Gwenog yn nyffryn Teifi"),
 "saints-of-gower-and-glamorgan": _p("Loughor Castle - geograph.org.uk - 4220314.jpg", "Chris Andrews", _S2,
    "Loughor above the Llwchwr, where Llanmorfael, Morfael's church, was remembered",
    "Casllwchwr uwchben afon Llwchwr, lle cofid Llanmorfael, eglwys Morfael"),
 "saints-of-anglesey": _p("Llanallgo church nr. Moelfra, Anglesey - where 140 sufferers in the Royal Charter are buried.jpeg",
    "National Library of Wales", _PD,
    "The church of Llanallgo, Anglesey, named after Gallgo, one of the children of Caw",
    "Eglwys Llanallgo, Môn, a enwyd ar ôl Gallgo, un o blant Caw"),
}
