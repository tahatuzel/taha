#!/usr/bin/env python3
"""Validate the plan template's Markdown and JSON-compatible frontmatter subset."""

import argparse
import json
import re
import sys
from datetime import date
from graphlib import TopologicalSorter
from pathlib import Path


SECTIONS = {
    "Goal": None, "Target Files": None, "Non-Goals": None,
    "Test Spec": "T", "Implementation Steps": "S",
    "Verification": "V", "Acceptance Criteria": "AC",
}
FIELDS = {
    "id": r"[0-9]{3,}", "slug": r"[a-z0-9]+(?:-[a-z0-9]+)*",
    "title": r".*\S.*", "status": r"draft|in_progress|completed|archived",
    "part_no": r"[1-9]\d*/[1-9]\d*", "created_at": r"\d{4}-\d\d-\d\d",
    "updated_at": r"\d{4}-\d\d-\d\d",
}


def read_plan(path):
    text = path.read_text(encoding="utf-8-sig")
    header = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not header:
        raise ValueError(f"{path.name}: missing frontmatter")
    fields = {}
    for line in header[1].splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        key, _, raw = line.partition(":")
        raw = raw.strip()
        value, end = json.JSONDecoder().raw_decode(raw)
        trailing = raw[end:].strip()
        if key in fields or not key.isidentifier() or (trailing and not trailing.startswith("#")):
            raise ValueError(f"{path.name}: invalid or duplicate field {key}")
        fields[key] = value
    return fields, text[header.end():]


def check_fields(fields):
    for key, pattern in FIELDS.items():
        value = fields.get(key)
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            raise ValueError(f"missing or invalid {key}")
    part, total = map(int, fields["part_no"].split("/"))
    if part > total:
        raise ValueError("part_no exceeds total")
    if date.fromisoformat(fields["created_at"]) > date.fromisoformat(fields["updated_at"]):
        raise ValueError("updated_at precedes created_at")
    for key, pattern in (("decision_ids", r"ADR-[0-9]{3,}"), ("depends_on", FIELDS["id"])):
        ids = fields.get(key)
        if not isinstance(ids, list) or any(
            not isinstance(i, str) or not re.fullmatch(pattern, i) for i in ids
        ) or len(ids) != len(set(ids)):
            raise ValueError(f"missing, duplicate or invalid {key}")


def check_dependencies(path, work_id):
    graph = {}
    pending = [work_id]
    while pending:
        current = pending.pop()
        if current in graph:
            continue
        files = set(path.parent.glob(f"{current}-*.md"))
        if current == work_id:
            files.add(path)
        if not files:
            raise ValueError(f"missing dependency {current}")
        graph[current] = set()
        for sibling in files:
            fields, _ = read_plan(sibling)
            fields.setdefault("depends_on", [])
            check_fields(fields)
            if fields["id"] != current:
                raise ValueError(f"{sibling.name}: inconsistent work ID")
            graph[current].update(fields["depends_on"])
        pending.extend(graph[current])
    TopologicalSorter(graph).prepare()


def check_body(body):
    body = re.sub(r"<!--.*?-->|^(```|~~~).*?^\1 *$", "", body, flags=re.M | re.S)
    parts = re.split(r"^## (.+?) *$", body, flags=re.M)
    headings = parts[1::2]
    sections = dict(zip(headings, parts[2::2]))
    defined = set()
    for heading, prefix in SECTIONS.items():
        content = sections.get(heading, "")
        if headings.count(heading) != 1 or not content.strip():
            raise ValueError(f"missing, duplicate or empty section: {heading}")
        if not prefix:
            continue
        marker = r"- \[[ xX]\]" if prefix == "AC" else "###"
        ids = re.findall(rf"^{marker} ({prefix}[1-9]\d*) [-—] \S", content, re.M)
        if not ids:
            raise ValueError(f"missing {prefix} definitions in {heading}")
        for item in ids:
            if item in defined:
                raise ValueError(f"duplicate ID {item}")
            defined.add(item)
    for line in sections["Acceptance Criteria"].splitlines():
        criterion = re.match(r"- \[[ xX]\] (AC[1-9]\d*)\b", line)
        if criterion and not defined.intersection(re.findall(r"\bV\d+\b", line)):
            raise ValueError(f"{criterion[1]}: expected a defined verification ID on the checkbox line")
    missing = set(re.findall(r"\b(?:AC|T|S|V)\d+\b", body)) - defined
    if missing:
        raise ValueError("undefined references: " + ", ".join(sorted(missing)))


def validate(path):
    fields, body = read_plan(path)
    check_fields(fields)
    request = path.with_name(f"{fields['id']}-request.txt")
    if not request.is_file() or not request.read_text(encoding="utf-8-sig").strip():
        raise ValueError(f"missing or empty original request: {request.name}")
    check_body(body)
    check_dependencies(path, fields["id"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        validate(args.plan)
    except (OSError, ValueError) as exc:
        sys.exit(f"{args.plan}: {exc}")
    print("Plan structure valid")
