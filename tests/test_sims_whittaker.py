from __future__ import annotations

import numpy as np

from sims.whittaker_dipole import (
    divergence,
    divergence_general,
    hertz_cartesian,
    hertz_fields_cartesian,
    hertz_fields_spherical,
    hertz_spherical,
    reconstruction_error,
    reconstruction_error_general,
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


def test_full_f_g_construction_agrees() -> None:
    assert reconstruction_error_general(20.0, 1.0, 0.7j) < 1e-10


def test_full_f_g_divergence_is_zero() -> None:
    k = 20.0
    for r in (0.7 / k, 1.5 / k, 3.0 / k):
        value = abs(divergence_general(r, 1.0, 1.0, 0.7j, k))
        scale = abs(hertz_fields_spherical(r, 1.0, 1.0, 0.7j, k)[0]) / r
        assert value / scale < 1e-6


def test_f_g_superposition_is_linear() -> None:
    k = 20.0
    x, y, z = 0.4 / k, 0.3 / k, 1.1 / k
    e_total, b_total = hertz_fields_cartesian(x, y, z, 1.0, 0.6j, k)
    e_f, b_f = hertz_fields_cartesian(x, y, z, 1.0, 0.0, k)
    e_g, b_g = hertz_fields_cartesian(x, y, z, 0.0, 0.6j, k)
    assert np.allclose(e_total, e_f + e_g)
    assert np.allclose(b_total, b_f + b_g)


def test_cross_polarization_structure() -> None:
    k = 20.0
    er_f, et_f, ep_f, br_f, bt_f, bp_f = hertz_fields_spherical(1.0 / k, 1.0, 1.0, 0.0, k)
    er_g, et_g, ep_g, br_g, bt_g, bp_g = hertz_fields_spherical(1.0 / k, 1.0, 0.0, 1.0, k)
    assert abs(ep_f) < 1e-15
    assert abs(br_f) < 1e-15 and abs(bt_f) < 1e-15
    assert abs(er_g) < 1e-15 and abs(et_g) < 1e-15
    assert abs(bp_g) < 1e-15


def test_g_wave_equation_residual() -> None:
    k = 20.0
    for r in (0.4 / k, 1.0 / k, 2.5 / k):
        assert abs(wave_residual(r, 0.6j, k)) < 1e-10
