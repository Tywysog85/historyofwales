/* The castles of Wales map (castles.html).
   Data comes from build.py as window.CASTLES:
     c  rows [q, en, cy, x, y, group, kind, date, area, lat, lon, hasStory]   x, y in map units (600 x 671, as src/geo/map.json)
     d  details by Wikidata id {b, bc (built by), n, nc (note), l (links), ph (photo url, file page, credit en, credit cy)}
     k  kinds {kind: [en, cy, about en, about cy]}   g groups [[en, cy, colour]]   la areas [[en, cy]]
   The picture under the dots is src/static/relief-1200.webp (relief-3600.webp once you zoom in), baked by tools/bake_relief.py. */
(function () {
  "use strict";
  var D = window.CASTLES || window.CMAP;   // window.CMAP: the same map with other sites (sites.html), see build.py and src/refpages.py
  var TX = D.t || {}, HI0 = D.hi0 !== false, HP = D.hp || "castle-";
  function tx(k, en, c) { var o = TX[k]; return o ? bi(o[0], o[1]) : bi(en, c); }
  var map = document.getElementById("cm-map");
  if (!D || !map) return;
  var NS = "http://www.w3.org/2000/svg";
  var W = D.W, H = D.H;
  var rows = D.c, N = rows.length;
  var html = document.documentElement;
  function cy() { return html.classList.contains("cy"); }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function bi(en, c, tag) { tag = tag || "span"; if (c == null || c === en) return esc(en); return "<" + tag + ' class="l-en" lang="en">' + esc(en) + "</" + tag + "><" + tag + ' class="l-cy" lang="cy">' + esc(c) + "</" + tag + ">"; }
  function cyDate(s) { return (D.dc && D.dc[s]) || String(s || "").replace(/c\. /g, "tua "); }   // Welsh dates come from build.py (castle_date_cy)
  function el(tag, attrs, parent) { var n = document.createElementNS(NS, tag); for (var a in attrs) n.setAttribute(a, attrs[a]); if (parent) parent.appendChild(n); return n; }

  /* ---------- the picture ---------- */
  var svg = el("svg", { viewBox: "0 0 " + W + " " + H, role: "img", "aria-label": D.aria || "Map of Wales with castles" });
  svg.setAttribute("preserveAspectRatio", "xMidYMid meet");
  var defs = el("defs", {}, svg);
  var glow = el("radialGradient", { id: "cm-sel" }, defs);
  el("stop", { offset: "0", "stop-color": "#fff", "stop-opacity": ".55" }, glow);
  el("stop", { offset: "1", "stop-color": "#fff", "stop-opacity": "0" }, glow);
  el("rect", { x: -W, y: -H, width: W * 3, height: H * 3, fill: "#121a2a" }, svg);
  el("image", { href: "relief-1200.webp", x: 0, y: 0, width: W, height: H, preserveAspectRatio: "none" }, svg);
  var hi = el("image", { x: 0, y: 0, width: W, height: H, preserveAspectRatio: "none" }, svg);
  el("path", { d: D.counties, fill: "none", stroke: "rgba(236,233,225,.16)", "stroke-width": ".6", "vector-effect": "non-scaling-stroke", "stroke-dasharray": "3 3" }, svg);
  var gLayer = [];
  var order = D.order || [4, 3, 2, 1, 0];          // draw the red Welsh-built dots on top
  var groupsG = el("g", {}, svg);
  order.forEach(function (gi) { gLayer[gi] = el("g", { "data-g": gi }, groupsG); });
  var dots = new Array(N);
  var BIG = [];
  for (var i = 0; i < N; i++) {
    var r = rows[i], g = r[5];
    var big = (HI0 && g === 0) || r[11] === 1;
    BIG[i] = big;
    var c = el("circle", { cx: r[3], cy: r[4], r: 1, fill: D.g[g][2], stroke: HI0 && g === 0 ? "#f6d77a" : "rgba(10,12,20,.75)" }, gLayer[g]);
    dots[i] = c;
  }
  var selG = el("g", { "pointer-events": "none" }, svg);
  var selHalo = el("circle", { r: 0, fill: "url(#cm-sel)", opacity: 0 }, selG);
  var selRing = el("circle", { r: 0, fill: "none", stroke: "#fff", "stroke-width": "1", opacity: 0 }, selG);
  var youG = el("g", { "pointer-events": "none", opacity: 0 }, svg);
  var youDot = el("circle", { r: 2, fill: "#4da3ff", stroke: "#fff" }, youG);
  var labels = el("g", { class: "cm-labels", "pointer-events": "none" }, svg);
  map.insertBefore(svg, map.firstChild);

  /* ---------- view: pan and zoom by moving the viewBox ---------- */
  var vb = { x: 0, y: 0, w: W, h: H };
  var MINW = 22;
  var shown = D.g.map(function () { return true; });
  function aspect() { var b = map.getBoundingClientRect(); return b.width && b.height ? b.height / b.width : H / W; }
  function fit() {
    // keep the whole of Wales in view at the widest zoom, whatever the box shape
    var a = aspect();
    if (H / W > a) { vb.h = H; vb.w = H / a; } else { vb.w = W; vb.h = W * a; }
    vb.x = (W - vb.w) / 2; vb.y = (H - vb.h) / 2;
  }
  function maxW() { var a = aspect(); return H / W > a ? H / a : W; }
  function clamp() {
    var a = aspect(), mw = maxW();
    vb.w = Math.max(MINW, Math.min(mw, vb.w)); vb.h = vb.w * a;
    var padX = vb.w * .35, padY = vb.h * .35;
    if (vb.w >= mw - .01) { vb.x = (W - vb.w) / 2; vb.y = (H - vb.h) / 2; return; }
    vb.x = Math.max(-padX, Math.min(W - vb.w + padX, vb.x));
    vb.y = Math.max(-padY, Math.min(H - vb.h + padY, vb.y));
  }
  var raf = 0, labelT = 0;
  function apply() {
    raf = 0;
    svg.setAttribute("viewBox", vb.x.toFixed(2) + " " + vb.y.toFixed(2) + " " + vb.w.toFixed(2) + " " + vb.h.toFixed(2));
    var px = vb.w / Math.max(1, map.clientWidth);      // map units per screen pixel
    var zoom = maxW() / vb.w;
    var boost = Math.pow(zoom, .45);
    for (var i = 0; i < N; i++) {
      var rr = (BIG[i] ? (HI0 && rows[i][5] === 0 ? 5 : 4.2) : 3) * boost * px;
      dots[i].setAttribute("r", rr.toFixed(3));
      dots[i].setAttribute("stroke-width", ((HI0 && rows[i][5] === 0 ? 1.4 : .8) * px).toFixed(3));
    }
    if (sel >= 0) { var s0 = 5 * boost * px; selRing.setAttribute("r", (s0 + 4 * px).toFixed(3)); selRing.setAttribute("stroke-width", (2 * px).toFixed(3)); selHalo.setAttribute("r", (s0 * 4).toFixed(3)); }
    youDot.setAttribute("r", (6 * px).toFixed(3)); youDot.setAttribute("stroke-width", (2 * px).toFixed(3));
    if (zoom > 2.2 && !hi.getAttribute("href")) hi.setAttribute("href", "relief-3600.webp");
    clearTimeout(labelT); labelT = setTimeout(drawLabels, 120);
    hint.classList.toggle("off", zoom > 1.05);
  }
  function redraw() { if (!raf) raf = requestAnimationFrame(apply); }
  function drawLabels() {
    while (labels.firstChild) labels.removeChild(labels.firstChild);
    var px = vb.w / Math.max(1, map.clientWidth), zoom = maxW() / vb.w;
    if (zoom < 2.4) return;
    var fs = 12.5 * px, all = zoom > 7, c = cy(), placed = [], n = 0;
    var cand = [];
    for (var i = 0; i < N; i++) {
      var r = rows[i];
      if (!shown[r[5]]) continue;
      if (r[3] < vb.x || r[3] > vb.x + vb.w || r[4] < vb.y || r[4] > vb.y + vb.h) continue;
      if (!all && !BIG[i]) continue;
      cand.push(i);
    }
    cand.sort(function (a, b) { return (BIG[b] - BIG[a]) || (rows[a][5] - rows[b][5]); });
    for (var k = 0; k < cand.length && n < 90; k++) {
      var j = cand[k], rw = rows[j], name = c ? rw[2] : rw[1];
      var w = name.length * fs * .52, x = rw[3] + 7 * px, y = rw[4] + fs * .35;
      var clash = placed.some(function (p) { return x < p[2] && x + w > p[0] && y - fs < p[3] && y > p[1]; });
      if (clash) continue;
      placed.push([x, y - fs, x + w, y]);
      var t = el("text", { x: x.toFixed(2), y: y.toFixed(2), "font-size": fs.toFixed(3), "stroke-width": (3 * px).toFixed(3) }, labels);
      t.textContent = name; n++;
    }
  }
  function toMap(cx, cyy) {
    var b = map.getBoundingClientRect();
    return { x: vb.x + (cx - b.left) / b.width * vb.w, y: vb.y + (cyy - b.top) / b.height * vb.h };
  }
  function zoomAt(f, cx, cyy) {
    var p = cx == null ? { x: vb.x + vb.w / 2, y: vb.y + vb.h / 2 } : toMap(cx, cyy);
    var nw = Math.max(MINW, Math.min(maxW(), vb.w / f)), k = nw / vb.w;
    vb.x = p.x - (p.x - vb.x) * k; vb.y = p.y - (p.y - vb.y) * k; vb.w = nw; vb.h = nw * aspect();
    clamp(); redraw();
  }
  var anim = 0;
  function flyTo(x, y, w, ms) {
    cancelAnimationFrame(anim);
    var a = aspect(), from = { x: vb.x, y: vb.y, w: vb.w }, to = { w: Math.max(MINW, Math.min(maxW(), w)) };
    to.x = x - to.w / 2; to.y = y - to.w * a / 2;
    var t0 = performance.now(), dur = matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : (ms || 700);
    (function step(now) {
      var t = dur ? Math.min(1, (now - t0) / dur) : 1, e = t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
      vb.w = from.w + (to.w - from.w) * e; vb.h = vb.w * a;
      vb.x = from.x + (to.x - from.x) * e; vb.y = from.y + (to.y - from.y) * e;
      clamp(); apply();
      if (t < 1) anim = requestAnimationFrame(step);
    })(t0);
  }

  /* ---------- pointer: drag, pinch, tap ---------- */
  var hint = document.getElementById("cm-hint");
  var pts = {}, start = null, moved = 0, last = null, pinch = null;
  map.addEventListener("pointerdown", function (ev) {
    if (ev.target.closest && ev.target.closest(".cm-zoom")) return;
    map.setPointerCapture(ev.pointerId);
    pts[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
    var ids = Object.keys(pts);
    if (ids.length === 1) { start = { x: ev.clientX, y: ev.clientY, t: Date.now() }; moved = 0; last = { x: ev.clientX, y: ev.clientY }; }
    if (ids.length === 2) { var a = pts[ids[0]], b = pts[ids[1]]; pinch = { d: Math.hypot(a.x - b.x, a.y - b.y), w: vb.w }; moved = 99; }
    cancelAnimationFrame(anim);
  });
  map.addEventListener("pointermove", function (ev) {
    if (!pts[ev.pointerId]) return;
    pts[ev.pointerId] = { x: ev.clientX, y: ev.clientY };
    var ids = Object.keys(pts);
    if (ids.length === 2 && pinch) {
      var a = pts[ids[0]], b = pts[ids[1]], d = Math.hypot(a.x - b.x, a.y - b.y);
      var mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      zoomAt(vb.w / (pinch.w * pinch.d / d), mx, my);
      return;
    }
    if (ids.length === 1 && last) {
      var dx = ev.clientX - last.x, dy = ev.clientY - last.y;
      moved += Math.abs(dx) + Math.abs(dy);
      var bx = map.getBoundingClientRect();
      vb.x -= dx / bx.width * vb.w; vb.y -= dy / bx.height * vb.h;
      last = { x: ev.clientX, y: ev.clientY };
      clamp(); redraw();
    }
  });
  function up(ev) {
    if (!pts[ev.pointerId]) return;
    delete pts[ev.pointerId];
    var ids = Object.keys(pts);
    if (ids.length < 2) pinch = null;
    if (ids.length === 1) { last = pts[ids[0]]; return; }
    if (ev.type === "pointerup" && start && moved < 8 && Date.now() - start.t < 600) tapAt(ev.clientX, ev.clientY);
    start = null; last = null;
  }
  map.addEventListener("pointerup", up);
  map.addEventListener("pointercancel", up);
  map.addEventListener("wheel", function (ev) {
    ev.preventDefault();
    zoomAt(Math.pow(1.0018, -ev.deltaY * (ev.deltaMode === 1 ? 30 : 1)), ev.clientX, ev.clientY);
  }, { passive: false });
  map.addEventListener("dblclick", function (ev) { ev.preventDefault(); zoomAt(2, ev.clientX, ev.clientY); });
  map.addEventListener("keydown", function (ev) {
    var s = vb.w * .12, k = ev.key;
    if (k === "+" || k === "=") zoomAt(1.5); else if (k === "-" || k === "_") zoomAt(1 / 1.5);
    else if (k === "ArrowLeft") { vb.x -= s; clamp(); redraw(); } else if (k === "ArrowRight") { vb.x += s; clamp(); redraw(); }
    else if (k === "ArrowUp") { vb.y -= s; clamp(); redraw(); } else if (k === "ArrowDown") { vb.y += s; clamp(); redraw(); }
    else return;
    ev.preventDefault();
  });
  document.getElementById("cm-in").addEventListener("click", function () { zoomAt(1.8); });
  document.getElementById("cm-out").addEventListener("click", function () { zoomAt(1 / 1.8); });
  document.getElementById("cm-home").addEventListener("click", function () { var w0 = maxW(); flyTo(W / 2, H / 2, w0); });
  function tapAt(cx, cyy) {
    var b = map.getBoundingClientRect(), best = -1, bd = 22;
    for (var i = 0; i < N; i++) {
      var r = rows[i];
      if (!shown[r[5]]) continue;
      var sx = b.left + (r[3] - vb.x) / vb.w * b.width, sy = b.top + (r[4] - vb.y) / vb.h * b.height;
      var d = Math.hypot(sx - cx, sy - cyy) - (BIG[i] ? 3 : 0);
      if (d < bd) { bd = d; best = i; }
    }
    if (best >= 0) select(best, false);
  }

  /* ---------- the card ---------- */
  var card = document.getElementById("cm-card");
  var sel = -1;
  function kmFrom(lat1, lon1, lat2, lon2) {
    var R = 6371, t = Math.PI / 180, a = Math.sin((lat2 - lat1) * t / 2), o = Math.sin((lon2 - lon1) * t / 2);
    return 2 * R * Math.asin(Math.sqrt(a * a + Math.cos(lat1 * t) * Math.cos(lat2 * t) * o * o));
  }
  function select(i, fly) {
    sel = i; nearOn = false;
    var r = rows[i], d = D.d[r[0]] || {}, g = D.g[r[5]], k = D.k[r[6]] || D.k[""];
    selG.setAttribute("transform", "translate(" + r[3] + " " + r[4] + ")");
    selRing.setAttribute("opacity", 1); selHalo.setAttribute("opacity", 1);
    var h = "";
    if (d.ph) h += '<figure class="cm-photo"><img src="' + esc(d.ph[0]) + '" alt="' + esc(r[1]) + '" decoding="async" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').remove()"><figcaption><a href="' + esc(d.ph[1]) + '" target="_blank" rel="noopener">' + bi(d.ph[2], d.ph[3]) + "</a></figcaption></figure>";
    h += '<p class="eyebrow cm-g" style="--gc:' + g[2] + '"><i></i>' + bi(g[0], g[1]) + "</p>";
    h += "<h2>" + bi(r[1], r[2]) + "</h2>";
    if (r[1] !== r[2]) h += '<p class="cm-alt">' + bi(r[2], r[1]) + "</p>";
    h += '<dl class="cm-facts">';
    if (d.b) h += "<dt>" + bi("Built by", "Codwyd gan") + "</dt><dd>" + bi(d.b, d.bc) + "</dd>";
    if (r[7]) h += "<dt>" + bi("When", "Pryd") + "</dt><dd>" + bi(r[7], cyDate(r[7])) + "</dd>";
    h += "<dt>" + bi("What it is", "Beth yw e") + "</dt><dd>" + bi(k[0], k[1]) + "</dd>";
    h += "<dt>" + bi("Where", "Ble") + "</dt><dd>" + (r[13] ? esc(r[13]) + ", " : "") + bi(D.la[r[8]][0], D.la[r[8]][1]) + "</dd>";
    if (r[12]) h += "<dt>" + bi("Cadw number", "Rhif Cadw") + "</dt><dd>" + esc(r[12]) + "</dd>";
    if (you) h += "<dt>" + bi("From you", "O’ch lle chi") + "</dt><dd>" + Math.round(kmFrom(you.lat, you.lon, r[9], r[10]) * 0.621371) + " " + bi("miles as the crow flies", "milltir fel yr hed y frân") + "</dd>";   /* straight-line (review list 9, no. 203) */
    h += "</dl>";
    if (d.n) h += '<p class="cm-note">' + bi(d.n, d.nc) + "</p>";
    else if (k[2] && r[6] !== "stone") h += '<p class="cm-note muted">' + bi(k[2], k[3]) + "</p>";
    h += '<p class="cm-links">';
    (d.l || []).forEach(function (l) { h += '<a class="go" href="' + esc(l[0]) + '">' + bi(l[1], l[2]) + " →</a>"; });
    h += '<a href="https://www.google.com/maps/dir/?api=1&amp;destination=' + r[9] + "," + r[10] + '" target="_blank" rel="noopener">' + bi("Directions", "Cyfarwyddiadau") + " ↗</a>";
    h += '<a href="https://www.openstreetmap.org/?mlat=' + r[9] + "&amp;mlon=" + r[10] + "#map=16/" + r[9] + "/" + r[10] + '" target="_blank" rel="noopener">' + bi("Open in a map", "Agor mewn map") + " ↗</a>";
    h += '<a href="' + esc((D.rec || "https://www.wikidata.org/wiki/{q}").replace("{q}", r[0]).replace("{lang}", cy() ? "cy" : "en")) + '" target="_blank" rel="noopener">' + tx("rec", "Record", "Cofnod") + " ↗</a></p>";
    h += '<p class="cm-access muted">' + tx("access", "Many castle sites are on private land. Please check access before you visit.", "Mae llawer o safleoedd cestyll ar dir preifat. Gwiriwch fynediad cyn ymweld.") + "</p>";
    card.innerHTML = h;
    card.classList.remove("pop"); void card.offsetWidth; card.classList.add("pop");
    try { history.replaceState(null, "", "#" + HP + r[0]); } catch (e) { }
    if (fly) flyTo(r[3], r[4], Math.min(vb.w, maxW() / 5));
    else redraw();
    if (matchMedia("(max-width: 899px)").matches && fly !== "nos") {
      var bx = card.getBoundingClientRect();
      if (bx.top > innerHeight - 80) card.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
    }
  }

  /* ---------- filters ---------- */
  /* "All" first and lit, the kinds unlit; tap a kind to see only that, tap more to add them, tap All to see everything
     again (Ifan, 19 Nov 2026: like the ages on the timeline). */
  var pick = {}, allChip = document.querySelector(".cm-allchip"), chipRow = document.querySelector(".cm-chips");
  function applyPick() {
    var any = Object.keys(pick).length > 0;
    Array.prototype.forEach.call(document.querySelectorAll(".cm-chip[data-g]"), function (b) {
      var g = +b.getAttribute("data-g"), on = !!pick[g];
      shown[g] = !any || on;
      b.classList.toggle("on", on); b.setAttribute("aria-pressed", on);
      gLayer[g].style.display = shown[g] ? "" : "none";
    });
    if (allChip) { allChip.classList.toggle("on", !any); allChip.setAttribute("aria-pressed", !any); }
    if (chipRow) chipRow.classList.toggle("is-all", !any);
    if (nearOn && you) { showNear(false); drawLabels(); return; }   /* a Near list on show follows the chips, from the saved location (review list 9, no. 199) */
    selOutside();
    drawLabels();
  }
  /* a chosen castle whose kind is filtered off loses its ring, and its card says so, so it never looks part of the
     new choice (review list 3, no. 25, 22 Dec 2026) */
  function selOutside() {
    if (sel < 0) return;
    var off = !shown[rows[sel][5]], note = card.querySelector(".cm-outside");
    selRing.setAttribute("opacity", off ? 0 : 1); selHalo.setAttribute("opacity", off ? 0 : 1);
    if (off && !note) {
      note = document.createElement("p"); note.className = "cm-outside muted";
      note.innerHTML = bi("This castle is outside the kinds you chose, so its pin is hidden.", "Mae’r castell hwn y tu allan i’r mathau a ddewisoch, felly mae ei bin ynghudd.");
      var ph = card.querySelector(".cm-photo"); card.insertBefore(note, ph ? ph.nextSibling : card.firstChild);   // below the photo, which fills the card's top edge
    } else if (!off && note) note.remove();
  }
  /* the chosen kinds sit in the address (?kinds=1,3), so they stay when the reader turns to the other language, shares
     the link or reloads (audit, 23 Dec 2026, A009) */
  function keepKinds() {
    var k = Object.keys(pick).join(","), rest = location.search.replace(/^\?/, "").split("&").filter(function (x) { return x && !/^kinds=/.test(x); });
    if (k) rest.push("kinds=" + k);
    try { history.replaceState(history.state, "", location.pathname + (rest.length ? "?" + rest.join("&") : "") + location.hash); } catch (e) { }
  }
  (function () {
    var m = /[?&]kinds=([\d,]+)/.exec(location.search.replace(/%2C/gi, ","));
    if (m) m[1].split(",").forEach(function (g) { if (g && document.querySelector('.cm-chip[data-g="' + +g + '"]')) pick[+g] = 1; });
  })();
  Array.prototype.forEach.call(document.querySelectorAll(".cm-chip[data-g]"), function (b) {
    b.addEventListener("click", function () {
      var g = +b.getAttribute("data-g");
      if (pick[g]) delete pick[g]; else pick[g] = 1;
      keepKinds();
      applyPick();
    });
  });
  if (allChip) allChip.addEventListener("click", function () { pick = {}; keepKinds(); applyPick(); });

  /* ---------- search ---------- */
  var q = document.getElementById("cm-q"), res = document.getElementById("cm-res");
  function norm(s) { return String(s).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/[’'`]/g, ""); }
  /* the monuments map also sends each Cadw number (r[12]) and community (r[13]): a number such as MG006 finds its place (no. 137) */
  /* the community too, and every typed word may come from any part: "castell cricieth", "llan gwynedd" (review list 9, no. 201) */
  var keys = rows.map(function (r) { return norm(r[1] + " " + r[2] + (r[12] ? " " + r[12] : "") + (r[13] ? " " + r[13] : "")); });
  function hasAll(k, ws) { for (var j = 0; j < ws.length; j++) if (k.indexOf(ws[j]) < 0) return false; return true; }
  var hits = [], act = -1;
  // the results list has a name, the box says it opens it, and "no match" is a separate status message (outside audit, 28 Nov 2026)
  var resLab = function () { return cy() ? "Lleoedd sy’n cyfateb" : "Matching places"; };
  var stat = document.createElement("p");
  stat.className = "cm-none"; stat.id = "cm-stat"; stat.setAttribute("role", "status"); stat.setAttribute("aria-live", "polite");
  stat.hidden = true;
  res.parentNode.insertBefore(stat, res.nextSibling);
  q.setAttribute("role", "combobox"); q.setAttribute("aria-autocomplete", "list"); q.setAttribute("aria-controls", "cm-res"); q.setAttribute("aria-expanded", "false");
  function clearAct() { Array.prototype.forEach.call(res.children, function (li) { li.classList.remove("act"); li.setAttribute("aria-selected", "false"); }); q.removeAttribute("aria-activedescendant"); }
  function openRes(on) { res.hidden = !on; q.setAttribute("aria-expanded", on ? "true" : "false"); if (!on) q.removeAttribute("aria-activedescendant"); }
  function showRes() {
    res.setAttribute("aria-label", resLab());
    var t = norm(q.value.trim());
    hits = [];
    if (t.length >= 2) {
      /* every match first, then the best eight: the exact English or Welsh name, then names that start with the words,
         then the rest (review list 7, no. 128; it used to stop at 60 and could miss the very place typed) */
      var ws = t.split(/\s+/).filter(Boolean);
      for (var i = 0; i < N; i++) if (keys[i].indexOf(t) >= 0 || hasAll(keys[i], ws)) hits.push(i);
      /* exact name or exact Cadw number, then names starting with the words, then the whole phrase anywhere, then the words apart (no. 201) */
      var rank = function (i) { var en = norm(rows[i][1]), cyn = norm(rows[i][2]), cd = rows[i][12] ? norm(rows[i][12]) : ""; return en === t || cyn === t || cd === t ? 0 : en.indexOf(t) === 0 || cyn.indexOf(t) === 0 ? 1 : keys[i].indexOf(t) >= 0 ? 2 : 3; };
      var at = function (i) { var x = keys[i].indexOf(t); return x < 0 ? keys[i].indexOf(ws[0]) + 1000 : x; };
      hits.sort(function (a, b) { return (rank(a) - rank(b)) || (rows[b][11] - rows[a][11]) || (at(a) - at(b)); });
      hits = hits.slice(0, 8);
    }
    act = -1; q.removeAttribute("aria-activedescendant");
    if (!hits.length) { res.innerHTML = ""; openRes(false); stat.innerHTML = t.length >= 2 ? tx("none", "No castle by that name", "Dim castell o’r enw hwnnw") : ""; stat.hidden = t.length < 2; return; }
    stat.innerHTML = ""; stat.hidden = true;
    res.innerHTML = hits.map(function (i, k) { var r = rows[i]; return '<li role="option" id="cm-o' + k + '" data-i="' + i + '" style="--gc:' + D.g[r[5]][2] + '"><i></i>' + bi(r[1], r[2]) + "<small>" + (r[13] ? esc(r[13]) + ", " : "") + bi(D.la[r[8]][0], D.la[r[8]][1]) + (r[12] ? " · " + esc(r[12]) : "") + "</small></li>"; }).join("");
    openRes(true);
  }
  q.addEventListener("input", showRes);
  q.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowDown" || ev.key === "ArrowUp") {
      if (!hits.length) return; ev.preventDefault();
      if (res.hidden) { openRes(true); act = -1; }   // arrows reopen a dismissed list, starting fresh (no. 26)
      act = (act + (ev.key === "ArrowDown" ? 1 : -1) + hits.length) % hits.length;
      Array.prototype.forEach.call(res.children, function (li, k) { li.classList.toggle("act", k === act); li.setAttribute("aria-selected", k === act ? "true" : "false"); });
      q.setAttribute("aria-activedescendant", "cm-o" + act);
    } else if (ev.key === "Enter") {
      ev.preventDefault();
      if (res.hidden) { if (hits.length) { openRes(true); act = -1; clearAct(); } return; }   // never pick from a dismissed list (no. 26)
      var i = hits[act >= 0 ? act : 0]; if (i != null) pickHit(i);
    } else if (ev.key === "Escape") { openRes(false); act = -1; clearAct(); }
  });
  res.addEventListener("click", function (ev) { var li = ev.target.closest("li[data-i]"); if (li) pickHit(+li.getAttribute("data-i")); });
  document.addEventListener("click", function (ev) { if (!ev.target.closest(".cm-search")) { openRes(false); stat.hidden = true; } });
  function pickHit(i) {   // not "pick": that name is the chips' choice above (it broke choosing a search result)
    openRes(false); stat.innerHTML = ""; stat.hidden = true; q.value = cy() ? rows[i][2] : rows[i][1];
    if (!shown[rows[i][5]]) document.querySelector('.cm-chip[data-g="' + rows[i][5] + '"]').click();
    toMapView(); select(i, true);
    /* the keyboard moves on to the place's card, and screen readers hear which place it is, instead of q.blur() leaving
       focus nowhere (review list 9, no. 205) */
    var hd = card.querySelector("h2"); if (hd) { hd.setAttribute("tabindex", "-1"); hd.focus({ preventScroll: true }); }
    say(bi(rows[i][1] + " is shown on the map.", rows[i][2] + " i’w weld ar y map."));
  }
  var sayEl = document.createElement("p");
  sayEl.setAttribute("role", "status"); sayEl.setAttribute("aria-live", "polite");
  sayEl.style.cssText = "position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;margin:0";
  res.parentNode.insertBefore(sayEl, stat.nextSibling);
  function say(h) { sayEl.innerHTML = ""; setTimeout(function () { sayEl.innerHTML = h; }, 60); }
  function setPh() { q.placeholder = q.getAttribute(cy() ? "data-ph-cy" : "data-ph-en"); }
  setPh();
  new MutationObserver(function () { setPh(); drawLabels(); }).observe(html, { attributes: true, attributeFilter: ["class"] });

  /* ---------- near me ---------- */
  var you = null, nearOn = false;
  function project(lat, lon) {   // the same projection as build.py and src/geo/map.json
    var P = D.P;
    return { x: (lon - P[0]) * P[2] * P[3], y: (P[1] - lat) * P[3] };
  }
  var nearBtn = document.getElementById("cm-near");
  nearBtn.addEventListener("click", function () {
    if (!navigator.geolocation) return nearMsg("Your device cannot share its location.", "Ni all eich dyfais rannu ei lleoliad.");
    nearBtn.disabled = true;
    navigator.geolocation.getCurrentPosition(function (p) {
      nearBtn.disabled = false;
      /* a fix rougher than 3 km is only a guess from the internet connection: never pretend to know (24 Nov 2026) */
      if ((p.coords.accuracy || 0) > 3000) return nearMsg("Sorry, I couldn’t find where you really are. Your device only made a rough guess from your internet connection. Turn on Location in your device’s settings, or pick a castle on the map instead.", "Mae’n ddrwg gen i, methais â chanfod ble rydych chi go iawn. Dim ond amcan bras o’ch cysylltiad rhyngrwyd a roddodd eich dyfais. Trowch Leoliad ymlaen yng ngosodiadau’ch dyfais, neu dewiswch gastell ar y map yn lle hynny.");
      you = { lat: p.coords.latitude, lon: p.coords.longitude };
      showNear(true);
    }, function () {
      nearBtn.disabled = false;
      nearMsg("I could not get your location. Check that Location is turned on and allowed for this site.", "Methais gael eich lleoliad. Gwiriwch fod Lleoliad ymlaen ac wedi’i ganiatáu i’r wefan hon.");
    }, { enableHighAccuracy: true, timeout: 20000, maximumAge: 0 });   // a real fix, not a cached rough guess (23 Nov 2026)
  });
  /* the Near list, drawn from the saved location (you): the button, the chips and "Show every kind" all use it, so changing
     the kinds never asks for the location again (review list 9, no. 199) */
  function showNear(fly) {
      /* only the kinds chosen with the chips, with a way to widen it to every kind (review list 7, no. 130) */
      var picked = Object.keys(pick).length > 0;
      var list = rows.map(function (r, i) { return [kmFrom(you.lat, you.lon, r[9], r[10]), i]; }).filter(function (x) { return shown[rows[x[1]][5]]; }).sort(function (a, b) { return a[0] - b[0]; }).slice(0, 10);
      if (!list.length) { nearMsg("None of the kinds you chose is on the map.", "Does dim un o’r mathau a ddewisoch ar y map."); nearOn = true; return; }
      var pt = project(you.lat, you.lon);
      youG.setAttribute("transform", "translate(" + pt.x + " " + pt.y + ")"); youG.setAttribute("opacity", 1);
      var h = '<p class="eyebrow">' + bi("Near you", "Yn agos atoch") + "</p><h2>" + tx("near", "The ten castles nearest to you", "Y deg castell agosaf atoch") + '</h2><ol class="cm-near">';
      list.forEach(function (x) { var r = rows[x[1]]; h += '<li><button type="button" class="cm-show" data-i="' + x[1] + '" style="--gc:' + D.g[r[5]][2] + '"><i></i>' + bi(r[1], r[2]) + "<small>" + (x[0] < 16 ? (x[0] * 0.621371).toFixed(1) : Math.round(x[0] * 0.621371)) + " " + bi("miles", "milltir") + "</small></button></li>"; });
      h += "</ol>";
      h += '<p class="muted">' + bi("Distances are as the crow flies.", "Mae’r pellteroedd fel yr hed y frân.") + "</p>";   /* straight-line (review list 9, no. 203) */
      if (picked) h += '<p class="muted">' + bi("Only the kinds you chose are listed.", "Dim ond y mathau a ddewisoch a restrir.") + ' <button type="button" class="linkish" data-near-all>' + bi("Show every kind", "Dangos pob math") + "</button></p>";
      if (list[0][0] > 60) h += '<p class="muted">' + tx("far", "You look to be a long way from Wales. Here are the nearest castles all the same.", "Mae’n ymddangos eich bod ymhell o Gymru. Dyma’r cestyll agosaf er hynny.") + "</p>";
      card.innerHTML = h; nearOn = true;
      if (sel >= 0) { selRing.setAttribute("opacity", shown[rows[sel][5]] ? 1 : 0); selHalo.setAttribute("opacity", shown[rows[sel][5]] ? 1 : 0); }
      if (!fly) return;
      toMapView();
      var far = rows[list[list.length - 1][1]];
      if (list[0][0] < 60) flyTo(pt.x, pt.y, Math.max(40, Math.abs(far[3] - pt.x) * 2.6, Math.abs(far[4] - pt.y) * 2.6 / aspect()));
      else flyTo(rows[list[0][1]][3], rows[list[0][1]][4], maxW() / 3);
  }
  /* "Show every kind" widens the list from the saved location, never asking again (review list 9, no. 199) */
  card.addEventListener("click", function (ev) { if (ev.target.closest("[data-near-all]") && allChip) { allChip.click(); var f = card.querySelector(".cm-show"); if (f) f.focus(); } });
  function nearMsg(en, c) { nearOn = false; card.innerHTML = '<p class="eyebrow">' + bi("Near you", "Yn agos atoch") + "</p><p>" + bi(en, c) + "</p>"; }

  /* ---------- surprise me ---------- */
  document.getElementById("cm-rand").addEventListener("click", function () {
    var pool = []; for (var i = 0; i < N; i++) if (rows[i][11] && shown[rows[i][5]]) pool.push(i);
    if (!pool.length) for (i = 0; i < N; i++) if (shown[rows[i][5]]) pool.push(i);
    if (pool.length) select(pool[Math.floor(Math.random() * pool.length)], true);
  });

  /* ---------- "show on the map" buttons in the page ---------- */
  var byQ = {}; rows.forEach(function (r, i) { byQ[r[0]] = i; });
  function toMapView() {
    var b = map.getBoundingClientRect();
    if (b.top < 0 || b.bottom > innerHeight + 40) document.getElementById("map").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest(".cm-show"); if (!b) return;
    var i = b.hasAttribute("data-i") ? +b.getAttribute("data-i") : byQ[b.getAttribute("data-q")];
    if (i == null) return;
    if (b.tagName === "A") ev.preventDefault();   /* the county lists link to Cadw's record for readers without scripts (no. 139) */
    if (!shown[rows[i][5]]) document.querySelector('.cm-chip[data-g="' + rows[i][5] + '"]').click();
    if (!card.contains(b)) toMapView();
    select(i, true);
  });

  /* ---------- start ---------- */
  fit(); apply();
  if (Object.keys(pick).length) applyPick();
  var lastW = map.clientWidth, lastH = map.clientHeight;
  new ResizeObserver(function () {
    if (map.clientWidth === lastW && map.clientHeight === lastH) return;
    var cx = vb.x + vb.w / 2, cy0 = vb.y + vb.h / 2, z = maxW() / vb.w;
    lastW = map.clientWidth; lastH = map.clientHeight;
    vb.w = maxW() / Math.max(1, z); vb.h = vb.w * aspect(); vb.x = cx - vb.w / 2; vb.y = cy0 - vb.h / 2; clamp(); apply();
  }).observe(map);
  function fromHash() {
    var m = new RegExp(HP + "([A-Za-z0-9]+)").exec(location.hash);
    if (m && byQ[m[1]] != null) { select(byQ[m[1]], true); return true; }
    return false;
  }
  if (location.hash) setTimeout(function () { if (fromHash()) toMapView(); }, 60);
  addEventListener("hashchange", fromHash);
})();
