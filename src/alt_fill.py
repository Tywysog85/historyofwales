"""Real alt text on card pictures, and curly apostrophes in picture captions (outside review, 4 Dec 2026).

Card pictures (class "scene photo") were built with alt="" because the card's own title names it. Most of those
pictures carry a real description somewhere else on the site (a figure, a hero frame, the gallery), so the build
borrows it: a screen reader then hears what the picture shows, and image search can read it too. The blurred copy
behind a hero (class "hero-blur") stays alt="", as it repeats the picture in front of it.

Any picture still alt="" after that is marked role="presentation": decorative, said outright.

fill(pages) runs once on the finished pages, after the split into English and Cymraeg (build.py).
"""
import re

IMG = re.compile(r"<img\b[^>]*>")
SRC = re.compile(r'\ssrc="([^"]+)"')
ALT = re.compile(r'\salt="([^"]*)"')
CAP = re.compile(r"<figcaption\b[^>]*>.*?</figcaption>", re.S)


def _key(src):
    """photos/foo-abc123-s.webp?v=1 and photos/foo-abc123.webp are the same picture."""
    s = src.split("?")[0].split("#")[0].lstrip("/")
    s = re.sub(r"^(?:\.\./)+|^cy/", "", s)
    s = re.sub(r"\.(webp|jpe?g|png|avif)$", "", s, flags=re.I)
    return re.sub(r"-(s|m|l|\d+w)$", "", s)


def _curly(text):
    return re.sub(r"(?<=\w)'(?=\w)|(?<=\w)&#x27;(?=\w)|(?<=\w)&#39;(?=\w)", "’", text)


def _curly_cap(m):
    # text only, never inside a tag (links and their addresses stay as they are)
    return re.sub(r"(>[^<]*)", lambda t: _curly(t.group(1)), m.group(0))


def fill(pages):
    known = {"en": {}, "cy": {}}
    for name, doc in pages.items():
        if not (isinstance(doc, str) and name.endswith(".html")):
            continue
        lang = "cy" if name.startswith("cy/") else "en"
        for tag in IMG.findall(doc):
            a, s = ALT.search(tag), SRC.search(tag)
            if a and s and len(a.group(1).strip()) > 3 and "‖" not in a.group(1):
                known[lang].setdefault(_key(s.group(1)), a.group(1))
    n = d = 0

    def one(tag, lang):
        nonlocal n
        if 'alt=""' not in tag:
            return tag
        s = SRC.search(tag)
        alt = None
        if ("scene photo" in tag or "pic-strip" in tag) and "hero-blur" not in tag:
            alt = known[lang].get(_key(s.group(1))) if s else None
        if not alt:
            # Still alt="": a thumbnail beside the words that name it, or a blurred copy. Mark it decorative
            # outright so screen readers skip it (site review, 14 Dec 2026). A picture with no src yet is
            # filled in by script (the gallery box) and keeps its own handling.
            if s and "aria-hidden" not in tag and "role=" not in tag:
                nonlocal d
                d += 1
                return tag.replace('alt=""', 'alt="" role="presentation"', 1)
            return tag
        n += 1
        return tag.replace('alt=""', f'alt="{_curly(alt)}"', 1)

    out = {}
    for name, doc in pages.items():
        if isinstance(doc, str) and name.endswith(".html"):
            lang = "cy" if name.startswith("cy/") else "en"
            doc = IMG.sub(lambda m: one(m.group(0), lang), doc)
            doc = CAP.sub(_curly_cap, doc)
        out[name] = doc
    print(f"Card pictures given real alt text: {n:,}; decorative pictures marked: {d:,}")
    return out
