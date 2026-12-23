"""English date labels left on Cymraeg pages, put into Cymraeg (second audit, 14 Dec 2026, items 7 and 14).

Card and list generators fill a Welsh date from build.py's date_cy() in most places, but some (people cards after a long
read, the saints lists, the family trees, the authors' shelves) passed the English one through: "born 1954",
"fl. late 7th century", "date unknown". This pass runs on every cy/ page at the end of the build and puts each such
label through date_cy(), in text only: never inside <script>/<style>, an element marked lang="en", a quotation or the
English column of a Library text, so quotations and book titles keep their own words.

report() lists what is still left after the pass; the build prints it.
"""
import re

TAG = re.compile(r"<!--.*?-->|<(/?)([a-zA-Z][\w-]*)([^>]*)>", re.S)
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "use", "path", "circle", "rect", "image"}
SKIP_TAGS = {"script", "style", "blockquote", "q", "code", "pre", "textarea", "svg", "cite"}
SKIP_ATTR = re.compile(r'lang="en"|class="[^"]*\b(?:lib-col eng|keep-case|quote|cite-t|cite-by|ref-w)\b')

_ORD = r"\d+(?:st|nd|rd|th)"
LABEL = re.compile(
    r"\b(?:fl\. |m\. |d\. |b\. )?(?:before (?:the )?|after (?:the )?)?(?:c\. )?(?:early |mid |late )?" + _ORD + r"(?:(?:–| to )(?:early |mid |late )?" + _ORD + r")? century\b"
    r"|\bborn (?:c\. )?\d{3,4}\b"
    r"|\bdied (?:c\. )?\d{2,4}\b"
    r"|\bfl\. c\. \d{3,4}\b"
    r"|\bdate (?:unknown|not recorded)\b")
WHOLE = {"date unknown": "dyddiad anhysbys", "date not recorded": "heb gofnodi’r dyddiad"}
LEFT = {}


# Period labels on place and monument cards, "nearby" lists and date fields (third audit, 14 Dec 2026 evening, item M7):
# "medieval", "New Stone Age to Roman", "late 1100au", "5th to 6th centuries", "c. 3600–3500 BC". These are only put
# into Cymraeg when they are the WHOLE text of an element (or one " · " part of it), so book titles such as
# "Wales in the Early Middle Ages" or "Bronze Age Goldwork" are never touched.
AGES = {"medieval": "canoloesol", "early medieval": "canoloesol cynnar", "late medieval": "canoloesol diweddar",
        "new stone age": "Oes Newydd y Cerrig", "middle stone age": "Oes Ganol y Cerrig", "old stone age": "Hen Oes y Cerrig",
        "stone age": "Oes y Cerrig", "bronze age": "Oes yr Efydd", "iron age": "Oes yr Haearn",
        "neolithic": "Neolithig", "mesolithic": "Mesolithig", "palaeolithic": "Palaeolithig", "prehistoric": "cynhanesyddol",
        "middle ages": "Yr Oesoedd Canol", "early middle ages": "Yr Oesoedd Canol Cynnar", "late middle ages": "Yr Oesoedd Canol Diweddar",
        "later middle ages": "Yr Oesoedd Canol Diweddar", "roman": "cyfnod y Rhufeiniaid", "post-roman": "wedi cyfnod y Rhufeiniaid",
        "unknown": "dyddiad anhysbys"}
_AGE = "|".join(sorted((re.escape(k) for k in AGES), key=len, reverse=True))
_DEC = re.compile(r"^(early |mid |late )?(\d{3,4}0)(?:au|s)( a later| and later| onwards)?$", re.I)
_CENTS = re.compile(r"^(\d+)(?:st|nd|rd|th) to (\d+)(?:st|nd|rd|th) centuries$")
_AGE_RE = re.compile(r"^(" + _AGE + r")(?: (?:to|–) (" + _AGE + r"))?( or earlier| or later)?$", re.I)
_YEARS = re.compile(r"^(?:c\. )?[\d,]{3,7}(?: ?[–-] ?(?:c\. )?[\d,]{1,7})?(?: (?:BC|AD))?$|^(?:AD |c\. AD )[\d,]+$")
_YEARS_OR = re.compile(r"^\d{3,4}(?: or \d{3,4})?(?: ?– ?\d{3,4}(?: or \d{3,4})?)?$")
_CY_ORD = {1: "gyntaf", 2: "2il", 3: "3edd", 4: "4edd", 5: "5ed", 6: "6ed", 7: "7fed", 8: "8fed", 9: "9fed", 10: "10fed",
           11: "11eg", 12: "12fed", 13: "13eg", 14: "14eg", 15: "15fed", 16: "16eg", 17: "17eg", 18: "18fed", 19: "19eg", 20: "20fed", 21: "21ain"}
QUICK = re.compile(r"\b(?:(?:[Mm]edieval|Ages?|[Nn]eolithic|[Mm]esolithic|[Pp]alaeolithic|[Pp]rehistoric|[Uu]nknown|Roman|centuries|BC|AD|later)\b|c\. \d|\d+0(?:au|s)\b|or \d)")
PERIODS = {}  # English label -> Cymraeg, for the count in report()


def _yr(n):
    """The article before a year in Cymraeg: "yr 1100au", "yr 1800au", "y 1500au"."""
    return "yr" if n.startswith(("11", "18", "8")) else "y"


def _cent(n):
    n = int(n)
    return "ganrif gyntaf" if n == 1 else f"{_CY_ORD.get(n, str(n) + 'fed')} ganrif"


def period_cy(s):
    """One whole period or date label in Cymraeg, or None when it is not one. "late 1100au" -> "diwedd yr 1100au"."""
    t = s.strip()
    m = _DEC.match(t)
    if m:
        when, n, tail = (m.group(1) or "").strip().lower(), m.group(2), (m.group(3) or "").strip()
        if tail:
            return f"o’r {n}au ymlaen"
        if not when:
            return None
        art = _yr(n)
        return {"early": f"dechrau’r {n}au", "mid": f"canol {art} {n}au", "late": f"diwedd {art} {n}au"}[when]
    m = _CENTS.match(t)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return f"o’r {_cent(a)} i’r {_cent(b)}"
    m = _AGE_RE.match(t) if t != "Unknown" else None   # "Unknown" alone is a maker in a picture credit, not a date
    if m:
        a, b, tail = m.group(1).lower(), (m.group(2) or "").lower(), (m.group(3) or "").strip()
        if b:
            first, last = AGES[a], AGES[b].replace("cyfnod", "gyfnod").replace("Yr Oesoedd", "yr Oesoedd")
            return ("O’r " + first[3:] if first.startswith("Yr ") else "O " + first) + " hyd at " + last
        out = AGES[a]
        if a == "roman" and not tail:
            out = "Rhufeinig"
        if tail == "or earlier":
            out += " neu ynghynt"
        elif tail == "or later":
            out += " neu wedyn"
        return out
    if _YEARS.match(t) and re.search(r"\bc\. |\bBC\b|\bAD\b", t):
        t2 = re.sub(r"(^|[\s–-])c\. ", r"\1tua ", t)
        t2 = re.sub(r"\bBC\b", "CC", t2)
        t2 = re.sub(r"^(tua )?AD ([\d,]+)$", r"\1OC \2", t2)
        return t2
    if _YEARS_OR.match(t) and " or " in t:
        return t.replace(" or ", " neu ")
    return None


def _period_text(s):
    """Put a text node into Cymraeg if it, or one of its " · " parts, is a whole period label."""
    if not re.search(r"[A-Za-z]", s):
        return s
    parts = s.split("·")
    changed = False
    for i, p in enumerate(parts):
        core = p.strip()
        if not core or not re.search(r"[A-Za-z]", core):
            continue
        cy = period_cy(core)
        if cy and cy != core:
            PERIODS[core] = cy
            PERIODS.setdefault("#", 0)
            PERIODS["#"] += 1
            lead = p[:len(p) - len(p.lstrip())]
            trail = p[len(p.rstrip()):]
            parts[i] = lead + cy + trail
            changed = True
    return "·".join(parts) if changed else s


# "OC 51" and "OC 383–388" in modern Cymraeg wording become "51 OC" and "383–388 OC", the house form, as "560 OC"
# (audit, 17 Dec 2026, L05); quotations and titles are skipped like every label here
OC_FIRST = re.compile(r"\bOC (\d{1,4})(?:((?:–|-| i | hyd )\d{1,4})(?! ?(?:OC|CC)\b))?\b")
OC_COUNT = [0]


def _oc(m):
    OC_COUNT[0] += 1
    return m.group(1) + (m.group(2) or "") + " OC"


def _fix_text(s, date_cy):
    if "OC " in s:
        s = OC_FIRST.sub(_oc, s)
    # "… in the 19th century”" is an English quotation inside a Cymraeg sentence: leave its words (audit, 23 Dec 2026, A041, C062)
    return LABEL.sub(lambda m: m.group(0) if s[max(0, m.start() - 4):m.start()].lower() == "the " else WHOLE.get(m.group(0)) or date_cy(m.group(0)).replace("tua y ", "tua’r "), s)


# The period pass is a single regex over the page's text pieces (a full walk of every cy page took the build 40 s more):
# a piece is left alone inside <script>/<style>, or when the tag just before it is one the date pass skips.
_NODE = re.compile(r"<(script|style)\b.*?</\1>|(<[a-zA-Z][^<>]*>|</[a-zA-Z][^<>]*>)([^<>]*?[A-Za-z][^<>]*)(?=<)", re.S)


def _periods(html, b):
    def sub(m):
        if m.group(1) or len(m.group(3)) > 80 or not QUICK.search(m.group(3)):
            return m.group(0)
        tag = m.group(2)
        if not tag.startswith("</"):
            name = re.match(r"<([a-zA-Z][\w-]*)", tag).group(1).lower()
            if name in SKIP_TAGS or name == "title" or SKIP_ATTR.search(tag):   # an SVG <title> sits inside a skipped <svg>
                return m.group(0)
        new = _period_text(m.group(3))
        return m.group(0) if new == m.group(3) else tag + new
    return html[:b] + _NODE.sub(sub, html[b:])


def fix_page(name, html, date_cy):
    if not name.startswith("cy/") or not name.endswith(".html"):
        return html
    b = html.find("<body")
    if b < 0:
        return html
    if QUICK.search(html, b):
        html = _periods(html, b)   # whole period labels first (M7, 14 Dec 2026 evening)
    if not LABEL.search(html, b) and not OC_FIRST.search(html, b):
        return html
    out, stack, pos = [html[:b]], [], b
    for m in TAG.finditer(html, b):
        if m.start() > pos:
            seg = html[pos:m.start()]
            out.append(seg if any(sk for _, sk in stack) else _fix_text(seg, date_cy))
        out.append(m.group(0))
        pos = m.end()
        if m.group(0).startswith("<!--"):
            continue
        close, tag, attrs = m.group(1), m.group(2).lower(), m.group(3)
        if close:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i][0] == tag:
                    del stack[i:]
                    break
        elif tag not in VOID and not attrs.rstrip().endswith("/"):
            stack.append((tag, tag in SKIP_TAGS or bool(SKIP_ATTR.search(attrs))))
    out.append(html[pos:])
    new = "".join(out)
    left = [x.group(0) for x in LABEL.finditer(re.sub(r"<(script|style)\b.*?</\1>", "", new[new.find("<body"):], flags=re.S))]
    if left:
        LEFT[name] = left
    return new


def report():
    if OC_COUNT[0]:
        print(f"Cymraeg era markers: {OC_COUNT[0]} 'OC 51' put as '51 OC' on cy pages (src/cy_dates_rule.py)")
    if PERIODS.get("#"):
        print(f"Cymraeg period labels: {PERIODS['#']} put into Cymraeg on cy pages ({len(PERIODS) - 1} different labels, src/cy_dates_rule.py)")
    if not LEFT:
        return ""
    n = sum(len(v) for v in LEFT.values())
    eg = "; ".join(f"{k}: {v[0]}" for k, v in list(LEFT.items())[:6])
    return f"Cymraeg date labels: {n} English label(s) left on {len(LEFT)} cy page(s), inside quotes or English text (src/cy_dates_rule.py), e.g. {eg}"
