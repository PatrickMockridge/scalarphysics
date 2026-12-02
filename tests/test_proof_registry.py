from __future__ import annotations

import render_proof_tables
import validate_proof_registry
import yaml

from proofs import kozyrev, kozyrev_lorentz


def _registry() -> dict:
    return yaml.safe_load(
        validate_proof_registry.REGISTRY_PATH.read_text(encoding="utf-8")
    )


def test_proof_registry_is_static_clean() -> None:
    assert validate_proof_registry.validate(static=True) == []


def test_generated_proof_page_is_current() -> None:
    assert render_proof_tables.check() == []


def test_numerical_entries_have_certificates() -> None:
    for entry in _registry()["entries"]:
        if entry["proof_grade"] == "N":
            assert entry["python_certificate"], entry["id"]
            assert entry["theorem"] is None


def test_no_entry_moves_empirical_status() -> None:
    for entry in _registry()["entries"]:
        assert entry["empirical_status_effect"] == "none"
        assert entry["physical_bridge"] in {"OPEN", "NOT_APPLICABLE"}


def test_kozyrev_certificates_run() -> None:
    assert kozyrev.weight_ratio_certificate()["u_over_c2"] > 0
    assert kozyrev.c2_interval_excludes_2200()
    assert kozyrev.gauss_flux_certificate()["inverse_r_flux_grows"]
    assert kozyrev_lorentz.reverse_spacelike()["order_reversed"]
    assert kozyrev_lorentz.energy_momentum_certificate()["nonzero"]
