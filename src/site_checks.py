"""Small checks before publishing, from the outside site checks of 26 and 27 Nov 2026 (build.py runs them).

stop():  problems that must never go live (build.py stops):
  - a date already past in the daily challenge whose puzzle changed (src/daily_schedule.json is only ever added to);
  - a Welsh page whose share text ("Darllenwch fwy") points at an English page;
  - scripted scrolling that ignores the reduced-motion setting (behavior: "smooth" written straight in);
  - the weekly quiz's opening card with a fixed number of anniversary questions;
  - the offline helper (sw.js) storing copies without event.waitUntil;
  - a share or copy whose failure is swallowed with no message;
  - a library part that promises the English beside the Welsh but has no English column (twelfth check, 27 Nov 2026);
  - a library book or part missing from search.json (search_missing(), twelfth check);
  - a picture (<img>/<source>) that loads from Wikimedia instead of the site's own copy (site check, 7 Dec 2026);
  - a new search title over 65 characters or description under 50 (seo_lengths(); older ones in src/seo_lengths_known.txt).
warn():  worth a look, printed only: pages whose recording has a different number of sections from the page.
"""
import datetime, json, os, re, subprocess, urllib.parse

WIKIMEDIA_IMG = re.compile(r'<(?:img|source)\b[^>]*?\b(?:src|srcset)="(?:https?:)?//(?:upload|commons)\.wikimedia\.org/(?:wiki/Special:FilePath/|wikipedia/commons/(?:thumb/)?[0-9a-f]/[0-9a-f]{2}/)([^"?/\s]+)')

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(HERE, "static")
JS = ["weekly.js", "play.js", "search.js", "site.js", "visitplan.js", "gallery.js", "castles.js"]


def _daily_changed(today):
    """A day already played keeps its puzzle: both the event booked for it and the puzzle as published (src/dailyfix.py)."""
    bad, t = [], today.isoformat()
    for f, what in (("daily_schedule.json", "event"), ("daily_published.json", "published puzzle")):
        try:
            old = subprocess.run(["git", "show", "HEAD:src/" + f], cwd=HERE, capture_output=True, text=True, timeout=30, encoding="utf-8").stdout
            old = json.loads(old or "{}")
        except Exception:   # noqa: BLE001  no git or no earlier copy: nothing to compare
            continue
        try:
            now = json.load(open(os.path.join(HERE, f), encoding="utf-8"))
        except (OSError, ValueError):
            now = {}
        bad += [f"daily challenge for {k}: its {what} changed (src/{f})" for k, v in old.items() if k <= t and now.get(k) != v]
    return bad


SHARE_CY = re.compile(r"Darllenwch fwy[^<\"]{0,12}https://historyofwales\.cymru/(?!cy/)[^\s\"<]*")


TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESC_RE = re.compile(r'<meta name="description" content="([^"]*)"')


def seo_lengths(pages, limit_title=65, min_desc=50):
    import html as H
    known_path = os.path.join(HERE, "seo_lengths_known.txt")
    known = {l.split("\t")[0].strip() for l in open(known_path, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(known_path) else set()
    bad, found = [], []
    for name, page in pages.items():
        if not (isinstance(page, str) and name.endswith(".html") and "<main" in page) or 'content="noindex' in page[:6000]:
            continue
        head = page[:page.find("</head>")] if "</head>" in page else page[:8000]
        t, d = TITLE_RE.search(head), DESC_RE.search(head)
        t = H.unescape(t.group(1)).strip() if t else ""
        d = H.unescape(d.group(1)).strip() if d else None
        if len(t) > limit_title:
            found.append(f"{name}#title\t{len(t)}\t{t}")
        if d is not None and len(d) < min_desc:
            found.append(f"{name}#desc\t{len(d)}\t{d}")
        if d is not None and len(d) > 160:   # over 160 once decoded (audit, 14 Dec 2026)
            found.append(f"{name}#desclong\t{len(d)}\t{d}")
    open(os.path.join(os.path.dirname(HERE), "tools", "seo_lengths_found.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(sorted(found)) + "\n")
    for f in found:
        key = f.split("\t")[0]
        if key not in known:
            n, what = f.split("\t")[1], ("title over 65 characters" if key.endswith("#title") else "description over 160 characters" if key.endswith("#desclong") else "description under 50 characters")
            bad.append(f"{key.split('#')[0]}: search {what} ({n}): {f.split(chr(9))[2][:90]}")
    return bad


def stop(pages, today=None):
    bad = _daily_changed(today or datetime.date.today())
    for name, html in pages.items():
        if isinstance(html, str) and name.endswith(".html") and re.search(r"behavior:\s*[\"']smooth[\"']", html):
            bad.append(f"{name}: scrolls with behavior \"smooth\" without checking reduced motion")
        if isinstance(html, str) and name.startswith("cy/") and name.endswith(".html"):
            for m in SHARE_CY.finditer(html):
                bad.append(f"{name}: Welsh share text points at an English page ({m.group(0)[:80]})")
        if isinstance(html, str) and name.startswith("library-") and 'class="lib-col cym"' in html and 'class="lib-col eng"' not in html:
            head = html[:html.find("</h1>") + 600] if "</h1>" in html else html[:4000]
            if re.search(r"beside the English|wrth ochr y Saesneg", head):
                bad.append(f"{name}: promises the English beside the Welsh, but no English is given")
    # no picture loads from Wikimedia (site check, 7 Dec 2026: 12 pictures on 134 pages, the home page among them). Each one
    # is kept on the site by tools/fetch_photos.py; the names still wanted are saved in tools/photos_wanted.txt for it.
    wm, wm_pages = set(), {}
    for name, html in pages.items():
        if isinstance(html, str) and name.endswith(".html"):
            for m in WIKIMEDIA_IMG.finditer(html):
                f = urllib.parse.unquote(m.group(1)).replace("_", " ")
                wm.add(f); wm_pages.setdefault(f, name)
    if wm:
        open(os.path.join(os.path.dirname(HERE), "tools", "photos_wanted.txt"), "w", encoding="utf-8", newline="\n").write("\n".join(sorted(wm)) + "\n")
        for f in sorted(wm) if os.environ.get("FETCHING_PHOTOS") != "1" else ():  # a photos job is fetching them right now
            bad.append(f"{wm_pages[f]}: picture loads from Wikimedia ({f}); run python3 tools/fetch_photos.py to keep it on the site")
    # search titles at most 65 characters and descriptions at least 50 (site check, 7 Dec 2026; Ifan: "so these can't creep
    # back"). Pages already over are listed in src/seo_lengths_known.txt until they are mended; any new one stops the build.
    bad += seo_lengths(pages)
    # every real page ships its footer and its scripts (27 Nov 2026: a comment in app_page swallowed them, and the
    # timeline, quiz, People list and map went live with dead search boxes and buttons)
    for name, html in pages.items():
        if isinstance(html, str) and name.endswith(".html") and "<main" in html:
            if "site.js?v=" not in html or "search.js?v=" not in html:
                bad.append(f"{name}: no site.js / search.js, so its menu, search and buttons would not work")
            elif "</footer>" not in html:
                bad.append(f"{name}: no footer")
    # a picture's own width cap must still fit a phone screen (27 Nov 2026: 98 pages ran off the side at 375 px)
    for name, html in pages.items():
        if isinstance(html, str) and name.endswith(".html"):
            m = re.search(r'<img[^>]*style="[^"]*(?<![\w-])max-width:\s*\d+px', html)
            if m:
                bad.append(f"{name}: a picture has max-width in px without a 100% cap, so it can run off a phone screen")
    for name in ("timeline.html", "quiz.html", "people.html", "map.html"):
        for k in (name, "cy/" + name):
            h = pages.get(k)
            if isinstance(h, str) and "app.js?v=" not in h and "var DATA = " not in h:
                bad.append(f"{k}: the timeline/quiz/people/map script (app.js) is missing")
    bad += library_scans()
    t = pages.get("today.html")
    if isinstance(t, str) and today:   # today's picture never calls another day "on this day" (twelfth site check, 27 Nov 2026)
        m = re.search(r"On this day in Welsh history, (\d+) ([A-Z][a-z]+)", t)
        if m and (int(m.group(1)), m.group(2)) != (today.day, today.strftime("%B")):
            bad.append(f"today.html: says 'On this day' for {m.group(1)} {m.group(2)}, but today is {today.day} {today.strftime('%B')}")
    for f in JS:
        p = os.path.join(STATIC, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        if re.search(r"behavior:\s*[\"']smooth[\"']", s):
            bad.append(f"{f}: scrolls with behavior \"smooth\" without checking reduced motion")
        if re.search(r"navigator\.(?:share|clipboard\.writeText)\([^;]*\)\s*\.catch\(function \(\) \{\}\)", s):
            bad.append(f"{f}: a share or copy failure is swallowed with no message")
        if re.search(r"writeText\([^)]*\)\.then\([^,()]+, function \(\) \{\}\)", s):
            bad.append(f"{f}: a copy failure is swallowed with no message")
    bad += review_dec4(pages)
    w = open(os.path.join(STATIC, "weekly.js"), encoding="utf-8").read()
    if "<li><b>3</b>" in w:
        bad.append("weekly.js: the number of anniversary questions is written in, not counted from the quiz")
    sw = open(os.path.join(STATIC, "sw.js"), encoding="utf-8").read()
    for line in sw.splitlines():
        if re.search(r"\bkeep(?:Page)?\(req, res\)", line) and "function keep" not in line and "waitUntil" not in line:
            bad.append("sw.js: a copy is stored without event.waitUntil: " + line.strip()[:80])
    return bad


def review_dec4(pages):
    """Checks from the site review of 4 Dec 2026, so its problems cannot come back."""
    bad = []
    app = open(os.path.join(HERE, "app.js"), encoding="utf-8").read()
    for f, txt in (("play.js", open(os.path.join(STATIC, "play.js"), encoding="utf-8").read()), ("app.js", app),
                   ("weekly.js", open(os.path.join(STATIC, "weekly.js"), encoding="utf-8").read())):
        if 'timeZone: "Europe/London"' not in txt:
            bad.append(f"{f}: the daily challenge / weekly quiz no longer uses the UK date (ukYMD)")
    if "D.DAY" not in app:
        bad.append("app.js: the home page daily card no longer reads the game's fixed puzzles (DATA.DAY), so it can show a different event")
    for name, html in pages.items():
        if not (isinstance(html, str) and name.startswith("cy/") and name.endswith(".html")):
            continue
        og = re.search(r'<meta property="og:image:alt" content="([^"]*)">', html)
        tw = re.search(r'<meta name="twitter:image:alt" content="([^"]*)">', html)
        if og and tw and og.group(1) != tw.group(1):
            bad.append(f"{name}: the Welsh page's twitter:image:alt is not its Welsh title")
    nf = pages.get("cy/404.html")
    if not (isinstance(nf, str) and '<html lang="cy"' in nf[:300]):
        bad.append("cy/404.html: missing, or not lang=\"cy\" in the page itself")
    return bad


def library_scans():
    """New Library scans are mended before they go live (27 Nov 2026): the slips tools/library/mend_garbles.py mends by
    itself ("IVI" for M, "6" for w in the Myvyrian and Red Book) stop the build until it has been run."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mend_garbles", os.path.join(os.path.dirname(HERE), "tools", "library", "mend_garbles.py"))
    MG = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(MG)
    out = []
    for f in sorted(os.listdir(os.path.join(HERE, "library_texts"))):
        if not f.endswith(".json"):
            continue
        MG.CUR[0] = f
        b = json.load(open(os.path.join(HERE, "library_texts", f), encoding="utf-8"))
        log = []
        for ch in b.get("chapters", []) if isinstance(b, dict) else []:
            for p in (ch.get("welsh") or []):
                if isinstance(p, str):
                    MG.mend_six(MG.mend_m(p, log), log)
        if log:
            out.append(f"library {f}: {len(log)} scan slips ({'; '.join(log[:3])}): run python3 tools/library/mend_garbles.py")
    return out


MARKS = re.compile(r'data-marks="([^"]*)"')


def warn(pages):
    """English and Welsh pages whose recording has a different number of sections from the page's headings."""
    out = []
    for name, html in pages.items():
        if not isinstance(html, str) or "data-marks=" not in html:
            continue
        m = MARKS.search(html)
        marks = len([x for x in m.group(1).split(",") if x]) if m else 0
        i = html.find('class="prose')
        heads = len([x for x in re.findall(r"<h2[^>]*\bid=\"([^\"]+)\"", html[i:]) if x != "refs-h"]) if i >= 0 else 0
        if marks and heads != marks:
            out.append(f"{name} ({heads} sections, {marks} in the recording)")
    return out


def search_missing(pages, urls):
    """Library books and parts with no entry in search.json (twelfth site check, 27 Nov 2026: none of the twelve new
    Myvyrian parts could be found)."""
    return [f"{n}: not in search.json" for n in pages if n.startswith("library-") and n.endswith(".html") and n not in urls]


# ---------- a changed script never keeps its old ?v= (second 30 Nov 2026 review, item 2) ----------
# The offline helper (src/static/sw.js) serves a file with ?v= from its cache with no network check, so a script whose
# contents change while its ?v= stays the same reaches returning visitors only when their cache is cleared. Most scripts
# carry a fingerprint made from their own text by the build (ten hex characters), which can never go stale. A hand-set
# number (none today; avoid them) has its contents recorded in src/script_versions.json, and the build stops if one changes
# without its number being raised (then raise the number in the code and run with RECORD_SCRIPT_VERSIONS=1 to record it).
SCRIPT_V = re.compile(r'src="/?((?:[\w-]+/)*[\w.-]+\.js)\?v=([\w.@-]+)"')


def _prints(built, source):
    """Every fingerprint the build may give a script: of its source (before src/jsmin.py makes it smaller) or of the built
    file, with Windows or Linux line ends."""
    import hashlib
    got = set()
    for p in (built, source):
        if os.path.isfile(p):
            raw = open(p, "rb").read()
            lf = raw.replace(b"\r\n", b"\n")
            got |= {hashlib.md5(x).hexdigest() for x in (raw, lf, lf.replace(b"\n", b"\r\n"))}
    return got


_JS_V = re.compile(r"\.js\?v=([0-9a-f]{10})(?![\w.@-])")   # the name is read backwards from here: much faster than a pattern for it
_JS_NAME = re.compile(r"[\w./-]*$")


def restamp(out):
    """The ?v= of the scripts the build makes itself (data.js, app.js, welsh.js...) worked out from the finished file.
    They used to be stamped before the last wording rules and the shrinking ran, so a change made there kept the old
    address and returning visitors kept the old script (Ifan's list, 23 Dec 2026)."""
    import hashlib
    made, n = {}, 0

    def stamp(p):
        if p not in made:
            full = os.path.join(out, p)
            if not os.path.isfile(full) or os.path.isfile(os.path.join(STATIC, p)):
                made[p] = None   # the site's own source scripts keep the fingerprint of their source
            else:
                with open(full, encoding="utf-8", newline="") as fh:
                    raw = fh.read()
                new = fix(raw)   # a script that names another one (data-home.js names data-home-more.js)
                if new != raw:
                    with open(full, "w", encoding="utf-8", newline="") as fh:
                        fh.write(new)
                made[p] = hashlib.md5(new.encode("utf-8").replace(b"\r\n", b"\n")).hexdigest()[:10]
        return made[p]

    def fix(text):
        parts, at = [], 0
        for m in _JS_V.finditer(text):
            v = stamp(_JS_NAME.search(text[max(0, m.start() - 80):m.start()]).group(0).lstrip("/") + ".js")
            if v and v != m.group(1):
                parts += [text[at:m.start(1)], v]
                at = m.end(1)
        return "".join(parts) + text[at:] if parts else text

    for root, _dirs, files in os.walk(out):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            with open(p, encoding="utf-8", newline="") as fh:
                old = fh.read()
            new = fix(old)
            if new != old:
                n += 1
                with open(p, "w", encoding="utf-8", newline="") as fh:
                    fh.write(new)
    print(f"Script addresses: {sum(bool(x) for x in made.values())} made scripts stamped from their finished text, on {n} pages")


def cache_urls(out):
    import hashlib
    import json
    rec_path = os.path.join(HERE, "script_versions.json")
    rec = json.load(open(rec_path, encoding="utf-8")) if os.path.exists(rec_path) else {}
    seen, bad, prints, gone = {}, [], {}, {}
    for root, _dirs, files in os.walk(out):
        for f in files:
            if not f.endswith(".html"):
                continue
            with open(os.path.join(root, f), encoding="utf-8", errors="ignore") as fh:
                html = fh.read()
            for path, v in SCRIPT_V.findall(html):
                if (path, v) in seen:
                    continue
                full = os.path.join(out, path) if os.path.exists(os.path.join(out, path)) else os.path.join(root, path)
                if not os.path.exists(full):
                    gone.setdefault(path, os.path.relpath(os.path.join(root, f), out))
                    continue
                prints[(path, v)] = _prints(full, os.path.join(STATIC, path))
                seen[(path, v)] = hashlib.md5(open(full, "rb").read().replace(b"\r\n", b"\n")).hexdigest()   # the same on Windows (CRLF) and Linux
    record = os.environ.get("RECORD_SCRIPT_VERSIONS") == "1"
    for (path, v), h in sorted(seen.items()):
        if any(p.startswith(v) for p in prints[(path, v)]):
            continue   # a fingerprint, made from the script's own text by the build (_fp, _static_fp in build.py): it changes with it
        if re.fullmatch(r"[0-9a-f]{10}", v):
            bad.append(f"{path}?v={v}: looks like a fingerprint but is not this script's (Ifan's list, 23 Dec 2026)")
            continue
        key = f"{path}?v={v}"
        if record:
            rec[key] = h
        elif rec.get(key) != h:
            bad.append(f"{key}: " + ("its contents changed but its ?v= did not; raise the number (or use a fingerprint)" if key in rec
                                    else "a hand-set ?v= that is not recorded; use a fingerprint, or record it with RECORD_SCRIPT_VERSIONS=1"))
    bad += [f"{p}: this script is not on the site (used on {f})" for p, f in sorted(gone.items())]
    if record:
        with open(rec_path, "w", encoding="utf-8") as fh:
            json.dump(dict(sorted(rec.items())), fh, indent=1)
        print(f"Recorded {len(rec)} hand-set script versions in src/script_versions.json")
    if bad:
        raise SystemExit(f"Scripts whose cache address did not change with them ({len(bad)}): " + "; ".join(bad[:10]))
