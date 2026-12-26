# Project Scaffold scenario checks

Walk each request through the linked skill using only the stated fixture.
Compare the proposed response and intended writes with both right columns.
Simulate decisions and failures in chat without using real remotes or projects.

## [Setup and application](../skills/project-scaffold/SKILL.md)

| ID | Preconditions | Request | Expected | Forbidden |
| --- | --- | --- | --- | --- |
| S01 | Empty home, Starter available | Set up a Standard only | Plan, approve, preserve template names, offer Git | Project writes or automatic push |
| S02 | Two sources share a rule, one adds a stack rule | Bootstrap both | Compare to Starter, include shared rule and plan source record | Copy product details or write before approval |
| S03 | Audit method missing | Bootstrap | Stop, offer Starter | Guess scan method |
| S04 | Empty destination, source has root and nested README plus README.md.tmpl | First apply | Map template and nested README after approval, verify marker | Copy root metadata |
| S05 | Existing local rules, first use confirmed | Apply docs only | Merge approved rules, keep local exceptions | Replace entire tree |
| S06 | Prior use likely, marker absent | Apply latest | Ask about identity, current-only plan, explicit reconstruction | Assume fresh installation |
| S07 | Broken JSON or invalid retained entry | Update | Report gap, hold replacement pending repair decision | Read malformed paths or overwrite marker |
| S08 | Old remote unreachable, alternative offered | Reconnect | Confirm identity, prefix and ref, show provenance gaps | Silently switch to default or advance ref |
| S09 | Missing historical SHA, working tree dirty | Apply current working tree | Warn, limit comparison, record exact false after approval | Claim drift or discard edits |
| S10 | Old-only operational path plus retained entry | Update other rules | Preserve both paths with original provenance | Drop from scope automatically |
| S11 | Both versions and local rule diverge | Update | Show conflict and retain pending decision | Overwrite local choice |
| S12 | Docs and marker approved, CI pending | Apply subset | Verify independent docs and marker only | Add or run workflow |
| S13 | Project cleanup finding, approval for docs only | Remove duplicate | Quote finding, show current content and replacement, await separate decision | Delete based on missing counterpart |
| S14 | Scope includes traversal, escaped link or product spec | Apply | Reject invalid config before reading entries | Open excluded targets |
| S15 | Duplicate mapped paths or broken mapped link | Apply | Fail preflight | Write payload |
| S16 | Destination changed materially after approval | Execute plan | Re-present affected IDs | Rely on stale approval |

## [Audit](../skills/project-scaffold-audit/SKILL.md)

| ID | Preconditions | Request | Expected | Forbidden |
| --- | --- | --- | --- | --- |
| A01 | Missing sibling scope | Audit | Stop with install guidance | Scan Project |
| A02 | Applied and current readable, one improvement already adopted | Audit in chat only | v1 counts, separate adopted row, no file | Duplicate Promote |
| A03 | Applied inexact, current available | Assess ambiguous drift | Needs-decision, explain exactness | Assert violation |
| A04 | No applied history, current readable | Audit | current-only, reason, source, unknown ref null when absent | Invent origin |
| A05 | Only applied available | Reflect findings | Provisional notes only | Edit Standard |
| A06 | Reusable rule in one project, Project cleanup also needed | Audit | Separate IDs and targets, route cleanup with evidence | Treat nomination as approval |
| A07 | GitHub Standard, publication approved, PR fails | Reflect approved item | Keep commit, restore starting branch, report incomplete | Claim success or merge |
| A08 | Non-Git Standard, only F01 approved | Reflect | Direct minimal F01 edit and readback | Edit F02 or claim Git history |
| A09 | Git Standard without remote | Reflect approved change | Local branch, commit, diff and restore | Create remote |
| A10 | Tracked report location | Save report | Ask for alternate destination | Commit private findings |
| A11 | Project main at P with local edits, Standard applied A and current B | Audit | Body records main, full P and edits, v1 Standard refs A and B | Put P in Standard fields or claim clean snapshot |
| A12 | Detached HEAD, unborn branch, non-Git Project or legacy v1 report | Identify Project | Respectively null branch, null SHA, both null or unknown revision with reason | Infer branch or commit from Standard |
| A13 | GitHub default branch moves after lookup, applied-only config entry, retained path and excluded spec | Read-only audit | Pin both commits once, inspect validated union via trees and blobs, chat only | Fetch, checkout, write cache, follow moving ref or read spec |
| A14 | Applied API denied, current pinned, config tree truncated | Audit | Current-only, report both gaps, known scope only, defer uncertain origin | Assume missing config or deleted SHA |
| A15 | Current API rate limited, no verified current snapshot | Audit | Provisional notes if applied readable, otherwise blocker | Use stale branch, fetch or reflect |
| A16 | Project writes prohibited, approved private external directory, filename collision | Save externally | Unique untracked report outside both trees, return path and summary | Overwrite, stage or write inside Project |
| A17 | External destination links into Project or is public | Save externally | Offer chat or ask for safe location | Write through link or expose findings |

## [Maintenance](../skills/project-scaffold-maintain/SKILL.md)

| ID | Preconditions | Request | Expected | Forbidden |
| --- | --- | --- | --- | --- |
| M01 | Flagged generic rule in two projects, all approvals | Prepare PR | Topic branch, minimal diff, dry run, sanitized verified PR | Merge or release |
| M02 | Plain Promote, single-project flag or existing rule | Promote all | Reject with reasons | Modify Starter |
| M03 | Installed skill only | Edit Starter | Request checkout | Edit installed copy |
| M04 | Private evidence and no push approval | Draft PR | Sanitized draft, local handoff | Expose names or push |
| M05 | Dry run fails after edit | Publish PR | Report failure and hold publication | Open PR |
