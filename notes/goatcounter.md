# GoatCounter stats (real readers)

Dashboard: https://historyofwales.goatcounter.com (Ifan logs in). Counts real readers, no cookies.

## The key
- A GoatCounter API key with **Read statistics only**, made by Ifan on 20 Nov 2026.
- Kept **only** on the Mini-PC as the Windows user environment variable `GOATCOUNTER_TOKEN` (like `BREVO_API_KEY`). Never put it in git, a note or memory.
- New key: GoatCounter dashboard → Settings (top right) → API → New API key, tick "Read statistics" only, copy it, then set the variable again on the PC.

## Getting the numbers
The cloud can't reach goatcounter.com (proxy 403), so the numbers come from the PC:
- **From a cloud thread, no Remote Control:** push `tools/pc_jobs.json` to your `claude/` branch with `"do": ["stats"]`. Within ~20 min the PC pushes `notes/goatcounter-latest.json` (last 30 days: total, per day, every page with visitors, referrers, countries, events) to your branch.
- **By Remote Control on the PC:** `python tools/goatcounter_stats.py --days 7 --top 40 [--json out.json]`.

API used: `/api/v0/stats/total`, `/stats/hits` (pages and events), `/stats/toprefs`, `/stats/locations`, with `start`/`end`. Limit 4 requests a second.
