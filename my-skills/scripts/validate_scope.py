#!/usr/bin/env python3
"""Compare Git index and worktree snapshots against exact repo-relative paths."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess

PROTECTED = (".taha", ".agents/skills")


def git(*args):
    return subprocess.check_output(["git", "--no-optional-locks", *args])


def fingerprint(path):
    try:
        mode = path.lstat().st_mode
    except (FileNotFoundError, NotADirectoryError):
        return "missing"
    if stat.S_ISLNK(mode):
        return "link:" + os.readlink(path)
    if not stat.S_ISREG(mode):
        raise ValueError(f"Unsupported file or submodule: {path}")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(131072), b""):
            digest.update(chunk)
    return f"{mode}:{digest.hexdigest()}"


def snapshot(root):
    index = {}
    for entry in git("ls-files", "--stage", "-z").split(b"\0")[:-1]:
        info, name = entry.split(b"\t", 1)
        index.setdefault(os.fsdecode(name), []).append(info.decode("ascii"))
    others = git("ls-files", "--others", "--exclude-standard", "-z")
    paths = index.keys() | {os.fsdecode(name) for name in others.split(b"\0") if name}
    # Query these paths without Git's standard excludes, even in private installs.
    private = git("ls-files", "--others", "-z", "--", *PROTECTED)
    paths.update(os.fsdecode(name) for name in private.split(b"\0") if name)
    files = {}
    for name in sorted(paths):
        path = root / name
        if not path.parent.resolve().is_relative_to(root):
            raise ValueError(f"Path escapes worktree: {name}")
        files[name] = fingerprint(path)
    return {"root": str(root), "index": index, "files": files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["snapshot", "check"])
    parser.add_argument("baseline", type=Path, help="new JSON path outside the worktree")
    parser.add_argument("--allow", action="append", default=[], help="exact Git path")
    args = parser.parse_args()
    try:
        root = Path(os.fsdecode(git("rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve()
        if root != Path.cwd().resolve():
            parser.error("Run from the repository root")
        if args.baseline.resolve().is_relative_to(root):
            parser.error("Store the baseline outside the worktree")
        if args.action == "snapshot":
            data = snapshot(root)
            with args.baseline.open("x", encoding="utf-8") as stream:
                json.dump(data, stream)
            return 0

        before = json.loads(args.baseline.read_text(encoding="utf-8"))
        if before["root"] != str(root):
            parser.error("Baseline belongs to a different worktree")
        after = snapshot(root)
        violations = []
        for area in ("index", "files"):
            old, new = before[area], after[area]
            if not isinstance(old, dict):
                parser.error("Invalid baseline")
            for name in sorted(old.keys() | new.keys()):
                if old.get(name) != new.get(name):
                    protected = any(name == p or name.startswith(p + "/") for p in PROTECTED)
                    if area == "index" or protected or name not in args.allow:
                        violations.append(f"{area} {name!r}")
        print("OUT_OF_SCOPE" if violations else "IN_SCOPE", *violations, sep="\n")
        return int(bool(violations))
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
