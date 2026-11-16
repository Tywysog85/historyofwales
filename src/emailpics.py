# The pictures of the weekly email (tools/weekly_email.py). Ifan, 16 November 2026: "All these need images/pictures with
# them". The site's pictures are WebP, which some mail programs (Outlook on Windows) do not show, so the build makes JPEG
# copies in _site/email/p/: a square one for the small pictures beside each line and a wide one for the big pictures.
# Only the pictures the next fortnight's emails can use are made (the On this day rows of the days ahead, the newest
# What's new lines and a few fixed pages), so the site stays small. email/pics.json tells the email which page has
# which picture. Without Pillow nothing is made and the email falls back to the WebP pictures.
import json
import os

try:
    from PIL import Image
    OK = True
except ImportError:  # pragma: no cover
    OK = False

_HERE = os.path.dirname(os.path.abspath(__file__))
THUMB = 240            # square picture, shown at 112 px
WIDE = (960, 540)      # wide picture, shown up to 552 wide
AHEAD = 16             # days of On this day rows to make pictures for
NEWEST = 12            # What's new lines to make pictures for
PAGES = ("weekly-quiz.html", "daily.html", "welsh.html", "onthisday.html", "whatsnew.html", "index.html")


def names(rel):
    """The two JPEG copies of a site picture: (square, wide), as site paths."""
    stem = rel.rsplit(".", 1)[0]
    stem = (stem[:-2] if stem.endswith("-s") else stem).replace("/", "-")
    return f"email/p/{stem}-t.jpg", f"email/p/{stem}-w.jpg"


def _source(rel):
    """The biggest copy of a picture kept in src/static (gallery/x.webp beside gallery/x-s.webp)."""
    base, ext = rel.rsplit(".", 1)
    for cand in ((base[:-2] + "." + ext) if base.endswith("-s") else None, rel):
        if cand and os.path.exists(os.path.join(_HERE, "static", cand)):
            return os.path.join(_HERE, "static", cand)
    return None


def _crop(im, w, h, fy=.35):
    """Cover w x h, keeping the middle across and a little above the middle down (faces sit high in portraits)."""
    k = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * k)), max(h, round(im.height * k))), Image.LANCZOS)
    x = (im.width - w) // 2
    y = round((im.height - h) * fy)
    return im.crop((x, y, x + w, y + h))


def _usable(rel):
    return rel and not rel.startswith(("i:", "http:", "https:")) and _source(rel)


def write(out, rows, news, card_pic, today=None):
    """Make the JPEG copies and email/pics.json. rows: onthisday rows; news: What's new lines; card_pic: build.card_pic."""
    import datetime
    today = today or datetime.datetime.now(datetime.timezone.utc).date()
    days = {(today + datetime.timedelta(days=k)).strftime("%m-%d") for k in range(-2, AHEAD)}
    want, page_pic = set(), {}
    for r in rows:
        if r[0] in days:
            for rel in (r[9], r[10] if len(r) > 10 else ""):
                if _usable(rel):
                    want.add(rel)
            if r[7]:
                page_pic[r[7].split("#")[0]] = None
    for n in news[:NEWEST]:
        page_pic[n[5].split("#")[0]] = None
    for p in PAGES:
        page_pic[p] = None
    for p in list(page_pic):
        got = card_pic(p)
        if got and _usable(got[0]):
            page_pic[p] = got[0]
            want.add(got[0])
        else:
            del page_pic[p]
    jpg = {}
    os.makedirs(os.path.join(out, "email", "p"), exist_ok=True)
    for rel in sorted(want):
        t, w = names(rel)
        jpg[rel] = [t, w]
        if not OK:
            continue
        with Image.open(_source(rel)) as im:
            im = im.convert("RGB")
            _crop(im, THUMB, THUMB).save(os.path.join(out, t), "JPEG", quality=80, optimize=True, progressive=True)
            _crop(im, *WIDE).save(os.path.join(out, w), "JPEG", quality=70, optimize=True, progressive=True)
    if not OK:
        jpg = {}
    with open(os.path.join(out, "email", "pics.json"), "w", encoding="utf-8") as fh:
        json.dump({"page": page_pic, "jpg": jpg}, fh, ensure_ascii=False, separators=(",", ":"))
    return len(jpg)
