// Then and now: drag between an old picture and a photograph of the same place today (src/thennow.py).
// Without this script each pair shows side by side; with it, the two pictures sit on top of each other and a handle
// wipes between them. The whole picture takes the drag (mouse, pen or finger) with pointer capture, and
// touch-action: pan-y keeps an up-and-down swipe scrolling the page. The range input stays for the keyboard and
// screen readers; arrow keys, Page Up/Down, Home and End move it.
(function () {
  var d = document.documentElement;
  d.classList.add("thn-js");   /* the drag help and the kind buttons appear only now (review list 6, no. 124) */
  var still = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function cy() { return d.classList.contains("cy"); }

  function setup(fig) {
    var stage = fig.querySelector(".thn-stage"), range = fig.querySelector(".thn-range");
    if (!stage || !range) return;
    fig.classList.add("on");
    var pos = 50, drag = false;
    /* "All then" / "All now" only when that picture fills the frame; anywhere else the real shares are read out (review list 3, no. 36) */
    function words(p) {
      var r = Math.round(p);
      var en = r >= 100 ? "All then" : r <= 0 ? "All now" : r + "% then, " + (100 - r) + "% now";
      var w = r >= 100 ? "Y cyfan yn ddoe" : r <= 0 ? "Y cyfan yn heddiw" : r + "% ddoe, " + (100 - r) + "% heddiw";
      return cy() ? w : en;
    }
    function set(p, glide) {
      pos = Math.max(0, Math.min(100, p));
      stage.classList.toggle("glide", !!glide && !still);
      stage.style.setProperty("--pos", pos + "%");
      range.value = pos;
      range.setAttribute("aria-valuetext", words(pos));
      fig.classList.toggle("at-then", pos > 92);
      fig.classList.toggle("at-now", pos < 8);
    }
    function fromX(x) {
      var r = stage.getBoundingClientRect();
      return ((x - r.left) / r.width) * 100;
    }
    /* a finger on the photo waits: a sideways drag moves the divider, a tap jumps it there, and an up-or-down swipe
       scrolls the page and leaves the divider alone (review list 6, no. 116); a mouse or pen moves it at once */
    var t0 = null, who = null, down = {};   // who: the one pointer that moves the divider; down: the fingers on the picture
    /* a second finger means a pinch: the divider stays where it is until every finger is up (item 44, 23 Dec 2026) */
    function fingers() { return Object.keys(down).length; }
    function lift(ev) { delete down[ev.pointerId]; }
    window.addEventListener("pointerup", lift); window.addEventListener("pointercancel", lift);
    stage.addEventListener("pointerdown", function (ev) {
      if (ev.button > 0) return;
      if (ev.pointerType === "touch") down[ev.pointerId] = 1;
      if (fingers() > 1) { t0 = null; drag = false; who = null; return; }
      if (drag) return;
      who = ev.pointerId;
      if (ev.pointerType === "touch") { t0 = { x: ev.clientX, y: ev.clientY, id: ev.pointerId }; return; }
      drag = true;
      fig.classList.add("used");
      try { stage.setPointerCapture(ev.pointerId); } catch (e) {}
      set(fromX(ev.clientX), true);
    });
    stage.addEventListener("pointermove", function (ev) {
      if (t0 && ev.pointerId === t0.id && !drag) {
        var dx = Math.abs(ev.clientX - t0.x), dy = Math.abs(ev.clientY - t0.y);
        if (dy > 10 && dy > dx) { t0 = null; return; }
        if (dx > 10 && dx > dy) { drag = true; fig.classList.add("used"); try { stage.setPointerCapture(ev.pointerId); } catch (e) {} }
      }
      if (drag && ev.pointerId === who) set(fromX(ev.clientX), false);
    });
    stage.addEventListener("pointerup", function (ev) {
      if (t0 && !drag && ev.pointerId === t0.id) { fig.classList.add("used"); set(fromX(ev.clientX), true); }
      if (t0 && ev.pointerId === t0.id) t0 = null;
    });
    stage.addEventListener("pointercancel", function (ev) { if (t0 && ev.pointerId === t0.id) t0 = null; });
    function end(ev) { if (ev.pointerId === who) { drag = false; who = null; } }
    stage.addEventListener("pointerup", end);
    stage.addEventListener("pointercancel", end);
    stage.addEventListener("lostpointercapture", end);
    range.addEventListener("input", function () { fig.classList.add("used"); set(+range.value, false); });
    range.addEventListener("keydown", function (ev) {
      var k = ev.key, step = { ArrowLeft: -5, ArrowDown: -5, ArrowRight: 5, ArrowUp: 5, PageDown: -25, PageUp: 25 }[k];
      if (step != null) set(pos + step, true);
      else if (k === "Home") set(0, true);
      else if (k === "End") set(100, true);
      else return;
      ev.preventDefault();
      fig.classList.add("used");
    });
    [].forEach.call(fig.querySelectorAll("[data-thn-go]"), function (b) {
      b.addEventListener("click", function () { fig.classList.add("used"); set(+b.getAttribute("data-thn-go"), true); });
    });
    set(50, false);
    // a small nudge the first time the pair comes into view, so people see that it moves
    if (!still && "IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (en) {
          if (!en.isIntersecting) return;
          io.disconnect();
          setTimeout(function () { if (!fig.classList.contains("used")) set(62, true); }, 500);
          setTimeout(function () { if (!fig.classList.contains("used")) set(50, true); }, 1300);
        });
      }, { threshold: 0.6 });
      io.observe(stage);
    }
    // the Welsh / English switch changes the words read out
    new MutationObserver(function () { range.setAttribute("aria-valuetext", words(pos)); }).observe(d, { attributes: true, attributeFilter: ["class"] });
  }
  [].forEach.call(document.querySelectorAll(".thn"), setup);

  // the gallery page: filter chips
  var chips = [].slice.call(document.querySelectorAll(".thn-chip"));
  var cards = [].slice.call(document.querySelectorAll(".thn-card"));
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var cat = c.getAttribute("data-cat");
      chips.forEach(function (x) { var on = x === c; x.classList.toggle("on", on); x.setAttribute("aria-pressed", on); });
      cards.forEach(function (k) { k.hidden = cat !== "all" && k.getAttribute("data-cat") !== cat; });
    });
  });
})();
