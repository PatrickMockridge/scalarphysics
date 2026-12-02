#!/usr/bin/env python3
"""Numerical certificate for the scalar and massive-scalar Helmholtz model.

The exact condition is x tan(x) = alpha with x = kappa L and
kappa^2 = omega^2/c^2 - mu^2. The massless case has kappa = k. The lumped
frequency is

    omega0^2 = c^2 mu^2 + c^2 S/(L V),

and the relative correction is

    omega/omega0 - 1 = -(alpha/6) alpha/(mu^2 L^2 + alpha) + O(alpha^2).

The model is the field-agnostic duct-cavity boundary-value problem: Neumann
cavity walls, a Dirichlet aperture, and a lumped compliance
C = V/(rho c^2). The acoustic pressure is one realization; an independent
scalar field is another. A conducting cavity with Dirichlet walls is a
different problem and is not modelled here.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq

from sims.common import INK, save_figure, save_json

ALPHA_VALUES = (1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2)
BETA_VALUES = (0.0, 0.5, 1.0, 2.0, 5.0, 10.0)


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


def massless_row(alpha: float) -> dict[str, float]:
    exact = exact_root(alpha)
    lumped = lumped_root(alpha)
    error = exact / lumped - 1.0
    return {
        "alpha": float(alpha),
        "exact_x": float(exact),
        "lumped_x": float(lumped),
        "relative_error": float(error),
        "error_over_alpha": float(error / alpha) if alpha else 0.0,
    }


def massive_row(
    alpha: float,
    beta: float,
    *,
    c_m_s: float = 343.0,
    neck_length_m: float = 0.05,
) -> dict[str, float]:
    x = exact_root(alpha)
    kappa = x / neck_length_m
    mu = beta / neck_length_m
    omega_exact = c_m_s * math.sqrt(mu**2 + kappa**2)
    omega_lumped = c_m_s * math.sqrt(mu**2 + alpha / neck_length_m**2)
    predicted = -(alpha / 6.0) * alpha / (beta**2 + alpha)
    return {
        "alpha": float(alpha),
        "beta": float(beta),
        "x": float(x),
        "kappa_per_m": float(kappa),
        "mu_per_m": float(mu),
        "omega_exact_rad_s": float(omega_exact),
        "omega_lumped_rad_s": float(omega_lumped),
        "relative_error": float(omega_exact / omega_lumped - 1.0),
        "predicted_correction": float(predicted),
        "suppression": float(alpha / (beta**2 + alpha)),
    }


def geometry_example(
    *,
    volume_m3: float = 0.002,
    neck_length_m: float = 0.05,
    neck_radius_m: float = 0.015,
    c_m_s: float = 343.0,
    beta: float = 0.0,
) -> dict[str, float]:
    area = math.pi * neck_radius_m**2
    alpha = area * neck_length_m / volume_m3
    x = exact_root(alpha)
    mu = beta / neck_length_m
    exact_hz = c_m_s * math.sqrt(mu**2 + (x / neck_length_m) ** 2) / (2 * math.pi)
    lumped_hz = (
        c_m_s * math.sqrt(mu**2 + alpha / neck_length_m**2) / (2 * math.pi)
    )
    return {
        "volume_m3": volume_m3,
        "neck_length_m": neck_length_m,
        "neck_radius_m": neck_radius_m,
        "area_m2": area,
        "alpha": alpha,
        "beta": beta,
        "exact_frequency_hz": exact_hz,
        "lumped_frequency_hz": lumped_hz,
        "relative_error": exact_hz / lumped_hz - 1.0,
    }


def build_result() -> dict[str, object]:
    massless = [massless_row(alpha) for alpha in ALPHA_VALUES]
    massive = [massive_row(1e-2, beta) for beta in BETA_VALUES]
    return {
        "condition": "x*tan(x) = alpha; x = kappa*L; kappa^2 = omega^2/c^2 - mu^2",
        "lumped_frequency_squared": "c^2*mu^2 + c^2*S/(L*V)",
        "massless_table": massless,
        "massive_table": massive,
        "massive_alpha": 1e-2,
        "geometry_massless": geometry_example(),
        "geometry_massive": geometry_example(beta=1.0),
        "scope": (
            "Field-agnostic duct-cavity boundary-value problem with a Neumann "
            "cavity and a Dirichlet aperture; no end correction, radiation, or "
            "viscothermal loss. The acoustic pressure is one realization. No "
            "claim about a physical scalar sector."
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

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].loglog(
        alphas, np.abs(errors), "o-", color=INK, label="|exact/lumped - 1|"
    )
    axes[0].loglog(alphas, alphas / 6.0, "--", color=INK, label="alpha/6")
    axes[0].set_xlabel("alpha = S L / V")
    axes[0].set_ylabel("relative frequency error")
    axes[0].set_title("Massless scalar: exact-to-lumped")
    axes[0].legend(fontsize=8)

    axes[1].semilogy(
        betas, np.abs(massive_errors), "o-", color=INK, label="|exact/lumped - 1|"
    )
    axes[1].semilogy(
        betas, np.abs(predicted), "--", color=INK, label="predicted"
    )
    axes[1].set_xlabel("beta = mu L")
    axes[1].set_ylabel("relative frequency error")
    axes[1].set_title("Massive scalar: correction suppression")
    axes[1].legend(fontsize=8)

    save_figure(fig, outdir / "helmholtz_scalar.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/helmholtz_scalar"),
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
        for row in result["massive_table"]:
            print(
                f"beta={row['beta']:.3g} "
                f"omega={row['omega_exact_rad_s']:.6f} "
                f"error={row['relative_error']:.3e} "
                f"predicted={row['predicted_correction']:.3e}"
            )
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
