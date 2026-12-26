---
name: project-scaffold
description: Create an Org Standard (a team's shared project convention set) and apply it to a project — from a bundled Built-in Starter, by bootstrapping from existing assets, or from an existing Org Standard. Use to bootstrap a project or roll out maintained structural and operational conventions; not to audit an existing project (use project-scaffold-audit) or curate the Built-in Starter (use project-scaffold-maintain).
license: MIT
---

# Project Scaffold

Create a team's Org Standard or apply selected conventions to a Project.
Keep the bundled Starter read-only. Route audits to `project-scaffold-audit`
and Starter contributions to `project-scaffold-maintain`.

## Inputs and outputs

Resolve the requested operation, target path, Standard identity and version,
and any Project findings. Ask only for missing decisions. Present the relevant
plan and [result](assets/templates/result.md) in chat. Save copies only when
requested. Use [fictional examples](assets/examples/result.md) for format.

## Procedure

1. Before inspection read [scope and marker v1](references/scope.md). For a
   Project request check the [state table](references/update.md) before
   defaulting to a local Standard. Stop if the read boundary is unavailable.
2. For setup follow [Org Standard](references/org-standard.md). Choose Starter,
   [Bootstrap](references/bootstrap.md) with the sibling audit method, or an
   existing local or remote Standard. Use the [setup plan](assets/templates/setup-plan.md)
   for creation. Stop after setup unless application was requested.
3. For confirmed first use follow [initial application](references/initial-apply.md)
   and the [apply plan](assets/templates/apply-plan.md). For prior or uncertain
   application, repairs and reconnection follow [update](references/update.md)
   and the [update plan](assets/templates/update-plan.md).
4. For all writes follow the applicable [preflight and approval rules](references/apply.md).
   Change only approved IDs. Separate removal or migration, runnable payload
   and publication decisions. Reconfirm material changes. Setup approval
   does not authorize Project edits.
5. Verify the resulting tree, operational rules and any marker against the
   approved subset. Report preserved exceptions, gaps and pending decisions.
