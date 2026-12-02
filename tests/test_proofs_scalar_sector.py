from __future__ import annotations

import pytest

from proofs import scalar_sector


def test_certificate_is_clean() -> None:
    certificate = scalar_sector.certificate()
    assert certificate["ok"] is True


def test_null_wave_invariants_vanish() -> None:
    result = scalar_sector.null_wave_invariants()
    assert result["ok"] is True
    assert result["F_squared"] == "0"
    assert result["F_dual_contraction"] == "0"
    assert result["E_dot_B"] == "0"
    assert result["k_squared"] == "0"
    assert result["k_dot_epsilon"] == "0"


def test_whittaker_is_rank_two_and_unique() -> None:
    result = scalar_sector.whittaker_reconstruction()
    assert result["ok"] is True
    assert result["rank"] == 2
    assert result["gram_determinant"] == result["expected_gram_determinant"]
    assert result["reconstruction_residual"] == "Matrix([\n[0],\n[0],\n[0]])"
    assert result["recovered_coefficients"] == ["0", "0"]
    assert "<" not in result["transverse_residuals"]


def test_whittaker_axis_degenerates() -> None:
    result = scalar_sector.whittaker_reconstruction()
    assert result["degenerate_basis"] == [
        "Matrix([\n[0],\n[0],\n[0]])",
        "Matrix([\n[0],\n[0],\n[0]])",
    ]


def test_proca_contraction_and_dispersion() -> None:
    result = scalar_sector.proca_dispersion()
    assert result["ok"] is True
    assert result["contraction_expression"] == "-kA*m2"
    assert result["contraction_residual"] == "0"
    assert result["lorenz_solutions"] == ["0"]
    assert result["longitudinal_weight"] == "omega0**2/omega**2"
    assert result["massless_limit"] == "0"


def test_proca_pdg_threshold() -> None:
    pdg = scalar_sector.proca_dispersion()["pdg"]
    assert pdg["cutoff_hz"] == pytest.approx(2.417989e-4, rel=1e-6)
    assert pdg["cutoff_omega_rad_s"] == pytest.approx(1.519e-3, rel=1e-3)
    assert pdg["required_mass_100MHz_eV"] == pytest.approx(4.135667e-7, rel=1e-6)
    assert pdg["ratio"] == pytest.approx(4.135667e11, rel=1e-6)


def test_light_scalar_dimensions_and_decoupling() -> None:
    result = scalar_sector.light_scalar()
    assert result["ok"] is True
    assert result["on_shell_residual"] == "0"
    assert result["operator_dimension"] == 5
    assert result["suppressed_dimension"] == 4
    assert result["decoupled_determinant"] == "q_m**2*q_phi"
    assert result["decoupled_determinant"] == result["expected_determinant"]


def test_classification_table() -> None:
    certificate = scalar_sector.certificate()
    rows = certificate["classification"]
    assert len(rows) == 5
    assert certificate["mode_counts"] == {
        "gauge_potential": 0,
        "whittaker": 0,
        "proca_longitudinal": 1,
        "light_scalar": 1,
        "medium_longitudinal": 1,
    }
    assert all("object" in row and "invariant_content" in row for row in rows)
