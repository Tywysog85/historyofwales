/* The spoken long reads and pages of historyofwales.cymru (src/listen.py), sent on from the repository's releases.

   GET /listen/<release>/<file>.m4a[?dl=1]

   The sound files are kept on GitHub releases, not in the website (GitHub Pages holds 1 GB at most). GitHub sends
   them as application/octet-stream from a short-lived address, which some phones (Safari) will not play. This sends
   the same bytes as audio/mp4, passes on the reader's Range (so they can jump about without downloading the whole
   file), and lets browsers keep them for a week (the address carries ?v=<hash of the words>, so a remade file gets a
   new address). ?dl=1 asks for it as a file to save. Nothing about the listener is kept. */
const RELEASES = "https://github.com/Tywysog85/historyofwales/releases/download/";
const NAME = /^\/listen\/(listen(?:-[a-z0-9]+)*)\/([a-z0-9][a-z0-9-]*-(?:en|cy)\.m4a)$/;

export async function listen(req, url) {
  const m = url.pathname.match(NAME);
  const open = { "Access-Control-Allow-Origin": "*" };
  if (!m) return new Response("Not found", { status: 404, headers: open });
  if (req.method !== "GET" && req.method !== "HEAD") return new Response(null, { status: 405, headers: { ...open, Allow: "GET, HEAD" } });
  const range = req.headers.get("Range");
  let r = await fetch(RELEASES + m[1] + "/" + m[2], { method: req.method, redirect: "manual" });
  for (let i = 0; i < 3 && r.status >= 300 && r.status < 400 && r.headers.get("Location"); i++) {
    r = await fetch(r.headers.get("Location"), { method: req.method, redirect: "manual", headers: range ? { Range: range } : {} });
  }
  if (r.status !== 200 && r.status !== 206) return new Response("Not found", { status: 404, headers: open });
  const h = new Headers(open);
  for (const k of ["Content-Length", "Content-Range", "ETag", "Last-Modified"]) if (r.headers.get(k)) h.set(k, r.headers.get(k));
  h.set("Content-Type", "audio/mp4");
  h.set("Accept-Ranges", "bytes");
  h.set("Cache-Control", "public, max-age=604800");
  if (url.searchParams.get("dl")) h.set("Content-Disposition", `attachment; filename="${m[2]}"`);
  return new Response(req.method === "HEAD" ? null : r.body, { status: r.status, headers: h });
}
