#!/usr/bin/env python3
"""Pass on the PC's daily 9:30 live-check alert to Ifan in chat (Ifan, 4 Dec 2026: "switch 9:30 alerts to chat").

The PC's _work\\jobs\\live-check.ps1 no longer emails. On a real problem it pushes alerts/live-check.txt to the
pc-alerts branch (first line the date and time, then the problem). The hourly publish check runs this after
publish_watch.py; it prints the alert once and exits 1 when it is new (tell Ifan), else 0.
    python3 tools/pc_alerts.py [--state /mnt/project-files/publish-watch/last-pc-alert.txt]
"""
import subprocess, sys

state = sys.argv[sys.argv.index("--state") + 1] if "--state" in sys.argv else None
if subprocess.run(["git", "fetch", "-q", "origin", "pc-alerts"], capture_output=True).returncode:
    print("OK: no PC alert"); sys.exit(0)          # no branch: nothing has gone wrong
text = subprocess.run(["git", "show", "FETCH_HEAD:alerts/live-check.txt"], capture_output=True, text=True).stdout.strip()
if not text:
    print("OK: no PC alert"); sys.exit(0)
old = ""
if state:
    try: old = open(state).read().strip()
    except OSError: pass
if old == text:
    print("SAME PC ALERT (already told Ifan)"); sys.exit(0)
if state: open(state, "w").write(text)
print("NEW PC ALERT:\n" + text); sys.exit(1)
