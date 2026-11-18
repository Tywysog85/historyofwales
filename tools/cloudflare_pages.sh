#!/usr/bin/env bash
# Put the built site (_site/) up on Cloudflare Pages, then check the main things answer as they should.
# Run by .github/workflows/deploy.yml after the build, only when run by hand (a fallback: Cloudflare builds the site itself). Needs CLOUDFLARE_API_TOKEN (the GitHub secret, made from the
# "Edit Cloudflare Workers" template, which includes Cloudflare Pages) and CLOUDFLARE_ACCOUNT_ID.
# The project is made the first time. See SKILLS.md, "Cloudflare Pages".
#   tools/cloudflare_pages.sh [branch]     (branch "main" = the live site; any other name = a preview address)
set -uo pipefail
# The Git-connected project that serves historyofwales.cymru since 18 Nov 2026 (the old Direct Upload one was "historyofwales").
PROJECT="${CF_PAGES_PROJECT:-historyofwales-cymru}"
BRANCH="${1:-main}"
W="npx --yes wrangler@4.150.0"
api=https://api.cloudflare.com/client/v4
auth="Authorization: Bearer $CLOUDFLARE_API_TOKEN"
acc="$CLOUDFLARE_ACCOUNT_ID"

ok() { python3 -c 'import json,sys; sys.exit(0 if json.load(sys.stdin).get("success") else 1)' 2>/dev/null; }
info=$(curl -s -H "$auth" "$api/accounts/$acc/pages/projects/$PROJECT")
if ! echo "$info" | ok; then
  echo "Making the Cloudflare Pages project $PROJECT"
  $W pages project create "$PROJECT" --production-branch main || true
  info=$(curl -s -H "$auth" "$api/accounts/$acc/pages/projects/$PROJECT")
fi
if ! echo "$info" | ok; then
  echo "::error title=Cloudflare Pages::Could not find or make the project: $(echo "$info" | head -c 600)"
  exit 1
fi
sub=$(echo "$info" | python3 -c 'import json,sys; print(json.load(sys.stdin)["result"]["subdomain"])')
domains=$(echo "$info" | python3 -c 'import json,sys; print(" ".join(json.load(sys.stdin)["result"].get("domains") or []))')
echo "Project address: https://$sub  (domains: $domains)"

# Free plan limit: 20,000 files in one deployment (SKILLS.md, "Cloudflare Pages"). Warn well before it.
files=$(find _site -type f | wc -l)
echo "Files in the site: $files (Cloudflare's limit is 20,000)"
[ "$files" -gt 18000 ] && echo "::warning title=Cloudflare Pages::$files files, close to the 20,000 limit"

# Only changed files are sent: Cloudflare keeps every file by its fingerprint.
# A short network blip ("fetch failed") stopped the deploy on 18 Nov 2026, so try up to 4 times, waiting longer each time.
for try in 1 2 3 4; do
  out=$($W pages deploy _site --project-name "$PROJECT" --branch "$BRANCH" --commit-dirty=true 2>&1)
  code=$?
  echo "$out" | tail -n 25
  [ $code -eq 0 ] && break
  if [ $try -lt 4 ]; then
    wait=$((try * 20))
    echo "::warning title=Cloudflare Pages::Upload try $try failed, trying again in $wait seconds"
    sleep $wait
  fi
done
if [ $code -ne 0 ]; then
  echo "::error title=Cloudflare Pages::The upload failed 4 times (see the log above)"
  exit 1
fi
url=$(echo "$out" | grep -o "https://[a-z0-9.-]*\.pages\.dev" | tail -1)
base="https://$sub"
[ "$BRANCH" != main ] && base="${url:-$base}"
echo "url=$base" >> "${GITHUB_OUTPUT:-/dev/null}"

# What a visitor gets. Each line: address, answer code, where it sends you (if anywhere), how long it may be kept.
sleep 10
person=$(cd _site/en/people && ls *.html | grep -v '^index' | sed -n 1p); person="${person%.html}"
pic=$(cd _site && ls photos/*.webp | sed -n 1p)
font=$(cd _site && ls fonts/*.woff2 | head -1)
key=$(cd _site && ls ????????????????????????????????.txt | head -1)
bad=0
check() {   # path, the answer code expected
  for try in 1 2 3; do   # a brand-new deployment can answer 5xx for a few seconds
    r=$(curl -s -o /dev/null -w "%{http_code} %{redirect_url}" -D /tmp/h "$base$1")
    case "$r" in 5*) sleep 5;; *) break;; esac
  done
  cc=$(grep -i '^cache-control:' /tmp/h | tr -d '\r' | cut -d' ' -f2-)
  printf '%-48s %s  cache: %s\n' "$1" "$r" "${cc:--}"
  case " $2 " in *" ${r%% *} "*) ;; *) echo "::warning title=Cloudflare Pages check::$1 answered ${r%% *}, expected $2"; bad=1;; esac
}
check / 200
check /cy/ 200
check /en/timeline 200
check "/en/people/$person" 200
check /en/people/ 200
check /cy/pobl/ 200
check /googleb4b93346f82eac6d.html 200
check /yandex_3e8cc9c1dbdb13bf.html 200
check "/$key" 200
check /robots.txt 200
check /sitemap.xml 200
check /sw.js 200
check "/$pic" 200
check "/$font" 200
check /no-such-page-here 404
if curl -s "$base/googleb4b93346f82eac6d.html" -L | grep -q "google-site-verification: googleb4b93346f82eac6d.html"; then
  echo "Google's file: right words"
else
  echo "::warning title=Cloudflare Pages check::Google's verification file did not come back with its words"; bad=1
fi
[ $bad = 0 ] && echo "::notice title=Cloudflare Pages::Up at $base, every check passed"
exit 0
