from __future__ import annotations

from sims.gauge_invariance import gauge_report


def test_fields_are_gauge_invariant() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_E_diff"] < 1e-12
    assert result["max_abs_E_z_diff"] < 1e-12
    assert result["max_abs_cB_diff"] < 1e-12


def test_potentials_depend_on_gauge() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_phi_over_c_diff"] > 1e-3
    assert result["max_abs_A_z_diff"] > 1e-3


def test_coulomb_gauge_is_divergenceless() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_div_A_coulomb"] < 1e-12


def test_shifted_gauge_has_nonzero_divergence() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_div_A_lorenz"] > 1e-3


def test_lorenz_condition_holds_in_both_representatives() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_lorenz_residual_coulomb"] < 1e-12
    assert result["max_abs_lorenz_residual_lorenz"] < 1e-12


def test_physical_field_is_divergenceless() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_div_E"] < 1e-12


def test_pure_gauge_has_no_fields() -> None:
    result = gauge_report(e0=0.0, frequency_hz=1e8, lambda_amplitude=0.3, samples=200)
    assert result["max_abs_E_pure_gauge"] < 1e-12
    assert result["max_abs_E_z_pure_gauge"] < 1e-12
    assert result["max_abs_cB_pure_gauge"] < 1e-12
    assert result["max_abs_phi_over_c_diff"] > 1e-3


def test_zero_shift_is_the_transverse_representative() -> None:
    result = gauge_report(e0=1.0, frequency_hz=1e8, lambda_amplitude=0.0, samples=200)
    assert result["max_abs_phi_over_c_diff"] < 1e-15
    assert result["max_abs_A_z_diff"] < 1e-15
    assert result["max_abs_div_A_coulomb"] < 1e-12
    assert result["max_abs_div_A_lorenz"] < 1e-12
