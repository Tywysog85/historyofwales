"""Bookshop.org UK buy links for in-print books in the reference lists (Ifan chose Bookshop.org, 29 Nov 2026).

Each line: (part of the author/translator line, exact title in refs.py/refs2.py, ISBN-13 of the edition in print).
Only books still in print go here. Links carry Ifan's affiliate ID, so the site earns a small share of each sale.
Gwyn A. Williams, When Was Wales? left out: out of print, no Bookshop.org page (Ifan checked, 1 Dec 2026).
Adrian Gilbert, The Holy Kingdom taken off 7 Dec 2026: its Bookshop.org page (9781931229180) is gone and a search there finds no
listing; put it back only with a checked, working page.
Add a book: one line below; the card shows on every page whose reference list holds it.
"""
AFFILIATE = "18907"

BOOKS = [
    ("Lewis Thorpe", "The History of the Kings of Britain", "9780140441703"),
    ("Gerald of Wales", "The Journey through Wales and The Description of Wales", "9780140443394"),
    ("Sioned Davies", "The Mabinogion", "9780199218783"),
    ("John Davies", "A History of Wales", "9780140284751"),
]


def url(isbn):
    return f"https://uk.bookshop.org/a/{AFFILIATE}/{isbn}"


def find(items):
    """[(who, title, details, isbn)] for the reference items that have a Bookshop.org link, in list order."""
    out, seen = [], set()
    for it in items:
        who, title, det = it[1], it[2], it[3]
        for w, t, isbn in BOOKS:
            if title == t and w in who and isbn not in seen:
                seen.add(isbn)
                out.append((who, title, det, isbn))
    return out
