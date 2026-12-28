# Developer Kit

Developer Kit is a Codex plugin for making software development a joint effort between developers and coding agents. The goal is to give both sides a shared view of what they're building, why decisions were made, and how to verify the result.

## Project layout

- [Plugin manifest](.codex-plugin/plugin.json) defines the plugin and points Codex to its skills.
- [Local marketplace](.agents/plugins/marketplace.json) lets Codex discover and install the development copy.
- [Workflow proposal](PLAN.md) records the design decisions and pilot scenarios.

## Skills

The skills share [required design checks](skills/collaborative-tdd/references/implementation-standards.md). The agent evaluates suggestions independently, traces how the next change would affect the design, and pauses affected work on SOLID violations or conflicts with known requirements.

| Skill | Use it to |
| --- | --- |
| [`plan-change`](skills/plan-change/SKILL.md) | Challenge a request, agree on acceptance criteria, review the scenario checklist for edge cases, and choose a starting point. |
| [`select-technology`](skills/select-technology/SKILL.md) | Compare credible options with sources, recommend one, and ask for selection and installation decisions separately. |
| [`design-discovery`](skills/design-discovery/SKILL.md) | Compare designs and bring a sequence or class diagram to the developer for approval at any TDD phase. |
| [`collaborative-tdd`](skills/collaborative-tdd/SKILL.md) | Implement a selected scenario from the approved plan through Red, Green, Refactor, and human review. |
| [`resume-development`](skills/resume-development/SKILL.md) | Recover the active scenario, last verified result, and pending decision after an interruption or handoff. |
| [`review-tdd`](skills/review-tdd/SKILL.md) | Review a test or slice against its acceptance criteria, observed test runs, and approved scope. |
| [`review-feature`](skills/review-feature/SKILL.md) | Coordinate the three final reviewers and discuss verified blockers before sign-off. |
| [`requirements-reviewer`](skills/requirements-reviewer/SKILL.md) | Check the completed feature against the original request, approved changes, and evidence. |
| [`design-reviewer`](skills/design-reviewer/SKILL.md) | Check the delivered architecture against approved boundaries, contracts, and known changes. |
| [`refactoring-checker`](skills/refactoring-checker/SKILL.md) | Check finished code and tests for SOLID violations and clean-code problems that block acceptance. |

## Local installation

Run these commands from this directory to install the development copy in Codex.

```sh
codex plugin marketplace add .
codex plugin add developer-kit@developer-kit-dev
```

In a new Codex chat, start with a planning request.

```text
$developer-kit:plan-change Help me plan how to retry failed invoice imports.
```

The agent creates a plan under `docs/features/`. Once you've approved the plan and selected a scenario, invoke `$developer-kit:collaborative-tdd` and point it at that file. It records test evidence, checks off verified criteria, and adds any newly discovered cases for your review. Human acceptance is recorded separately from passing tests.

To pick up a feature in a new chat, try `$developer-kit:resume-development Where did we stop on docs/features/streams/plan.md?` The agent checks the plan's development state against the code, Git changes, and recorded results. A status request leaves the project untouched. Ask to continue and the agent returns to the last supported step, preserving prior approvals and pausing at any unresolved decision.

At any phase, a new tool, framework, library, or service triggers `select-technology`. You can also ask `$developer-kit:select-technology` directly. The agent checks what the project already supports, compares alternatives, and explains its recommendation. You can approve the choice, defer installation, or explicitly approve both together. The feature plan records the scope of each approval so routine reuse can continue without repeated prompts.

The first new production boundary requires approval of a sequence or class diagram before the agent commits to it. Green approval requires an observed failure of the agreed behavior. A missing class or module leaves the test in setup.

TDD tests use public interfaces and mocks or fakes for dependencies. Live integration checks are tracked separately and require approval.

## Independent final review

After all approved scenarios, implementation, refactoring, and required checks are complete, `collaborative-tdd` hands off to `review-feature`. The coordinator launches one subagent per enabled specialty and performs disabled checks itself. Each receives the same feature evidence and its own instructions for read-only review. The three reviewers stay idle during planning, design discovery, implementation, and slice review.

The coordinator checks the reports against the code, combines duplicate findings, and brings only confirmed blockers to the developer. If a reviewer cannot run, it identifies the missing review before sign-off. The developer decides whether to approve follow-up work or accept a clear feature.

### Switch reviewers on or off

All three reviewers are enabled by default. Ask `$developer-kit:plan-change Disable subagents for this project` or `$developer-kit:plan-change Enable only the design reviewer for Streams`. You can also edit `.codex/developer-kit.toml` in your project.

```toml
[reviewers]
enabled = true

[reviewers.requirements]
enabled = true

[reviewers.design]
enabled = true

[reviewers.refactoring]
enabled = false
```

Set the master switch to `false` for a main-agent-only final review. A feature can override each setting in its plan's YAML header. See [reviewer settings](skills/review-feature/references/reviewer-settings.md) for precedence and the complete plan format.

### Activate the completion hook

The bundled Python hook requires Python 3.11+ and uses only the standard library. On macOS and Linux, make `python3` available. On Windows the launcher can use an existing interpreter through `py`, `uv`, or `python.exe`. No package installation is needed.

Review and trust the Developer Kit hook in Codex **Settings → Hooks** or the CLI's `/hooks` menu after installing or updating. The [PreToolUse hook](hooks/reviewer_gate.py) checks tagged reviewer launches against the project settings, feature header, and acceptance checklist. It leaves unrelated agents alone. It checks recorded state only. The coordinator still verifies the actual evidence. A disabled or untrusted hook, an unavailable runtime, a hook error, or an unrecognized request can leave the skill instructions as the only check.

Run the regression tests with `python -m unittest discover -s tests` using Python 3.11 or newer.

## Feature documentation

All ten skills follow the [documentation standards](skills/collaborative-tdd/references/documentation-standards.md). Developer Kit keeps documentation under your project's `docs/` directory and never edits your project's `README.md`.

- **Simple features** keep the checklist, decisions, rationale, diagrams, and test results together in a file such as `docs/features/empty-cart.md`.
- **Complex features** start at `docs/features/streams/plan.md`. The plan links to `design.md` for the current approved design and to individual files under `decisions/` for significant choices, alternatives, consequences, and changes of direction.

If the feature grows, the agent asks before splitting the file. After you accept the whole feature, the agent adds or updates a short description and links in `docs/overview.md`. Deferred work stays in the feature documentation.
