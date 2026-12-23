"""Move the photos out of the built site into their own free Cloudflare Pages project (Ifan, 16 Dec 2026).

The site passed 17,000 of Cloudflare's 20,000 files an upload, and photos/ held about 5,900 of them. The PC's publish
(tools/pc_publish.ps1) runs this after build.py and before the upload:

  1. _site/photos/ moves to _photos/photos/ (uploaded first, to the project historyofwales-photos);
  2. every page, script, data file, sitemap and stylesheet in _site that names a photo (photos/x.webp, /photos/x.webp,
     https://historyofwales.cymru/photos/x.webp) now names https://historyofwales-photos.pages.dev/photos/x.webp;
  3. _site/_redirects forwards /photos/* (old links, Google Images) and the crawler-noted /en/.../photos/* to that site.

Then validate() reads the prepared files as they will be uploaded, all three projects (Ifan's list, 23 Dec 2026): every photo
a page, script, data file, stylesheet or sitemap names is in _photos; every other picture, script and stylesheet a page
loads is in _site; no page still names the old /photos/ address; the forwarding rules are sound; no project is over the file
limit. Any fault stops the publish before anything is uploaded. A share picture missing from _cards is only reported,
because the site can go up without it (step 7 of tools/pc_publish.ps1).
Tests: python3 tools/test_publish_checks.py

Builds in the cloud keep photos inside _site, so every picture check and browser test works as before.
Run: python3 tools/split_photos.py [_site] [_photos]    (PHOTOS_URL overrides the photos site, e.g. a local test server)
"""
import html
import os
import posixpath
import re
import shutil
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PHOTOS_URL = (os.environ.get("PHOTOS_URL", "").strip() or "https://historyofwales-photos.pages.dev").rstrip("/")
SITE_URL = (os.environ.get("SITE_URL", "").strip() or "https://historyofwales.cymru/").rstrip("/")
# Cloudflare takes only an https address as a forwarding target (wrangler drops an http one as invalid).
REDIRECT_URL = PHOTOS_URL if PHOTOS_URL.startswith("https://") else "https://historyofwales-photos.pages.dev"
TEXT = (".html", ".js", ".json", ".xml", ".css", ".txt", ".md", ".webmanifest")
SKIP = {"_redirects", "_headers"}
PIC = r"[A-Za-z0-9][A-Za-z0-9_.%-]*\.(?:webp|jpe?g|png|gif|svg|avif)\b"


def pattern(site_url):
    # A photo address on its own: not the end of a longer path (/en/places/photos/x.webp stays for _redirects).
    return re.compile(r"(?<![\w/.:%-])(?:" + re.escape(site_url) + r")?/?photos/(?=" + PIC + ")")


_TAGS = re.compile(r"<(?:img|source|script|link|video|audio|iframe)\b[^>]*>", re.I)
_ADDR = re.compile(r'\s(?:src|srcset|href|poster)="([^"]+)"', re.I)
_CSS_URL = re.compile(r"url\(\s*[\"']?([^\"')]+)")
_FILE = re.compile(r"\.(?:webp|jpe?g|png|gif|svg|avif|ico|js|css|woff2?|glb|gz|json|webmanifest|xml|mp3|mp4|pdf)$", re.I)


def validate(site, out, cards=None):
    """(faults, notes) of the prepared upload folders. Faults stop the publish."""
    photos = set(os.listdir(os.path.join(out, "photos")))
    have = {os.path.relpath(os.path.join(r, f), site).replace(os.sep, "/") for r, _d, fs in os.walk(site) for f in fs}
    host = re.compile(r"(?:%s|%s)/photos/([^\s\"'<>)\\\\,?#&;]+)" % (re.escape(PHOTOS_URL), re.escape(REDIRECT_URL)))
    old = re.compile(r'(?:src|href|srcset|content)="(?:' + re.escape(SITE_URL) + r')?/?photos/(' + PIC + ")")
    card = re.compile(r"https://historyofwales-cards\.pages\.dev/([^\s\"'<>)\\\\,?#&;]+)")
    card_set = {os.path.relpath(os.path.join(r, f), cards).replace(os.sep, "/") for r, _d, fs in os.walk(cards) for f in fs} if cards and os.path.isdir(cards) else None
    lost, stale, gone, nocard = {}, {}, {}, {}
    for rel in sorted(have):
        if rel in SKIP or not rel.endswith(TEXT):
            continue
        with open(os.path.join(site, rel), encoding="utf-8", errors="replace") as fh:
            t = fh.read()
        for x in set(host.findall(t)):
            if x != ":splat" and unquote(x) not in photos:
                lost.setdefault(x, rel)
        for x in set(old.findall(t)):
            stale.setdefault(x, rel)
        if card_set is not None:
            for x in set(card.findall(t)):
                if unquote(x) not in card_set:
                    nocard.setdefault(x, rel)
        if rel.endswith(".html"):
            # a page with <base href="/"> counts its short addresses from the top of the site; a 3D viewer from its own folder
            top = "" if '<base href="/' in t[:4000] else os.path.dirname(rel)
            urls = [u for tag in _TAGS.findall(t) for m in _ADDR.findall(tag) for u in re.split(r",\s+", html.unescape(m))]
            urls += _CSS_URL.findall(t)
        elif rel.endswith(".css"):
            top, urls = os.path.dirname(rel), _CSS_URL.findall(t)
        else:
            continue
        for u in set(urls):
            u = u.strip().split(" ")[0]
            if u.startswith(SITE_URL + "/"):
                u = u[len(SITE_URL):]
            u = unquote(u.split("?")[0].split("#")[0])
            if not u or re.match(r"[a-z][a-z0-9+.-]*:|//", u, re.I) or not _FILE.search(u):
                continue
            q = u.lstrip("/") if u.startswith("/") else posixpath.normpath(posixpath.join(top, u))
            q = re.sub(r"^(?:\.\./)+", "", q)
            if q not in have and not (card_set is None and q.startswith("share/today-")):   # drawn with the share pictures
                gone.setdefault(q, rel)

    def say(what, d):
        return f"{what}: {len(d)}: " + "; ".join(f"{u} (on {p})" for u, p in sorted(d.items())[:8])
    faults = [say(w, d) for w, d in (("photos named but not in the photos upload", lost), ("pages still naming the old photo address", stale),
                                     ("pictures, scripts or styles not in the site upload", gone)) if d]
    for name, n in (("site", len(have)), ("photos", len(photos)), ("cards", len(card_set or ()))):
        if n > 19_500:
            faults.append(f"{n:,} files in the {name} upload, too close to Cloudflare's 20,000")
    notes = [f"Upload folders checked: {len(have):,} site files, {len(photos):,} photos" + (f", {len(card_set):,} share pictures" if card_set is not None else "")]
    if nocard:
        notes.append(say("Share pictures named but not made", nocard))
    return faults, notes


def split(site, out):
    src = os.path.join(site, "photos")
    if not os.path.isdir(src):
        raise SystemExit(f"split_photos: no {src} (run build.py first)")
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    shutil.move(src, os.path.join(out, "photos"))
    with open(os.path.join(out, "_headers"), "w", encoding="utf-8") as fh:
        fh.write("# The photos of historyofwales.cymru (tools/split_photos.py). A replaced photo gets a new file name.\n"
                 "/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=2592000\n  X-Content-Type-Options: nosniff\n")
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
        fh.write('<!doctype html><meta charset=utf-8><title>History of Wales photos</title>'
                 '<p>The photos of <a href="https://historyofwales.cymru/">historyofwales.cymru</a>.</p>\n')
    rx = pattern(SITE_URL)
    files = changed = hits = 0
    for root, _d, fs in os.walk(site):
        for f in fs:
            if f in SKIP or not f.endswith(TEXT):
                continue
            p = os.path.join(root, f)
            with open(p, encoding="utf-8", errors="surrogateescape") as fh:
                t = fh.read()
            files += 1
            n_t, n = rx.subn(PHOTOS_URL + "/photos/", t)
            if n:
                with open(p, "w", encoding="utf-8", errors="surrogateescape", newline="") as fh:
                    fh.write(n_t)
                changed, hits = changed + 1, hits + n
    # _redirects: old /photos/ links go to the photos site, and the /en/.../photos/* rules go straight there (no chain).
    rp = os.path.join(site, "_redirects")
    with open(rp, encoding="utf-8") as fh:
        r = fh.read()
    r = r.replace(" /photos/:splat ", f" {REDIRECT_URL}/photos/:splat ")
    r = r.rstrip("\n") + f"\n# Photos live on their own site since 16 Dec 2026 (tools/split_photos.py).\n/photos/* {REDIRECT_URL}/photos/:splat 301\n"
    with open(rp, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(r)
    sys.path.insert(0, os.path.join(ROOT, "src"))
    import routes
    _rules, probs, cap = routes.read_redirects(r)
    left = sum(1 for _r, _d, fs in os.walk(site) for f in fs)
    moved = sum(1 for _r, _d, fs in os.walk(out) for f in fs)
    report = [f"Photos moved to their own project: {moved:,} files / 20,000 ({PHOTOS_URL})",
              f"Files left in the site: {left:,} / 20,000",
              f"Photo addresses rewritten: {hits:,} in {changed:,} of {files:,} files", cap]
    faults, notes = validate(site, out, os.path.join(ROOT, "_cards"))
    report += notes
    print("\n".join(report))
    lim = os.path.join(ROOT, ".cache", "cf_limits.txt")
    if os.path.exists(lim):
        with open(lim, "a", encoding="utf-8") as fh:
            fh.write("After the photos split (publish):\n" + "\n".join(report) + "\n")
    if probs or moved > 19_500 or left > 19_500:
        raise SystemExit("split_photos: STOP: " + "; ".join(probs or ["too many files for one Cloudflare upload"]))
    if faults:
        raise SystemExit("split_photos: STOP, nothing was uploaded: " + " | ".join(faults))
    return hits


if __name__ == "__main__":
    a = sys.argv[1:]
    split(a[0] if a else os.path.join(ROOT, "_site"), a[1] if len(a) > 1 else os.path.join(ROOT, "_photos"))
