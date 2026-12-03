#!/usr/bin/env python3
"""Numerical report for the scalar cavity response.

The symbolic certificate is in proofs/helmholtz_response.py. This module
reports:

- the exact-to-lumped convergence of the duct-cavity response;
- the massive-scalar shift and its suppression;
- the passive two-mode efficiency and the passive fraction;
- the KMS detailed-balance ratio for a truncated oscillator;
- the pole-type classification of the scalar objects.

The report is a model calculation, not a measurement.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import coupled_modes, helmholtz_response
from sims.common import INK, save_figure, save_json
from sims.helmholtz_scalar import massive_row, massless_row

ALPHA_VALUES = (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2)
BETA_VALUES = (0.0, 0.5, 1.0, 2.0, 5.0, 10.0)
KAPPA_VALUES = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0)
BETA_OMEGA_VALUES = (0.1, 0.5, 1.0, 2.0, 5.0)
OSCILLATOR_LEVELS = 6


def kms_rows() -> list[dict[str, float]]:
    rows = []
    for beta_omega in BETA_OMEGA_VALUES:
        weights = [
            math.exp(-beta_omega * level) for level in range(OSCILLATOR_LEVELS)
        ]
        partition = sum(weights)
        populations = [weight / partition for weight in weights]
        adjacent_ratios = [
            populations[level] / populations[level + 1]
            for level in range(OSCILLATOR_LEVELS - 1)
        ]
        exact = math.exp(beta_omega)
        rows.append(
            {
                "beta_omega": beta_omega,
                "exact_ratio": exact,
                "p0_over_p1": adjacent_ratios[0],
                "max_ratio_error": max(
                    abs(ratio - exact) for ratio in adjacent_ratios
                ),
            }
        )
    return rows


def passive_rows() -> list[dict[str, float]]:
    rows = []
    for kappa in KAPPA_VALUES:
        eta = float(coupled_modes.transfer_efficiency(kappa))
        complement = (kappa**2 - 1.0) ** 2 / (1.0 + kappa**2) ** 2
        rows.append(
            {
                "kappa": kappa,
                "efficiency": eta,
                "one_minus_efficiency": 1.0 - eta,
                "complement": complement,
                "factorization_residual": 1.0 - eta - complement,
                "passive_fraction": 1.0 / (1.0 + kappa),
            }
        )
    return rows


def build_result() -> dict[str, object]:
    massless = [massless_row(alpha) for alpha in ALPHA_VALUES]
    massive = [massive_row(1e-2, beta) for beta in BETA_VALUES]
    passive = passive_rows()
    kms = kms_rows()
    poles = helmholtz_response.classification_poles()["classification"]
    checks = {
        "massless_errors_negative": all(
            row["error_over_alpha"] < 0 for row in massless
        ),
        "massive_correction_matches": all(
            abs(row["relative_error"] - row["predicted_correction"]) < 1e-5
            for row in massive
        ),
        "mass_suppresses_correction": abs(massive[0]["relative_error"])
        > abs(massive[-1]["relative_error"]),
        "passive_bound": all(
            0.0 <= row["efficiency"] <= 1.0 for row in passive
        ),
        "passive_factorization": all(
            abs(row["factorization_residual"]) < 1e-15 for row in passive
        ),
        "kms_ratio": all(row["max_ratio_error"] < 1e-12 for row in kms),
        "pole_rows": len(poles) == 5,
    }
    return {
        "condition": "x*tan(x)=alpha; x=kappa*L; kappa^2=omega^2/c^2-mu^2",
        "lumped_frequency_squared": "c^2*mu^2 + c^2*S/(L*V)",
        "massless_table": massless,
        "massive_table": massive,
        "passive_table": passive,
        "kms_table": kms,
        "classification": poles,
        "checks": checks,
        "scope": (
            "Model calculation for the duct-cavity response. The exact "
            "condition is one-dimensional with a Neumann cavity, a Dirichlet "
            "aperture, and a lumped compliance; no end correction, radiation, "
            "or viscothermal loss. The passive bound is scoped to a passive "
            "two-mode model; the KMS ratio is a linear Gaussian Gibbs identity. "
            "No measurement and no horizon KMS theorem."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    massless = result["massless_table"]
    alphas = np.array([row["alpha"] for row in massless], dtype=float)
    errors = np.array([row["relative_error"] for row in massless], dtype=float)
    massive = result["massive_table"]
    betas = np.array([row["beta"] for row in massive], dtype=float)
    massive_errors = np.array(
        [row["relative_error"] for row in massive], dtype=float
    )
    predicted = np.array(
        [row["predicted_correction"] for row in massive], dtype=float
    )
    passive = result["passive_table"]
    kappa = np.array([row["kappa"] for row in passive], dtype=float)
    eta = np.array([row["efficiency"] for row in passive], dtype=float)
    kms = result["kms_table"]
    beta_omega = np.array([row["beta_omega"] for row in kms], dtype=float)
    exact_ratio = np.array([row["exact_ratio"] for row in kms], dtype=float)

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    axes[0, 0].loglog(
        alphas, np.abs(errors), "o-", color=INK, label="|exact/lumped - 1|"
    )
    axes[0, 0].loglog(alphas, alphas / 6.0, "--", color=INK, label="alpha/6")
    axes[0, 0].set_xlabel("alpha = S L / V")
    axes[0, 0].set_ylabel("relative frequency error")
    axes[0, 0].set_title("Exact-to-lumped convergence")
    axes[0, 0].legend(fontsize=8)

    axes[0, 1].semilogy(
        betas,
        np.abs(massive_errors),
        "o-",
        color=INK,
        label="|exact/lumped - 1|",
    )
    axes[0, 1].semilogy(
        betas, np.abs(predicted), "--", color=INK, label="predicted"
    )
    axes[0, 1].set_xlabel("beta = mu L")
    axes[0, 1].set_ylabel("relative frequency error")
    axes[0, 1].set_title("Massive-scalar suppression")
    axes[0, 1].legend(fontsize=8)

    dense = np.linspace(0.01, 4.0, 400)
    dense_eta = 4.0 * dense**2 / (1.0 + dense**2) ** 2
    axes[1, 0].plot(dense, dense_eta, color=INK, label="eta(kappa)")
    axes[1, 0].plot(
        dense,
        1.0 / (1.0 + dense),
        linestyle="--",
        color=INK,
        label="1/(1+kappa)",
    )
    axes[1, 0].plot(kappa, eta, "o", color=INK)
    axes[1, 0].axhline(1.0, linestyle=":", color=INK, label="bound 1")
    axes[1, 0].set_xlabel("normalized coupling kappa")
    axes[1, 0].set_ylabel("efficiency or passive fraction")
    axes[1, 0].set_title("Passive two-mode bound")
    axes[1, 0].set_ylim(0.0, 1.05)
    axes[1, 0].legend(fontsize=8)

    axes[1, 1].semilogy(
        beta_omega,
        exact_ratio,
        "o-",
        color=INK,
        label="truncated oscillator ratio",
    )
    axes[1, 1].semilogy(
        beta_omega,
        np.exp(beta_omega),
        "--",
        color=INK,
        label="exp(beta omega)",
    )
    axes[1, 1].set_xlabel("beta omega")
    axes[1, 1].set_ylabel("S(omega) / S(-omega)")
    axes[1, 1].set_title("KMS detailed balance")
    axes[1, 1].legend(fontsize=8)

    save_figure(fig, outdir / "helmholtz_response.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/helmholtz_response"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for row in result["massless_table"]:
            print(
                f"alpha={row['alpha']:.3g} "
                f"exact={row['exact_x']:.6f} "
                f"error={row['relative_error']:.3e}"
            )
        for row in result["kms_table"]:
            print(
                f"beta*omega={row['beta_omega']:.3g} "
                f"ratio={row['p0_over_p1']:.9f} "
                f"exact={row['exact_ratio']:.9f}"
            )
        print(f"checks: {result['checks']}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
