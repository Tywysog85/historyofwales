"""Browser-title check (titles check, 24 Nov 2026): every page's <title> is what a tab and Google show, and a narrow
tab shows only its first words. After the build, list any title that is missing, the same as another page's in the
same language, cut in the middle of brackets or quotes, with "Ferch"/"Ap"/"Ab" in a name, or (on a Welsh page) an English title added in brackets.
The build prints them as a warning; fix them in src/seo_gsc.py (hand-written titles) or where the page is made."""
import html
import os
import re

TT = re.compile(r"<title\b[^>]*>(.*?)</title>", re.S | re.I)
_META = re.compile(r"<meta\b[^>]*>", re.I)
_SKIP = re.compile(r"<!--.*?-->|<(script|style)\b.*?</\1\s*>", re.S | re.I)


def head(s):
    """The page's <head> without its scripts, styles and comments, so words inside them are never taken for tags."""
    s = _SKIP.sub("", s)
    return re.split(r"</head\s*>|<body\b", s, maxsplit=1, flags=re.I)[0]


def left_out(h):
    """True for a page that search engines are told to leave out, or that only forwards: read from its own <meta> tags,
    never from the word "noindex" somewhere in the page (Ifan, 22 Dec 2026, item 46)."""
    for m in _META.findall(h):
        a = {k.lower(): v.lower() for k, _q, v in re.findall(r"""([\w-]+)\s*=\s*(["'])(.*?)\2""", m, re.S)}
        if a.get("name") in ("robots", "googlebot") and re.search(r"\b(?:noindex|none)\b", a.get("content", "")):
            return True
        if a.get("http-equiv") == "refresh":
            return True
    return False


def check(out):
    seen, bad = {}, []
    for d, _, files in os.walk(out):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.relpath(os.path.join(d, f), out).replace(os.sep, "/")
            with open(os.path.join(d, f), encoding="utf-8") as fh:
                s = head(fh.read())
            if left_out(s) or f.startswith(("google", "yandex")):   # google…, yandex…: ownership files, not pages
                continue
            m = TT.search(s)
            if not m or not m.group(1).strip():
                bad.append(f"{p}: no title")
                continue
            t = html.unescape(m.group(1)).strip()
            lang = "cy" if p.startswith("cy/") else "en"
            seen.setdefault((lang, t), []).append(p)
            if t.count("(") != t.count(")") or t.count("‘") > t.count("’") or t.count("“") != t.count("”"):
                bad.append(f"{p}: cut inside brackets or quotes: {t}")
            elif lang == "en" and re.search(r"[a-zà-ÿŵŷ] (?:Ferch|Verch|Ap|Ab|Fab|Vab) [A-ZÀ-ÝŴŶ]", t):   # "Nest ferch Rhys", never "Nest Ferch Rhys" (tenth site check)
                bad.append(f"{p}: Welsh name word with a capital (ferch, ap, ab stay small): {t}")
            elif lang == "cy" and re.search(r"\((?:The|A) [A-Z][^)]*\b(?:of|the|and|Written|Becomes)\b", t):
                bad.append(f"{p}: English in a Welsh title: {t}")
    for (lang, t), ps in seen.items():
        if len(ps) > 1:
            bad.append(f"{len(ps)} {lang} pages share the title “{t}”: {', '.join(ps[:3])}")
    if bad:
        print(f"WARNING: {len(bad)} browser title(s) to look at (src/titlecheck.py):")
        for b in bad[:25]:
            print("   " + b)
    return bad
