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

OLD_CATCH = """      var l = document.getElementById("loading"); if (l) l.textContent = "The 3D could not load. Please check your connection and try again.";
      return;"""
NEW_CATCH = """      var l = document.getElementById("loading");
      if (l) { l.textContent = "The 3D could not load. Please check your connection and try again. ";
        var b = document.createElement("button"); b.type = "button"; b.textContent = "Try again"; b.style.cssText = "margin-left:.5em;min-height:44px;padding:.4rem 1rem;border-radius:5px;border:0;background:#e4c18a;color:#221e17;font-weight:600;cursor:pointer";
        b.onclick = function () { l.textContent = "Loading the 3D reconstruction…"; go(); }; l.appendChild(b); }
      return;"""

LOADER = """<script>
/* History of Wales: the model and sky come in pieces (Cloudflare takes no file over 25 MiB); put them back, then start
   the viewer. tools/add_recon.py wrote this. Opened on its own (not in the place page's box, which already waited for a
   tap), it shows the picture first and loads nothing big until the reader taps (site check, 23 Nov 2026). */
(function () {
  var V = "__V__", el = document.querySelectorAll("script[data-parts]"), gate = document.getElementById("hw-gate");
  async function go() {
    if (gate) gate.remove();
    try {
      await Promise.all([].map.call(el, async function (s) {
        var n = +s.dataset.parts, bits = [];
        for (var i = 0; i < n; i++) bits.push(fetch(s.id + "." + i + ".txt?v=" + V).then(function (r) { if (!r.ok) throw r.status; return r.text(); }));
        s.textContent = (await Promise.all(bits)).join("");
      }));
    } catch (err) {
      var l = document.getElementById("loading");
      if (l) { l.textContent = "The 3D could not load. Please check your connection and try again. ";
        var b = document.createElement("button"); b.type = "button"; b.textContent = "Try again"; b.style.cssText = "margin-left:.5em;min-height:44px;padding:.4rem 1rem;border-radius:5px;border:0;background:#e4c18a;color:#221e17;font-weight:600;cursor:pointer";
        b.onclick = function () { l.textContent = "Loading the 3D reconstruction…"; go(); }; l.appendChild(b); }
      return;
    }
    var a = document.createElement("script"); a.src = "app.js?v=" + V; document.body.appendChild(a);
  }
  var framed = false; try { framed = window.self !== window.top; } catch (e) { framed = true; }
  if (!gate || framed || location.hash === "#go") go();
  else document.getElementById("hw-go").addEventListener("click", go);
})();
</script>"""

GATE = """<div id="hw-gate" style="position:fixed;inset:0;z-index:60;display:grid;place-items:center;padding:16px;background:#16221f url(poster.webp) center/cover no-repeat">
<div style="background:#101b1bed;border:1px solid #d9ccb44b;border-radius:8px;padding:22px 24px;max-width:430px;text-align:center;color:#f1eadb;font-family:system-ui,sans-serif">
<p style="margin:0 0 14px;font:normal 1.7rem/1.1 Georgia,serif">__TITLE__</p>
<button type="button" id="hw-go" style="background:#e4c18a;color:#221e17;border:0;border-radius:5px;padding:.7rem 1.3rem;font-size:1rem;font-weight:600;min-height:44px">Explore in 3D</button>
<p style="margin:10px 0 14px;font-size:.85rem">About __MB__ MB to load: best on Wi-Fi.</p>
<p style="margin:0;font-size:.9rem"><a href="__BACK__" style="color:#edca90">← __BACKTXT__</a> · <a href="https://historyofwales.cymru/" style="color:#edca90">History of Wales</a></p>
</div></div>"""


# While the tap-to-start picture covers the viewer, the controls behind it are out of reach of the keyboard; once it
# goes, they come back and the focus moves to the 3D (review list 5, no. 86). Always the newest copy, like hw-cy.
INERT_JS = r"""<script id="hw-inert">(function () {
  var g = document.getElementById("hw-gate"); if (!g) return;
  var kids = [].filter.call(document.body.children, function (c) { return c !== g && c.tagName !== "SCRIPT" && !c.inert; });
  kids.forEach(function (c) { c.inert = true; });
  new MutationObserver(function (m, o) {
    if (document.getElementById("hw-gate")) return;
    o.disconnect(); kids.forEach(function (c) { c.inert = false; });
    var cv = document.querySelector("canvas"); if (cv) { if (!cv.hasAttribute("tabindex")) cv.setAttribute("tabindex", "0"); try { cv.focus({ preventScroll: true }); } catch (e) {} }
  }).observe(document.body, { childList: true });
})();</script>"""


# Welsh buttons in the viewer for readers who come from a Welsh page (seventh site check, 25 Nov 2026): when the page
# that opened it is under /cy/ (or the address has #cy / ?cy), the gate, the buttons and the back link switch to
# Cymraeg. A model's own notes, stop words and help switch too when tools/recon_cy/<id>.json gives their Welsh (27 Nov
# 2026 site check; Glyndyfrdwy first). X.canvas: words drawn on the map; X.attr also covers title attributes (3 Dec 2026). __TCY__ / __TEN__: the model's Welsh and English titles.
CY_JS = r"""<script id="hw-cy">(function () {
  var cy = /[?#&]cy\b/.test(location.search + location.hash); try { cy = cy || /\/cy\//.test(document.referrer); } catch (e) {}
  if (!cy) return;
  var T = {"Explore in 3D": "Crwydro mewn 3D", "Orbit": "Troi", "Map": "Map", "Fullscreen": "Sgrin gyfan", "Close": "Cau",
    "Reconstruction notes": "Nodiadau’r ailgread", "Terrain credits": "Cydnabod y tir", "History of Wales": "Hanes Cymru",
    "Loading the 3D reconstruction…": "Yn llwytho’r ailgread 3D…", "Opening the 3D viewer…": "Yn agor y gwyliwr 3D…", "Reading the 3D model…": "Yn darllen y model 3D…", 
    "Building the scene and loading textures…": "Yn llwytho’r ailgread 3D…", "Applying materials and shadows…": "Yn llwytho’r ailgread 3D…", "Drawing the opening view…": "Yn llwytho’r ailgread 3D…", "Preparing sunlight and sea reflections…": "Yn llwytho’r ailgread 3D…", "Preparing lighting and reflections…": "Yn llwytho’r ailgread 3D…", "Unpacking the sky image…": "Yn llwytho’r ailgread 3D…", "Unpacking geometry and textures…": "Yn llwytho’r ailgread 3D…", "Setting up the sky and daylight…": "Yn llwytho’r ailgread 3D…", "Reading the sky image…": "Yn llwytho’r ailgread 3D…",
    "__TEN__": "__TCY__", "__TENS__": "__TCYS__",
    "The 3D could not load. Please check your connection and try again.": "Methodd y 3D lwytho. Gwiriwch eich cysylltiad a rhowch gynnig arall arni.", "Try again": "Rhoi cynnig arall"};
  var X = __CYX__;   // the model's own Welsh words (tools/recon_cy/<id>.json): stop words, notes, help, labels
  for (var k0 in (X.text || {})) T[k0] = X.text[k0];
  if (X.canvas) { var ft = CanvasRenderingContext2D.prototype.fillText;   // words drawn on the viewer's map (3 Dec 2026 site check)
    CanvasRenderingContext2D.prototype.fillText = function (t) { var a = [].slice.call(arguments); if (X.canvas[t]) a[0] = X.canvas[t]; return ft.apply(this, a); }; }
  function one(n) {
    var t = n.nodeValue, k = t.trim(), m;
    if (T[k]) { if (T[k] !== k) n.nodeValue = t.replace(k, T[k]); }
    else if ((m = k.match(/^About (\d+) MB to load: best on Wi-Fi\.$/))) n.nodeValue = "Tua " + m[1] + " MB i’w lwytho: gorau ar Wi-Fi.";
    else if (/ in 3D: about this model$/.test(k)) n.nodeValue = t.replace(k, "← __TCYS__ mewn 3D: am y model hwn");
  }
  function all(root) { var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), n; while ((n = w.nextNode())) one(n); }
  function go() {
    document.documentElement.lang = "cy";
    [].forEach.call(document.querySelectorAll('a[href*="/en/3d/"]'), function (a) { a.href = a.href.replace("/en/3d/", "/cy/3d/"); });
    /* the home link goes to the Welsh home page (review list 5, no. 85) */
    [].forEach.call(document.querySelectorAll('a[href="https://historyofwales.cymru/"]'), function (a) { a.href = "https://historyofwales.cymru/cy/"; });
    for (var id in (X.html || {})) { var e = document.getElementById(id); if (e) e.innerHTML = X.html[id]; }
    if (T[document.title]) document.title = T[document.title];
    function attrs() { ["aria-label", "title"].forEach(function (an) { [].forEach.call(document.querySelectorAll("[" + an + "]"), function (e) { var a = (X.attr || {})[e.getAttribute(an)]; if (a) e.setAttribute(an, a); }); }); }
    attrs();
    new MutationObserver(attrs).observe(document.body, {attributes: true, attributeFilter: ["aria-label", "title"], subtree: true});
    all(document.body);
    new MutationObserver(function (ms) { ms.forEach(function (m) { [].forEach.call(m.addedNodes, function (n) { n.nodeType === 3 ? one(n) : n.nodeType === 1 && all(n); }); }); })
      .observe(document.body, {childList: true, subtree: true});
  }
  document.readyState === "loading" ? document.addEventListener("DOMContentLoaded", go) : go();
})();</script>"""


# Site corrections to the words of a viewer's notes (outside audit, 6 Dec 2026), made on every import so a fresh copy
# from Ifan's folder keeps them; his model and code are not touched. {id: [(old, new), ...]}; the Welsh twin goes in
# tools/recon_cy/<id>.json under the corrected English.
TEXT_FIXES = {
    "dinefwr": [("associated with Rhys Gryg, who died in 1233.", "associated with Rhys Gryg, who died in 1234."),
                # no doubt words in the site's voice (Ifan's rule); his model and app.js stay word for word (16 Dec 2026)
                ("Cadw identifies the trapdoor as the probable sole access to the basement. The keep’s original height is uncertain. "
                 "The lord’s chamber, window recesses, timber stair and household furnishings show one possible arrangement.",
                 "Cadw records the trapdoor as the only way down to the basement. The keep’s medieval top was rebuilt as a summerhouse "
                 "in the late 1600s. The lord’s chamber, window recesses, timber stair and household furnishings are reconstructed."),
                ("The hearth, rushes and roof louvre illustrate how such a hall might have worked.",
                 "The hearth, rushes and roof louvre show such a hall in use.")],
    "strata-florida": [  # no doubt words in the site's voice (Ifan's rule); his app.js stays word for word (18 Dec 2026)
        ("Fragments suggest the form of the vaults and carved capitals. The clustered nave piers show one possible arrangement. Roofs,",
         "The vaults and carved capitals follow surviving fragments. The clustered nave piers, roofs,"),
        ("four floor slabs are illustrative.", "four floor slabs are reconstructed."),
        ("The scene imagines a prince kneeling", "The scene shows a prince kneeling"),
        ("arrangement of the altar are interpretations.", "arrangement of the altar are reconstructed.")],
    "cwmhir": [  # no doubt words in the site's voice (Ifan's rule); his model and app.js stay word for word (25 Dec 2026)
        ("The pointed outline of the blocked arch follows the nave arches by analogy. The short windows over the cloister, the open west doors and the broken tops of the eastern walls are interpretations.",
         "The pointed outline of the blocked arch follows the nave arches. The short windows over the cloister, the open west doors and the broken tops of the eastern walls are reconstructed."),
        ("Their placement here is illustrative, as is the thin limewash",
         "Their placement here is reconstructed, as is the thin limewash"),
        ("Its design is illustrative.",
         "Its design is reconstructed."),
        ("The depth is estimated.",
         "The depth is reconstructed."),
        ("The brook follows its approximate position today. The later lake may have altered its course. The bends",
         "The brook follows its position today. The bends"),
        ("the planting along the brook are my interpretation.",
         "the planting along the brook are reconstructed."),
        ("the candlelit gathering in December are illustrative.",
         "the candlelit gathering in December are reconstructed.")],
    "glyndyfrdwy": [  # no doubt words in the site's voice (Ifan's rule); his model and app.js stay word for word (23 Dec 2026)
        ("The island gateway, palisade and detached kitchen show one possible household layout.",
         "The island gateway, palisade and detached kitchen are reconstructed."),
        ("The sheep, garden, orchard and tenancies are shown in imagined positions. The river’s medieval course and the "
         "estate boundaries are unknown.",
         "The places of the sheep, garden, orchard and tenancies, the river’s course and the estate boundaries are reconstructed."),
        ("No plan of these fields survives in the records used here. I’ve shown eight strips", "I’ve shown eight strips")],
}


# Narrow phones (outside audit, 6 Dec 2026): the top buttons wrap onto a second row and the notes box has less padding
# and a heading that wraps, so nothing is cut off at 320 px. Site wrapper only; Ifan's own styles stay as he made them.
NARROW = """<style id="hw-narrow">
@media (max-width:430px){.header-actions{flex-wrap:wrap;max-width:100%}.header-actions .chip{white-space:normal}
dialog{padding:16px 14px;width:calc(100% - 16px);max-height:calc(100dvh - 24px)}
dialog h2{font-size:1.45rem;line-height:1.15;overflow-wrap:break-word;margin-right:0}}
</style>"""


# A model saved with its own Cymraeg button (Ifan, 26 Dec 2026; Cwmhir first on the site) changes its own words both ways,
# so CY_JS would only fight it. The site's words join the button's list instead, tools/recon_cy/<id>.json winning over
# the model's own copy, and this short script starts the viewer in the language of the page it was opened from and keeps
# the links to the site in the language showing.
BUTTON_JS = r"""<script id="hw-cy">(function () {
  var here = location.search + location.hash, from = "", cy = /[?#&](lang=)?cy\b/.test(here);
  try { from = new URL(document.referrer).pathname; } catch (e) {}
  if (cy || /^\/(cy|en)\//.test(from)) try { sessionStorage.setItem("tour-cymraeg", cy || /^\/cy\//.test(from) ? "cy" : "en"); } catch (e) {}
  function links() {
    var w = document.documentElement.lang === "cy";
    [].forEach.call(document.querySelectorAll('a[href*="/en/3d/"],a[href*="/cy/3d/"]'), function (a) { a.href = a.href.replace(/\/(en|cy)\/3d\//, w ? "/cy/3d/" : "/en/3d/"); });
    [].forEach.call(document.querySelectorAll('a[href="https://historyofwales.cymru/"],a[href="https://historyofwales.cymru/cy/"]'), function (a) { a.href = "https://historyofwales.cymru/" + (w ? "cy/" : ""); });
  }
  new MutationObserver(links).observe(document.documentElement, {attributes: true, attributeFilter: ["lang"]});
  document.addEventListener("DOMContentLoaded", links);
})();</script>"""


def own_button(s, words, titles, back_txt, mb):
    """Give the model's own Cymraeg button the site's words. titles: (English, Cymraeg) for the page and the short form."""
    import json
    start = s.index('<script id="cymraeg-words">')
    k = s.index("const WORDS = ", start) + len("const WORDS = ")
    own, n = json.JSONDecoder().raw_decode(s[k:])
    (t_en, t_cy), (_, short_cy) = titles
    site = json.loads("{" + re.search(r'var T = \{(.*?)"__TEN__"', CY_JS, re.S).group(1).rstrip().rstrip(",") + "}")
    site.update({t_en: t_cy, back_txt: f"{short_cy} mewn 3D: am y model hwn", "← " + back_txt: f"← {short_cy} mewn 3D: am y model hwn",
                 f"About {mb} MB to load: best on Wi-Fi.": f"Tua {mb} MB i’w lwytho: gorau ar Wi-Fi.",
                 "The 3D could not load. Please check your connection and try again.": "Methodd y 3D lwytho. Gwiriwch eich cysylltiad a rhowch gynnig arall arni.",
                 "Try again": "Rhoi cynnig arall"})
    own["text"] = {**site, **own["text"], **words.get("text", {})}
    for part in ("attr", "canvas"):
        own[part] = {**own.get(part, {}), **words.get(part, {})}
    s = s[:k] + json.dumps(own, ensure_ascii=False).replace("<", "\\u003c") + s[k + n:]
    return s[:start] + BUTTON_JS + "\n" + s[start:]


def gate(s, rid, mb):
    """The tap-to-start screen and the site's own head tags. Ifan's model and code are not touched."""
    sys.path.insert(0, os.path.join(ROOT, "src"))
    import refs  # noqa: F401  first, or routes hits a circular import (3 Dec 2026)
    import recon3d
    import routes
    r = recon3d.BY_ID.get(rid, {})
    title = (r.get("title") or (rid.title(), ""))[0]
    back = "https://historyofwales.cymru" + routes.url_for(f"court-{rid}.html")   # its own site page, /en/3d/<id>
    back_txt = title.split(" in about")[0].split(" in ")[0] + " in 3D: about this model"
    html = (GATE.replace("__TITLE__", title).replace("__MB__", str(mb)).replace("__BACK__", back).replace("__BACKTXT__", back_txt))
    for old, new in TEXT_FIXES.get(rid, []):
        s = s.replace(old, new)
    s = s.replace(OLD_CATCH, NEW_CATCH)   # a failed download offers Try again (review list 5, no. 66)
    s = s.replace('<head>\n<base target="_blank">', "<head>", 1)   # every outside link in the notes already opens a new tab
    # The bare viewer is noindex: search engines show its site page /en/3d/<id> (and the Welsh twin) instead (24 Nov 2026)
    s = re.sub(r'<link rel="canonical"[^>]*>\n?', "", s)
    if 'name="robots"' not in s:
        s = s.replace("<title>", '<meta name="robots" content="noindex">\n<title>', 1)
    if 'id="hw-gate"' not in s:
        s = s.replace("<body>", "<body>\n" + html, 1)
    s = re.sub(r'<script id="hw-cy">.*?</script>\n?', "", s, flags=re.S)   # always the newest copy
    s = re.sub(r'<script id="hw-inert">.*?</script>\n?', "", s, flags=re.S)
    i = s.rfind("</body>")
    if i > 0:
        s = s[:i] + INERT_JS + "\n" + s[i:]
    s = re.sub(r'<style id="hw-narrow">.*?</style>\n?', "", s, flags=re.S)
    s = s.replace("</head>", NARROW + "\n</head>", 1)
    t_en, t_cy = (r.get("title") or (title, title))[:2]
    cyx = os.path.join(ROOT, "tools", "recon_cy", rid + ".json")
    x = {}
    if os.path.exists(cyx):
        import json
        x = json.load(open(cyx, encoding="utf-8"))
        x.pop("_about", None)
    short = lambda t: t.split(" in about")[0].split(" tua ")[0].split(" yn ")[0].split(" in ")[0]  # noqa: E731
    if 'id="cymraeg-words"' in s:
        return own_button(s, x, ((t_en, t_cy), (short(t_en), short(t_cy))), back_txt, mb)
    xs = json.dumps(x, ensure_ascii=False) if x else "{}"
    s = s.replace("</body>", CY_JS.replace("__CYX__", xs).replace("__TENS__", t_en.split(" in about")[0].split(" in ")[0]).replace("__TEN__", t_en).replace("__TCYS__", t_cy.split(" tua ")[0].split(" yn ")[0]).replace("__TCY__", t_cy) + "\n</body>", 1)
    return s


def fix_stops(code):
    """Make every stop button land on the same view from wherever the reader was (Harlech, 24 Nov 2026).

    His viewer keeps the camera over the land: if the camera OR the point it looks at is off the land, it puts both
    back where they were last. The point a stop looks at can sit over a gap in the land (the Harlech gatehouse), and on
    a phone the "Castle" view sits off the land, so a stop could be pulled back to wherever the reader had been. Now
    only the camera is checked, never while a stop's flight is running, and only once the camera has been on the land
    (so a view that starts off the land can still turn). Returns the code and how many changes it made (3 or 4 means all)."""
    n = 0
    code, k = re.subn(r"\((\w+)===-1/0\|\|(\w+)===-1/0\)&&(\w+)&&\((\w+)\.x=\3\.x,\4\.z=\3\.z,(\w+)\.x=(\w+)\.x,"
                      r"\5\.z=\6\.z,\2=(\w+)\(\5\.x,\5\.z\)\)",
                      r"\1===-1/0&&\3&&__hwCam.on&&!__hwCam.free&&(\4.x=\3.x,\4.z=\3.z,\5.x=\6.x,\5.z=\6.z,"
                      r"\2=\7(\5.x,\5.z),\1=0),__hwCam.on=\1!==-1/0", code, count=1)
    n += k
    code, k = re.subn(r"(let \w+=Math\.min\(\.065,[^;]*;)if\((\w+)=(\w+),(\w+)\)\{", r"\1__hwCam.free=!!\4;if(\2=\3,\4){",
                      code, count=1)
    n += k
    code, k = re.subn(r"\?\((\w+)=null,(\w+)\.fov=", r"?(__hwCam.free=!0,\1=null,\2.fov=", code, count=1)
    n += k
    # A phone held upright shows a narrow slice of each stop's view, so the stop's subject (the bridge, the stair) can be
    # cut off. Widen the view on narrow screens so it shows as much across as on Ifan's PC (about 5:4), at most 100°.
    # (Stops his own code already pulls back on a phone, like Harlech's Castle view, are left as they are.)
    code, k = re.subn(r"let\{end:(\w+),target:(\w+)\}=(\w+)\((\w+)\),(\w+)=\4\.fov\?\?39;",
                      r"let{end:\1,target:\2}=\3(\4),\5=\1.x!==\4.p[0]||\1.z!==\4.p[2]?\4.fov??39:__hwFov(\4.fov??39);",
                      code, count=1)
    n += k
    # Newer viewers (Harlech, 24 Nov 2026 evening) jump straight to a stop instead of flying there, and pull back or
    # widen some stops on phones themselves (cameraPose, landmarkFov). A jump must never be pulled back to the last
    # spot, so the land check is skipped for the jump itself; and a stop his code neither pulls back nor widens gets
    # the same wider phone view as above.
    code, k = re.subn(r"(let\{end:([\w$]+),target:([\w$]+)\}=[\w$]+\(([\w$]+)\),([\w$]+)=\4\.fov\?\?39,([\w$]+)=([^;]*?)\?([\w$]+)\(\5,([\w$]+)\.aspect\):\5;)"
                      r"(\9\.fov=\6,\9\.updateProjectionMatrix\(\),)",
                      r"\1\6===\5&&Math.abs(\2.x-\4.p[0])+Math.abs(\2.z-\4.p[2])<.01&&(\6=__hwFov(\5));\10__hwCam.on=!1,", code, count=1)
    n += 2 * k
    # Viewers of 25 Nov 2026 (Conwy, Strata Florida, Pentre Ifan) jump too, but set the view another way: a stop his code
    # leaves alone (not pulled back, not widened) gets the wider phone view through __hwStop.
    if not k:
        code, k = re.subn(r"(let\{end:(\w+),target:\w+\}=\w+\((\w+)\),(\w+)=\3\.fov\?\?\d+[^{}]*?)"
                          r"(\w+)\.fov=((?:(?!\.fov=)[^;])*?),\5\.updateProjectionMatrix\(\),\5\.position\.copy\(\2\)",
                          r"\1\5.fov=__hwStop(\6,\4,\2,\3),\5.updateProjectionMatrix(),\5.position.copy(\2)", code, count=1)
        n += 2 * k
    # Viewers of 28 Nov 2026 (Strata Florida, Cwmhir) work out the stop's view first (a wider one for some stops on a
    # phone) and then set it: a stop whose view his code left at its own fov gets the wider phone view too.
    if not k:
        code, k = re.subn(r"(let\{end:(\w+),target:\w+\}=\w+\((\w+)\),(\w+)=[^;]*?(\3\.fov\?\?\d+);(?:(?!\.fov=).){0,400}?)"
                          r"(\w+)\.fov=\4,\6\.updateProjectionMatrix\(\),\6\.position\.copy\(\2\)",
                          r"\1\6.fov=__hwStop(\4,\5,\2,\3),\6.updateProjectionMatrix(),\6.position.copy(\2)", code, count=1, flags=re.S)
        n += 2 * k
    # Viewers of 5 Dec 2026 (Strata Florida) set the stop's fov in a helper, i(w), then jump: same phone widening and
    # land-check switch-off, so the near-plane step below finds the jump too.
    if not k:
        code, k = re.subn(r"let\{end:(\w+),target:(\w+)\}=(\w+)\((\w+)\);(\w+)\(\4\),(\w+)\.position\.copy\(\1\)",
                          r"let{end:\1,target:\2}=\3(\4);\5(\4),\6.fov===(\4.fov??41)&&(\6.fov=__hwStop(\6.fov,\4.fov??41,\1,\4)),"
                          r"\6.updateProjectionMatrix(),__hwCam.on=!1,\6.position.copy(\1)", code, count=1)
        n += 2 * k
    # Viewers of 25 Dec 2026 (Cwmhir) set a stop's fov (and the near plane that goes with it) in a helper that also runs on
    # resize, after the jump: the wider phone view goes in the helper (not for the stops he pulls back himself on a phone),
    # and the land check is switched off just before the jump.
    code, k = re.subn(r"(function \w+\((\w+)\)\{let (\w+)=\2\.fov\?\?\d+,(\w+)=(\w+)\.aspect<\.9&&[^;]*;\5\.fov=\4\?[^;]*):\3;",
                      r'\1:\5.aspect<.9&&["abbey","west"].includes(\2.id)?\3:__hwFov(\3);', code, count=1)
    n += 2 * k
    if k:
        code, k = re.subn(r"(\w+=(\w+),)(\w+\.position\.copy\(\2\),\w+\.target\.copy\(\w+\),\w+\(\w+\),)",
                          r"\1__hwCam.on=!1,\3", code, count=1)
        n += k
    # Any jump to a stop must never be pulled back by the land check (Caerphilly sets the view by its title, 25 Nov 2026).
    code, k = re.subn(r"([\w$]+)\.updateProjectionMatrix\(\),(\1\.position\.copy\([\w$]+\),[\w$]+\.target\.copy\()",
                      r"\1.updateProjectionMatrix(),__hwCam.on=!1,\2", code)
    n += k
    # Viewers of 30 Nov 2026 (Harlech, Strata Florida, Conwy) change the camera's near plane with the distance to what it
    # looks at, but only in the next frame, and the keep-above-the-ground check uses the near plane: so a stop reached
    # from a far view (the opening view) landed metres higher than from a near one. Set the stop's own near plane first.
    m = (re.search(r"([\w$]+)\.clamp\((\w+)\.position\.distanceTo\(\w+\.target\)\*([.\d]+),([.\d]+),([.\d]+)\);Math\.abs\(\2\.near-", code)
         or re.search(r"([\w$]+)=[\w$]+\.position\.distanceTo\([\w$]+\.target\),[\w$]+=([\w$]+)\.clamp\(\1\*([.\d]+),([.\d]+),([.\d]+)\);"
                      r"Math\.abs\(\w+\.near-", code))
    if m:
        lib, f, lo, hi = (m.group(1) if "clamp(" + m.group(2) + ".position" in m.group(0) else m.group(2)), m.group(3), m.group(4), m.group(5)
        code, k = re.subn(r"([\w$]+)\.updateProjectionMatrix\(\),__hwCam\.on=!1,\1\.position\.copy\(([\w$]+)\),[\w$]+\.target\.copy\(([\w$]+)\)",
                          lambda q: f"{q.group(1)}.near={lib}.clamp({q.group(2)}.distanceTo({q.group(3)})*{f},{lo},{hi}),{q.group(0)}",
                          code, count=1)
        print("near plane set before each stop" if k else "warning: near plane found but not the stop jump")
    return ("self.__hwCam={on:!1,free:!1};self.__hwFov=f=>{let a=innerWidth/innerHeight;if(a>=1.25)return f;"
            "return Math.min(100,Math.max(f,Math.atan(Math.tan(f*Math.PI/360)*1.25/a)*360/Math.PI))};"
            "self.__hwStop=(f,v,e,s)=>f===v&&Math.abs(e.x-s.p[0])+Math.abs(e.z-s.p[2])<.01?__hwFov(v):f;" + code, n)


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
            with open(os.path.join(dest, f"{sid}.{i}.txt"), "w", encoding="ascii", newline=chr(10)) as fh:
                fh.write(p)
        return f'<script type="application/octet-stream" id="{sid}" data-parts="{len(parts)}"></script>'

    s = re.sub(r'(?s)<script type="application/octet-stream" id="([\w-]+)">(.*?)</script>', blob, s)
    # his own code: the last plain <script> in the page
    i = s.rfind("<script>")
    j = s.find("</script>", i)
    with open(os.path.join(dest, "app.js"), "w", encoding="utf-8", newline=chr(10)) as fh:
        code, k = fix_stops(s[i + 8:j])
        print(f"{rid}: the stop-button fix made {k} changes")
        if k < 3:
            print(f"warning: the stop-button fix matched only {k} places; check the stops by hand (SKILLS.md)")
        fh.write(code)
    s = s[:i] + LOADER.replace("__V__", V) + s[j + 9:]
    mb = round(sum(os.path.getsize(os.path.join(dest, f)) for f in os.listdir(dest)) / 1e6)
    s = gate(s, rid, mb)
    with open(os.path.join(dest, "index.html"), "w", encoding="utf-8", newline=chr(10)) as fh:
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


def cy_only(rid):
    """Refresh only the Welsh words of a viewer already on the site: python3 tools/add_recon.py --cy <id>."""
    p = os.path.join(ROOT, "src", "static", "recon", rid, "index.html")
    s = open(p, encoding="utf-8").read()
    mb = int(re.search(r"About (\d+) MB", s).group(1)) if re.search(r"About (\d+) MB", s) else 0
    s = gate(s, rid, mb)   # made first: opening for "w" before gate() ran emptied the file when gate() failed (3 Dec 2026)
    open(p, "w", encoding="utf-8", newline=chr(10)).write(s)
    print("Welsh words refreshed:", p)


if __name__ == "__main__":
    if sys.argv[1] == "--cy":
        cy_only(sys.argv[2])
    else:
        main(sys.argv[1], sys.argv[2])
