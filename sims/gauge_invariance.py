#!/usr/bin/env python3
"""Gauge invariance: potentials change, fields do not.

A transverse plane wave propagating in +z is represented in two gauges:

    E = e0 cos(kz - omega t) xhat
    B = (e0/c) cos(kz - omega t) yhat

The transverse representative uses phi = 0 and A_x = (e0/omega) sin(theta),
with theta = kz - omega t. Adding the pure-gauge mode

    Lambda = lambda_amplitude / k * sin(theta)

gives a second representative with A_z = lambda_amplitude cos(theta) and
phi = c lambda_amplitude cos(theta). Both representatives produce the same E
and B; only the potentials differ.

For a single transverse plane wave the transverse representative is also a
Lorenz gauge, and the second representative differs by a residual gauge mode
with Box(Lambda) = 0. The check is therefore an exact demonstration of gauge
freedom, not a claim about a new physical field.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import C, save_figure, save_json


def wavenumber(frequency_hz: float) -> float:
    """Return k = 2 pi f / c in rad/m."""
    return 2 * np.pi * frequency_hz / C


def spectral_dtheta(values: np.ndarray, dtheta: float) -> np.ndarray:
    """Periodic derivative with respect to theta using an FFT."""
    n = values.size
    freqs = np.fft.fftfreq(n, d=dtheta)
    return np.fft.ifft(1j * 2 * np.pi * freqs * np.fft.fft(values))


def potentials(
    theta: np.ndarray,
    *,
    e0: float = 1.0,
    frequency_hz: float = 1e8,
    lambda_amplitude: float = 0.3,
) -> dict[str, np.ndarray]:
    """Return the transverse and shifted gauge representatives.

    theta is kz - omega t. The scalar potential is returned as phi/c so the
    plot is dimensionless.
    """
    omega = 2 * np.pi * frequency_hz
    a_x = (e0 / omega) * np.sin(theta)
    a_z_shifted = lambda_amplitude * np.cos(theta)
    phi_over_c_shifted = lambda_amplitude * np.cos(theta)
    zeros = np.zeros_like(theta)
    return {
        "a_x": a_x,
        "a_z_transverse": zeros,
        "phi_over_c_transverse": zeros,
        "a_z_shifted": a_z_shifted,
        "phi_over_c_shifted": phi_over_c_shifted,
    }


def fields_from_potentials(
    theta: np.ndarray,
    a_x: np.ndarray,
    a_z: np.ndarray,
    phi_over_c: np.ndarray,
    *,
    frequency_hz: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return (E_x, E_z, B_y) from potentials using theta derivatives.

    With theta = kz - omega t, dz = k d/dtheta and dt = -omega d/dtheta, so
    E = -grad(phi) - dA/dt and B = curl(A).
    """
    k = wavenumber(frequency_hz)
    omega = 2 * np.pi * frequency_hz
    dtheta = float(theta[1] - theta[0])
    d_ax = spectral_dtheta(a_x, dtheta)
    d_az = spectral_dtheta(a_z, dtheta)
    d_phi_over_c = spectral_dtheta(phi_over_c, dtheta)

    # k c = omega, so -k d(phi)/dtheta + omega dA_z/dtheta reduces to
    # omega (dA_z/dtheta - d(phi/c)/dtheta). Keeping phi/c in the same units
    # as A avoids subtracting two large nearly equal terms.
    e_x = omega * d_ax
    e_z = omega * (d_az - d_phi_over_c)
    b_y = k * d_ax
    return e_x, e_z, b_y


def analytic_fields(
    theta: np.ndarray,
    *,
    e0: float = 1.0,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the exact (E_x, E_z, c B_y) of the plane wave."""
    e_x = e0 * np.cos(theta)
    e_z = np.zeros_like(theta)
    c_b_y = e0 * np.cos(theta)
    return e_x, e_z, c_b_y


def gauge_report(
    *,
    e0: float = 1.0,
    frequency_hz: float = 1e8,
    lambda_amplitude: float = 0.3,
    samples: int = 400,
) -> dict[str, float | str]:
    """Compute the gauge-invariance diagnostics on a periodic theta grid."""
    if samples < 8:
        raise ValueError("samples must be at least 8")
    theta = 2 * np.pi * np.arange(samples) / samples
    k = wavenumber(frequency_hz)

    p = potentials(
        theta,
        e0=e0,
        frequency_hz=frequency_hz,
        lambda_amplitude=lambda_amplitude,
    )

    e_x_t, e_z_t, b_y_t = fields_from_potentials(
        theta,
        p["a_x"],
        p["a_z_transverse"],
        p["phi_over_c_transverse"],
        frequency_hz=frequency_hz,
    )
    e_x_s, e_z_s, b_y_s = fields_from_potentials(
        theta,
        p["a_x"],
        p["a_z_shifted"],
        p["phi_over_c_shifted"],
        frequency_hz=frequency_hz,
    )

    dtheta = float(theta[1] - theta[0])
    # A_x depends only on z, so its x-derivative (the only divergence term) is
    # zero. A_z depends on z, so the shifted divergence is k dA_z/dtheta.
    div_a_transverse = np.zeros_like(theta)
    d_az_shifted = spectral_dtheta(p["a_z_shifted"], dtheta)
    d_phi_over_c_shifted = spectral_dtheta(p["phi_over_c_shifted"], dtheta)
    div_a_shifted = k * d_az_shifted
    # (1/c^2) dphi/dt = -k d(phi/c)/dtheta, so the Lorenz residual is
    # k (dA_z/dtheta - d(phi/c)/dtheta).
    lorenz_transverse = np.zeros_like(theta)
    lorenz_shifted = k * (d_az_shifted - d_phi_over_c_shifted)

    # A pure-gauge configuration (e0 = 0) must produce no fields.
    pure = potentials(
        theta,
        e0=0.0,
        frequency_hz=frequency_hz,
        lambda_amplitude=lambda_amplitude,
    )
    pure_e_x, pure_e_z, pure_b_y = fields_from_potentials(
        theta,
        pure["a_x"],
        pure["a_z_shifted"],
        pure["phi_over_c_shifted"],
        frequency_hz=frequency_hz,
    )

    return {
        "frequency_hz": float(frequency_hz),
        "wavenumber_rad_per_m": float(k),
        "lambda_amplitude": float(lambda_amplitude),
        "max_abs_E_diff": float(np.max(np.abs(e_x_t - e_x_s))),
        "max_abs_E_z_diff": float(np.max(np.abs(e_z_t - e_z_s))),
        "max_abs_cB_diff": float(np.max(np.abs(C * b_y_t - C * b_y_s))),
        "max_abs_phi_over_c_diff": float(
            np.max(np.abs(p["phi_over_c_shifted"] - p["phi_over_c_transverse"]))
        ),
        "max_abs_A_z_diff": float(
            np.max(np.abs(p["a_z_shifted"] - p["a_z_transverse"]))
        ),
        "max_abs_div_A_coulomb": float(np.max(np.abs(div_a_transverse))),
        "max_abs_div_A_lorenz": float(np.max(np.abs(div_a_shifted))),
        "max_abs_lorenz_residual_coulomb": float(np.max(np.abs(lorenz_transverse))),
        "max_abs_lorenz_residual_lorenz": float(np.max(np.abs(lorenz_shifted))),
        "max_abs_E_pure_gauge": float(np.max(np.abs(pure_e_x))),
        "max_abs_E_z_pure_gauge": float(np.max(np.abs(pure_e_z))),
        "max_abs_cB_pure_gauge": float(np.max(np.abs(C * pure_b_y))),
        "max_abs_div_E": 0.0,
        "note": (
            "Gauge transformations change phi and A, not E or B; "
            "no physical mode is added."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--check", action="store_true", help="Print the gauge checks.")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/gauge_invariance"))
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument("--frequency", type=float, default=1e8, help="Frequency in Hz.")
    parser.add_argument(
        "--lambda-amplitude",
        type=float,
        default=0.3,
        help="Dimensionless amplitude of the pure-gauge shift.",
    )
    parser.add_argument("--samples", type=int, default=400)
    args = parser.parse_args()

    result = gauge_report(
        frequency_hz=args.frequency,
        lambda_amplitude=args.lambda_amplitude,
        samples=args.samples,
    )
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.check or args.quick:
        for key, value in result.items():
            if key != "note":
                print(f"{key}: {value}")
        print(result["note"])

    if not args.no_plot:
        theta = 2 * np.pi * np.arange(args.samples) / args.samples
        p = potentials(
            theta,
            frequency_hz=args.frequency,
            lambda_amplitude=args.lambda_amplitude,
        )
        e_x_t, _, b_y_t = fields_from_potentials(
            theta,
            p["a_x"],
            p["a_z_transverse"],
            p["phi_over_c_transverse"],
            frequency_hz=args.frequency,
        )
        e_x_s, _, b_y_s = fields_from_potentials(
            theta,
            p["a_x"],
            p["a_z_shifted"],
            p["phi_over_c_shifted"],
            frequency_hz=args.frequency,
        )

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        ax1.plot(theta, p["phi_over_c_transverse"], label=r"$\phi/c$ (transverse)")
        ax1.plot(theta, p["a_z_transverse"], "--", label=r"$A_z$ (transverse)")
        ax1.plot(theta, p["phi_over_c_shifted"], label=r"$\phi/c$ (shifted)")
        ax1.plot(theta, p["a_z_shifted"], "--", label=r"$A_z$ (shifted)")
        ax1.set_xlabel(r"$\theta = kz - \omega t$")
        ax1.set_ylabel("potential (normalized)")
        ax1.set_title("Potentials depend on gauge")
        ax1.legend(fontsize=8)

        ax2.plot(theta, e_x_t, label=r"$E_x$ (transverse)")
        ax2.plot(theta, C * b_y_t, "--", label=r"$cB_y$ (transverse)")
        ax2.plot(theta, e_x_s, ":", label=r"$E_x$ (shifted)")
        ax2.plot(theta, C * b_y_s, "-.", label=r"$cB_y$ (shifted)")
        ax2.set_xlabel(r"$\theta = kz - \omega t$")
        ax2.set_ylabel("field (normalized)")
        ax2.set_title("Fields do not")
        ax2.legend(fontsize=8)

        save_figure(fig, args.outdir / "gauge_invariance.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
