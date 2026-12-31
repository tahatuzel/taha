#!/usr/bin/env python3
"""Validate the plan template's Markdown and JSON-compatible frontmatter subset."""

import argparse
import json
import re
import sys
from datetime import date
from graphlib import TopologicalSorter
from itertools import combinations
from pathlib import Path, PureWindowsPath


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
        value, end = json.JSONDecoder(object_pairs_hook=unique_keys).raw_decode(raw)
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
        # Only explicit dependencies refer to an entire work ID.
        files = {path} if current == work_id else set(path.parent.glob(f"{current}-*.md"))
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


def relative_files(files):
    if not isinstance(files, list) or not files:
        return False
    for name in files:
        if not nonempty(name):
            return False
        path = PureWindowsPath(name)
        if path.anchor or not path.parts or ".." in path.parts:
            return False
    return True


def check_links(sections, specs):
    tests = re.split(r"^### (T[1-9]\d*) [-—] ", sections["Test Spec"], flags=re.M)
    declared = {tid: set(re.findall(r"\bAC\d+\b", content))
                for tid, content in zip(tests[1::2], tests[2::2])}
    linked = {tid: set() for tid in declared}
    used = set()
    for line in sections["Acceptance Criteria"].splitlines():
        match = re.match(r"- \[[ xX]\] (AC[1-9]\d*)\b", line)
        if not match:
            continue
        ac = match[1]
        checks = set(re.findall(r"\bV\d+\b", line))
        used.update(checks)
        expected = set()
        for vid in checks:
            spec = specs[vid]
            if "manual" not in spec:
                expected.update((spec["step"], spec["test"]))
                linked[spec["test"]].add(ac)
        if expected != set(re.findall(r"\b[ST]\d+\b", line)):
            raise ValueError(f"{ac}: S/T references must match the linked automated V checks")
    if unused := specs.keys() - used:
        raise ValueError("unlinked verification: " + ", ".join(sorted(unused)))
    for tid in declared:
        if declared[tid] != linked[tid]:
            raise ValueError(f"{tid}: acceptance references disagree with verification links")


def check_specs(sections, blocks, defined):
    specs = {}
    covered = set()
    commands = {}
    transitions = {}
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
        required = {"step", "test", "command", "green", "transition", "test_files"}
        transition = spec.get("transition")
        if transition not in ("red_to_green", "green_to_green"):
            raise ValueError(f"{vid}: expected red_to_green or green_to_green")
        if transition == "red_to_green":
            required.add("red")
        if set(spec) != required:
            raise ValueError(f"{vid}: incorrect fields for {transition}: {sorted(set(spec) ^ required)}")
        files = spec["test_files"]
        if not relative_files(files):
            raise ValueError(f"{vid}: expected repository-relative test_files")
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
        if commands.setdefault(tuple(command), spec["test"]) != spec["test"]:
            raise ValueError(f"{vid}: distinct tests need distinct focused commands")
        key = (spec["step"], spec["test"])
        if transitions.setdefault(key, transition) != transition:
            raise ValueError(f"{vid}: conflicting transitions for the same step and test")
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
    check_links(sections, specs)
    return specs


def check_body(body, *, single_mission=False):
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
    if single_mission and {item for item in defined if item.startswith("S")} != {"S1"}:
        raise ValueError("expected exactly one production step S1 per mission file")
    for line in sections["Acceptance Criteria"].splitlines():
        criterion = re.match(r"- \[[ xX]\] (AC[1-9]\d*)\b", line)
        if criterion and not defined.intersection(re.findall(r"\bV\d+\b", line)):
            raise ValueError(f"{criterion[1]}: expected a defined verification ID on the checkbox line")
    missing = set(re.findall(r"\b(?:AC|T|S|V)\d+\b", body)) - defined
    if missing:
        raise ValueError("undefined references: " + ", ".join(sorted(missing)))
    return check_specs(sections, blocks, defined)


def check_tasks(tasks, specs):
    steps = {spec["step"] for spec in specs.values() if "step" in spec}
    if not isinstance(tasks, dict) or tasks.keys() != steps:
        raise ValueError("tasks must define exactly the implementation steps")
    graph = {}
    access = {}
    for sid, task in tasks.items():
        if not isinstance(task, dict) or task.keys() != {"needs", "writes"}:
            raise ValueError(f"{sid}: expected needs and writes")
        needs = task["needs"]
        if (not isinstance(needs, list) or any(not nonempty(s) or s not in steps for s in needs)
                or len(needs) != len(set(needs))):
            raise ValueError(f"{sid}: invalid or duplicate task dependency")
        graph[sid] = needs
        writes = task["writes"]
        if not relative_files(writes):
            raise ValueError(f"{sid}: expected nonempty repository-relative writes")
        for name in writes:
            access.setdefault(PureWindowsPath(name), {})[sid] = "write"
    for spec in specs.values():
        for name in spec.get("test_files", []):
            access.setdefault(PureWindowsPath(name), {}).setdefault(spec["step"], "read")

    ancestors = {}
    for sid in TopologicalSorter(graph).static_order():
        ancestors[sid] = set(graph[sid])
        for parent in graph[sid]:
            ancestors[sid].update(ancestors[parent])
    for path, users in access.items():
        for a, b in combinations(users, 2):
            if users[a] == users[b] == "read":
                continue
            if a not in ancestors[b] and b not in ancestors[a]:
                raise ValueError(f"{a} and {b}: unordered access to {path}")


def validate(path, *, single_mission=False, require_tasks=False):
    fields, body = read_plan(path)
    check_fields(fields)
    request = path.with_name(f"{fields['id']}-request.txt")
    if not request.is_file() or not request.read_text(encoding="utf-8-sig").strip():
        raise ValueError(f"missing or empty original request: {request.name}")
    specs = check_body(body, single_mission=single_mission)
    if require_tasks or "tasks" in fields:
        check_tasks(fields.get("tasks"), specs)
    check_dependencies(path, fields["id"])
    return specs


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("--single-mission", action="store_true", help="require exactly one production step named S1")
    parser.add_argument("--require-tasks", action="store_true", help="require a task graph for new plans")
    args = parser.parse_args()
    try:
        validate(args.plan, single_mission=args.single_mission, require_tasks=args.require_tasks)
    except (OSError, ValueError) as exc:
        sys.exit(f"{args.plan}: {exc}")
    print("Plan structure valid")
