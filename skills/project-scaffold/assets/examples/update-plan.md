# Project update (fictional)

## State and scope

Update /demo/fern from Birch at /demo/team/scaffold, 2026-01-03T12:00:00Z → 2026-02-01T12:00:00Z. Historical content unavailable. Default scope plus selected .github/workflows/review.yml and retained handbook/AGENTS.md.

## Comparison

U01 docs/AGENTS.md lacks the selected owner rule. Prior rule unknown. Add an owner to new decisions only, increasing review effort. Requires U02.

## Marker and local retention

U02 advance .project-scaffold.json to selected timestamp, exact false, only after verifying at least one approved payload (U01 or U03). Retain .github/workflows/review.yml from the selected source and timestamp with exact false even if U03 is withheld. Keep handbook/AGENTS.md from /demo/team/scaffold at 2025-12-01T12:00:00Z and ignored /scratch/.

## Separate decisions (optional)

U03 proposed CI workflow .github/workflows/review.yml runs a link check on push. Requires U02 and separate executable approval.

## Approval

U01 and U02 approved together after history warning. U03 pending. If U03 alone is selected as payload, require separate U03 approval and U02 approval, verify the workflow file without running it before advancing U02 and leave U01 untouched. With no approved payload, hold U02.
