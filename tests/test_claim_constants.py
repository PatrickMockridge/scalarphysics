from __future__ import annotations

from pathlib import Path

import yaml

from sims import proca_dispersion

ROOT = Path(__file__).resolve().parents[1]
CONSTANTS = ROOT / "claims" / "constants.yml"


def _constants() -> dict:
    return yaml.safe_load(CONSTANTS.read_text(encoding="utf-8"))["constants"]


def test_photon_mass_bound_matches_the_simulation() -> None:
    assert _constants()["photon_mass_bound_ev"]["value"] == proca_dispersion.PDG_BOUND_EV


def test_required_mass_matches_the_simulation() -> None:
    constants = _constants()
    expected = proca_dispersion.required_mass_for_frequency(
        constants["benchmark_frequency_hz"]["value"]
    )
    actual = constants["required_mass_100mhz_ev"]["value"]
    assert abs(actual - expected) <= 1e-12 * expected


def test_bound_ratio_matches_the_derived_ratio() -> None:
    constants = _constants()
    expected = (
        constants["required_mass_100mhz_ev"]["value"]
        / constants["photon_mass_bound_ev"]["value"]
    )
    actual = constants["bound_ratio_100mhz"]["value"]
    assert abs(actual - expected) <= 1e-12 * expected


def test_kozyrev_ratio_matches_the_claimed_values() -> None:
    constants = _constants()
    expected = (
        constants["kozyrev_gyro_u_m_s"]["value"]
        / constants["kozyrev_c2_m_s"]["value"]
    )
    actual = constants["kozyrev_ratio_25_700000"]["value"]
    assert abs(actual - expected) <= 1e-15 * expected


def test_every_consumer_exists() -> None:
    for name, constant in _constants().items():
        for consumer in constant["consumers"]:
            assert (ROOT / consumer).exists(), f"{name}: missing consumer {consumer}"
