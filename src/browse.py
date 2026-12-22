"""Browse everything (browse.html, /en/browse, /cy/browse): one A to Z of every person, event, place, town, long read,
tale, old text and guide on the site, with letter buttons, filters by kind and by age, and a box to narrow the list.

Ifan, 17 November 2026 (thread "Make the site easier to navigate", idea 4). The list is built from the search index
(search_index() in build.py), so anything search finds as a page of its own is listed here too. Parts of pages
("laws.html#chapter") are left out. English and Welsh each get their own list, in their own alphabetical order
(Welsh: ch, dd, ff, ll, ph, rh and th are letters of their own).
"""
import re

import battlepages as BP
import placename_rule as PR
import cymraeg_rule as CR

g = {}

# the kinds of page, in the order the filter shows them: (key, English, Welsh, search index kinds or a test on the item)
KINDS = [
    ("people", "People", "Pobl", lambda x: x["k"] in ("person",)),
    ("events", "Events", "Digwyddiadau", lambda x: x["k"] == "event"),
    ("battles", "Battles", "Brwydrau", lambda x: x["u"].startswith("battle-")),
    ("places", "Historic places", "Lleoedd hanesyddol", lambda x: x["k"] == "place"),
    ("towns", "Towns and villages", "Trefi a phentrefi", lambda x: x["k"] == "town"),
    ("reads", "Long reads and guides", "Erthyglau a chanllawiau", lambda x: x["k"] in ("story", "topic", "era", "trail")),
    ("tales", "Legends and stories", "Chwedlau", lambda x: x["k"] == "legend" or x["u"].startswith("mabinogi-")),
    ("texts", "Old books and texts", "Hen lyfrau a thestunau", lambda x: x["k"] in ("text", "book")),
    ("more", "Kings, saints, visits and more", "Brenhinoedd, seintiau, ymweliadau a mwy", lambda x: True),
]
CY_DIGRAPHS = ("ch", "dd", "ff", "ll", "ph", "rh", "th")
# the Welsh alphabet, with the letters it borrows (k, q, v, x, z) put where a Welsh reader would look for them
CY_ORDER = ["a", "b", "c", "ch", "d", "dd", "e", "f", "ff", "g", "h", "i", "j", "k", "l", "ll", "m", "n", "o", "p", "ph", "q", "r", "rh", "s", "t", "th", "u", "v", "w", "x", "y", "z"]


def setup(build_globals):
    g.update(build_globals)


def _fold(s):
    s = s.lower()
    for a, b in (("â", "a"), ("ê", "e"), ("î", "i"), ("ô", "o"), ("û", "u"), ("ŵ", "w"), ("ŷ", "y"), ("á", "a"), ("é", "e"), ("ï", "i"), ("ë", "e"), ("ö", "o"), ("ü", "u"), ("’", ""), ("'", ""), ("æ", "ae")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9 ]", "", s).strip()


def _key_en(t):
    s = _fold(t)
    return re.sub(r"^(the|a|an) ", "", s)


def _key_cy(t):
    s = _fold(t)
    return re.sub(r"^(y|yr|r) ", "", s)


def _letter_en(k):
    return "#" if not k or not k[0].isalpha() else k[0].upper()


def _letter_cy(k):
    if not k or not k[0].isalpha():
        return "#"
    return (k[:2] if k[:2] in CY_DIGRAPHS else k[0]).capitalize()


def _cy_sort(k):
    """Sort Welsh by the Welsh alphabet: every letter (digraphs count as one) turned into its place in CY_ORDER."""
    out, i = [], 0
    while i < len(k):
        two = k[i:i + 2]
        if two in CY_DIGRAPHS:
            out.append(CY_ORDER.index(two)); i += 2; continue
        c = k[i]
        out.append(CY_ORDER.index(c) if c in CY_ORDER else (100 + ord(c)))
        i += 1
    return out


def items(index, pages):
    """The entries: one per page (no "#part" addresses), each with its kind, age, titles and dates."""
    seen, out = set(), []
    for x in index:
        u = x["u"]
        if u.startswith("battles.html#b-") and u[15:] in BP.BY_ID:  # each battle has a page of its own (src/battlepages.py)
            u = BP.href(u[15:])
            x = dict(x, u=u)
        if "#" in u or u in seen or u not in pages:
            continue
        seen.add(u)
        kind = next(k for k, _, _, test in KINDS if test(x))
        era = "" if kind == "towns" else (x.get("e") or "")  # a town has no single age (its search entry only borrows a colour)
        out.append(dict(u=u, kind=kind, k=x["k"], era=era, en=x["t"], cy=x["c"] or x["t"], yen=x["y"][0], ycy=x["y"][1]))
    for x in out:   # sort and group English by the name shown: the build swaps Abertawe to Swansea on English pages (placename_rule)
        x["en"] = CR.fix_text(PR.fix_text(x["en"]))   # and "Welsh language" to "Cymraeg" (cymraeg_rule)
    _tell_apart(out)
    return out


# What a page is, said after its name when two or more pages share one ("Aberfan, the event", "Aberfan, the village",
# "Aberfan, long read"): different pages to tell apart, not copies (outside navigation review, Ifan 28 Nov 2026, item 9).
WHAT = {"person": ("person", "person"), "event": ("event", "digwyddiad"), "place": ("historic place", "lle hanesyddol"), "town": ("town or village", "tref neu bentref"),
        "story": ("long read", "erthygl"), "topic": ("topic guide", "canllaw pwnc"), "era": ("age", "oes"), "trail": ("trail", "llwybr"), "legend": ("legend", "chwedl"),
        "text": ("old text", "hen destun"), "book": ("old book", "hen lyfr"), "battle": ("battle", "brwydr"), "mabinogi": ("Mabinogion text", "chwedl y Mabinogion"),
        "saint": ("saint", "sant"), "kingdom": ("kingdom", "teyrnas"), "visit": ("day out", "diwrnod allan"), "pack": ("teacher pack", "pecyn athrawon"), "court": ("in 3D", "mewn 3D")}


def _what(x, cy):
    k = "battle" if x["u"].startswith("battle-") else "mabinogi" if x["u"].startswith("mabinogi-") else x["u"].split("-")[0] if x["k"] == "page" else x["k"]
    w = WHAT.get(k) or WHAT.get(x["k"])
    return (w[1] if cy else w[0]) if w else ""


def _tell_apart(entries):
    for lang, key in (("en", _key_en), ("cy", _key_cy)):
        same = {}
        for x in entries:
            same.setdefault(key(x[lang]), []).append(x)
        for xs in same.values():
            if len(xs) < 2:
                continue
            labels = [_what(x, lang == "cy") for x in xs]
            for x, w in zip(xs, labels):
                if not w or labels.count(w) > 1:   # two of the same kind as well: their dates or book tell them apart
                    w = ", ".join(v for v in (w, x["ycy" if lang == "cy" else "yen"]) if v)
                if w:
                    x[lang] = f"{x[lang]} ({w})"


def _list(entries, lang):
    e = g["e"]
    key, letter = (_key_en, _letter_en) if lang == "en" else (_key_cy, _letter_cy)
    title, when = ("en", "yen") if lang == "en" else ("cy", "ycy")
    if lang == "en":
        rows = sorted(entries, key=lambda x: (letter(key(x[title])) == "#", key(x[title])))
    else:
        rows = sorted(entries, key=lambda x: (letter(key(x[title])) == "#", _cy_sort(key(x[title]))))
    groups, order = {}, []
    for x in rows:
        c = letter(key(x[title]))
        if c not in groups:
            groups[c] = []
            order.append(c)
        groups[c].append(x)
    bar = f'<ul class="ref-letters bz-letters">' + "".join(f'<li><a href="#bz-{lang}-{c if c != "#" else "0"}" data-g="bz-{lang}-{c if c != "#" else "0"}">{c}</a></li>' for c in order) + "</ul>"
    body = ""
    for c in order:
        lis = "".join(f'<li data-k="{x["kind"]}" data-e="{x["era"]}"><a href="{x["u"]}">{e(x[title])}</a>'
                      + (f'<small>{e(x[when])}</small>' if x[when] else "") + "</li>" for x in groups[c])
        body += f'<div class="ref-group bz-group" id="bz-{lang}-{c if c != "#" else "0"}"><h2>{c}</h2><ul class="bz-list">{lis}</ul></div>'
    return f'<div class="l-{lang}" lang="{lang}" id="bz-{lang}">{bar}{body}</div>'


def page(index, pages):
    bi, e, D = g["bi"], g["e"], g["D"]
    entries = items(index, pages)
    n = len(entries)
    n_kind = {k: sum(x["kind"] == k for x in entries) for k, *_ in KINDS}
    n_era = {x["id"]: sum(y["era"] == x["id"] for y in entries) for x in D.ERAS}

    def chip(group, key, label, cnt, era=None):
        return (f'<button type="button" class="chip" data-f="{group}" data-v="{key}" aria-pressed="false"{f" data-era={chr(34)}{era}{chr(34)}" if era else ""}>'
                f'{"<i></i>" if era else ""}{label} <span class="n">{cnt}</span></button>')

    def group(gid, en, cy, chips_html):
        return (f'<div class="sf-group"><p class="sf-lbl" id="bzf-{gid}">{bi(en, cy)}</p>'
                f'<div class="chips sf-row" role="group" aria-labelledby="bzf-{gid}">'
                f'<button type="button" class="chip" data-f="{gid}" data-v="" aria-pressed="true">{bi("All", "Y cyfan")} <span class="n">{n}</span></button>{chips_html}</div></div>')

    kinds = "".join(chip("kind", k, bi(en, cy), n_kind[k]) for k, en, cy, _ in KINDS if n_kind[k])
    ages = "".join(chip("age", x["id"], bi(x["en"], x["cy"]) + f' <span class="c-dates">{bi(x["spanEn"], x["spanCy"])}</span>', n_era[x["id"]], x["id"])
                   for x in D.ERAS if n_era[x["id"]])
    tools = (f'<div class="ref-tools"><input class="ref-filter" type="search" id="bz-q" placeholder="Narrow the list: type a name…‖Culhau’r rhestr: teipiwch enw…" '
             f'aria-label="Narrow the list‖Culhau’r rhestr" autocomplete="off"></div>'
             f'<div class="sf bz-f">' + g["sf_toggle"]("Kind, Age", "Math, Oes") + group("kind", "Kind", "Math", kinds) + group("age", "Age", "Oes", ages)
             + f'<p class="bz-agenote" id="bz-agenote" hidden>{bi("Towns and villages are not filed under a single age: each town page tells its story through every age. Choose another kind to filter by age.", "Nid yw trefi a phentrefi wedi’u rhoi dan un oes: mae tudalen pob tref yn adrodd ei hanes drwy bob oes. Dewiswch fath arall i hidlo fesul oes.")}</p>'
             + f'<div class="sf-foot bz-foot"><p class="people-count" id="bz-count" role="status" aria-live="polite"></p>'
             f'<button type="button" class="btn bz-clear" id="bz-clear" hidden>{bi("Clear all filters", "Clirio pob hidlydd")}</button></div></div>' + g["SF_FOLD_JS"])
    none = (f'<div class="ref-none bz-none" id="bz-none" hidden><p>{bi("Nothing matches. The words you typed, or the Kind or Age you chose, may be hiding the page you want. Clear them and start again, or try the search button at the top of the page.", "Does dim yn cyfateb. Efallai fod y geiriau a deipiwyd, neu’r Math neu’r Oes a ddewiswyd, yn cuddio’r dudalen rydych chi ei heisiau. Cliriwch nhw a dechrau eto, neu rhowch gynnig ar y botwm chwilio ar frig y dudalen.")}</p>'
            f'<button type="button" class="btn solid bz-clear">{bi("Clear all filters", "Clirio pob hidlydd")}</button></div>')
    main = (g["hero"]("kings", f'<a href="index.html">{g["SITE"]}</a> / <a href="reference.html">{bi("Look it up", "Chwilio’r hanes")}</a>', "book",
                      "Every entry, A to Z", "Pob cofnod, A i Y", "Browse everything", "Pori popeth",
                      f"All {n:,} people, events, places, towns, long reads, stories and old texts on the site in one list. Tap a letter, choose a kind or an age, or type to narrow it down.",
                      f"Pob un o’r {n:,} o bobl, digwyddiadau, lleoedd, trefi, erthyglau, chwedlau a hen destunau ar y wefan mewn un rhestr. Tapiwch lythyren, dewiswch fath neu oes, neu teipiwch i’w chulhau.",
                      art="book")
            + g["section"](begin(n) + tools + _list(entries, "en") + _list(entries, "cy") + none, top=True))
    return g["page"]("browse.html", "Browse everything, A to Z · History of Wales",
                     f"Every page on History of Wales in one A to Z: {n_kind['people']} people, {n_kind['events']} events, {n_kind['places']} historic places, {n_kind['towns']} towns and villages, long reads, stories and old Welsh texts.",
                     main, era="kings", active="reference.html", track="page:browse", extra=JS)


# "Not sure where to begin?": a few ways in above the long list (outside navigation review, Ifan 28 Nov 2026, item 11)
BEGIN = [("wales-in-10.html", "Wales in 10 minutes", "Cymru mewn 10 munud", "The whole story in one short read, with a map that changes as you go.", "Yr hanes cyfan mewn un darn byr, gyda map sy’n newid wrth i chi fynd."),
         ("index.html#chapters", "The Twelve Ages", "Y Deuddeg Oes", "From the Ice Age to the Senedd, one age at a time.", "O Oes yr Iâ i’r Senedd, fesul oes."),
         ("topics.html", "Browse by topic", "Pori fesul pwnc", "Follow one subject: coal, sport, women, faith, castles, music and more.", "Dilyn un pwnc: glo, chwaraeon, menywod, ffydd, cestyll, cerddoriaeth a mwy."),
         ("towns.html", "Your town or village", "Eich tref neu bentref", "Find the history of where you live, and what its name means.", "Dewch o hyd i hanes eich bro, ac ystyr ei henw."),
         ("people.html", "People", "Pobl", "Kings, saints, poets, rebels and sporting heroes.", "Brenhinoedd, seintiau, beirdd, gwrthryfelwyr ac arwyr y byd chwaraeon."),
         ("stories.html", "Long reads", "Erthyglau", "The big stories of Welsh history, each told in full.", "Straeon mawr hanes Cymru, pob un yn llawn.")]


def begin(n):
    bi, e = g["bi"], g["e"]
    cards = "".join(f'<a href="{h}"><b>{bi(te, tc)}</b><span class="d">{bi(de, dc)}</span></a>' for h, te, tc, de, dc in BEGIN)
    return (f'<div class="bz-begin"><h2>{bi("Not Sure Where to Begin?", "Ddim yn Siŵr Ble i Ddechrau?")}</h2>'
            f'<p>{bi(f"There are {n:,} pages in the list below. If you are new here, start with one of these.", f"Mae {n:,} o dudalennau yn y rhestr isod. Os ydych chi’n newydd yma, dechreuwch gydag un o’r rhain.")}</p>'
            f'<div class="ref-desk">{cards}</div></div>')


CSS = """
.bz-begin{margin:0 0 1.6rem}.bz-begin h2{margin:0 0 .3rem}.bz-begin p{margin:0 0 .8rem;color:var(--muted)}
.ref-letters.bz-letters{position:sticky;top:3.6rem;z-index:5;background:var(--night,#0b0e16);padding:.5rem 0;margin-bottom:1rem}
.bz-list{list-style:none;margin:0;padding:0;columns:3 16rem;column-gap:2rem}
.bz-list li{break-inside:avoid;padding:.32rem 0;border-bottom:1px solid color-mix(in srgb,var(--line) 60%,transparent);display:flex;flex-wrap:wrap;gap:.1rem .5rem;align-items:baseline}
.bz-list a{color:var(--ink);text-decoration:none;font-weight:500}
.bz-list a:hover,.bz-list a:focus-visible{color:var(--gold,#e8c65a);text-decoration:underline}
.bz-list small{font:500 .72rem var(--f-mono);color:var(--muted)}
.bz-list li[hidden],.bz-group[hidden]{display:none}
.bz-f{margin-top:.4rem}
.bz-foot{display:flex;flex-wrap:wrap;align-items:center;gap:.5rem 1rem}.bz-foot .people-count{margin:0}
.bz-clear[hidden]{display:none}.bz-f .chip:disabled{opacity:.45;cursor:not-allowed}.bz-agenote{margin:.3rem 0 .6rem;color:var(--muted);font-size:.92rem}.bz-agenote[hidden]{display:none}.bz-none{margin:1rem 0}.bz-none p{margin:0 0 .7rem}
@media (max-width:640px){.ref-letters.bz-letters{position:static;gap:.25rem}.bz-letters a{min-width:1.95rem;height:1.95rem}.bz-list{columns:1}}
"""

JS = """<script>
(function () {
  var d = document, q = d.getElementById("bz-q"), count = d.getElementById("bz-count"), none = d.getElementById("bz-none");
  if (!q) return;
  var cy = function () { return d.documentElement.classList.contains("cy"); };
  var want = { kind: "", age: "" }, agenote = d.getElementById("bz-agenote");
  var fold = function (s) { return String(s).toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g, "").replace(/[’']/g, ""); };
  var params = new URLSearchParams(location.search);
  /* only a kind or age that one of the chips offers is taken from the address; anything else is ignored (review list 8, no. 174) */
  var okChip = function (f, v) { return !!v && [].some.call(d.querySelectorAll(".bz-f .chip"), function (b) { return b.dataset.f === f && b.dataset.v === v; }); };
  if (okChip("kind", params.get("kind"))) want.kind = params.get("kind");
  if (okChip("age", params.get("age"))) want.age = params.get("age");
  /* the typed words live in the address too, so Back, a refresh or a shared link show the same results (outside review, 28 Nov 2026, item 5) */
  if (params.get("q")) q.value = params.get("q");
  function press() {
    [].forEach.call(d.querySelectorAll(".bz-f .chip"), function (b) { b.setAttribute("aria-pressed", String((want[b.dataset.f] || "") === b.dataset.v)); });
  }
  function run() {
    var words = fold(q.value).split(/\\s+/).filter(Boolean), shown = 0, list = d.getElementById(cy() ? "bz-cy" : "bz-en");
    [].forEach.call(d.querySelectorAll(".bz-list li"), function (li) {
      var t = li.dataset.t || (li.dataset.t = fold(li.textContent));
      var ok = (!want.kind || li.dataset.k === want.kind) && (!want.age || li.dataset.e === want.age) && words.every(function (w) { return t.indexOf(w) >= 0; });
      li.hidden = !ok;
    });
    [].forEach.call(d.querySelectorAll(".bz-group"), function (gr) {
      var any = !!gr.querySelector("li:not([hidden])"); gr.hidden = !any;
      var a = gr.parentNode.querySelector('.bz-letters a[data-g="' + gr.id + '"]'); if (a) a.parentNode.hidden = !any;
    });
    if (list) shown = list.querySelectorAll(".bz-list li:not([hidden])").length;
    /* each chip's number: how many pages it would show, with the other filter and the typed words as they are */
    if (list) {
      /* every chip counted in one pass over the list (review list 8, no. 192) */
      var cnt = { kind: { "": 0 }, age: { "": 0 } };
      [].forEach.call(list.querySelectorAll(".bz-list li"), function (li) {
        if (!words.every(function (w) { return li.dataset.t.indexOf(w) >= 0; })) return;
        var k = li.dataset.k, a = li.dataset.e;
        if (!want.age || a === want.age) { cnt.kind[""]++; cnt.kind[k] = (cnt.kind[k] || 0) + 1; }
        if (!want.kind || k === want.kind) { cnt.age[""]++; cnt.age[a] = (cnt.age[a] || 0) + 1; }
      });
      [].forEach.call(d.querySelectorAll(".bz-f .chip"), function (b) {
        var f = b.dataset.f, v = b.dataset.v || "", n = (cnt[f] && cnt[f][v]) || 0;
        var s = b.querySelector(".n"); if (s) s.textContent = n;
        b.classList.toggle("zero", n === 0);
        /* a choice that would show nothing can't be picked (outside audit, 6 Dec 2026); one already chosen stays, so it can be undone */
        b.disabled = n === 0 && !!v && want[f] !== v;
      });
      /* towns and villages are not filed under one age (each town page runs through every age), so say so beside the Age chips */
      var ages = [].slice.call(d.querySelectorAll('.bz-f .chip[data-f="age"]')).filter(function (b) { return b.dataset.v; });
      if (agenote) agenote.hidden = !(want.kind === "towns" && !want.age && ages.length && ages.every(function (b) { return b.classList.contains("zero"); }));
    }
    /* the count says which filters are on, and one button clears them all (outside audit, 5 Dec 2026) */
    var on = [];
    [].forEach.call(d.querySelectorAll('.bz-f .chip[aria-pressed="true"]'), function (b) {
      if (!b.dataset.v) return;
      var l = b.querySelector(cy() ? ".l-cy" : ".l-en"); on.push((l || b).textContent.trim());
    });
    if (q.value.trim()) on.push("\u201c" + q.value.trim() + "\u201d");
    count.textContent = (cy() ? shown.toLocaleString("cy") + " o dudalennau" : shown.toLocaleString("en-GB") + (shown === 1 ? " page" : " pages")) + (on.length ? (cy() ? " · Hidlo: " : " · Filtered by: ") + on.join(", ") : "");
    clear.hidden = !on.length;
    none.hidden = shown > 0;
    var u = new URL(location.href);
    ["kind", "age"].forEach(function (k) { if (want[k]) u.searchParams.set(k, want[k]); else u.searchParams.delete(k); });
    if (q.value.trim()) u.searchParams.set("q", q.value.trim()); else u.searchParams.delete("q");
    history.replaceState(null, "", u.pathname + u.search + u.hash);
  }
  d.addEventListener("click", function (ev) {
    var b = ev.target.closest(".bz-f .chip"); if (!b) return;
    want[b.dataset.f] = b.dataset.v; press(); run();
  });
  q.addEventListener("input", run);
  var clear = d.getElementById("bz-clear");
  d.addEventListener("click", function (ev) {
    if (!ev.target.closest(".bz-clear")) return;
    want.kind = ""; want.age = ""; q.value = ""; press(); run(); q.focus();
  });
  /* a page brought back from the browser's memory, or a box the browser refilled: show what the box says */
  addEventListener("pageshow", function () { run(); });
  /* the list is drawn again only when the language changes, not on every class change such as the Menu opening (review list 8, no. 192) */
  var wasCy = cy();
  new MutationObserver(function () { if (cy() !== wasCy) { wasCy = cy(); run(); } }).observe(d.documentElement, { attributes: true, attributeFilter: ["class"] });
  press(); run();
})();
</script>
"""
