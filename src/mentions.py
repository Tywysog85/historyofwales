"""People and places named in a long read link to their own pages (outside navigation review, Ifan 28 Nov 2026, item 12).

The first time a long read names a person, a historic place or a town that has a page of its own, the name becomes a
link to that page, in the English text and in the Welsh text alike. Only words inside paragraphs are touched: never a
heading, a picture caption, a link already there, or the sources beside the claims. Each name is linked once per
language. A small "People and Places in This Story" panel after the text lists them all.

Names come from the search index (search_index() in build.py), so every person, place and town page counts. A name
must be two words or more, or one word of six letters or more, so short words that are also English words are left.
"""
import html as _html
import re

_NAMES = {}   # "en" / "cy" -> (compiled regex, {name: (href, en, cy, kind)})
SKIP_ONE_WORD = {"Britain", "Wales", "England", "Ireland", "Scotland", "London", "Europe", "Cymru", "Lloegr", "Prydain", "Iwerddon", "Rhufain",
                 "Rome", "France", "America", "Albion", "Normandy", "Brittany", "Valley", "Nelson", "Camber", "Montgomery", "Holywell", "Knighton", "Llydaw", "Llundain", "Gwynedd", "Powys", "Morgannwg", "Gwent", "Dyfed"}


def setup(index, pages):
    """index: the search index; pages: the page names the site has."""
    for lang in ("en", "cy"):
        names = {}
        for x in sorted(index, key=lambda x: "(" in (x.get("a") or x["t"])):   # "Newport" is the Gwent town before "Newport (Pembrokeshire)"
            if x["k"] not in ("person", "place", "town") or "#" in x["u"] or x["u"] not in pages:
                continue
            ns = [x["t"] if lang == "en" else (x["c"] or x["t"])] + ([x["a"]] if lang == "en" and x.get("a") else [])   # a town's English name too
            for n in ns:
                n = re.sub(r"\s*\(.*?\)\s*$", "", _html.unescape(n).strip())   # "Llandaff (Llandaf)" -> "Llandaff"
                if not n or n in SKIP_ONE_WORD or (" " not in n and len(n) < 6):
                    continue
                names.setdefault(n, (x["u"], x.get("a") or x["t"], x["c"] or x["t"], x["k"]))
        alts = sorted(names, key=len, reverse=True)
        rx = re.compile(r"(?<![\w’'-])(" + "|".join(re.escape(a) for a in alts) + r")(?![\w-])") if alts else None
        _NAMES[lang] = (rx, names)


_TAG = re.compile(r"(<[^>]+>)")
_BLOCK = re.compile(r'<div class="prose (l-en|l-cy)" lang="(en|cy)">')
_NO = ("a", "h1", "h2", "h3", "h4", "figure", "figcaption", "sup", "button", "script", "style", "summary", "aside", "blockquote", "nav")


def _link_block(text, lang, own, seen):
    rx, names = _NAMES.get(lang, (None, {}))
    if not rx:
        return text
    out, stack_no, in_p = [], 0, 0
    for part in _TAG.split(text):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m:
                tag, close = m.group(2).lower(), m.group(1) == "/"
                if tag in _NO and not part.endswith("/>"):
                    stack_no += -1 if close else 1
                elif tag == "p":
                    in_p += -1 if close else 1
            out.append(part)
            continue
        if not part or stack_no > 0 or in_p <= 0 or "[[" in part:
            out.append(part if "[[" not in part else _cites(part, lang, own, seen, rx, names))
            continue
        out.append(_sub(part, lang, own, seen, rx, names))
    return "".join(out)


def _sub(part, lang, own, seen, rx, names):
    def one(m):
        h = names[m.group(1)][0]
        # never link a name that is only the start of a longer one: "Clydach" in "Clydach Vale" is another place
        if re.match(r"\s+[A-Z][a-zâêîôûŵŷ]|\s+(ab|ap|fab|ferch|verch)\s", m.string[m.end():m.end() + 8]) or h == own or h in seen:   # "Taliesin ab Iolo" is not Taliesin
            return m.group(0)
        seen[h] = names[m.group(1)]
        return f'<a class="mention" href="{h}">{m.group(1)}</a>'
    return rx.sub(one, part)


def _cites(part, lang, own, seen, rx, names):
    """Text holding [[cite:...]] markers: link only outside the markers."""
    bits = re.split(r"(\[\[[^\]]*\]\])", part)
    return "".join(b if b.startswith("[[") else _sub(b, lang, own, seen, rx, names) for b in bits)


def add(name, text, bi):
    """Link the names in one long read (pages["story-x.html"]), and put the panel after its text."""
    if not name.startswith("story-") or not isinstance(text, str) or 'class="prose l-' not in text:
        return text
    own = name
    starts = [m for m in _BLOCK.finditer(text)]
    if not starts:
        return text
    seen = {"en": {}, "cy": {}}
    out, at = [], 0
    for k, m in enumerate(starts):
        end = starts[k + 1].start() if k + 1 < len(starts) else text.find("<!--read-next-->", m.end()) if "<!--read-next-->" in text[m.end():] else _end_of_article(text, m.end())
        out.append(text[at:m.end()])
        out.append(_link_block(text[m.end():end], m.group(2), own, seen[m.group(2)]))
        at = end
    out.append(text[at:])
    text = "".join(out)
    found = list(seen["en"].items())[:14]
    if len(found) < 2:
        return text
    order = {"person": 0, "town": 1, "place": 2}
    found.sort(key=lambda kv: order.get(kv[1][3], 3))
    chips = "".join(f'<a href="{h}">{bi(en, cy)}</a>' for h, (_, en, cy, _k) in found)
    panel = (f'<aside class="mentions-box"><p class="eyebrow">{bi("People and Places in This Story", "Pobl a Lleoedd yn y Stori Hon")}</p>'
             f'<p class="mentions-row">{chips}</p></aside>')
    i = _end_of_article(text, starts[-1].end())
    return text[:i] + panel + text[i:]


def _end_of_article(text, frm):
    """Where the long read's own words end: before its end-of-text buttons, or before the article section closes."""
    for mark in ('<p class="l-links">', "</div></section>"):
        i = text.find(mark, frm)
        if i >= 0:
            return i
    return len(text)
