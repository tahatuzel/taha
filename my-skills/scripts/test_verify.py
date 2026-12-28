import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from test_plan import PLAN
from validate_plan import validate


class VerificationTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.state = Path(directory.name) / "baseline.json"
        self.root = Path(directory.name) / "project"
        self.root.mkdir()
        (self.root / "probe.py").write_text(
            "from demo import enforced\n"
            "print('limit enforced' if enforced else 'limit ignored')\n"
            "raise SystemExit(0 if enforced else 1)\n")
        self.demo = self.root / "demo.py"
        self.plan = self.root / "001-demo.md"
        (self.root / "001-request.txt").write_text("Check limit")
        self.fixture = PLAN.replace('"python"', json.dumps(sys.executable))
        self.plan.write_text(self.fixture, encoding="utf8")

    def test_bad_specs(self):
        for old, new in [
            ('```json', '```text'), ('"step"', 'bad'), ('"S1"', '"S2"'),
            ('"T1"', '"T2"'), ('"exit":1', '"exit":0'),
            ('"exit":0', '"exit":false'), ('"exit":0', '"exit":1,"exit":0'),
            ('"command"', '"typo"'), ('"limit ignored"', '""'),
            ('"red":{"exit":1,"stdout":"limit ignored"},', ''),
            ('red_to_green', 'green_to_green'), ('red_to_green', 'unknown'),
            ('(AC1)', '(missing)'), ('(T1, S1, V1)', '(V1)'),
            ('["probe.py"]', '["../probe.py"]'),
            ('(T1)', '(unlinked)'),
            ('### S1', '### S2 - Other\n### S1'),
            ('### V1', '### V2 - Empty\n### V1'),
        ]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                self.plan.write_text(self.fixture.replace(old, new), encoding="utf8")
                validate(self.plan)

    def test_unrelated_manual_check(self):
        plan = self.fixture.replace("## Acceptance Criteria",
            '### V2 - Logo\n```json\n{"manual":"Inspect color"}\n```\n## Acceptance Criteria')
        self.plan.write_text(plan.replace("S1, V1", "S1, V2"), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "AC1"):
            validate(self.plan)

    def two_cases(self):
        block = self.fixture.split("## Verification\n")[1].split("## Acceptance")[0]
        plan = self.fixture.replace("## Implementation Steps", "### T2 - Other (AC1)\n## Implementation Steps")
        plan = plan.replace("(T1)", "(T1, T2)").replace("S1, V1", "S1, T2, V1, V2")
        second = block.replace("T1", "T2").replace("V1", "V2")
        return plan.replace("## Acceptance Criteria", second + "## Acceptance Criteria")

    def test_duplicate_command(self):
        self.plan.write_text(self.two_cases(), encoding="utf8")
        with self.assertRaisesRegex(ValueError, "distinct"):
            validate(self.plan)

    def test_all_cases_must_match(self):
        first, second = self.two_cases().split("### V2")
        second = second.replace("probe.py", "preserved.py").replace("red_to_green", "green_to_green")
        second = second.replace('"red":{"exit":1,"stdout":"limit ignored"},', "")
        self.plan.write_text(first + "### V2" + second, encoding="utf8")
        (self.root / "preserved.py").write_text(
            "from demo import preserved\nprint('limit enforced' if preserved else 'regression')")
        self.demo.write_text("enforced = False\npreserved = False")
        self.assertIn("V2 green mismatch", self.check("before", 1))
        self.assertFalse(self.state.exists())
        self.demo.write_text("enforced = False\npreserved = True")
        self.check("before", 0)
        self.demo.write_text("enforced = True\npreserved = False")
        self.assertIn("V2 green mismatch", self.check("after", 1))
        self.demo.write_text("enforced = True\npreserved = True")
        self.check("after", 0)

    def check(self, phase, code):
        gate = phase in ("before", "after")
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("verify.py").resolve()),
             self.plan, "S1" if gate else "V1", phase,
             *(["--state", self.state] if gate else [])],
            cwd=self.root, capture_output=True, text=True,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        self.assertEqual(result.returncode, code, result.stderr)
        return result.stderr

    def test_transition(self):
        self.demo.write_text("enforced = True")
        self.check("current", 0)
        self.assertIn("baseline", self.check("after", 1))
        self.check("before", 1)
        self.assertFalse(self.state.exists())
        self.demo.write_text("enforced = False")
        self.check("before", 0)
        self.check("after", 1)
        self.demo.write_text("enforced = True")
        self.check("after", 0)
        self.assertIn("baseline", self.check("after", 1))

    def test_wrong_failure(self):
        for command in ("print('wrong assertion'); exit(1)", "print('limit ignored')"):
            (self.root / "probe.py").write_text(command)
            self.check("before", 1)
            self.assertFalse(self.state.exists())

    def test_changed_inputs(self):
        self.demo.write_text("enforced = False")
        self.check("before", 0)
        self.demo.write_text("enforced = True")
        self.plan.write_text(self.fixture + "\n", encoding="utf8")
        self.assertIn("baseline", self.check("after", 1))
        self.plan.write_text(self.fixture, encoding="utf8")
        (self.root / "probe.py").write_text("print('limit enforced')")
        self.assertIn("baseline", self.check("after", 1))

    def test_preserved(self):
        plan = self.fixture.replace('"red":{"exit":1,"stdout":"limit ignored"},', '')
        self.plan.write_text(plan.replace("red_to_green", "green_to_green"), encoding="utf8")
        self.demo.write_text("enforced = True")
        self.check("baseline", 0)
        self.assertFalse(self.state.exists())
        self.check("before", 0)
        self.check("after", 0)
