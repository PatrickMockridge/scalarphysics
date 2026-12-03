"""Independent arithmetic certificates for Kozyrev C10.

These checks are deliberately separate from ``sims.kozyrev_causal``: they
recompute the same source numbers from a small set of literals and expose the
places where the source is internally inconsistent. They are ``N`` evidence,
not proofs.
"""

from __future__ import annotations

import math

C = 299_792_458.0
ALPHA_EM = 1.0 / 137.035999084
AU_M = 1.495978707e11
LY_M = 9.4607304725808e15
YEAR_S = 365.25 * 24 * 3600
C2_CLAIMED_M_S = 700_000.0
C2_UNCERTAINTY_M_S = 50_000.0
GYRO_U_M_S = 25.0
GYRO_MASS_G = 90.0
GYRO_DELTA_MG = 8.0
PENDULUM_L_M = 2.0
PENDULUM_DEFLECTION_M = 0.07e-3


def c2_alpha_certificate() -> dict[str, float]:
    unit = 350.0
    return {
        "alpha_2_km_s": 2.0 * unit,
        "alpha_em_km_s": ALPHA_EM * unit,
        "alpha_em_over_pi": ALPHA_EM / math.pi,
        "c2_over_c": 2.0 * ALPHA_EM / (2 * math.pi),
        "c_alpha_em_km_s": C * ALPHA_EM / 1000.0,
        "c2_claimed_over_c": C2_CLAIMED_M_S / C,
    }


def weight_ratio_certificate() -> dict[str, float]:
    u_over_c2 = GYRO_U_M_S / C2_CLAIMED_M_S
    pendulum = PENDULUM_DEFLECTION_M / PENDULUM_L_M
    gyro = (GYRO_DELTA_MG * 1e-3) / GYRO_MASS_G
    return {
        "u_over_c2": u_over_c2,
        "pendulum_ratio": pendulum,
        "pendulum_relative_difference": abs(pendulum - u_over_c2) / u_over_c2,
        "gyro_ratio": gyro,
        "gyro_over_u_over_c2": gyro / u_over_c2,
    }


def delay_table() -> dict[str, float]:
    return {
        "1_m_s": 1.0 / C2_CLAIMED_M_S,
        "10_m_s": 10.0 / C2_CLAIMED_M_S,
        "1_au_s": AU_M / C2_CLAIMED_M_S,
        "sirius_8_6_ly_years": (8.6 * LY_M / C2_CLAIMED_M_S) / YEAR_S,
    }


def relaxation_fit() -> dict[str, float]:
    samples = {"lead": (11.0, 14.0), "aluminium": (2.7, 28.0), "wood": (0.5, 70.0)}
    products = {name: tau * math.sqrt(rho) for name, (rho, tau) in samples.items()}
    mean = sum(products.values()) / len(products)
    return {
        **products,
        "mean": mean,
        "max_relative_deviation": max(abs(value - mean) / mean for value in products.values()),
    }


def null_limit_table() -> list[dict[str, float | str]]:
    return [
        {"name": "Faller et al. 1990", "limit_dm_over_m": 1e-6},
        {"name": "Quinn & Picard 1990", "limit_dm_over_m": 1e-6},
        {"name": "Nitschke & Wilmarth 1990", "limit_dm_over_m": 1e-6},
        {"name": "Imanishi et al. 1991", "limit_dm_over_m": 1e-6},
        {"name": "Lorincz & Tajmar 2015", "limit_dm_over_m": 2.6e-6},
    ]


def frame_dragging_certificate() -> dict[str, float]:
    G = 6.67430e-11
    J = 5.86e33
    r = 6.371e6
    omega = G * J / (C**2 * r**3)
    a = omega * GYRO_U_M_S
    equivalent = a / 9.80665
    return {
        "omega_rad_s": omega,
        "acceleration_m_s2": a,
        "equivalent_dm_over_m": equivalent,
        "claimed_dm_over_m": 1e-5,
        "ratio": 1e-5 / equivalent,
    }


def planetary_eta() -> dict[str, float]:
    return {
        "jupiter_eta": 3e-3,
        "jupiter_sigma": 0.6e-3,
        "saturn_eta": 7e-3,
        "saturn_sigma": 3e-3,
    }


def pseudoscalar_sign_example() -> dict[str, float]:
    """A ratio-only observable is invariant under a simultaneous sign flip."""
    u, c2 = 25.0, 700_000.0
    return {
        "ratio": u / c2,
        "flipped_ratio": (-u) / (-c2),
    }


def c2_interval_excludes_2200() -> bool:
    return not (650.0 <= 2200.0 <= 750.0)


def gauss_flux_certificate(amplitude: float = 1.0) -> dict[str, float | bool]:
    """A 1/r radial field has growing flux; a 1/r^2 field has constant flux."""
    r1, r2 = 1.0, 2.0
    inverse_r_flux = [4 * math.pi * r * r * (amplitude / r) for r in (r1, r2)]
    inverse_square_flux = [4 * math.pi * r * r * (amplitude / (r * r)) for r in (r1, r2)]
    return {
        "inverse_r_flux_r1": inverse_r_flux[0],
        "inverse_r_flux_r2": inverse_r_flux[1],
        "inverse_r_flux_grows": inverse_r_flux[1] > inverse_r_flux[0],
        "inverse_square_flux_r1": inverse_square_flux[0],
        "inverse_square_flux_r2": inverse_square_flux[1],
        "inverse_square_flux_constant": abs(inverse_square_flux[0] - inverse_square_flux[1])
        < 1e-12,
    }


def summary() -> dict[str, object]:
    return {
        "c2_alpha": c2_alpha_certificate(),
        "weight_ratio": weight_ratio_certificate(),
        "delays": delay_table(),
        "relaxation": relaxation_fit(),
        "null_limits": null_limit_table(),
        "frame_dragging": frame_dragging_certificate(),
        "planetary_eta": planetary_eta(),
        "pseudoscalar_sign": pseudoscalar_sign_example(),
        "c2_interval_excludes_2200": c2_interval_excludes_2200(),
        "gauss_flux": gauss_flux_certificate(),
    }


if __name__ == "__main__":
    import json

    print(json.dumps(summary(), indent=2, sort_keys=False))
