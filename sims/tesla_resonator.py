#!/usr/bin/env python3
"""Coupled LC resonators as a toy Tesla-coil / wireless-power model.

The lossless normal-mode problem is

    L1 q1'' + q1/C1 + M q2'' = 0
    L2 q2'' + q2/C2 + M q1'' = 0

with M = k sqrt(L1 L2). Adding series resistances gives a steady-state
efficiency. The model shows resonant energy transfer and the 1/r-like falloff
of coupling; it does not produce gain.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

from sims.common import save_figure, save_json


def mutual(L1: float, L2: float, k: float) -> float:
    return k * np.sqrt(L1 * L2)


def normal_mode_frequencies(L1: float, C1: float, L2: float, C2: float, k: float) -> tuple[float, float]:
    w1sq = 1.0 / (L1 * C1)
    w2sq = 1.0 / (L2 * C2)
    radicand = (w1sq - w2sq) ** 2 + 4 * k * k * w1sq * w2sq
    denominator = 2 * (1 - k * k)
    w_plus = np.sqrt((w1sq + w2sq + np.sqrt(radicand)) / denominator)
    w_minus = np.sqrt((w1sq + w2sq - np.sqrt(radicand)) / denominator)
    return float(w_minus), float(w_plus)


def _derivatives(t: float, state: np.ndarray, L1: float, C1: float, L2: float, C2: float, M: float) -> np.ndarray:
    q1, q2, p1, p2 = state
    a = -q1 / C1
    b = -q2 / C2
    det = L1 * L2 - M * M
    q1dd = (a * L2 - M * b) / det
    q2dd = (L1 * b - M * a) / det
    return np.array([p1, p2, q1dd, q2dd])


def energy(state: np.ndarray, L1: float, C1: float, L2: float, C2: float, M: float) -> float:
    q1, q2, p1, p2 = state
    return float(
        0.5 * L1 * p1 * p1
        + 0.5 * q1 * q1 / C1
        + 0.5 * L2 * p2 * p2
        + 0.5 * q2 * q2 / C2
        + M * p1 * p2
    )


def simulate_lossless(
    L1: float = 1e-3,
    C1: float = 1e-9,
    L2: float = 1e-3,
    C2: float = 1e-9,
    k: float = 0.1,
    periods: float = 20.0,
    samples: int = 2001,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    M = mutual(L1, L2, k)
    w0 = 1.0 / np.sqrt(L1 * C1)
    duration = periods * 2 * np.pi / w0
    t_eval = np.linspace(0, duration, samples)
    y0 = np.array([1.0, 0.0, 0.0, 0.0])
    solution = solve_ivp(
        _derivatives,
        (0, duration),
        y0,
        t_eval=t_eval,
        args=(L1, C1, L2, C2, M),
        method="DOP853",
        rtol=1e-10,
        atol=1e-12,
    )
    energies = np.array(
        [energy(solution.y[:, index], L1, C1, L2, C2, M) for index in range(solution.y.shape[1])]
    )
    return solution.t, solution.y, energies


def quality_factor(L: float, C: float, R: float) -> float:
    return float(np.sqrt(L / C) / R)


def steady_state_efficiency(
    omega: float,
    L1: float,
    C1: float,
    L2: float,
    C2: float,
    k: float,
    R1: float,
    R2: float,
    drive: complex = 1.0 + 0j,
) -> float:
    M = mutual(L1, L2, k)
    z1 = R1 + 1j * omega * L1 + 1 / (1j * omega * C1)
    z2 = R2 + 1j * omega * L2 + 1 / (1j * omega * C2)
    zm = 1j * omega * M
    matrix = np.array([[z1, zm], [zm, z2]], dtype=complex)
    currents = np.linalg.solve(matrix, np.array([drive, 0.0 + 0j]))
    i1, i2 = currents
    p_load = 0.5 * abs(i2) ** 2 * R2
    p_in = 0.5 * np.real(drive * np.conj(i1))
    if p_in <= 0:
        return 0.0
    return float(p_load / p_in)


def sweep_efficiency(k_values: np.ndarray) -> np.ndarray:
    L1 = L2 = 1e-3
    C1 = C2 = 1e-9
    w0 = 1.0 / np.sqrt(L1 * C1)
    return np.array(
        [
            steady_state_efficiency(w0, L1, C1, L2, C2, float(k), 1.0, 1.0)
            for k in k_values
        ]
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/tesla_resonator"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    L1 = L2 = 1e-3
    C1 = C2 = 1e-9
    k = 0.1
    t, states, energies = simulate_lossless(L1, C1, L2, C2, k, periods=10 if args.quick else 20)
    w_minus, w_plus = normal_mode_frequencies(L1, C1, L2, C2, k)
    k_values = np.linspace(0.0, 0.9, 181)
    efficiencies = sweep_efficiency(k_values)
    peak_index = int(np.argmax(efficiencies))
    result = {
        "normal_modes_rad_s": [w_minus, w_plus],
        "energy_drift_relative": (float(np.max(energies)) - float(np.min(energies)))
        / float(np.mean(energies)),
        "peak_efficiency": float(efficiencies[peak_index]),
        "peak_coupling": float(k_values[peak_index]),
        "quality_factor": quality_factor(L1, C1, 1.0),
        "interpretation": "Resonant transfer is real; the model has no gain channel.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key != "interpretation":
                print(f"{key}: {value}")

    if not args.no_plot:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        ax1.plot(t * 1e6, states[0], label="$q_1$")
        ax1.plot(t * 1e6, states[1], label="$q_2$")
        ax1.set_xlabel("time (us)")
        ax1.set_ylabel("charge (arb.)")
        ax1.set_title("Coupled LC exchange")
        ax1.legend()
        ax2.plot(k_values, efficiencies)
        ax2.set_xlabel("coupling k")
        ax2.set_ylabel("load efficiency")
        ax2.set_title("Efficiency vs coupling")
        save_figure(fig, args.outdir / "tesla_resonator.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
