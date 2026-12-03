#!/usr/bin/env python3
"""Map a local Git worktree as Markdown. Requires Git and Python 3.10+."""

import argparse
import ast
import json
import os
import posixpath
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path, PurePosixPath
from typing import NamedTuple


JS_EXTENSIONS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".vue"}
CPP_EXTENSIONS = {".c", ".cc", ".cpp", ".cxx", ".h", ".hh", ".hpp", ".hxx"}
SOURCE_EXTENSIONS = JS_EXTENSIONS | CPP_EXTENSIONS | {
    ".cs", ".csproj", ".slnx", ".py", ".yml", ".yaml", ".java", ".rs", ".go",
}
LANGUAGE_DECLARATIONS = {
    ".java": r"(?m)^[ \t]*(?:(?:public|protected|private|abstract|static|final|sealed)\s+)*(?:class|interface|enum|record)\s+(\w+)",
    ".rs": r"(?m)^[ \t]*(?:pub(?:\([^)]*\))?[ \t]+)?(?:async[ \t]+)?(?:fn|struct|enum|trait|type|mod)[ \t]+(\w+)",
    ".go": r"(?m)^[ \t]*(?:func(?:[ \t]+\([^\n)]*\))?|type)[ \t]+(\w+)",
}
SKIP_DIRS = {".git", ".venv", "node_modules", "__pycache__", ".nuxt", ".output"}
JS_IMPORT = re.compile(
    r"""(?m)^[ \t]*(?:import(?:[ \t]+type)?[ \t]+(?:[^'";]*?\bfrom[ \t]+)?|"""
    r"""export[ \t]+(?:\{[^}]*\}|\*)[ \t]+from[ \t]+)['"]([^'"\n]+)['"]"""
)
CS_TYPE = re.compile(
    r"(?m)^[ \t]*(?:(?:public|internal|private|protected|partial|abstract|sealed|"
    r"static|readonly|file)[ \t]+)*(class|interface|struct|enum|record(?:[ \t]+class|[ \t]+struct)?)"
    r"[ \t]+(\w+)"
)
CS_METHOD = re.compile(
    r"(?m)^[ \t]*(?:(?:public|internal|private|protected|static|async|override|virtual|sealed|partial)"
    r"[ \t]+)+[\w.<>,?\[\] \t]+?[ \t]+(\w+)[ \t]*\("
)
CS_INTERFACE_METHOD = re.compile(r"(?m)^[ \t]+[\w.<>,?\[\] \t]+?[ \t]+(\w+)[ \t]*\([^;{}]*\)\s*;")
JS_DECL = re.compile(
    r"(?m)^[ \t]*(?:export[ \t]+(?:default[ \t]+)?)?(?:async[ \t]+)?"
    r"(?:function|class|interface|type|enum)[ \t]+(\w+)|"
    r"^[ \t]*export[ \t]+const[ \t]+(\w+)|"
    r"^[ \t]*(?:export[ \t]+default[ \t]+)?(defineEventHandler|defineNuxtRouteMiddleware|defineNuxtPlugin|defineNitroPlugin)\("
)
HTTP_METHODS = {"get", "post", "put", "patch", "delete", "head", "options"}
NITRO_FETCH = re.compile(
    r"""(?:\$fetch|\brequestFetch)(?:<[^>\n]+>)?\(\s*(['"])(/api/[\w./-]+)\1\s*"""
    r"""(?:\)|,\s*\{\s*method\s*:\s*(['"])(get|post|put|patch|delete|head|options)\3)""",
    re.IGNORECASE,
)
CS_NOISE = re.compile(r'//[^\n]*|/\*[\s\S]*?\*/|@"(?:""|[^"])*"|"(?:\\.|[^"\\\n])*"|\'(?:\\.|[^\'\\\n])*\'')
FENCE = chr(96)


class Link(NamedTuple):
    source: str
    line: int
    target: str
    kind: str
    symbol: str = ""


def git(directory, *args, trusted=None):
    command = ["git"]
    if trusted is not None:
        command.extend(("-c", f"safe.directory={trusted.as_posix()}"))
    return subprocess.run(
        [*command, "-C", str(directory), *args], check=True, capture_output=True
    ).stdout


def eligible(root, output, trusted):
    result = git(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard", trusted=trusted)
    paths = set()
    for name in os.fsdecode(result).split("\0"):
        if not name:
            continue
        relative = PurePosixPath(name)
        path = root / name
        if SKIP_DIRS.intersection(relative.parts) or path == output or path.is_symlink():
            continue
        if (relative.name.lower().startswith(".env") and not relative.name.lower().endswith(".example")) or relative.suffix.lower() in {".pem", ".key", ".pfx", ".p12"}:
            continue
        if path.is_file() and path.resolve().is_relative_to(root):
            paths.add(name)
    return paths


def blank(match):
    return re.sub(r"[^\r\n]", " ", match.group())


def line_number(text, match):
    return text.count("\n", 0, match.start()) + 1


def local_file(paths, parent, reference, extensions=("",)):
    if reference.startswith(("/", "\\")) or re.match(r"^[A-Za-z]:", reference):
        return None
    stem = posixpath.normpath(posixpath.join(parent, reference.replace("\\", "/")))
    return next((stem + suffix for suffix in extensions if stem + suffix in paths), None)


def python_targets(path, node, paths):
    def resolve(base, module):
        return local_file(paths, base, module.replace(".", "/"), (".py", "/__init__.py"))

    if isinstance(node, ast.ImportFrom) and node.level:
        parent = PurePosixPath(path).parent
        if node.level > len(parent.parts) + 1:
            return set()
        for _ in range(node.level - 1):
            parent = parent.parent
        bases = (parent.as_posix(),)
    else:
        bases = ("", "src")

    if isinstance(node, ast.Import):
        modules = [item.name for item in node.names]
    else:
        module = node.module or ""
        modules = [module] if module else []
        modules.extend(f"{module}.{item.name}".strip(".") for item in node.names if item.name != "*")
    targets = set()
    for module in modules:
        candidates = {resolve(base, module) for base in bases} - {None}
        if len(candidates) == 1:
            targets.update(candidates)
    return targets


def nuxt_apps(root, paths):
    apps = []
    for path in sorted(paths):
        if PurePosixPath(path).name not in {"nuxt.config.ts", "nuxt.config.js"}:
            continue
        parent = posixpath.dirname(path)
        manifest = posixpath.join(parent, "package.json")
        if manifest not in paths:
            continue
        try:
            package = json.loads((root / manifest).read_text(encoding="utf-8-sig"))
        except (json.JSONDecodeError, UnicodeError):
            continue
        version = package.get("dependencies", {}).get("nuxt") or package.get("devDependencies", {}).get("nuxt")
        config = (root / path).read_text(encoding="utf-8-sig")
        if isinstance(version, str) and re.fullmatch(r"[\^~]?4(?:\.\d+){0,2}", version) and not re.search(
            r"\b(?:srcDir|rootDir|alias|imports)\s*:", config
        ):
            apps.append(parent)
    return sorted(apps, key=len, reverse=True)


def describe(path, symbols):
    file = PurePosixPath(path)
    name = file.name
    stem = re.sub(r"(?<=[a-z0-9])(?=[A-Z])|[_-]", " ", file.stem).strip()
    exact = {
        "package.json": "Package dependencies and scripts",
        "package-lock.json": "Locked package versions",
        "Dockerfile": "Container build definition",
        "Caddyfile": "Caddy service configuration",
        "docker-compose.yml": "Container services and wiring",
        "compose.yml": "Container services and wiring",
        ".env.example": "Environment variable template",
        ".gitignore": "Git ignore rules",
        ".dockerignore": "Container build exclusions",
    }
    if name in exact:
        return exact[name]
    if path.startswith(".github/workflows/"):
        return f"CI workflow for {stem}"
    if "/server/api/" in "/" + path or "/server/routes/" in "/" + path:
        return f"Server route under {file.parent.name}"
    if name.endswith("Handler.cs") and symbols:
        return f"Handles {re.sub('Handler$', '', file.stem)}"
    if name.endswith("Validator.cs"):
        return f"Validates {re.sub('Validator$', '', file.stem)}"
    label = {
        ".cs": "C# declaration for", ".vue": "Vue component for",
        ".py": "Python module for", ".ts": "TypeScript module for",
        ".mjs": "JavaScript module for", ".js": "JavaScript module for",
        ".csproj": "Project definition for", ".slnx": "Solution definition for",
        ".md": "Documentation for", ".json": "Configuration for",
        ".png": "Image asset for", ".css": "Styles for", ".sh": "Shell script for",
        ".java": "Java declaration for", ".rs": "Rust module for", ".go": "Go source for",
    }.get(file.suffix, "Repository file for")
    if file.suffix in CPP_EXTENSIONS:
        label = "C/C++ header for" if file.suffix.startswith(".h") else "C/C++ source for"
    return f"{label} {stem or name}"


def scan(root, paths):
    texts, symbols, definitions = {}, defaultdict(dict), defaultdict(set)
    namespaces = {}
    skipped_text = []
    for path in sorted(paths):
        ext = PurePosixPath(path).suffix
        if ext.lower() not in SOURCE_EXTENSIONS and PurePosixPath(path).name != "go.mod":
            continue
        try:
            text = (root / path).read_text(encoding="utf-8-sig")
        except UnicodeDecodeError:
            skipped_text.append(path)
            continue
        texts[path] = text
        if ext == ".cs":
            text = CS_NOISE.sub(blank, text)
            namespace = re.search(r"(?m)^[ \t]*namespace[ \t]+([\w.]+)[ \t]*[;{]", text)
            namespaces[path] = namespace[1] if namespace else ""
            for match in CS_TYPE.finditer(text):
                name = match[2]
                symbols[path][name] = line_number(text, match)
                definitions[name].add(path)
            for match in CS_METHOD.finditer(text):
                symbols[path].setdefault(match[1], line_number(text, match))
            if re.search(r"(?m)^[ \t]*(?:public[ \t]+|internal[ \t]+)?interface[ \t]+", text):
                for match in CS_INTERFACE_METHOD.finditer(text):
                    symbols[path].setdefault(match[1], line_number(text, match))
        elif ext in JS_EXTENSIONS:
            for match in JS_DECL.finditer(text):
                name = next(group for group in match.groups() if group)
                symbols[path].setdefault(name, line_number(text, match))
            for match in re.finditer(r"""(?m)^[ \t]*(?:test|it)\(['"]([^'"\n]+)['"]""", text):
                symbols[path].setdefault(match[1], line_number(text, match))
        elif ext == ".py":
            try:
                tree = ast.parse(text)
            except SyntaxError:
                skipped_text.append(path)
                continue
            for node in sorted(ast.walk(tree), key=lambda node: getattr(node, "lineno", 0)):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                    symbols[path].setdefault(node.name, node.lineno)
        elif ext in CPP_EXTENSIONS:
            masked = CS_NOISE.sub(blank, text)
            for match in re.finditer(r"(?m)^[ \t]*(?:class|struct|enum(?:[ \t]+class)?|namespace)[ \t]+(\w+)[^;{}\n]*\{", masked):
                symbols[path].setdefault(match[1], line_number(text, match))
        elif ext in LANGUAGE_DECLARATIONS:
            for match in re.finditer(LANGUAGE_DECLARATIONS[ext], CS_NOISE.sub(blank, text)):
                symbols[path].setdefault(match[1], line_number(text, match))
    return texts, symbols, definitions, namespaces, skipped_text


def collect_links(root, paths, texts, symbols, definitions, namespaces):
    links = set()
    apps = nuxt_apps(root, paths)
    auto_imports = defaultdict(set)
    routes = defaultdict(set)
    java_types = defaultdict(set)
    go_modules = {}
    go_packages = defaultdict(set)
    for path, text in texts.items():
        if path.endswith(".java"):
            package = re.search(r"(?m)^[ \t]*package[ \t]+([\w.]+)\s*;", CS_NOISE.sub(blank, text))
            if package:
                for name in symbols[path]:
                    java_types[f"{package[1]}.{name}"].add(path)
        elif PurePosixPath(path).name == "go.mod":
            module = re.search(r"(?m)^module[ \t]+([\w./-]+)[ \t]*$", text)
            if module:
                go_modules[posixpath.dirname(path)] = module[1]
        elif path.endswith(".go") and not path.endswith("_test.go"):
            go_packages[posixpath.dirname(path)].add(path)
    for app in apps:
        prefix = posixpath.join(app, "server/api/")
        for path in paths:
            if not path.startswith(prefix) or PurePosixPath(path).suffix not in JS_EXTENSIONS:
                continue
            route = path[len(prefix):].rsplit(".", 1)[0]
            stem, _, method = route.rpartition(".")
            if method in HTTP_METHODS:
                route = stem
            else:
                method = "*"
            segments = route.split("/")
            if segments[-1] == "index":
                segments.pop()
            routes[app].add(("/api/" + "/".join(segments), method, path))
        for folder in ("server/utils", "app/composables", "app/utils"):
            directory = posixpath.join(app, folder)
            for path, text in texts.items():
                if posixpath.dirname(path) == directory and PurePosixPath(path).suffix in JS_EXTENSIONS:
                    for match in re.finditer(r"(?m)^export[ \t]+(?:async[ \t]+)?function[ \t]+(\w+)", text):
                        auto_imports[app, folder.split("/")[0], match[1]].add(path)
    for path, text in texts.items():
        parent = posixpath.dirname(path)
        ext = PurePosixPath(path).suffix
        app = next((app for app in apps if not app or path.startswith(app + "/")), None)

        def add(match, target, kind, symbol=""):
            if target and target != path:
                links.add(Link(path, line_number(text, match), target, kind, symbol))

        if ext in JS_EXTENSIONS:
            imports = list(JS_IMPORT.finditer(text))
            for match in imports:
                spec = match[1]
                base = parent
                if spec.startswith(("@/", "~/")) and app is not None:
                    base, spec = posixpath.join(app, "app"), spec[2:]
                elif not spec.startswith("."):
                    continue
                suffixes = ("", *(sorted(JS_EXTENSIONS)), "/index.ts", "/index.js")
                target = local_file(paths, base, spec)
                if target is None:
                    candidates = {local_file(paths, base, spec, (suffix,)) for suffix in suffixes}
                    candidates.discard(None)
                    if len(candidates) == 1:
                        target = candidates.pop()
                add(match, target, "import")
            if app is not None:
                relative = posixpath.relpath(path, app or ".")
                area = relative.split("/", 1)[0]
                masked = CS_NOISE.sub(blank, text)
                for call in NITRO_FETCH.finditer(text):
                    if not masked[call.start():call.start() + 1].strip():
                        continue
                    url, verb = call[2], (call[4] or "get").lower()
                    exact, catchall = set(), set()
                    for route, method, target in routes[app]:
                        if method not in {verb, "*"}:
                            continue
                        if url == route:
                            exact.add(target)
                        elif re.search(r"/\[\.\.\.\w+\]$", route) and url.startswith(route.rsplit("/", 1)[0] + "/"):
                            catchall.add(target)
                    targets = exact or catchall
                    if len(targets) == 1:
                        add(call, next(iter(targets)), f"Nitro route {verb.upper()}")
                shadowed = set(re.findall(r"\b(?:function|class|const|let|var)[ \t]+(\w+)", masked))
                shadowed.update(name for match in imports for name in re.findall(r"\b\w+\b", match[0]))
                for call in re.finditer(r"(?<![\w.$])([A-Za-z_$][\w$]*)\s*\(", masked):
                    targets = auto_imports.get((app, area, call[1]), ())
                    if call[1] not in shadowed and len(targets) == 1:
                        add(call, next(iter(targets)), "Nuxt auto-import call", call[1])
        elif ext in {".csproj", ".slnx"}:
            for match in re.finditer(r'<(?:ProjectReference|Project)\s+(?:Include|Path)="([^"$]+)"', text):
                add(match, local_file(paths, parent, match[1]), "project reference")
        elif ext == ".cs":
            text = CS_NOISE.sub(blank, text)
            namespaces_in_scope = set(re.findall(r"(?m)^[ \t]*(?:global[ \t]+)?using[ \t]+([\w.]+)[ \t]*;", text))
            namespaces_in_scope.add(namespaces[path])

            def resolve(name):
                candidates = [file for file in definitions.get(name, ()) if namespaces[file] in namespaces_in_scope]
                return candidates[0] if len(candidates) == 1 else None

            for match in re.finditer(r"\bAdd(?:Scoped|Singleton|Transient)<(\w+),\s*(\w+)>\s*\(", text):
                add(match, resolve(match[2]), f"DI binding for {match[1]}", match[2])
            for match in re.finditer(r"\bUseMiddleware<\s*(\w+)\s*>\s*\(", text):
                add(match, resolve(match[1]), "middleware registration", match[1])
            for match in re.finditer(r"\bIRequestHandler<\s*(\w+)", text):
                add(match, resolve(match[1]), "MediatR handler for", match[1])
            senders = set(re.findall(r"\b(?:ISender|IMediator)[ \t]+(\w+)", text))
            for match in re.finditer(r"\b(\w+)\.Send\s*\(\s*new\s+(\w+)", text):
                if match[1] in senders:
                    add(match, resolve(match[2]), "MediatR dispatch", match[2])

            for parameter in re.finditer(r"\b(I[A-Z]\w*)[ \t]+(\w+)[ \t]*(?=[,)])", text):
                contract = resolve(parameter[1])
                if not contract:
                    continue
                for call in re.finditer(r"\b" + re.escape(parameter[2]) + r"\.(\w+)\s*\(", text):
                    if call[1] in symbols[contract]:
                        add(call, contract, "call through interface", call[1])
        elif ext == ".py":
            try:
                tree = ast.parse(text)
            except SyntaxError:
                continue
            for node in ast.walk(tree):
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    for target in python_targets(path, node, paths) - {path}:
                        links.add(Link(path, node.lineno, target, "Python import"))
        elif ext in CPP_EXTENSIONS:
            masked = CS_NOISE.sub(blank, text)
            for match in re.finditer(r'(?m)^[ \t]*#[ \t]*include[ \t]*"([^"\n]+)"', text):
                if "#" not in masked[match.start():match.end()]:
                    continue
                target = local_file(paths, parent, match[1]) or local_file(paths, "", match[1])
                add(match, target, "local include")
        elif ext == ".java":
            for match in re.finditer(r"(?m)^[ \t]*import[ \t]+(static[ \t]+)?([\w.]+)\s*;", CS_NOISE.sub(blank, text)):
                name = match[2].rsplit(".", 1)[0] if match[1] else match[2]
                targets = java_types.get(name, ())
                if len(targets) == 1:
                    add(match, next(iter(targets)), "Java import", name.rsplit(".", 1)[-1])
        elif ext == ".rs":
            masked = CS_NOISE.sub(blank, text)
            if "#[path" in text or "#[ path" in text:
                continue
            if PurePosixPath(path).name not in {"lib.rs", "main.rs", "mod.rs"}:
                parent = posixpath.join(parent, PurePosixPath(path).stem)
            for match in re.finditer(r"(?m)^(?:pub(?:\([^)]*\))?[ \t]+)?mod[ \t]+(\w+)[ \t]*;", masked):
                candidates = {local_file(paths, parent, match[1] + suffix) for suffix in (".rs", "/mod.rs")} - {None}
                if len(candidates) == 1:
                    add(match, candidates.pop(), "Rust module")
        elif ext == ".go":
            owners = [folder for folder in go_modules if not folder or path.startswith(folder + "/")]
            if not owners:
                continue
            owner = max(owners, key=len)
            module = go_modules[owner]
            imports = re.compile(r'(?m)^[ \t]*(?:import[ \t]+)?(?:[\w.]+[ \t]+)?"([\w./-]+)"[ \t]*(?://[^\n]*)?$')
            spans = [block.span(1) for block in re.finditer(r"(?m)^import[ \t]*\([ \t]*\n([\s\S]*?)^\)", text)]
            for match in imports.finditer(text):
                if not match[0].lstrip().startswith("import ") and not any(start <= match.start() < end for start, end in spans):
                    continue
                if match[1] == module or match[1].startswith(module + "/"):
                    folder = posixpath.join(owner, match[1][len(module):].lstrip("/")).rstrip("/")
                    for target in go_packages.get(folder, ()):
                        add(match, target, "Go package import")
        elif ext in {".yml", ".yaml"}:
            if path.startswith(".github/workflows/"):
                for match in re.finditer(r"(?m)^[ \t]+uses:[ \t]+(\./\.github/workflows/[\w.-]+)", text):
                    add(match, local_file(paths, "", match[1]), "reusable workflow")
            if PurePosixPath(path).stem in {"compose", "docker-compose"}:
                for block in re.finditer(r"(?m)^([ ]+)build:[ \t]*\n((?:(?:\1[ ]+)[^\n]*\n)*)", text):
                    context = re.search(r"(?m)^[ ]+context:[ \t]+([./\w-]+)[ \t]*$", block[2])
                    dockerfile = re.search(r"(?m)^[ ]+dockerfile:[ \t]+([./\w-]+)[ \t]*$", block[2])
                    if context and dockerfile:
                        target = local_file(paths, parent, posixpath.join(context[1], dockerfile[1]))
                        if target:
                            offset = block.start(2) + dockerfile.start()
                            links.add(Link(path, text.count("\n", 0, offset) + 1, target, "container build"))
                for match in re.finditer(r"(?m)^[ \t]+-[ \t]+(\.[./\w-]+):/", text):
                    add(match, local_file(paths, parent, match[1]), "bind mount")
    first = {}
    for link in sorted(links):
        first.setdefault((link.source, link.target, link.kind, link.symbol), link)
    return list(first.values())


def md(text):
    ticks = FENCE * (max((len(run) for run in re.findall(FENCE + "+", text)), default=0) + 1)
    value = text.replace("\n", r"\n").replace("\r", r"\r")
    if FENCE in value:
        value = f" {value} "
    return f"{ticks}{value}{ticks}"


def render(root, paths, symbols, links, skipped_text):
    folders = defaultdict(list)
    for path in sorted(paths):
        folders[PurePosixPath(path).parent.as_posix()].append(path)
    pairs = Counter((link.source.split("/")[0], link.target.split("/")[0])
                    for link in links if link.source.split("/")[0] != link.target.split("/")[0])
    lines = [
        f"# Repository map — {root.name}", "",
        f"**Scope:** {len(paths)} Git worktree files in {md(root.as_posix())}.",
        "**Coverage:** Static extraction. Dynamic connections and unsupported syntax may require source lookup.",
        "", "## How folders connect", "",
    ]
    if skipped_text:
        lines.insert(4, "Files with text decoding or parsing gaps: " + ", ".join(map(md, skipped_text)) + ".")
    for (source, target), count in sorted(pairs.items()):
        lines.append(f"- {md(source)} → {md(target)} ({count})")
    if not pairs:
        lines.append("- No cross-folder links resolved.")
    lines += ["", "## Files by folder", ""]
    for folder, files in sorted(folders.items()):
        lines += [f"### {md(folder + '/')}", ""]
        for path in files:
            declarations = symbols.get(path, {})
            names = ", ".join(f"{md(name)}:{line}" for name, line in declarations.items())
            description = describe(path, declarations)
            lines.append(f"- {md(PurePosixPath(path).name)} — {description}." + (f" {names}." if names else ""))
        lines.append("")
    lines += ["## File and symbol links", "", "Paths are relative to the Git root.", ""]
    if not links:
        lines.append("- No file links resolved.")
    previous = None
    for link in links:
        folder = posixpath.dirname(link.source) or "."
        if folder != previous:
            lines += ["", f"### From {md(folder + '/')}", ""]
            previous = folder
        target = link.target + (f"#{link.symbol}" if link.symbol else "")
        lines.append(f"- {md(f'{link.source}:{link.line}')} → {md(target)} ({link.kind})")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", type=Path, default=Path(__file__).resolve().parent,
                        help="directory in a Git repo (default: script directory)")
    parser.add_argument("-o", "--output", type=Path, help="output Markdown path (default: stdout)")
    parser.add_argument("--trust-repo", action="store_true",
                        help="allow the supplied Git root for this run if owned by another account")
    args = parser.parse_args()
    directory = args.path.resolve()
    trusted = directory if args.trust_repo else None
    output = args.output.resolve() if args.output else None
    if output is not None and output.suffix.lower() != ".md":
        parser.error("--output must point to a .md file")
    try:
        root = Path(os.fsdecode(git(directory, "rev-parse", "--show-toplevel", trusted=trusted)).strip()).resolve()
        paths = eligible(root, output, trusted)
        texts, symbols, definitions, namespaces, skipped = scan(root, paths)
        links = collect_links(root, paths, texts, symbols, definitions, namespaces)
        markdown = render(root, paths, symbols, links, skipped)
        if output:
            output.write_text(markdown, encoding="utf-8", newline="\n")
            print(f"{len(paths)} files, {len(links)} links: {output}")
        else:
            sys.stdout.reconfigure(encoding="utf-8")
            print(markdown, end="")
    except subprocess.CalledProcessError as error:
        parser.exit(1, os.fsdecode(error.stderr).strip() + "\n")
    except OSError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
