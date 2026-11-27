#!/usr/bin/env python3
"""Google Search Console numbers (impressions, clicks, position, top searches, top pages), read with its API.

The key is never in git. It is a Google Cloud service-account JSON key with read-only access, kept only on
Ifan's Mini-PC at  %USERPROFILE%\\.secrets\\historyofwales-searchconsole.json  (or wherever the user environment
variable SEARCHCONSOLE_KEY points). The service account's e-mail is a "Restricted" user on the Search Console
property. Details: notes/searchconsole.md.

    python tools/searchconsole_stats.py                  # this week against last week, top searches and pages
    python tools/searchconsole_stats.py --days 28 --top 50
    python tools/searchconsole_stats.py --json out.json  # also save everything as JSON
    python tools/searchconsole_stats.py --test-sign      # check the signing code on a throwaway key (no network)

Standard library only (it signs Google's RS256 token itself), so it runs with any Python 3 on Windows or Linux.
Google's numbers run about 2 days behind, so "this week" is the 7 newest days Google has.
"""
import argparse, base64, datetime as dt, hashlib, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"
API = "https://searchconsole.googleapis.com/webmasters/v3"
SITE_WORDS = "historyofwales.cymru"


def key_path():
    p = os.environ.get("SEARCHCONSOLE_KEY", "").strip().strip('"')
    if p:
        return p
    return os.path.join(os.path.expanduser("~"), ".secrets", "historyofwales-searchconsole.json")


# ---- RS256 signing with the standard library ---------------------------------------------------------------

def _der(buf, i):
    """Read one DER item at i: returns (tag, content start, content end)."""
    tag = buf[i]; i += 1
    ln = buf[i]; i += 1
    if ln & 0x80:
        n = ln & 0x7F
        ln = int.from_bytes(buf[i:i + n], "big"); i += n
    return tag, i, i + ln


def _rsa_numbers(pem):
    """n and d from a PEM private key (PKCS#8 'PRIVATE KEY' as Google gives, or PKCS#1 'RSA PRIVATE KEY')."""
    body = "".join(l for l in pem.strip().splitlines() if not l.startswith("-----"))
    der = base64.b64decode(body)
    tag, s, e = _der(der, 0)                    # outer SEQUENCE
    tag, s2, e2 = _der(der, s)                  # INTEGER version
    tag3, s3, e3 = _der(der, e2)
    if tag3 == 0x30:                            # PKCS#8: AlgorithmIdentifier, then OCTET STRING holding PKCS#1
        tag4, s4, e4 = _der(der, e3)
        der, s = der[s4:e4], _der(der[s4:e4], 0)[1]
        tag, s2, e2 = _der(der, s)
        pos = e2
    else:
        pos = e2
    ints = []
    for _ in range(3):                          # n, e, d
        tag, a, b = _der(der, pos)
        ints.append(int.from_bytes(der[a:b], "big"))
        pos = b
    return ints[0], ints[2]


def rs256(data, pem):
    n, d = _rsa_numbers(pem)
    k = (n.bit_length() + 7) // 8
    t = bytes.fromhex("3031300d060960864801650304020105000420") + hashlib.sha256(data).digest()
    em = b"\x00\x01" + b"\xff" * (k - len(t) - 3) + b"\x00" + t
    return pow(int.from_bytes(em, "big"), d, n).to_bytes(k, "big")


def b64u(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode("ascii")


def access_token(key):
    now = int(time.time())
    head = b64u(json.dumps({"alg": "RS256", "typ": "JWT"}).encode())
    claims = b64u(json.dumps({"iss": key["client_email"], "scope": SCOPE, "aud": key["token_uri"],
                              "iat": now, "exp": now + 3600}).encode())
    signing = (head + "." + claims).encode("ascii")
    jwt = head + "." + claims + "." + b64u(rs256(signing, key["private_key"]))
    body = urllib.parse.urlencode({"grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
                                   "assertion": jwt}).encode()
    d = call(key["token_uri"], data=body, form=True)
    return d["access_token"]


# ---- API calls ------------------------------------------------------------------------------------------

def call(url, token=None, data=None, form=False):
    headers = {"User-Agent": "history-of-wales-stats"}
    if token:
        headers["Authorization"] = "Bearer " + token
    if data is not None and not form:
        data = json.dumps(data).encode("utf-8")
        headers["Content-Type"] = "application/json"
    elif form:
        headers["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, headers=headers)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 3:
                time.sleep(3 + attempt * 4)
                continue
            body = e.read().decode("utf-8", "replace")[:500]
            sys.exit(f"Google said {e.code} for {url.split('?')[0]}: {body}")


def query(token, site, start, end, dims, limit=1000):
    url = f"{API}/sites/{urllib.parse.quote(site, safe='')}/searchAnalytics/query"
    rows, start_row = [], 0
    while True:
        d = call(url, token, {"startDate": str(start), "endDate": str(end), "dimensions": dims,
                              "rowLimit": limit, "startRow": start_row, "dataState": "all"})
        got = d.get("rows") or []
        rows += got
        start_row += len(got)
        if len(got) < limit or len(rows) >= 25000:
            return rows


def inspect_twins(token, site, cy_pages, most=15):
    """For the Cymraeg pages English searches landed on, ask URL Inspection whether Google has the English twin
    (read from the live page's hreflang="en" link). A failure here only skips the check."""
    out, seen = [], set()
    for page in cy_pages:
        if page in seen or len(out) >= most:
            continue
        seen.add(page)
        try:
            req = urllib.request.Request("https://historyofwales.cymru" + page,
                                         headers={"User-Agent": "Mozilla/5.0 (History of Wales stats)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                html = r.read(20000).decode("utf-8", "replace")
            en = re.search(r'hreflang="en" href="([^"]+)"', html).group(1)
            d = call("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect", token,
                     {"inspectionUrl": en, "siteUrl": site})
            ix = d.get("inspectionResult", {}).get("indexStatusResult", {})
            out.append({"cy": page, "en": en.replace("https://historyofwales.cymru", ""),
                        "verdict": ix.get("verdict"), "coverage": ix.get("coverageState"),
                        "last_crawl": ix.get("lastCrawlTime"), "google_canonical": ix.get("googleCanonical")})
        except (SystemExit, Exception) as e:
            out.append({"cy": page, "error": str(e)[:200]})
    return out


def sums(rows):
    imp = sum(r["impressions"] for r in rows)
    clk = sum(r["clicks"] for r in rows)
    pos = sum(r["position"] * r["impressions"] for r in rows) / imp if imp else 0
    return {"impressions": int(imp), "clicks": int(clk), "ctr_percent": round(100 * clk / imp, 2) if imp else 0,
            "avg_position": round(pos, 1)}


def row_list(rows, name):
    rows = sorted(rows, key=lambda r: (-r["impressions"], -r["clicks"], r["keys"][0]))
    return [{name: r["keys"][0], "clicks": int(r["clicks"]), "impressions": int(r["impressions"]),
             "position": round(r["position"], 1)} for r in rows]


def test_sign():
    """Sign with a throwaway key made by openssl and check it with openssl (needs openssl; no network)."""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as t:
        k, pub, msg, sig = (os.path.join(t, x) for x in ("k.pem", "p.pem", "m", "s"))
        subprocess.run(["openssl", "genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:2048", "-out", k],
                       check=True, capture_output=True)
        subprocess.run(["openssl", "pkey", "-in", k, "-pubout", "-out", pub], check=True, capture_output=True)
        data = b"history of wales"
        open(msg, "wb").write(data)
        open(sig, "wb").write(rs256(data, open(k).read()))
        r = subprocess.run(["openssl", "dgst", "-sha256", "-verify", pub, "-signature", sig, msg],
                           capture_output=True, text=True)
        print(r.stdout.strip() or r.stderr.strip())
        sys.exit(0 if "Verified OK" in r.stdout else 1)


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=7, help="length of 'this week' in days (default 7)")
    ap.add_argument("--top", type=int, default=25, help="how many searches and pages to list (default 25)")
    ap.add_argument("--json", help="also save all the numbers to this JSON file")
    ap.add_argument("--test-sign", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.test_sign:
        test_sign()

    path = key_path()
    if not os.path.exists(path):
        sys.exit(f"No Search Console key at {path} (it lives only on the Mini-PC; see notes/searchconsole.md).")
    with open(path, encoding="utf-8") as f:
        key = json.load(f)
    token = access_token(key)

    sites = [s["siteUrl"] for s in call(f"{API}/sites", token).get("siteEntry", [])]
    site = next((s for s in sites if s.startswith("sc-domain:") and SITE_WORDS in s), None) or \
        next((s for s in sites if SITE_WORDS in s), None)
    if not site:
        sys.exit(f"The robot account {key['client_email']} can't see the site yet. Add it as a user in "
                 f"Search Console (Settings > Users and permissions). It sees: {sites or 'nothing'}")

    today = dt.date.today()
    days = query(token, site, today - dt.timedelta(days=90), today, ["date"])
    days.sort(key=lambda r: r["keys"][0])
    if not days:
        sys.exit(f"Search Console has no numbers yet for {site}.")
    last = dt.date.fromisoformat(days[-1]["keys"][0])
    this_from = last - dt.timedelta(days=a.days - 1)
    prev_from, prev_to = this_from - dt.timedelta(days=a.days), this_from - dt.timedelta(days=1)
    in_range = lambda r, s, e: s <= dt.date.fromisoformat(r["keys"][0]) <= e
    this_w = sums([r for r in days if in_range(r, this_from, last)])
    prev_w = sums([r for r in days if in_range(r, prev_from, prev_to)])
    all_t = sums(days)

    queries = row_list(query(token, site, this_from, last, ["query"]), "search")
    pages = row_list(query(token, site, this_from, last, ["page"]), "page")
    countries = row_list(query(token, site, this_from, last, ["country"]), "country")
    devices = row_list(query(token, site, this_from, last, ["device"]), "device")
    for p in pages:
        p["page"] = p["page"].replace("https://historyofwales.cymru", "") or "/"
    # Pages Google showed on its newest two days (Search Console's "24 hours" view), for the daily check
    pages_day = row_list(query(token, site, last - dt.timedelta(days=1), last, ["page"]), "page")
    for p in pages_day:
        p["page"] = p["page"].replace("https://historyofwales.cymru", "") or "/"
    # Which searches showed a Cymraeg page, and the Cymraeg share of each day (English-first check, 26 Nov 2026)
    cy_searches = [{"search": r["keys"][0], "page": r["keys"][1].replace("https://historyofwales.cymru", ""),
                    "impressions": int(r["impressions"]), "position": round(r["position"], 1)}
                   for r in query(token, site, this_from, last, ["query", "page"]) if "/cy/" in r["keys"][1]]
    cy_searches.sort(key=lambda r: -r["impressions"])
    twins = inspect_twins(token, site, [r["page"] for r in cy_searches])
    cy_share = {}
    for r in query(token, site, last - dt.timedelta(days=13), last, ["date", "page"]):
        d = cy_share.setdefault(r["keys"][0], {"en": 0, "cy": 0})
        d["cy" if "/cy/" in r["keys"][1] else "en"] += int(r["impressions"])

    out = {"site": site, "newest_day": str(last),
           "this_week": dict(this_w, start=str(this_from), end=str(last)),
           "last_week": dict(prev_w, start=str(prev_from), end=str(prev_to)),
           "since_start": dict(all_t, start=days[0]["keys"][0], end=str(last)),
           "days": [{"day": r["keys"][0], "impressions": int(r["impressions"]), "clicks": int(r["clicks"]),
                     "position": round(r["position"], 1)} for r in days],
           "searches": queries, "pages": pages, "pages_last_2_days": pages_day, "cy_searches": cy_searches[:100],
           "cy_share_by_day": dict(sorted(cy_share.items())),
           "english_twins_in_google": twins, "countries": countries, "devices": devices}

    def line(name, w):
        return (f"{name:<11}{w['start']} to {w['end']}:  {w['impressions']:>7,} impressions  {w['clicks']:>5,} clicks"
                f"  ({w['ctr_percent']}% clicked, average place {w['avg_position']})")
    print(f"Google Search Console, {site} (Google's newest day: {last:%d %b %Y})")
    print(line("This week", out["this_week"]))
    print(line("Last week", out["last_week"]))
    print(line("All", out["since_start"]))
    print("\nEach day:")
    for d in out["days"][-(2 * a.days):]:
        print(f"  {d['day']}  {d['impressions']:>6} impressions  {d['clicks']:>4} clicks")
    print(f"\nTop {a.top} searches this week (of {len(queries)}):")
    for q in queries[:a.top]:
        print(f"  {q['impressions']:>6} seen  {q['clicks']:>4} clicks  place {q['position']:>5}  {q['search']}")
    print(f"\nTop {a.top} pages this week (of {len(pages)}):")
    for p in pages[:a.top]:
        print(f"  {p['impressions']:>6} seen  {p['clicks']:>4} clicks  place {p['position']:>5}  {p['page']}")
    print("\nCymraeg pages' share of impressions, each day:  " +
          ", ".join(f"{k[5:]} {v['cy']}/{v['cy'] + v['en']}" for k, v in out["cy_share_by_day"].items()))
    for t in out["english_twins_in_google"]:
        print(f"  English twin of {t['cy']}: {t.get('coverage') or t.get('error')}")
    print("\nCountries:  " + ", ".join(f"{c['country'].upper()} {c['impressions']}" for c in countries[:10]))
    print("Devices:    " + ", ".join(f"{c['device'].lower()} {c['impressions']}" for c in devices))
    if a.json:
        with open(a.json, "w", encoding="utf-8") as f:
            json.dump(out, f, ensure_ascii=False, indent=1)
        print(f"\nSaved {a.json}")


if __name__ == "__main__":
    main()
