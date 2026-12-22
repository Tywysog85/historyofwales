"""Boxes for showing medieval Welsh poems on a page: a poem with its translation line by line, and one line of
cynghanedd taken apart so the reader can see (and hear) the sound-echoes. Made for the Dafydd ap Gwilym page
(src/event_long_dafydd.py, Ifan, 16 November 2026: "how he wrote poetry, examples etc").

Both return ready-made HTML for a long read's figs={} (a value that starts with "<" goes into the text as it is, see
prose() in build.py). Each box carries both languages (class l-en / l-cy), so the same box works in the English and the
Welsh column; src/welshpages.py takes out the other language. The Welsh of the poem itself shows in both.

poem(title, lines, tr_en, tr_cy, where, url): `lines` are the Welsh lines as the poet wrote them; `tr_en` an English
translation and `tr_cy` the same in today's Welsh, one line for each line (the build stops if the counts differ).
`title`, `where` and `key` (the small line above the poem) are (English, Welsh) pairs. A line "…" is a gap: lines left out.

cyng(kind, line, pattern, tr, how, where): `line` is marked up: {text} is a sounded consonant that is echoed (they are
coloured in order, so the first echo and its answer share a colour: write the number first, {1D}), [text] is a rhyme,
and " / " is a break in the line. `pattern` is the consonant chain to show under the line, e.g. "D R N F L H".
@media print { .prose figure.pf { break-inside: auto } }
"""
import html as _h
import re

_e = _h.escape


def _bi(en, cy, tag="span", cls=""):
    c = f" {cls}" if cls else ""
    return f'<{tag} class="l-en{c}" lang="en">{_e(en)}</{tag}><{tag} class="l-cy{c}" lang="cy">{_e(cy)}</{tag}>'


def _srclink(url, where):
    """The source line under a poem, linked. url is one address, or an (English, Welsh) pair: then the English page links
    the English record and the Welsh page the Welsh one (welshpages.py drops l-en / l-cy on the other language)."""
    if not url:
        return _bi(where[0], where[1])
    if isinstance(url, tuple):
        u_en, u_cy = url
        return (f'<a class="l-en" lang="en" href="{_e(u_en)}" target="_blank" rel="noopener">{_e(where[0])}</a>'
                f'<a class="l-cy" lang="cy" href="{_e(u_cy or u_en)}" target="_blank" rel="noopener">{_e(where[1])}</a>')
    return f'<a href="{_e(url)}" target="_blank" rel="noopener">{_bi(where[0], where[1])}</a>'


def poem(title, lines, tr_en, tr_cy, where, url="", key=("The Welsh of the poem, then its meaning", "Cymraeg y gerdd, yna’r ystyr")):
    if not (len(lines) == len(tr_en) == len(tr_cy)):
        raise SystemExit(f"src/poembox.py: '{title[0]}' has {len(lines)} lines, {len(tr_en)} English and {len(tr_cy)} Welsh")
    rows = "".join(
        ('<span class="pb-gap" aria-hidden="true"></span>' if o == "…" else
         f'<span class="pb-l"><span class="pb-o" lang="cy">{_e(o)}</span>'
         f'<span class="pb-t l-en" lang="en">{_e(a)}</span><span class="pb-t l-cy" lang="cy">{_e(b)}</span></span>')
        for o, a, b in zip(lines, tr_en, tr_cy))
    src = _srclink(url, where)
    return (f'<figure class="pb">{_bi(title[0], title[1], "p", "pb-h")}'
            f'<p class="pb-key" aria-hidden="true">{_bi(key[0], key[1])}</p>'
            f'<div class="pb-lines">{rows}</div><figcaption class="pb-src">{src}</figcaption></figure>')


_MARK = re.compile(r"\{(\d)([^}]*)\}|\[([^\]]*)\]| / ")


def _line(s):
    out, pos = "", 0
    for m in _MARK.finditer(s):
        out += _e(s[pos:m.start()])
        if m.group(1):
            out += f'<b class="cg-c{m.group(1)}">{_e(m.group(2))}</b>'
        elif m.group(3) is not None:
            out += f'<u class="cg-r">{_e(m.group(3))}</u>'
        else:
            out += ' <span class="cg-bar" aria-hidden="true">|</span> '
        pos = m.end()
    return out + _e(s[pos:])


def cyng(kind, line, pattern, tr, how, where):
    """kind, tr, how, where: (English, Welsh) pairs. pattern: "D R N F L H | D R N F L H" (the | becomes a gap)."""
    pat = "".join(f'<span class="cg-p">{"".join(_pat(x) for x in half.split())}</span>' for half in pattern.split("|"))
    return (f'<figure class="cg"><p class="cg-k">{_bi(kind[0], kind[1])}</p>'
            f'<p class="cg-line" lang="cy">{_line(line)}</p>'
            + (f'<p class="cg-pats" aria-label="{_e(pattern)}">{pat}</p>' if pattern else "")
            + f'<p class="cg-tr">{_bi(tr[0], tr[1])}</p><p class="cg-how">{_bi(how[0], how[1])}</p>'
            f'<figcaption class="cg-src">{_bi(where[0], where[1])}</figcaption></figure>')


def _pat(x):
    m = re.fullmatch(r"(\d)(.+)", x)
    return f'<b class="cg-c{m.group(1)}">{_e(m.group(2))}</b>' if m else f"<b>{_e(x)}</b>"


def links(items):
    """A row of cards to other pages: items = [(href, title EN, title CY, line EN, line CY)]."""
    return ('<div class="pb-links">' + "".join(
        f'<a class="pb-link" href="{_e(h)}">{_bi(a, b, "b")}{_bi(c, d, "small")}</a>' for h, a, b, c, d in items) + "</div>")


def _verses(lines):
    """Split lines into verses at the blank lines."""
    out, cur = [], []
    for x in lines:
        if x:
            cur.append(x)
        elif cur:
            out.append(cur)
            cur = []
    return out + ([cur] if cur else [])


ARGS = {}  # figure html -> the arguments it was made from, so a translation can be added later (src/welshtexts.py)


def full(title, lines, tr, where, url="", **kw):
    """A whole poem in full: see _full. Remembers its arguments in ARGS."""
    html = _full(title, lines, tr, where, url, **kw)
    ARGS[html] = (title, lines, tr, where, url, kw)
    return html


def _full(title, lines, tr, where, url="", key=("The whole poem: the Welsh, then an old English translation", "Y gerdd gyfan: y Gymraeg, yna hen gyfieithiad Saesneg"),
         labels=(("Cymraeg", "Y Gymraeg"), ("English", "Saesneg")), olang="cy"):
    """A whole poem printed in full: the Welsh in one column and an old English translation in the other (side by side on a
    computer, one under the other on a phone). The lines are not paired, because an old translation does not always keep
    the poet's lines. Both columns show on the English and the Welsh page. title, where, key and labels are (en, cy) pairs.
    With no translation (tr empty) the Welsh stands alone in one column."""
    if not tr and key[0].startswith("The whole poem: the Welsh, then"):
        key = ("The whole poem in Welsh", "Y gerdd gyfan yn Gymraeg")
    sw, st = _verses(lines), _verses(tr)
    if tr and len(sw) > 1 and len(sw) == len(st):  # the same number of verses: set each Welsh verse beside its English
        src = _srclink(url, where)
        rows = "".join(f'<div class="pf-cols pf-pair"><p class="pf-o" lang="{olang}">{"".join(f"<span>{_e(x)}</span>" for x in a)}</p>'
                       f'<p class="pf-t" lang="en">{"".join(f"<span>{_e(x)}</span>" for x in b)}</p></div>' for a, b in zip(sw, st))
        return (f'<figure class="pb pf">{_bi(title[0], title[1], "p", "pb-h")}'
                f'<p class="pb-key" aria-hidden="true">{_bi(key[0], key[1])}</p>'
                f'<div class="pf-cols pf-heads"><p class="pf-lab">{_bi(*labels[0])}</p><p class="pf-lab">{_bi(*labels[1])}</p></div>'
                f'{rows}<figcaption class="pb-src">{src}</figcaption></figure>')
    w = "".join(f"<span>{_e(x)}</span>" if x else '<span class="pf-gap"></span>' for x in lines)
    t = "".join(f"<span>{_e(x)}</span>" if x else '<span class="pf-gap"></span>' for x in tr)
    src = _srclink(url, where)
    second = (f'<div class="pf-col"><p class="pf-lab">{_bi(*labels[1])}</p><p class="pf-t" lang="en">{t}</p></div>' if tr else '')
    return (f'<figure class="pb pf">{_bi(title[0], title[1], "p", "pb-h")}'
            f'<p class="pb-key" aria-hidden="true">{_bi(key[0], key[1])}</p>'
            f'<div class="pf-cols{"" if tr else " pf-one"}"><div class="pf-col"><p class="pf-lab">{_bi(*labels[0])}</p><p class="pf-o" lang="{olang}">{w}</p></div>'
            f'{second}</div>'
            f'<figcaption class="pb-src">{src}</figcaption></figure>')


CSS = """
/* poems and cynghanedd on the page (src/poembox.py) */
.prose figure.pb { margin: 2rem 0; padding: 1.2rem 1.3rem 1rem; border: 1px solid var(--edge); border-left: 3px solid var(--gold); border-radius: 14px; background: color-mix(in srgb, var(--card, #151a25) 70%, transparent) }
.prose .pb-h { margin: 0 0 .2rem; font: 600 1.05rem/1.35 var(--f-body); color: var(--ink) }
.prose .pb-key { margin: 0 0 .9rem; font: 500 .72rem var(--f-mono); letter-spacing: .08em; text-transform: uppercase; color: var(--muted) }
.pb-lines { display: grid; gap: .55rem }
.pb-l { display: grid; grid-template-columns: 1fr 1fr; gap: .2rem 1.4rem; align-items: baseline }
.pb-o { font-family: var(--f-display); font-size: 1.12rem; line-height: 1.35; color: var(--ink) }
.pb-t { font-size: .95rem; line-height: 1.4; color: var(--muted) }
.pb-gap { display: block; height: .1rem; border-top: 1px dashed var(--line); margin: .3rem 0; width: 3rem }
.prose .pb-src, .prose .cg-src { margin-top: .9rem; font-size: .85rem; color: var(--muted) }
.prose .pb-src a { color: inherit }
@media (max-width: 640px) { .pb-l { grid-template-columns: 1fr } .pb-t { padding-left: .9rem; border-left: 2px solid var(--line) } }
.prose figure.cg { margin: 1.6rem 0; padding: 1.1rem 1.3rem 1rem; border: 1px solid var(--line); border-radius: 14px; background: color-mix(in srgb, var(--card, #151a25) 70%, transparent) }
.prose .cg-k { margin: 0 0 .5rem; font: 500 .75rem var(--f-mono); letter-spacing: .08em; text-transform: uppercase; color: var(--gold) }
.prose .cg-line { margin: 0; font-family: var(--f-display); font-size: clamp(1.35rem, 3.6vw, 1.85rem); line-height: 1.35; color: var(--ink); overflow-wrap: anywhere }
.cg-line b, .cg-pats b { font-weight: 700; border-bottom: 3px solid currentColor; padding-bottom: 1px }
.cg-line u.cg-r { text-decoration: none; background: color-mix(in srgb, var(--gold) 26%, transparent); border-radius: 4px; padding: 0 .1em }
.cg-bar { color: var(--muted); font-weight: 400 }
.prose .cg-pats { display: flex; flex-wrap: wrap; gap: .4rem 1.6rem; margin: .7rem 0 .2rem; font: 600 .95rem var(--f-mono); letter-spacing: .08em }
.cg-p { display: inline-flex; gap: .55rem }
.prose .cg-tr { margin: .6rem 0 0; font-style: italic; color: var(--ink) }
.prose .cg-how { margin: .45rem 0 0; font-size: .95rem; line-height: 1.5; color: var(--muted) }
.cg-c1 { color: #e8c65a } .cg-c2 { color: #6fd0c0 } .cg-c3 { color: #ff8f6b } .cg-c4 { color: #a9b8ff } .cg-c5 { color: #c79bff } .cg-c6 { color: #9fd36b } .cg-c7 { color: #ff7fae }
.prose figure.pb-sig img { width: 100%; height: auto; background: #efe4c8; padding: .9rem 1.2rem; border-radius: 10px; object-fit: contain }
.pb-links { display: grid; gap: .7rem; grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); margin: 1.6rem 0 }
.pb-link { display: grid; gap: .3rem; padding: 1rem 1.1rem; border: 1px solid var(--line); border-radius: 14px; background: var(--card, #151a25); color: inherit; text-decoration: none }
.pb-link:hover, .pb-link:focus-visible { border-color: color-mix(in srgb, var(--gold) 55%, var(--line)) }
.pb-link b { font-weight: 600; color: var(--ink) } .pb-link small { color: var(--muted); font-size: .9rem; line-height: 1.45 }
.pf-cols { display: grid; grid-template-columns: 1fr 1fr; gap: 1.4rem; align-items: start }
.pf-cols.pf-one { grid-template-columns: 1fr }
.prose .pf-lab { margin: 0 0 .5rem; font: 500 .72rem var(--f-mono); letter-spacing: .08em; text-transform: uppercase; color: var(--gold) }
.prose .pf-o, .prose .pf-t { margin: 0; display: grid; gap: .3rem }
.pf-o span { font-family: var(--f-display); font-size: 1.05rem; line-height: 1.35; color: var(--ink) }
.pf-t span { font-size: .95rem; line-height: 1.4; color: var(--muted) }
.pf-o span.pf-gap, .pf-t span.pf-gap { height: .5rem }  /* a gap between verses */
@media (max-width: 640px) { .pf-cols { grid-template-columns: 1fr } }
.pf-pair { padding: .55rem 0; border-top: 1px dashed var(--line) } .pf-heads .pf-lab { margin-bottom: .2rem }
@media (max-width: 640px) { .pf-pair { gap: .35rem } .pf-pair .pf-t { padding-left: .8rem; border-left: 2px solid var(--line) } .pf-heads { display: none } }
@media print { .prose figure.pb, .prose figure.cg { break-inside: avoid; background: none } .cg-c1, .cg-c2, .cg-c3, .cg-c4, .cg-c5, .cg-c6, .cg-c7 { color: #111 } }
@media print { .prose figure.pf { break-inside: auto } }
"""
