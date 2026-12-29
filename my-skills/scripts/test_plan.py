import tempfile
import unittest
from pathlib import Path

from validate_plan import validate


PLAN = """---
id: "001"
slug: "demo"
title: "Demo"
status: "draft" # pending
part_no: "1/1"
decision_ids: []
depends_on: []
created_at: "2026-12-01"
updated_at: "2026-12-01"
---
# 001 — Demo
## Goal
Check a limit.
## Target Files
demo.py
## Non-Goals
Other changes.
## Test Spec
### T1 — Limit exceeded (AC1)
## Implementation Steps
### S1 — Enforce limit (T1)
## Verification
### V1 - Check T1
```json
{"step":"S1","test":"T1","transition":"red_to_green","test_files":["probe.py"],
 "command":["python","probe.py"],
 "red":{"exit":1,"stdout":"limit ignored"},
 "green":{"exit":0,"stdout":"limit enforced"}}
```
## Acceptance Criteria
- [ ] AC1 - Limit enforced (T1, S1, V1)
"""


class PlanTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "001-demo.md"
        self.request = self.path.with_name("001-request.txt")
        self.request.write_text("Check a limit.", encoding="utf-8")

    def test_original_request_required(self):
        self.path.write_text(PLAN, encoding="utf-8")
        self.request.write_text(" \n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "001-request.txt"):
            validate(self.path)
        self.request.unlink()
        with self.assertRaisesRegex(ValueError, "001-request.txt"):
            validate(self.path)

    def test_parts_share_original_request(self):
        for part in (1, 2):
            path = self.path.with_name(f"001-demo-part-{part}.md")
            path.write_text(PLAN.replace("1/1", f"{part}/2"), encoding="utf-8")
            validate(path)

    def test_plan(self):
        self.path.write_text(PLAN, encoding="utf-8")
        validate(self.path)

    def test_single_mission(self):
        self.path.write_text(PLAN, encoding="utf-8")
        validate(self.path, single_mission=True)
        legacy = PLAN.replace("S1", "S2")
        self.path.write_text(legacy, encoding="utf-8")
        validate(self.path)
        for plan in (legacy, PLAN.replace("### S1", "### S2 - Other (T1)\n### S1")):
            self.path.write_text(plan, encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "exactly one production step S1"):
                validate(self.path, single_mission=True)

    def test_invalid(self):
        for before, after in [
            ('"001"', '1'), ('"1/1"', '"3/2"'), ('"draft"', '"old"'),
            ('depends_on: []', 'depends_on: [1]'), ('## Goal', '## Missing'),
            ('### S1', '### S1 — Duplicate\n### S1'), ('(T1)', '(T2)'),
            ('depends_on: []', 'depends_on: ["002"]'),
        ]:
            with self.subTest(after=after):
                self.path.write_text(PLAN.replace(before, after), encoding="utf-8")
                with self.assertRaises(ValueError):
                    validate(self.path)

    def test_each_criterion_needs_its_own_verification(self):
        for link in ("", "(T1, S1)", "(V2)", "(V1extra)", "<!-- V1 -->"):
            with self.subTest(link=link):
                self.path.write_text(PLAN + f"- [ ] AC2 - Missing check {link}\n", encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "AC2"):
                    validate(self.path)

    def test_manual_criterion_can_link_only_to_verification(self):
        plan = PLAN.replace("## Acceptance Criteria", '### V2 - Manual inspection\n```json\n{"manual":"Inspect the preview"}\n```\n## Acceptance Criteria')
        self.path.write_text(plan + "- [x] AC2 - Manual observation (V2)\n", encoding="utf-8")
        validate(self.path)

    def test_dependencies(self):
        self.path.write_text(PLAN.replace("depends_on: []", 'depends_on: ["002"]'), encoding="utf-8")
        sibling = self.path.with_name("002-demo.md")
        second = PLAN.replace("001", "002")
        sibling.write_text(second, encoding="utf-8")
        validate(self.path)
        sibling.write_text(second.replace("depends_on: []", 'depends_on: ["001"]'), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "cycle"):
            validate(self.path)
