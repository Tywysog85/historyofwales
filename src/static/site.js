/* Groups that fold on phones (the Menu's groups, the footer lists): folded while the screen is narrow, all open when it is wide.
   Turning a phone sideways past the width opens them all; turning it back restores what was open before (outside review, Ifan 22 Dec 2026). */
window.HCfoldOnPhones = function (els, query) {
  var mq = window.matchMedia && matchMedia(query), saved = null;
  if (!mq || !els.length) return;
  els.forEach(function (el) {
    if (mq.matches) el.open = false;
    el.addEventListener("toggle", function () { if (!el.open && !mq.matches) el.open = true; });
  });
  var turned = function () {
    if (mq.matches) { els.forEach(function (el, i) { el.open = saved ? saved[i] : false; }); saved = null; }
    else { saved = els.map(function (el) { return el.open; }); els.forEach(function (el) { el.open = true; }); }
  };
  if (mq.addEventListener) mq.addEventListener("change", turned); else if (mq.addListener) mq.addListener(turned);
};
/* Shared by every page: menu, scroll progress, reveal-on-scroll, back to top,
   and "Your journey" (what you have read and the badges you have earned, kept on this device only). */
(function () {
  window.__site = 1;
  var d = document, root = d.documentElement;
  var $ = function (s, r) { return (r || d).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); };
  var cy = function () { return root.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- journey store ---------- */
  var KEY = "hc-journey";
  /* the current streak counts only if the last challenge was played today or yesterday, UK time, the same check as the
     home page (app.js), so the two never disagree after a missed day; the best streak is kept (review list 3, no. 31) */
  function ukDay(off) {
    var n = new Date(), p = [n.getFullYear(), n.getMonth() + 1, n.getDate()];
    try { var o = {}; new Intl.DateTimeFormat("en-GB", { timeZone: "Europe/London", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(n).forEach(function (x) { o[x.type] = x.value; }); if (o.year) p = [+o.year, +o.month, +o.day]; } catch (e) {}
    return new Date(Date.UTC(p[0], p[1] - 1, p[2] + (off || 0))).toISOString().slice(0, 10);
  }
  function liveStreak(d) { return d && (d.last === ukDay(0) || d.last === ukDay(-1)) && d.streak || 0; }
  function load() { try { var j = JSON.parse(localStorage.getItem(KEY) || "{}"); j.v = j.v || {}; j.b = j.b || {}; j.f = j.f || {}; j.s = j.s || {}; j.d = j.d || { streak: 0, best: 0, played: 0, wins: 0, last: "" }; return j; } catch (e) { return { v: {}, b: {}, f: {}, s: {}, d: { streak: 0, best: 0, played: 0, wins: 0, last: "" } }; } }
  function save(j) { try { localStorage.setItem(KEY, JSON.stringify(j)); } catch (e) {} }
  function count(j, kind) { var n = 0; for (var k in j.v) if (!kind || k.indexOf(kind + ":") === 0) n++; return n; }
  var BADGES = [
    ["first", "1", "First steps", "Camau cyntaf", "Read your first page", "Darllen eich tudalen gyntaf", function (j) { return count(j) >= 1; }],
    ["ages", "XII", "Time traveller", "Teithiwr amser", "Read all twelve ages", "Darllen pob un o’r deuddeg oes", function (j) { return count(j, "era") >= 12; }],
    ["people10", "10", "Good company", "Cwmni da", "Meet 10 people", "Cwrdd â 10 o bobl", function (j) { return count(j, "person") >= 10; }],
    ["people30", "30", "Who’s who", "Pwy yw pwy", "Meet 30 people", "Cwrdd â 30 o bobl", function (j) { return count(j, "person") >= 30; }],
    ["places10", "⌖", "Pilgrim", "Pererin", "Visit 10 places", "Ymweld â 10 lle", function (j) { return count(j, "place") >= 10; }],
    ["legends", "☾", "Storyteller", "Cyfarwydd", "Read ten legends", "Darllen deg chwedl", function (j) { return count(j, "legend") >= 10; }],
    ["stories", "¶", "Scholar", "Ysgolhaig", "Read twelve long reads", "Darllen deuddeg erthygl", function (j) { return count(j, "story") >= 12; }],
    ["daily1", "?", "Day one", "Diwrnod un", "Solve a daily challenge", "Datrys her y dydd", function (j) { return j.d.wins >= 1; }],
    ["streak3", "3", "On a roll", "Ar rediad", "Play the daily challenge 3 days running", "Chwarae her y dydd 3 diwrnod yn olynol", function (j) { return j.d.best >= 3; }],
    ["streak7", "7", "A week of dates", "Wythnos o ddyddiadau", "Play the daily challenge 7 days running", "Chwarae her y dydd 7 diwrnod yn olynol", function (j) { return j.d.best >= 7; }],
    ["quiz8", "8", "Sharp", "Craff", "Score 8 or more in the quiz", "Sgorio 8 neu fwy yn y cwis", function (j) { return j.f.quiz8; }],
    ["quiz10", "★", "Pencampwr", "Pencampwr", "A perfect 10 in the quiz", "10 perffaith yn y cwis", function (j) { return j.f.quiz10; }],
    ["weekly", "W", "Week by week", "Wythnos wrth wythnos", "Finish a weekly quiz", "Gorffen cwis yr wythnos", function (j) { return j.f.weekly; }],
    ["weekly10", "X", "A perfect week", "Wythnos berffaith", "A perfect 10 in the weekly quiz", "10 perffaith yng nghwis yr wythnos", function (j) { return j.f.weekly10; }],
    ["order15", "↕", "In good order", "Mewn trefn", "A perfect timeline challenge", "Her y llinell amser berffaith", function (j) { return j.f.order15; }],
    ["map300", "◎", "Map reader", "Darllenydd mapiau", "Score 300 or more in Where in Wales?", "Sgorio 300 neu fwy yn Ble yng Nghymru?", function (j) { return j.f.map300; }],
    ["pairs", "Aa", "Good memory", "Cof da", "Finish a game of word pairs", "Gorffen gêm o barau geiriau", function (j) { return j.f.pairs; }],
    ["ride", "♞", "Glyndŵr’s companion", "Cydymaith Glyndŵr", "Finish Ride with Glyndŵr, 1400", "Gorffen Marchogaeth gyda Glyndŵr, 1400", function (j) { return j.f.ride; }],
    ["set1", "❖", "Collector", "Casglwr", "Complete a set of cards", "Cwblhau set o gardiau", function (j) { return Object.keys(j.s).length >= 1; }],
    ["set5", "♛", "Keeper of treasures", "Ceidwad y trysorau", "Complete five sets of cards", "Cwblhau pum set o gardiau", function (j) { return Object.keys(j.s).length >= 5; }]
  ];
  var RANKS = [[0, "Newcomer", "Newydd-ddyfodiad"], [3, "Apprentice", "Prentis"], [12, "Storyteller", "Cyfarwydd"], [30, "Bard", "Bardd"], [60, "Chief bard", "Pencerdd"], [100, "Prince of history", "Tywysog hanes"]];
  function rank(n) { var r = RANKS[0]; RANKS.forEach(function (x) { if (n >= x[0]) r = x; }); return r; }
  var toasts = [], toasting = false;
  /* Badge and card pop-ups (third outside review, 20 Nov 2026): never over the words while someone reads. On a page with
     a long text they wait until the reader reaches the end; anyone can turn them off (the × on a pop-up, or the
     journey page), and the journey circle then just shows a dot. */
  function muted() { try { return localStorage.getItem("hc-quiet") === "1"; } catch (e) { return false; } }
  function reading() { var p = $(".prose"); if (!p) return false; var h = d.documentElement.scrollHeight - innerHeight; return h > 0 && window.scrollY / h < 0.9; }
  function dot() { var c = $("#journey-chip"); if (c) c.classList.add("has-new"); }
  function say(icon, text, href) {
    if (muted()) { dot(); return; }
    toasts.push([icon, text, href || "journey.html"]);
    if (!toasting) nextToast();
  }
  var waiting = false;
  function nextToast() {
    if (reading()) {   /* hold them until the end of the text */
      toasting = true; dot();
      if (!waiting) { waiting = true; addEventListener("scroll", function w() { if (!reading()) { removeEventListener("scroll", w); waiting = false; nextToast(); } }, { passive: true }); }
      return;
    }
    var t = toasts.shift(); toasting = !!t; if (!t) return;
    var a = d.createElement("div"); a.className = "toast"; a.setAttribute("role", "status");
    a.innerHTML = '<a href="' + t[2] + '"><i aria-hidden="true">' + t[0] + "</i><span>" + t[1] + '</span></a><button type="button" class="toast-x" aria-label="' +
      T("Turn off these pop-ups", "Diffodd y negeseuon hyn") + '" title="' + T("Turn off these pop-ups", "Diffodd y negeseuon hyn") + '">×</button>';
    d.body.appendChild(a);
    var gone = false, bye = function () { if (gone) return; gone = true; a.remove(); nextToast(); };
    a.querySelector(".toast-x").addEventListener("click", function () { try { localStorage.setItem("hc-quiet", "1"); } catch (e) {} toasts = []; dot(); bye(); });
    setTimeout(bye, 4300);
  }
  function toast(b) { say(b[1], T("Badge earned: ", "Bathodyn newydd: ") + T(b[2], b[3])); }
  /* ---------- collectable cards: each set on the page (.cset) is painted from the journey ---------- */
  function paintSets(j, fresh) {
    var sets = $$(".cset"); if (!sets.length) return;
    var seen = {}, nGot = 0, nSets = 0, changed = false;
    sets.forEach(function (el) {
      var cards = $$(".cc", el), have = 0, full;
      cards.forEach(function (c) { var g = !!j.v[c.dataset.k]; c.classList.toggle("got", g); if (g) have++; if (!seen[c.dataset.k]) { seen[c.dataset.k] = 1; if (g) nGot++; } });
      full = have === cards.length; el.classList.toggle("full", full); if (full) nSets++;
      var here = $(".cc.here", el), row = here && here.parentNode;
      if (row && row.scrollWidth > row.clientWidth) row.scrollLeft += here.getBoundingClientRect().left - row.getBoundingClientRect().left - 8;
      $(".cset-n b", el).textContent = have; $(".j-bar i", el).style.width = (have / cards.length * 100) + "%";
      var name = $(".cset-h h3", el), en = name && $(".l-en", name), cy = name && $(".l-cy", name), nm = name ? (en || cy ? T((en || cy).textContent, (cy || en).textContent) : name.textContent) : "";
      if (full && !j.s[el.dataset.set]) { j.s[el.dataset.set] = 1; changed = true; if (fresh) say("❖", T("Set complete: ", "Set yn gyflawn: ") + nm, "journey.html#cards"); }
      else if (fresh && $(".cc.here", el)) say("✦", T("New card for ", "Cerdyn newydd i ") + nm + " · " + have + " / " + cards.length, "journey.html#cards");
    });
    if (changed) save(j);
    var sum = $("#cards-sum");
    if (sum) sum.innerHTML = T("Collect " + sum.dataset.total + " selected people, places and legends across " + sum.dataset.sets + " sets: a page that counts says so at its foot. You have <b>" + nGot + "</b> of " + sum.dataset.total + " cards, and <b>" + nSets + "</b> of " + sum.dataset.sets + " sets are complete.",
      "Casglwch " + sum.dataset.total + " o bobl, lleoedd a chwedlau dethol mewn " + sum.dataset.sets + " set: mae tudalen sy’n cyfrif yn dweud hynny ar ei gwaelod. Mae gennych <b>" + nGot + "</b> o " + sum.dataset.total + " o gardiau, ac mae <b>" + nSets + "</b> o " + sum.dataset.sets + " set yn gyflawn.");
  }
  function check(j, quiet) {
    var fresh = [];
    BADGES.forEach(function (b) { if (!j.b[b[0]] && b[6](j)) { j.b[b[0]] = 1; fresh.push(b); } });
    if (fresh.length) { save(j); if (!quiet) toast(fresh[fresh.length - 1]); }
    paintChip(j);
  }
  /* If the browser blocks storage (private modes, strict settings), the count could never grow: hide the chip
     rather than show a number that stays at 0 (site review, 14 Dec 2026). */
  var STORE_OK = (function () { try { localStorage.setItem("hc-t", "1"); localStorage.removeItem("hc-t"); return true; } catch (e) { return false; } })();
  function paintChip(j) {
    var chip = $("#journey-chip"); if (!chip) return;
    if (!STORE_OK) { chip.hidden = true; return; }
    var n = count(j), tot = +chip.dataset.total || 118;
    $("#journey-n").textContent = n;
    /* one page: singular words, EN and CY (audit, 17 Dec 2026, L01) */
    var one = n === 1, words = one ? T("page visited", "dudalen wedi’i hagor") : T("pages visited", "tudalen wedi’u hagor"), lab = chip.querySelector(".jc-l");
    if (lab) lab.textContent = words;
    chip.setAttribute("aria-label", n + " " + words + T(": your journey", ": eich taith"));  // starts with the words on screen (WCAG 2.5.3)
    chip.title = T("Pages you have visited, kept only on this device. Tap to see your journey and badges.", "Y tudalennau rydych wedi’u hagor, wedi’u cadw ar y ddyfais hon yn unig. Tapiwch i weld eich taith a’ch bathodynnau.");
    $("#journey-ring").setAttribute("stroke-dasharray", (Math.min(1, n / tot) * 94.25).toFixed(1) + " 94.25");  // 94.25 = the ring's length (r 15); no pathLength (SVG 1.1)
  }
  var J = load();
  var track = d.body.getAttribute("data-track");
  var freshCard = false;
  if (track && !J.v[track]) { J.v[track] = 1; save(J); freshCard = true; }
  paintSets(J, freshCard);
  check(J);
  window.HC = {
    T: T, load: load, save: save,
    flag: function (name) { var j = load(); if (!j.f[name]) { j.f[name] = 1; save(j); } check(j); },
    check: function () { check(load()); }
  };

  /* ---------- menu ---------- */
  var mb = $("#menu-btn"), menu = $("#menu"), tbm = $(".tabbar [data-menu]");
  /* Without scripts the Menu is a plain link to Browse; with them it becomes a button (outside review, 24 Nov 2026). */
  if (menu) [mb, tbm].forEach(function (b) { if (b) { b.setAttribute("role", "button"); b.setAttribute("aria-expanded", "false"); } });
  /* While the menu is open, Tab stays among its links and the buttons that close it (outside review, 19 Nov 2026);
     closing it puts focus back on the button that opened it. */
  var opener = null;
  function shown(el) { return el && el.getClientRects().length > 0; }
  function trapList() {
    var a = [];
    if (shown(mb)) a.push(mb);
    $$('a[href], button, input, select, summary, [tabindex]:not([tabindex="-1"])', menu).forEach(function (el) { if (shown(el) && !el.disabled) a.push(el); });
    if (shown(tbm)) a.push(tbm);
    return a;
  }
  function setMenu(open, from) {
    if (!mb || !menu) return;
    var was = !menu.hidden, ae = d.activeElement;
    menu.hidden = !open; mb.setAttribute("aria-expanded", open); root.classList.toggle("menu-open", open);
    if (tbm) tbm.setAttribute("aria-expanded", open);
    if (open) { menu.scrollTop = 0; opener = from || mb; }
    else if (was && opener && ae !== opener && (!ae || ae === d.body || menu.contains(ae))) { try { opener.focus(); } catch (e) {} }
  }
  /* the top Menu is a link to Browse everything for readers without scripts (site check, 24 Nov 2026): with scripts it opens the menu */
  if (mb) mb.addEventListener("click", function (e) { e.preventDefault(); setMenu(menu.hidden, mb); });
  if (mb) mb.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); setMenu(menu.hidden, mb); } });
  /* the phone bar along the bottom (Search, Timeline, Map, Menu): its Menu button opens and closes the same menu */
  if (tbm) tbm.addEventListener("click", function (e) { e.preventDefault(); setMenu(menu.hidden, tbm); });
  /* it is a link to Browse everything for phones without scripts: Space opens it like a button */
  if (tbm) tbm.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); setMenu(menu.hidden, tbm); } });
  d.addEventListener("keydown", function (e) {
    if (e.key !== "Tab" || !menu || menu.hidden || searchOnTop()) return;
    var a = trapList(); if (!a.length) return;
    var i = a.indexOf(d.activeElement), n = e.shiftKey ? i - 1 : i + 1;
    if (i < 0) n = e.shiftKey ? a.length - 1 : 0;
    e.preventDefault(); a[(n + a.length) % a.length].focus();
  });
  /* the menu's groups are <details>, open in the HTML so wide screens and no-JavaScript readers see every link; on phones they start folded */
  if (menu) {
    /* phones: the six headings (and the ages) start folded, one tap opens each (the mega menu plan, Ifan 21 Nov 2026) */
    window.HCfoldOnPhones($$("details.menu-group", menu), "(max-width: 760px)");
  }
  if (menu) menu.addEventListener("click", function (e) { if (e.target.closest("a")) setMenu(false); });
  /* the phone bar's links close the Menu first, and a link to a part of this page takes focus there (review list 7, no. 131) */
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest(".tabbar a[href]"); if (!a || !menu || menu.hidden) return;
    setMenu(false);
    var u = new URL(a.href, location.href);
    if (u.pathname === location.pathname && u.hash) { var t = d.getElementById(decodeURIComponent(u.hash.slice(1))); if (t) setTimeout(function () { if (!t.hasAttribute("tabindex")) t.setAttribute("tabindex", "-1"); t.focus({ preventScroll: true }); }, 50); }
  });
  /* Search opened over the Menu ("/" pressed) is on top: it keeps Tab and Escape until it closes, then the Menu has them again (outside review, Ifan 22 Dec 2026) */
  var searchOnTop = function () { var x = d.querySelector(".sx"); return !!(x && !x.hidden); };
  d.addEventListener("keydown", function (e) { if (e.key === "Escape" && menu && !menu.hidden && !e.defaultPrevented && !searchOnTop()) { var o = opener || mb; setMenu(false); o.focus(); e.preventDefault(); /* this Escape is used up: a chapter underneath stays open (review list 9, 2nd list no. 11) */ } });

  /* "Spotted a mistake?": the email names the address the reader is really on, with its language, filters or planned day */
  d.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a.pi-report, a[data-report]");
    if (!a || a.getAttribute("href").indexOf("mailto:") !== 0) return;
    var h = a.getAttribute("href"), m = /[?&]body=Page%3A%20([^%]*(?:%(?!0A)[0-9A-F]{2}[^%]*)*)/i.exec(h);
    if (m) a.setAttribute("href", h.replace(m[1], encodeURIComponent(location.href)));
    /* Welsh pages: the email's subject and prompts in Welsh too (outside review, 20 Nov 2026) */
    if (d.documentElement.lang === "cy" || d.documentElement.classList.contains("cy")) {
      var at = a.getAttribute("href"), to = at.slice(0, at.indexOf("?")), t = (d.title || "").split(" · ")[0];
      a.setAttribute("href", to + "?subject=" + encodeURIComponent("Cywiriad: " + (t || "Hanes Cymru")) + "&body=" +
        encodeURIComponent("Tudalen: " + location.href + "\n\nBeth sy’n anghywir:\n\n\nLle darllenais yr ateb cywir (llyfr, ffynhonnell neu ddolen), os oes gennych un:\n\n"));
    }
  }, true);

  /* printing: the answers to worksheets and quiz sheets go on paper too, then fold away again */
  var folded = [];
  /* on the teachers' page the answers print only from "Print with the answers"; a pupils' print or the browser's own print leaves them out (review list 5, no. 61) */
  window.addEventListener("beforeprint", function () {
    var b = document.body, sheets = document.querySelector('[data-print="pupil"]');
    if (b.classList.contains("print-pupil") || (sheets && !b.classList.contains("print-answers"))) { folded = []; return; }
    folded = $$("details.answers-key:not([open])"); folded.forEach(function (x) { x.open = true; });
  });
  window.addEventListener("afterprint", function () { folded.forEach(function (x) { x.open = false; }); folded = []; });

  /* ---------- scroll progress + back to top ---------- */
  var bar = $("#progress"), top = $("#to-top"), tick = false;
  function onScroll() {
    if (tick) return; tick = true;
    requestAnimationFrame(function () {
      tick = false;
      var h = d.documentElement.scrollHeight - innerHeight, y = window.scrollY;
      if (bar) bar.style.transform = "scaleX(" + (h > 0 ? Math.min(1, y / h) : 0) + ")";
      if (top) top.hidden = y < innerHeight * 1.2;
    });
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  /* focus goes to the top of the page too, so keyboard and screen-reader users are not left on a button that has just hidden itself (review list 3, no. 88) */
  if (top) top.addEventListener("click", function () {
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    var h = d.querySelector("main h1") || d.querySelector("main") || d.body;
    if (h && h !== d.body) { if (!h.hasAttribute("tabindex")) h.setAttribute("tabindex", "-1"); try { h.focus({ preventScroll: true }); } catch (e) {} }
  });

  /* ---------- reveal on scroll ---------- */
  function reveal() {
    var els = $$(".rv:not(.in)");
    if (!("IntersectionObserver" in window) || reduce) { els.forEach(function (el) { el.classList.add("in"); }); return; }
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -4% 0px", threshold: 0 });  /* threshold 0: a tall block (the twelve age cards) shows as soon as its top edge is on screen (Ifan, 23 Nov 2026) */
    els.forEach(function (el, i) { el.style.transitionDelay = (i % 4) * 70 + "ms"; io.observe(el); });
  }
  reveal();

  /* ---------- journey page ---------- */
  var jr = $("#journey-root");
  function renderJourney() {
    if (!jr || !window.JOURNEY) return;
    var j = load(), n = count(j), tot = 0, got = 0;
    /* the "of" figure counts only the pages on the checklists below, so both numbers measure the same pages; other pages
       still count for your rank and badges (review list 6, no. 94) */
    var inList = 0;
    window.JOURNEY.forEach(function (g) { tot += g.items.length; g.items.forEach(function (it) { if (j.v[g.k + ":" + it[0]]) inList++; }); });
    BADGES.forEach(function (b) { if (j.b[b[0]]) got++; });
    var r = rank(n), next = RANKS.filter(function (x) { return x[0] > n; })[0];
    var h = '<div class="j-top"><div class="rank"><span>' + T("Your rank", "Eich gradd") + "</span><b>" + T(r[1], r[2]) + "</b><small>" +
      (next ? T((next[0] - n) + " more pages to become ", (next[0] - n) + " tudalen arall i ddod yn ") + "<b style=\"font:inherit;color:var(--ink)\">" + T(next[1], next[2]) + "</b>" : T("The highest rank there is.", "Y radd uchaf sydd.")) + "</small></div>" +
      "<div><span>" + T("Pages visited", "Tudalennau a agorwyd") + "</span><b>" + inList + "<small> / " + tot + "</small></b>" + (n > inList ? "<small>" + T("and " + (n - inList) + " more pages", "a " + (n - inList) + " tudalen arall") + "</small>" : "") + "</div>" +
      "<div><span>" + T("Badges", "Bathodynnau") + "</span><b>" + got + "<small> / " + BADGES.length + "</small></b></div>" +
      "<div><span>" + T("Daily streak", "Rhediad dyddiol") + "</span><b>" + liveStreak(j.d) + "</b><small>" + T("Best: ", "Gorau: ") + (j.d.best || 0) + "</small></div></div>";
    h += '<h2 class="j-h">' + T("Badges", "Bathodynnau") + '</h2><div class="badges">' + BADGES.map(function (b) {
      /* (review list 9, no. 224) earned or not is said to screen readers in words, and an earned badge shows a small tick */
      var gotb = j.b[b[0]];
      return '<div class="badge' + (gotb ? " got" : "") + '"><i>' + b[1] + "</i><b>" + T(b[2], b[3]) + (gotb ? '<em class="j-tick" aria-hidden="true">✓</em>' : "") + '<span class="sr-only">' + (gotb ? T(" (Earned)", " (Wedi’i ennill)") : T(" (Not yet earned)", " (Heb ei ennill eto)")) + "</span></b><span>" + T(b[4], b[5]) + "</span></div>";
    }).join("") + "</div>";
    h += '<h2 class="j-h">' + T("Pages you have visited", "Y tudalennau a agoroch") + "</h2>" + window.JOURNEY.map(function (g, gi) {
      var seen = g.items.filter(function (it) { return j.v[g.k + ":" + it[0]]; }).length;
      return '<details class="j-group"' + (gi < 3 ? " open" : "") + "><summary><b>" + T(g.en, g.cy) + "</b><span>" + seen + " / " + g.items.length + '</span><div class="j-bar"><i style="width:' + (seen / g.items.length * 100) + '%"></i></div></summary><ul class="j-list">' +
        g.items.map(function (it) { var rd = j.v[g.k + ":" + it[0]]; return '<li><a href="' + it[3] + '"' + (rd ? ' class="seen"' : "") + ">" + T(it[1], it[2]) + (rd ? '<em class="j-tick" aria-hidden="true">✓</em><span class="sr-only">' + T(" (Read)", " (Wedi’i ddarllen)") + "</span>" : "") + "</a></li>"; }).join("")  /* (review list 9, no. 224) */ + "</ul></details>";
    }).join("");
    h += '<p class="more-row"><a class="btn solid" href="play.html">' + T("Play a game", "Chwarae gêm") + ' →</a><button type="button" class="btn" id="j-quiet" aria-pressed="' + muted() + '">' +
      (muted() ? T("Turn badge pop-ups back on", "Troi’r negeseuon bathodyn yn ôl ymlaen") : T("Turn off badge pop-ups", "Diffodd y negeseuon bathodyn")) + '</button><button type="button" class="btn" id="j-reset">' + T("Start again", "Dechrau eto") + "</button></p>";
    jr.innerHTML = h;
    var jc = $("#journey-chip"); if (jc) jc.classList.remove("has-new");
    /* only the button changes: the open groups, the scroll and the focus stay as they were (review list 3, no. 58) */
    $("#j-quiet").onclick = function () {
      try { if (muted()) localStorage.removeItem("hc-quiet"); else localStorage.setItem("hc-quiet", "1"); } catch (e) {}
      this.setAttribute("aria-pressed", String(muted()));
      this.textContent = muted() ? T("Turn badge pop-ups back on", "Troi’r negeseuon bathodyn yn ôl ymlaen") : T("Turn off badge pop-ups", "Diffodd y negeseuon bathodyn");
    };
    $("#j-reset").onclick = function () { if (confirm(T("Start again? This clears everything saved on this device: the pages you have visited, your collected cards and journey, your badges, and your daily challenge guesses, scores, current streak and best streak. It cannot be undone.", "Dechrau eto? Mae hyn yn clirio popeth a gadwyd ar y ddyfais hon: y tudalennau y buoch arnynt, eich cardiau a’ch taith, eich bathodynnau, a’ch cynigion, sgoriau, rhediad presennol a rhediad gorau yn her y dydd. Nid oes modd ei ddadwneud."))) { try { localStorage.removeItem(KEY); } catch (e) {} renderJourney(); paintChip(load()); } };
  }
  renderJourney();
  /* (review list 9, no. 223) the journey page refreshes its totals when it comes back from the back/forward cache or another
     tab changes the journey, keeping the open groups, the scroll and the focus as they were */
  function refreshJourney() {
    if (!jr || !window.JOURNEY) return;
    var open = [].map.call(jr.querySelectorAll("details.j-group"), function (x) { return x.open; }), y = window.scrollY;
    var ae = d.activeElement, fsel = null;
    if (ae && jr.contains(ae)) {
      if (ae.id) fsel = "#" + ae.id;
      else if (ae.matches("summary")) { var gi = [].indexOf.call(jr.querySelectorAll("details.j-group > summary"), ae); if (gi >= 0) fsel = ["summary", gi]; }
      else if (ae.getAttribute("href")) fsel = 'a[href="' + ae.getAttribute("href") + '"]';
    }
    renderJourney(); paintChip(load());
    jr.querySelectorAll("details.j-group").forEach(function (x, i) { if (i < open.length) x.open = open[i]; });
    window.scrollTo(window.scrollX, y);
    if (fsel) { var el = Array.isArray(fsel) ? jr.querySelectorAll("details.j-group > summary")[fsel[1]] : jr.querySelector(fsel); if (el) el.focus({ preventScroll: true }); }
  }
  window.addEventListener("pageshow", function (e) { if (e.persisted) refreshJourney(); });
  window.addEventListener("storage", function (e) { if (e.key === KEY || e.key === null) refreshJourney(); });
  d.addEventListener("click", function (e) { if (e.target.closest(".lang button")) setTimeout(function () { renderJourney(); paintSets(load()); d.dispatchEvent(new Event("hc-lang")); }, 0); });
})();

/* The one-time hint that explains the journey circle in the menu bar, and the invitation to put the site on the home screen
   (on the third day someone visits; Android and desktop Chrome show the browser's own install box, iPhones get the two steps). */
(function () {
  var d = document, root = d.documentElement;
  var T = function (en, c) { return root.classList.contains("cy") ? c : en; };
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var q = location.search;

  /* ---------- the journey circle hint: shown once, on the second page someone reads ---------- */
  var chip = d.getElementById("journey-chip"), n = 0;
  try { var j = JSON.parse(get("hc-journey") || "{}"); n = Object.keys(j.v || {}).length; } catch (e) {}
  if (chip && ((n >= 2 && !get("hc-hint")) || /[?&]hint=1/.test(q))) {
    put("hc-hint", "1");
    setTimeout(function () {
      var r = chip.getBoundingClientRect(); if (!r.width) return;
      var h = d.createElement("div"); h.className = "chip-hint"; h.setAttribute("role", "status");
      h.innerHTML = "<b>" + T("Your journey", "Eich taith") + "</b>" + T("The ages, people, places, stories and legends you read are counted here, and games earn badges. Tap the circle to see the list.", "Mae’r oesoedd, y bobl, y lleoedd, y straeon a’r chwedlau a ddarllenwch yn cael eu cyfrif yma, ac mae gemau’n ennill bathodynnau. Tapiwch y cylch i weld y rhestr.");
      d.body.appendChild(h);
      var w = h.offsetWidth, left = Math.max(12, Math.min(innerWidth - w - 12, r.left + r.width / 2 - w / 2));
      h.style.left = left + "px"; h.style.top = (r.bottom + 12) + "px"; h.style.setProperty("--ax", (r.left + r.width / 2 - left - 6) + "px");
      function bye() { h.remove(); removeEventListener("scroll", bye); }
      h.addEventListener("click", bye); addEventListener("scroll", bye, { passive: true }); setTimeout(bye, 8000);
    }, 1800);
  }

  /* ---------- add to home screen ---------- */
  var standalone = (window.matchMedia && matchMedia("(display-mode: standalone)").matches) || navigator.standalone;
  if (standalone) return;
  var today = new Date().toISOString().slice(0, 10), days = (get("hc-days") || "").split(",").filter(Boolean);
  if (days.indexOf(today) < 0) { days.push(today); put("hc-days", days.slice(-30).join(",")); }
  var ua = navigator.userAgent, ipados = /macintosh/i.test(ua) && navigator.maxTouchPoints > 1;
  var force = /[?&]install=1/.test(q), ios = (/iphone|ipad|ipod/i.test(ua) || ipados) && !/crios|fxios|edgios/i.test(ua);
  /* computers: Firefox and Safari have no one-click install, so they get the box with written steps instead */
  var pc = !ipados && !/mobi|android|iphone|ipad|ipod/i.test(ua), firefox = /firefox/i.test(ua);
  var safari = /macintosh/i.test(ua) && /safari/i.test(ua) && !/chrome|chromium|edg|opr|firefox/i.test(ua);
  var want = force || (days.length >= 3 && !get("hc-install-no"));
  var prompt = null;
  /* one timer only, and "Not now" is checked again just before showing, so the bar never comes back after it (review list 7, no. 153) */
  var showT = null, done = false;
  function later(ms) { clearTimeout(showT); showT = setTimeout(show, ms); }
  function show() {
    showT = null;
    if (done || d.querySelector(".install-bar") || (!force && get("hc-install-no"))) return;
    var b = d.createElement("div"); b.className = "install-bar"; b.setAttribute("role", "dialog"); b.setAttribute("aria-label", T("Add to your home screen", "Ychwanegu at eich sgrin gartref"));
    var how = prompt ? T("One tap puts it on your home screen, like an app. It works offline too.", "Un tap ac mae ar eich sgrin gartref, fel ap. Mae’n gweithio heb y we hefyd.")
      : ios ? T("Tap the Share button, then “Add to Home Screen”.", "Tapiwch y botwm Rhannu, yna “Add to Home Screen”.")
      : safari ? T("In the menu bar choose File, then “Add to Dock”, or press ⌘D to add it to your bookmarks.", "Yn y bar dewislen dewiswch File, yna “Add to Dock”, neu pwyswch ⌘D i’w ychwanegu at eich nodau tudalen.")
      : firefox && /windows/i.test(ua) ? T("Click the web app icon at the right of the address bar, then “Add to taskbar”. It opens like an app. Or press Ctrl+D to add it to your bookmarks.", "Cliciwch eicon yr ap gwe ar ochr dde’r bar cyfeiriad, yna “Add to taskbar”. Mae’n agor fel ap. Neu pwyswch Ctrl+D i’w ychwanegu at eich nodau tudalen.")
      : !pc ? T("Open the browser menu (⋮), then “Add to Home screen”.", "Agorwch ddewislen y porwr (⋮), yna “Add to Home screen”.")
      : /edg\//i.test(ua) ? T("Press Ctrl+D to add it to your favourites, so it’s always one click away.", "Pwyswch Ctrl+D i’w ychwanegu at eich ffefrynnau, fel ei fod bob amser un clic i ffwrdd.")
      : T("Press Ctrl+D (⌘D on a Mac) to add it to your bookmarks, so it’s always one click away.", "Pwyswch Ctrl+D (⌘D ar Mac) i’w ychwanegu at eich nodau tudalen, fel ei fod bob amser un clic i ffwrdd.");
    b.innerHTML = '<img src="icon-192.png" alt=""><p><b>' + T("Keep Wales close", "Cadwch Gymru’n agos") + "</b>" + how + '</p><div class="row"><button type="button" class="no">' + T("Not now", "Dim nawr") + "</button>" + (prompt ? '<button type="button" class="go">' + T("Add it", "Ychwanegu") + "</button>" : "") + "</div>";
    d.body.appendChild(b);
    b.querySelector(".no").addEventListener("click", function () { put("hc-install-no", today); done = true; clearTimeout(showT); b.remove(); });
    var go = b.querySelector(".go");
    if (go) go.addEventListener("click", function () { done = true; clearTimeout(showT); b.remove(); prompt.prompt(); prompt.userChoice.then(function (c) { if (c.outcome !== "accepted") put("hc-install-no", today); }); prompt = null; });
  }
  addEventListener("beforeinstallprompt", function (e) { e.preventDefault(); prompt = e; if (want) later(6000); });
  addEventListener("appinstalled", function () { done = true; clearTimeout(showT); var x = d.querySelector(".install-bar"); if (x) x.remove(); });
  if (want && (ios || pc || force)) later(force ? 1500 : 6000);
})();

/* What's new: "New" labels on news added since someone's last look, and a red dot on the menu until they have seen the
   What's new page. First-time visitors start with nothing marked new. */
(function () {
  var d = document;
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function put(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  var mb = d.getElementById("menu-btn"), latest = mb && mb.getAttribute("data-news");
  if (!latest) return;
  var seen = get("hc-news-seen");
  if (!seen) {
    var j = {}; try { j = JSON.parse(get("hc-journey") || "{}"); } catch (e) {}
    var old = Object.keys(j.v || {}).length > 1;   /* visited before this feature: show what has arrived since */
    seen = old ? "2026-11-10" : latest; put("hc-news-seen", seen);
  }
  /* (review list 9, no. 228) each news line has its own id (its date and link), so a later line on the same date as the last one
     seen still shows as new; "hc-news-seen-ids" holds the ids already seen on the saved date (older devices have none, and then
     same-date lines stay as before). The saved position only ever moves forwards. */
  var ids = []; try { ids = JSON.parse(get("hc-news-seen-ids") || "[]"); } catch (e) {}
  if (!Array.isArray(ids)) ids = [];
  var slug = function (h) { return String(h || "").replace(/[?#].*$/, "").replace(/\.html$/, "").replace(/^.*\//, ""); };   /* the same id whether the link reads "x.html", "/x" or "/cy/x" */
  var nid = function (li) { var a = li.querySelector("a[href]"); return li.getAttribute("data-date") + "|" + slug(li.getAttribute("data-nid") || (a ? a.getAttribute("href") : "")); };   /* data-nid: the build's own link name, never rewritten, so it matches data-news-id */
  var isNew = function (dt, id) { return dt > seen || (dt === seen && ids.length > 0 && ids.indexOf(id) < 0); };
  var items = d.querySelectorAll(".news-item[data-date]");
  Array.prototype.forEach.call(items, function (li) { if (isNew(li.getAttribute("data-date"), nid(li))) li.classList.add("is-new"); });
  /* the build may give the newest line's link as data-news-id on the Menu button; without it only a newer date lights the dot */
  var latestId = mb.getAttribute("data-news-id") ? latest + "|" + slug(mb.getAttribute("data-news-id")) : "";
  if (/whatsnew(\.html|\/)?$/.test(location.pathname)) {   /* the main What's New page only, never an old week's archive (review list 5, no. 70) */
    if (latest >= seen) {
      var top = latest > seen ? [] : ids.slice();
      Array.prototype.forEach.call(items, function (li) { var id = nid(li); if (li.getAttribute("data-date") === latest && top.indexOf(id) < 0) top.push(id); });
      if (latestId && top.indexOf(latestId) < 0) top.push(latestId);
      put("hc-news-seen", latest); put("hc-news-seen-ids", JSON.stringify(top.slice(-60)));
    }
  }
  else if (latest > seen || (latestId && isNew(latest, latestId))) {
    mb.classList.add("has-news");
    Array.prototype.forEach.call(d.querySelectorAll('.menu a[href$="/whatsnew"]'), function (a) { a.classList.add("has-news"); });
  }
})();

/* The Share button: the phone's own share sheet where there is one, otherwise WhatsApp, Facebook, X, email or copy the link. */
(function () {
  var d = document, root = d.documentElement;
  var T = function (en, c) { return root.classList.contains("cy") ? c : en; };
  var pop = null, noShare = false, opener = null;
  /* keyboard (review list 3, no. 33): the menu takes focus on its first choice, the arrows, Home and End move through it,
     Escape closes it and focus goes back to the Share button */
  function close(back) { if (pop) { var had = pop.contains(d.activeElement); pop.remove(); pop = null; if (opener) opener.setAttribute("aria-expanded", "false"); if ((back || had) && opener) opener.focus({ preventScroll: true }); } }
  d.addEventListener("click", function (e) {
    var b = e.target.closest("[data-share]");
    if (!b) { if (pop && !e.target.closest(".share-pop")) close(); return; }
    var can = d.querySelector('link[rel="canonical"]'), url = can ? can.href : location.href.split("#")[0];
    /* the page's own title once, with the site's name in the page's language: Welsh titles end "· Hanes Cymru" already (outside review, Ifan 22 Dec 2026) */
    var cyPage = d.documentElement.classList.contains("cy"), title = d.title.replace(/ · (History of Wales|Hanes Cymru)$/, ""), text = b.dataset.shareText || title + (cyPage ? " · Hanes Cymru" : " · History of Wales");
    /* a share sheet that fails (not one the reader closed) falls back to the menu below, with its Copy button (site check 27 Nov 2026) */
    if (navigator.share && !noShare) { navigator.share(b.dataset.shareText ? { title: title, text: text, url: url } : { title: text, url: url }).catch(function (er) { if (er && er.name === "AbortError") return; noShare = true; b.click(); }); return; }
    if (pop) { close(); return; }
    var u = encodeURIComponent(url), t = encodeURIComponent(text);
    pop = d.createElement("div"); pop.className = "share-pop"; pop.setAttribute("role", "menu");
    pop.innerHTML = '<a role="menuitem" target="_blank" rel="noopener" href="https://wa.me/?text=' + t + "%20" + u + '">WhatsApp</a>' +
      '<a role="menuitem" target="_blank" rel="noopener" href="https://www.facebook.com/sharer/sharer.php?u=' + u + '">Facebook</a>' +
      '<a role="menuitem" target="_blank" rel="noopener" href="https://twitter.com/intent/tweet?text=' + t + "&url=" + u + '">X</a>' +
      '<a role="menuitem" href="mailto:?subject=' + t + "&body=" + u + '">' + T("Email", "E-bost") + "</a>" +
      '<button type="button" role="menuitem" class="copy">' + T("Copy the link", "Copïo’r ddolen") + "</button>";
    d.body.appendChild(pop); opener = b; b.setAttribute("aria-expanded", "true");
    pop.addEventListener("keydown", function (e) {
      var its = Array.prototype.slice.call(pop.querySelectorAll('[role="menuitem"]')), k = its.indexOf(d.activeElement), to = -1;
      if (e.key === "ArrowDown" || e.key === "ArrowRight") to = (k + 1) % its.length;
      else if (e.key === "ArrowUp" || e.key === "ArrowLeft") to = (k - 1 + its.length) % its.length;
      else if (e.key === "Home") to = 0; else if (e.key === "End") to = its.length - 1;
      else if (e.key === "Tab") { close(); return; }
      if (to >= 0) { e.preventDefault(); its[to].focus({ preventScroll: true }); }
    });
    var r = b.getBoundingClientRect(), left = Math.min(r.left, innerWidth - pop.offsetWidth - 12);
    pop.style.left = Math.max(12, left) + "px"; pop.style.top = (r.bottom + 8 + pop.offsetHeight > innerHeight ? r.top - pop.offsetHeight - 8 : r.bottom + 8) + "px";
    pop.querySelector('[role="menuitem"]').focus({ preventScroll: true });
    pop.querySelector(".copy").addEventListener("click", function () {
      var c = this; (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () { c.textContent = T("Link copied", "Wedi copïo"); setTimeout(close, 900); }, function () { prompt(T("Copy this link", "Copïwch y ddolen hon"), url); close(); });
    });
  });
  /* the big Facebook button after a long read shares this page's own address (Cymraeg pages the Cymraeg one) */
  d.addEventListener("click", function (e) {
    var a = e.target.closest("a.fb-share"); if (!a) return;
    var can = d.querySelector('link[rel="canonical"]');
    a.href = "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(can ? can.href : location.href.split("#")[0]);
  });
  addEventListener("scroll", function () { close(); }, { passive: true });
  d.addEventListener("keydown", function (e) { if (e.key === "Escape" && pop && !e.defaultPrevented) { close(true); e.preventDefault(); } });   /* top window only (review list 9, 2nd list no. 11) */
})();

/* Sources beside the claims (src/cites.py): tap the small § chip to see the sources for that sentence. */
(function () {
  var d = document, open = null;
  function shut(back) {
    if (!open) return;
    open.pop.hidden = true; open.chip.setAttribute("aria-expanded", "false");
    if (back) open.chip.focus();
    open = null;
  }
  function show(chip) {
    var pop = d.getElementById(chip.getAttribute("aria-controls"));
    if (!pop) return false;
    shut();
    var w = chip.closest(".cite-w");   /* one card per source on a page (src/cites.py): move it beside the chip that opened it */
    if (w && pop.parentNode !== w) w.appendChild(pop);
    Array.prototype.forEach.call(pop.querySelectorAll(".cite-i[data-k]"), function (it) {   /* fill in a note written earlier on the page */
      (it.getAttribute("data-ks") || it.getAttribute("data-k")).split(" ").forEach(function (k) {   /* one item can hold two notes from one document */
        var q = '.cite-n[data-n="' + k.replace(/["\\]/g, "\\$&") + '"]';
        if (it.querySelector(q)) return;
        var src = d.querySelector(q);
        if (src) it.appendChild(src.cloneNode(true));
      });
    });
    pop.hidden = false; pop.style.left = ""; chip.setAttribute("aria-expanded", "true");
    open = { chip: chip, pop: pop };
    if (getComputedStyle(pop).position === "absolute") {   /* keep the card on the screen */
      var r = pop.getBoundingClientRect(), over = r.right - (innerWidth - 12);
      if (over > 0) pop.style.left = -Math.min(over, r.left - 12) + "px";
    }
    return true;
  }
  d.addEventListener("click", function (e) {
    var chip = e.target.closest(".cite");
    if (chip) {
      if (open && open.chip === chip) { e.preventDefault(); shut(); return; }
      if (show(chip)) e.preventDefault();
      return;
    }
    if (e.target.closest(".cite-x")) { shut(true); return; }
    if (open && !e.target.closest(".cite-pop")) shut();
  });
  d.addEventListener("keydown", function (e) { if (e.key === "Escape" && open && !e.defaultPrevented) { shut(true); e.preventDefault(); } });   /* top window only (review list 9, 2nd list no. 11) */
  /* the card closes once the keyboard moves on past both the chip and the card, so it never covers what comes next (review list 7, no. 155) */
  d.addEventListener("focusin", function (e) { if (open && !open.chip.contains(e.target) && !open.pop.contains(e.target)) shut(); });
  document.documentElement.classList.add("cite-on");   /* the source buttons work now: show them, hide the plain links (cites.py) */
})();

/* ---------- weekly email sign-up (the form in follow_box, build.py) ----------
   Sends the form to Brevo in the background and says thank you in its place, so the reader stays on the page.
   Brevo answers with JSON ({success: true} or a list of errors). If the browser will not let us read the answer,
   the email has most likely been sent (a form post needs no permission), but the reader is told it couldn't be confirmed. */
(function () {
  var d = document, cy = function () { return d.documentElement.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  Array.prototype.forEach.call(d.querySelectorAll("form[data-signup]"), function (f) {
    var msg = f.querySelector(".f-msg"), btn = f.querySelector("button"), busy = false, box = f.querySelector("input[name=EMAIL]");
    /* the address can't be changed while it is being sent, so what is sent is what the box shows (review list 3, no. 67) */
    function lock(on) { busy = on; btn.disabled = on; if (box) box.readOnly = on; f.classList.toggle("f-busy", on); }
    function say(text, kind) { msg.textContent = text; msg.className = "f-msg" + (kind ? " " + kind : ""); }
    function done() {
      f.classList.add("f-done");
      /* The Brevo form has no confirmation email (Ifan's choice), so the reader is on the list straight away. */
      say(T("Thank you, you’re signed up! The first email comes on Monday.",
            "Diolch, rydych chi wedi ymuno! Daw’r e-bost cyntaf ddydd Llun."), "ok");
      try { if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "email-signup", title: "Weekly email sign-up", event: true }); } catch (e) {}
    }
    function unsure() {
      /* sent, but no answer could be read: keep the address in the box so the reader can try again (outside review, 20 Nov 2026) */
      lock(false);
      /* not "sent": a dropped connection may mean it never arrived (site check, 26 Nov 2026) */
      /* neutral, with the button ready: signing up twice with the same address does no harm (site check, 27 Nov 2026) */
      say(T("I couldn’t confirm your sign-up, so it may not have gone through. Your address is still in the box: press the button to try again now.",
            "Allwn i ddim cadarnhau eich bod wedi ymuno, felly efallai na weithiodd. Mae’ch cyfeiriad yn dal yn y blwch: pwyswch y botwm i roi cynnig arall arni nawr."), "");
      try { btn.focus(); } catch (e) {}
    }
    function fail() {
      lock(false);
      say(T("Sorry, that didn’t go through. Please check the address and try again.",
            "Mae’n ddrwg gen i, ni weithiodd hynny. Gwiriwch y cyfeiriad a rhowch gynnig arall arni."), "err");
    }
    f.addEventListener("submit", function (ev) {
      if (!window.fetch || !window.FormData) return;  /* very old browsers: the plain post to Brevo */
      ev.preventDefault();
      if (busy) return;
      var email = f.querySelector("input[name=EMAIL]");
      if (!email.value.trim()) { email.focus(); return; }
      var fd = new FormData(f); lock(true);
      say(T("Signing you up…", "Wrthi’n eich ychwanegu…"), "");
      fetch(f.action + (f.action.indexOf("?") < 0 ? "?" : "&") + "isAjax=1", { method: "POST", body: fd })
        .then(function (r) { return r.json().catch(function () { return { unsure: r.ok }; }); })
        .then(function (j) { if (j && j.success) done(); else if (j && j.unsure) unsure(); else fail(); })
        /* the browser would not let us read Brevo's answer: the address was most likely sent, but I can't be sure, so say so */
        .catch(function () { if (navigator.onLine === false) fail(); else unsure(); });
    });
  });
})();

/* ---------- shorter pages on phones (November 2026) ----------
   The footer lists are <details>, open in the HTML; on phones they start closed, so the footer is four headings to tap.
   Long lists marked .clip-list show their first four items on phones, with a button for the rest (CSS in src/v6.css). */
(function () {
  var d = document;
  window.HCfoldOnPhones(Array.prototype.slice.call(d.querySelectorAll(".site-foot details.fcol")), "(max-width: 700px)");
  Array.prototype.forEach.call(d.querySelectorAll(".clip-list"), function (ul) {
    var n = ul.children.length; if (n <= 4) return;
    var all = ul.getAttribute("data-all");   // a list with a page of its own (Further reading): Show all opens that page
    var b = d.createElement(all ? "a" : "button"); b.className = "btn clip-more";
    if (all) b.href = all; else b.type = "button";
    b.textContent = d.documentElement.classList.contains("cy") ? "Dangos y cyfan (" + n + ")" : "Show all " + n;
    if (!all) b.addEventListener("click", function () { ul.classList.add("open"); var f = ul.children[4] && ul.children[4].querySelector("a"); if (f) f.focus({ preventScroll: true }); });
    ul.after(b);
  });
})();

/* Opening a page at #somewhere (onthisday.html#d-11-13): the browser's smooth scroll runs while the page below is still
   settling, and on a long page it stopped thousands of pixels away. Jump straight there once the page has loaded, and once
   more a moment later, unless the reader has already started scrolling. */
(function () {
  var id = location.hash.slice(1), moved = false; if (!id) return;
  ["wheel", "touchstart", "keydown", "mousedown"].forEach(function (e) { addEventListener(e, function () { moved = true; }, { passive: true, once: true }); });
  function go() {
    if (moved) return; var el = null; try { el = document.getElementById(decodeURIComponent(id)); } catch (e) {} if (!el) return;
    var h = document.documentElement, was = h.style.scrollBehavior; h.style.scrollBehavior = "auto"; el.scrollIntoView(); h.style.scrollBehavior = was;
  }
  if (document.readyState === "complete") go(); else addEventListener("load", go, { once: true });
  setTimeout(go, 1500);
})();

/* ---------- long reads: contents list, section links and the "where am I" bar (November 2026) ----------
   build.py (story_toc, head_ids) gives every section of a long read an id and puts a contents list near the top.
   On phones the list starts closed (a tap opens it). Once the reader has scrolled past it, a small bar at the foot of the screen names
   the section they are in (3 / 9) and leads back to the list. The # beside a heading copies a link to that section. */
(function () {
  var d = document, toc = d.querySelector("nav.toc"), cy = d.documentElement.classList.contains("cy");
  var T = function (en, c) { return cy ? c : en; };
  d.addEventListener("click", function (e) {
    var a = e.target.closest(".h-link"); if (!a) return;
    var url = location.origin + location.pathname + location.search + a.getAttribute("href").replace(/^[^#]*/, "");
    /* the same words go to screen readers through a quiet status line (review list 7, no. 154) */
    var st = d.getElementById("h-link-status");
    if (!st) { st = d.createElement("p"); st.id = "h-link-status"; st.className = "sr-only"; st.setAttribute("role", "status"); d.body.appendChild(st); }
    var say = function (m) { st.textContent = ""; setTimeout(function () { st.textContent = m; }, 60); };
    function done() { say(T("Link copied", "Wedi copïo’r ddolen")); a.setAttribute("data-done", T("Link copied", "Wedi copïo")); a.classList.add("done"); setTimeout(function () { a.classList.remove("done"); }, 1800); }
    /* copying refused: the link goes in the address bar instead, and the reader is told (site check 27 Nov 2026) */
    function manual() { try { history.replaceState(null, "", url); } catch (er) {} say(T("The link to this section is now in the address bar", "Mae’r ddolen i’r adran hon ym mar y cyfeiriad nawr")); a.setAttribute("data-done", T("Link in the address bar", "Dolen ym mar y cyfeiriad")); a.classList.add("done"); setTimeout(function () { a.classList.remove("done"); }, 2600); }
    try { if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, manual); else manual(); } catch (err) { manual(); }
  });
  if (!toc) return;
  var det = toc.querySelector("details"), links = toc.querySelectorAll(".toc-list a");
  /* On phones the contents list starts closed, so the story begins on the first screen; a tap opens it, and choosing a
     section folds it again (third outside review, 20 Nov 2026). Computers keep it open. */
  var phone = window.matchMedia && matchMedia("(max-width: 700px)");
  if (det && phone && phone.matches && !location.hash) det.open = false;
  toc.addEventListener("click", function (e) {
    var a = e.target.closest(".toc-list a"); if (!a) return;
    /* (review list 9, no. 230) the picked link is marked as the current place, and on a phone, once the list folds and the page
       has jumped, focus moves to that section's heading so a screen reader or keyboard carries on from there */
    Array.prototype.forEach.call(toc.querySelectorAll('.toc-list a[aria-current]'), function (x) { x.removeAttribute("aria-current"); });
    a.setAttribute("aria-current", "location");
    if (det && phone && phone.matches) {
      det.open = false;
      var id = (a.getAttribute("href") || "").replace(/^[^#]*#/, ""), h = null;
      try { h = id && d.getElementById(decodeURIComponent(id)); } catch (er) { h = id && d.getElementById(id); }
      if (h) setTimeout(function () { if (!h.hasAttribute("tabindex")) h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); }, 60);
    }
  });
  var heads = Array.prototype.slice.call(d.querySelectorAll(".prose h2[id]"));
  if (heads.length < 2 || heads.length !== links.length) return;   /* the bar only where every section is in the list */
  var ends = d.querySelectorAll("section.article"), end = ends[ends.length - 1];
  var pill = d.createElement("a");
  pill.className = "toc-pill no-print"; pill.href = "#contents"; pill.hidden = true;
  pill.innerHTML = '<span class="n"></span><span class="t"></span>';
  d.body.appendChild(pill);
  pill.addEventListener("click", function () { if (det) det.open = true; });
  var cur = -1, tick = false;
  function name(h) { return (h.firstChild && h.firstChild.nodeType === 3 ? h.firstChild.nodeValue : h.textContent.replace(/#$/, "")).trim(); }
  function update() {
    tick = false;
    var line = innerHeight * 0.3, i = -1;
    for (var k = 0; k < heads.length; k++) { if (heads[k].getBoundingClientRect().top < line) i = k; else break; }
    var past = toc.getBoundingClientRect().bottom < 0, over = end && end.getBoundingClientRect().bottom < innerHeight * 0.6;
    pill.hidden = !past || over || i < 0;
    if (i !== cur) {
      if (cur >= 0 && links[cur]) links[cur].classList.remove("on");
      cur = i;
      if (i >= 0) {
        if (links[i]) links[i].classList.add("on");
        pill.querySelector(".n").textContent = (i + 1) + " / " + heads.length;
        pill.querySelector(".t").textContent = name(heads[i]);
        pill.setAttribute("aria-label", T("Contents. Now reading: ", "Cynnwys. Yn darllen: ") + name(heads[i]));
      }
    }
  }
  addEventListener("scroll", function () { if (!tick) { tick = true; requestAnimationFrame(update); } }, { passive: true });
  addEventListener("resize", update); update();
})();

/* ---------- reading progress: Visited, Continue, Finished (third outside review, 20 Nov 2026) ----------
   On a page with a long text, how far the reader got is kept on this device only ("hc-read": address -> per cent),
   under the page's address in both languages. Coming back half-way, a small button offers to carry on from there.
   Links to those pages in lists and cards get a small label after their words (never on top of them). */
(function () {
  var d = document, root = d.documentElement, KEY = "hc-read";
  var T = function (en, c) { return root.classList.contains("cy") ? c : en; };
  function get() { try { return JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch (e) { return {}; } }
  function put(m) { try { var k = Object.keys(m); if (k.length > 600) k.slice(0, k.length - 600).forEach(function (x) { delete m[x]; }); localStorage.setItem(KEY, JSON.stringify(m)); } catch (e) {} }
  function norm(p) { return (p || "").replace(/\/index(\.html)?$/, "/").replace(/\.html$/, "").replace(/\/+$/, "/") || "/"; }
  var here = norm(location.pathname), alts = [here];
  Array.prototype.forEach.call(d.querySelectorAll('link[rel="alternate"][hreflang="en"], link[rel="alternate"][hreflang="cy"]'), function (l) {
    try { var p = norm(new URL(l.href).pathname); if (alts.indexOf(p) < 0) alts.push(p); } catch (e) {}
  });
  var prose = d.querySelector(".prose");
  var M = get();
  function label(v) {
    return v >= 90 ? ["fin", T("Finished", "Wedi gorffen")] : v >= 10 ? ["cont", T("Continue", "Parhau") + " · " + v + "%"] : ["vis", T("Visited", "Wedi ymweld")];
  }
  if (prose) {
    var saved = M[here], best = saved || 0, tick = false;
    /* (review list 9, 2nd list no. 10) progress is measured against the article body itself (every .prose block showing in the
       page's language, never the references, the footer or the hidden twin language), not the whole page. The body is cut into
       20 bands; a band counts once it has been on screen. The page only counts as finished when the last body paragraph has been
       on screen AND most of the article (15 of 20 bands) has been passed, so a jump to the sources or the footer no longer marks an
       unread article finished. Bands seen are kept per page ("hc-readb", under both the EN and CY addresses), so reading over
       several visits still adds up; the furthest point ("hc-read") stays apart from the saved reading position ("hc-pos"). */
    var NB = 20, BK = "hc-readb", moved = false;
    function body() {
      var ps = Array.prototype.filter.call(d.querySelectorAll("main .prose"), function (x) { return x.getClientRects().length && !x.closest(".refs") && !(x.parentNode.closest && x.parentNode.closest(".prose")); });
      if (!ps.length) return null;
      var t = Infinity, bt = -Infinity;
      ps.forEach(function (x) { var r = x.getBoundingClientRect(); if (r.top < t) t = r.top; if (r.bottom > bt) bt = r.bottom; });
      var lp = ps[ps.length - 1].querySelectorAll("p"), last = lp.length ? lp[lp.length - 1].getBoundingClientRect() : null;
      return { top: t, h: bt - t, lastTop: last ? last.top : bt - 1, lastBottom: last ? last.bottom : bt };
    }
    function getB() { try { return JSON.parse(localStorage.getItem(BK) || "{}") || {}; } catch (e) { return {}; } }
    var B = getB(), mask = 0; alts.forEach(function (p) { mask |= (B[p] || 0); });
    function bits(m) { var n = 0; for (var i = 0; i < NB; i++) if (m & (1 << i)) n++; return n; }
    function frac() {
      var bd = body(); if (!bd || bd.h <= 0) return best;
      if (!moved && bd.top + bd.h > innerHeight) return best;   /* only opened, not yet scrolled: still just "Visited" */
      for (var i = 0; i < NB; i++) { var bt = bd.top + bd.h * i / NB, bb = bd.top + bd.h * (i + 1) / NB; if (bb > 0 && bt < innerHeight) mask |= (1 << i); }
      var lastSeen = bd.lastTop < innerHeight && bd.lastBottom > 0, n = bits(mask);
      if (lastSeen && n >= 15) return 100;
      return Math.min(89, Math.round(n / NB * 100));
    }
    function store() {
      var v = frac();
      var Bn = getB(); alts.forEach(function (p) { Bn[p] = (Bn[p] || 0) | mask; });
      try { var kb = Object.keys(Bn); if (kb.length > 600) kb.slice(0, kb.length - 600).forEach(function (x) { delete Bn[x]; }); localStorage.setItem(BK, JSON.stringify(Bn)); } catch (e) {}
      if (v <= best && M[here] !== undefined) return;
      best = Math.max(best, v); M = get(); alts.forEach(function (p) { M[p] = Math.max(M[p] || 0, best); }); put(M);
    }
    /* Carry on reading goes back to where the reader actually was in the text (the line a third of the way down the
       screen, as a share of the article itself), kept apart from the furthest point reached: a jump to the sources or
       the footer no longer counts as finishing the page (outside review, Ifan 22 Dec 2026) */
    var POSK = "hc-pos";
    function getP() { try { return JSON.parse(localStorage.getItem(POSK) || "{}"); } catch (e) { return {}; } }
    function posNow() { var bd = body(); if (!bd) return -1; var y = innerHeight * 0.3 - bd.top; return bd.h > 0 && y >= 0 && y <= bd.h ? Math.round(y / bd.h * 100) : -1; }
    function storePos() {
      var p = posNow(); if (p < 0) return;
      var P = getP(); alts.forEach(function (a) { P[a] = p; });
      try { var k = Object.keys(P); if (k.length > 600) k.slice(0, k.length - 600).forEach(function (x) { delete P[x]; }); localStorage.setItem(POSK, JSON.stringify(P)); } catch (e) {}
    }
    var lastPos = getP()[here];
    store();
    addEventListener("scroll", function () { moved = true; if (!tick) { tick = true; setTimeout(function () { tick = false; store(); storePos(); }, 400); } }, { passive: true });
    var at = typeof lastPos === "number" ? lastPos : saved;   // pages read before this change have only the furthest point
    if (at >= 10 && at < 90 && !location.hash) {
      saved = at;
      var b = d.createElement("button"); b.type = "button"; b.className = "resume no-print";
      b.innerHTML = '<span aria-hidden="true">↓</span> ' + T("Carry on reading where you left off", "Parhau i ddarllen o’r lle y gadawsoch") + " <small>" + saved + "%</small>";
      var spot = d.querySelector("nav.toc") || prose;
      spot.parentNode.insertBefore(b, spot);
      b.addEventListener("click", function () {
        var bd = body(), top = typeof lastPos === "number" && bd ? bd.top + scrollY + bd.h * saved / 100 - innerHeight * 0.3 : (root.scrollHeight - innerHeight) * saved / 100;
        window.scrollTo({ top: Math.max(0, top), behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); b.remove();
      });
      addEventListener("scroll", function gone() { if ((typeof lastPos === "number" ? posNow() : Math.round(Math.min(1, scrollY / Math.max(1, root.scrollHeight - innerHeight)) * 100)) >= saved) { b.remove(); removeEventListener("scroll", gone); } }, { passive: true });
    }
  }
  /* labels on links to pages already opened */
  var keys = Object.keys(M); if (!keys.length) return;
  var CARDS = "main a[href].card, main .grid a[href], main .cards a[href], main a[href][class*='card'], main .lr-list a[href], main .story-grid a[href]";
  Array.prototype.forEach.call(d.querySelectorAll(CARDS), function (a) {
    if (a.querySelector(".rp") || a.closest("nav.toc")) return;
    var p; try { p = norm(new URL(a.href, location.href).pathname); } catch (e) { return; }
    if (p === here || M[p] === undefined) return;
    var l = label(M[p]), s = d.createElement("span");
    s.className = "rp rp-" + l[0]; s.textContent = l[1];
    (a.querySelector(".txt") || a).appendChild(s);
  });
})();

/* "Cite this page" at the foot of an article: its own address, its title in the page's language and the day it was read */
(function () {
  var d = document, box = d.querySelector(".pi-cite"); if (!box) return;
  var cy = d.documentElement.classList.contains("cy");
  var can = d.querySelector('link[rel="canonical"]'), url = can ? can.href : location.href.split("#")[0];
  var h1 = d.querySelector("main h1") || d.querySelector("h1");
  /* the page's full title in its own language comes first; the big heading only when there is none (a letter page's heading
     is just "A", which made a citation of one letter: review list 8, no. 166) */
  var t = String(d.title || "").split(" · ")[0].trim() || (h1 ? h1.textContent.replace(/\s+/g, " ").trim() : "");
  var now = new Date(), M = cy ? ["Ionawr", "Chwefror", "Mawrth", "Ebrill", "Mai", "Mehefin", "Gorffennaf", "Awst", "Medi", "Hydref", "Tachwedd", "Rhagfyr"]
    : ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
  var day = now.getDate() + " " + M[now.getMonth()] + " " + now.getFullYear();
  Array.prototype.forEach.call(box.querySelectorAll(".ct-txt > span"), function (s) {
    var w = s.classList.contains("l-cy");
    var ct = s.querySelector(".ct-t");
    if (t && ct && !ct.hasAttribute("data-keep")) ct.textContent = t;   /* data-keep: the build has set the page's own heading */
    s.querySelector(".ct-u").textContent = url;
    s.querySelector(".ct-a").textContent = w ? " (gwelwyd " + day + ")" : " (accessed " + day + ")";
  });
  var btn = box.querySelector(".ct-copy");
  btn.addEventListener("click", function () {
    var s = box.querySelector(".ct-txt > span:not([hidden])"), txt = (s ? s.textContent : box.querySelector(".ct-txt").textContent).trim();
    /* the button's own words are kept once, so a second click while it says "Copied" never leaves it stuck there (review list 3, no. 60) */
    function done() { if (!btn._o) btn._o = btn.innerHTML; btn.textContent = cy ? btn.dataset.doneCy : btn.dataset.doneEn; clearTimeout(btn._t); btn._t = setTimeout(function () { btn.innerHTML = btn._o; }, 1800); }
    function pick() { var r = d.createRange(); r.selectNodeContents(box.querySelector(".ct-txt")); var sel = getSelection(); sel.removeAllRanges(); sel.addRange(r); }   /* copying refused: the text is selected, ready to copy */
    try { navigator.clipboard.writeText(txt).then(done, pick); } catch (e) { pick(); }
  });
})();

/* ---------- "Use my location" (23 Nov 2026) ----------
   Shared by the home map, the Map page and the day planner. It asks for the device's best fix (GPS on phones, Wi-Fi on computers)
   instead of taking a quick cached guess, waits up to 8 seconds for a close one, and says plainly when the fix is only rough
   (a computer with no location service often only knows its internet connection, which can be many miles out).
   hwFindMe(towns, ok, fail): towns are [en, cy, lat, lon]. If the nearest town in Wales is over 35 km away you are outside Wales,  // miles-ok
   so it starts from that town instead and says so. ok({lat, lon, name, mine, note}); fail(message). */
(function () {
  var cy = function () { return document.documentElement.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  function km(a, b, c, d) { var r = Math.PI / 180, x = Math.sin((c - a) * r / 2), y = Math.sin((d - b) * r / 2); return 12742 * Math.asin(Math.sqrt(x * x + Math.cos(a * r) * Math.cos(c * r) * y * y)); }
  window.hwFindMe = function (towns, ok, fail) {
    var g = navigator.geolocation;
    if (!g || window.isSecureContext === false) return fail(T("This browser can’t share your location. Type your town instead.", "Ni all y porwr hwn rannu’ch lleoliad. Teipiwch eich tref yn lle hynny."));
    var best = null, id = null, done = false, wait;
    function stop() { done = true; clearTimeout(wait); if (id != null) g.clearWatch(id); }
    function finish() {
      if (done || !best) return; stop();
      var la = best.coords.latitude, lo = best.coords.longitude, acc = best.coords.accuracy || 0, at = { lat: la, lon: lo, name: T("you", "chi"), mine: true, note: "" };
      var near = null, nd = 1e9;
      (towns || []).forEach(function (t) { if (/^(Chester|Shrewsbury|Hereford)$/.test(t[0])) return; var d = km(la, lo, t[2], t[3]); if (d < nd) { nd = d; near = t; } });
      /* A fix rougher than 3 km is a guess from the internet connection, not the reader's real place: the internet company's
         address, which can be anywhere (Ifan, near Llanwrtyd Wells, was sent to Chepstow on 23 and 24 Nov 2026, the second time
         inside Wales, so a check for "outside Wales" was not enough). Never pretend to know: say so and ask for the town. */
      if (acc > 3000) return fail(T("Sorry, I couldn’t find where you really are. Your device only made a rough guess from your internet connection, which is often many miles out. Please type your town instead. On a computer, turning on Location (Windows: Settings, Privacy & security, Location) and using Wi-Fi gives a real fix; phones use GPS.",
        "Mae’n ddrwg gen i, methais â chanfod ble rydych chi go iawn. Dim ond amcan bras o’ch cysylltiad rhyngrwyd a roddodd eich dyfais, ac mae hwnnw’n aml filltiroedd allan. Teipiwch eich tref yn lle hynny. Ar gyfrifiadur, mae troi Lleoliad ymlaen (Windows: Settings, Privacy & security, Location) a defnyddio Wi-Fi yn rhoi lleoliad go iawn; mae ffonau’n defnyddio GPS."));
      /* Outside Wales: never quietly start from the nearest Welsh town (Ifan, in Wales, was told "You seem to be outside Wales,
         so I've started from Chepstow", 24 Nov 2026). Say what happened and ask for the town. */
      if (near && nd > 35) return fail(T("Your device says you are outside Wales. If that’s wrong, it has only guessed from your internet connection. Please type your town instead (or the Welsh town you plan to visit).",
        "Mae’ch dyfais yn dweud eich bod y tu allan i Gymru. Os yw hynny’n anghywir, dim ond dyfalu o’ch cysylltiad rhyngrwyd wnaeth hi. Teipiwch eich tref yn lle hynny (neu’r dref yng Nghymru rydych chi am ymweld â hi)."));
      if (near) at.near = near[0];  /* the nearest town, for a shared day plan that must not hold the reader's own place */
      if (acc > 1000) at.note += (at.note ? " " : "") + T("Your device could only find you to within about " + Math.max(1, Math.round(acc / 1609)) + " miles, so if this looks wrong, type your town instead.",
        "Dim ond o fewn tua " + Math.max(1, Math.round(acc / 1609)) + " milltir y gallai eich dyfais ddod o hyd i chi, felly os yw hyn yn edrych yn anghywir, teipiwch eich tref yn lle hynny.");
      ok(at);
    }
    function failed(e) {
      if (done) return; if (best) return finish(); stop();
      fail(e && e.code === 1 ? T("Location is not allowed for this site. To allow it, tap the padlock or settings icon beside the web address and turn Location on, or type your town instead.", "Nid yw lleoliad wedi’i ganiatáu i’r wefan hon. I’w ganiatáu, tapiwch y clo neu’r eicon gosodiadau wrth ymyl y cyfeiriad gwe a throi Lleoliad ymlaen, neu teipiwch eich tref yn lle hynny.")
        : e && e.code === 3 ? T("Finding your location took too long. Try again outdoors or by a window, or type your town instead.", "Roedd canfod eich lleoliad yn cymryd gormod o amser. Rhowch gynnig arall arni y tu allan neu wrth ffenest, neu teipiwch eich tref yn lle hynny.")
        : T("Your device couldn’t work out where you are. Check that Location is turned on in its settings, or type your town instead.", "Methodd eich dyfais â chanfod ble rydych chi. Gwiriwch fod Lleoliad wedi’i droi ymlaen yn y gosodiadau, neu teipiwch eich tref yn lle hynny."));
    }
    try {
      id = g.watchPosition(function (p) {
        if (!best || p.coords.accuracy < best.coords.accuracy) best = p;
        if (best.coords.accuracy <= 150) finish();
      }, failed, { enableHighAccuracy: true, maximumAge: 0, timeout: 20000 });
    } catch (e) { return failed(null); }
    wait = setTimeout(function () { if (best) finish(); else wait = setTimeout(function () { failed({ code: 3 }); }, 17000); }, 8000);
  };
})();
