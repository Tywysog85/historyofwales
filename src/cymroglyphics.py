"""Books from Cymroglyphics (cymroglyphics.com), the shop and publisher of the work of Alan Wilson and Baram Blackett
(Ifan's request, 2026-11-16).

The books themselves are normal reading-list items in src/refs.py and src/refs2.py (SHELF_EXTRA). SHOP below maps a
book's title, exactly as it is on the shelf, to its product number in the Cymroglyphics shop. build.py's
bookshelf_page() gathers every shelf book whose title is in SHOP into the "Cymroglyphics" section of the Books and
authors page, linked to its page in the shop, so a new Cymroglyphics book needs a list item and a SHOP line.

Checked 2026-11-16 from the shop's own product pages as search engines list them, with Blackwell's, Google Books and
Amazon for authors, editions and years. Left out at Ifan's request: Architecture of Power, and Honest to God by Tony
John. Not books, so not listed: the Wales History in Bondage DVD and the Garth 1921 map. The section is the shop's shelf (Ifan, 26 Nov 2026): Orton's St Patrick Identified and Robert Shaw's Traces of
Troinovantum are sold there; Thomas Jones's 1688 dictionary is not Wilson and Blackett's and stays on its own shelf.
"""
B = "b"   # a book by a historian (same as refs.B)

URL = "https://www.cymroglyphics.com/index.php?route=product/product&product_id="

SHOP = {
    "Artorius Rex Discovered": 50,
    "Moses in the Hieroglyphs": 59,
    "Cymroglyphics": 61,
    "The Trojan War of 650 BC": 65,
    "St Patrick Identified": 67,
    "Where Jesus is Buried": 73,
    "The King Arthur Conspiracy": 94,
    "Bronwen and the Flood": 97,
    "The Original Odyssey, Part One": 98,
    "Empress Helen, the True Cross and the Star Map of West Wales": 99,
    "Why Set Out to Find King Arthur Anyway?": 100,
    "The Military Campaigns of King Arthur II": 101,
    "Arthur the War King": 111,
    "Pyramid: Secrets of an Ancient Marvel": 115,
    "Traces of Troinovantum": URL.replace("product/product&product_id=", "product/search&search=Troinovantum"),  # product number not known yet: the shop's search
}


def shop(title):
    """The book's page in the Cymroglyphics shop, or "" when the shop does not sell it."""
    n = SHOP.get(title)
    return n if isinstance(n, str) else f"{URL}{n}" if n else ""


SECTION = ("Cymroglyphics: books from the store of Wilson and Blackett", "Cymroglyphics: llyfrau o siop Wilson a Blackett")
INTRO = ("Cymroglyphics keeps the work of Alan Wilson and Baram Blackett in print: their books on Arthur, the kings of "
         "the Britons, the first Christians of Britain and the old tongue of the Britons, with the essays and books "
         "of those who carry their work on, Ross Broadstock among them. Its shop is the online store of Britain’s Hidden "
         "History. Every book below links to its page in the shop, where you can buy it, and each one also sits in its "
         "period further down this page, with the pages of this site that use it.",
         "Mae Cymroglyphics yn cadw gwaith Alan Wilson a Baram Blackett mewn print: eu llyfrau ar Arthur, brenhinoedd y "
         "Brythoniaid, Cristnogion cyntaf Prydain a hen iaith y Brythoniaid, gydag ysgrifau a llyfrau’r rhai sy’n "
         "parhau eu gwaith, Ross Broadstock yn eu plith. Ei siop yw siop ar-lein Britain’s Hidden History. Mae pob llyfr "
         "isod yn cysylltu â’i dudalen yn y siop, lle gallwch ei brynu, ac mae pob un hefyd yn ei gyfnod yn is i lawr y "
         "dudalen hon, gyda thudalennau’r wefan hon sy’n ei ddefnyddio.")

# ---------- new on the shelf (2026-11-16): the shop's books and essays that no list had yet ----------
NEW = {
    "lit": [
        (B, "Alan Wilson and Baram Blackett", "Bronwen and the Flood", "Cymroglyphics, PDF",
         "Their reading of the Second Branch of the Mabinogi, the tale of Branwen, as an old story of the beginning of things and the flood.",
         "Eu darlleniad o Ail Gainc y Mabinogi, chwedl Branwen, fel hen stori am ddechrau pethau a’r dilyw.",
         URL + "97"),
    ],
    "kings": [
        (B, "Alan Wilson", "Why Set Out to Find King Arthur Anyway?", "Cymroglyphics, essay (PDF)",
         "Alan Wilson on why the search for Arthur mattered, and why the old history of Britain deserves to be heard.",
         "Alan Wilson ar pam roedd y chwilio am Arthur o bwys, a pham y mae hen hanes Prydain yn haeddu cael ei glywed.",
         URL + "100"),
        (B, "Alan Wilson", "The Military Campaigns of King Arthur II", "Cymroglyphics, essay (PDF)",
         "A short essay on the wars of Arthur II, the king whom Welsh tradition holds was Athrwys ap Meurig of Gwent and Glamorgan.",
         "Ysgrif fer ar ryfeloedd Arthur II, y brenin a oedd, yn ôl traddodiad Cymru, yn Athrwys ap Meurig o Went a Morgannwg.",
         URL + "101"),
    ],
    "saints": [
        (B, "Alan Wilson", "Empress Helen, the True Cross and the Star Map of West Wales", "Cymroglyphics, essay (PDF)",
         "An essay on the Empress Elen, the True Cross and a map of the stars traced on the land of west Wales.",
         "Ysgrif ar yr Ymerawdes Elen, y Wir Groes a map o’r sêr a olrheiniwyd ar dir gorllewin Cymru.",
         URL + "99"),
    ],
}
