#!/usr/bin/env python3
"""Check relative Markdown links in the docs tree."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:", "#")


def check_file(markdown: Path, repo_root: Path) -> list[str]:
    errors: list[str] = []
    text = markdown.read_text(encoding="utf-8")
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip()
        if not target or target.startswith(SKIP_PREFIXES):
            continue
        target = target.split("#", 1)[0].strip()
        if not target:
            continue
        if target.startswith("/"):
            resolved = repo_root / target.lstrip("/")
        else:
            resolved = (markdown.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{markdown}: broken link -> {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--paths",
        nargs="+",
        default=[
            "README.md",
            "NOTICE.md",
            "docs",
            "sources/analysis",
            "sources/manifests",
        ],
    )
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--external", action="store_true", help="Accepted; external links are not fetched."
    )
    args = parser.parse_args()
    root = args.root.resolve()

    files: list[Path] = []
    for raw in args.paths:
        path = Path(raw)
        if path.is_dir():
            files.extend(sorted(path.rglob("*.md")))
        elif path.is_file():
            files.append(path)
    errors: list[str] = []
    for markdown in files:
        errors.extend(check_file(markdown, root))
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    print(f"Checked {len(files)} Markdown files; no broken relative links.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
