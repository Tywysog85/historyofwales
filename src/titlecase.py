"""Title Case for every English heading (Ifan, 24 Nov 2026: "make sure all Headings on the site use Title Case, make it a rule").

Run on each English page after the split (build.py). It changes only words that start with a small letter, so names,
Welsh words already in capitals, "AD", "Llyfr Coch Hergest" and so on stay as written. Left alone:
- Welsh text (anything inside lang="cy"), and all pages in cy/ (Welsh follows its own capitalisation);
- words inside quotes (‘…’, “…”) and inside <i>, <em>, <cite>, <q>, <code>: quoted titles of old texts and books;
- any element with class "keep-case";
- the old books in the Library: their h1 and the headings in the text itself (h3, h4) are the editor's or translator's.
Small words (a, the, of, and…) stay small unless first, last, or just after a colon or dash.
Welsh name words in English headings (ap, ab, ferch, y, yr) stay small: "Rhys ap Gruffudd", "Coelbren y Beirdd".
"""
import re

SMALL = set("a an the and but or nor for yet as at by in of on per to via vs v from into onto with upon than".split())
NAME_SMALL = set("ap ab ferch verch fab vab y yr ’r 'r a’r a'r i’r i'r o’r o'r de du la le van von der da fy dy ei ein eich eu yn ar o ac ag â gan gyda mewn dros heb".split())   # Welsh small words, in names and Welsh phrases
NAME_WORD = re.compile(r"(?<=[A-Za-zÀ-ÿŵŷ]) (Ferch|Verch|Ap|Ab|Fab|Vab) (?=[A-ZÀ-ÝŴŶ])")


def name_words(t):
    """'Nest Ferch Rhys' → 'Nest ferch Rhys', 'Rhys Ap Gruffudd' → 'Rhys ap Gruffudd' in any title, hand-written or not
    (seventh site check, 25 Nov 2026: browser titles in src/seo_gsc.py had capitals)."""
    return NAME_WORD.sub(lambda m: " " + m.group(1).lower() + " ", t)


SKIP_TAGS = {"i", "em", "cite", "q", "code", "svg", "script", "style", "small"}
BREAK = re.compile(r"[:—–?!.·]|\s-\s")
WORD = re.compile(r"[^\W\d_](?:[^\W\d_]|[’'\-])*")   # any letters, Welsh â ŵ ŷ too


def _cap(w):
    """Capitalise one word, and each part of a hyphened word ("blood-red" → "Blood-Red")."""
    parts = w.split("-")
    return "-".join(p[:1].upper() + p[1:] if p[:1].islower() and (i == 0 or (len(p) > 1 and p.lower() not in NAME_SMALL | SMALL)) else p for i, p in enumerate(parts))


def case_words(tokens):
    """tokens: list of [text, eligible]. Title-cases the eligible text in place, treating all the pieces as one heading."""
    joined, owner = "", []
    starts = []
    for ti, (t, _ok) in enumerate(tokens):   # a tag between two pieces of text ends a word ("sea</span><span>Dros")
        starts.append(len(joined))
        joined += t + "\x00"
        owner += [ti] * len(t) + [-1]
    words = [m for m in WORD.finditer(joined) if owner[m.start()] == owner[m.end() - 1]]
    if not words:
        return tokens
    last = max([k for k, m in enumerate(words) if tokens[owner[m.start()]][1] != "cy"] or [-1])   # Welsh words never count as the last word
    if last >= 0 and re.search(r"\d", joined[words[last].end():]):   # "The Summer of 1926": a year ends it, so "of" stays small
        last = -1
    subs = {}
    prev_end = 0
    for k, m in enumerate(words):
        brk = k == 0 or bool(BREAK.search(joined[prev_end:m.start()]))
        prev_end = m.end()
        ti = owner[m.start()]
        w = m.group(0)
        if tokens[ti][1] is not True or not w[:1].islower() or not _plain(joined, m):   # "Moel-y-don", "Blood-red": a capital already, left as written
            continue
        lw = w.lower()
        if lw in NAME_SMALL or (lw in SMALL and not brk and k != last):
            continue
        subs.setdefault(ti, []).append((m.start() - starts[ti], m.end() - starts[ti], _cap(w)))
    for ti, ss in subs.items():
        t = tokens[ti][0]
        for s, e, nw in reversed(ss):
            t = t[:s] + nw + t[e:]
        tokens[ti][0] = t
    return tokens


def _plain(t, m):
    """False for bits that are not ordinary words: e.g., c., www.x, a word glued to digits."""
    s, e = m.start(), m.end()
    if e < len(t) and (t[e] == "." and e + 1 < len(t) and t[e + 1].isalpha() or t[e].isdigit()):
        return False
    if s and (t[s - 1].isdigit() or t[s - 1] in "./@#&_"):
        return False
    if m.group(0) == "c" and t[e:e + 1] == ".":
        return False
    return True


TAG = re.compile(r"<(/?)([a-zA-Z][a-zA-Z0-9]*)([^>]*)>|&[#a-zA-Z0-9]+;")
OPEN_Q = "‘“"
CLOSE_Q = "’”"


def title_case_html(inner):
    """Title-case the words of one heading's inner HTML, keeping tags, Welsh, italics and quotes as they are."""
    # an encoded apostrophe before a small letter is part of the word ("Robert&#39;s"), never a word break that makes "Robert'S"
    # (audit 21 Dec 2026, E53)
    inner = re.sub(r"&(?:#39|#x27|apos);(?=[a-z])", "'", inner)
    tokens = []      # [text, eligible] for text runs; tags kept as [tag, None]
    stack = []       # skip flags of open tags
    pos = 0
    quote = 0
    for m in TAG.finditer(inner):
        if m.start() > pos:
            quote = _texts(inner[pos:m.start()], tokens, _skip(stack), quote)
        g = m.group(0)
        if g.startswith("&"):
            tokens.append([g, None])
        else:
            close, name, attrs = m.group(1), m.group(2).lower(), m.group(3)
            if close:
                if stack:
                    stack.pop()
            elif not attrs.rstrip().endswith("/") and name not in ("br", "img", "wbr", "input"):
                stack.append("cy" if 'lang="cy"' in attrs else (name in SKIP_TAGS or "keep-case" in attrs))
            tokens.append([g, None])
        pos = m.end()
    if pos < len(inner):
        _texts(inner[pos:], tokens, _skip(stack), quote)
    text_tokens = [t for t in tokens if t[1] is not None]
    case_words(text_tokens)
    return "".join(t[0] for t in tokens)


def _skip(stack):
    return "cy" if "cy" in stack else any(stack)


def _texts(s, tokens, skip, quote):
    """Split a text run at quote marks, so quoted words are not touched. Returns the open-quote depth after it."""
    buf = ""
    for i, ch in enumerate(s):
        if ch in OPEN_Q:
            if buf:
                tokens.append([buf, "cy" if skip == "cy" else (not skip and quote == 0)])
            buf = ch
            quote += 1
            continue
        if ch in CLOSE_Q and quote:
            # ’ is also the apostrophe: it closes a quote only when no letter follows it
            if ch == "’" and i + 1 < len(s) and s[i + 1].isalpha():
                buf += ch
                continue
            buf += ch
            tokens.append([buf, "cy" if skip == "cy" else False])
            buf = ""
            quote -= 1
            continue
        buf += ch
    if buf:
        tokens.append([buf, "cy" if skip == "cy" else (not skip and quote == 0)])
    return quote


HEAD = re.compile(r"(<(h[1-4])\b([^>]*)>)(.*?)(</\2>)", re.S)
# other headings that are not h1-h4: the Menu's group names and big links, and the titles on cards
TITLEBITS = re.compile(r'(<title>|<meta (?:property="og:title"|name="twitter:title") content=")(.*?)(</title>|")', re.S)
OTHER = re.compile(r'(<(summary|span|b|strong|div|p|a)\b([^>]*\bclass="(?:[^"]*\s)?(?:st-t|cc-t|card-title|ct-t)(?:\s[^"]*)?"[^>]*)>)([^<]*(?:<(?!/?\2\b)[^<]*)*?)(</\2>)', re.S)


def fix_page(name, html):
    """Title Case on one English page. name is the page's file name before the routes move it (no cy/ prefix)."""
    if name.startswith("cy/") or not name.endswith(".html"):
        return html
    library = name.startswith("library-")
    head_end = html.find("<body")
    body = html[head_end:] if head_end >= 0 else html

    # a Library book: its title (often in Welsh) and the headings in the book's own words are left as the editor wrote them;
    # the site's own headings from "Where these words come from" down are Title Case like everywhere else
    cut = min([i for i in (body.find('class="lib-ed-h"'), body.find('class="sub-h"')) if i >= 0] or [len(body)]) if library else 0

    def one(m):
        tag, attrs = m.group(2).lower(), m.group(3)
        if "keep-case" in attrs or 'lang="cy"' in attrs:
            return m.group(0)
        if library and m.start() < cut and not (tag == "h2" and _is_chrome(m.group(4))):
            return m.group(0)
        return m.group(1) + title_case_html(m.group(4)) + m.group(5)

    def other(m):
        if "keep-case" in m.group(3) or 'lang="cy"' in m.group(3):
            return m.group(0)
        return m.group(1) + title_case_html(m.group(4)) + m.group(5)

    body = HEAD.sub(one, body)
    if not library and head_end >= 0 and not re.search(r'<h1\b[^>]*keep-case', body):   # the browser tab and Google title too (titles check, 24 Nov 2026)
        head = TITLEBITS.sub(lambda m: m.group(1) + title_case_html(m.group(2)) + m.group(3), html[:head_end])
        html = head + html[head_end:]
    body = re.sub(r'(<ul class="menu-big">)(.*?)(</ul>)', lambda m: m.group(1) + re.sub(r"(<a\b[^>]*>)(.*?)(</a>)", lambda a: a.group(1) + title_case_html(a.group(2)) + a.group(3), m.group(2), flags=re.S) + m.group(3), body, count=1, flags=re.S)
    body = OTHER.sub(other, body)
    body = re.sub(r'(<summary class="eyebrow">)(.*?)(</summary>)', lambda m: m.group(1) + title_case_html(m.group(2)) + m.group(3), body, flags=re.S)   # the Menu's group names
    return (html[:head_end] + body) if head_end >= 0 else body


def _is_chrome(inner):
    """The site's own h2s on a library page ("The English of W. J. Rees", "The Welsh"): not the book's words."""
    t = re.sub(r"<[^>]+>", "", inner).strip()
    return t.startswith(("The English", "The Welsh", "Cymraeg", "The Latin")) or t.endswith("’s words")
