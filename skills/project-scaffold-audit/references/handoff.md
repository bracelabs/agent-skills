# Routing and reflecting approved changes

Audit's default output is read-only. Nothing here happens without the user
approving an exact list of items.

## Route by change target

| Change target | Who acts |
| --- | --- |
| `Org Standard` | This skill, after approval — see below. |
| `Project` | Hand off to `project-scaffold`, which presents its own change plan and takes its own approval. Its removal path exists for exactly this. |
| `none` | Nobody. Reported only. |

Do not edit the Org Standard to work around a Project-only problem, and do not
edit the audited project. Split a proposal that touches both into two approvable
items.

## Transfer a finding

Pass the report location or approved excerpt, Project identity, branch and commit, Standard identity,
applied/current refs and coverage limits, stable ID, bucket, target, evidence,
smallest change, risks and decision status. Preserve IDs across plans and
results. Assign and show IDs for legacy rows before requesting decisions.
Keep private evidence local. Redact identifying details from any public diff,
commit or PR. Hold publication if safe disclosure is uncertain. A handoff grants no write or publication rights.

- For Project rows send the relevant context to [project-scaffold](../../project-scaffold/SKILL.md).
  Include the original Remove-Migrate finding for cleanup.
- For flagged Promote rows pass the flag and evidence of reuse to
  `project-scaffold-maintain` for independent filtering. The flag alone
  authorizes no Starter change. Keep the Org Standard decision separate.
- Defer Needs-decision until evidence resolves it. A provisional report never
  authorizes reflection.

## Approval

Record approved, declined and pending IDs. Apply only independent approved
Org Standard items. Get separate approval for removal or migration (show old
content and replacement), runnable payload (trigger and effect), and publication
(remote, visibility, base, push and PR text). Recheck the audited version and
affected files before any write. Reconfirm material changes in scope, content,
risk or destination. Withhold dependent items when a prerequisite is missing.
Use a writable Standard checkout, never a comparison cache. Stop if a dirty
baseline cannot be reproduced safely without unrelated edits.

## Reflecting into a Git-managed Org Standard

1. Record the starting branch — or the starting commit, for a detached HEAD — so
   it can be restored.
2. Branch from the current standard version you actually checked during the
   audit. Recheck each approved item against it first: skip anything already
   incorporated, and re-present anything that has materially changed.
3. Apply the smallest change and commit only approved items. Leave unrelated
   working-tree edits alone.
4. Hand off:
   - **GitHub remote configured and publication approved** (github.com or GitHub Enterprise): push the
     branch and open a PR against the intended base with `gh pr create`,
     describing source evidence, scope, and risk. Resolve an ambiguous remote or
     base before pushing. Do not merge.
   - **Publication withheld:** report the local branch, commit, diff and pending decision.
   - **No remote, or no remote the available PR tooling supports:** finish
     locally. Report the branch, the commit, the diff, and why no PR was opened.
     Do not create a remote or push to complete the audit. Use another host's
     review workflow only if the user asks and tooling exists.
   - Authentication, network, or permission failures on a supported remote leave
     the handoff **incomplete**, not locally complete. Keep the commit and report
     the remaining step.
5. Return to the recorded starting branch or commit and verify it — including
   when PR creation failed. Keep the proposal branch and commit for review; do
   not merge them. If returning would overwrite existing work, stop and report
   the current branch and what recovery it needs.

A proposal branch left checked out is never reported as the accepted current
standard.

## Reflecting into a standard that is not Git-managed

Apply the smallest approved change directly to `scaffold/`, re-read the changed
files, and report what changed.

## Verify

Check the resulting diff against approved IDs, verify changed rules and links,
and confirm any PR head and base. Return the [result](../assets/templates/result.md)
with the restored branch or recovery instructions.

## Never

- Auto-apply anything.
- Push or open a PR without approval of the exact item list.
- Edit `starter/` — that is `project-scaffold-maintain`'s job.
