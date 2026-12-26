# Shared application procedure

## Preflight

Validate the scaffold source and report any failure instead of applying:

- payload paths resolve through the rename map without duplicate destinations;
  exclude root scaffold metadata before mapping
- reject the entire plan before writing anything if any normalized payload
  destination conflicts with the reserved root `.project-scaffold.json`,
  including filesystem aliases and paths requiring it to be a directory
- `scaffold.config.json`, if present, satisfies
  [the config rules](scope.md#operationalfiles)
- ignore rules and operational instructions agree on the organization's chosen
  temporary-artifact boundary (the Starter uses an anchored `/tmp/` rule)
- internal Markdown links resolve in the mapped project layout
- on re-application, the applied version and its scope resolve as described in
  [scope.md](scope.md#resolving-a-standard-version); report
  unavailable history as a coverage limit, not as a failure of the new source
- the standard's working tree is clean, or the plan will carry the dirty-standard
  notice and record `scaffoldRefExact: false`

Use the [rename map](org-standard.md#rename-map-applies-to-every-scaffold-source).
Validate links against mapped paths without opening excluded targets. Reject
paths escaping the destination and defer any collision that cannot be safely
inspected. Do not run payload. Check the proposed subset again after decisions.

## Approval and execution

1. In chat, give each action a stable ID within the plan. Include the exact
   destination, source rule, effect, risk, dependencies and exceptions. Pair
   ignore edits with their operating instructions. For Project application include the marker change.
2. Record decisions per ID. Accept a subset only where dependencies hold.
   Hold dependent edits (including payload without its required marker) and
   leave declined or undecided items untouched. Obtain distinct decisions for
   [executable payload](org-standard.md#payload-that-runs), removal or migration,
   and external actions such as remote creation, push and PR. Show destination,
   visibility and proposed shared content before publication.
3. Recheck source, destination and user edits immediately before writing.
   Re-present material changes to paths, content, risks, scope, dependencies or
   publication target for fresh approval. Apply only agreed minimal edits.
4. For Project application, verify actual payload against approved IDs before recording the
   [v1 marker](scope.md#project-marker). Record the selected source version,
   even on selective application. Do not advance the marker for a failed or
   empty application. A separately approved marker repair may stand alone.
   On interruption report partial changes and the outstanding recovery step.

### Removing project files

Preserving the user's work is the default, so this skill creates and changes
files; it does not tidy a project on its own initiative. Removal or consolidation
of an existing project file is permitted only when it implements a
`Remove-Migrate` finding that a `project-scaffold-audit` report targeted at the
Project and the user has approved.

Even then: quote the finding, show the current content of each affected file in
the plan, prefer merging content into its replacement over deleting it, and get
approval for the removals separately from the rest of the plan. Never remove a
file merely because the Org Standard has no counterpart for it.

If scope prevents showing the affected content, defer the removal. Name the
replacement and check that it preserves local information before removing
anything. Never take a report ID alone as approval.

## Verification

For setup, verify the Standard per [setup rules](org-standard.md). For Projects,
read back the marker and permitted changed files. Check mapped paths, links,
retained provenance, ignore rules and the [working artifact boundary](org-standard.md#temporary-working-files).
Compare the final diff to the approved IDs, preserving unrelated work.
For non-Git targets verify on disk without claiming Git status. Return the
[result](../assets/templates/result.md) even if verification is incomplete.
