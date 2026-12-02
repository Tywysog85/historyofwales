# Sharp pictures (Ifan, 16 November 2026: "make sure pictures aren't blurry like this one is", about Jade Jones,
# whose only photo on Wikimedia Commons is 131 x 178 pixels and was being stretched to 360 pixels wide).
#
# A picture looks blurry when it is drawn bigger than it really is. Every picture the site keeps (src/static) has a real
# size in pixels; this module knows it and makes sure no picture is drawn bigger than that:
#   size(path)        the real size of a picture kept on the site (read once with Pillow)
#   srcset(small, big) the two copies with their real widths, so a phone takes the 600 px copy when that is enough
#   fig_cap(...)      how wide a figure's picture may be drawn before it would be stretched (it is shown smaller instead)
#   hero_small(p)     True when a page-top picture is too small to fill the band; src/pictures.py then shows it whole,
#                     in a frame at its real size, in front of a soft blurred copy of itself
#   polish(html)      the last step for every page: honest widths in every srcset, width and height on pictures that
#                     lack them, and class "pic-strip" on long thin pictures (a line of a manuscript, a signature), which
#                     are then shown whole instead of cut into a square and blown up
# SMALL collects the pictures shown smaller than their space, and build.py lists them at the end of the build, so a bigger
# copy can be looked for. tools/check_pictures.js measures every picture on every built page in a real browser.
import os
import re

try:
    from PIL import Image
except ImportError:  # pragma: no cover  (a quick build without Pillow simply skips the checks)
    Image = None

_HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(_HERE, "static")
_SIZE = {}
SMALL = {}           # picture path -> (real width, width it is given, where)
STRIP = 3.2          # wider than 3.2 : 1 (or taller than 1 : 3.2) is a strip, shown whole

# Figures: the shape each kind of figure cuts its picture to (width / height), or None where the whole picture is shown
# at its own shape. Used to work out how wide the picture can be drawn before it would be stretched.
SHAPE = {"portrait": 4 / 5, "lr-fig": None, "pic2": None, "lit": None, "": 16 / 10}
WIDEST = {"portrait": 384, "lr-fig": 1184, "": 1184}  # computers: figures fill the wide column (76rem less gutters, src/wide_text.css)


def size(path):
    """(width, height) of a picture kept on the site ("photos/x.webp", "gallery/y-s.webp", "t/..."), or None."""
    if not path or path.startswith(("http:", "https:", "data:", "//")) or not Image:
        return None
    path = path.split("?")[0].lstrip("/")
    if path in _SIZE:
        return _SIZE[path]
    full = os.path.join(STATIC, path)
    got = None
    if path.startswith("t/"):  # a small card copy made at the end of the build (src/thumbs.py): work it out from its source
        import thumbs as TH
        src = TH._WANT.get(path.rsplit(".", 1)[0] + ".webp")
        if src and os.path.exists(src):
            with Image.open(src) as im:
                w, h = im.size
            k = min(1, TH.SHORT / min(w, h))
            got = (max(1, round(w * k)), max(1, round(h * k)))
    elif os.path.exists(full):
        try:
            with Image.open(full) as im:
                got = im.size
        except Exception:  # noqa: BLE001
            got = None
    _SIZE[path] = got
    return got


def big_of(small):
    """The big copy beside a small one (x-s.webp -> x.webp), if the site keeps one."""
    if small and small.endswith("-s.webp"):
        big = small[:-7] + ".webp"
        if size(big):
            return big
    return None


def srcset(small, big=None):
    """srcset="..." for a small copy and its big copy, with their real widths (one entry when they are the same size)."""
    big = big or big_of(small)
    s, b = size(small), size(big) if big else None
    if not s or not b:
        return ""
    if b[0] <= s[0]:
        return ""
    return f'{small} {s[0]}w, {big} {b[0]}w'


def is_strip(w, h):
    return bool(w and h) and (w / h >= STRIP or h / w >= STRIP)


def fig_cap(w, h, kind=""):
    """The widest (in CSS pixels) a figure of this kind may draw a w x h picture without stretching it."""
    if not w or not h:
        return None
    shape = SHAPE.get(kind, SHAPE[""])
    if shape is None or is_strip(w, h):
        return w
    return int(min(w, h * shape))


def fig_style(path, w, h, kind="", where=""):
    """' style="max-width:Npx"' for a figure's picture that would otherwise be stretched, else ''."""
    cap = fig_cap(w, h, kind)
    widest = WIDEST.get(kind, WIDEST[""])
    if not cap or cap >= widest:
        return ""
    SMALL[path] = (w, cap, where)
    return f' style="max-width:min(100%,{cap}px)"'


def hero_small(w, h):
    """A page-top picture is drawn about 1440 x 650 on a computer: below about three quarters of that it would look soft,
    so it is shown whole in a frame instead (src/pictures.py hero_img)."""
    return bool(w and h) and (w < 1080 or h < 490)


_IMG = re.compile(r"<img\b[^>]*>")
_ATTR = lambda name: re.compile(r'\s' + name + r'="([^"]*)"')
_SRC, _SET, _W, _CLS = _ATTR("src"), _ATTR("srcset"), _ATTR("width"), _ATTR("class")


def _fix_set(val):
    out, seen = [], set()
    for part in val.split(","):
        bits = part.strip().split()
        if not bits:
            continue
        sz = size(bits[0])
        if sz and len(bits) > 1 and bits[1].endswith("w"):
            bits[1] = f"{sz[0]}w"
        if len(bits) > 1 and bits[1] in seen:
            continue
        seen.add(bits[1] if len(bits) > 1 else "")
        out.append(" ".join(bits))
    return ", ".join(out)


def _polish_img(m):
    tag = m.group(0)
    src = _SRC.search(tag)
    if not src:
        return tag
    sz = size(src.group(1))
    if not sz:
        return tag
    st = _SET.search(tag)
    if st:
        tag = tag.replace(st.group(0), f' srcset="{_fix_set(st.group(1))}"', 1)
    if not _W.search(tag):
        tag = tag.replace("<img", f'<img width="{sz[0]}" height="{sz[1]}"', 1)
    if is_strip(*sz):
        c = _CLS.search(tag)
        tag = tag.replace(c.group(0), f' class="{c.group(1)} pic-strip"', 1) if c else tag.replace("<img", '<img class="pic-strip"', 1)
    return tag


def polish(html):
    """Run over a whole page just before it is written (build.py write())."""
    if not Image:
        return html
    return _IMG.sub(_polish_img, html)


def report():
    """Lines for the end of the build: pictures shown smaller than their space because the only copy is small."""
    if not SMALL:
        return []
    rows = sorted(SMALL.items(), key=lambda kv: kv[1][1])
    return [f"  {cap:4d} px wide (copy {w} px): {path}  [{where}]" for path, (w, cap, where) in rows]
