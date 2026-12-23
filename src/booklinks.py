"""A web page for every book in the reading lists that has no link of its own.

The home page Further reading list (READING in data.py) and every page's reading list
(refs.py, refs2.py, and so the Books and authors page too) look a book up here when it
has no url. Each entry: (author as written in the lists, title, url). A list item matches
when its author starts with the author here and its title is the same.

Prefer the publisher's own page for the book. A book long out of print gets its
Open Library record (openlibrary.org, the Internet Archive's free catalogue), which says
which libraries hold it and lets readers borrow a scan where there is one.
Every address was opened and checked on 2026-11-13.
"""

import re as _re

BOOKS = [
    ("John Davies", "A History of Wales",
     "https://www.penguin.co.uk/books/25362/a-history-of-wales-by-john-davies/9780140284751"),
    ("Gwyn A. Williams", "When Was Wales?",
     "https://openlibrary.org/books/OL14949719M/When_was_Wales"),
    ("Gwyn A. Williams", "When Was Wales? A History of the Welsh",
     "https://openlibrary.org/books/OL14949719M/When_was_Wales"),
    ("Wendy Davies", "Wales in the Early Middle Ages",
     "https://openlibrary.org/books/OL3279132M/Wales_in_the_Early_Middle_Ages"),
    ("Roger Turvey", "The Welsh Princes, 1063–1283",
     "https://www.routledge.com/The-Welsh-Princes-The-Native-Rulers-of-Wales-1063-1283/Turvey/p/book/9780582308114"),
    ("J. Beverley Smith", "Llywelyn ap Gruffudd, Prince of Wales",
     "https://uwp.co.uk/book/llywelyn-ap-gruffudd"),
    ("R. R. Davies", "The Age of Conquest: Wales 1063–1415",
     "https://academic.oup.com/book/26898"),
    ("R. R. Davies", "The Revolt of Owain Glyn Dŵr",
     "https://openlibrary.org/books/OL1279044M/The_revolt_of_Owain_Glyn_Dw%CC%82r"),
    ("Kenneth O. Morgan", "Rebirth of a Nation: Wales 1880–1980",
     "https://openlibrary.org/books/OL7397667M/Rebirth_of_a_Nation"),
    ("Martin Johnes", "Wales since 1939",
     "https://manchesteruniversitypress.co.uk/9780719086670"),
    ("Jan Morris", "Wales: Epic Views of a Small Country",
     "https://www.penguin.co.uk/books/24439/wales-by-morris-jan/9780241970249"),
    ("Jan Morris", "The Matter of Wales: Epic Views of a Small Country",
     "https://www.penguin.co.uk/books/24439/wales-by-morris-jan/9780241970249"),
    # old books: a free scan to read online (Internet Archive, Project Gutenberg)
    ("J. Gwenogvryn Evans and John Rhys", "The Text of the Book of Llan Dâv",
     "https://archive.org/details/cu31924028051559"),
    ("J. E. Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest",
     "https://archive.org/details/historyofwalesfr01lloyuoft"),
    ("Theophilus Evans", "Drych y Prif Oesoedd",
     "https://archive.org/details/drychyprifoesoed00evan"),
    ("Lady Charlotte Guest", "The Mabinogion",
     "https://www.gutenberg.org/ebooks/5160"),
    ("Lady Charlotte Guest", "The Mabinogion, from the Llyfr Coch o Hergest, and other ancient Welsh manuscripts",
     "https://www.gutenberg.org/ebooks/5160"),
    ("Edward Maunde Thompson", "Chronicon Adae de Usk, A.D. 1377–1421",
     "https://archive.org/details/chroniconadaedeu00adamuoft"),
    ("John Rhys", "Celtic Folklore: Welsh and Manx",
     "https://www.gutenberg.org/ebooks/55025"),
    ("Wirt Sikes", "British Goblins: Welsh Folk-lore, Fairy Mythology, Legends and Traditions",
     "https://www.gutenberg.org/ebooks/34704"),
    ("Elias Owen", "Welsh Folk-Lore",
     "https://gutenberg.org/cache/epub/20096/pg20096-images.html"),
    ("David Powel", "The Historie of Cambria, now called Wales",
     "https://archive.org/download/historieofcambri00cara/historieofcambri00cara.pdf"),
    ("J. A. Giles", "Six Old English Chronicles",
     "https://archive.org/details/sixoldenglishch01gilegoog"),
    ("Matthew Arnold", "On the Study of Celtic Literature",
     "https://www.gutenberg.org/ebooks/5159"),
    ("Taliesin Williams", "Iolo Manuscripts",
     "https://archive.org/details/iolomanuscriptss00will/iolomanuscriptss00will"),
    ("Thomas Stephens", "Madoc: An Essay on the Discovery of America by Madoc ap Owen Gwynedd in the Twelfth Century",
     "https://archive.org/download/cu31924028727489/cu31924028727489.pdf"),
    ("Robert Southey", "Madoc",
     "https://openlibrary.org/books/OL23340695M"),
    ("Sebastian Evans", "Histories of the Kings of Britain, by Geoffrey of Monmouth",
     "https://openlibrary.org/works/OL2479707W"),
    ("Edward Lhuyd", "Archaeologia Britannica, volume I: Glossography",
     "https://leme.library.utoronto.ca/lexicons/1369"),
    ("Commissioners of Inquiry", "Reports of the Commissioners of Inquiry into the State of Education in Wales",
     "https://artsandculture.google.com/asset/the-blue-books-of-1847-reports-of-the-commissioners-of-inquiry-into-the-state-of-education-in-wales/cQE-QgCOrjTOPg"),
    ("R. R. W. Lingen", "Reports of the Commissioners of Inquiry into the State of Education in Wales",
     "https://artsandculture.google.com/asset/the-blue-books-of-1847-reports-of-the-commissioners-of-inquiry-into-the-state-of-education-in-wales/cQE-QgCOrjTOPg"),
    ("Daniel Owen", "Rhys Lewis",
     "https://www.library.wales/discover-learn/digital-exhibitions/books/prose-and-novels/hunangofiant-rhys-lewis-gweinidog-bethel"),
    ("J. Gwenogvryn Evans", "The White Book Mabinogion",
     "https://archive.org/details/whitebookofmabin00evan"),
    ("D. E. Jenkins", "Bedd Gelert: Its Facts, Fairies, and Folk-lore",
     "https://openlibrary.org/works/OL231169W"),
    ("Thomas Taylor", "The Life of St. Samson of Dol",
     "https://llanerchpress.com/book/category/lives-of-saints/6/the-life-of-saint-samson-of-dol/thomas-taylor/0947992774"),
    ("John Williams ab Ithel", "The Physicians of Myddvai: Meddygon Myddfai",
     "https://wellcomecollection.org/works/mebvns2s"),
    ("Owen Jones", "The Myvyrian Archaiology of Wales",
     "https://catalog.hathitrust.org/Record/102969426"),
]


# ---------- books in more than one volume (Ifan's list, 22 Dec 2026, item 31) ----------
# Each volume has a link of its own under the book, with the edition of the copy it opens. The title pages of these scans
# were read on 23 December 2026. The book's own first link stays
# as it was. (author, title, [(volume, year or edition in English, in Cymraeg, url)])
_IA = "https://archive.org/details/"
VOLUMES = [
    ("J. E. Lloyd", "A History of Wales from the Earliest Times to the Edwardian Conquest",
     [("1", "1911", "1911", _IA + "historyofwalesfr01lloyuoft"),
      ("2", "second edition, 1912", "ail argraffiad, 1912", _IA + "historyofwalesfr02lloyuoft")]),
    ("S. Baring-Gould and John Fisher", "The Lives of the British Saints",
     [("1", "1907", "1907", _IA + "livesofbritishsa01bariuoft"), ("2", "1908", "1908", _IA + "livesofbritishsa02bariuoft"),
      ("3", "1911", "1911", _IA + "livesofbritishsa03bariuoft"), ("4", "1913", "1913", _IA + "livesofbritishsa04bariuoft")]),
    ("W. F. Skene", "The Four Ancient Books of Wales",
     [("1", "1868", "1868", _IA + "fourancientbooks01skenuoft"), ("2", "1868", "1868", _IA + "fourancientbooks02skenuoft")]),
    ("John Rhys", "Celtic Folklore: Welsh and Manx",
     [("1", "1901", "1901", "https://www.gutenberg.org/ebooks/55025"), ("2", "1901", "1901", "https://www.gutenberg.org/ebooks/55989")]),
    ("Thomas Nicholas", "Annals and Antiquities of the Counties and County Families of Wales",
     [("1", "1872", "1872", _IA + "annalsantiquitie01nichuoft"), ("2", "1872", "1872", _IA + "annalsantiquitie02nichuoft")]),
    ("S. R. Meyrick", "Heraldic Visitations of Wales and Part of the Marches between the years 1586 and 1613, by Lewys Dwnn",
     [("1", "1846", "1846", _IA + "heraldicvisitati_01dwnn"), ("2", "1846", "1846", _IA + "heraldicvisitati02dwnn")]),
    ("Owen Jones", "The Myvyrian Archaiology of Wales",
     [("1", "1801", "1801", _IA + "the-myvyrian-archaiology-of-wales-collec"), ("2", "1801", "1801", _IA + "myvyrianarchaio00iologoog"),
      ("3", "1807", "1807", _IA + "myvyrianarchaio01iologoog")]),
    ("Edward Williams (Iolo Morganwg)", "Poems, Lyric and Pastoral",
     [("1", "1794", "1794", _IA + "poemslyricpastor01ioloiala"), ("2", "1794", "1794", _IA + "poemslyricpastor02ioloiala")]),
]


def volumes(author, title):
    """[(volume, edition in English, in Cymraeg, url)] for a book in more than one volume, or []."""
    for a, t, v in VOLUMES:
        if t == title and author.startswith(a):
            return v
    return []


# The scan of Lloyd's volume II that the site opens is the second edition, 1912; sources and lists that link to it called it
# 1911. The year beside a link is always the year of the copy the link opens (never a silent change of edition).
_LLOYD2 = "historyofwalesfr02lloy"


def edition(url, text, cy=False, short=False):
    """The text beside a link, with the edition of the copy it opens. A text that names both volumes is left as it is."""
    if not url or _LLOYD2 not in url or not isinstance(text, str) or "1911" not in text or "1912" in text \
            or _re.search(r"\b(vols?\.?|volumes?|cyf\.?|cyfrolau) ?(I|1)\b", text):
        return text
    return text.replace("1911", "1912" if short else "ail argraffiad, 1912" if cy else "second edition, 1912", 1)


def fix_editions(sources):
    """edition() on every source beside the claims whose link opens that scan (src/cites.py S); returns how many changed."""
    n = 0
    for c in sources.values():
        u = c.get("url")
        if not u or _LLOYD2 not in u:
            continue
        old = (c.get("short"), c.get("t"), c.get("by"))
        for f in ("short", "t", "by"):
            v = c.get(f)
            both = " ".join(str(x) for x in old)   # a source on both volumes keeps its 1911
            if _re.search(r"\bvols?\.? ?I\b(?! ?I)|\bcyf\.? ?I\b(?! ?I)", both):
                break
            c[f] = tuple(edition(u, x, i == 1, f == "short") for i, x in enumerate(v)) if isinstance(v, (tuple, list)) else edition(u, v, short=f == "short")
        n += old != (c.get("short"), c.get("t"), c.get("by"))
    return n


def link(author, title):
    """The checked web page for this book, or "" if there is none here."""
    for a, t, u in BOOKS:
        if t == title and author.startswith(a):
            return u
    return ""


# ---------- where to buy (Ifan, 2026-11-13: "link the books to where to buy them from, amazon etc") ----------
# Every book on the Books and authors page and in the home Further reading list gets two shop links:
# Amazon UK (new copies) and AbeBooks (new and second-hand, so out-of-print and old books are covered too).
# They are search links built from the title and author, so they never go stale. No affiliate tags.
from urllib.parse import quote_plus as _q

NO_BUY = {"The Bible", "Trysorfa y Plant", "The South Wales Coal Annual"}   # not books you can buy as such


def _who(author):
    a = _re.sub(r"\([^)]*\)", "", author)                 # "(ed.)", "(trans.)", "(Alan Wilson and Baram Blackett)"
    a = _re.split(r",| and | trans\. | translated by ", a)[0]
    return a.strip()


def buy(author, title, details=""):
    """(Amazon UK, AbeBooks) search links for this book, or None for things that are not books on sale."""
    if author in NO_BUY or author == title or details == "booklet":
        return None
    t = title.split(":")[0].split(" / ")[0].strip()
    k = f"{t} {_who(author)}".strip()
    return (f"https://www.amazon.co.uk/s?k={_q(k)}&i=stripbooks",
            f"https://www.abebooks.co.uk/servlet/SearchResults?kn={_q(k)}&sts=t")
