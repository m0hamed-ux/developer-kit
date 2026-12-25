---
name: review-tdd
description: Review a TDD acceptance test or implementation slice without editing it. Use for an explicit review of scenario coverage, assertions, observed Red and Green, scope, or design quality.
---

# Review a TDD slice

Review the selected test or diff against the developer's approved intent. Keep the plan, source, and test files unchanged. The developer decides what to accept or revise. Read the shared [implementation standards](../collaborative-tdd/references/implementation-standards.md). End each reply with a question for the developer or one concrete suggested next step.

## Workflow

1. **Establish the target.** Read the approved criterion, scenario checklist, scope and design decisions, test, relevant diff, and available test evidence. If any of these are missing, review what is visible and identify the conclusions that need more evidence.
2. **Challenge the test.** Compare its assertions with the approved scenario. Look for a specific wrong implementation that would pass, or a correct one the test would reject. Check whether it exercises the relevant boundary and whether test doubles stand in for behavior that needs integration coverage.
3. **Check the evidence.** Confirm that the same behavioral assertion failed on the baseline for the expected reason and passed following the change. Compare checked criteria in the feature plan with the scenarios actually verified. Review regression results and distinguish observed runs from claims. A fresh rerun can verify the current state. Historical Red requires evidence or a faithful baseline. Use checks within the review's scope with understood side effects.
4. **Check scope and design.** Look for unrelated changes, unapproved dependencies, misplaced responsibilities, and assumptions hidden behind passing tests. Compare material design changes with the diagram and decision recorded in the plan. Check folder placement, ownership, and whether a simpler change could meet the approved criterion. If a new abstraction or pattern appears, check what problem the current scenario requires it to solve.
5. **Return findings.** Give the most consequential findings first, with a file and line or test identifier, the counterexample or impact, and the evidence required to resolve it. If the review finds no issue, state what evidence was inspected and what remains unverified. Leave acceptance and any edits to the developer's next decision.
