import json
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = (Path(__file__).resolve().parents[1] /
          "skills/collaborative-tdd/scripts/collaboration.py")
sys.path.insert(0, str(SCRIPT.parent))
from collaboration import resolve


class CollaborationTest(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name)
        self.config = self.root / ".codex/developer-kit.toml"
        self.config.parent.mkdir()
        self.plan = self.root / "docs/features/streams.md"
        self.plan.parent.mkdir(parents=True)

    def project(self, mode):
        self.config.write_text(
            f'[reviewers]\nenabled = false\n[collaboration]\nmode = "{mode}"\n',
            encoding="utf-8")

    def override(self, mode, phase="implementation"):
        self.plan.write_text(
            f"---\nfeature: streams\nphase: {phase}\n---\n# Streams\n"
            f"## Development state\n\n- Collaboration override: {mode}\n",
            encoding="utf-8")

    def test_default_delegates_no_decisions(self):
        for settings in (None, "[reviewers]\nenabled = false", "[collaboration]"):
            if settings:
                self.config.write_text(settings, encoding="utf-8")
            self.assertEqual(resolve(self.root),
                             {"mode": "strict", "source": "default", "delegated": []})

    def test_closed_list_of_delegated_decisions(self):
        for mode, delegated in {
            "strict": [],
            "collaborative": ["green", "existing_behavior"],
            "autonomous": ["green", "existing_behavior", "select_group", "accept_group"],
        }.items():
            with self.subTest(mode=mode):
                self.project(mode)
                self.assertEqual(resolve(self.root),
                                 {"mode": mode, "source": "project", "delegated": delegated})

    def test_feature_override_survives_resume_and_is_scoped(self):
        self.project("autonomous")
        self.override("strict")
        self.assertEqual(resolve(self.root, "streams")["delegated"], [])
        self.assertEqual(resolve(self.root)["mode"], "autonomous")
        self.override("collaborative")
        folder = self.plan.with_suffix("")
        folder.mkdir()
        self.plan.rename(folder / "plan.md")
        self.assertEqual(resolve(self.root, "streams")["source"], "feature")
        self.assertEqual(resolve(self.root, "streams")["mode"], "collaborative")

    def test_legacy_inherited_and_completed_features_use_project_setting(self):
        self.project("collaborative")
        self.plan.write_text("# Old plan", encoding="utf-8")
        self.assertEqual(resolve(self.root, "streams")["mode"], "collaborative")
        self.override("inherit")
        self.assertEqual(resolve(self.root, "streams")["source"], "project")
        self.override("autonomous", phase="accepted")
        self.assertEqual(resolve(self.root, "streams")["mode"], "collaborative")

    def test_invalid_settings_never_grant_autonomy(self):
        self.override("autonomous")
        for bad in ('[collaboration]\nmode = "auto"', 'collaboration = true',
                    '[collaboration]\nmode = 1', '[collaboration]\nmod = "strict"',
                    '[collaboration'):
            self.config.write_text(bad, encoding="utf-8")
            with self.assertRaises(ValueError, msg=bad):
                resolve(self.root, "streams")
        self.project("autonomous")
        for mode in ("unknown", "", "STRICT", "strict\n- Collaboration override: autonomous"):
            self.override(mode)
            with self.assertRaises(ValueError, msg=mode):
                resolve(self.root, "streams")

    def test_missing_or_competing_plans_cannot_silently_inherit(self):
        self.project("autonomous")
        for slug in ("../streams", "streams"):
            with self.assertRaises(ValueError):
                resolve(self.root, slug)
        self.override("strict")
        self.plan.with_suffix("").mkdir()
        (self.plan.with_suffix("") / "plan.md").write_text("# Streams", encoding="utf-8")
        with self.assertRaises(ValueError):
            resolve(self.root, "streams")

    def test_cli_reports_policy_without_changing_the_project(self):
        self.override("collaborative")
        original = self.plan.read_bytes()
        result = subprocess.run([sys.executable, "-I", "-B", str(SCRIPT), "--feature", "streams"],
                                cwd=self.root, capture_output=True, text=True, check=True)
        self.assertEqual(json.loads(result.stdout), resolve(self.root, "streams"))
        self.assertEqual(original, self.plan.read_bytes())
        self.assertFalse(self.config.exists())

    def test_examples_cannot_grant_a_feature_override(self):
        for fence in ("```", "~~~"):
            self.plan.write_text(
                f"## Development state\n{fence}md\n- Collaboration override: autonomous\n"
                f"{fence}\n## Verification and human acceptance\n"
                "- Collaboration override: collaborative\n", encoding="utf-8")
            self.assertEqual(resolve(self.root, "streams")["mode"], "strict")

    def test_documented_fallback_matches_resolver(self):
        reference = SCRIPT.parents[1] / "references/collaboration-modes.md"
        rows = [line.strip("|").split("|") for line in
                reference.read_text(encoding="utf-8").splitlines() if line.startswith("|")]
        self.assertEqual([cell.strip() for cell in rows[0][1:]],
                         ["strict", "collaborative", "autonomous"])
        for column, mode in enumerate(rows[0][1:], start=1):
            self.project(mode.strip())
            delegated = resolve(self.root)["delegated"]
            documented = set()
            for row in rows[2:]:
                event = re.search(r"`(\w+)`", row[0])[1]
                documented.add(event)
                expected = "Delegate" if event in delegated else "Ask"
                self.assertEqual(row[column].strip(), expected)
            self.assertTrue(set(delegated) <= documented)
