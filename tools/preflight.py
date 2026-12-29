#!/usr/bin/env python3
"""
tools/preflight.py — Zero-Dependency Deterministic Verification Gate
====================================================================
Runs fast, repeatable workspace invariant checks before committing or
declaring agent work complete. Uses only the Python 3 standard library.

Checks:
  1. workspace-structure  Required core files and .gitignore secret protections
  2. python-syntax        ast.parse across workspace .py files
  3. unicode-hygiene      Bans zero-width watermarks and bidi override chars
  4. anti-slop-rule       Flags stray .bak/_v2/_new files & unguarded setInterval
  5. secret-scan          Catches common live API key & private key patterns
  6. markdown-links       Verifies local relative Markdown links exist

Usage:
    python3 tools/preflight.py
    python3 tools/preflight.py --json
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import List

REPO_ROOT = Path(__file__).resolve().parent.parent

SKIP_DIRS = {
    ".git",
    ".tmp",
    "__pycache__",
    "node_modules",
    ".venv",
    "venv",
    "dist",
    "build",
    "archive",
    "scratch",
}

TEXT_EXTENSIONS = {
    ".py", ".md", ".txt", ".json", ".yml", ".yaml", ".toml",
    ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".sh",
}

FORBIDDEN_UNICODE = {
    "\u200b": "U+200B ZERO WIDTH SPACE",
    "\u200c": "U+200C ZERO WIDTH NON-JOINER",
    "\u200d": "U+200D ZERO WIDTH JOINER",
    "\u2060": "U+2060 WORD JOINER",
    "\ufeff": "U+FEFF BOM/ZERO WIDTH NO-BREAK SPACE",
    "\u202a": "U+202A LRE",
    "\u202b": "U+202B RLE",
    "\u202c": "U+202C PDF",
    "\u202d": "U+202D LRO",
    "\u202e": "U+202E RLO",
    "\u2066": "U+2066 LRI",
    "\u2067": "U+2067 RLI",
    "\u2068": "U+2068 FSI",
    "\u2069": "U+2069 PDI",
}

# Build secret regexes dynamically so this scanner does not self-match.
SECRET_PATTERNS = [
    ("OpenAI / Anthropic Key", re.compile(r"\bsk-(?:proj-|ant-api\d+-)?[A-Za-z0-9_-]{24,}\b")),
    ("GitHub Personal Token", re.compile(r"\b(?:ghp|gho|ghu|ghs)_[A-Za-z0-9]{30,}\b")),
    ("AWS Access Key ID", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Stripe Live Secret", re.compile(r"\bsk_" + r"live_[A-Za-z0-9]{20,}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
]

STRAY_FILE_PATTERN = re.compile(r"(?:\.bak|\.backup|_v2\.|_new\.|_old\.)", re.IGNORECASE)
MD_LINK_PATTERN = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")


@dataclass
class CheckResult:
    name: str
    passed: bool
    summary: str
    details: List[str] = field(default_factory=list)


def iter_repo_files(root: Path) -> List[Path]:
    files: List[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fname in sorted(filenames):
            files.append(Path(dirpath) / fname)
    return files


def check_workspace_structure(root: Path) -> CheckResult:
    required_files = [
        "AGENTS.md",
        "ARCHITECTURE.md",
        "README.md",
        "memory/context-card.md",
        ".gitignore",
    ]
    missing = [rel for rel in required_files if not (root / rel).is_file()]
    issues: List[str] = [f"Missing required file: {rel}" for rel in missing]

    gitignore_path = root / ".gitignore"
    if gitignore_path.is_file():
        gi_text = gitignore_path.read_text(encoding="utf-8", errors="replace")
        for token in (".env", "*.key", "*.pem"):
            if token not in gi_text:
                issues.append(f".gitignore missing secret guard pattern: {token}")

    if issues:
        return CheckResult("workspace-structure", False, f"{len(issues)} structure issue(s)", issues)
    return CheckResult(
        "workspace-structure",
        True,
        "All required core files and .gitignore secret guards present",
    )


def check_python_syntax(root: Path, files: List[Path]) -> CheckResult:
    py_files = [p for p in files if p.suffix == ".py"]
    issues: List[str] = []
    for path in py_files:
        try:
            source = path.read_text(encoding="utf-8")
            ast.parse(source, filename=str(path))
        except SyntaxError as exc:
            rel = path.relative_to(root)
            issues.append(f"{rel}:{exc.lineno}: {exc.msg}")
    if issues:
        return CheckResult("python-syntax", False, f"{len(issues)} syntax error(s)", issues)
    return CheckResult("python-syntax", True, f"{len(py_files)} Python file(s) parsed cleanly (ast.parse)")


def check_unicode_hygiene(root: Path, files: List[Path]) -> CheckResult:
    issues: List[str] = []
    self_path = Path(__file__).resolve()
    for path in files:
        if path.resolve() == self_path:
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for line_no, line in enumerate(text.splitlines(), start=1):
            for ch in line:
                cp = ord(ch)
                if ch in FORBIDDEN_UNICODE:
                    issues.append(f"{path.relative_to(root)}:{line_no}: {FORBIDDEN_UNICODE[ch]}")
                    break
                if 0xE0000 <= cp <= 0xE007F:
                    issues.append(f"{path.relative_to(root)}:{line_no}: Unicode Tag U+{cp:04X}")
                    break
    if issues:
        return CheckResult("unicode-hygiene", False, f"{len(issues)} forbidden Unicode hit(s)", issues)
    return CheckResult("unicode-hygiene", True, "Zero invisible watermarks or bidi override characters found")


def check_anti_slop_rule(root: Path, files: List[Path]) -> CheckResult:
    issues: List[str] = []
    for path in files:
        rel = path.relative_to(root)
        if STRAY_FILE_PATTERN.search(path.name):
            issues.append(f"Stray backup/V2 file (Anti-Slop Rule): {rel}")
        if path.suffix.lower() in {".js", ".ts", ".jsx", ".tsx", ".html"}:
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            if "setInterval(" in text and not any(
                guard in text for guard in ("document.hidden", "visibilitychange", "visibilityState")
            ):
                issues.append(f"Unguarded setInterval without page-visibility lifecycle check: {rel}")
    if issues:
        return CheckResult("anti-slop-rule", False, f"{len(issues)} Anti-Slop Rule violation(s)", issues)
    return CheckResult("anti-slop-rule", True, "Zero stray .bak/_v2 files and zero unguarded setInterval loops")


def check_secrets(root: Path, files: List[Path]) -> CheckResult:
    issues: List[str] = []
    self_path = Path(__file__).resolve()
    for path in files:
        if path.resolve() == self_path:
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS and not path.name.startswith(".env"):
            continue
        if path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
            issues.append(f"Tracked secret env file detected: {path.relative_to(root)}")
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for line_no, line in enumerate(text.splitlines(), start=1):
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    issues.append(f"{path.relative_to(root)}:{line_no}: Possible {label}")
    if issues:
        return CheckResult("secret-scan", False, f"{len(issues)} secret finding(s)", issues)
    return CheckResult("secret-scan", True, "Zero hardcoded API key or private key patterns detected")


def check_markdown_links(root: Path, files: List[Path]) -> CheckResult:
    issues: List[str] = []
    for path in files:
        if path.suffix.lower() != ".md":
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        in_code_block = False
        for line_no, line in enumerate(text.splitlines(), start=1):
            if line.strip().startswith("```"):
                in_code_block = not in_code_block
                continue
            if in_code_block:
                continue
            for match in MD_LINK_PATTERN.finditer(line):
                target = match.group(1).strip()
                if not target or target.startswith(("#", "http://", "https://", "mailto:")):
                    continue
                clean_target = target.split("#", 1)[0].split("?", 1)[0]
                if not clean_target:
                    continue
                resolved = (path.parent / clean_target).resolve()
                if not resolved.exists():
                    issues.append(f"{path.relative_to(root)}:{line_no}: Broken relative link -> {target}")
    if issues:
        return CheckResult("markdown-links", False, f"{len(issues)} broken Markdown link(s)", issues)
    return CheckResult("markdown-links", True, "All local relative Markdown links resolved cleanly")


def run_preflight(root: Path) -> List[CheckResult]:
    files = iter_repo_files(root)
    return [
        check_workspace_structure(root),
        check_python_syntax(root, files),
        check_unicode_hygiene(root, files),
        check_anti_slop_rule(root, files),
        check_secrets(root, files),
        check_markdown_links(root, files),
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description="Deterministic preflight verification gate.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Workspace root directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    results = run_preflight(args.root.resolve())
    passed_count = sum(1 for r in results if r.passed)
    failed_count = len(results) - passed_count
    exit_code = 0 if failed_count == 0 else 1

    if args.json:
        payload = {
            "passed": passed_count,
            "failed": failed_count,
            "ok": failed_count == 0,
            "checks": [asdict(r) for r in results],
        }
        print(json.dumps(payload, indent=2))
        return exit_code

    for r in results:
        tag = "[PASS]" if r.passed else "[FAIL]"
        print(f"{tag} {r.name:<20} {r.summary}")
        for detail in r.details:
            print(f"       - {detail}")

    print(f"\nPreflight Summary: {passed_count} passed, {failed_count} failed (exit {exit_code})")
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
