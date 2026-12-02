from __future__ import annotations

import math

import pytest

from sims import helmholtz_limit


def test_exact_root_satisfies_the_condition() -> None:
    for alpha in (1e-4, 1e-2, 0.3, 1.0):
        x = helmholtz_limit.exact_root(alpha)
        assert x * math.tan(x) == pytest.approx(alpha, rel=1e-9)


def test_zero_and_lumped_limits() -> None:
    assert helmholtz_limit.exact_root(0.0) == 0.0
    assert helmholtz_limit.lumped_root(0.25) == pytest.approx(0.5)


def test_small_alpha_error_coefficient() -> None:
    alpha = 1e-6
    assert helmholtz_limit.relative_error(alpha) / alpha == pytest.approx(
        -1.0 / 6.0, rel=1e-4
    )


def test_convergence_table_and_slopes() -> None:
    result = helmholtz_limit.build_result()
    assert len(result["table"]) == 12
    assert result["asymptotic_error_over_alpha"] == pytest.approx(
        -1.0 / 6.0, rel=1e-4
    )
    assert result["error_vs_alpha_slope"] == pytest.approx(1.0, abs=0.02)
    assert result["error_vs_x_slope"] == pytest.approx(2.0, abs=0.02)
    assert result["leading_coefficient_expected"] == -1.0 / 6.0


def test_geometry_example_is_consistent() -> None:
    example = helmholtz_limit.geometry_example()
    assert example["relative_error"] == pytest.approx(
        -example["alpha"] / 6.0, rel=5e-3
    )
    assert example["exact_frequency_hz"] < example["lumped_frequency_hz"]


def test_result_is_deterministic() -> None:
    assert helmholtz_limit.build_result() == helmholtz_limit.build_result()
