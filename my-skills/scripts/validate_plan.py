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


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def nonempty(value):
    return isinstance(value, str) and bool(value.strip()) and "\0" not in value


def check_specs(sections, blocks, defined):
    specs = {}
    covered = set()
    steps = re.split(r"^### (S[1-9]\d*) [-—] ", sections["Implementation Steps"], flags=re.M)
    cases = {sid: set(re.findall(r"\bT\d+\b", content))
             for sid, content in zip(steps[1::2], steps[2::2])}
    section = sections["Verification"]
    parts = re.split(r"^### (V[1-9]\d*) [-—] \S.*$", section, flags=re.M)
    if "\0" in parts[0]:
        raise ValueError("verification JSON must follow a V heading")
    for vid, content in zip(parts[1::2], parts[2::2]):
        indices = re.findall(r"\0(\d+)\0", content)
        if len(indices) != 1:
            raise ValueError(f"{vid}: expected one json block")
        try:
            spec = json.loads(blocks[int(indices[0])], object_pairs_hook=unique_keys)
        except ValueError as exc:
            raise ValueError(f"{vid}: {exc}") from exc
        if not isinstance(spec, dict):
            raise ValueError(f"{vid}: expected JSON object")
        specs[vid] = spec
        if set(spec) == {"manual"} and nonempty(spec["manual"]):
            continue
        required = {"step", "test", "command", "green"}
        if set(spec) not in (required, required | {"red"}):
            raise ValueError(f"{vid}: expected step, test, command, green and optional red")
        for key, prefix in (("step", "S"), ("test", "T")):
            ref = spec[key]
            if not nonempty(ref) or not ref.startswith(prefix) or ref not in defined:
                raise ValueError(f"{vid}: invalid {key} reference")
            covered.add(ref)
        if spec["test"] not in cases[spec["step"]]:
            raise ValueError(f"{vid}: test not referenced by its implementation step")
        command = spec["command"]
        if not isinstance(command, list) or not command or not all(map(nonempty, command)):
            raise ValueError(f"{vid}: expected command argument array")
        for phase in ("green", "red"):
            if phase not in spec:
                continue
            result = spec[phase]
            if (not isinstance(result, dict) or set(result) != {"exit", "stdout"}
                    or not nonempty(result["stdout"]) or type(result["exit"]) is not int
                    or result["exit"] not in (range(1, 126) if phase == "red" else (0,))):
                raise ValueError(f"{vid}: invalid {phase} exit or stdout")
    missing = {i for i in defined if i.startswith(("S", "T"))} - covered
    if missing:
        raise ValueError("missing automated verification: " + ", ".join(sorted(missing)))
    return specs


def check_body(body):
    blocks = []

    def mask(match):
        if match[2] != "json":
            return ""
        blocks.append(match[3])
        return f"\0{len(blocks)-1}\0"

    if "\0" in body:
        raise ValueError("invalid NUL in plan")
    body = re.sub(r"<!--.*?-->|^(```|~~~)([^\n]*?) *\n(.*?)^\1 *$", mask, body, flags=re.M | re.S)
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
    return check_specs(sections, blocks, defined)


def validate(path):
    fields, body = read_plan(path)
    check_fields(fields)
    request = path.with_name(f"{fields['id']}-request.txt")
    if not request.is_file() or not request.read_text(encoding="utf-8-sig").strip():
        raise ValueError(f"missing or empty original request: {request.name}")
    specs = check_body(body)
    check_dependencies(path, fields["id"])
    return specs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    try:
        validate(args.plan)
    except (OSError, ValueError) as exc:
        sys.exit(f"{args.plan}: {exc}")
    print("Plan structure valid")
