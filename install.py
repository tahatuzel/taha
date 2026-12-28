"""Install or check a private V1 bundle in a Git project. No external packages."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

SOURCE = Path(__file__).resolve().parent
SKILLS = SOURCE / "my-skills"
PRIVATE = (".agents/skills", ".taha")
DECISIONS = Path(".taha/.ai/decisions.json")


def bundle():
    files = {}
    for path in SKILLS.rglob("*"):
        if not path.is_file() or path.is_symlink() or path.suffix not in {".py", ".md", ".yaml"}:
            continue
        if path.suffix == ".py":
            if path.name.startswith("test_"):
                continue
            dest = Path(".taha/scripts") / path.name
        else:
            dest = Path(".agents/skills") / path.relative_to(SKILLS)
        if dest in files:
            raise ValueError(f"duplicate installation target: {dest}")
        files[dest] = path.read_bytes()
    return files


def check_layout(files):
    for name in ("validate_plan", "validate_scope", "validate_decisions", "verify", "repo_map"):
        if Path(f".taha/scripts/{name}.py") not in files:
            raise ValueError(f"missing helper: {name}")
    for dest, data in files.items():
        if dest.suffix != ".md":
            continue
        text = data.decode("utf-8-sig").replace("\r\n", "\n")
        if dest.name == "SKILL.md":
            header = text.split("---\n", 2)
            if len(header) != 3 or header[0] or f"name: {dest.parent.name}" not in header[1].splitlines():
                raise ValueError(f"invalid skill header: {dest}")
        for link in re.findall(r"\]\(([^)# :]+)(?:#[^)]*)?\)", text):
            target = Path(os.path.normpath(dest.parent / link))
            if target not in files:
                raise ValueError(f"{dest}: missing reference {link}")


def install(root, check):
    def git(*args):
        return subprocess.check_output(["git", "-C", root, *args])

    if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != root:
        raise ValueError("specify the target Git root")
    if git("ls-files", "--", *PRIVATE):
        raise ValueError("private paths contain tracked files, inspect the index first")
    files = bundle()
    check_layout(files)
    ignore = root / ".gitignore"
    for rel in [*files, DECISIONS, Path(".gitignore")]:
        path = root / rel
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f"refusing redirected path: {rel}")
        if rel in files and path.exists() and path.read_bytes() != files[rel]:
            raise ValueError(f"existing file differs, reconcile before installation: {rel}")
    decisions = root / DECISIONS
    if not decisions.exists():
        decisions = SOURCE / "templates/ai-workspace/decisions.json"
        files[DECISIONS] = decisions.read_bytes()
    sys.path.insert(0, str(SKILLS / "scripts"))
    sys.dont_write_bytecode = True
    from validate_decisions import validate
    validate(json.loads(decisions.read_text(encoding="utf-8-sig")))

    for directory in PRIVATE:
        result = subprocess.run(["git", "-C", root, "check-ignore", "-q", "--", directory + "/"])
        if result.returncode == 1 and not check:
            with ignore.open("ab") as stream:
                stream.write(f"\n/{directory}/\n".encode())
        elif result.returncode:
            raise ValueError(f"missing Git exclusion for {directory}/")
    for rel, data in files.items():
        path = root / rel
        if not path.exists():
            if check:
                raise ValueError(f"missing installed file: {rel}")
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
    if git("ls-files", "--others", "--exclude-standard", "--", *PRIVATE):
        raise ValueError("private files visible to Git")
    print(f"Verified {sum(p.name == 'SKILL.md' for p in files)} private skills in {root}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("--check", action="store_true", help="validate without installing")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.error("Python 3.10+ required")
    try:
        install(args.project.resolve(), args.check)
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
