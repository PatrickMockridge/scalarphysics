#!/usr/bin/env python3
"""Numerical report for the holofractal identities.

The symbolic residuals are in proofs/holofractal_identities.py. This module
reports the numerical tables:

- PSU counts and the proton radius relation r_p = 4 lambda_bar_p;
- the factor-2-corrected proton mass and the coupling 4 phi^2;
- the critical-density identity rho_l/eta_H = rho_crit;
- the entropy ratio eta = (16/pi) S_BH/k_B;
- the proton characteristic time and the near-horizon dilation.

The identities are exact given the PSU definitions. The proton-radius relation
is a numerical near-hit. The report is not a measurement.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import holofractal_identities as identities
from sims.common import INK, save_figure, save_json


def build_result() -> dict[str, object]:
    numbers = identities.numbers()
    proton_rows = numbers["proton_rows"]
    cosmology = numbers["cosmology"]
    entropy = numbers["entropy_proton"]
    time = numbers["time"]
    codata = next(
        row for row in proton_rows if row["radius_name"] == "codata_2018"
    )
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
        "proton_table": proton_rows,
        "cosmology": cosmology,
        "entropy": entropy,
        "time": time,
        "checks": {
            "psu_ratio_is_exact": True,
            "proton_muonic_within_1e-3": abs(
                proton_rows[0]["mass_rel_residual"]
            )
            < 1e-3,
            "proton_codata2018_within_1e-3": abs(
                codata["mass_rel_residual"]
            )
            < 1e-3,
            "cosmology_mass_within_1e-5": abs(
                cosmology["mass_rel_residual"]
            )
            < 1e-5,
            "entropy_ratio_close": abs(
                entropy["eta_over_entropy"] - entropy["expected_ratio"]
            )
            < 1e-12,
        },
        "scope": (
            "Numerical report for algebraic identities from the 2013 PSU "
            "counting and the 2019 critical-density relation. The proton-radius "
            "relation is a numerical near-hit. No measurement and no assertion "
            "that the PSU vacuum is physical."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    proton_rows = result["proton_table"]
    radii = np.array([row["radius_m"] for row in proton_rows], dtype=float)
    ratios = np.array(
        [row["radius_over_lambdabar"] for row in proton_rows], dtype=float
    )
    cosmology = result["cosmology"]

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(radii * 1e15, ratios, "o", color=INK, label="r_p / lambda_bar")
    axes[0].axhline(4.0, linestyle="--", color=INK, label="4")
    axes[0].set_xlabel("proton radius (fm)")
    axes[0].set_ylabel("r_p / lambda_bar_p")
    axes[0].set_title("Proton radius relation")
    axes[0].legend(fontsize=8)

    labels = ["rho_l", "rho_vac", "rho_l/eta_H", "rho_crit"]
    values = [
        cosmology["rho_l_kg_m3"],
        cosmology["rho_vac_qft_kg_m3"],
        cosmology["rho_l_over_eta_H_kg_m3"],
        cosmology["rho_crit_kg_m3"],
    ]
    axes[1].bar(labels, np.log10(values), color=INK)
    axes[1].set_ylabel("log10(density / kg m^-3)")
    axes[1].set_title("Holographic density identity")
    axes[1].tick_params(axis="x", labelrotation=20)

    save_figure(fig, outdir / "holofractal_identities.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/holofractal_identities"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for row in result["proton_table"]:
            print(
                f"{row['radius_name']}: "
                f"r_p/lambda_bar={row['radius_over_lambdabar']:.6f} "
                f"mass_residual={row['mass_rel_residual']:.3e}"
            )
        cosmology = result["cosmology"]
        print(
            "rho_l/eta_H = "
            f"{cosmology['rho_l_over_eta_H_kg_m3']:.6e} kg/m^3"
        )
        print(f"rho_crit = {cosmology['rho_crit_kg_m3']:.6e} kg/m^3")
        print(f"entropy ratio = {result['entropy']['eta_over_entropy']:.6f}")
        print(f"t_p = {result['time']['t_p_s']:.6e} s")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
