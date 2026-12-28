# Developer Kit — Test-driven development for Codex and Claude Code

**Developer Kit** is a human–AI pair programming plugin for OpenAI Codex and Claude Code. It turns a feature request into a written acceptance plan, guides the agent through test-driven development (TDD), and brings the evidence back to you for review.

Start with **Strict** mode to review each proposed fix. Choose **Collaborative** to approve groups of scenarios, or **Autonomous** to let the agent work through an approved plan. You decide on new designs, dependencies, and final acceptance in all three modes.

[Install](#installation) · [Try a feature](#your-first-feature) · [Choose a mode](#collaboration-modes) · [Review a feature](#feature-review) · [FAQ](#faq) · [Contribute](#contributing)

## Installation

Use **Codex CLI** or **Claude Code**. The reviewer hook and mode resolver use **Python 3.11+** with the standard library. On Windows, the Claude Code hook also needs Git Bash from [Git for Windows](https://gitforwindows.org/).

### Install from GitHub

With Git installed, run the commands for your CLI in a terminal. If the repository requires authentication, sign in with an account that has read access.

**Codex CLI**

```sh
codex plugin marketplace add https://github.com/m0hamed-ux/developer-kit.git --ref main
codex plugin add developer-kit@developer-kit-dev
```

**Claude Code**

```sh
claude plugin marketplace add https://github.com/m0hamed-ux/developer-kit.git
claude plugin install developer-kit@developer-kit-dev
```

### Install offline from a local copy

1. [Download the ZIP](https://github.com/m0hamed-ux/developer-kit/archive/refs/heads/main.zip) or copy the entire repository to the target computer.
2. Extract it to a permanent folder. Keep the hidden `.agents`, `.codex-plugin`, and `.claude-plugin` directories.
3. Open a terminal in the folder containing `hooks/` and `skills/`. Run one of the following command pairs.

**Codex CLI**

```sh
codex plugin marketplace add .
codex plugin add developer-kit@developer-kit-dev
```

**Claude Code**

```sh
claude plugin marketplace add ./
claude plugin install developer-kit@developer-kit-dev
```

A local copy lets you install the plugin without fetching it from GitHub. Your coding agent may still need a network connection.

### Verify the installation

| Host | Check the plugin | Start using it |
| --- | --- | --- |
| Codex CLI | Run `codex plugin list --marketplace developer-kit-dev` and confirm Developer Kit is enabled. | Inspect the [reviewer hook](hooks/reviewer_gate.py) and trust it through `/hooks` or **Settings → Hooks** if you approve it. Start a new chat. |
| Claude Code | Run `claude plugin list` and look for `developer-kit@developer-kit-dev`. | Start a new session or run `/reload-plugins`. Look for `/developer-kit:plan-change` in the command menu. |

For host-specific setup, see [Codex hooks](https://developers.openai.com/codex/hooks) and [Claude Code plugin installation](https://code.claude.com/docs/en/plugins/install).

## Your first feature

Open the project you want to change. Invoke the planning skill in chat, then describe the behavior you want.

| Codex | Claude Code |
| --- | --- |
| `$developer-kit:plan-change` | `/developer-kit:plan-change` |

> Plan a room-booking feature. Reject overlapping bookings for the same room. Challenge ambiguous requirements and show me the acceptance tests before writing code.

The agent should save a plan under `docs/features/` and ask about boundaries. For example, can a meeting start at exactly 10:00 if the previous one ends at 10:00?

If you allow back-to-back meetings, the approved checklist might look like this.

- [ ] **AC1. Prevent double booking in the same room**
  - Acceptance test — compare a new booking with an existing 09:00–10:00 booking
    - [ ] Reject 09:30–10:30 in the same room and leave the original booking unchanged.
    - [ ] Accept 10:00–11:00 in the same room.
    - [ ] Accept 09:30–10:30 in a different room.

Once the plan matches your intent, tell the agent what to start.

> I approve the plan. Start with the first AC1 scenario using collaborative TDD.

In **Strict** mode, the agent should show the test command and evidence before asking to implement a fix. For example, a useful failure for the first scenario would be **expected rejection, observed a second confirmed booking**. A missing booking module would tell you only that the test setup is incomplete.

## The TDD workflow

1. **Plan.** [Plan change](skills/plan-change/SKILL.md) records numbered criteria, scenarios, edge cases, and unresolved decisions.
2. **Discover the design.** [Design discovery](skills/design-discovery/SKILL.md) presents a sequence or class diagram before a test or implementation commits to a new production boundary, such as a database adapter. New design decisions can surface at any step.
3. **Red → Green → Refactor.** [Collaborative TDD](skills/collaborative-tdd/SKILL.md) shows a test failing on the expected behavior (Red), makes the smallest change that passes it (Green), then simplifies the code where useful and reruns the checks (Refactor). The agent updates the checklist as tests pass. Use [Review TDD](skills/review-tdd/SKILL.md) for a read-only review of one test or change.
4. **Review and accept.** [Feature review](skills/review-feature/SKILL.md) starts after the entire approved scope passes its required checks. You decide how to handle findings and whether to accept the feature.

## Collaboration modes

**Strict is the default.** No configuration file is required. To change modes for one feature, tell the agent “Use Collaborative mode for this feature only.” A group is one or more scenarios from the acceptance plan.

| Mode | Select and close groups | Approve Green and verified existing behavior |
| --- | --- | --- |
| `strict` | You | You |
| `collaborative` | You | Agent, within your selected group |
| `autonomous` | Agent, in approved plan order | Agent, within approved scope |

**You keep final approval in every mode.** Requirements, scope changes, new design decisions, [technology selection and installation](skills/select-technology/SKILL.md), live integration checks, and review findings still come to you. Switching modes leaves pending questions open.

To make Collaborative mode the project default, add this to `.codex/developer-kit.toml` in the project you are developing. Both hosts use this path.

```toml
[collaboration]
mode = "collaborative"
```

A [feature override](skills/collaborative-tdd/references/collaboration-modes.md) takes precedence until acceptance. The [Python resolver](skills/collaborative-tdd/scripts/collaboration.py) reports delegated decisions. The skills guide the agent through approvals. These settings do not change host permissions.

## Feature review

Developer Kit defines three reviewer roles for the final code review. Each returns an assessment table with evidence for its conclusions, including any checks it could not verify.

| Reviewer | What does it check? |
| --- | --- |
| [Requirements reviewer](skills/requirements-reviewer/SKILL.md) | Did the implementation deliver every approved outcome? What could still fail despite passing tests? |
| [Design reviewer](skills/design-reviewer/SKILL.md) | Do contracts, dependencies, error paths, and diagrams match the approved design? |
| [Refactoring checker](skills/refactoring-checker/SKILL.md) | Do the code and tests satisfy all five SOLID principles? Which corrections change behavior and need a new failing test? |

The main agent presents every finding, including those it recommends dismissing, and waits for your decision before acting.

### Can I turn off reviewer subagents?

Yes. All three are enabled by default. Add this to the same `.codex/developer-kit.toml` to have the main agent perform all three checks locally.

```toml
[reviewers]
enabled = false
```

You can also [configure individual roles or override settings per feature](skills/review-feature/references/reviewer-settings.md). The [reviewer hook](hooks/reviewer_gate.py) checks launch eligibility. Reviewers are instructed to inspect files without edits, test runs, or further delegation. The hook does not create a read-only sandbox.

## FAQ

### What counts as a failing test in Developer Kit?

The test must reach an assertion about the agreed behavior and fail for the expected reason. A missing module, broken fixture, or compilation error leaves Red pending. If a meaningful test passes immediately, the agent records the existing behavior and follows the active mode's approval rule.

### Where does Developer Kit save plans and decisions?

Simple features use `docs/features/<feature>.md`. Complex features use `docs/features/<feature>/plan.md` with linked design and decision records. After acceptance, the agent adds a short entry to `docs/overview.md`. The [documentation workflow](skills/collaborative-tdd/references/documentation-standards.md) leaves your project's README untouched.

### Can I resume work in a new chat?

Yes. Ask the agent to [resume development](skills/resume-development/SKILL.md) and name the feature or provide its plan path. It compares the checkpoint with the current code and test evidence, then identifies the next unresolved decision. Ask for status only if you want a read-only handoff.

## Contributing

[Report a bug or propose a change](https://github.com/m0hamed-ux/developer-kit/issues). Include your CLI and version, collaboration mode, a minimal prompt, and what you expected the agent to do. Remove secrets and private project details from examples.

For a pull request, keep the change focused. Include a before-and-after interaction for [skill changes](skills/) or a regression test for [Python hooks](hooks/). Run the test suite from the plugin repository root with Python 3.11+.

```sh
python -m unittest discover -s tests -v
```

On systems where Python 3 is named `python3`, use that command instead. The suite covers [collaboration settings](tests/test_collaboration.py) and [reviewer eligibility](tests/test_reviewer_gate.py). For changes to agent behavior, describe what you tried in Codex or Claude Code and which decisions still required human approval.
