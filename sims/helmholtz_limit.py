#!/usr/bin/env python3
"""Numerical convergence of the Helmholtz lumped limit.

The exact first-mode condition for the one-dimensional duct-cavity model is

    x tan(x) = alpha,    x = k L,    alpha = S L / V,

and the lumped condition is x^2 = alpha. The symbolic certificate in
proofs/helmholtz_limit.py proves

    x / sqrt(alpha) = 1 - alpha/6 + O(alpha^2).

This module solves the exact condition numerically and reports the error table
and the observed convergence order. It is pure acoustics; it does not model a
scalar field, end corrections, radiation, or losses.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

from sims.common import INK, save_figure, save_json

ALPHA_VALUES = (
    1e-4,
    3e-4,
    1e-3,
    3e-3,
    1e-2,
    3e-2,
    0.1,
    0.3,
    0.6,
    1.0,
    1.5,
    2.0,
)


def exact_root(alpha: float) -> float:
    """Solve x tan(x) = alpha on the first branch 0 < x < pi/2."""
    if alpha < 0:
        raise ValueError("alpha must be nonnegative")
    if alpha == 0:
        return 0.0
    upper = math.pi / 2 - 1e-12
    return float(brentq(lambda x: x * math.tan(x) - alpha, 1e-15, upper))


def lumped_root(alpha: float) -> float:
    if alpha < 0:
        raise ValueError("alpha must be nonnegative")
    return math.sqrt(alpha)


def relative_error(alpha: float) -> float:
    exact = exact_root(alpha)
    lumped = lumped_root(alpha)
    if lumped == 0:
        return 0.0
    return exact / lumped - 1.0


def error_table(alphas: tuple[float, ...] = ALPHA_VALUES) -> list[dict[str, float]]:
    rows = []
    for alpha in alphas:
        exact = exact_root(alpha)
        lumped = lumped_root(alpha)
        error = relative_error(alpha)
        rows.append(
            {
                "alpha": float(alpha),
                "exact_x": float(exact),
                "lumped_x": float(lumped),
                "relative_error": float(error),
                "error_over_alpha": float(error / alpha) if alpha else 0.0,
            }
        )
    return rows


def fit_slope(xs: list[float], ys: list[float]) -> float:
    x = np.asarray(xs, dtype=float)
    y = np.asarray(ys, dtype=float)
    mask = (x > 0) & (np.abs(y) > 0)
    if np.count_nonzero(mask) < 2:
        raise ValueError("need at least two positive points")
    return float(np.polyfit(np.log(x[mask]), np.log(np.abs(y[mask])), 1)[0])


def geometry_example(
    *,
    volume_m3: float = 0.002,
    neck_length_m: float = 0.05,
    neck_radius_m: float = 0.015,
    c_m_s: float = 343.0,
) -> dict[str, float]:
    area = math.pi * neck_radius_m**2
    alpha = area * neck_length_m / volume_m3
    x_exact = exact_root(alpha)
    x_lumped = lumped_root(alpha)
    return {
        "volume_m3": volume_m3,
        "neck_length_m": neck_length_m,
        "neck_radius_m": neck_radius_m,
        "area_m2": area,
        "alpha": alpha,
        "exact_x": x_exact,
        "lumped_x": x_lumped,
        "exact_frequency_hz": c_m_s * x_exact / (2 * math.pi * neck_length_m),
        "lumped_frequency_hz": c_m_s * x_lumped / (2 * math.pi * neck_length_m),
        "relative_error": x_exact / x_lumped - 1.0,
    }


def build_result() -> dict[str, object]:
    table = error_table()
    asymptotic = table[:6]
    alphas = [row["alpha"] for row in asymptotic]
    errors = [row["relative_error"] for row in asymptotic]
    exact_xs = [row["exact_x"] for row in asymptotic]
    return {
        "condition": "x*tan(x) = alpha; x = k*L; alpha = S*L/V",
        "lumped": "x^2 = alpha; omega0 = c*sqrt(S/(L*V))",
        "table": table,
        "asymptotic_fit_range": "alpha <= 0.03",
        "error_vs_alpha_slope": fit_slope(alphas, errors),
        "error_vs_x_slope": fit_slope(exact_xs, errors),
        "asymptotic_error_over_alpha": float(errors[0] / alphas[0]),
        "leading_coefficient_expected": -1.0 / 6.0,
        "geometry_example": geometry_example(),
        "scope": (
            "One-dimensional duct-cavity boundary-value problem with a Neumann "
            "cavity and a Dirichlet aperture; no end correction, radiation, or "
            "viscothermal losses. The condition is field-agnostic; the acoustic "
            "pressure is one realization. No measurement."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    table = result["table"]
    alphas = np.array([row["alpha"] for row in table], dtype=float)
    errors = np.array([row["relative_error"] for row in table], dtype=float)
    fig, ax = plt.subplots(figsize=(6.4, 4.8))
    ax.loglog(alphas, np.abs(errors), "o-", color=INK, label="|exact/lumped - 1|")
    ax.loglog(alphas, alphas / 6.0, "--", color=INK, label="alpha/6")
    ax.set_xlabel("alpha = S L / V")
    ax.set_ylabel("relative frequency error")
    ax.set_title("Helmholtz lumped-limit convergence")
    ax.legend(fontsize=8)
    save_figure(fig, outdir / "helmholtz_limit.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/helmholtz_limit"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        print(f"error_vs_alpha_slope: {result['error_vs_alpha_slope']}")
        print(f"error_vs_x_slope: {result['error_vs_x_slope']}")
        print(
            "asymptotic_error_over_alpha: "
            f"{result['asymptotic_error_over_alpha']}"
        )
        for row in result["table"]:
            print(
                f"alpha={row['alpha']:.3g} "
                f"exact={row['exact_x']:.6f} "
                f"lumped={row['lumped_x']:.6f} "
                f"error={row['relative_error']:.3e}"
            )
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
