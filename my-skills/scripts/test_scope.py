import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("validate_scope.py")


class ScopeTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "repo"
        self.repo.mkdir()
        self.baseline = self.repo.parent / "baseline.json"
        self.git("init", "-q")
        self.source = self.repo / "source"
        self.source.write_text("staged")
        self.git("add", "source")
        self.source.write_text("dirty")
        self.test = self.repo / "test file"
        self.test.write_text("untracked")
        self.validate("snapshot", 0)

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, check=True)

    def validate(self, action, code, *args):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), action, self.baseline, *args],
            cwd=self.repo, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout

    def test_dirty_and_untracked(self):
        self.validate("check", 0)
        self.source.write_text("edited")
        self.assertIn("source", self.validate("check", 1, "--allow", "src*"))
        self.validate("check", 0, "--allow", "source")
        self.test.write_text("changed")
        self.assertIn("test file", self.validate("check", 1, "--allow", "source"))
        self.validate("check", 0, "--allow", "source", "--allow", "test file")

    def test_index_protected_even_for_allowed_files(self):
        self.git("add", "source")
        self.assertIn("index", self.validate("check", 1, "--allow", "source"))

    def test_rename_checks_both_paths(self):
        self.source.rename(self.repo / "new")
        self.assertIn("new", self.validate("check", 1, "--allow", "source"))
        self.assertIn("source", self.validate("check", 1, "--allow", "new"))

    def test_baseline_protection(self):
        self.validate("snapshot", 2)
        self.baseline = self.repo / "inside"
        self.validate("snapshot", 2)


if __name__ == "__main__":
    unittest.main()
