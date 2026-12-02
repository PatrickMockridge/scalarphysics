#!/usr/bin/env python3
"""Numerical report for the horizon object and the QLF comparison.

The symbolic chain is in proofs/horizon_thermodynamics.py. This module reports:

- the proton chain: eta_p, S_BH, m_h', gamma, t_p, t_C, beta_H;
- the Hubble chain: eta_H, rho_l/eta_H, rho_crit, M_crit, M_s;
- the fixed normalizations: Bekenstein 1, QLF 4 log 2, PSU 16/pi;
- the QLF sub-Planck radius ratio r_S/r_C = 2 mu^2.

The identities are exact algebra. The proton-radius relation is an empirical
near-hit. The report is not a measurement.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import holofractal_identities as identities
from proofs import horizon_thermodynamics
from sims.common import INK, save_figure, save_json


def build_result() -> dict[str, object]:
    numbers = horizon_thermodynamics.number_table()
    qlf = horizon_thermodynamics.qlf_comparison()
    mu_proton = identities.M_PROTON / identities.M_PLANCK
    crossing_mu = 1.0 / math.sqrt(2.0)
    proton_ratio = 2.0 * mu_proton**2
    crossing_ratio = 2.0 * crossing_mu**2
    checks = {
        "proton_time_is_four_compton": abs(
            numbers["proton"]["t_p_over_4t_C"] - 1.0
        )
        < 1e-12,
        "thermal_period_identity": abs(
            numbers["proton"]["t_p_beta_H_over_64pi2tP2"] - 1.0
        )
        < 1e-12,
        "entropy_ratio_is_16_over_pi": abs(
            numbers["proton"]["eta_over_S_BH"] - 16 / math.pi
        )
        < 1e-12,
        "qlf_ratio_is_4_log2": abs(qlf["qlf_ratio"] - 4 * math.log(2))
        < 1e-15,
        "proton_is_sub_planck": mu_proton**2 < 0.5,
        "proton_radius_ratio_below_one": proton_ratio < 1.0,
    }
    return {
        "constants": {
            "l_planck_m": identities.L_PLANCK,
            "m_planck_kg": identities.M_PLANCK,
            "c_m_s": identities.C_LIGHT,
            "G_si": identities.G_NEWTON,
            "hbar_si": identities.HBAR,
            "k_B_si": identities.K_B,
            "m_proton_kg": identities.M_PROTON,
            "H0_s_inv": identities.H0_SI,
        },
        "proton_chain": numbers["proton"],
        "hubble_chain": numbers["hubble"],
        "qlf_comparison": qlf,
        "sub_planck": {
            "mu_proton": mu_proton,
            "r_S_over_r_C_proton": proton_ratio,
            "crossing_mu": crossing_mu,
            "crossing_ratio": crossing_ratio,
        },
        "checks": checks,
        "scope": (
            "Numerical report for the exact horizon algebra. The "
            "proton-radius relation is an empirical near-hit. The QLF "
            "sub-Planck theorem constrains a literal Schwarzschild-proton "
            "reading; it does not refute the algebra. No measurement."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    qlf = result["qlf_comparison"]
    sub = result["sub_planck"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))

    labels = ["Bekenstein", "QLF", "PSU"]
    values = [
        qlf["bekenstein_ratio"],
        qlf["qlf_ratio"],
        qlf["psu_ratio"],
    ]
    axes[0].bar(labels, np.log10(values), color=INK)
    for index, value in enumerate(values):
        axes[0].text(
            index,
            math.log10(value),
            f"{value:.4f}",
            ha="center",
            va="bottom",
            fontsize=8,
            color=INK,
        )
    axes[0].set_ylabel("log10(normalization)")
    axes[0].set_title("Fixed count-to-entropy normalizations")

    mu = np.logspace(-20, 0, 400)
    ratio = 2.0 * mu**2
    axes[1].loglog(mu, ratio, color=INK, label="r_S/r_C = 2 mu^2")
    axes[1].axhline(1.0, linestyle="--", color=INK, label="crossing")
    axes[1].plot(
        [sub["mu_proton"]],
        [sub["r_S_over_r_C_proton"]],
        "o",
        color=INK,
        markersize=8,
        label="proton",
    )
    axes[1].set_xlabel("mu = m / m_P")
    axes[1].set_ylabel("r_S / r_C")
    axes[1].set_title("QLF sub-Planck radius ratio")
    axes[1].legend(fontsize=8)

    save_figure(fig, outdir / "horizon_thermodynamics.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/horizon_thermodynamics"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        proton = result["proton_chain"]
        print(f"t_p = {proton['t_p_s']:.6e} s")
        print(f"t_C = {proton['t_C_s']:.6e} s")
        print(f"gamma(1/2phi^2) = {proton['gamma_1_over_2phi2']:.6e}")
        print(f"gamma(2/alpha_G) = {proton['gamma_2_over_alpha_g']:.6e}")
        print(f"r_p/r_S = {proton['r_p_over_r_s']:.6e}")
        print(f"eta/S_BH = {proton['eta_over_S_BH']:.9f}")
        print(f"QLF ratios = {result['qlf_comparison']}")
        print(f"checks: {result['checks']}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
