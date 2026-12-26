"""Check the v1 ADR document and its supersession chains."""
import argparse
import json
import re
import sys
from datetime import date
from graphlib import TopologicalSorter
from pathlib import Path


def validate(data):
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("decisions"), list):
        raise ValueError("expected version 1 and a decisions array")
    graph = {}
    for item in data["decisions"]:
        if not isinstance(item, dict):
            raise ValueError("expected an ADR object")
        key = item.get("id")
        if not isinstance(key, str) or not re.fullmatch(r"ADR-[0-9]{3,}", key) or key in graph:
            raise ValueError(f"invalid or duplicate ADR ID: {key}")
        for field in ("date", "title", "problem", "decision", "rationale"):
            if not isinstance(item.get(field), str) or not item[field].strip():
                raise ValueError(f"{key}: missing or invalid {field}")
        if date.fromisoformat(item["date"]).isoformat() != item["date"]:
            raise ValueError(f"{key}: expected YYYY-MM-DD")
        for field in ("alternatives_considered", "affected_areas", "plan_ids"):
            values = item.get(field)
            if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
                raise ValueError(f"{key}: invalid {field}")
        ids = item["plan_ids"]
        if len(set(ids)) != len(ids) or any(not re.fullmatch("[0-9]{3,}", x) for x in ids):
            raise ValueError(f"{key}: invalid plan IDs")
        link = item.get("superseded_by", False)
        if item.get("status") == "accepted" and link is None:
            graph[key] = []
        elif item.get("status") == "superseded" and isinstance(link, str):
            graph[key] = [link]
        else:
            raise ValueError(f"{key}: inconsistent status or superseded_by")
    for key, links in graph.items():
        if links and links[0] not in graph:
            raise ValueError(f"{key}: unknown replacement {links[0]}")
    TopologicalSorter(graph).prepare()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    try:
        validate(json.loads(args.file.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as exc:
        sys.exit(f"{args.file}: {exc}")
    print("Decision structure valid")
