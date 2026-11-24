"""Make the stylesheet smaller without changing how anything looks (outside review, 24 Nov 2026).

1. drop(): rules whose selectors name a class that appears nowhere on the site (no page, no script uses it) can never
   match anything, so they are left out. A selector is kept whenever there is any doubt: inside :not(), or a class a
   script could build from a prefix ("tl-" + age). Rules inside @media and @supports are checked the same way.
2. minify(): comments and spare spaces out. Text in quotes is never touched.
Checked by comparing screenshots of sample pages before and after (SKILLS.md, "Lighter CSS and JS")."""
import re

_STR = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')
_CLS = re.compile(r"\.(-?[_a-zA-Z][_a-zA-Z0-9-]*)")
_TOK = re.compile(r"[A-Za-z_][A-Za-z0-9_-]*")


def _strip_comments(css):
    out, i, n = [], 0, len(css)
    while i < n:
        c = css[i]
        if c in "\"'":
            m = _STR.match(css, i)
            j = m.end() if m else n
            out.append(css[i:j]); i = j
        elif css.startswith("/*", i):
            j = css.find("*/", i + 2)
            i = n if j < 0 else j + 2
        else:
            out.append(c); i += 1
    return "".join(out)


def _blocks(css):
    """Split CSS (comments already out) into top-level (prelude, body) pairs; body None for a statement like @import."""
    out, i, n = [], 0, len(css)
    start = 0
    while i < n:
        c = css[i]
        if c in "\"'":
            m = _STR.match(css, i); i = m.end() if m else n; continue
        if c == ";" :
            pre = css[start:i].strip()
            if pre:
                out.append((pre, None))
            i += 1; start = i; continue
        if c == "{":
            depth, j = 1, i + 1
            while j < n and depth:
                d = css[j]
                if d in "\"'":
                    m = _STR.match(css, j); j = m.end() if m else n; continue
                depth += d == "{"
                depth -= d == "}"
                j += 1
            out.append((css[start:i].strip(), css[i + 1:j - 1]))
            i = j; start = i; continue
        i += 1
    rest = css[start:].strip()
    if rest:
        out.append((rest, None))
    return out


def _split_sel(sel):
    parts, depth, cur = [], 0, ""
    for ch in sel:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur); cur = ""
        else:
            cur += ch
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def used_tokens(texts):
    toks = set()
    for t in texts:
        toks.update(_TOK.findall(t))
    prefixes = {t for t in toks if t.endswith(("-", "_"))}
    return toks, prefixes


def _alive(sel, toks, prefixes):
    if ":not(" in sel or ":has(" in sel or ":where(" in sel or ":is(" in sel or "[" in sel:
        names = _CLS.findall(re.sub(r":(not|has|where|is)\(.*", "", sel))   # only the part before a pseudo-class with a list
    else:
        names = _CLS.findall(sel)
    for c in names:
        if c not in toks and not any(c.startswith(p) for p in prefixes):
            return False
    return True


def drop(css, toks, prefixes, stats=None):
    out = []
    for pre, body in _blocks(css):
        if body is None:
            out.append(pre + ";")
        elif pre.startswith("@"):
            if re.match(r"@(media|supports|container|layer)\b", pre):
                inner = drop(body, toks, prefixes, stats)
                if inner.strip():
                    out.append(pre + "{" + inner + "}")
            else:   # @keyframes, @font-face, @page: kept as they are
                out.append(pre + "{" + body + "}")
        else:
            sels = _split_sel(pre)
            keep = [s for s in sels if _alive(s, toks, prefixes)]
            if stats is not None:
                stats["sel"] = stats.get("sel", 0) + len(sels) - len(keep)
            if keep:
                out.append(",".join(keep) + "{" + body + "}")
    return "".join(out)


def minify(css):
    parts = _STR.split(css)
    strs = _STR.findall(css)
    out = []
    for k, p in enumerate(parts):
        p = re.sub(r"\s+", " ", p)
        p = re.sub(r"\s*([{};,])\s*", r"\1", p)
        p = re.sub(r":\s+", ":", p)
        p = p.replace(";}", "}")
        out.append(p)
        if k < len(strs):
            out.append(strs[k])
    return "".join(out).strip()


def shrink(css, texts):
    """The stylesheet, smaller: unused rules out (texts: every page and script of the site), then minified."""
    toks, prefixes = used_tokens(texts)
    st = {}
    css = drop(_strip_comments(css), toks, prefixes, st)
    return minify(css), st.get("sel", 0)
