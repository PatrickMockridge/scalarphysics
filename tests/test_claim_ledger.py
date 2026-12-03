from __future__ import annotations

import qlf_adapter
import render_claim_matrix
import validate_claim_ledger
import yaml


def test_ledger_crosswalk_and_surfaces_validate() -> None:
    assert validate_claim_ledger.validate() == []


def test_exactly_ten_claim_ids() -> None:
    ledgers = validate_claim_ledger.load_ledgers()
    assert set(ledgers) == validate_claim_ledger.CLAIM_IDS
    crosswalk = validate_claim_ledger.load_crosswalk()
    assert {claim["claim_id"] for claim in crosswalk["claims"]} == (
        validate_claim_ledger.CLAIM_IDS
    )


def test_kozyrev_claim_has_no_reliable_evidence_and_is_not_empirical() -> None:
    ledger = validate_claim_ledger.load_ledgers()["kozyrev-causal-mechanics"]
    assert ledger["evidence"]["status"]["primary"] == "no_reliable_evidence"
    assert ledger["evidence"]["status"]["qualifier"] == "primary_effect_falsified"
    assert (
        ledger["evidence"]["axes"]["empirical"] == "NO_RELIABLE_EVIDENCE"
    )
    assert ledger["evidence"]["axes"]["bridge"] == "NOT_APPLICABLE"
    assert ledger["qlf_crosswalk"] == (
        "claims/qlf-crosswalk.yml#kozyrev-causal-mechanics"
    )


def test_crosswalk_never_moves_empirical_status() -> None:
    crosswalk = validate_claim_ledger.load_crosswalk()
    for claim in crosswalk["claims"]:
        for entry in claim["entries"]:
            assert entry["empirical_status_effect"] == "none"
            assert entry["status_effect"] in {
                "none",
                "clarifies_formalization",
                "adds_constraint",
                "raises_burden",
            }


def test_definitional_results_are_readings() -> None:
    crosswalk = validate_claim_ledger.load_crosswalk()
    for claim in crosswalk["claims"]:
        for entry in claim["entries"]:
            if entry["anchor_kind"] == "definitional_rfl":
                assert entry["qlf_grade"] == "READING", entry["id"]


def test_qlf_is_not_an_empirical_ledger_source() -> None:
    for ledger in validate_claim_ledger.load_ledgers().values():
        assert "qlf-quantum-logical-framework" not in {
            item["source_id"] for item in ledger["sources"]
        }


def test_internal_caveats_are_present() -> None:
    crosswalk = validate_claim_ledger.load_crosswalk()
    by_claim = {claim["claim_id"]: claim for claim in crosswalk["claims"]}
    zero_point = {entry for item in by_claim["zero-point-extraction"]["entries"] for entry in item["caveats"]}
    assert "internal_contradiction" in zero_point
    whittaker = {entry for item in by_claim["whittaker-decomposition"]["entries"] for entry in item["caveats"]}
    assert "no_claim_record" in whittaker
    longitudinal = {entry for item in by_claim["longitudinal-vacuum"]["entries"] for entry in item["caveats"]}
    assert "definitional_rfl" in longitudinal


def test_generated_matrices_and_crosswalk_are_current() -> None:
    assert render_claim_matrix.check() == []


def test_generated_kill_ledger_passes_qlf_validator() -> None:
    ledgers = validate_claim_ledger.load_ledgers()
    data = validate_claim_ledger._build_kill_ledger(ledgers)
    qlf_adapter.validate_kill_conditions(data)


def test_status_baseline_is_frozen() -> None:
    baseline = yaml.safe_load(
        validate_claim_ledger.BASELINE_PATH.read_text(encoding="utf-8")
    )
    ledgers = validate_claim_ledger.load_ledgers()
    for claim_id, ledger in ledgers.items():
        validate_claim_ledger._check_status_baseline(ledger, baseline)
        assert claim_id in baseline["claims"]
