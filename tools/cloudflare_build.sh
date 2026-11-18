#!/usr/bin/env bash
# Cloudflare Pages builds the site itself from GitHub with this script (since 18 Nov 2026), so the site keeps
# updating even when GitHub Actions is paused. Pages project "historyofwales-cymru": build command
# "bash tools/cloudflare_build.sh", output folder "_site". Builds start from the deploy hook, called every
# two hours by the small "historyofwales-publish" Worker (tools/publish_worker.js), not on every push:
# the free plan allows 500 builds a month and main gets 100+ changes on a busy day. See SKILLS.md, "Cloudflare builds".
set -euo pipefail
# The same settings deploy.yml gives the build (all public: they appear in the pages themselves).
export SITE_URL="${SITE_URL:-https://historyofwales.cymru/}"
export GOATCOUNTER="${GOATCOUNTER:-historyofwales}"
export LEADERBOARD_URL="${LEADERBOARD_URL:-https://historyofwales-quiz.historyofwales.workers.dev}"
export LISTEN_URL="${LISTEN_URL:-$LEADERBOARD_URL/listen}"
export EMAIL_FORM="${EMAIL_FORM:-https://d28aeba3.sibforms.com/serve/MUIFAPDBYFv6E05HJ9Fc49REwHP6xPF5JvrfH99Y76JelFHFetBwPILzCw1nNHcZ93WkB4n_D-CU6XmIwEcjWdHFzPYuj5Lh9LzADGQZENmqLztJJ9mUtxe_b5oCuqXMoCHtjOiCLR69AEAhha6pzHRz8AneZ19ZGkT1IaNhZgFzHaYswONGHzrWF4mPjPPrbhianGIthb_Xl9MDAQ==}"
echo "Branch: ${CF_PAGES_BRANCH:-?}  commit: ${CF_PAGES_COMMIT_SHA:-?}"
python3 --version
pip="python3 -m pip install --quiet --disable-pip-version-check pillow"
$pip || $pip --user || $pip --user --break-system-packages
python3 build.py
echo "Files in the site: $(find _site -type f | wc -l) (Cloudflare's limit is 20,000)"
