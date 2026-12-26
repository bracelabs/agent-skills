---
name: project-scaffold-audit
description: Scan an existing project against the Org Standard it was applied from, classify every difference as Local / Promote / Remove-Migrate / Needs-decision, and after explicit approval reflect Promote items into the Org Standard. Use to audit Org Standard drift and promote conventions; not to bootstrap or apply an Org Standard to a project.
license: MIT
---

# Project Scaffold Audit

Compare a Project to its Org Standard and nominate reusable improvements.
Bootstrap uses the analysis method alone. Project application and Starter
maintenance belong to their respective skills.

## Inputs and outputs

Identify the Project snapshot, marker, Standard and requested current ref.
Choose delivery before scanning (Project artifact, private external temporary
file or chat only). For a read-only Project default to chat. Deliver a
[v1 report](assets/templates/audit-report.md) and session summary. For reflection
include the [result](assets/templates/result.md). See the [example](assets/examples/audit-report.md).

## Procedure

1. Require the sibling [scope contract](../project-scaffold/references/scope.md)
   before scanning. If missing, stop and suggest
   `gh skill install bracelabs/agent-skills project-scaffold`.
2. Follow [analysis](references/analysis.md) to record the Project branch and
   commit separately from applied and current Standard versions. In read-only
   audits pin GitHub refs via the API without fetch or checkout. Compare only
   permitted paths. Resolve ambiguous identity first. If current is unavailable,
   keep findings provisional and reflect nothing.
3. Use [report rules](references/report.md) for storage, counts and evidence.
   Assign each finding one ID, bucket (Local, Promote, Remove-Migrate or
   Needs-decision) and target. Flag Global Promote candidates within Promote.
   Verify coverage and [reconcile counts](references/report.md#verify-before-handoff)
   with the bundled checker before saving or sending any report or summary.
   Correct discrepancies against the rows and rerun before finalizing.
4. Stop at the report by default. Use [handoff](references/handoff.md) to route
   Project items to `project-scaffold` and flagged candidates to
   `project-scaffold-maintain`. Never edit Project content or Starter here.
5. Reflect only approved Org Standard IDs. Obtain distinct removal or migration,
   runnable payload and publication approvals. Reconfirm material changes.
   Verify the diff and any PR, restore the starting Git state and report gaps.
