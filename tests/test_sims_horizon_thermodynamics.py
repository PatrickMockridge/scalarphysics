from __future__ import annotations

import math

import pytest

from sims import horizon_thermodynamics


def test_checks_pass() -> None:
    result = horizon_thermodynamics.build_result()
    assert all(result["checks"].values())


def test_proton_time_chain() -> None:
    result = horizon_thermodynamics.build_result()
    proton = result["proton_chain"]
    assert proton["t_p_s"] == pytest.approx(1.763100e-23, rel=1e-5)
    assert proton["t_C_s"] == pytest.approx(4.407749e-24, rel=1e-5)
    assert proton["t_p_over_4t_C"] == pytest.approx(1.0, abs=1e-12)


def test_gamma_values() -> None:
    result = horizon_thermodynamics.build_result()
    proton = result["proton_chain"]
    assert proton["gamma_1_over_2phi2"] == pytest.approx(
        3.387625e38, rel=1e-5
    )
    assert proton["gamma_2_over_alpha_g"] == pytest.approx(
        3.386301e38, rel=1e-5
    )
    assert proton["r_p_over_r_s"] == pytest.approx(3.386963e38, rel=1e-5)


def test_qlf_comparison() -> None:
    result = horizon_thermodynamics.build_result()
    qlf = result["qlf_comparison"]
    assert qlf["psu_ratio"] == pytest.approx(16 / math.pi, rel=1e-15)
    assert qlf["qlf_ratio"] == pytest.approx(4 * math.log(2), rel=1e-15)
    assert qlf["psu_over_qlf"] == pytest.approx(1.836896, rel=1e-6)


def test_sub_planck_domain() -> None:
    result = horizon_thermodynamics.build_result()
    sub = result["sub_planck"]
    assert sub["mu_proton"] ** 2 < 0.5
    assert sub["r_S_over_r_C_proton"] < 1.0
    assert sub["crossing_ratio"] == pytest.approx(1.0)


def test_result_is_deterministic() -> None:
    assert (
        horizon_thermodynamics.build_result()
        == horizon_thermodynamics.build_result()
    )
