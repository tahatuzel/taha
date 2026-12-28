import json
import tempfile
import unittest
from pathlib import Path

import validate_decisions
import validate_plan


SKILLS = Path(__file__).resolve().parents[1]
TEMPLATES = SKILLS.parent / "templates"


@unittest.skipUnless(TEMPLATES.is_dir(), "source templates unavailable in installed bundle")
class TemplateTests(unittest.TestCase):
    def test_local_guidance_matches_learn(self):
        example = (TEMPLATES / "local-AGENTS.md").read_text(encoding="utf8")
        bundled = (SKILLS / "learn/assets/local-AGENTS.md").read_text(encoding="utf8")
        self.assertEqual(example, bundled)
        self.assertIn(".taha/.ai/AGENTS.md", example)

    def test_plan_example(self):
        with tempfile.TemporaryDirectory() as directory:
            plan = Path(directory) / "001-export-task-titles.md"
            plan.write_bytes((TEMPLATES / "plan-example.md").read_bytes())
            (plan.parent / "001-request.txt").write_text("Export task titles as CSV.")
            validate_plan.validate(plan)

    def test_initial_decisions(self):
        path = TEMPLATES / "ai-workspace/decisions.json"
        validate_decisions.validate(json.loads(path.read_text(encoding="utf-8-sig")))
