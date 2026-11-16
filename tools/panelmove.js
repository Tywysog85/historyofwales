/* The stop text box in the 3D tours (Ifan: "make the text box able to be moved over so the person viewing can see more.
   put a Hide button"). The box can be dragged by its handle (or by its "Stop 2 of 11" line) anywhere inside the picture,
   with a mouse or a finger, and it stays where it is put as you go from stop to stop. The Hide button and the small
   "Show text" tab are wired up in each engine (court3d.src.js, llys3d.src.js); this file only moves the box.

   dragPanel(panel, handles, host) */
export function dragPanel(panel, handles, host) {
  let st = null;
  const place = (l, t) => {
    const hr = host.getBoundingClientRect(), pw = panel.offsetWidth, ph = panel.offsetHeight;
    l = Math.max(4, Math.min(hr.width - pw - 4, l));
    t = Math.max(4, Math.min(hr.height - Math.min(ph, 64) - 4, t));   // it may slide down until only its top shows
    Object.assign(panel.style, { left: l + "px", top: t + "px", right: "auto", bottom: "auto" });
  };
  handles.forEach((h) => {
    if (!h) return;
    h.addEventListener("pointerdown", (e) => {
      if (e.button > 0) return;
      const pr = panel.getBoundingClientRect();
      st = { dx: e.clientX - pr.left, dy: e.clientY - pr.top, h };
      h.setPointerCapture(e.pointerId); panel.classList.add("dragging"); e.preventDefault(); e.stopPropagation();
    });
    h.addEventListener("pointermove", (e) => { if (!st || st.h !== h) return; const hr = host.getBoundingClientRect(); place(e.clientX - st.dx - hr.left, e.clientY - st.dy - hr.top); });
    const end = () => { st = null; panel.classList.remove("dragging"); };
    h.addEventListener("pointerup", end); h.addEventListener("pointercancel", end);
  });
  addEventListener("resize", () => { if (panel.style.left) place(parseFloat(panel.style.left), parseFloat(panel.style.top)); });
}

/* When the box is hidden, its small "Show text" tab sits where the box was (Ifan: "have the Show text box over to the
   right"): by default the CSS puts it in the box's own right-hand corner; if the box has been dragged, the tab takes
   the box's top right corner. Call this before the box is hidden, while it still has a size. */
export function tabWhereBox(panel, tab, host) {
  tab.removeAttribute("style");
  if (!panel.style.left || !panel.offsetWidth) return;
  const hr = host.getBoundingClientRect(), pr = panel.getBoundingClientRect();
  Object.assign(tab.style, { right: Math.max(4, hr.right - pr.right) + "px", top: Math.max(4, pr.top - hr.top) + "px", left: "auto", bottom: "auto", transform: "none" });
}
