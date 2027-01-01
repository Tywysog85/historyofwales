/* The forum for historyofwales.cymru (forum.html), on the same free Cloudflare Worker as the quiz leaderboard.

   Every message waits until Ifan has read it: nothing a visitor writes shows on the site until he presses Approve on the
   moderation page. Visitors give a name they choose and their message, nothing else; no emails, no accounts.

   GET  /forum/list?cat=…             the topics on the forum (newest activity first), with how many replies each has
   GET  /forum/topic?id=…             one topic and its replies
   POST /forum/post {cat, title, name, body, topic, lang, hp}   a new topic (no topic) or a reply (topic = its id); it waits
   GET  /forum/count                  how many messages wait, are on the forum and were taken off, and when the newest came;
                                      numbers only, never a name or a word, so the daily check needs no key
   GET  /forum/admin?key=…            the moderation page (Ifan's private address; the key is the FORUM_KEY secret)
   POST /forum/admin {key, id, act}   act "ok" puts a message on the forum, "gone" takes it off (or turns it down)

   The connection's address is used only scrambled with the date, to stop one machine sending dozens of messages; it is
   kept in memory, never stored. */
import { DurableObject } from "cloudflare:workers";

export const CATS = {
  ask: ["Ask a History Question", "Gofyn Cwestiwn Hanes"],
  family: ["Family and Local History", "Hanes Teulu a Hanes Lleol"],
  places: ["Places to Visit", "Lleoedd i Ymweld â Nhw"],
  cymraeg: ["Learning Cymraeg", "Dysgu Cymraeg"],
  site: ["Ideas for the Site", "Syniadau i’r Wefan"],
};
const MAX = { title: 120, name: 24, body: 4000 };

export class Forum extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS p (id INTEGER PRIMARY KEY AUTOINCREMENT, topic INTEGER NOT NULL DEFAULT 0,
      cat TEXT NOT NULL, title TEXT NOT NULL DEFAULT '', name TEXT NOT NULL, body TEXT NOT NULL, lang TEXT NOT NULL DEFAULT 'en',
      at INTEGER NOT NULL, status TEXT NOT NULL DEFAULT 'wait')`);
    this.recent = new Map();
  }

  list(cat) {
    const where = cat ? "AND t.cat = ?" : "";
    const args = cat ? [cat] : [];
    return this.sql.exec(`SELECT t.id, t.cat, t.title, t.name, t.at, t.lang,
        (SELECT COUNT(*) FROM p r WHERE r.topic = t.id AND r.status = 'ok') AS replies,
        COALESCE((SELECT MAX(r.at) FROM p r WHERE r.topic = t.id AND r.status = 'ok'), t.at) AS last
      FROM p t WHERE t.topic = 0 AND t.status = 'ok' ${where} ORDER BY last DESC LIMIT 100`, ...args).toArray();
  }

  topic(id) {
    const t = this.sql.exec("SELECT id, cat, title, name, body, at, lang FROM p WHERE id = ? AND topic = 0 AND status = 'ok'", id).toArray()[0];
    if (!t) return null;
    t.replies = this.sql.exec("SELECT id, name, body, at, lang FROM p WHERE topic = ? AND status = 'ok' ORDER BY at", id).toArray();
    return t;
  }

  count() {
    const n = { wait: 0, ok: 0, gone: 0 };
    for (const r of this.sql.exec("SELECT status, COUNT(*) AS n FROM p GROUP BY status").toArray()) n[r.status] = r.n;
    return { ...n, newest: this.sql.exec("SELECT MAX(at) AS at FROM p").one().at || null };
  }

  add(m, conn) {
    const now = Date.now();
    const seen = (this.recent.get(conn) || []).filter((t) => now - t < 3600e3);
    if (seen.length >= 8) return { error: "busy" };
    seen.push(now); this.recent.set(conn, seen);
    if (this.recent.size > 5000) this.recent.clear();
    if (this.sql.exec("SELECT COUNT(*) AS n FROM p WHERE status = 'wait'").one().n >= 500) return { error: "busy" };
    if (m.topic && !this.sql.exec("SELECT id FROM p WHERE id = ? AND topic = 0 AND status = 'ok'", m.topic).toArray()[0]) return { error: "bad" };
    this.sql.exec("INSERT INTO p (topic, cat, title, name, body, lang, at) VALUES (?, ?, ?, ?, ?, ?, ?)",
      m.topic || 0, m.cat, m.title, m.name, m.body, m.lang, now);
    return { ok: true, waiting: true };
  }

  /* what waits, and what is on the forum: 40 at a time, newest first, older ones by page (before = the id to start under) or by
     words in the message, its title or the name (item 28, 23 Dec 2026) */
  queue(q = "", before = 0) {
    const like = "%" + q.replace(/[\\%_]/g, (c) => "\\" + c) + "%";
    const wait = this.sql.exec(`SELECT p.id, p.topic, p.cat, p.title, p.name, p.body, p.at, t.title AS on_title FROM p
      LEFT JOIN p t ON t.id = p.topic WHERE p.status = 'wait' ORDER BY p.at`).toArray();
    const live = this.sql.exec(`SELECT p.id, p.topic, p.cat, p.title, p.name, p.body, p.at, t.title AS on_title FROM p
      LEFT JOIN p t ON t.id = p.topic WHERE p.status = 'ok' AND (? = 0 OR p.id < ?)
      AND (? = '' OR p.body LIKE ? ESCAPE '\\' OR p.title LIKE ? ESCAPE '\\' OR p.name LIKE ? ESCAPE '\\') ORDER BY p.id DESC LIMIT 41`,
      before, before, q, like, like, like).toArray();
    const more = live.length > 40;
    if (more) live.pop();
    return { wait, live, more, q, before, total: this.sql.exec("SELECT COUNT(*) AS n FROM p WHERE status = 'ok'").one().n };
  }

  act(id, act) {
    if (!["ok", "gone"].includes(act)) return { error: "bad" };
    if (!(id > 0) || !this.sql.exec("SELECT id FROM p WHERE id = ?", id).toArray()[0]) return { error: "missing" };
    this.sql.exec("UPDATE p SET status = ? WHERE id = ?", act, id);
    if (act === "gone") this.sql.exec("UPDATE p SET status = 'gone' WHERE topic = ?", id);   // a topic taken off takes its replies
    const now = this.sql.exec("SELECT status FROM p WHERE id = ?", id).toArray()[0];   // said to be done only once it is
    if (!now || now.status !== act) return { error: "failed" };
    return { ok: true };
  }
}

function same(a, b) {   // compares the key without giving away how much of it was right
  if (typeof a !== "string" || typeof b !== "string" || !b) return false;
  let d = a.length ^ b.length;
  for (let i = 0; i < Math.max(a.length, b.length); i++) d |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  return d === 0;
}

const tidy = (s, n) => String(s || "").replace(/\r\n?/g, "\n").replace(/[\u0000-\u0008\u000b-\u001f\u007f]/g, "").replace(/\n{3,}/g, "\n\n").trim().slice(0, n);
const esc = (s) => String(s == null ? "" : s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

export async function forum(req, env, url, h) {
  const { json, nickOk, rude, hashed } = h;
  const stub = env.FORUM.get(env.FORUM.idFromName("forum"));
  const p = url.pathname;

  if (p === "/forum/list" && req.method === "GET") {
    const cat = url.searchParams.get("cat") || "";
    if (cat && !CATS[cat]) return json(req, { error: "bad" }, 400);
    return json(req, { topics: await stub.list(cat) }, 200, { "Cache-Control": "public, max-age=30" });
  }
  if (p === "/forum/count" && req.method === "GET") return json(req, await stub.count(), 200, { "Cache-Control": "no-store" });
  if (p === "/forum/topic" && req.method === "GET") {
    const id = parseInt(url.searchParams.get("id"), 10);
    const t = id > 0 ? await stub.topic(id) : null;
    return t ? json(req, t, 200, { "Cache-Control": "public, max-age=30" }) : json(req, { error: "not found" }, 404);
  }
  if (p === "/forum/post" && req.method === "POST") {
    let b;
    try { b = await req.json(); } catch (e) { return json(req, { error: "bad" }, 400); }
    if (b.hp) return json(req, { ok: true, waiting: true });   // the hidden box only a robot fills in
    const topic = parseInt(b.topic, 10) || 0;
    const m = { topic, cat: String(b.cat || ""), title: topic ? "" : tidy(b.title, MAX.title).replace(/\s+/g, " "),
      name: tidy(b.name, MAX.name).replace(/\s+/g, " "), body: tidy(b.body, MAX.body), lang: b.lang === "cy" ? "cy" : "en" };
    if (!topic && !CATS[m.cat]) return json(req, { error: "cat" }, 400);
    if (topic) m.cat = "";
    if (!nickOk(m.name)) return json(req, { error: "name" }, 400);
    if (!topic && (m.title.length < 4 || rude(m.title))) return json(req, { error: "title" }, 400);
    // the message itself is not word-filtered: Ifan reads every one before it goes up, and history needs hard words
    if (m.body.length < 2) return json(req, { error: "body" }, 400);
    if ((m.body.match(/https?:\/\//g) || []).length > 2) return json(req, { error: "links" }, 400);
    const conn = await hashed(req.headers.get("CF-Connecting-IP") || "");
    const r = await stub.add(m, conn);
    return json(req, r, r.error ? (r.error === "busy" ? 429 : 400) : 200, { "Cache-Control": "no-store" });
  }
  if (p === "/forum/admin" && req.method === "GET") {
    if (!same(url.searchParams.get("key") || "", env.FORUM_KEY)) return new Response("Not found", { status: 404 });
    const key = url.searchParams.get("key"), q = tidy(url.searchParams.get("q"), 80), before = parseInt(url.searchParams.get("before"), 10);
    const link = Object.assign((o) => "?" + new URLSearchParams({ key, ...o }), { key });
    return new Response(adminPage(await stub.queue(q, before > 0 ? before : 0), link), { headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store",
      "X-Robots-Tag": "noindex", "Referrer-Policy": "no-referrer" } });
  }
  if (p === "/forum/admin" && req.method === "POST") {
    let b;
    try { b = await req.json(); } catch (e) { return json(req, { error: "bad" }, 400); }
    if (!same(String(b.key || ""), env.FORUM_KEY)) return json(req, { error: "key" }, 403);
    return json(req, await stub.act(parseInt(b.id, 10), String(b.act)), 200, { "Cache-Control": "no-store" });
  }
  return json(req, { error: "not found" }, 404);
}

/* Ifan's moderation page: big buttons, plain words, works on a phone. */
function adminPage(q, link) {
  const when = (ms) => new Date(ms).toLocaleString("en-GB", { timeZone: "Europe/London", day: "numeric", month: "short", hour: "2-digit", minute: "2-digit" });
  const card = (m, live) => `<article id="m${m.id}"><p class="k">${esc(m.topic ? "Reply to: " + (m.on_title || "") : "New topic in " + (CATS[m.cat] || ["?"])[0])}</p>
    ${m.title ? `<h3>${esc(m.title)}</h3>` : ""}<p class="w">From <b>${esc(m.name)}</b>, ${when(m.at)}</p><div class="b">${esc(m.body).replace(/\n/g, "<br>")}</div>
    <p class="btns">${live ? "" : `<button class="ok" data-id="${m.id}" data-act="ok">✓ Approve: put it on the forum</button>`}
    <button class="no" data-id="${m.id}" data-act="gone">${live ? "Take it off the forum" : "✗ Turn it down"}</button></p></article>`;
  return `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex"><title>Forum messages to check</title><style>
body{font:17px/1.5 system-ui,sans-serif;margin:0;background:#f6f3ec;color:#1d1d1d}main{max-width:46rem;margin:0 auto;padding:1rem}
h1{font-size:1.6rem;margin:.5rem 0}h2{margin:2rem 0 .6rem;font-size:1.25rem}article{background:#fff;border:1px solid #ddd;border-left:6px solid #c8102e;border-radius:12px;padding:1rem;margin:0 0 1rem}
.k{margin:0;color:#666;font-size:.9rem}h3{margin:.3rem 0}.w{margin:.2rem 0 .6rem;color:#444}.b{white-space:normal;background:#faf8f3;border-radius:8px;padding:.7rem}
.btns{display:flex;flex-wrap:wrap;gap:.6rem;margin:.8rem 0 0}button{font:inherit;font-weight:700;min-height:48px;padding:.5rem 1.1rem;border-radius:999px;border:2px solid;cursor:pointer}
.ok{background:#1e7d32;border-color:#1e7d32;color:#fff}.no{background:#fff;border-color:#b3261e;color:#b3261e}.none{color:#555}form{display:flex;flex-wrap:wrap;gap:.6rem;margin:.8rem 0}input[type=search]{font:inherit;flex:1 1 14rem;min-height:48px;padding:.4rem .9rem;border:2px solid #767676;border-radius:999px;box-sizing:border-box}.go{background:#fff;border-color:#1d1d1d;color:#1d1d1d}.err{color:#b3261e;font-weight:700;flex-basis:100%;margin:0}.nav a{display:inline-block;padding:.7rem 0;margin-right:1.4rem;font-weight:700;color:#8a0f1f}.done{opacity:.45}
</style></head><body><main><h1>Forum messages to check</h1>
<p>${q.wait.length ? `<b>${q.wait.length}</b> waiting. Read each one, then press <b>Approve</b> to put it on the forum, or <b>Turn it down</b>.` : "Nothing is waiting. Every message has been checked."}</p>
${q.wait.map((m) => card(m, false)).join("")}
<h2 id="live">On the forum now (${q.total} in all)</h2><p class="none">If something here should not be on the forum, press "Take it off the forum".</p>
<form method="get" action="#live"><input type="hidden" name="key" value="${esc(link.key)}"><input type="search" name="q" value="${esc(q.q)}" aria-label="Find a message by its words or a name" placeholder="Words or a name"><button class="go">Find</button></form>
<p class="none">${q.q ? `Messages with "${esc(q.q)}"${q.before ? ", older ones" : ""}, newest first.` : q.before ? "Older messages, newest first." : "The newest messages."}</p>
${q.live.map((m) => card(m, true)).join("") || `<p class="none">${q.q ? "No message matches. Try fewer words." : "Nothing here."}</p>`}
<p class="nav">${q.more ? `<a href="${esc(link(Object.assign({ before: q.live[q.live.length - 1].id }, q.q ? { q: q.q } : {})))}#live">Older messages →</a>` : ""}${q.q || q.before ? `<a href="${esc(link({}))}#live">Back to the newest</a>` : ""}</p>
</main><script>
var key = new URLSearchParams(location.search).get("key");
document.addEventListener("click", function (ev) {
  var b = ev.target.closest("button[data-act]"); if (!b) return;
  b.disabled = true;
  fetch(location.pathname, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ key: key, id: b.dataset.id, act: b.dataset.act }) })
    .then(function (r) { return r.json(); }).catch(function () { return { error: "net" }; }).then(function (r) {
      var a = document.getElementById("m" + b.dataset.id), old = a.querySelector(".err"); if (old) old.remove();
      if (r.ok) { a.classList.add("done"); a.querySelector(".btns").textContent = b.dataset.act === "ok" ? "✓ Approved. It is on the forum now." : "✗ Taken off. Nobody can see it."; }
      else {
        var p = document.createElement("p"); p.className = "err"; p.setAttribute("role", "alert");
        p.textContent = r.error === "missing" ? "This message is no longer there. Reload the page to see the newest list." :
          r.error === "net" ? "That did not go through. Check your connection and press the button again." : "That did not work, and nothing has changed. Press the button again in a minute.";
        a.querySelector(".btns").prepend(p); b.disabled = false;
      }
    });
});
</script></body></html>`;
}
