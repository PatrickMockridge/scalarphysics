#!/usr/bin/env python3
"""The four decisive records behind the scalar-wave convergence claim.

This module does not model a scalar channel. It collects the strongest record
from each tradition and places them side by side:

* Whittaker: the reconstruction residual of the two-scalar representation;
* Tesla: the near/far dipole slopes and the Earth-ionosphere cavity baseline;
* Kozyrev: the claimed weight change against precision nulls and the finite-c2
  delay;
* Stargate: the page-aware Tesla/scalar counts in the concordance.

The result is a constraint summary, not a measurement. The four traditions
converge on a question; they do not converge on a shared field equation, a
citation chain, or a detected channel.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import INK, save_figure, save_json
from sims.earth_ionosphere import EARTH_RADIUS_M, OBSERVED_HZ, schumann_frequencies
from sims.kozyrev_causal import (
    AU_M,
    delay_seconds,
    frame_dragging,
    weight_ratio,
)
from sims.near_far_field import local_slope
from sims.proca_dispersion import longitudinal_fraction
from sims.te_tm_decomposition import te_tm_basis, wavenumber
from sims.whittaker_dipole import reconstruction_error_general

DEFAULT_CONCORDANCE = (
    Path(__file__).resolve().parents[1]
    / "sources"
    / "analysis"
    / "stargate_concordance.json"
)
FREQUENCY_HZ = 1e9
THETA_DEG = 35.0
NULL_UPPER_DM_OVER_M = 1e-6
CLAIMED_DM_OVER_M = 1e-5


def whittaker_summary(frequency_hz: float = FREQUENCY_HZ) -> dict[str, object]:
    """Reconstruction residual and mode count for the two-scalar representation."""
    k = wavenumber(frequency_hz)
    omega = 2 * np.pi * frequency_hz
    theta = np.deg2rad(THETA_DEG)
    k_vec = k * np.array([np.sin(theta), 0.0, np.cos(theta)])
    e_f, e_g = te_tm_basis(k_vec, omega)
    return {
        "frequency_hz": float(frequency_hz),
        "reconstruction_error": float(
            reconstruction_error_general(k, 1.0, 0.7j)
        ),
        "transverse_modes": int(np.linalg.matrix_rank(np.vstack([e_f, e_g]))),
        "longitudinal_modes": 0,
        "proca_fraction_at_1e-18_ev": float(
            longitudinal_fraction(k, 1e-18)
        ),
    }


def tesla_summary() -> dict[str, object]:
    """Near/far slopes and the ideal-versus-observed cavity baseline."""
    ideal = float(schumann_frequencies(1, EARTH_RADIUS_M)[0])
    observed = float(OBSERVED_HZ[0])
    return {
        "near_abs_slope": float(abs(local_slope("E_r", 0.05, 1.0))),
        "far_abs_slope": float(abs(local_slope("E_theta", 50.0, 1.0))),
        "cavity_ideal_hz": ideal,
        "cavity_observed_hz": observed,
    }


def kozyrev_summary() -> dict[str, object]:
    """The claimed effect against the nulls and the finite-speed delay."""
    return {
        "claimed_dm_over_m": CLAIMED_DM_OVER_M,
        "null_upper_dm_over_m": NULL_UPPER_DM_OVER_M,
        "claimed_radial_exponent": 1.0,
        "gauss_radial_exponent": 2.0,
        "weight_ratio_25_700000": float(weight_ratio()),
        "delay_1au_days": float(delay_seconds(AU_M) / 86400.0),
        "frame_dragging_ratio": float(
            frame_dragging()["ratio_claimed_to_gr"]
        ),
    }


def stargate_summary(
    path: Path = DEFAULT_CONCORDANCE,
) -> dict[str, object]:
    """Document-level and term-level counts from the page-aware concordance."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    documents = data["documents"]
    findings = data["findings"]

    both = [
        doc
        for doc in documents
        if doc["term_counts"]["scalar"] > 0
        and doc["term_counts"]["tesla"] > 0
    ]
    scalar_plans = [
        doc
        for doc in documents
        if doc.get("classification") == "stargate_program"
        and doc["term_counts"]["scalar"] > 0
    ]
    bearden = next(
        doc
        for doc in documents
        if doc.get("classification") == "third_party_scalar"
    )
    jprs = next(
        doc
        for doc in documents
        if doc.get("classification") == "jprs_cybernetics"
    )

    return {
        "documents_total": int(findings["document_count"]),
        "documents_with_text": int(findings["documents_with_text"]),
        "documents_with_scalar": int(findings["documents_with_scalar"]),
        "scalar_mentions": int(findings["total_scalar_mentions"]),
        "documents_with_tesla_and_scalar": len(both),
        "scalar_plan_documents": len(scalar_plans),
        "tesla_mentions_in_scalar_plans": int(
            sum(doc["term_counts"]["tesla"] for doc in scalar_plans)
        ),
        "jprs_scalar_mentions": int(jprs["term_counts"]["scalar"]),
        "bearden_tesla_mentions": int(bearden["term_counts"]["tesla"]),
        "bearden_scalar_mentions": int(bearden["term_counts"]["scalar"]),
    }


def build_summary(
    concordance_path: Path = DEFAULT_CONCORDANCE,
) -> dict[str, object]:
    """Assemble the deterministic summary used by the docs and tests."""
    return {
        "schema_version": 1,
        "generated_by": "sims/convergence_summary.py",
        "whittaker": whittaker_summary(),
        "tesla": tesla_summary(),
        "kozyrev": kozyrev_summary(),
        "stargate": stargate_summary(concordance_path),
        "interpretation": (
            "They converge on a question, not on an equation, a mechanism, "
            "or a measurement."
        ),
    }


def plot_summary(summary: dict[str, object], outdir: Path) -> None:
    """Draw the four-panel decisive-record figure."""
    whittaker = summary["whittaker"]
    tesla = summary["tesla"]
    kozyrev = summary["kozyrev"]
    stargate = summary["stargate"]

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # (a) Whittaker: an exact representation, not a third mode.
    error = float(whittaker["reconstruction_error"])
    ax_a.barh([0], [max(error, 1e-18)], color="#2563eb")
    ax_a.set_xscale("log")
    ax_a.set_xlim(1e-18, 1e-6)
    ax_a.set_ylim(-0.6, 1.4)
    ax_a.set_yticks([])
    ax_a.set_xlabel("max relative reconstruction error", fontsize=10)
    ax_a.set_title("Whittaker: representation, not a mode", fontsize=12)
    ax_a.text(
        0.02,
        0.82,
        f"{whittaker['transverse_modes']} transverse\n"
        f"{whittaker['longitudinal_modes']} longitudinal",
        ha="left",
        va="center",
        transform=ax_a.transAxes,
        color=INK,
        fontsize=10,
    )

    # (b) Tesla: the near/far engineering baseline.
    near = float(tesla["near_abs_slope"])
    far = float(tesla["far_abs_slope"])
    ax_b.barh(["near |E_r|", "far |E_theta|"], [near, far], color=["#0f766e", "#0f766e"])
    ax_b.set_xlim(0, 3.5)
    ax_b.set_ylim(-0.6, 2.2)
    ax_b.set_xlabel("absolute log-log slope", fontsize=10)
    ax_b.set_title("Tesla: near field and radiation", fontsize=12)
    ax_b.text(
        0.02,
        0.88,
        f"cavity {tesla['cavity_ideal_hz']:.1f} Hz ideal\n"
        f"{tesla['cavity_observed_hz']:.1f} Hz observed",
        ha="left",
        va="center",
        transform=ax_b.transAxes,
        color=INK,
        fontsize=10,
    )

    # (c) Kozyrev: the claimed effect against the nulls.
    claimed = float(kozyrev["claimed_dm_over_m"])
    null = float(kozyrev["null_upper_dm_over_m"])
    ax_c.barh(
        ["claimed", "null limit"],
        [claimed, null],
        color=["#b45309", "#475569"],
    )
    ax_c.set_xscale("log")
    ax_c.set_xlim(1e-8, 1e-4)
    ax_c.set_ylim(-0.6, 2.2)
    ax_c.set_xlabel(r"$\Delta m / m$", fontsize=10)
    ax_c.set_title("Kozyrev: claimed versus null", fontsize=12)
    ax_c.text(
        0.02,
        0.88,
        r"claimed $1/r$; 3D flux $1/r^2$" + "\n"
        f"{kozyrev['delay_1au_days']:.2f} d to 1 AU",
        ha="left",
        va="center",
        transform=ax_c.transAxes,
        color=INK,
        fontsize=10,
    )

    # (d) Stargate: documents that combine Tesla and scalar.
    labels = ["text docs", "with scalar", "Tesla + scalar"]
    values = [
        int(stargate["documents_with_text"]),
        int(stargate["documents_with_scalar"]),
        int(stargate["documents_with_tesla_and_scalar"]),
    ]
    ax_d.barh(labels, values, color=["#6d28d9", "#6d28d9", "#6d28d9"])
    ax_d.set_xlim(0, 14)
    ax_d.set_ylim(-0.6, 3.4)
    ax_d.set_xlabel("documents", fontsize=10)
    ax_d.set_title("Stargate: co-circulation, not citation", fontsize=12)
    ax_d.text(
        0.02,
        0.9,
        f"{stargate['scalar_plan_documents']} scalar plans: "
        f"{stargate['tesla_mentions_in_scalar_plans']} Tesla\n"
        f"JPRS: {stargate['jprs_scalar_mentions']} scalar",
        ha="left",
        va="center",
        transform=ax_d.transAxes,
        color=INK,
        fontsize=10,
    )

    fig.suptitle("Four decisive results, one question", fontsize=14)
    fig.supxlabel(
        "Checks and source counts, not a measurement.",
        fontsize=9,
        color=INK,
    )
    fig.tight_layout()
    save_figure(fig, outdir / "convergence_summary.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/convergence_summary"),
    )
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--concordance",
        type=Path,
        default=DEFAULT_CONCORDANCE,
    )
    args = parser.parse_args()

    summary = build_summary(args.concordance)
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", summary)

    if args.quick:
        print(json.dumps(summary, indent=2))
    if not args.no_plot:
        plot_summary(summary, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
