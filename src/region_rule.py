"""The Welsh region beside a bare area (Ifan, 23 and 30 Nov 2026).

"north-east Wales" reads "north-east Wales (Clwyd)", "gogledd-ddwyrain Cymru" reads "gogledd-ddwyrain Cymru (Clwyd)",
once in each paragraph, on every page, as the build makes it, so new pages never miss it.
Left alone: headings, links, quotes and old texts, source titles and lists (cite, ref and keep-case classes),
a phrase already followed by "(", and a paragraph that already names the region or a county or kingdom in it.
Only the full phrase with "Wales" / "Cymru" is changed: a bare "the south-east" can mean England or a castle's corner."""
import re

EN = [
    (re.compile(r"\b([Nn]orth[- ]east(?:ern)? Wales)\b(?!\s*\()"), "Clwyd", ("Clwyd", "Flintshire", "Denbighshire", "Tegeingl", "Wrexham")),
    (re.compile(r"\b([Nn]orth[- ]west(?:ern)? Wales)\b(?!\s*\()"), "Gwynedd", ("Gwynedd", "Anglesey", "Caernarfonshire", "Eryri", "Snowdonia")),
    (re.compile(r"\b([Ss]outh[- ]west(?:ern)? Wales)\b(?!\s*\()"), "Dyfed", ("Dyfed", "Deheubarth", "Pembrokeshire", "Carmarthenshire", "Ceredigion")),
    (re.compile(r"\b([Ss]outh[- ]east(?:ern)? Wales)\b(?!\s*\()"), "Gwent and Morgannwg", ("Gwent", "Morgannwg", "Glamorgan", "Glywysing", "Monmouthshire")),
]
_CY_W = r"(?:Cymru|Chymru|Nghymru)\b(?!\s*\()"
CY = [
    (re.compile(r"\b((?:[Gg]ogledd|[Nn]gogledd|[Oo]gledd)[- ]ddwyrain " + _CY_W + ")"), "Clwyd", ("Clwyd", "Fflint", "Dinbych", "Tegeingl", "Wrecsam")),
    (re.compile(r"\b((?:[Gg]ogledd|[Nn]gogledd|[Oo]gledd)[- ]orllewin " + _CY_W + ")"), "Gwynedd", ("Gwynedd", "Môn", "Caernarfon", "Eryri")),
    (re.compile(r"\b((?:[Dd]e|[Nn]e|[Dd]de)[- ]orllewin " + _CY_W + ")"), "Dyfed", ("Dyfed", "Deheubarth", "Penfro", "Caerfyrddin", "Ceredigion")),
    (re.compile(r"\b((?:[Dd]e|[Nn]e|[Dd]de)[- ]ddwyrain " + _CY_W + ")"), "Gwent a Morgannwg", ("Gwent", "Morgannwg", "Glywysing", "Mynwy")),
]

_MAIN = re.compile(r"<main\b.*?</main>", re.S)
_BLOCK = re.compile(r"<(p|li|td|dd|figcaption)(\s[^>]*)?>(.*?)</\1>", re.S)
_SKIP_CLS = re.compile(r'class="[^"]*\b(cite-t|cite-by|ref-w|ref-d|refs?|keep-case|lib-text|verse|toc)\b')
_QUOTE = re.compile(r"<(blockquote|nav|aside|footer|details|ol class=\"refs[^\"]*\")\b.*?</(?:blockquote|nav|aside|footer|details|ol)>", re.S)
_INNER_SKIP = re.compile(r"<(a|q|cite|i|em|sup|button|span class=\"[^\"]*(?:cite|keep-case)[^\"]*\")\b.*?</(?:a|q|cite|i|em|sup|button|span)>|<[^>]+>", re.S)
_TAG = re.compile(r"<[^>]+>")
COUNT = [0]


def _fix_block(inner, rules):
    plain = _TAG.sub(" ", inner)
    parts, last, out = [], 0, []
    for m in _INNER_SKIP.finditer(inner):   # text between tags and skipped spans
        parts.append((inner[last:m.start()], True))
        parts.append((m.group(0), False))
        last = m.end()
    parts.append((inner[last:], True))
    done = set()
    for text, ok in parts:
        if ok and text.strip():
            for rx, region, names in rules:
                if region in done or any(n in plain for n in names):
                    continue
                m = rx.search(text)
                if m:
                    text = text[:m.end()] + f" ({region})" + text[m.end():]
                    done.add(region)
                    COUNT[0] += 1
        out.append(text)
    return "".join(out)


def _fix_main(main, rules):
    skip = [(m.start(), m.end()) for m in _QUOTE.finditer(main)]

    def blk(m):
        if (m.group(2) and _SKIP_CLS.search(m.group(2))) or any(a <= m.start() < b for a, b in skip):
            return m.group(0)
        new = _fix_block(m.group(3), rules)
        return m.group(0) if new == m.group(3) else f"<{m.group(1)}{m.group(2) or ''}>{new}</{m.group(1)}>"
    return _BLOCK.sub(blk, main)


def fix_page(name, text):
    if not name.endswith(".html") or "<main" not in text:
        return text
    rules = CY if name.startswith("cy/") else EN
    return _MAIN.sub(lambda m: _fix_main(m.group(0), rules), text, count=1)


def report():
    return f"Welsh region named beside a bare area: {COUNT[0]:,} place(s) (src/region_rule.py)"
