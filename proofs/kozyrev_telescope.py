"""Certificates for the Kozyrev telescope case.

The case has three independent mathematical problems:

1. A finite c2 gives a positive propagation delay. The same c2 that fits the
   laboratory force law predicts 2.47 days to 1 AU and about 3.7e3 years to
   Sirius, so a real-time observation needs c2 = infinity or another mode.
2. A static 1/r influence conflicts with constant flux in three dimensions:
   a 1/r^2 field has constant spherical flux, a 1/r field has flux growing with
   r. A 1/r force needs a different, non-conserved model.
3. A single-pole passive resonator has positive group delay at resonance,
   2Q/omega0, and cannot advance a signal. A 2.47-day instrumental delay at
   1 kHz needs Q about 6.7e8, so the detector is narrowband.

This is a certificate about the case; it does not add a claim.
"""

from __future__ import annotations

import cmath
import math

AU_M = 1.495978707e11
LY_M = 9.4607304725808e15
C2_M_S = 700_000.0
DAY_S = 86_400.0
YEAR_S = 365.25 * DAY_S
SIRIUS_LY = 8.6


def delay_seconds(distance_m: float, c2: float = C2_M_S) -> float:
    if c2 <= 0:
        raise ValueError("c2 must be positive")
    return distance_m / c2


def delay_table() -> list[dict[str, float]]:
    return [
        {"distance": "1 m", "metres": 1.0, "seconds": delay_seconds(1.0)},
        {"distance": "10 m", "metres": 10.0, "seconds": delay_seconds(10.0)},
        {"distance": "1 AU", "metres": AU_M, "seconds": delay_seconds(AU_M)},
        {
            "distance": "Sirius",
            "metres": SIRIUS_LY * LY_M,
            "seconds": delay_seconds(SIRIUS_LY * LY_M),
        },
    ]


def flux_table() -> list[dict[str, float]]:
    """Spherical flux of 1/r and 1/r^2 profiles."""
    rows = []
    for distance in (1.0, 10.0, 100.0, 1000.0):
        rows.append(
            {
                "r": distance,
                "flux_1_over_r": 4 * math.pi * distance**2 / distance,
                "flux_1_over_r2": 4 * math.pi * distance**2 / distance**2,
            }
        )
    return rows


def passive_response(*, frequency_hz: float, resonance_hz: float, quality_factor: float) -> complex:
    if resonance_hz <= 0:
        raise ValueError("resonance must be positive")
    if quality_factor <= 0:
        raise ValueError("quality factor must be positive")
    x = frequency_hz / resonance_hz
    return 1.0 / (1.0 - x * x + 1j * x / quality_factor)


def group_delay_at_resonance(*, resonance_hz: float, quality_factor: float) -> float:
    if resonance_hz <= 0:
        raise ValueError("resonance must be positive")
    if quality_factor <= 0:
        raise ValueError("quality factor must be positive")
    return 2.0 * quality_factor / (2.0 * math.pi * resonance_hz)


def required_q(*, tau_seconds: float, frequency_hz: float) -> float:
    if tau_seconds <= 0:
        raise ValueError("tau must be positive")
    if frequency_hz <= 0:
        raise ValueError("frequency must be positive")
    return math.pi * frequency_hz * tau_seconds


def certificate() -> dict[str, object]:
    delays = delay_table()
    flux = flux_table()
    quality = 20.0
    resonance = 118.0
    group_delay = group_delay_at_resonance(resonance_hz=resonance, quality_factor=quality)
    phase = cmath.phase(
        passive_response(
            frequency_hz=resonance,
            resonance_hz=resonance,
            quality_factor=quality,
        )
    )
    required = required_q(tau_seconds=2.47 * DAY_S, frequency_hz=1000.0)
    checks = {
        "delay_1au_is_positive": delays[2]["seconds"] > 0,
        "delay_sirius_is_positive": delays[3]["seconds"] > 0,
        "group_delay_is_positive": group_delay > 0,
        "phase_at_resonance_is_minus_pi_over_2": abs(phase + math.pi / 2) < 1e-12,
        "required_q_is_above_1e8": required > 1e8,
        "flux_1_over_r_grows": flux[-1]["flux_1_over_r"] > flux[0]["flux_1_over_r"],
        "flux_1_over_r2_is_constant": all(
            abs(row["flux_1_over_r2"] - 4 * math.pi) < 1e-12 for row in flux
        ),
    }
    return {
        "delays": delays,
        "flux": flux,
        "passive": {
            "resonance_hz": resonance,
            "quality_factor": quality,
            "group_delay_s": group_delay,
            "phase_rad": phase,
        },
        "required_q_1khz_2p47d": required,
        "checks": checks,
        "ok": all(checks.values()),
        "scope": (
            "Finite-c2 delay, 3D flux, and a single-pole passive response. "
            "The focusing/shielding and full Kramers-Kronig statements are "
            "outside this certificate."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
