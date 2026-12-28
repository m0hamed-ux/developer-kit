# Reviewer settings and completion evidence

These controls affect only the three Developer Kit final reviewers. Main-agent review and human acceptance always remain required. Respect the same rules when a hook is unavailable or has not been trusted.

## Project defaults

Read `.codex/developer-kit.toml` in the target repository. Missing settings default to true. On an explicit project preference request, use [plan-change](../../plan-change/SKILL.md) to update just the requested settings. Preserve other settings and comments.

```toml
[reviewers]
enabled = true

[reviewers.requirements]
enabled = true

[reviewers.design]
enabled = true

[reviewers.refactoring]
enabled = true
```

## Feature overrides

Use the [feature plan template](../../plan-change/SKILL.md#plan-format). The YAML header accepts one unquoted scalar per line between `---` delimiters. For feature-specific preferences, add only the requested fields. For example, to delegate only design for this feature, use these four lines inside the header:

```yaml
reviewers_enabled: true
requirements_enabled: false
design_enabled: true
refactoring_enabled: false
```

Resolve each field independently. Feature values replace corresponding project values. A role runs only when both the effective master switch and its own switch are true. A master toggle preserves the role choices. Remove an override to restore inheritance. For “only design”, explicitly enable the master and design and disable the other two roles. Confirm any override that changes the effective result. If the scope or feature is ambiguous, ask before editing. Changing preferences never marks work complete, starts reviewers, or cancels a review already running.

## Completion and recovery

- The plan's `feature` is its kebab-case filename stem or folder name. For an older plan, preserve its contents and decisions. Add the header during authorized planning or TDD updates only, using verified evidence. Never guess true values, duplicate frontmatter, or replace incompatible metadata silently.
- Use `phase: planning`, then `phase: implementation` throughout TDD. Keep individual phases and approvals in the development state. Maintain `implementation_complete`, `refactoring_complete`, and `required_checks_passed` for the **entire feature**. Each is true only when its corresponding work is verified, including a confirmed decision that no refactor is needed. Keep evidence with the scenarios.
- Under `## Acceptance criteria`, use one numbered checkbox per required criterion and at least one nested checkbox for its scenarios. Keep explicit deferrals and optional work outside this section with IDs and rationale. Never move required work or change checkboxes to satisfy the hook.
- Only after all required boxes are checked and every completion flag is true, `collaborative-tdd` sets `phase: final-review` and `review_status: pending` before handoff. Leave pending during delegation. If findings arrive, present them all and pause without writing anything until the developer discusses and explicitly decides on follow-up.
- After a developer decision, the owning TDD workflow records all findings, assessments, and human decisions. Use `review_status: discussion` for outstanding decisions and `blocked` for unresolved blockers after decisions. Use `pending` for authorized outstanding reviewer work. Mark `complete` only when all reviews are complete, all findings have human decisions, and required fixes are verified. A completed review with zero findings can move straight to `complete`. Only after human acceptance set `phase: accepted`.
- Reopening work restores `phase: implementation`, resets affected flags and checkboxes, and sets `review_status: pending`. Retain previous evidence. For an explicit repeat of a completed review, have the owning TDD workflow verify eligibility and reopen the review status first. Never alter state in a read-only review.

## Reviewer dispatch

Use the same project working directory for each launch. Put the handoff in the Codex subagent message or the Claude Code Agent tool's `prompt` field. The first line must contain the exact role slug and active feature slug, for example:

```text
Developer-Kit-Review: design-reviewer streams
```

Use `requirements-reviewer`, `design-reviewer`, or `refactoring-checker`. When a task name is supported, use `dk_requirements_reviewer`, `dk_design_reviewer`, or `dk_refactoring_checker`. Include only that role's skill path in the handoff. Keep the header on retries. If the hook denies a launch, surface the reason, reconcile the evidence, and return to the owning workflow. Never relabel a blocked request or bypass the check.
