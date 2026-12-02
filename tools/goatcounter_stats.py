#!/usr/bin/env python3
"""Real-reader numbers from GoatCounter (historyofwales.goatcounter.com), read with its API.

The key is never in git: it is the Windows user environment variable GOATCOUNTER_TOKEN on Ifan's Mini-PC
(a "Read statistics" key). The cloud can't reach goatcounter.com, so run this on the PC (Remote Control, or the
PC job `stats`, see notes/goatcounter.md).

    python tools/goatcounter_stats.py                  # last 7 days, readable summary
    python tools/goatcounter_stats.py --days 30 --top 50
    python tools/goatcounter_stats.py --json out.json  # also save everything as JSON (all pages, not just the top)

Standard library only, so it runs with any Python 3 on Windows or Linux.
"""
import argparse, datetime as dt, http.client, json, os, sys, time, urllib.error, urllib.parse, urllib.request

BASE = "https://historyofwales.goatcounter.com/api/v0"


class GoatError(Exception):
    pass


def get(path, token, **params):
    url = BASE + path + ("?" + urllib.parse.urlencode(params, doseq=True) if params else "")
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + token,
                                               "Content-Type": "application/json",
                                               "User-Agent": "history-of-wales-stats"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 404 and attempt < 4:  # 30 Nov and 1 Dec 2026: GoatCounter sometimes answers "not found" for a good path
                time.sleep(10 + attempt * 10)
                continue
            if e.code == 429 and attempt < 4:  # rate limit: 4 requests a second
                time.sleep(2 + attempt * 2)
                continue
            body = e.read().decode("utf-8", "replace")[:300]
            raise GoatError(f"GoatCounter said {e.code} for {path}: {body}")
        except (urllib.error.URLError, http.client.HTTPException, ConnectionError, TimeoutError) as e:
            # GoatCounter sometimes drops the connection (27 Nov 2026: RemoteDisconnected): wait and try again
            if attempt < 4:
                time.sleep(5 + attempt * 5)
                continue
            raise GoatError(f"GoatCounter could not be reached for {path}: {e}")
        finally:
            time.sleep(0.3)


def paged(path, token, key, limit=200, **params):
    """Follow GoatCounter's 'more' flag until every row is in."""
    rows, offset = [], 0
    while True:
        p = dict(params, limit=limit)
        if path == "/stats/hits":
            if rows: p["exclude_paths"] = [r["path_id"] for r in rows]
        else:
            p["offset"] = offset
        d = get(path, token, **p)
        got = d.get(key) or []
        rows += got
        offset += len(got)
        # /stats/hits pages by listing every path already seen in the address, which grew so long (30 Nov 2026)
        # that GoatCounter closed the connection: stop at 400 pages with visitors, plenty for the daily check
        cap = 400 if path == "/stats/hits" else 5000
        if not d.get("more") or not got or len(rows) >= cap:
            return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7, help="how many whole days back from today (default 7)")
    ap.add_argument("--top", type=int, default=25, help="how many pages to list (default 25)")
    ap.add_argument("--json", help="also save all the numbers to this JSON file")
    a = ap.parse_args()
    token = os.environ.get("GOATCOUNTER_TOKEN", "").strip()
    if not token:
        sys.exit("No GOATCOUNTER_TOKEN environment variable (it lives on the Mini-PC; see notes/goatcounter.md).")

    # GoatCounter wants start and end rounded to the hour (30 Nov 2026: /stats/total began answering 404)
    end = dt.datetime.now(dt.timezone.utc).replace(minute=0, second=0, microsecond=0) + dt.timedelta(hours=1)
    start = (end - dt.timedelta(days=a.days)).replace(hour=0, minute=0, second=0)
    rng = {"start": start.strftime("%Y-%m-%dT%H:%M:%SZ"), "end": end.strftime("%Y-%m-%dT%H:%M:%SZ")}

    try:
        pages = paged("/stats/hits", token, "hits", **rng)
    except GoatError as e:
        sys.exit(str(e))
    try:
        total = get("/stats/total", token, **rng)
    except GoatError as e:
        # 30 Nov 2026: /stats/total said 404 "not found" while the key still worked; add up the pages instead
        print(f"(No total from GoatCounter: {e}. Adding up the pages instead.)")
        days = {}
        for p in pages:
            if p.get("event"):
                continue
            for d in p.get("stats") or []:
                days[d["day"]] = days.get(d["day"], 0) + (d.get("daily") or 0)
        total = {"total": sum(days.values()), "stats": [{"day": k, "daily": v} for k, v in sorted(days.items())]}
    views = [p for p in pages if not p.get("event")]
    events = [p for p in pages if p.get("event")]
    refs, countries = [], []
    try:
        refs = paged("/stats/toprefs", token, "stats", **rng)
        countries = paged("/stats/locations", token, "stats", **rng)
    except GoatError as e:
        print(f"(No referrers or countries: {e})")
    out = {"from": rng["start"], "to": rng["end"], "total_visitors": total.get("total"),
           "days": [{"day": d.get("day"), "visitors": d.get("daily")} for d in total.get("stats", [])],
           "pages": [{"path": p["path"], "title": p.get("title", ""), "visitors": p["count"],
                      "by_day": {d["day"]: d["daily"] for d in p.get("stats") or [] if d.get("daily")}} for p in views],
           "events": [{"event": p["path"], "count": p["count"]} for p in events],
           "referrers": [{"from": r.get("name") or "(direct or unknown)", "visitors": r["count"]} for r in refs],
           "countries": [{"country": r.get("name") or r.get("id"), "visitors": r["count"]} for r in countries]}

    print(f"GoatCounter, {start:%d %b %Y} to {end:%d %b %Y %H:%M} UTC: {out['total_visitors']} visitors")
    for d in out["days"]:
        print(f"  {d['day']}  {d['visitors']}")
    print(f"\nTop {a.top} pages (of {len(out['pages'])} with visitors):")
    for p in out["pages"][:a.top]:
        print(f"  {p['visitors']:6}  {p['path']}")
    print("\nWhere readers came from:")
    for r in out["referrers"][:15]:
        print(f"  {r['visitors']:6}  {r['from']}")
    print("\nCountries:")
    for r in out["countries"][:15]:
        print(f"  {r['visitors']:6}  {r['country']}")
    if out["events"]:
        print("\nEvents (sign-ups, listens):")
        for e in out["events"][:15]:
            print(f"  {e['count']:6}  {e['event']}")
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"\nSaved {a.json}")


if __name__ == "__main__":
    main()
