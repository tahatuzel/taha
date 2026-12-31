#!/usr/bin/env python3
"""Verify an implementation step or independently inspect one reviewed check."""

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

# Running private helpers must not change the scope snapshot.
sys.dont_write_bytecode = True
from validate_plan import validate


def run_check(vid, spec, before):
    phase = "red" if before and spec["transition"] == "red_to_green" else "green"
    expected = spec[phase]
    run = subprocess.run(spec["command"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, encoding="utf-8", timeout=300)
    actual = run.stdout.removesuffix("\n")
    if run.returncode != expected["exit"] or actual != expected["stdout"]:
        raise ValueError(f"{vid} {phase} mismatch: expected exit {expected['exit']}, "
                         f"got {run.returncode}, stdout match={actual == expected['stdout']}")
    print(f"{vid} matched {phase} (exit {run.returncode})")


def fingerprint(plan, step, checks):
    root = Path.cwd().resolve()
    files = {plan.resolve()}
    for spec in checks.values():
        for name in spec["test_files"]:
            path = Path(name).resolve(strict=True)
            if not path.is_relative_to(root) or not path.is_file():
                raise ValueError(f"invalid test file: {name}")
            files.add(path)
    return {
        "root": str(root), "plan": str(plan.resolve()), "step": step,
        "matched": {vid: spec.get("red", spec["green"]) for vid, spec in checks.items()},
        "hashes": {str(path): hashlib.sha256(path.read_bytes()).hexdigest() for path in files},
    }


def verify_step(plan, step, checks, before, state):
    if state.is_symlink() or state.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("use a private baseline path outside the project")
    record = fingerprint(plan, step, checks)
    if before:
        if state.exists():
            raise ValueError("use a fresh baseline path")
    elif not state.is_file() or json.loads(state.read_text(encoding="utf8")) != record:
        raise ValueError("missing or mismatched baseline for this step")
    for vid, spec in checks.items():
        run_check(vid, spec, before)
    if fingerprint(plan, step, checks) != record:
        raise ValueError("plan or test files changed during verification")
    if before:
        with state.open("x", encoding="utf8") as stream:
            json.dump(record, stream)
        print(f"{step} baseline recorded")
    else:
        state.unlink()
        print(f"{step} transition verified")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("target", help="step for implementation, V ID for inspection, all for final current checks")
    parser.add_argument("phase", choices=("before", "after", "baseline", "current"))
    parser.add_argument("--state", type=Path, help="private temporary baseline file for one step")
    args = parser.parse_args()
    specs = validate(args.plan)
    if args.target == "all":
        if args.phase != "current" or args.state:
            parser.error("all requires current without --state")
        failures = []
        for vid, spec in specs.items():
            if "manual" in spec:
                print(f"{vid} requires separate manual verification")
                continue
            try:
                run_check(vid, spec, False)
            except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
                failures.append(f"{vid}: {exc}")
        if failures:
            raise ValueError("\n".join(failures))
        return
    if args.phase in ("baseline", "current"):
        spec = specs.get(args.target)
        if not spec or "manual" in spec or args.state:
            parser.error("inspection requires an automated V ID and no state")
        run_check(args.target, spec, args.phase == "baseline")
        return
    checks = {vid: spec for vid, spec in specs.items() if spec.get("step") == args.target}
    if not checks or not args.state:
        parser.error("implementation requires a defined step and --state")
    verify_step(args.plan, args.target, checks, args.phase == "before", args.state)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Verification error: {exc}")
