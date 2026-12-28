# Collaboration modes

Resolve the mode at planning, handoff, resume and after a settings change. Reuse it within the active group while settings are unchanged. Name the mode and source in the first handoff and after a switch. Never choose a mode based on confidence, difficulty, urgency, repeated approvals or a request to continue.

## Resolve once

From the target project root run the installed [read-only resolver](../scripts/collaboration.py) with Python 3.11+ and its absolute path. Use `python -I -B "<script>" --feature streams` for an existing plan. Omit `--feature` only for project settings or before creating a new plan. It prints the mode, source and exact delegated decisions. It never approves a tool call.

If execution is unavailable, read the same settings and table directly. An invalid setting, conflicting plans, an unreadable file or a resolver error stops progression until corrected. Never retry without the feature to bypass an error. A missing setting defaults as follows.

1. **Project.** Read `.codex/developer-kit.toml` at the repository root. Missing file, table or mode means `strict`. Only the mode key is supported in this table.

   ```toml
   [collaboration]
   mode = "strict"
   ```

2. **Feature.** In the active plan's `## Development state` section, use one line `- Collaboration override: inherit`. Missing or `inherit` uses the project setting. An explicit mode replaces it for that feature only. Keep this line out of the YAML header. Clear it to `inherit` at acceptance. Ignore expired overrides on accepted plans and clear them before reopening.

## Apply the fixed decision table

| Decision | strict | collaborative | autonomous |
| --- | --- | --- | --- |
| Select the next group (`select_group`) | Ask | Ask | Delegate |
| Implement after behavioral Red (`green`) | Ask | Delegate | Delegate |
| Accept verified existing behavior (`existing_behavior`) | Ask | Delegate | Delegate |
| Close a nonfinal group (`accept_group`) | Ask | Ask | Delegate |

**Ask** means present the evidence and recommendation, end with a specific question and wait for explicit consent to that decision. Group selection never grants a Strict Green. A single scenario counts as a group. **Delegate** means proceed only within approved behavior, design and scope. Record the evidence and mode with the scenario. Never label a delegated action as human acceptance.

- **Strict** preserves every developer decision. **Collaborative** runs one developer-selected group at a time. **Autonomous** takes the next unfinished group in approved plan order, or one scenario in checklist order if no groups are defined. Record the selection. If blocked, stop at the unresolved decision.
- **All modes** require explicit human decisions on the plan, requirements, changed scope, new designs or boundaries with diagrams, technology, installations, live checks, findings and final acceptance. Pause on any decision outside the delegated list. Normal actions inside approved work, including test runs, documentation, behavior-preserving cleanup and full-feature review, follow their existing workflow. Keep all quality checks. A plan-only request never starts implementation.
- Pending questions always take precedence. Preserve their exact scope across switches and interruptions until explicitly resolved. An instruction to change mode or continue grants no pending approval. If a switch removes a delegation, apply the new rule before the next action. Keep completed work and valid, explicit approvals.

## Change settings through plan-change

Only a direct developer instruction may change a mode. Treat “Switch to collaborative mode” as a project preference. “Use autonomous for this feature” changes only that plan. “Return to strict for this feature” pins Strict. “Use the project default for this feature” restores `inherit`. Ask for the target if the feature is unclear. Never overwrite a feature override on a project switch.

Preserve unrelated settings and comments. Record the old and new mode, source, developer request and outstanding decisions in the active feature's decision history when applicable. Preserve read-only review pauses. Re-resolve and report the effective result, including any override that still takes precedence. A settings-only request ends there. Status queries never edit files.
