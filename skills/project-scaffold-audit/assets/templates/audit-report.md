---
schemaVersion: 1
auditedAt: <ISO 8601 timestamp>
project:
  path: <absolute path>
  remote: <Git remote URL, or null>
  isGitWorktree: <true|false>
standard:
  name: <marker standardName, else how the resolved standard is identified>
  source: <the Org Standard actually compared against — always recorded>
  appliedRef: <marker scaffoldRef; null when unknown>
  appliedRefExact: <marker scaffoldRefExact; true when absent, null when unknown>
  currentRef: <SHA, timestamp, or null>
  currentDirty: <true|false>
baseline: <applied+current | current-only>
scope:
  inspected: [<path>, ...]
  missing: [<listed path that does not exist>, ...]
  coverageLimits: [<what could not be resolved and why>, ...]
findings:
  local: <n>
  promote: <n>
  removeMigrate: <n>
  needsDecision: <n>
  globalPromoteCandidates: <n>
  alreadyIncorporated: <n>
---

# Audit findings

Use the same report inline or at the chosen private file destination. Replace all header placeholders.
Repeat rows with stable IDs. Omit empty optional sections.

## Project snapshot

- Branch: <Project branch or null and reason>
- Commit SHA: <full Project HEAD SHA or null and reason>
- Working tree: <in-scope changes, clean, unknown or not applicable>

## Comparison

<Scope provenance by path, fallback reasons, exactness, conflicts and limits>

| ID | Bucket | Change target | Evidence | Scope | Benefit | Compatibility risk | Smallest change | Global Promote candidate |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| <ID> | <bucket> | <target> | <path and rule> | <affected area> | <value> | <risk> | <edit or question> | <yes/no> |

Subtotal: <sum of the four buckets, excluding already incorporated>

## Already incorporated (optional)

<ID, evidence, target none>

## Available migrations and handoffs (optional)

<IDs, current-only changes, recipients, decisions and unresolved questions>

[Fictional example](../examples/audit-report.md)
