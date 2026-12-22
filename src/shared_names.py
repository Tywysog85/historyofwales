"""Shared names: a link whose person or place name belongs to more than one page or place (Ifan, 7 Dec 2026).

Outside reviews found links to the wrong one of two people or places with the same name (David Jones the drover and
David Jones the painter; Talgarth the town and Tafarn Talgarth at Cynghordy; Llandeilo and Llandeilo'r Fan).
build.py runs check() on the built site. A link is "shared" when, on an English page:
  1. it goes to a person, place or town page whose name (without brackets, dates, "St", "The") is also the name of
     another such page (two pages called "David Jones"), or
  2. the words just around the link make a longer name that is another page or a name in LONGER below
     ("Tafarn <a>Talgarth</a>", "<a>Llandeilo</a>'r Fan").

Every shared link must be confirmed by the writer: add a line "<page> <link address>" to src/shared_names_ok.txt once
you have checked that the link goes to the right one (or take the link out). Links that were already on the site when
the check began are in src/shared_names_known.txt: they only warn, and the nightly recheck confirms them (moves them to
shared_names_ok.txt) or fixes them. Any NEW shared link stops the build until it is confirmed.
"""
import html, os, re, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
OK = os.path.join(HERE, "shared_names_ok.txt")
KNOWN = os.path.join(HERE, "shared_names_known.txt")
KINDS = ("people", "places", "towns")

# Longer names that hold a shorter page name but are somewhere else, and have no page of their own. Add one whenever
# a link turns up that went to the short name's page by mistake.
LONGER = [
    "John David Jones", "Coetan Arthur", "Goetan Arthur", "Choetan Arthur", "Port Arthur", "Tafarn Talgarth", "Llandeilo'r Fan", "Llandeilo Graban", "Llandeilo Abercywyn", "Llandeilo Ferwallt",
    "Llandeilo Tal-y-bont", "Llanfihangel Abergwesyn", "Llanfihangel Nant Bran", "Llanfihangel Talyllyn",
    "Llanddewi Abergwesyn", "Llanfair-ym-Muallt", "Merthyr Cynog", "Llanafan Fawr", "Llanafan Fechan",
]


def _norm(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", t or ""))
    t = re.sub(r"\([^)]*\)", " ", t)
    t = re.split(r"[:–—]| - ", t)[0]
    t = unicodedata.normalize("NFD", t.replace("’", "'"))
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    t = re.sub(r"\b(c\.\s*)?\d{3,4}\b.*$", " ", t)
    t = re.sub(r"^(the|st|saint|sant|santes)\.?\s+", "", t.strip())
    return re.sub(r"\s+", " ", t).strip(" .'")


def _read(p):
    try:
        return open(p, encoding="utf-8").read()
    except OSError:
        return ""


def _lines(p):
    return {l.strip() for l in _read(p).splitlines() if l.strip() and not l.startswith("#")}


def pages(site):
    """address -> name for every English person, place and town page."""
    out = {}
    for k in KINDS:
        d = os.path.join(site, "en", k)
        if not os.path.isdir(d):
            continue
        for f in os.listdir(d):
            if not f.endswith(".html") or f == "index.html":
                continue
            m = re.search(r"<h1[^>]*>(.*?)</h1>", _read(os.path.join(d, f)), re.S)
            if m:
                out[f"/en/{k}/{f[:-5]}"] = _norm(m.group(1))
    return out


def find(site):
    names = pages(site)
    by = {}
    for a, n in names.items():
        if n:
            by.setdefault(n, set()).add(a)
    # A place page and a town page of the same name are the same place: either link is right. Two people, or two
    # places of the same kind (Castell Coch near Cardiff and Castell Coch at Ystradfellte), are not.
    def _clash(s):
        kinds = [a.split("/")[2] for a in s]
        return len(s) > 1 and not (len(s) == 2 and sorted(kinds) == ["places", "towns"])
    same = {a for n, s in by.items() if _clash(s) for a in s}
    longer = {_norm(x) for x in LONGER} | set(by)
    link = re.compile(r'<a\b[^>]*href="(/en/(?:%s)/[^"#?]+)"[^>]*>(.*?)</a>' % "|".join(KINDS), re.S)
    hits = []
    for dirpath, _d, files in os.walk(os.path.join(site, "en")):
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dirpath, f)
            rel = os.path.relpath(p, site).replace(os.sep, "/")
            s = _read(p)
            body = s.split("<main", 1)[-1].split("</main>", 1)[0]
            # only links in running text (paragraphs): lists, cards and the A–Z name the page in full
            body = " ".join(re.findall(r"<p\b.*?</p>", body, re.S))
            for m in link.finditer(body):
                href, txt = m.group(1), m.group(2)
                if "/en/" + rel[3:-5] == href:
                    continue
                why = ""
                if href in same:
                    why = f"{len(by[names[href]])} pages are called '{names[href]}'"
                else:
                    t = _norm(txt)
                    if not t or len(t) < 4:
                        continue
                    before = _norm(re.sub(r"<[^>]+>", " ", body[max(0, m.start() - 40):m.start()]).split(".")[-1])
                    after = html.unescape(re.sub(r"<[^>]+>", " ", body[m.end():m.end() + 30])).replace("’", "'")
                    bw = before.split()
                    cands = [" ".join(bw[-i:] + [t]) for i in (1, 2) if len(bw) >= i]
                    aw = re.match(r"('r\b|-[\w-]+|\s+[A-Z][\w'-]+(?:\s+[A-Z][\w'-]+)?)", after)
                    if aw:
                        cands.append(_norm(txt + aw.group(1)))
                        cands.append(_norm(txt + aw.group(1).split()[0] if aw.group(1).strip() else txt))
                    for c in cands:
                        c = _norm(c)
                        if c != t and c in longer and c != names.get(href):
                            why = f"'{c}' is a different place or person"
                            break
                if why:
                    hits.append((f"{rel} {href}", why))
    seen, out = set(), []
    for k, w in hits:
        if k not in seen:
            seen.add(k)
            out.append((k, w))
    return out


def check(site):
    hits = find(site)
    ok, known = _lines(OK), _lines(KNOWN)
    if os.environ.get("SHARED_NAMES_BASELINE"):
        with open(KNOWN, "w", encoding="utf-8", newline="\n") as fh:
            fh.write("# Shared-name links already on the site on 7 Dec 2026 (src/shared_names.py). The nightly recheck\n"
                     "# confirms each one (moves it to shared_names_ok.txt) or fixes the link.\n")
            fh.write("".join(f"{k}\n" for k in sorted({k for k, _ in hits} - ok)))
        known = _lines(KNOWN)
    new = [(k, w) for k, w in hits if k not in ok and k not in known]
    old = [k for k, _ in hits if k in known and k not in ok]
    if old:
        print(f"Shared names: {len(old)} older links still to confirm (src/shared_names_known.txt, nightly recheck)")
    if new:
        print("\nSHARED NAMES (Ifan, 7 Dec 2026): these links go to a name that belongs to more than one person or place.")
        for k, w in new[:40]:
            print(f"  {k}   ({w})")
        if len(new) > 40:
            print(f"  … and {len(new) - 40} more")
        print("Check each goes to the right one, then add its line (page and address, as above) to src/shared_names_ok.txt,"
              " or change the link.")
        raise SystemExit(1)
    print(f"Shared names: no unconfirmed new links ({len(hits)} shared links, {len(hits) - len(old)} confirmed or new-checked)")
