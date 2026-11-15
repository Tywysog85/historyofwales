"""Check the English on every built page with LanguageTool (British English), and list what looks wrong.

    python3 build.py                                   # build _site first
    python3 tools/spellcheck/check_english.py          # all English pages
    python3 tools/spellcheck/check_english.py --since origin/main~5   # only pages whose source changed

What it does
1. Fetches LanguageTool 6.8 from Maven Central the first time (languagetool.org itself is blocked from Claude's cloud
   computer; Maven is not) into ~/.cache/languagetool, and starts its HTTP server on port 8081.
2. Reads every English page in _site (not cy/, not email/), drops scripts, quotations (blockquote, q), code and anything
   marked lang="cy", and keeps each block of text once (the same caption on 40 pages is checked once).
3. Sends the blocks to LanguageTool as en-GB and writes _spellcheck/report.txt.

How to read the report
- Spelling flags are left out for capitalised words (names) and for any word that appears on the Welsh pages
  (Welsh words, place names). What is left is mostly real English words LanguageTool does not know (lovespoon,
  hammerstone) and old spellings inside quotations: read them, do not "fix" them blindly.
- Rules in SKIP are style opinions or are confused by the site's layout (labels run into the next line). Everything
  else needs a human look: most flags are fine as written, a few are real. Never change quotations, titles of books,
  Welsh, Latin, or wording set by EDITORIAL.md.
"""
import bisect, collections, concurrent.futures as cf, glob, json, os, re, subprocess, sys, time
import urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, "_site")
OUT = os.path.join(ROOT, "_spellcheck")
LT_VER = "6.8"
LT_DIR = os.path.expanduser("~/.cache/languagetool")
PORT = 8081
DISABLED = ("EN_QUOTES,DASH_RULE,WHITESPACE_RULE,EN_UNPAIRED_BRACKETS,EN_UNPAIRED_QUOTES,COMMA_PARENTHESIS_WHITESPACE,"
            "UPPERCASE_SENTENCE_START,PUNCTUATION_PARAGRAPH_END,SENTENCE_FRAGMENT,EN_DIACRITICS_REPLACE,ARROWS,"
            "MULTIPLICATION_SIGN,PLUS_MINUS,ELLIPSIS,EN_WORD_COHERENCY,CONSECUTIVE_SPACES")
SKIP = {"UNLIKELY_OPENING_PUNCTUATION", "SENTENCE_WHITESPACE", "LIGATURES", "OXFORD_SPELLING_Z_NOT_S",
        "EN_MULTITOKEN_SPELLING_TWO", "EN_MULTITOKEN_SPELLING_THREE", "MISSING_COMMA_AFTER_INTRODUCTORY_PHRASE",
        "COMMA_COMPOUND_SENTENCE", "COMMA_COMPOUND_SENTENCE_2", "ENGLISH_WORD_REPEAT_BEGINNING_RULE", "PRINCES_PRINCESS",
        "SENT_START_CONJUNCTIVE_LINKING_ADVERB_COMMA", "FOR_EVER_CA", "IN_A_ISLAND", "EN_COMPOUNDS_STAINED_GLASS",
        "NOUN_AROUND_IT", "HOUR_HYPHEN", "PRP_COMMA", "MID_HYPHEN", "LC_AFTER_PERIOD", "THE_SUPERLATIVE"}
BLOCK = {"p", "li", "h1", "h2", "h3", "h4", "h5", "h6", "td", "th", "figcaption", "dd", "dt", "summary", "caption", "div",
         "section", "article", "header", "footer", "main", "aside", "nav", "ul", "ol", "table", "tr", "figure", "details",
         "form", "label", "button"}
INLINE = {"em", "i", "b", "strong", "a", "abbr", "sup", "sub", "u", "mark", "s", "dfn", "bdi"}


def server():
    try:
        urllib.request.urlopen(f"http://localhost:{PORT}/v2/languages", timeout=2)
        return
    except Exception:
        pass
    lib = os.path.join(LT_DIR, "lib")
    if not os.path.isdir(lib):
        os.makedirs(LT_DIR, exist_ok=True)
        with open(os.path.join(LT_DIR, "pom.xml"), "w") as f:
            f.write(f"""<project xmlns="http://maven.apache.org/POM/4.0.0"><modelVersion>4.0.0</modelVersion>
<groupId>x</groupId><artifactId>lt</artifactId><version>1</version><dependencies>
<dependency><groupId>org.languagetool</groupId><artifactId>languagetool-server</artifactId><version>{LT_VER}</version></dependency>
<dependency><groupId>org.languagetool</groupId><artifactId>language-en</artifactId><version>{LT_VER}</version></dependency>
</dependencies></project>""")
        subprocess.run(["mvn", "-q", "dependency:copy-dependencies", "-DoutputDirectory=lib"], cwd=LT_DIR, check=True)
    subprocess.Popen(["java", "-Xmx4g", "-cp", lib + "/*", "org.languagetool.server.HTTPServer", "--port", str(PORT)],
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(90):
        time.sleep(2)
        try:
            urllib.request.urlopen(f"http://localhost:{PORT}/v2/languages", timeout=2)
            return
        except Exception:
            pass
    sys.exit("LanguageTool did not start")


def textof(el):
    out = [el.text or ""]
    for c in el:
        if isinstance(c.tag, str):
            sep = "" if c.tag in INLINE else " "
            out.append(sep + textof(c) + sep)
        out.append(c.tail or "")
    return "".join(out)


def blocks(files):
    from lxml import html as LH
    got = {}
    for f in files:
        try:
            body = LH.parse(f).getroot().find("body")
        except Exception:
            continue
        if body is None:
            continue
        for bad in body.xpath('.//script|.//style|.//svg|.//noscript|.//blockquote|.//q|.//code|.//template|.//cite'
                              '|.//*[@lang="cy"]|.//*[@lang="la"]|.//*[@aria-hidden="true"]'):
            if bad.getparent() is not None:
                bad.drop_tree()
        for el in body.iter():
            if not isinstance(el.tag, str) or el.tag not in BLOCK:
                continue
            if any(isinstance(c.tag, str) and c.tag in BLOCK for c in el.iterdescendants()):
                txt = " ".join(p.strip() for p in [el.text or ""] + [c.tail or "" for c in el] if p.strip())
            else:
                txt = textof(el)
            txt = re.sub(r"\s+", " ", txt).strip()
            if len(txt) >= 4 and re.search(r"[a-z]{3}", txt):
                got.setdefault(txt, []).append(os.path.relpath(f, SITE))
    return got


def welsh_words():
    from lxml import html as LH
    w = set()
    for f in glob.glob(SITE + "/cy/**/*.html", recursive=True):
        try:
            t = LH.parse(f).getroot().find("body").text_content()
        except Exception:
            continue
        w.update(x.lower().strip("’'") for x in re.findall(r"[A-Za-zÀ-ÿŵŷŴŶ’']+", t))
    return w


def check(chunk):
    text = "\n\n".join(chunk)
    data = urllib.parse.urlencode({"language": "en-GB", "text": text, "disabledRules": DISABLED}).encode()
    r = json.load(urllib.request.urlopen(f"http://localhost:{PORT}/v2/check", data, timeout=900))
    starts, p = [], 0
    for b in chunk:
        starts.append(p)
        p += len(b) + 2
    res = []
    for m in r["matches"]:
        i = bisect.bisect_right(starts, m["offset"]) - 1
        b, o = chunk[i], m["offset"] - starts[i]
        res.append((m["rule"]["id"], b[o:o + m["length"]], [x["value"] for x in m["replacements"][:3]],
                    b[max(0, o - 70):o + m["length"] + 50], b))
    return res


def main():
    files = sorted(f for f in glob.glob(SITE + "/**/*.html", recursive=True) if "/cy/" not in f and "/email/" not in f)
    if "--since" in sys.argv:
        ref = sys.argv[sys.argv.index("--since") + 1]
        changed = subprocess.run(["git", "diff", "--name-only", ref, "--", "src"], cwd=ROOT, capture_output=True,
                                 text=True).stdout.split()
        print("Changed source files:", ", ".join(changed) or "none")
        # a page's words can come from any source file, so check every page but report only blocks that are new
        old = set()
        base = os.path.join(OUT, "blocks.json")
        if os.path.exists(base):
            old = set(json.load(open(base)))
    server()
    B = blocks(files)
    os.makedirs(OUT, exist_ok=True)
    json.dump(sorted(B), open(os.path.join(OUT, "blocks.json"), "w"), ensure_ascii=False)
    todo = [b for b in B if "--since" not in sys.argv or b not in old]
    print(f"{len(files)} pages, {len(B)} text blocks, checking {len(todo)}")
    chunks, cur, n = [], [], 0
    for b in todo:
        cur.append(b)
        n += len(b) + 2
        if n > 6000:
            chunks.append(cur)
            cur, n = [], 0
    if cur:
        chunks.append(cur)
    cy = welsh_words()
    rows, seen = [], set()
    with cf.ThreadPoolExecutor(4) as ex:
        for res in ex.map(check, chunks):
            for rule, word, rep, ctx, b in res:
                if rule in SKIP:
                    continue
                if rule.startswith("MORFOLOGIK") and (word[:1].isupper() or word.lower().strip("’'") in cy):
                    continue
                if (rule, ctx) in seen:
                    continue
                seen.add((rule, ctx))
                rows.append(f"{rule} | {word!r} -> {rep} | {ctx} | {B[b][0]}")
    rows.sort()
    with open(os.path.join(OUT, "report.txt"), "w") as f:
        f.write("\n".join(rows) + "\n")
    print(f"{len(rows)} flags to read: _spellcheck/report.txt ({collections.Counter(r.split(' |')[0] for r in rows).most_common(8)})")


if __name__ == "__main__":
    main()
