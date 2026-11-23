"""Copy the Listen audio from the repository's releases into a folder for the Cloudflare Pages project
historyofwales-audio (https://historyofwales-audio.pages.dev/<release>/<file>), which the Listen boxes play from
(src/listen.py, AUDIO_HOST).

Why: GitHub flagged the account on 18 Nov 2026, which hides the repository and its releases from everyone who is not
signed in, so the old route (the quiz Worker fetching each file from the releases) stopped working on 19 Nov.

Run on Ifan's PC from the repository folder (Git there is signed in, so the releases can still be read):
    python tools/audio_host.py _work/audio
    npx wrangler pages deploy _work/audio --project-name historyofwales-audio --branch main --commit-dirty=true
Only files that are missing or a different size are downloaded, so later runs (after a Sunday recording) are quick.
The token comes from GH_TOKEN / GITHUB_TOKEN, or else from Git's own stored sign-in (git credential fill).
"""
import json
import os
import pathlib
import subprocess
import sys
import urllib.request

REPO = "Tywysog85/historyofwales"
API = "https://api.github.com/repos/" + REPO
HEADERS = """# The Listen audio of historyofwales.cymru (tools/audio_host.py). Files are named after the words' hash in the
# page's ?v=, so a remade recording gets a new address and can be kept for a week.
/*
  Access-Control-Allow-Origin: *
  Cache-Control: public, max-age=604800
  X-Content-Type-Options: nosniff
/*.m4a
  Content-Type: audio/mp4
/*.mp4
  Content-Type: audio/mp4
"""
INDEX = "<!doctype html><meta charset=utf-8><title>History of Wales audio</title>" \
        "<p>The sound files of <a href=\"https://historyofwales.cymru/\">historyofwales.cymru</a>.</p>\n"


def token():
    t = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    if t:
        return t
    out = subprocess.run(["git", "credential", "fill"], input="protocol=https\nhost=github.com\n\n",
                         capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        if line.startswith("password="):
            return line.split("=", 1)[1]
    sys.exit("No GitHub sign-in found (set GH_TOKEN, or sign in to GitHub in Git).")


def get(url, tok, accept="application/vnd.github+json"):
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok, "Accept": accept,
                                               "User-Agent": "historyofwales-audio"})
    return urllib.request.urlopen(req, timeout=120)


def main():
    out = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_work/audio")
    out.mkdir(parents=True, exist_ok=True)
    tok = token()
    want = json.load(open("src/listen.json", encoding="utf-8"))
    needed = {(x.get("release") or "listen", x["file"]) for v in want.values() for x in v.values()}
    fetched = kept = 0
    # each release is looked up by its name: while the account is flagged, the list of releases comes back empty
    for tag in sorted({r for r, _ in needed}):
        rel = json.load(get(f"{API}/releases/tags/{tag}", tok))
        assets, page = [], 1
        while True:
            got = json.load(get(f"{API}/releases/{rel['id']}/assets?per_page=100&page={page}", tok))
            assets += got
            if len(got) < 100:
                break
            page += 1
        for a in assets:
            if (tag, a["name"]) not in needed:
                continue
            f = out / tag / a["name"]
            if f.exists() and f.stat().st_size == a["size"]:
                kept += 1
                continue
            f.parent.mkdir(parents=True, exist_ok=True)
            with get(a["url"], tok, "application/octet-stream") as r, open(f, "wb") as w:
                while True:
                    b = r.read(1 << 20)
                    if not b:
                        break
                    w.write(b)
            fetched += 1
            if fetched % 100 == 0:
                print(f"  {fetched} downloaded so far", flush=True)
    (out / "_headers").write_text(HEADERS, encoding="utf-8")
    (out / "index.html").write_text(INDEX, encoding="utf-8")
    # without a 404.html, Pages answers a missing file with index.html as "200", which Cloudflare would then keep
    (out / "404.html").write_text("<!doctype html><meta charset=utf-8><title>Not found</title><p>No such sound file.</p>\n",
                                  encoding="utf-8")
    # a .mp4 twin of every .m4a (src/listen.py plays the .mp4: Cloudflare caches that kind, so Range works)
    for p in out.glob("*/*.m4a"):
        twin = p.with_suffix(".mp4")
        if not twin.exists() or twin.stat().st_size != p.stat().st_size:
            twin.unlink(missing_ok=True)
            try:
                os.link(p, twin)
            except OSError:
                import shutil
                shutil.copyfile(p, twin)
    have = {(p.parent.name, p.name) for p in out.glob("*/*.m4a")}
    missing = sorted(needed - have)
    print(f"Downloaded {fetched}, already there {kept}; {len(have)} files in {out}.")
    if missing:
        print(f"{len(missing)} recordings in src/listen.json have no file:", ", ".join(f"{r}/{n}" for r, n in missing[:20]))


if __name__ == "__main__":
    main()
