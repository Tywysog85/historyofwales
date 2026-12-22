"""The place-name map (25 November 2026): a map of Wales where tapping a town or village shows what its Welsh name means,
broken into its words (Aber, Llan, Pen, Caer, Tre ...), with a long read on the words underneath.

Page: town-place-name-map.html  ->  /en/towns/place-name-map, /cy/trefi/map-enwau-lleoedd (src/routes.py CY_NAMES).
refpages.pages() builds it; the places are the towns and villages of towns.html (src/ref_towns.py, src/villages.py), their
meanings are the ones written there, and the word boxes come from src/namemeaning.py (hand-checked breakdowns first, then
the decoder in src/placenames.py when it explains every letter). A place with no word boxes shows its meaning alone.
To add a word button, add a line to ELEMENTS: it shows once at least two places on the map use the word.

Sources: Thomas Morgan, The Place-Names of Wales, 2nd edition (Newport, 1912), read in full on archive.org
(cu31924028086621) on 25 November 2026; the place-name sources already checked for src/placenames_news.py.
Rules kept (EDITORIAL.md): never "Celts" (Morgan's own lines that use the word are not quoted); "Cymraeg" for the language
on English pages; the site speaks as "I"; sources beside the claims.
"""
import html
import json
import re

import namemeaning as N

PAGE = "town-place-name-map.html"

# word buttons above the map: (key, other spellings, the word as shown, English, Welsh)
ELEMENTS = [
    ("llan", ("llan",), "Llan", "church", "eglwys"),
    ("aber", ("aber",), "Aber", "river mouth", "aber, cymer"),
    ("tre", ("tre", "tref", "dre", "dref"), "Tre, Tref", "town, homestead", "tref"),
    ("caer", ("caer", "gaer"), "Caer", "fort", "caer"),
    ("pont", ("pont", "bont"), "Pont", "bridge", "pont"),
    ("pen", ("pen", "ben"), "Pen", "head, top, end", "pen"),
    ("porth", ("porth",), "Porth", "harbour, gateway", "porthladd, porth"),
    ("castell", ("castell", "cas", "gastell"), "Castell, Cas", "castle", "castell"),
    ("coed", ("coed", "goed"), "Coed", "wood", "coed"),
    ("rhyd", ("rhyd",), "Rhyd", "ford", "rhyd"),
    ("glan", ("glan",), "Glan", "riverbank, shore", "glan"),
]


def setup(g, **more):
    global G
    G = dict(g, **more)


def _e(s):
    return html.escape(s, quote=True)


def _base(p):
    """the plain form of one part of a name: 'Fair' noted 'from Mair (soft mutation...)' -> 'mair'."""
    b = p[0].lower()
    m = re.match(r"(?:from|a spelling of) (\S+)", (p[3] if len(p) > 3 else "") or "")
    return m.group(1).lower().strip("(,") if m else b


def tags(name):
    found = {_base(p) for w in N.parts(name) for p in w}
    return [k for k, alts, *_ in ELEMENTS if found & set(alts)]


def rows():
    out = []
    for r in G["town_rows"]():
        out.append(dict(r, tags=tags(r["cy"])))
    return out


def the_map(rs):
    xy = G["wales_xy"]
    geo = G["geo"]
    dots = ""
    for r in rs:
        x, y = xy(r["lat"], r["lon"])
        name = r["cy"] + (f" / {r['en']}" if r["en"] != r["cy"] else "")
        dots += (f'<g class="nm-dot" tabindex="0" role="button" data-n="{r["id"][5:]}" data-t="{" ".join(r["tags"])}" data-x="{x:.1f}" data-y="{y:.1f}" aria-label="{_e(name)}">'
                 f'<g transform="translate({x:.1f} {y:.1f})"><circle class="h" r="11"/><circle class="d" r="5"/></g><title>{_e(name)}</title></g>')
    return (f'<svg class="nm-map" viewBox="-20 -20 640 711" role="group" aria-label="Map of Wales: tap a place to see what its name means‖Map o Gymru: tapiwch le i weld ystyr ei enw">'
            f'<path class="land" d="{geo["outline"]}"/><path class="shires" d="{G["county_lines"]()}"/><g class="dots">{dots}</g>'
            f'<g class="nm-pin" aria-hidden="true"><circle r="9"/><text x="0" y="-15"></text></g></svg>')


def card(r, have):
    bi = G["bi"]
    import townpages as TOWNP
    own = TOWNP.has_page(r["id"])
    href = f'{r["id"]}.html' if own else f'towns.html#{r["id"]}'
    sub = f'<p class="nm-en">{_e(r["en"])}</p>' if r["en"] != r["cy"] else ""
    words = N.words_html(r["cy"], bi)
    go = (bi(f"Read the history of {r['en']}", f"Darllen hanes {r['cy']}") if own else bi(f"{r['en']} in the list of towns and villages", f"{r['cy']} yn rhestr y trefi a’r pentrefi"))
    return (f'<article class="nm-card" id="n-{r["id"][5:]}" data-card hidden><p class="eyebrow">{bi(r["la"], r["laCy"])}</p>'
            f'<h2 class="keep-case" lang="cy">{_e(r["cy"])}</h2>{sub}'
            f'<p class="nm-m"><b>{bi("Means", "Ystyr")}:</b> {bi(r["mEn"], r["mCy"])}</p>{words}'
            f'<p class="nm-go"><a class="btn" href="{href}">{go} →</a></p></article>')


def page(have):
    bi, section, e = G["bi"], G["section"], _e
    rs = rows()
    n = len(rs)
    counts = {k: sum(1 for r in rs if k in r["tags"]) for k, *_ in ELEMENTS}
    chips = f'<button type="button" class="chip on" data-el="" aria-pressed="true"><b>{bi("All", "Y cyfan")}</b><span class="c">{n}</span></button>'
    for k, alts, word, en, cy in ELEMENTS:
        if counts[k] < 2:
            continue
        chips += (f'<button type="button" class="chip" data-el="{k}" aria-pressed="false"><b lang="cy">{e(word)}</b><span class="m">{bi(en, cy)}</span>'
                  f'<span class="c">{counts[k]}</span></button>')
    cards = "".join(card(r, have) for r in sorted(rs, key=lambda r: r["cy"]))
    start = (f'<div class="nm-start" data-start><p class="eyebrow">{bi("How to use the map", "Sut i ddefnyddio’r map")}</p>'
             f'<p>{bi("Tap any dot to see the place’s Welsh name, what it means, and the name broken into its words.", "Tapiwch unrhyw ddot i weld enw Cymraeg y lle, ei ystyr, a’r enw wedi’i rannu’n eiriau.")}</p>'
             f'<p>{bi("Or pick a word above the map to light up every place that uses it.", "Neu dewiswch air uwchben y map i oleuo pob lle sy’n ei ddefnyddio.")}</p>'
             f'<p><button type="button" class="btn" data-random>{bi("Show me a place", "Dangos lle i mi")}</button></p></div>')
    tool = (f'<div class="nm-chips" role="group" aria-label="Pick a word‖Dewis gair">{chips}</div>'
            f'<p class="nm-count" aria-live="polite" data-count></p>'
            f'<div class="nm-top"><div class="nm-mapbox">{the_map(rs)}</div><div class="nm-side" aria-live="polite">{start}{cards}<p class="nm-more" data-more hidden><button type="button" class="btn" data-random>{bi("Show me another place", "Dangos lle arall i mi")}</button></p></div></div>'
            f'<p class="more-row"><a class="btn" href="towns.html#tw-in">{bi("Decode any other Welsh place name", "Datgodio unrhyw enw lle arall")} →</a> '
            f'<a class="btn" href="towns.html">{bi("Every town and village, with its history", "Pob tref a phentref, gyda’i hanes")} →</a></p>')
    links = (f'<div class="pager"><a class="btn" href="story-welsh-names-return.html">{bi("The Welsh names come home", "Yr enwau Cymraeg yn dod adref")} →</a>'
             f'<a class="btn" href="story-place-names-2026.html">{bi("New light on old names", "Goleuni newydd ar hen enwau")} →</a>'
             f'<a class="btn" href="saints.html">{bi("The saints of the llannau", "Seintiau’r llannau")} →</a>'
             f'<a class="btn solid" href="map.html">{bi("The map of Wales", "Map Cymru")} →</a></div>')
    hids = [f"nm-{G['slug'](G['CITE'].strip(a[3:]))}" for a in TEXT_EN if a.startswith("## ")]
    read = (f'<div class="prose l-en" lang="en">{G["prose"](TEXT_EN, hids=hids)}</div>'
            f'<div class="prose l-cy" lang="cy">{G["prose"](TEXT_CY, hids=hids, cy=True)}</div>')
    main = (G["hero"]("saints", f'<a href="index.html">{G["SITE"]}</a> / <a href="explore-places.html">{bi("Places and Maps", "Lleoedd a Mapiau")}</a>', "book",
                      "Places and Maps", "Lleoedd a Mapiau", "The Place-Name Map of Wales", "Map Enwau Lleoedd Cymru",
                      f"Tap any of {n} towns and villages to see what its Welsh name means, word by word: Aber, Llan, Caer, Pen, Tre and the rest. Then read how the Cymry named their land.",
                      f"Tapiwch unrhyw un o {n} o drefi a phentrefi i weld ystyr ei enw Cymraeg, gair wrth air: Aber, Llan, Caer, Pen, Tre a’r gweddill. Yna darllenwch sut yr enwodd y Cymry eu tir.", art="cross")
            + section(tool, top=True)
            + f'<section class="tight"><div class="wrap narrow"><h2 class="sub-h">{bi("Reading the Land: the Words in Welsh Place-Names", "Darllen y Tir: y Geiriau mewn Enwau Lleoedd")}</h2>{read}{links}</div></section>')
    return G["page"](PAGE, "The Place-Name Map of Wales: What Every Welsh Name Means · History of Wales",
                     f"An interactive map of Wales: tap any of {n} towns and villages to see what its Welsh name means, broken into its words, with a long read on aber, llan, caer, pen, tre and the other words of the land.",
                     main, era="saints", ld=G["ld_article"]("The Place-Name Map of Wales", "What every Welsh place name means"), active="map.html", track="page:place-name-map",
                     extra=JS, cy=("Map Enwau Lleoedd Cymru: Ystyr Pob Enw · Hanes Cymru",
                                   f"Map rhyngweithiol o Gymru: tapiwch unrhyw un o {n} o drefi a phentrefi i weld ystyr ei enw, wedi’i rannu’n eiriau, gydag erthygl ar aber, llan, caer, pen, tre a geiriau eraill y tir."))


CSS = """
.nm-chips{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,10.5rem),1fr));gap:.45rem;margin:0 0 .6rem}
@media(max-width:560px){.nm-chips{grid-template-columns:1fr 1fr}}
.nm-chips .chip{display:grid;grid-template-columns:auto 1fr auto;align-items:baseline;gap:.1rem .45rem;text-align:left;white-space:normal;min-height:2.6rem}
.nm-chips .chip b{font:600 1.02rem var(--f-display)}.nm-chips .chip .m{font-size:.78rem;color:var(--muted)}.nm-chips .chip .c{font:500 .75rem var(--f-mono);color:var(--muted)}
.nm-chips .chip.on .m,.nm-chips .chip.on .c{color:inherit}
.nm-count{margin:0 0 1rem;color:var(--muted);font-size:.9rem;min-height:1.3em}
.nm-top{display:grid;grid-template-columns:minmax(0,1fr);gap:1.2rem;margin:0 0 1.2rem}
@media(min-width:860px){.nm-top{grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);align-items:start}.nm-side{position:sticky;top:5.5rem}}
.nm-mapbox{max-width:36rem;width:100%;margin:0 auto}
.nm-map{width:100%;height:auto;display:block;touch-action:manipulation}.nm-map .land{fill:var(--slate);stroke:var(--line);stroke-width:1.2}
.nm-map .shires{fill:none;stroke:var(--line);stroke-width:.7;opacity:.6}
.nm-dot{cursor:pointer;outline:none}.nm-dot:focus-visible .h{stroke:var(--gold,#e8c65a);stroke-width:2}.nm-dot .d{fill:var(--gold,#e8c65a);stroke:var(--night);stroke-width:1;transition:opacity .2s}.nm-dot .h{fill:transparent}
.nm-dot:hover .d,.nm-dot:focus .d{fill:var(--red,#e2453d)}.nm-dot.off{pointer-events:none}.nm-dot.off .d{opacity:.15}
.nm-dot.sel .d{fill:var(--red,#e2453d)}
.nm-pin{pointer-events:none;display:none}.nm-pin.on{display:inline}.nm-pin circle{fill:none;stroke:var(--red,#e2453d);stroke-width:2.5}
.nm-pin text{font:600 19px var(--f-display);fill:var(--ink,#fff);text-anchor:middle;paint-order:stroke;stroke:var(--night);stroke-width:5px}
.nm-side{min-width:0}
.nm-card,.nm-start{background:var(--slate);border:1px solid var(--line);border-top:3px solid var(--gold,#e8c65a);border-radius:14px;padding:1.1rem 1.2rem 1.2rem;scroll-margin-top:5.5rem}
.nm-card h2{font:600 clamp(1.6rem,5vw,2.1rem)/1.15 var(--f-display);margin:.1rem 0 0;overflow-wrap:anywhere}
.nm-en{margin:.2rem 0 0;font:500 .85rem var(--f-mono);color:var(--muted)}
.nm-m{margin:.7rem 0 0;color:var(--gold,#e8c65a);font-size:1.05rem}.nm-m b{color:var(--muted);font-weight:500}
.nm-card .tn-parts{margin-top:.9rem}.nm-card .tn-n{display:none}.nm-card .tw-parts{margin:0}
.nm-go{margin:1rem 0 0}.nm-start p{margin:.4rem 0 0}
"""

JS = r"""<script>(function(){var map=document.querySelector(".nm-map");if(!map)return;
var dots=[].slice.call(map.querySelectorAll(".nm-dot")),chips=[].slice.call(document.querySelectorAll(".nm-chips .chip")),
pin=map.querySelector(".nm-pin"),label=pin.querySelector("text"),start=document.querySelector("[data-start]"),count=document.querySelector("[data-count]"),more=document.querySelector("[data-more]"),cur=null,el="";
var cy=function(){return document.documentElement.classList.contains("cy")};
function show(n,scroll){var c=document.getElementById("n-"+n),d=map.querySelector('.nm-dot[data-n="'+n+'"]');if(!c||!d)return;
[].forEach.call(document.querySelectorAll("[data-card]"),function(x){x.hidden=x!==c});start.hidden=true;if(more)more.hidden=false;
if(cur)cur.classList.remove("sel");cur=d;d.classList.add("sel");
var x=+d.getAttribute("data-x"),y=+d.getAttribute("data-y");pin.setAttribute("transform","translate("+x+" "+y+")");pin.classList.add("on");
label.textContent=c.querySelector("h2").textContent;var a=x<90?"start":x>510?"end":"middle";label.setAttribute("text-anchor",a);
d.parentNode.appendChild(d);
try{history.replaceState(null,"","#n-"+n)}catch(err){}
if(scroll){var r=c.getBoundingClientRect();if(r.top>innerHeight-80||r.bottom<0)c.scrollIntoView({behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth",block:"start"})}}
function pick(k){el=k;var on=0;chips.forEach(function(b){var s=b.getAttribute("data-el")===k;b.classList.toggle("on",s);b.setAttribute("aria-pressed",s?"true":"false")});
dots.forEach(function(d){var hit=!k||(" "+d.getAttribute("data-t")+" ").indexOf(" "+k+" ")>=0;d.classList.toggle("off",!hit);if(hit)on++});
if(cur&&cur.classList.contains("off")){cur.classList.remove("sel");pin.classList.remove("on");cur=null;[].forEach.call(document.querySelectorAll("[data-card]"),function(x){x.hidden=true});start.hidden=false;if(more)more.hidden=true;label.textContent="";try{history.replaceState(null,"",location.pathname+location.search)}catch(err){}}dots.forEach(function(d){var o=d.classList.contains("off");d.setAttribute("tabindex",o?"-1":"0");if(o)d.setAttribute("aria-hidden","true");else d.removeAttribute("aria-hidden")});
count.textContent=k?(cy()?on+" o leoedd ag “"+chips.filter(function(b){return b.classList.contains("on")})[0].querySelector("b").textContent+"” yn yr enw":on+" places with “"+chips.filter(function(b){return b.classList.contains("on")})[0].querySelector("b").textContent+"” in the name"):""}
dots.forEach(function(d){d.addEventListener("click",function(){show(d.getAttribute("data-n"),true)});d.addEventListener("keydown",function(ev){if((ev.key==="Enter"||ev.key===" ")&&!d.classList.contains("off")){ev.preventDefault();show(d.getAttribute("data-n"),true)}})});
chips.forEach(function(b){b.addEventListener("click",function(){pick(b.getAttribute("data-el"))})});
/* "Show me another place" stays once a place is open, keeps to the chosen word, and never picks the same place twice running (review list 6, no. 115) */
[].forEach.call(document.querySelectorAll("[data-random]"),function(rnd){rnd.addEventListener("click",function(){var live=dots.filter(function(d){return!d.classList.contains("off")&&d!==cur});if(!live.length&&cur)live=[cur];var d=live[Math.floor(Math.random()*live.length)];if(d)show(d.getAttribute("data-n"),true)})});
var h=(location.hash||"").match(/^#n-([a-z0-9-]+)$/);if(h)show(h[1],false)})();</script>
"""

CITES = {}
_TM_URL = "https://archive.org/details/cu31924028086621/page/{}/mode/1up"


def _tm(key, pages, first, notes_en, notes_cy):
    CITES[key] = dict(short=(f"Morgan, 1912, p. {pages}" if "–" not in pages else f"Morgan, 1912, pp. {pages}",
                             f"Morgan, 1912, t. {pages}" if "–" not in pages else f"Morgan, 1912, tt. {pages}"),
                      t="The Place-Names of Wales", by=("Thomas Morgan (Skewen), second and revised edition, John E. Southall, Newport, 1912",
                                                         "Thomas Morgan (Sgiwen), ail argraffiad diwygiedig, John E. Southall, Casnewydd, 1912"),
                      note=(notes_en, notes_cy), url=_TM_URL.format(first), lang="en")


_tm("tm-intro", "11–12", 11, "The chapter ‘Prefixes and suffixes’: the words found again and again in the names of places in Wales, explained before the names themselves.",
    "Y bennod ‘Prefixes and suffixes’: y geiriau a geir dro ar ôl tro yn enwau lleoedd Cymru, wedi’u hegluro cyn yr enwau eu hunain.")
_tm("tm-aber", "12–13", 12, "Aber, the mouth of a river, where the lesser water runs into the greater; aper in the old spelling; nearly always followed by the name of a river; found in Brittany and in Aberdeen, Abernethy and Abercorn in Scotland.",
    "Aber, ceg afon, lle mae’r dŵr lleiaf yn llifo i’r mwyaf; aper yn yr hen sillafiad; bron bob amser yn cael ei ddilyn gan enw afon; i’w gael yn Llydaw ac yn Aberdeen, Abernethy ac Abercorn yn yr Alban.")
_tm("tm-betws", "14–16", 14, "Bettws: ten explanations given; the most popular, the bead-house, a house of prayer; an antiquary’s view that each stood on the way to an abbey; the name probably arising between the 12th and the late 13th century.",
    "Bettws: deg esboniad; yr un mwyaf poblogaidd, y bead-house, tŷ gweddi; barn hynafiaethydd fod pob un ar y ffordd i abaty; yr enw’n codi rhwng y 12fed a diwedd y 13eg ganrif mae’n debyg.")
_tm("tm-bod", "17", 17, "Blaen, the end of a valley or the source of a stream; bod, first a lord’s dwelling named after its builder, later any house.",
    "Blaen, pen cwm neu darddle nant; bod, yn gyntaf annedd arglwydd a enwyd ar ôl ei adeiladydd, wedyn unrhyw dŷ.")
_tm("tm-caer", "18–19", 18, "Caer, a fortified wall; the Britons surrounded their cities with one; ‘an historical finger-post’; Chester still called Caer; the old Caer names of Bath, Gloucester, York and London; ‘a standing proof in England that the dominion of the ancient Cymry was erstwhile considerably more extensive’.",
    "Caer, mur caerog; amgylchai’r Brythoniaid eu dinasoedd ag un; ‘arwyddbost hanesyddol’; Caer yw Chester o hyd; hen enwau Caer Caerfaddon, Caerloyw, Efrog a Llundain; ‘prawf safadwy yn Lloegr fod tiriogaeth yr hen Gymry gynt yn llawer ehangach’.")
_tm("tm-land", "18–41", 18, "Bwlch, a break or pass (p. 18); cefn, a high ridge (p. 22); cwm, a low place enclosed with hills (p. 25); dol, a meadow (p. 27); llys, a royal court (p. 33); mynydd and nant (p. 33); pant, a hollow smaller than a cwm (p. 34); ystrad, a flat valley with a river, like the Scottish strath (p. 41).",
    "Bwlch, toriad neu fwlch mynydd (t. 18); cefn, crib uchel (t. 22); cwm, lle isel wedi’i amgáu gan fryniau (t. 25); dôl, gweirglodd (t. 27); llys, llys brenhinol (t. 33); mynydd a nant (t. 33); pant, pant llai na chwm (t. 34); ystrad, dyffryn gwastad ag afon, fel strath yr Alban (t. 41).")
_tm("tm-din", "26", 26, "Din, an ancient word for a fortified hill or camp, from which comes dinas, a fortified town or city.",
    "Din, hen air am fryn caerog neu wersyll, a roes dinas, tref neu ddinas gaerog.")
_tm("tm-hafod", "29–30", 29, "Hafod, haf and bod, the summer dwelling of the farmers on the high pasture.",
    "Hafod, haf a bod, annedd haf y ffermwyr ar y borfa uchel.")
_tm("tm-llan", "30–31", 30, "Llan, first an enclosure (perllan, gwinllan, corlan), later a church with its yard; ‘myned i’r llan’; about 150 churches given to Saint Mary and nearly 100 to Saint Michael; Llandaf on the Taff; the llan, an inn and a few cottages as the start of most villages.",
    "Llan, yn gyntaf tir wedi’i gau (perllan, gwinllan, corlan), wedyn eglwys a’i mynwent; ‘myned i’r llan’; tua 150 o eglwysi i Fair a bron 100 i Fihangel; Llandaf ar afon Taf; y llan, tafarn ac ychydig fythynnod yn ddechrau’r rhan fwyaf o bentrefi.")
_tm("tm-pen", "35", 35, "Pen, the highest part or the extreme end; n becoming m in Pembroke and Pembrey; Penzance, Penrith, and Pencraig and Penpont in the south of Scotland. Pont from the Latin pontem, brought perhaps by the monks; porth perhaps from the Latin porta (p. 36).",
    "Pen, y rhan uchaf neu’r pen eithaf; n yn troi’n m yn Pembroke a Pembre; Penzance, Penrith, a Pencraig a Penpont yn ne’r Alban. Pont o’r Lladin pontem, a ddaeth gyda’r mynaich efallai; porth efallai o’r Lladin porta (t. 36).")
_tm("tm-rhyd", "36", 36, "Rhyd, in its first sense a ford.", "Rhyd, yn ei hystyr gyntaf, man croesi afon.")
_tm("tm-tal", "37", 37, "Tal, an end of a place or the front of a person: Tal-y-bont, the end of the bridge; Taliesin, radiant front.",
    "Tal, pen lle neu dalcen person: Tal-y-bont, pen y bont; Taliesin, talcen disglair.")
_tm("tm-tref", "38", 38, "Tref, first a homestead, then a group of homesteads, then any town or village; ‘myned tua thref’, going home; hendref and hafod; Hydref, October, the harvest season; cantref, a hundred homesteads.",
    "Tref, yn gyntaf cartref, wedyn grŵp o gartrefi, wedyn unrhyw dref neu bentref; ‘myned tua thref’; hendref a hafod; Hydref, tymor y cynhaeaf; cantref, cant o drefi.")
_tm("tm-bodedern", "47", 47, "Bodedern: bod, a dwelling, and Edern, warrior and poet, who built a church there.",
    "Bodedern: bod, annedd, ac Edern, rhyfelwr a bardd, a gododd eglwys yno.")
_tm("tm-gaerwen", "50", 50, "Gaerwen: caer, a fortress, and wen, the feminine form of gwyn, white.",
    "Gaerwen: caer, caer, a wen, ffurf fenywaidd gwyn.")
_tm("tm-aberystwyth", "80", 80, "Aberystwyth: on the meeting of the Ystwyth and the Rheidol, the Ystwyth giving the town its name; its old name Llanbadarn Gaerog.",
    "Aberystwyth: lle mae’r Ystwyth a’r Rheidol yn cwrdd, a’r Ystwyth yn rhoi ei henw i’r dref; ei hen enw Llanbadarn Gaerog.")
_tm("tm-drafach", "103", 103, "Drafach (Drefach): tref, a homestead, and fach from bach, little.", "Drafach (Drefach): tref, cartref, a fach o bach.")
_tm("tm-cardiff", "168", 168, "Cardiff: Kardi in 1126, Kaerdif in King John’s grant of 1205, Kaer Dyf in manuscripts of the 13th to 16th centuries; ‘a fortress on the Taff’.",
    "Caerdydd: Kardi yn 1126, Kaerdif yng ngrant y Brenin John yn 1205, Kaer Dyf mewn llawysgrifau o’r 13eg i’r 16eg ganrif; ‘caer ar afon Taf’.")
_tm("tm-swansea", "205", 205, "Swansea: called Abertawy from its place at the mouth of the Tawe; the English name traced to Sweyn, a Danish leader.",
    "Abertawe: a elwir felly am ei bod ar aber afon Tawe; yr enw Saesneg wedi’i olrhain i Sweyn, arweinydd o Ddenmarc.")
_tm("tm-trefaldwyn", "224", 224, "Trefaldwyn, Baldwin’s town, after the Norman Baldwin who built a castle there.",
    "Trefaldwyn, tref Baldwin, ar ôl y Norman Baldwin a gododd gastell yno.")
_tm("tm-pembroke", "235", 235, "Pembroke: pen, end, and bro, a country; ‘a very proper appellation, since the county forms the west end of Wales’.",
    "Penfro: pen a bro; ‘enw addas iawn, gan mai’r sir yw pen gorllewinol Cymru’.")
_tm("tm-tenby", "253", 253, "Tenby, in Welsh Dinbych y Pysgod: pysgod, fish, added to tell it from its namesake in North Wales; dinbych, the little fortification.",
    "Dinbych-y-pysgod: ychwanegwyd pysgod i’w gwahaniaethu oddi wrth Ddinbych yn y gogledd; dinbych, y gaer fach.")

_P, _B, _W = "p", "b", "w"
REFS = dict(dwb=[], items=[
    (_P, "Thomas Morgan", "The Place-Names of Wales", "second and revised edition, John E. Southall, Newport, 1912",
     "The first full guide to the words in Welsh place-names, county by county. Free to read online.", "Y canllaw llawn cyntaf i’r geiriau mewn enwau lleoedd Cymru, sir wrth sir. Am ddim i’w ddarllen ar-lein.",
     "https://archive.org/details/cu31924028086621"),
    (_B, "Hywel Wyn Owen and Richard Morgan", "Dictionary of the Place-Names of Wales", "Gomer, 2007",
     "The standard work: the meaning and the old spellings of the names of towns, villages and rivers across Wales.", "Y gwaith safonol: ystyr a hen sillafiadau enwau trefi, pentrefi ac afonydd ledled Cymru."),
    (_B, "Hywel Wyn Owen", "The Place-Names of Wales", "University of Wales Press, 1998",
     "A short guide to how Welsh place-names are made and what their words mean.", "Arweiniad byr i sut y lluniwyd enwau lleoedd Cymru a beth yw ystyr eu geiriau."),
    (_B, "Elwyn Davies (ed.)", "A Gazetteer of Welsh Place-Names / Rhestr o Enwau Lleoedd", "University of Wales Press",
     "The standard spellings of the names of Wales, in Cymraeg and English.", "Sillafiadau safonol enwau Cymru, yn Gymraeg ac yn Saesneg."),
    (_W, "Royal Commission on the Ancient and Historical Monuments of Wales", "List of Historic Place Names of Wales", "historicplacenames.rcahmw.gov.uk",
     "Hundreds of thousands of old names from maps and records, with their dates, on a map.", "Cannoedd o filoedd o hen enwau o fapiau a chofnodion, gyda’u dyddiadau, ar fap.",
     "https://historicplacenames.rcahmw.gov.uk/"),
    (_W, "Cymdeithas Enwau Lleoedd Cymru / Welsh Place-Name Society", "Richard Morgan Archive", "cymdeithasenwaulleoedd.cymru",
     "The old spellings of the names of south Wales and Montgomeryshire, each with its source, free to read.", "Hen sillafiadau enwau de Cymru a Sir Drefaldwyn, pob un gyda’i ffynhonnell, am ddim i’w darllen.",
     "https://www.cymdeithasenwaulleoedd.cymru/resources/richard-morgan-archive/"),
])

TEXT_EN = [
    "Every name on the map of Wales is a sentence in Cymraeg. Aberystwyth says where a river meets the sea. Llanfair says that Mary’s church stands here. Caerdydd says there was a fort on the Taf. Long before road signs and printed maps, the Cymry read their land through its names, and most of those names are still in daily use, a thousand years and more after they were first spoken.",
    "The map above puts the towns and villages of Wales side by side. Tap any dot and you will see the place, what its name means, and the name broken into its words, each with its own meaning. Pick a word above the map, such as Llan or Aber, and every place built on that word stays bright while the rest fade, so you can see at a glance how the churches of the saints fill the land, or how the river mouths run around the coast.",
    "Below I explain the words themselves: where they come from, what they first meant, and how they change when they join together. Once you know a dozen of them, you can read almost any road sign in Wales, and a drive across the country becomes a lesson in its history.",
    "A good guide to the words is a book first printed in 1887 by Thomas Morgan of Skewen, The Place-Names of Wales. Its second edition of 1912 opens with a long chapter on the ‘prefixes and suffixes’ that make up the names, explained before the names themselves.[[cite:tm-intro]] I quote him often below. The great modern work is the Dictionary of the Place-Names of Wales by Hywel Wyn Owen and Richard Morgan, and the national List of Historic Place Names now holds more than 715,000 entries from old maps and records.[[cite:pn-govwales-hidden,pn-hpn]]",
    "## Llan: the Church and Its Enclosure",
    "No word is more common on the map of Wales than llan. On this map it begins more names than any other word, and across Wales there are hundreds more, from great towns such as Llanelli and Llandudno to small villages of a chapel and a few farms.",
    "Its first meaning was not a church at all. Thomas Morgan wrote that llan ‘originally signified an inclosure’, a word that was ‘originally applied to an inclosure with or without a building’.[[cite:tm-llan]] The old sense lives on in everyday words: perllan, an orchard, gwinllan, a vineyard, and corlan, a sheepfold, each a piece of ground closed in by a hedge or a wall. When the saints came to build their cells in the 500s and 600s, the ground they closed in for their church and their graves was a llan, and in time the word came to mean the church itself. Morgan noted the saying myned i’r llan, ‘going to church’.[[cite:tm-llan]]",
    "Most llannau carry the name of the saint who founded them, or to whom the church was given. Llanddewi is David’s church, Llanbadarn is Padarn’s, Llanilltud is Illtud’s, and Llangybi is Cybi’s. The most common of all is Llanfair, Mary’s church. Morgan counted about 150 churches and chapels given to Saint Mary across the old dioceses of Wales, and nearly 100 to Saint Michael, whose churches are the many villages called Llanfihangel.[[cite:tm-llan]] Not every llan is named after a person: Llandaf is the church on the river Taf.[[cite:tm-llan]]",
    "Morgan also saw how the llan made the village. ‘The llan, a public house, and a few cottages, formed the nucleus of the majority of our rural villages and parishes,’ he wrote, ‘and when the village or parish became worthy of an appellation, the name of the llan was almost invariably applied to them.’[[cite:tm-llan]] So when you tap a Llan on the map, you are usually looking at a place that began with a saint, perhaps fourteen hundred years ago, and grew up around the church he or she founded.",
    "!! holy-llangelynnin",
    "## Aber: Where the Waters Meet",
    "Aber is the word of the coasts and the valleys. ‘Aber means the mouth of a river,’ wrote Morgan, ‘a particular point at which the lesser water discharges itself into the greater.’ In the old spelling it was aper.[[cite:tm-aber]] An aber can be where a river reaches the sea, as at Aberaeron, Aberteifi and Abertawe, or where one river runs into another, as at Aberdâr, where the Dâr meets the Cynon.[[cite:pn-morgan-aberdar]]",
    "Almost every aber is followed by the name of its river, so the names are a map of the rivers too.[[cite:tm-aber]] Aberystwyth is the mouth of the Ystwyth. Morgan pointed out that the town stands where the Ystwyth and the Rheidol meet, the Ystwyth giving it its name, and that its older name was Llanbadarn Gaerog, ‘walled Llanbadarn’.[[cite:tm-aberystwyth]] Aberdaugleddau, the Welsh name of Milford Haven, is the mouth of the two Cleddau rivers, the Eastern and the Western, which join in the great harbour. Abergwaun, Fishguard, is the mouth of the Gwaun.",
    "The word travelled as far as the Britons did. Morgan found it in Brittany, and in Scotland too, in Aberdeen, Abernethy and Abercorn.[[cite:tm-aber]] Those names are a sign of how far the speech of the Britons once reached, long before there was a border between Wales and England.",
    "!! buil-aberaeron",
    "## Caer and Din: the Forts",
    "Caer means a fort, or the wall around one. Morgan wrote that when the Britons began to build cities ‘they surrounded them by a fortified wall called caer’, and he called the word ‘an historical finger-post’, found in so many Welsh names and a few English ones.[[cite:tm-caer]] Many a caer on the map stands on or beside a Roman fort. Caerllion is the fort of the legion, where the Second Augustan Legion had its fortress. Caerfyrddin keeps the Roman town of Moridunum inside it. Caergybi is Cybi’s fort: the saint built his church inside the walls of a small Roman fort, and the church stands within them still.",
    "Caerdydd, Cardiff, is the fort on the Taf. Morgan followed its spellings through the records: Kardi in 1126, Kaerdif in a grant of King John in 1205, and Kaer Dyf in manuscripts from the 13th to the 16th century. In his view the true meaning was ‘a fortress on the Taff’, and the English Cardiff and the Welsh Caerdydd grew apart from the same old name.[[cite:tm-cardiff]]",
    "The word reaches across the border too. Morgan reminded his readers that Chester was still called Caer, and he listed the old Caer names of Bath, Gloucester, York and London: Caer Badon, Caer Glou, Caer Ebrawc and Caerludd.[[cite:tm-caer]] Cymraeg still calls Gloucester Caerloyw and Bath Caerfaddon. To Morgan the word was ‘a standing proof in England that the dominion of the ancient Cymry was erstwhile considerably more extensive than that of little Wales’.[[cite:tm-caer]]",
    "An older word for a fort is din. Morgan called it ‘an ancient Welsh word for a fortified hill, a camp’, and from it comes dinas, a fortified town or city.[[cite:tm-din]] Dinefwr, the seat of the kings of Deheubarth, has it, and so does Dinas Emrys, the hill fort in Eryri where Gwrtheyrn tried to build his tower. Dinbych means ‘little fort’, and there are two of them: Dinbych in the north, which the English call Denbigh, and Dinbych-y-pysgod, ‘the little fort of the fish’, which they call Tenby. Morgan explained that the fish were added to tell the southern town from its namesake in the north.[[cite:tm-tenby]]",
    "!! place-caerleon",
    "## Tre and Tref: the Homestead and the Town",
    "Tref, often cut short to tre, now means a town, but it began as a single farm. Morgan wrote that tref ‘was the primitive Welsh appellative for a homestead, a dwelling-house’, that in time it came to mean a group of homesteads, and then any gathering of houses, which is why it is found in the names of villages as well as towns.[[cite:tm-tref]] The old sense is alive in everyday speech. Adref means ‘homewards’ and gartref ‘at home’, and Morgan heard myned tua thref, ‘going home’, all over South Wales.[[cite:tm-tref]]",
    "The old life of the farm is in the names as well. The hendref, ‘the old homestead’, was the winter home in the valley, and the hafod, ‘the summer dwelling’, was the house on the high pasture where the family took the cattle each summer.[[cite:tm-hafod]] Morgan wrote that Hydref, October, was the harvest season, the time to gather in the crops and leave the hafod for the hendref. The cantref, a district of the old Welsh kingdoms, was ‘a hundred homesteads’, can tref.[[cite:tm-tref]]",
    "Most tref names carry the name of a person or a river. Trefaldwyn, Montgomery, is Baldwin’s town, after the Norman Baldwin who built a castle there.[[cite:tm-trefaldwyn]] Trefynwy, Monmouth, is the town on the river Mynwy, the Monnow. Treffynnon, Holywell, is the town of the well, the holy well of Saint Gwenffrewi, a place of pilgrimage for more than a thousand years. Tregaron is the town of Saint Caron.",
    "## Pen, Blaen and Tal: Heads and Ends",
    "Pen is the head, and in a place-name it is the top or the end of something. ‘Pen in geographical names means the highest part or the extreme end,’ wrote Morgan, ‘as of a mountain or a field, or a meadow.’[[cite:tm-pen]] Pen y Fan is the top of the peak, the highest mountain in the south of Wales. Penrhyn is a headland. Pen-y-bont ar Ogwr, the Welsh name of Bridgend, is the end of the bridge on the river Ogwr.",
    "Before b and p, the n of pen often became m, and so Penfro became Pembroke in English. Morgan read Penfro as pen, ‘end’, and bro, ‘land’, ‘a very proper appellation, since the county forms the west end of Wales’.[[cite:tm-pembroke]] The same word runs through all the old lands of the Britons. Morgan found it in Penzance in Cornwall, in Penrith in the north of England, and in Pencraig and Penpont in the south of Scotland, where the old British form pen still stands.[[cite:tm-pen]]",
    "Blaen is the head of a valley, where a stream begins. Morgan wrote that it was used for places ‘situated at the extreme end of a valley or near the sources of brooks and rivers’.[[cite:tm-bod]] Blaenau Ffestiniog and Blaenafon both stand high at the valley heads, and Blaenau Gwent is the name of the uplands of Gwent. Tal also means an end, or the front of something. Morgan gave Tal-y-bont, ‘the end of the bridge’, and the name of the great poet Taliesin, ‘radiant brow’.[[cite:tm-tal]]",
    "!! land-pen-y-fan",
    "## Pont, Rhyd and Porth: Crossings and Harbours",
    "Before there were bridges there were fords, and rhyd, a ford, is one of the oldest words on the map. Morgan wrote that rhyd ‘in its primary sense means a ford’.[[cite:tm-rhyd]] Rhydaman, Ammanford, is the ford on the river Aman. Cymraeg even has its own name for an English city that grew up at a ford: Rhydychen, ‘the ford of the oxen’, is Oxford.",
    "Pont, a bridge, came into Cymraeg from the Latin pontem, and Morgan thought the monks, who were great bridge-builders, brought the word with them.[[cite:tm-pen]] Pontypridd is the bridge of the earthen house, Pont-y-tŷ-pridd, and William Edwards’s bridge of 1756 there was the longest single-arch stone bridge in Britain. Pontarddulais is the bridge on the Dulais. Porth means a harbour, or a gateway, and Morgan noted that some traced it to the Latin porta, a gate.[[cite:tm-pen]] Porthmadog is the harbour that William Madocks built, and its name also calls to mind Prince Madog, who sailed west from Wales.",
    "## Cwm, Nant and Bryn: the Words of the Land",
    "A great many names simply describe the ground, and they are as true today as when they were first given. Cwm is a deep valley, ‘a low place enclosed with hills’ in Morgan’s words. Pant is a smaller hollow, and ystrad a broad, flat valley floor with a river through it, the same word, Morgan thought, as the Scottish strath. Dôl is a meadow beside a river, and Dolgellau is one of many. Nant first meant a ravine, and later the stream that runs through it.[[cite:tm-land]] Bryn is a hill, mynydd a mountain, cefn a long ridge, and bwlch a pass through the mountains, ‘a break or breach’.[[cite:tm-land]]",
    "Do the names still fit the land? In 2026 a study of 3,757 Welsh settlements tested exactly that. It found that places named with bryn or mynydd stand on average about 24 metres higher than the ground within a mile and a quarter of them.[[cite:pn-terrain]] The people who named them knew their country well.",
    "## Bod, Llys and Betws: Homes, Courts and Prayer",
    "Bod means a dwelling. Morgan thought it first meant a lord’s house, named after the man who built it, and that in time it came to mean any home.[[cite:tm-bod]] Bodedern on Ynys Môn is the dwelling of Edern, and Morgan writes that Edern was a warrior and a poet who built a church there.[[cite:tm-bodedern]] Llys is a royal court. ‘Llys originally meant a royal court, a palace,’ wrote Morgan.[[cite:tm-land]] The kings and princes of Gwynedd held court at Aberffraw, at Rhosyr and at Garth Celyn, and their llysoedd were the heart of the law and the poetry of Wales.",
    "Betws is one of the hardest words to explain, and Morgan set out ten different ideas about it. The one most people held, he wrote, was the bead-house, a house of prayer. One antiquary he quotes believed that each betws stood on a road to an abbey, where travellers stopped to pray on the way, and Morgan thought the name came into use between the 12th and the 13th centuries.[[cite:tm-betws]] So Betws-y-Coed is the prayer house in the wood. Capel, a chapel, gives Capel Curig, and eglwys, a church, gives Eglwys-fach and many more.",
    "## How the Words Change",
    "One thing puzzles everyone who begins to read Welsh place-names: the words change their first letters. This is mutation, and it is a regular part of Cymraeg. When two words join, the second often softens. Llan and Mair make Llanfair, and Llan and Mihangel make Llanfihangel. After y, ‘the’, a feminine word softens too, so pont becomes y bont, as in Pen-y-bont, and caer becomes y gaer.",
    "The describing word comes after the noun, and after a feminine noun it softens as well. Morgan’s Gaerwen on Ynys Môn is caer and gwen, the feminine form of gwyn, ‘white’.[[cite:tm-gaerwen]] Drefach, which Morgan spells Drafach, is tref and bach, ‘the little homestead’.[[cite:tm-drafach]] So when you see an F, a G or a B at the start of a word inside a name, try the letter M, C or P, and the plain word will often appear.",
    "The cards on the map do this work for you. Each one gives the plain form of the word and says which change made the spelling you see, so Fair is shown as Mair, gaer as caer, and bont as pont.",
    "## Two Names for One Place",
    "Many towns in Wales have two names, one Welsh and one English, and the Welsh name is nearly always the older. Some English names are the Welsh name worn down in other mouths: Cardiff from Caerdydd, Pembroke from Penfro, Denbigh from Dinbych. Others are new names given by Normans or by seafarers. Morgan traced the English name of Swansea to Sweyn, a Danish leader, while to the Cymry the town has always been Abertawe, at the mouth of the Tawe.[[cite:tm-swansea]] Fishguard and Abergwaun, Holyhead and Caergybi, are other such pairs. No Viking kingdom ever took root in Wales, and the seafarers’ names are few, mostly on the headlands and islands a sailor would see from the sea.",
    "The Welsh names have come home, too. Yr Wyddfa, Eryri and Bannau Brycheiniog are the names used for the mountain and the two national parks today, and the old spellings such as Dolgelley and Portmadoc have given way to Dolgellau and Porthmadog. Each one is a small victory for a language that has named this land for fifteen hundred years.",
    "## Reading the Map",
    "Each dot on the map is a town or village, set where it stands. Tap one and its card opens beside the map on a computer, or just below it on a phone, with the Welsh name, the English name where there is one, the meaning, and the name broken into its words. Pick a word from the buttons above the map and every place that uses it stays bright while the rest fade. Where a meaning is argued over, the card says ‘probably’ or gives both meanings, as the standard works do. If the town has a history page of its own, the card takes you there.",
    "For any name that is not on the map, a farm, a field or a street, type it into the decoder on the towns page and it will break the name into its words in the same way. Every name you read is a little piece of the history of Wales, kept alive in the mouths of the people who live there.",
]

TEXT_CY = [
    "Mae pob enw ar fap Cymru yn frawddeg yn Gymraeg. Mae Aberystwyth yn dweud lle mae afon yn cwrdd â’r môr. Mae Llanfair yn dweud bod eglwys Fair yma. Mae Caerdydd yn dweud bod caer ar afon Taf. Ymhell cyn arwyddion ffyrdd a mapiau printiedig, darllenai’r Cymry eu tir drwy ei enwau, ac mae’r rhan fwyaf o’r enwau hynny’n dal ar lafar bob dydd, fil o flynyddoedd a mwy wedi iddynt gael eu dweud gyntaf.",
    "Mae’r map uchod yn gosod trefi a phentrefi Cymru ochr yn ochr. Tapiwch unrhyw ddot ac fe welwch y lle, ystyr ei enw, a’r enw wedi’i rannu’n eiriau, pob un â’i ystyr ei hun. Dewiswch air uwchben y map, fel Llan neu Aber, ac mae pob lle sydd wedi’i godi ar y gair hwnnw’n aros yn olau tra bo’r gweddill yn pylu, fel y gallwch weld ar unwaith sut mae eglwysi’r seintiau’n llenwi’r tir, neu sut mae’r aberoedd yn rhedeg o amgylch yr arfordir.",
    "Isod rwy’n egluro’r geiriau eu hunain: o ble maent yn dod, beth oedd eu hystyr gyntaf, a sut maent yn newid wrth ymuno â’i gilydd. Unwaith y byddwch yn gwybod dwsin ohonynt, gallwch ddarllen bron unrhyw arwydd ffordd yng Nghymru, a daw taith ar draws y wlad yn wers yn ei hanes.",
    "Arweinlyfr da i’r geiriau yw llyfr a argraffwyd gyntaf yn 1887 gan Thomas Morgan o Sgiwen, The Place-Names of Wales. Mae ei ail argraffiad, yn 1912, yn agor â phennod hir ar y ‘rhagddodiaid a’r olddodiaid’ sy’n llunio’r enwau, wedi’u hegluro cyn yr enwau eu hunain.[[cite:tm-intro]] Rwy’n ei ddyfynnu’n aml isod. Y gwaith mawr modern yw Dictionary of the Place-Names of Wales gan Hywel Wyn Owen a Richard Morgan, ac mae’r Rhestr Enwau Lleoedd Hanesyddol genedlaethol bellach yn dal mwy na 715,000 o gofnodion o hen fapiau a chofnodion.[[cite:pn-govwales-hidden,pn-hpn]]",
    "## Llan: yr Eglwys a’i Thir",
    "Nid oes gair mwy cyffredin ar fap Cymru na llan. Ar y map hwn mae’n dechrau mwy o enwau nag unrhyw air arall, ac ar draws Cymru mae cannoedd yn rhagor, o drefi mawr fel Llanelli a Llandudno i bentrefi bach o gapel ac ychydig ffermydd.",
    "Nid eglwys oedd ei ystyr gyntaf o gwbl. Ysgrifennodd Thomas Morgan mai ‘tir wedi’i gau’ oedd ystyr llan yn wreiddiol, gair a ddefnyddid ‘am dir wedi’i gau, gydag adeilad neu hebddo’.[[cite:tm-llan]] Mae’r hen ystyr yn fyw mewn geiriau bob dydd: perllan, gwinllan a corlan, pob un yn ddarn o dir wedi’i gau â gwrych neu fur. Pan ddaeth y seintiau i godi eu celloedd yn y 500au a’r 600au, llan oedd y tir a gaeasant ar gyfer eu heglwys a’u beddau, a chydag amser daeth y gair i olygu’r eglwys ei hun. Nododd Morgan yr ymadrodd myned i’r llan, ‘mynd i’r eglwys’.[[cite:tm-llan]]",
    "Mae’r rhan fwyaf o’r llannau’n dwyn enw’r sant a’u sefydlodd, neu y cysegrwyd yr eglwys iddo. Llanddewi yw eglwys Dewi, Llanbadarn eglwys Padarn, Llanilltud eglwys Illtud, a Llangybi eglwys Cybi. Y mwyaf cyffredin o’r cyfan yw Llanfair, eglwys Fair. Cyfrifodd Morgan tua 150 o eglwysi a chapeli a gysegrwyd i Fair ar draws hen esgobaethau Cymru, a bron 100 i Fihangel Sant, ac eglwysi Mihangel yw’r pentrefi niferus o’r enw Llanfihangel.[[cite:tm-llan]] Nid ar ôl person yr enwir pob llan: Llandaf yw’r eglwys ar afon Taf.[[cite:tm-llan]]",
    "Gwelodd Morgan hefyd sut y gwnaeth y llan y pentref. ‘Y llan, tafarn ac ychydig fythynnod oedd cnewyllyn y rhan fwyaf o’n pentrefi a’n plwyfi gwledig,’ ysgrifennodd, ‘a phan ddaeth y pentref neu’r plwyf yn deilwng o enw, enw’r llan a roddid iddynt bron bob tro.’[[cite:tm-llan]] Felly pan fyddwch yn tapio Llan ar y map, fel arfer rydych yn edrych ar le a ddechreuodd gyda sant, efallai bedwar can mlynedd ar ddeg yn ôl, ac a dyfodd o amgylch yr eglwys a sefydlodd ef neu hi.",
    "!! holy-llangelynnin",
    "## Aber: Lle Mae’r Dyfroedd yn Cwrdd",
    "Aber yw gair yr arfordir a’r cymoedd. ‘Ystyr aber yw ceg afon,’ ysgrifennodd Morgan, ‘y man arbennig lle mae’r dŵr lleiaf yn arllwys i’r mwyaf.’ Yn yr hen sillafiad aper ydoedd.[[cite:tm-aber]] Gall aber fod lle mae afon yn cyrraedd y môr, fel yn Aberaeron, Aberteifi ac Abertawe, neu lle mae un afon yn llifo i un arall, fel yn Aberdâr, lle mae’r Dâr yn cwrdd â’r Cynon.[[cite:pn-morgan-aberdar]]",
    "Daw enw’r afon ar ôl bron pob aber, felly mae’r enwau’n fap o’r afonydd hefyd.[[cite:tm-aber]] Aberystwyth yw aber yr Ystwyth. Nododd Morgan fod y dref yn sefyll lle mae’r Ystwyth a’r Rheidol yn cwrdd, a’r Ystwyth yn rhoi ei henw iddi, ac mai ei hen enw oedd Llanbadarn Gaerog.[[cite:tm-aberystwyth]] Aberdaugleddau yw aber y ddwy afon Cleddau, y Ddwyreiniol a’r Orllewinol, sy’n ymuno yn yr harbwr mawr. Abergwaun yw aber afon Gwaun.",
    "Teithiodd y gair cyn belled â’r Brythoniaid. Fe’i cafodd Morgan yn Llydaw, ac yn yr Alban hefyd, yn Aberdeen, Abernethy ac Abercorn.[[cite:tm-aber]] Mae’r enwau hynny’n arwydd o ba mor bell yr ymestynnai iaith y Brythoniaid ar un adeg, ymhell cyn bod ffin rhwng Cymru a Lloegr.",
    "!! buil-aberaeron",
    "## Caer a Din: y Caerau",
    "Ystyr caer yw amddiffynfa, neu’r mur o’i hamgylch. Ysgrifennodd Morgan, pan ddechreuodd y Brythoniaid godi dinasoedd, ‘iddynt eu hamgylchynu â mur caerog a elwid caer’, a galwodd y gair yn ‘arwyddbost hanesyddol’, a geir mewn cymaint o enwau Cymraeg ac ambell enw Saesneg.[[cite:tm-caer]] Mae llawer caer ar y map yn sefyll ar gaer Rufeinig neu wrth ei hochr. Caerllion yw caer y lleng, lle’r oedd gan yr Ail Leng Awgwstaidd ei chaer. Mae Caerfyrddin yn cadw tref Rufeinig Moridunum o’i mewn. Caergybi yw caer Cybi: cododd y sant ei eglwys o fewn muriau caer Rufeinig fach, ac mae’r eglwys yn dal i sefyll o’u mewn.",
    "Caerdydd yw’r gaer ar afon Taf. Dilynodd Morgan ei sillafiadau drwy’r cofnodion: Kardi yn 1126, Kaerdif mewn grant gan y Brenin John yn 1205, a Kaer Dyf mewn llawysgrifau o’r 13eg i’r 16eg ganrif. Yn ei farn ef, ‘caer ar afon Taf’ oedd y gwir ystyr, a thyfodd Cardiff yn Saesneg a Chaerdydd yn Gymraeg ar wahân o’r un hen enw.[[cite:tm-cardiff]]",
    "Mae’r gair yn cyrraedd dros y ffin hefyd. Atgoffodd Morgan ei ddarllenwyr mai Caer oedd yr enw ar Chester o hyd, a rhestrodd hen enwau Caer Caerfaddon, Caerloyw, Efrog a Llundain: Caer Badon, Caer Glou, Caer Ebrawc a Chaerludd.[[cite:tm-caer]] Mae’r Gymraeg yn dal i alw Gloucester yn Gaerloyw a Bath yn Gaerfaddon. I Morgan roedd y gair yn ‘brawf safadwy yn Lloegr fod tiriogaeth yr hen Gymry gynt yn llawer ehangach na Chymru fach’.[[cite:tm-caer]]",
    "Gair hŷn am gaer yw din. Fe’i galwodd Morgan yn ‘hen air Cymraeg am fryn caerog, gwersyll’, ac ohono daw dinas, tref neu ddinas gaerog.[[cite:tm-din]] Mae i’w gael yn Ninefwr, cartref brenhinoedd Deheubarth, ac yn Ninas Emrys, y fryngaer yn Eryri lle ceisiodd Gwrtheyrn godi ei dŵr. Ystyr Dinbych yw ‘caer fach’, ac mae dwy ohonynt: Dinbych yn y gogledd, a Dinbych-y-pysgod yn y de. Eglurodd Morgan fod y pysgod wedi’u hychwanegu i wahaniaethu rhwng tref y de a’i chyfenw yn y gogledd.[[cite:tm-tenby]]",
    "!! place-caerleon",
    "## Tre a Thref: y Cartref a’r Dref",
    "Tref yw’r gair heddiw am dref, ac fe’i byrheir yn aml i tre, ond fel un fferm y dechreuodd. Ysgrifennodd Morgan mai tref ‘oedd yr hen enw Cymraeg am gartref, tŷ annedd’, i’r gair ddod i olygu grŵp o gartrefi gydag amser, ac wedyn unrhyw gasgliad o dai, a dyna pam y’i ceir yn enwau pentrefi yn ogystal â threfi.[[cite:tm-tref]] Mae’r hen ystyr yn fyw ar lafar. Ystyr adref yw ‘tua thref’ a gartref yw ‘yn y tŷ’, a chlywodd Morgan myned tua thref, ‘mynd adref’, ar hyd a lled y De.[[cite:tm-tref]]",
    "Mae hen fywyd y fferm yn yr enwau hefyd. Yr hendref oedd cartref y gaeaf yn y dyffryn, a’r hafod oedd y tŷ ar y borfa uchel lle’r âi’r teulu â’r gwartheg bob haf.[[cite:tm-hafod]] Ysgrifennodd Morgan mai Hydref oedd tymor y cynhaeaf, yr amser i gasglu’r cnydau a gadael yr hafod am yr hendref. Y cantref, ardal yn yr hen deyrnasoedd Cymreig, oedd ‘cant o drefi’, can tref.[[cite:tm-tref]]",
    "Mae’r rhan fwyaf o enwau tref yn dwyn enw person neu afon. Trefaldwyn yw tref Baldwin, ar ôl y Norman Baldwin a gododd gastell yno.[[cite:tm-trefaldwyn]] Trefynwy yw’r dref ar afon Mynwy. Treffynnon yw tref y ffynnon, ffynnon sanctaidd Gwenffrewi, cyrchfan pererinion ers mwy na mil o flynyddoedd. Tregaron yw tref Caron Sant.",
    "## Pen, Blaen a Thal: Pennau a Therfynau",
    "Pen yw’r pen, ac mewn enw lle dyma ben uchaf neu derfyn rhywbeth. ‘Mewn enwau daearyddol ystyr pen yw’r rhan uchaf neu’r pen eithaf,’ ysgrifennodd Morgan, ‘fel mynydd neu gae, neu ddôl.’[[cite:tm-pen]] Pen y Fan yw pen y copa, mynydd uchaf de Cymru. Penrhyn yw pentir. Pen-y-bont ar Ogwr yw pen y bont ar afon Ogwr.",
    "O flaen b a p, aeth n pen yn m yn aml, ac felly daeth Penfro yn Pembroke yn Saesneg. Darllenodd Morgan Penfro fel pen a bro, ‘enw addas iawn, gan mai’r sir yw pen gorllewinol Cymru’.[[cite:tm-pembroke]] Mae’r un gair yn rhedeg drwy holl hen diroedd y Brythoniaid. Fe’i cafodd Morgan yn Penzance yng Nghernyw, yn Penrith yng ngogledd Lloegr, ac yn Pencraig a Penpont yn ne’r Alban, lle saif yr hen ffurf Frythoneg pen o hyd.[[cite:tm-pen]]",
    "Blaen yw pen cwm, lle mae nant yn tarddu. Ysgrifennodd Morgan y’i defnyddid am leoedd ‘ym mhen eithaf cwm neu ger tarddle nentydd ac afonydd’.[[cite:tm-bod]] Mae Blaenau Ffestiniog a Blaenafon ill dwy’n sefyll yn uchel ym mhen y cwm, a Blaenau Gwent yw enw ucheldir Gwent. Mae tal hefyd yn golygu pen, neu flaen rhywbeth. Rhoddodd Morgan Tal-y-bont, ‘pen y bont’, ac enw’r bardd mawr Taliesin, ‘talcen disglair’.[[cite:tm-tal]]",
    "!! land-pen-y-fan",
    "## Pont, Rhyd a Phorth: Croesfannau a Harbwrs",
    "Cyn bod pontydd roedd rhydau, ac mae rhyd yn un o’r geiriau hynaf ar y map. Ysgrifennodd Morgan mai ‘yn ei hystyr gyntaf, man croesi afon yw rhyd’.[[cite:tm-rhyd]] Rhydaman yw’r rhyd ar afon Aman. Mae gan y Gymraeg hyd yn oed ei henw ei hun ar ddinas yn Lloegr a dyfodd wrth ryd: Rhydychen, ‘rhyd yr ychen’, yw Oxford.",
    "Daeth pont i’r Gymraeg o’r Lladin pontem, a chredai Morgan mai’r mynaich, a oedd yn adeiladwyr pontydd mawr, a ddaeth â’r gair gyda hwy.[[cite:tm-pen]] Pontypridd yw pont y tŷ pridd, a phont William Edwards o 1756 yno oedd y bont garreg un bwa hiraf ym Mhrydain. Pontarddulais yw’r bont ar afon Dulais. Ystyr porth yw harbwr, neu fynedfa, a nododd Morgan fod rhai’n ei olrhain i’r Lladin porta, glwyd.[[cite:tm-pen]] Porthmadog yw’r harbwr a gododd William Madocks, ac mae ei enw hefyd yn dwyn i gof y Tywysog Madog, a hwyliodd tua’r gorllewin o Gymru.",
    "## Cwm, Nant a Bryn: Geiriau’r Tir",
    "Mae llawer iawn o enwau’n disgrifio’r tir yn unig, ac maent mor wir heddiw ag yr oeddent pan gawsant eu rhoi gyntaf. Cwm yw dyffryn dwfn, ‘lle isel wedi’i amgáu gan fryniau’ yng ngeiriau Morgan. Pant yw pant llai, ac ystrad yw llawr dyffryn llydan, gwastad ag afon drwyddo, yr un gair, yn ôl Morgan, â strath yr Alban. Dôl yw gweirglodd wrth afon, ac mae Dolgellau yn un o lawer. Ystyr nant ar y dechrau oedd ceunant, ac yn ddiweddarach y ffrwd sy’n llifo drwyddo.[[cite:tm-land]] Mae bryn a mynydd yn yr enwau hefyd, a cefn, crib hir, a bwlch, ffordd drwy’r mynyddoedd, ‘toriad neu adwy’.[[cite:tm-land]]",
    "A yw’r enwau’n dal i weddu i’r tir? Yn 2026 profodd astudiaeth o 3,757 o aneddiadau yng Nghymru yr union beth hwnnw. Canfu fod lleoedd â bryn neu mynydd yn eu henw yn sefyll ar gyfartaledd tua 24 metr yn uwch na’r tir o fewn milltir a chwarter iddynt.[[cite:pn-terrain]] Roedd y bobl a’u henwodd yn adnabod eu gwlad yn dda.",
    "## Bod, Llys a Betws: Cartrefi, Llysoedd a Gweddi",
    "Ystyr bod yw annedd. Credai Morgan mai tŷ arglwydd oedd ei ystyr gyntaf, wedi’i enwi ar ôl y dyn a’i cododd, ac i’r gair ddod i olygu unrhyw gartref gydag amser.[[cite:tm-bod]] Bodedern ar Ynys Môn yw annedd Edern, a dywed Morgan mai rhyfelwr a bardd oedd Edern a gododd eglwys yno.[[cite:tm-bodedern]] Llys yw llys brenhinol. ‘Ystyr llys yn wreiddiol oedd llys brenhinol, palas,’ ysgrifennodd Morgan.[[cite:tm-land]] Cynhaliodd brenhinoedd a thywysogion Gwynedd eu llys yn Aberffraw, yn Rhosyr ac yng Ngarth Celyn, a’u llysoedd oedd calon cyfraith a barddoniaeth Cymru.",
    "Betws yw un o’r geiriau anoddaf i’w egluro, a gosododd Morgan ddeg syniad gwahanol amdano. Yr un a gredai’r rhan fwyaf, ysgrifennodd, oedd y bead-house Saesneg, tŷ gweddi. Credai un hynafiaethydd a ddyfynnir ganddo fod pob betws yn sefyll ar ffordd i abaty, lle’r arhosai teithwyr i weddïo ar eu taith, a chredai Morgan i’r enw ddod i ddefnydd rhwng y 12fed a’r 13eg ganrif.[[cite:tm-betws]] Felly Betws-y-Coed yw’r tŷ gweddi yn y coed. Mae capel yn rhoi Capel Curig, ac eglwys yn rhoi Eglwys-fach a llawer mwy.",
    "## Sut Mae’r Geiriau’n Newid",
    "Mae un peth yn drysu pawb sy’n dechrau darllen enwau lleoedd Cymru: mae’r geiriau’n newid eu llythrennau cyntaf. Treiglo yw hyn, ac mae’n rhan reolaidd o’r Gymraeg. Pan fydd dau air yn ymuno, mae’r ail yn aml yn meddalu. Mae Llan a Mair yn gwneud Llanfair, a Llan a Mihangel yn gwneud Llanfihangel. Ar ôl y fannod, mae gair benywaidd yn meddalu hefyd, felly mae pont yn troi’n y bont, fel yn Pen-y-bont, a caer yn troi’n y gaer.",
    "Daw’r ansoddair ar ôl yr enw, ac ar ôl enw benywaidd mae’n meddalu hefyd. Mae Gaerwen Morgan ar Ynys Môn yn caer a gwen, ffurf fenywaidd gwyn.[[cite:tm-gaerwen]] Mae Drefach, a sillafa Morgan yn Drafach, yn tref a bach, ‘y dref fach’, y cartref bach.[[cite:tm-drafach]] Felly pan welwch F, G neu B ar ddechrau gair o fewn enw, rhowch gynnig ar M, C neu P, ac yn aml daw’r gair plaen i’r golwg.",
    "Mae’r cardiau ar y map yn gwneud y gwaith hwn i chi. Mae pob un yn rhoi ffurf blaen y gair ac yn dweud pa newid a roes y sillafiad a welwch, felly dangosir Fair fel Mair, gaer fel caer, a bont fel pont.",
    "## Dau Enw ar Un Lle",
    "Mae gan lawer o drefi Cymru ddau enw, un Cymraeg ac un Saesneg, a’r enw Cymraeg yw’r hynaf bron bob tro. Mae rhai enwau Saesneg yn enw Cymraeg wedi’i dreulio mewn genau eraill: Cardiff o Gaerdydd, Pembroke o Benfro, Denbigh o Ddinbych. Mae eraill yn enwau newydd a roddwyd gan y Normaniaid neu gan forwyr. Olrheiniodd Morgan yr enw Saesneg Swansea i Sweyn, arweinydd o Ddenmarc, ond i’r Cymry Abertawe fu’r dref erioed, ar aber afon Tawe.[[cite:tm-swansea]] Mae Abergwaun a Fishguard, Caergybi a Holyhead, yn barau tebyg. Ni wreiddiodd unrhyw deyrnas Lychlynnaidd yng Nghymru erioed, a phrin yw enwau’r morwyr, ar y pentiroedd a’r ynysoedd yn bennaf, y rhai y byddai morwr yn eu gweld o’r môr.",
    "Mae’r enwau Cymraeg wedi dod adref hefyd. Yr Wyddfa, Eryri a Bannau Brycheiniog yw’r enwau a ddefnyddir am y mynydd a’r ddau barc cenedlaethol heddiw, ac mae’r hen sillafiadau fel Dolgelley a Portmadoc wedi ildio i Dolgellau a Porthmadog. Mae pob un yn fuddugoliaeth fach i iaith sydd wedi enwi’r tir hwn ers mil a hanner o flynyddoedd.",
    "## Darllen y Map",
    "Mae pob dot ar y map yn dref neu’n bentref, wedi’i osod lle mae’n sefyll. Tapiwch un ac mae ei gerdyn yn agor wrth ochr y map ar gyfrifiadur, neu ychydig oddi tano ar ffôn, gyda’r enw Cymraeg, yr enw Saesneg lle mae un, yr ystyr, a’r enw wedi’i rannu’n eiriau. Dewiswch air o’r botymau uwchben y map ac mae pob lle sy’n ei ddefnyddio’n aros yn olau tra bo’r gweddill yn pylu. Lle mae dadl am ystyr, mae’r cerdyn yn dweud ‘mae’n debyg’ neu’n rhoi’r ddau ystyr, fel y gwna’r gweithiau safonol. Os oes gan y dref dudalen hanes ei hun, mae’r cerdyn yn mynd â chi yno.",
    "Ar gyfer unrhyw enw nad yw ar y map, fferm, cae neu stryd, teipiwch ef i’r datgodiwr ar dudalen y trefi a bydd yn rhannu’r enw’n eiriau yn yr un ffordd. Mae pob enw a ddarllenwch yn ddarn bach o hanes Cymru, wedi’i gadw’n fyw ar wefusau’r bobl sy’n byw yno.",
]
