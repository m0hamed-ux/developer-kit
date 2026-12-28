---
name: review-feature
description: Coordinate configurable independent subagent reviews of an entire finished feature and report critical blockers before sign-off. Run once at feature completion or on explicit review of a completed feature. Skip planning, design exploration, and individual TDD slices.
---

# Review a finished feature

This is a read-only discussion before final sign-off. Keep all files untouched. Apply the [documentation standards](../collaborative-tdd/references/documentation-standards.md) only to critical omissions or contradictions that misrepresent delivery. The overview update belongs to `collaborative-tdd` after human acceptance. Its absence before sign-off is expected. Leave fixes, new requirements, and design work to a separate developer decision.

## Confirm full completion before delegation

Check the whole approved plan, including other scenario groups. Every in-scope scenario, implementation step, refactoring task, and required check must be complete. Exclude explicit deferrals and optional checks. If work remains, identify the next unfinished item and return without spawning anyone. If completion is unclear, ask for the missing evidence first. A passing slice, design approval, or refactoring checkpoint never triggers these reviewers.

Run once for the finished feature before sign-off. Reuse a completed review on status, resume, and acceptance replies. Resume only unfinished reviewer work for the same revision. A newly completed revision after material changes or an explicit request to repeat a finished review can start a fresh round.

## Select reviewers

Read [reviewer settings](references/reviewer-settings.md) and resolve project defaults and feature overrides before delegation. If settings or the plan are ambiguous, stop and identify the gap. If completion metadata is missing or inconsistent, return to the owning workflow for reconciliation. Keep this review read-only.

Evaluate each disabled specialty yourself using its linked skill and the same evidence rules. With all reviewers off, perform the full final review locally without spawning anyone. Distinguish local checks from independent reports. Never silently substitute a local check for an enabled reviewer that failed to run.

## Delegate independent reviews

1. Prepare a neutral handoff with the original request, explicit scope changes and deferrals, feature plan path, relevant decisions and diagrams, delivered revision including working tree changes, and test evidence. Include the basis for full completion. Use paths where possible. Omit your verdict and other reviewers' conclusions.
2. Spawn one separate subagent for each enabled row below. Begin each message with the exact [dispatch header](references/reviewer-settings.md#reviewer-dispatch) for the role and feature. Use fresh contexts without the implementation conversation where supported. Run them in parallel when capacity allows, otherwise in sequence. Explicitly instruct each agent to read its own linked `SKILL.md` and follow the [reviewer protocol](references/reviewer-protocol.md). Resolve paths relative to this installed skill and pass the absolute paths to the subagent. Require read-only inspection and a report back to you. No further delegation.
3. Wait for every enabled report and all local checks before sign-off. Retry a missing role only after resolving the cause. Respect hook denials. If delegation is unavailable, a role remains incomplete, or evidence is missing, disclose the gap and report any verified blockers. Do not claim independent review or request acceptance of a partially reviewed feature.

| Subagent | Explicit skill | Assignment |
| --- | --- | --- |
| Requirements reviewer | [`$developer-kit:requirements-reviewer`](../requirements-reviewer/SKILL.md) | Compare the request and approved outcomes with delivery and test evidence. |
| Design reviewer | [`$developer-kit:design-reviewer`](../design-reviewer/SKILL.md) | Trace actual boundaries, contracts, decisions, and known future changes. |
| Refactoring checker | [`$developer-kit:refactoring-checker`](../refactoring-checker/SKILL.md) | Inspect the implementation and tests for SOLID and consequential clean-code defects. |

## Return one decision

Verify each claim against the actual artifacts and [required design checks](../collaborative-tdd/references/implementation-standards.md). Resolve disagreements using evidence, without voting. Group repeated findings by root cause. Keep confirmed SOLID violations and conflicts with known requirements blocking even with passing tests. Exclude unsupported claims, preferences, speculative risks, and optional improvements.

For each blocker, name the requirement or contract, triggering example, evidence location, impact, and smallest correction or verification. End with one question about the most consequential decision or missing evidence. Wait for the developer before any follow-up work. Only after all enabled reviews and local checks finish and no blockers remain, use just “No critical findings” and one feature acceptance question. Leave recording the result and acceptance to `collaborative-tdd`.
