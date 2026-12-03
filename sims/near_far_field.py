#!/usr/bin/env python3
"""Hertzian dipole: separate near-field and radiation terms.

Phasor convention exp(-i omega t). In units 4 pi eps0 = 1, with a z-directed
electric dipole moment p0:

    E_r     = 2 A cos(theta) (1/r^3 - i k/r^2) e^{ikr}
    E_theta =   A sin(theta) (1/r^3 - i k/r^2 - k^2/r) e^{ikr}
    B_phi   = - A k^2/c sin(theta) (1/r + i/(k r^2)) e^{ikr}

Only E_theta and B_phi carry 1/r radiation. E_r carries 1/r^3 and 1/r^2 terms;
its time-averaged product with B_phi integrates to zero over the sphere. The
radiated power is the Larmor result.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import EPS0, MU0, C, save_figure, save_json


def dipole_fields(
    r: np.ndarray | float, theta: np.ndarray | float, p0: float, k: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    A = p0 / (4 * np.pi * EPS0)
    phase = np.exp(1j * k * r)
    E_r = 2 * A * np.cos(theta) * (1 / r**3 - 1j * k / r**2) * phase
    E_theta = A * np.sin(theta) * (1 / r**3 - 1j * k / r**2 - k**2 / r) * phase
    B_phi = -A * k**2 / C * np.sin(theta) * (1 / r + 1j / (k * r**2)) * phase
    return E_r, E_theta, B_phi


def larmor_power(p0: float, omega: float) -> float:
    return MU0 * p0**2 * omega**4 / (12 * np.pi * C)


def radiated_power(p0: float, k: float, r: float, n_theta: int = 2001) -> float:
    theta = np.linspace(0.0, np.pi, n_theta)
    _, e_theta, b_phi = dipole_fields(r, theta, p0, k)
    flux = 0.5 / MU0 * np.real(e_theta * np.conj(b_phi)) * r**2
    integral = np.trapezoid(flux * np.sin(theta), theta)
    return float(2 * np.pi * integral)


def reactive_radial_flux(p0: float, k: float, r: float, n_theta: int = 2001) -> float:
    theta = np.linspace(0.0, np.pi, n_theta)
    e_r, _, b_phi = dipole_fields(r, theta, p0, k)
    flux = 0.5 / MU0 * np.real(e_r * np.conj(b_phi)) * r**2
    integral = np.trapezoid(flux * np.sin(theta), theta)
    return float(2 * np.pi * integral)


def local_slope(
    component: str, r: float, k: float, p0: float = 1.0, theta: float = np.pi / 2
) -> float:
    delta = 1.01
    r_hi, r_lo = r * delta, r / delta
    hi = dipole_fields(r_hi, theta, p0, k)[_component_index(component)]
    lo = dipole_fields(r_lo, theta, p0, k)[_component_index(component)]
    return float((np.log(abs(hi)) - np.log(abs(lo))) / (np.log(r_hi) - np.log(r_lo)))


def _component_index(component: str) -> int:
    return {"E_r": 0, "E_theta": 1, "B_phi": 2}[component]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/near_far_field"))
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument("--frequency", type=float, default=1e8)
    args = parser.parse_args()

    omega = 2 * np.pi * args.frequency
    k = omega / C
    p0 = 1.0
    r = 5.0 / k
    power = radiated_power(p0, k, r)
    larmor = larmor_power(p0, omega)
    reactive = reactive_radial_flux(p0, k, r)
    slopes = {
        "near_E_r": local_slope("E_r", 0.05 / k, k),
        "near_E_theta": local_slope("E_theta", 0.05 / k, k),
        "near_B_phi": local_slope("B_phi", 0.05 / k, k),
        "far_E_theta": local_slope("E_theta", 50.0 / k, k),
        "far_B_phi": local_slope("B_phi", 50.0 / k, k),
    }
    result = {
        "frequency_hz": args.frequency,
        "radiated_power": power,
        "larmor_power": larmor,
        "power_ratio": power / larmor,
        "reactive_radial_flux": reactive,
        "reactive_flux_relative": reactive / max(power, 1e-300),
        "local_slopes": slopes,
        "interpretation": "Only the transverse 1/r terms radiate; the radial near field is reactive.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key != "interpretation":
                print(f"{key}: {value}")

    if not args.no_plot:
        radii = np.logspace(np.log10(0.02 / k), np.log10(100 / k), 500)
        theta = np.pi / 2
        e_r, e_theta, b_phi = dipole_fields(radii, theta, p0, k)
        fig, ax = plt.subplots()
        ax.loglog(radii * k, np.abs(e_r), label=r"$|E_r|$")
        ax.loglog(radii * k, np.abs(e_theta), label=r"$|E_\theta|$")
        ax.loglog(radii * k, np.abs(b_phi), label=r"$|B_\phi|$")
        ax.set_xlabel("$k r$")
        ax.set_ylabel("field magnitude (arb.)")
        ax.set_title("Dipole near field and radiation")
        ax.legend()
        save_figure(fig, args.outdir / "near_far_field.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
