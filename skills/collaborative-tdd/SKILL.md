---
name: collaborative-tdd
description: Implement a developer-selected acceptance scenario from an approved plan using collaborative Red–Green–Refactor. Use to start or resume an approved TDD slice, verify its tests, and bring the implementation back for human acceptance.
---

# Run a collaborative TDD slice

Implement the selected scenario or approved group one executable test at a time. The developer owns acceptance criteria, design choices, scope changes, and slice acceptance. Carry out routine work inside those approvals. Bring each new decision to the developer with a recommendation, a concrete reason or counterexample, and the choice that needs approval.

Read the shared [implementation standards](references/implementation-standards.md) before proposing file placement or production design. End each reply with the decision you need from the developer or one concrete suggested next step.

## Workflow

1. **Confirm the handoff.** Open the feature-named plan file. Identify the approved numbered criteria, selected scenarios and order, scope, and deferred or interface-only work. If the approved plan exists only in conversation, save it to the target repository using `plan-change`'s file convention before writing tests. If approvals or selection are missing, return to `plan-change` for those decisions. On resume, compare the plan's last evidence with the current tests and diff.
2. **Establish Red.** Put one automated test in the repository's existing test structure and run it against the observable boundary. Confirm it fails because the agreed behavior is absent or wrong. Show the scenario, assertion, command, and failure. Propose the smallest implementation, with the relevant production files and what each will own. Wait for approval of the Red evidence and design before changing production behavior.
3. **Make Green.** Apply the smallest approved change in the appropriate production files. Preserve the approved assertion. Run the same test and relevant checks. As soon as they pass, update the plan with the test evidence and check off each scenario verified by that run. Check off its numbered criterion only when every required scenario for it has been verified. Record human acceptance separately.
4. **Refactor when justified.** Use the passing tests while simplifying the current slice. Get approval for new design decisions and rerun affected tests. If verification fails or a scenario changes, reopen the affected plan checkboxes. For a refactor-only slice, establish characterization coverage first. Any intended change in behavior starts with Red.
5. **Review and close.** Show the plan, checked criteria, diff, Red and Green results, and work still pending. Confirm the test rejects a plausible wrong implementation and that the diff respects scope and design standards. Repeat in order within the approved group. Ask for slice acceptance and record it in the plan when given. Starting another slice requires a separate selection.

## Pause for a design decision at any phase

Use [design discovery](../design-discovery/SKILL.md) whenever TDD exposes a material choice about a flow, responsibility, interface, or dependency. If the current test, edit, or result depends on the new choice, pause immediately before relying on it. If the current action was already approved and can finish independently, finish only that action, such as a test run, and pause before starting the next action or phase.

Record the pending choice, current phase, and last verified result in the feature plan. Put a Mermaid sequence or class diagram of the proposed design in both the plan and the reply. Explain the reason and the main trade-off, then end the reply with a specific approval question. Wait for the developer's decision before applying that design or advancing the workflow. Resume from the recorded phase after approval. If the decision changes agreed behavior, reopen the criterion and establish a fresh Red for the revised scenario.

## Update the plan during development

When a new edge case or constraint surfaces, record it under open questions in the same feature file immediately. Include the affected criterion, the concrete scenario, and its impact. Propose adding it, adjusting the approved criterion, or deferring it. Wait for the developer's decision before changing approved requirements or implementing the new case. If the finding blocks the active scenario, stop there. Otherwise, keep the active slice scoped to its approved behavior. After an approved change to the expected behavior, update the checklist and establish a fresh Red on pre-implementation code in isolation.

## Stop and diagnose

- A test that already passes may reveal existing support or a weak assertion. Check which is true and report the evidence. Ask whether to accept verified existing behavior or revise the test. Do not manufacture a failure.
- A broken runner, failing fixture, unrelated regression, or compilation error alone does not establish behavioral Red. Diagnose the blocker. If the test requires a seam or an undeclared contract to run, get separate approval for the minimum enablement and then demonstrate Red. Keep enablement separate from the behavior under test.
- Keep the patch inside the current slice. Before adding an external dependency, implementing a new external interface, or widening the change, get the developer's approval. If the developer approves only a contract, keep production wiring and integration open. A test double establishes behavior against the contract only. Leave scenarios requiring the real integration pending.

