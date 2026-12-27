"""Picture credits on every page (copyright check, Ifan, 17 November 2026: "everything on the site is ok to be on the
site? im not going against copyright?").

Most pictures on the site are shared under Creative Commons licences that ask for the maker and the licence to be
named wherever the picture is shown. Page-top pictures and pictures in the text already carry their credit, but the
small pictures on cards and list rows (a person's face on a "related people" card, the home page tiles...) did not.
add() runs over every finished page and, for each picture from Wikimedia Commons whose credit is not already on that
page, adds it to a short "Picture credits" list at the foot of the page, just above the footer. page() makes
picture-credits.html, the full list of every picture kept on the site.

Where the credit comes from, best first:
  1. the site's own credit line for that picture (gallery, page tops, legends, then and now), checked against Commons;
  2. src/commons_credits.json, the author and licence Commons itself gives (tools/licence_check.py, run on GitHub);
  3. otherwise just a link to the picture's page on Commons, which names its author and licence.
"""
import hashlib
import html
import json
import os
import re
from urllib.parse import quote, unquote

_HERE = os.path.dirname(os.path.abspath(__file__))
COMMONS = "https://commons.wikimedia.org/wiki/File:"
_PD = "https://creativecommons.org/publicdomain/mark/1.0/"


def _n(f):
    return unquote(f or "").replace("_", " ").strip()


def _load():
    try:
        return json.load(open(os.path.join(_HERE, "commons_credits.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return {}


CC = {_n(k): v for k, v in _load().items()}
LOCAL = {}    # picture on the site ("photos/x", "gallery/y", "legends/z", "thennow/a-then") -> Commons file name
SITE = {}     # Commons file name -> (by, lic, licu, caption EN, caption CY) from the site's own credit lines
NOTE = {}     # pictures that are not from Commons: picture -> (credit EN, credit CY)


def setup():
    """Fill LOCAL and SITE from the picture lists. Called once by build.py."""
    import gallery_photos as GP
    import photos as PH
    import pictures as PX
    import art as A
    import thennow as TN
    for loc, (pid, _w, _h) in ((k, v) for k, v in json.load(open(os.path.join(_HERE, "photo_files.json"), encoding="utf-8")).items()):
        LOCAL["photos/" + pid] = _n(loc)
    for gid, v in GP.GALLERY.items():
        LOCAL["gallery/" + gid] = _n(v[0])
        SITE.setdefault(_n(v[0]), (v[1], v[2], v[3], v[4], v[5]))
    for key, v in A.LEGEND_PHOTOS.items():
        LOCAL["legends/" + key] = _n(v[0])
        SITE.setdefault(_n(v[0]), (v[1], v[2], v[3], v[4], v[5]))
    for p in TN.PAIRS:
        for side in ("then", "now"):
            t = p.get(side)
            if t:
                LOCAL[f"thennow/{p['id']}-{side}"] = _n(t[0])
                SITE.setdefault(_n(t[0]), (t[1], t[2], t[3], p["en"], p["cy"]))
    for f, v in PX.EXTRA.items():
        SITE.setdefault(_n(f), (v[0], v[1], v[2], v[3], v[4]))
    for d in (PH.PLACE_PHOTOS, PH.PERSON_PHOTOS):
        for v in d.values():
            if _n(v[0]) not in SITE:
                SITE[_n(v[0])] = (v[3] if len(v) > 3 else "", "", "", v[1], v[2])
    # the word strips of the home page are cut from gallery pictures (tools/make_marquee_pictures.py)
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location("mq", os.path.join(_HERE, "..", "tools", "make_marquee_pictures.py"))
        src = open(spec.origin, encoding="utf-8").read()
        for k, g in re.findall(r'"(\w+)": \("gallery/([\w-]+)\.webp"', src):
            if "gallery/" + g in LOCAL:
                LOCAL["mq/" + k] = LOCAL["gallery/" + g]
    except OSError:
        pass
    leys = ("Map: Ordnance Survey One-inch Popular Edition (1919–1926), courtesy of the National Library of Scotland, CC BY",
            "Map: Arolwg Ordnans, One-inch Popular Edition (1919–1926), drwy garedigrwydd Llyfrgell Genedlaethol yr Alban, CC BY")
    if os.path.isdir(os.path.join(_HERE, "static", "leys")):
        for f in os.listdir(os.path.join(_HERE, "static", "leys")):
            NOTE["leys/" + f.rsplit(".", 1)[0]] = leys


_IMG = re.compile(r'(?:src|srcset|data-src|data-full|href)="([^"]+)"|url\(["\']?([^"\')]+)')
_FILE = re.compile(r'commons\.wikimedia\.org/wiki/(?:File|Special:FilePath)[:/]([^"#?<\s]+)')


def _key(u):
    """The picture a src points at, as a LOCAL key, or None."""
    u = u.split("?")[0].split("#")[0]
    m = re.search(r'(?:^|/)(photos|gallery|legends|thennow|mq|leys|t)/([^/]+)\.(?:webp|jpg|jpeg|png)$', u)
    if not m:
        return None
    d, name = m.groups()
    if d == "t":   # a small card copy: t/photos-x.webp is photos/x-s.webp (src/thumbs.py)
        d, _, name = name.partition("-")
    name = re.sub(r"-s$", "", name)
    return f"{d}/{name}"


def credit(f):
    """(by, licence, licence link) for a Commons file: the site's own line where it names a licence, else Commons."""
    s, c = SITE.get(f), CC.get(f, {})
    by = (s[0] if s and s[0] else "") or c.get("by", "")
    lic, licu = (s[1], s[2]) if s and s[1] else (c.get("lic", ""), c.get("licu", ""))
    if s and s[0] and not s[1] and c.get("lic"):
        # an old credit with the licence written into it ("Romary, CC BY 2.5"): keep the name, take the licence from Commons
        by = re.sub(r",?\s*(CC[ -]?BY[^,]*|CC0|Public domain|OGL[^,]*)$", "", by).strip(" ,") or c.get("by", "")
        lic, licu = c.get("lic", ""), c.get("licu", "")
    if not licu and lic.lower().startswith("public domain"):
        licu = _PD
    by = re.sub(r"\s+", " ", by).strip()
    by = re.sub(r"^(.{3,}?)\s*\1$", r"\1", by)  # Commons sometimes gives the name twice ("Unknown authorUnknown author")
    if not by and "Wellcome" in f:
        by = "Wellcome Collection"
    if len(by) > 140:
        by = by[:137].rsplit(" ", 1)[0] + "…"
    return by, lic, licu


def _title(f, cy):
    s = SITE.get(f)
    if s and (s[4] if cy else s[3]):
        t = s[4] if cy else s[3]
    else:
        t = re.sub(r"\.(jpe?g|png|tiff?|gif|svg|webp)$", "", f, flags=re.I)
    return t if len(t) <= 110 else t[:107].rsplit(" ", 1)[0] + "…"


def line(f, cy=False):
    e = html.escape
    by, lic, licu = credit(f)
    if cy and lic.lower().startswith("public domain"):
        lic = "Parth cyhoeddus"
    lic_html = f'<a href="{e(licu)}" target="_blank" rel="noopener license">{e(lic)}</a>' if lic and licu else e(lic)
    bits = " · ".join(x for x in (e(by), lic_html) if x)
    return (f'<a href="{COMMONS}{quote(f.replace(" ", "_"), safe="")}" target="_blank" rel="noopener">{e(_title(f, cy))}</a>'
            + (f" — {bits}" if bits else ""))


CSS = (".pic-cr{padding-block:0 2.2rem!important}.pic-cr details{border-top:1px solid var(--line);padding-top:1.2rem}"
       ".pic-cr summary{cursor:pointer;font:500 .8rem/1.6 var(--f-mono);letter-spacing:.03em;color:var(--muted)}"
       ".pic-cr ul{margin:.8rem 0 0;padding-left:1.1rem;columns:22rem auto;column-gap:2rem}"
       ".pic-cr li{font-size:.8rem;line-height:1.5;color:var(--muted);margin:0 0 .35rem;break-inside:avoid}"
       ".pic-cr a{color:var(--ink)}.pic-cr p{font-size:.8rem;color:var(--muted);margin:.8rem 0 0}")


def _credited(f, body, have):
    """Is this picture's credit already on the page: its Commons link, and its maker and licence where the licence asks for them?"""
    if f not in have:
        return False
    by, lic, _u = credit(f)
    low = lic.lower()
    if not lic or low.startswith(("public domain", "cc0", "pdm", "no restrictions", "no known")):
        return True
    return (not by or html.escape(by[:24]) in body) and html.escape(lic) in body


def add(doc, cy=False):
    """Add the credits for the pictures on this page that are not credited on it yet, just above the footer."""
    at = doc.find('<footer class="site-foot"')
    if at < 0 or "pic-cr" in doc:
        return doc
    body = doc[:at]
    have = {_n(x) for x in _FILE.findall(body)}
    seen, listed, rows, notes = set(), set(), [], []
    for a, b in _IMG.findall(body):
        for part in (a or b).split(","):
            k = _key(part.strip().split(" ")[0])
            if not k or k in seen:
                continue
            seen.add(k)
            f = LOCAL.get(k)
            if f and f not in listed and not _credited(f, body, have):
                listed.add(f)
                rows.append(line(f, cy))
            elif not f and k in NOTE and NOTE[k] not in notes and "National Library of Scotland" not in body and "Llyfrgell Genedlaethol yr Alban" not in body:
                notes.append(NOTE[k])
    rows += [html.escape(n[1] if cy else n[0]) for n in notes]
    if not rows:
        return doc
    head = "Cydnabod y lluniau ar y dudalen hon" if cy else "Picture credits for this page"
    more = ('Gwnaed y lluniau gan y bobl a enwir, ac fe’u defnyddir dan y trwyddedau a ddangosir. '
            '<a href="cy/picture-credits.html" hreflang="cy">Gweld pob llun ar y wefan a’i gydnabyddiaeth</a>') if cy else (
           'Each picture belongs to the person named and is used under the licence shown. '
           '<a href="picture-credits.html">See every picture on the site, with its credit</a>')
    block = (f'<section class="tight pic-cr"><div class="wrap" data-nosnippet><details><summary>{head} ({len(rows)})</summary>'
             f'<ul>{"".join(f"<li>{r}</li>" for r in rows)}</ul><p>{more}</p></details></div></section>\n')
    i = doc.rfind("</main>", 0, at)
    i = i if i >= 0 else at
    return doc[:i] + block + doc[i:]


def all_files():
    return sorted(set(LOCAL.values()), key=lambda f: (_title(f, False).casefold(), f.casefold(), f))   # file name breaks ties: same order on every machine (audit 21 Dec 2026)


def _pid(f):
    """A steady anchor for one picture's line on its letter page (review list 9, no. 229): the same file, the same id."""
    return "pc-i" + hashlib.md5(f.encode("utf-8")).hexdigest()[:10]


def _index(files, letter_of):
    """(review list 9, no. 229) picture-credits-index.json, the light index the finder searches across every letter:
    [title EN, title CY or "", maker, letter page slug, anchor, file name or ""] per picture."""
    rows = []
    for f in files:
        ten, tcy = _title(f, False), _title(f, True)
        stem = re.sub(r"\.(jpe?g|png|tiff?|gif|svg|webp)$", "", f, flags=re.I)
        rows.append([ten, tcy if tcy != ten else "", credit(f)[0], letter_of(f), _pid(f), f if stem != ten else ""])
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"))


def pages(g):
    """picture-credits.html (who made the pictures, the licences, and a letter for each part of the list) and
    picture-credits-<letter>.html, the pictures under that letter (site review, 4 Dec 2026, item 14: the one list was 1 MB)."""
    bi, hero, section, page = g["bi"], g["hero"], g["section"], g["page"]
    files = all_files()
    groups = {}
    for f in files:
        k = _title(f, False)[:1].upper()
        groups.setdefault(k if "A" <= k <= "Z" else "#", []).append(f)
    keys = sorted(groups, key=lambda k: (k == "#", k))
    slug = lambda k: "other" if k == "#" else k.lower()
    name = lambda k: f"picture-credits-{slug(k)}.html"
    jump = lambda here=None: ('<nav class="pc-jump" aria-label="Jump to a letter‖Neidio at lythyren">'
                              + "".join(f'<a href="{name(k)}"{" aria-current=page" if k == here else ""}>{k}</a>' for k in keys) + "</nav>")
    # (review list 9, no. 229) the finder searches this letter at once, and every letter through the light index
    find = (f'<div class="pc-find" id="pc-find" hidden><label for="pc-q">{bi("Find a picture, page subject or maker (this letter first, then every letter)", "Chwilio am lun, pwnc neu wneuthurwr (y llythyren hon yn gyntaf, yna pob llythyren)")}</label>'
            f'<input type="search" id="pc-q" autocomplete="off" placeholder="e.g. Harlech, Geograph‖e.e. Harlech, Geograph">'
            '<p class="pc-n" id="pc-n" role="status" aria-live="polite"></p>'
            f'<div id="pc-all" hidden><p class="pc-n">{bi("Under other letters:", "Dan lythrennau eraill:")}</p><ul class="pc-list" id="pc-all-l"></ul></div></div>')
    js = ('<script>(function(){var b=document.getElementById("pc-find"),q=document.getElementById("pc-q"),n=document.getElementById("pc-n");if(!b)return;b.hidden=false;'
          'var li=[].slice.call(document.querySelectorAll(".pc-g li")),t=0,cy=function(){return document.documentElement.classList.contains("cy")};'
          'li.forEach(function(x){x._t=x.textContent.toLowerCase()+" "+(x.getAttribute("data-s")||"")});'
          'function go(){var v=q.value.trim().toLowerCase(),c=0;li.forEach(function(x){var ok=!v||x._t.indexOf(v)>=0;x.hidden=!ok;if(ok)c++});'
          'n.textContent=v?(cy()?c+" llun yn cyfateb":c+(c===1?" picture matches":" pictures match")):""}'
          # (review list 9, no. 229) every letter: picture-credits-index.json, fetched once on the first search of 3+ letters
          'var all=document.getElementById("pc-all"),al=document.getElementById("pc-all-l"),ix=null,asked=0,hrefs={},here="";'
          # the letter pages' own addresses, from the jump bar (already made right for this language and server)
          '[].forEach.call(document.querySelectorAll(".pc-jump a"),function(a){var k=a.textContent.trim(),sl=k==="#"?"other":k.toLowerCase();hrefs[sl]=a.getAttribute("href");if(a.hasAttribute("aria-current"))here=sl});'
          'function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",\'"\':"&quot;"}[c]})}'
          'function wide(v){if(v.length<3){all.hidden=true;return}if(!ix){if(!asked){asked=1;fetch("picture-credits-index.json").then(function(r){return r.json()}).then(function(j){ix=j;wide(q.value.trim().toLowerCase())}).catch(function(){})}return}'
          'var c=cy(),out=[];for(var i=0;i<ix.length&&out.length<30;i++){var r=ix[i],pg=hrefs[r[3]]||("picture-credits-"+r[3]+".html");if(r[3]===here)continue;'
          'if((r[0]+" "+r[1]+" "+r[2]+" "+r[5]).toLowerCase().indexOf(v)>=0)out.push(\'<li><a href="\'+pg+"#"+r[4]+\'">\'+esc(c&&r[1]?r[1]:r[0])+"</a>"+(r[2]?" — "+esc(r[2]):"")+" ("+r[3].toUpperCase()+")</li>")}'
          'al.innerHTML=out.join("");all.hidden=!out.length}'
          'q.addEventListener("input",function(){clearTimeout(t);t=setTimeout(function(){go();wide(q.value.trim().toLowerCase())},150)})})()</script>')
    intro = bi(f"All {len(files):,} pictures kept on this site, with the person or collection that made each one and the licence it is shared under. "
               "Almost all come from Wikimedia Commons; each title links to the picture’s page there. The words of this site are shared under CC BY-NC 4.0 (see the foot of any page); "
               "these pictures keep their own licences, so if you reuse one, credit it as shown here. Anything wrong? Email hello@historyofwales.cymru and it will be put right or taken down straight away.",
               f"Pob un o’r {len(files):,} llun a gedwir ar y wefan hon, gyda’r person neu’r casgliad a’i gwnaeth a’r drwydded y’i rhennir dani. "
               "Daw bron pob un o Wikimedia Commons; mae pob teitl yn mynd at dudalen y llun yno. Rhennir geiriau’r wefan dan CC BY-NC 4.0 (gweler troed unrhyw dudalen); "
               "mae’r lluniau hyn yn cadw eu trwyddedau eu hunain, felly os ailddefnyddiwch un, cydnabyddwch ef fel y dangosir yma. Rhywbeth o’i le? E-bostiwch hello@historyofwales.cymru a chaiff ei gywiro neu ei dynnu i lawr ar unwaith.",
               "p")
    other = bi("Other things made by others: fonts Figtree, Gloock and JetBrains Mono (SIL Open Font Licence); three.js (MIT); the dragon of the flag (flag-icons, MIT); "
               "3D court surfaces and the castle stone from Poly Haven (CC0); soft shadows N8AO (CC0); the fire sound, “Fireplace” by inchadney on Freesound (CC0); "
               "people’s bodies in the 3D work from MakeHuman (CC0); old Ordnance Survey maps courtesy of the National Library of Scotland (CC BY); "
               "Cadw’s scheduled monuments under the Open Government Licence v3.0; mountain heights from Mapzen Terrain Tiles (SRTM, EU-DEM and other open data); "
               "Welsh voice clips from Lingua Libre speakers (CC BY-SA) and Bangor University’s Welsh voice (CC BY); read-aloud audio made with Microsoft Azure voices.",
               "Pethau eraill a wnaed gan eraill: ffontiau Figtree, Gloock a JetBrains Mono (SIL Open Font Licence); three.js (MIT); draig y faner (flag-icons, MIT); "
               "arwynebau’r llysoedd 3D a cherrig y castell o Poly Haven (CC0); cysgodion meddal N8AO (CC0); sŵn y tân, “Fireplace” gan inchadney ar Freesound (CC0); "
               "cyrff pobl yn y gwaith 3D o MakeHuman (CC0); hen fapiau’r Arolwg Ordnans drwy garedigrwydd Llyfrgell Genedlaethol yr Alban (CC BY); "
               "henebion cofrestredig Cadw dan y Drwydded Llywodraeth Agored v3.0; uchder y mynyddoedd o Mapzen Terrain Tiles (SRTM, EU-DEM a data agored eraill); "
               "clipiau llais Cymraeg gan siaradwyr Lingua Libre (CC BY-SA) a llais Cymraeg Prifysgol Bangor (CC BY); sain darllen yn uchel a wnaed â lleisiau Microsoft Azure.",
               "p")
    css = (f"<style>{CSS}.pc-list{{margin:0;padding-left:1.2rem;columns:24rem auto;column-gap:2.4rem}}"
           ".pc-list li{font-size:.85rem;line-height:1.5;margin:0 0 .45rem;break-inside:avoid;color:var(--muted)}.pc-list a{color:var(--ink)}"
           ".pc-find{margin:1.4rem 0 .6rem;display:grid;gap:.4rem;max-width:32rem}.pc-find label{font-weight:700}"
           ".pc-find input{font:inherit;padding:.6rem .8rem;border:1px solid var(--line);border-radius:10px;background:var(--night);color:var(--ink)}"
           ".pc-n{margin:0;color:var(--muted);font-size:.9rem}.pc-n:empty{display:none}"
           ".pc-jump{display:flex;flex-wrap:wrap;gap:.35rem;margin:.8rem 0 1.2rem}.pc-jump a{display:inline-grid;place-items:center;min-width:2.2rem;height:2.2rem;"
           "border:1px solid var(--line);border-radius:8px;text-decoration:none;color:var(--ink);font-weight:700}.pc-jump a[aria-current]{background:var(--ink);color:var(--night);border-color:var(--ink)}"
           ".pc-g h2{font-size:1.3rem;margin:1.6rem 0 .6rem;scroll-margin-top:5rem}"
           ".pc-letters{list-style:none;margin:1rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,12rem),1fr));gap:.6rem}"
           ".pc-letters a{display:block;border:1px solid var(--edge);border-left:4px solid var(--dragon,#e2453d);border-radius:10px;padding:.6rem .8rem;text-decoration:none;color:var(--ink)}"
           ".pc-letters b{font-size:1.2rem;margin-right:.5rem}.pc-letters span{color:var(--muted);font-size:.9rem}</style>")
    out = {}
    # (review list 9, no. 229) the light index for the finder, written beside the pages (build.py cleared _site before this)
    letter_of = {f: slug(k) for k, fs in groups.items() for f in fs}
    site = os.path.join(g["ROOT"], "_site")
    os.makedirs(site, exist_ok=True)
    with open(os.path.join(site, "picture-credits-index.json"), "w", encoding="utf-8") as fh:
        fh.write(_index(files, letter_of.get))
    desc = "Every picture on History of Wales, with the person who made it and the licence it is shared under."
    letters = "".join(f'<li><a href="{name(k)}"><b>{k}</b><span>{bi(f"{len(groups[k]):,} pictures", f"{len(groups[k]):,} llun")}</span></a></li>' for k in keys)
    main = (hero("modern", f'<a href="index.html">History of Wales</a> / <a href="about.html">{bi("About", "Amdani")}</a>', "", "About this site", "Am y wefan hon",
                 "Picture credits", "Cydnabod y lluniau")
            + section(f'{css}<div class="ab-text">{intro}{other}</div><h2>{bi("The pictures, by first letter", "Y lluniau, fesul llythyren gyntaf")}</h2><ul class="pc-letters">{letters}</ul>'))
    out["picture-credits.html"] = page("picture-credits.html", "Picture credits", desc, main, era="modern")
    for i, k in enumerate(keys):
        rows = (f'<section class="pc-g" id="pc-{slug(k)}" aria-labelledby="pc-{slug(k)}-h"><h2 id="pc-{slug(k)}-h">{k}</h2><ul class="pc-list">'
                # the file's own name rides along for the finder, so a Geograph number or file name finds it too (review list 6, no. 109)
                + "".join(f'<li id="{_pid(f)}" data-s="{html.escape(f.lower())}"><span class="l-en" lang="en">{line(f)}</span><span class="l-cy" lang="cy">{line(f, True)}</span></li>' for f in groups[k])
                + "</ul></section>")
        lab = "another character" if k == "#" else k
        pager = ('<div class="pager">' + (f'<a class="btn" href="{name(keys[i - 1])}">← {keys[i - 1]}</a>' if i else "")
                 + f'<a class="btn" href="picture-credits.html">{bi("All picture credits", "Pob cydnabyddiaeth llun")}</a>'
                 + (f'<a class="btn" href="{name(keys[i + 1])}">{keys[i + 1]} →</a>' if i + 1 < len(keys) else "") + "</div>")
        main = (hero("modern", f'<a href="index.html">History of Wales</a> / <a href="picture-credits.html">{bi("Picture credits", "Cydnabod y lluniau")}</a>', "", "Picture credits", "Cydnabod y lluniau",
                     f"Pictures Under {k}" if k != "#" else "Other Pictures", f"Lluniau dan {k}" if k != "#" else "Lluniau eraill")
                + section(f'{css}<p>{bi(f"The {len(groups[k]):,} pictures on this site whose title starts with {lab}, each with its maker and licence.", f"Y {len(groups[k]):,} llun ar y wefan hon y mae eu teitl yn dechrau gyda {'nod arall' if k == '#' else k}, pob un gyda’i wneuthurwr a’i drwydded.")}</p>'
                          f'{jump(k)}{find}{rows}{pager}{js}'))
        out[name(k)] = page(name(k), f"Picture credits: {lab}", f"The pictures on History of Wales under {lab}, with the person who made each one and its licence.", main, era="modern")
    return out

