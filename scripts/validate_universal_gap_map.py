#!/usr/bin/env python3
"""Validate the universal-closure gap map.

This validator enforces the anti-inflation rules around the gap ledger: the map
never claims a universal theory, never moves a claim's status or tier, and only
cites QLF anchors that exist in the pinned checkout. It also checks that the
generated page is current.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import jsonschema
import qlf_adapter
import yaml

ROOT = Path(__file__).resolve().parents[1]
MAP_PATH = ROOT / "claims" / "universal-gap-map.yml"
SCHEMA_PATH = ROOT / "claims" / "schema" / "universal-gap-map.schema.json"
CROSSWALK_PATH = ROOT / "claims" / "qlf-crosswalk.yml"
REGISTRY_PATH = ROOT / "claims" / "proof-registry.yml"
CONTRACT_PATH = ROOT / "claims" / "qlf-contract.yml"
PAGE_PATH = ROOT / "docs" / "analysis" / "qlf" / "universal-gaps.md"

VERDICT_PRIORITY = {
    "closed": 5,
    "comes_close": 4,
    "shared_gap": 3,
    "not_closed": 2,
    "no_qlf_content": 1,
}


def _load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return data


def _load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def _crosswalk_refs() -> set[str]:
    data = _load_yaml(CROSSWALK_PATH)
    refs: set[str] = set()
    for claim in data["claims"]:
        for entry in claim["entries"]:
            refs.add(f"{claim['claim_id']}#{entry['id']}")
    return refs


def _registry_entry_ids() -> set[str]:
    data = _load_yaml(REGISTRY_PATH)
    return {entry["id"] for entry in data["entries"]}


def _source_exists(ref: str) -> bool:
    path = ref.split("#", 1)[0]
    return (ROOT / path).is_file()


def _module_has_axiom(module_path: str, axiom: str) -> bool:
    path = qlf_adapter.qlf_root() / module_path
    if not path.is_file():
        return False
    pattern = r"(?m)^\s*axiom\s+" + re.escape(axiom) + r"\b"
    return re.search(pattern, path.read_text(encoding="utf-8")) is not None


def _forbidden_keys(value: object, path: str = "") -> list[str]:
    forbidden = {"status", "tier", "qualifier", "components"}
    errors: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            here = f"{path}.{key}" if path else key
            if key in forbidden:
                errors.append(f"{here}: forbidden status-bearing key")
            errors.extend(_forbidden_keys(item, here))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            errors.extend(_forbidden_keys(item, f"{path}[{index}]"))
    return errors


def validate() -> list[str]:
    errors: list[str] = []
    try:
        data = _load_yaml(MAP_PATH)
    except (OSError, ValueError, yaml.YAMLError) as exc:
        return [str(exc)]

    try:
        jsonschema.Draft202012Validator(_load_schema()).validate(data)
    except jsonschema.ValidationError as exc:
        location = ".".join(str(part) for part in exc.absolute_path)
        return [f"{MAP_PATH}: schema validation failed at {location or '<root>'}: {exc.message}"]

    errors.extend(_forbidden_keys(data))

    try:
        qlf_adapter.require_submodule()
    except qlf_adapter.QLFContractError as exc:
        return [str(exc)]

    contract = _load_yaml(CONTRACT_PATH)
    if data["qlf"]["commit"] != contract["commit"]:
        errors.append(
            f"qlf.commit {data['qlf']['commit']} does not match the contract "
            f"{contract['commit']}"
        )
    if data["qlf"]["repository"] != contract["repository"]:
        errors.append(
            f"qlf.repository {data['qlf']['repository']} does not match the "
            f"contract {contract['repository']}"
        )

    crosswalk_refs = _crosswalk_refs()
    if len(_load_yaml(CROSSWALK_PATH)["claims"]) != data["policy"]["crosswalk_array_length"]:
        errors.append("crosswalk claim count does not match policy.crosswalk_array_length")
    registry_ids = _registry_entry_ids()

    gap_ids = [gap["id"] for gap in data["gaps"]]
    expected_ids = [f"G{index}" for index in range(1, 11)]
    if gap_ids != expected_ids:
        errors.append(f"gap ids must be {expected_ids}, got {gap_ids}")

    for requirement in data["theory_requirements"]:
        for claim_id in requirement["claim_refs"]:
            if not any(ref.startswith(f"{claim_id}#") for ref in crosswalk_refs):
                errors.append(f"{requirement['id']}: unknown claim_refs id {claim_id}")

    for gap in data["gaps"]:
        gap_id = gap["id"]
        for claim_id in gap["claim_refs"]:
            if not any(ref.startswith(f"{claim_id}#") for ref in crosswalk_refs):
                errors.append(f"{gap_id}: unknown claim_refs id {claim_id}")
        for ref in gap["source_refs"]:
            if not _source_exists(ref):
                errors.append(f"{gap_id}: source_ref does not exist: {ref}")
        for entry_id in gap["host_anchor_refs"]:
            if entry_id not in registry_ids:
                errors.append(f"{gap_id}: unknown proof-registry entry {entry_id}")

        entry_verdicts: list[str] = []
        for entry in gap["qlf_entries"]:
            entry_id = f"{gap_id}/{entry['id']}"
            entry_verdicts.append(entry["verdict"])
            module = entry["qlf_module"]
            if module is None:
                if entry["anchors"] or entry["bridge_axioms"]:
                    errors.append(f"{entry_id}: null module must have no anchors")
                if entry["physical_bridge"] != "NOT_APPLICABLE":
                    errors.append(
                        f"{entry_id}: null module must use physical_bridge NOT_APPLICABLE"
                    )
            else:
                if not entry["anchors"]:
                    errors.append(f"{entry_id}: a QLF module entry needs an anchor")
                for anchor in entry["anchors"]:
                    try:
                        info = qlf_adapter.resolve_anchor(module, anchor)
                    except qlf_adapter.QLFContractError as exc:
                        errors.append(f"{entry_id}: {exc}")
                        continue
                    if not info.present:
                        errors.append(f"{entry_id}: anchor not found: {anchor}")
                for axiom in entry["bridge_axioms"]:
                    if not _module_has_axiom(module, axiom):
                        errors.append(f"{entry_id}: bridge axiom not found: {axiom}")

            ref = entry["crosswalk_ref"]
            if ref is not None and ref not in crosswalk_refs:
                errors.append(f"{entry_id}: crosswalk_ref does not exist: {ref}")
            if entry["physical_bridge"] == "CLOSED":
                errors.append(
                    f"{entry_id}: CLOSED bridge requires a QLF claim record with a "
                    "TESTED strange loop; none is attached"
                )

        if entry_verdicts:
            headline = max(entry_verdicts, key=lambda value: VERDICT_PRIORITY[value])
            if gap["verdict"] != headline:
                errors.append(
                    f"{gap_id}: verdict {gap['verdict']} does not match the "
                    f"highest-priority entry verdict {headline}"
                )

    for claim_id in data["maximal_construction"]["claim_refs"]:
        if not any(ref.startswith(f"{claim_id}#") for ref in crosswalk_refs):
            errors.append(f"maximal_construction: unknown claim id {claim_id}")
    for entry_id in data["maximal_construction"]["host_anchor_refs"]:
        if entry_id not in registry_ids:
            errors.append(f"maximal_construction: unknown proof-registry entry {entry_id}")

    if data["qlf"]["issue_url"] is not None and not data["qlf"]["issue_url"].startswith(
        "https://github.com/"
    ):
        errors.append("qlf.issue_url must be a GitHub URL")

    try:
        import render_gap_map

        if not PAGE_PATH.is_file():
            errors.append(f"missing generated page: {PAGE_PATH}")
        elif PAGE_PATH.read_text(encoding="utf-8") != render_gap_map.render(data):
            errors.append(f"stale generated page: {PAGE_PATH}")
    except Exception as exc:  # noqa: BLE001 - report renderer failures verbatim
        errors.append(f"cannot check generated page: {exc}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="validate (default)")
    parser.parse_args()
    errors = validate()
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print("OK: universal-closure gap map is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
