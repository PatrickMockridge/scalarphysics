"""1+1D Lorentz certificates used by the Kozyrev no-go entries."""

from __future__ import annotations

import math


def gamma(v: float) -> float:
    return 1.0 / math.sqrt(1.0 - v * v)


def boost_time(t: float, x: float, v: float) -> float:
    """Lorentz time in units c = 1."""
    return gamma(v) * (t - v * x)


def reverse_spacelike(t: float = 1.0, x: float = 2.0) -> dict[str, float | bool]:
    """For 0 < t < x, choose a boost that reverses the time order."""
    if not (0.0 < t < x):
        raise ValueError("expected a spacelike pair with 0 < t < x")
    v = (t / x + 1.0) / 2.0
    t_prime = boost_time(t, x, v)
    return {
        "v": v,
        "abs_v_lt_one": abs(v) < 1.0,
        "t_prime": t_prime,
        "order_reversed": t_prime < 0.0,
    }


def boost_momentum(energy: float, v: float) -> float:
    """Longitudinal momentum after a boost, for a state with p = 0 in S."""
    return -gamma(v) * v * energy


def energy_momentum_certificate(energy: float = 1.0, v: float = 0.5) -> dict[str, float | bool]:
    momentum = boost_momentum(energy, v)
    return {
        "energy": energy,
        "v": v,
        "momentum_prime": momentum,
        "nonzero": momentum != 0.0,
        "abs_momentum": abs(momentum),
    }
