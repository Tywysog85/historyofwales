"""Read-up for the fuller person, place and town pages, on GitHub (Wikipedia and the Dictionary of Welsh Biography are
blocked from Claude's cloud computer).

Reads tools/text_research_in.json: {"branch": "<claude/ branch>", "out": "<folder>", "items": [{"key": "person:<id>",
"wiki": "<English Wikipedia title>", "urls": [<other pages to read>]}, ...], "wiki_chars": 9000, "page_chars": 9000}.
For each item it saves <out>/<key with : as ->.txt holding the English Wikipedia article as plain text, the Welsh
Wikipedia article (title from src/source_links.json), and the text of the Dictionary of Welsh Biography entry and any
other page in "urls" (also from source_links.json: dwb, coflein, cadw), each cut to the given length. Claude reads these
files to write the pages, then cites the pages themselves. Delete the folder before the pull request.
Runs from .github/workflows/text-research.yml, only on the branch named in "branch".
"""
import html, json, os, re, time, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "HistoryOfWalesSiteBuilder/1.0 (https://historyofwales.cymru; research for page text)"


def get(url, raw=False):
    last = None
    for t in range(3):
        try:
            u, _, rng = url.partition("#bytes=")   # "...#bytes=100-200": only that slice of a big file (a Range request)
            req = urllib.request.Request(u, headers={"User-Agent": UA, **({"Range": "bytes=" + rng} if rng else {})})
            with urllib.request.urlopen(req, timeout=45) as r:
                d = r.read()
                if rng and len(d) > 1 + int(rng.split("-")[1]) - int(rng.split("-")[0]):   # the server sent the whole file
                    a, b = (int(v) for v in rng.split("-"))
                    d = d[a:b + 1]
                return d if raw else d.decode("utf-8", "replace")
        except Exception as err:  # noqa: BLE001
            last = err
            time.sleep(2 + t * 3)
    raise last


def wiki(lang, title, n):
    p = dict(action="query", prop="extracts", explaintext="1", exsectionformat="wiki", titles=title, redirects="1", format="json", formatversion="2")
    r = json.loads(get(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    pg = (r.get("query", {}).get("pages") or [{}])[0]
    t = pg.get("extract") or ""
    for cut in ("\n== References ==", "\n== Notes ==", "\n== Further reading ==", "\n== External links ==", "\n== See also ==",
                "\n== Cyfeiriadau ==", "\n== Dolenni allanol ==", "\n== Gweler hefyd =="):
        if cut in t:
            t = t[:t.index(cut)]
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t[:n]


def page_text(url, n):
    s = get(url)
    if url.split("?")[0].endswith(".txt"):  # plain text (archive.org OCR): stray < and > would eat whole pages
        return s[:n]
    s = re.sub(r"(?is)<(script|style|nav|header|footer|noscript|svg)\b.*?</\1>", " ", s)
    m = re.search(r"(?is)<main\b.*?</main>", s) or re.search(r"(?is)<article\b.*?</article>", s)
    if m:
        s = m.group(0)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</h\d>|</li>|</div>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = "\n".join(re.sub(r"[ \t]+", " ", a).strip() for a in s.splitlines())
    s = re.sub(r"\n{2,}", "\n", s).strip()
    return s[:n]


def main():
    cfg = json.load(open(os.path.join(ROOT, "tools", "text_research_in.json"), encoding="utf-8"))
    links = json.load(open(os.path.join(ROOT, "src", "source_links.json"), encoding="utf-8"))
    out = os.path.join(ROOT, cfg["out"])
    os.makedirs(out, exist_ok=True)
    wn, pn = cfg.get("wiki_chars", 9000), cfg.get("page_chars", 9000)
    for x in cfg["items"]:
        fn = os.path.join(out, x["key"].replace(":", "-") + ".txt")
        if os.path.exists(fn) and not cfg.get("redo"):
            continue
        rec = links.get(x["key"], {})
        parts = []
        try:
            if x.get("wiki"):
                parts.append(f"=== ENGLISH WIKIPEDIA: {x['wiki']}\n" + wiki("en", urllib.parse.unquote(x["wiki"]).replace("_", " "), x.get("wiki_chars", wn)))
        except Exception as err:  # noqa: BLE001
            parts.append(f"=== ENGLISH WIKIPEDIA: {x.get('wiki')} FAILED {err}")
        try:
            if rec.get("cy"):
                parts.append(f"=== WELSH WIKIPEDIA: {rec['cy']}\n" + wiki("cy", rec["cy"], cfg.get("cy_chars", 3000)))
        except Exception as err:  # noqa: BLE001
            parts.append(f"=== WELSH WIKIPEDIA: {rec.get('cy')} FAILED {err}")
        urls = [rec[k] for k in ("dwb", "coflein", "cadw") if rec.get(k)] + list(x.get("urls", []))
        for u in urls:
            try:
                parts.append(f"=== PAGE: {u}\n" + page_text(u, x.get("chars", pn)))
            except Exception as err:  # noqa: BLE001
                parts.append(f"=== PAGE: {u} FAILED {err}")
            time.sleep(0.5)
        for i, u in enumerate(x.get("raw", [])):  # PDFs and Word files: saved as they are, to be read with pypdf/antiword
            try:
                ext = re.sub(r"[#?].*$", "", u).rsplit(".", 1)[-1][:4].lower()
                if not re.fullmatch(r"[a-z0-9]{1,4}", ext):  # an address with no file ending, such as /AnaServer?...
                    ext = "html"
                with open(fn[:-4] + f"-{i}.{ext}", "wb") as fh:
                    fh.write(get(u, raw=True))
                parts.append(f"=== RAW: {u} saved")
            except Exception as err:  # noqa: BLE001
                parts.append(f"=== RAW: {u} FAILED {err}")
        with open(fn, "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(parts) + "\n")
        print(x["key"], sum(len(p) for p in parts))
        time.sleep(0.3)


if __name__ == "__main__":
    main()
