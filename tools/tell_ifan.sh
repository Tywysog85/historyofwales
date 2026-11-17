#!/usr/bin/env bash
# Tells Ifan about a real problem by opening a GitHub issue assigned to him (SKILLS.md, "Emails from GitHub").
# GitHub Actions emails are switched off in Ifan's own settings (17 November 2026), but an issue assigned to him
# still reaches his inbox. Only the deploy, the live site check and the weekly email call this.
#   tools/tell_ifan.sh "Title" "What happened, in plain words" [file whose last lines are added as details]
# If an open issue with the same title already exists it does nothing, so one problem sends one email.
# It never fails the step that runs it.
title="$1"; what="$2"; details="${3:-}"
repo="$GITHUB_REPOSITORY"
run="$GITHUB_SERVER_URL/$repo/actions/runs/$GITHUB_RUN_ID"
open_no=$(gh issue list --repo "$repo" --state open --limit 200 --json number,title \
  --jq ".[] | select(.title == \"$title\") | .number" 2>/dev/null | head -n 1)
if [ -n "$open_no" ]; then
  echo "Issue #$open_no is already open for this, so Ifan is not emailed again."
  exit 0
fi
{
  echo "$what"
  echo
  echo "**What to do:** nothing technical. Ask Claude in the project chat to fix it and paste the link to this issue."
  echo
  echo "Run: $run"
  if [ -n "$details" ] && [ -s "$details" ]; then
    echo
    echo "<details><summary>Details for Claude</summary>"
    echo
    echo '```'
    tail -n 60 "$details"
    echo '```'
    echo "</details>"
  fi
  echo
  echo "_Close this issue once it is fixed; a new problem of the same kind then opens a new one._"
} > tell-ifan.md
gh issue create --repo "$repo" --title "$title" --assignee Tywysog85 --body-file tell-ifan.md \
  || echo "Could not open the issue (the run's log still shows the problem)."
exit 0
