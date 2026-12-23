/* Site search: opens from the magnifier in the menu, or by pressing "/". */
(function () {
  var data = null, box = null, last = null, tv = {};
  var cy = function () { return document.documentElement.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  var KIND = { era: ["Age", "Oes"], person: ["Person", "Person"], place: ["Place", "Lle"], event: ["Event", "Digwyddiad"], trail: ["Trail", "Llwybr"], page: ["Page", "Tudalen"], story: ["Long read", "Erthygl"], legend: ["Legend", "Chwedl"],
    ruler: ["King or prince", "Brenin neu dywysog"], term: ["A–Z", "A–Y"], town: ["Town or village", "Tref neu bentref"], battle: ["Battle", "Brwydr"], doc: ["Document", "Dogfen"], question: ["Question", "Cwestiwn"], site: ["Historic site", "Safle hanesyddol"], topic: ["Topic guide", "Canllaw pwnc"], map: ["Map", "Map"], text: ["Old text", "Hen destun"], book: ["Old book", "Hen lyfr"] };
  var norm = function (s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’']/g, "").replace(/-/g, " "); };
  var plain = function (s) { return norm(s).replace(/[^a-z0-9 ]+/g, " ").replace(/\s+/g, " ").trim(); };
  /* Old English spellings and English names, so "Llewellyn", "Glendower" or "Caernarvon" still find the page. Each word also keeps itself. */
  var ALIAS = { ririd: "rhirid", rhiryd: "rhirid", blaidd: "flaidd", vlaidd: "flaidd", llewellyn: "llywelyn", llewelyn: "llywelyn", llewelin: "llywelyn", llywellyn: "llywelyn", llewellin: "llywelyn", glendower: "glyndwr", glendwr: "glyndwr", owen: "owain",
    howel: "hywel", howell: "hywel", hoel: "hywel", griffith: "gruffudd", griffiths: "gruffudd", gruffydd: "gruffudd", gruffyd: "gruffudd", griffin: "gruffudd", rees: "rhys", rice: "rhys", reese: "rhys",
    cadwallader: "cadwaladr", caradoc: "caradog", caractacus: "caradog caratacus", caratacus: "caradog", maximus: "macsen", merlin: "myrddin", gerald: "gerallt", giraldus: "gerallt", david: "dewi", davids: "dewi tyddewi",
    henry: "harri", tudor: "tudur", great: "fawr mawr", good: "dda", taffy: "dewi", boudicca: "buddug", boadicea: "buddug", vortigern: "gwrtheyrn", cunedda: "cunedda",
    cultch: "culhwch", culch: "culhwch", kulhwch: "culhwch", kilhwch: "culhwch", culhwych: "culhwch", eisteddford: "eisteddfod", eistedfod: "eisteddfod", eisteddfodd: "eisteddfod",
    caernarvon: "caernarfon", carnarvon: "caernarfon", conway: "conwy", dolgelley: "dolgellau", llanelly: "llanelli", portmadoc: "porthmadog", aberdovey: "aberdyfi", dovey: "dyfi", towy: "tywi",
    snowdon: "wyddfa eryri", snowdonia: "eryri", anglesey: "mon", cardiff: "caerdydd", swansea: "abertawe", newport: "casnewydd", carmarthen: "caerfyrddin", brecon: "aberhonddu brycheiniog",
    brecknock: "brycheiniog", glamorgan: "morgannwg", powis: "powys", cardigan: "aberteifi ceredigion", pembroke: "penfro", monmouth: "mynwy", denbigh: "dinbych", wrexham: "wrecsam",
    holyhead: "caergybi", neath: "nedd", bridgend: "pen y bont", mold: "wyddgrug", chepstow: "cas gwent", abergavenny: "fenni", welshpool: "trallwng", llandovery: "llanymddyfri",
    beaumaris: "biwmares", builth: "buallt", radnor: "maesyfed", ruthin: "rhuthun", asaph: "llanelwy", milford: "aberdaugleddau", haverfordwest: "hwlffordd", fishguard: "abergwaun",
    tenby: "dinbych pysgod", barmouth: "abermaw", lampeter: "llanbedr", druid: "derwydd", druids: "derwyddon derwydd", bard: "bardd", bards: "beirdd bardd", saint: "sant", saints: "seintiau sant",
    mining: "mine mines miners colliery collieries coal glo", miners: "miner mining colliery coal glowyr", colliery: "collieries pit coal glofa", coalfield: "coal glo maes",
    glo: "glofa glofeydd glowyr glowr", glowyr: "glowr glo", mwyngloddio: "mwynglawdd mwyngloddiau", castles: "castle castell cestyll", cestyll: "castell", women: "woman menywod merched", menywod: "menyw merched",
    law: "cyfraith", laws: "cyfraith cyfreithiau", king: "brenin", prince: "tywysog", castle: "castell", battle: "brwydr", chapel: "capel", welsh: "cymraeg cymru wales", wales: "cymru welsh" };
  /* Family trees write "daughter of" in many ways (site searches, 23 Dec 2026: "gwellian verch"): each is read as "ferch". Never the
     first word, so "ver" or "merch" on its own is still searched as typed. "ap" and "ab" are one word in the same way (AP below). */
  var FERCH = { verch: 1, vch: 1, verz: 1, verc: 1, uerch: 1, vergh: 1, fch: 1, ver: 1, merch: 1 };
  var AP = { ap: "ab", ab: "ap" };
  var otherAp = function (p) { return p.split(" ").map(function (w) { return AP[w] || w; }).join(" "); };
  /* Names people search by that are not in the page's title: that page goes first ("Llewelyn the Last", site searches 29 Nov 2026).
     Keys are the plain words after the old spellings above are put right, with "the" and "of" taken out. */
  var PIN = { "newport shipwreck": "story-newport-ship.html", "newport ship wreck": "story-newport-ship.html", "newport wreck": "story-newport-ship.html", "llongddrylliad casnewydd": "story-newport-ship.html",
    "llywelyn last": "person-llywelyn-ap-gruffudd.html", "llywelyn last prince": "person-llywelyn-ap-gruffudd.html", "last prince": "person-llywelyn-ap-gruffudd.html",
    "last prince wales": "person-llywelyn-ap-gruffudd.html", "llywelyn ein llyw olaf": "person-llywelyn-ap-gruffudd.html", "ein llyw olaf": "person-llywelyn-ap-gruffudd.html",
    "llyw olaf": "person-llywelyn-ap-gruffudd.html", "tywysog olaf": "person-llywelyn-ap-gruffudd.html", "llywelyn olaf": "person-llywelyn-ap-gruffudd.html",
    "llywelyn great": "person-llywelyn-fawr.html", "llywelyn ap iorwerth": "person-llywelyn-fawr.html", "eisteddfod": "story-eisteddfod.html", "yr eisteddfod": "story-eisteddfod.html",
    "llysoedd brenhinol": "royal-palaces.html", "royal palaces": "royal-palaces.html" };   /* the hub before the new "Royal Seats" pages (7 Dec 2026) */
  /* Soft, nasal and aspirate mutations undone, so "Gaerdydd", "Nghymru" or "Fangor" find Caerdydd, Cymru and Bangor. */
  var MUT = [["ngh", "c"], ["mh", "p"], ["nh", "t"], ["ng", "g"], ["ch", "c"], ["ph", "p"], ["th", "t"], ["dd", "d"], ["f", "b m"], ["g", "c"], ["b", "p"], ["d", "t"], ["l", "ll"], ["r", "rh"], ["m", "b"], ["n", "d"], ["", "g"]];
  var unmutate = function (w) {
    var out = [];
    MUT.forEach(function (m) { if (w.indexOf(m[0]) === 0 && w.length > m[0].length + 2) m[1].split(" ").forEach(function (b) { out.push(b + w.slice(m[0].length)); }); });
    return out;
  };
  var edits = function (a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    var prev = [], cur, i, j;
    for (j = 0; j <= b.length; j++) prev[j] = j;
    for (i = 1; i <= a.length; i++) {
      cur = [i]; var best = i;
      for (j = 1; j <= b.length; j++) { cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); if (cur[j] < best) best = cur[j]; }
      if (best > max) return max + 1;
      prev = cur;
    }
    return prev[b.length];
  };
  var vocab = null;
  /* Welsh pages live in cy/ and carry <base href="../">, so a bare "person-x.html" would open the English page.
     Build the Welsh address here, so Enter, a click and "open in new tab" all keep the reader's language. */
  var href = function (u) { return cy() && /^[^:\/?#]+\.html([?#].*)?$/.test(u) ? "cy/" + u.replace(/^index\.html/, "") : u; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var css = ".sx{position:fixed;inset:0;z-index:100;background:color-mix(in srgb,var(--night) 82%,transparent);backdrop-filter:blur(6px);display:flex;justify-content:center;align-items:flex-start;padding:calc(env(safe-area-inset-top,0px) + 8vh) var(--gut-r,16px) 16px var(--gut-l,16px)}" +
    ".sx-panel{width:min(44rem,100%);max-height:80vh;display:grid;grid-template-rows:auto 1fr;grid-template-columns:minmax(0,1fr);background:var(--slate);border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.5)}" +
    ".sx-top{display:flex;gap:.6rem;align-items:center;padding:.8rem 1rem;border-bottom:1px solid var(--line)}.sx-top svg{width:1.2rem;height:1.2rem;color:var(--muted);flex:none}" +
    ".sx-top input{flex:1;min-width:0;background:none;border:0;color:var(--ink);font:inherit;font-size:1.15rem;padding:.4rem 0;outline:none}" +
    ".sx-close{background:none;border:1px solid var(--line);color:var(--muted);border-radius:8px;padding:.25rem .55rem;font:500 .75rem var(--f-mono);cursor:pointer}" +
    ".sx-list{list-style:none;margin:0;padding:.4rem;overflow:auto}.sx-list ul{list-style:none;margin:0;padding:0}.sx-list a{display:grid;gap:.15rem;padding:.7rem .8rem;border-radius:10px;text-decoration:none;color:var(--ink);border-left:3px solid var(--c)}" +
    ".sx-list .sx-empty a{display:inline;padding:0;border:0;border-radius:0;color:var(--ink);text-decoration:underline;text-underline-offset:3px}.sx-list .sx-empty a:hover{background:none}" +
    ".sx-list a:hover,.sx-list a:focus,.sx-list a[aria-selected=true]{background:var(--slate-2);outline:none}.sx-list a:focus-visible,.sx-close:focus-visible{outline:2px solid var(--ink);outline-offset:-2px}" +
    ".sx-sr{position:absolute;width:1px;height:1px;margin:-1px;padding:0;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}.sx-list b{font-weight:600}" +
    ".sx-meta{font:500 .72rem var(--f-mono);color:var(--muted);letter-spacing:.04em;text-transform:uppercase}.sx-b{font-size:.9rem;color:var(--muted);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}" +
    ".sx-empty{padding:1.2rem;color:var(--muted)}" +
    ".sx-sec{padding:.7rem .8rem .3rem}.sx-h{margin:0 0 .5rem;font:500 .72rem var(--f-mono);color:var(--muted);letter-spacing:.06em;text-transform:uppercase}" +
    ".sx-recent{display:grid;gap:.1rem}.sx-list .sx-recent a{display:block;padding:.5rem .7rem;border-left:3px solid var(--gold,#c9a14a);font-weight:500}" +
    ".sx-chips,.sx-browse{display:flex;flex-wrap:wrap;gap:.45rem}" +
    ".sx-lang{margin-left:.4rem;font:500 .68rem var(--f-mono);color:var(--muted);border:1px solid var(--line);border-radius:4px;padding:0 .3rem}" +
    ".sx-clear{margin:.3rem 0 0;background:none;border:0;padding:.4rem 0;min-height:44px;color:var(--muted);font:inherit;font-size:.85rem;text-decoration:underline;cursor:pointer}.sx-clear:hover{color:var(--ink)}" +
    ".sx-chips button{font:inherit;font-size:.92rem;color:var(--ink);background:var(--slate-2);border:1px solid var(--line);border-radius:999px;padding:.4rem .85rem;cursor:pointer}" +
    ".sx-chips button:hover,.sx-chips button:focus-visible{border-color:var(--ink);outline:none}" +
    ".sx-list .sx-browse a{display:inline-block;padding:.35rem .1rem;border:0;border-radius:0;font-size:.95rem;color:var(--ink);text-decoration:underline;text-underline-offset:3px;text-decoration-color:var(--line);margin-right:.6rem}" +
    ".sx-list .sx-browse a:hover{background:none;text-decoration-color:var(--ink)}.sx-tip{font-size:.88rem;padding-top:.6rem}" +
    ".sx-f{display:flex;flex-wrap:wrap;gap:.4rem;padding:.5rem .8rem .3rem}.sx-f button{font:inherit;font-size:.85rem;color:var(--ink);background:none;border:1px solid var(--line);border-radius:999px;padding:.3rem .7rem;cursor:pointer}" +
    ".sx-f button[aria-pressed=true]{background:var(--ink);color:var(--night);border-color:var(--ink)}.sx-f button .n{opacity:.7;margin-left:.3rem;font-size:.78rem}" +
    ".sx-start{margin:.2rem 0 .4rem;padding:.3rem 0 .4rem;border-bottom:1px solid var(--line)}.sx-start .sx-h{padding:.4rem .8rem 0;margin-bottom:.2rem}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);

  /* Two steps (site review, 4 Dec 2026, item 13): search-core.json (every title, address and kind, about a third of the
     words) comes first and search works on titles at once; search-text.json (the descriptions) follows straight after, and
     the results shown are worked out again when it arrives. search.json still holds everything in one file. */
  /* Fresh after every publish (evening site check, 4 Dec 2026, item 1): both files carry the same release mark "v". The titles
     are always asked for fresh (the browser checks for a newer copy); the descriptions are asked for under that mark, so a
     copy from another release is never joined to these titles. A tab left open over 20 minutes checks again when search opens,
     and a failed description download tries twice more. */
  var loading = null, full = null, ver = "", at = 0, textFailed = false, trying = false;
  var loadFailed = null;   // set while the search index has failed to load: draws the message with its Try again button
  function prep(x) {
    /* punctuation counts as a space, as in what is typed, so "XC–CIV" and "(Caniadau" hold whole words (outside review, 7 Dec 2026, item 4) */
    x.n = plain(x.t + " " + x.c); x.n += " " + x.n.replace(/ /g, ""); x.m = plain(x.b[0] + " " + x.b[1] + " " + x.y[0] + " " + (x.a || ""));
  }
  /* A download that hangs on a weak phone signal is given up after `ms` (Ifan, 7 Dec 2026: search sat on "Loading…" on 4G),
     so the reader gets "Try again" instead of waiting for ever. */
  function get(u, how, ms) {
    var o = how ? { cache: how } : {}, ac = ms && window.AbortController ? new AbortController() : null, t = 0;
    if (ac) { o.signal = ac.signal; t = setTimeout(function () { ac.abort(); }, ms); }
    return fetch(u, o).then(function (r) { if (!r.ok) { var er = new Error("status " + r.status); er.server = true; throw er; } return r.json(); })
      .then(function (j) { clearTimeout(t); return j; }, function (er) { clearTimeout(t); throw er; });
  }
  /* The titles as they should be (Ifan, 23 Dec 2026, items 20 and 21): anything else, even if it is valid JSON, counts as a failed
     download, so the reader gets "Try again" and never an endless "Loading…". A single damaged row is left out; its place in the
     list is kept (x.i), so every other page still gets its own description. */
  function rowOk(r) { return Array.isArray(r) && typeof r[0] === "string" && typeof r[1] === "string" && typeof r[2] === "string" && typeof r[3] === "string" && !!r[3] && Array.isArray(r[4]); }
  function rowsOf(j) {
    if (Array.isArray(j)) j = { v: "", r: j };
    if (!j || typeof j.v !== "string" || !Array.isArray(j.r) || !j.r.some(rowOk)) throw new Error("bad search data");
    return j;
  }
  function texts(d, v, tries) {
    return get("search-text.json?v=" + encodeURIComponent(v), tries >= 2 ? undefined : "reload", 60000).then(function (j) {
      var bs = Array.isArray(j) ? j : j && j.b;
      if (!Array.isArray(bs) || (Array.isArray(j) ? "" : j.v) !== v || bs.length !== d.rows) throw new Error("release mismatch");
      return bs;
    }).then(function (bs) {
      if (data !== d) return d;   // a newer release has arrived meanwhile
      d.forEach(function (x) { var b = bs[x.i]; x.b = Array.isArray(b) ? [String(b[0] || ""), String(b[1] || "")] : ["", ""]; prep(x); });
      /* the descriptions are in: show the results again, unless the reader has moved into them */
      var f = document.activeElement, onTry = trying && (!f || f === document.body || f.classList.contains("sx-text"));   // after "Try again" the focus is on its button (review list 9, no. 225)
      trying = false;
      if (box && !box.hidden && box.querySelector("input").value.trim() && (onTry || f === box.querySelector("input"))) { render(true); if (onTry) box.querySelector("input").focus(); }
      return d;
    }, function () {
      if (data !== d) return d;   // a newer release has arrived meanwhile: its own descriptions are on their way
      if (tries > 0) return new Promise(function (ok) { setTimeout(ok, 2500); }).then(function () { return texts(d, v, tries - 1); });
      /* titles still work without the descriptions; the results say so, with a button to try again */
      textFailed = true;
      if (box && !box.hidden && box.querySelector("input").value.trim()) { render(true); var b2 = trying && box.querySelector(".sx-text"); if (b2) b2.focus(); }
      trying = false;
      return d;
    });
  }
  function take(j, later) {
    j = rowsOf(j);
    var v = {}, tv2 = {};
    var d = [];
    j.r.forEach(function (r, i) {
      if (!rowOk(r)) return;
      var x = { i: i, k: rank[r[0]] === undefined ? "page" : r[0], t: r[1], c: r[2], u: r[3], y: [String(r[4][0] || ""), String(r[4][1] || "")], e: r[5], b: ["", ""] };
      if (r[6]) x.w = r[6]; if (r[7]) x.a = r[7]; d.push(x);
    });
    d.rows = j.r.length;
    d.forEach(function (x) {
      prep(x);
      x.n.split(" ").forEach(function (w) { if (w.length > 3) v[w] = 1; });
      x.tt = [" " + plain(x.t) + " ", " " + plain(x.c) + " "];
      (x.tt[0] + x.tt[1]).split(" ").forEach(function (w) { if (w) tv2[w] = (tv2[w] || 0) + 1; });
    });
    tv = tv2; vocab = Object.keys(v); data = d; ver = j.v; at = Date.now(); textFailed = false;
    full = later ? null : texts(d, j.v, 2);   // a kept copy waits for the fresh titles before asking for its descriptions
    return d;
  }
  function load() {
    if (data) {
      if (Date.now() - at > 12e5 && !loading) {   // an old tab: look for a newer release, keep the old one meanwhile
        at = Date.now();
        get("search-core.json", "no-cache").then(function (j) {
          if (rowsOf(j).v === ver) return;
          take(j);
          if (box && !box.hidden && box.querySelector("input").value.trim()) render(true);
        }, function () {});
      }
      return Promise.resolve(data);
    }
    if (loading) return loading;
    /* Phones (Ifan, 7 Dec 2026): the copy of the titles kept from an earlier visit (sw.js keeps it) is used at once, so search
       works straight away on a slow signal; the fresh copy is still asked for, and replaces it when it is from a newer release. */
    var saved = window.caches && caches.match ? caches.match("/search-core.json").then(function (r) { return r ? r.json() : null; }).catch(function () { return null; }) : Promise.resolve(null);
    var fresh = get("search-core.json", "no-cache", 25000).then(rowsOf);   // damaged titles fail here, like a failed download
    loading = new Promise(function (ok, no) {
      var done = false;
      saved.then(function (j) { if (j && !done && !data) { try { take(j, true); done = true; ok(data); } catch (e) {} } });
      fresh.then(function (j) {
        if (!data || j.v !== ver) {
          var was = done; take(j);
          if (was && box && !box.hidden && box.querySelector("input").value.trim()) render(true);
        } else if (!full) full = texts(data, ver, 2);
        if (!done) { done = true; ok(data); }
      }).catch(function (er) { if (!done) { done = true; no(er); } else if (!full) full = texts(data, ver, 2); });   // no signal: the kept copy's own descriptions
    }).then(function (d) { loading = null; return d; }, function (er) { loading = null; throw er; });
    return loading;
  }
  var rank = { person: 0, ruler: 0.5, place: 1, town: 1, battle: 1, term: 1.5, question: 1.5, doc: 1.5, topic: 1.5, era: 2, story: 2, legend: 2, site: 2.5, trail: 3, page: 3, map: 3, event: 4, text: 2, book: 2 };
  var WB = {};
  function wb(t, w) {
    var r = WB[w] || (WB[w] = [new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "([^a-z0-9]|$)"), new RegExp("(^|[^a-z0-9])" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "[a-z]{0,5}([^a-z0-9]|$)")]);
    return r[0].test(t) ? 3 : r[1].test(t) ? 0.5 : -1;
  }
  var WEAK = 0.25;
  function score(x, alts) {  // alts: the spellings one query word may take; best one counts
    var best = -1;
    alts.forEach(function (w, i) {
      /* "ap" and "ab" as part of a name count only as whole words, never the start of "Aberffraw" or "April" */
      if (alts.whole <= i) { var a = (" " + x.n + " ").indexOf(" " + w + " ") >= 0 ? 12 : wb(x.m, w) === 3 ? 3 : -1; if (a > best) best = a; return; }
      /* a whole word counts most; a short word (3 letters or fewer) at the start of a longer one counts little, so "glo" finds
         coal before Cyngen Glodrydd (outside review, 28 Nov 2026, item 9) */
      var s = (" " + x.n + " ").indexOf(" " + w + " ") >= 0 ? 12 : (x.n.indexOf(w) === 0 || x.n.indexOf(" " + w) >= 0) ? (w.length > 3 ? 10 : 1.5) : x.n.indexOf(w) >= 0 ? (w.length > 3 ? WEAK : -1) : x.m.indexOf(w) < 0 ? -1 : w.length > 3 ? [WEAK, 2, 3][wb(x.m, w) === 3 ? 2 : wb(x.m, w) > 0 ? 1 : 0] : wb(x.m, w);
      /* only inside another word ("shop" in "bishops", "hop" in "Hopcyn") is WEAK: such pages are shown only when no page has
         the word whole or at the start of a word (second 30 Nov 2026 review, item 5) */
      /* a short word in the description counts only as a whole word (3), or a short word starting with it (0.5, "glofa", "glowyr"): "glo" no longer
         brings in every page with "gloyw" or "glodforir" inside a word (outside review, 29 Nov 2026, item 3) */
      if (s > best) best = s;
    });
    return best;
  }
  /* Titles that match what was typed come first (Ifan, 18 Nov 2026): the exact title, then a title starting with it,
     then the words together in the title, then the words in the same order. Checked on the English and Welsh titles. */
  function inOrder(t, ws) {
    var at = 0;
    for (var i = 0; i < ws.length; i++) { var j = t.indexOf(" " + ws[i] + (ws[i].length > 3 ? "" : " "), at); if (j < 0) return false; at = j + ws[i].length + 1; }   // a short word must be a whole word ("glo" is not Glodrydd)
    return true;
  }
  function titleBonus(x, phrases) {
    var got = x.tt.map(function (t) {
      var best = 0;
      t = t.replace(/^ (the|y|yr) /, " ");   // "The Royal Palaces of Wales" starts with "royal palaces" (second 30 Nov 2026 review)
      phrases.forEach(function (p) {
        var b = t === " " + p + " " ? 60 : t.indexOf(" " + p + " ") === 0 ? 40 : t.indexOf(" " + p + " ") > 0 ? 25 : inOrder(t, p.split(" ")) ? 8 : 0;
        if (b > best) best = b;
      });
      return best;
    });
    return Math.max(got[0], got[1]) + (got[0] && got[1] ? 1 : 0);  // a match in both languages wins a tie
  }
  /* Pages with every word come first; when only a few have them all, pages missing one word follow (outside review,
     28 Nov 2026, item 3: "coal mining" had found only two pages) */
  function run(groups, phrases) {
    var full = [], part = [];
    data.forEach(function (x) {
      var s = 0, miss = 0, weak = false;
      for (var i = 0; i < groups.length; i++) { var g = score(x, groups[i]); if (g < 0) { miss++; if (miss > 1 || groups.length < 2) return; } else { s += g; if (g <= WEAK) weak = true; } }
      x._tb = titleBonus(x, phrases);
      (miss ? part : full).push([s + x._tb - rank[x.k] * 0.1, x, weak]);
    });
    /* exact title first, then a whole word, then the start of a word; a page matched only inside other words comes in only
       when no page matches better (Welsh mutations and spelling slips are tried before this, in search()) */
    var strong = function (r) { return !r[2]; };
    if (full.some(strong)) { full = full.filter(strong); part = part.filter(strong); }
    var by = function (a, b) { return b[0] - a[0]; };
    full.forEach(function (r) { r[1]._part = false; });
    full.sort(by); if (full.length < 12) { part.sort(by); part.forEach(function (r) { r[1]._part = true; }); full = full.concat(part); }
    return full.map(function (r) { return r[1]; });
  }
  function hits(alts) { if (!data) return true; for (var i = 0; i < data.length; i++) if (score(data[i], alts) >= 0) return true; return false; }
  /* A slip in a name not yet typed in full ("gwenhwa" for Gwenhwyfar, "edy" for Ednyfed; site searches, 23 Dec 2026): the word is
     held against the first letters of the words in titles, the first letter always the same. Three letters are too few to allow
     more than one letter left out. The nearest wins, then the word in most titles. */
  function begun(w, max) {
    var best = null, bd = max + 1;
    Object.keys(tv).forEach(function (v) {
      if (v[0] !== w[0] || v.length <= w.length) return;
      var more = v.slice(0, w.length + 1), d = edits(w, more, 1);
      if (w.length > 3) d = Math.min(d, edits(w, v.slice(0, w.length), 1));
      if (d < bd || (d === bd && best && tv[v] > tv[best])) { bd = d; best = v; }
    });
    return best && bd <= max ? [best, bd] : null;
  }
  var vague = false;  // the search held only joining words
  var fixed = null;  // the spelling search used instead of what was typed, shown above the results
  var missed = null;  // [words that matched nothing, words searched instead]
  function search(q) {
    fixed = null; missed = null;
    var words = plain(q).split(" ").filter(function (w, i, a) { return w && a.indexOf(w) === i; }); if (!words.length) return [];
    vague = false;
    if (words.length > 2) words = words.filter(function (w) { return w !== "and" && w !== "ac" && w !== "a"; });
    if (!words.length) { vague = true; return []; }   /* only joining words ("and ac a"): nothing to find, and the reader is told (review list 8, no. 175) */   /* "cybi and tudno" finds both saints: a joining word between names is not a word to find (19 Dec 2026) */   /* a word typed twice is one word to find */  /* "Glyndŵr?" and "\"Glyndŵr\"" find the same as Glyndŵr (site review, 4 Dec 2026) */
    var groups = words.map(function (w, i) {
      var a = [w];
      if (AP[w]) { a.push(AP[w]); a.whole = i === words.length - 1 ? 1 : 0; return a; }   // the last word may be unfinished: "ab" on the way to "Aberystwyth"
      if (i && FERCH[w]) return [w, "ferch"];
      if (ALIAS[w]) a = a.concat(ALIAS[w].split(" ")); return a;
    });
    var swapped = [], rep = words.map(function (w, i) { return i && FERCH[w] ? "ferch" : w; });   /* the whole phrase as searched, each slip put right (review list 6, no. 104) */
    groups = groups.map(function (alts, gi) {
      if (alts.whole >= 0) return alts;
      if (hits(alts)) return alts.concat(unmutate(alts[0]).filter(function (u) { return tv[u]; }));  // "Fangor" also finds Bangor
      var w = alts[0], um = unmutate(w).filter(function (u) { return w.length > 3 ? hits([u]) : tv[u]; });
      if (um.length) { swapped.push(um[0]); rep[gi] = um[0]; return um; }
      if (w.length < 3) { alts.dead = 1; return alts; }
      var max = w.length >= 6 ? 2 : 1, near = null, nd = max + 1, bg;
      if (w.length > 3) vocab.forEach(function (v) { var d = edits(w, v, max); if (d < nd) { nd = d; near = v; } });
      if (nd > 1 && (bg = begun(w, 1))) near = bg[0];
      if (near) { swapped.push(near); rep[gi] = near; return [near]; }
      alts.dead = 1; return alts;
    });
    if (swapped.length) fixed = rep.filter(function (w, i) { return !groups[i].dead; }).join(" ");
    /* a word that matches nothing at all is left out, and the results say so (outside recheck, 8 Dec 2026: "abcdefxyz castle") */
    var live = groups.filter(function (a) { return !a.dead; });
    if (live.length && live.length < groups.length) {
      missed = [words.filter(function (w, i) { return groups[i].dead; }).join(" "), live.map(function (a) { return a[0]; }).join(" ")];
      words = words.filter(function (w, i) { return !groups[i].dead; }); groups = live; q = words.join(" ");
    }
    var typed = plain(q), meant = plain(groups.map(function (a, i) { return a[0] !== words[i] || a.whole >= 0 ? a[0] : a[1] || a[0]; }).join(" "));
    meant = meant.replace(/ (the|of) /g, " ");  // "Llewellyn the Great" means Llywelyn Fawr
    var phrases = [typed, meant], w0 = typed.split(" ")[0];
    unmutate(w0).forEach(function (u) { phrases.push(u + typed.slice(w0.length)); });  // "Lywelyn ap Gruffudd" means Llywelyn
    phrases = phrases.concat(phrases.map(otherAp));   // "Llywelyn ab Gruffudd" is Llywelyn ap Gruffudd
    var pin = PIN[meant] || PIN[meant.replace(/ ab /g, " ap ")] || PIN[typed] || PIN[meant.replace(/^(the|yr|y) /, "")];
    var out = run(groups, phrases);
    if (pin) { var at = -1; for (var i = 0; i < data.length; i++) if (data[i].u === pin) { at = i; break; }
      if (at >= 0) out = [data[at]].concat(out.filter(function (x) { return x !== data[at]; })); }
    return out;
  }
  /* ---------- before anything is typed: recent pages, things to try, and ways to browse (Ifan, 17 Nov 2026) ---------- */
  var RECENT = "hc-recent";
  function recent() { try { var r = JSON.parse(localStorage.getItem(RECENT) || "[]"); return Array.isArray(r) ? r : []; } catch (e) { return []; } }
  /* Remember this page (address and title, on this device only) so it can be offered next time search opens. */
  (function () {
    /* only the site's own name at the very end is taken off; the rest of the title stays, " · " and all (review list 9, no. 227) */
    var p = location.pathname, t = String(document.title || "").replace(/\s*·\s*(History of Wales|Hanes Cymru)\s*$/, "").trim();
    if (!t || p === "/" || p === "/cy/" || /^\/(cy\/)?(index\.html)?$/.test(p) || /^(Page not found|Heb ddod o hyd)/.test(t) || !document.querySelector("h1")) return;
    var r = recent().filter(function (x) { return x && x.p !== p; });
    r.unshift({ p: p, t: t });
    try { localStorage.setItem(RECENT, JSON.stringify(r.slice(0, 7))); } catch (e) {}
  })();
  /* Words to try: each one is a search, so a tap fills the box and shows what search can do. */
  var TRY = [["Coal mining", "Glo"], ["Welsh castles", "Cestyll Cymru"], ["Owain Glyndŵr", "Owain Glyndŵr"], ["Llywelyn", "Llywelyn"], ["Hywel Dda", "Hywel Dda"], ["Arthur", "Arthur"], ["Women", "Menywod"], ["Rugby", "Rygbi"],
    ["Mabinogion", "Mabinogi"], ["Saint David", "Dewi Sant"], ["Merthyr", "Merthyr"], ["Tryweryn", "Tryweryn"], ["1282", "1282"]];
  var BROWSE = [["browse.html", "Browse everything, A to Z", "Pori popeth, A i Y"], ["topics.html", "Browse by topic", "Pori fesul pwnc"], ["wales-in-10.html", "Wales in 10 minutes", "Cymru mewn 10 munud"], ["timeline.html", "Timeline", "Llinell amser"], ["people.html", "People", "Pobl"], ["map.html", "Map", "Map"], ["stories.html", "Long reads", "Erthyglau"], ["a-z.html", "A–Z of words", "Geiriau A–Y"], ["towns.html", "Towns and villages", "Trefi a phentrefi"]];
  function start() {
    var here = location.pathname, out = "", r = recent().filter(function (x) { return x.p !== here; }).slice(0, 5);
    if (r.length) out += '<div class="sx-sec"><p class="sx-h" id="sx-rh">' + T("Pages you looked at recently", "Tudalennau a welsoch yn ddiweddar") + '</p><ul class="sx-recent" id="sx-res" role="listbox" aria-labelledby="sx-rh">' +
      /* each says which language it is in, and the list can be cleared on a shared computer (review list 6, nos. 106 and 107) */
      r.map(function (x, i) { var c = /^\/cy(\/|$)/.test(x.p); return '<li role="none"><a href="' + esc(x.p) + '" id="sx-o' + i + '" role="option" aria-selected="false" lang="' + (c ? "cy" : "en") + '">' + esc(x.t) + ' <small class="sx-lang" aria-label="' + (c ? T("in Cymraeg", "yn Gymraeg") : T("in English", "yn Saesneg")) + '">' + (c ? "CY" : "EN") + "</small></a></li>"; }).join("") + "</ul>" +
      '<button type="button" class="sx-clear" data-clear-recent>' + T("Clear recent pages", "Clirio’r tudalennau diweddar") + "</button></div>";
    out += '<div class="sx-sec"><p class="sx-h">' + T("Try searching for", "Rhowch gynnig ar chwilio am") + '</p><div class="sx-chips">' +
      TRY.map(function (w) { var q = T(w[0], w[1]); return '<button type="button" data-q="' + esc(q) + '">' + esc(q) + "</button>"; }).join("") + "</div></div>";
    out += '<div class="sx-sec"><p class="sx-h">' + T("Or browse", "Neu bori") + '</p><div class="sx-browse">' +
      BROWSE.map(function (b) { return '<a href="' + esc(href(b[0])) + '">' + esc(T(b[1], b[2])) + "</a>"; }).join("") + "</div></div>";
    out += '<div class="sx-empty sx-tip">' + T("Search covers every person, place, castle, town, battle, event, saint and word on the site. Spelling slips, old spellings like ‘Llewellyn’ or ‘Caernarvon’ and Welsh mutations like ‘Nghymru’ all work.",
      "Mae’r chwilio’n cynnwys pob person, lle, castell, tref, brwydr, digwyddiad, sant a gair ar y wefan. Mae camsillafu, hen sillafiadau fel ‘Llewellyn’ neu ‘Caernarvon’ a threigladau fel ‘Nghymru’ i gyd yn gweithio.") + "</div>";
    return out;
  }
  /* 40 results at a time, with a "Show more" button for the rest (site check 27 Nov 2026) */
  var SHOW = 40, lastQ = "";
  /* Filters on the results by kind, All first (outside navigation review, Ifan 28 Nov 2026, item 8) */
  var FILT = [["", "All", "Y cyfan"], ["over", "Overviews", "Trosolygon", ["topic", "story", "era", "page", "map", "trail", "term", "question"]], ["people", "People", "Pobl", ["person", "ruler"]],
    ["places", "Places", "Lleoedd", ["place", "town", "site"]], ["events", "Events", "Digwyddiadau", ["event", "battle", "doc"]], ["books", "Books", "Llyfrau", ["text", "book", "legend"]]];
  var kf = "";
  function inF(x, f) { if (!f) return true; var g = FILT.filter(function (z) { return z[0] === f; })[0]; return !!g && (g[3].indexOf(x.k) >= 0 || (f === "books" && !!x.w && x.w[0] === "Books and authors")); }   /* writers are people, and under Books too (review list 8, no. 171) */
  /* "Start here" for a broad search (item 6): the topic guide and the best long read or age among the results, so "coal" leads with Industry and Work */
  function starters(all) {
    if (all[0] && all[0]._tb >= 40) return [];   // the title itself was typed ("Royal Palaces", "Museums"): that page stays first
    if (all.length < 12 || ["person", "ruler", "place", "town", "battle", "site", "text", "book"].indexOf(all[0].k) >= 0) return [];   // a name was searched: it stays first
    var out = [], take = function (ks) { for (var i = 0; i < all.length && i < 150; i++) if (!all[i]._part && ks.indexOf(all[i].k) >= 0 && out.indexOf(all[i]) < 0) { out.push(all[i]); return; } };   /* "Start here" only from pages with every word (no. 103) */
    take(["story"]); take(["topic"]); take(["era"]);
    return out.slice(0, 3);
  }
  function item(x, i) {
    var lab = x.w ? esc(T(x.w[0], x.w[1])) : T(KIND[x.k][0], KIND[x.k][1]);   // the kind once: never "Topic guide · Topic guide" (item 14)
    return '<li role="none"><a href="' + esc(href(x.u)) + '" data-u="' + esc(x.u) + '" id="sx-o' + i + '" role="option" aria-selected="' + (i === 0) + '" data-era="' + x.e + '"><span class="sx-meta">' + lab + (x.y[0] && norm(T(x.y[0], x.y[1])) !== norm(lab) ? " · " + esc(T(x.y[0], x.y[1])) : "") + "</span><b>" + esc(T(x.t, x.c)) + '</b><span class="sx-b">' + esc(T(x.b[0], x.b[1])) + "</span></a></li>";
  }
  function render(keep) {
    var q = box.querySelector("input").value, list = box.querySelector(".sx-list");
    if (!keep || q !== lastQ) SHOW = 40;
    lastQ = q;
    /* the result the reader picked with the arrow keys stays picked, by its address, when the list is drawn again as
       more results or their descriptions arrive (outside audit, 11 Dec 2026); by data-u, as the page rewrites href afterwards */
    var was = keep ? box.querySelector(".sx-list a[role=option][aria-selected=true]") : null, wasH = was ? was.getAttribute("data-u") : "";
    /* a result that had the keyboard focus (Tab) gets it back after the list is redrawn, or the box does if it has gone (review list 3, no. 51) */
    var fe = keep && document.activeElement && list.contains(document.activeElement) ? document.activeElement.closest("a[data-u]") : null, feU = fe ? fe.getAttribute("data-u") : "", feY = list.scrollTop;
    say(""); active(-1);
    if (!q.trim()) { list.innerHTML = start(); sync(); return; }
    if (!data && loadFailed) { loadFailed(); return; }   // the index failed to load: keep the message and Try again until a real retry starts (outside review, Ifan 22 Dec 2026)
    if (!data) { list.innerHTML = '<div class="sx-empty">' + T("Loading…", "Yn llwytho…") + "</div>"; sync(); return; }  // typed before the index arrived: load() renders again
    var found = search(q), counts = FILT.map(function (f) { return found.filter(function (x) { return inF(x, f[0]); }).length; });
    if (kf && !counts[FILT.map(function (f) { return f[0]; }).indexOf(kf)]) kf = "";   // nothing of that kind for these words: show all
    var all = found.filter(function (x) { return inF(x, kf); }), top = kf ? [] : starters(all);
    all = top.concat(all.filter(function (x) { return top.indexOf(x) < 0; }));
    var r = all.slice(0, SHOW), left = all.length - r.length;
    var chips = (found.length > 5 || kf) ?   // a filter that is on keeps its buttons, so it can always go back to All
      '<div class="sx-f" role="group" aria-label="' + T("Show only", "Dangos dim ond") + '">' + FILT.map(function (f, j) {
      return counts[j] || !f[0] ? '<button type="button" data-kf="' + f[0] + '" aria-pressed="' + (kf === f[0]) + '">' + T(f[1], f[2]) + '<span class="n">' + counts[j] + "</span></button>" : "";
    }).join("") + "</div>" : "";
    var miss = missed && r.length ? T("No match for “" + missed[0] + "”: showing results for “" + missed[1] + "”", "Dim canlyniad i “" + missed[0] + "”: yn dangos canlyniadau i “" + missed[1] + "”") : "";
    list.innerHTML = chips + (miss ? '<div class="sx-empty sx-miss">' + esc(miss) + "</div>" : "") + (fixed && r.length ? '<div class="sx-empty">' + T("Showing results for", "Yn dangos canlyniadau ar gyfer") + " <b>" + esc(fixed) + "</b></div>" : "") + (r.length ? '<ul id="sx-res" role="listbox" aria-label="' + T("Results", "Canlyniadau") + '">' + r.map(function (x, i) {
      var h = "";
      if (top.length && i === 0) h = '<li class="sx-start" role="presentation"><p class="sx-h">' + T("Start here", "Dechrau yma") + "</p></li>";
      if (top.length && i === top.length) h = '<li class="sx-start" role="presentation"><p class="sx-h">' + T("All results", "Pob canlyniad") + "</p></li>";
      /* pages that miss one of the words come after the full matches, under their own heading (review list 6, no. 103) */
      if (x._part && i >= top.length && (i === top.length || !r[i - 1]._part) && q.trim().split(/\s+/).length > 1) h += '<li class="sx-start" role="presentation"><p class="sx-h">' + (i === 0 ? T("No page has every word. Related results", "Does dim tudalen â phob gair. Canlyniadau cysylltiedig") : T("Related results, without every word", "Canlyniadau cysylltiedig, heb bob gair")) + "</p></li>";
      return h + item(x, i);
    }).join("") + "</ul>" : vague ? '<div class="sx-empty">' + T("Try a more specific search: a name, a place or a year.", "Rhowch gynnig ar chwiliad mwy penodol: enw, lle neu flwyddyn.") + "</div>" : '<div class="sx-empty">' + T("Nothing found. Try a shorter word, or look in the <a href=\"a-z.html\">A–Z</a> or the <a href=\"questions.html\">quick answers</a>.", "Dim byd wedi’i ganfod. Rhowch gynnig ar air byrrach, neu edrychwch yn yr <a href=\"cy/a-z.html\">A–Y</a> neu’r <a href=\"cy/questions.html\">atebion cyflym</a>.") + "</div>") +
      (textFailed ? '<div class="sx-empty">' + T("Titles only: the descriptions couldn’t load.", "Teitlau’n unig: nid oedd y disgrifiadau’n gallu llwytho.") + ' <button type="button" class="btn sx-text">' + T("Try again", "Rhoi cynnig arall arni") + "</button></div>" : "") +
      (left > 0 ? '<div class="sx-empty"><button type="button" class="btn sx-more">' + T("Show " + Math.min(left, 40) + " more of " + all.length, "Dangos " + Math.min(left, 40) + " arall o " + all.length) + "</button></div>" : "");
    var tb = list.querySelector(".sx-text");
    if (tb) tb.onclick = function () { textFailed = false; trying = true; tb.disabled = true; full = texts(data, ver, 1); };
    var mb = list.querySelector(".sx-more");
    if (mb) mb.onclick = function () {
      var at = SHOW; SHOW += 40; render(true);
      var nx = box.querySelector("#sx-o" + at); if (nx) { active(at); nx.focus(); }
    };
    sync();
    if (r.length && !keep) active(0);
    else if (r.length && wasH) {
      var now = [].slice.call(list.querySelectorAll("a[role=option]")), j = now.findIndex(function (a) { return a.getAttribute("data-u") === wasH; });
      active(j >= 0 ? j : 0);
    }
    if (feU) {
      var back = [].slice.call(list.querySelectorAll("a[data-u]")).filter(function (a) { return a.getAttribute("data-u") === feU; })[0];
      list.scrollTop = feY;
      try { (back || box.querySelector("input")).focus({ preventScroll: !!back }); } catch (e) {}
    }
    say((miss ? miss + ". " : "") + (all.length ? T(all.length === 1 ? "1 result" : all.length + " results" + (left > 0 ? ", showing " + r.length : ""), all.length === 1 ? "1 canlyniad" : all.length + " canlyniad" + (left > 0 ? ", yn dangos " + r.length : "")) : T("Nothing found", "Dim byd wedi’i ganfod")));
  }
  /* The box says it is open, and points at the list, only while a list of results is there (outside recheck, 8 Dec 2026) */
  function sync() {
    var inp = box.querySelector("input"), on = !box.hidden && !!box.querySelector("#sx-res");
    inp.setAttribute("aria-expanded", String(on));
    if (on) inp.setAttribute("aria-controls", "sx-res"); else { inp.removeAttribute("aria-controls"); inp.removeAttribute("aria-activedescendant"); }
  }
  /* For screen readers: the input points at the highlighted result, and the number of results is read out. */
  function active(i) {
    var inp = box.querySelector("input"), links = box.querySelectorAll(".sx-list a[role=option]");
    [].forEach.call(links, function (a, j) { a.setAttribute("aria-selected", String(j === i)); });
    if (i >= 0 && links[i]) inp.setAttribute("aria-activedescendant", links[i].id); else inp.removeAttribute("aria-activedescendant");
  }
  var sayT = null;
  function say(t) { var el = box.querySelector(".sx-sr"); clearTimeout(sayT); sayT = setTimeout(function () { el.textContent = t; }, t ? 400 : 0); }
  /* Everything Tab can reach inside the box, in order. */
  function tabbables() { return [].slice.call(box.querySelectorAll("input,button,a[href]")).filter(function (el) { return el.offsetParent !== null || el === document.activeElement; }); }
  var shut = [];  // the rest of the page, made inert while search is open
  /* Count the words people search for in GoatCounter ("search: <words>"), once per word per page view, never who searched. */
  var qT, qSent = {};
  function logQ() {
    clearTimeout(qT); qT = 0;
    var q = box ? box.querySelector("input").value.toLowerCase().replace(/\s+/g, " ").trim().slice(0, 60) : "";
    /* never count anything personal (review list 5, no. 65): email addresses, phone numbers, postcodes and long numbers are
       cut out before the words are counted; the rest of the search is kept */
    q = q.replace(/\S+@\S+/g, "").replace(/\+?\d(?:[\s()-]?\d){9,}/g, "").replace(/\b[a-z]{1,2}\d[a-z\d]?\s*\d[a-z]{2}\b/g, "").replace(/\d{5,}/g, "").replace(/\s+/g, " ").trim();
    if (q.length < 2 || qSent[q]) return;
    qSent[q] = 1;
    try { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "search: " + q, title: "Site search" + (cy() ? " (CY)" : ""), event: true }); } catch (e) {}
  }
  /* someone who leaves the page, or puts the browser away, before the second and a half is up: the search is still counted (Ifan, 22 Dec 2026) */
  function leaving() { if (qT) logQ(); }
  window.addEventListener("pagehide", leaving);
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") leaving(); });
  function open() {
    if (box && !box.hidden) { box.querySelector("input").focus(); return; }  // already open ("/" pressed on Close or a result): opening again would lose what to give back on close
    last = document.activeElement;
    if (!box) {
      box = document.createElement("div"); box.className = "sx"; box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true");
      box.innerHTML = '<div class="sx-panel"><div class="sx-top"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>' +
        '<input type="search" autocomplete="off" spellcheck="false" role="combobox" aria-autocomplete="list" aria-expanded="false"><button type="button" class="sx-close" aria-keyshortcuts="Escape"></button></div>' +
        '<div class="sx-list" id="sx-list"></div><p class="sx-sr" role="status" aria-live="polite"></p></div>';
      document.body.appendChild(box);
      var inp = box.querySelector("input");
      inp.addEventListener("input", function () { render(); clearTimeout(qT); qT = setTimeout(logQ, 1500); });
      inp.addEventListener("keydown", function (ev) {
        var links = [].slice.call(box.querySelectorAll(".sx-list a[role=option]")), i = links.findIndex(function (a) { return a.getAttribute("aria-selected") === "true"; });
        if (ev.key === "ArrowDown" || ev.key === "ArrowUp") { ev.preventDefault(); if (!links.length) return; i = i < 0 ? (ev.key === "ArrowDown" ? 0 : links.length - 1) : (i + (ev.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;   /* first Up: the last one; first Down: the first (review list 6, no. 105) */ active(i); links[i].scrollIntoView({ block: "nearest" }); }
        if (ev.key === "Enter") logQ();
        if (ev.key === "Enter" && links.length && (inp.value.trim() || i >= 0)) { ev.preventDefault(); var to = links[Math.max(0, i)].href; close(); location.href = to; }
      });
      /* A result that has focus (reached with Tab): the arrows move between results, and up from the first goes back to the box. */
      box.querySelector(".sx-list").addEventListener("keydown", function (ev) {
        if (ev.key !== "ArrowDown" && ev.key !== "ArrowUp") return;
        var links = [].slice.call(box.querySelectorAll(".sx-list a[role=option]")), i = links.indexOf(document.activeElement);
        if (i < 0) return; ev.preventDefault();
        if (ev.key === "ArrowUp" && i === 0) { box.querySelector("input").focus(); return; }
        var n = links[Math.min(links.length - 1, i + (ev.key === "ArrowDown" ? 1 : -1))]; n.focus(); active(links.indexOf(n));
      });
      box.addEventListener("click", function (ev) {
        if (ev.target.closest("[data-clear-recent]")) { try { localStorage.setItem(RECENT, "[]"); } catch (e) {} var sec = ev.target.closest(".sx-sec"); if (sec) sec.parentNode.removeChild(sec); inp.focus(); return; }
      });
      box.addEventListener("click", function (ev) { var kb = ev.target.closest("[data-kf]"); if (kb) { kf = kb.getAttribute("data-kf"); render(); inp.focus(); return; } var chip = ev.target.closest("[data-q]"); if (chip) { inp.value = chip.getAttribute("data-q"); inp.focus(); render(); logQ(); return; }   /* a suggested search counts when it is tapped (Ifan, 22 Dec 2026) */
         if (ev.target === box || ev.target.closest(".sx-close")) close(); else if (ev.target.closest(".sx-list a")) { logQ(); setTimeout(close, 0); } });
      /* Keep keyboard focus inside the search box while it is open: Tab and Shift+Tab go round its own controls. */
      box.addEventListener("keydown", function (ev) {
        /* Escape closes only the top window, search, and focus goes back to where it was; it goes no further, so a chapter or the
           Menu underneath stays open until a second Escape (review list 9, 2nd list no. 11) */
        if (ev.key === "Escape") { ev.preventDefault(); ev.stopPropagation(); close(); return; }
        if (ev.key !== "Tab") return;
        var t = tabbables(); if (!t.length) return;
        var i = t.indexOf(document.activeElement);
        if (ev.shiftKey && i <= 0) { ev.preventDefault(); t[t.length - 1].focus(); }
        else if (!ev.shiftKey && (i < 0 || i === t.length - 1)) { ev.preventDefault(); t[0].focus(); }
      });
      /* If focus still escapes (a screen reader, or a click on the page behind), bring it back. */
      document.addEventListener("focusin", function (ev) { if (!box.hidden && !box.contains(ev.target)) box.querySelector("input").focus(); });
    }
    var inp = box.querySelector("input"), x = box.querySelector(".sx-close");
    box.setAttribute("aria-label", T("Search the site", "Chwilio’r wefan"));
    inp.placeholder = T("Search the history of Wales", "Chwilio hanes Cymru"); inp.setAttribute("aria-label", T("Search the history of Wales", "Chwilio hanes Cymru"));
    x.textContent = T("Close", "Cau"); x.setAttribute("aria-label", T("Close search", "Cau’r chwilio")); x.title = T("Close search (Esc)", "Cau’r chwilio (Esc)");
    shut = [].filter.call(document.body.children, function (el) { return el !== box && !el.inert; });
    shut.forEach(function (el) { el.inert = true; });
    box.hidden = false; document.body.style.overflow = "hidden"; inp.focus(); inp.select();
    /* the suggestions show straight away, before the search index has loaded (outside navigation review, Ifan 28 Nov 2026: the panel was empty at first) */
    if (!inp.value.trim()) box.querySelector(".sx-list").innerHTML = start();
    sync();
    /* a failed load says what went wrong and offers to try again (site check, 26 Nov 2026): offline only when the browser is offline */
    (function tryLoad() {
      loadFailed = null;
      load().then(function () { render(); }, function () {
        loadFailed = function () {
        var off = navigator.onLine === false, li = box.querySelector(".sx-list");
        li.innerHTML = '<div class="sx-empty">' + (off ? T("You seem to be offline, so search can’t load.", "Mae’n ymddangos eich bod all-lein, felly nid yw’r chwilio’n gallu llwytho.")
          : T("Search couldn’t load just now.", "Nid oedd y chwilio’n gallu llwytho ar hyn o bryd.")) + ' <button type="button" class="btn sx-retry">' + T("Try again", "Rhoi cynnig arall arni") + "</button></div>";
        sync(); var b = li.querySelector(".sx-retry"); if (b) b.addEventListener("click", function () { li.innerHTML = '<div class="sx-empty">' + T("Loading…", "Yn llwytho…") + "</div>"; sync(); tryLoad(); });
        };
        loadFailed();
      });
    })();
  }
  function close() { if (!box || box.hidden) return; box.hidden = true; sync(); document.body.style.overflow = ""; shut.forEach(function (el) { el.inert = false; }); shut = []; if (last && last.focus) last.focus(); }
  /* For other pages' own code, such as the page-not-found page, which searches the words in a broken address (Ifan, 17 Nov 2026). */
  window.HCsearch = {
    find: function (q) { return load().then(function () { return full; }).then(function () { return search(q); }); },
    open: function (q) { open(); if (q) box.querySelector("input").value = q; },
    kind: function (k) { return KIND[k] ? T(KIND[k][0], KIND[k][1]) : ""; },
    href: href, esc: esc, T: T
  };
  document.addEventListener("click", function (ev) { if (ev.target.closest("[data-search]")) open(); });
  document.addEventListener("pointerdown", function (ev) { if (ev.target.closest && ev.target.closest("[data-search]")) load().catch(function () {}); }, { passive: true });   // a head start before the click
  document.addEventListener("keydown", function (ev) {
    if (ev.key === "/" && !/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName) && !ev.metaKey && !ev.ctrlKey) { ev.preventDefault(); open(); }
  });
})();
