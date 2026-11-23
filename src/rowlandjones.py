"""Rowland Jones (1722–1774), the lawyer from Llŷn who held that Welsh comes down from the first language of mankind
(Ifan, 19 November 2026: "I want a page on him and his books"). The person entry (people2.py adds PEOPLE), the
pictures (FIGS, local copies in src/photo_files.json, credits in src/commons_credits.json) and his five books with
their free scans (BOOKS, listed on his page). The fuller page is in src/person_long_revival_e.py.
Pictures fetched from Wikimedia Commons by the PC (Remote Control), 19 November 2026; there is no portrait of him.
"""
from people2a import P as _P

_C = "https://creativecommons.org/licenses/"
_PD = ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")
_SA2 = ("CC BY-SA 2.0", _C + "by-sa/2.0")
_SA4 = ("CC BY-SA 4.0", _C + "by-sa/4.0")


def _f(file, by, lic, en, cy, w, h):
    return (file, by, lic[0], lic[1], en, cy, w, h)


FIGS = {
    "llanbedrog": _f("Llanbedrog - Church of St Pedrog Grade II*, Llanbedrog, Gwynedd 01.jpg", "Llywelyn2000", _SA4,
                     "The church of St Pedrog at Llanbedrog in Llŷn, the parish of Bachellyn, where Rowland Jones grew up",
                     "Eglwys Sant Pedrog yn Llanbedrog yn Llŷn, plwyf Bachellyn, lle magwyd Rowland Jones", 1280, 853),
    "llannor": _f("Holy Cross Church, Llannor.jpg", "Ellievking1", _SA4,
                  "Holy Cross church at Llannor, near Pwllheli, where Rowland Jones was christened in 1722",
                  "Eglwys y Groes Sanctaidd yn Llannor, ger Pwllheli, lle bedyddiwyd Rowland Jones yn 1722", 1280, 853),
    "bachellyn": _f("View across pastureland towards Bachellyn Farm, Penrhos - geograph.org.uk - 1937427.jpg", "Eric Jones", _SA2,
                    "The fields of Bachellyn in Llŷn today, the farm where his father kept his lawyer’s office",
                    "Caeau Bachellyn yn Llŷn heddiw, y fferm lle cadwai ei dad ei swyddfa gyfreithiwr", 1024, 647),
    "botwnnog": _f("St Beuno's Church, Botwnnog - geograph.org.uk - 7174381.jpg", "Eirian Evans", _SA2,
                   "St Beuno’s church at Botwnnog, the village of the old grammar school where he was taught",
                   "Eglwys Sant Beuno ym Motwnnog, pentref yr hen ysgol ramadeg lle cafodd ei addysg", 670, 1000),
    "broomhall": _f("Broom Hall NLW3361621.jpg", "John Thomas (1838–1905), National Library of Wales", _PD,
                    "Broom Hall, Y Weirglodd Fawr, near Pwllheli, the estate of Rowland Jones and his son, photographed by John Thomas about 1885",
                    "Broom Hall, y Weirglodd Fawr, ger Pwllheli, stad Rowland Jones a’i fab, wedi’i thynnu gan John Thomas tua 1885", 593, 455),
    "abererch": _f("The church, Aber-erch NLW3360970.jpg", "John Thomas (1838–1905), National Library of Wales", _PD,
                   "The church at Aber-erch, the parish of Broom Hall, photographed by John Thomas",
                   "Yr eglwys yn Aber-erch, plwyf Broom Hall, wedi’i thynnu gan John Thomas", 541, 442),
}
TOP = FIGS["llanbedrog"][0]

PEOPLE = [
    _P("rowland-jones", "industrial", "1722–1774", "Rowland Jones", "Rowland Jones", "Scholar of the first language", "Ysgolhaig yr iaith gyntaf", "", "learning",
       "Lawyer from Llŷn whose books, from The Origin of Language and Nations (1764) to The Io-Triads (1773), set out to show that Welsh comes down from the first language of mankind.",
       "Cyfreithiwr o Lŷn y ceisiodd ei lyfrau, o The Origin of Language and Nations (1764) hyd The Io-Triads (1773), ddangos fod y Gymraeg yn disgyn o iaith gyntaf dynolryw.",
       ["Rowland Jones was christened at Llannor in 1722, the son of a farmer and lawyer of Bachellyn in Llanbedrog. He became a lawyer of the Inner Temple in London.",
        "In five books on language he argued that Welsh keeps the first speech of mankind, handed down through Gomer, grandson of Noah. He died in London in 1774."],
       ["Bedyddiwyd Rowland Jones yn Llannor yn 1722, yn fab i ffermwr a chyfreithiwr o Fachellyn yn Llanbedrog. Daeth yn gyfreithiwr yr Inner Temple yn Llundain.",
        "Mewn pum llyfr ar iaith dadleuodd fod y Gymraeg yn cadw iaith gyntaf dynolryw, a ddaeth i lawr drwy Gomer, ŵyr Noa. Bu farw yn Llundain yn 1774."]),
]

# His five books, oldest first: (id, title, year, Welsh line, archive.org scan, words on the cover)
BOOKS = [
    ("origin", "The Origin of Language and Nations", "1764", "The Origin of Language and Nations",
     "https://archive.org/details/bim_eighteenth-century_the-origin-of-language-a_jones-rowland_1764"),
    ("hieroglyfic", "Hieroglyfic", "1768", "Hieroglyfic",
     "https://archive.org/details/hieroglyficorgra00joneiala"),
    ("philosophy", "The Philosophy of Words", "1769", "The Philosophy of Words",
     "https://archive.org/details/bim_eighteenth-century_the-philosophy-of-words-_jones-rowland_1769"),
    ("circles", "The Circles of Gomer", "1771", "The Circles of Gomer",
     "https://archive.org/details/circlesofgomeror00joneiala"),
    ("io-triads", "The Io-Triads", "1773", "The Io-Triads",
     "https://archive.org/details/bim_eighteenth-century_the-io-triads-or-the-t_jones-rowland_1773"),
]
