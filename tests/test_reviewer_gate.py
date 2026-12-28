import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


HOOK = Path(__file__).resolve().parents[1] / "hooks" / "reviewer_gate.py"
PLAN = """---
feature: streams
phase: final-review
implementation_complete: true
refactoring_complete: true
required_checks_passed: true
review_status: pending
---
# Streams
## Acceptance criteria
- [x] **AC1. Acknowledge success**
  - Acceptance test — successful handler
    - [x] Event 7 succeeds and is acknowledged once
- [x] **AC2. Leave failed events pending**
  - Acceptance test — failed handler
    - [x] Event 8 fails and stays pending
## Edge cases and deferred work
- [ ] Explicitly deferred retries
"""


class ReviewerGateTest(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        self.plan = self.root / "docs/features/streams.md"
        self.plan.parent.mkdir(parents=True)
        self.config = self.root / ".codex/developer-kit.toml"
        self.config.parent.mkdir()
        self.write(PLAN)

    def write(self, body):
        self.plan.write_text(body, encoding="utf-8")

    def check(self, role="design-reviewer", *, args=None, cwd=None, tool="spawn_agent"):
        if args is None:
            args = {"message": f"Developer-Kit-Review: {role} streams\nInspect the feature."}
        payload = {"hook_event_name": "PreToolUse", "cwd": str(cwd or self.root),
                   "tool_name": tool, "tool_input": args}
        proc = subprocess.run([sys.executable, "-I", "-B", str(HOOK)],
                              input=json.dumps(payload), text=True,
                              capture_output=True, check=True)
        output = json.loads(proc.stdout)
        if output == {}:
            return None
        result = output["hookSpecificOutput"]
        self.assertEqual(result["hookEventName"], "PreToolUse")
        self.assertEqual(result["permissionDecision"], "deny")
        return result["permissionDecisionReason"]

    def test_default_all_roles_and_both_layouts(self):
        for role in ("design-reviewer", "requirements-reviewer", "refactoring-checker"):
            self.assertIsNone(self.check(role))
        folder = self.plan.with_suffix("")
        folder.mkdir()
        self.plan.rename(folder / "plan.md")
        self.assertIsNone(self.check(cwd=folder, tool="Agent"))

    def test_project_switches_and_feature_precedence(self):
        self.config.write_text("[reviewers]\nenabled = false\n", encoding="utf-8")
        self.assertIn("disabled", self.check() or "")
        self.write(PLAN.replace("phase:", "reviewers_enabled: true\nphase:"))
        self.assertIsNone(self.check())
        self.config.write_text("[reviewers.design]\nenabled = false\n", encoding="utf-8")
        self.assertIn("disabled", self.check())
        self.assertIsNone(self.check("requirements-reviewer"))
        self.write(PLAN.replace("phase:", "design_enabled: true\nrefactoring_enabled: false\nphase:"))
        self.assertIsNone(self.check())
        self.assertIn("disabled", self.check("refactoring-checker"))
        self.write(PLAN.replace("phase:", "reviewers_enabled: false\nphase:"))
        self.assertIn("disabled", self.check("requirements-reviewer"))

    def test_incomplete_or_repeated_reviews(self):
        for field in ("implementation_complete", "refactoring_complete", "required_checks_passed"):
            with self.subTest(field=field):
                self.write(PLAN.replace(field + ": true", field + ": false"))
                self.assertIn(field, self.check() or "")
        for old, new in (("final-review", "implementation"), ("status: pending", "status: complete"),
                         ("status: pending", "status: discussion"), ("status: pending", "status: blocked"),
                         ("[x] **AC2", "[ ] **AC2"), ("[x] Event 8", "[ ] Event 8"),
                         ("## Acceptance criteria", "## Nothing"), ("[x] Event 8", "Event 8"),
                         ("**AC2", "**AC1"), ("[x] Event 8", "[?] Event 8")):
            with self.subTest(change=new):
                self.write(PLAN.replace(old, new))
                self.assertTrue(self.check())

    def test_claude_agent_prompt(self):
        args = {"subagent_type": "general-purpose",
                "prompt": "Developer-Kit-Review: design-reviewer streams\nCheck the design."}
        self.assertIsNone(self.check(tool="Agent", args=args))
        self.write(PLAN.replace("final-review", "implementation"))
        self.assertTrue(self.check(tool="Agent", args=args))
        self.assertTrue(self.check(tool="Agent", args={"prompt": "Use /developer-kit:design-reviewer"}))
        self.assertIsNone(self.check(tool="Agent", args={"prompt": "Review the UI"}))

    def test_unrelated_agents_are_untouched(self):
        self.plan.unlink()
        self.assertIsNone(self.check(args={"message": "Review the design of AC1", "task_name": "design"}))
        self.assertIsNone(self.check(tool="update_plan"))
        self.assertTrue(self.check())

    def test_bundled_command_and_plan_template(self):
        root = HOOK.parents[1]
        manifest = json.loads((root / ".codex-plugin/plugin.json").read_text(encoding="utf-8"))
        config = json.loads((root / manifest["hooks"]).read_text(encoding="utf-8"))
        rule, = config["hooks"]["PreToolUse"]
        self.assertRegex("spawn_agent", rule["matcher"])
        self.assertIsNone(re.search(rule["matcher"], "apply_patch"))
        hook, = rule["hooks"]
        template = (root / "skills/plan-change/SKILL.md").read_text(encoding="utf-8")
        draft = template.split("```markdown\n", 1)[1].split("```", 1)[0].replace("feature-name", "streams")
        self.write(draft)
        self.assertTrue(self.check())
        self.write(draft.replace("planning", "final-review").replace(": false", ": true")
                   .replace("[ ]", "[x]"))
        self.assertIsNone(self.check())
        self.config.write_text("[reviewers]\nenabled = false\n", encoding="utf-8")
        event = {"hook_event_name": "PreToolUse", "tool_name": "spawn_agent",
                 "cwd": str(self.root), "tool_input": {
                     "message": "Developer-Kit-Review: requirements-reviewer streams"}}
        windows = os.name == "nt"
        command = hook["commandWindows" if windows else "command"]
        proc = subprocess.run(command, shell=not windows, input=json.dumps(event),
                              env=dict(os.environ, PLUGIN_ROOT=str(root)), text=True,
                              cwd=self.root, timeout=hook["timeout"], capture_output=True, check=True)
        result = json.loads(proc.stdout)["hookSpecificOutput"]
        self.assertEqual(result["permissionDecision"], "deny")
        self.assertIn("disabled", result["permissionDecisionReason"])

    def test_malformed_or_conflicting_state_cannot_grant_permission(self):
        for bad in ("# old plan", PLAN.replace("streams", "other"), PLAN.replace(
                "phase:", "reviewers_enabled: yes\nphase:"), PLAN.replace(
                "phase:", "phase: planning\nphase:")):
            self.write(bad)
            self.assertTrue(self.check())
        self.write(PLAN)
        for bad in ("[broken", '[reviewers]\nenabled = "false"', "[reviewers.desgin]\nenabled = false"):
            self.config.write_text(bad, encoding="utf-8")
            self.assertTrue(self.check())
        self.config.unlink()
        alternate = self.plan.with_suffix("") / "plan.md"
        alternate.parent.mkdir()
        alternate.write_text(PLAN, encoding="utf-8")
        self.assertTrue(self.check())

    def test_identification_and_message_variants(self):
        for args in ({"task_name": "dk_design_reviewer", "message": "review"},
                     {"message": "Use $developer-kit:refactoring-checker"},
                     {"message": "Developer-Kit-Review: design-reviewer ../other"},
                     {"message": "Developer-Kit-Review: unknown streams"},
                     {"message": "Developer-Kit-Review: design-reviewer streams",
                      "task_name": "dk_requirements_reviewer"}):
            self.assertTrue(self.check(args=args))
        args = {"items": [{"type": "text", "text": "Developer-Kit-Review: design-reviewer streams"}]}
        self.assertIsNone(self.check(args=args))
        self.write(PLAN.replace("final-review", "planning"))
        self.assertTrue(self.check(args=args))
