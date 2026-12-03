#!/usr/bin/env python3
"""Matched-filter SNR and null-test sensitivity for a claimed signal.

For a known sinusoidal template of amplitude A in Gaussian noise with one-sided
amplitude spectral density S_n, coherent integration for time T gives

    rho = A sqrt(T / 2) / S_n.

A null run therefore sets an upper limit that improves as 1/sqrt(T). This is a
design tool for asking how sensitive a scalar/longitudinal experiment would need
to be; it is not a detection claim.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

from sims.common import INK, save_figure, save_json


def matched_filter_snr(amplitude: float, noise_asd: float, duration_s: float) -> float:
    return float(amplitude * np.sqrt(duration_s / 2) / noise_asd)


def false_alarm_threshold(rate: float = 1e-6) -> float:
    """One-sided Gaussian threshold for a per-trial false-alarm rate."""
    return float(norm.isf(rate))


def minimum_detectable_amplitude(noise_asd: float, duration_s: float, threshold: float) -> float:
    return float(threshold * noise_asd / np.sqrt(duration_s / 2))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/detection_snr"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    durations = np.logspace(0, 7, 200)
    noise_asd = 1e-12
    amplitudes = [1e-13, 1e-12, 1e-11]
    threshold = false_alarm_threshold(1e-6)
    result = {
        "false_alarm_threshold_1e-6": threshold,
        "snr_doubling_ratio": matched_filter_snr(1.0, 1.0, 2.0) / matched_filter_snr(1.0, 1.0, 1.0),
        "minimum_detectable_amplitude_1s": minimum_detectable_amplitude(noise_asd, 1.0, threshold),
        "minimum_detectable_amplitude_1e6s": minimum_detectable_amplitude(
            noise_asd, 1e6, threshold
        ),
        "interpretation": "A null result improves as 1/sqrt(T); it does not by itself rule out all couplings.",
    }
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key != "interpretation":
                print(f"{key}: {value}")

    if not args.no_plot:
        fig, ax = plt.subplots()
        for amplitude in amplitudes:
            snr = np.array([matched_filter_snr(amplitude, noise_asd, t) for t in durations])
            ax.loglog(durations, snr, label=f"A={amplitude:g}")
        ax.axhline(threshold, color=INK, linestyle="--", label="1e-6 false alarm")
        ax.set_xlabel("integration time (s)")
        ax.set_ylabel("matched-filter SNR")
        ax.set_title("Coherent integration scaling")
        ax.legend(fontsize=8)
        save_figure(fig, args.outdir / "detection_snr.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
