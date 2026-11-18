// "historyofwales-publish": a tiny Cloudflare Worker that tells Cloudflare Pages to build and publish
// historyofwales.cymru from GitHub's main branch. Made by hand in the Cloudflare dashboard (18 Nov 2026), with a
// Cron trigger "15 */2 * * *" (every two hours, at quarter past). See SKILLS.md, "Cloudflare builds".
//
// It builds only when main has changed in the last two hours, plus once every night at 00:15 UTC so the home page and
// news feed move on to the new day's anniversaries. That keeps well under the free plan's 500 builds a month
// (12 a day at most).
//
// HOOK is the Pages project's deploy hook (Settings -> Builds -> Deploy hooks). It is pasted in the dashboard copy
// only, never committed: anyone with it could start builds.
const HOOK = "PASTE THE DEPLOY HOOK ADDRESS HERE";
const REPO = "Tywysog85/historyofwales";

async function changedRecently(minutes) {
  try {
    const r = await fetch(`https://api.github.com/repos/${REPO}/commits/main`, {
      headers: { "User-Agent": "historyofwales-publish", Accept: "application/vnd.github+json" },
    });
    if (!r.ok) return true; // can't tell: build to be safe
    const c = await r.json();
    const when = Date.parse(c.commit.committer.date);
    return Date.now() - when < minutes * 60 * 1000;
  } catch (e) {
    return true;
  }
}

async function publish(why) {
  const r = await fetch(HOOK, { method: "POST" });
  console.log(`Build asked for (${why}): ${r.status}`);
}

export default {
  async scheduled(event, env, ctx) {
    const hour = new Date(event.scheduledTime).getUTCHours();
    if (hour === 0) return ctx.waitUntil(publish("nightly"));
    if (await changedRecently(125)) return ctx.waitUntil(publish("main changed"));
    console.log("Nothing new on main: no build");
  },
  async fetch() {
    return new Response("History of Wales publisher: builds the site from GitHub every two hours.\n");
  },
};
