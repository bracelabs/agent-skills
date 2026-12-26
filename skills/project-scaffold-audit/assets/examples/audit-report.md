---
schemaVersion: 1
auditedAt: "2026-02-03T10:00:00Z"
project:
  path: /demo/fern
  remote: null
  isGitWorktree: true
standard:
  name: Birch
  source: /demo/team/scaffold
  appliedRef: "2026-02-01T12:00:00Z"
  appliedRefExact: true
  currentRef: "2026-02-03T09:00:00Z"
  currentDirty: false
baseline: current-only
scope:
  inspected: [docs/AGENTS.md, .gitignore, handbook/AGENTS.md]
  missing: []
  coverageLimits: ["Applied timestamp cannot recover historical content"]
findings:
  local: 1
  promote: 1
  removeMigrate: 0
  needsDecision: 0
  globalPromoteCandidates: 1
  alreadyIncorporated: 0
---

# Audit findings (fictional)

## Project snapshot

- Branch: main
- Commit SHA: fc273bbed342fd7dfa258f9dc9a340976a22ecdb
- Working tree: clean on inspected paths

## Comparison

Default docs/AGENTS.md and .gitignore plus retained handbook/AGENTS.md.
The non-Git Standard has no historical snapshot. Origin is unknown.
The nomination rests on independent reuse evidence.

| ID | Bucket | Change target | Evidence | Scope | Benefit | Compatibility risk | Smallest change | Global Promote candidate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F01 | Promote | Org Standard | docs/AGENTS.md asks for a superseding decision link, also seen in the Reed audit | Decision records | Trace revisions | Older records lack links | Add an optional successor link to the decision template | yes |
| F02 | Local | none | handbook/AGENTS.md reserves /scratch/ for local exports per .gitignore | Exports | Keeps artifacts local | Moving breaks export jobs | Keep | no |

Subtotal: 2

## Handoffs

F01 awaits Standard review. Send the flag for separate Starter evaluation.
