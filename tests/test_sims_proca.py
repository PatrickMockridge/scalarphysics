from __future__ import annotations

import numpy as np

from sims.common import C
from sims.proca_dispersion import (
    group_velocity,
    longitudinal_fraction,
    omega,
    omega0,
    required_mass_for_frequency,
)


def test_massless_limit() -> None:
    k = np.logspace(-3, 3, 20)
    assert np.allclose(omega(k, 0.0), C * k)


def test_group_velocity_below_c() -> None:
    k = np.logspace(-3, 3, 20)
    assert np.all(group_velocity(k, 1e-18) <= C * (1 + 1e-12))


def test_cutoff_frequency() -> None:
    assert np.isclose(omega(0.0, 1e-18), omega0(1e-18))


def test_required_mass_for_100_mhz() -> None:
    mass = required_mass_for_frequency(1e8)
    assert np.isclose(mass, 4.135667694e-7, rtol=1e-6)


def test_longitudinal_fraction_range() -> None:
    values = longitudinal_fraction(np.logspace(-3, 3, 20), 1e-12)
    assert np.all(values > 0)
    assert np.all(values <= 1)
