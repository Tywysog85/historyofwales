"""Small checks before publishing, from the outside site checks of 26 and 27 Nov 2026 (build.py runs them).

stop():  problems that must never go live (build.py stops):
  - a date already past in the daily challenge whose puzzle changed (src/daily_schedule.json is only ever added to);
  - a Welsh page whose share text ("Darllenwch fwy") points at an English page;
  - scripted scrolling that ignores the reduced-motion setting (behavior: "smooth" written straight in);
  - the weekly quiz's opening card with a fixed number of anniversary questions;
  - the offline helper (sw.js) storing copies without event.waitUntil;
  - a share or copy whose failure is swallowed with no message.
warn():  worth a look, printed only: pages whose recording has a different number of sections from the page.
"""
import datetime, json, os, re, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
STATIC = os.path.join(HERE, "static")
JS = ["weekly.js", "play.js", "listen.js", "search.js", "site.js", "visitplan.js", "gallery.js", "castles.js"]


def _daily_changed(today):
    path = os.path.join(HERE, "daily_schedule.json")
    try:
        now = json.load(open(path, encoding="utf-8"))
        old = json.loads(subprocess.run(["git", "show", "HEAD:src/daily_schedule.json"], cwd=HERE, capture_output=True, text=True, timeout=30, encoding="utf-8").stdout or "{}")
    except Exception:   # noqa: BLE001  no git or no earlier copy: nothing to compare
        return []
    now = now.get("days", now) if isinstance(now, dict) else now
    old = old.get("days", old) if isinstance(old, dict) else old
    if not isinstance(now, dict) or not isinstance(old, dict):
        return []
    t = today.isoformat()
    return [f"daily challenge for {k} changed" for k, v in old.items() if k <= t and now.get(k) != v]


SHARE_CY = re.compile(r"Darllenwch fwy[^<\"]{0,12}https://historyofwales\.cymru/(?!cy/)[^\s\"<]*")


def stop(pages, today=None):
    bad = _daily_changed(today or datetime.date.today())
    for name, html in pages.items():
        if isinstance(html, str) and name.endswith(".html") and re.search(r"behavior:\s*[\"']smooth[\"']", html):
            bad.append(f"{name}: scrolls with behavior \"smooth\" without checking reduced motion")
        if isinstance(html, str) and name.startswith("cy/") and name.endswith(".html"):
            for m in SHARE_CY.finditer(html):
                bad.append(f"{name}: Welsh share text points at an English page ({m.group(0)[:80]})")
    for f in JS:
        p = os.path.join(STATIC, f)
        if not os.path.exists(p):
            continue
        s = open(p, encoding="utf-8").read()
        if re.search(r"behavior:\s*[\"']smooth[\"']", s):
            bad.append(f"{f}: scrolls with behavior \"smooth\" without checking reduced motion")
        if re.search(r"navigator\.(?:share|clipboard\.writeText)\([^;]*\)\s*\.catch\(function \(\) \{\}\)", s):
            bad.append(f"{f}: a share or copy failure is swallowed with no message")
    w = open(os.path.join(STATIC, "weekly.js"), encoding="utf-8").read()
    if "<li><b>3</b>" in w:
        bad.append("weekly.js: the number of anniversary questions is written in, not counted from the quiz")
    sw = open(os.path.join(STATIC, "sw.js"), encoding="utf-8").read()
    for line in sw.splitlines():
        if re.search(r"\bkeep(?:Page)?\(req, res\)", line) and "function keep" not in line and "waitUntil" not in line:
            bad.append("sw.js: a copy is stored without event.waitUntil: " + line.strip()[:80])
    return bad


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
