#!/usr/bin/env python3
"""Export deterministic reference values for the browser lab.

The browser formulas are intentionally small, but they must agree with the
Python toy models. This script imports the existing pure functions rather than
reimplementing the physics, and writes a compact JSON fixture consumed by the
Node parity tests.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from sims.common import EPS0, EV_J, HBAR_J_S, MU0, C  # noqa: E402
from sims.detection_snr import (  # noqa: E402
    false_alarm_threshold,
    matched_filter_snr,
    minimum_detectable_amplitude,
)
from sims.earth_ionosphere import (  # noqa: E402
    EARTH_RADIUS_M,
    OBSERVED_HZ,
    schumann_frequencies,
)
from sims.gauge_invariance import (  # noqa: E402
    fields_from_potentials,
    potentials,
)
from sims.gauge_invariance import (  # noqa: E402
    wavenumber as gauge_wavenumber,
)
from sims.kozyrev_causal import (  # noqa: E402
    AU_M,
    C2_M_S,
    LY_M,
    delay_seconds,
    frame_dragging,
    weight_ratio,
)
from sims.near_far_field import dipole_fields, local_slope  # noqa: E402
from sims.proca_dispersion import (  # noqa: E402
    PDG_BOUND_EV,
    longitudinal_fraction,
    omega0,
    required_mass_for_frequency,
)
from sims.stargate_evidence import (  # noqa: E402
    bayes_audit,
    organizing_scores,
    resolution_ladder,
)
from sims.te_tm_decomposition import (  # noqa: E402
    decompose_transverse,
    reconstruct,
    sector_fractions,
    te_tm_basis,
    transverse_basis,
    wavenumber,
)
from sims.tesla_resonator import (  # noqa: E402
    normal_mode_frequencies,
    quality_factor,
    steady_state_efficiency,
)
from sims.thread_integration import build_summary as thread_integration_summary  # noqa: E402

FIXTURE_PATH = ROOT / "docs" / "assets" / "js" / "lab-fixtures.json"
THETA = 0.9
GAUGE_SAMPLES = 32
DIPOLE_SAMPLES = 40


def _floats(values: np.ndarray) -> list[float]:
    array = np.asarray(values)
    if np.iscomplexobj(array):
        array = np.real(array)
    return [float(value) for value in array.astype(float).ravel()]


def _vec(values: np.ndarray) -> list[float]:
    return [float(value) for value in np.asarray(values, dtype=float).ravel()]


def build_fixtures() -> dict:
    gauge_theta = 2 * np.pi * np.arange(GAUGE_SAMPLES) / GAUGE_SAMPLES
    gauge = potentials(
        gauge_theta,
        e0=1.0,
        frequency_hz=1e8,
        lambda_amplitude=0.3,
    )
    e_x_t, _, b_y_t = fields_from_potentials(
        gauge_theta,
        gauge["a_x"],
        gauge["a_z_transverse"],
        gauge["phi_over_c_transverse"],
        frequency_hz=1e8,
    )
    e_x_s, e_z_s, b_y_s = fields_from_potentials(
        gauge_theta,
        gauge["a_x"],
        gauge["a_z_shifted"],
        gauge["phi_over_c_shifted"],
        frequency_hz=1e8,
    )

    frequency_hz = 1e9
    theta_deg = 35.0
    polarization_deg = 37.0
    theta = np.deg2rad(theta_deg)
    psi = np.deg2rad(polarization_deg)
    k = wavenumber(frequency_hz)
    omega = 2 * np.pi * frequency_hz
    k_vec = k * np.array([np.sin(theta), 0.0, np.cos(theta)])
    e1, e2 = transverse_basis(k_vec)
    field = np.cos(psi) * e1 + np.sin(psi) * e2
    e_f, e_g = te_tm_basis(k_vec, omega)
    f_coefficient, g_coefficient = decompose_transverse(field, k_vec, omega)
    f_fraction, g_fraction = sector_fractions(field, k_vec, omega)
    reconstructed = reconstruct(f_coefficient, g_coefficient, k_vec, omega)
    reconstruction_error = float(
        np.linalg.norm(reconstructed - field) / np.linalg.norm(field)
    )
    transversality = float(
        abs(np.dot(field, k_vec)) / (np.linalg.norm(field) * np.linalg.norm(k_vec))
    )

    dipole_u = np.logspace(np.log10(0.05), np.log10(50.0), DIPOLE_SAMPLES)
    dipole_r = dipole_u  # k = 1
    e_r, e_theta, b_phi = dipole_fields(dipole_r, THETA, 1.0, 1.0)
    amplitude = 1.0 / (4 * np.pi * EPS0)
    b_scale = amplitude / C
    dipole_slopes = {
        "near_E_r": local_slope("E_r", 0.05, 1.0, 1.0, THETA),
        "near_E_theta": local_slope("E_theta", 0.05, 1.0, 1.0, THETA),
        "near_B_phi": local_slope("B_phi", 0.05, 1.0, 1.0, THETA),
        "far_E_theta": local_slope("E_theta", 50.0, 1.0, 1.0, THETA),
        "far_B_phi": local_slope("B_phi", 50.0, 1.0, 1.0, THETA),
    }

    proca_presets = []
    for mass in (0.0, 1e-18, 1e-12, 1e-7):
        proca_presets.append(
            {
                "mass_eV": float(mass),
                "cutoff_rad_s": float(omega0(mass)),
                "weight_at_100MHz": (
                    0.0
                    if mass == 0.0
                    else float(longitudinal_fraction(gauge_wavenumber(1e8), mass))
                ),
            }
        )

    tesla_k = [0.01, 0.05, 0.1, 0.2, 0.5]
    tesla_w0 = 1.0 / np.sqrt(1e-3 * 1e-9)
    tesla_efficiency = [
        steady_state_efficiency(tesla_w0, 1e-3, 1e-9, 1e-3, 1e-9, k, 1.0, 1.0)
        for k in tesla_k
    ]
    tesla_w_minus, tesla_w_plus = normal_mode_frequencies(1e-3, 1e-9, 1e-3, 1e-9, 0.1)
    tesla_q = quality_factor(1e-3, 1e-9, 1.0)

    schumann_ideal = schumann_frequencies(5, EARTH_RADIUS_M)
    snr_threshold = false_alarm_threshold(1e-6)
    snr_durations = [1.0, 10.0, 100.0, 1_000.0, 10_000.0]
    snr_noise = 1e-12
    snr_values = [matched_filter_snr(1e-12, snr_noise, t) for t in snr_durations]

    kozyrev_frame = frame_dragging()

    stargate_ladder = resolution_ladder()
    stargate_audit = bayes_audit()
    stargate_organizing = organizing_scores()
    thread_summary = thread_integration_summary()
    thread_tesla = thread_summary["tesla"]
    stargate_rungs = {
        term: {
            key: int(rung[key])
            for key in ("documents", "pages", "contexts")
        }
        for term, rung in stargate_ladder["rungs"].items()
    }

    return {
        "schema_version": 1,
        "generated_by": "scripts/export_lab_fixtures.py",
        "note": "Reference values for browser self-checks. Toy models, not measurements.",
        "constants": {
            "C": float(C),
            "MU0": float(MU0),
            "EPS0": float(EPS0),
            "EV_J": float(EV_J),
            "HBAR_J_S": float(HBAR_J_S),
        },
        "gauge": {
            "frequency_hz": 1e8,
            "e0": 1.0,
            "lambda_amplitude": 0.3,
            "theta": _floats(gauge_theta),
            "a_x": _floats(gauge["a_x"]),
            "a_z_shifted": _floats(gauge["a_z_shifted"]),
            "phi_over_c_shifted": _floats(gauge["phi_over_c_shifted"]),
            "e_x_transverse": _floats(e_x_t),
            "e_x_shifted": _floats(e_x_s),
            "e_z_shifted": _floats(e_z_s),
            "c_b_y_transverse": _floats(C * b_y_t),
            "c_b_y_shifted": _floats(C * b_y_s),
            "max_abs_E_diff": float(np.max(np.abs(e_x_t - e_x_s))),
            "max_abs_cB_diff": float(np.max(np.abs(C * b_y_t - C * b_y_s))),
        },
        "te_tm": {
            "frequency_hz": float(frequency_hz),
            "theta_deg": float(theta_deg),
            "polarization_deg": float(polarization_deg),
            "k_vec": _vec(k_vec),
            "e_f": _vec(e_f),
            "e_g": _vec(e_g),
            "e1": _vec(e1),
            "e2": _vec(e2),
            "field": _vec(field),
            "f_coefficient": float(f_coefficient),
            "g_coefficient": float(g_coefficient),
            "f_sector_fraction": float(f_fraction),
            "g_sector_fraction": float(g_fraction),
            "reconstruction_error_relative": float(reconstruction_error),
            "maxwell_transversality_relative": float(transversality),
            "tm_z_component_relative": float(
                abs(f_coefficient * e_f[2]) / np.linalg.norm(f_coefficient * e_f)
            ),
            "te_z_component_relative": float(
                abs(g_coefficient * e_g[2]) / np.linalg.norm(g_coefficient * e_g)
            ),
        },
        "proca": {
            "pdg_bound_eV": float(PDG_BOUND_EV),
            "required_mass_100MHz_eV": float(required_mass_for_frequency(1e8)),
            "presets": proca_presets,
        },
        "dipole": {
            "k": 1.0,
            "theta_rad": THETA,
            "u": _floats(dipole_u),
            "e_r_over_A": _floats(np.abs(np.real(e_r)) / amplitude),
            "e_theta_over_A": _floats(np.abs(np.real(e_theta)) / amplitude),
            "b_phi_normalized": _floats(np.abs(np.real(b_phi)) / b_scale),
            "slopes": {key: float(value) for key, value in dipole_slopes.items()},
        },
        "transverse_wave": {
            "span": 24,
            "crest_counts": {
                str(value): max(1, int(24 // value)) for value in (12, 8, 6, 4, 3)
            },
        },
        "tesla": {
            "quality_factor": float(tesla_q),
            "normal_modes_rad_s": [float(tesla_w_minus), float(tesla_w_plus)],
            "couplings": [float(value) for value in tesla_k],
            "efficiencies": [float(value) for value in tesla_efficiency],
        },
        "schumann": {
            "earth_radius_m": float(EARTH_RADIUS_M),
            "ideal_frequencies_hz": _floats(schumann_ideal),
            "observed_frequencies_hz": [float(value) for value in OBSERVED_HZ],
        },
        "snr": {
            "false_alarm_threshold_1e-6": float(snr_threshold),
            "noise_asd": float(snr_noise),
            "durations_s": [float(value) for value in snr_durations],
            "snr_values": [float(value) for value in snr_values],
            "minimum_detectable_amplitude_1s": float(
                minimum_detectable_amplitude(snr_noise, 1.0, snr_threshold)
            ),
            "minimum_detectable_amplitude_1e6s": float(
                minimum_detectable_amplitude(snr_noise, 1e6, snr_threshold)
            ),
        },
        "kozyrev": {
            "c2_m_s": float(C2_M_S),
            "weight_ratio_25_700000": float(weight_ratio()),
            "delay_1m_s": float(delay_seconds(1.0)),
            "delay_10m_s": float(delay_seconds(10.0)),
            "delay_1au_s": float(delay_seconds(AU_M)),
            "delay_sirius_years": float(delay_seconds(8.6 * LY_M) / (365.25 * 24 * 3600)),
            "frame_dragging": {
                key: float(value) for key, value in kozyrev_frame.items()
            },
        },
        "stargate_evidence": {
            "resolution_ladder": stargate_rungs,
            "bayes_evidence": [
                {
                    "id": item["id"],
                    "bf": float(item["bf"]),
                    "kind": item["kind"],
                }
                for item in stargate_audit["evidence"]
            ],
            "documentary_bf": float(stargate_audit["documentary_bf_base"]),
            "total_bf": float(stargate_audit["total_bf_base"]),
            "posterior_at_bf_1": 0.5,
            "posterior_at_bf_0_1": 0.09090909090909091,
            "organizing_totals": {
                key: int(value) for key, value in stargate_organizing["totals"].items()
            },
        },
        "thread_integration": {
            "defaults": thread_summary["defaults"],
            "range_m": thread_tesla["r_m"],
            "ground_v": thread_tesla["ground_v"],
            "inductive_v": thread_tesla["inductive_v"],
            "radiated_v": thread_tesla["radiated_v"],
            "lighting_distance_m": thread_tesla["lighting_distance_m"],
            "skin_depth_m": thread_tesla["skin_depth_m"],
            "wavelength_m": thread_tesla["wavelength_m"],
            "near_field_edge_m": thread_tesla["near_field_edge_m"],
            "validity": thread_tesla["validity"],
            "transfer": thread_summary["transfer"],
            "sector_ledger": thread_summary["sector_ledger"],
            "ansatz": thread_summary["ansatz"],
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check without writing.")
    args = parser.parse_args()
    data = build_fixtures()
    text = json.dumps(data, indent=2, sort_keys=True) + "\n"
    if args.check:
        existing = FIXTURE_PATH.read_text(encoding="utf-8") if FIXTURE_PATH.exists() else ""
        if existing != text:
            print(f"fixture is stale: {FIXTURE_PATH}", file=sys.stderr)
            return 1
        print(f"fixture is current: {FIXTURE_PATH}")
        return 0
    FIXTURE_PATH.parent.mkdir(parents=True, exist_ok=True)
    FIXTURE_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {FIXTURE_PATH} ({len(text)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
