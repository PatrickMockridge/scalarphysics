#!/usr/bin/env python3
"""Validate claim dossiers and their catalog cross-references."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from _common import CATALOG_DIR, iter_sources

REQUIRED_MARKERS = (
    "**Steelman:**",
    "**Status:**",
    "**Test:**",
    "**Upgrade condition:**",
    "**Sources:**",
)
SKIP_HEADINGS = {"Matrix", "Cross-cutting note"}


def parse_claims(taxonomy: Path) -> dict[str, str]:
    text = taxonomy.read_text(encoding="utf-8")
    claims: dict[str, str] = {}
    matches = list(re.finditer(r"^## (.+)$", text, re.MULTILINE))
    for index, match in enumerate(matches):
        heading = match.group(1).strip()
        if heading in SKIP_HEADINGS:
            continue
        if not re.fullmatch(r"[a-z0-9-]+", heading):
            continue
        start = match.end()
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        claims[heading] = text[start:end]
    return claims


def catalog_claim_ids(catalog_dir: Path) -> tuple[set[str], set[str]]:
    claim_ids: set[str] = set()
    source_ids: set[str] = set()
    for _collection, source, _path in iter_sources(catalog_dir):
        source_ids.add(source["id"])
        relevance = source.get("relevance", {}) or {}
        for claim_id in relevance.get("claim_ids", []) or []:
            claim_ids.add(claim_id)
    return claim_ids, source_ids


def validate(taxonomy: Path, catalog_dir: Path) -> list[str]:
    errors: list[str] = []
    claims = parse_claims(taxonomy)
    if not claims:
        return [f"no claim dossiers found in {taxonomy}"]
    catalog_claims, source_ids = catalog_claim_ids(catalog_dir)

    for claim_id, body in claims.items():
        for marker in REQUIRED_MARKERS:
            if marker not in body:
                errors.append(f"{claim_id}: missing {marker}")
        sources_line = next(
            (line for line in body.splitlines() if line.startswith("- **Sources:**")),
            "",
        )
        for cited in re.findall(r"`([a-z0-9-]+)`", sources_line):
            if cited not in source_ids:
                errors.append(f"{claim_id}: cited source does not exist: {cited}")

    for claim_id in sorted(catalog_claims - set(claims)):
        errors.append(f"catalog references claim without a dossier: {claim_id}")
    for claim_id in sorted(set(claims) - catalog_claims):
        errors.append(f"claim dossier is not referenced by any catalog source: {claim_id}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--taxonomy", type=Path, default=Path("docs/claims/taxonomy.md"))
    parser.add_argument("--catalog-dir", type=Path, default=CATALOG_DIR)
    args = parser.parse_args()
    errors = validate(args.taxonomy, args.catalog_dir)
    claims = parse_claims(args.taxonomy)
    print(f"Claim dossiers: {len(claims)}")
    for claim_id in sorted(claims):
        print(f"  - {claim_id}")
    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
