# agent-skills

**English** | [日本語](README.ja.md)

Agent skills published for install with [`gh skill`](https://cli.github.com/manual/gh_skill).

| Skill | Purpose |
| --- | --- |
| `dev-team` | Run a development task as a task-scoped team: the session's selected model is Task Owner and delegates bounded implementation, investigation, QA, review, and consultation to same-CLI subagents. Reaches for an [agmsg](https://github.com/fujibee/agmsg) cross-CLI peer only to borrow a model the other CLI has. Startable from Claude Code or Codex. |
| `project-scaffold` | Create an Org Standard and apply it to projects. Supports starting from the Built-in Starter, bootstrapping from existing projects/docs, or using an existing Org Standard. Install together with `project-scaffold-audit`. |
| `project-scaffold-audit` | Diff a project against its Org Standard and classify each difference as `Local` / `Promote` / `Remove-Migrate` / `Needs-decision`. After review, reflect approved changes into the Org Standard. Install together with `project-scaffold`. |
| `project-scaffold-maintain` | For maintainers of this repo: review the improvements an audit marked `Global Promote` and open a PR folding them into the Built-in Starter. |

## Install

```sh
gh skill install bracelabs/agent-skills <skill-name>
```

## How project-scaffold works

For AI agents, see the [project-scaffold setup guide](docs/project-scaffold-setup.md)
for the first-time flow.

### Three layers

- **Built-in Starter** — the generic template bundled with the skill.
- **Org Standard** — a team's or organization's own standard. Its content lives in
  `scaffold/` under `$PROJECT_SCAFFOLD_HOME` (default
  `~/.config/agent-skills/project-scaffold/`). Put it under Git to share it across
  a team or organization.
- **Project** — a repository the Org Standard has been applied to.

### project-scaffold — create an Org Standard and apply it

On first run, choose how to obtain the Org Standard:

1. **From the Built-in Starter** — base it on the bundled template. Fast, generic.
2. **Bootstrap from existing assets** — read reference projects, `AGENTS.md`, or
   development guidelines once and synthesize it (needs `project-scaffold-audit`).
   Run several audits against the reference projects afterwards to fill it out.
3. **Use an existing Org Standard** — point at one that already exists (local path
   or Git remote).

- For 1 and 2, `git init` and remote-repo creation are offered afterwards (skip if
  not wanted). A remote is worth having: the marker each project carries records
  it, so a teammate's audit resolves the same standard instead of their own local
  copy.
- Once ready, apply it to a project — always "change plan → approval → minimal
  change". Payload that runs on arrival (CI, hooks, skills) is approved
  separately from documentation.

### Review a plan or update

Use the [state table](skills/project-scaffold/references/update.md) for existing
projects. Missing history calls for a limited comparison. Confirm reconnection
or marker repair explicitly and preserve local exceptions. Review plans in chat
using stable item IDs. Approve a subset if desired. Separately approve removal
or migration, runnable files, and publication (including push and PR). Revisit
material changes. Each receiving skill needs its own approval.
See the [update example](skills/project-scaffold/assets/examples/update-plan.md),
[audit report](skills/project-scaffold-audit/assets/examples/audit-report.md)
and [Starter plan](skills/project-scaffold-maintain/assets/examples/promotion-plan.md).

### project-scaffold-audit — grow the Org Standard

What every run may read is fixed up front: root `AGENTS.md` / `README.md` /
`.gitignore`, `docs/README.md`, `docs/AGENTS.md`, `docs/00_templates/`, and
shallow directory names — never application code, secrets, or product
specifications. An Org Standard can widen that with `operationalFiles` in
`scaffold.config.json` (exact project-relative paths) for shared skills, PR
templates, CI workflows, or handbook guides. Only operational files belong on
that list; a path cannot be un-read once opened.
See the [scope contract](skills/project-scaffold/references/scope.md).
Bootstrap recovers the scope of a reference project's applied standard;
re-application checks both old and new scopes and keeps retained old-only paths
in the project's marker. Uncommitted Standard changes are reported when applying
a working tree, but do not block it.

A first Org Standard is thin; it fills out as you run audits repeatedly across
several projects. Run an audit whenever a project has accumulated conventions
worth standardizing.

Each audit:

1. Diff the project against its applied Org Standard, then check the current
   standard so already-incorporated improvements are not proposed again.
2. Classify each difference:
   - `Local` — project-specific; keep as-is.
   - `Promote` — a durable, technology-neutral candidate to fold into the Org Standard; one project's evidence can suffice for nomination when reuse is plausible.
   - `Remove-Migrate` — outdated, duplicate, or conflicting; a candidate to clean up.
   - `Needs-decision` — not enough evidence to decide.
3. Write a report with a fixed header — both baselines, the inspected scope,
   coverage limits, and per-bucket counts — so reports from many projects stay
   comparable. The body records the Project branch and commit separately.
   Use the Project's untracked artifact directory, request a private temporary
   file outside both repositories, or choose chat only. Read-only audits pin
   GitHub Standard refs via the API without fetching or switching branches.
   If Project writes are barred, delivery defaults to chat.
   Before delivery, [check IDs and counts](skills/project-scaffold-audit/references/report.md#verify-before-handoff)
   per report and across projects using Python 3 (standard library only) via stdin.
4. Identify each proposal's change target. Reflect only approved Org Standard
   changes there: a branch and commit for Git-managed standards, followed by a
   PR when a supported remote is configured and publication approved; otherwise a local diff report.
   Non-Git standards receive a direct edit. Hand Project-side cleanup to
   `project-scaffold` for its change plan and approval flow.

After a Git handoff, return to the starting branch (normally `main`) and keep the
proposal branch for review, so later audits do not use it as the current standard.

Items generic enough for the Built-in Starter are only flagged `Global Promote`;
folding them in is `project-scaffold-maintain` (maintainers only).

## Maintaining this repo

- `gh skill publish --dry-run` must pass; release with `gh skill publish --tag vX.Y.Z`
  (creates a GitHub release; consumers install from tags).
- Don't hand-edit `skills/project-scaffold/starter/` — that is
  `project-scaffold-maintain`'s job.
- For local iteration, symlink `skills/<name>` into `~/.claude/skills/` and
  `~/.codex/skills/`. Keep a symlinked skill and a `gh skill install`/`update` of
  the same name apart — remove one before using the other.
