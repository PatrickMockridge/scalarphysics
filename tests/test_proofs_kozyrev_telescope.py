from __future__ import annotations

import math

import pytest

from proofs import kozyrev_telescope


def test_delay_to_one_au_and_sirius() -> None:
    delays = {row["distance"]: row["seconds"] for row in kozyrev_telescope.delay_table()}
    assert delays["1 AU"] / kozyrev_telescope.DAY_S == pytest.approx(2.47, abs=0.01)
    assert delays["Sirius"] / kozyrev_telescope.YEAR_S == pytest.approx(3.7e3, rel=0.05)


def test_flux_profiles() -> None:
    rows = kozyrev_telescope.flux_table()
    assert rows[-1]["flux_1_over_r"] > rows[0]["flux_1_over_r"]
    for row in rows:
        assert row["flux_1_over_r2"] == pytest.approx(4 * math.pi)


def test_passive_group_delay_is_positive() -> None:
    group_delay = kozyrev_telescope.group_delay_at_resonance(
        resonance_hz=118.0, quality_factor=20.0
    )
    expected = 2 * 20.0 / (2 * math.pi * 118.0)
    assert group_delay == pytest.approx(expected)
    assert group_delay > 0


def test_required_q_for_the_telescope_delay() -> None:
    required = kozyrev_telescope.required_q(
        tau_seconds=2.47 * kozyrev_telescope.DAY_S,
        frequency_hz=1000.0,
    )
    assert required == pytest.approx(6.7e8, rel=0.01)


def test_certificate_is_clean() -> None:
    certificate = kozyrev_telescope.certificate()
    assert certificate["ok"] is True
    assert all(certificate["checks"].values())
