"""Pictures for saint pages batch 14 (9 December 2026) (src/saintpages.py): pictures already on the site,
each tied to the saint's family church or parish."""
PEOPLE = []
_B2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0")
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "cynfyw": _p("Llancarfan, St Cadoc (35873785235).jpg", "The National Churches Trust", _B2,
      "St Cadoc's church at Llancarfan, where Cynfyw's brother Catwg kept his monastery",
      "Eglwys Sant Catwg yn Llancarfan, lle cadwodd Catwg, brawd Cynfyw, ei fynachlog"),
 "ciwg": _p("Pontardawe -panorama.jpg", "Adrianmiller85", _S3,
      "Pontardawe and the Tawe valley, where Ciwg's parish of Llangiwg runs down to the river",
      "Pontardawe a chwm Tawe, lle mae plwyf Ciwg, Llangiwg, yn rhedeg i lawr at yr afon"),
 "saints-of-cardiff-and-gwent": _p("St Isans Church, Llanishen.jpg", "John Lord", _S2,
      "St Isan's church at Llanishen, Cardiff", "Eglwys Sant Isan yn Llanisien, Caerdydd"),
}
