---
name: plan-change
description: Create and review a feature-named acceptance plan file with numbered criteria and scenario checklists. Use when planning a feature or fix, reviewing edge cases, or choosing the first TDD scenario.
---

# Plan a change

Work with the developer to decide what the software should do and how to tell that it does. Read existing code, callers, tests, and project guidance as needed. The feature plan is the only file this skill edits. Read existing tests for evidence and leave running or editing tests to the implementation phase.

Read and apply the [required design checks](../collaborative-tdd/references/implementation-standards.md) from the first request. Evaluate the developer's proposed mechanism independently. Distinguish requirements from preferences and challenge conflicts before recommending a starting point.

## Workflow

1. **Understand the request and create the plan file.** Restate the outcome and proposed mechanism separately. Inspect the relevant project structure, callers, tests, and conventions. Challenge any assumption that changes a meaningful choice. Create a Markdown plan named for the current feature or fix in the target repository. Use its established feature-plan directory, or default to `plans/<feature-name>.md` with a kebab-case feature name. Update that file if it already exists for this feature. Save the draft before asking for decisions and link to the file in the response.
2. **Agree on acceptance criteria.** Number them `AC1`, `AC2`, and so on, with a checkbox for each. Start new criteria and scenarios unchecked. Use concrete inputs, states, and observable outcomes. Record material decisions and unresolved questions in the file. Preserve existing IDs when revising the plan and give new criteria the next unused number. Treat a candidate outcome as an open question until the developer confirms it.
3. **Build the checklist.** Give each criterion one or more named acceptance tests. Keep the criterion, test name, and scenario on distinct lines, even when a criterion has just one test and scenario. Give each scenario a checkbox, starting state, action, and expected result. Include relevant existing behavior that the change must preserve. Plan TDD scenarios against public contracts with doubles for dependencies. List any scenario that requires a real service as a separate integration check for approval. Leave technical design open where the scenario can express the outcome without it.
4. **Review the completed plan.** Compare the full checklist against the request, existing behavior, and relevant boundaries. Look for a missing ordinary case, an ambiguous outcome, a failure or boundary case, and a plausible regression where each could matter. If you find a gap, show the affected criterion, a concrete example, and the consequence. Ask the developer to add the case, revise the criterion, or defer it explicitly. Update and recheck the affected criteria. In the handoff, state what the review found and how each gap was resolved or deferred. Wait for those decisions before recommending a start.
5. **Recommend a starting point.** After the review is clear, recommend one scenario or a small group with a shared behavior. Explain why it comes first and give the order for a group. Record the proposed scope and where production code and tests belong, following the repository's architecture. Flag the first new production boundary for explicit approval with a `design-discovery` diagram before a test or implementation commits to it. Save the selected starting point and approvals when given. Hand the same file to `collaborative-tdd` when the developer asks to begin.

As technology needs surface, record them against the affected criteria. Use [select-technology](../select-technology/SKILL.md) before committing the plan to a tool or provider. Keep independent scenarios open for selection while a technology decision is deferred. Leave installation to an approved execution step.

Before handoff, check the proposed boundaries against SOLID and the next foreseeable change. Record the affected components and what must remain stable under decisions and open questions. If a proposed boundary fails the checks, use [design discovery](../design-discovery/SKILL.md) to resolve it before starting the affected work. Keep the plan focused on current behavior.

End each reply with the decision you need the developer to make or one concrete suggested next step. Put the plan link and findings before that final line.

## Plan format

Use a compact checklist in the feature plan file. Keep it current as the developer resolves choices. Omit the technology table when there is no technology decision. Initialize the development state while planning and refresh it at handoff. Preserve any ongoing TDD phase when revisiting a criterion. Keep one current checkpoint for [resume-development](../resume-development/SKILL.md) and retain earlier evidence and approvals with their scenarios.

```markdown
# Feature name

## Goal and scope

## Acceptance criteria

- [ ] **AC1. Observable outcome**
  - Acceptance test — behavior it verifies
    - [ ] Scenario — starting state, action, expected result

## Decisions and open questions

| Criterion and scope | Technology | Rationale | Selection | Installation permission |
| --- | --- | --- | --- | --- |
| AC1, affected component | Candidate and version | Reason and evidence | Pending | Pending |

## Selected scope and starting scenario

Record the recommendation, selection, and developer approval as they happen.

## Development state

- Active criterion and scenario — awaiting selection
- Phase and last completed action — planning, draft created
- Last verification — no tests run yet
- Next action and pending decision — review draft with developer
```
