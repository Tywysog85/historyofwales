// Photo gallery: category filter and the big-picture viewer with credits.
(function () {
  var d = document.documentElement;
  function cy() { return d.classList.contains("cy"); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }

  // ---------- categories ----------
  var chips = [].slice.call(document.querySelectorAll(".g-chip"));
  var secs = [].slice.call(document.querySelectorAll(".g-sec"));
  function show(cat, scroll) {
    if (cat !== "all" && !secs.some(function (s) { return s.dataset.cat === cat; })) cat = "all";
    chips.forEach(function (c) { var on = c.dataset.cat === cat; c.classList.toggle("on", on); c.setAttribute("aria-pressed", on); if (on && c.scrollIntoView) c.scrollIntoView({ block: "nearest", inline: "nearest" }); });
    secs.forEach(function (s) { s.hidden = cat !== "all" && s.dataset.cat !== cat; });
    if (scroll) {
      var bar = document.querySelector(".g-secs");
      /* the real height of the top bar, so the chips land just under it on every screen (review list 8, no. 191) */
      var nav = document.querySelector(".nav, header.top, .topbar"), off = (nav ? nav.getBoundingClientRect().height : 64) + 12;
      if (bar) window.scrollTo({ top: bar.getBoundingClientRect().top + window.scrollY - off, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }
  }
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var cat = c.dataset.cat;
      show(cat, true);
      try { history.replaceState(null, "", cat === "all" ? location.pathname : "#" + cat); } catch (e) {}
    });
  });
  if (location.hash) show(location.hash.slice(1), false);

  // ---------- viewer ----------
  var box = document.getElementById("g-box");
  if (!box || !box.showModal) return;
  var img = box.querySelector(".g-stage img");
  var cur = -1, list = [];
  function visible() { return [].slice.call(document.querySelectorAll(".g-sec:not([hidden]) .g-item")); }
  function open(i) {
    cur = (i + list.length) % list.length;
    var a = list[cur];
    var b = a.querySelector(".cap b");
    var fail = box.querySelector(".g-fail");
    fail.hidden = true; img.hidden = false;
    img.classList.add("ld");
    img.onload = function () { img.classList.remove("ld"); };
    /* a picture that fails: say so, offer Try again and the Commons page; Prev, Next and Close still work (outside audit, 5 Dec 2026) */
    img.onerror = function () { if (!img.getAttribute("src")) return; img.classList.remove("ld"); img.hidden = true; fail.querySelector(".g-src").href = a.dataset.file; fail.hidden = false; };
    img.src = a.dataset.full;
    img.alt = cy() ? a.dataset.wcy : a.dataset.wen;
    box.querySelector("h3").innerHTML = b ? b.innerHTML : "";
    box.querySelector(".g-what").innerHTML = '<span class="l-en" lang="en">' + esc(a.dataset.wen) + '</span><span class="l-cy" lang="cy">' + esc(a.dataset.wcy) + "</span>";
    box.querySelector(".g-cred").innerHTML = (cy() ? "Llun: " : "Picture: ") + esc(a.dataset.by) + ', <a href="' + esc(a.dataset.licu) + '" target="_blank" rel="noopener license">' + esc(a.dataset.lic) + '</a>, <a href="' + esc(a.dataset.file) + '" target="_blank" rel="noopener">Wikimedia Commons</a>';
    box.querySelector(".g-count").textContent = (cur + 1) + " / " + list.length;
    /* one short line for screen readers: "Photo 2 of 269: Chepstow Castle", no credits */
    var nm = b ? (b.querySelector(cy() ? ".l-cy" : ".l-en") || b).textContent.trim() : "";
    box.querySelector(".g-live").textContent = (cy() ? "Llun " + (cur + 1) + " o " : "Photo " + (cur + 1) + " of ") + list.length + (nm ? ": " + nm : "");
    var go = box.querySelector(".g-go");
    go.hidden = !a.dataset.go;
    if (a.dataset.go) go.href = a.dataset.go;
    // load the next picture early so it shows at once
    var nx = list[(cur + 1) % list.length];
    /* the next photo is fetched ahead only when the reader hasn't asked to save data (review list 3, no. 90) */
    var save = navigator.connection && (navigator.connection.saveData || /(^|-)2g$/.test(navigator.connection.effectiveType || ""));
    if (nx && !save) (new Image()).src = nx.dataset.full;
  }
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest(".g-item");
    if (!a || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault();
    list = visible();
    if (!box.open) box.showModal();
    open(list.indexOf(a));
  });
  box.querySelector(".g-prev").addEventListener("click", function () { open(cur - 1); });
  box.querySelector(".g-next").addEventListener("click", function () { open(cur + 1); });
  box.querySelector(".g-retry").addEventListener("click", function () { var u = list[cur] && list[cur].dataset.full; if (!u) return; img.removeAttribute("src"); open(cur); img.src = u + (u.indexOf("?") < 0 ? "?" : "&") + "r=" + Date.now(); });
  box.querySelector("[data-x]").addEventListener("click", function () { box.close(); });
  box.addEventListener("click", function (ev) { if (ev.target === box || ev.target.classList.contains("g-stage") || ev.target.classList.contains("g-fail")) box.close(); });
  box.addEventListener("keydown", function (ev) {
    if (ev.key === "ArrowRight") { ev.preventDefault(); open(cur + 1); }
    else if (ev.key === "ArrowLeft") { ev.preventDefault(); open(cur - 1); }
  });
  /* back on the page, the photo last looked at is scrolled into view before it takes the focus (review list 3, no. 56) */
  box.addEventListener("close", function () { img.removeAttribute("src"); box.querySelector(".g-live").textContent = ""; var a = list[cur]; if (a) { try { a.scrollIntoView({ block: "nearest" }); } catch (e) {} a.focus({ preventScroll: true }); } });
  // swipe on phones
  var x0 = null, y0 = 0;
  var stage = box.querySelector(".g-stage");
  /* one finger only: a second finger (pinch to zoom) cancels the swipe, so zooming never flips or closes the photo (review list 3, no. 57) */
  stage.addEventListener("touchstart", function (ev) { if (ev.touches.length > 1) { x0 = null; return; } x0 = ev.touches[0].clientX; y0 = ev.touches[0].clientY; }, { passive: true });
  stage.addEventListener("touchcancel", function () { x0 = null; }, { passive: true });
  stage.addEventListener("touchend", function (ev) {
    if (x0 === null || ev.touches.length) { x0 = null; return; }
    if (window.visualViewport && visualViewport.scale > 1.05) { x0 = null; return; }   /* zoomed in: the finger pans the photo */
    var dx = ev.changedTouches[0].clientX - x0, dy = ev.changedTouches[0].clientY - y0;
    x0 = null;
    if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) open(cur + (dx < 0 ? 1 : -1));
    else if (dy > 90 && Math.abs(dy) > Math.abs(dx) * 1.5) box.close();
  }, { passive: true });
})();
