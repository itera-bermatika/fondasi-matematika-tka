#!/usr/bin/env bash
# P03-C39: read-only GitHub Actions diagnostics. Requires authenticated gh CLI.
set -euo pipefail
REPO="itera-bermatika/fondasi-matematika-tka"
RUNS=(51307022712 51307434752 51308302976 51308927314)
command -v gh >/dev/null || { echo "GitHub CLI (gh) is required" >&2; exit 2; }
gh auth status >/dev/null
printf 'Run ID | Workflow | Status | Conclusion | Created | Started\n'
for run in "${RUNS[@]}"; do
  gh run view "$run" --repo "$REPO" --json databaseId,name,status,conclusion,createdAt,startedAt \
    --jq '[.databaseId,.name,.status,(.conclusion // "pending"),.createdAt,(.startedAt // "not-started")] | join(" | ")'
done
printf '\nLatest branch runs (read-only):\n'
gh run list --repo "$REPO" --branch feature/p03-a2c-academic-traceability --limit 20 \
  --json databaseId,name,status,conclusion,headSha \
  --jq '.[] | [.databaseId,.name,.status,(.conclusion // "pending"),.headSha] | join(" | ")'
printf '\nIf a run is still queued, inspect its jobs and repository Actions settings; do not infer a root cause from queued status alone.\n'
