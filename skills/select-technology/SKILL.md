---
name: select-technology
description: Compare credible options and get developer approval before choosing, installing, replacing, or materially upgrading a project tool, library, framework, or service. Skip routine use already approved for the same purpose.
---

# Select a technology

Apply the [documentation standards](../collaborative-tdd/references/documentation-standards.md). Resolve one technology decision at the point it matters. Pause the work that depends on it. Read the [shared standards](../collaborative-tdd/references/implementation-standards.md) and preserve the current skill's limits on edits and execution.

## Workflow

1. **Identify the need.** Name the scenario, capability, and constraints. Separate the developer's suggested product from the outcome. Explain what would fail without a change. If the choice can wait, show how far the current slice can go without it.
2. **Inspect the project.** Check the feature plan, prior approvals, project guidance, manifests, lockfiles, configuration, and comparable code. Identify existing capabilities and version or deployment constraints. Reuse an approved choice in scope. If only installation remains undecided, go directly to that question.
3. **Research the alternatives.** Cover every credible option for these constraints, including the developer's suggestion, existing tools, standard library, and deferral or an interface with a double where viable. Explain material exclusions. Check current official documentation, release notes, or other primary sources for external options. Link the evidence next to each claim and cite relevant project files. Flag missing evidence and leave the choice open if it could change the recommendation.
4. **Compare and recommend.** Show what each option solves, its main drawback, and its fit for the scenario. Weigh simplicity, compatibility, testability, maintenance, maturity, security, performance, transitive dependencies, licensing, cost, and lock-in where they affect the choice. Trace the next likely change through contracts and tests, check SOLID, and explain the cost of replacing the technology. Recommend the smallest viable option, explain why it beats the closest alternative, and state what evidence would change your mind.
5. **Ask for the decision.** Mark the recommendation as pending. Let the developer select an option, challenge the evidence, request more research, or defer. Reassess challenges against the same constraints. If installation is needed, identify the package or tool, version when relevant, target environment, proposed command, and expected file changes. Ask separately whether to authorize that installation. Both decisions can be explicit in one reply. Honor prior explicit authorization and ask only about unresolved choices.
6. **Record and resume.** Record the affected criterion, candidates, evidence, trade-offs, recommendation, rationale, scope, selection status, and installation permission. Use the simple plan or a separate decision record linked from the complex plan. Update the same entry as decisions arrive. Keep the interrupted phase and next action current in the plan's development state. For standalone advice or read-only work, keep the record in the reply. Return to the interrupted phase within the approved scope. Reopen the decision if new evidence materially changes the trade-off or scope.

## Approval boundaries

- Before selection, keep research read-only. Avoid committing tests, imports, configuration, or wiring to a candidate. A suggestion, a package already on disk, or approval of the scenario alone leaves the choice open.
- Selection alone leaves installation pending. Wait for explicit permission before adding a dependency to a manifest or lockfile, installing or upgrading it, or fetching it through a one-off runner, generator, or spike. Keep pending setup separate from a behavioral Red. Approval of a technology or installation grants no additional implementation rights.
- When the choice affects a production boundary, use [design discovery](../design-discovery/SKILL.md) for the diagram and design decision before committing to that boundary. Keep any deferred provider out of the contract and its tests.

## Discussion format

Lead with the need and current project evidence. Use a compact comparison when several options fit.

| Option | Fit and evidence | Main trade-off |
| --- | --- | --- |
| Candidate or existing capability | Relevant requirement and source | Consequence for this project |

Give the recommendation and any setup impact. End with the specific pending decision. For example, “Do you want to use the proposed client for AC2, and if so, should I install it in the project environment now or leave installation pending?”
