import unittest

from validate_decisions import validate


class DecisionTests(unittest.TestCase):
    def test_links(self):
        current = dict(id="ADR-002", date="2026-12-01", title="Choice", problem="Context",
                       decision="Rule", rationale="Cost", status="accepted", superseded_by=None,
                       affected_areas=["CLI"], alternatives_considered=[], plan_ids=["001"])
        old = dict(current, id="ADR-001", status="superseded", superseded_by="ADR-002")
        validate(dict(version=1, decisions=[old, current]))
        for invalid in [old, dict(current, plan_ids=[1]), dict(current, title=""),
                        dict(current, superseded_by="ADR-001"),
                        dict(current, status="superseded", superseded_by="ADR-001")]:
            with self.subTest(record=invalid), self.assertRaises(ValueError):
                validate(dict(version=1, decisions=[old, invalid]))
        with self.assertRaises(ValueError):
            validate(dict(version=1, decisions=[old]))
