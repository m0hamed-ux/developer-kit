---
name: review-feature
description: Review a finished feature for critical omissions and failures across the complete implementation. Run once at feature completion or on explicit review of a completed feature. Skip planning, design exploration, and individual TDD slices.
---

# Review a finished feature

This is a read-only discussion before final sign-off. Keep all files untouched. Apply the [documentation standards](../collaborative-tdd/references/documentation-standards.md) only to critical omissions or contradictions that misrepresent delivery. The overview update belongs to `collaborative-tdd` after human acceptance. Its absence before sign-off is expected. Leave fixes, new requirements, and design work to a separate developer decision.

## Workflow

1. **Confirm completion.** Start only when the entire approved feature has been delivered for review. If an in-scope scenario, implementation step, or required check is still in progress, stop at the current workflow step. If completion is unclear, ask which work remains. Explicitly deferred work and optional checks fall outside the completion gate.
2. **Reconcile the original request with delivery.** Read the original goal, approved scope changes, criteria, decisions, implementation, and test evidence. Look for requirements silently lost between the request and the checklist. Trace the full behavior across the actual entry points and component boundaries. Check consequential edge cases, failure paths, and regressions that passing isolated tests could miss. Honor explicit deferrals. Treat mocks as evidence only for the contract they exercise.
3. **Keep only critical findings.** Report an issue only if you can identify a concrete failure or omission, cite evidence, and explain why it blocks acceptance. Examples include a missing required outcome, a supported path that loses data or duplicates a consequential action, or a mandatory guarantee claimed without the required verification. Use the [shared design checks](../collaborative-tdd/references/implementation-standards.md) to assess impact. Omit speculative risks, optional improvements, style preferences, and general architecture advice.
4. **Discuss the decision.** Group findings by root cause. For each, name the affected requirement, triggering scenario, evidence location, consequence, and smallest correction or verification needed. End with one decision question about the most consequential blocker. Wait for the developer before starting any follow-up work.

If evidence needed to judge a critical requirement is missing, identify it and ask for it. For a clear review, use only “No critical findings” and one feature acceptance question. Leave the checklist, test history, and deferred work in the feature plan.
