"""Make the library's three Dylan Thomas books (englishOnly) from the Faded Page (Distributed Proofreaders Canada) epubs.

    python3 tools/library/make_dylan.py <dir with umw/, portrait/, xmas/ = the three epubs unzipped>

writes src/library_texts/dylan-under-milk-wood.json, dylan-young-dog.json, dylan-christmas-in-wales.json.

  Under Milk Wood   Faded Page eBook 20230901 (New York: New Directions, 1954). Only the play itself (split_007):
                    the publisher's blurb, cast list, pronunciation notes and Daniel Jones's music are left out
                    (Jones's preface was already left out by Faded Page). Each speech is "SPEAKER: words"; songs keep
                    their lines. Two parts: night and morning, then noon to night (at "And the morning school is over").
  Young Dog         Faded Page eBook 20181235 (London: Dent, 1940, reprint of 1954): the ten stories, one part each.
  Christmas         Faded Page eBook 201410J4: the whole story, one part.
Thomas died in 1953, so his words are out of copyright in the UK since 1 January 2024 (life + 70).
"""
import glob, html, json, os, re, sys

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "src", "library_texts")
# words left out: (book, old, new). None: Ifan chose (14 Dec 2026) to keep the Reverend Eli Jenkins's line
# "before the Celts left the Land of Summer" as Thomas wrote it, a character's words.
CUTS = []


def clean(s):
    s = re.sub(r"<[^>]+>", "", s)
    return " ".join(html.unescape(s).split())


def spine(d):
    opf = glob.glob(d + "/**/*.opf", recursive=True)[0]
    o = open(opf, encoding="utf-8").read()
    man = {}
    for it in re.findall(r"<item\b[^>]*>", o):
        i, h = re.search(r'id="([^"]+)"', it), re.search(r'href="([^"]+)"', it)
        man[i.group(1)] = h.group(1)
    base = os.path.dirname(opf)
    return [os.path.join(base, man[i]) for i in re.findall(r'<itemref[^>]*idref="([^"]+)"', o)]


def body(f):
    t = open(f, encoding="utf-8").read()
    t = re.sub(r"(?s)<head.*?</head>", "", t)
    return re.sub(r"(?s)<!--.*?-->", "", t)


def under_milk_wood(d):
    f = [x for x in spine(d) if x.endswith("_split_007.html")][0]
    t = body(f)
    pat = re.compile(r'(?s)<div class="speaker">(.*?)</div>|<div class="lgl">(.*?)</div>|<p class="([a-z0-9]+)"[^>]*>(.*?)</p>|<h\d[^>]*>(.*?)</h\d>')
    blocks = []
    for m in pat.finditer(t):
        if m.group(1) is not None:
            blocks.append(("spk", clean(m.group(1))))
        elif m.group(2) is not None:
            lines = [clean(x) for x in re.findall(r"(?s)<p[^>]*>(.*?)</p>", m.group(2))]
            blocks.append(("verse", "\n".join(x for x in lines if x)))
        elif m.group(5) is not None:
            pass   # the title "UNDER MILK WOOD"
        else:
            blocks.append((m.group(3), clean(m.group(4))))
    out, i = [], 0
    while i < len(blocks):
        k, s = blocks[i]
        if k == "spk" and i + 1 < len(blocks) and blocks[i + 1][0] == "speech":
            out.append(f"{s}: {blocks[i + 1][1]}")
            i += 2
            continue
        if s:
            out.append(s)
        i += 1
    cut = next(n for n, p in enumerate(out) if p.startswith("FIRST VOICE: And the morning school is over"))
    return [dict(id="night-and-morning", en="Part One: Night and Morning", cy="Rhan Un: Nos a Bore", english=out[:cut]),
            dict(id="noon-to-night", en="Part Two: Noon to Night", cy="Rhan Dau: Canol Dydd hyd Nos", english=out[cut:])]


def stories(d, titles_cy):
    chs, cur = [], None
    for f in spine(d):
        t = body(f)
        for m in re.finditer(r'(?s)<h1[^>]*>(.*?)</h1>|<div class="literal">(.*?)</div>|<p class="pindent"[^>]*>(.*?)</p>', t):
            if m.group(1) is not None:
                name = clean(m.group(1))
                key = {k.lower(): k for k in titles_cy}.get(name.lower())   # the contents' spelling ("Where Tawe Flows")
                if key:
                    cur = dict(en=key, cy=titles_cy[key], english=[])
                    chs.append(cur)
            elif cur is None:
                continue
            elif m.group(2) is not None:
                lines = [clean(x) for x in re.findall(r"(?s)<p[^>]*>(.*?)</p>", m.group(2))]
                cur["english"].append("\n".join(x for x in lines if x))
            else:
                s = clean(m.group(3))
                if s:
                    cur["english"].append(s)
    for c in chs:
        c["id"] = re.sub(r"[^a-z0-9]+", "-", c["en"].lower().replace("'", "")).strip("-")
    return chs


def christmas(d):
    ps = []
    for f in spine(d):
        t = body(f)
        for m in re.finditer(r'(?s)<p class="calibre1"[^>]*>(.*?)</p>|<blockquote[^>]*>(.*?)</blockquote>', t):
            if m.group(2) is not None:   # the carol, its lines kept
                ps.append("\n".join(clean(x) for x in re.split(r"<br[^>]*>", m.group(2)) if clean(x)))
                continue
            s = clean(m.group(1))
            if s:
                ps.append(s)
    a = next(i for i, p in enumerate(ps) if p.startswith("One Christmas was so much like the other"))
    z = next(i for i, p in enumerate(ps) if p.endswith("and then I slept.")) + 1
    return [dict(id="the-whole-story", en="The Whole Story", cy="Y Stori Gyfan", english=ps[a:z])]


YOUNG_DOG_CY = {"The Peaches": "Yr Eirin Gwlanog", "A Visit to Grandpa's": "Ymweld â Taid",
                "Patricia, Edith, and Arnold": "Patricia, Edith ac Arnold", "The Fight": "Yr Ymladd",
                "Extraordinary Little Cough": "Peswch Bach Rhyfeddol", "Just like Little Dogs": "Yn Union Fel Cŵn Bach",
                "Where Tawe Flows": "Lle Llifa Tawe", "Who do you wish was with us?": "Pwy hoffech chi oedd gyda ni?",
                "Old Garbo": "Hen Garbo", "One Warm Saturday": "Un Dydd Sadwrn Cynnes"}

if __name__ == "__main__":
    d = sys.argv[1]
    books = {"dylan-under-milk-wood": under_milk_wood(d + "/umw"),
             "dylan-young-dog": stories(d + "/portrait", YOUNG_DOG_CY),
             "dylan-christmas-in-wales": christmas(d + "/xmas")}
    for bid, chs in books.items():
        for c in chs:
            for b, old, new in CUTS:
                if b == bid:
                    c["english"] = [p.replace(old, new) for p in c["english"]]
        json.dump({"chapters": chs}, open(os.path.join(OUT, bid + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
        print(bid, [(c["id"], len(c["english"]), sum(len(p.split()) for p in c["english"])) for c in chs])
