---
name: plan-change
description: Build and review an acceptance test plan with the developer for a feature or bug fix. Use for acceptance criteria, scenario checklists, edge-case review, and choosing the first TDD scenario. Hand approved scenarios to collaborative-tdd for implementation.
---

# Plan a change

Work with the developer to decide what the software should do and how to tell that it does. Read existing code, callers, tests, and project guidance as needed. Keep executable tests and production edits out of this planning phase.

## Workflow

1. **Understand the request.** Restate the desired outcome and the proposed mechanism separately. Check the relevant evidence. Challenge an assumption when a counterexample, existing contract, or simpler approach changes the choice. If the expected outcome is unclear, explain the consequence and ask the developer to decide it. Describe the proposed scope and surface dependencies or constraints that could change it.
2. **Agree on acceptance criteria.** Draft observable criteria with the developer. Use concrete inputs, states, and outcomes. Record each material choice and its reason. Treat a candidate expected result as an open question until the developer confirms it. An earlier explicit decision still applies when the evidence and scope match.
3. **Build the checklist.** Give each criterion one or more named acceptance tests. Keep the criterion, test name, and scenario on distinct lines, even when a criterion has just one test and scenario. Give each scenario a checkbox, starting state, action, and expected result. Include relevant existing behavior that the change must preserve. Name the tests by behavior and leave technical design open where the scenario can express the outcome without it.
4. **Review the completed plan.** Compare the full checklist against the request, existing behavior, and relevant boundaries. Look for a missing ordinary case, an ambiguous outcome, a failure or boundary case, and a plausible regression where each could matter. If you find a gap, show the affected criterion, a concrete example, and the consequence. Ask the developer to add the case, revise the criterion, or defer it explicitly. Update and recheck the affected criteria. In the handoff, state what the review found and how each gap was resolved or deferred. Wait for those decisions before recommending a start.
5. **Recommend a starting point.** After the review is clear, recommend one scenario or a small group with a shared behavior. Say what it will prove or teach and why it comes first. Name and order the scenarios in a group. Ask the developer to approve the checklist and select the starting point. Stop at planning and make the approved handoff available to `collaborative-tdd` when the developer asks to begin.

## Plan format

Use a compact checklist in the conversation or the project's existing planning artifact. Capture only decisions relevant to this change.

```markdown
Goal and scope

- Criterion — observable outcome
  - Acceptance test — behavior it verifies
    - [ ] Scenario — starting state, action, expected result

Reviewed decisions, deferred cases, and external contracts

Recommended starting scenario or ordered group and reason

Developer approval and selected starting point, once given
```
