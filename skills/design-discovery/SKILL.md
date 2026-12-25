---
name: design-discovery
description: Compare viable software designs for a specific choice using code evidence, a focused test, or a bounded spike. Use when a planned scenario or TDD cycle exposes a decision about an interface, responsibility, pattern, or dependency.
---

# Discover a design

Resolve one design question within the approved change. Use tests to learn how the design should work. Bring the decision back to the developer.

Read the shared [implementation standards](../collaborative-tdd/references/implementation-standards.md). End each reply with the design decision you need from the developer or one concrete suggested next step.

## Workflow

1. **Locate the decision.** Name the active scenario, the boundary it exercises, and what is still unknown. Read its callers, existing contracts, tests, and local conventions. If the disagreement is about the desired behavior, return to the acceptance plan with `plan-change`.
2. **Compare viable designs.** Start with the simplest option consistent with the repository. Identify the files or folders that would own the new behavior and tests, and whether to reuse an existing owner or add a focused class. Describe materially different options and their trade-offs. Challenge the requested mechanism when an existing seam, a counterexample, or a smaller option changes the decision. Recommend an option and name the evidence that could change it.
3. **Settle external scope before changes.** If an option needs a new external interface or dependency, explain why, the minimum contract the current consumer needs, and what the integration would change. Ask the developer to approve the scope expansion, approve the interface alone, or defer it. Interface-only approval covers the contract and any approved test double. Keep the real adapter, wiring, and integration evidence pending.
4. **Gather the smallest useful evidence.** While the plan is still open, use existing code and test evidence. Once the developer selects the scenario, propose a focused test if it can distinguish the designs. A bounded spike may answer a feasibility question. State its question, scope, stopping condition, and observation you need, then get approval before running it. Keep spike code isolated from the implementation. A test entering the implementation must follow the selected scenario's Red workflow.
5. **Return the decision.** Report what you observed, remaining uncertainty, and the recommended design. Record new questions and edge cases in the feature plan file when it exists. Wait for the developer to choose, then record the choice, rationale, and deferred work in that file. Return behavior changes to `plan-change`. Return approved design choices for the current behavior to `collaborative-tdd`. Stop before production implementation.

## Design checks

- Apply **single responsibility** by grouping concerns that change together. Apply **open–closed** at a variation the current scenarios demonstrate.
- Preserve **Liskov substitution** by checking each implementation against the same observable contract, including failure behavior. Apply **interface segregation** by keeping each consumer's contract focused on the operations it uses.
- Apply **dependency inversion** at real boundaries so domain rules can be tested independently of external mechanisms. Reuse an existing seam if it fits.
- Favor readable names, visible control flow, explicit errors, and tests of observable behavior. Reuse established patterns where they fit the problem. Explain the benefit and cost before introducing a pattern or abstraction.
