---
name: design-discovery
description: Compare viable software designs and present a sequence or class diagram for human approval. Use when planning or any TDD phase exposes a decision about an interface, responsibility, pattern, or dependency.
---

# Discover a design

Resolve one design question within the approved change. Use tests to learn how the design should work. Bring the decision back to the developer.

Read the shared [implementation standards](../collaborative-tdd/references/implementation-standards.md). End each reply with the design decision you need from the developer or one concrete suggested next step.

## Workflow

1. **Locate the decision.** Name the active scenario, the boundary it exercises, and what is still unknown. Read its callers, existing contracts, tests, and local conventions. The first new production boundary in a feature triggers this review even when the proposed contract looks straightforward. Identify the consumers, the owner of each responsibility, and the request, event, or call crossing the boundary. If the disagreement is about the desired behavior, return to the acceptance plan with `plan-change`.
2. **Compare viable designs.** Start with the simplest option consistent with the repository. Identify the files or folders that would own the new behavior and tests, and whether to reuse an existing owner or add a focused class. Describe materially different options and their trade-offs. Challenge the requested mechanism when an existing seam, a counterexample, or a smaller option changes the decision. Recommend an option and name the evidence that could change it.
3. **Settle external scope before changes.** If an option needs a new external interface or dependency, explain why, the minimum contract the current consumer needs, and what the integration would change. Show the boundary in the diagram when asking the developer to approve the integration, approve the interface alone, or defer it. Interface-only approval covers the contract and any approved test double. Keep the real adapter, wiring, and integration evidence pending.
4. **Gather the smallest useful evidence.** While the plan is still open, use existing code and test evidence. Once the developer selects the scenario, propose a focused test through the public contract with mocked or fake collaborators. A bounded spike may answer a feasibility question. State its question, scope, stopping condition, and observation you need, then get approval before running it. Keep spike code isolated from implementation. Live service verification needs its own approval, and a test entering implementation must follow the selected scenario's Red workflow.
5. **Present the design for approval.** Report the observation that prompted the choice, the recommendation, and its main trade-off. Include one small diagram in a fenced `mermaid` block in the reply. Use `sequenceDiagram` for call order, retries, data flow, or side effects. Use `classDiagram` for responsibilities, interfaces, or dependencies between components. Show the proposed change at the decision boundary and label any deferred or interface-only component. Save the pending choice and diagram in the feature plan when it exists. End with the specific approval question and wait before implementing the design or writing a test that commits to its new boundary. Boundary approval settles the design. Green still requires an observed behavioral Red and its own approval.
6. **Record and hand back.** After approval, record the choice and rationale. Return behavior changes to `plan-change`. Return approved technical choices to the TDD phase that surfaced them. A materially revised proposal needs an updated diagram and a new decision.

## Design checks

- Apply **single responsibility** by grouping concerns that change together. Apply **open–closed** at a variation the current scenarios demonstrate.
- Preserve **Liskov substitution** by checking each implementation against the same observable contract, including failure behavior. Apply **interface segregation** by keeping each consumer's contract focused on the operations it uses.
- Apply **dependency inversion** at real boundaries so domain rules can be tested independently of external mechanisms. Reuse an existing seam if it fits.
- Favor readable names, visible control flow, explicit errors, and tests of observable behavior. Reuse established patterns where they fit the problem. Explain the benefit and cost before introducing a pattern or abstraction.
