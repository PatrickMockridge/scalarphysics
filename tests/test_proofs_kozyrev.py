from __future__ import annotations

import pytest

from proofs import kozyrev


def test_c2_alpha_certificate_exposes_the_normalization() -> None:
    result = kozyrev.c2_alpha_certificate()
    assert result["alpha_2_km_s"] == pytest.approx(700.0)
    assert result["alpha_em_km_s"] == pytest.approx(2.54, rel=1e-2)
    assert result["c2_over_c"] == pytest.approx(0.0023228, rel=1e-4)
    assert result["c2_over_c"] != pytest.approx(kozyrev.ALPHA_EM)


def test_weight_ratio_certificate() -> None:
    result = kozyrev.weight_ratio_certificate()
    assert result["u_over_c2"] == pytest.approx(3.5714285714285716e-5)
    assert result["pendulum_ratio"] == pytest.approx(3.5e-5)
    assert result["pendulum_relative_difference"] < 0.021
    assert result["gyro_over_u_over_c2"] == pytest.approx(2.4889, rel=1e-4)


def test_delay_table_and_c2_interval() -> None:
    result = kozyrev.delay_table()
    assert result["1_au_s"] == pytest.approx(213711.243857, rel=1e-6)
    assert result["sirius_8_6_ly_years"] > 3_000
    assert result["sirius_8_6_ly_years"] < 4_000
    assert kozyrev.c2_interval_excludes_2200()


def test_null_limit_table_is_below_the_claim() -> None:
    for row in kozyrev.null_limit_table():
        assert row["limit_dm_over_m"] < 1e-5


def test_pseudoscalar_sign_is_not_fixed_by_a_ratio() -> None:
    result = kozyrev.pseudoscalar_sign_example()
    assert result["ratio"] == pytest.approx(result["flipped_ratio"])


def test_frame_dragging_certificate() -> None:
    result = kozyrev.frame_dragging_certificate()
    assert result["omega_rad_s"] < 1e-12
    assert result["equivalent_dm_over_m"] < 1e-12
    assert result["ratio"] > 1e8
