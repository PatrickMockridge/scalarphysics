#!/usr/bin/env python3
"""Reconstruct a z-directed dipole field from Whittaker/Hertz scalar data.

The two scalar functions F and G satisfy the source-free wave equation. For an
electric dipole aligned with z, G = 0 and F = p0 exp(i k r) / (4 pi r). The
electric field is

    E = curl curl(zhat F) = grad(dF/dz) + k^2 zhat F

in a source-free region, using the phasor convention exp(-i omega t). This
module checks three things:

1. the Cartesian Hertz construction agrees with the spherical dipole formulas;
2. div E is zero away from the source;
3. F and G each satisfy the scalar wave equation.

This is a representation identity, not evidence for a new scalar radiation mode.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import C, save_figure, save_json


def scalar_F(r: np.ndarray | float, amplitude: float, k: float) -> np.ndarray:
    r = np.asarray(r, dtype=complex)
    return amplitude * np.exp(1j * k * r) / (4 * np.pi * r)


def scalar_derivatives(r: float, amplitude: float, k: float) -> tuple[complex, complex, complex]:
    """Return F, dF/dr, d2F/dr2 for F = A exp(ikr)/(4 pi r)."""
    envelope = amplitude * np.exp(1j * k * r) / (4 * np.pi)
    F = envelope / r
    Fr = envelope * (1j * k / r - 1 / r**2)
    Frr = envelope * (-(k**2) / r - 2j * k / r**2 + 2 / r**3)
    return F, Fr, Frr


def hertz_cartesian(x: float, y: float, z: float, amplitude: float, k: float) -> np.ndarray:
    r = float(np.sqrt(x * x + y * y + z * z))
    F, Fr, Frr = scalar_derivatives(r, amplitude, k)
    h = Frr / r - Fr / r**2
    ex = z * x / r * h
    ey = z * y / r * h
    ez = Fr / r + z * z / r * h + k * k * F
    return np.array([ex, ey, ez], dtype=complex)


def hertz_spherical(r: float, theta: float, amplitude: float, k: float) -> tuple[complex, complex]:
    """Return (E_r, E_theta) in units 4 pi eps0 = 1."""
    A = amplitude / (4 * np.pi)
    phase = np.exp(1j * k * r)
    E_r = 2 * A * np.cos(theta) * (1 / r**3 - 1j * k / r**2) * phase
    E_theta = A * np.sin(theta) * (1 / r**3 - 1j * k / r**2 - k**2 / r) * phase
    return E_r, E_theta


def spherical_to_cartesian(E_r: complex, E_theta: complex, theta: float, phi: float) -> np.ndarray:
    er = np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    etheta = np.array([np.cos(theta) * np.cos(phi), np.cos(theta) * np.sin(phi), -np.sin(theta)])
    return E_r * er + E_theta * etheta


def spherical_to_cartesian_full(
    radial: complex,
    theta_comp: complex,
    phi_comp: complex,
    theta: float,
    phi: float,
) -> np.ndarray:
    er = np.array([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)])
    etheta = np.array([np.cos(theta) * np.cos(phi), np.cos(theta) * np.sin(phi), -np.sin(theta)])
    ephi = np.array([-np.sin(phi), np.cos(phi), 0.0])
    return radial * er + theta_comp * etheta + phi_comp * ephi


def hertz_fields_cartesian(
    x: float,
    y: float,
    z: float,
    f_amplitude: float,
    g_amplitude: float,
    k: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Return (E, B) for the full F,G Hertz construction, c = 1."""
    r = float(np.sqrt(x * x + y * y + z * z))
    F, Fr, Frr = scalar_derivatives(r, f_amplitude, k)
    G, Gr, Grr = scalar_derivatives(r, g_amplitude, k)
    h_f = Frr / r - Fr / r**2
    E_f = np.array(
        [
            z * x / r * h_f,
            z * y / r * h_f,
            Fr / r + z * z / r * h_f + k * k * F,
        ],
        dtype=complex,
    )
    B_f = np.array(
        [
            -1j * k * y / r * Fr,
            1j * k * x / r * Fr,
            0.0 + 0.0j,
        ],
        dtype=complex,
    )
    # B_G is the same construction as E_F with G in place of F.
    h_g = Grr / r - Gr / r**2
    B_g = np.array(
        [
            z * x / r * h_g,
            z * y / r * h_g,
            Gr / r + z * z / r * h_g + k * k * G,
        ],
        dtype=complex,
    )
    E_g = np.array(
        [
            1j * k * y / r * Gr,
            -1j * k * x / r * Gr,
            0.0 + 0.0j,
        ],
        dtype=complex,
    )
    return E_f + E_g, B_f + B_g


def hertz_fields_spherical(
    r: float,
    theta: float,
    f_amplitude: float,
    g_amplitude: float,
    k: float,
) -> tuple[complex, complex, complex, complex, complex, complex]:
    """Return (E_r, E_theta, E_phi, B_r, B_theta, B_phi), c = 1."""
    A_f = f_amplitude / (4 * np.pi)
    A_g = g_amplitude / (4 * np.pi)
    phase = np.exp(1j * k * r)
    E_r = 2 * A_f * np.cos(theta) * (1 / r**3 - 1j * k / r**2) * phase
    E_theta = A_f * np.sin(theta) * (1 / r**3 - 1j * k / r**2 - k**2 / r) * phase
    E_phi = A_g * k**2 * np.sin(theta) * (1 / r + 1j / (k * r**2)) * phase
    B_r = 2 * A_g * np.cos(theta) * (1 / r**3 - 1j * k / r**2) * phase
    B_theta = A_g * np.sin(theta) * (1 / r**3 - 1j * k / r**2 - k**2 / r) * phase
    B_phi = -A_f * k**2 * np.sin(theta) * (1 / r + 1j / (k * r**2)) * phase
    return E_r, E_theta, E_phi, B_r, B_theta, B_phi


def reconstruction_error_general(
    k: float, f_amplitude: float = 1.0, g_amplitude: float = 0.7j
) -> float:
    errors = []
    for r in (0.37 / k, 0.8 / k, 1.7 / k, 3.2 / k):
        for theta in (0.3, 0.9, 1.4, 2.2):
            phi = 0.7 * theta
            x = r * np.sin(theta) * np.cos(phi)
            y = r * np.sin(theta) * np.sin(phi)
            z = r * np.cos(theta)
            e_cart, b_cart = hertz_fields_cartesian(x, y, z, f_amplitude, g_amplitude, k)
            er, et, ep, br, bt, bp = hertz_fields_spherical(r, theta, f_amplitude, g_amplitude, k)
            e_sph = spherical_to_cartesian_full(er, et, ep, theta, phi)
            b_sph = spherical_to_cartesian_full(br, bt, bp, theta, phi)
            errors.append(np.linalg.norm(e_cart - e_sph) / max(np.linalg.norm(e_cart), 1e-30))
            errors.append(np.linalg.norm(b_cart - b_sph) / max(np.linalg.norm(b_cart), 1e-30))
    return float(max(errors))


def divergence_general(
    r: float,
    theta: float,
    f_amplitude: float,
    g_amplitude: float,
    k: float,
) -> complex:
    dr = 1e-6 * r
    dtheta = 1e-6
    er_plus, et_plus, _, _, _, _ = hertz_fields_spherical(
        r + dr, theta, f_amplitude, g_amplitude, k
    )
    er_minus, et_minus, _, _, _, _ = hertz_fields_spherical(
        r - dr, theta, f_amplitude, g_amplitude, k
    )
    er0, et0, _, _, _, _ = hertz_fields_spherical(r, theta, f_amplitude, g_amplitude, k)
    _, et_theta_plus, _, _, _, _ = hertz_fields_spherical(
        r, theta + dtheta, f_amplitude, g_amplitude, k
    )
    _, et_theta_minus, _, _, _, _ = hertz_fields_spherical(
        r, theta - dtheta, f_amplitude, g_amplitude, k
    )
    dEr = (er_plus - er_minus) / (2 * dr)
    dEt = (et_theta_plus - et_theta_minus) / (2 * dtheta)
    return (1 / r**2) * (2 * r * er0 + r**2 * dEr) + (1 / (r * np.sin(theta))) * (
        np.cos(theta) * et0 + np.sin(theta) * dEt
    )


def reconstruction_error(k: float, amplitude: float = 1.0) -> float:
    """Max relative difference between Cartesian and spherical constructions."""
    errors = []
    for r in (0.37 / k, 0.8 / k, 1.7 / k, 3.2 / k):
        for theta in (0.3, 0.9, 1.4, 2.2):
            phi = 0.7 * theta
            x = r * np.sin(theta) * np.cos(phi)
            y = r * np.sin(theta) * np.sin(phi)
            z = r * np.cos(theta)
            cart = hertz_cartesian(x, y, z, amplitude, k)
            er, etheta = hertz_spherical(r, theta, amplitude, k)
            sph = spherical_to_cartesian(er, etheta, theta, phi)
            errors.append(np.linalg.norm(cart - sph) / max(np.linalg.norm(cart), 1e-30))
    return float(max(errors))


def divergence(r: float, theta: float, amplitude: float, k: float) -> complex:
    """Finite-difference div E in spherical coordinates, away from the origin."""
    dr = 1e-6 * r
    dtheta = 1e-6
    er_plus, et_plus = hertz_spherical(r + dr, theta, amplitude, k)
    er_minus, et_minus = hertz_spherical(r - dr, theta, amplitude, k)
    er0, et0 = hertz_spherical(r, theta, amplitude, k)
    _, et_theta_plus = hertz_spherical(r, theta + dtheta, amplitude, k)
    _, et_theta_minus = hertz_spherical(r, theta - dtheta, amplitude, k)
    dEr = (er_plus - er_minus) / (2 * dr)
    dEt = (et_theta_plus - et_theta_minus) / (2 * dtheta)
    return (1 / r**2) * (2 * r * er0 + r**2 * dEr) + (1 / (r * np.sin(theta))) * (
        np.cos(theta) * et0 + np.sin(theta) * dEt
    )


def wave_residual(r: float, amplitude: float, k: float) -> complex:
    """Return laplacian(F) + k^2 F for F = A exp(ikr)/(4 pi r)."""
    F, Fr, Frr = scalar_derivatives(r, amplitude, k)
    laplacian = Frr + 2 * Fr / r
    return laplacian + k * k * F


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--check", action="store_true", help="Print reconstruction and Maxwell checks."
    )
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/whittaker_dipole"))
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument("--frequency", type=float, default=1e9, help="Frequency in Hz.")
    args = parser.parse_args()

    k = 2 * np.pi * args.frequency / C
    amplitude = 1.0
    g_amplitude = 0.7j
    error = reconstruction_error(k, amplitude)
    general_error = reconstruction_error_general(k, amplitude, g_amplitude)
    div_values = [
        abs(divergence(r, theta, amplitude, k))
        for r in (0.7 / k, 1.5 / k, 3.0 / k)
        for theta in (0.5, 1.2)
    ]
    general_div_values = [
        abs(divergence_general(r, theta, amplitude, g_amplitude, k))
        for r in (0.7 / k, 1.5 / k, 3.0 / k)
        for theta in (0.5, 1.2)
    ]
    wave_values = [abs(wave_residual(r, amplitude, k)) for r in (0.4 / k, 1.0 / k, 2.5 / k)]
    result = {
        "frequency_hz": args.frequency,
        "wavenumber_rad_per_m": k,
        "reconstruction_error_f_only": error,
        "reconstruction_error_full_f_g": general_error,
        "max_abs_divergence_f_only": max(div_values),
        "max_abs_divergence_full_f_g": max(general_div_values),
        "max_abs_wave_residual_f": max(wave_values),
        "g_amplitude": abs(g_amplitude),
        "divergence_relative_to_E_over_r": max(div_values)
        / max(
            abs(hertz_spherical(r, 1.0, amplitude, k)[0]) / r for r in (0.7 / k, 1.5 / k, 3.0 / k)
        ),
        "note": "F and G are potentials; the construction does not add a longitudinal mode.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.check or args.quick:
        for key, value in result.items():
            if key != "note":
                print(f"{key}: {value}")
        print(result["note"])

    if not args.no_plot:
        radii = np.logspace(np.log10(0.05 / k), np.log10(10 / k), 400)
        er = np.array([hertz_spherical(r, np.pi / 2, amplitude, k)[0] for r in radii])
        et = np.array([hertz_spherical(r, np.pi / 2, amplitude, k)[1] for r in radii])
        fig, ax = plt.subplots()
        ax.loglog(radii * k, np.abs(er), label=r"$|E_r|$")
        ax.loglog(radii * k, np.abs(et), label=r"$|E_\theta|$")
        ax.set_xlabel("$k r$")
        ax.set_ylabel("field magnitude (arb.)")
        ax.set_title("Whittaker/Hertz dipole: near and far field")
        ax.legend()
        save_figure(fig, args.outdir / "whittaker_dipole.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
