from __future__ import annotations

import pytest

from sims import kozyrev_causal


def test_force_ratio_and_pendulum() -> None:
    assert kozyrev_causal.weight_ratio() == pytest.approx(25 / 700_000)
    pendulum = kozyrev_causal.PENDULUM_DEFLECTION_M / kozyrev_causal.PENDULUM_LENGTH_M
    assert pendulum == pytest.approx(3.5e-5)
    assert abs(pendulum - kozyrev_causal.weight_ratio()) / pendulum < 0.021


def test_gyro_ratio_is_inconsistent_with_the_force_law() -> None:
    gyro = kozyrev_causal.gyro_delta_m_over_m()
    assert gyro == pytest.approx(8e-3 / 90)
    assert gyro / kozyrev_causal.weight_ratio() == pytest.approx(2.4889, rel=1e-4)


def test_c2_values_do_not_agree() -> None:
    assert kozyrev_causal.c2_from_alpha(2.0) == pytest.approx(700.0)
    assert kozyrev_causal.c2_from_alpha(kozyrev_causal.ALPHA_EM) == pytest.approx(2.54, rel=1e-2)
    assert kozyrev_causal.c2_alpha_ratio(2.0) == pytest.approx(0.0023228, rel=1e-4)
    assert kozyrev_causal.c2_alpha_ratio(2.0) != pytest.approx(kozyrev_causal.ALPHA_EM)


def test_delays_are_finite_and_large_at_astronomical_distance() -> None:
    assert kozyrev_causal.delay_seconds(1.0) == pytest.approx(1.4285714285714286e-6)
    assert kozyrev_causal.delay_seconds(kozyrev_causal.AU_M) == pytest.approx(
        213711.243857, rel=1e-6
    )
    sirius_years = kozyrev_causal.delay_seconds(8.6 * kozyrev_causal.LY_M) / (365.25 * 24 * 3600)
    assert sirius_years > 3_000
    assert sirius_years < 4_000


def test_relaxation_fit_is_a_conditional_three_point_fit() -> None:
    fit = kozyrev_causal.relaxation_fit()
    assert fit["lead"] == pytest.approx(46.4327, rel=1e-4)
    assert fit["aluminium"] == pytest.approx(46.0087, rel=1e-4)
    assert fit["wood"] == pytest.approx(49.4975, rel=1e-4)
    assert 0.04 < fit["max_relative_deviation"] < 0.06


def test_frame_dragging_is_far_below_the_claim() -> None:
    dragging = kozyrev_causal.frame_dragging()
    assert dragging["omega_lt_rad_s"] > 0
    assert dragging["omega_lt_rad_s"] < 1e-12
    assert dragging["equivalent_dm_over_m"] < 1e-12
    assert dragging["ratio_claimed_to_gr"] > 1e8
