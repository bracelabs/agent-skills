# From candidate to Starter PR

## Validate the handoff

Work in the intended skills repository or fork. Confirm the checkout, remote,
visibility, base branch and Starter path. Preserve existing work. For each
candidate record report identity and ID, Promote bucket and Global Promote
flag, evidence, affected paths, risk, coverage limits and current decision.
For a legacy report assign stable IDs locally. Exclude unflagged rows
before selection and return each ID with the reason "no Global Promote flag".
Request missing evidence for flagged candidates before selection. Neither audit nor Org Standard approval
authorizes Starter edits.

## Filter

Keep a candidate only if every test holds:

- technology-neutral — no framework, hosting, database, or language specifics
- no product, organization, or domain naming
- benefits most new projects, not just the audited one
- not already present in the starter

Reject the rest and state why. A convention seen in a single project is not
generic.

Record decisions and reasons in the [promotion plan](../assets/templates/promotion-plan.md).
Review source evidence privately. Use sanitized descriptions and local plan IDs
in public material. Never expose internal reports, paths, remotes, names or
quoted internal rules. If safe evidence cannot be shared, defer publication.

## Approve and branch

1. Show exact edits, dependencies and compatibility risks. Accept only approved
   IDs whose prerequisites hold. Separate removal or migration (old content and
   replacement), runnable payload (trigger and effect), and publication.
2. Recheck base, affected files and existing equivalents. Reconfirm material
   changes in scope, risk, content or destination. Create a topic branch from
   the reviewed base before editing. Stop on conflicting work.

## Apply

1. For each approved candidate, make the smallest change under
   `skills/project-scaffold/starter/`: a new template document, an added `docs/`
   directory with its `README.md`, an `AGENTS.md.tmpl` rule, a `gitignore` line.
2. If a starter filename changes, update the rename map in
   `skills/project-scaffold/references/org-standard.md`.
3. Change `skills/project-scaffold/SKILL.md` only if the way Org Standards are
   created or applied actually changes; prefer starter-only edits.
4. Keep every starter file generic — placeholders like `<project name>`, never
   real content.

## Verify and hand off

- Run `gh skill publish --dry-run` from the repo root; it must pass.
- Keep the starter's operating rules in files the default scope already reads —
  `AGENTS.md.tmpl` and `docs/AGENTS.md`. The starter ships no
  `scaffold.config.json`: widening the read scope is an organization's decision,
  and a file that holds product content must never be listed. See
  [operationalFiles](../../project-scaffold/references/scope.md#operationalfiles).
  If the sibling skill is unavailable, read the same section in the checkout
  at `skills/project-scaffold/references/scope.md`.
- Summarize: candidates applied, candidates rejected (with reason), files changed.
- Check links, mapped names and placeholders. Inspect the staged diff for
  unrelated files and private details. Commit only approved edits after checks
  pass. If validation fails, report the failure and withhold publication.
- Prepare the [PR body](../assets/templates/pr-body.md). Review title, body,
  branch name, commits and diff for disclosure. Require explicit approval of
  the destination, visibility, shared content, push and PR before publishing.
  Without it, return the local branch, commit and pending step.
- Before pushing, resolve the actual push repository and head branch (including
  fork and push URL overrides), PR base repository and branch, visibility,
  current remote base SHA and exact proposed head SHA. Record these in the
  approval. Verify the remote head branch is new or at its reviewed prior SHA.
  Require the base to be an ancestor of the proposed head. Inspect the entire
  base-to-head diff and every commit in `base..head`, including messages,
  intermediate changes later reverted and merged history. Match every change
  and commit to approved IDs. Stop for unrelated fork history, private data,
  incomplete evidence or any mismatch, even if the final diff looks clean.
- Recheck destinations, branch tips and approvals immediately before push.
  On change, stop and repeat review and approval. Push only the verified SHA
  to the approved head branch. Verify remote SHAs again before using
  `gh pr create` with the agreed repositories, base and head.
  Verify URL, head, base and changed files. Report failed steps and retained
  work if incomplete. Never merge, release, install or sync.
