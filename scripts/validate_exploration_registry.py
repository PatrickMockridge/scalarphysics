#!/usr/bin/env python3
"""Validate the non-claim exploration registry.

The registry exists so that mathematical certificates cannot be mistaken for
claims. Every entry must point at an existing function and must not carry a
claim ID or a claim-status effect.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "claims" / "exploration-registry.yml"
SCHEMA_PATH = ROOT / "claims" / "schema" / "exploration-registry.schema.json"
CERT_RE = re.compile(r"^(?P<path>[^:]+)::(?P<function>[A-Za-z_][A-Za-z0-9_]*)$")


def _function_exists(path: Path, name: str) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name
        for node in ast.walk(tree)
    )


def _check_reference(label: str, value: str) -> None:
    match = CERT_RE.match(value)
    if match is None:
        raise ValueError(f"{label}: bad reference {value!r}")
    path = ROOT / match.group("path")
    if not path.is_file():
        raise ValueError(f"{label}: file not found: {path}")
    if not _function_exists(path, match.group("function")):
        raise ValueError(f"{label}: function not found: {value}")


def validate() -> list[str]:
    errors: list[str] = []
    try:
        data = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        validator = jsonschema.Draft202012Validator(schema)
        schema_errors = sorted(
            validator.iter_errors(data), key=lambda error: list(error.path)
        )
        if schema_errors:
            first = schema_errors[0]
            raise ValueError(
                f"exploration registry schema: {first.message} at {list(first.path)}"
            )
        if data["policy"]["claim_status_effect"] != "none":
            raise ValueError("exploration registry may not move claim status")
        seen: set[str] = set()
        for entry in data["entries"]:
            label = entry["id"]
            if label in seen:
                raise ValueError(f"duplicate entry id: {label}")
            seen.add(label)
            _check_reference(f"{label}.artifact", entry["artifact"])
            if entry["numerical"] is not None:
                _check_reference(f"{label}.numerical", entry["numerical"])
    except (ValueError, jsonschema.SchemaError, OSError, yaml.YAMLError) as exc:
        errors.append(str(exc))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.parse_args()
    errors = validate()
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    data = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    print(f"OK: {len(data['entries'])} non-claim exploration entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
