#!/usr/bin/env bash
# Apply the repository settings a GitHub template does not copy, to this checkout's repository:
# squash-only merges, security features, the "main checks" ruleset and CodeQL. Safe to run again.
# Needs a `gh` login with admin rights. Run it after the first commit is on main.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
slug="$(gh repo view --json nameWithOwner --jq .nameWithOwner)"
api="repos/$slug"
echo "setting up $slug"

gh api -X PATCH "$api" -F allow_squash_merge=true -F allow_merge_commit=false \
    -F allow_rebase_merge=false -F delete_branch_on_merge=true -F allow_update_branch=true \
    -f squash_merge_commit_title=PR_TITLE -f squash_merge_commit_message=PR_BODY > /dev/null
gh api -X PUT "$api/vulnerability-alerts"
gh api -X PUT "$api/automated-security-fixes"
gh api -X PUT "$api/private-vulnerability-reporting"
gh api -X PUT "$api/actions/permissions/workflow" -f default_workflow_permissions=read \
    -F can_approve_pull_request_reviews=false

if gh api "$api/rulesets" --jq '.[].name' | grep -qx "main checks"; then
    echo "ruleset: already there, left alone"
else
    gh api -X POST "$api/rulesets" --input tools/ruleset.json > /dev/null
    echo "ruleset: created"
fi

if gh api -X PATCH "$api/code-scanning/default-setup" -f state=configured > /dev/null; then
    echo "CodeQL: default setup requested"
else
    echo "CodeQL: could not be turned on; do it under Settings, Code security"
fi

echo "Left for you: the release tokens (tools/set-release-token.sh, then --scan)."
