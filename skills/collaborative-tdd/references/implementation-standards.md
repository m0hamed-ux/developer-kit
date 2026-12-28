# Implementation standards

## Required design checks

Assess the developer's proposal and your own design independently against the same criteria, callers, and tests. Explain what the evidence supports. Challenge a conflicting assumption with a concrete counterexample, its impact, and the smallest viable alternative. Treat equivalent choices as preferences and explain the trade-off. For example, explicit inheritance may make a contract easier to spot. It cannot establish that the implementation preserves the contract's behavior.

Check all five SOLID principles before recommending a design or committing to it in a test. Recheck the affected decisions before Green, during refactoring, and before acceptance, even when the tests pass.

- **Single responsibility.** Identify each reason to change. Keep application decisions separate from transport, persistence, and wiring.
- **Open–closed.** Trace how a supported variant would be added. Keep stable policy independent of which provider implements it.
- **Liskov substitution.** Check that every implementation and double preserves the caller's guarantees, including errors, ordering, and side effects.
- **Interface segregation.** Check each consumer's actual calls. Keep unrelated operations and provider setup out of its contract.
- **Dependency inversion.** Make application policy depend on a consumer-owned contract. Keep provider types and commands inside the adapter. Mocking a provider client inside a policy test can hide coupling.

**Check future changes explicitly.** Take the next known change from the developer, plan, or existing variants. Trace which files, contracts, and tests would change and which behavior must remain stable. When no change is known, challenge the design with one plausible variation at the current boundary and label it hypothetical. Use the exercise to expose current coupling. Keep future features, unused interfaces, and speculative extension points out of the patch.

**Block on violations.** When the proposed or changed design violates SOLID, breaks an existing contract, or obstructs a known future requirement, pause affected work. Identify the evidence, consequence, and smallest compliant correction. Bring material choices to diagrammed design review. Resume only when the conflict is resolved and the developer has approved the revised choice. Keep unrelated legacy issues separate. A hypothetical variation alone cannot block work.

## Technology decisions

At any phase, use [select-technology](../../select-technology/SKILL.md) before choosing, adopting, installing, replacing, materially upgrading, or expanding the approved use of a project technology. This covers libraries, frameworks, databases, external APIs and services, test and development tools, build tools, package managers, and infrastructure. Include temporary tools and experiments. Routine use of established tools within their approved scope can continue.

Pause affected work for the comparison and developer decision. Track selection and installation permission separately. In read-only reviews, report relevant gaps within the review's scope and leave decisions and edits for follow-up.

## Implementation defaults

1. **Follow the project's architecture.** Inspect the folder tree, nearest comparable feature, test layout, and relevant project guidance. Identify where production behavior, adapters, and tests belong before editing. Put each responsibility in its existing home. In a new area, create only the directories and files needed to keep those responsibilities clear. A single existing module can be the right scope when the change has one concern. Keep production code and tests in their respective locations.
2. **Default to a class for a new feature component.** Where the language and repository support classes, use a focused class to own the new component's responsibility. Reuse an existing owner when extending a feature. Use plain functions for small stateless helpers and where the project follows a functional convention. Explain a material exception before implementing it. Preserve existing public APIs unless the developer approves changing them.
3. **Write the minimum code that meets the design checks and passes the approved tests.** Keep names clear, control flow readable, and error handling explicit. Reuse existing behavior, dependencies, and patterns. Explain the benefit and cost before introducing a new abstraction. Keep unrelated cleanup and extra dependencies outside the slice.
4. **Test through contracts with isolated collaborators.** Exercise the real behavior under test through its public interface. Supply mocks, stubs, or fakes for collaborators using their existing contracts and the repository's test tools. Keep concrete infrastructure out of the TDD test path. If a scenario needs evidence from real infrastructure, record a separate live integration check for developer approval. A passing test with a double is evidence for the behavior it exercises against the contract.
