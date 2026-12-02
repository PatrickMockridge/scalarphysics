from __future__ import annotations

import math

import pytest

from proofs import statistics, tesla


def test_lc_modes_and_schumann() -> None:
    plus, minus = tesla.lc_normal_modes(1.0, 0.5)
    assert plus == pytest.approx(1 / math.sqrt(0.5))
    assert minus == pytest.approx(1 / math.sqrt(1.5))
    assert tesla.schumann(1) == pytest.approx(10.59, abs=0.02)


def test_matched_filter_scales_with_sqrt_time() -> None:
    assert tesla.matched_filter_snr(1.0, 4.0, 1.0) == pytest.approx(
        2 * tesla.matched_filter_snr(1.0, 1.0, 1.0)
    )


def test_passive_efficiency_below_one() -> None:
    for coupling in (0.0, 0.1, 0.5, 0.9):
        assert 0 < tesla.passive_efficiency(coupling) <= 1


def test_binomial_tail_is_exact() -> None:
    assert statistics.binomial_tail(2, 2, statistics.Fraction(1, 2)) == statistics.Fraction(1, 4)
    assert statistics.binomial_tail(2, 0, statistics.Fraction(1, 2)) == 1


def test_link_budget_falls_with_distance_squared() -> None:
    near = statistics.link_budget(1.0, 1.0, 1.0, 1.0, 1.0)
    far = statistics.link_budget(1.0, 1.0, 1.0, 2.0, 1.0)
    assert far == pytest.approx(near / 4)
