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
SKIP_TAGS = {"script", "style", "blockquote", "q", "code", "pre", "textarea", "svg"}
SKIP_ATTR = re.compile(r'lang="en"|class="[^"]*\b(?:lib-col eng|keep-case|quote)\b')

_ORD = r"\d+(?:st|nd|rd|th)"
LABEL = re.compile(
    r"\b(?:fl\. |m\. |d\. |b\. )?(?:c\. )?(?:early |mid |late )?" + _ORD + r"(?:(?:–| to )(?:early |mid |late )?" + _ORD + r")? century\b"
    r"|\bborn (?:c\. )?\d{3,4}\b"
    r"|\bdied (?:c\. )?\d{2,4}\b"
    r"|\bfl\. c\. \d{3,4}\b"
    r"|\bdate (?:unknown|not recorded)\b")
WHOLE = {"date unknown": "dyddiad anhysbys", "date not recorded": "heb gofnodi’r dyddiad"}
LEFT = {}


def _fix_text(s, date_cy):
    return LABEL.sub(lambda m: WHOLE.get(m.group(0)) or date_cy(m.group(0)).replace("tua y ", "tua’r "), s)


def fix_page(name, html, date_cy):
    if not name.startswith("cy/") or not name.endswith(".html"):
        return html
    b = html.find("<body")
    if b < 0 or not LABEL.search(html, b):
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
    if not LEFT:
        return ""
    n = sum(len(v) for v in LEFT.values())
    eg = "; ".join(f"{k}: {v[0]}" for k, v in list(LEFT.items())[:6])
    return f"Cymraeg date labels: {n} English label(s) left on {len(LEFT)} cy page(s), inside quotes or English text (src/cy_dates_rule.py), e.g. {eg}"
