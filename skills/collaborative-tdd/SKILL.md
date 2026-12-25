---
name: collaborative-tdd
description: Implement a developer-selected acceptance scenario from an approved plan using collaborative Red–Green–Refactor. Use to start or resume an approved TDD slice, verify its tests, and bring the implementation back for human acceptance.
---

# Run a collaborative TDD slice

Implement the selected scenario or approved group one executable test at a time. The developer owns acceptance criteria, design choices, scope changes, and slice acceptance. Carry out routine work inside those approvals. Bring each new decision to the developer with a recommendation, a concrete reason or counterexample, and the choice that needs approval.

## Workflow

1. **Confirm the handoff.** Identify the approved criteria, selected scenarios and order, scope, and any interface-only or deferred work. If resuming, compare the recorded approvals and last observed test run with the current test and diff. Ask the developer to resolve missing approvals. Use `plan-change` if the checklist or starting point still needs agreement. A generic request to proceed does not select an unresolved choice with multiple outcomes.
2. **Establish Red.** Write and run one automated test against the observable boundary that proves the selected scenario. Use the repository's existing test runner and conventions. Confirm it fails because the agreed behavior is absent or wrong. Show the scenario, assertion, command, and failure, plus the proposed smallest implementation. Wait for the developer to approve the test evidence and implementation before changing production behavior.
3. **Make Green.** Apply the smallest approved change. Run the same test and relevant existing checks. Preserve the approved assertion. If the expected outcome needs to change, return to `plan-change`. After approval, re-establish Red for the revised test on pre-implementation code in isolation. If a new technical choice arises, bring it to the developer and use `design-discovery` when evidence is needed to compare options.
4. **Refactor when justified.** Use the passing tests while simplifying the current slice. Bring new design decisions to the developer before editing and rerun relevant checks. For a refactor-only slice, confirm existing or newly approved characterization coverage before changing the code. Any intended change in behavior starts with Red.
5. **Review and close.** Show the scenario, diff, observed Red and Green, regression results, and pending work. Check that the test rejects a plausible wrong implementation and that the diff respects scope and design standards. Within an approved group, repeat the cycle in order. Request slice acceptance after the selected work is verified, then update the checklist with the accepted scenarios and their evidence. Starting another slice requires a separate selection.

## Stop and diagnose

- A test that already passes may reveal existing support or a weak assertion. Check which is true and report the evidence. Ask whether to accept verified existing behavior or revise the test. Do not manufacture a failure.
- A broken runner, failing fixture, unrelated regression, or compilation error alone does not establish behavioral Red. Diagnose the blocker. If the test requires a seam or an undeclared contract to run, get separate approval for the minimum enablement and then demonstrate Red. Keep enablement separate from the behavior under test.
- Keep the patch inside the current slice. Before adding an external dependency, implementing a new external interface, or widening the change, get the developer's approval. If the developer approves only a contract, keep production wiring and integration open. A test double establishes behavior against the contract only. Leave scenarios requiring the real integration pending.

## Review the design

Check cohesion and single responsibility, extension points grounded in a real variation, consistent substitutable contracts, focused interfaces, and business rules that are independent of external mechanisms where the boundary calls for it. Use readable names and control flow, make failures visible, and follow the repository's established patterns. Ask before introducing a pattern or moving code beyond the approved slice.
