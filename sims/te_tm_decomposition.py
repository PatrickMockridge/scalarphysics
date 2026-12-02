#!/usr/bin/env python3
"""TE/TM decomposition of a transverse plane wave.

Choose the Hertz axis zhat and a wavevector

    k = k (sin(theta), 0, cos(theta)),   k = omega / c.

Define the two Hertz-sector basis vectors

    e_F = k^2 zhat - k_z k,       e_G = -omega k x zhat.

Both are perpendicular to k and to each other. A general transverse field
E = cos(psi) e1 + sin(psi) e2, with e1 along the TE direction, decomposes
into G (TE) and F (TM) sectors with power fractions cos^2(psi) and
sin^2(psi). The decomposition reconstructs the same transverse field; it does
not add a longitudinal mode.

The right-hand figure contrasts the massless longitudinal fraction (zero) with
the Proca weight (omega_0 / omega)^2. The Proca curve is a model diagnostic,
not a detection.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import INK, C, save_figure, save_json
from sims.proca_dispersion import longitudinal_fraction, required_mass_for_frequency

AXIS = np.array([0.0, 0.0, 1.0])


def wavenumber(frequency_hz: float) -> float:
    """Return k = 2 pi f / c in rad/m."""
    return 2 * np.pi * frequency_hz / C


def transverse_basis(k_vec: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return two unit vectors transverse to k, with e1 = zhat x khat."""
    k_norm = float(np.linalg.norm(k_vec))
    if k_norm == 0.0:
        raise ValueError("wavevector must be nonzero")
    e1 = np.cross(AXIS, k_vec)
    e1_norm = float(np.linalg.norm(e1))
    if e1_norm < 1e-12 * k_norm:
        raise ValueError("wavevector is parallel to the Hertz axis")
    e1 = e1 / e1_norm
    e2 = np.cross(k_vec, e1)
    e2 = e2 / float(np.linalg.norm(e2))
    return e1, e2


def te_tm_basis(
    k_vec: np.ndarray,
    omega: float,
    axis: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Return (e_F, e_G), the TM and TE Hertz-sector basis vectors."""
    if axis is None:
        axis = AXIS
    axis = np.asarray(axis, dtype=float)
    axis_norm = float(np.linalg.norm(axis))
    if axis_norm == 0.0:
        raise ValueError("axis must be nonzero")
    axis = axis / axis_norm
    k_norm = float(np.linalg.norm(k_vec))
    if k_norm == 0.0:
        raise ValueError("wavevector must be nonzero")
    transverse = np.cross(axis, k_vec)
    if float(np.linalg.norm(transverse)) < 1e-12 * k_norm:
        raise ValueError("wavevector is parallel to the Hertz axis")
    k_sq = float(np.dot(k_vec, k_vec))
    k_z = float(np.dot(k_vec, axis))
    e_f = k_sq * axis - k_z * k_vec
    e_g = -omega * np.cross(k_vec, axis)
    return e_f, e_g


def decompose_transverse(
    field: np.ndarray,
    k_vec: np.ndarray,
    omega: float,
    axis: np.ndarray | None = None,
) -> tuple[float, float]:
    """Return the F (TM) and G (TE) coefficients of a transverse field."""
    e_f, e_g = te_tm_basis(k_vec, omega, axis)
    f_coefficient = float(np.dot(field, e_f) / np.dot(e_f, e_f))
    g_coefficient = float(np.dot(field, e_g) / np.dot(e_g, e_g))
    return f_coefficient, g_coefficient


def reconstruct(
    f_coefficient: float,
    g_coefficient: float,
    k_vec: np.ndarray,
    omega: float,
    axis: np.ndarray | None = None,
) -> np.ndarray:
    """Reconstruct the field from its F and G coefficients."""
    e_f, e_g = te_tm_basis(k_vec, omega, axis)
    return f_coefficient * e_f + g_coefficient * e_g


def sector_fractions(
    field: np.ndarray,
    k_vec: np.ndarray,
    omega: float,
    axis: np.ndarray | None = None,
) -> tuple[float, float]:
    """Return (P_F/P, P_G/P) for a transverse field."""
    e_f, e_g = te_tm_basis(k_vec, omega, axis)
    f_coefficient, g_coefficient = decompose_transverse(field, k_vec, omega, axis)
    total = float(np.dot(field, field))
    if total == 0.0:
        raise ValueError("field must be nonzero")
    p_f = (f_coefficient**2) * float(np.dot(e_f, e_f)) / total
    p_g = (g_coefficient**2) * float(np.dot(e_g, e_g)) / total
    return p_f, p_g


def proca_longitudinal_fraction(k_phys: float, m_eV: float) -> float:
    """Return the Proca longitudinal weight, with an explicit massless zero."""
    if m_eV == 0.0:
        return 0.0
    return float(longitudinal_fraction(k_phys, m_eV))


def report(
    *,
    frequency_hz: float = 1e9,
    theta_deg: float = 35.0,
    polarization_deg: float = 37.0,
    mass_eV: float = 1e-7,
) -> dict[str, float | str]:
    """Compute TE/TM and Proca diagnostics for one plane-wave configuration."""
    theta = np.deg2rad(theta_deg)
    psi = np.deg2rad(polarization_deg)
    k = wavenumber(frequency_hz)
    omega = 2 * np.pi * frequency_hz
    k_vec = k * np.array([np.sin(theta), 0.0, np.cos(theta)])
    e1, e2 = transverse_basis(k_vec)
    field = np.cos(psi) * e1 + np.sin(psi) * e2

    f_coefficient, g_coefficient = decompose_transverse(field, k_vec, omega)
    f_fraction, g_fraction = sector_fractions(field, k_vec, omega)
    reconstructed = reconstruct(f_coefficient, g_coefficient, k_vec, omega)
    reconstruction_error = float(
        np.linalg.norm(reconstructed - field) / np.linalg.norm(field)
    )
    transversality = float(
        abs(np.dot(field, k_vec)) / (np.linalg.norm(field) * np.linalg.norm(k_vec))
    )

    e_f, e_g = te_tm_basis(k_vec, omega)
    tm_field = f_coefficient * e_f
    te_field = g_coefficient * e_g
    tm_z = float(abs(tm_field[2]) / np.linalg.norm(tm_field))
    if np.linalg.norm(te_field) == 0.0:
        te_z = 0.0
    else:
        te_z = float(abs(te_field[2]) / np.linalg.norm(te_field))

    k_phys = omega / C
    return {
        "frequency_hz": float(frequency_hz),
        "wavenumber_rad_per_m": float(k),
        "theta_deg": float(theta_deg),
        "polarization_deg": float(polarization_deg),
        "k_transverse_rad_per_m": float(k * np.sin(theta)),
        "f_coefficient": float(f_coefficient),
        "g_coefficient": float(g_coefficient),
        "f_sector_fraction": float(f_fraction),
        "g_sector_fraction": float(g_fraction),
        "reconstruction_error_relative": reconstruction_error,
        "maxwell_transversality_relative": transversality,
        "tm_z_component_relative": tm_z,
        "te_z_component_relative": te_z,
        "massless_longitudinal_fraction": transversality,
        "proca_mass_eV": float(mass_eV),
        "proca_longitudinal_fraction": proca_longitudinal_fraction(k_phys, mass_eV),
        "proca_required_mass_100MHz_eV": float(required_mass_for_frequency(1e8)),
        "note": (
            "F and G are a TE/TM decomposition of the same transverse field; "
            "the Proca weight is a model diagnostic, not a detection."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--check", action="store_true", help="Print the TE/TM checks.")
    parser.add_argument(
        "--outdir", type=Path, default=Path("artifacts/te_tm_decomposition")
    )
    parser.add_argument("--no-plot", action="store_true")
    parser.add_argument("--frequency", type=float, default=1e9, help="Frequency in Hz.")
    parser.add_argument("--theta-deg", type=float, default=35.0)
    parser.add_argument("--polarization-deg", type=float, default=37.0)
    parser.add_argument("--mass-ev", type=float, default=1e-7)
    args = parser.parse_args()

    result = report(
        frequency_hz=args.frequency,
        theta_deg=args.theta_deg,
        polarization_deg=args.polarization_deg,
        mass_eV=args.mass_ev,
    )
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.check or args.quick:
        for key, value in result.items():
            if key != "note":
                print(f"{key}: {value}")
        print(result["note"])

    if not args.no_plot:
        psi_deg = np.linspace(0.0, 90.0, 181)
        psi = np.deg2rad(psi_deg)
        f_fraction = np.sin(psi) ** 2
        g_fraction = np.cos(psi) ** 2

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
        ax1.plot(psi_deg, f_fraction, label=r"$F$ (TM)")
        ax1.plot(psi_deg, g_fraction, label=r"$G$ (TE)")
        ax1.plot(psi_deg, f_fraction + g_fraction, "k:", label="sum")
        ax1.set_xlabel("polarization angle (deg)")
        ax1.set_ylabel("power fraction")
        ax1.set_title("TE/TM decomposition")
        ax1.legend(fontsize=8)

        frequencies = np.logspace(6, 11, 300)
        k_values = 2 * np.pi * frequencies / C
        for mass in (0.0, 1e-18, 1e-12, 1e-7):
            values = np.array([proca_longitudinal_fraction(kv, mass) for kv in k_values])
            ax2.plot(frequencies, values, label=f"$m_\\gamma={mass:g}$ eV")
        ax2.axvline(1e8, color=INK, linestyle="--", label="100 MHz")
        ax2.set_xscale("log")
        ax2.set_xlabel("frequency (Hz)")
        ax2.set_ylabel(r"longitudinal weight $(\omega_0/\omega)^2$")
        ax2.set_title("Proca longitudinal weight")
        ax2.legend(fontsize=8)

        save_figure(fig, args.outdir / "te_tm_decomposition.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
