/* Games: daily year challenge, Where in Wales?, Welsh names, which figure are you?, word pairs.
   Each page has <div id="g-root" data-game="…"> and a PLAY object written by build.py. */
(function () {
  var d = document, root = d.getElementById("g-root"); if (!root || !window.PLAY) return;
  var P = window.PLAY, kind = root.dataset.game;
  var cy = function () { return d.documentElement.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var $ = function (s) { return root.querySelector(s); };
  var HC = function () { return window.HC; };
  function shuffle(a, rnd) { a = a.slice(); rnd = rnd || Math.random; for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(rnd() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }
  function seeded(seed) { return function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }; }
  /* copying can fail (no permission, an old browser): then the result is shown as text to select and copy by hand (site check, 26 Nov 2026) */
  function copy(btn, txt) {
    var done = function () { var o = btn.textContent; btn.textContent = T("Copied", "Wedi copïo"); setTimeout(function () { btn.textContent = o; }, 1600); };
    var failed = function () {
      var box = btn.parentNode && btn.parentNode.querySelector(".copy-fallback");
      if (!box) { box = document.createElement("div"); box.className = "copy-fallback"; btn.parentNode.insertBefore(box, btn.nextSibling); }
      box.innerHTML = '<p role="status">' + T("I couldn’t copy it for you. Select the text below and copy it yourself:", "Allwn i ddim ei gopïo i chi. Dewiswch y testun isod a’i gopïo eich hun:") + '</p><textarea readonly rows="4" style="width:100%"></textarea>';
      var ta = box.querySelector("textarea"); ta.value = txt; ta.focus(); ta.select();
    };
    try { navigator.clipboard.writeText(txt).then(done, failed); } catch (e) { failed(); }
  }
  /* the date in Wales (UK time), whatever the visitor's own clock zone, so everyone gets the same challenge and it changes at UK
     midnight, summer time included (site review, 4 Dec 2026); a browser without time zone data uses its own date */
  function ukYMD() { var n = new Date(); try { var o = {}; new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/London", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(n).forEach(function (x) { o[x.type] = x.value; }); if (o.year) return [+o.year, +o.month, +o.day]; } catch (e) {} return [n.getFullYear(), n.getMonth() + 1, n.getDate()]; }
  function ukKey(off) { var p = ukYMD(); return new Date(Date.UTC(p[0], p[1] - 1, p[2] + (off || 0))).toISOString().slice(0, 10); }
  var ERA_NAMES = P.ERAN || {};  /* the age names, from build.py (the twelve ages, src/ages12.py) */
  var render;

  /* ================= Daily challenge ================= */
  /* Every finished challenge is kept by its own date, and the streak is worked out from the dates (Ifan, 23 Dec 2026, item 39): a date
     counts once, and yesterday's challenge finished in an older tab after today's joins the run instead of starting it again at 1.
     Statistics from before this kept only their last day and length, so the dates of that run are filled in first. */
  function dayBefore(k, n) { return new Date(Date.parse(k) - n * 864e5).toISOString().slice(0, 10); }
  function dayDone(s, k, win) {
    var real = /^\d{4}-\d\d-\d\d$/, i;
    if (!s.days || typeof s.days !== "object") { s.days = {}; if (real.test(s.last)) for (i = 0; i < Math.min(Math.max(s.streak || 0, 1), 1000); i++) s.days[dayBefore(s.last, i)] = 1; }
    if (s.days[k]) return;
    s.days[k] = 1; s.played = (s.played || 0) + 1; if (win) s.wins = (s.wins || 0) + 1;
    function run(from) { var n = 0; while (s.days[dayBefore(from, n)]) n++; return n; }
    if (!real.test(s.last) || k > s.last) s.last = k;
    s.streak = run(s.last);
    var end = k; while (s.days[dayBefore(end, -1)]) end = dayBefore(end, -1);
    s.best = Math.max(s.best || 0, s.streak, run(end));   // the run this day is part of, even if it isn't the newest
  }
  if (kind === "daily") {
    var pool = P.EV.filter(function (e) { return e[0] >= 500 && !e[1]; });
    pool = shuffle(pool, seeded(20261110));
    var now = new Date(), key = ukKey(0);
    var dayN = Math.round((Date.parse(key) - Date.UTC(2026, 10, 10)) / 864e5);
    /* each date has a fixed puzzle, written once by the build (src/dailyfix.py); the old shuffle is only a spare */
    var fx = P.DAY && P.DAY[key], ev = fx ? [fx[0], 0, fx[1], fx[2], fx[3], fx[4], fx[5], fx[6]] : pool[((dayN % pool.length) + pool.length) % pool.length];
    var j = HC() ? HC().load() : { d: {} }, st = j.daily && j.daily.date === key ? j.daily : { date: key, g: [], done: false, win: false };
    /* the attempt keeps the puzzle it was started on, so a later change to the site can't spoil it */
    if (st.ev && st.ev.length === 8) ev = st.ev; else st.ev = ev;
    var ANS = ev[0], MAX = 6, LO = 500, HI = Math.max(now.getFullYear(), ANS);
    var blank = function (s) { return esc(s).replace(/\b(1[0-9]{3}|20[0-9]{2}|[5-9][0-9]{2})\b/g, "<b>____</b>"); };
    function grade(g) { var a = Math.abs(g - ANS); return a === 0 ? ["#7cc495", "🟩", T("Correct!", "Cywir!")] : a <= 5 ? ["#e8c65a", "🟨", T("So close", "Agos iawn")] : a <= 25 ? ["#f0975a", "🟧", T("Close", "Agos")] : a <= 100 ? ["#f26a62", "🟥", T("Within a century", "O fewn canrif")] : ["#6b7385", "⬛", T("Far off", "Ymhell")]; }
    function persist() {
      if (!HC()) return; var jj = HC().load();
      /* a day finished after midnight keeps today's attempt, if one was started in another tab, and never overwrites a newer state */
      var keep = jj.daily && (jj.daily.date > st.date || (jj.daily.date === st.date && ((jj.daily.done && !st.done) || (jj.daily.g || []).length > st.g.length)));
      if (!keep) jj.daily = st;
      if (st.done) dayDone(jj.d, key, st.win);
      HC().save(jj); HC().check();
    }
    render = function () {
      var rows = "";
      for (var i = 0; i < MAX; i++) {
        var g = st.g[i];
        if (g == null) { rows += '<li class="empty"></li>'; continue; }
        var gr = grade(g);
        rows += '<li style="--k:' + gr[0] + '"><b>' + g + "</b><span>" + gr[2] + (g === ANS ? "" : " · " + (g < ANS ? T("it was later", "roedd yn hwyrach") + " ↑" : T("it was earlier", "roedd yn gynharach") + " ↓")) + "</span><i>" + gr[1] + "</i></li>";
      }
      /* the clue has an id, the year box points to it, and it is read out with the guess that brings it (review list 8, no. 168) */
      var hint = st.g.length >= 3 && !st.done ? '<p class="g-note" id="d-clue">' + T("Clue: it happened in ", "Cliw: digwyddodd yn ") + "<b>" + T((ERA_NAMES[ev[4]] || ["", ""])[0], (ERA_NAMES[ev[4]] || ["", ""])[1]) + "</b>.</p>" : "";
      var h = '<div class="q-top"><span>' + T("Challenge", "Her") + " #" + (dayN + 1) + "</span><span>" + T("Guess", "Cynnig") + " " + Math.min(st.g.length + (st.done ? 0 : 1), MAX) + " / " + MAX + "</span></div>" +
        "<h2>" + blank(T(ev[2], ev[3])) + '</h2><p class="g-ctx">' + blank(T(ev[5], ev[6])) + "</p>";
      if (!st.done) h += '<form class="g-form" id="d-form" autocomplete="off"><label for="d-in" class="sr-only">' + T("Year", "Blwyddyn") + '</label><input class="g-in" id="d-in" inputmode="numeric" pattern="[0-9]*" maxlength="4" placeholder="' + T("Year", "Blwyddyn") + '" aria-describedby="' + (hint ? "d-clue " : "") + 'd-range d-msg" required><button class="btn solid" type="submit">' + T("Guess", "Cynnig") + '</button><span class="g-range" id="d-range">' + T("A year from ", "Blwyddyn o ") + LO + T(" to ", " hyd ") + HI + '</span></form><p class="g-msg" id="d-msg" role="status" aria-live="polite"></p>' + hint;
      h += '<ol class="g-rows">' + rows + "</ol>";
      if (st.done) {
        var jj = HC() ? HC().load() : { d: {} }, squares = st.g.map(function (g) { return grade(g)[1]; }).join("");
        var share = T("History of Wales daily challenge #", "Her y dydd Hanes Cymru #") + (dayN + 1) + " · " + (st.win ? st.g.length : "X") + "/" + MAX + "\n" + squares + "\nhttps://historyofwales.cymru" + (window.hcRoute ? window.hcRoute("daily.html") : "/");
        h += '<div class="g-result"><p class="eyebrow">' + (st.win ? T("You got it", "Fe’i cawsoch") : T("The answer", "Yr ateb")) + '</p><p class="g-big">' + ANS + '</p><p class="g-ctx"><b>' + esc(T(ev[2], ev[3])) + ".</b> " + esc(T(ev[5], ev[6])) + "</p>" +
          '<div class="g-stats"><div><b>' + (jj.d.streak || 0) + "</b><span>" + T("Day streak", "Rhediad") + "</span></div><div><b>" + (jj.d.best || 0) + "</b><span>" + T("Best streak", "Rhediad gorau") + "</span></div><div><b>" + (jj.d.wins || 0) + "/" + (jj.d.played || 0) + "</b><span>" + T("Solved", "Datryswyd") + "</span></div></div>" +
          '<p class="g-share">' + esc(share) + '</p><div class="g-row"><button type="button" class="btn solid" id="d-share">' + T("Copy my result", "Copïo fy nghanlyniad") + '</button><a class="btn" href="timeline.html#ev-' + ev[7] + '">' + T("See it on the timeline", "Gweld ar y llinell amser") + ' →</a></div>' + (NEWDAY
            /* yesterday's challenge finished after midnight (twelfth site check, 27 Nov 2026): a clear way on to today's */
            ? '<p class="g-note">' + T("Today’s challenge is ready.", "Mae her heddiw yn barod.") + '</p><p><button type="button" class="btn solid" id="d-today">' + T("Start today’s challenge", "Dechrau her heddiw") + " →</button></p>"
            : '<p class="g-note">' + T("A new challenge appears at midnight. Come back tomorrow to keep your streak.", "Daw her newydd am hanner nos. Dewch yn ôl yfory i gadw’ch rhediad.") + "</p>") + "</div>";
      }
      root.innerHTML = h;
      var f = $("#d-form");
      if (f) f.onsubmit = function (e) {
        /* a guess is used only by a new year in range (site check, 24 Nov 2026): a repeat or a year outside the range is
           explained beside the box, read out to screen readers, and the count stays the same */
        e.preventDefault(); var raw = $("#d-in").value.trim(), v = parseInt(raw, 10), msg = $("#d-msg");
        var say = function (t) { if (msg) { msg.textContent = ""; setTimeout(function () { msg.textContent = t; }, 30); } var n = $("#d-in"); if (n) { n.select(); n.focus(); } };
        if (!/^[0-9]{1,4}$/.test(raw) || v < LO || v > HI) return say(T("Please enter a year from ", "Rhowch flwyddyn o ") + LO + T(" to ", " hyd ") + HI + ".");
        /* another tab may have moved this day's attempt on: take the newer one first, so an old tab never undoes guesses
           or reopens a finished day (outside review, Ifan 22 Dec 2026) */
        var fresh = HC() && HC().load().daily;
        if (fresh && fresh.date === key && (fresh.done || (fresh.g || []).length > st.g.length)) { st = fresh; if (st.ev && st.ev.length === 8) ev = st.ev; render(); return; }
        if (st.g.indexOf(v) >= 0) return say(T("You’ve already tried ", "Rydych wedi cynnig ") + v + T(".", " eisoes."));
        st.g.push(v); if (v === ANS) { st.done = true; st.win = true; } else if (st.g.length >= MAX) st.done = true;
        persist(); render(); var n = $("#d-in"); if (n) n.focus();
        /* each guess read out to screen readers, from a box that stays put when the game redraws (site check, 26 Nov 2026) */
        var live = d.getElementById("d-live");
        if (!live) { live = d.createElement("p"); live.id = "d-live"; live.className = "sr-only"; live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite"); root.parentNode.insertBefore(live, root.nextSibling); }
        var left = MAX - st.g.length;
        live.textContent = v + ": " + (v === ANS ? T("correct! Solved in " + st.g.length + (st.g.length === 1 ? " guess." : " guesses."), "cywir! Wedi’i datrys mewn " + st.g.length + " cynnig.") : (v < ANS ? T("it was later", "roedd yn hwyrach") : T("it was earlier", "roedd yn gynharach")) + ". " + (st.done ? T("No guesses left. The answer was ", "Dim cynigion ar ôl. Yr ateb oedd ") + ANS + "." : left + T(" guesses left.", " cynnig ar ôl.") + (st.g.length >= 3 ? " " + T("Clue: it happened in ", "Cliw: digwyddodd yn ") + T((ERA_NAMES[ev[4]] || ["", ""])[0], (ERA_NAMES[ev[4]] || ["", ""])[1]) + "." : "")));
      };
      var sb = $("#d-share"); if (sb) sb.onclick = function () { copy(sb, share); };
      var tb = $("#d-today"); if (tb) tb.onclick = function () { location.reload(); };
      if (NEWDAY && !st.done) { var nd = d.createElement("p"); nd.className = "g-note"; nd.setAttribute("role", "status"); nd.textContent = T("It is past midnight, so a new challenge is out. Finish this one, then reload the page for today’s.", "Mae hi wedi hanner nos, felly mae her newydd allan. Gorffennwch hon, yna ail-lwythwch y dudalen i gael her heddiw."); root.appendChild(nd); }
    };
    /* the read-out box is there from the start, so the first guess is heard as well as the rest */
    if (!d.getElementById("d-live") && root.parentNode) { var lv = d.createElement("p"); lv.id = "d-live"; lv.className = "sr-only"; lv.setAttribute("role", "status"); lv.setAttribute("aria-live", "polite"); root.parentNode.insertBefore(lv, root.nextSibling); }
    /* a tab left open past midnight (site check 27 Nov 2026): with nothing half done, today's challenge loads; a challenge
       part-played keeps its own puzzle and guesses, and a note says a new one is out */
    var NEWDAY = false;
    var dayCheck = function () {
      var k2 = ukKey(0);
      if (k2 === key || NEWDAY) return;
      if (st.done || !st.g.length) { location.reload(); return; }
      NEWDAY = true; render();
    };
    d.addEventListener("visibilitychange", function () { if (!d.hidden) dayCheck(); });
    setInterval(dayCheck, 60e3);
  }

  /* ================= Where in Wales? ================= */
  if (kind === "map") {
    var M = P.MAPC, G = null, NS = "http://www.w3.org/2000/svg";
    var proj = function (lat, lon) { return [(lon - M.minx) * M.k * M.sc, (M.maxy - lat) * M.sc]; };
    var unproj = function (x, y) { return [M.maxy - y / M.sc, M.minx + x / (M.k * M.sc)]; };
    var km = function (a, b, c, e) { var R = 6371, r = Math.PI / 180, x = Math.sin((c - a) * r / 2), y = Math.sin((e - b) * r / 2); return 2 * R * Math.asin(Math.sqrt(x * x + Math.cos(a * r) * Math.cos(c * r) * y * y)); };
    var all = P.PL.map(function (p) { return [p[1], p[2], p[3], p[4], "place-" + p[0] + ".html"]; }).concat(P.TW.map(function (t) { return [t[0], t[1], t[2], t[3], (P.TWL || {})[t[0]] || ""]; }));
    /* (review list 9, no. 221) no destination twice in one game: drop any later entry whose folded English or Welsh name matches,
       or which sits within about half a mile of one already kept; places come first, so a place keeps its history link */
    var fold = function (t) { return String(t || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim(); };
    all = (function (src) {
      var seen = {}, kept = [];
      src.forEach(function (e) {
        var a = fold(e[0]), b = fold(e[1]);
        if ((a && seen[a]) || (b && seen[b]) || kept.some(function (k) { return Math.abs(k[2] - e[2]) < 0.006 && Math.abs(k[3] - e[3]) < 0.009; })) return;
        if (a) seen[a] = 1; if (b) seen[b] = 1; kept.push(e);
      });
      return kept;
    })(all);
    var newGame = function () { G = { r: 0, total: 0, qs: shuffle(all).slice(0, 5), guess: null, pts: 0, km: 0 }; };
    newGame();
    /* keyboard play (outside review, 19 Nov 2026): Tab to the map, arrow keys move a marker, Enter guesses; the result is read out */
    /* where the keyboard marker is, read out after each arrow key (follow-up audit, 29 Nov 2026): a square on a grid of A to F across and 1 to 7 down, and a compass part of Wales */
    var square = function (x, y) {
      var c = Math.max(0, Math.min(5, Math.floor(x / 100))), r = Math.max(0, Math.min(6, Math.floor(y / 96))), a = y < 224 ? 0 : y < 448 ? 1 : 2, b = x < 200 ? 0 : x < 400 ? 1 : 2;
      var en = [["north-west", "north", "north-east"], ["west", "middle", "east"], ["south-west", "south", "south-east"]][a][b], cyw = [["gogledd-orllewin", "gogledd", "gogledd-ddwyrain"], ["gorllewin", "canol", "dwyrain"], ["de-orllewin", "de", "de-ddwyrain"]][a][b];
      return "ABCDEF"[c] + (r + 1) + ", " + T("the " + en + " of the map", cyw + " y map");
    };
    var where = function () { return T("Marker in square ", "Marciwr yn sgwâr ") + square(kx, ky) + "."; };
    var kx = 300, ky = 336, live = document.createElement("p");
    live.className = "sr-only"; live.setAttribute("role", "status"); live.setAttribute("aria-live", "polite");
    root.parentNode.insertBefore(live, root.nextSibling);
    render = function () {
      if (G.r >= 5) {
        var s = G.total, msg = s >= 400 ? T("Outstanding. You could draw the map yourself.", "Rhagorol. Gallech dynnu’r map eich hun.") : s >= 300 ? T("Da iawn! You know your way around.", "Da iawn! Rydych chi’n adnabod y wlad.") : s >= 150 ? T("Not bad. The map on the home page will help.", "Ddim yn ddrwg. Bydd y map ar yr hafan o gymorth.") : T("Wales is bigger than it looks. Try again.", "Mae Cymru’n fwy nag y mae’n edrych. Rhowch gynnig arall.");
        root.innerHTML = '<p class="eyebrow">' + T("Final score", "Sgôr terfynol") + '</p><p class="g-big">' + s + "<small style=\"font-size:.35em;color:var(--muted)\"> / 500</small></p><h2>" + msg + '</h2><div class="g-row"><button type="button" class="btn solid" id="m-again">' + T("Play again", "Chwarae eto") + '</button><button type="button" class="btn" id="m-share">' + T("Copy my score", "Copïo fy sgôr") + "</button></div>";
        if (s >= 300 && HC()) HC().flag("map300");
        $("#m-again").onclick = function () { newGame(); render(); };
        var b = $("#m-share"); b.onclick = function () { copy(b, T("I scored " + s + "/500 in Where in Wales? on History of Wales. Can you beat me? ", "Sgoriais " + s + "/500 yn Ble yng Nghymru? ar Hanes Cymru. Allwch chi wneud yn well? ") + "https://historyofwales.cymru" + (window.hcRoute ? window.hcRoute("map-game.html") : "/")); };
        return;
      }
      var q = G.qs[G.r], done = G.guess != null, xy = proj(q[2], q[3]);
      var marks = "";
      if (done) {
        var gp = proj(G.guess[0], G.guess[1]), right = xy[0] > 400;
        marks = '<line class="link" x1="' + gp[0] + '" y1="' + gp[1] + '" x2="' + xy[0] + '" y2="' + xy[1] + '"/><circle class="guess" cx="' + gp[0] + '" cy="' + gp[1] + '" r="7"/><circle class="real" cx="' + xy[0] + '" cy="' + xy[1] + '" r="9"/><text x="' + (xy[0] + (right ? -14 : 14)) + '" y="' + (xy[1] + 4) + '" text-anchor="' + (right ? "end" : "start") + '">' + esc(T(q[0], q[1])) + "</text>";
      }
      root.innerHTML = '<div class="q-top"><span>' + T("Round", "Rownd") + " " + (G.r + 1) + " / 5</span> <span>" + T("Score", "Sgôr") + " " + G.total + "</span></div><h2>" + T("Where is ", "Ble mae ") + '<span style="color:var(--gold)">' + esc(T(q[0], q[1])) + "</span>?</h2>" +
        '<p class="g-note">' + (done ? "<b style=\"color:var(--ink)\">" + (G.km < 1 ? T("Spot on", "Yn union") : Math.round(G.km * 0.621371) + " " + T(Math.round(G.km * 0.621371) === 1 ? "mile away" : "miles away", "milltir i ffwrdd")) + "</b> · +" + G.pts + " " + T("points", "pwynt") : T("Tap the map where you think it is.", "Tapiwch y map lle credwch ei fod.") + '<span class="g-kb"> ' + T("With a keyboard: Tab to the map, move the marker with the arrow keys (hold Shift for big steps, Alt for small ones) and press Enter.", "Gyda bysellfwrdd: Tab i’r map, symudwch y marciwr â’r bysellau saeth (daliwch Shift am gamau mawr, Alt am gamau bach) a phwyswch Enter.") + "</span>") + "</p>" +
        '<svg class="g-map" id="g-map" viewBox="-20 -20 640 712" ' + (done ? 'role="img" aria-label="' + T("Map of Wales", "Map Cymru") + '"' : 'tabindex="0" role="application" aria-roledescription="' + T("map", "map") + '" aria-label="' + T("Map of Wales, in squares A to F across and 1 to 7 down. Move the marker with the arrow keys, then press Enter to guess where ", "Map Cymru, mewn sgwariau A i F ar draws ac 1 i 7 i lawr. Symudwch y marciwr â’r bysellau saeth, yna pwyswch Enter i ddyfalu ble mae ") + esc(T(q[0], q[1])) + T(" is.", ".") + '"') + '><path class="land" d="' + P.OUT + '"/>' + marks +
        (done ? "" : '<g class="kb-mark" id="kb-mark" transform="translate(' + kx + " " + ky + ')"><circle r="11"/><path d="M-18 0H-6M6 0H18M0 -18V-6M0 6V18"/></g>') + "</svg>" +
        (done ? '<div class="g-row"><button type="button" class="btn solid" id="m-next">' + (G.r < 4 ? T("Next place", "Lle nesaf") : T("See my score", "Gweld fy sgôr")) + " →</button>" + (q[4] ? '<a class="btn" href="' + q[4] + '">' + T("Read about it", "Darllen amdano") + "</a>" : "") + "</div>" : "");
      var svg = $("#g-map");
      var guess = function (ll) {
        G.guess = ll; G.km = km(ll[0], ll[1], q[2], q[3]); G.pts = Math.round(100 * Math.exp(-G.km / 45)); G.total += G.pts; render(); var n = $("#m-next"); if (n) n.focus({ preventScroll: true });
        live.textContent = (G.km < 1 ? T("Spot on", "Yn union") : Math.round(G.km * 0.621371) + " " + T(Math.round(G.km * 0.621371) === 1 ? "mile away" : "miles away", "milltir i ffwrdd")) + ". +" + G.pts + " " + T("points", "pwynt") + ". " + T("Score", "Sgôr") + " " + G.total + "." +
          /* where it really is, read out too, on the same grid as the keyboard marker (review list 6, no. 100) */
          (function () { var pq = proj(q[2], q[3]); return " " + T("It is in square ", "Mae yn sgwâr ") + square(pq[0], pq[1]) + "."; })();
      };
      if (!done) svg.addEventListener("click", function (e) {
        var pt = svg.createSVGPoint(); pt.x = e.clientX; pt.y = e.clientY; var p = pt.matrixTransform(svg.getScreenCTM().inverse());
        guess(unproj(p.x, p.y));
      });
      if (!done) svg.addEventListener("keydown", function (e) {
        var st = e.shiftKey ? 40 : e.altKey ? 1 : 10, mk = $("#kb-mark");   /* Alt: a fine step, so a full 100 can be reached by keyboard (review list 7, no. 129) */
        if (e.key === "ArrowLeft") kx -= st; else if (e.key === "ArrowRight") kx += st; else if (e.key === "ArrowUp") ky -= st; else if (e.key === "ArrowDown") ky += st;
        else if (e.key === "Enter" || e.key === " ") { e.preventDefault(); guess(unproj(kx, ky)); return; } else return;
        e.preventDefault(); kx = Math.max(-10, Math.min(610, kx)); ky = Math.max(-10, Math.min(682, ky));
        if (mk) mk.setAttribute("transform", "translate(" + kx + " " + ky + ")");
        live.textContent = where();
      });
      /* the next round puts focus on the new map, so the arrow keys work at once, and says which place to find; after the last
         round the score is read out and focus goes to Play again (review list 3, no. 34) */
      var nx = $("#m-next"); if (nx) nx.onclick = function () {
        G.r++; G.guess = null; kx = 300; ky = 336; render(); root.scrollIntoView({ block: "start", behavior: "auto" });
        if (G.r >= 5) { live.textContent = T("Final score ", "Sgôr terfynol ") + G.total + " / 500."; var ag = $("#m-again"); if (ag) ag.focus({ preventScroll: true }); }
        else { var nq = G.qs[G.r]; live.textContent = T("Round ", "Rownd ") + (G.r + 1) + " / 5. " + T("Where is ", "Ble mae ") + T(nq[0], nq[1]) + "?"; var mp = $("#g-map"); if (mp) mp.focus({ preventScroll: true }); }
      };
    };
  }

  /* ================= Welsh names ================= */
  if (kind === "names") {
    var SN = {
      morris: ["From Morys (Maurice), with the ending -s.", "O Morys, y ffurf Gymraeg ar Maurice, gyda’r terfyniad -s."],   /* the two of Family History's twenty that were missing (review list 8, no. 161) */
      harris: ["From Harri (Harry), with the ending -s.", "O Harri, y ffurf Gymraeg ar Harry, gyda’r terfyniad -s."],
      jones: ["John’s child. Jones comes from Jon or Jone, forms of John, with the ending -s. The most common surname in Wales.", "Plentyn John. Daw Jones o Jon neu Jone, ffurfiau ar John, gyda’r terfyniad -s. Y cyfenw mwyaf cyffredin yng Nghymru."],
      williams: ["William’s child. ‘Gwilym’ in Welsh.", "Plentyn William, sef Gwilym."],
      davies: ["David’s child, from ‘Dafydd’ and its pet form ‘Dai’. The patron saint’s name.", "Plentyn Dafydd, a’i ffurf anwes ‘Dai’. Enw’r nawddsant."],
      evans: ["Evan’s child. ‘Ifan’ or ‘Ieuan’ is the Welsh form of John.", "Plentyn Ifan neu Ieuan, ffurf Gymraeg ar John."],
      thomas: ["From the given name Thomas, ‘Tomos’ in Welsh.", "O’r enw bedydd Tomos."],
      roberts: ["Robert’s child. A Norman name taken up eagerly in north Wales.", "Plentyn Robert. Enw Normanaidd a fabwysiadwyd yn frwd yn y gogledd."],
      hughes: ["Hugh’s child. ‘Huw’ in Welsh, often used for the older Welsh name Hywel.", "Plentyn Huw, a ddefnyddid yn aml am yr hen enw Hywel."],
      lewis: ["An English form used for ‘Llywelyn’, the name of two great princes of Gwynedd.", "Ffurf Saesneg a ddefnyddid am ‘Llywelyn’, enw dau o dywysogion mawr Gwynedd."],
      morgan: ["A very old Welsh name, ‘Morcant’, borne by the kings who gave Morgannwg (Glamorgan) its name.", "Hen enw Cymraeg, ‘Morcant’, enw’r brenhinoedd a roddodd ei enw i Forgannwg."],
      griffiths: ["From ‘Gruffudd’, a name of Welsh kings and princes: ‘strong lord’.", "O ‘Gruffudd’, enw brenhinoedd a thywysogion Cymru."],
      edwards: ["Edward’s child. In Wales it often stood in for the Welsh name Iorwerth.", "Plentyn Edward. Yng Nghymru safai’n aml am yr enw Iorwerth."],
      owen: ["From ‘Owain’, the name of Owain Gwynedd and Owain Glyndŵr.", "O ‘Owain’, enw Owain Gwynedd ac Owain Glyndŵr."],
      james: ["From the given name James, ‘Iago’ in Welsh.", "O’r enw bedydd James, sef Iago."],
      price: ["ap Rhys: ‘son of Rhys’. The ‘ap’ fused onto the name.", "ap Rhys: ‘mab Rhys’. Glynodd yr ‘ap’ wrth yr enw."],
      powell: ["ap Hywel: ‘son of Hywel’.", "ap Hywel: ‘mab Hywel’."],
      bowen: ["ab Owain: ‘son of Owain’.", "ab Owain: ‘mab Owain’."],
      bevan: ["ab Ifan: ‘son of Ifan’. Aneurin Bevan’s surname.", "ab Ifan: ‘mab Ifan’. Cyfenw Aneurin Bevan."],
      pritchard: ["ap Rhisiart: ‘son of Richard’.", "ap Rhisiart: ‘mab Rhisiart’."],
      parry: ["ap Harri: ‘son of Harry’.", "ap Harri: ‘mab Harri’."],
      pugh: ["ap Huw: ‘son of Huw’.", "ap Huw: ‘mab Huw’."],
      probert: ["ap Robert: ‘son of Robert’.", "ap Robert: ‘mab Robert’."],
      prosser: ["ap Rosser: ‘son of Roger’.", "ap Rosser: ‘mab Rosser’."],
      prothero: ["ap Rhydderch: ‘son of Rhydderch’.", "ap Rhydderch: ‘mab Rhydderch’."],
      penry: ["ap Henri: ‘son of Henry’.", "ap Henri: ‘mab Henri’."],
      bellis: ["ab Elis: ‘son of Elis’.", "ab Elis: ‘mab Elis’."],
      beynon: ["ab Einion: ‘son of Einion’.", "ab Einion: ‘mab Einion’."],
      lloyd: ["From ‘llwyd’, grey or brown: a nickname for someone with grey hair. English clerks could not write ‘ll’.", "O ‘llwyd’: llysenw ar rywun â gwallt llwyd. Ni allai clercod Saesneg ysgrifennu ‘ll’."],
      vaughan: ["From ‘fychan’, small or younger: used to tell a son from a father of the same name.", "O ‘fychan’: i wahaniaethu rhwng mab a thad o’r un enw."],
      gough: ["From ‘coch’, red: a nickname for someone red-haired.", "O ‘coch’: llysenw ar rywun pengoch."],
      wynn: ["From ‘gwyn’, white or fair, also meaning blessed.", "O ‘gwyn’, sydd hefyd yn golygu bendigaid."],
      gwynne: ["From ‘gwyn’, white or fair, also meaning blessed.", "O ‘gwyn’, sydd hefyd yn golygu bendigaid."],
      howells: ["From ‘Hywel’, ‘eminent’: the name of Hywel Dda.", "O ‘Hywel’, enw Hywel Dda."],
      rees: ["From ‘Rhys’, the name of the princes of Deheubarth.", "O ‘Rhys’, enw tywysogion Deheubarth."],
      phillips: ["Philip’s child. Common in Pembrokeshire.", "Plentyn Phylip. Cyffredin yn Sir Benfro."],
      jenkins: ["‘Little John’: a pet form brought by Flemish settlers and taken up in south Wales.", "‘Siôn bach’: ffurf anwes a ddaeth gyda’r Ffleminiaid ac a fabwysiadwyd yn y de."],
      meredith: ["From ‘Maredudd’, an old princely name.", "O ‘Maredudd’, hen enw tywysogaidd."],
      llewellyn: ["From ‘Llywelyn’, the name of Llywelyn Fawr and Llywelyn ap Gruffudd.", "O ‘Llywelyn’, enw Llywelyn Fawr a Llywelyn ap Gruffudd."],
      maddox: ["From ‘Madog’, ‘fortunate’, with an English -s.", "O ‘Madog’ gydag -s Saesneg."],
      tudor: ["From ‘Tudur’. The family of Penmynydd on Ynys Môn who became kings of England.", "O ‘Tudur’. Teulu Penmynydd ym Môn a ddaeth yn frenhinoedd Lloegr."],
      sayce: ["From ‘Sais’, Englishman: a nickname for someone who spoke English or had lived in England.", "O ‘Sais’: llysenw ar rywun a siaradai Saesneg neu a fu’n byw yn Lloegr."],
      walsh: ["‘The Welshman’: the name the English and Irish gave to people from Wales.", "‘Y Cymro’: yr enw a roddai’r Saeson a’r Gwyddelod ar bobl o Gymru."],
      voyle: ["From ‘moel’, bald.", "O ‘moel’."],
      dee: ["From ‘du’, black or dark-haired.", "O ‘du’: rhywun gwallt tywyll."],
      gethin: ["From ‘cethin’, swarthy or fierce.", "O ‘cethin’: tywyll neu ffyrnig."],
      anwyl: ["From ‘annwyl’, dear or beloved.", "O ‘annwyl’."],
      nanney: ["A place-name surname, from Nannau near Dolgellau. Rare in Wales, where most surnames come from fathers’ names.", "Cyfenw o enw lle, Nannau ger Dolgellau. Prin yng Nghymru, lle daw’r rhan fwyaf o gyfenwau o enwau tadau."],
      mostyn: ["A place-name surname from Mostyn in Flintshire. The family chose it in the 1500s when told their string of ‘ap’s was too long for an English court.", "Cyfenw o enw lle, Mostyn yn Sir y Fflint. Dewisodd y teulu ef yn y 1500au pan ddywedwyd bod eu rhes o ‘ap’ yn rhy hir i lys Saesneg."]
    };
    var ALIAS = { davis: "davies", evan: "evans", hugh: "hughes", griffith: "griffiths", owens: "owen", pryce: "price", preece: "price", prys: "price", howell: "howells", powel: "powell", bevin: "bevan", prichard: "pritchard", pugh: "pugh", pew: "pugh", floyd: "lloyd", llwyd: "lloyd", vaughn: "vaughan", fychan: "vaughan", gooch: "gough", goch: "gough", wynne: "wynn", wyn: "wynn", gwyn: "wynn", gwynn: "gwynne", rhys: "rees", reese: "rees", rice: "rees", reece: "rees", philips: "phillips", jenkin: "jenkins", llewelyn: "llewellyn", llywelyn: "llewellyn", maddocks: "maddox", madoc: "maddox", tudur: "tudor", welsh: "walsh", welch: "walsh", lewes: "lewis", roberts: "roberts", robert: "roberts", william: "williams", edward: "edwards", john: "jones", bennion: "beynon", beinon: "beynon", protheroe: "prothero", meredydd: "meredith", maredudd: "meredith" };
    var CYN = { john: "Siôn", david: "Dafydd", dave: "Dafydd", william: "Gwilym", will: "Gwilym", evan: "Ifan", hugh: "Huw", richard: "Rhisiart", thomas: "Tomos", tom: "Tomos", james: "Iago", edward: "Iorwerth", stephen: "Steffan", steven: "Steffan", peter: "Pedr", paul: "Pawl", andrew: "Andreas", michael: "Mihangel", george: "Siôr", henry: "Harri", harry: "Harri", philip: "Phylip", mary: "Mair", margaret: "Marged", elizabeth: "Elisabeth", catherine: "Catrin", katherine: "Catrin", kate: "Catrin", jane: "Siân", jean: "Siân", joan: "Siwan", alice: "Alys", helen: "Elen", ellen: "Elen", sarah: "Sara", eleanor: "Elinor", matthew: "Mathew", mark: "Marc", luke: "Luc", jacob: "Iago", owen: "Owain", griffith: "Gruffudd", rees: "Rhys", lewis: "Llywelyn", howell: "Hywel", roger: "Rosser", walter: "Gwallter", morris: "Morys", maurice: "Morys", geoffrey: "Sieffre", jeffrey: "Sieffre", charles: "Siarl", anne: "Ann", anna: "Ann", martha: "Martha", lucy: "Lleucu", gwen: "Gwen", daniel: "Deiniol", joseph: "Ioseff", samuel: "Samiwel", nicholas: "Nicolas", laura: "Lowri", emily: "Emlyn" };
    delete CYN.emily;
    var sex = "m", psex = "m", cap = function (s) { s = s.trim().replace(/\s+/g, " "); return s ? s.charAt(0).toUpperCase() + s.slice(1) : ""; };
    var cyName = function (s) { var k = s.trim().toLowerCase(); return CYN[k] || cap(s); };
    var link = function (parent) { if (sex === "f") return "ferch"; return /^[aeiouwyâêîôûŵŷAEIOUWY]/.test(parent) ? "ab" : "ap"; };
    var vals = { sn: "", a: "", b: "", c: "" };
    render = function () {
      root.innerHTML = "<h2>" + T("What does your surname mean?", "Beth yw ystyr eich cyfenw?") + '</h2><p class="g-ctx">' + T("Until Tudor times most Welsh people had no fixed surname. You were your father’s child: Rhys ap Gruffudd, Gwenllian ferch Gruffudd. When English law demanded surnames, the father’s name was frozen in place, which is why so few surnames cover so many Welsh families.", "Hyd at oes y Tuduriaid nid oedd gan y rhan fwyaf o’r Cymry gyfenw sefydlog. Plentyn eich tad oeddech: Rhys ap Gruffudd, Gwenllian ferch Gruffudd. Pan fynnodd cyfraith Lloegr gyfenwau, rhewyd enw’r tad yn ei le, a dyna pam mae cyn lleied o gyfenwau gan gynifer o deuluoedd Cymru.") + "</p>" +
        '<form class="g-form" id="sn-form" autocomplete="off"><label for="sn-in" class="sr-only">' + T("Surname", "Cyfenw") + '</label><input class="g-in txt" id="sn-in" placeholder="' + T("Type a surname, e.g. Powell", "Teipiwch gyfenw, e.e. Powell") + '" value="' + esc(vals.sn) + '"></form><div class="sn-out" id="sn-out" aria-live="polite"></div>' +
        '<div class="sn-list" id="sn-list">' + ["Jones", "Davies", "Price", "Powell", "Bevan", "Lloyd", "Vaughan", "Gough", "Pritchard", "Morgan", "Tudor", "Sayce"].map(function (n) { return '<button type="button">' + n + "</button>"; }).join("") + "</div>" +
        '<h2 class="g-sub">' + T("Your name in the age of the princes", "Eich enw yn oes y tywysogion") + '</h2><p class="g-ctx">' + T("Enter your first name, a parent’s first name, and a grandparent’s if you like. Medieval Welsh people could recite their line back seven generations or more.", "Rhowch eich enw cyntaf, enw cyntaf rhiant, ac enw taid neu nain os dymunwch. Gallai Cymry’r Oesoedd Canol adrodd eu hachau’n ôl saith cenhedlaeth neu fwy.") + "</p>" +
        '<div class="seg2" role="group" aria-label="' + T("I am a", "Rwy’n") + '"><button type="button" data-sex="m" aria-pressed="' + (sex === "m") + '">' + T("Son (ap)", "Mab (ap)") + '</button><button type="button" data-sex="f" aria-pressed="' + (sex === "f") + '">' + T("Daughter (ferch)", "Merch (ferch)") + "</button></div>" +
        '<div class="g-form"><label class="sr-only" for="n-a">' + T("Your first name", "Eich enw cyntaf") + '</label><input class="g-in txt" id="n-a" placeholder="' + T("Your first name", "Eich enw cyntaf") + '" value="' + esc(vals.a) + '"><label class="sr-only" for="n-b">' + T("Parent’s first name", "Enw cyntaf rhiant") + '</label><input class="g-in txt" id="n-b" placeholder="' + T("Parent’s first name", "Enw cyntaf rhiant") + '" value="' + esc(vals.b) + '"><label class="sr-only" for="n-c">' + T("Grandparent’s first name (optional)", "Enw cyntaf taid neu nain (dewisol)") + '</label><input class="g-in txt" id="n-c" placeholder="' + T("Grandparent (optional)", "Taid neu nain (dewisol)") + '" value="' + esc(vals.c) + '"></div>' +
        /* the parent's own link to the grandparent: a mother is "ferch", never "ap" (review list 4, no. 43) */
        '<div class="seg2" role="group" aria-label="' + T("Your parent is your", "Eich rhiant yw eich") + '"><button type="button" data-psex="m" aria-pressed="' + (psex === "m") + '">' + T("Parent is my father", "Fy nhad yw’r rhiant") + '</button><button type="button" data-psex="f" aria-pressed="' + (psex === "f") + '">' + T("Parent is my mother", "Fy mam yw’r rhiant") + "</button></div>" +
        '<div class="sn-out" id="n-out" aria-live="polite"></div>';
      var lookup = function () {
        var raw = $("#sn-in").value; vals.sn = raw; var k = raw.trim().toLowerCase().replace(/[^a-zâêîôûŵŷ]/g, "");
        var find = function (k) { return SN[k] || SN[ALIAS[k]] || (k.slice(-1) === "s" ? SN[k.slice(0, -1)] : null) || SN[k + "s"]; };
        var hit = find(k);
        /* a double-barrelled name (Jones-Davies, Lloyd George): the whole name first, then each part, one origin to a line (review list 8, no. 195) */
        var parts = raw.trim().toLowerCase().split(/[\s\-‐–]+/).map(function (w) { return w.replace(/[^a-zâêîôûŵŷ]/g, ""); }).filter(Boolean);
        if (!hit && parts.length > 1) {
          var got = parts.map(function (w) { var h = find(w); return h ? "<b>" + esc(cap(w)) + "</b><span>" + T(h[0], h[1]) + "</span>" : ""; }).filter(Boolean);
          if (got.length) { $("#sn-out").innerHTML = "<b>" + esc(cap(raw)) + "</b><span>" + T("Each part of the name has its own origin:", "Mae tarddiad ei hun i bob rhan o’r enw:") + "</span>" + got.join(""); return; }
        }
        $("#sn-out").innerHTML = !k ? "<span>" + T("Type a surname above, or choose one below.", "Teipiwch gyfenw uchod, neu dewiswch un isod.") + "</span>" : hit ? "<b>" + esc(cap(raw)) + "</b><span>" + T(hit[0], hit[1]) + "</span>" : "<b>" + esc(cap(raw)) + "</b><span>" + T("Not in our list of Welsh surnames yet. If it starts with P or B, try reading it as ‘ap’ plus a name: Probert is ap Robert.", "Nid yw yn ein rhestr o gyfenwau Cymreig eto. Os yw’n dechrau â P neu B, ceisiwch ei ddarllen fel ‘ap’ ac enw: ap Robert yw Probert.") + "</span>";
      };
      var make = function () {
        vals.a = $("#n-a").value; vals.b = $("#n-b").value; vals.c = $("#n-c").value;
        var a = cyName(vals.a), b = cyName(vals.b), c = cyName(vals.c);
        if (!a || !b) { $("#n-out").innerHTML = "<span>" + T("Your name will appear here.", "Bydd eich enw’n ymddangos yma.") + "</span>"; return; }
        var name = a + " " + link(b) + " " + b + (c ? " " + (psex === "f" ? "ferch" : /^[aeiouwyâêîôûŵŷAEIOUWY]/.test(c) ? "ab" : "ap") + " " + c : "");
        var notes = [vals.a, vals.b, vals.c].filter(function (x) { return CYN[x.trim().toLowerCase()]; }).map(function (x) { return cap(x) + " → " + CYN[x.trim().toLowerCase()]; });
        $("#n-out").innerHTML = "<b>" + esc(name) + "</b><span>" + T("‘" + (sex === "f" ? "ferch" : "ap") + "’ means ‘" + (sex === "f" ? "daughter" : "son") + " of’. ‘ap’ becomes ‘ab’ before a vowel.", "Mae ‘ap’ yn troi’n ‘ab’ o flaen llafariad.") + (notes.length ? " " + T("Welsh forms used: ", "Ffurfiau Cymraeg: ") + esc(notes.join(", ")) + "." : "") + "</span>";
      };
      $("#sn-in").oninput = lookup; $("#sn-form").onsubmit = function (e) { e.preventDefault(); };
      $("#sn-list").onclick = function (e) { var b = e.target.closest("button"); if (b) { $("#sn-in").value = b.textContent; lookup(); } };
      ["#n-a", "#n-b", "#n-c"].forEach(function (id) { $(id).oninput = make; });
      root.querySelectorAll("[data-psex]").forEach(function (b) { b.onclick = function () { psex = b.dataset.psex; vals.a = $("#n-a").value; vals.b = $("#n-b").value; vals.c = $("#n-c").value; render(); /* (review list 9, no. 220) focus back on the same button after the redraw */ var nb = root.querySelector('[data-psex="' + psex + '"]'); if (nb) nb.focus({ preventScroll: true }); }; });
      root.querySelectorAll("[data-sex]").forEach(function (b) { b.onclick = function () { sex = b.dataset.sex; vals.a = $("#n-a").value; vals.b = $("#n-b").value; vals.c = $("#n-c").value; render(); /* (review list 9, no. 220) focus back on the same button after the redraw */ var nb = root.querySelector('[data-sex="' + sex + '"]'); if (nb) nb.focus({ preventScroll: true }); }; });
      lookup(); make();
    };
  }

  /* ================= Which figure are you? ================= */
  if (kind === "hero") {
    var H = { i: 0, tally: {} };
    render = function () {
      if (H.i >= P.HQ.length) {
        var best = null, bn = -1; Object.keys(P.HEROES).forEach(function (k) { var n = H.tally[k] || 0; if (n > bn) { bn = n; best = k; } });
        var h = P.HEROES[best], share = T("I am " + h[4] + " (“" + h[0] + "”) on History of Wales. Which figure from Welsh history are you? ", "Fi yw " + h[5] + " (“" + h[1] + "”) ar Hanes Cymru. Pa ffigwr o hanes Cymru ydych chi? ") + "https://historyofwales.cymru" + (window.hcRoute ? window.hcRoute("hero.html") : "/");
        root.innerHTML = '<div class="g-hero-card"><p class="eyebrow">' + T("You are", "Chi yw") + "</p><h2>" + esc(T(h[4], h[5])) + '</h2><p class="who">' + esc(T(h[0], h[1])) + " · " + esc(T(h[6], h[7] || h[6])) + '</p><p class="g-ctx">' + esc(T(h[2], h[3])) + '</p></div><div class="g-row"><a class="btn solid" href="person-' + best + '.html">' + T("Read their story", "Darllen eu stori") + ' →</a><button type="button" class="btn" id="h-share">' + T("Copy to share", "Copïo i’w rannu") + '</button><button type="button" class="btn" id="h-again">' + T("Start again", "Dechrau eto") + "</button></div>";
        var b = $("#h-share"); b.onclick = function () { copy(b, share); };
        $("#h-again").onclick = function () { H = { i: 0, tally: {} }; render(); };
        return;
      }
      var q = P.HQ[H.i];
      root.innerHTML = '<div class="q-top"><span>' + T("Question", "Cwestiwn") + " " + (H.i + 1) + " / " + P.HQ.length + "</span></div><h2>" + esc(T(q[0], q[1])) + '</h2><div class="g-opts">' + q[2].map(function (a, i) { return '<button type="button" data-i="' + i + '">' + esc(T(a[0], a[1])) + "</button>"; }).join("") + "</div>";
      root.querySelectorAll(".g-opts button").forEach(function (b) { b.onclick = function () { var k = q[2][+b.dataset.i][2]; H.tally[k] = (H.tally[k] || 0) + 1; H.i++; render(); var f = root.querySelector(".g-opts button"); if (f) f.focus({ preventScroll: true }); }; });
    };
  }

  /* ================= Word pairs ================= */
  if (kind === "pairs") {
    var WORDS = [["draig", "dragon", "draig"], ["castell", "castle", "castell"], ["mynydd", "mountain", "mynydd"], ["môr", "sea", "môr"], ["afon", "river", "afon"], ["llyfr", "book", "llyfr"], ["brenin", "king", "brenin"], ["cân", "song", "cân"], ["telyn", "harp", "telyn"], ["glo", "coal", "glo"], ["llechen", "slate", "llechen"], ["eglwys", "church", "eglwys"], ["pont", "bridge", "pont"], ["ysgol", "school", "ysgol"], ["calon", "heart", "calon"], ["haul", "sun", "haul"], ["lleuad", "moon", "lleuad"], ["coeden", "tree", "coeden"], ["ci", "dog", "ci"], ["cath", "cat", "cath"], ["bara", "bread", "bara"], ["dŵr", "water", "dŵr"], ["tywysog", "prince", "tywysog"], ["bardd", "poet", "bardd"], ["cleddyf", "sword", "cleddyf"], ["llong", "ship", "llong"], ["tân", "fire", "tân"], ["seren", "star", "seren"]];
    var PIC = { dragon: "🐉", castle: "🏰", mountain: "⛰️", sea: "🌊", river: "🏞️", book: "📖", king: "👑", song: "🎵", harp: "<svg viewBox=\"0 0 24 24\" width=\"1em\" height=\"1em\" aria-hidden=\"true\" style=\"display:inline-block\"><path d=\"M5 22V3c5 0 8 3 9 6s4 5 6 5\" fill=\"none\" stroke=\"#b07a2a\" stroke-width=\"2.2\" stroke-linecap=\"round\"/><path d=\"M5 22h15V14\" fill=\"none\" stroke=\"#7a4f16\" stroke-width=\"2.2\" stroke-linecap=\"round\"/><path d=\"M8 5.5V22M11 7V22M14 10.5V22M17 13V22\" stroke=\"#caa24a\" stroke-width=\"1\"/></svg>", coal: "⚫", slate: "◼️", church: "⛪", bridge: "🌉", school: "🏫", heart: "❤️", sun: "☀️", moon: "🌙", tree: "🌳", dog: "🐕", cat: "🐈", bread: "🍞", water: "💧", prince: "🤴", poet: "✍️", sword: "🗡️", ship: "⛵", fire: "🔥", star: "⭐" };
    var S = null, plive = document.createElement("p");
    plive.className = "sr-only"; plive.setAttribute("role", "status"); plive.setAttribute("aria-live", "polite");
    root.parentNode.insertBefore(plive, root.nextSibling);
    /* keyboard (follow-up audit, 29 Nov 2026): after a turn, focus stays on the card just played (or the next card left after a match) and the result is read out */
    var refocus = function (i) { var n = S.cards.length, j = i; if (S.done[S.cards[i].p]) { for (var k = 1; k <= n; k++) { j = (i + k) % n; if (!S.done[S.cards[j].p]) break; } } var el = root.querySelector('.pair[data-i="' + j + '"]'); if (el && !S.done[S.cards[j].p]) el.focus({ preventScroll: true }); else { el = $("#p-again"); if (el) el.focus({ preventScroll: true }); } };
    var deal = function () { var pick = shuffle(WORDS).slice(0, 8), cards = []; pick.forEach(function (w, i) { cards.push({ p: i, cy: 1, t: w[0] }); cards.push({ p: i, cy: 0, t: w[1], w: w[2] }); }); S = { cards: shuffle(cards), up: [], done: {}, moves: 0, lock: false }; };
    /* a card's spoken name once turned over: on Welsh pages a picture card is "llun brenin", never the English word (audit 30 Nov 2026); face-down cards stay "Cerdyn 3" */
    var lab = function (c) { return c.cy ? c.t : (cy() ? "llun " + c.w : c.t); };
    deal();
    render = function () {
      var all = Object.keys(S.done).length === 8;
      root.innerHTML = '<div class="q-top"><span>' + T("Pairs found", "Parau a gafwyd") + " " + Object.keys(S.done).length + " / 8</span><span>" + T("Turns", "Troeon") + " " + S.moves + '</span></div><div class="pairs">' + S.cards.map(function (c, i) {
        var up = S.up.indexOf(i) >= 0 || S.done[c.p];
        return '<button type="button" class="pair' + (up ? " up" : "") + (S.done[c.p] ? " done\" aria-disabled=\"true\" tabindex=\"-1" : "") + '" data-i="' + i + '" aria-label="' + (up ? esc(lab(c)) : T("Card", "Cerdyn") + " " + (i + 1)) + '"><span class="bk">C</span><span class="ft' + (c.cy ? " cy" : "") + '">' + (c.cy ? esc(c.t) : "<span style=\"position:static;display:block;font-size:1.6em\">" + (PIC[c.t] || "") + "</span>" + (cy() ? "" : esc(c.t))) + "</span></button>";
      }).join("") + "</div>" + (all ? '<div class="g-result"><h2>' + T("Da iawn! All eight pairs in " + S.moves + " turns.", "Da iawn! Pob un o’r wyth pâr mewn " + S.moves + " tro.") + '</h2><div class="g-row"><button type="button" class="btn solid" id="p-again">' + T("Play again with new words", "Chwarae eto â geiriau newydd") + "</button></div></div>" : '<p class="g-note">' + T("Gold cards are Welsh words. Find the picture that matches each one.", "Geiriau Cymraeg yw’r cardiau aur. Dewch o hyd i’r llun sy’n cyfateb i bob un.") + "</p>");
      root.querySelectorAll(".pair").forEach(function (b) {
        b.onclick = function () {
          var i = +b.dataset.i, c = S.cards[i]; if (S.lock || S.done[c.p] || S.up.indexOf(i) >= 0) return;
          S.up.push(i); b.classList.add("up"); b.setAttribute("aria-label", lab(c));
          if (S.up.length === 2) {
            S.moves++; var a = S.cards[S.up[0]], bb = S.cards[S.up[1]];
            var cyw = (a.cy ? a : bb).t, enw = (a.cy ? bb : a).t;
            if (a.p === bb.p) { S.done[a.p] = 1; S.up0 = S.up[0]; S.up = []; if (Object.keys(S.done).length === 8 && HC()) HC().flag("pairs"); plive.textContent = T("A match: " + cyw + " is " + enw + ". ", "Pâr: " + cyw + " a’r " + lab(a.cy ? bb : a) + ". ") + T("Pairs found", "Parau a gafwyd") + " " + Object.keys(S.done).length + " / 8."; /* (review list 9, no. 219) no delayed render() after a match: the two cards are marked done in place at once, so later picks
               never meet a redraw and focus only moves if it is still on a card that has just been matched */
              [S.up0, i].forEach(function (k) { var el = root.querySelector('.pair[data-i="' + k + '"]'); if (el) { el.classList.add("up", "done"); el.setAttribute("aria-disabled", "true"); el.setAttribute("tabindex", "-1"); } });
              var tp = root.querySelectorAll(".q-top span"); if (tp[0]) tp[0].textContent = T("Pairs found", "Parau a gafwyd") + " " + Object.keys(S.done).length + " / 8"; if (tp[1]) tp[1].textContent = T("Turns", "Troeon") + " " + S.moves;
              if (Object.keys(S.done).length === 8) { render(); refocus(i); }
              else { var ae = d.activeElement; if (!ae || ae === d.body || (ae.classList && ae.classList.contains("done"))) refocus(i); } }
            else { S.lock = true; plive.textContent = T("Not a match: ", "Dim pâr: ") + lab(a) + ", " + lab(bb) + "."; var tq = root.querySelectorAll(".q-top span"); if (tq[1]) tq[1].textContent = T("Turns", "Troeon") + " " + S.moves;
              /* (review list 9, no. 219) turn the two cards back in place, leaving focus on whichever card the reader is on */
              var two = S.up.slice(); setTimeout(function () { S.up = []; S.lock = false; two.forEach(function (k) { var el = root.querySelector('.pair[data-i="' + k + '"]'); if (el) { el.classList.remove("up"); el.setAttribute("aria-label", T("Card", "Cerdyn") + " " + (k + 1)); } }); var ae = d.activeElement; if (!ae || ae === d.body) refocus(i); }, 950); }
          }
        };
      });
      var ag = $("#p-again"); if (ag) ag.onclick = function () { deal(); render(); };
    };
  }

  if (render) { render(); d.addEventListener("hc-lang", render); }
})();
