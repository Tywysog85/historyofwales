/* Plan a day out (visit.html). The data comes from build.py as window.VPD (src/visitplan.py _payload):
     s  stops [id, en, cy, lat, lon, kind, minutes, weight, entry, who en, who cy, official url, postcode, own page, line en, line cy, picture, drawing, note en, note cy, hours [[opens, last entry, closes] March–October, [same] November–February] or null]
     t  towns [en, cy, lat, lon]   K kinds [en, cy]   L lengths {key: [en, cy, minutes, most stops, km to look, lunch]}
     B  estuaries [[mouth], [head], [[bridge] ...]]   E entry {key: [en, cy]}   G map frame [minx, maxy, k, sc, W, H]   C [road, km/h, park, lunch]
   plan() is the same, step for step, as plan() in src/visitplan.py (tools/visit_check.js checks the two agree), so a
   ready-made day opened here ("Change this day") comes out the same. The state lives in the address, so a day can be shared:
     from  a town, "s:<stop id>" (start at a place) or "@lat,lon"   len  half | day | long   k  kinds (0-5, comma)   f=1 free only
     o=1  places seen from the road   t  minutes after midnight   p  stops to keep   x  stops left out   nf=1  add nothing more */
(function () {
  "use strict";
  var D = window.VPD, form = document.getElementById("vp-form"), outEl = document.getElementById("vp-out");
  if (!D) return;
  var CY = document.documentElement.classList.contains("cy");
  var S = D.s.map(function (r) {
    return { id: r[0], en: r[1], cy: r[2], lat: r[3], lon: r[4], k: r[5], m: r[6], w: r[7], e: r[8], who: [r[9], r[10]], url: r[11], pc: r[12], href: r[13],
             dEn: r[14], dCy: r[15], pic: r[16], ill: r[17], note: r[18] ? [r[18], r[19]] : null, h: r[20] || null, pk: r[21] || null };
  });
  var IX = {}; S.forEach(function (s, i) { IX[s.id] = i; });
  var AL = D.X || {};   /* old stop ids in shared links: the same place under its one id (audit, 12 Dec 2026) */
  Object.keys(AL).forEach(function (k) { if (IX[AL[k]] != null && IX[k] == null) IX[k] = IX[AL[k]]; });
  var ROAD = D.C[0], KMH = D.C[1], PARK = D.C[2], LUNCH = D.C[3];
  function T(en, cy) { return CY ? cy : en; }
  function esc(s) { return String(s == null ? "" : s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function fold(s) { return String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[’'‘`.,]/g, "").replace(/[-\s]+/g, " ").trim(); }

  /* ---------- the planner (src/visitplan.py) ---------- */
  var RAD = Math.PI / 180;
  function km(a, b) {
    var la1 = a[0] * RAD, lo1 = a[1] * RAD, la2 = b[0] * RAD, lo2 = b[1] * RAD;
    var h = Math.pow(Math.sin((la2 - la1) / 2), 2) + Math.cos(la1) * Math.cos(la2) * Math.pow(Math.sin((lo2 - lo1) / 2), 2);
    return 12742.0 * Math.asin(Math.min(1.0, Math.sqrt(h)));
  }
  function o3(a, b, c) { return (b[1] * .61 - a[1] * .61) * (c[0] - a[0]) - (b[0] - a[0]) * (c[1] * .61 - a[1] * .61); }
  function cross(p, q, r, s) { return ((o3(p, q, r) > 0) !== (o3(p, q, s) > 0)) && ((o3(r, s, p) > 0) !== (o3(r, s, q) > 0)); }
  /* round every barrier on the way (src/visitplan.py BARRIERS, _via): [distance, extra minutes for slow mountain roads] */
  function via(a, b, done) {
    done = done || [];
    for (var i = 0; i < D.B.length; i++) {
      var br = D.B[i], key = br[2].join(";");   /* pieces of one strait share their bridges */
      if (done.indexOf(key) < 0 && cross(a, b, br[0], br[1])) {
        var best = null, went = done.concat(key);
        br[2].forEach(function (x) {
          var p = via(a, x, went), q = via(x, b, went);
          if (!best || p[0] + q[0] < best[0]) best = [p[0] + q[0], p[1] + q[1]];
        });
        return [best[0] * (br[3] || 1), best[1] + (br[4] || 0)];
      }
    }
    return [km(a, b), 0];
  }
  function roadKm(a, b) { return via(a, b)[0] * ROAD; }
  function r5(x) { return Math.floor(x / 5.0 + 0.5) * 5; }
  function drive(a, b) { return r5(roadKm(a, b) / KMH * 60.0 + PARK + via(a, b)[1]); }
  function miles(k) { return k < 0.3 ? 0 : Math.max(1, Math.floor(k / 1.609344 + .5)); }

  function plan(start, len, kinds, free, outside, exclude, first, pins, fill) {
    var L = D.L[len], budget = L[2], most = L[3], radius = L[4];
    var ks = {}; (kinds && kinds.length ? kinds : [0, 1, 2, 3, 4, 5]).forEach(function (k) { ks[k] = 1; });
    var ex = {}; (exclude || []).forEach(function (x) { ex[x] = 1; });
    var pos = S.map(function (s) { return [s.lat, s.lon]; });
    var route = first != null ? [first] : [];
    (pins || []).forEach(function (j) { if (route.indexOf(j) < 0 && !ex[S[j].id]) route.push(j); });
    var cand = [];
    S.forEach(function (s, i) {
      if (route.indexOf(i) >= 0 || ex[s.id] || !ks[s.k]) return;
      if ((s.e === "outside" || s.e === "plaque") && !outside) return;
      if (s.e === "tour" || s.e === "appt" || s.e === "closed") return;   /* tour dates, by appointment or closed: never added by the planner (audits, 11 and 12 Dec 2026) */
      if (free && s.e === "ticket") return;
      if (km(start, pos[i]) > radius) return;
      cand.push(i);
    });
    function P(j) { return j < 0 ? start : pos[j]; }
    var lo = first != null ? 1 : 0;
    function total(rt) {
      var t = 0, prev = -1;
      rt.forEach(function (j) { t += drive(P(prev), P(j)) + S[j].m; prev = j; });
      return t + drive(P(prev), start);
    }
    function tidy(rt) {
      var better = true;
      while (better) {
        better = false;
        for (var i = lo; i < rt.length - 1; i++) {
          for (var j = i + 1; j < rt.length; j++) {
            var r2 = rt.slice(0, i).concat(rt.slice(i, j + 1).reverse(), rt.slice(j + 1));
            if (total(r2) < total(rt)) { rt = r2; better = true; }
          }
        }
      }
      return rt;
    }
    route = tidy(route);
    var cur = total(route);
    while (fill && route.length < most) {
      var best = null, bs = -1.0;
      for (var ci = 0; ci < cand.length; ci++) {
        var c = cand[ci];
        if (route.indexOf(c) >= 0) continue;
        for (var k = lo; k <= route.length; k++) {
          var a = k > 0 ? P(route[k - 1]) : start, b = k < route.length ? P(route[k]) : start;
          var dd = drive(a, P(c)) + drive(P(c), b) - drive(a, b);
          var add = dd + S[c].m;
          if (cur + add > budget) continue;
          var w = S[c].w, sc = w * Math.sqrt(w) / (S[c].m + 3.0 * dd + 20.0);
          if (sc > bs + 1e-9) { best = [c, k, add]; bs = sc; }
        }
      }
      if (!best) break;
      route.splice(best[1], 0, best[0]);
      cur += best[2];
    }
    return tidy(route);
  }
  window.VP_PLAN = function (start, len, kinds, free, outside, exclude, first, pins, fill) {   // for tools/visit_check.js
    return plan(start, len, kinds, free, outside, exclude, first, pins, fill).map(function (j) { return S[j].id; });
  };

  /* ---------- opening hours (src/visitplan.py HOURS; outside recheck, 8 Dec 2026) ----------
     sim() walks the day as render() lays it out, waiting where a place has not opened yet; late() is how many minutes a
     day arrives after last entry or stays past closing. fit() tries every order of the stops and keeps the one that is
     least late, then shortest; go() drops a stop that still cannot be reached in time and fills the day again. */
  /* the hours and closures are those of the visit date the reader chose, today in Welsh time when none is chosen (review list 9, 3rd list no. 24) */
  var MON, WIN, WIN2, TODAY, VDATE;   /* WIN2: the weekday closures run November to March */
  function p2(n) { return (n < 10 ? "0" : "") + n; }
  function walesToday() {
    var x = "";
    try { x = new Intl.DateTimeFormat("en-CA", { timeZone: "Europe/London", year: "numeric", month: "2-digit", day: "2-digit" }).format(new Date()); } catch (e) {}
    if (!/^\d{4}-\d{2}-\d{2}$/.test(x)) { var n = new Date(); x = n.getFullYear() + "-" + p2(n.getMonth() + 1) + "-" + p2(n.getDate()); }
    return x;
  }
  function okDate(x) { return /^\d{4}-\d{2}-\d{2}$/.test(x || "") && !isNaN(Date.parse(x + "T12:00:00Z")) && x >= walesToday(); }
  function setDay(ymd) {
    if (!okDate(ymd)) ymd = walesToday();
    var m = ymd.split("-").map(Number), dt = new Date(Date.UTC(m[0], m[1] - 1, m[2]));
    MON = m[1]; WIN = MON >= 11 || MON <= 2; WIN2 = MON >= 11 || MON <= 3; TODAY = dt.getUTCDay(); VDATE = ymd;
  }
  setDay("");
  function dayLabel() {
    var m = VDATE.split("-").map(Number), dt = new Date(Date.UTC(m[0], m[1] - 1, m[2]));
    try { return dt.toLocaleDateString(CY ? "cy" : "en-GB", { weekday: "long", day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }); } catch (e) { return VDATE; }
  }
  function hrs(s) { return s.h ? s.h[WIN ? 1 : 0] : null; }
  /* shut on the day: a winter weekday closure (h[2], November to March) or one that holds all year (h[3]) (evening audit, 14 Dec 2026) */
  /* h[5]: closed dates, "MM-DD" every year or "YYYY-MM-DD..YYYY-MM-DD" once (SHUT_DATES; audit, 26 Dec 2026, H01) */
  function shutDate(s) { return !!(s.h && s.h[5]) && s.h[5].some(function (x) { return x.length === 5 ? VDATE.slice(5) === x : VDATE >= x.slice(0, 10) && VDATE <= x.slice(12); }); }
  function shutToday(s) { return shutDate(s) || !!(s.h && ((WIN2 && s.h[2] && s.h[2].indexOf(TODAY) >= 0) || (s.h[3] && s.h[3].indexOf(TODAY) >= 0) || (s.h[4] && s.h[4].length && s.h[4].indexOf(MON) < 0))); }   /* h[4]: the months it opens (no. 39) */
  function sim(route, start, t0, len) {
    var t = t0, prev = start, lunch = D.L[len][5], rows = [];
    route.forEach(function (j) {
      var s = S[j], p = [s.lat, s.lon], d = roadKm(prev, p) < 0.3 ? 0 : drive(prev, p), r = { j: j, d: d, mi: miles(roadKm(prev, p)), pre: null, post: null, wait: 0 };
      t += d;
      if (lunch && t >= 690 && t + s.m > 810) { r.pre = t; t += LUNCH; lunch = false; }   /* a long visit across lunchtime: eat first */
      var h = hrs(s);
      if (h && t < h[0]) { r.wait = h[0] - t; t = h[0]; }
      r.ta = t; t += s.m; r.tl = t;
      r.late = h ? Math.max(0, r.ta - h[1]) + Math.max(0, r.tl - h[2]) : 0;
      if (lunch && t >= 735) { r.post = t; t += LUNCH; lunch = false; }
      prev = p; rows.push(r);
    });
    return { rows: rows, t: t, prev: prev };
  }
  /* the whole day, from leaving to getting back: driving, visits, waits for opening and lunch; and what the chosen length
     allows (its minutes of driving and visiting, plus lunch when the day has one) (review list 9, no. 198 and 3rd list no. 25) */
  function dayLen(route, start, t0, len) {
    var x = sim(route, start, t0, len), back = roadKm(x.prev, start) < 0.3 ? 0 : drive(x.prev, start);
    var lunch = x.rows.some(function (r) { return r.pre != null || r.post != null; });
    return { mins: x.t + back - t0, max: D.L[len][2] + (lunch ? LUNCH : 0), rows: x.rows };
  }
  function late(route, start, t0, len) { return sim(route, start, t0, len).rows.reduce(function (a, r) { return a + r.late; }, 0); }
  function fit(route, start, t0, len, lo) {
    if (!late(route, start, t0, len) || route.length > 7) return route;
    var head = route.slice(0, lo), best = route, bl = Infinity, bt = Infinity;
    (function perm(done, rest) {
      if (!rest.length) {
        var rt = head.concat(done), x = sim(rt, start, t0, len), l = x.rows.reduce(function (a, r) { return a + r.late; }, 0);
        if (l < bl || (l === bl && x.t < bt)) { best = rt; bl = l; bt = x.t; }
        return;
      }
      rest.forEach(function (j, i) { perm(done.concat([j]), rest.slice(0, i).concat(rest.slice(i + 1))); });
    })([], route.slice(lo));
    return best;
  }

  if (!form || !outEl) return;

  /* ---------- the day, laid out (day_html() in src/visitplan.py) ---------- */
  /* past midnight: "00:40 (next day)", never "24:40" (review list 9, no. 198) */
  function hm(t) { var h = Math.floor(t / 60), m = t % 60, nx = h >= 24; h = h % 24; return (h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m + (nx ? T(" (next day)", " (y diwrnod wedyn)") : ""); }
  function dur(m) {
    var h = Math.floor(m / 60), mm = m % 60;
    if (CY) return (h ? h + " awr" : "") + (h && mm ? " " : "") + (mm || !h ? mm + " munud" : "");
    return (h ? h + " h" : "") + (h && mm ? " " : "") + (mm || !h ? mm + " min" : "");
  }
  function cap(s) { return s ? s.charAt(0).toUpperCase() + s.slice(1) : s; }
  function directions(s) { return "https://www.google.com/maps/dir/?api=1&destination=" + s.lat + "," + s.lon; }
  /* more than three stops: a morning and an afternoon link that meet at the same stop, as on the ready-made days
     (Google takes only three waypoints in phone browsers; site check, 27 Nov 2026) */
  function leg(a, b, js) {
    var f = function (p) { return p[0].toFixed(5) + "," + p[1].toFixed(5); };
    var w = js.slice(0, 3).map(function (j) { return f([S[j].lat, S[j].lon]); }).join("%7C");
    return "https://www.google.com/maps/dir/?api=1&origin=" + f(a) + "&destination=" + f(b) + "&travelmode=driving" + (w ? "&waypoints=" + w : "");
  }
  function mapLinks(start, route) {
    /* eight or more stops: more legs, each with at most three stops on the way, so none is dropped (review list 4, no. 38) */
    if (route.length > 7) {
      var out = "", cur = start, from = null, i = 0, n = 0;
      while (route.length - i > 3) {
        var dst = S[route[i + 3]], dp = [dst.lat, dst.lon];
        out += '<a class="btn solid" href="' + esc(leg(cur, dp, route.slice(i, i + 3))) + '" target="_blank" rel="noopener">' + (n ? esc(T("Next leg, from " + from.en, "Rhan nesaf y daith: " + from.cy)) : T("First leg in Google Maps", "Rhan gyntaf y daith yn Google Maps")) + ' ↗</a>';
        cur = dp; from = dst; i += 4; n++;
      }
      return out + '<a class="btn solid" href="' + esc(leg(cur, start, route.slice(i))) + '" target="_blank" rel="noopener">' + esc(T("Last leg, from " + from.en, "Rhan olaf y daith: " + from.cy)) + ' ↗</a>';
    }
    if (route.length <= 3) return '<a class="btn solid" href="' + esc(gmaps(start, route)) + '" target="_blank" rel="noopener">' + T("Open the route in Google Maps", "Agor y daith yn Google Maps") + ' ↗</a>';
    var k = Math.floor((route.length - 1) / 2), m = S[route[k]], mp = [m.lat, m.lon];
    return '<a class="btn solid" href="' + esc(leg(start, mp, route.slice(0, k))) + '" target="_blank" rel="noopener">' + T("First leg in Google Maps", "Rhan gyntaf y daith yn Google Maps") + ' ↗</a>' +
      '<a class="btn solid" href="' + esc(leg(mp, start, route.slice(k + 1))) + '" target="_blank" rel="noopener">' + esc(T("Second leg, from " + m.en, "Ail ran y daith: " + m.cy)) + ' ↗</a>';
  }
  function gmaps(start, route) {
    var o = start[0].toFixed(5) + "," + start[1].toFixed(5);
    var w = route.slice(0, 9).map(function (j) { return S[j].lat.toFixed(5) + "," + S[j].lon.toFixed(5); }).join("%7C");
    return "https://www.google.com/maps/dir/?api=1&origin=" + o + "&destination=" + o + "&travelmode=driving" + (w ? "&waypoints=" + w : "");
  }

  function mapSvg(route, start, startName) {
    var G = D.G, minx = G[0], maxy = G[1], kk = G[2], sc = G[3], W = G[4], H = G[5];
    function X(lon) { return (lon - minx) * kk * sc; }
    function Y(lat) { return (maxy - lat) * sc; }
    var pts = [[X(start[1]), Y(start[0])]].concat(route.map(function (j) { return [X(S[j].lon), Y(S[j].lat)]; }));
    var xs = pts.map(function (p) { return p[0]; }), ys = pts.map(function (p) { return p[1]; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
    var w = Math.max(x1 - x0, 30) * 1.3 + 10, h = Math.max(y1 - y0, 22) * 1.3 + 10;
    if (w / h < 4 / 3) w = h * 4 / 3; else h = w * 3 / 4;
    var vx = (x0 + x1) / 2 - w / 2, vy = (y0 + y1) / 2 - h / 2, u = w / 100, f = function (n) { return n.toFixed(1); }, f2 = function (n) { return n.toFixed(2); };
    var o = ['<svg class="vp-svg" viewBox="' + f(vx) + " " + f(vy) + " " + f(w) + " " + f(h) + '" role="img" aria-label="' + T("Map of the day", "Map o’r diwrnod") + '" preserveAspectRatio="xMidYMid slice">',
      '<rect x="' + f(vx - w) + '" y="' + f(vy - h) + '" width="' + f(w * 3) + '" height="' + f(h * 3) + '" fill="#121a2a"/>',
      '<image href="relief-3600.webp" x="0" y="0" width="' + W + '" height="' + H + '" preserveAspectRatio="none"/>'];
    var labels = [];
    D.t.forEach(function (t) {
      var tx = X(t[3]), ty = Y(t[2]);
      if (tx > vx + 4 * u && tx < vx + w - 4 * u && ty > vy + 3 * u && ty < vy + h - 2 * u && t[0] !== startName[0] &&
          pts.every(function (p) { return Math.pow(tx - p[0], 2) + Math.pow(ty - p[1], 2) > Math.pow(6 * u, 2); }) &&
          labels.every(function (l) { return Math.abs(tx - l[0]) > 16 * u || Math.abs(ty - l[1]) > 3.4 * u; })) {
        labels.push([tx, ty]);
        o.push('<g class="vp-town"><circle cx="' + f(tx) + '" cy="' + f(ty) + '" r="' + f2(.5 * u) + '"/><text x="' + f(tx + u) + '" y="' + f(ty + .9 * u) + '" font-size="' + f2(2.4 * u) + '">' + esc(T(t[0], t[1])) + "</text></g>");
      }
    });
    o.push('<path class="vp-line" d="M' + pts.concat([pts[0]]).map(function (p) { return f(p[0]) + " " + f(p[1]); }).join(" L") + '" stroke-width="' + f2(.55 * u) + '" stroke-dasharray="' + f2(1.6 * u) + " " + f2(1.1 * u) + '"/>');
    var sx = pts[0][0], sy = pts[0][1];
    o.push('<g class="vp-home"><rect x="' + f(sx - 2.1 * u) + '" y="' + f(sy - 2.1 * u) + '" width="' + f(4.2 * u) + '" height="' + f(4.2 * u) + '" rx="' + f(.8 * u) + '" stroke-width="' + f2(.4 * u) + '"/>' +
      '<path d="M' + f(sx - 1.2 * u) + " " + f(sy + .1 * u) + " L" + f(sx) + " " + f(sy - 1.1 * u) + " L" + f(sx + 1.2 * u) + " " + f(sy + .1 * u) + " M" + f(sx - .8 * u) + " " + f(sy - .2 * u) + " V" + f(sy + 1.2 * u) + " H" + f(sx + .8 * u) + " V" + f(sy - .2 * u) + '" stroke-width="' + f2(.35 * u) + '"/></g>');
    var placed = [pts[0]];
    pts.slice(1).forEach(function (p0, n) {
      var p = p0, angs = [0, -45, 45, -135, 135, -90, 90, 180];   // a pin on top of another moves aside, with a short line back
      for (var i = 0; i < angs.length; i++) {
        var a = angs[i] * RAD;
        p = a ? [p0[0] + 4.8 * u * Math.sin(a), p0[1] - 4.8 * u * Math.cos(a)] : p0;
        if (placed.every(function (q) { return Math.pow(p[0] - q[0], 2) + Math.pow(p[1] - q[1], 2) >= Math.pow(4.4 * u, 2); })) break;
      }
      placed.push(p);
      if (p !== p0) o.push('<path class="vp-lead" d="M' + f(p0[0]) + " " + f(p0[1]) + " L" + f(p[0]) + " " + f(p[1]) + '" stroke-width="' + f2(.3 * u) + '"/><circle class="vp-dot" cx="' + f(p0[0]) + '" cy="' + f(p0[1]) + '" r="' + f2(.7 * u) + '"/>');
      o.push('<g class="vp-pin"><circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="' + f2(2.3 * u) + '" stroke-width="' + f2(.4 * u) + '"/><text x="' + f(p[0]) + '" y="' + f(p[1] + .95 * u) + '" font-size="' + f2(2.7 * u) + '">' + (n + 1) + "</text></g>");
    });
    o.push("</svg>");
    return o.join("");
  }

  /* How far each place is from where you start (Ifan, 19 Nov 2026: "add a distance from my location") */
  var here = null;   // {ll, mine}: the start of the day shown, and whether it is your own location
  function fromStart(s) {
    if (!here) return "";
    var m = miles(roadKm(here.ll, [s.lat, s.lon]));
    if (!m) return ' · <span class="vp-far">' + T("Starting point", "Man cychwyn") + "</span>";   /* the start itself (audit, 14 Dec 2026) */
    return ' · <span class="vp-far">' + (here.mine ? T(m + (m > 1 ? " miles" : " mile") + " from you", m + " milltir oddi wrthych") : T(m + (m > 1 ? " miles" : " mile") + " from your start", m + " milltir o’ch man cychwyn")) + "</span>";
  }
  function areaMiles() {   // the ready-made days below say how far their start is from you
    document.querySelectorAll(".vp-area[data-ll]").forEach(function (a) {
      var ll = a.dataset.ll.split(",").map(Number), sp = a.querySelector(".vp-far");
      if (!here) { if (sp) sp.remove(); return; }
      var m = miles(roadKm(here.ll, ll)), txt = here.mine ? T(m + " miles from you", m + " milltir oddi wrthych") : T(m + " miles from your start", m + " milltir o’ch man cychwyn");
      if (!sp) { sp = document.createElement("span"); sp.className = "vp-far"; var s0 = a.querySelector(".span"); if (s0) { s0.appendChild(document.createTextNode(" · ")); s0.appendChild(sp); } else return; }
      sp.textContent = txt;
    });
  }
  function stopLi(s, n, ta, tl, lateH) {
    var ent = D.E[s.e];
    var meta = esc(cap(T(s.who[0], s.who[1])) + " · " + T(ent[0], ent[1])) + (s.pc ? " · <b>" + esc(s.pc) + "</b>" : "") + fromStart(s);
    var links = (s.url ? '<a href="' + esc(s.url) + '" target="_blank" rel="noopener">' + T("Opening times and prices", "Amseroedd agor a phrisiau") + " ↗</a>" : "") +
      '<a href="' + directions(s) + '" target="_blank" rel="noopener">' + (s.pk ? esc(T("Directions to " + s.pk[0], "Cyfarwyddiadau i " + s.pk[1])) : T("Directions", "Cyfarwyddiadau")) + " ↗</a>" +
      '<button type="button" data-swap="' + esc(s.id) + '">' + T("Show me another", "Dangos un arall") + "</button>" +
      '<button type="button" data-drop="' + esc(s.id) + '">' + T("Remove", "Tynnu") + "</button>";
    var name = esc(T(s.en, s.cy));
    var wl = s.href ? '<a class="wl" href="' + s.href + '">' + name + "</a>" : s.url ? '<a class="wl" href="' + esc(s.url) + '" target="_blank" rel="noopener">' + name + "</a>" : "";
    var pic = s.pic ? '<span class="vp-pic" aria-hidden="true"><img src="' + esc(s.pic) + '" alt="" width="96" height="96" loading="lazy" decoding="async"></span>'
      : '<span class="vp-pic ic" aria-hidden="true"><svg><use href="' + (D.sp || "sprite.svg") + '#i-' + s.ill + '"/></svg></span>';
    return '<li class="vp-stop' + (wl ? " wl-card" : "") + '" data-k="' + s.k + '" data-id="' + esc(s.id) + '"><span class="vp-n">' + n + '</span><div class="vp-b">' +
      '<p class="vp-time"><time>' + hm(ta) + "</time> – <time>" + hm(tl) + "</time> · " + T("about " + dur(s.m) + " here", "tua " + dur(s.m) + " yma") + "</p>" +
      "<h3>" + name + '</h3><p class="vp-d">' + esc(T(s.dEn, s.dCy)) + '</p><p class="vp-meta">' + meta + "</p>" +
      (s.note ? '<p class="vp-note">' + esc(T(s.note[0], s.note[1])) + "</p>" : "") +
      (shutToday(s) ? '<p class="vp-note vp-late">' + (st.d ? T("Closed on the day you chose. Choose another stop.", "Ar gau ar y diwrnod a ddewisoch. Dewiswch arhosfan arall.") : T("Closed today. Choose another stop.", "Ar gau heddiw. Dewiswch arhosfan arall.")) + "</p>" : "") +
      (lateH && !lateH[2] ? '<p class="vp-note vp-late">' + T("Closed at this time of year: check the official page for any special opening days, or remove it.",
        "Ar gau yr adeg hon o’r flwyddyn: gwiriwch y dudalen swyddogol am unrhyw ddiwrnodau agor arbennig, neu tynnwch ef.") + "</p>" :
       lateH && !lateH[0] ? '<p class="vp-note vp-late">' + T("Best seen in daylight: this day reaches it after " + hm(lateH[1]) + ". Leave earlier, or remove it.",
        "Gorau yng ngolau dydd: mae’r diwrnod hwn yn ei gyrraedd ar ôl " + hm(lateH[1]) + ". Gadewch yn gynt, neu tynnwch ef.") + "</p>" :
       lateH ? '<p class="vp-note vp-late">' + T("This place opens " + hm(lateH[0]) + " to " + hm(lateH[2]) + ", last entry " + hm(lateH[1]) + ": this day reaches it too late. Leave earlier, or remove it.",
        "Mae’r lle hwn ar agor " + hm(lateH[0]) + " hyd " + hm(lateH[2]) + ", mynediad olaf " + hm(lateH[1]) + ": mae’r diwrnod hwn yn ei gyrraedd yn rhy hwyr. Gadewch yn gynt, neu tynnwch ef.") + "</p>" : "") + '<p class="vp-links">' + links + "</p></div>" + pic + wl + "</li>";
  }

  function addForm(route) {
    var addOpts = S.map(function (s, i) { return route.indexOf(i) < 0 ? '<option value="' + esc(T(s.en, s.cy)) + '">' : ""; }).join("");
    return '<form class="vp-add" id="vp-add"><label class="sr-only" for="vp-addq">' + T("Add a place", "Ychwanegu lle") + '</label><input id="vp-addq" list="vp-addl" placeholder="' +
      T("Add a place to the day…", "Ychwanegu lle at y diwrnod…") + '"><datalist id="vp-addl">' + addOpts + '</datalist><button class="btn" type="submit">' + T("Add", "Ychwanegu") + "</button></form>" +
      '<p class="vp-err" id="vp-addmsg" role="status" hidden></p>';
  }
  function render(route, start, startName, t0, len) {
    var road = 0, mi = 0, lis = [], day = sim(route, start, t0, len), t = day.t, prev = day.prev;
    lis.push('<li class="vp-mark"><time>' + hm(t0) + "</time><span>" + esc(T("Leave " + startName[0], "Gadael " + startName[1])) + "</span></li>");
    day.rows.forEach(function (r, n) {
      var s = S[r.j], d = r.d, m = r.mi, h = hrs(s);
      road += d; mi += m;
      if (d) lis.push('<li class="vp-drive">' + T(d + " min drive, about " + m + (m > 1 ? " miles" : " mile"), d + " munud yn y car, tua " + m + " milltir") + "</li>");
      if (r.pre != null) lis.push('<li class="vp-mark vp-lunch"><time>' + hm(r.pre) + "</time><span>" + T("Lunch break, " + LUNCH + " min", "Egwyl ginio, " + LUNCH + " munud") + "</span></li>");
      if (r.wait && !shutToday(s)) lis.push('<li class="vp-drive">' + T("Opens at " + hm(h[0]) + ": about " + dur(r.wait) + " to wait", "Yn agor am " + hm(h[0]) + ": tua " + dur(r.wait) + " i aros") + "</li>");
      lis.push(stopLi(s, n + 1, r.ta, r.tl, r.late && !shutToday(s) ? h : null));   /* closed that day: only the closed note */
      if (r.post != null) lis.push('<li class="vp-mark vp-lunch"><time>' + hm(r.post) + "</time><span>" + T("Lunch break, " + LUNCH + " min", "Egwyl ginio, " + LUNCH + " munud") + "</span></li>");
    });
    var d = drive(prev, start), m = miles(roadKm(prev, start));
    if (roadKm(prev, start) < 0.3) { d = 0; m = 0; }   /* the last stop is the start itself: no drive back (keep in step with visitplan.py) */
    t += d; road += d; mi += m;
    if (d) lis.push('<li class="vp-drive">' + T(d + " min drive, about " + m + (m > 1 ? " miles" : " mile"), d + " munud yn y car, tua " + m + " milltir") + "</li>");
    lis.push('<li class="vp-mark"><time>' + hm(t) + "</time><span>" + esc(d ? T("Back at " + startName[0], "Yn ôl i’r man cychwyn, " + startName[1]) : T("Finish in " + startName[0], "Gorffen yn " + startName[1])) + "</span></li>");
    var n = route.length, dl = dayLen(route, start, t0, len), Ln = D.L[len];
    /* the whole day's length, and a plain warning when it runs past the length chosen (review list 9, no. 198) */
    var sum = '<p class="vp-sum"><b>' + T(n + (n === 1 ? " stop" : " stops"), n + " arhosfan") + "</b><span>" + T(dur(road) + " on the road, about " + mi + " miles", dur(road) + " ar y ffordd, tua " + mi + " milltir") +
      "</span><span>" + T("Leave at " + hm(t0) + ", back by about " + hm(t), "Gadael am " + hm(t0) + ", yn ôl erbyn tua " + hm(t)) + "</span>" +
      "<span>" + T("The whole day: about " + dur(dl.mins) + ", with driving, visits, any waits and lunch", "Y diwrnod cyfan: tua " + dur(dl.mins) + ", gyda gyrru, ymweliadau, unrhyw aros a chinio") + "</span></p>" +
      (dl.mins > dl.max ? '<p class="vp-note vp-late vp-over">' + T("This day runs about " + dur(dl.mins) + ", longer than " + Ln[0].toLowerCase() + " (about " + dur(dl.max) + "). Leave at another time, choose a longer day, or remove a stop.",
        "Mae’r diwrnod hwn yn para tua " + dur(dl.mins) + ", yn hirach na " + Ln[1].toLowerCase() + " (tua " + dur(dl.max) + "). Gadewch ar amser arall, dewiswch ddiwrnod hirach, neu tynnwch arhosfan.") + "</p>" : "") +
      /* the date the hours are for, and a reminder to check them (3rd list no. 24) */
      '<p class="vp-note vp-hours">' + esc(T("Opening times are for " + dayLabel() + ". Check each place’s official page before you travel.", "Amseroedd agor ar gyfer " + dayLabel() + ". Gwiriwch dudalen swyddogol pob lle cyn teithio.")) + "</p>";
    return '<h2 class="sub-h" tabindex="-1" id="vp-h">' + esc(T("Your day from " + startName[0], "Eich diwrnod: " + startName[1])) + "</h2>" +
      '<div class="vp-day">' + sum + '<div class="vp-cols"><figure class="vp-map">' + mapSvg(route, start, startName) +
      "<figcaption>" + T("The lines show the order of the day, not the roads.", "Mae’r llinellau’n dangos trefn y diwrnod, nid y ffyrdd.") + "</figcaption></figure>" +
      '<div><ul class="vp-plan">' + lis.join("") + "</ul>" +
      addForm(route) +
      "</div></div></div>" +
      '<p class="vp-acts">' + mapLinks(start, route) +
      '<button type="button" class="btn" id="vp-print">' + T("Print this day", "Argraffu’r diwrnod") + "</button>" +
      '<button type="button" class="btn" id="vp-copy">' + T("Copy the link to this day", "Copïo’r ddolen i’r diwrnod") + "</button></p>";
  }

  /* ---------- the form, the address and the buttons ---------- */
  var st = { from: "", len: "day", k: [0, 1, 2, 3, 4, 5], f: 0, o: 0, t: 600, p: null, x: [], nf: 0, d: "" };   /* d: visit date, "" for today (3rd list no. 24) */

  function findStart(q) {
    q = String(q || "").trim();
    var m = /^@(-?\d+(?:\.\d+)?),(-?\d+(?:\.\d+)?)$/.exec(q);
    if (m) return { ll: [+m[1], +m[2]], name: ["your start", "eich man cychwyn"], first: null };
    if (/^s:/.test(q) && IX[q.slice(2)] != null) { var s0 = S[IX[q.slice(2)]]; return { ll: [s0.lat, s0.lon], name: [s0.en, s0.cy], first: IX[q.slice(2)] }; }
    var fq = fold(q);
    if (!fq) return null;
    var hit = null;
    D.t.forEach(function (t) { if (!hit && (fold(t[0]) === fq || fold(t[1]) === fq)) hit = { ll: [t[2], t[3]], name: [t[0], t[1]], first: null }; });
    if (hit) return hit;
    S.forEach(function (s, i) { if (!hit && (fold(s.en) === fq || fold(s.cy) === fq)) hit = { ll: [s.lat, s.lon], name: [s.en, s.cy], first: i }; });
    if (hit) return hit;
    D.t.forEach(function (t) { if (!hit && (fold(t[0]).indexOf(fq) === 0 || fold(t[1]).indexOf(fq) === 0)) hit = { ll: [t[2], t[3]], name: [t[0], t[1]], first: null }; });
    return hit;
  }

  function fromForm() {
    var fd = new FormData(form);
    st.from = String(fd.get("from") || "").trim();
    st.len = fd.get("len") || "day";
    st.k = fd.getAll("k").map(Number);
    if (!st.k.length) st.k = [0, 1, 2, 3, 4, 5];   // "All"
    st.f = fd.get("free") ? 1 : 0;
    st.o = fd.get("out") ? 1 : 0;
    st.t = +fd.get("t") || 600;
    var dd = String(fd.get("d") || ""); st.d = okDate(dd) && dd !== walesToday() ? dd : "";   /* 3rd list no. 24 */
  }
  function toForm() {
    var q = document.getElementById("vp-q");
    var s = findStart(st.from);
    q.value = /^(@|s:)/.test(st.from) && s ? (/^@/.test(st.from) ? T("My location", "Fy lleoliad") : T(s.name[0], s.name[1])) : st.from;
    if (/^@/.test(st.from)) q.dataset.at = st.from; else delete q.dataset.at;
    form.querySelectorAll("input[name=len]").forEach(function (r) { r.checked = r.value === st.len; });
    var every = st.k.length >= 6;
    form.querySelectorAll("input[name=k]").forEach(function (c) { c.checked = !every && st.k.indexOf(+c.value) >= 0; });
    var ka = form.querySelector(".vp-kall"); if (ka) ka.setAttribute("aria-pressed", String(every));
    form.querySelector("input[name=free]").checked = !!st.f;
    form.querySelector("input[name=out]").checked = !!st.o;
    form.querySelector("select[name=t]").value = String(st.t);
    var di = form.querySelector("input[name=d]"); if (di) { di.min = walesToday(); di.value = st.d || walesToday(); }   /* 3rd list no. 24 */
  }
  /* "My location" never goes into the address or a copied link (review list 4, no. 37): the address holds "@here" and the
     place stays in this tab only (sessionStorage); a copied link starts from the nearest town instead */
  function toQuery(share) {
    var fr = /^@/.test(st.from) ? (share ? (st.near || "") : "@here") : st.from;
    var a = ["from=" + encodeURIComponent(fr)];
    if (st.len !== "day") a.push("len=" + st.len);
    if (st.k.length && st.k.length < 6) a.push("k=" + st.k.join(","));
    if (st.f) a.push("f=1");
    if (st.o) a.push("o=1");
    if (st.t !== 600) a.push("t=" + st.t);
    /* the visit date: in the address when it is not today, and always in a copied link, so the day opens the same (3rd list no. 24) */
    var dd = st.d || (share ? VDATE : ""); if (dd) a.push("d=" + dd);
    /* a shared link carries the very stops of this day, in order, so the person it goes to sees the same day, not a new plan
       made from the settings; older links with no stops still plan afresh (review list 3, no. 46) */
    var pin = st.p, nf = st.nf;
    if (share && current && current.route.length) {
      pin = current.route.filter(function (j) { return current.start.first == null || j !== current.start.first; }).map(function (j) { return S[j].id; });
      nf = 1;
    }
    if (pin) a.push("p=" + pin.join(","));
    if (st.x.length) a.push("x=" + st.x.join(","));
    if (nf) a.push("nf=1");
    return a.join("&");
  }
  function shareUrl() { return location.origin + location.pathname + "?" + toQuery(true); }
  function fromQuery() {
    var q = new URLSearchParams(location.search);
    if (!q.get("from")) return false;
    st.from = q.get("from");
    if (st.from === "@here") { try { st.from = sessionStorage.getItem("hc-vp-at") || ""; st.near = sessionStorage.getItem("hc-vp-near") || ""; } catch (e) { st.from = ""; } if (!st.from) return false; }
    st.len = D.L[q.get("len")] ? q.get("len") : "day";
    st.k = q.get("k") ? q.get("k").split(",").map(Number).filter(function (n) { return n >= 0 && n < 6; }) : [0, 1, 2, 3, 4, 5];
    st.f = q.get("f") === "1" ? 1 : 0;
    st.o = q.get("o") === "1" ? 1 : 0;
    st.t = Math.min(900, Math.max(420, +q.get("t") || 600));
    st.p = q.get("p") ? q.get("p").split(",").filter(function (x) { return IX[x] != null; }).map(function (x) { return S[IX[x]].id; }) : null;
    st.x = q.get("x") ? q.get("x").split(",").map(function (x) { return AL[x] || x; }) : [];
    st.nf = q.get("nf") === "1" ? 1 : 0;
    st.d = okDate(q.get("d")) && q.get("d") !== walesToday() ? q.get("d") : "";   /* a past or missing date: today (3rd list no. 24) */
    return true;
  }

  var current = null;
  function go(scroll) {
    var err = document.getElementById("vp-err");
    var s = findStart(st.from);
    if (!s) {
      err.hidden = false;
      err.textContent = T("I could not find “" + st.from + "”. Try a nearby town, or use your location.", "Methwyd dod o hyd i “" + st.from + "”. Rhowch gynnig ar dref gerllaw, neu defnyddiwch eich lleoliad.");
      outEl.innerHTML = "";
      return;
    }
    err.hidden = true;
    setDay(st.d);
    here = { ll: s.ll, mine: /^@/.test(st.from) };
    areaMiles();
    var pins = st.p ? st.p.map(function (id) { return IX[id]; }) : [];
    /* plan, put the stops in the order that keeps to opening hours, and leave out a stop the day still reaches after its
       last entry (never the start or a place the reader added), then fill the day again */
    /* a start at a place that the reader then removed: the place stays the starting point on the map, but is no longer
       the first stop (evening audit, 14 Dec 2026: "Remove" and "Show me another" put it straight back) */
    var first = s.first != null && st.x.indexOf(S[s.first].id) < 0 ? s.first : null;
    var ex = st.x.slice(), keep = {}, lo = first != null ? 1 : 0, route;
    pins.forEach(function (j) { keep[j] = 1; });
    if (first != null) keep[first] = 1;
    S.forEach(function (x, j) {   /* closed before the day could even reach it, or shut today */
      var h = hrs(x);
      if (!keep[j] && ((h && Math.max(st.t + drive(s.ll, [x.lat, x.lon]), h[0]) > h[1]) || shutToday(x))) ex.push(x.id);
    });
    for (var tries = 0; tries < 40; tries++) {
      route = fit(plan(s.ll, st.len, st.k, st.f, st.o, ex, first, pins, !st.nf), s.ll, st.t, st.len, lo);
      var rows = sim(route, s.ll, st.t, st.len).rows, worst = null;
      rows.forEach(function (r) { if (r.late && !keep[r.j] && (!worst || r.late > worst.late)) worst = r; });
      if (!worst) {
        /* the planner's own fill leaves out waits for opening: a stop it chose that waits, in a day now longer than the length
           chosen, makes way and the day is filled again; the reader's own stops are never dropped (review list 9, no. 198; 3rd list no. 25) */
        var dl = dayLen(route, s.ll, st.t, st.len), wt = null;
        if (dl.mins > dl.max) dl.rows.forEach(function (r) { if (r.wait && !keep[r.j] && (!wt || r.wait > wt.wait)) wt = r; });
        /* still too long with no waits (an order kept for opening hours can drive further): the planner's least-wanted stop goes */
        if (dl.mins > dl.max && !wt) dl.rows.forEach(function (r) { if (!keep[r.j] && (!wt || S[r.j].w < S[wt.j].w)) wt = r; });
        if (!wt) break;
        ex.push(S[wt.j].id); continue;
      }
      ex.push(S[worst.j].id);
    }
    if (worst) route = route.filter(function (j) { return keep[j] || !rows.some(function (r) { return r.j === j && r.late; }); });   /* never show a stop it cannot reach in time */
    current = { route: route, start: s };
    try { history.replaceState(null, "", location.pathname + "?" + toQuery()); } catch (e) {}
    if (!route.length && st.nf && st.p && !st.p.length) {
      /* every stop removed on purpose: say so, keep Add a Place, and offer the planned day again (review list 3, no. 49) */
      outEl.innerHTML = '<h2 class="sub-h" tabindex="-1" id="vp-h">' + esc(T("Your day from " + s.name[0], "Eich diwrnod: " + s.name[1])) + "</h2>" +
        '<p class="vp-note">' + T("You have removed all your stops. Add a place below, or plan the day again.", "Rydych chi wedi tynnu pob arhosfan. Ychwanegwch le isod, neu cynlluniwch y diwrnod eto.") + "</p>" +
        addForm([]) + '<p class="vp-acts"><button type="button" class="btn solid" data-replan>' + T("Plan the day again", "Cynllunio’r diwrnod eto") + "</button></p>";
      return;
    }
    if (!route.length) {
      outEl.innerHTML = '<p class="vp-err">' + T("No places to visit match within reach of there. Try more interests, a longer day, or a place nearer the middle of Wales.",
        "Does dim lleoedd i ymweld â nhw sy’n cyfateb o fewn cyrraedd. Rhowch gynnig ar fwy o ddiddordebau, diwrnod hirach, neu le nes at ganol Cymru.") + "</p>";
      return;
    }
    outEl.innerHTML = render(route, s.ll, s.name, st.t, st.len);
    if (scroll) {
      var h = document.getElementById("vp-h");
      h.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth", block: "start" });
      h.focus({ preventScroll: true });
    }
    try { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "visit-plan", title: "Visit planner", event: true }); } catch (e) {}
  }

  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    dropLoc();
    var q = document.getElementById("vp-q"), was = st.from;
    fromForm();
    if (q.dataset.at && (q.value === "My location" || q.value === "Fy lleoliad")) st.from = q.dataset.at;
    /* a new time, length or interest from the same start keeps the places the reader added and removed; the planner may fill
       any time left. A new start, or "Plan a new day", begins afresh (review list 9, no. 197) */
    if (st.from !== was || !current) { st.p = null; st.x = []; }
    st.nf = 0;
    go(true);
    newBtn();
  });
  var newB = null;
  function newBtn() {
    var g = form.querySelector(".vp-go"); if (!g) return;
    if (!newB) {
      newB = document.createElement("button"); newB.type = "button"; newB.className = "btn"; newB.id = "vp-new";
      newB.textContent = T("Plan a new day", "Cynllunio diwrnod newydd");
      newB.addEventListener("click", function () { st.p = null; st.x = []; st.nf = 0; current = null; form.requestSubmit ? form.requestSubmit() : form.dispatchEvent(new Event("submit", { cancelable: true })); });
      g.appendChild(document.createTextNode(" ")); g.appendChild(newB);
    }
    newB.style.display = current ? "" : "none";   /* .btn sets display, so not the hidden attribute */
  }
  /* a location answer that comes back after the reader has typed a town or planned the day is ignored (review list 3, no. 47) */
  var locN = 0, locB = document.getElementById("vp-loc"), locLabel = locB ? locB.innerHTML : "";
  function dropLoc() { locN++; if (locB && locB.disabled) { locB.disabled = false; locB.innerHTML = locLabel; } }
  document.getElementById("vp-q").addEventListener("input", function () { delete this.dataset.at; var g = document.getElementById("vp-geo"); if (g) g.hidden = true; dropLoc(); });
  document.getElementById("vp-loc").addEventListener("click", function () {
    /* the device's real location (site.js, hwFindMe, 23 Nov 2026): it used to give up silently, or plan from a rough guess outside Wales and find nothing */
    var b = this, err = document.getElementById("vp-err"), note = document.getElementById("vp-geo"), label = b.innerHTML;
    function say(el, m) { if (el) { el.hidden = !m; el.textContent = m || ""; } }
    say(err, ""); say(note, "");
    if (!window.hwFindMe) { say(err, T("Your location could not be found. Type a town instead.", "Methwyd canfod eich lleoliad. Teipiwch dref yn lle hynny.")); return; }
    b.disabled = true; b.textContent = T("Finding you…", "Yn chwilio amdanoch…");
    var my = ++locN;
    hwFindMe(D.t, function (at) {
      if (my !== locN) return;
      b.disabled = false; b.innerHTML = label;
      var q = document.getElementById("vp-q");
      if (at.mine) {
        var ll = "@" + at.lat.toFixed(2) + "," + at.lon.toFixed(2);   // to about half a mile: enough for a day out, and kept on your device
        q.value = T("My location", "Fy lleoliad"); q.dataset.at = ll;
        fromForm(); st.from = ll; st.near = at.near || "";
        try { sessionStorage.setItem("hc-vp-at", ll); sessionStorage.setItem("hc-vp-near", st.near); } catch (e) {}
      } else {
        q.value = at.name; delete q.dataset.at;
        fromForm(); st.from = at.name;
      }
      st.p = null; st.x = []; st.nf = 0;
      go(true); newBtn();
      say(note, at.note);
    }, function (m) {
      if (my !== locN) return;
      b.disabled = false; b.innerHTML = label;
      say(err, m);
      var q = document.getElementById("vp-q"); if (q && q.dataset.at) { q.value = ""; delete q.dataset.at; } if (q) q.focus();
    });
  });
  function announce(m) {
    var el = document.getElementById("vp-say");
    if (!el) { el = document.createElement("p"); el.id = "vp-say"; el.className = "vh"; el.setAttribute("role", "status"); outEl.parentNode.insertBefore(el, outEl); }
    el.textContent = ""; setTimeout(function () { el.textContent = m; }, 50);
  }
  outEl.addEventListener("click", function (ev) {
    var b = ev.target.closest("button");
    if (!b || !current) return;
    if (b.hasAttribute("data-replan")) { st.p = null; st.x = []; st.nf = 0; go(true); return; }
    var ids = current.route.map(function (j) { return S[j].id; });
    if (b.dataset.swap || b.dataset.drop) {
      var id = b.dataset.swap || b.dataset.drop, undo = { p: st.p ? st.p.slice() : null, x: st.x.slice(), nf: st.nf };
      st.p = ids.filter(function (x) { return x !== id && (current.start.first == null || x !== S[current.start.first].id); });
      if (st.x.indexOf(id) < 0) st.x.push(id);
      st.nf = b.dataset.drop ? 1 : 0;
      var at = ids.indexOf(id), was = S.filter(function (x) { return x.id === id; })[0], gone = was ? T(was.en, was.cy) : "";
      go(false);
      /* "Show me another" with nothing else in reach keeps the stop it had (audit, 17 Dec 2026, H01): it used to empty the day */
      var kept = false;
      if (b.dataset.swap && current && !current.route.some(function (j) { return ids.indexOf(S[j].id) < 0; })) {
        st.p = undo.p; st.x = undo.x; st.nf = undo.nf; kept = true;
        go(false);
      }
      /* keyboard focus stays on the plan (audit, 11 Dec 2026, item 4): the new stop after "Show me another", the next stop after
         "Remove", and a short spoken note of the change; it used to fall back to the page body */
      var now = current ? current.route.map(function (j) { return S[j].id; }) : [], to = null;
      if (b.dataset.swap) to = now.filter(function (x) { return ids.indexOf(x) < 0; })[0] || null;
      if (!to && now.length) to = now[Math.min(at, now.length - 1)];
      var li = to ? outEl.querySelector('.vp-stop[data-id="' + to + '"]') : null, h3 = li ? li.querySelector("h3") : null;
      var said = h3 ? h3.textContent : "", still = now.indexOf(id) >= 0,
          none = kept ? T("No alternative stop is available. I’ve kept your original stop.", "Nid oes arhosfan arall ar gael. Rwyf wedi cadw eich arhosfan wreiddiol.") : T("No alternative stop is available.", "Nid oes arhosfan arall ar gael.");
      /* say only what really happened (evening audit, 14 Dec 2026): never "X replaced by X" */
      if (to === id) said = "";
      announce(still ? none
             : b.dataset.swap ? (said ? T(gone + " replaced by " + said + ".", "Rhoddwyd " + said + " yn lle " + gone + ".") : T(gone + " removed. ", "Tynnwyd " + gone + ". ") + none)
             : T(gone + " removed." + (said ? " Next stop: " + said + "." : ""), "Tynnwyd " + gone + "." + (said ? " Yr arhosiad nesaf: " + said + "." : "")));
      if (still) { var nb = outEl.querySelector('.vp-stop[data-id="' + id + '"] .vp-links'); if (nb && !nb.querySelector(".vp-none")) nb.insertAdjacentHTML("beforebegin", '<p class="vp-note vp-late vp-none">' + esc(none) + "</p>"); }
      if (h3) { h3.tabIndex = -1; h3.focus({ preventScroll: true }); li.scrollIntoView({ block: "nearest" }); }
      else { var back = outEl.querySelector(".vp-plan"); if (back) back.scrollIntoView({ block: "nearest" }); }
    } else if (b.id === "vp-print") {
      window.print();
    } else if (b.id === "vp-copy") {
      var done = function () { b.textContent = T("Link copied", "Dolen wedi’i chopïo"); };
      /* copying refused (site review, 4 Dec 2026): the link shows, selected, to copy by hand */
      var hand = function () { var i = document.createElement("input"); i.type = "text"; i.readOnly = true; i.value = shareUrl(); i.style.cssText = "display:block;width:100%;margin-top:.4rem;font:inherit"; i.setAttribute("aria-label", T("Link to this plan", "Dolen i’r cynllun hwn")); b.parentNode.insertBefore(i, b.nextSibling); i.focus(); i.select(); b.textContent = T("Copy the link below", "Copïwch y ddolen isod"); };
      try { if (navigator.clipboard) navigator.clipboard.writeText(shareUrl()).then(done, hand); else hand(); } catch (e) { hand(); }
    }
  });
  outEl.addEventListener("submit", function (ev) {
    if (ev.target.id !== "vp-add") return;
    ev.preventDefault();
    /* an exact name first; a part of a name only when one place fits; otherwise say what matched, or that nothing did (review list 3, no. 48) */
    var fq = fold(document.getElementById("vp-addq").value), hit = null, msg = document.getElementById("vp-addmsg");
    function tell(m) { if (msg) { msg.hidden = !m; msg.textContent = m || ""; } }
    if (!fq || !current) return tell(fq ? "" : T("Type the name of a place to add.", "Teipiwch enw lle i’w ychwanegu."));
    S.forEach(function (s, i) { if (hit == null && (fold(s.en) === fq || fold(s.cy) === fq)) hit = i; });
    if (hit == null) {
      var some = []; S.forEach(function (s, i) { if (fold(s.en).indexOf(fq) >= 0 || fold(s.cy).indexOf(fq) >= 0) some.push(i); });
      if (some.length === 1) hit = some[0];
      else if (!some.length) return tell(T("No place called “" + document.getElementById("vp-addq").value.trim() + "” is in the planner. Try another name, or choose one from the list.", "Does dim lle o’r enw “" + document.getElementById("vp-addq").value.trim() + "” yn y cynllunydd. Rhowch gynnig ar enw arall, neu dewiswch un o’r rhestr."));
      else return tell(T(some.length + " places match: ", some.length + " o leoedd yn cyfateb: ") + some.slice(0, 5).map(function (i) { return T(S[i].en, S[i].cy); }).join(", ") + (some.length > 5 ? "…" : "") + T(". Choose one from the list.", ". Dewiswch un o’r rhestr."));
    }
    if (current.route.indexOf(hit) >= 0) return tell(T(S[hit].en + " is already in your day.", "Mae " + S[hit].cy + " yn eich diwrnod yn barod."));
    st.p = current.route.map(function (j) { return S[j].id; }).concat([S[hit].id]);
    st.x = st.x.filter(function (x) { return x !== S[hit].id; });
    st.nf = 1;
    go(false);
    /* the keyboard moves to the new stop, and screen readers hear it was added (review list 9, no. 204) */
    var nli = outEl.querySelector('.vp-stop[data-id="' + S[hit].id + '"]'), nh = nli ? nli.querySelector("h3") : null;
    if (nh) { nh.tabIndex = -1; nh.focus({ preventScroll: true }); nli.scrollIntoView({ block: "nearest" }); }
    announce(T(S[hit].en + " added.", "Ychwanegwyd " + S[hit].cy + "."));
  });

  /* "What would you like to see?": "All" first and lit, the kinds unlit; tap a kind to choose only that, tap more to add
     them, tap All to have everything again (Ifan, 19 Nov 2026, like the ages on the timeline). */
  var kAll = form.querySelector(".vp-kall");
  function syncAll() {
    var any = !!form.querySelector("input[name=k]:checked");
    if (kAll) kAll.setAttribute("aria-pressed", String(!any));
  }
  if (kAll) kAll.addEventListener("click", function () { form.querySelectorAll("input[name=k]").forEach(function (c) { c.checked = false; }); syncAll(); });
  form.querySelectorAll("input[name=k]").forEach(function (c) { c.addEventListener("change", syncAll); });
  (function () { var di = form.querySelector("input[name=d]"); if (di) { di.min = walesToday(); if (!di.value) di.value = walesToday(); } })();
  if (fromQuery()) { toForm(); go(false); newBtn(); }
})();
