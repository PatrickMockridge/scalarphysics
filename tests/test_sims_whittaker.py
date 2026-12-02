from __future__ import annotations

import numpy as np

from sims.whittaker_dipole import (
    divergence,
    hertz_cartesian,
    hertz_spherical,
    reconstruction_error,
    scalar_F,
    spherical_to_cartesian,
    wave_residual,
)


def test_cartesian_and_spherical_constructions_agree() -> None:
    k = 20.0
    amplitude = 1.0
    r, theta, phi = 1.3 / k, 0.9, 0.4
    x = r * np.sin(theta) * np.cos(phi)
    y = r * np.sin(theta) * np.sin(phi)
    z = r * np.cos(theta)
    cart = hertz_cartesian(x, y, z, amplitude, k)
    er, etheta = hertz_spherical(r, theta, amplitude, k)
    sph = spherical_to_cartesian(er, etheta, theta, phi)
    assert np.linalg.norm(cart - sph) < 1e-12


def test_reconstruction_error_is_tiny() -> None:
    assert reconstruction_error(20.0, 1.0) < 1e-10


def test_divergence_is_zero_away_from_source() -> None:
    k = 20.0
    for r in (0.7 / k, 1.5 / k, 3.0 / k):
        value = abs(divergence(r, 1.0, 1.0, k))
        scale = abs(hertz_spherical(r, 1.0, 1.0, k)[0]) / r
        assert value / scale < 1e-6


def test_scalar_wave_equation_residual() -> None:
    k = 20.0
    for amplitude in (1.0, 0.3j):
        for r in (0.4 / k, 1.0 / k, 2.5 / k):
            assert abs(wave_residual(r, amplitude, k)) < 1e-10


def test_scalar_F_is_finite() -> None:
    assert np.isfinite(abs(scalar_F(1.0, 1.0, 2.0)))
