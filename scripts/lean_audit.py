#!/usr/bin/env python3
"""Audit host Lean theorem footprints and reject proof placeholders.

The Lean CI job builds the package, elaborates ``lean/Audit.lean`` with one
``#print axioms`` line per registry theorem, and passes the log here. The
baseline records the exact kernel axioms each theorem consumes (normally the
empty set, or Lean's own ``propext``/``Classical.choice``/``Quot.sound``).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEAN_DIR = ROOT / "lean"
AUDIT_PATH = LEAN_DIR / "Audit.lean"
FOOTPRINT_PATH = LEAN_DIR / "axiom_footprints.expected.json"

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
PRINT_RE = re.compile(
    r"'([^']+)'\s+"
    r"(?:depends on axioms:\s*\[(.*?)\]|does not depend on any axioms)",
    re.DOTALL,
)
FORBIDDEN = re.compile(r"\b(?:sorry|admit|native_decide|unsafe|implemented_by|extern)\b")
AXIOM_DECL = re.compile(r"^\s*(?:private\s+)?axiom\s", re.MULTILINE)


def _strip_comments(text: str) -> str:
    text = re.sub(r"/-.*?-/", "", text, flags=re.DOTALL)
    return re.sub(r"--.*", "", text)


def scan_sources() -> list[str]:
    errors: list[str] = []
    paths = sorted(
        [
            *LEAN_DIR.glob("ScalarPhysics/**/*.lean"),
            *(
                [LEAN_DIR / "ScalarPhysics.lean"]
                if (LEAN_DIR / "ScalarPhysics.lean").is_file()
                else []
            ),
            *([LEAN_DIR / "Audit.lean"] if (LEAN_DIR / "Audit.lean").is_file() else []),
        ]
    )
    if not paths:
        return ["no Lean sources found"]
    for path in paths:
        text = _strip_comments(path.read_text(encoding="utf-8"))
        if FORBIDDEN.search(text):
            errors.append(f"{path.relative_to(ROOT)}: forbidden proof token")
        if AXIOM_DECL.search(text):
            errors.append(f"{path.relative_to(ROOT)}: axiom declaration")
    return errors


def parse_log(text: str) -> dict[str, list[str]]:
    reports: dict[str, list[str]] = {}
    # Lean wraps long axiom lists across lines; normalize before matching.
    text = re.sub(r"\s+", " ", text)
    for match in PRINT_RE.finditer(text):
        name = match.group(1)
        body = match.group(2)
        if body is None:
            reports[name] = []
        else:
            reports[name] = sorted(item.strip() for item in body.split(",") if item.strip())
    return reports


def check(log_path: Path) -> list[str]:
    errors = scan_sources()
    if not AUDIT_PATH.is_file():
        return errors + [f"missing {AUDIT_PATH.relative_to(ROOT)}"]
    if not FOOTPRINT_PATH.is_file():
        return errors + [f"missing {FOOTPRINT_PATH.relative_to(ROOT)}"]
    if not log_path.is_file():
        return errors + [f"missing audit log: {log_path}"]
    expected = json.loads(FOOTPRINT_PATH.read_text(encoding="utf-8"))
    observed = parse_log(log_path.read_text(encoding="utf-8"))
    missing = sorted(set(expected) - set(observed))
    extra = sorted(set(observed) - set(expected))
    if missing:
        errors.append(f"missing audit reports: {', '.join(missing)}")
    if extra:
        errors.append(f"unexpected audit reports: {', '.join(extra)}")
    for name in sorted(set(expected) & set(observed)):
        want = sorted(expected[name])
        got = sorted(observed[name])
        if want != got:
            errors.append(f"{name}: footprint {got} != expected {want}")
        if "sorryAx" in got or not set(got) <= ALLOWED_AXIOMS:
            errors.append(f"{name}: disallowed axioms {got}")
    return errors


def record(log_path: Path) -> None:
    observed = parse_log(log_path.read_text(encoding="utf-8"))
    FOOTPRINT_PATH.write_text(
        json.dumps(observed, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--audit-output", type=Path, default=LEAN_DIR / "audit-output.txt")
    parser.add_argument("--i-reviewed", action="store_true")
    args = parser.parse_args()
    if args.record:
        if not args.i_reviewed:
            print("refusing to rewrite the baseline without --i-reviewed", file=sys.stderr)
            return 2
        record(args.audit_output)
        return 0
    errors = check(args.audit_output)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"OK: {len(parse_log(args.audit_output.read_text(encoding='utf-8')))} Lean footprints")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
