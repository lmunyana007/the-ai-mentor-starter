#!/usr/bin/env python3
"""
tools/memory_recall.py — Plain-Markdown Workspace Memory Recall
===============================================================
Zero-dependency recall utility for searching structured Markdown notes
under memory/ and ledger/. Parses lightweight YAML frontmatter and ranks
matches by title/tag/body relevance so agents can recall past decisions
and errata before proposing plans.

Usage:
    python3 tools/memory_recall.py "polling"
    python3 tools/memory_recall.py "WAT separation" --top 5
    python3 tools/memory_recall.py --list
    python3 tools/memory_recall.py "security" --json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

REPO_ROOT = Path(__file__).resolve().parent.parent
MEMORY_DIRS = ("memory", "ledger")


def parse_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: Dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip().lower()] = val.strip().strip('"').strip("'")
    return meta, parts[2].strip()


def load_notes(root: Path) -> List[Dict[str, object]]:
    notes: List[Dict[str, object]] = []
    for folder in MEMORY_DIRS:
        base = root / folder
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.md")):
            raw = path.read_text(encoding="utf-8", errors="replace")
            meta, body = parse_frontmatter(raw)
            title = meta.get("name") or meta.get("title")
            if not title:
                for line in body.splitlines():
                    if line.startswith("# "):
                        title = line[2:].strip()
                        break
            notes.append({
                "path": str(path.relative_to(root)),
                "title": title or path.stem,
                "type": meta.get("type", folder),
                "tags": meta.get("tags", ""),
                "updated": meta.get("updated", meta.get("created", "")),
                "body": body,
            })
    return notes


def score_note(note: Dict[str, object], terms: List[str]) -> Tuple[int, str]:
    title_l = str(note["title"]).lower()
    tags_l = str(note["tags"]).lower()
    body = str(note["body"])
    body_l = body.lower()

    score = 0
    for term in terms:
        if term in title_l:
            score += 6
        if term in tags_l:
            score += 4
        occurrences = body_l.count(term)
        if occurrences:
            score += min(occurrences, 5) * 2

    snippet = ""
    for line in body.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if any(t in stripped.lower() for t in terms):
            snippet = stripped[:180]
            break
    if not snippet:
        for line in body.splitlines():
            stripped = line.strip()
            if stripped and not stripped.startswith("#"):
                snippet = stripped[:180]
                break
    return score, snippet


def main() -> int:
    parser = argparse.ArgumentParser(description="Search plain-Markdown memory/ and ledger/ notes.")
    parser.add_argument("query", nargs="?", help="Search keywords")
    parser.add_argument("--list", action="store_true", help="List all indexed memory and ledger notes")
    parser.add_argument("--top", type=int, default=5, help="Maximum results to return")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Workspace root directory")
    args = parser.parse_args()

    notes = load_notes(args.root.resolve())

    if args.list or not args.query:
        items = [
            {
                "path": n["path"],
                "type": n["type"],
                "title": n["title"],
                "updated": n["updated"],
            }
            for n in notes
        ]
        if args.json:
            print(json.dumps({"count": len(items), "notes": items}, indent=2))
        else:
            print(f"Indexed {len(items)} plain-Markdown note(s):")
            for item in items:
                print(f"  - [{item['type']}] {item['title']}  ({item['path']})")
        return 0

    terms = [t for t in re.split(r"[^a-z0-9_]+", args.query.lower()) if len(t) >= 2]
    scored = []
    for note in notes:
        score, snippet = score_note(note, terms)
        if score > 0:
            scored.append({
                "score": score,
                "path": note["path"],
                "type": note["type"],
                "title": note["title"],
                "snippet": snippet,
            })

    scored.sort(key=lambda x: (-int(x["score"]), str(x["path"])))
    top_hits = scored[: args.top]

    if args.json:
        print(json.dumps({"query": args.query, "hits": top_hits}, indent=2))
        return 0

    if not top_hits:
        print(f"No memory matches for: {args.query!r}")
        return 0

    print(f"Recall results for {args.query!r} ({len(top_hits)} hit(s)):")
    for hit in top_hits:
        print(f"  [{hit['score']:>2}] {hit['title']}  ({hit['path']})")
        if hit["snippet"]:
            print(f"       {hit['snippet']}")
    print("\nTip: Always open the full cited Markdown file before acting on an important claim.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
