#!/usr/bin/env bash
# The build command for a Git-connected Cloudflare Pages project (framework None, output "_site"), and the settings
# the site is built with outside GitHub Actions. Not in use yet: GitHub won't let Cloudflare connect while the account
# is flagged (18 Nov 2026), so Ifan's PC publishes the site instead. See SKILLS.md, "Publishing without GitHub Actions".
set -euo pipefail
# The same settings deploy.yml gives the build (all public: they appear in the pages themselves).
export SITE_URL="${SITE_URL:-https://historyofwales.cymru/}"
export GOATCOUNTER="${GOATCOUNTER:-historyofwales}"
export LEADERBOARD_URL="${LEADERBOARD_URL:-https://historyofwales-quiz.historyofwales.workers.dev}"
export LISTEN_URL="${LISTEN_URL:-https://historyofwales-audio.pages.dev}"
export EMAIL_FORM="${EMAIL_FORM:-https://d28aeba3.sibforms.com/serve/MUIFAPDBYFv6E05HJ9Fc49REwHP6xPF5JvrfH99Y76JelFHFetBwPILzCw1nNHcZ93WkB4n_D-CU6XmIwEcjWdHFzPYuj5Lh9LzADGQZENmqLztJJ9mUtxe_b5oCuqXMoCHtjOiCLR69AEAhha6pzHRz8AneZ19ZGkT1IaNhZgFzHaYswONGHzrWF4mPjPPrbhianGIthb_Xl9MDAQ==}"
echo "Branch: ${CF_PAGES_BRANCH:-?}  commit: ${CF_PAGES_COMMIT_SHA:-?}"
python3 --version
pip="python3 -m pip install --quiet --disable-pip-version-check pillow"
$pip || $pip --user || $pip --user --break-system-packages
python3 build.py
echo "Files in the site: $(find _site -type f | wc -l) (Cloudflare's limit is 20,000)"
