#!/usr/bin/env python3
"""Ideal Schumann resonances in a spherical Earth-ionosphere cavity.

The textbook estimate is

    f_n = (c / (2 pi R)) sqrt(n(n+1)),  n = 1, 2, ...

with R the Earth radius. It gives about 10.6 Hz for n=1, while the observed
fundamental is about 7.8 Hz. The difference is a real limitation of the
perfect-conductor toy model (finite ionosphere height and conductivity, day/night
asymmetry, etc.). The model is used here to steelman the physical core of
Tesla's earth-resonance intuition, not to claim an exact match.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import C, save_figure, save_json

EARTH_RADIUS_M = 6_371_000.0
OBSERVED_HZ = [7.83, 14.3, 20.8, 27.3, 33.8]


def schumann_frequencies(n_max: int = 5, radius_m: float = EARTH_RADIUS_M) -> np.ndarray:
    n = np.arange(1, n_max + 1)
    return C / (2 * np.pi * radius_m) * np.sqrt(n * (n + 1))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/earth_ionosphere"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    ideal = schumann_frequencies(5)
    observed = np.array(OBSERVED_HZ)
    relative = (observed - ideal) / observed
    result = {
        "earth_radius_m": EARTH_RADIUS_M,
        "ideal_frequencies_hz": ideal.tolist(),
        "observed_frequencies_hz": observed.tolist(),
        "relative_difference_observed_vs_ideal": relative.tolist(),
        "interpretation": "Perfect-conductor cavity model; the offset from observed values is a model limitation.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        print("n  ideal (Hz)  observed (Hz)  relative diff")
        for index, (f_ideal, f_obs) in enumerate(zip(ideal, observed, strict=True), start=1):
            print(f"{index}  {f_ideal:10.3f}  {f_obs:13.2f}  {(f_obs - f_ideal) / f_obs:14.3f}")
        print(result["interpretation"])

    if not args.no_plot:
        fig, ax = plt.subplots()
        n = np.arange(1, len(ideal) + 1)
        ax.plot(n, ideal, "o-", label="ideal cavity")
        ax.plot(n, observed, "s--", label="observed")
        ax.set_xlabel("mode n")
        ax.set_ylabel("frequency (Hz)")
        ax.set_title("Schumann resonances: ideal model vs observation")
        ax.legend()
        save_figure(fig, args.outdir / "earth_ionosphere.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
