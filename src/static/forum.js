/* The forum (forum.html, src/forum.py). Talks to the forum on the site's Cloudflare Worker (worker/src/forum.js),
   whose address is on #fm-root as data-api. Without it the page says the forum cannot be reached.
   Every message is marked with its own language (lang="en" or lang="cy"), which the writer picks, so a screen reader reads
   an English post in English on the Welsh page too; opening a topic or the form moves the focus to its heading, and
   loading and errors are announced (second 30 Nov 2026 review, item 11).
   #t-12 in the address opens topic 12; #new opens the form for a new topic. Every message waits for Ifan to read it. */
(function () {
  var d = document, root = d.getElementById("fm-root"); if (!root) return;
  var API = root.getAttribute("data-api") || "", view = d.getElementById("fm-view");
  var CATS = JSON.parse(root.getAttribute("data-cats") || "{}");
  if (!API) return;
  var cy = function () { return d.documentElement.classList.contains("cy"); };
  var T = function (en, c) { return cy() ? c : en; };
  var esc = function (s) { return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); };
  var MON_EN = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var MON_CY = ["Ion", "Chwef", "Maw", "Ebr", "Mai", "Meh", "Gorff", "Awst", "Medi", "Hyd", "Tach", "Rhag"];
  var when = function (ms) { var x = new Date(ms); return x.getDate() + " " + (cy() ? MON_CY : MON_EN)[x.getMonth()] + " " + x.getFullYear(); };
  var catName = function (k) { return CATS[k] ? CATS[k][cy() ? 1 : 0] : ""; };
  /* a message is plain text: paragraphs on blank lines, web addresses become links that open in a new tab */
  var body = function (s) {
    return esc(s).split(/\n{2,}/).map(function (p) {
      return "<p>" + p.replace(/\n/g, "<br>").replace(/(https?:\/\/[^\s<]+[^\s<.,;:!?)])/g, '<a href="$1" target="_blank" rel="nofollow ugc noopener">$1</a>') + "</p>";
    }).join("");
  };
  var cat = "";
  var get = function (path) { return fetch(API + path).then(function (r) { if (!r.ok) throw r; return r.json(); }); };
  var lg = function (l) { return ' lang="' + (l === "cy" ? "cy" : "en") + '"'; };
  var jump = false;   // move the focus to the new heading (after a click, not on first load)
  var land = function () { if (!jump) return; jump = false; var h = view.querySelector("h3"); if (h) { h.setAttribute("tabindex", "-1"); h.focus(); } };
  var busy = function () { view.innerHTML = '<p class="fm-empty" role="status">' + T("Loading…", "Wrthi’n llwytho…") + "</p>"; };
  var gen = 0;        // each new screen gets a number; answers for an older screen are ignored
  var fresh = function (g, fn) { return function (x) { if (g === gen) fn(x); }; };
  var failed = function () { view.innerHTML = '<p class="fm-empty" role="alert">' + T("The forum could not be reached just now. Try again in a minute.", "Nid oedd modd cyrraedd y fforwm ar hyn o bryd. Rhowch gynnig arall mewn munud.") + "</p>"; };

  function list() {
    var g = ++gen;
    busy();
    get("/forum/list" + (cat ? "?cat=" + cat : "")).then(fresh(g, function (r) {
      var t = r.topics || [];
      view.innerHTML = '<div class="fm-bar"><h3>' + esc(cat ? catName(cat) : T("All Topics", "Pob Pwnc")) + "</h3>" +
        '<a class="btn" href="#new">+ ' + T("Start a New Topic", "Dechrau Pwnc Newydd") + "</a></div>" +
        (t.length ? '<ul class="fm-list">' + t.map(function (x) {
          var n = x.replies;
          return '<li><a href="#t-' + x.id + '"><b' + lg(x.lang) + ">" + esc(x.title) + '</b><span class="m">' + esc(catName(x.cat)) + " · " + esc(x.name) + " · " +
            (n ? n + " " + (n === 1 ? T("reply", "ateb") : T("replies", "ateb")) + " · " + T("last ", "olaf ") + when(x.last) : when(x.at)) + "</span></a></li>";
        }).join("") + "</ul>"
        : '<p class="fm-empty">' + T("Nothing here yet. Be the first to start a topic.", "Dim byd yma eto. Byddwch y cyntaf i ddechrau pwnc.") + "</p>");
      land();
    }), fresh(g, failed));
  }

  function form(topic) {
    var opts = Object.keys(CATS).map(function (k) { return '<option value="' + k + '"' + (k === cat ? " selected" : "") + ">" + esc(catName(k)) + "</option>"; }).join("");
    var name = ""; try { name = localStorage.getItem("fm-name") || ""; } catch (e) {}
    return '<form class="fm-form" novalidate>' +
      (topic ? "" : "<label>" + T("Topic", "Pwnc") + '<select name="cat">' + opts + "</select></label>" +
        "<label>" + T("Title", "Teitl") + '<input name="title" maxlength="120" required placeholder="' + T("For example: Where was Llys Aberffraw?", "Er enghraifft: Ble roedd Llys Aberffraw?") + '"></label>') +
      "<label>" + T("Your name (as it will show)", "Eich enw (fel y bydd yn ymddangos)") + '<input name="name" maxlength="24" required autocomplete="nickname" value="' + esc(name) + '"></label>' +
      "<label>" + T("Language of your message", "Iaith eich neges") + '<select name="lang"><option value="en"' + (cy() ? "" : " selected") + ">English</option>" +
        '<option value="cy"' + (cy() ? " selected" : "") + ">Cymraeg</option></select></label>" +
      "<label>" + (topic ? T("Your reply", "Eich ateb") : T("Your message", "Eich neges")) + '<textarea name="body" maxlength="4000" required></textarea></label>' +
      '<label class="hp" aria-hidden="true">Website<input name="hp" tabindex="-1" autocomplete="off"></label>' +
      '<p class="note">' + T("I read every message before it goes on the forum, usually within a day. Please do not put your email, address or phone number in it.", "Rwy’n darllen pob neges cyn iddi fynd ar y fforwm, fel arfer o fewn diwrnod. Peidiwch â rhoi eich e-bost, eich cyfeiriad na’ch rhif ffôn ynddi.") + "</p>" +
      '<p><button class="btn" type="submit">' + T("Send", "Anfon") + '</button></p><p class="fm-msg" role="status"></p></form>';
  }

  var ERR = {
    name: ["Please choose a name of 2 to 24 letters, with no web or email address in it.", "Dewiswch enw o 2 i 24 llythyren, heb gyfeiriad gwe nac e-bost."],
    title: ["Please give your topic a title of at least four letters.", "Rhowch deitl o bedair llythyren o leiaf i’ch pwnc."],
    body: ["Please write a message.", "Ysgrifennwch neges."], links: ["Please put no more than two links in a message.", "Dim mwy na dwy ddolen mewn neges."],
    busy: ["That is a lot of messages in one hour. Please try again later.", "Dyna lawer o negeseuon mewn awr. Rhowch gynnig arall yn nes ymlaen."]
  };
  /* a message half written is kept in this tab only (sessionStorage, never sent), one for a new topic and one per reply,
     and comes back when you return; it is cleared once the message is sent (review list 5, no. 64) */
  function wire(f, topic) {
    var dk = "fm-draft-" + (topic || "new"), keep = function () {
      try { var t = f.elements.title ? f.elements.title.value : "", b = f.elements.body.value; if (t.trim() || b.trim()) sessionStorage.setItem(dk, JSON.stringify({ t: t, b: b })); else sessionStorage.removeItem(dk); } catch (e) {}
    };
    try { var dr = JSON.parse(sessionStorage.getItem(dk) || "null"); if (dr) { if (f.elements.title && dr.t) f.elements.title.value = dr.t; if (dr.b) f.elements.body.value = dr.b; } } catch (e) {}
    f.addEventListener("input", keep);
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = function (n) { return f.elements[n] ? f.elements[n].value : ""; }, msg = f.querySelector(".fm-msg"), btn = f.querySelector("button");
      btn.disabled = true; msg.textContent = T("Sending…", "Wrthi’n anfon…");
      try { localStorage.setItem("fm-name", v("name")); } catch (e) {}
      fetch(API + "/forum/post", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ topic: topic || 0, cat: v("cat"), title: v("title"), name: v("name"), body: v("body"), hp: v("hp"), lang: v("lang") === "cy" ? "cy" : "en" }) })
        .then(function (r) { return r.json(); }).then(function (r) {
          if (r.ok) { try { sessionStorage.removeItem(dk); } catch (e) {} f.innerHTML = '<p class="fm-msg">' + T("Thank you. Your message has come to me, and it will be on the forum as soon as I have read it.", "Diolch. Mae eich neges wedi cyrraedd, a bydd ar y fforwm cyn gynted ag y byddaf wedi’i darllen.") + "</p>"; return; }
          btn.disabled = false; msg.textContent = ERR[r.error] ? T(ERR[r.error][0], ERR[r.error][1]) : T("That did not work. Please try again.", "Ni weithiodd hynny. Rhowch gynnig arall.");
        }, function () { btn.disabled = false; msg.textContent = T("The forum could not be reached just now. Try again in a minute.", "Nid oedd modd cyrraedd y fforwm ar hyn o bryd. Rhowch gynnig arall mewn munud."); });
    });
  }

  function topic(id) {
    var g = ++gen;
    busy();
    get("/forum/topic?id=" + id).then(fresh(g, function (t) {
      var post = function (p, first) { return '<article class="fm-post' + (first ? " first" : "") + '"' + lg(p.lang) + '><p class="m"><b>' + esc(p.name) + "</b> · " + when(p.at) + "</p>" + body(p.body) + "</article>"; };
      view.innerHTML = '<p><a href="#">← ' + T("All topics", "Pob pwnc") + "</a> · " + esc(catName(t.cat)) + "</p><h3" + lg(t.lang) + ">" + esc(t.title) + "</h3>" +
        post(t, true) + (t.replies || []).map(function (r) { return post(r, false); }).join("") +
        "<h3>" + T("Reply", "Ateb") + "</h3>" + form(id);
      wire(view.querySelector("form"), id);
      land();
    }), fresh(g, function (x) {
      /* a topic that was taken down says so, not "the forum could not be reached" (review list 3, no. 72) */
      if (x && (x.status === 404 || x.status === 410)) {
        view.innerHTML = '<p><a href="#">← ' + T("All topics", "Pob pwnc") + '</a></p><p class="fm-empty" role="alert">' + T("This topic is no longer on the forum.", "Nid yw’r pwnc hwn ar y fforwm bellach.") + "</p>";
      } else failed();
    }));
  }

  function route() {
    var h = location.hash;
    var m = /^#t-(\d+)$/.exec(h);
    if (m) return topic(+m[1]);
    if (h === "#new") {
      gen++;
      view.innerHTML = '<p><a href="#">← ' + T("All topics", "Pob pwnc") + "</a></p><h3>" + T("Start a New Topic", "Dechrau Pwnc Newydd") + "</h3>" + form(0);
      wire(view.querySelector("form"), 0);
      return land();
    }
    list();
  }
  root.querySelectorAll(".fm-cat").forEach(function (b) {
    b.addEventListener("click", function () {
      cat = b.getAttribute("data-cat") || "";
      root.querySelectorAll(".fm-cat").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      if (location.hash) history.pushState(null, "", location.pathname + location.search);
      jump = true; list();
    });
  });
  /* "← All topics" means every topic, not the topic chosen before (review list 3, no. 71) */
  view.addEventListener("click", function (ev) {
    if (!ev.target.closest('a[href="#"]')) return;
    cat = "";
    root.querySelectorAll(".fm-cat").forEach(function (x) { x.setAttribute("aria-pressed", (x.getAttribute("data-cat") || "") === "" ? "true" : "false"); });
  });
  window.addEventListener("hashchange", function () { jump = true; route(); });
  route();
})();
