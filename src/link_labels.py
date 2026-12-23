"""Two buttons with the same name that open different pages say which is which (outside audit, 22 Dec 2026, F063).

In a row of buttons (p.l-links), "Whitland →" twice becomes "Whitland (historic site) →" and "Whitland (town) →". Only a
name that stands on two buttons of one row, in the language being read, is changed; the links themselves never are.
A new pair is added to EN or CY; the build prints any row that still has two buttons with one name.
"""
import re

EN = {
    "place-clynnog.html": "St Beuno’s Church, Clynnog Fawr", "town-clynnog-fawr.html": "Clynnog Fawr (village)",
    "place-hendygwyn.html": "Whitland (historic site)", "town-whitland.html": "Whitland (town)",
    "place-caerwent.html": "Caerwent (Roman site)", "town-caerwent.html": "Caerwent (town)",
    "place-caerleon.html": "Caerleon (Roman site)", "town-caerleon.html": "Caerleon (town)",
    "town-llanwrtyd-wells.html": "Llanwrtyd Wells (town)", "story-llanwrtyd-wells.html": "Llanwrtyd Wells (long read)",
    "place-nanhyfer.html": "Nevern (historic site)", "town-nevern.html": "Nevern (village)",
    "event-the-laws-of-hywel-dda.html": "The laws of Hywel Dda (event)", "laws.html": "The laws of Hywel Dda (guide)",
    "story-iolo.html": "Iolo Morganwg (long read)", "person-iolo-morganwg.html": "Iolo Morganwg (biography)",
    "place-caergybi.html": "Holyhead (Roman fort)", "town-holyhead.html": "Holyhead (town)",
    "event-tinkinswood.html": "Tinkinswood (event)", "place-tinkinswood.html": "Tinkinswood (place)",
    "place-llanddowror.html": "Llanddowror (church)", "town-llanddowror.html": "Llanddowror (village)",
    "place-swansea-rc-cathedral.html": "Swansea (cathedral)", "town-swansea.html": "Swansea (city)",
    "battle-argoed-llwyfain.html": "The battle of Argoed Llwyfain (battle)", "text-gwaith-argoed-llwyfain.html": "The battle of Argoed Llwyfain (poem)",
    "story-macsen.html": "Macsen Wledig (long read)", "person-macsen-wledig.html": "Macsen Wledig (biography)",
    "story-glyndwr.html": "Owain Glyndŵr (long read)", "person-owain-glyndwr.html": "Owain Glyndŵr (biography)",
}
CY = {
    "place-clynnog.html": "Eglwys Beuno Sant, Clynnog Fawr", "town-clynnog-fawr.html": "Clynnog Fawr (pentref)",
    "place-caerwent.html": "Caer-went (safle Rhufeinig)", "town-caerwent.html": "Caer-went (tref)",
    "place-caerleon.html": "Caerllion (safle Rhufeinig)", "town-caerleon.html": "Caerllion (tref)",
    "town-llanwrtyd-wells.html": "Llanwrtyd (tref)", "story-llanwrtyd-wells.html": "Llanwrtyd (erthygl)",
    "place-nanhyfer.html": "Nanhyfer (safle hanesyddol)", "town-nevern.html": "Nanhyfer (pentref)",
    "event-the-laws-of-hywel-dda.html": "Cyfreithiau Hywel Dda (digwyddiad)", "laws.html": "Cyfreithiau Hywel Dda (canllaw)",
    "story-iolo.html": "Iolo Morganwg (erthygl)", "person-iolo-morganwg.html": "Iolo Morganwg (bywgraffiad)",
    "story-caradog.html": "Caradog (erthygl)", "person-caratacus.html": "Caradog (bywgraffiad)",
    "place-caergybi.html": "Caer Gybi (caer Rufeinig)", "town-holyhead.html": "Caergybi (tref)",
    "event-caerwent-town-of-the-silures.html": "Caer-went, tref y Silwriaid (digwyddiad)",
    "event-tinkinswood.html": "Tinkinswood (digwyddiad)", "place-tinkinswood.html": "Tinkinswood (lle)",
    "place-llanddowror.html": "Llanddowror (eglwys)", "town-llanddowror.html": "Llanddowror (pentref)",
    "place-swansea-rc-cathedral.html": "Abertawe (eglwys gadeiriol)", "town-swansea.html": "Abertawe (dinas)",
    "story-macsen.html": "Macsen Wledig (erthygl)", "person-macsen-wledig.html": "Macsen Wledig (bywgraffiad)",
    "story-glyndwr.html": "Owain Glyndŵr (erthygl)", "person-owain-glyndwr.html": "Owain Glyndŵr (bywgraffiad)",
}
_ROW = re.compile(r'<p class="l-links[^"]*">.*?</p>', re.S)
_BTN = re.compile(r'(<a\b[^>]*\shref="([^"]+)"[^>]*>)(.*?)(</a>)', re.S)
_SPAN = {l: re.compile(r'(<span class="l-%s[^"]*"[^>]*>)(.*?)(</span>)' % l, re.S) for l in ("en", "cy")}
_TAG = re.compile(r"<[^>]+>")
COUNT = [0]
LEFT = {}


def _said(inner, lang):
    """The words on a button in one language, without the arrow."""
    m = _SPAN[lang].search(inner)
    return re.sub(r"\s*→\s*$", "", _TAG.sub("", m.group(2) if m else inner)).strip()


def _key(href):
    """The page a button opens, by its plain name."""
    return re.sub(r"^(?:\.\./)*(?:cy/)?", "", href)


def _row(m, page, lang):
    by = {}
    for b in _BTN.finditer(m.group(0)):
        by.setdefault(_said(b.group(3), lang), set()).add(b.group(2))
    twice = {t for t, hs in by.items() if len(hs) > 1 and t}
    if not twice:
        return m.group(0)
    labels = EN if lang == "en" else CY

    def one(b):
        t = _said(b.group(3), lang)
        if t not in twice:
            return b.group(0)
        new = labels.get(_key(b.group(2)))
        if not new:
            LEFT.setdefault(page, set()).add(t)
            return b.group(0)
        COUNT[0] += 1
        inner = b.group(3)
        sp = _SPAN[lang].search(inner)
        inner = inner[:sp.start(2)] + new + inner[sp.end(2):] if sp else inner.replace(t, new, 1)
        return b.group(1) + inner + b.group(4)
    return _BTN.sub(one, m.group(0))


def fix_page(name, html):
    """One finished page in one language (after the place-name rule, which can give two buttons the same name)."""
    if 'class="l-links' not in html:
        return html
    lang = "cy" if name.startswith("cy/") else "en"
    return _ROW.sub(lambda m: _row(m, name, lang), html)


def report():
    s = f"Buttons with one name for two pages told apart: {COUNT[0]} (src/link_labels.py)"
    if LEFT:
        s += f"; still the same on {len(LEFT)} page(s): " + "; ".join(f"{p}: {', '.join(sorted(v))}" for p, v in list(LEFT.items())[:8])
    return s
