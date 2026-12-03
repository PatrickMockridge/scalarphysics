#!/usr/bin/env python3
"""Static audit for mechanical prose style across the docs and editorial pages.

The audit checks the source, not the rendered site. It deliberately leaves
line length to the writer because links and tables legitimately exceed the
prose limit. Generated pages are skipped; their source ledgers own the text.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EDITORIAL = ROOT / "editorial"
TOP_LEVEL = (ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "NOTICE.md")

SKIP_FILES = {
    DOCS / "analysis" / "qlf" / "crosswalk.md",
    DOCS / "analysis" / "qlf" / "universal-gaps.md",
    DOCS / "formal" / "proof-registry.md",
    DOCS / "tesla" / "patent-index.md",
}
GENERATED_BEGIN = "<!-- BEGIN GENERATED"
GENERATED_END = "<!-- END GENERATED"
INLINE_CODE_RE = re.compile(r"`+[^`]*`+")


@dataclass(frozen=True)
class Finding:
    path: str
    line: int
    rule: str
    message: str

    def __str__(self) -> str:
        return f"FAIL: {self.path}:{self.line}: [{self.rule}] {self.message}"


def markdown_files() -> list[Path]:
    files = [path for path in TOP_LEVEL if path.exists()]
    files.extend(sorted(DOCS.rglob("*.md")))
    files.extend(sorted(EDITORIAL.rglob("*.md")))
    return [path for path in files if path not in SKIP_FILES]


def audit_file(path: Path) -> list[Finding]:
    relative = path.relative_to(ROOT).as_posix()
    raw = path.read_bytes()
    findings: list[Finding] = []

    if b"\r\n" in raw:
        findings.append(Finding(relative, 1, "crlf", "file uses CRLF line endings"))
    if not raw.endswith(b"\n"):
        findings.append(Finding(relative, 1, "final-newline", "file does not end with a newline"))

    text = raw.decode("utf-8")
    in_fence = False
    in_generated = False
    blank_run = 0
    for number, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if stripped.startswith(GENERATED_BEGIN):
            in_generated = True
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence

        if not in_fence and not in_generated:
            check_line = INLINE_CODE_RE.sub("", line)
            if line != line.rstrip():
                findings.append(
                    Finding(relative, number, "trailing-whitespace", "trailing whitespace")
                )
            if "\t" in line:
                findings.append(Finding(relative, number, "tab", "tab character"))
            for character, name in (
                ("“", "opening double"),
                ("”", "closing double"),
                ("‘", "opening single"),
                ("’", "closing single"),
            ):
                if character in check_line:
                    findings.append(
                        Finding(
                            relative,
                            number,
                            "curly-quote",
                            f"{name} curly quote; use ASCII",
                        )
                    )
            if "$$" in check_line:
                findings.append(
                    Finding(relative, number, "dollar-math", "use \\[ ... \\] for display math")
                )
            if re.search(r"[.!?] {2,}[A-Z]", check_line):
                findings.append(
                    Finding(relative, number, "double-space", "double space after a sentence")
                )

        if in_fence or in_generated:
            blank_run = 0
        elif line == "":
            blank_run += 1
            if blank_run > 1:
                findings.append(
                    Finding(relative, number, "blank-lines", "more than one blank line")
                )
        else:
            blank_run = 0

        if stripped.startswith(GENERATED_END):
            in_generated = False

    return findings


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="accepted for symmetry; audit is read-only"
    )
    parser.add_argument("paths", nargs="*", type=Path)
    args = parser.parse_args()

    paths = [path if path.is_absolute() else ROOT / path for path in args.paths]
    files = paths if paths else markdown_files()
    findings = [finding for path in files for finding in audit_file(path)]
    for finding in findings:
        print(finding)
    print(f"Audited {len(files)} Markdown files; {len(findings)} finding(s).")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
