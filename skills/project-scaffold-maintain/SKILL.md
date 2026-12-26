---
name: project-scaffold-maintain
description: Integrate approved Global Promote candidates from a project-scaffold-audit report into a skills repository's Built-in Starter. Use when curating generic conventions into the bundled starter template; requires a working checkout of the skills repository.
license: MIT
---

# Project Scaffold Maintain

Help skills repository maintainers contribute generic improvements to the
Built-in Starter. Leave installed copies, Projects and Org Standards untouched.

## Inputs and outputs

Require a skills Git checkout with `skills/project-scaffold/starter/` and Global
Promote candidates with audit evidence. Present a [promotion plan](assets/templates/promotion-plan.md)
and sanitized [PR body](assets/templates/pr-body.md) in chat. See the
[fictional plan](assets/examples/promotion-plan.md) and [PR example](assets/examples/pr-body.md).

## Procedure

1. Before selection read [Starter PR procedure](references/starter-pr.md).
   Confirm checkout and candidate provenance. Reject unflagged, single-project,
   technology-specific, identifying, narrow or already present changes.
2. Show reasons and proposed files. Stop if none qualify. Apply only approved
   IDs on a branch. Separate removal or migration, runnable payload and
   publication decisions. Reconfirm material changes.
3. Verify the diff, generic content, mapped links and `gh skill publish --dry-run`.
   Withhold publication on failure or disclosure risk.
4. Only after explicit push and PR approval publish to the reviewed destination.
   Report accepted and rejected IDs, files, checks, commit, verified PR URL or
   unfinished steps. Never merge or release.
