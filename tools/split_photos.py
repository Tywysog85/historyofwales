"""Move the photos out of the built site into their own free Cloudflare Pages project (Ifan, 16 Dec 2026).

The site passed 17,000 of Cloudflare's 20,000 files an upload, and photos/ held about 5,900 of them. The PC's publish
(tools/pc_publish.ps1) runs this after build.py and before the upload:

  1. _site/photos/ moves to _photos/photos/ (uploaded first, to the project historyofwales-photos);
  2. every page, script, data file, sitemap and stylesheet in _site that names a photo (photos/x.webp, /photos/x.webp,
     https://historyofwales.cymru/photos/x.webp) now names https://historyofwales-photos.pages.dev/photos/x.webp;
  3. _site/_redirects forwards /photos/* (old links, Google Images) and the crawler-noted /en/.../photos/* to that site.

Builds in the cloud keep photos inside _site, so every picture check and browser test works as before.
Run: python3 tools/split_photos.py [_site] [_photos]    (PHOTOS_URL overrides the photos site, e.g. a local test server)
"""
import os
import re
import shutil
import sys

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
    print("\n".join(report))
    lim = os.path.join(ROOT, ".cache", "cf_limits.txt")
    if os.path.exists(lim):
        with open(lim, "a", encoding="utf-8") as fh:
            fh.write("After the photos split (publish):\n" + "\n".join(report) + "\n")
    if probs or moved > 19_500 or left > 19_500:
        raise SystemExit("split_photos: STOP: " + "; ".join(probs or ["too many files for one Cloudflare upload"]))
    return hits


if __name__ == "__main__":
    a = sys.argv[1:]
    split(a[0] if a else os.path.join(ROOT, "_site"), a[1] if len(a) > 1 else os.path.join(ROOT, "_photos"))
