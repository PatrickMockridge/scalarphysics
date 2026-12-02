#!/usr/bin/env python3
"""Validate the scalar claim ledger, its prose surfaces, and the QLF crosswalk.

This is a structural and editorial validator. It does not decide physical
truth, authenticate sources, or execute Lean. It enforces the anti-inflation
rules that keep a QLF theorem or formal result from silently changing a scalar
claim's empirical status.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

import jsonschema
import qlf_adapter
import validate_claims
import yaml
from _common import iter_sources

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
LEDGER_DIR = ROOT / "claims" / "ledger"
SCHEMA_DIR = ROOT / "claims" / "schema"
CROSSWALK_PATH = ROOT / "claims" / "qlf-crosswalk.yml"
CONSTANTS_PATH = ROOT / "claims" / "constants.yml"
BASELINE_PATH = ROOT / "claims" / "status-baseline.yml"
TAXONOMY_PATH = ROOT / "docs" / "claims" / "taxonomy.md"

CLAIM_IDS = {
    "whittaker-decomposition",
    "light-scalar-field",
    "longitudinal-vacuum",
    "tesla-non-hertzian",
    "stargate-scalar-thought",
    "stargate-rv",
    "kautz-thoughts",
    "zero-point-extraction",
    "electrogravitics",
    "kozyrev-causal-mechanics",
}

GENERATED_SURFACES = {"taxonomy.matrix", "essay.0004.matrix", "maxwell.index.table"}

ESSAY_FILES = {
    "essay.0001.status": ROOT / "docs" / "essays" / "0001-whittaker-two-potentials.md",
    "essay.0002.status": ROOT / "docs" / "essays" / "0002-tesla-wireless-power.md",
    "essay.0003.status": ROOT / "docs" / "essays" / "0003-stargate-scalar-thought.md",
}

PROTOCOL_FILES = {
    "longitudinal-mode-null-test": ROOT / "docs" / "experiments" / "longitudinal-mode-null-test.md",
    "blinded-rv-protocol": ROOT / "docs" / "experiments" / "blinded-rv-protocol.md",
    "tesla-coil-efficiency": ROOT / "docs" / "experiments" / "tesla-coil-efficiency.md",
    "schumann-observation": ROOT / "docs" / "experiments" / "schumann-observation.md",
    "kozyrev-torsion-balance": ROOT / "docs" / "experiments" / "kozyrev-torsion-balance.md",
}

HEADLINE_ALLOWED_EFFECTS = {
    "none",
    "clarifies_formalization",
    "adds_constraint",
    "raises_burden",
}


def _load_yaml(path: Path) -> dict:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path}: expected a YAML mapping")
    return data


def _load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text(encoding="utf-8"))


def _validate_schema(data: dict, schema: dict, label: str) -> None:
    validator = jsonschema.Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda error: list(error.path))
    if errors:
        raise ValueError(f"{label}: {errors[0].message} at {list(errors[0].path)}")


def load_ledgers() -> dict[str, dict]:
    records: dict[str, dict] = {}
    schema = _load_schema("claim-ledger.schema.json")
    for path in sorted(LEDGER_DIR.glob("*.yml")):
        data = _load_yaml(path)
        _validate_schema(data, schema, str(path))
        claim_id = data["claim_id"]
        if claim_id in records:
            raise ValueError(f"duplicate claim_id: {claim_id}")
        records[claim_id] = data
    return records


def load_crosswalk() -> dict:
    data = _load_yaml(CROSSWALK_PATH)
    _validate_schema(data, _load_schema("qlf-crosswalk.schema.json"), str(CROSSWALK_PATH))
    return data


def catalog_source_ids() -> set[str]:
    return {source["id"] for _collection, source, _path in iter_sources()}


def _normalise(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _extract_taxonomy_status(claim_id: str) -> str:
    text = TAXONOMY_PATH.read_text(encoding="utf-8")
    heading = re.search(rf"(?m)^## {re.escape(claim_id)}\s*$", text)
    if heading is None:
        return ""
    body = text[heading.end() :]
    next_heading = re.search(r"(?m)^## ", body)
    if next_heading:
        body = body[: next_heading.start()]
    marker = body.find("- **Status:**")
    if marker < 0:
        return ""
    status = body[marker + len("- **Status:**") :]
    stop = re.search(r"(?m)^- \*\*", status)
    if stop:
        status = status[: stop.start()]
    return _normalise(status)


def _extract_marker_block(path: Path, marker: str) -> str:
    if not path.is_file():
        return ""
    text = path.read_text(encoding="utf-8")
    index = text.find(marker)
    if index < 0:
        return ""
    block = text[index + len(marker) :]
    stop = re.search(r"(?m)^\s*$", block)
    if stop:
        block = block[: stop.start()]
    return _normalise(block)


def surface_text(key: str) -> str:
    if key == "taxonomy.dossier":
        raise ValueError("taxonomy.dossier is claim-specific")
    if key in ESSAY_FILES:
        return _extract_marker_block(ESSAY_FILES[key], "**Status:**")
    if key.startswith("experiment."):
        slug = key.split(".", 2)[1]
        path = PROTOCOL_FILES.get(slug)
        if path is None:
            return ""
        marker = "**Status of claims:**" if "status_" in key else "**Status of claim:**"
        return _extract_marker_block(path, marker)
    return ""


def _surface_requirements(ledger: dict) -> list[tuple[str, list[str], str]]:
    claim_id = ledger["claim_id"]
    requirements = list(ledger["render"]["surfaces"].items())
    resolved: list[tuple[str, list[str]]] = []
    for key, tokens in requirements:
        if key == "taxonomy.dossier":
            text = _extract_taxonomy_status(claim_id)
        elif key in GENERATED_SURFACES:
            continue
        else:
            text = surface_text(key)
        resolved.append((key, tokens, text))
    return resolved


def _check_catalog(ledger: dict, source_ids: set[str]) -> None:
    claim_id = ledger["claim_id"]
    empirical_sources = [item["source_id"] for item in ledger["sources"]]
    if not empirical_sources:
        raise ValueError(f"{claim_id}: no sources")
    for source_id in empirical_sources:
        if source_id not in source_ids:
            raise ValueError(f"{claim_id}: unknown source {source_id}")
        if source_id == "qlf-quantum-logical-framework":
            raise ValueError(
                f"{claim_id}: QLF must not appear in empirical Sources; use the crosswalk"
            )
    for constraint in ledger["constraints"]:
        for source_id in constraint.get("source_ids", []):
            if source_id not in source_ids:
                raise ValueError(f"{claim_id}: unknown constraint source {source_id}")


def _check_status_baseline(ledger: dict, baseline: dict) -> None:
    claim_id = ledger["claim_id"]
    expected = baseline["claims"][claim_id]
    evidence = ledger["evidence"]
    tier = {evidence["tier"]["primary"], *evidence["tier"].get("additional", [])}
    if tier != set(expected["tier"]):
        raise ValueError(f"{claim_id}: tier {tier} != baseline {set(expected['tier'])}")
    status = evidence["status"]
    if status["primary"] != expected["primary"]:
        raise ValueError(f"{claim_id}: primary status changed")
    if status.get("qualifier") != expected.get("qualifier"):
        raise ValueError(f"{claim_id}: status qualifier changed")
    actual_components = {
        (item["axis"], item["status"]) for item in status.get("components", [])
    }
    expected_components = {
        (item["axis"], item["status"]) for item in expected.get("components", [])
    }
    if actual_components != expected_components:
        raise ValueError(f"{claim_id}: component statuses changed")


def _check_constants(ledgers: dict[str, dict]) -> None:
    constants = _load_yaml(CONSTANTS_PATH)
    _validate_schema(constants, _load_schema("constants.schema.json"), str(CONSTANTS_PATH))
    values = constants["constants"]
    for claim_id, ledger in ledgers.items():
        for name in ledger.get("constants", []):
            if name not in values:
                raise ValueError(f"{claim_id}: unknown constant {name}")
    from sims import proca_dispersion

    required = proca_dispersion.required_mass_for_frequency(
        values["benchmark_frequency_hz"]["value"]
    )
    if abs(values["photon_mass_bound_ev"]["value"] - proca_dispersion.PDG_BOUND_EV) > 0:
        raise ValueError("photon_mass_bound_ev does not match sims.proca_dispersion")
    if abs(values["required_mass_100mhz_ev"]["value"] - required) > 1e-12 * required:
        raise ValueError("required_mass_100mhz_ev does not match sims.proca_dispersion")
    ratio = values["required_mass_100mhz_ev"]["value"] / values["photon_mass_bound_ev"]["value"]
    if abs(values["bound_ratio_100mhz"]["value"] - ratio) > 1e-12 * ratio:
        raise ValueError("bound_ratio_100mhz does not match the derived ratio")
    source_ids = catalog_source_ids()
    for name, constant in values.items():
        for source_id in constant["source_ids"]:
            if source_id not in source_ids:
                raise ValueError(f"constant {name}: unknown source {source_id}")
        for consumer in constant["consumers"]:
            if not (ROOT / consumer).exists():
                raise ValueError(f"constant {name}: missing consumer {consumer}")


def _headline_grade(entry: dict) -> str:
    theorem = entry["theorem_grade"]
    record = entry["qlf_record_grade"]
    kind = entry["anchor_kind"]
    if theorem == "NONE" and record == "NONE":
        return "NONE"
    if kind in {"definitional_rfl", "reading"}:
        return "READING"
    if theorem == "F-CANDIDATE" or record == "F-CANDIDATE":
        return "F-CANDIDATE"
    if theorem in {"F", "N", "F+N"}:
        return theorem
    return "NONE"


def _qlf_records() -> dict[str, dict]:
    records: dict[str, dict] = {}
    root = qlf_adapter.qlf_root() / "claim_records"
    if not root.is_dir():
        return records
    for path in root.glob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and "record_id" in data:
            records[data["record_id"]] = data
    return records


def _check_crosswalk(
    crosswalk: dict,
    ledgers: dict[str, dict],
    contract: dict,
) -> None:
    audit = qlf_adapter.audit_anchors()
    baseline = qlf_adapter.baseline_anchors()
    records = _qlf_records()
    by_claim = {item["claim_id"]: item for item in crosswalk["claims"]}
    if set(by_claim) != CLAIM_IDS:
        raise ValueError(f"crosswalk claims {sorted(by_claim)} != {sorted(CLAIM_IDS)}")
    if crosswalk["qlf"]["commit"] != contract["commit"]:
        raise ValueError("crosswalk commit does not match contract")
    if crosswalk["qlf"]["repository"] != contract["repository"]:
        raise ValueError("crosswalk repository does not match contract")

    for claim_id, claim in by_claim.items():
        ledger = ledgers[claim_id]
        expected_ref = f"claims/qlf-crosswalk.yml#{claim_id}"
        if ledger["qlf_crosswalk"] != expected_ref:
            raise ValueError(f"{claim_id}: qlf_crosswalk reference is stale")
        seen: set[str] = set()
        for entry in claim["entries"]:
            label = f"{claim_id}.{entry['id']}"
            if entry["id"] in seen:
                raise ValueError(f"{label}: duplicate entry id")
            seen.add(entry["id"])
            if entry["empirical_status_effect"] != "none":
                raise ValueError(f"{label}: empirical status may not move")
            if entry["status_effect"] not in HEADLINE_ALLOWED_EFFECTS:
                raise ValueError(f"{label}: bad status effect")
            if entry["relation"] == "tension" and entry["status_effect"] not in {
                "raises_burden",
                "none",
            }:
                raise ValueError(f"{label}: tension must raise burden or be neutral")
            if entry["relation"] == "no_result" and entry["status_effect"] not in {
                "none",
                "raises_burden",
            }:
                raise ValueError(f"{label}: no-result cannot add a constraint")
            if _headline_grade(entry) != entry["qlf_grade"]:
                raise ValueError(
                    f"{label}: headline grade {entry['qlf_grade']} != {_headline_grade(entry)}"
                )
            if entry["physical_bridge"] == "CLOSED":
                record = records.get(entry.get("qlf_record_id") or "")
                if not record:
                    raise ValueError(f"{label}: CLOSED bridge requires a QLF record")
                if record.get("evidence_status", {}).get("bridge") != "CLOSED":
                    raise ValueError(f"{label}: QLF record bridge is not CLOSED")
                if record.get("strange_loop", {}).get("status") != "TESTED":
                    raise ValueError(f"{label}: CLOSED bridge requires TESTED loop")

            module = entry.get("qlf_module")
            anchors = entry.get("anchors", [])
            if module is None:
                if anchors:
                    raise ValueError(f"{label}: anchors require a qlf_module")
                continue
            if not (qlf_adapter.qlf_root() / module).is_file():
                raise ValueError(f"{label}: QLF module not found: {module}")
            for anchor in anchors:
                info = qlf_adapter.resolve_anchor(module, anchor)
                if not info.present:
                    raise ValueError(f"{label}: anchor not found: {anchor}")
                if entry["anchor_kind"] == "definitional_rfl" and not info.is_rfl:
                    raise ValueError(f"{label}: labeled rfl but not definitional: {anchor}")
            if entry["theorem_grade"] == "F":
                if entry["audit_status"] != "audited":
                    raise ValueError(f"{label}: F requires audited status")
                if not anchors:
                    raise ValueError(f"{label}: F requires anchors")
                for anchor in anchors:
                    if anchor not in audit or anchor not in baseline:
                        raise ValueError(f"{label}: F anchor not audited: {anchor}")
            if entry["audit_status"] == "declared_not_audited":
                if entry["theorem_grade"] not in {"F-CANDIDATE", "N", "F+N", "NONE"}:
                    raise ValueError(f"{label}: unaudited theorem cannot be stronger than F-CANDIDATE")

    for caveat in contract.get("internal_caveats", []):
        required = caveat.get("required_in_crosswalk")
        if not required:
            continue
        claim = by_claim.get(required)
        if claim is None:
            raise ValueError(f"internal caveat targets missing claim: {required}")
        all_caveats = {item for entry in claim["entries"] for item in entry["caveats"]}
        if caveat["caveat"] not in all_caveats:
            raise ValueError(f"{required}: missing required caveat {caveat['caveat']}")


def _git_head() -> str:
    result = subprocess.run(
        ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
        check=False,
        capture_output=True,
        text=True,
    )
    head = result.stdout.strip()
    if result.returncode != 0 or not re.fullmatch(r"[0-9a-f]{40}", head):
        raise ValueError(f"cannot read git HEAD: {result.stderr.strip()}")
    return head


def _build_kill_ledger(ledgers: dict[str, dict]) -> dict:
    entries = []
    for claim_id, ledger in sorted(ledgers.items()):
        for index, test in enumerate(ledger["tests"], start=1):
            source = test.get("protocol_path") or test.get("sim_path")
            if not source:
                raise ValueError(f"{claim_id}: test has neither protocol_path nor sim_path")
            entries.append(
                {
                    "id": f"{claim_id}-{index}",
                    "claim": f"{claim_id}: {ledger['title']}",
                    "anchors": [],
                    "formal_scope": (
                        "Scalar-native protocol. QLF crosswalk entries are "
                        "structural context only; no Lean theorem is claimed "
                        "for this scalar record."
                    ),
                    "comparator": test["decision_rule"],
                    "kill_condition": test["kill_condition"],
                    "status": "DRAFT",
                    "source": source,
                    "registration": {
                        "specification_revision": None,
                        "registered_at": None,
                        "observable": None,
                        "analysis_rule": None,
                        "uncertainty": None,
                        "rejection_rule": None,
                        "dataset_or_experiment": None,
                        "chronology_evidence": None,
                        "data_access": "not_established",
                    },
                }
            )
    # QLF's test-ledger validator pins the 0.3.x format. This is a
    # schema-compatibility value for a generated, scalar-native mirror, not a
    # claim of QLF provenance or of a QLF preregistration.
    return {
        "record_type": "test_ledger",
        "record_id": "SCALAR-KILL-001",
        "version": "0.3.0-scalar",
        "source_revision": _git_head(),
        "reviewer": "scalar-physics claim-ledger generator",
        "purpose": (
            "Generated structural mirror of the scalar claim ledger's test "
            "conditions. Not QLF provenance and not a preregistration unless "
            "the source protocol is REGISTERED."
        ),
        "entries": entries,
    }


def validate() -> list[str]:
    errors: list[str] = []
    try:
        ledgers = load_ledgers()
        crosswalk = load_crosswalk()
        contract = qlf_adapter.load_contract()
        baseline = _load_yaml(BASELINE_PATH)
        taxonomy_claims = set(validate_claims.parse_claims(TAXONOMY_PATH))
        if set(ledgers) != CLAIM_IDS:
            raise ValueError(f"ledger claims {sorted(ledgers)} != {sorted(CLAIM_IDS)}")
        if taxonomy_claims != CLAIM_IDS:
            raise ValueError(f"taxonomy claims {sorted(taxonomy_claims)} != {sorted(CLAIM_IDS)}")
        source_ids = catalog_source_ids()
        for claim_id, ledger in ledgers.items():
            _check_catalog(ledger, source_ids)
            _check_status_baseline(ledger, baseline)
            for key, tokens, text in _surface_requirements(ledger):
                for token in tokens:
                    if token.lower() not in text.lower():
                        raise ValueError(
                            f"{claim_id}: surface {key} lacks {token!r} (found {text!r})"
                        )
        _check_constants(ledgers)
        _check_crosswalk(crosswalk, ledgers, contract)
        qlf_adapter.validate_kill_conditions(_build_kill_ledger(ledgers))
    except (
        ValueError,
        jsonschema.SchemaError,
        qlf_adapter.QLFContractError,
        OSError,
    ) as exc:
        errors.append(str(exc))
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on any drift")
    parser.parse_args()
    errors = validate()
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    count = len(load_ledgers())
    print(f"OK: {count} claim ledgers, crosswalk, constants, and QLF kill ledger")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
