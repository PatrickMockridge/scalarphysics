#!/usr/bin/env python3
"""Massive-photon (Proca) dispersion and the longitudinal-mode bound.

For a photon of mass m_gamma, the Proca dispersion is

    omega(k)^2 = c^2 k^2 + (m_gamma c^2 / hbar)^2.

A nonzero mass permits a longitudinal polarization. The PDG 2025 benchmark is
m_gamma < 1e-18 eV/c^2 (Ryutov 2007 solar-wind MHD analysis). A 100 MHz
longitudinal vacuum mode would require a mass of order 4e-7 eV/c^2, many orders
of magnitude above that bound.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import EV_J, HBAR_J_S, INK, C, save_figure, save_json

PDG_BOUND_EV = 1e-18


def omega0(m_eV: float) -> float:
    """Angular cutoff frequency for a photon mass in eV/c^2."""
    return m_eV * EV_J / HBAR_J_S


def omega(k: np.ndarray | float, m_eV: float) -> np.ndarray:
    return np.sqrt((C * k) ** 2 + omega0(m_eV) ** 2)


def group_velocity(k: np.ndarray | float, m_eV: float) -> np.ndarray:
    return C**2 * k / omega(k, m_eV)


def phase_velocity(k: np.ndarray | float, m_eV: float) -> np.ndarray:
    return omega(k, m_eV) / k


def longitudinal_fraction(k: np.ndarray | float, m_eV: float) -> np.ndarray:
    w = omega(k, m_eV)
    return (omega0(m_eV) / w) ** 2


def required_mass_for_frequency(frequency_hz: float) -> float:
    """Photon mass in eV/c^2 whose cutoff is the given frequency."""
    return 2 * np.pi * frequency_hz * HBAR_J_S / EV_J


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/proca_dispersion"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    k = np.logspace(-6, 2, 400)
    masses = [0.0, 1e-18, 1e-12, 1e-7]
    result = {
        "pdg_bound_eV": PDG_BOUND_EV,
        "required_mass_100MHz_eV": required_mass_for_frequency(1e8),
        "massless_limit_max_relative_error": float(
            np.max(np.abs(omega(k, 0.0) - C * k) / (C * k))
        ),
        "group_velocity_below_c": bool(
            np.all(group_velocity(k, 1e-18) <= C * (1 + 1e-12))
        ),
        "cutoff_1e-18_eV_rad_s": omega0(1e-18),
        "interpretation": "A longitudinal vacuum mode is a massive-photon or medium effect, not a generic Maxwell mode.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key != "interpretation":
                print(f"{key}: {value}")

    if not args.no_plot:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        for mass in masses:
            ax1.loglog(k, omega(k, mass), label=f"$m_\\gamma={mass:g}$ eV")
        ax1.set_xlabel("$k$ (rad/m)")
        ax1.set_ylabel("$\\omega$ (rad/s)")
        ax1.set_title("Proca dispersion")
        ax1.legend(fontsize=8)
        frequencies = np.logspace(0, 11, 300)
        required = np.array([required_mass_for_frequency(f) for f in frequencies])
        ax2.loglog(frequencies, required, label="required $m_\\gamma$")
        ax2.axhline(PDG_BOUND_EV, color=INK, linestyle="--", label="PDG bound")
        ax2.set_xlabel("frequency (Hz)")
        ax2.set_ylabel("$m_\\gamma$ (eV/$c^2$)")
        ax2.set_title("Mass required for a longitudinal mode")
        ax2.legend(fontsize=8)
        save_figure(fig, args.outdir / "proca_dispersion.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
