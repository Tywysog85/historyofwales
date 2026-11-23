"""Put one of Ifan's own 3D reconstructions on the site (SKILLS.md, "Ifan's 3D reconstructions").

Ifan builds each one in his own folder on the PC ("Interactive 3D Reconstructions\\<name>\\outputs"): one offline
HTML file (<id>.html) with the model and sky packed inside it, and a picture (<id>-preview.jpg). That file can be
50 MB, and Cloudflare Pages takes no file over 25 MiB, so this splits it:

  src/static/recon/<id>/index.html   the viewer, with Ifan's page and code unchanged except for the loader
  src/static/recon/<id>/app.js       his code, word for word
  src/static/recon/<id>/<data>.<n>.txt   the packed model and sky, in pieces under 20 MB
  src/static/recon/<id>/poster.webp  his preview picture, for the place page and the Map cards

Usage: python3 tools/add_recon.py <outputs folder> <id>
Then add (or check) its line in RECONS in src/recon3d.py and build. Running it again replaces the old copy.
"""
import hashlib
import os
import re
import shutil
import sys

PART = 20_000_000  # characters per piece: under Cloudflare's 25 MiB a file
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOADER = """<script>
/* History of Wales: the model and sky come in pieces (Cloudflare takes no file over 25 MiB); put them back, then start
   the viewer. tools/add_recon.py wrote this. */
(async function () {
  var V = "__V__", el = document.querySelectorAll("script[data-parts]");
  try {
    await Promise.all([].map.call(el, async function (s) {
      var n = +s.dataset.parts, bits = [];
      for (var i = 0; i < n; i++) bits.push(fetch(s.id + "." + i + ".txt?v=" + V).then(function (r) { if (!r.ok) throw r.status; return r.text(); }));
      s.textContent = (await Promise.all(bits)).join("");
    }));
  } catch (err) {
    var l = document.getElementById("loading"); if (l) l.textContent = "The 3D could not load. Please check your connection and try again.";
    return;
  }
  var a = document.createElement("script"); a.src = "app.js?v=" + V; document.body.appendChild(a);
})();
</script>"""


def main(outdir, rid):
    html = [f for f in os.listdir(outdir) if f.endswith(".html")]
    src = os.path.join(outdir, f"{rid}.html") if f"{rid}.html" in html else os.path.join(outdir, html[0])
    s = open(src, encoding="utf-8").read()
    dest = os.path.join(ROOT, "src", "static", "recon", rid)
    if os.path.isdir(dest):
        shutil.rmtree(dest)
    os.makedirs(dest)
    V = hashlib.md5(s.encode()).hexdigest()[:10]

    def blob(m):
        sid, data = m.group(1), m.group(2).strip()
        parts = [data[i:i + PART] for i in range(0, len(data), PART)]
        for i, p in enumerate(parts):
            with open(os.path.join(dest, f"{sid}.{i}.txt"), "w", encoding="ascii") as fh:
                fh.write(p)
        return f'<script type="application/octet-stream" id="{sid}" data-parts="{len(parts)}"></script>'

    s = re.sub(r'(?s)<script type="application/octet-stream" id="([\w-]+)">(.*?)</script>', blob, s)
    # his own code: the last plain <script> in the page
    i = s.rfind("<script>")
    j = s.find("</script>", i)
    with open(os.path.join(dest, "app.js"), "w", encoding="utf-8") as fh:
        fh.write(s[i + 8:j])
    s = s[:i] + LOADER.replace("__V__", V) + s[j + 9:]
    # links in the notes open outside the frame
    s = s.replace("<head>", '<head>\n<base target="_blank">', 1)
    with open(os.path.join(dest, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(s)
    pics = [f for f in os.listdir(outdir) if f.endswith("-preview.jpg")] or [f for f in os.listdir(outdir) if f.endswith(".jpg")]
    if pics:
        from PIL import Image
        im = Image.open(os.path.join(outdir, pics[0])).convert("RGB")
        if im.width > 1200:
            im = im.resize((1200, round(im.height * 1200 / im.width)), Image.LANCZOS)
        im.save(os.path.join(dest, "poster.webp"), "WEBP", quality=82)
    big = max(os.path.getsize(os.path.join(dest, f)) for f in os.listdir(dest))
    tot = sum(os.path.getsize(os.path.join(dest, f)) for f in os.listdir(dest))
    print(f"{rid}: {len(os.listdir(dest))} files in src/static/recon/{rid}/, {tot / 1e6:.1f} MB in all, largest {big / 1e6:.1f} MB"
          + ("" if pics else "  (no picture found: add poster.webp by hand)"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
