# Google Search Console numbers (automatic)

Dashboard: https://search.google.com/search-console (Ifan's Google account). Shows how often the site comes up in Google (impressions), clicks, average place and the searches people typed.

## The key
- Google Cloud project **History of Wales stats** (Ifan's Google account), with the **Google Search Console API** switched on.
- A service account ("robot") in that project, with **no** Cloud roles. Its e-mail (`…@….iam.gserviceaccount.com`) is a **Restricted** (read-only) user on the historyofwales.cymru property: Search Console → Settings → Users and permissions.
- Its JSON key is kept **only** on the Mini-PC at `%USERPROFILE%\.secrets\historyofwales-searchconsole.json` (or where the user env var `SEARCHCONSOLE_KEY` points). Never in git, a note or memory.
- New key: https://console.cloud.google.com/iam-admin/serviceaccounts → the robot → Keys → Add key → Create new key → JSON; delete the old key there.

## Getting the numbers
- **From a cloud thread, no Remote Control:** push `tools/pc_jobs.json` to your `claude/` branch with `"do": ["search"]` (or `["stats", "search"]` for GoatCounter too). Within ~20 min the PC pushes `notes/searchconsole-latest.json`: this week, last week and all-time totals, each day, every search and page this week, countries, devices.
- **By Remote Control on the PC:** `python tools/searchconsole_stats.py [--days 7] [--top 40] [--json out.json]`.
- Google's numbers run about 2 days behind, so "this week" is Google's 7 newest days. `dataState: all` includes fresh (not yet final) days.

API: token from `oauth2.googleapis.com/token` (JWT signed RS256 by the tool itself, standard library only), then `webmasters/v3/sites` and `sites/{site}/searchAnalytics/query`.
- **Weekly report:** `tools/search_report.py` turns these numbers into Ifan's Monday report (SKILLS.md, "Weekly Monday search report"); reports and weekly copies in the project folder `search-reports/`.
