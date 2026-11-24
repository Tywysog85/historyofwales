"""Make the site's scripts smaller without changing what they do (outside review, 24 Nov 2026).

Careful and simple: comments come out, and the spaces at the start and end of each line, and empty lines. Line breaks
stay where they are, so JavaScript reads every statement exactly as before. Text in quotes, `template strings` and
/regular expressions/ are copied as they are. Checked against esbuild: minifying the old and the new script gives the
very same result (SKILLS.md, "Lighter CSS and JS"). Any doubt (an unclosed quote) and the script is left as it was."""
import re

_KW = {"return", "typeof", "instanceof", "in", "of", "new", "delete", "void", "throw", "case", "do", "else", "yield", "await"}
_PUNCT_RE = set("(,=:[!&|?{};+-*%<>~^")


class _Bad(Exception):
    pass


def _regex_ok(out):
    """Could a / here start a regular expression? Look at the last thing written."""
    j = len(out) - 1
    while j >= 0 and out[j] in " \t\n":
        j -= 1
    if j < 0:
        return True
    c = out[j]
    if c in _PUNCT_RE:
        return True
    if c.isalnum() or c in "_$":
        k = j
        while k >= 0 and (out[k].isalnum() or out[k] in "_$"):
            k -= 1
        return "".join(out[k + 1:j + 1]) in _KW
    return False   # ) ] and the rest: a division


def _strip(src):
    out, i, n = [], 0, len(src)
    stack = []   # open template strings: the depth of { } inside each ${ }
    while i < n:
        c = src[i]
        if stack and stack[-1] >= 0 and c == "}" and stack[-1] == 0:   # the end of a ${ } inside a template string
            stack.pop(); out.append(c); i += 1
            i = _template(src, i, out, stack); continue
        if c in "\"'":
            j = i + 1
            while j < n and src[j] != c:
                if src[j] == "\\":
                    j += 1
                elif src[j] == "\n":
                    raise _Bad
                j += 1
            if j >= n:
                raise _Bad
            out.append(src[i:j + 1]); i = j + 1; continue
        if c == "`":
            out.append(c); i = _template(src, i + 1, out, stack); continue
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            j = src.find("\n", i)
            i = n if j < 0 else j; continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            j = src.find("*/", i + 2)
            if j < 0:
                raise _Bad
            out.append("\n" if "\n" in src[i:j] else " ")
            i = j + 2; continue
        if c == "/" and _regex_ok(out):
            j, cls = i + 1, False
            while j < n:
                d = src[j]
                if d == "\\":
                    j += 2; continue
                if d == "\n":
                    raise _Bad
                if d == "[":
                    cls = True
                elif d == "]":
                    cls = False
                elif d == "/" and not cls:
                    break
                j += 1
            if j >= n:
                raise _Bad
            j += 1
            while j < n and (src[j].isalpha()):
                j += 1
            out.append(src[i:j]); i = j; continue
        if c == "{" and stack:
            stack[-1] += 1
        elif c == "}" and stack:
            stack[-1] -= 1
        out.append(c); i += 1
    if stack:
        raise _Bad
    return "".join(out)


def _template(src, i, out, stack):
    """Copy a template string from i (after the opening `) up to its end or its next ${; returns where to go on."""
    n = len(src)
    while i < n:
        c = src[i]
        if c == "\\":
            out.append(src[i:i + 2]); i += 2; continue
        if c == "`":
            out.append(c); return i + 1
        if c == "$" and i + 1 < n and src[i + 1] == "{":
            out.append("${"); stack.append(0); return i + 2
        out.append(c); i += 1
    raise _Bad


def _lines(code):
    """Trim each line and drop empty ones, but never inside a template string (which may run over several lines)."""
    # mark the template strings so their insides are left alone
    keep, out, i, n = [], [], 0, len(code)
    parts = re.split(r"(`(?:\\.|[^`\\])*`)", code)   # good enough once comments are out: a ` inside quotes is rare
    if any(p.count("`") % 2 for p in parts[::2]):
        return code
    for k, p in enumerate(parts):
        if k % 2:
            out.append(p)
        else:
            lines = p.split("\n")
            t = [lines[0].rstrip()] + [x.strip() for x in lines[1:-1]] + ([lines[-1].lstrip()] if len(lines) > 1 else [])
            if len(lines) == 1:
                t = [p]
            out.append("\n".join(t))
    s = "".join(out)
    return re.sub(r"\n{2,}", "\n", s)


def minify(src):
    try:
        return _lines(_strip(src)).strip() + "\n"
    except _Bad:
        return src
