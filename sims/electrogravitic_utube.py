#!/usr/bin/env python3
"""Electrogravitic U-tube: a vertical z-potential model with time.

A liquid-metal U-tube is the movable inner electrode of a vertical coaxial
capacitor. The active-arm level z is the model's vertical coordinate; the other
arm moves by -z. The gravitational potential is rho g A z^2, the linear limit
of E = mgh. The conventional electrostatic force shifts the level; the model
also records the GR mass-energy baseline and a dimensionless coupling kappa
between the EM energy and the gravitational charge.

The U-tube is a clean conventional electrostatic level actuator. The broad
electrogravitic coupling is an open hypothesis: kappa = +1 is the standard GR
mass-energy baseline and adds weight; lift requires a negative kappa. The
signed target kappa_* is reported for the liquid-metal media. The current
`electrogravitics` assessment is provisional; this page states the measurement
that would revise it and does not move a claim status.

This is a model calculation, not a measurement. Liquid-metal properties are
declared model parameters, not sourced empirical data. The electrolyte
comparison is screened/EHD and is flagged invalid for the simple capacitance
model.
"""

from __future__ import annotations

import argparse
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

from sims.common import EPS0, INK, MU0, C, save_figure, save_json

G = 6.67430e-11
G_EARTH = 9.80665

RHO_GALINSTAN = 6440.0
SIGMA_GALINSTAN = 3.46e6
RHO_MERCURY = 13534.0
SIGMA_MERCURY = 1.04e6
RHO_SODIUM = 927.0
SIGMA_SODIUM = 2.1e7
RHO_SEAWATER = 1025.0
SIGMA_SEAWATER = 4.0
EPS_R_WATER = 80.0

AREA = 1.0e-4
LENGTH = 0.2
INNER_RADIUS = math.sqrt(AREA / math.pi)
OUTER_RADIUS = 2.0 * INNER_RADIUS
EPS_R_GAP = 2.0
Z_STAR = 0.02
C0 = 0.0
DAMPING_RATIO = 0.005
C_GRADIENT = 2.0 * math.pi * EPS0 * EPS_R_GAP / math.log(OUTER_RADIUS / INNER_RADIUS)

MEDIA = (
    {
        "name": "Galinstan",
        "density": RHO_GALINSTAN,
        "conductivity": SIGMA_GALINSTAN,
        "valid": True,
        "note": "declared properties; oxide skin not modeled",
    },
    {
        "name": "Mercury",
        "density": RHO_MERCURY,
        "conductivity": SIGMA_MERCURY,
        "valid": True,
        "note": "declared properties; toxicity handling not modeled",
    },
    {
        "name": "Sodium",
        "density": RHO_SODIUM,
        "conductivity": SIGMA_SODIUM,
        "valid": True,
        "note": "declared properties; reactivity handling not modeled",
    },
    {
        "name": "Seawater",
        "density": RHO_SEAWATER,
        "conductivity": SIGMA_SEAWATER,
        "valid": False,
        "note": "screened/EHD; the simple capacitance model is invalid",
    },
)


def coaxial_capacitance_gradient(
    inner_radius: float,
    outer_radius: float,
    relative_permittivity: float = EPS_R_GAP,
) -> float:
    """Capacitance per unit liquid level, c = 2 pi eps0 eps_r / ln(b/a)."""
    return 2.0 * math.pi * EPS0 * relative_permittivity / math.log(outer_radius / inner_radius)


def utube_mass(density: float, area: float = AREA, length: float = LENGTH) -> float:
    """Liquid mass M = rho A L."""
    return density * area * length


def utube_gravitational_energy(
    height: np.ndarray | float,
    density: float,
    area: float = AREA,
    gravity: float = G_EARTH,
) -> np.ndarray | float:
    """U-tube gravitational potential rho g A z^2."""
    value = density * gravity * area * np.asarray(height, dtype=float) ** 2
    return float(value) if np.ndim(value) == 0 else value


def utube_restoring_force(
    height: np.ndarray | float,
    density: float,
    area: float = AREA,
    gravity: float = G_EARTH,
) -> np.ndarray | float:
    """U-tube restoring force -2 rho g A z."""
    value = -2.0 * density * gravity * area * np.asarray(height, dtype=float)
    return float(value) if np.ndim(value) == 0 else value


def electrostatic_force(voltage: float, capacitance_gradient: float = C_GRADIENT) -> float:
    """Force at fixed voltage, F_E = 1/2 V^2 c."""
    return 0.5 * voltage**2 * capacitance_gradient


def electrostatic_energy(
    voltage: float,
    height: float,
    capacitance_gradient: float = C_GRADIENT,
    fixed_capacitance: float = C0,
) -> float:
    """Electrostatic energy 1/2 (C0 + c z) V^2."""
    return 0.5 * (fixed_capacitance + capacitance_gradient * height) * voltage**2


def equilibrium_height(
    voltage: float,
    density: float,
    capacitance_gradient: float = C_GRADIENT,
    area: float = AREA,
    gravity: float = G_EARTH,
) -> float:
    """Equilibrium level z_* = V^2 c / (4 rho g A)."""
    return voltage**2 * capacitance_gradient / (4.0 * density * gravity * area)


def required_voltage(
    height: float,
    density: float,
    capacitance_gradient: float = C_GRADIENT,
    area: float = AREA,
    gravity: float = G_EARTH,
) -> float:
    """Voltage that shifts the level to height z: V = sqrt(4 rho g A z / c)."""
    return math.sqrt(4.0 * density * gravity * area * height / capacitance_gradient)


def natural_frequency(length: float = LENGTH, gravity: float = G_EARTH) -> float:
    """U-tube natural frequency omega0 = sqrt(2 g / L)."""
    return math.sqrt(2.0 * gravity / length)


def damping_coefficient(
    mass: float,
    damping_ratio: float = DAMPING_RATIO,
    length: float = LENGTH,
) -> float:
    """Damping gamma = 2 M omega0 zeta."""
    return 2.0 * mass * natural_frequency(length) * damping_ratio


def effective_potential(
    height: np.ndarray | float,
    voltage: float,
    density: float,
    capacitance_gradient: float = C_GRADIENT,
    area: float = AREA,
    gravity: float = G_EARTH,
    fixed_capacitance: float = C0,
) -> np.ndarray | float:
    """Mechanical potential rho g A z^2 - 1/2 (C0 + c z) V^2 at fixed voltage."""
    z = np.asarray(height, dtype=float)
    value = (
        density * gravity * area * z**2
        - 0.5 * (fixed_capacitance + capacitance_gradient * z) * voltage**2
    )
    return float(value) if value.ndim == 0 else value


def damped_trajectory(
    voltage: float,
    density: float,
    damping_ratio: float = DAMPING_RATIO,
    length: float = LENGTH,
    area: float = AREA,
    capacitance_gradient: float = C_GRADIENT,
    periods: float = 4.0,
    samples: int = 2001,
) -> dict[str, np.ndarray]:
    """Solve M z'' = -2 rho g A z + 1/2 V^2 c - gamma z' from rest."""
    mass = utube_mass(density, area, length)
    omega = natural_frequency(length)
    gamma = damping_coefficient(mass, damping_ratio, length)
    force = electrostatic_force(voltage, capacitance_gradient)
    stiffness = 2.0 * density * G_EARTH * area
    duration = periods * 2.0 * math.pi / omega
    t_eval = np.linspace(0.0, duration, samples)

    def derivatives(_time: float, state: np.ndarray) -> list[float]:
        z, zdot = state
        return [zdot, (-stiffness * z + force - gamma * zdot) / mass]

    solution = solve_ivp(
        derivatives,
        (0.0, duration),
        [0.0, 0.0],
        t_eval=t_eval,
        method="DOP853",
        rtol=1e-10,
        atol=1e-12,
    )
    return {"t": solution.t, "z": solution.y[0], "zdot": solution.y[1]}


def em_equivalent_mass(energy: float) -> float:
    """Equivalent mass M_E = U_E / c^2."""
    return energy / C**2


def fractional_weight_shift(energy: float, mass: float) -> float:
    """GR baseline fractional weight shift U_E / (M c^2)."""
    return energy / (mass * C**2)


def required_coupling(mass: float, energy: float) -> float:
    """Signed kappa for zero gravitational mass: -M c^2 / U_E."""
    return -mass * C**2 / energy


def material_independent_coupling(
    length: float,
    capacitance_gradient: float,
    height: float,
    gravity: float = G_EARTH,
) -> float:
    """kappa_* = -L c^2 / (2 g z^2), independent of the medium."""
    return -length * C**2 / (2.0 * gravity * height**2)


def peak_field(voltage: float, inner_radius: float, outer_radius: float) -> float:
    """Peak field at the inner conductor, E = V / (a ln(b/a))."""
    return voltage / (inner_radius * math.log(outer_radius / inner_radius))


def meniscus_pressure_ratio(inner_radius: float, outer_radius: float) -> float:
    """Peak electrostatic pressure divided by the mean driving pressure."""
    return 1.0 / (2.0 * math.log(outer_radius / inner_radius))


def metric_perturbation(energy: float, radius: float) -> float:
    """Dimensionless h00 = 2 G U_E / (c^4 r)."""
    return 2.0 * G * energy / (C**4 * radius)


def schwarzschild_radius(energy: float) -> float:
    """Schwarzschild radius of the equivalent mass, 2 G U_E / c^4."""
    return 2.0 * G * energy / C**4


def scalar_source_integral(energy: float) -> dict[str, float]:
    """Static source S = -U_E and the F^2 volume integral 4 mu0 S."""
    source = -energy
    return {"source_j": source, "f2_integral_t2_m3": 4.0 * MU0 * source}


def algebraic_certificate() -> dict[str, float]:
    """Residuals of the geometry, U-tube, equilibrium, coupling, and metric identities."""
    density = RHO_GALINSTAN
    mass = utube_mass(density)
    voltage = required_voltage(Z_STAR, density)
    field_energy = electrostatic_energy(voltage, Z_STAR)
    grav_energy = utube_gravitational_energy(Z_STAR, density)
    acceleration = 2.0 * density * G_EARTH * AREA * Z_STAR
    kappa = required_coupling(mass, field_energy)
    kappa_formula = material_independent_coupling(LENGTH, C_GRADIENT, Z_STAR)
    peak = peak_field(voltage, INNER_RADIUS, OUTER_RADIUS)
    pressure = meniscus_pressure_ratio(INNER_RADIUS, OUTER_RADIUS)
    metric = metric_perturbation(field_energy, 0.1)
    radius = schwarzschild_radius(field_energy)
    return {
        "geometry_residual_m2": AREA - math.pi * INNER_RADIUS**2,
        "capacitance_residual_f_m": C_GRADIENT
        - coaxial_capacitance_gradient(INNER_RADIUS, OUTER_RADIUS),
        "force_balance_residual_n": acceleration - electrostatic_force(voltage),
        "energy_identity_residual_j": field_energy - 2.0 * grav_energy,
        "kappa_identity_residual": kappa - kappa_formula,
        "peak_field_residual_v_m": peak
        - voltage / (INNER_RADIUS * math.log(OUTER_RADIUS / INNER_RADIUS)),
        "pressure_ratio_residual": pressure - 1.0 / (2.0 * math.log(OUTER_RADIUS / INNER_RADIUS)),
        "metric_identity_residual": metric - radius / 0.1,
    }


def _medium_row(
    name: str, density: float, conductivity: float, valid: bool, note: str
) -> dict[str, object]:
    mass = utube_mass(density)
    voltage = required_voltage(Z_STAR, density)
    field_energy = electrostatic_energy(voltage, Z_STAR)
    grav_energy = utube_gravitational_energy(Z_STAR, density)
    kappa = required_coupling(mass, field_energy) if valid else None
    return {
        "name": name,
        "density_kg_m3": density,
        "conductivity_s_m": conductivity,
        "mass_kg": mass,
        "voltage_v": voltage,
        "field_energy_j": field_energy,
        "gravitational_energy_j": grav_energy,
        "fractional_weight_shift": fractional_weight_shift(field_energy, mass),
        "kappa_star": kappa,
        "peak_field_v_m": peak_field(voltage, INNER_RADIUS, OUTER_RADIUS),
        "valid_simple_capacitance": valid,
        "note": note,
    }


def build_result() -> dict[str, object]:
    """Deterministic model summary."""
    primary = _medium_row(
        "Galinstan",
        RHO_GALINSTAN,
        SIGMA_GALINSTAN,
        True,
        "declared properties; oxide skin not modeled",
    )
    mercury = _medium_row(
        "Mercury", RHO_MERCURY, SIGMA_MERCURY, True, "declared properties; toxicity not modeled"
    )
    sodium = _medium_row(
        "Sodium", RHO_SODIUM, SIGMA_SODIUM, True, "declared properties; reactivity not modeled"
    )
    seawater = _medium_row(
        "Seawater",
        RHO_SEAWATER,
        SIGMA_SEAWATER,
        False,
        "screened/EHD; simple capacitance invalid",
    )

    pressure = meniscus_pressure_ratio(INNER_RADIUS, OUTER_RADIUS)
    low_field_ratio = meniscus_pressure_ratio(INNER_RADIUS, 4.0 * INNER_RADIUS)
    low_gradient = coaxial_capacitance_gradient(INNER_RADIUS, 4.0 * INNER_RADIUS)
    low_voltage = required_voltage(Z_STAR, RHO_GALINSTAN, low_gradient)
    peak = float(primary["peak_field_v_m"])
    low_field = peak_field(low_voltage, INNER_RADIUS, 4.0 * INNER_RADIUS)
    trajectory = damped_trajectory(float(primary["voltage_v"]), RHO_GALINSTAN)
    field_energy = float(primary["field_energy_j"])
    mass = float(primary["mass_kg"])
    kappa = float(primary["kappa_star"])
    scalar = scalar_source_integral(field_energy)
    certificate = algebraic_certificate()

    checks = {
        "geometry_consistent": abs(certificate["geometry_residual_m2"]) < 1e-12,
        "capacitance_consistent": abs(certificate["capacitance_residual_f_m"]) < 1e-20,
        "force_balance": abs(certificate["force_balance_residual_n"]) < 1e-9,
        "energy_identity": abs(certificate["energy_identity_residual_j"]) < 1e-15,
        "kappa_identity": abs(certificate["kappa_identity_residual"]) < 1e6,
        "peak_field_identity": abs(certificate["peak_field_residual_v_m"]) < 1e-6,
        "pressure_ratio_identity": abs(certificate["pressure_ratio_residual"]) < 1e-12,
        "metric_identity": abs(certificate["metric_identity_residual"]) < 1e-50,
        "kappa_material_independent": abs(kappa - float(mercury["kappa_star"])) < 1e-9 * abs(kappa)
        and abs(kappa - float(sodium["kappa_star"])) < 1e-9 * abs(kappa),
        "peak_field_below_30_mv_m": peak < 3.0e7,
        "metric_negligible": metric_perturbation(field_energy, 0.1) < 1e-40,
        "scalar_source_negative": scalar["source_j"] < 0.0,
        "electrolyte_flagged": not bool(seawater["valid_simple_capacitance"]),
    }

    return {
        "geometry": {
            "area_m2": AREA,
            "length_m": LENGTH,
            "inner_radius_m": INNER_RADIUS,
            "outer_radius_m": OUTER_RADIUS,
            "inner_outer_ratio": OUTER_RADIUS / INNER_RADIUS,
            "gap_relative_permittivity": EPS_R_GAP,
            "capacitance_gradient_f_m": C_GRADIENT,
            "fixed_capacitance_f": C0,
            "target_height_m": Z_STAR,
            "damping_ratio": DAMPING_RATIO,
            "natural_frequency_s": natural_frequency(LENGTH),
        },
        "media": [primary, mercury, sodium, seawater],
        "primary": primary,
        "baseline": {
            "equivalent_mass_kg": em_equivalent_mass(field_energy),
            "fractional_weight_shift": fractional_weight_shift(field_energy, mass),
            "schwarzschild_radius_m": schwarzschild_radius(field_energy),
            "metric_perturbation_at_0_1_m": metric_perturbation(field_energy, 0.1),
        },
        "coupling": {
            "kappa_star": kappa,
            "lift_requires": "kappa < kappa_star (negative)",
            "material_independent_formula": material_independent_coupling(
                LENGTH, C_GRADIENT, Z_STAR
            ),
        },
        "field": {
            "peak_field_v_m": peak,
            "pressure_ratio": pressure,
            "lower_field_peak_v_m": low_field,
            "lower_field_pressure_ratio": low_field_ratio,
            "recommended_ratio": 4.0,
        },
        "trajectory": {
            "z_final_m": float(trajectory["z"][-1]),
            "z_max_m": float(np.max(trajectory["z"])),
            "z_min_m": float(np.min(trajectory["z"])),
            "duration_s": float(trajectory["t"][-1]),
        },
        "scalar": scalar,
        "checks": checks,
        "scope": (
            "Model calculation, not a measurement. Liquid-metal properties are "
            "declared model parameters; the electrolyte is screened/EHD and "
            "flagged invalid for the simple capacitance model."
        ),
        "interpretation": (
            "The U-tube is a conventional electrostatic level actuator. The GR "
            "mass-energy baseline is a fractional weight shift of order 1e-19. "
            "The broad electrogravitic coupling for lift is kappa_star ~ -2.3e18. "
            "The current claim assessment is provisional; the revision path is a "
            "replicated residual force correlated with the EM energy."
        ),
    }


def plot_result(result: dict[str, object], outdir: Path) -> None:
    """Write the four-panel summary figure."""
    geometry = result["geometry"]
    primary = result["primary"]
    voltage_star = float(primary["voltage_v"])
    density = RHO_GALINSTAN
    capacitance_gradient = float(geometry["capacitance_gradient_f_m"])
    target = float(geometry["target_height_m"])

    fig, axes = plt.subplots(2, 2, figsize=(9, 7))

    for fraction, color in [(0.0, "tab:gray"), (0.5, "tab:blue"), (1.0, INK), (1.5, "tab:red")]:
        trajectory = damped_trajectory(fraction * voltage_star, density)
        axes[0, 0].plot(trajectory["t"], trajectory["z"] * 1000.0, color=color, linewidth=1.6)
    axes[0, 0].set_title("Level control z(t)")
    axes[0, 0].set_xlabel("time (s)")
    axes[0, 0].set_ylabel("z (mm)")
    axes[0, 0].grid(True, alpha=0.25)

    heights = np.linspace(0.001, 0.1, 240)
    for row, dashed in [
        (result["media"][0], False),
        (result["media"][1], False),
        (result["media"][2], False),
        (result["media"][3], True),
    ]:
        voltage = np.sqrt(
            4.0 * float(row["density_kg_m3"]) * G_EARTH * AREA * heights / capacitance_gradient
        )
        axes[0, 1].plot(
            heights * 1000.0,
            voltage / 1000.0,
            label=str(row["name"]),
            linestyle="--" if dashed else "-",
            linewidth=1.8,
        )
    axes[0, 1].set_title("Voltage for a level shift")
    axes[0, 1].set_xlabel("z (mm)")
    axes[0, 1].set_ylabel("V* (kV)")
    axes[0, 1].grid(True, alpha=0.25)
    axes[0, 1].legend(fontsize=8)

    heights = np.logspace(-3, -1, 240)
    kappa_line = np.abs(LENGTH * C**2 / (2.0 * G_EARTH * heights**2))
    axes[1, 0].loglog(heights * 1000.0, kappa_line, color=INK, linewidth=2)
    axes[1, 0].axhline(1.0, color="tab:red", linestyle="--", linewidth=1)
    axes[1, 0].axvline(target * 1000.0, color="tab:gray", linestyle=":", linewidth=1)
    axes[1, 0].set_title("Required coupling")
    axes[1, 0].set_xlabel("z (mm)")
    axes[1, 0].set_ylabel("|kappa*|")
    axes[1, 0].text(
        target * 1000.0 * 1.2,
        1e17,
        "tabletop",
        fontsize=8,
        rotation=90,
        color=INK,
    )
    axes[1, 0].grid(True, which="both", alpha=0.25)

    heights = np.linspace(0.0, 0.06, 320)
    for fraction, color in [(0.0, "tab:gray"), (0.5, "tab:blue"), (1.0, INK), (1.5, "tab:red")]:
        potential = effective_potential(heights, fraction * voltage_star, density)
        axes[1, 1].plot(
            heights * 1000.0,
            (potential - np.min(potential)) * 1000.0,
            color=color,
            linewidth=1.6,
        )
    axes[1, 1].set_title("Effective potential")
    axes[1, 1].set_xlabel("z (mm)")
    axes[1, 1].set_ylabel("U_eff - min (mJ)")
    axes[1, 1].grid(True, alpha=0.25)

    save_figure(fig, outdir / "electrogravitic_utube.png")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--outdir", type=Path, default=Path("artifacts/electrogravitic_utube"))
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
