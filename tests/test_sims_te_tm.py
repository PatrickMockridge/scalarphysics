from __future__ import annotations

import numpy as np
import pytest

from sims.common import C
from sims.te_tm_decomposition import (
    decompose_transverse,
    proca_longitudinal_fraction,
    reconstruct,
    report,
    te_tm_basis,
    transverse_basis,
    wavenumber,
)


def _configuration() -> tuple[np.ndarray, float]:
    k = wavenumber(1e9)
    theta = np.deg2rad(35.0)
    return k * np.array([np.sin(theta), 0.0, np.cos(theta)]), 2 * np.pi * 1e9


def test_basis_vectors_are_transverse_and_orthogonal() -> None:
    k_vec, omega = _configuration()
    e_f, e_g = te_tm_basis(k_vec, omega)
    for vector in (e_f, e_g):
        cosine = abs(np.dot(vector, k_vec)) / (
            np.linalg.norm(vector) * np.linalg.norm(k_vec)
        )
        assert cosine < 1e-12
    cosine = abs(np.dot(e_f, e_g)) / (np.linalg.norm(e_f) * np.linalg.norm(e_g))
    assert cosine < 1e-12


def test_transverse_basis_is_orthonormal() -> None:
    k_vec, _ = _configuration()
    e1, e2 = transverse_basis(k_vec)
    assert abs(np.dot(e1, e2)) < 1e-12
    assert abs(np.dot(e1, k_vec)) < 1e-12
    assert abs(np.dot(e2, k_vec)) < 1e-12
    assert np.isclose(np.linalg.norm(e1), 1.0)
    assert np.isclose(np.linalg.norm(e2), 1.0)


def test_decomposition_reconstructs_the_field() -> None:
    result = report(frequency_hz=1e9, theta_deg=35.0, polarization_deg=37.0)
    assert result["reconstruction_error_relative"] < 1e-12


def test_sector_fractions_follow_the_polarization_angle() -> None:
    result = report(frequency_hz=1e9, theta_deg=35.0, polarization_deg=37.0)
    psi = np.deg2rad(37.0)
    assert abs(result["f_sector_fraction"] - np.sin(psi) ** 2) < 1e-12
    assert abs(result["g_sector_fraction"] - np.cos(psi) ** 2) < 1e-12
    assert abs(
        result["f_sector_fraction"] + result["g_sector_fraction"] - 1.0
    ) < 1e-12


def test_massless_field_has_no_longitudinal_component() -> None:
    result = report(frequency_hz=1e9, theta_deg=35.0, polarization_deg=37.0)
    assert result["maxwell_transversality_relative"] < 1e-12
    assert result["massless_longitudinal_fraction"] < 1e-12


def test_te_and_tm_have_the_expected_z_components() -> None:
    result = report(frequency_hz=1e9, theta_deg=35.0, polarization_deg=37.0)
    assert result["te_z_component_relative"] < 1e-12
    assert result["tm_z_component_relative"] > 1e-3


def test_proca_longitudinal_weight() -> None:
    k_phys = 2 * np.pi * 1e8 / C
    assert proca_longitudinal_fraction(k_phys, 0.0) == 0.0
    small = proca_longitudinal_fraction(k_phys, 1e-12)
    large = proca_longitudinal_fraction(k_phys, 1e-7)
    assert 0.0 < small < large < 1.0
    assert np.isclose(proca_longitudinal_fraction(0.0, 1e-12), 1.0)


def test_basis_rejects_a_parallel_axis() -> None:
    k_vec = np.array([0.0, 0.0, 1.0])
    with pytest.raises(ValueError):
        te_tm_basis(k_vec, 1.0)


def test_longitudinal_field_is_not_representable() -> None:
    k_vec, omega = _configuration()
    field = k_vec / np.linalg.norm(k_vec)
    f_coefficient, g_coefficient = decompose_transverse(field, k_vec, omega)
    reconstructed = reconstruct(f_coefficient, g_coefficient, k_vec, omega)
    assert np.linalg.norm(reconstructed) < 1e-12
