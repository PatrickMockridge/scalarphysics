#!/usr/bin/env python3
"""Rotating-electrolyte waterspout model.

The model has three channels and two lift ceilings. The eddy-current channel is
the Lenz reference: a conductor with a closed current path obeys F = -k v and
heats by Joule dissipation. A waterspout in Earth's uniform field has no return
path, so the induced charges separate until E = -v x B and the steady current
vanishes; the closed-path law is an upper bound, not a vortex mechanism.

The separation channel is real inside the electrolyte. For a binary Na/Cl
electrolyte with bulk charge neutrality, the centrifugal field produces a
static radial electric field, a bulk charge density, and a small self magnetic
field. A coherent column converts this into a bulk field of order a millivolt;
a spray of spherical droplets is a spherical capacitor with zero external field,
so the coherent column is the ceiling and the spray suppression is the
realistic result.

The frame-dragging channel is the only gravitational one. The model uses the
same order-of-magnitude Lense-Thirring convention as
``sims.kozyrev_causal.frame_dragging`` and reports the angular momentum required
for a/g = 1.

This is a model calculation, not a measurement and not a claim. Every number is
conditional on the stated geometry, the binary-electrolyte assumption, and the
order-of-magnitude frame-dragging convention.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from sims.common import EPS0, INK, MU0, C, save_figure, save_json

G = 6.67430e-11
G_EARTH = 9.80665
K_B = 1.380649e-23
E_CHARGE = 1.602176634e-19
ATOMIC_MASS = 1.66053906660e-27

RHO_SEAWATER = 1025.0
RHO_AIR = 1.225
RHO_COPPER = 8960.0
SIGMA_SEAWATER = 4.0
SIGMA_COPPER = 5.96e7
B_EARTH = 5.0e-5
B_LAB = 1.0
EPS_R_WATER = 80.0
T_K = 300.0
ION_DENSITY = 6.0e26
E_BREAKDOWN = 3.0e6

RADIUS = 100.0
HEIGHT = 1000.0
CORE_RADIUS = 10.0
OMEGA_CORE = 10.0

M_NA = 22.99 * ATOMIC_MASS
M_CL = 35.45 * ATOMIC_MASS
DELTA_M_BARE = M_NA - M_CL
SUM_M_BARE = M_NA + M_CL
DELTA_M_REALISTIC = -0.5e-26
SUM_M_REALISTIC = 6.9e-26

SPRAY_FRACTION = 1e-6
DROPLET_RADIUS = 1e-4
DROPLET_SPIN_RATIO = 0.5

COPPER_BALL_RADIUS = 0.005
COPPER_SPEED = 1.0
LAB_RADIUS = 0.1
LAB_OMEGA = 1.0e4
ELECTRODE_GAP = 100.0
ION_MOBILITY = 2.0e-4


def rankine_velocity(
    r: np.ndarray | float,
    radius: float,
    core_radius: float,
    omega_core: float,
) -> np.ndarray | float:
    """Azimuthal velocity of a Rankine vortex: solid-body core, free vortex outside."""
    rr = np.asarray(r, dtype=float)
    core = omega_core * rr
    outer = omega_core * core_radius**2 / np.maximum(rr, 1e-30)
    velocity = np.where(rr <= core_radius, core, outer)
    return float(velocity) if velocity.ndim == 0 else velocity


def rankine_angular_momentum(
    radius: float,
    height: float,
    core_radius: float,
    omega_core: float,
    density: float,
) -> float:
    """Angular momentum of a Rankine vortex column."""
    return (
        math.pi
        * density
        * height
        * omega_core
        * core_radius**2
        * (radius**2 - core_radius**2 / 2.0)
    )


def rankine_pressure_drop(
    radius: float,
    core_radius: float,
    omega_core: float,
    density: float,
) -> float:
    """Pressure deficit from the outer radius to the axis."""
    return 0.5 * density * omega_core**2 * core_radius**2 * (2.0 - core_radius**2 / radius**2)


def local_centripetal_acceleration(
    r: np.ndarray | float,
    radius: float,
    core_radius: float,
    omega_core: float,
) -> np.ndarray | float:
    """Local v_phi^2 / r for the Rankine profile."""
    rr = np.asarray(r, dtype=float)
    velocity = rankine_velocity(rr, radius, core_radius, omega_core)
    acceleration = np.where(rr > 0.0, velocity**2 / np.maximum(rr, 1e-30), 0.0)
    return float(acceleration) if acceleration.ndim == 0 else acceleration


def eddy_drag_coefficient(sigma: float, b_field: float, volume: float) -> float:
    """Lumped closed-path drag coefficient k = sigma B^2 V."""
    return sigma * b_field**2 * volume


def terminal_velocity(mass: float, drag_coefficient: float, gravity: float = G_EARTH) -> float:
    """Terminal velocity of a linear eddy brake."""
    return mass * gravity / drag_coefficient


def eddy_time_constant(mass: float, drag_coefficient: float) -> float:
    """Time constant tau = m / k."""
    return mass / drag_coefficient


def eddy_velocity(time: np.ndarray | float, v_terminal: float, tau: float) -> np.ndarray | float:
    """Velocity of a linear eddy brake released from rest."""
    value = v_terminal * (1.0 - np.exp(-np.asarray(time, dtype=float) / tau))
    return float(value) if np.ndim(value) == 0 else value


def magnetic_reynolds_number(sigma: float, velocity: float, length: float) -> float:
    """Magnetic Reynolds number Rm = mu0 sigma v L."""
    return MU0 * sigma * velocity * length


def ambipolar_field(
    r: np.ndarray | float,
    delta_m: float,
    omega: float,
) -> np.ndarray | float:
    """Signed radial sedimentation field for a solid-body rotation.

    ``delta_m`` is the signed buoyant mass difference m_+ - m_-. For Na+ and
    Cl-, delta_m is negative and the field is positive (outward).
    """
    rr = np.asarray(r, dtype=float)
    field = -delta_m * omega**2 * rr / (2.0 * E_CHARGE)
    return float(field) if field.ndim == 0 else field


def ambipolar_field_rankine(
    r: np.ndarray | float,
    radius: float,
    core_radius: float,
    omega_core: float,
    delta_m: float,
) -> np.ndarray | float:
    """Signed sedimentation field for the Rankine profile."""
    acceleration = local_centripetal_acceleration(r, radius, core_radius, omega_core)
    return -delta_m * acceleration / (2.0 * E_CHARGE)


def sedimentation_potential(
    radius: float,
    core_radius: float,
    omega_core: float,
    delta_m: float,
) -> float:
    """Magnitude of the potential difference across the Rankine column."""
    return (
        abs(delta_m)
        * omega_core**2
        * core_radius**2
        * (2.0 - core_radius**2 / radius**2)
        / (4.0 * E_CHARGE)
    )


def poisson_charge_density(
    delta_m: float,
    omega: float,
    relative_permittivity: float = EPS_R_WATER,
    free: bool = True,
) -> float:
    """Signed bulk charge density; free charge in the dielectric by default."""
    factor = relative_permittivity if free else 1.0
    return -factor * EPS0 * delta_m * omega**2 / E_CHARGE


def debye_length(
    ion_density: float = ION_DENSITY,
    temperature: float = T_K,
    relative_permittivity: float = EPS_R_WATER,
) -> float:
    """Debye screening length of the binary electrolyte."""
    return math.sqrt(
        relative_permittivity * EPS0 * K_B * temperature / (2.0 * E_CHARGE**2 * ion_density)
    )


def self_magnetic_field(
    r: np.ndarray | float, radius: float, rho_q: float, omega: float
) -> np.ndarray | float:
    """Self field of a uniformly charged rotating cylinder."""
    rr = np.asarray(r, dtype=float)
    field = MU0 * rho_q * omega * (radius**2 - rr**2) / 2.0
    return float(field) if field.ndim == 0 else field


def self_magnetic_field_rankine(
    r: np.ndarray | float,
    radius: float,
    core_radius: float,
    omega_core: float,
    delta_m: float,
) -> np.ndarray | float:
    """Self field of the rotating Rankine charge distribution.

    The core carries the sedimentation charge density; outside the core the
    density falls as 1/r^4 and the current as 1/r^5. The field is the integral
    of the azimuthal current from r to the outer radius.
    """
    rr = np.asarray(r, dtype=float)
    rho_core = poisson_charge_density(delta_m, omega_core, free=True)
    core_part = 0.5 * (1.0 - np.minimum(rr, core_radius) ** 2 / core_radius**2)
    outer_part = 0.25 * (1.0 - core_radius**4 / radius**4) * np.where(rr <= core_radius, 1.0, 0.0)
    tail = 0.25 * (core_radius**4 / np.maximum(rr, 1e-30) ** 4 - core_radius**4 / radius**4)
    bracket = np.where(rr <= core_radius, core_part + outer_part, tail)
    field = MU0 * rho_core * omega_core * core_radius**2 * bracket
    return float(field) if field.ndim == 0 else field


def spray_suppression(
    fraction: float,
    droplet_radius: float,
    radius: float,
    droplet_spin_ratio: float,
) -> float:
    """Aligned-dipole upper bound on the spray's coherent bulk field."""
    return 2.0 * fraction * (droplet_radius / radius) ** 2 * droplet_spin_ratio**2


def lense_thirring_rate(angular_momentum: float, r: float) -> float:
    """Order-of-magnitude Lense-Thirring rate Omega_LT = G J / (c^2 r^3)."""
    return G * angular_momentum / (C**2 * r**3)


def frame_dragging_acceleration(angular_momentum: float, r: float, velocity: float) -> float:
    """Order-of-magnitude gravitomagnetic acceleration a = Omega_LT v."""
    return lense_thirring_rate(angular_momentum, r) * velocity


def required_angular_momentum(r: float, velocity: float, gravity: float = G_EARTH) -> float:
    """Angular momentum that gives a/g = 1 at radius r and speed v."""
    return gravity * C**2 * r**3 / (G * velocity)


def breakdown_charge(radius: float, field: float = E_BREAKDOWN) -> float:
    """Charge at which the surface field reaches the air-breakdown field."""
    return 4.0 * math.pi * EPS0 * radius**2 * field


def external_lift_ratio(
    charge: float, e_field: float, mass: float, gravity: float = G_EARTH
) -> float:
    """Electrostatic lift ratio Q E / (M g)."""
    return charge * e_field / (mass * gravity)


def ehd_thrust(current: float, gap: float, mobility: float) -> float:
    """Order-of-magnitude electrohydrodynamic ion-wind thrust F = I d / mu."""
    return current * gap / mobility


def required_ehd_current(
    mass: float,
    gap: float,
    mobility: float,
    gravity: float = G_EARTH,
) -> float:
    """Ion current that would produce thrust equal to the weight."""
    return mass * gravity * mobility / gap


def field_energy_core(
    core_radius: float,
    height: float,
    omega_core: float,
    delta_m: float,
    relative_permittivity: float = 1.0,
) -> float:
    """Exact electrostatic energy of E proportional to r over the core volume."""
    amplitude = abs(delta_m) * omega_core**2 / (2.0 * E_CHARGE)
    return math.pi / 4.0 * relative_permittivity * EPS0 * amplitude**2 * height * core_radius**4


def field_energy_upper(
    core_radius: float,
    height: float,
    omega_core: float,
    delta_m: float,
    relative_permittivity: float = 1.0,
) -> float:
    """Uniform-field upper bound 1/2 eps E^2 V using the core-edge field."""
    edge_field = abs(delta_m) * omega_core**2 * core_radius / (2.0 * E_CHARGE)
    volume = math.pi * core_radius**2 * height
    return 0.5 * relative_permittivity * EPS0 * edge_field**2 * volume


def scalar_source_integral(field_energy_vacuum: float) -> dict[str, float]:
    """Static source S = U_B - U_E and the F^2 volume integral 4 mu0 S."""
    source = -field_energy_vacuum
    return {"source_j": source, "f2_integral_t2_m3": 4.0 * MU0 * source}


def algebraic_certificate() -> dict[str, float]:
    """Residuals of the eddy, Rankine, ambipolar, and frame-dragging identities."""
    r = 5.0
    omega = OMEGA_CORE
    delta_m = DELTA_M_BARE
    sum_m = SUM_M_BARE
    field = float(ambipolar_field(r, delta_m, omega))
    density = math.exp(sum_m * omega**2 * r**2 / (4.0 * K_B * T_K))
    density_derivative = density * sum_m * omega**2 * r / (2.0 * K_B * T_K)
    plus_residual = K_B * T_K * density_derivative / density - (
        E_CHARGE * field + M_NA * omega**2 * r
    )
    minus_residual = K_B * T_K * density_derivative / density - (
        -E_CHARGE * field + M_CL * omega**2 * r
    )

    core_residual = float(
        rankine_velocity(CORE_RADIUS * (1 - 1e-12), RADIUS, CORE_RADIUS, OMEGA_CORE)
        - rankine_velocity(CORE_RADIUS * (1 + 1e-12), RADIUS, CORE_RADIUS, OMEGA_CORE)
    )
    pressure_numeric = 0.0
    samples = 2000
    for index in range(samples):
        r_mid = RADIUS * (index + 0.5) / samples
        velocity = float(rankine_velocity(r_mid, RADIUS, CORE_RADIUS, OMEGA_CORE))
        pressure_numeric += RHO_AIR * velocity**2 / r_mid * (RADIUS / samples)
    pressure_residual = pressure_numeric - rankine_pressure_drop(
        RADIUS, CORE_RADIUS, OMEGA_CORE, RHO_AIR
    )

    required = required_angular_momentum(CORE_RADIUS, OMEGA_CORE * CORE_RADIUS)
    unity_ratio = (
        frame_dragging_acceleration(required, CORE_RADIUS, OMEGA_CORE * CORE_RADIUS) / G_EARTH
    )

    return {
        "ambipolar_plus_residual": plus_residual,
        "ambipolar_minus_residual": minus_residual,
        "rankine_continuity_residual": core_residual,
        "rankine_pressure_residual_pa": pressure_residual,
        "frame_dragging_unity_residual": unity_ratio - 1.0,
    }


def build_result() -> dict[str, object]:
    """Deterministic model summary."""
    volume = math.pi * RADIUS**2 * HEIGHT
    v_max = OMEGA_CORE * CORE_RADIUS

    copper_volume = 4.0 / 3.0 * math.pi * COPPER_BALL_RADIUS**3
    copper_mass = RHO_COPPER * copper_volume
    copper_k = eddy_drag_coefficient(SIGMA_COPPER, B_LAB, copper_volume)
    copper_tau = eddy_time_constant(copper_mass, copper_k)
    copper_vt = terminal_velocity(copper_mass, copper_k)
    copper_rm = magnetic_reynolds_number(SIGMA_COPPER, COPPER_SPEED, 2 * COPPER_BALL_RADIUS)

    seawater_mass = RHO_SEAWATER * volume
    seawater_k = eddy_drag_coefficient(SIGMA_SEAWATER, B_EARTH, volume)
    seawater_tau = eddy_time_constant(seawater_mass, seawater_k)
    seawater_vt = terminal_velocity(seawater_mass, seawater_k)
    seawater_rm = magnetic_reynolds_number(SIGMA_SEAWATER, v_max, CORE_RADIUS)

    field = float(
        ambipolar_field_rankine(CORE_RADIUS, RADIUS, CORE_RADIUS, OMEGA_CORE, DELTA_M_BARE)
    )
    potential = sedimentation_potential(RADIUS, CORE_RADIUS, OMEGA_CORE, DELTA_M_BARE)
    rho_free = poisson_charge_density(DELTA_M_BARE, OMEGA_CORE, free=True)
    rho_total = poisson_charge_density(DELTA_M_BARE, OMEGA_CORE, free=False)
    lambda_d = debye_length()
    fractional_charge = abs(rho_free) / (E_CHARGE * ION_DENSITY)
    b_self_upper = abs(float(self_magnetic_field(0.0, RADIUS, rho_free, OMEGA_CORE)))
    b_self_rankine = abs(
        float(self_magnetic_field_rankine(0.0, RADIUS, CORE_RADIUS, OMEGA_CORE, DELTA_M_BARE))
    )
    lambda_charge = abs(DELTA_M_BARE) * v_max**2 / (4.0 * K_B * T_K)
    lambda_density = SUM_M_BARE * v_max**2 / (4.0 * K_B * T_K)

    spray_factor = spray_suppression(SPRAY_FRACTION, DROPLET_RADIUS, RADIUS, DROPLET_SPIN_RATIO)
    spray_potential = spray_factor * potential

    j_air = rankine_angular_momentum(RADIUS, HEIGHT, CORE_RADIUS, OMEGA_CORE, RHO_AIR)
    j_seawater = rankine_angular_momentum(RADIUS, HEIGHT, CORE_RADIUS, OMEGA_CORE, RHO_SEAWATER)
    omega_lt = lense_thirring_rate(j_seawater, CORE_RADIUS)
    frame_acceleration = frame_dragging_acceleration(j_seawater, CORE_RADIUS, v_max)
    a_over_g = frame_acceleration / G_EARTH
    a_over_g_air = frame_dragging_acceleration(j_air, CORE_RADIUS, v_max) / G_EARTH
    j_required = required_angular_momentum(CORE_RADIUS, v_max)
    enhancement = j_required / j_seawater
    enhancement_air = j_required / j_air

    free_charge_total = abs(rho_free) * volume
    q_breakdown = breakdown_charge(RADIUS)
    lift_ratio = external_lift_ratio(free_charge_total, 1e5, seawater_mass)
    lift_ratio_breakdown = external_lift_ratio(q_breakdown, 1e5, seawater_mass)
    ehd_current = required_ehd_current(seawater_mass, ELECTRODE_GAP, ION_MOBILITY)

    energy_core = field_energy_core(CORE_RADIUS, HEIGHT, OMEGA_CORE, DELTA_M_BARE)
    energy_core_upper = field_energy_upper(CORE_RADIUS, HEIGHT, OMEGA_CORE, DELTA_M_BARE)
    energy_medium = field_energy_core(
        CORE_RADIUS, HEIGHT, OMEGA_CORE, DELTA_M_BARE, relative_permittivity=EPS_R_WATER
    )
    scalar = scalar_source_integral(energy_core)

    pressure_air = rankine_pressure_drop(RADIUS, CORE_RADIUS, OMEGA_CORE, RHO_AIR)
    pressure_seawater = rankine_pressure_drop(RADIUS, CORE_RADIUS, OMEGA_CORE, RHO_SEAWATER)
    certificate = algebraic_certificate()

    checks = {
        "rankine_velocity_continuous": abs(certificate["rankine_continuity_residual"]) < 1e-9,
        "rankine_pressure_integral": abs(certificate["rankine_pressure_residual_pa"]) < 1.0,
        "ambipolar_equilibrium": abs(certificate["ambipolar_plus_residual"]) < 1e-9
        and abs(certificate["ambipolar_minus_residual"]) < 1e-9,
        "seawater_low_magnetic_reynolds": seawater_rm < 1.0,
        "copper_marginal_magnetic_reynolds": copper_rm < 1.0,
        "spray_suppressed": spray_factor < 1e-10,
        "self_field_below_earth": b_self_upper / B_EARTH < 1e-10,
        "frame_dragging_below_g": a_over_g < 1e-10,
        "frame_dragging_unity_reachable_by_required_j": abs(
            certificate["frame_dragging_unity_residual"]
        )
        < 1e-9,
        "scalar_source_is_negative": scalar["source_j"] < 0.0,
    }

    return {
        "parameters": {
            "radius_m": RADIUS,
            "height_m": HEIGHT,
            "core_radius_m": CORE_RADIUS,
            "core_angular_velocity_s": OMEGA_CORE,
            "v_max_m_s": v_max,
            "delta_m_kg": DELTA_M_BARE,
            "sum_m_kg": SUM_M_BARE,
        },
        "rankine": {
            "v_max_m_s": v_max,
            "pressure_drop_air_pa": pressure_air,
            "pressure_drop_seawater_pa": pressure_seawater,
            "angular_momentum_air_kg_m2_s": j_air,
            "angular_momentum_seawater_kg_m2_s": j_seawater,
        },
        "eddy": {
            "copper_volume_m3": copper_volume,
            "copper_mass_kg": copper_mass,
            "copper_drag_coefficient_kg_s": copper_k,
            "copper_tau_s": copper_tau,
            "copper_terminal_velocity_m_s": copper_vt,
            "copper_reynolds": copper_rm,
            "seawater_mass_kg": seawater_mass,
            "seawater_drag_coefficient_kg_s": seawater_k,
            "seawater_tau_s": seawater_tau,
            "seawater_formal_terminal_velocity_m_s": seawater_vt,
            "seawater_reynolds": seawater_rm,
            "vortex_uniform_field_null": True,
        },
        "separation": {
            "field_core_v_m": field,
            "field_magnitude_v_m": abs(field),
            "potential_v": potential,
            "rho_free_c_m3": rho_free,
            "rho_total_c_m3": rho_total,
            "rho_free_magnitude_c_m3": abs(rho_free),
            "debye_length_m": lambda_d,
            "fractional_charge": fractional_charge,
            "b_self_upper_t": b_self_upper,
            "b_self_rankine_t": b_self_rankine,
            "lambda_charge": lambda_charge,
            "lambda_density": lambda_density,
            "free_charge_total_c": free_charge_total,
        },
        "spray": {
            "fraction": SPRAY_FRACTION,
            "droplet_radius_m": DROPLET_RADIUS,
            "suppression": spray_factor,
            "potential_v": spray_potential,
            "spherical_external_field": 0.0,
        },
        "frame_dragging": {
            "omega_lt_rad_s": omega_lt,
            "acceleration_m_s2": frame_acceleration,
            "a_over_g": a_over_g,
            "a_over_g_air": a_over_g_air,
            "required_angular_momentum_kg_m2_s": j_required,
            "enhancement_seawater": enhancement,
            "enhancement_air": enhancement_air,
        },
        "lift": {
            "self_field_ratio": 0.0,
            "breakdown_charge_c": q_breakdown,
            "external_field_ratio": lift_ratio,
            "external_field_ratio_at_breakdown": lift_ratio_breakdown,
            "ehd_current_required_a": ehd_current,
        },
        "scalar": {
            "field_energy_core_j": energy_core,
            "field_energy_core_upper_j": energy_core_upper,
            "field_energy_medium_j": energy_medium,
            "source_j": scalar["source_j"],
            "f2_integral_t2_m3": scalar["f2_integral_t2_m3"],
        },
        "checks": checks,
        "scope": (
            "Model calculation, not a measurement. The numbers are conditional on "
            "the Rankine geometry, the binary-electrolyte assumption, and the "
            "order-of-magnitude Lense-Thirring convention."
        ),
        "interpretation": (
            "The coherent column is the millivolt ceiling; the spray is a spherical "
            "null; the eddy-current channel is a uniform-field null; the "
            "frame-dragging channel is the only gravitational one and is many "
            "orders short of unity even at the generous angular momentum."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    """Write the four-panel summary figure."""
    parameters = result["parameters"]
    radius = float(parameters["radius_m"])
    core_radius = float(parameters["core_radius_m"])
    omega_core = float(parameters["core_angular_velocity_s"])
    v_max = float(parameters["v_max_m_s"])
    separation = result["separation"]
    frame = result["frame_dragging"]

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))

    time = np.linspace(0.0, 5.0, 240)
    axes[0, 0].plot(time, 1.0 - np.exp(-time), color=INK, linewidth=2)
    axes[0, 0].set_title("Eddy brake: same law, different clock")
    axes[0, 0].set_xlabel("t / tau")
    axes[0, 0].set_ylabel("v / v_t")
    axes[0, 0].grid(True, alpha=0.25)
    axes[0, 0].text(
        2.1,
        0.35,
        "copper tau = 1.5e-4 s\nseawater tau = 1.0e11 s",
        fontsize=9,
        color=INK,
    )

    r_values = np.linspace(0.1, radius, 300)
    e_values = np.abs(
        ambipolar_field_rankine(r_values, radius, core_radius, omega_core, DELTA_M_BARE)
    )
    axes[0, 1].loglog(r_values, e_values, label="waterspout Rankine", linewidth=2)
    r_lab = np.linspace(1e-3, LAB_RADIUS, 300)
    e_lab = np.abs(ambipolar_field(r_lab, DELTA_M_BARE, LAB_OMEGA))
    axes[0, 1].loglog(r_lab, e_lab, label="lab centrifuge", linewidth=2)
    axes[0, 1].set_title("Sedimentation field")
    axes[0, 1].set_xlabel("r (m)")
    axes[0, 1].set_ylabel("|E_r| (V/m)")
    axes[0, 1].grid(True, which="both", alpha=0.25)
    axes[0, 1].legend(fontsize=8)

    labels = [
        "Rm seawater",
        "Lambda charge",
        "B_self / B_Earth",
        "a/g seawater",
        "a/g air",
        "external lift",
        "spray suppression",
        "J seawater / J required",
    ]
    values = [
        float(result["eddy"]["seawater_reynolds"]),
        float(separation["lambda_charge"]),
        float(separation["b_self_upper_t"]) / B_EARTH,
        float(frame["a_over_g"]),
        float(frame["a_over_g_air"]),
        float(result["lift"]["external_field_ratio"]),
        float(result["spray"]["suppression"]),
        1.0 / float(frame["enhancement_seawater"]),
    ]
    axes[1, 0].barh(labels, np.maximum(values, 1e-30), color=INK)
    axes[1, 0].set_xscale("log")
    axes[1, 0].set_title("Dimensionless ratios")
    axes[1, 0].set_xlabel("value")
    axes[1, 0].grid(True, which="both", axis="x", alpha=0.25)

    j_values = np.logspace(9, 30, 300)
    ratios = G * j_values * v_max / (C**2 * core_radius**3 * G_EARTH)
    axes[1, 1].loglog(j_values, ratios, color=INK, linewidth=2)
    axes[1, 1].axhline(1.0, color="tab:red", linestyle="--", linewidth=1)
    axes[1, 1].set_xlim(1e9, 3e29)
    axes[1, 1].set_ylim(1e-22, 10.0)
    for value, label in [
        (float(result["rankine"]["angular_momentum_air_kg_m2_s"]), "air"),
        (float(result["rankine"]["angular_momentum_seawater_kg_m2_s"]), "seawater"),
        (float(frame["required_angular_momentum_kg_m2_s"]), "required"),
    ]:
        axes[1, 1].axvline(value, color="tab:gray", linestyle=":", linewidth=1)
        axes[1, 1].text(value, 1e-21, label, fontsize=8, rotation=90, ha="center", va="bottom")
    axes[1, 1].set_title("Frame-dragging ceiling")
    axes[1, 1].set_xlabel("J (kg m^2/s)")
    axes[1, 1].set_ylabel("a / g")
    axes[1, 1].grid(True, which="both", alpha=0.25)

    save_figure(fig, outdir / "waterspout.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/waterspout"))
    parser.add_argument("--no-plot", action="store_true")
    args = parser.parse_args()

    result = build_result()
    args.outdir.mkdir(parents=True, exist_ok=True)
    save_json(args.outdir / "result.json", result)
    if args.quick:
        for key, value in result.items():
            if key not in {"interpretation", "scope"}:
                print(f"{key}: {value}")
    if not args.no_plot:
        plot_result(result, args.outdir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
