# Independent final review

Use this protocol only for the entire delivered feature. Verify the completion evidence before starting a specialist review, even on direct invocation. If any approved scenario, implementation, refactoring, or required check remains open, return **Not ready** with the outstanding item. If completion is unclear, return **Incomplete** with the missing evidence. Skip explicit deferrals and optional checks. A requirement silently lost from an otherwise completed plan is a potential finding.

When a role is disabled in the [reviewer settings](reviewer-settings.md), the main agent carries out that check locally and records it as local. Never launch a disabled subagent. For an enabled role, work independently on the supplied revision and relevant working tree changes. Read the feature plan, linked decisions, implementation, tests, and recorded results as needed. Follow the [documentation standards](../../collaborative-tdd/references/documentation-standards.md). Treat recorded evidence and your own observations separately. Keep all files untouched. Do not run tests, install tools, execute project code, spawn agents, make approvals, or contact the developer. Return your report to the coordinator.

Focus on acceptance blockers in your assigned scope. Exclude unrelated legacy issues, explicitly deferred outcomes, optional cleanup, and speculation. Number every finding within your report. For each, give the criterion or contract, full claim, exact file and line or test identifier, triggering example, consequence, and smallest correction or verification. Preserve distinct findings even when they share a cause. State what you inspected, the finding count, and one outcome:

- **Blocked** with evidence for each finding.
- **Clear** when the assigned checks are complete and no blocker is supported.
- **Incomplete** when missing evidence prevents a reliable conclusion. Identify the specific gap and any already confirmed blockers.

Return all findings to the coordinator for presentation to the developer. Never close or dismiss a finding on the developer's behalf. Never infer developer acceptance from a passing test or approve the feature yourself.
