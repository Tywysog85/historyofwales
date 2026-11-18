"""Find and read the proper sources behind the old Wikipedia chips (Ifan, 17 Nov 2026: "replace Wikipedia everywhere
with proper sources"). Runs on GitHub (.github/workflows/source-research.yml), because Claude's cloud computer cannot
reach Wikipedia, the Dictionary of Welsh Biography, Coflein or Cadw.

Reads tools/source_research_in.json: {"branch": "<claude/ branch>", "out": "_research/src", "shards": N,
"items": [{"key": "<file name>", "wiki": ["<Wikipedia article address>", ...], "urls": ["<page to read>", ...]}]}.
For each item it saves <out>/<key>.txt with:
  - every page in "urls" (the Dictionary of Welsh Biography, Oxford DNB, Coflein and Cadw records from
    src/source_links.json are put there by the person making the list), read as plain text;
  - the external links the Wikipedia article itself cites, best sources first (national records, libraries,
    archives, universities, official reports, the old texts), the first few read as plain text and the rest listed.
Wikipedia's own text is NOT saved: it is never a source here. Each shard (SHARD of SHARDS) takes every Nth item.
"""
import html, json, os, re, subprocess, sys, threading, time, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "HistoryOfWalesSourceCheck/1.0 (https://historyofwales.cymru; checking sources for page text)"

SKIP = re.compile(r"wikipedia\.org|wikimedia\.org|wikidata\.org|wikisource\.org/wiki/Special|wiktionary|wikiquote|"
                  r"books\.google|google\.[a-z.]+/books|worldcat\.org|viaf\.org|isni\.org|id\.loc\.gov|d-nb\.info|"
                  r"catalogue\.bnf\.fr|data\.bnf\.fr|idref\.fr|orcid\.org|findagrave|imdb\.com|twitter\.com|x\.com/|"
                  r"facebook\.com|instagram\.com|youtube\.com|youtu\.be|tiktok|linkedin|amazon\.|ebay\.|geohack|"
                  r"toolforge|openstreetmap|geonames|bing\.com/maps|flickr\.com|jstor\.org/action|jstor\.org/stable|"
                  r"search\.worldcat|archive\.today|archive\.ph|archive\.is|mapcarta|wikiwand|dbpedia|"
                  r"musicbrainz|discogs|spotify|allmusic|genius\.com|soccerbase|transfermarkt|espn", re.I)
BEST = ["biography.wales", "bywgraffiadur.cymru", "coflein.gov.uk", "rcahmw.gov.uk", "cadw.gov.wales", "historicwales",
        "peoplescollection.wales", "casgliadywerin.cymru", "museum.wales", "amgueddfa.cymru", "library.wales",
        "llyfrgell.cymru", "journals.library.wales", "newspapers.library.wales", "archives.wales", "archifau.cymru",
        "historicplacenames", "oxforddnb.com", "historyofparliamentonline.org", "british-history.ac.uk",
        "archive.org/details", "archive.org/stream", "gutenberg.org", "sacred-texts.com", "legislation.gov.uk",
        "hansard", "parliament.uk", "senedd.wales", "gov.wales", "llyw.cymru", "nationalarchives.gov.uk", ".ac.uk",
        "cpat.org.uk", "heneb", "dyfedarchaeology", "ggat.org.uk", "gat.org.uk", "historicengland.org.uk",
        "doi.org", "cambridge.org", "academic.oup.com", "tandfonline.com", "brepols", "uwp.co.uk", ".edu/",
        "britishmuseum.org", "bl.uk", "nls.uk", "nationaltrust.org.uk", "visitwales", "bbc.co.uk", "bbc.com",
        "theguardian.com", "independent.co.uk", "walesonline.co.uk", "nation.cymru", "dailypost.co.uk"]


BAD = {}  # host -> failures in this job (a host that keeps failing is skipped)
LOCK = threading.Lock()


def get(url, raw=False, tries=1, timeout=15):
    host = urllib.parse.urlsplit(url).netloc
    if "web.archive.org" in host:  # the Wayback Machine is slow, not broken: wait longer, give up later
        timeout = max(timeout, 45)
    if BAD.get(host, 0) >= (12 if "web.archive.org" in host else 3) and "wikipedia.org" not in host:
        raise RuntimeError(f"skipped: {host} keeps failing")
    last = None
    for t in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,application/xhtml+xml,*/*"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                d = r.read(8_000_000)
                ct = r.headers.get("Content-Type", "")
                return d if raw else (d.decode("utf-8", "replace"), ct, r.geturl())
        except urllib.error.HTTPError as err:
            last = err
            if err.code in (401, 403, 404, 410):
                break
            time.sleep(2 + t * 4)
        except Exception as err:  # noqa: BLE001
            last = err
            with LOCK:
                BAD[host] = BAD.get(host, 0) + 1
            time.sleep(1 + t * 3)
    raise last


def pdf_text(url, start, n):
    """The text of a PDF (needs pypdf, installed by the workflow)."""
    import io
    from pypdf import PdfReader
    d = get(url, raw=True)
    r = PdfReader(io.BytesIO(d))
    s = "\n".join(f"[page {i + 1}]\n" + (p.extract_text() or "") for i, p in enumerate(r.pages))
    s = re.sub(r"[ \t]+", " ", s)
    return f"(a PDF of {len(r.pages)} pages; characters {start} to {start + n} of {len(s)})\n" + s[start:start + n]


def page_text(url, n):
    start = 0
    m = re.search(r"#from=(\d+)$", url)
    if m:  # a later part of a long text: "<address>#from=250000"
        start, url = int(m.group(1)), url[:m.start()]
    if url.lower().split("?")[0].endswith(".pdf"):
        return pdf_text(url, start, n)
    s, ct, final = get(url)
    if "pdf" in ct.lower():
        return pdf_text(url, start, n)
    s = re.sub(r"(?is)<(script|style|nav|header|footer|noscript|svg|form|aside)\b.*?</\1>", " ", s)
    title = re.search(r"(?is)<title[^>]*>(.*?)</title>", s)
    m = re.search(r"(?is)<main\b.*?</main>", s) or re.search(r"(?is)<article\b.*?</article>", s)
    if m:
        s = m.group(0)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</h\d>|</li>|</div>|</tr>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = "\n".join(re.sub(r"[ \t\xa0]+", " ", a).strip() for a in s.splitlines())
    s = re.sub(r"\n{2,}", "\n", s).strip()
    head = ("TITLE: " + html.unescape(re.sub(r"\s+", " ", title.group(1))).strip() + "\n") if title else ""
    if final != url:
        head += f"(opened as {final})\n"
    return head + (f"(characters {start} to {start + n} of {len(s)})\n" if start or len(s) > n else "") + s[start:start + n]


def extlinks(article):
    """The external links a Wikipedia article cites (its references and external links)."""
    u = urllib.parse.urlsplit(article)
    lang = u.netloc.split(".")[0]
    title = urllib.parse.unquote(u.path.split("/wiki/", 1)[1]).replace("_", " ")
    out, cont = [], {}
    for _ in range(6):
        p = dict(action="query", prop="extlinks", titles=title, ellimit="max", redirects="1", format="json", formatversion="2", **cont)
        s, _ct, _f = get(f"https://{lang}.wikipedia.org/w/api.php?" + urllib.parse.urlencode(p), tries=3, timeout=30)
        r = json.loads(s)
        for pg in r.get("query", {}).get("pages", []):
            out += [x.get("url") for x in pg.get("extlinks", []) if x.get("url")]
        if "continue" not in r:
            break
        cont = {k: v for k, v in r["continue"].items()}
    return out


def rank(u):
    for i, d in enumerate(BEST):
        if d in u.lower():
            return i
    return len(BEST)


def one(x, out, cfg):
    nread, chars = cfg.get("read", 5), cfg.get("chars", 5000)
    fn = os.path.join(out, x["key"] + ".txt")
    if os.path.exists(fn) and not cfg.get("redo"):
        return
    parts, seen = [], set()
    for u in x.get("urls", []):
        seen.add(u)
        try:
            parts.append(f"=== SOURCE: {u}\n" + page_text(u, x.get("chars", 9000)))
        except Exception as err:  # noqa: BLE001
            parts.append(f"=== SOURCE: {u} FAILED {err}")
    links = []
    for a in x.get("wiki", []):
        try:
            links += extlinks(a)
        except Exception as err:  # noqa: BLE001
            parts.append(f"=== (could not list the links cited by {a}: {err})")
    links = [u.replace("http://", "https://", 1) if u.startswith("http://") else u for u in links]
    links = [u for u in dict.fromkeys(links) if u.startswith("https://") and not SKIP.search(u) and u not in seen]
    links.sort(key=rank)
    done = tried = 0
    for u in links:
        if done >= nread or tried >= nread + 5:
            break
        tried += 1
        try:
            t = page_text(u, chars)
            if len(t) < 300:
                continue
            parts.append(f"=== SOURCE: {u}\n" + t)
            done += 1
        except Exception as err:  # noqa: BLE001
            parts.append(f"=== SOURCE: {u} FAILED {err}")
    rest = [u for u in links if not any(f"=== SOURCE: {u}" in p for p in parts)]
    if rest:
        parts.append("=== OTHER LINKS CITED (not read; ask for them in \"urls\" to read them)\n" + "\n".join(rest[:60]))
    with open(fn, "w", encoding="utf-8") as fh:
        fh.write("\n\n".join(parts) + "\n")
    print(x["key"], len(parts), sum(len(p) for p in parts), flush=True)


def save(msg):
    """Commit and push what is done so far (only when run on GitHub with COMMIT=1). If someone else pushed a file
    that clashes, keep this job's copies of its own files on top of the newest branch rather than give up."""
    if os.environ.get("COMMIT") != "1":
        return
    import shutil, tempfile
    git = lambda *a: subprocess.run(["git", *a], cwd=ROOT).returncode
    with LOCK:
        git("add", "-f", "_research")
        if git("diff", "--cached", "--quiet") != 0:
            git("commit", "-q", "-m", msg)
        br = os.environ.get("GITHUB_REF_NAME", "")
        for i in range(8):
            if git("pull", "-q", "--rebase", "--autostash", "origin", br) == 0 and git("push", "-q") == 0:
                return
            git("rebase", "--abort")
            keep = tempfile.mkdtemp()
            shutil.copytree(os.path.join(ROOT, "_research"), os.path.join(keep, "r"))
            git("fetch", "-q", "origin", br)
            git("reset", "-q", "--hard", "FETCH_HEAD")
            shutil.copytree(os.path.join(keep, "r"), os.path.join(ROOT, "_research"), dirs_exist_ok=True)
            git("add", "-f", "_research")
            if git("diff", "--cached", "--quiet") == 0 or (git("commit", "-q", "-m", msg) == 0 and git("push", "-q") == 0):
                return
            time.sleep(5 + i * 5)
        print("Could not push the results; start the look-up again from the Actions tab.", flush=True)


def main():
    cfg = json.load(open(os.path.join(ROOT, "tools", "source_research_in.json"), encoding="utf-8"))
    shard, shards = int(os.environ.get("SHARD", "0")), int(os.environ.get("SHARDS", "1"))
    out = os.path.join(ROOT, cfg["out"])
    os.makedirs(out, exist_ok=True)
    items = {}
    for x in cfg["items"]:  # one entry per file: two shards writing the same file would clash when they push
        if x["key"] in items:
            items[x["key"]]["urls"] = list(dict.fromkeys(items[x["key"]].get("urls", []) + x.get("urls", [])))
        else:
            items[x["key"]] = dict(x)
    mine = [x for i, x in enumerate(items.values()) if i % shards == shard]
    step = 30
    for b in range(0, len(mine), step):
        with ThreadPoolExecutor(max_workers=cfg.get("threads", 6)) as ex:
            list(ex.map(lambda x: one(x, out, cfg), mine[b:b + step]))
        save(f"Reading for the source swap, part {shard}, {min(b + step, len(mine))} of {len(mine)} (tools/source_research.py)")


if __name__ == "__main__":
    sys.exit(main())
