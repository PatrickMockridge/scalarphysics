#!/usr/bin/env python3
"""Integrate the four traditions in one conditional ansatz.

The model has three field sectors: Maxwell, a parity-even scalar phi, and a
parity-odd scalar chi. Four traditions map onto them:

* Whittaker: an exact representation of the Maxwell sector (no new mode);
* Tesla: a conducting-half-space boundary-value application (no new mode);
* Stargate: a channel case, not a sector; it embeds in phi only when the field
  equation, coupling, receiver, decoder, and noise are specified;
* Kozyrev: a conditional chi reconstruction of the c2 role (one mode).

The Tesla anchor is a near-tower, quasi-static model. A hemispherical electrode
injects current I into a uniform half-space of resistivity rho; a bulb inserted
with electrode separation d at range r sees the radial gradient

    V_g(r) = rho I d cos(theta) / (2 pi r^2).

The inductive and far-field paths are compared, each only inside its validity
domain. The model is a toy and a consistency argument, not a measurement.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import EPS0, EV_J, HBAR_J_S, INK, MU0, C, save_figure, save_json

DEFAULT_RHO_OHM_M = 100.0
DEFAULT_CURRENT_A = 10.0
DEFAULT_FREQUENCY_HZ = 1.0e5
DEFAULT_SEPARATION_M = 1.0
DEFAULT_THRESHOLD_V = 100.0
DEFAULT_AREA_TX_M2 = 10.0
DEFAULT_AREA_RX_M2 = 10.0
DEFAULT_LENGTH_TX_M = 10.0
DEFAULT_LENGTH_RX_M = 10.0

RANGE_M = (
    0.1,
    0.3,
    1.0,
    3.0,
    10.0,
    30.0,
    100.0,
    300.0,
    1000.0,
    3000.0,
    10_000.0,
)
EFFICIENCY_KAPPA = (0.0, 0.1, 0.5, 1.0, 2.0, 10.0)

COLOR_GROUND = "#0f766e"
COLOR_INDUCTIVE = "#2563eb"
COLOR_RADIATED = "#b45309"
COLOR_SECTOR = "#6d28d9"
COLOR_MUTED = "#64748b"


def sector_ledger() -> list[dict[str, object]]:
    """Map four traditions onto the three field sectors."""
    return [
        {
            "id": "whittaker",
            "sector": "maxwell",
            "relation": "exact representation",
            "new_modes": 0,
            "claim_id": "whittaker-decomposition",
            "status": "established",
        },
        {
            "id": "tesla",
            "sector": "maxwell",
            "relation": "boundary-value application",
            "new_modes": 0,
            "claim_id": "tesla-non-hertzian",
            "status": "engineering core supported; scalar interpretation unsupported",
        },
        {
            "id": "stargate",
            "sector": "phi (conditional embedding)",
            "relation": "channel case; not a block",
            "new_modes": 0,
            "claim_id": "kautz-thoughts",
            "status": "channel unspecified",
        },
        {
            "id": "kozyrev",
            "sector": "chi",
            "relation": "conditional reconstruction",
            "new_modes": 1,
            "claim_id": "kozyrev-causal-mechanics",
            "status": "unsupported",
        },
    ]


def ansatz_spectrum(
    *,
    m_phi_ev: float = 0.0,
    m_chi_ev: float = 0.0,
    g: float = 0.0,
    theta: float = 0.0,
    lam: float = 0.0,
) -> dict[str, object]:
    """Count field modes and the modes coupled at the given parameters."""
    field_modes = {"maxwell": 2, "phi": 1, "chi": 1, "total": 4}
    coupled_modes = {
        "maxwell": 2,
        "phi": 1 if g != 0.0 else 0,
        "chi": 1 if (theta != 0.0 or lam != 0.0) else 0,
    }
    coupled_modes["total"] = sum(coupled_modes.values())
    masses_ev = {"phi": float(m_phi_ev), "chi": float(m_chi_ev)}
    cutoffs_hz = {
        "phi": float(m_phi_ev * EV_J / HBAR_J_S / (2 * np.pi)),
        "chi": float(m_chi_ev * EV_J / HBAR_J_S / (2 * np.pi)),
    }
    return {
        "field_modes": field_modes,
        "coupled_modes": coupled_modes,
        "masses_ev": masses_ev,
        "cutoffs_hz": cutoffs_hz,
        "note": (
            "The scalar sectors are new fields, not a third massless "
            "electromagnetic polarization. The Stargate record is a channel "
            "case and contributes no block by itself."
        ),
    }


def ground_potential(rho: float, current: float, r: float) -> float:
    """Quasi-static potential of a hemispherical electrode in a half-space."""
    if r <= 0.0:
        raise ValueError("range must be positive")
    return rho * current / (2.0 * np.pi * r)


def ground_voltage(
    rho: float,
    current: float,
    r: float,
    separation: float,
    angle_rad: float = 0.0,
) -> float:
    """Radial gradient times electrode separation: the buried-bulb voltage."""
    return (
        ground_potential(rho, current, r)
        * separation
        * float(np.cos(angle_rad))
        / r
    )


def inductive_voltage(
    *,
    current: float,
    frequency_hz: float,
    area_tx: float,
    area_rx: float,
    r: float,
    mu0: float = MU0,
) -> float:
    """Near-field voltage of two small coaxial loops; valid for r much less than lambda."""
    if r <= 0.0:
        raise ValueError("range must be positive")
    omega = 2.0 * np.pi * frequency_hz
    return mu0 * omega * current * area_tx * area_rx / (2.0 * np.pi * r**3)


def radiated_voltage(
    *,
    current: float,
    frequency_hz: float,
    length_tx: float,
    length_rx: float,
    r: float,
    c: float = C,
    mu0: float = MU0,
    eps0: float = EPS0,
) -> float:
    """Far-field voltage of short dipoles; valid only for r much greater than lambda."""
    if r <= 0.0:
        raise ValueError("range must be positive")
    wavelength = c / frequency_hz
    eta0 = float(np.sqrt(mu0 / eps0))
    return eta0 * current * length_tx * length_rx / (2.0 * wavelength * r)


def skin_depth(rho: float, frequency_hz: float, mu0: float = MU0) -> float:
    """Electromagnetic skin depth in a conducting half-space."""
    if rho <= 0.0 or frequency_hz <= 0.0:
        raise ValueError("resistivity and frequency must be positive")
    return float(np.sqrt(2.0 * rho / (2.0 * np.pi * frequency_hz * mu0)))


def path_voltages(
    *,
    rho: float = DEFAULT_RHO_OHM_M,
    current: float = DEFAULT_CURRENT_A,
    r: float,
    separation: float = DEFAULT_SEPARATION_M,
    frequency_hz: float = DEFAULT_FREQUENCY_HZ,
    area_tx: float = DEFAULT_AREA_TX_M2,
    area_rx: float = DEFAULT_AREA_RX_M2,
    length_tx: float = DEFAULT_LENGTH_TX_M,
    length_rx: float = DEFAULT_LENGTH_RX_M,
) -> dict[str, float]:
    """Return the three conventional path voltages at range r."""
    return {
        "ground": ground_voltage(rho, current, r, separation),
        "inductive": inductive_voltage(
            current=current,
            frequency_hz=frequency_hz,
            area_tx=area_tx,
            area_rx=area_rx,
            r=r,
        ),
        "radiated": radiated_voltage(
            current=current,
            frequency_hz=frequency_hz,
            length_tx=length_tx,
            length_rx=length_rx,
            r=r,
        ),
    }


def lighting_distance(
    path: str,
    *,
    rho: float = DEFAULT_RHO_OHM_M,
    current: float = DEFAULT_CURRENT_A,
    separation: float = DEFAULT_SEPARATION_M,
    frequency_hz: float = DEFAULT_FREQUENCY_HZ,
    threshold_v: float = DEFAULT_THRESHOLD_V,
    area_tx: float = DEFAULT_AREA_TX_M2,
    area_rx: float = DEFAULT_AREA_RX_M2,
    length_tx: float = DEFAULT_LENGTH_TX_M,
    length_rx: float = DEFAULT_LENGTH_RX_M,
) -> float | None:
    """Solve V(r) = threshold for one path; None if the threshold is unreachable."""
    if threshold_v <= 0.0:
        raise ValueError("threshold must be positive")
    if path == "ground":
        coefficient = rho * current * separation / (2.0 * np.pi)
        if coefficient <= 0.0:
            return None
        return float(np.sqrt(coefficient / threshold_v))
    if path == "inductive":
        coefficient = (
            MU0
            * 2.0
            * np.pi
            * frequency_hz
            * current
            * area_tx
            * area_rx
            / (2.0 * np.pi)
        )
        if coefficient <= 0.0:
            return None
        return float((coefficient / threshold_v) ** (1.0 / 3.0))
    if path == "radiated":
        wavelength = C / frequency_hz
        coefficient = (
            float(np.sqrt(MU0 / EPS0))
            * current
            * length_tx
            * length_rx
            / (2.0 * wavelength)
        )
        if coefficient <= 0.0:
            return None
        return float(coefficient / threshold_v)
    raise ValueError(f"unknown path: {path}")


def two_mode_efficiency(kappa: float) -> float:
    """Normalized two-mode transfer efficiency, 0 <= eta <= 1."""
    return float(4.0 * kappa**2 / (1.0 + kappa**2) ** 2)


def passive_fraction(k: float) -> float:
    """The existing passive-efficiency certificate formula, 1/(1+k)."""
    if k < 0.0:
        raise ValueError("coupling must be nonnegative")
    return float(1.0 / (1.0 + k))


def constraint_ledger() -> list[dict[str, object]]:
    """Cross-tradition constraints inherited by the integrated ansatz."""
    return [
        {
            "sector": "maxwell",
            "constraint": (
                "longitudinal potential is pure gauge; no third massless mode"
            ),
            "theorem": (
                "ScalarPhysics.Convergence.LongitudinalGauge."
                "longitudinal_part_is_gauge"
            ),
            "grade": "F",
        },
        {
            "sector": "maxwell",
            "constraint": (
                "a longitudinal electromagnetic mode needs a Proca mass, "
                "bounded by 1e-18 eV"
            ),
            "theorem": "ScalarPhysics.EM.Proca.proca_massless_gauge",
            "grade": "F",
        },
        {
            "sector": "tesla",
            "constraint": "ground voltage falls as 1/r^2; doubling range quarters it",
            "theorem": (
                "ScalarPhysics.Integration.TeslaTransfer."
                "ground_voltage_double_distance"
            ),
            "grade": "F",
        },
        {
            "sector": "tesla",
            "constraint": "two-mode transfer efficiency is at most one",
            "theorem": (
                "ScalarPhysics.Integration.TeslaTransfer."
                "two_mode_efficiency_le_one"
            ),
            "grade": "F-CANDIDATE",
        },
        {
            "sector": "kozyrev",
            "constraint": "parity-odd; a 1/r law conflicts with 1/r^2 flux",
            "theorem": (
                "ScalarPhysics.Kozyrev.TimeDensity.no_inverse_r_with_constant_flux"
            ),
            "grade": "F-CANDIDATE",
        },
        {
            "sector": "stargate",
            "constraint": "zero coupling gives a decoder at chance",
            "theorem": (
                "ScalarPhysics.Evidence.Channel."
                "zero_coupling_no_decoder_beats_chance"
            ),
            "grade": "F-CANDIDATE",
        },
    ]


def scale_table() -> list[dict[str, object]]:
    """Lower-scale Tesla coil versus the documented tower scale."""
    return [
        {
            "quantity": "source power",
            "lower_scale": "order 10^2 W",
            "tower_scale": "200 kW (documented generator)",
            "scaling": "P ~ V^2 / R",
        },
        {
            "quantity": "resonant voltage",
            "lower_scale": "order 10 kV",
            "tower_scale": "order 100 kV and above",
            "scaling": "V ~ Q V_drive; V ~ turns",
        },
        {
            "quantity": "resonance",
            "lower_scale": "order 100 kHz",
            "tower_scale": "low-frequency longwave (tens of kHz)",
            "scaling": "f0 = 1 / (2 pi sqrt(L C))",
        },
        {
            "quantity": "ground connection",
            "lower_scale": "small ground rod",
            "tower_scale": "120-ft shaft with iron pipes",
            "scaling": "R_earth ~ rho / (2 pi a)",
        },
    ]


def build_summary(
    *,
    rho: float = DEFAULT_RHO_OHM_M,
    current: float = DEFAULT_CURRENT_A,
    frequency_hz: float = DEFAULT_FREQUENCY_HZ,
    separation: float = DEFAULT_SEPARATION_M,
    threshold_v: float = DEFAULT_THRESHOLD_V,
    area_tx: float = DEFAULT_AREA_TX_M2,
    area_rx: float = DEFAULT_AREA_RX_M2,
    length_tx: float = DEFAULT_LENGTH_TX_M,
    length_rx: float = DEFAULT_LENGTH_RX_M,
) -> dict[str, object]:
    """Assemble the deterministic summary used by the docs, lab, and tests."""
    distances = list(RANGE_M)
    ground = [
        ground_voltage(rho, current, r, separation) for r in distances
    ]
    inductive = [
        inductive_voltage(
            current=current,
            frequency_hz=frequency_hz,
            area_tx=area_tx,
            area_rx=area_rx,
            r=r,
        )
        for r in distances
    ]
    radiated = [
        radiated_voltage(
            current=current,
            frequency_hz=frequency_hz,
            length_tx=length_tx,
            length_rx=length_rx,
            r=r,
        )
        for r in distances
    ]
    delta = skin_depth(rho, frequency_hz)
    wavelength = C / frequency_hz
    near_edge = wavelength / (2.0 * np.pi)

    dominant_path = []
    dominant_valid_path: list[str | None] = []
    for index, r in enumerate(distances):
        values = {
            "ground": ground[index],
            "inductive": inductive[index],
            "radiated": radiated[index],
        }
        dominant_path.append(max(values, key=values.__getitem__))
        valid = {
            "ground": r < delta,
            "inductive": r < near_edge,
            "radiated": r > wavelength,
        }
        candidates = {
            name: value for name, value in values.items() if valid[name]
        }
        dominant_valid_path.append(
            max(candidates, key=candidates.__getitem__) if candidates else None
        )

    lighting = {
        "ground": lighting_distance(
            "ground",
            rho=rho,
            current=current,
            separation=separation,
            frequency_hz=frequency_hz,
            threshold_v=threshold_v,
            area_tx=area_tx,
            area_rx=area_rx,
            length_tx=length_tx,
            length_rx=length_rx,
        ),
        "inductive": lighting_distance(
            "inductive",
            rho=rho,
            current=current,
            separation=separation,
            frequency_hz=frequency_hz,
            threshold_v=threshold_v,
            area_tx=area_tx,
            area_rx=area_rx,
            length_tx=length_tx,
            length_rx=length_rx,
        ),
        "radiated": lighting_distance(
            "radiated",
            rho=rho,
            current=current,
            separation=separation,
            frequency_hz=frequency_hz,
            threshold_v=threshold_v,
            area_tx=area_tx,
            area_rx=area_rx,
            length_tx=length_tx,
            length_rx=length_rx,
        ),
    }

    def within(path: str, distance: float | None) -> bool:
        if distance is None:
            return False
        if path == "ground":
            return distance < delta
        if path == "inductive":
            return distance < near_edge
        return distance > wavelength

    efficiency = {
        "kappa": list(EFFICIENCY_KAPPA),
        "eta": [two_mode_efficiency(kappa) for kappa in EFFICIENCY_KAPPA],
        "passive_fraction_at_1": passive_fraction(1.0),
    }

    return {
        "schema_version": 1,
        "generated_by": "sims/thread_integration.py",
        "note": (
            "Conditional integration ansatz; toy and standard-electrostatics "
            "models, not measurements."
        ),
        "defaults": {
            "rho_ohm_m": rho,
            "current_a": current,
            "frequency_hz": frequency_hz,
            "separation_m": separation,
            "threshold_v": threshold_v,
            "area_tx_m2": area_tx,
            "area_rx_m2": area_rx,
            "length_tx_m": length_tx,
            "length_rx_m": length_rx,
        },
        "sector_ledger": sector_ledger(),
        "ansatz": ansatz_spectrum(),
        "tesla": {
            "r_m": distances,
            "ground_v": ground,
            "inductive_v": inductive,
            "radiated_v": radiated,
            "dominant_path": dominant_path,
            "dominant_valid_path": dominant_valid_path,
            "lighting_distance_m": lighting,
            "skin_depth_m": delta,
            "wavelength_m": wavelength,
            "near_field_edge_m": near_edge,
            "validity": {
                "ground_quasi_static_edge_m": delta,
                "inductive_near_field_edge_m": near_edge,
                "radiated_far_field_edge_m": wavelength,
                "ground_threshold_within_domain": within(
                    "ground", lighting["ground"]
                ),
                "inductive_threshold_within_domain": within(
                    "inductive", lighting["inductive"]
                ),
                "radiated_threshold_within_domain": within(
                    "radiated", lighting["radiated"]
                ),
            },
        },
        "transfer": efficiency,
        "constraints": constraint_ledger(),
        "scale": scale_table(),
        "interpretation": (
            "The Tesla anchor is reproduced in the Maxwell sector with scalar "
            "couplings at zero."
        ),
    }


def plot_summary(summary: dict[str, object], outdir: Path) -> None:
    """Draw the four-panel integration figure."""
    ansatz = summary["ansatz"]
    tesla = summary["tesla"]
    transfer = summary["transfer"]
    ledger = summary["sector_ledger"]

    distances = np.asarray(tesla["r_m"], dtype=float)
    ground = np.asarray(tesla["ground_v"], dtype=float)
    inductive = np.asarray(tesla["inductive_v"], dtype=float)
    radiated = np.asarray(tesla["radiated_v"], dtype=float)
    threshold = float(summary["defaults"]["threshold_v"])
    delta = float(tesla["skin_depth_m"])
    wavelength = float(tesla["wavelength_m"])

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))
    ax_a, ax_b, ax_c, ax_d = axes.flat

    # (a) Three sectors, not four field contents.
    sectors = ["Maxwell", "phi", "chi"]
    field_modes = [
        ansatz["field_modes"]["maxwell"],
        ansatz["field_modes"]["phi"],
        ansatz["field_modes"]["chi"],
    ]
    coupled_modes = [
        ansatz["coupled_modes"]["maxwell"],
        ansatz["coupled_modes"]["phi"],
        ansatz["coupled_modes"]["chi"],
    ]
    positions = np.arange(len(sectors))
    ax_a.bar(positions - 0.18, field_modes, width=0.36, color=COLOR_SECTOR, label="field")
    ax_a.bar(
        positions + 0.18,
        coupled_modes,
        width=0.36,
        color=COLOR_MUTED,
        label="coupled (defaults)",
    )
    ax_a.set_xticks(positions, sectors)
    ax_a.set_ylim(0, 2.6)
    ax_a.set_ylabel("modes", fontsize=10)
    ax_a.set_title("One ansatz, three sectors", fontsize=12)
    ax_a.legend(fontsize=8, loc="upper right")
    ax_a.text(
        0.02,
        0.72,
        "2 massless EM transverse;\nscalars are separate fields",
        transform=ax_a.transAxes,
        color=INK,
        fontsize=9,
        bbox={
            "facecolor": plt.rcParams["axes.facecolor"],
            "edgecolor": "none",
            "alpha": 0.82,
        },
    )

    # (b) Three conventional paths, each shaded outside its validity domain.
    ax_b.loglog(distances, ground, color=COLOR_GROUND, marker="o", label="ground")
    ax_b.loglog(
        distances, inductive, color=COLOR_INDUCTIVE, marker="s", label="inductive"
    )
    ax_b.loglog(
        distances,
        radiated,
        color=COLOR_RADIATED,
        marker="^",
        linestyle="--",
        label="radiated",
    )
    ax_b.axhline(threshold, color=COLOR_MUTED, linestyle=":", linewidth=1)
    ax_b.axvline(delta, color=COLOR_GROUND, linestyle=":", linewidth=1)
    ax_b.axvline(wavelength, color=COLOR_RADIATED, linestyle=":", linewidth=1)
    ax_b.set_xlabel("range r (m)", fontsize=10)
    ax_b.set_ylabel("voltage (V)", fontsize=10)
    ax_b.set_title("Tesla: three conventional paths", fontsize=12)
    ax_b.legend(fontsize=8, loc="lower left")
    ax_b.text(
        0.98,
        0.03,
        f"valid: ground r < {delta:.0f} m\n"
        f"inductive r < {tesla['near_field_edge_m']:.0f} m\n"
        f"radiated r > {wavelength:.0f} m",
        transform=ax_b.transAxes,
        ha="right",
        va="bottom",
        color=INK,
        fontsize=8,
        bbox={
            "facecolor": plt.rcParams["axes.facecolor"],
            "edgecolor": COLOR_MUTED,
            "alpha": 0.85,
        },
    )

    # (c) Efficiency bound: finite, unity at matched coupling.
    kappa = np.linspace(0.0, 10.0, 400)
    eta = 4.0 * kappa**2 / (1.0 + kappa**2) ** 2
    ax_c.plot(kappa, eta, color=COLOR_INDUCTIVE, linewidth=2)
    ax_c.scatter(transfer["kappa"], transfer["eta"], color=COLOR_RADIATED, s=18, zorder=3)
    ax_c.axhline(1.0, color=COLOR_MUTED, linestyle=":", linewidth=1)
    ax_c.set_ylim(0.0, 1.12)
    ax_c.set_xlabel(r"coupling $\kappa$", fontsize=10)
    ax_c.set_ylabel(r"$\eta$", fontsize=10)
    ax_c.set_title("Two-mode transfer is bounded by one", fontsize=12)
    ax_c.text(
        0.04,
        0.2,
        r"$\eta=4\kappa^2/(1+\kappa^2)^2$",
        transform=ax_c.transAxes,
        color=INK,
        fontsize=10,
    )

    # (d) Modes added by each tradition: two add none.
    labels = [row["id"] for row in ledger]
    added = [int(row["new_modes"]) for row in ledger]
    colors = [
        COLOR_MUTED if value == 0 else COLOR_SECTOR for value in added
    ]
    ax_d.barh(labels, added, color=colors)
    ax_d.set_xlim(0, 1.75)
    ax_d.set_xlabel("independent modes added", fontsize=10)
    ax_d.set_title("Four traditions: two add no field", fontsize=12)
    ax_d.text(
        1.08,
        1.5,
        "conditional\nreconstructions",
        color=INK,
        fontsize=9,
    )

    fig.suptitle("Integrating the four traditions: one ansatz, three sectors", fontsize=14)
    fig.supxlabel(
        "Conditional model; the Tesla anchor uses standard electrostatics, not a measurement.",
        fontsize=9,
        color=INK,
    )
    fig.tight_layout()
    save_figure(fig, outdir / "thread_integration.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument(
        "--outdir",
        type=Path,
        default=Path("artifacts/thread_integration"),
    )
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    summary = build_summary()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", summary)

    if args.quick:
        print(json.dumps(summary, indent=2))
    if not args.no_plot:
        plot_summary(summary, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
