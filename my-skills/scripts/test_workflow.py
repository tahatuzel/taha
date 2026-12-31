"""Exercise the installed helpers as independent processes in a private checkout."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from test_plan import PLAN, task_plan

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

    def test_selected_plan_workflow_contract(self):
        source = INSTALL.parent
        readme = (source / "README.md").read_text(encoding="utf-8")
        scope = (source / "my-skills" / "plan-scope.md").read_text(encoding="utf-8")
        bug_fix = (source / "my-skills" / "bug-fix" / "SKILL.md").read_text(encoding="utf-8")

        self.assertIn("create-vision", readme)
        self.assertIn("plan-review <plan>.md", readme)
        self.assertIn("create-test <plan>.md", readme)
        self.assertIn("test-review <plan>.md", readme)
        self.assertIn("implement-plan <plan>.md", readme)
        self.assertIn("bug-fix", readme)
        implementation = (self.root / ".agents/skills/implement-plan/SKILL.md").read_text(encoding="utf-8")
        self.assertNotIn("have passed test review", implementation)
        self.assertNotIn("only after test review reports", scope)
        self.assertIn("unrestricted recovery route", bug_fix)

        for content in (
            readme,
            scope,
            bug_fix,
            (source / "my-skills" / "plan-review" / "SKILL.md").read_text(encoding="utf-8"),
            (source / "my-skills" / "test-review" / "SKILL.md").read_text(encoding="utf-8"),
            (source / "my-skills" / "create-test" / "SKILL.md").read_text(encoding="utf-8"),
            (source / "my-skills" / "implement-plan" / "SKILL.md").read_text(encoding="utf-8"),
        ):
            self.assertNotIn("whole-work", content)
            self.assertNotIn("work-wide", content)
            self.assertNotIn("SCOPE: work", content)

    def test_selected_plan_without_review_history(self):
        plans = self.root / ".taha/.ai/plans"
        plans.mkdir()
        plan = plans / "001-demo.md"
        plan.write_text(PLAN.replace('"python"', json.dumps(sys.executable)), encoding="utf8")
        (plans / "001-request.txt").write_text("Enforce limit")
        (plans / "001-demo-part-2.md").write_text("Incomplete sibling draft")
        self.script("validate_plan", "--single-mission", plan)
        (self.root / "probe.py").write_text(
            "from demo import allowed\n"
            "if allowed(3): print('limit ignored'); raise SystemExit(1)\n"
            "assert allowed(2)\nprint('limit enforced')\n")
        demo = self.root / "demo.py"
        demo.write_text("def allowed(n): return True")
        self.script("verify", plan, "V1", "baseline")
        state = self.tmp / "state"
        self.script("verify", plan, "S1", "before", "--state", state)
        demo.write_text("def allowed(n): return n <= 2")
        self.script("verify", plan, "S1", "after", "--state", state)
        self.script("verify", plan, "V1", "current")

    def test_independent_tasks_then_combined_review(self):
        plans = self.root / ".taha/.ai/plans"
        plans.mkdir()
        plan = plans / "001-demo.md"
        (plans / "001-request.txt").write_text("Enforce limits")
        source = task_plan({
            "S1": {"needs": [], "writes": ["probe.py", "a"]},
            "S2": {"needs": [], "writes": ["probe2.py", "b"]},
            "S3": {"needs": ["S1", "S2"], "writes": ["probe3.py", "c"]},
        })
        source = source.replace("## Acceptance Criteria",
                                '### V4 - Manual\n```json\n{"manual":"Inspect result"}\n```\n## Acceptance Criteria')
        source += "- [ ] AC4 - Inspect result (V4)\n"
        plan.write_text(source.replace('"python"', json.dumps(sys.executable)), encoding="utf8")
        self.script("validate_plan", "--require-tasks", plan)
        # Future probes do not exist while each independent task runs.
        for step, probe, output in (("S2", "probe2.py", "b"), ("S1", "probe.py", "a"), ("S3", "probe3.py", "c")):
            inputs = "abc" if step == "S3" else output
            (self.root / probe).write_text(
                "from pathlib import Path\n"
                f"if not all(Path(x).exists() for x in {inputs!r}):\n"
                "    print('limit ignored'); raise SystemExit(1)\n"
                "print('limit enforced')\n")
            state = self.tmp / step
            self.script("verify", plan, step, "before", "--state", state)
            (self.root / output).touch()
            self.script("verify", plan, step, "after", "--state", state)
        result = self.script("verify", plan, "all", "current")
        self.assertEqual(result.count("matched green"), 3)
        self.assertIn("V4 requires separate manual", result)
        (self.root / "a").unlink()
        result = self.script("verify", plan, "all", "current", code=1)
        self.assertIn("V1 green mismatch", result)
        self.assertIn("V2 matched green", result)
        self.assertIn("V3 green mismatch", result)
        self.script("verify", plan, "all", "baseline", code=2)

    def test_review_repair_across_sessions(self):
        plans = self.root / ".taha/.ai/plans"
        plans.mkdir()
        plan = plans / "001-demo.md"
        plan.write_text(PLAN, encoding="utf8")
        request = plans / "001-request.txt"
        request.write_text("Enforce limit")
        args = ("review_state", plan, "test-review", "S1")
        self.assertEqual(self.script(*args, "show").strip(), "INITIAL")
        finding = "F1 AC1/T1 reject over-limit input without writes"
        self.script(*args, "save", finding, "F2 verify the limit itself")
        self.script(*args, "save", finding)
        for phase, scope in [("review", "S1"), ("test-review", "S2"), ("test-review", "all")]:
            self.assertEqual(self.script("review_state", plan, phase, scope, "show").strip(), "INITIAL")
        (self.root / "probe.py").write_text("assert True")
        state = json.loads(self.script(*args, "show"))
        self.assertEqual(state, {"mode": "RECHECK", "round": 1, "open": [finding], "changed": ["probe.py"]})
        self.script(*args, "save", finding)
        self.assertEqual(json.loads(self.script(*args, "show"))["round"], 2)
        self.assertNotIn("reviews", self.call("git", "status", "--short"))
        request.write_text("Replace behavior")
        self.assertEqual(self.script(*args, "show").strip(), "INITIAL")
        self.script(*args, "save", "F3 replacement")
        self.script(*args, "close")
        self.assertEqual(self.script(*args, "show").strip(), "INITIAL")
        self.script("review_state", plan, "test-review", "../S2", "save", finding, code=2)
        (self.root / ".gitignore").write_text("/.agents/skills/\n")
        failure = self.script(*args, "save", finding, code=2)
        self.assertIn("cannot confirm review cache is ignored", failure)
        self.assertFalse(list((self.root / ".taha/reviews").glob("*.json")))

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
