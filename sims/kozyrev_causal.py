#!/usr/bin/env python3
"""Kozyrev causal-mechanics arithmetic and consistency checks.

This module reproduces the numbers in Kozyrev's linear model; it does not
endorse the model. The central relation is the additional force

    Delta F = j (u / c2) |F0|,

with c2 the claimed "course of time" speed. The same numbers are used to show
where the source is internally inconsistent: the 700 km/s fit, the 2200 km/s
secondary-literature value, the 8 mg gyroscope ratio, and the 1/r influence
claim cannot all be true together.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import INK, C, save_figure, save_json

C2_M_S = 700_000.0
C2_UNCERTAINTY_M_S = 50_000.0
GYRO_U_M_S = 25.0
GYRO_MASS_G = 90.0
GYRO_DELTA_MG = 8.0
PENDULUM_LENGTH_M = 2.0
PENDULUM_DEFLECTION_M = 0.07e-3
C2_UNIT_KM_S = 350.0
ALPHA_KOZYREV = 2.0
ALPHA_EM = 1.0 / 137.035999084
AU_M = 1.495978707e11
LY_M = 9.4607304725808e15


def weight_ratio(u: float = GYRO_U_M_S, c2: float = C2_M_S) -> float:
    """Kozyrev's Delta F / F for rotation speed u."""
    return u / c2


def delay_seconds(distance_m: float, c2: float = C2_M_S) -> float:
    return distance_m / c2


def c2_from_alpha(alpha: float = ALPHA_KOZYREV, unit_km_s: float = C2_UNIT_KM_S) -> float:
    """Kozyrev eq. (7): c2 = alpha * (e^2/h), with 350 km/s as the unit."""
    return alpha * unit_km_s


def c2_alpha_ratio(alpha: float = ALPHA_KOZYREV) -> float:
    """c2/c for c2 = alpha * e^2/h, in Gaussian units."""
    return alpha * ALPHA_EM / (2 * np.pi)


def gyro_delta_m_over_m(delta_mg: float = GYRO_DELTA_MG, mass_g: float = GYRO_MASS_G) -> float:
    return (delta_mg * 1e-3) / mass_g


def relaxation_fit() -> dict[str, float]:
    samples = {"lead": (11.0, 14.0), "aluminium": (2.7, 28.0), "wood": (0.5, 70.0)}
    products = {name: tau * np.sqrt(rho) for name, (rho, tau) in samples.items()}
    mean = float(np.mean(list(products.values())))
    return {
        "lead": products["lead"],
        "aluminium": products["aluminium"],
        "wood": products["wood"],
        "mean": mean,
        "max_relative_deviation": max(abs(value - mean) / mean for value in products.values()),
    }


def frame_dragging() -> dict[str, float]:
    """Order-of-magnitude Lense-Thirring comparison at the Earth's surface."""
    # Omega_LT ~ G J / (c^2 r^3); Earth's angular momentum J ~ 5.86e33 kg m^2/s,
    # G = 6.674e-11, c^2 = 8.988e16, r = 6.371e6 m.
    G = 6.67430e-11
    J = 5.86e33
    r = 6.371e6
    omega_lt = G * J / (C**2 * r**3)
    # a ~ Omega_LT * u for a laboratory rotor at u = 25 m/s.
    a = omega_lt * GYRO_U_M_S
    equivalent_dm_over_m = a / 9.80665
    return {
        "omega_lt_rad_s": omega_lt,
        "acceleration_m_s2": a,
        "equivalent_dm_over_m": equivalent_dm_over_m,
        "claimed_dm_over_m": 1e-5,
        "ratio_claimed_to_gr": 1e-5 / equivalent_dm_over_m,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/kozyrev_causal"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    result = {
        "c2_m_s": C2_M_S,
        "c2_uncertainty_m_s": C2_UNCERTAINTY_M_S,
        "gyro_u_m_s": GYRO_U_M_S,
        "weight_ratio_25_700000": weight_ratio(),
        "pendulum_ratio": PENDULUM_DEFLECTION_M / PENDULUM_LENGTH_M,
        "gyro_delta_m_over_m": gyro_delta_m_over_m(),
        "c2_alpha_2_km_s": c2_from_alpha(2.0),
        "c2_alpha_em_km_s": c2_from_alpha(ALPHA_EM),
        "c2_over_c": c2_alpha_ratio(2.0),
        "alpha_em_over_pi": ALPHA_EM / np.pi,
        "delay_1m_s": delay_seconds(1.0),
        "delay_10m_s": delay_seconds(10.0),
        "delay_1au_s": delay_seconds(AU_M),
        "delay_sirius_years": delay_seconds(8.6 * LY_M) / (365.25 * 24 * 3600),
        "relaxation": relaxation_fit(),
        "frame_dragging": frame_dragging(),
        "interpretation": (
            "A finite c2 gives a positive delay and a 1/r2 radial flux; the "
            "instantaneous 1/r claims require a different, non-conserved model. "
            "The arithmetic does not validate the experiments."
        ),
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key != "interpretation":
                print(f"{key}: {value}")

    if not args.no_plot:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        c2_values = np.linspace(1e5, 2e6, 300)
        ax1.plot(c2_values, GYRO_U_M_S / c2_values, label="u/c2 at u = 25 m/s")
        ax1.axvline(C2_M_S, color=INK, linestyle="--", label="claimed 700 km/s")
        ax1.set_xlabel("c2 (m/s)")
        ax1.set_ylabel("Delta F / F")
        ax1.set_title("Kozyrev force ratio")
        ax1.legend(fontsize=8)
        distances = np.logspace(-1, 17, 300)
        ax2.loglog(distances, distances / C2_M_S, label="delay at 700 km/s")
        ax2.set_xlabel("distance (m)")
        ax2.set_ylabel("delay (s)")
        ax2.set_title("Finite-c2 delay")
        ax2.legend(fontsize=8)
        save_figure(fig, args.outdir / "kozyrev_causal.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
