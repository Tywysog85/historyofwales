// Faster repeat visits, and the site still opens offline.
// - Pages (HTML) are fetched fresh when online and served from the cache when offline; a page never visited gets a short
//   "not saved for offline reading" page in its own language (with a retry button and the saved pages) (only "/" and "/cy/" are kept ahead: "/index.html" answers with a redirect).
// - Files with a version in their address (site.js?v=…, hero3d.js?v=7) never change under that address,
//   so they come straight from the cache once fetched (cache first).
// - Pictures, fonts and the 3D files come from the cache at once and are checked in the background,
//   so a picture that is replaced under the same name shows from the next visit (stale while revalidate).
// - Sound files are left alone: browsers ask for them in pieces, which a cache cannot answer.
const PAGES = "history-of-wales-v9";
const FILES = "history-of-wales-files-1";
const MAX_PAGES = 300; // pages kept for reading offline
const MAX_FILES = 600; // oldest files are dropped past this, so the cache never grows without end
const ASSET = /\.(?:webp|jpe?g|png|gif|svg|ico|glb|gz|woff2?|css|js|webmanifest)$/i;

self.addEventListener("install", (e) => { self.skipWaiting(); e.waitUntil(caches.open(PAGES).then((c) => c.addAll(["./", "./cy/"]))); });
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== PAGES && k !== FILES).map((k) => caches.delete(k)))));
  self.clients.claim();
});

let puts = 0;
// keep() and keepPage() hand back their promise, and the fetch event waits on it (event.waitUntil), so the worker is not
// stopped before the copy is stored (site check 27 Nov 2026)
function keep(req, res) {
  if (!res || !res.ok || res.type !== "basic" || res.status !== 200) return Promise.resolve();
  const copy = res.clone();
  return caches.open(FILES).then((c) => c.put(req, copy).then(() => {
    if (++puts % 25) return;
    return c.keys().then((ks) => Promise.all(ks.slice(0, Math.max(0, ks.length - MAX_FILES)).map((k) => c.delete(k))));
  })).catch(() => {}); // storage full or refused: the file still shows, it just isn't kept
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || req.headers.has("range")) return;
  const url = new URL(req.url);
  if (url.origin !== location.origin) return;
  if (/\.(?:m4a|mp3|ogg|opus|wav)$/i.test(url.pathname)) return; // long reads read aloud and word sounds: too big to keep, and asked for in pieces
  const versioned = url.searchParams.has("v");
  if (versioned || ASSET.test(url.pathname)) {
    // Look in the cache before touching the network: a versioned file found there is used as it is, with no request at all.
    const get = () => fetch(req).then((res) => { e.waitUntil(keep(req, res)); return res; });
    e.respondWith(caches.open(FILES).then((c) => c.match(req)).then((hit) => {
      if (!hit) return get();
      if (!versioned) e.waitUntil(fetch(req).then((res) => keep(req, res)).catch(() => {})); // refresh in the background
      return hit;
    }));
    return;
  }
  const isPage = req.mode === "navigate" || (req.headers.get("accept") || "").includes("text/html");
  e.respondWith(fetch(req).then((res) => {
    if (res.ok && res.type === "basic") e.waitUntil(keepPage(req, res));
    return res;
  }).catch(() => caches.match(req).then((r) => {
    if (r) return r;
    // offline: only a page gets a home page instead (Welsh pages the Welsh home); data (search, JSON) fails plainly,
    // so the feature that asked can say it is offline rather than choke on HTML (outside review, 20 Nov 2026)
    if (isPage) return offlinePage(url.pathname.startsWith("/cy/"));
    return Response.error();
  })));
});

// A page that was never saved: say so plainly, in the page's language, with a retry button and the pages that are
// saved, instead of quietly showing the home page (outside review, 20 Nov 2026)
function offlinePage(cy) {
  return caches.open(PAGES).then((c) => c.keys()).then((ks) => {
    const esc = (t) => t.replace(/[&<>"]/g, (ch) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[ch]);
    const saved = ks.map((k) => new URL(k.url).pathname).filter((p) => !/\.(?:json|js|txt|xml)$/i.test(p) && p.startsWith(cy ? "/cy/" : "/") && (cy || !p.startsWith("/cy/")))
      .slice(-40).reverse().map((p) => `<li><a href="${esc(p)}">${esc(decodeURIComponent(p))}</a></li>`).join("");
    const T = cy
      ? { t: "Dydy’r dudalen hon ddim wedi’i chadw i’w darllen all-lein", p: "Rydych chi all-lein, a dydych chi ddim wedi agor y dudalen hon o’r blaen ar y ddyfais hon, felly dydy hi ddim wedi’i chadw. Mae’r tudalennau rydych wedi’u darllen o’r blaen yn dal i agor. Mae angen cysylltiad o hyd ar gyfer y sain, y fideos, y mapiau 3D a’r chwilio.", r: "Rhoi cynnig arall arni", h: "Yr hafan", s: "Tudalennau sydd wedi’u cadw", l: "cy", home: "/cy/" }
      : { t: "This page hasn’t been saved for offline reading", p: "You are offline, and this page has not been opened on this device before, so it was not saved. Pages you have read before still open. Audio, videos, the 3D tours and search still need a connection.", r: "Try again", h: "Home page", s: "Saved pages", l: "en", home: "/" };
    const html = `<!doctype html><html lang="${T.l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${T.t}</title>
<style>body{font:17px/1.6 system-ui,sans-serif;max-width:40rem;margin:0 auto;padding:2rem 1rem;background:#fbf8f2;color:#1d1b18}h1{font-size:1.5rem;line-height:1.25}button,.b{display:inline-block;min-height:44px;padding:.6rem 1.2rem;margin:.3rem .5rem .3rem 0;border-radius:999px;border:2px solid #c8102e;font:inherit;cursor:pointer;text-decoration:none}button{background:#c8102e;color:#fff}.b{color:#c8102e;background:#fff}a{color:#a30d25}li{margin:.3rem 0}</style></head>
<body><main><h1>${T.t}</h1><p>${T.p}</p><p><button type="button" onclick="location.reload()">${T.r}</button><a class="b" href="${T.home}">${T.h}</a></p>${saved ? `<h2>${T.s}</h2><ul>${saved}</ul>` : ""}</main></body></html>`;
    return new Response(html, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
  });
}

// the page cache (pages and data) has a limit too: past MAX_PAGES the oldest go (the two home pages are always kept)
let pagePuts = 0;
function keepPage(req, res) {
  const copy = res.clone();
  return caches.open(PAGES).then((c) => c.put(req, copy).then(() => {
    if (++pagePuts % 20) return;
    return c.keys().then((ks) => {
      const old = ks.filter((k) => { const p = new URL(k.url).pathname; return p !== "/" && p !== "/cy/"; });
      return Promise.all(old.slice(0, Math.max(0, old.length - MAX_PAGES)).map((k) => c.delete(k)));
    });
  })).catch(() => {}); // storage full or refused: the page still shows, it just isn't kept
}
