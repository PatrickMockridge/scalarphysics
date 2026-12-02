from __future__ import annotations

import pytest

from sims import holofractal_identities


def test_checks_pass() -> None:
    result = holofractal_identities.build_result()
    assert all(result["checks"].values())


def test_proton_table_has_three_radii() -> None:
    result = holofractal_identities.build_result()
    assert len(result["proton_table"]) == 3


def test_density_identity_is_close() -> None:
    result = holofractal_identities.build_result()
    cosmology = result["cosmology"]
    assert cosmology["rho_l_over_eta_H_kg_m3"] == pytest.approx(
        cosmology["rho_crit_kg_m3"], rel=1e-6
    )


def test_entropy_ratio() -> None:
    result = holofractal_identities.build_result()
    entropy = result["entropy"]
    assert entropy["eta_over_entropy"] == pytest.approx(
        entropy["expected_ratio"], rel=1e-12
    )


def test_result_is_deterministic() -> None:
    assert holofractal_identities.build_result() == holofractal_identities.build_result()
