"""Spell check the Cymraeg pages added or changed since a commit, in the cloud (no Cysill, no PC).

    CARDS=0 python3 build.py                                      # build today's site first
    python3 tools/spellcheck/check_welsh.py --since $(cat tools/spellcheck/welsh_last.txt)   # builds the old site itself (full commit id), then checks
    python3 tools/spellcheck/check_welsh.py --old-site <dir>      # or point at an old build you already have

What it does
1. With --since, builds the site as it was at that commit in a temporary git worktree (CARDS=0, about 10 minutes).
2. Pulls the Welsh sentences out of _site/cy/ and the old build (tools/cysill/ext.py; quotations, blockquotes, poems and
   anything not lang="cy" are skipped) and keeps only sentences that are new since the old build.
3. Checks every lower-case word with the hunspell Welsh dictionary (npm "dictionary-cy", read by the Python package
   "spylls"; both fetched the first time into ~/.cache/welsh-spell). Words already on the old site
   (checked before) and words in welsh_ok.txt (checked, fine) are skipped, and so are the Library's old texts.
4. Writes _spellcheck/welsh-report.txt: each unknown word, how often, the dictionary's suggestions, and a sample
   sentence with its page; and _spellcheck/welsh-new.tsv (every new sentence, for reading).

How to read the report
- Many flags are fine: contracted forms, names written lower case, old words, compounds. Add checked-fine words to
  welsh_ok.txt so next week's report is shorter.
- Fix only real slips in src/*.py (exact find-and-replace, counting the matches). Never change quotations, poems, book
  titles, Library old texts (OCR slips only), or EDITORIAL.md wording. Hunspell does not see mutations or grammar,
  so also read the new sentences of brand-new pages.
"""
import argparse, collections, os, re, shutil, subprocess, sys, tarfile, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "_spellcheck")
CACHE = os.path.expanduser("~/.cache/welsh-spell")
OKFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "welsh_ok.txt")
sys.path.insert(0, os.path.join(ROOT, "tools", "cysill"))
from ext import P, sents  # noqa: E402
from filt import score  # noqa: E402


SKIP_DIRS = ("llyfrgell/",)  # the Library's old texts keep their original spelling (OCR slips are a separate job)


def words(s):
    return re.findall(r"[^\W\d_]+", s.replace("’", " ").replace("'", " "))


OLD = re.compile(r"\b[a-zâêîôûŵŷ]*[kvqxz][a-zâêîôûŵŷ]*\b")


def unquote(s):
    """Drop quoted words (‘…’, “…”, "…"): old Welsh, Latin and English quotations keep their own spelling."""
    return re.sub(r"‘[^’]*(’(?=\W|$)|$)|“[^”]*(”|$)|\"[^\"]*(\"|$)", " ", s)


def english_words():
    """Every word on the English pages: English words, and names, quoted in Welsh sentences."""
    seen = set()
    for dp, dn, fn in os.walk(os.path.join(ROOT, "_site")):
        if os.sep + "cy" in dp + os.sep and (os.sep + "cy" + os.sep) in (dp + os.sep): continue
        for f in fn:
            if f.endswith(".html"):
                t = re.sub(r"<[^>]+>", " ", open(os.path.join(dp, f), encoding="utf-8").read())
                seen.update(words(t))
    return seen


def welsh(p):
    w, e, c = score(p)
    if re.search(r'\b(Press|edition|published|eds?\.|trans\.|University|Books|AbeBooks)\b', p): return False
    if e > 0 and e >= c: return False
    return len(w) >= 3 and c >= 1 or (len(w) >= 6 and c > e)


def extract(site_cy):
    rows = []
    for dp, dn, fn in os.walk(site_cy):
        for f in sorted(fn):
            if not f.endswith(".html"): continue
            path = os.path.join(dp, f)
            rel = os.path.relpath(path, site_cy).replace("\\", "/")
            p = P(); p.feed(open(path, encoding="utf-8").read()); p.flush()
            for line, quoted in p.lines:
                if quoted: continue
                for s in sents(line):
                    rows.append((rel, s))
    return rows


def dictionary():
    aff = os.path.join(CACHE, "package", "index.aff")
    if not os.path.exists(aff):
        os.makedirs(CACHE, exist_ok=True)
        subprocess.run(["npm", "pack", "dictionary-cy", "--pack-destination", CACHE], check=True, cwd=CACHE)
        tgz = [f for f in os.listdir(CACHE) if f.endswith(".tgz")][0]
        tarfile.open(os.path.join(CACHE, tgz)).extractall(CACHE)
    try:
        from spylls.hunspell import Dictionary
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "spylls"], check=True)
        from spylls.hunspell import Dictionary
    return Dictionary.from_files(os.path.join(CACHE, "package", "index"))


def build_old(commit):
    tmp = tempfile.mkdtemp(prefix="cy-old-")
    wt = os.path.join(tmp, "wt")
    # a fresh cloud clone is shallow: fetch the old commit if it is missing
    if subprocess.run(["git", "cat-file", "-e", commit + "^{commit}"], cwd=ROOT).returncode:
        subprocess.run(["git", "fetch", "-q", "--depth=1", "origin", commit], cwd=ROOT)
    subprocess.run(["git", "worktree", "add", "-q", "--detach", wt, commit], check=True, cwd=ROOT)
    subprocess.run([sys.executable, "build.py"], cwd=wt, env=dict(os.environ, CARDS="0"),
                   stdout=subprocess.DEVNULL, check=False)
    return wt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", help="commit of the last check; builds the site as it was then")
    ap.add_argument("--old-site", help="an old build's _site folder (instead of --since)")
    ap.add_argument("--max", type=int, default=400, help="most words to list")
    a = ap.parse_args()
    wt = None
    if a.old_site:
        old_site = a.old_site
    elif a.since:
        wt = build_old(a.since); old_site = os.path.join(wt, "_site")
    else:
        sys.exit("give --since <commit> or --old-site <dir>")
    old = set(s for f, s in extract(os.path.join(old_site, "cy")))
    # Every word already on the old site passed an earlier check: only words new to the site are flagged.
    known = set(w for s in old for w in words(s)) | english_words()
    new = extract(os.path.join(ROOT, "_site", "cy"))
    picked = collections.OrderedDict()
    for f, s in new:
        if f.startswith(SKIP_DIRS) or "http" in s: continue
        if s not in old and s not in picked and welsh(s): picked[s] = f
    pages = collections.Counter(picked.values())
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "welsh-new.tsv"), "w", encoding="utf-8") as o:
        for s, f in picked.items(): o.write(f"{f}\t{s}\n")

    ok = set()
    if os.path.exists(OKFILE):
        ok = {l.strip() for l in open(OKFILE, encoding="utf-8") if l.strip() and not l.startswith("#")}
    d = dictionary()
    seen, bad = {}, collections.defaultdict(list)
    for s, f in picked.items():
        u = unquote(s)
        if len(OLD.findall(u)) >= 2: continue  # old Welsh (k, v) or another language
        for w in words(u):
            if not w[0].islower() or len(w) < 3 or w in ok or w in known: continue
            if w not in seen: seen[w] = d.lookup(w)
            if not seen[w]: bad[w].append((f, s))
    # A likely slip is a rare unknown word one letter away from a word the site uses often (dros/drso, Cymru/Cymur).
    freq = collections.Counter(w for x in list(old) + list(picked) for w in words(x))
    common = {w for w, n in freq.items() if n >= 5 and len(w) >= 3}
    dels = collections.defaultdict(set)
    for w in common:
        dels[w].add(w)
        for i in range(len(w)): dels[w[:i] + w[i + 1:]].add(w)

    def near(w):
        found = set(dels.get(w, ()))
        for i in range(len(w)):
            found |= dels.get(w[:i] + w[i + 1:], set())
        for i in range(len(w) - 1):
            t = w[:i] + w[i + 1] + w[i] + w[i + 2:]
            if t in common: found.add(t)
        # same first two letters: a different start is usually a mutation (gariad/cariad), not a slip
        found = {x for x in found if x[:2] == w[:2] and x != w}
        return sorted(found, key=lambda x: -freq[x])[:3]

    def line(w, hits, nb):
        f, s = hits[0]; i = s.find(w)
        return f"{w} ×{len(hits)} [{', '.join(nb)}]  {f}: …{s[max(0, i - 60): i + len(w) + 60]}…\n"

    likely, rest = [], []
    for w, hits in sorted(bad.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        nb = near(w) if len(hits) <= 3 and len(w) >= 4 else []
        (likely if nb else rest).append(line(w, hits, nb))
    with open(os.path.join(OUT, "welsh-report.txt"), "w", encoding="utf-8") as o:
        o.write(f"{len(picked)} new Welsh sentences on {len(pages)} pages; {len(bad)} unknown words\n\n")
        o.write(f"LIKELY SLIPS ({len(likely)}): rare words one letter from a common one [the common word]\n")
        o.writelines(likely)
        o.write(f"\nOTHER UNKNOWN WORDS ({len(rest)}; first {a.max}): names, old spellings, new words; skim\n")
        o.writelines(rest[:a.max])
    rows = bad
    print(f"{len(picked)} new sentences on {len(pages)} pages, {len(rows)} unknown words ({len(likely)} likely slips) -> _spellcheck/welsh-report.txt")
    if wt:
        subprocess.run(["git", "worktree", "remove", "--force", wt], cwd=ROOT)
        shutil.rmtree(os.path.dirname(wt), ignore_errors=True)


if __name__ == "__main__":
    main()
