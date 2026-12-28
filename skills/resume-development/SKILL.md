---
name: resume-development
description: Recover a feature's last verified development state from its plan, code, Git changes, and test evidence. Use after an interruption, handoff, or new chat, or when asked where work stopped. Skip fresh starts and routine steps within an active slice.
---

# Resume development

Use the [documentation standards](../collaborative-tdd/references/documentation-standards.md) to recover the exact next action without changing the project. Keep the feature plan as the single handoff. A checkpoint records what the previous session believed. Verify it before relying on it.

## Recover the state

1. **Locate the feature.** Follow the developer's plan path or feature name. Look for `docs/features/<feature>.md` or `docs/features/<feature>/plan.md`. Consult legacy plans such as `plans/<feature>.md` read-only. Use relevant changes to disambiguate. If multiple features still fit, list the candidates and ask which to resume. If the plan is missing, request its location or use [plan-change](../plan-change/SKILL.md) to restore it from confirmed decisions before implementation. Never infer approval from code.
2. **Read the whole plan.** Follow the plan's relative links to the current design and relevant decisions. Distinguish proposals, superseded choices, and approved decisions. Identify the goal, approved scope, numbered criteria, selected scenarios and order, deferred work, unresolved questions, and last recorded action. Check the development state against the checklist, decisions, diagrams, test results, and available developer messages. Resolve [collaboration modes](../collaborative-tdd/references/collaboration-modes.md) from current settings. Compare with the recorded mode and recover any unanswered questions before applying a delegation. Older plans may lack a checkpoint. Recover only what the evidence supports and label gaps.
3. **Inspect what exists.** Compare the relevant implementation and test assertions with the recorded scenario. Where Git is available, inspect the branch, status, staged and unstaged changes, relevant untracked files, and commits since the recorded revision if known. A clean working tree can still differ from the last verified revision. Separate unrelated changes. If history or files are unavailable, identify what remains unverified.
4. **Reconcile evidence.** Distinguish recorded runs from current observations. Match the test, command, assertion, expected and observed results, and relevant code versions where available. Report any discrepancy with its location and consequence. If a changed check or implementation makes a result stale, leave current verification open and propose the smallest relevant check. Preserve the original record. Use the [shared standards](../collaborative-tdd/references/implementation-standards.md) for material scope or design conflicts.
5. **Identify the next action.** Stay with the selected scenario and the earliest unresolved prerequisite affecting it. Preserve explicit approvals within their original scope. Reopen only a decision affected by conflicting evidence, a changed requirement, or a changed design. A request to resume alone grants no pending approval.

## Decide where to return

| Evidence | Next action |
| --- | --- |
| Scope, behavior, or a required human scenario selection is unresolved | Return the specific choice to [plan-change](../plan-change/SKILL.md). Keep deferred work out of the active slice. |
| A technology or installation decision is pending | Use [select-technology](../select-technology/SKILL.md) for just the outstanding decision. |
| A new production boundary or material design choice is unsettled | Return to [design-discovery](../design-discovery/SKILL.md) with the diagram and pending question. Preserve interface-only limits. |
| Setup failed or Red lacks behavioral evidence | Resume setup or Red in [collaborative-tdd](../collaborative-tdd/SKILL.md). A missing module or a passing test today cannot establish historical Red. |
| The expected behavioral assertion failed and still applies | Preserve a pending Green question. Otherwise apply `green` to the smallest change if still outstanding. If already authorized, identify the remaining implementation or verification step. |
| A later change regressed previously verified behavior | Flag affected checks and sign-off as stale. Keep the approved requirement. Green permission covered the completed change only. Re-establish behavioral Red for the regression and apply the current `green` rule before repair. |
| Implementation or refactoring is partially complete | Inspect the existing work before proposing further edits. Verify outstanding checks, preserve passing scenarios, and distinguish test results from human acceptance. |
| Final review has open findings | Recover every ID, source, claim, assessment, and human decision from the plan and available reports or conversation. Return to the [findings discussion](../review-feature/SKILL.md#wait-for-human-decisions) with unanswered IDs. If the plan still says pending and earlier reports or decisions are unavailable, ask for the missing handoff before repeating reviews or acting. Never treat a proposed dismissal as settled. |
| The selected slice is finished | Check the entire approved scope. Recover pending decisions. For remaining groups apply `accept_group` and `select_group` under the current mode. Only a complete feature is eligible for [review-feature](../review-feature/SKILL.md). Check the reviewed revision, [effective settings](../review-feature/references/reviewer-settings.md), and outcomes. Count locally reviewed disabled roles as completed. Resume only authorized missing reviews through the coordinator. Preserve a previously completed review and outstanding sign-off, including older plans without individual reviewer statuses. |
| The feature was accepted | Check its entry in `docs/overview.md`. If missing or stale, identify the pending documentation step in `collaborative-tdd`. Keep status requests read-only. |

## Hand back

State the effective mode and source. Link the plan and summarize verified versus planned progress, active criterion and scenario, phase, last result, relevant approvals, deferrals, and blockers. If counts are uncertain, label recorded totals separately. Lead with any conflict that changes the next step. End with one precise decision question or concrete next action.

For a status request, stop here. Recovery itself edits no files, runs no tests, and advances no phase. If the developer also requested continued work, state the recovered position first, then hand off to the owning skill for the authorized action. Do not repeat an approval or restart a completed step. Keep any pending decision visible and wait before dependent work.
