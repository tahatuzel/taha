#!/usr/bin/env python3
"""Run one reviewed plan check from the current project root."""

import argparse
import subprocess
import sys
from pathlib import Path

from validate_plan import validate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plan", type=Path)
    parser.add_argument("check")
    parser.add_argument("phase", choices=("before", "after"))
    args = parser.parse_args()
    spec = validate(args.plan).get(args.check)
    if not spec or "manual" in spec:
        parser.error("select a defined automated V check")
    phase = "red" if args.phase == "before" and "red" in spec else "green"
    expected = spec[phase]
    run = subprocess.run(spec["command"], stdin=subprocess.DEVNULL,
                         stdout=subprocess.PIPE, encoding="utf-8", timeout=300)
    actual = run.stdout.removesuffix("\n")
    if run.returncode != expected["exit"] or actual != expected["stdout"]:
        print(f"{args.check} {phase} mismatch: expected exit {expected['exit']}, "
              f"got {run.returncode}, stdout match={actual == expected['stdout']}", file=sys.stderr)
        return 1
    print(f"{args.check} matched {phase} (exit {run.returncode})")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        sys.exit(f"Verification error: {exc}")
