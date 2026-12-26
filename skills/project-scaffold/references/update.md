# Decide whether to apply or update

Read the root marker as control metadata under [scope](scope.md). Check its
identity against the request before choosing a source. Apply the first matching
row, then handle local exceptions for every update.

| Evidence | Route | Before writing |
| --- | --- | --- |
| Marker corrupt, unsupported version or malformed retained list | History unknown. Report the fault and use only validated scope. | Preserve the original. Obtain explicit repair approval and resolve lost retained scope before replacement. |
| Source moved, unreachable or different from requested identity | Reconnect. Confirm name, prior and proposed source, payload prefix and ref. | Distinguish a move from switching standards. Show marker changes and coverage gaps. Never silently substitute the local default. |
| Valid marker, missing commit, timestamp or inexact ref | Update with limited history per [resolution table](scope.md#resolving-a-standard-version). | Identify uncertain differences and request decisions on affected items. |
| Valid resolvable marker | Update even at the same ref. | Compare applied, selected and local content. |
| Missing marker and confirmed first use (including a confirmed new empty target) | [First application](initial-apply.md) | Preserve existing work. |
| Missing marker, prior use known or uncertain | Recover history from user-confirmed evidence or plan a limited update against current only. | Ask about identity and missing history. Obtain explicit approval for reconstruction with known provenance. |

For a damaged marker and a changed source, resolve both decisions. Verify a
reconnection against a confirmed remote or local path and the old commit where
available. For marker-only repair keep the last substantiated applied version.
If none is known, leave the marker untouched until an approved application
establishes one. A request to keep local rules is a valid no-change outcome.

## Plan the update

1. Assemble the [union of scopes](scope.md#assembling-the-scope-for-a-run).
   Note unavailable evidence. If no selected source is readable, stop at
   diagnosis. Reconnection alone must not assert that a new version was applied.
2. Compare by convention. Where only the Standard changed, offer adoption.
   Where only the project changed, default to local retention. Where both
   diverge, show the conflict and defer until resolved. Skip equivalent changes.
   A missing local file may reflect selective adoption. Never restore it blindly.
3. In the [update plan](../assets/templates/update-plan.md) record retained
   local rules separately from retained inspection paths. Carry old-only paths
   with source/ref per [marker rules](scope.md#project-marker). Name any
   retirement decision explicitly. Report unknown provenance without inventing
   it. Hold marker writes that would erase unresolved retained entries.
4. For audit input, verify report identity, item ID, target, evidence, risk
   and current files. Route only Project items here. Follow [shared application](apply.md)
   including its removal gate, then verify retained paths and local exceptions.
