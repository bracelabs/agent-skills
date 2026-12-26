# Org Standard scan and diff analysis

Shared method used by `project-scaffold-audit` (Project → Org Standard) and by
`project-scaffold` Bootstrap (existing assets → Org Standard).

## Project snapshot for audit only

For a Git worktree, disable lazy fetching and optional locks before any Git
command (`GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0`). From its root record `git symbolic-ref --quiet --short HEAD` and
`git rev-parse --verify HEAD^{commit}` separately from the Standard. For
detached HEAD record a null branch and the commit. For an unborn branch keep
its name with a null commit. Outside Git use null for both. Explain unknowns.
For a working tree, note staged, unstaged and untracked differences on permitted
paths only after scope validation. Mark unchecked state
unknown. HEAD alone cannot reproduce local edits. Recheck branch and HEAD at
the end and report any movement before claiming a consistent snapshot.

## Resolve the comparison baseline for audit only

1. Locate the Org Standard. Flag unreadable markers and leave them intact.
   Prefer the project's valid `.project-scaffold.json`
   `scaffoldSource`; otherwise `$PROJECT_SCAFFOLD_HOME/scaffold/`, else
   `~/.config/agent-skills/project-scaffold/scaffold/`.
2. Resolve the **applied** version and the payload prefix with
   [the resolution table](../../project-scaffold/references/scope.md#resolving-a-standard-version).
   That table also covers a missing or unreadable marker, an unresolvable ref,
   and an unreachable remote.
3. Resolve the **current** version: the explicitly selected branch/ref, else the
   remote default branch for a remote source (pin as below), else the
   on-disk content for a local source. Record its SHA and any uncommitted changes, or a
   timestamp for a non-Git source. Do not switch branches or discard edits to
   read a version.
4. If the Org Standard's identity is still ambiguous — no marker and more than
   one plausible standard — ask the user before proceeding.

Compare findings against the current version before proposing anything. If the
current version cannot be read, report the proposals as provisional and reflect
nothing.

For Bootstrap, skip audit baseline selection and use the Starter. For audit,
check identity before contacting a source. If no baseline can be read, report
the blocker without inventing a comparison. If only applied is available,
give provisional notes and defer a comparable report until current is known.

## Read-only audit

Use this route by default during comparison, including when a separate report
file is allowed. Do not run `git fetch`, clone, checkout, switch, update refs
or populate a cache. Read local files or existing Git objects without lazy
fetches. Never substitute a stale tracking branch for remote current.

For a confirmed GitHub Standard with authorized network access, use GET only
on the confirmed host. The paths below are relative to `/repos/{owner}/{repo}`.
Process responses in memory. Avoid commit diff endpoints and archives.

1. Resolve the selected branch via `git/ref/heads/{branch}` (get
   `default_branch` from repository metadata if unspecified). For an explicit
   tag use `git/ref/tags/{tag}` and peel annotated tags via `git/tags/{sha}`
   to a commit. Disambiguate uncertain refs first. For a supplied full SHA skip ref lookup.
   Verify the full commit SHA
   via `git/commits/{sha}` for current and independently for the marker's
   applied SHA when present. Record current SHA with `currentDirty: false` for committed
   content. Use only these pinned objects even if a branch advances.
2. From each commit's `tree.sha`, read `git/trees/{tree_sha}` one level at
   a time. Resolve the payload prefix and read only its root config first
   via `git/blobs/{blob_sha}`. Decode base64 in memory for regular files only. Validate both
   configs and retained entries under the scope contract before opening
   payloads. A confirmed absent config contributes only default scope.
3. Traverse only the permitted layout and necessary path components. Read
   allowed regular blobs by their tree entries as above, applying the mappings
   below. Skip links and submodules and record gaps. Never recurse through
   the whole repository or request excluded content.
4. Record unavailable versions, paths and reasons in coverage limits. A denied
   request, ambiguous 404, rate limit, truncated listing or failed decode
   cannot prove absence. Use known scope only and defer affected decisions.
   If API access is unavailable or the host unsupported, use only an already
   verified equivalent snapshot if available. Otherwise follow the baseline
   fallbacks above (current-only when applied is unavailable, provisional
   notes without reflection when current is unavailable, stop if neither).
   Never widen access or retry with a write.

## 1. Scan

Read only what
[scope.md](../../project-scaffold/references/scope.md) permits, and assemble the
run's path list from
[the scope table](../../project-scaffold/references/scope.md#assembling-the-scope-for-a-run)
there. That covers the default scope, `operationalFiles` configs, the marker's
`retainedOperationalFiles`, validation, and how to resolve an applied version.
Report uninspected areas as coverage limits.

From each in-scope file, collect what bears on conventions:

- shallow directory layout, noting intentional empty dirs and placeholders
- root `AGENTS.md` / `agents.md` — every operating rule, including the chosen
  temporary-artifact / durable-documentation boundary
- root `README.md` — structural claims only
- root `.gitignore` — rules supporting that boundary (`/tmp/` for the Starter)
- `docs/README.md` and shallow `docs/` directory names; the numbered lifecycle
  (`01_product` … `06_execution`) if used
- `docs/AGENTS.md` — how docs/ is used: directory roles, workflow, checklist
- reusable documents under `docs/00_templates/`

For a standard or Starter, normalize payload paths before scanning/comparing:
root `AGENTS.md.tmpl` → `AGENTS.md`, root `README.md.tmpl` → `README.md`, root
`gitignore` → `.gitignore`; all other payload paths stay unchanged. Exclude `.git/`
and root `README.md`, `.gitignore`, `scaffold.config.json` as standard metadata;
nested README.md and .gitignore files are payload. Reject duplicate destinations
and unsupported `*.tmpl` names. Never compare the standard's own README or ignore
file as project content. If an older standard has already renamed those payloads,
resolve their intent with the user rather than silently omitting them.

## 2. Diff

Compare the scanned metadata against the baseline — the Built-in Starter for
Bootstrap, the resolved Org Standard version for audit. Record, with exact file
paths:

- missing / renamed / materially different structural or documentation conventions
- AGENTS.md rules that diverge — separate local domain constraints from reusable
  operating conventions
- `.gitignore` divergence and the corresponding operational boundary rules
- additions in the target absent from the baseline that could be generic
  improvements

Compare conventions, not literal placeholder values: filling `<project name>`
or a template's example fields is expected customization, not a missing rule.
Do not read product specifications to infer those values.

For audit, use Project vs applied version to detect divergence, then check both
against the current standard. Also report current-standard changes that have not
reached the project, without treating them as mandatory migrations. An applied
ref records the source of a selective application, not proof every rule was
adopted. When the marker says `scaffoldRefExact: false`, the applied baseline
does not name what was applied — prefer Needs-decision over asserting drift. If
intent is unknown, use Needs-decision.

When a project improvement is already in the current standard, record it as
already incorporated with no change proposed, outside the actionable findings;
do not propose Promote again. If current and project changes conflict, explain
the conflict before recommending a change. Differences alone are not violations.

## 3. Classify

| Bucket | Test |
| --- | --- |
| **Local** | Explained by the target's stack, domain, or delivery model. |
| **Promote** | Durable, technology-neutral, and plausibly reusable in other projects; a candidate for the Org Standard. |
| **Remove-Migrate** | Outdated, duplicated, or contradicts the current standard. |
| **Needs-decision** | Cannot tell whether it is intentional; name the evidence that would settle it. |

For audit, a convention observed in one project may be a Promote candidate without
prior endorsement. Explain its reuse case and record the extent of supporting
evidence; observation count informs adoption, not eligibility for nomination.
Keep project-specific domain rules Local — a single-project domain rule is never
a common convention. Candidate classification is not approval.

For Bootstrap, "Promote" means "include in the initial Org Standard"; a convention
seen in only one source stays out unless the user endorses it.

## 4. Report

For audit follow [report.md](report.md) with its fixed header, one row per finding with its change
target, already-incorporated items listed separately, and Global Promote
candidates flagged. Bootstrap has no marker to record, but reports the same
scope, coverage limits, and per-bucket counts.
