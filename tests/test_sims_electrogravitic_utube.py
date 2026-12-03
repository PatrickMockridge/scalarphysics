from __future__ import annotations

import math

import numpy as np
import pytest

from sims import electrogravitic_utube as eg


def test_geometry_is_consistent() -> None:
    assert eg.AREA == pytest.approx(math.pi * eg.INNER_RADIUS**2)
    assert eg.OUTER_RADIUS / eg.INNER_RADIUS == pytest.approx(2.0)
    assert eg.INNER_RADIUS == pytest.approx(5.6419e-3, rel=1e-4)


def test_coaxial_capacitance_per_length() -> None:
    expected = 2.0 * math.pi * eg.EPS0 * eg.EPS_R_GAP / math.log(2.0)
    assert eg.C_GRADIENT == pytest.approx(expected)
    assert eg.coaxial_capacitance_gradient(eg.INNER_RADIUS, eg.OUTER_RADIUS) == pytest.approx(
        eg.C_GRADIENT
    )


def test_utube_potential_and_restoring_force() -> None:
    z = 0.02
    energy = eg.utube_gravitational_energy(z, eg.RHO_GALINSTAN)
    force = eg.utube_restoring_force(z, eg.RHO_GALINSTAN)
    assert energy == pytest.approx(eg.RHO_GALINSTAN * eg.G_EARTH * eg.AREA * z**2)
    assert force == pytest.approx(-2.0 * eg.RHO_GALINSTAN * eg.G_EARTH * eg.AREA * z)
    gradient = (
        eg.utube_gravitational_energy(z + 1e-6, eg.RHO_GALINSTAN)
        - eg.utube_gravitational_energy(z - 1e-6, eg.RHO_GALINSTAN)
    ) / 2e-6
    assert force == pytest.approx(-gradient, rel=1e-9)


def test_equilibrium_voltage_and_level() -> None:
    rho = eg.RHO_GALINSTAN
    voltage = eg.required_voltage(0.02, rho)
    assert eg.equilibrium_height(voltage, rho) == pytest.approx(0.02)
    assert eg.required_voltage(0.08, rho) == pytest.approx(2.0 * voltage)
    assert eg.required_voltage(0.02, 4.0 * rho) == pytest.approx(2.0 * voltage)


def test_energy_identity_at_equilibrium() -> None:
    rho = eg.RHO_GALINSTAN
    voltage = eg.required_voltage(0.02, rho)
    field_energy = eg.electrostatic_energy(voltage, 0.02)
    grav_energy = eg.utube_gravitational_energy(0.02, rho)
    assert field_energy == pytest.approx(2.0 * grav_energy)


def test_natural_frequency() -> None:
    assert eg.natural_frequency(eg.LENGTH) == pytest.approx(math.sqrt(2.0 * eg.G_EARTH / eg.LENGTH))
    assert eg.natural_frequency(0.8) == pytest.approx(0.5 * eg.natural_frequency(0.2))


def test_damped_trajectory_satisfies_equation() -> None:
    voltage = eg.required_voltage(0.02, eg.RHO_GALINSTAN)
    trajectory = eg.damped_trajectory(
        voltage, eg.RHO_GALINSTAN, damping_ratio=0.0, periods=2.0, samples=4001
    )
    mass = eg.utube_mass(eg.RHO_GALINSTAN)
    stiffness = 2.0 * eg.RHO_GALINSTAN * eg.G_EARTH * eg.AREA
    force = eg.electrostatic_force(voltage)
    rhs = (-stiffness * trajectory["z"] + force) / mass
    acceleration = np.gradient(trajectory["zdot"], trajectory["t"])
    assert np.allclose(acceleration[2:-2], rhs[2:-2], rtol=1e-5, atol=1e-6)
    energy = 0.5 * mass * trajectory["zdot"] ** 2 + eg.effective_potential(
        trajectory["z"], voltage, eg.RHO_GALINSTAN
    )
    scale = eg.RHO_GALINSTAN * eg.G_EARTH * eg.AREA * 0.02**2
    assert np.ptp(energy) < 1e-6 * scale


def test_gravitational_baseline_fractional_shift() -> None:
    mass = eg.utube_mass(eg.RHO_GALINSTAN)
    voltage = eg.required_voltage(0.02, eg.RHO_GALINSTAN)
    energy = eg.electrostatic_energy(voltage, 0.02)
    assert eg.fractional_weight_shift(energy, mass) == pytest.approx(4.3645e-19, rel=1e-3)
    assert eg.em_equivalent_mass(energy) == pytest.approx(energy / eg.C**2)


def test_kappa_required_is_signed_and_material_independent() -> None:
    mass = eg.utube_mass(eg.RHO_GALINSTAN)
    voltage = eg.required_voltage(0.02, eg.RHO_GALINSTAN)
    energy = eg.electrostatic_energy(voltage, 0.02)
    kappa = eg.required_coupling(mass, energy)
    assert kappa < 0.0
    assert kappa == pytest.approx(-mass * eg.C**2 / energy)
    assert kappa == pytest.approx(
        eg.material_independent_coupling(eg.LENGTH, eg.C_GRADIENT, 0.02), rel=1e-12
    )
    result = eg.build_result()
    kappas = [float(row["kappa_star"]) for row in result["media"][:3]]
    assert max(kappas) - min(kappas) < 1e-9 * abs(kappa)


def test_material_table_and_declared_provenance() -> None:
    result = eg.build_result()
    names = [row["name"] for row in result["media"]]
    assert names == ["Galinstan", "Mercury", "Sodium", "Seawater"]
    primary = result["primary"]
    assert primary["valid_simple_capacitance"] is True
    assert "declared" in primary["note"]
    assert result["geometry"]["inner_outer_ratio"] == pytest.approx(2.0)


def test_electrolyte_is_not_a_simple_capacitor() -> None:
    result = eg.build_result()
    seawater = result["media"][3]
    assert seawater["name"] == "Seawater"
    assert seawater["valid_simple_capacitance"] is False
    assert seawater["kappa_star"] is None
    assert "screened" in seawater["note"] or "EHD" in seawater["note"]


def test_peak_field_and_meniscus_pressure_ratio() -> None:
    voltage = eg.required_voltage(0.02, eg.RHO_GALINSTAN)
    peak = eg.peak_field(voltage, eg.INNER_RADIUS, eg.OUTER_RADIUS)
    assert peak == pytest.approx(1.4346e7, rel=1e-3)
    ratio = eg.meniscus_pressure_ratio(eg.INNER_RADIUS, eg.OUTER_RADIUS)
    assert ratio == pytest.approx(1.0 / (2.0 * math.log(2.0)))
    result = eg.build_result()
    assert result["field"]["lower_field_peak_v_m"] == pytest.approx(1.014e7, rel=1e-3)
    assert result["field"]["lower_field_pressure_ratio"] == pytest.approx(0.3607, rel=1e-3)


def test_metric_perturbation_is_negligible() -> None:
    energy = float(eg.build_result()["primary"]["field_energy_j"])
    perturbation = eg.metric_perturbation(energy, 0.1)
    radius = eg.schwarzschild_radius(energy)
    assert perturbation < 1e-40
    assert perturbation == pytest.approx(radius / 0.1)
    assert radius < perturbation


def test_scalar_source_integral() -> None:
    energy = float(eg.build_result()["primary"]["field_energy_j"])
    scalar = eg.scalar_source_integral(energy)
    assert scalar["source_j"] == pytest.approx(-energy)
    assert scalar["f2_integral_t2_m3"] == pytest.approx(4.0 * eg.MU0 * scalar["source_j"])
    assert scalar["source_j"] < 0.0


def test_algebraic_certificate_residuals() -> None:
    certificate = eg.algebraic_certificate()
    assert abs(certificate["geometry_residual_m2"]) < 1e-12
    assert abs(certificate["capacitance_residual_f_m"]) < 1e-20
    assert abs(certificate["force_balance_residual_n"]) < 1e-9
    assert abs(certificate["energy_identity_residual_j"]) < 1e-15
    assert abs(certificate["kappa_identity_residual"]) < 1e6
    assert abs(certificate["peak_field_residual_v_m"]) < 1e-6
    assert abs(certificate["pressure_ratio_residual"]) < 1e-12
    assert abs(certificate["metric_identity_residual"]) < 1e-50


def test_build_result_checks_and_determinism() -> None:
    result = eg.build_result()
    assert all(isinstance(value, bool) for value in result["checks"].values())
    assert all(result["checks"].values())
    assert result == eg.build_result()
    assert "not a measurement" in result["scope"]
    assert "provisional" in result["interpretation"]


def test_plot_result_writes_figure(tmp_path) -> None:
    eg.plot_result(eg.build_result(), tmp_path)
    assert (tmp_path / "electrogravitic_utube.png").exists()
