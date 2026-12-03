from __future__ import annotations

import math

import numpy as np
import pytest

from sims import waterspout


def test_eddy_drag_coefficient_and_time_scales() -> None:
    k = waterspout.eddy_drag_coefficient(4.0, 5e-5, 1.0)
    assert k == pytest.approx(1e-8)
    assert waterspout.eddy_time_constant(2.0, 1.0) == pytest.approx(2.0)
    assert waterspout.terminal_velocity(2.0, 1.0) == pytest.approx(2.0 * waterspout.G_EARTH)


def test_eddy_velocity_solution_limits() -> None:
    v_terminal = 2.0
    tau = 3.0
    assert waterspout.eddy_velocity(0.0, v_terminal, tau) == pytest.approx(0.0)
    assert waterspout.eddy_velocity(tau, v_terminal, tau) == pytest.approx(
        v_terminal * (1.0 - math.exp(-1.0))
    )
    assert waterspout.eddy_velocity(100.0 * tau, v_terminal, tau) == pytest.approx(v_terminal)


def test_joule_heat_equals_gravitational_power_at_terminal() -> None:
    mass = 0.5
    k = 3.0
    v_terminal = waterspout.terminal_velocity(mass, k)
    assert k * v_terminal**2 == pytest.approx(mass * waterspout.G_EARTH * v_terminal)


def test_magnetic_reynolds_scaling_and_validity() -> None:
    base = waterspout.magnetic_reynolds_number(4.0, 100.0, 10.0)
    assert base == pytest.approx(waterspout.MU0 * 4.0 * 100.0 * 10.0)
    assert waterspout.magnetic_reynolds_number(8.0, 100.0, 10.0) == pytest.approx(2.0 * base)
    assert base < 1.0
    copper_far = waterspout.magnetic_reynolds_number(waterspout.SIGMA_COPPER, 1.0, 0.1)
    copper_near = waterspout.magnetic_reynolds_number(waterspout.SIGMA_COPPER, 1.0, 0.01)
    assert copper_far > 1.0
    assert copper_near < 1.0


def test_rankine_velocity_continuity_and_circulation() -> None:
    radius = 100.0
    core = 10.0
    omega = 10.0
    left = waterspout.rankine_velocity(core * (1 - 1e-12), radius, core, omega)
    right = waterspout.rankine_velocity(core * (1 + 1e-12), radius, core, omega)
    assert left == pytest.approx(right, rel=1e-9)
    r1, r2 = 20.0, 80.0
    v1 = waterspout.rankine_velocity(r1, radius, core, omega)
    v2 = waterspout.rankine_velocity(r2, radius, core, omega)
    assert r1 * v1 == pytest.approx(r2 * v2)


def test_rankine_angular_momentum_solid_body_limit() -> None:
    radius = 100.0
    height = 1000.0
    omega = 10.0
    density = 1.225
    solid = waterspout.rankine_angular_momentum(radius, height, radius, omega, density)
    expected = 0.5 * math.pi * density * height * omega * radius**4
    assert solid == pytest.approx(expected)
    doubled = waterspout.rankine_angular_momentum(radius, height, radius, 2.0 * omega, density)
    assert doubled == pytest.approx(2.0 * solid)


def test_rankine_pressure_drop_matches_centrifugal_integral() -> None:
    radius = 100.0
    core = 10.0
    omega = 10.0
    density = 1.225
    r_values = np.linspace(1e-6, radius, 200_000)
    velocity = waterspout.rankine_velocity(r_values, radius, core, omega)
    integral = np.trapezoid(density * velocity**2 / r_values, r_values)
    analytic = waterspout.rankine_pressure_drop(radius, core, omega, density)
    assert integral == pytest.approx(analytic, rel=1e-4)
    assert waterspout.rankine_pressure_drop(radius, core, omega, waterspout.RHO_SEAWATER) > analytic


def test_ambipolar_field_sign_linearity_and_axis() -> None:
    delta = waterspout.DELTA_M_BARE
    omega = 10.0
    assert waterspout.ambipolar_field(0.0, delta, omega) == pytest.approx(0.0)
    field_r = waterspout.ambipolar_field(5.0, delta, omega)
    assert waterspout.ambipolar_field(10.0, delta, omega) == pytest.approx(2.0 * field_r)
    assert waterspout.ambipolar_field(5.0, -delta, omega) == pytest.approx(-field_r)
    assert waterspout.ambipolar_field(5.0, delta, 2.0 * omega) == pytest.approx(4.0 * field_r)


def test_ambipolar_density_profile() -> None:
    sum_m = waterspout.SUM_M_BARE
    omega = 10.0
    r = 5.0
    profile = math.exp(sum_m * omega**2 * r**2 / (4.0 * waterspout.K_B * waterspout.T_K))
    assert profile > 1.0
    assert math.exp(0.0) == pytest.approx(1.0)
    certificate = waterspout.algebraic_certificate()
    assert abs(certificate["ambipolar_plus_residual"]) < 1e-9
    assert abs(certificate["ambipolar_minus_residual"]) < 1e-9


def test_rankine_field_continuity_and_potential_limit() -> None:
    radius = 100.0
    core = 10.0
    omega = 10.0
    delta = waterspout.DELTA_M_BARE
    left = waterspout.ambipolar_field_rankine(core * (1 - 1e-12), radius, core, omega, delta)
    right = waterspout.ambipolar_field_rankine(core * (1 + 1e-12), radius, core, omega, delta)
    assert left == pytest.approx(right, rel=1e-9)
    potential = waterspout.sedimentation_potential(radius, core, omega, delta)
    infinite = waterspout.sedimentation_potential(1e9, core, omega, delta)
    assert infinite > potential
    assert infinite == pytest.approx(
        abs(delta) * omega**2 * core**2 / (2.0 * waterspout.E_CHARGE), rel=1e-12
    )


def test_poisson_free_and_total_charge() -> None:
    delta = waterspout.DELTA_M_BARE
    omega = 10.0
    free = waterspout.poisson_charge_density(delta, omega, free=True)
    total = waterspout.poisson_charge_density(delta, omega, free=False)
    assert free == pytest.approx(waterspout.EPS_R_WATER * total)
    divergence = -delta * omega**2 / waterspout.E_CHARGE
    assert total == pytest.approx(waterspout.EPS0 * divergence)
    fractional = abs(free) / (waterspout.E_CHARGE * waterspout.ION_DENSITY)
    assert fractional < 1e-20


def test_self_magnetic_field_surface_and_scaling() -> None:
    radius = 100.0
    omega = 10.0
    rho = 1e-10
    assert waterspout.self_magnetic_field(radius, radius, rho, omega) == pytest.approx(0.0)
    center = waterspout.self_magnetic_field(0.0, radius, rho, omega)
    assert center == pytest.approx(waterspout.MU0 * rho * omega * radius**2 / 2.0)
    assert waterspout.self_magnetic_field(0.0, radius, 2.0 * rho, omega) == pytest.approx(
        2.0 * center
    )
    rankine = waterspout.self_magnetic_field_rankine(
        0.0, radius, 10.0, omega, waterspout.DELTA_M_BARE
    )
    assert rankine > 0.0
    assert waterspout.self_magnetic_field_rankine(
        radius, radius, 10.0, omega, waterspout.DELTA_M_BARE
    ) == pytest.approx(0.0, abs=1e-30)
    result = waterspout.build_result()
    assert result["separation"]["b_self_upper_t"] / waterspout.B_EARTH < 1e-10


def test_spray_suppression_scaling_and_spherical_null() -> None:
    base = waterspout.spray_suppression(1e-6, 1e-4, 100.0, 0.5)
    assert base == pytest.approx(5e-19)
    assert waterspout.spray_suppression(2e-6, 1e-4, 100.0, 0.5) == pytest.approx(2.0 * base)
    assert waterspout.spray_suppression(1e-6, 2e-4, 100.0, 0.5) == pytest.approx(4.0 * base)
    assert waterspout.spray_suppression(1e-6, 1e-4, 200.0, 0.5) == pytest.approx(base / 4.0)
    assert waterspout.build_result()["spray"]["spherical_external_field"] == 0.0


def test_frame_dragging_formula_and_required_j() -> None:
    angular_momentum = 1e20
    radius = 10.0
    velocity = 100.0
    rate = waterspout.lense_thirring_rate(angular_momentum, radius)
    assert rate == pytest.approx(waterspout.G * angular_momentum / (waterspout.C**2 * radius**3))
    acceleration = waterspout.frame_dragging_acceleration(angular_momentum, radius, velocity)
    assert acceleration == pytest.approx(rate * velocity)
    required = waterspout.required_angular_momentum(radius, velocity)
    unity = waterspout.frame_dragging_acceleration(required, radius, velocity)
    assert unity / waterspout.G_EARTH == pytest.approx(1.0)
    result = waterspout.build_result()
    assert result["frame_dragging"]["a_over_g"] < 1e-15
    assert result["frame_dragging"]["enhancement_seawater"] > 1e14


def test_self_field_net_force_zero() -> None:
    result = waterspout.build_result()
    assert result["lift"]["self_field_ratio"] == 0.0
    assert waterspout.external_lift_ratio(0.0, 1e5, 1e6) == 0.0


def test_external_lift_and_ehd_null() -> None:
    ratio = waterspout.external_lift_ratio(1e-3, 1e5, 1e10)
    assert ratio < 1e-6
    thrust = waterspout.ehd_thrust(1.0, 100.0, 2e-4)
    assert waterspout.ehd_thrust(2.0, 100.0, 2e-4) == pytest.approx(2.0 * thrust)
    assert waterspout.ehd_thrust(1.0, 200.0, 2e-4) == pytest.approx(2.0 * thrust)
    assert waterspout.ehd_thrust(1.0, 100.0, 4e-4) == pytest.approx(thrust / 2.0)
    assert waterspout.required_ehd_current(1e10, 100.0, 2e-4) > 1e5


def test_scalar_source_is_electrostatic() -> None:
    scalar = waterspout.build_result()["scalar"]
    assert scalar["field_energy_core_j"] > 0.0
    assert scalar["source_j"] == pytest.approx(-scalar["field_energy_core_j"])
    assert scalar["f2_integral_t2_m3"] == pytest.approx(4.0 * waterspout.MU0 * scalar["source_j"])
    assert "lambda" not in scalar
    assert "Lambda" not in scalar


def test_algebraic_certificate() -> None:
    certificate = waterspout.algebraic_certificate()
    assert abs(certificate["ambipolar_plus_residual"]) < 1e-12
    assert abs(certificate["ambipolar_minus_residual"]) < 1e-12
    assert abs(certificate["rankine_continuity_residual"]) < 1e-9
    assert abs(certificate["rankine_pressure_residual_pa"]) < 1.0
    assert abs(certificate["frame_dragging_unity_residual"]) < 1e-12


def test_build_result_checks_and_determinism() -> None:
    result = waterspout.build_result()
    assert all(isinstance(value, bool) for value in result["checks"].values())
    assert all(result["checks"].values())
    assert result == waterspout.build_result()
    assert "not a measurement" in result["scope"]
    assert "Model calculation" in result["scope"]


def test_plot_result_writes_figure(tmp_path) -> None:
    waterspout.plot_result(waterspout.build_result(), tmp_path)
    assert (tmp_path / "waterspout.png").exists()
