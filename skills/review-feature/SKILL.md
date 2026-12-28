---
name: review-feature
description: Coordinate final feature reviews, present every finding and assessment, and wait for developer decisions. Use at full feature completion or to discuss its review findings. Skip planning, design exploration, and individual TDD slices.
---

# Review a finished feature

This is a read-only discussion before final sign-off. Keep all files untouched. Apply the [documentation standards](../collaborative-tdd/references/documentation-standards.md) only to critical omissions or contradictions that misrepresent delivery. The overview update belongs to `collaborative-tdd` after human acceptance. Its absence before sign-off is expected. Leave fixes, new requirements, and design work to a separate developer decision.

## Confirm full completion before delegation

Check the whole approved plan, including other scenario groups. Every in-scope scenario, implementation step, refactoring task, and required check must be complete. Exclude explicit deferrals and optional checks. If work remains, identify the next unfinished item and return without spawning anyone. If completion is unclear, ask for the missing evidence first. A passing slice, design approval, or refactoring checkpoint never triggers these reviewers.

Run once for the finished feature before sign-off. When reports already exist, resume their discussion using the same IDs. A new review cannot erase an unanswered finding. Start another round only for a newly completed revision after material changes or an explicit repeat request.

## Select reviewers

Read [reviewer settings](references/reviewer-settings.md) and resolve project defaults and feature overrides before delegation. If settings or the plan are ambiguous, stop and identify the gap. If completion metadata is missing or inconsistent, return to the owning workflow for reconciliation. Keep this review read-only.

Evaluate each disabled specialty yourself using its linked skill and the same evidence rules. With all reviewers off, perform the full final review locally without spawning anyone. Distinguish local checks from independent reports. Never silently substitute a local check for an enabled reviewer that failed to run.

## Delegate independent reviews

1. Prepare a neutral handoff with the original request, explicit scope changes and deferrals, feature plan path, relevant decisions and diagrams, delivered revision including working tree changes, and test evidence. Include the basis for full completion. Use paths where possible. Omit your verdict and other reviewers' conclusions.
2. Spawn one separate subagent for each enabled row below. Begin each message with the exact [dispatch header](references/reviewer-settings.md#reviewer-dispatch) for the role and feature. Use fresh contexts without the implementation conversation where supported. Run them in parallel when capacity allows, otherwise in sequence. Explicitly instruct each agent to read its own linked `SKILL.md` and follow the [reviewer protocol](references/reviewer-protocol.md). Resolve paths relative to this installed skill and pass the absolute paths to the subagent. Require read-only inspection and a report back to you. No further delegation.
3. Collect each enabled report and all local checks. Respect hook denials. Check each report against its role's required rows and the [reviewer protocol](references/reviewer-protocol.md). Verify cited observations, row results, finding IDs and counts. A blanket assurance, missing required row, unsupported conclusion or inconsistent count makes that check incomplete. Preserve the reported outcome and identify the gap separately. Present every finding already received and wait for the developer before follow-up checks. Never request acceptance of a partially reviewed feature.

| Subagent | Explicit skill | Assignment |
| --- | --- | --- |
| Requirements reviewer | [`$developer-kit:requirements-reviewer`](../requirements-reviewer/SKILL.md) | Compare the request and approved outcomes with delivery and test evidence. |
| Design reviewer | [`$developer-kit:design-reviewer`](../design-reviewer/SKILL.md) | Trace actual boundaries, contracts, decisions, and known future changes. |
| Refactoring checker | [`$developer-kit:refactoring-checker`](../refactoring-checker/SKILL.md) | Inspect the implementation and tests for SOLID and consequential clean-code defects. |

## Present every finding to the developer

1. List each specialty, whether delegated or local, its review status and its finding count. Show each role's compact assessment table, even for a clear review. Preserve evidence references and gaps. Include missing reports. Once a finding is raised, show it even if it appears unsupported, out of scope, duplicated or minor.
2. Give **every** reported finding a stable ID such as `F1`. Preserve its reviewer and original ID, classification, cross-review destination if any, affected criterion or contract, full claim, triggering example, file and line or test reference, impact and proposed correction or verification. Mark missing details explicitly. Attribute your own findings separately. Multiple table rows or a referral citing the same source ID count once. Independent reports of the same defect retain separate IDs. Cross-reference them and distinguish report counts from distinct defects. Reconcile the displayed IDs with the per-reviewer counts before replying.
3. Assess each item against the artifacts and [required design checks](../collaborative-tdd/references/implementation-standards.md). Keep the reviewer's evidence separate from your assessment. Use **Confirmed** with supporting evidence, **Recommend dismissal** with specific counterevidence, or **Unresolved** with what is missing. Show conflicting accounts. Label the human decision **Pending** for every new ID. Only the developer can dismiss a finding.
4. Deliver the full findings in the reply, including proposed dismissals. Even if you disagree with every finding, end with a question asking the developer how to handle the IDs. Stop there. For an incomplete review with no findings, ask for the specific missing evidence or authorization to complete the check. Use “No critical findings” and one acceptance question only when all checks finished with zero findings.

## Wait for human decisions

Keep the discussion read-only. Before the developer responds, do not change files or status, run tests, start fixes, retry reviews, defer, dismiss, or close findings. Never infer consent from silence, a general acknowledgment, agreement that a defect exists, or a request for sign-off.

Discuss the evidence and keep the developer's decision separate from your recommendation. Accept explicit decisions by ID or clearly identified group. Leave unanswered or ambiguous items pending. Hand off only authorized actions to the owning skill. Every mode requires human decisions on findings and final acceptance. Authorized fixes return to the active TDD mode with scope, design and behavioral Red requirements intact. If a proposed dismissal conflicts with a demonstrated SOLID violation or known requirement, explain the conflict and keep it blocking until resolved.

Ask for feature acceptance separately only once all reports are complete, every finding has a human decision, and all required corrections and checks are verified. Preserve all findings and decisions in the TDD handoff, including dismissed ones.
