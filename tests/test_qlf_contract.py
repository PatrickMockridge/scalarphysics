from __future__ import annotations

from pathlib import Path

import qlf_adapter
import validate_claims
from _common import iter_sources


def test_qlf_pin_license_and_validator_are_present() -> None:
    root = qlf_adapter.require_submodule()
    contract = qlf_adapter.load_contract()
    assert root.name == "quantum-logical-framework"
    assert contract["commit"] == "69f6ae274b8ec8a26d46125e83c06e1de76756b1"
    assert contract["build_policy"] == "no_lean_build"
    host = contract["host_lean"]
    assert host["build_policy"] == "host_lean_build"
    assert host["toolchain"] == "leanprover/lean4:v4.34.0-rc1"
    assert host["mathlib_commit"] == "abec794dccc82583e8ac6f31968adf01c264d2da"
    assert (Path(__file__).resolve().parents[1] / host["audit_file"]).is_file()


def test_shared_vocabularies_match_the_reviewed_fingerprints() -> None:
    constants = qlf_adapter.load_shared_constants()
    assert constants["GATE_STATUSES"] == {
        "PASS",
        "FAIL",
        "INCONCLUSIVE",
        "INCOMPLETE",
        "NOT_APPLICABLE",
    }
    assert constants["INPUT_PROVENANCE"] == {
        "derived",
        "declared",
        "fitted",
        "external",
    }
    assert constants["COMPARISON_TYPES"] == {
        "prospective",
        "retrospective blind",
        "retrodiction",
        "consistency",
        "not_applicable",
    }


def test_qlf_source_is_structural_elucidation_only() -> None:
    sources = {source["id"]: source for _collection, source, _path in iter_sources()}
    qlf = sources["qlf-quantum-logical-framework"]
    assert qlf["access"] == "link_only"
    assert qlf["download_policy"] == "forbidden"
    assert qlf["license"]["spdx"] == "MIT"
    relevance = qlf["relevance"]
    assert relevance["evidence_tier"] == "T3"
    assert relevance["evidence_role"] == "structural_elucidation_only"
    assert "not empirical evidence" in relevance["summary"].lower()
    assert "B-OPEN" in qlf["scope_note"]


def test_qlf_is_not_an_empirical_dossier_source() -> None:
    claims = validate_claims.parse_claims(Path("docs/claims/taxonomy.md"))
    for claim_id, body in claims.items():
        sources_line = next(
            (line for line in body.splitlines() if line.startswith("- **Sources:**")),
            "",
        )
        assert "qlf-quantum-logical-framework" not in sources_line, claim_id


def test_definitional_results_are_detected_as_rfl() -> None:
    mass = qlf_adapter.resolve_anchor(
        "lean/QLF_HiggsMechanism.lean",
        "QLF.HiggsMechanism.mass_is_gauge_fold_delay",
    )
    polarizations = qlf_adapter.resolve_anchor(
        "lean/QLF_GravitationalWaves.lean",
        "QLF.massless_two_polarizations",
    )
    assert mass.present and mass.is_rfl
    assert polarizations.present and polarizations.is_rfl

    theorem = qlf_adapter.resolve_anchor(
        "lean/QLF_GaugeUnification.lean",
        "QLF.GaugeUnification.em_gauge_abelian",
    )
    assert theorem.present
    assert not theorem.is_rfl


def test_audited_and_unaudited_anchors_are_distinguished() -> None:
    audit = qlf_adapter.audit_anchors()
    assert "QLF.FieldEnergy.energy_conserved" in audit
    assert "QLF.MultiObserver.observers_agree" in audit
    assert "QLF.GaugeUnification.em_gauge_abelian" not in audit
    assert "QLF.MeadTransaction.pair_polarization_transverse" not in audit
    assert "QLF.Casimir.casimir_scaling" not in audit


def test_missing_anchor_is_not_silently_accepted() -> None:
    info = qlf_adapter.resolve_anchor(
        "lean/QLF_GaugeUnification.lean",
        "QLF.GaugeUnification.no_such_theorem",
    )
    assert not info.present
