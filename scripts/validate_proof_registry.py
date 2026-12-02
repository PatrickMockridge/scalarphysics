#!/usr/bin/env python3
"""Validate the host proof registry and its link to the claim ledger.

``--static`` checks schema, claim/model references, certificate functions,
constant references, and anti-inflation rules. ``--check`` additionally
requires the Lean audit file and exact expected footprints.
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
REGISTRY_PATH = ROOT / "claims" / "proof-registry.yml"
SCHEMA_PATH = ROOT / "claims" / "schema" / "proof-registry.schema.json"
LEDGER_DIR = ROOT / "claims" / "ledger"
CROSSWALK_PATH = ROOT / "claims" / "qlf-crosswalk.yml"
CONSTANTS_PATH = ROOT / "claims" / "constants.yml"
AUDIT_PATH = ROOT / "lean" / "Audit.lean"
FOOTPRINT_PATH = ROOT / "lean" / "axiom_footprints.expected.json"

ALLOWED_EFFECTS = {"none", "clarifies_formalization", "adds_constraint", "raises_burden"}
CERT_RE = re.compile(r"^(?P<path>[^:]+)::(?P<function>[A-Za-z_][A-Za-z0-9_]*)$")


def _load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return data


def _claim_ids() -> set[str]:
    return {
        _load_yaml(path)["claim_id"]
        for path in LEDGER_DIR.glob("*.yml")
    }


def _crosswalk_claim_ids() -> set[str]:
    return {item["claim_id"] for item in _load_yaml(CROSSWALK_PATH)["claims"]}


def _constant_names() -> set[str]:
    return set(_load_yaml(CONSTANTS_PATH)["constants"])


def _function_exists(path: Path, name: str) -> bool:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    return any(
        isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name
        for node in ast.walk(tree)
    )


def _check_certificate(value: str | None) -> None:
    if value is None:
        return
    match = CERT_RE.match(value)
    if match is None:
        raise ValueError(f"bad certificate reference: {value}")
    path = ROOT / match.group("path")
    if not path.is_file():
        raise ValueError(f"certificate module not found: {path}")
    if not _function_exists(path, match.group("function")):
        raise ValueError(f"certificate function not found: {value}")


def _load_footprints() -> dict[str, list[str]]:
    if not FOOTPRINT_PATH.is_file():
        raise ValueError("missing lean/axiom_footprints.expected.json")
    data = json.loads(FOOTPRINT_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("expected footprint baseline must be a JSON object")
    return data


def _check_lean(entry: dict) -> None:
    if not AUDIT_PATH.is_file():
        raise ValueError("missing lean/Audit.lean")
    audit_text = AUDIT_PATH.read_text(encoding="utf-8")
    theorem = entry["theorem"]
    if f"#print axioms {theorem}" not in audit_text:
        raise ValueError(f"{entry['id']}: theorem is not in lean/Audit.lean")
    footprints = _load_footprints()
    if theorem not in footprints:
        raise ValueError(f"{entry['id']}: theorem is not in the footprint baseline")
    expected = sorted(entry["axiom_footprint"])
    actual = sorted(footprints[theorem])
    if expected != actual:
        raise ValueError(
            f"{entry['id']}: registry footprint {expected} != baseline {actual}"
        )


def validate(static: bool = True) -> list[str]:
    errors: list[str] = []
    try:
        data = _load_yaml(REGISTRY_PATH)
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        validator = jsonschema.Draft202012Validator(schema)
        schema_errors = sorted(
            validator.iter_errors(data), key=lambda error: list(error.path)
        )
        if schema_errors:
            first = schema_errors[0]
            raise ValueError(f"proof registry schema: {first.message} at {list(first.path)}")

        claim_ids = _claim_ids()
        crosswalk_ids = _crosswalk_claim_ids()
        constants = _constant_names()
        model_ids = {model["id"] for model in data["models"]}
        if len(model_ids) != len(data["models"]):
            raise ValueError("duplicate model ids")
        allowed_axioms = set(data["policy"]["allowed_axioms"])

        entry_ids: set[str] = set()
        theorems: set[str] = set()
        for entry in data["entries"]:
            label = entry["id"]
            if label in entry_ids:
                raise ValueError(f"duplicate entry id: {label}")
            entry_ids.add(label)
            if entry["claim_id"] not in claim_ids:
                raise ValueError(f"{label}: unknown claim {entry['claim_id']}")
            if entry["claim_id"] not in crosswalk_ids:
                raise ValueError(f"{label}: claim is missing from the QLF crosswalk")
            if entry["model"] not in model_ids:
                raise ValueError(f"{label}: unknown model {entry['model']}")
            if entry["empirical_status_effect"] != "none":
                raise ValueError(f"{label}: empirical status may not move")
            if entry["status_effect"] not in ALLOWED_EFFECTS:
                raise ValueError(f"{label}: bad status effect")
            for name in entry["constant_refs"]:
                if name not in constants:
                    raise ValueError(f"{label}: unknown constant {name}")
            ref = entry.get("qlf_crosswalk_ref")
            if ref is not None:
                expected = f"claims/qlf-crosswalk.yml#{entry['claim_id']}"
                if ref != expected:
                    raise ValueError(f"{label}: stale qlf_crosswalk_ref {ref}")
            _check_certificate(entry.get("python_certificate"))

            theorem = entry.get("theorem")
            grade = entry["proof_grade"]
            if grade == "N":
                if theorem is not None:
                    raise ValueError(f"{label}: N entries must not name a theorem")
                if entry.get("lean_module") is not None:
                    raise ValueError(f"{label}: N entries must not name a Lean module")
                if not entry.get("python_certificate"):
                    raise ValueError(f"{label}: N requires a Python certificate")
            elif grade == "NONE":
                if theorem is not None or entry.get("lean_module") is not None:
                    raise ValueError(f"{label}: NONE entries must not name a theorem")
            else:
                if theorem is None:
                    raise ValueError(f"{label}: {grade} requires a theorem")
                if theorem in theorems:
                    raise ValueError(f"{label}: duplicate theorem {theorem}")
                theorems.add(theorem)
                if entry.get("lean_module") is None:
                    raise ValueError(f"{label}: {grade} requires a Lean module")
                if grade == "F":
                    if entry["audit_status"] != "audited":
                        raise ValueError(f"{label}: F requires audited status")
                    model = next(item for item in data["models"] if item["id"] == entry["model"])
                    if model["model_tag"] not in {"STANDARD", "SOURCE_ARITHMETIC"}:
                        raise ValueError(f"{label}: F requires a standard model")
                    if not entry["assumption_review"]["exhaustive"]:
                        raise ValueError(f"{label}: F requires an exhaustive assumption review")
                    if not set(entry["axiom_footprint"]) <= allowed_axioms:
                        raise ValueError(f"{label}: disallowed axiom footprint")
                if grade == "READING" and not entry.get("definitional"):
                    raise ValueError(f"{label}: READING requires definitional: true")
                if grade == "F+N" and not entry.get("python_certificate"):
                    raise ValueError(f"{label}: F+N requires a Python certificate")
                if not static:
                    _check_lean(entry)
        if not static:
            for theorem in theorems:
                if theorem not in AUDIT_PATH.read_text(encoding="utf-8"):
                    raise ValueError(f"theorem missing from Audit.lean: {theorem}")
    except (ValueError, jsonschema.SchemaError, OSError) as exc:
        errors.append(str(exc))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--static", action="store_true", help="skip Lean audit checks")
    parser.add_argument("--check", action="store_true", help="require Lean audit checks")
    args = parser.parse_args()
    static = not args.check
    errors = validate(static=static)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    data = _load_yaml(REGISTRY_PATH)
    print(f"OK: {len(data['entries'])} proof-registry entries ({'static' if static else 'audited'})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
