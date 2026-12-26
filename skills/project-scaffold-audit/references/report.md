# Audit report

The audit's deliverable. Its header is fixed so that reports from many projects,
collected over months, can be compared without re-reading each one.

## Where it goes

Use the [template](../assets/templates/audit-report.md) and [fictional example](../assets/examples/audit-report.md).
Choose one destination before writing. Always summarize findings in the session.

- **Chat only** — return the full v1 report inline without creating any files.
  Use this for no-write requests and by default when Project writes are barred.
  Never redirect a chat-only request to a file.
- **External temporary file** — when requested and permitted, use a private
  location outside both Project and Standard. Verify the resolved directory,
  permissions and any repository ignore rules. Reject symlink escapes, tracked
  paths and shared or published locations. If unsafe, offer chat or ask for
  another directory.
- **Project artifact** — when permitted, the usual default is the Project's
  untracked working-artifact location (`tmp/project-scaffold-audit/` under the
  Starter convention). If absent or tracked, ask for another destination.

For either file option create only the report, named `<YYYY-MM-DD>-audit.md`
with a unique suffix on collision. Never overwrite earlier reports. Return
the actual path. Keep internal evidence private, untracked and unpublished.

## Header

Open the report with this block, filled in:

```yaml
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
```

`source` always names the standard the audit actually compared against, including
when there is no marker and it was resolved from `$PROJECT_SCAFFOLD_HOME`. A
report that cannot say what it was measured against is not comparable with any
other report. "The applied version is unknown" is expressed by
`appliedRef: null`, not by dropping the source.

`baseline: current-only` means the applied version could not be resolved, so the
origin of a difference cannot be established. Say that in the prose too, with the
reason from the resolution table's "Report as" column in `coverageLimits`.

`appliedRefExact` carries the marker's `scaffoldRefExact` through under the
header's naming. When it is `false`, the standard had uncommitted changes when it
was applied, so `appliedRef` does not name what actually landed: differences
traceable to that are Needs-decision, not project drift. Note this next to any
finding it touches.

## Project snapshot

In the body, record Project branch, full commit SHA and working-tree state
using the [snapshot rules](analysis.md#project-snapshot-for-audit-only).
Explain nulls and local changes. Never fill these fields from Standard
`appliedRef` or `currentRef`. Older v1 reports without this section remain
valid with unknown Project revision.

## Findings

One row per finding:

| Field | Content |
| --- | --- |
| ID | Stable within the report, e.g. `F01`. Use report identity plus ID across reports. |
| Bucket | `Local` / `Promote` / `Remove-Migrate` / `Needs-decision` |
| Change target | `Project`, `Org Standard`, or `none` |
| Evidence | Exact file paths, and the rule or structure at issue |
| Scope | What the change would affect |
| Benefit | Why it is worth doing |
| Compatibility risk | What could break, for whom |
| Smallest change | The minimal edit that resolves it |

`Change target` is `none` for `Local` findings and for anything recorded as
already incorporated — they are reported, not acted on. A finding that would
change both the Project and the Org Standard is split into two rows so each can
be approved on its own.

Flag any Promote item generic enough for the Built-in Starter as a **Global
Promote candidate**. That is a flag on the row, not a fifth bucket, and it is
`project-scaffold-maintain`'s input — never acted on here.

## Also include

- Items already incorporated into the current standard, listed separately from
  the actionable findings, with no change proposed.
- Current-standard changes that have not reached the project, reported as
  available migrations rather than as violations.
- Conflicts between a project change and a current-standard change, explained
  before any recommendation.

## Verify before handoff

Keep the header fields and types unchanged. Recount each bucket once per row.
Count Global Promote flags within Promote and count already-incorporated items
separately. Check unique IDs and targets, list missing paths apart from inspected
ones and name each path's scope source in the body. Record decisions and
[handoff](handoff.md) outcomes outside the header. Omit empty optional prose.
