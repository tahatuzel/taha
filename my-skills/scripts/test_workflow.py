"""Exercise the installed helpers as independent processes in a private checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from test_plan import PLAN

INSTALL = Path(__file__).resolve().parents[2] / "install.py"


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.root = self.tmp / "pilot project"
        self.root.mkdir()
        self.call("git", "init", "-q")
        self.call(sys.executable, INSTALL, self.root)

    def call(self, *args, code=0, root=None):
        env = os.environ.copy()
        env.pop("PYTHONDONTWRITEBYTECODE", None)
        run = subprocess.run(args, cwd=root or self.root, env=env, text=True, capture_output=True)
        self.assertEqual(run.returncode, code, run.stdout + run.stderr)
        return run.stdout + run.stderr

    def script(self, name, *args, **kwargs):
        return self.call(sys.executable, f".taha/scripts/{name}.py", *args, **kwargs)

    def test_install_and_protection(self):
        ignore = (self.root / ".gitignore").read_bytes()
        self.call(sys.executable, INSTALL, self.root)
        self.call(sys.executable, INSTALL, self.root, "--check")
        self.assertEqual((self.root / ".gitignore").read_bytes(), ignore)
        self.assertFalse((self.root / "AGENTS.md").exists())
        self.assertEqual(self.call("git", "status", "--short").strip(), "?? .gitignore")
        scope = self.tmp / "scope"
        self.script("validate_scope", "snapshot", scope)
        request = ".taha/.ai/001-request.txt"
        skill = ".agents/skills/learn/SKILL.md"
        (self.root / request).write_text("changed")
        (self.root / skill).write_text("edited")
        (self.root / ".taha/.ai/decisions.json").unlink()
        result = self.script("validate_scope", "check", scope, "--allow", request, code=1)
        for path in (request, skill, "decisions.json"):
            self.assertIn(path, result)
        self.call(sys.executable, INSTALL, self.root, code=1)
        self.assertEqual((self.root / skill).read_text(), "edited")

    def test_interrupted_step_and_replay(self):
        plan = Path(".taha/.ai/plans/001-demo.md")
        (self.root / plan).parent.mkdir()
        (self.root / plan).write_text(PLAN.replace('"python"', json.dumps(sys.executable)), encoding="utf8")
        (self.root / plan.with_name("001-request.txt")).write_text("Enforce limit")
        demo = self.root / "demo.py"
        demo.write_text("def allowed(n): return True")
        self.script("repo_map", ".", "--output", ".taha/.ai/repo_map.md")
        self.script("validate_plan", plan)
        scope = self.tmp / "test-scope"
        self.script("validate_scope", "snapshot", scope)
        (self.root / "probe.py").write_text(
            "import sys\nsys.dont_write_bytecode = True\nfrom demo import allowed\n"
            "if allowed(3): print('limit ignored'); raise SystemExit(1)\n"
            "assert allowed(2)\nprint('limit enforced')")
        self.script("verify", plan, "V1", "baseline")
        self.script("validate_scope", "check", scope, "--allow", "probe.py")
        self.assertFalse(list(self.root.rglob("*.pyc")))
        copy = self.tmp / "replay"
        shutil.copytree(self.root, copy)
        self.script("verify", plan, "S1", "before", "--state", self.tmp / "lost")
        demo.write_text("def allowed(n): return n <= 2")
        self.script("verify", plan, "S1", "before", "--state", self.tmp / "retry", code=1)
        self.script("verify", plan, "V1", "current")
        replay = self.tmp / "fresh"
        self.script("verify", plan, "S1", "before", "--state", replay, root=copy)
        shutil.copyfile(demo, copy / "demo.py")
        self.script("verify", plan, "S1", "after", "--state", replay, code=1)
        self.script("verify", plan, "S1", "after", "--state", replay, root=copy)
        self.script("verify", plan, "V1", "current")
