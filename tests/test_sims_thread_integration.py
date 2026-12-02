from __future__ import annotations

import json
import math

import pytest

from sims import thread_integration as ti


def test_ground_potential_and_gradient_scalings() -> None:
    potential = ti.ground_potential(100.0, 10.0, 1.0)
    assert potential == pytest.approx(1000.0 / (2.0 * math.pi))
    assert ti.ground_potential(100.0, 10.0, 2.0) == pytest.approx(potential / 2.0)

    voltage = ti.ground_voltage(100.0, 10.0, 1.0, 1.0)
    assert voltage == pytest.approx(potential)
    assert ti.ground_voltage(100.0, 10.0, 2.0, 1.0) == pytest.approx(voltage / 4.0)
    assert ti.ground_voltage(100.0, 10.0, 1.0, 1.0, math.pi / 2.0) == pytest.approx(
        0.0, abs=1e-9
    )


def test_inductive_and_radiated_scalings() -> None:
    kwargs = {
        "current": 10.0,
        "frequency_hz": 1.0e5,
        "area_tx": 10.0,
        "area_rx": 10.0,
    }
    near_one = ti.inductive_voltage(r=1.0, **kwargs)
    near_two = ti.inductive_voltage(r=2.0, **kwargs)
    assert near_one == pytest.approx(125.6637, rel=1e-4)
    assert near_two == pytest.approx(near_one / 8.0)

    far_kwargs = {
        "current": 10.0,
        "frequency_hz": 1.0e5,
        "length_tx": 10.0,
        "length_rx": 10.0,
    }
    far_one = ti.radiated_voltage(r=1.0, **far_kwargs)
    far_two = ti.radiated_voltage(r=2.0, **far_kwargs)
    assert far_one == pytest.approx(62.8319, rel=1e-4)
    assert far_two == pytest.approx(far_one / 2.0)


def test_skin_depth_scaling() -> None:
    shallow = ti.skin_depth(100.0, 1.0e5)
    deeper = ti.skin_depth(400.0, 1.0e5)
    assert shallow == pytest.approx(15.915, rel=1e-3)
    assert deeper == pytest.approx(2.0 * shallow, rel=1e-6)


def test_lighting_distances_invert_the_path_laws() -> None:
    ground = ti.lighting_distance("ground")
    inductive = ti.lighting_distance("inductive")
    radiated = ti.lighting_distance("radiated")
    assert ground == pytest.approx(1.2616, rel=1e-3)
    assert inductive == pytest.approx(1.0792, rel=1e-3)
    assert radiated == pytest.approx(0.6283, rel=1e-3)

    assert ti.ground_voltage(100.0, 10.0, ground, 1.0) == pytest.approx(
        100.0, rel=1e-6
    )
    assert ti.inductive_voltage(
        current=10.0,
        frequency_hz=1.0e5,
        area_tx=10.0,
        area_rx=10.0,
        r=inductive,
    ) == pytest.approx(100.0, rel=1e-6)
    assert ti.radiated_voltage(
        current=10.0,
        frequency_hz=1.0e5,
        length_tx=10.0,
        length_rx=10.0,
        r=radiated,
    ) == pytest.approx(100.0, rel=1e-6)


def test_efficiency_bounds_and_endpoints() -> None:
    assert ti.two_mode_efficiency(0.0) == 0.0
    assert ti.two_mode_efficiency(1.0) == 1.0
    assert ti.two_mode_efficiency(0.5) == pytest.approx(0.64)
    for kappa in (0.0, 0.1, 0.5, 1.0, 2.0, 10.0):
        assert 0.0 <= ti.two_mode_efficiency(kappa) <= 1.0
    assert ti.passive_fraction(1.0) == 0.5
    assert ti.passive_fraction(0.0) == 1.0


def test_ansatz_spectrum_counts_conditional_modes() -> None:
    default = ti.ansatz_spectrum()
    assert default["field_modes"] == {"maxwell": 2, "phi": 1, "chi": 1, "total": 4}
    assert default["coupled_modes"] == {
        "maxwell": 2,
        "phi": 0,
        "chi": 0,
        "total": 2,
    }

    phi_coupled = ti.ansatz_spectrum(g=1.0)
    assert phi_coupled["coupled_modes"]["phi"] == 1
    assert phi_coupled["coupled_modes"]["total"] == 3

    chi_coupled = ti.ansatz_spectrum(theta=1.0)
    assert chi_coupled["coupled_modes"]["chi"] == 1
    assert chi_coupled["coupled_modes"]["total"] == 3

    both = ti.ansatz_spectrum(g=1.0, lam=1.0)
    assert both["coupled_modes"]["total"] == 4


def test_sector_ledger_maps_two_traditions_to_maxwell() -> None:
    ledger = ti.sector_ledger()
    sectors = {row["id"]: row["sector"] for row in ledger}
    added = {row["id"]: row["new_modes"] for row in ledger}
    assert sectors == {
        "whittaker": "maxwell",
        "tesla": "maxwell",
        "stargate": "phi (conditional embedding)",
        "kozyrev": "chi",
    }
    assert added == {
        "whittaker": 0,
        "tesla": 0,
        "stargate": 0,
        "kozyrev": 1,
    }


def test_validity_domains_flag_the_radiated_threshold() -> None:
    summary = ti.build_summary()
    validity = summary["tesla"]["validity"]
    assert validity["ground_threshold_within_domain"] is True
    assert validity["inductive_threshold_within_domain"] is True
    assert validity["radiated_threshold_within_domain"] is False
    assert summary["tesla"]["lighting_distance_m"]["radiated"] < validity[
        "radiated_far_field_edge_m"
    ]


def test_build_summary_is_deterministic() -> None:
    first = ti.build_summary()
    second = ti.build_summary()
    assert first == second
    assert json.dumps(first)
    assert first["interpretation"].startswith("The Tesla anchor")
    assert len(first["tesla"]["r_m"]) == len(first["tesla"]["ground_v"])
    assert len(first["tesla"]["r_m"]) == len(first["tesla"]["dominant_path"])
