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
// Big files (the 3D models: recon/<id>/model-data.N.txt, about 20 MB each; .glb, .gz, .bin) are counted by size, not by number
// (site review, 4 Dec 2026, item 22): they go in a cache of their own that keeps at most BIG_BUDGET bytes, oldest dropped first,
// never one file over BIG_ONE, and nothing new at all once the browser says the site's storage is over half full.
const BIG = "history-of-wales-big-1";
const BIG_BUDGET = 250e6; // about three of Ifan's 3D models
const BIG_ONE = 60e6;
const BIG_MIN = 2e6; // any file this size or larger counts as big, whatever its name
const BIG_NAME = /(?:\/recon\/[^/]+\/[a-z-]+-data\.\d+\.txt|\.glb|\.gz|\.bin)$/i;
// The photos live on a site of their own (tools/split_photos.py), so pages read earlier lost them offline once the browser had
// cleared its own copies (Ifan, 23 Dec 2026, item 22). Only this one address, only pictures, in a cache of their own.
const PHOTOS = "history-of-wales-photos-1";
const PHOTOS_AT = "https://historyofwales-photos.pages.dev";
const MAX_PHOTOS = 400;
const ASSET = /\.(?:webp|jpe?g|png|gif|svg|ico|glb|gz|woff2?|css|js|webmanifest)$/i;

self.addEventListener("install", (e) => { self.skipWaiting(); e.waitUntil(caches.open(PAGES).then((c) => c.addAll(["./", "./cy/"]))); });
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k !== PAGES && k !== FILES && k !== BIG && k !== PHOTOS).map((k) => caches.delete(k))))
    // big files kept under the older rule (counted by number) leave the ordinary cache; the next visit keeps them by size
    .then(() => caches.open(FILES)).then((c) => c.keys().then((ks) => Promise.all(ks.filter((k) => BIG_NAME.test(new URL(k.url).pathname)).map((k) => c.delete(k))))));
  self.clients.claim();
});

// A big file: measured, stored with its size beside it (x-hw-size), then the oldest go until the total is under BIG_BUDGET.
function keepBig(req, res) {
  if (+res.headers.get("content-length") > BIG_ONE) return Promise.resolve();
  const copy = res.clone();
  const room = navigator.storage && navigator.storage.estimate ? navigator.storage.estimate().then((q) => !q.quota || q.usage < q.quota / 2) : Promise.resolve(true);
  return room.then((ok) => ok && copy.blob().then((b) => {
    if (b.size > BIG_ONE) return;
    const h = new Headers(copy.headers); h.set("x-hw-size", String(b.size));
    return caches.open(BIG).then((c) => c.put(req, new Response(b, { status: 200, headers: h })).then(() => c.keys()).then((ks) =>
      Promise.all(ks.map((k) => c.match(k).then((r) => [k, r ? +r.headers.get("x-hw-size") || 0 : 0]))).then((rows) => {
        let total = rows.reduce((t, r) => t + r[1], 0);
        const drop = [];
        for (const r of rows) { if (total <= BIG_BUDGET) break; total -= r[1]; drop.push(c.delete(r[0])); }
        return Promise.all(drop);
      })));
  })).catch(() => {}); // storage full or refused: the file still shows, it just isn't kept
}
function isBig(url, res) { return BIG_NAME.test(url.pathname) || +((res && res.headers.get("content-length")) || 0) >= BIG_MIN; }

let puts = 0;
// keep() and keepPage() hand back their promise, and the fetch event waits on it (event.waitUntil), so the worker is not
// stopped before the copy is stored (site check 27 Nov 2026)
function keep(req, res) {
  if (!res || !res.ok || res.type !== "basic" || res.status !== 200) return Promise.resolve();
  const copy = res.clone();
  return caches.open(FILES).then((c) => c.put(req, copy).then(() => {
    if (puts++ % 25) return;   // the first copy after the worker (re)starts checks the size too, then every 25th (review list 5, no. 89)
    return c.keys().then((ks) => Promise.all(ks.slice(0, Math.max(0, ks.length - MAX_FILES)).map((k) => c.delete(k))));
  })).catch(() => {}); // storage full or refused: the file still shows, it just isn't kept
}

// A photo: the kept copy if there is one (a replaced photo gets a new name, so a kept one is never out of date), or else fetched
// openly (cors), so the answer can be read and checked to be a picture before it is kept. If that way fails, the browser's own way.
let photoPuts = 0;
function keepPhoto(url, res) {
  if (!res.ok || res.status !== 200 || res.type !== "cors" || !/^image\//i.test(res.headers.get("content-type") || "") || +(res.headers.get("content-length") || 0) >= BIG_MIN) return Promise.resolve();
  const copy = res.clone();
  return caches.open(PHOTOS).then((c) => c.put(url, copy).then(() => {
    if (photoPuts++ % 25) return;
    return c.keys().then((ks) => Promise.all(ks.slice(0, Math.max(0, ks.length - MAX_PHOTOS)).map((k) => c.delete(k))));
  })).catch(() => {}); // storage full or refused: the photo still shows, it just isn't kept
}
function photo(e, req) {
  return caches.open(PHOTOS).then((c) => c.match(req.url)).catch(() => undefined).then((hit) => hit ||
    fetch(req.url, { mode: "cors", credentials: "omit", signal: req.signal }).then((res) => { e.waitUntil(keepPhoto(req.url, res)); return res; }).catch((er) => {
      if (req.signal && req.signal.aborted) throw er;
      return fetch(req);
    }));
}

// The search descriptions (search-text.json?v=<release>): kept only when the file really is that release, and a "Try again"
// (asked for with cache: reload) always goes to the site, so a wrong copy can't stay (Ifan, 23 Dec 2026, item 21).
const SEARCH_TEXT = /\/search-text\.json$/;
const sameRelease = (url, res) => res.clone().json().then((j) => !!j && Array.isArray(j.b) && j.v === url.searchParams.get("v")).catch(() => false);
function searchText(e, req, url) {
  const kept = () => caches.open(FILES).then((c) => c.match(req)).then((h) => h || caches.open(BIG).then((c) => c.match(req)));
  const good = (h) => h ? sameRelease(url, h).then((ok) => ok ? h : undefined) : undefined;
  const get = () => fetch(req).then((res) => {
    if (res.ok && res.type === "basic") {
      const copy = res.clone();
      e.waitUntil(sameRelease(url, copy).then((ok) => ok ? (isBig(url, copy) ? keepBig(req, copy) : keep(req, copy)) : undefined));
    }
    return res;
  });
  if (req.cache === "reload" || req.cache === "no-cache" || req.cache === "no-store") return get().catch((er) => kept().then(good).then((h) => { if (h) return h; throw er; }));
  return kept().then(good).then((h) => h || get());
}

self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET" || req.headers.has("range")) return;
  const url = new URL(req.url);
  if (url.origin === PHOTOS_AT && url.pathname.startsWith("/photos/") && req.destination === "image") { e.respondWith(photo(e, req)); return; }
  if (url.origin !== location.origin) return;
  if (/\.(?:m4a|mp3|ogg|opus|wav)$/i.test(url.pathname)) return; // long reads read aloud and word sounds: too big to keep, and asked for in pieces
  if (SEARCH_TEXT.test(url.pathname) && url.searchParams.has("v")) { e.respondWith(searchText(e, req, url)); return; }
  const versioned = url.searchParams.has("v");
  if (versioned || ASSET.test(url.pathname)) {
    // Look in the cache before touching the network: a versioned file found there is used as it is, with no request at all.
    const store = (res) => res && res.ok && res.type === "basic" && res.status === 200 && isBig(url, res) ? keepBig(req, res) : keep(req, res); // only ever run inside e.waitUntil (below)
    const get = () => fetch(req).then((res) => { e.waitUntil(store(res)); return res; });
    const inBig = () => caches.open(BIG).then((c) => c.match(req));
    const look = BIG_NAME.test(url.pathname) ? inBig() : caches.open(FILES).then((c) => c.match(req)).then((h) => h || inBig());
    e.respondWith(look.then((hit) => {
      if (!hit) return get();
      if (!versioned) e.waitUntil(fetch(req).then(store).catch(() => {})); // refresh in the background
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
    // the address as it was saved, with its ?filters, so a saved filtered list (/en/browse?kind=people) opens its own copy (outside review, Ifan 22 Dec 2026)
    const all = ks.map((k) => { const u = new URL(k.url); return { k: k, p: u.pathname, a: u.pathname + u.search }; })
      .filter((x) => !/\.(?:json|js|txt|xml)$/i.test(x.p) && x.p.startsWith(cy ? "/cy/" : "/") && (cy || !x.p.startsWith("/cy/"))).reverse();
    // the newest 40 are named by their page titles, read from the saved copies; the rest are listed underneath (review list 7, no. 157)
    const name = (x) => caches.match(x.k).then((r) => r ? r.text() : "").then((h) => { const m = /<title>([^<]*)<\/title>/i.exec(h); return m ? m[1].replace(/ · (History of Wales|Hanes Cymru)$/, "").replace(/&amp;/g, "&").replace(/&#39;|&rsquo;/g, "’") : ""; }).catch(() => "");
    return Promise.all(all.slice(0, 40).map(name)).then((titles) => {
    const li = (x, t) => `<li><a href="${esc(x.a)}">${esc(t || decodeURIComponent(x.a))}</a></li>`;
    const rest = all.slice(40);
    const saved = all.slice(0, 40).map((x, i) => li(x, titles[i])).join("") ;
    const T = cy
      ? { t: "Dydy’r dudalen hon ddim ar gael all-lein", p: "Rydych chi all-lein, a does dim copi o’r dudalen hon ar y ddyfais hon ar hyn o bryd: naill ai dydy hi ddim wedi’i hagor yma o’r blaen, neu fe’i clirwyd i wneud lle i dudalennau mwy diweddar. Mae’r tudalennau sydd wedi’u cadw isod yn dal i agor. Mae angen cysylltiad o hyd ar gyfer y fideos, y teithiau 3D a’r chwilio.", m: "Rhagor o dudalennau wedi’u cadw", r: "Rhoi cynnig arall arni", h: "Yr hafan", s: "Tudalennau sydd wedi’u cadw", l: "cy", home: "/cy/" }
      : { t: "This page isn’t available offline", p: "You are offline, and there is no copy of this page on this device just now: either it hasn’t been opened here before, or it was cleared to make room for more recent pages. The saved pages below still open. Videos, the 3D tours and search still need a connection.", m: "More saved pages", r: "Try again", h: "Home page", s: "Saved pages", l: "en", home: "/" };
    const html = `<!doctype html><html lang="${T.l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${T.t}</title>
<style>body{font:17px/1.6 system-ui,sans-serif;max-width:40rem;margin:0 auto;padding:2rem 1rem;background:#fbf8f2;color:#1d1b18}h1{font-size:1.5rem;line-height:1.25}button,.b{display:inline-block;min-height:44px;padding:.6rem 1.2rem;margin:.3rem .5rem .3rem 0;border-radius:999px;border:2px solid #c8102e;font:inherit;cursor:pointer;text-decoration:none}button{background:#c8102e;color:#fff}.b{color:#c8102e;background:#fff}a{color:#a30d25}li{margin:.3rem 0}</style></head>
<body><main><h1>${T.t}</h1><p>${T.p}</p><p><button type="button" onclick="location.reload()">${T.r}</button><a class="b" href="${T.home}">${T.h}</a></p>${saved ? `<h2>${T.s}</h2><ul>${saved}</ul>` : ""}${rest.length ? `<details><summary>${T.m} (${rest.length})</summary><ul>${rest.map((x) => li(x, "")).join("")}</ul></details>` : ""}</main></body></html>`;
    return new Response(html, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } });
    });
  });
}

// the page cache (pages and data) has a limit too: past MAX_PAGES the oldest go (the two home pages are always kept)
let pagePuts = 0;
function keepPage(req, res) {
  // damaged search titles never take the place of the good copy kept from an earlier visit (item 20)
  if (/\/search-core\.json$/.test(new URL(req.url).pathname)) {
    const copy = res.clone();   // taken now: the page reads the answer itself straight after
    return res.clone().json().then((j) => { if (j && typeof j.v === "string" && Array.isArray(j.r) && j.r.length) return putPage(req, copy); }).catch(() => {});
  }
  return putPage(req, res);
}
function putPage(req, res) {
  const copy = res.clone();
  return caches.open(PAGES).then((c) => c.put(req, copy).then(() => {
    if (pagePuts++ % 20) return;   // no. 89: checked straight after a restart, then every 20th
    return c.keys().then((ks) => {
      const old = ks.filter((k) => { const p = new URL(k.url).pathname; return p !== "/" && p !== "/cy/"; });
      return Promise.all(old.slice(0, Math.max(0, old.length - MAX_PAGES)).map((k) => c.delete(k)));
    });
  })).catch(() => {}); // storage full or refused: the page still shows, it just isn't kept
}
