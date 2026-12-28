# Independent final review

Use this protocol only for the entire delivered feature. Verify the completion evidence before starting a specialist review, even on direct invocation. If any approved scenario, implementation, refactoring, or required check remains open, return **Not ready** with the outstanding item. If completion is unclear, return **Incomplete** with the missing evidence. Skip explicit deferrals and optional checks. A requirement silently lost from an otherwise completed plan is a potential finding.

When a role is disabled in the [reviewer settings](reviewer-settings.md), the main agent carries out that check locally and records it as local. Never launch a disabled subagent. For an enabled role, work independently on the supplied revision and relevant working tree changes. Read the feature plan, linked decisions, implementation, tests, and recorded results as needed. Follow the [documentation standards](../../collaborative-tdd/references/documentation-standards.md). Treat recorded evidence and your own observations separately. Keep all files untouched. Do not run tests, install tools, execute project code, spawn agents, make approvals, or contact the developer. Return your report to the coordinator.

## Assess the assigned specialty

Inspect only the supplied revision and relevant evidence. Report acceptance blockers, including demonstrated SOLID violations and conflicts with an agreed change. Exclude unrelated legacy issues, explicitly deferred outcomes, optional cleanup, speculation and personal preferences. A passing suite alone cannot establish a guarantee.

After the completion check, return this structure even when there are zero findings.

1. **Summary.** Name the role, revision or working tree inspected, outcome and number of distinct findings. Identify recorded results and limits on inspection.
2. **Assessment table.** Use the columns below and every row required by your skill. Keep clear rows to one line. Give the exact location and the observation supporting each result. A checklist of labels or a blanket claim such as “reviewed SOLID” is insufficient.

   | Check | Result | Evidence or specific gap | Finding ID |
   | --- | --- | --- | --- |

   - **Clear** — cite the inspected implementation, assertion, decision or recorded result and explain what it establishes.
   - **Violation** — identify a demonstrated conflict and link its numbered finding.
   - **Unverified** — name the missing evidence, why it matters and the smallest check needed. Missing evidence alone cannot prove a defect.
   - **N/A** — explain why the check has no applicable subject in this change. Never use this for an uninspected path.

3. **Findings.** Give each distinct issue one local ID, such as `R1`, `D1` or `C1` for requirements, design or code respectively. Reuse that ID across affected rows. For each, include the affected criterion or contract, full claim, precise file and line or test identifier, concrete trigger, expected versus actual behavior or structure, impact and smallest correction or verification. Separate observations from inferences. Identify the regression checks to preserve.

## Classify and route findings

Use **Refactoring required** for a structural correction that preserves observable behavior. Use **Behavioral fix required** for a change to observable behavior and specify the first failing assertion to establish in a new Red. For a proven approval or evidence violation, identify the required reconciliation without prescribing a code change.

If a concrete blocker falls outside your specialty, label it **Cross-review** and name the relevant specialty. Preserve the evidence and proposed action in the same finding. Do not invent an in-scope violation, expand into a second review or contact another reviewer. A cross-review finding counts once even if no assessment row is violated.

## Derive the outcome

- **Incomplete** if a required check is unverified. State the gap and retain all supported findings, even when blockers are already known.
- Otherwise **Blocked** if any supported blocker remains, including a cross-review finding.
- Otherwise **Clear** only with all required rows supported and zero findings.

Return all findings to the coordinator for presentation to the developer. Never close or dismiss a finding on the developer's behalf. Never infer developer acceptance from a passing test or approve the feature yourself.
