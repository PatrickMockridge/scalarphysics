"""Numerical certificates for the Tesla and cavity claims."""

from __future__ import annotations

import math

C = 299_792_458.0
EARTH_RADIUS_M = 6.371e6


def lc_normal_modes(omega0: float, k: float) -> tuple[float, float]:
    """Coupled identical LC resonators with mutual coupling k."""
    return (
        omega0 / math.sqrt(1 - k),
        omega0 / math.sqrt(1 + k),
    )


def schumann(n: int, c: float = C, radius: float = EARTH_RADIUS_M) -> float:
    """Ideal Schumann frequency for mode n."""
    return c / (2 * math.pi * radius) * math.sqrt(n * (n + 1))


def matched_filter_snr(amplitude: float, duration: float, noise_psd: float) -> float:
    """Matched-filter SNR scaling rho = A sqrt(T/2) / S_n."""
    return amplitude * math.sqrt(duration / 2) / noise_psd


def passive_efficiency(coupling: float) -> float:
    """Ideal coupled-resonator transfer efficiency for 0 <= k < 1."""
    if not 0 <= coupling < 1:
        raise ValueError("coupling must be in [0,1)")
    return 1.0 / (1.0 + coupling)
