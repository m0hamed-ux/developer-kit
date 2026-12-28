# Feature documentation

Keep all project documentation under `docs/` at the repository root. Never create, edit, move, or delete the project's `README.md`, including through generators or link updates. Use relative Markdown links between documents. Read-only skills inspect and report only.

## Choose the layout

Use a stable kebab-case feature name. Find the existing plan before creating one. Explain the layout choice briefly during planning. Keep one plan as the entry point.

| Feature | Location and contents |
| --- | --- |
| Simple | `docs/features/<feature>.md` holds the goal, numbered checklist, decisions, diagrams, scope, edge cases, development state, verification, deferrals, and acceptance. |
| Complex | `docs/features/<feature>/plan.md` keeps the same working checklist, scope, questions, progress, evidence, and acceptance. Link the current design and individual decision records from this plan. |

Start simple when the checklist and choices are easy to follow together. Use the folder when interacting components, integration trade-offs, complex business rules, cross-feature effects, or several consequential choices merit independent explanations. Create supporting files only when there is content.

If a feature grows, propose the split and wait for approval before reorganizing. Preserve identifiers, approvals, evidence, deferrals, and the active phase. Update affected links under `docs/` and verify them. Keep any existing overview entry limited to previously accepted behavior. Treat legacy plans outside `docs/` as read-only sources. Agree on migration before continuing edits, preserve the original, and identify the new authoritative plan. Resolve competing versions with the developer.

## Record decisions as they happen

Capture consequential business rules, design and technology choices, accepted limitations, and explicit deferrals. Record why a future developer might question the choice or what reversing it would affect. Skip routine naming, formatting, and familiar implementation details.

- **Simple feature.** Record a stable ID, affected criteria, decision, reason, and status inline. Add the important alternative and trade-off when relevant.
- **Complex feature.** Give each significant decision a stable ID and its own file, such as `decisions/002-worker-abstraction.md`. Link it from the affected criteria or decision index in `plan.md`. Keep the full rationale in the record.

For each separate record, include the ID and title, status, linked criteria, context and constraints, viable alternatives with trade-offs, recommendation, developer's decision and rationale, consequences, and conditions for reconsideration. Include relevant evidence and links. Distinguish a recommendation from the developer's actual decision. Record technology selection and installation permission separately.

Start as **Proposed**. Record **Approved**, **Rejected**, or **Deferred** only from the developer's decision. Revisit deferred work explicitly. When an approved choice changes, preserve the original rationale, mark it **Superseded** after replacement approval, and cross-link the old and new records. For one-file plans, reference the IDs inline. Never silently replace decision history.

## Keep the current design clear

Save the proposed Mermaid diagram with the pending decision and show it in the reply. For a simple feature, keep it in the plan. For a complex feature, keep it in the decision record until approval. Then put the current approved diagram, responsibilities, contracts, and interactions in `design.md` beside `plan.md`. Link the plan and decision to the approved design. Keep historical reasoning in the decisions. Label deferred or interface-only components and distinguish approved design from verified implementation.

## After final human acceptance

The implementation workflow records feature acceptance in the plan, then creates or updates `docs/overview.md`. A passing suite, accepted slice, or clear review alone leaves this step pending.

1. Find the feature by name and plan link. Update its existing entry or add one under a suitable heading. Preserve unrelated content and formatting.
2. Write one or two sentences describing the delivered behavior. Exclude deferred work. Link the plan and any existing design or decision records using paths relative to the overview, such as `features/streams/plan.md`.
3. Check that the entry appears once and links resolve. Repeated acceptance must leave an accurate entry unchanged. If interrupted, resume this step from recorded feature acceptance without asking for approval again.
