#!/usr/bin/env python3
"""Hourly check that merged work really went live (Ifan, 28 Nov 2026: "you have to let me know if a publish doesn't go live").

Ifan's PC publishes main every hour on the hour (SKILLS.md, Publishing) and each upload carries /version.txt
(the commit and the time). This compares that with main on GitHub:
  - every commit merged before the last hour's publish (xx:00 UK time) should be live by now (run it at about xx:50);
  - the PC uploads at least once a day (after midnight), so version.txt older than 26 hours means publishing stopped.
Prints one line and exits 0 (OK, or a problem already reported), 1 (NEW problem: tell Ifan), 3 (FIXED: tell Ifan),
2 (cannot tell). With --state FILE it remembers the problem it last reported, so each problem is told once.
    python3 tools/publish_watch.py [--state /mnt/project-files/publish-watch/last-report.txt]
"""
import datetime as dt, os, subprocess, sys, urllib.request
from zoneinfo import ZoneInfo

LIVE = os.environ.get("PUBLISH_WATCH_URL", "https://historyofwales.cymru/version.txt")
UK = ZoneInfo("Europe/London")
state = sys.argv[sys.argv.index("--state") + 1] if "--state" in sys.argv else None


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout.strip()


def done(code, line, problem_key=""):
    # problem_key names the stuck live commit, so one outage is told once however many merges pile up behind it
    old = ""
    if state:
        try: old = open(state).read().strip()
        except OSError: pass
    if problem_key:
        if old == problem_key:
            print("SAME PROBLEM (already told Ifan): " + line); sys.exit(0)
        if state: open(state, "w").write(problem_key)
        print("NEW PROBLEM: " + line); sys.exit(1)
    if old and code == 0:
        if state: open(state, "w").write("")
        print("FIXED: " + line); sys.exit(3)
    print(("OK: " if code == 0 else "UNKNOWN: ") + line); sys.exit(code)


now = dt.datetime.now(UK)
hour = now.replace(minute=0, second=0, microsecond=0)
if subprocess.run(["git", "fetch", "-q", "origin", "main"]).returncode:
    done(2, "could not reach GitHub to read main")
try:
    req = urllib.request.Request(f"{LIVE}?t={int(now.timestamp())}", headers={"User-Agent": "history-of-wales-publish-watch"})
    with urllib.request.urlopen(req, timeout=30) as r:
        parts = r.read().decode().split()
    live, live_time = parts[0], dt.datetime.fromisoformat(parts[1]).replace(tzinfo=UK)
except Exception as e:
    done(2, f"could not read {LIVE} ({str(e)[:60]}); it appears with the first publish after 28 Nov 2026")

# newest commit on main merged before this hour's publish started
expected = git("rev-list", "-1", "--first-parent", f"--before={hour.isoformat()}", "origin/main")
when = lambda c: dt.datetime.fromisoformat(git("show", "-s", "--format=%cI", c)).astimezone(UK).strftime("%-d %b %-I:%M %p")
up = live_time.strftime("%-d %b %-I:%M %p")
if (now - live_time) > dt.timedelta(hours=26):
    done(1, f"nothing has been published since {up}; the PC may be off or its publish task stopped", "stale-" + live[:12])
if expected and live != expected and subprocess.run(["git", "merge-base", "--is-ancestor", expected, live],
                                                    capture_output=True).returncode != 0:
    subj = git("show", "-s", "--format=%s", expected)[:90]
    done(1, f"work merged at {when(expected)} ({expected[:8]}, \"{subj}\") is not live after the "
            f"{hour.strftime('%-I %p')} publish; the live site is still {live[:8]} from {up}", "stuck-" + live[:12])
done(0, f"live site is {live[:8]}, published {up}; everything merged before {hour.strftime('%-I %p')} is live")
