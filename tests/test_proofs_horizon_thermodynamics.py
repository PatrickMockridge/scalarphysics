from __future__ import annotations

import math

import pytest

from proofs import horizon_thermodynamics


def test_certificate_is_clean() -> None:
    certificate = horizon_thermodynamics.certificate()
    assert certificate["ok"] is True
    assert certificate["horizon_object"]["ok"] is True


def test_chain_residuals_are_zero() -> None:
    residuals = horizon_thermodynamics.chain_residuals()["residuals"]
    assert all(value == "0" for value in residuals.values())


def test_proton_time_chain() -> None:
    proton = horizon_thermodynamics.number_table()["proton"]
    assert proton["t_p_s"] == pytest.approx(1.7630995e-23, rel=1e-5)
    assert proton["t_C_s"] == pytest.approx(4.4077488e-24, rel=1e-5)
    assert proton["t_p_over_4t_C"] == pytest.approx(1.0, abs=1e-12)
    assert proton["t_p_beta_H_over_64pi2tP2"] == pytest.approx(
        1.0, abs=1e-12
    )


def test_proton_gamma_chain() -> None:
    proton = horizon_thermodynamics.number_table()["proton"]
    assert proton["gamma_1_over_2phi2"] == pytest.approx(
        3.3876e38, rel=1e-4
    )
    assert proton["gamma_2_over_alpha_g"] == pytest.approx(
        3.3863e38, rel=1e-4
    )
    assert proton["r_p_over_r_s"] == pytest.approx(3.3870e38, rel=1e-4)


def test_entropy_ratios() -> None:
    numbers = horizon_thermodynamics.number_table()
    expected = 16 / math.pi
    assert numbers["proton"]["eta_over_S_BH"] == pytest.approx(
        expected, rel=1e-12
    )
    assert numbers["hubble"]["eta_over_S_BH"] == pytest.approx(
        expected, rel=1e-12
    )


def test_cosmology_chain() -> None:
    hubble = horizon_thermodynamics.number_table()["hubble"]
    assert hubble["rho_l_over_eta_H_kg_m3"] == pytest.approx(
        8.532854e-27, rel=1e-6
    )
    assert hubble["rho_crit_kg_m3"] == pytest.approx(
        8.532855e-27, rel=1e-6
    )
    assert hubble["M_crit_kg"] == pytest.approx(9.240958e52, rel=1e-6)
    assert hubble["M_s_kg"] == pytest.approx(9.240959e52, rel=1e-6)


def test_qlf_comparison() -> None:
    comparison = horizon_thermodynamics.qlf_comparison()
    assert comparison["ok"] is True
    assert comparison["psu_ratio"] == pytest.approx(16 / math.pi, rel=1e-15)
    assert comparison["qlf_ratio"] == pytest.approx(
        4 * math.log(2), rel=1e-15
    )
    assert comparison["psu_over_qlf"] == pytest.approx(1.836896, rel=1e-6)


def test_h5_h6_and_bridge() -> None:
    certificate = horizon_thermodynamics.certificate()
    assert certificate["H5"]["ok"] is True
    assert certificate["H6"]["ok"] is True
    assert "Model identification" in certificate["bridge"]
