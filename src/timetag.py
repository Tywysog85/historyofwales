"""<time> only where the date is a real one (outside review, 25 Nov 2026: 277 HTML checker errors on the timeline).

A <time> with no datetime="" must hold a machine date and nothing else, so "c. 230,000 BC", "fl. 5th century" and the
English/Cymraeg <span> pairs inside it broke the rule. Every bare <time> is now either
  <time datetime="1282"> when its English text is a plain year (AD 1 onwards), or
  <span class="tm"> for everything else (BC, c., fl., ranges, centuries).
site.css then treats ".tm" exactly like "time", so nothing looks different.
"""
import re

BARE = re.compile(r"<time>(.*?)</time>", re.S)
EN_TEXT = re.compile(r'<span class="l-cy[^"]*" lang="cy">.*?</span>', re.S)
TAGS = re.compile(r"<[^>]+>")
YEAR = re.compile(r"^(?:AD\s*)?(\d{1,4})$")


def _one(m):
    inner = m.group(1)
    text = TAGS.sub("", EN_TEXT.sub("", inner)).strip()
    y = YEAR.match(text)
    if y and int(y.group(1)) >= 1:
        return f'<time datetime="{int(y.group(1)):04d}">{inner}</time>'
    return f'<span class="tm">{inner}</span>'


def fix_html(html):
    return BARE.sub(_one, html) if "<time>" in html else html


SEL = re.compile(r"(?<=[\s>,{(+~])time(?=[\s,{:.\[>)+~]|$)")


def fix_css(css):
    """Every selector that names time also names .tm (only in selectors, never inside a rule's values)."""
    out, depth, buf = [], 0, ""
    for ch in css:
        if ch == "{":   # what comes before "{" is always a selector (or an @media line, which never says "time")
            out.append(SEL.sub(":is(time,.tm)", " " + buf)[1:] + ch)
            buf = ""
            depth += 1
        elif ch == "}":
            out.append(buf + ch)
            buf = ""
            depth = max(0, depth - 1)
        elif ch == ";" and depth:
            out.append(buf + ch)
            buf = ""
        else:
            buf += ch
    out.append(buf)
    return "".join(out)
