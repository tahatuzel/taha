"""Carry open findings and a comparison point across private review sessions."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from validate_scope import fingerprint, git, snapshot


def review(plan, phase, scope, action, findings):
    root = Path.cwd().resolve()
    if Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve() != root:
        raise ValueError("run from the Git root")
    plan = plan.resolve(strict=True)
    match = re.fullmatch(r"(\d{3,})-.+\.md", plan.name)
    if not match or not plan.is_relative_to(root) or not re.fullmatch(r"all|S[1-9]\d*", scope):
        raise ValueError("expected a saved project plan and all or an S ID")
    request = plan.with_name(f"{match[1]}-request.txt")
    if not request.is_file() or not request.resolve().is_relative_to(root):
        raise ValueError("missing original request")
    key = hashlib.sha256(str(plan).encode()).hexdigest()
    directory = root / ".taha" / "reviews"
    path = directory / f"{key}-{phase}-{scope}.json"
    if path.is_symlink() or path.resolve() != path or git("ls-files", "--", ".taha/reviews"):
        raise ValueError("review cache must be private and local")
    try:
        git("check-ignore", "--", path.relative_to(root).as_posix())
    except subprocess.CalledProcessError as exc:
        raise ValueError("cannot confirm review cache is ignored") from exc
    identity = [str(plan), phase, scope, fingerprint(request)]
    prior = None
    if path.exists():
        record = json.loads(path.read_text(encoding="utf-8"))
        if record["identity"] == identity:
            if (not isinstance(record["files"], dict) or not isinstance(record["round"], int)
                    or record["round"] < 1 or not isinstance(record["open"], list)
                    or not record["open"] or not all(isinstance(item, str) and item.strip() for item in record["open"])):
                raise ValueError("invalid review cache")
            prior = record
    if action == "close":
        if prior:
            path.unlink()
        return
    if action == "show" and not prior:
        print("INITIAL")
        return
    files = {name: digest for name, digest in snapshot(root)["files"].items()
             if not name.startswith(".taha/reviews/")}
    files[plan.relative_to(root).as_posix()] = fingerprint(plan)
    if action == "show":
        old = prior["files"]
        changed = sorted(name for name in files.keys() | old.keys() if files.get(name) != old.get(name))
        print(json.dumps({"mode": "RECHECK", "round": prior["round"], "changed": changed,
                          "open": prior["open"]}))
        return
    if not findings or any(not item.strip() for item in findings):
        raise ValueError("supply the open findings and closure conditions")
    attempt = prior["round"] + int(prior["files"] != files) if prior else 1
    directory.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=directory) as temp:
        pending = Path(temp) / "pending.json"
        data = {"identity": identity, "files": files, "round": attempt, "open": findings}
        pending.write_text(json.dumps(data), encoding="utf-8")
        os.replace(pending, path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("phase", choices=["plan-review", "test-review", "review"])
    parser.add_argument("scope")
    parser.add_argument("action", choices=["show", "save", "close"])
    parser.add_argument("findings", nargs="*")
    try:
        review(**vars(parser.parse_args()))
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
