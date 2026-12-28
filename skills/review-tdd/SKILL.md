---
name: review-tdd
description: Review a TDD acceptance test or implementation slice without editing it. Use for an explicit review of scenario coverage, assertions, observed Red and Green, scope, or design quality.
---

# Review a TDD slice

Review the selected test or diff against the developer's approved intent. Keep the plan, source, and test files unchanged. The developer decides what to accept or revise. Read and apply the [required design checks](../collaborative-tdd/references/implementation-standards.md) independently, including for an already approved design. End each reply with a question for the developer or one concrete suggested next step.

## Workflow

1. **Establish the target.** Read the approved criterion, scenario checklist, scope and design decisions, test, relevant diff, and available test evidence. If any of these are missing, review what is visible and identify the conclusions that need more evidence.
2. **Challenge the test.** Compare its assertions with the approved scenario. Look for a specific wrong implementation that would pass, or a correct one the test would reject. Verify that the test exercises the real unit through its public contract and replaces its collaborators with doubles. Flag tests that mock the behavior they claim to prove, use real infrastructure in the TDD loop, or mark a real integration scenario verified using only doubles.
3. **Check the evidence.** Confirm that the same assertion about observable behavior failed on the baseline for the expected reason and passed after the change. A missing class, module, or method, a symbol-existence assertion, or other setup failure is not behavioral Red. Flag Green approval sought on that evidence. Compare checked criteria with the scenarios actually verified and distinguish observed runs from claims. A fresh rerun can verify the current state. Historical Red requires evidence or a faithful baseline. Use checks within the review's scope with understood side effects.
4. **Check scope and design.** Confirm diagram approval for the first new production boundary and subsequent material decisions. Check the diff against all five SOLID principles. Trace the next change through callers, tests, and contracts. Report violations and conflicts with known requirements as blockers with the smallest correction, even if the suite passes. Distinguish preferences from defects. Flag unrelated scope. Compare new imports, manifest and lockfile changes, setup commands, and tool usage with the approved technology scope and installation permissions. Distinguish missing evidence from a confirmed violation. Refer unresolved choices to [select-technology](../select-technology/SKILL.md) without changing the project.
5. **Return findings.** Give the most consequential findings first, with a file and line or test identifier, the counterexample or impact, and the evidence required to resolve it. If the review finds no issue, state what evidence was inspected and what remains unverified. Leave acceptance and any edits to the developer's next decision.
