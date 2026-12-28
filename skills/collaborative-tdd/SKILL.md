---
name: collaborative-tdd
description: Implement a developer-selected acceptance scenario from an approved plan using collaborative Red–Green–Refactor. Use to execute an approved TDD slice, verify its tests, and bring the implementation back for human acceptance. Use resume-development first for interrupted work.
---

# Run a collaborative TDD slice

Implement the selected scenario or approved group one executable test at a time. The developer owns acceptance criteria, design choices, scope changes, and slice acceptance. Carry out routine work inside those approvals. Bring each new decision to the developer with a recommendation, a concrete reason or counterexample, and the choice that needs approval.

Apply the [documentation standards](references/documentation-standards.md) throughout the slice. Read and apply the [required design checks](references/implementation-standards.md) before Red, before requesting Green, during refactoring, and before acceptance. Evaluate developer suggestions independently. Pause affected work on a SOLID violation or conflict with a known future change, even with passing tests. End each reply with the decision you need from the developer or one concrete suggested next step.

## Workflow

1. **Confirm the handoff.** Open the simple feature file or the feature folder's `plan.md`. Read the linked design and relevant decisions. Identify the approved numbered criteria, selected scenarios and order, scope, and deferred or interface-only work. If the approved plan exists only in conversation, save it to the target repository using `plan-change`'s file convention before writing tests. If approvals or selection are missing, return to `plan-change` for those decisions. After an interruption, use [resume-development](../resume-development/SKILL.md) once and enter the workflow at the recovered step.
2. **Establish Red.** If this scenario introduces the feature's first new production boundary, use the diagrammed review below before writing a test that commits to it. Write one automated test using the isolation rules below and run it with the repository's existing runner. Red requires the test to reach an assertion about the agreed observable behavior and fail for the expected reason. Show the scenario, command, assertion, expected result, and observed result. Only then propose the smallest implementation and ask for Green approval. Wait for approval before changing production behavior.
3. **Make Green.** Apply the smallest approved change in the appropriate production files. Keep the approved assertion and test doubles in place. Run the same test and relevant approved checks. As soon as they pass, update the plan with the test evidence and check off each scenario verified by that run. Check off its numbered criterion only when every required scenario for it has been verified. Record human acceptance separately.
4. **Refactor when justified.** Use the passing tests while simplifying the current slice. Get approval for new design decisions and rerun affected tests. If verification fails or a scenario changes, reopen the affected plan checkboxes. For a refactor-only slice, establish characterization coverage first. Any intended change in behavior starts with Red.
5. **Review the slice.** Show the plan, checked criteria, diff, Red and Green results, and work still pending. Confirm the test rejects a plausible wrong implementation and that the diff respects scope and design standards. Repeat in order within the approved group. While approved work remains, ask for slice acceptance and record it when given. Starting another slice requires a separate selection.
6. **Finish the feature.** Only after the last in-scope scenario, refactoring, and required checks are complete, automatically follow [review-feature](../review-feature/SKILL.md) once before asking for final acceptance. Check the whole approved plan, since the selected group may be only part of the feature. Exclude explicit deferrals and optional checks. For the final handoff, keep slice evidence in the plan and use the feature review's response format. A clear review allows one acceptance question covering the final slice and feature. Record the developer's acceptance in the plan when given. Skip repeat reviews on status or acceptance replies.
7. **Update the overview after final acceptance.** Once the developer accepts the whole feature, follow the [overview instructions](references/documentation-standards.md#after-final-human-acceptance) to add or refresh one brief, linked entry in `docs/overview.md`. Verify its links and preserve unrelated entries. Never edit the project's `README.md`.

## Keep the feature plan ready for handoff

Update the plan's [development state](../plan-change/SKILL.md#plan-format) at phase changes, pauses, and developer decisions. Add the section to an older plan on its next update. Name the active criterion and scenario, phase, last action, and next step with any pending approval. Record or link the last test command, assertion, expected and observed results, and relevant revision or uncommitted changes. Keep earlier Red and Green evidence with the scenario. Mark setup failures and unverified edits explicitly.

Capture significant decisions and their rationale as they arise. Keep the approved design and links current. If the feature outgrows one file, propose a split before reorganizing. Preserve the interrupted phase during design or technology discussions. Record the outcome of the final read-only review and any pending sign-off in the TDD handoff. When work is accepted, record that separately and clear the resolved decision.

## Check technology decisions at any phase

Check the plan before relying on a tool or dependency, including test setup. For a new choice or pending installation, follow [select-technology](../select-technology/SKILL.md) before changing files or running a command that depends on it. Record the decision and resume the same phase. Keep technology selection, installation, diagram approval, and Green approval distinct. Reuse prior approvals within scope.

## Isolate the test through interfaces

Exercise the real unit through its public contract. Inject a mock, stub, or fake for each dependency the scenario exercises. Reuse existing interfaces and test tools. If there is no suitable boundary, ask for approval of the smallest interface or seam the test needs. A unit with no collaborators needs only its public inputs and outputs. Keep the behavior under test real so a double cannot supply the outcome the test is meant to prove.

For example, test a stream worker with a fake event source. When the Redis adapter itself is the unit under test, exercise its event-source contract using a mocked Redis client. Verify only the interactions that matter to the criterion, such as acknowledgment after the handler returns. Keep live Redis, databases, APIs, and other infrastructure out of Red and Green. If a scenario requires proof from a real service, record it as a separate integration check and ask for approval before running it. Leave that scenario unchecked until the real check passes.

## Pause for a design decision at any phase

Identify the unit's responsibility and the next likely change before choosing what to mock. If an application test needs provider commands, check dependency direction immediately. For example, changing the event transport should leave the worker's handling and acknowledgment policy intact. Propose the smallest application-owned contract that makes this possible. Record the change impact and any blocker in the plan before advancing.

The feature's first new production boundary always requires [design discovery](../design-discovery/SKILL.md) with a Mermaid sequence or class diagram, even if it follows an existing pattern. Examples include a new interface between application code and infrastructure, a new public contract between components, and wiring an external dependency. Reusing an existing boundary as approved does not create a new one. Before committing a test, contract, or production code to the new boundary, show who owns each side and what crosses it, save the proposed diagram with the decision, and get explicit approval. An approved acceptance plan or starting scenario is not approval of a boundary unless the developer explicitly approved that diagrammed choice.

Apply the same review whenever TDD exposes a later material choice about a flow, responsibility, interface, or dependency. If the current test, edit, or result depends on the new choice, pause immediately before relying on it. If the current action was already approved and can finish independently, finish only that action, such as a test run, and pause before starting the next action or phase.

Record the pending choice, current phase, and last verified result in the feature plan. Show a Mermaid sequence or class diagram in the reply and save it inline or in the linked decision record. After approval, keep the complex feature's `design.md` current. Explain the reason and the main trade-off, then end the reply with a specific approval question. Wait for the developer's decision before applying that design or advancing the workflow. Resume from the recorded phase after approval. If the decision changes agreed behavior, reopen the criterion and establish a fresh Red for the revised scenario.

## Update the plan during development

When a new edge case or constraint surfaces, record it under open questions in the same feature file immediately. Include the affected criterion, the concrete scenario, and its impact. Propose adding it, adjusting the approved criterion, or deferring it. Wait for the developer's decision before changing approved requirements or implementing the new case. If the finding blocks the active scenario, stop there. Otherwise, keep the active slice scoped to its approved behavior. After an approved change to the expected behavior, update the checklist and establish a fresh Red on pre-implementation code in isolation.

## Stop and diagnose

- A test that already passes may reveal existing support or a weak assertion. Check which is true and report the evidence. Ask whether to accept verified existing behavior or revise the test. Do not manufacture a failure.
- A missing class, module, or method, an assertion that checks only symbol existence, an import or compilation error, a placeholder exception, a broken runner, and a failing fixture are setup failures. Keep Red pending and explain the blocker. Prefer an existing callable seam. If one is unavailable, ask only for approval of the minimum contract or test seam needed to run the scenario, without implementing the behavior. Rerun the test and verify that the behavioral assertion fails as expected before asking for Green. For example, a missing worker class is setup. An executable worker test that expects one handler call and observes zero can establish Red.
- Keep the patch inside the current slice. Before adding an external dependency, implementing a new external interface, or widening the change, get the developer's approval. If the developer approves only a contract, keep production wiring and integration open. A test double establishes behavior against the contract only. Leave scenarios requiring the real integration pending.

