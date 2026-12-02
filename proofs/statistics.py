"""Statistical and link-budget certificates for Stargate-related claims."""

from __future__ import annotations

import math
from fractions import Fraction


def binomial_tail(n: int, k: int, p: Fraction) -> Fraction:
    """P(X >= k) for X ~ Binomial(n, p), exact for rational p."""
    if not 0 <= k <= n:
        raise ValueError("k must be between 0 and n")
    q = 1 - p
    total = Fraction(0)
    for i in range(k, n + 1):
        total += Fraction(math.comb(n, i)) * p**i * q ** (n - i)
    return total


def link_budget(
    power_tx: float,
    gain_tx: float,
    gain_rx: float,
    distance: float,
    wavelength: float,
) -> float:
    """Friis received power."""
    return power_tx * gain_tx * gain_rx * (wavelength / (4 * math.pi * distance)) ** 2


def channel_capacity(bandwidth: float, snr: float) -> float:
    """Shannon capacity in bits per second."""
    return bandwidth * math.log2(1 + snr)
