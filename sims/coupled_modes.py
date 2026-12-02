#!/usr/bin/env python3
"""Numerical report for the passive two-mode transfer bound.

The symbolic certificate is in proofs/coupled_modes.py. This module reports
the efficiency eta(kappa) = 4 kappa^2/(1+kappa^2)^2, its complement, and the
sample values used by the Tesla and convergence pages.

The bound is a two-port passive linear model. It is not a measurement and does
not exclude a third port, active gain, or a non-Maxwell field equation.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import coupled_modes
from sims.common import INK, save_figure, save_json

KAPPA_VALUES = (0.0, 0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0)


def efficiency(kappa: float) -> float:
    return 4.0 * kappa**2 / (1.0 + kappa**2) ** 2


def build_result() -> dict[str, object]:
    rows = []
    passive_rows = []
    for kappa in KAPPA_VALUES:
        eta = efficiency(kappa)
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
        passive_rows.append(
            {
                "kappa": kappa,
                "passive_fraction": 1.0 / (1.0 + kappa),
            }
        )
    certificate = coupled_modes.certificate()
    checks = {
        "bounded": all(0.0 <= row["efficiency"] <= 1.0 for row in rows),
        "maximum_at_one": efficiency(1.0) == 1.0,
        "zero_at_zero": efficiency(0.0) == 0.0,
        "symmetric": all(
            abs(efficiency(kappa) - efficiency(1.0 / kappa)) < 1e-15
            for kappa in KAPPA_VALUES
            if kappa > 0.0
        ),
        "factorization_is_zero": all(
            abs(row["factorization_residual"]) < 1e-15 for row in rows
        ),
        "symbolic_certificate": certificate["ok"],
    }
    return {
        "efficiency_table": rows,
        "passive_fraction_table": passive_rows,
        "formula": "eta(kappa) = 4 kappa^2/(1+kappa^2)^2",
        "complement": "1 - eta = (kappa^2-1)^2/(1+kappa^2)^2",
        "lean_anchor": certificate["lean_anchor"],
        "checks": checks,
        "scope": (
            "Two-port passive linear model. The efficiency is bounded by one "
            "and peaks at critical coupling. It does not exclude a third "
            "port, active gain, or a non-Maxwell field equation. No "
            "measurement and no scalar-channel claim."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    rows = result["efficiency_table"]
    kappa = np.array([row["kappa"] for row in rows], dtype=float)
    eta = np.array([row["efficiency"] for row in rows], dtype=float)
    dense = np.linspace(0.01, 4.0, 400)
    dense_eta = 4.0 * dense**2 / (1.0 + dense**2) ** 2

    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.plot(dense, dense_eta, color=INK, label="4 kappa^2/(1+kappa^2)^2")
    ax.plot(
        dense,
        1.0 / (1.0 + dense),
        linestyle="--",
        color=INK,
        label="1/(1+kappa)",
    )
    ax.plot(kappa, eta, "o", color=INK)
    ax.axhline(1.0, linestyle=":", color=INK, label="bound 1")
    ax.plot([1.0], [1.0], "o", color=INK, markersize=8)
    ax.set_xlabel("normalized coupling kappa")
    ax.set_ylabel("efficiency or passive fraction")
    ax.set_title("Two-mode transfer bound")
    ax.set_ylim(0.0, 1.05)
    ax.legend(fontsize=8)
    save_figure(fig, outdir / "coupled_modes.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/coupled_modes"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for row in result["efficiency_table"]:
            print(
                f"kappa={row['kappa']:.2f} "
                f"eta={row['efficiency']:.6f} "
                f"one_minus={row['one_minus_efficiency']:.6f}"
            )
        print(f"checks: {result['checks']}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
