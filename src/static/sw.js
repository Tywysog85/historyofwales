// Faster repeat visits, and the site still opens offline.
// - Pages (HTML) are fetched fresh when online and served from the cache when offline; a page never visited falls back to
//   the home page in its own language (only "/" and "/cy/" are kept ahead: "/index.html" answers with a redirect).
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
function keep(req, res) {
  if (!res || !res.ok || res.type !== "basic" || res.status !== 200) return;
  const copy = res.clone();
  caches.open(FILES).then((c) => c.put(req, copy).then(() => {
    if (++puts % 25) return;
    c.keys().then((ks) => { for (let i = 0; i < ks.length - MAX_FILES; i++) c.delete(ks[i]); });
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
    const get = () => fetch(req).then((res) => { keep(req, res); return res; });
    e.respondWith(caches.open(FILES).then((c) => c.match(req)).then((hit) => {
      if (!hit) return get();
      if (!versioned) e.waitUntil(get().catch(() => {})); // refresh in the background
      return hit;
    }));
    return;
  }
  const isPage = req.mode === "navigate" || (req.headers.get("accept") || "").includes("text/html");
  e.respondWith(fetch(req).then((res) => {
    if (res.ok && res.type === "basic") keepPage(req, res);
    return res;
  }).catch(() => caches.match(req).then((r) => {
    if (r) return r;
    // offline: only a page gets a home page instead (Welsh pages the Welsh home); data (search, JSON) fails plainly,
    // so the feature that asked can say it is offline rather than choke on HTML (outside review, 20 Nov 2026)
    if (isPage) return caches.match(url.pathname.startsWith("/cy/") ? "./cy/" : "./");
    return Response.error();
  })));
});

// the page cache (pages and data) has a limit too: past MAX_PAGES the oldest go (the two home pages are always kept)
let pagePuts = 0;
function keepPage(req, res) {
  const copy = res.clone();
  caches.open(PAGES).then((c) => c.put(req, copy).then(() => {
    if (++pagePuts % 20) return;
    return c.keys().then((ks) => {
      const old = ks.filter((k) => { const p = new URL(k.url).pathname; return p !== "/" && p !== "/cy/"; });
      for (let i = 0; i < old.length - MAX_PAGES; i++) c.delete(old[i]);
    });
  })).catch(() => {}); // storage full or refused: the page still shows, it just isn't kept
}
