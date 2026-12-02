from __future__ import annotations

import numpy as np

from sims.tesla_resonator import (
    energy,
    normal_mode_frequencies,
    quality_factor,
    simulate_lossless,
    steady_state_efficiency,
)


def test_identical_resonator_normal_modes() -> None:
    L = 1e-3
    C = 1e-9
    k = 0.2
    w0 = 1 / np.sqrt(L * C)
    w_minus, w_plus = normal_mode_frequencies(L, C, L, C, k)
    assert np.isclose(w_minus, w0 / np.sqrt(1 + k), rtol=1e-10)
    assert np.isclose(w_plus, w0 / np.sqrt(1 - k), rtol=1e-10)


def test_lossless_energy_is_conserved() -> None:
    _t, _states, energies = simulate_lossless(periods=5, samples=501)
    drift = (np.max(energies) - np.min(energies)) / np.mean(energies)
    assert drift < 1e-6


def test_efficiency_bounds_and_zero_coupling() -> None:
    L = 1e-3
    C = 1e-9
    w0 = 1 / np.sqrt(L * C)
    assert steady_state_efficiency(w0, L, C, L, C, 0.0, 1.0, 1.0) == 0.0
    efficiencies = [
        steady_state_efficiency(w0, L, C, L, C, k, 1.0, 1.0) for k in (0.01, 0.1, 0.5, 0.9)
    ]
    assert all(0.0 <= value <= 1.0 for value in efficiencies)
    assert max(efficiencies) > 0.5


def test_quality_factor() -> None:
    assert np.isclose(quality_factor(1e-3, 1e-9, 1.0), 1000.0)


def test_energy_function_positive() -> None:
    state = np.array([1.0, 0.0, 0.0, 0.0])
    assert energy(state, 1e-3, 1e-9, 1e-3, 1e-9, 0.0) > 0
