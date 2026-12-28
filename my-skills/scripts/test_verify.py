import json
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
        self.root = Path(directory.name)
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
            ('(T1)', '(unlinked)'),
            ('### S1', '### S2 - Other\n### S1'),
            ('### V1', '### V2 - Empty\n### V1'),
        ]:
            with self.subTest(new=new), self.assertRaises(ValueError):
                self.plan.write_text(self.fixture.replace(old, new), encoding="utf8")
                validate(self.plan)

    def check(self, phase, code):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("verify.py").resolve()),
             self.plan, "V1", phase], cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr)

    def test_transition(self):
        probe = self.root / "probe.py"
        self.check("before", 1)
        probe.write_text("print('wrong assertion'); exit(1)")
        self.check("before", 1)
        probe.write_text("print('limit ignored')")
        self.check("before", 1)
        probe.write_text("print('limit ignored'); exit(1)")
        self.check("before", 0)
        self.check("after", 1)
        probe.write_text("print('limit enforced')")
        self.check("after", 0)
        self.check("before", 1)

    def test_preserved(self):
        self.plan.write_text(self.fixture.replace('"red":{"exit":1,"stdout":"limit ignored"},', ''), encoding="utf8")
        (self.root / "probe.py").write_text("print('limit enforced')")
        self.check("before", 0)
        self.check("after", 0)
