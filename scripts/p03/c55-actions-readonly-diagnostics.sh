#!/usr/bin/env bash
# P03-C55 read-only GitHub Actions operational diagnostics.
# Requires authenticated GitHub CLI with repo read access.
set -euo pipefail
REPO="${1:-itera-bermatika/fondasi-matematika-tka}"
echo "Repository: $REPO"
echo "== Repository Actions permissions (may require admin access) =="
gh api "repos/$REPO/actions/permissions" --jq '{enabled,allowed_actions,selected_actions_url}' || echo "UNAVAILABLE: permissions endpoint; check repository administrator access"
echo "== Hosted/self-hosted runners (may require admin access) =="
gh api "repos/$REPO/actions/runners" --jq '{total_count,runners:[.runners[]|{name,status,busy,labels:[.labels[].name]}]}' || echo "UNAVAILABLE: runner inventory; GitHub-hosted runners may not appear in this list"
echo "== Recent runs and queue state =="
gh run list --repo "$REPO" --limit 30 --json databaseId,name,status,conclusion,headSha,event,url --jq '.[] | select(.name|test("P03.*(C43|C44|C45|C46|C47|C50|C51)"))'
echo "== Recent C50 and C51 run details =="
for workflow in p03-c50-consolidated-gate.yml p03-c51-rational-browser.yml; do
  echo "Workflow: $workflow"
  gh run list --repo "$REPO" --workflow "$workflow" --limit 3 --json databaseId,status,conclusion,headSha,url || true
done
echo "== Actions usage (may require billing permissions) =="
OWNER="${REPO%%/*}"
gh api "orgs/$OWNER/settings/billing/actions" --jq '{total_minutes_used,total_paid_minutes_used,included_minutes}' || echo "UNAVAILABLE: billing endpoint; do not infer exhausted quota"
echo "Read-only diagnostic completed. No configuration or run was changed."
