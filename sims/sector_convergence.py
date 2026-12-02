#!/usr/bin/env python3
"""Cross-check the four-record to three-sector map.

This module collects the algebraic certificate results and the conditional
mode counts used by the convergence page. It does not model a measurement and
does not add a field equation: it enumerates what follows from the ansatz

    Maxwell A^mu + parity-even phi + parity-odd chi

at zero cross-coupling. The Stargate record is a channel case, not a fourth
block; it contributes a mode only after a field equation and coupling are
specified.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from proofs import channel, clock_field, helmholtz_limit, kozyrev_telescope, sector_map
from sims.common import INK, save_figure, save_json


def certificate_checks() -> dict[str, bool]:
    """Run the five certificates and return their pass/fail flags."""
    helmholtz = helmholtz_limit.certificate()
    clock = clock_field.certificate()
    sectors = sector_map.certificate()
    kozyrev = kozyrev_telescope.certificate()
    stargate = channel.certificate()
    return {
        "helmholtz_residual_zero": bool(helmholtz["residual_is_zero"]),
        "clock_residuals_zero": bool(clock["ok"]),
        "sector_residual_zero": sectors["residuals"] == ["0"],
        "kozyrev_checks_true": bool(kozyrev["ok"]),
        "channel_checks_true": bool(stargate["ok"]),
    }


def build_result() -> dict[str, object]:
    """Deterministic summary of the map and the certificate residuals."""
    sectors = sector_map.certificate()
    checks = certificate_checks()
    records = sectors["record_map"]
    mode_counts = sectors["mode_counts"]
    return {
        "schema_version": 1,
        "generated_by": "sims/sector_convergence.py",
        "records": records,
        "new_modes_total": int(sectors["new_modes_total"]),
        "zero_coupling_determinant": sectors["zero_coupling_determinant"],
        "expected_determinant": sectors["expected_determinant"],
        "blocks": sectors["blocks"],
        "mode_counts": mode_counts,
        "checks": checks,
        "ok": all(checks.values()),
        "scope": (
            "Finite algebraic block count at zero cross-coupling. The Maxwell "
            "block carries two transverse modes; each conditional scalar block "
            "carries one. The Stargate channel is a case, not a block."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    """Draw the record contributions and the conditional mode counts."""
    records = result["records"]
    labels = [row["record"] for row in records]
    new_modes = np.asarray([row["new_modes"] for row in records], dtype=float)
    counts = result["mode_counts"]
    scenarios = ["maxwell only", "with Kozyrev", "with both scalars"]
    totals = np.asarray(
        [
            counts["maxwell_only"]["total"],
            counts["kozyrev_only"]["total"],
            counts["both_scalars"]["total"],
        ],
        dtype=float,
    )

    fig, (ax_records, ax_counts) = plt.subplots(
        1, 2, figsize=(10.0, 4.0), constrained_layout=True
    )
    positions = np.arange(len(labels))
    ax_records.bar(positions, new_modes, color=INK)
    ax_records.set_xticks(positions, labels)
    ax_records.set_ylim(0, 1.5)
    ax_records.set_ylabel("new independent modes")
    ax_records.set_title("Record contributions")

    count_positions = np.arange(len(scenarios))
    ax_counts.bar(count_positions, totals, color=INK)
    ax_counts.set_xticks(count_positions, scenarios)
    ax_counts.set_ylim(0, 5)
    ax_counts.set_ylabel("total independent modes")
    ax_counts.set_title("Conditional mode count")

    save_figure(fig, outdir / "sector_convergence.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/sector_convergence"),
    )
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        print(f"new_modes_total: {result['new_modes_total']}")
        print(f"zero_coupling_determinant: {result['zero_coupling_determinant']}")
        for name, row in result["mode_counts"].items():
            print(f"{name}: {row['total']}")
        for name, passed in result["checks"].items():
            print(f"{name}: {passed}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
