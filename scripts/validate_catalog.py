#!/usr/bin/env python3
"""Validate every source catalog against the JSON schema and local invariants."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import jsonschema
from _common import CATALOG_DIR, SCHEMA_PATH, load_catalogs, load_yaml


def validate(catalog_dir: Path, schema_path: Path) -> int:
    schema = load_yaml(schema_path)
    validator = jsonschema.Draft202012Validator(schema)
    errors: list[str] = []
    ids: Counter[str] = Counter()
    counts: Counter[str] = Counter()

    catalogs = load_catalogs(catalog_dir)
    if not catalogs:
        print(f"No catalogs found under {catalog_dir}", file=sys.stderr)
        return 1

    for path, data in catalogs:
        collection = data.get("collection", path.stem)
        for error in sorted(validator.iter_errors(data), key=lambda item: list(item.path)):
            location = "/".join(str(part) for part in error.path)
            errors.append(f"{path.name}:{location}: {error.message}")
        for source in data.get("sources", []):
            source_id = source.get("id", "<missing>")
            ids[source_id] += 1
            counts[collection] += 1
            if source.get("access") == "link_only" and source.get("download_policy") != "forbidden":
                errors.append(
                    f"{path.name}:{source_id}: link_only sources must set download_policy=forbidden"
                )

    for source_id, count in ids.items():
        if count > 1:
            errors.append(f"duplicate source id: {source_id} ({count} occurrences)")

    vol2 = next(
        (
            source
            for _, source, _ in _iter(catalog_dir)
            if source.get("id") == "whittaker-aether-vol2-1953"
        ),
        None,
    )
    if vol2 is None:
        errors.append("missing link-only Whittaker vol. 2 catalog entry")
    elif vol2.get("download_policy") != "forbidden":
        errors.append("Whittaker vol. 2 must be download_policy=forbidden")

    stargate = next(
        (
            source
            for _, source, _ in _iter(catalog_dir)
            if source.get("id") == "ia-project-stargate-scalar-waves"
        ),
        None,
    )
    if stargate is None:
        errors.append("missing Project Stargate archive item")
    elif "scalar" not in (stargate.get("scope_note") or "").lower():
        errors.append("Project Stargate item must carry a scalar-framing scope_note")

    print("Catalog validation")
    for collection, count in sorted(counts.items()):
        print(f"  {collection}: {count} sources")
    print(f"  unique ids: {len(ids)}")
    print(f"  catalog files: {len(catalogs)}")

    if errors:
        print("\nErrors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1
    print("OK")
    return 0


def _iter(catalog_dir: Path):
    from _common import iter_sources

    yield from iter_sources(catalog_dir)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog-dir", type=Path, default=CATALOG_DIR)
    parser.add_argument("--schema", type=Path, default=SCHEMA_PATH)
    args = parser.parse_args()
    return validate(args.catalog_dir, args.schema)


if __name__ == "__main__":
    raise SystemExit(main())
