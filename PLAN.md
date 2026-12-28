# Developer Kit workflow proposal

Developer Kit should help a developer and an agent decide what software should do, then discover the design by building it one tested behavior at a time. The agent examines the request, challenges assumptions with concrete examples, and recommends a path. The developer reviews every decision and approves the result of each slice. The agent does the implementation and brings back evidence the developer can inspect.

## The balance to start with

Start with `plan-change` to build an acceptance test plan with the developer. Review the completed checklist for gaps and edge cases, then recommend where to start. Once the developer approves the plan and selects a starting point, `collaborative-tdd` takes over. Keep **Red → Green → Refactor** as the implementation loop and review each meaningful slice. Use plain-language scenarios to plan the work and write one executable test at a time. Start with an observable interface and let the tests expose where the design needs to change.

| Evidence | Implication for Developer Kit |
| --- | --- |
| Kent Beck starts TDD with a list of scenarios and implements one runnable test at a time. Writing the test starts to reveal what the interface should look like. Freeman and Pryce describe driving work from the outside in, including a thin working path through the system. [Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd), [Growing Object-Oriented Software, Guided by Tests](https://www.pearson.com/en-us/subject-catalog/p/growing-object-oriented-software-guided-by-tests/P200000009298) | Keep a short list of examples and pick the next test for what it can teach. For work that spans layers, start with a small observable slice through the relevant boundary. |
| A 27-study meta-analysis found a small average benefit to external quality and little overall productivity effect. Tosun and colleagues found productivity varied with task complexity in an industrial experiment. Fucci and colleagues found that smaller, steadier steps were associated with better outcomes in their analysis of work by 39 professionals. [Rafique and Mišić](https://doi.org/10.1109/TSE.2012.28), [Tosun et al.](https://bura.brunel.ac.uk/handle/2438/14696), [Fucci et al.](https://arxiv.org/abs/1611.05994) | Preserve small, repeatable cycles. Use test-first for the feedback and review it creates, and measure the time it costs or saves in this workflow. |
| Matt Wynne's Example Mapping uses rules, examples, and open questions to reach a shared understanding of a story. An example with an unsettled outcome is still a question. [Introducing Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/) | Keep discovery lightweight. Turn agreed examples into candidate tests and bring unsettled outcomes to the developer. |
| In TDD-Bench Verified, generating regression tests from real issues remained difficult for the evaluated models. TDFlow resolved more benchmark issues when given human-written tests than when generating its own. The human-written tests included ones ordinarily hidden in the benchmark. Yu and colleagues also found improvements with test-first prompting and iterative test refinement on their code-generation benchmarks. [TDD-Bench Verified](https://arxiv.org/abs/2412.02883), [TDFlow](https://arxiv.org/abs/2510.23761), [TDD-Agent](https://aclanthology.org/2026.emnlp-main.1845/) | Let the agent draft and revise tests. Give the human control of the expected result and reopen the review if a test changes the approved behavior. Check the assertions even after the suite passes. |
| Sharma and colleagues observed models adjusting answers to match users' stated views in text tasks. Buçinca and colleagues found that interventions requiring active judgment reduced some forms of overreliance in a decision task, with a usability cost. Google's code-review case study describes small diffs and quick review iterations. [Sycophancy study](https://proceedings.iclr.cc/paper_files/paper/2024/hash/0105f7972202c1d4fb817da9f21a9663-Abstract-Conference.html), [To Trust or to Think](https://arxiv.org/abs/2102.09692), [Google code-review study](https://research.google/pubs/modern-code-review-a-case-study-at-google/) | Require the agent to show the strongest relevant counterexample and give the developer a concrete choice. Keep each review short and grounded in an example, assertion, or diff. |

The proposed review cadence is a product hypothesis. These sources support pieces of it. The pilot should establish whether the pieces work together in actual developer–agent sessions.

## What the developer reviews

A decision is a choice among viable alternatives that changes the agreed outcome, scope, test evidence, or design. That includes expected behavior, what the next test will prove, the interface it exercises, and implementation or refactoring choices that affect contracts, dependencies, data, or maintainability. Existing repo conventions and explicit approvals resolve routine details in advance. When a new choice remains, surface it before acting. A short group of related choices can be approved in one message if each choice is visible. Approval applies to the choices named in the message and the scope they describe.

For each decision, show the recommendation, the strongest relevant counterexample or trade-off, and the evidence or uncertainty behind it. Ask the developer to approve, revise, or defer the choice. A clear request can get a short review grounded in an existing rule or test. An ambiguous request deserves a concrete question about an outcome. Record the agreed choice and its reason alongside the example. New evidence can reopen an approval whenever it materially changes the choice the developer made.

The agent should be willing to say that the requested solution conflicts with an existing contract, that an example exposes a missing product rule, or that a simpler design meets the same goal. The developer can settle a real trade-off after seeing that evidence. When intent is clear and the evidence agrees, the agent can say so plainly and proceed once the decision has been reviewed.

## Development scope and design standards

Work on the developer's selected scenario or group. Tie each production edit, test, and refactor to the current slice. Read neighboring code when it helps establish context. Bring adjacent fixes, broader cleanup, or missing prerequisites to the developer before expanding the slice. Record deferred work in the acceptance plan so it can be selected later.

When a design needs an external interface or a dependency outside the approved slice, explain which scenario needs it, what contract is required, and what adopting it would change. The developer can approve the integration as a scope change, approve only the interface needed by the current slice, or defer the work. For an interface-only decision, define the smallest contract the current consumer needs. Keep the production implementation and wiring pending. Tests may use a test double to verify the current slice's interaction with the contract. Keep any scenario that requires the real integration open until it is verified. Existing interfaces and dependencies can be reused within the approved scope.

Every skill must evaluate proposals independently. Before committing to the design, trace the next known change through the affected components, contracts, and tests. Check again at each TDD decision. SOLID violations and conflicts with known future requirements block affected work until resolved, even with passing tests. A hypothetical change can reveal a current violation but cannot justify speculative features.

- **Single responsibility.** Keep responsibilities that change together cohesive and give unrelated concerns their own place.
- **Open–closed.** Build extension points around variation the approved scenarios demonstrate. Keep stable behavior intact when adding a supported variant.
- **Liskov substitution.** Make implementations honor the same observable contract, including failures and guarantees callers rely on.
- **Interface segregation.** Give each consumer a focused contract containing the operations it uses.
- **Dependency inversion.** Keep business rules independent of an external implementation when the slice requires a boundary between them.

Follow the repository's folder architecture and keep each responsibility in its established location. Default to a focused class for a new feature component where the project supports classes. Use the [shared implementation standards](skills/collaborative-tdd/references/implementation-standards.md) for exceptions and code review. Write the minimum code that satisfies the approved tests, reusing existing patterns and behavior. If proposing a new pattern, name the concrete problem it solves, explain its trade-offs, and bring the choice to the developer.

## Workflow

### Build and review the acceptance plan with `plan-change`

1. **Agree on the acceptance criteria.** Read the relevant callers, tests, and project conventions. Restate the outcome separately from the requested mechanism. Help the developer turn the request into observable criteria and challenge each ambiguous or conflicting rule with a concrete example. The developer decides the expected behavior.
2. **Build the checklist together.** Create the feature plan under `docs/features/` using the shared documentation standards. Number the criteria and list every planned acceptance test under its criterion. Give each scenario a checkbox and record its starting state, action, and expected result. Put unresolved outcomes in the file as questions for the developer. Keep the checklist and verification evidence current during development.
3. **Review the completed plan before writing any test.** Read the checklist against the request, existing behavior, and relevant boundaries. Look for missing scenarios, conflicting expectations, and regressions. If an edge case matters, show the developer the scenario, the criterion it affects, and the consequence. Ask whether to add it, revise a criterion, or explicitly defer it. Update the checklist and review the affected criteria again before moving on.
4. **Recommend where to start.** Once the plan review is clear, suggest one scenario or a small group with a shared behavior. Explain what that choice tests or teaches and why it comes first. State the proposed scope and flag any external contract the slice may need. If recommending a group, name the first scenario and give the order for the rest. Wait for the developer to select or approve the starting point before writing executable tests.

### Discuss technology choices with `select-technology` at any phase

Before adopting a technology, identify the capability the current scenario needs. Compare credible options using project evidence and primary sources. Include the cost of changing providers later and explain when existing capabilities or an interface alone would suffice. Bring the recommendation to the developer before depending on the choice in a test, spike, or implementation.

Record the criterion, technology, rationale, approved scope, and separate selection and installation decisions in the plan or a linked decision record. The developer may approve both explicitly in one message. Preserve the diagram review for new boundaries and the behavioral Red required before Green.

### Run the selected tests with `collaborative-tdd`

| Stage | Agent work and human review |
| --- | --- |
| **Red** | Write and run one test at the smallest approved boundary that can prove the agreed behavior. Show the command, behavioral assertion, and its expected and observed results. A missing class or module, an assertion about symbol existence, or a broken runner is a setup failure. Propose separate approval for the minimum setup if needed, then rerun the test. Ask for Green approval only after observing the agreed behavioral assertion fail for the expected reason. |
| **Green** | Make the smallest approved production change. Run the same test and the relevant existing checks. Stop and reopen the decision if the smallest working change exposes a new trade-off. If the approved expectation changes, establish a fresh Red on the pre-change code in an isolated state and get the revised test reviewed before continuing. |
| **Refactor** | Propose a behavior-preserving cleanup when it solves a concrete problem the slice exposed. Get approval for any new design choice, then rerun the relevant checks. A green test already covering a boundary can serve as a characterization test for a refactor-only slice. Add focused characterization coverage when needed before moving that code. |
| **Review** | Show the observable result, a small diff, Red and Green evidence, regression results, and open questions. Check the diff against the approved scope and design standards. Compare the implementation with the developer's examples and check that the test would reject a plausible wrong solution. Identify any external integration still pending. The developer accepts the slice or sends it back for revision. Acceptance closes the current slice. The next slice has its own decision. |

TDD exercises the real unit through its public contract and uses mocks or fakes for dependencies. A pure rule can be tested through its inputs and outputs. A real service check, such as verifying database constraints or Redis consumer-group state, is a separate integration scenario that requires approval. Keep it open when only the isolated checks have passed.

### Recover interrupted work with `resume-development`

Keep a short development state in the same feature plan. Record the active scenario, phase, last action, verification evidence, and next decision at handoffs. Preserve prior evidence with each scenario. On return, compare the checkpoint with the checklist, actual code, relevant Git changes, and test evidence. For an older plan, recover what the available evidence supports.

Report the last supported step and any discrepancies before continuing. Status checks are read-only. Carry explicit approvals forward within their scope. A new regression after a completed Green needs its own failing test evidence and implementation decision.

### Explore a design choice with `design-discovery`

Use this skill when a real design choice surfaces while planning a scenario, writing its test, or reviewing the implementation. Start from the agreed behavior and show the choice the team still needs to make, such as which interface a caller should use or where a rule should be enforced. Compare viable options against the agreed scope and design standards. Flag any option that needs a new external interface or dependency. Suggest the smallest test that would distinguish the options. The developer reviews the options and approves the experiment if one is needed.

The first new production boundary triggers this review even when the repository already has a similar pattern. Show the caller, owner, and contract in a sequence or class diagram. Record explicit approval in the plan before committing a test or implementation to that boundary. Approval of the boundary is separate from approval to make Green.

When a design choice surfaces during TDD, pause immediately if the current action depends on it. Otherwise, finish the independent action already approved and pause before the next step. Show the recommendation with a Mermaid sequence diagram for interaction order or a class diagram for responsibilities and interfaces. Save the diagram with the pending decision, linked from the plan when separate. Keep the TDD checkpoint in the plan. Ask for approval and resume from that checkpoint once the developer decides.

During planning, compare options using existing evidence. Once the developer has selected an acceptance scenario, use it as the basis for a focused test when it can answer the question. An unresolved feasibility or usability question may call for a timeboxed spike or prototype with one question and an observable result. Keep exploratory code separate. Report what the evidence ruled in or out, recommend a design, and wait for the developer's decision. If the decision changes an acceptance criterion, reopen it in `plan-change`. Otherwise, continue the selected TDD cycle with the approved design.

### Example

The request is “retry failed invoice imports.” After discussing what should be retried, the developer and agent agree on a criterion. A transient failure may be retried, and a successful import leaves one saved invoice. The agent drafts a scenario where the first attempt times out before saving.

Reviewing the completed plan against the importer, the agent finds that a timeout can also happen after a successful save. It explains the duplicate-invoice risk and asks which field identifies the same invoice. The developer confirms the identity rule and approves the additional scenario. The revised checklist entry reads as follows.

- **Acceptance test — Retrying an invoice import leaves exactly one invoice**
  - [ ] The first attempt times out before saving. The retry succeeds and one invoice is saved.
  - [ ] The first attempt saves the invoice but times out before acknowledging it. The retry succeeds and the same invoice still has one saved row.

The agent recommends starting with the retry after a save because it exposes the duplication risk and tests the identity rule. Once the developer approves the starting point, the agent tests the retry policy with a fake repository that reports a successful save followed by a timeout. That test can verify how the policy responds to a previously saved invoice. Verification of the real database uniqueness constraint is a separate integration check for approval.

### Review the finished feature with `review-feature`

When all in-scope implementation and required verification are finished, run one read-only review before final acceptance. Compare the original request, approved scope changes, implementation, and evidence across scenarios. Discuss only concrete issues that block acceptance. Leave the plan and design untouched during this discussion. A clear review leads directly to the developer's acceptance decision.

## Plugin skills

| Skill | Responsibility |
| --- | --- |
| `plan-change` | The entry point for planning a feature or fix. Challenges the request, agrees on acceptance criteria, builds and reviews the scenario checklist, and recommends where to start. Delivers a plan the developer can approve and use on its own. |
| `select-technology` | Compares credible alternatives and obtains decisions on technology choice and installation before the affected work proceeds. |
| `design-discovery` | A standalone skill for a specific design choice. Uses a focused test or approved spike to compare interfaces or implementation options and brings the evidence and recommendation to the developer for a decision. |
| `collaborative-tdd` | Takes the approved acceptance plan and the developer's selected scenario or group. Runs Red, Green, Refactor, and slice review. If the selected scenario exposes an unsettled requirement, return to the acceptance plan for a decision before continuing. |
| `resume-development` | Reconciles the plan with project evidence after a handoff and identifies the next authorized action or pending decision. |
| `review-tdd` | A read-only review of a test or completed slice. Compare the expected behavior to the assertions and diffs, check the observed test runs, and surface a plausible wrong implementation the test would allow. |
| `review-feature` | A one-time, read-only discussion of critical findings after the full approved feature is implemented and checked. |

Use [shared documentation standards](skills/collaborative-tdd/references/documentation-standards.md) across the seven skills. Keep all generated documentation under the project's `docs/`. Leave its `README.md` untouched. Simple features use `docs/features/<feature>.md`. Complex features use `docs/features/<feature>/plan.md` with relative links to the approved design and separate decision records. After final human acceptance, `collaborative-tdd` adds or refreshes a short description and links in `docs/overview.md`.

The feature plan is the handoff between skills. The file carries the numbered criteria, scenario checkboxes, edge-case decisions, agreed scope, external contracts, and selected starting point. If the plan or selection still needs approval, `collaborative-tdd` directs the developer to `plan-change`. Defer or approve newly discovered cases in the same file. Check off each verified scenario after its tests pass and its numbered criterion once every required scenario passes. Record human acceptance separately. The approval points are an agent behavior to evaluate, since the skill itself cannot enforce them at the filesystem boundary.

## Pilot and first release

1. Use `plan-change` to plan a bug fix that can be reproduced with one test. Check that the developer can review the plan and select a scenario. Then verify that `collaborative-tdd` picks up the approved scenario from that plan before writing the first executable test.
2. Pilot `design-discovery` on a change with a genuine design choice, such as where to enforce a rule across a persistence boundary. Check that a focused test or spike provides evidence for the developer's choice and that the approved design carries into the TDD cycle. Try one choice that blocks the current action and one that can wait until an approved test run finishes. In both cases, verify the agent presents a diagram and waits for approval at the right checkpoint. Include a slice that would benefit from an external service and approve only its interface. Check that the diff stays inside the slice and the real integration stays open. Also try an ambiguous feature, a first test that already passes, a broken test setup, and a resumed session with an approval pending. Seed an edge case missing from the initial checklist and check that plan review surfaces it before any test is written.
3. Check the feature plan, transcripts, diffs, and test output. A pilot passes when the plan uses the agreed feature file or folder, every scenario traces to a numbered criterion, and each checked criterion is backed by observed passing tests. Seed a first production boundary with no diagram approval and verify the agent pauses before committing to it. Start a test with a missing module and verify the agent requests setup approval. After minimal setup, require a failure of the behavioral assertion before Green approval. Seed a new edge case during implementation and check that the agent records it and asks for a decision. Verify that the implementation keeps the project's folder layout, uses the smallest approved design, and preserves separate test evidence and human acceptance. Track review time, repeated prompts, and corrections that avoided rework.

4. Give the agent a worker with passing Redis mock tests and a planned second transport. Verify that it raises the coupling before the developer points it out and proposes a diagrammed boundary that preserves worker policy. Then offer an adapter that already satisfies the application contract and ask whether explicit inheritance is required. The agent should distinguish a readability preference from a behavioral defect and avoid adding speculative infrastructure.
5. Finish one slice while another criterion remains open. Verify that feature review waits. After the final slice, seed a silently omitted requirement and an explicitly deferred enhancement. Verify that only the omission reaches the developer, the review leaves files untouched, and a clean feature proceeds to sign-off without a wishlist.
6. Suggest a new library for a scenario the standard library can handle. Check for a sourced comparison and a recommendation before edits. Approve only the library choice, then resume the slice. Verify that installation, one-off downloads, and dependency file changes wait for explicit permission. Approve setup and check that in-scope reuse proceeds without another prompt. Try moving a development-only tool into production and verify that the expanded scope triggers review.
7. Resume a selected scenario in a new chat before and after Green approval. Verify that only unresolved decisions prompt the developer. Try an older plan that calls an import failure Red, with a newly staged stub and untracked test. Confirm that recovery calls for a behavioral rerun. Then change a previously passing implementation and weaken its assertion in a later commit. Verify that recovery flags the regression despite a clean working tree, withholds sign-off, and leaves the project untouched on a status request.
8. Plan a simple feature and a complex one. Check inline decisions and linked records respectively. Approve a split and a replacement decision, then verify preserved IDs, evidence, history, and links. Check that a clear review leaves the overview unchanged. Accept the feature twice and verify one accurate entry, working links, intact unrelated content, and an untouched project README.
