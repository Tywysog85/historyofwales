"""Pictures for saint pages batch 10 (5 December 2026) (src/saintpages.py): each saint's own church from Wikimedia
Commons."""
PEOPLE = []
_S2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
_S3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")


def _p(f, by, lic, en, cy):
    return (f, by, lic[0], lic[1], en, cy)


PICS = {
 "tanwg": _p("Parish Church of St Tanwg.jpg", "GeraintTudur2", _S3,
      "St Tanwg's church in the dunes at Llandanwg, near Harlech", "Eglwys Tanwg yn y twyni yn Llandanwg, ger Harlech"),
 "peulan": _p("St Peulan's Church, Llanbeulan - geograph.org.uk - 7528565.jpg", "Chris Andrews", _S2,
      "St Peulan's church at Llanbeulan, Anglesey", "Eglwys Peulan yn Llanbeulan, Môn"),
}
