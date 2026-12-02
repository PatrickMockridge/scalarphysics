from __future__ import annotations

import pytest

from sims import helmholtz_scalar


def test_tables_have_expected_lengths() -> None:
    result = helmholtz_scalar.build_result()
    assert len(result["massless_table"]) == 6
    assert len(result["massive_table"]) == 6


def test_massless_error_over_alpha() -> None:
    result = helmholtz_scalar.build_result()
    for row in result["massless_table"]:
        assert row["error_over_alpha"] == pytest.approx(-1.0 / 6.0, rel=1e-2)


def test_massive_correction_matches_prediction() -> None:
    result = helmholtz_scalar.build_result()
    for row in result["massive_table"]:
        assert row["relative_error"] == pytest.approx(
            row["predicted_correction"], rel=5e-3
        )


def test_mass_suppresses_the_correction() -> None:
    result = helmholtz_scalar.build_result()
    errors = [abs(row["relative_error"]) for row in result["massive_table"]]
    assert errors[0] > errors[-1]


def test_geometry_exact_is_below_lumped() -> None:
    result = helmholtz_scalar.build_result()
    for key in ("geometry_massless", "geometry_massive"):
        example = result[key]
        assert example["exact_frequency_hz"] < example["lumped_frequency_hz"]


def test_result_is_deterministic() -> None:
    assert helmholtz_scalar.build_result() == helmholtz_scalar.build_result()
