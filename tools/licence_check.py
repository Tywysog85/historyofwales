"""Ask Wikimedia Commons for the author and licence of every picture the site uses, on GitHub
(Commons is blocked from Claude's cloud computer).

Reads tools/licence_check_in.json: {"branch": "<claude/ branch>", "files": ["File name.jpg", ...]} and writes
src/commons_credits.json: file name (spaces, no "File:") -> {"by": author, "lic": licence, "licu": licence link,
"nonfree": true when Commons marks it so, "gone": true when the file is no longer on Commons, "flags": [...]}.
flags lists warning categories on the file page (deletion requests, copyright violations, no licence, no source...).
The build uses this file for the "Pictures on this page" credits at the foot of every page (src/piccredits.py).
Runs from .github/workflows/licence-check.yml. Never fails the run.
"""
import json, os, re, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "HistoryOfWalesSiteBuilder/1.0 (https://historyofwales.cymru; licence check)"
API = "https://commons.wikimedia.org/w/api.php?"
WARN = re.compile(r"deletion|copyright violation|copyvio|without (a )?licen|without (a )?source|no permission|"
                  r"non-free|fair use|disputed|possibly unfree|unknown copyright|missing permission", re.I)


def get(params):
    params.update(format="json", formatversion="2")
    url = API + urllib.parse.urlencode(params)
    last = None
    for t in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except Exception as err:  # noqa: BLE001
            last = err
            time.sleep(3 + t * 5)
    raise last


def strip(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = s.replace("&amp;", "&").replace("&quot;", '"').replace("&#039;", "'").replace("&nbsp;", " ")
    return re.sub(r"\s+", " ", s).strip()


def main():
    cfg = json.load(open(os.path.join(ROOT, "tools", "licence_check_in.json"), encoding="utf-8"))
    out_path = os.path.join(ROOT, "src", "commons_credits.json")
    out = json.load(open(out_path, encoding="utf-8")) if os.path.exists(out_path) else {}
    files = [f.replace("_", " ").strip() for f in cfg["files"]]
    for i in range(0, len(files), 40):
        batch = files[i:i + 40]
        try:
            r = get(dict(action="query", titles="|".join("File:" + f for f in batch), prop="imageinfo|categories",
                         iiprop="extmetadata|url", iiextmetadatafilter="Artist|Credit|LicenseShortName|LicenseUrl|UsageTerms|NonFree|Copyrighted|AttributionRequired|Restrictions",
                         cllimit="max", redirects="1"))
        except Exception as err:  # noqa: BLE001
            print("batch failed:", err)
            continue
        q = r.get("query", {})
        back = {}
        for m in q.get("normalized", []) + q.get("redirects", []):
            back[m["to"]] = back.get(m["from"], m["from"])
        for p in q.get("pages", []):
            title = p["title"]
            name = back.get(title, title)
            name = name[5:] if name.startswith("File:") else name
            rec = {}
            if p.get("missing") and not p.get("imageinfo"):
                rec["gone"] = True
            ii = (p.get("imageinfo") or [{}])[0]
            md = ii.get("extmetadata", {})
            val = lambda k: strip(md.get(k, {}).get("value", ""))  # noqa: E731
            rec.update(by=val("Artist"), credit=val("Credit")[:200], lic=val("LicenseShortName"), licu=val("LicenseUrl").replace("http://", "https://", 1),
                       terms=val("UsageTerms")[:200], attr=val("AttributionRequired"), restr=val("Restrictions"))
            if val("NonFree") and val("NonFree").lower() not in ("false", "0", ""):
                rec["nonfree"] = True
            if title != ("File:" + name):
                rec["now"] = title[5:]
            flags = [c["title"][9:] for c in p.get("categories", []) if WARN.search(c["title"])]
            if flags:
                rec["flags"] = flags
            rec["checked"] = time.strftime("%Y-%m-%d")   # when Commons was last asked (Ifan's list, 23 Dec 2026)
            out[name] = rec
        print(f"{min(i + 40, len(files))}/{len(files)}")
        time.sleep(1)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=0, sort_keys=True)
    print("wrote", len(out), "credits")
    # warnings nobody has looked at yet; the checked ones and what was found are in src/photo_provenance.json
    seen = json.load(open(os.path.join(ROOT, "src", "photo_provenance.json"), encoding="utf-8"))
    for n in sorted(k for k, v in out.items() if (v.get("flags") or v.get("gone") or v.get("nonfree")) and k not in seen):
        print("CHECK BY HAND:", n, out[n].get("flags") or ("gone" if out[n].get("gone") else "not free"))


if __name__ == "__main__":
    main()
