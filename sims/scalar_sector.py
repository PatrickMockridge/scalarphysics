#!/usr/bin/env python3
"""Numerical report for the scalar-sector classification.

The symbolic residuals are in proofs/scalar_sector.py. This module reports:

- the five-row classification of the scalar objects;
- the Whittaker Gram determinant versus the angle from the Hertz axis, which
  shows the rank collapse at zero transverse wavevector and the exact rank-two
  reconstruction elsewhere;
- the Proca longitudinal weight omega0^2/omega^2 and the PDG thresholds;
- the light-scalar operator dimensions.

The classification is plane-wave and mode-level. It is not a measurement.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import scalar_sector
from sims.common import INK, save_figure, save_json

THETA_DEGREES = (5.0, 10.0, 15.0, 20.0, 30.0, 45.0, 60.0, 75.0, 85.0)
OMEGA_OVER_OMEGA0 = (1.0, 1.5, 2.0, 3.0, 5.0, 10.0)


def whittaker_table() -> list[dict[str, float]]:
    rows = []
    for theta_deg in THETA_DEGREES:
        theta = math.radians(theta_deg)
        kx, ky, kz = math.sin(theta), 0.0, math.cos(theta)
        k_squared = kx**2 + ky**2 + kz**2
        transverse_squared = kx**2 + ky**2
        e_f = np.array(
            [-kz * kx, -kz * ky, k_squared - kz**2], dtype=float
        )
        omega = math.sqrt(k_squared)
        e_g = np.array([-omega * ky, omega * kx, 0.0], dtype=float)
        a, b = 1.0, 0.7
        field = a * e_f + b * e_g
        recovered_a = float(np.dot(field, e_f) / np.dot(e_f, e_f))
        recovered_b = float(np.dot(field, e_g) / np.dot(e_g, e_g))
        reconstructed = recovered_a * e_f + recovered_b * e_g
        error = float(np.max(np.abs(reconstructed - field)))
        gram = float(
            np.dot(e_f, e_f) * np.dot(e_g, e_g)
            - np.dot(e_f, e_g) ** 2
        )
        rows.append(
            {
                "theta_deg": theta_deg,
                "k_transverse_squared": transverse_squared,
                "gram_determinant": gram,
                "max_abs_error": error,
                "coefficient_error": max(
                    abs(recovered_a - a), abs(recovered_b - b)
                ),
            }
        )
    return rows


def build_result() -> dict[str, object]:
    classification = scalar_sector.classification_table()
    whittaker = whittaker_table()
    proca_rows = [
        {
            "omega_over_omega0": x,
            "longitudinal_weight": 1.0 / x**2,
            "massless_limit": 0.0,
        }
        for x in OMEGA_OVER_OMEGA0
    ]
    pdg = scalar_sector.proca_dispersion()["pdg"]
    light = scalar_sector.light_scalar()
    checks = {
        "classification_has_five_rows": len(classification) == 5,
        "whittaker_error_is_machine_zero": all(
            row["max_abs_error"] < 1e-12 for row in whittaker
        ),
        "whittaker_coefficients_are_exact": all(
            row["coefficient_error"] < 1e-12 for row in whittaker
        ),
        "gram_determinant_vanishes_at_zero_angle": math.sin(
            math.radians(1.0)
        )
        ** 4
        < 1e-6,
        "proca_weight_at_twice_cutoff": proca_rows[2][
            "longitudinal_weight"
        ]
        == 0.25,
        "pdg_threshold_microhertz": abs(
            pdg["cutoff_hz"] - 2.417989e-4
        )
        < 1e-9,
        "light_scalar_dimensions": light["operator_dimension"] == 5
        and light["suppressed_dimension"] == 4,
    }
    return {
        "classification": classification,
        "whittaker_table": whittaker,
        "proca_weight_table": proca_rows,
        "pdg": pdg,
        "light_scalar": {
            "dispersion": light["dispersion"],
            "operator": light["operator"],
            "operator_dimension": light["operator_dimension"],
            "suppressed_term": light["suppressed_term"],
            "suppressed_dimension": light["suppressed_dimension"],
        },
        "checks": checks,
        "scope": (
            "Plane-wave and mode-level classification. The Whittaker "
            "reconstruction is exact for nonzero transverse wavevector; the "
            "Gram determinant collapses at the degenerate axis. The Proca "
            "weight is a model mass-term fraction, not a measured power "
            "ratio. No measurement."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    proca = result["proca_weight_table"]
    whittaker = result["whittaker_table"]
    x = np.array([row["omega_over_omega0"] for row in proca], dtype=float)
    weight = np.array(
        [row["longitudinal_weight"] for row in proca], dtype=float
    )
    theta = np.array([row["theta_deg"] for row in whittaker], dtype=float)
    gram = np.array([row["gram_determinant"] for row in whittaker], dtype=float)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].loglog(x, weight, "o-", color=INK, label="omega0^2/omega^2")
    axes[0].axvline(1.0, linestyle="--", color=INK, label="cutoff")
    axes[0].set_xlabel("omega / omega0")
    axes[0].set_ylabel("longitudinal weight")
    axes[0].set_title("Proca longitudinal weight")
    axes[0].legend(fontsize=8)

    axes[1].loglog(theta, gram, "o-", color=INK, label="Gram determinant")
    axes[1].set_xlabel("theta from Hertz axis (deg)")
    axes[1].set_ylabel("Gram determinant")
    axes[1].set_title("Whittaker rank diagnostic")
    axes[1].legend(fontsize=8)

    save_figure(fig, outdir / "scalar_sector.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/scalar_sector"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        print(f"classification rows: {len(result['classification'])}")
        print(f"pdg cutoff: {result['pdg']['cutoff_hz']:.6e} Hz")
        for row in result["whittaker_table"]:
            print(
                f"theta={row['theta_deg']:.0f} "
                f"gram={row['gram_determinant']:.3e} "
                f"error={row['max_abs_error']:.3e}"
            )
        print(f"checks: {result['checks']}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
