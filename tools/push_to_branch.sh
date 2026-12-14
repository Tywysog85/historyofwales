#!/usr/bin/env bash
# Put one file on a side branch of this repository, from a GitHub Actions run (needs `contents: write` and GH_TOKEN).
# Used by live-check.yml (alerts/live-check.txt on pc-alerts, read by tools/pc_alerts.py) and check-links.yml
# (notes/link-report.md on link-report, read by src/linkfix.py jobs). Never touches main; pushes made with the
# Actions token start no other workflow.
#     tools/push_to_branch.sh <branch> <file> <path on branch> "<commit message>"
set -euo pipefail
branch=$1; src=$(realpath "$2"); dest=$3; msg=$4
d=$(mktemp -d); cd "$d"
git init -q
git remote add origin "https://x-access-token:${GH_TOKEN}@github.com/${GITHUB_REPOSITORY}.git"
if git fetch -q --depth 1 origin "$branch" 2>/dev/null; then git checkout -q -B "$branch" FETCH_HEAD
else git symbolic-ref HEAD "refs/heads/$branch"; fi
mkdir -p "$(dirname "$dest")"; cp "$src" "$dest"
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" add "$dest"
git -c user.name="github-actions[bot]" -c user.email="41898282+github-actions[bot]@users.noreply.github.com" commit -qm "$msg" || { echo "No change"; exit 0; }
git push -q origin "$branch"
echo "Pushed $dest to $branch"
