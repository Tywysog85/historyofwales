"""Question headings and a short FAQ ("Questions People Ask") at the end of a page, plus schema.org FAQPage labels,
so AI tools and search engines can quote clear answers (Ifan, 7 Dec 2026).

Data: src/faq_*.py files, each with FAQ = {"<old page name>": [(q_en, a_en, q_cy, a_cy), ...]}, one file per batch.
Every page grown to 10 minutes (and every new 10-minute page) gets 4–5 questions (Ifan, 7 Dec 2026; SKILLS.md).
The box goes just before the Share / Read Next box (<!--read-next-->), else before the author strip at the foot.
build.py calls add() before the English/Cymraeg split and ld() on the finished pages.
"""
import glob, html, importlib, json, os, re

FAQ = {}
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "faq_*.py"))):
    for _k, _v in importlib.import_module(os.path.basename(_f)[:-3]).FAQ.items():
        FAQ.setdefault(_k, _v)

CSS = """.faq-box{margin:2rem 0}
.faq-box h3{margin:1.2rem 0 .35rem}
.faq-box p{margin:0 0 .6rem;font-size:1.05rem;line-height:1.65}
"""


def _e(s):
    return html.escape(s, False)


def add(name, text):
    qs = FAQ.get(name)
    if not qs or 'class="faq-box"' in text:
        return text
    rows = "".join(f'<h3><span class="l-en" lang="en">{_e(qe)}</span><span class="l-cy" lang="cy">{_e(qc)}</span></h3>'
                   f'<p><span class="l-en" lang="en">{_e(ae)}</span><span class="l-cy" lang="cy">{_e(ac)}</span></p>'
                   for qe, ae, qc, ac in qs)
    box = (f'<div class="faq-box" id="questions"><h2 class="sub-h"><span class="l-en" lang="en">Questions People Ask</span>'
           f'<span class="l-cy" lang="cy">Cwestiynau Cyffredin</span></h2>{rows}</div>')
    for mark in ("<!--read-next-->", "<!--pi-->"):
        i = text.find(mark)
        if i >= 0:
            if text[:i].rstrip().endswith("</section>"):   # between sections: give it a section of its own
                box = f'<section class="faq-sec"><div class="wrap narrow">{box}</div></section>'
            return text[:i] + box + text[i:]
    return text


_LD = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


_BOX = re.compile(r'<div class="faq-box".*?</div>', re.S)
_QA = re.compile(r"<h3\b[^>]*>(.*?)</h3>\s*<p\b[^>]*>(.*?)</p>", re.S)


def _words(h):
    """The words a reader sees: no tags, no source chips, one space."""
    h = re.sub(r'<span class="cite-w">.*?</span></span>|<button\b.*?</button>', "", h, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def shown(text):
    """[(question, answer)] as they stand in the page's box, in the page's own language."""
    m = _BOX.search(text)
    return [(_words(q), _words(a)) for q, a in _QA.findall(m.group(0))] if m else []


MISSING = []   # pages with questions written for them but no box on the page: the build stops (missing())


def ld(name, text):
    """The hidden FAQPage labels, made from the questions and answers the reader sees on the finished page, so the two can
    never differ (Ifan's list, 22 Dec 2026, item 35). build.py calls it after every rule that changes the words."""
    want = FAQ.get(name[3:] if name.startswith("cy/") else name)
    if not want:
        return text
    qs = shown(text)
    if len(qs) != len(want) or not all(q and a for q, a in qs):
        MISSING.append(f"{name}: {len(qs)} of {len(want)} questions")
    m = _LD.search(text) if qs else None
    if not m:
        return text
    try:
        data = json.loads(m.group(2))
    except ValueError:
        return text
    if "@graph" not in data:
        return text
    data["@graph"].append({"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]})
    new = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return text[:m.start(2)] + new + text[m.end(2):]


def missing():
    if MISSING:
        raise SystemExit(f"QUESTIONS NOT ON THE PAGE: {len(MISSING)} page(s) have questions in src/faq_*.py that a reader would not see "
                         "(src/faqs.py):\n  " + "\n  ".join(MISSING[:40]))
