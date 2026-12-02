from __future__ import annotations

import numpy as np

from sims.common import C
from sims.near_far_field import (
    dipole_fields,
    larmor_power,
    local_slope,
    radiated_power,
    reactive_radial_flux,
)


def test_radiated_power_matches_larmor() -> None:
    frequency = 1e8
    omega = 2 * np.pi * frequency
    k = omega / C
    p0 = 1.0
    ratio = radiated_power(p0, k, 5.0 / k) / larmor_power(p0, omega)
    assert abs(ratio - 1.0) < 1e-3


def test_only_transverse_terms_radiate() -> None:
    k = 20.0
    assert -3.1 < local_slope("E_r", 0.05 / k, k) < -2.9
    assert -3.1 < local_slope("E_theta", 0.05 / k, k) < -2.9
    assert -2.1 < local_slope("B_phi", 0.05 / k, k) < -1.9
    assert -1.05 < local_slope("E_theta", 50.0 / k, k) < -0.95
    assert -1.05 < local_slope("B_phi", 50.0 / k, k) < -0.95


def test_reactive_radial_flux_integrates_to_zero() -> None:
    k = 20.0
    p0 = 1.0
    reactive = reactive_radial_flux(p0, k, 5.0 / k)
    power = radiated_power(p0, k, 5.0 / k)
    assert abs(reactive) / power < 1e-12


def test_far_field_is_transverse() -> None:
    k = 20.0
    _, e_theta, b_phi = dipole_fields(50.0 / k, np.pi / 2, 1.0, k)
    assert abs(abs(e_theta) / abs(b_phi) - C) / C < 1e-3
