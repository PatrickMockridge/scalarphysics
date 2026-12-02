from __future__ import annotations

import json

import pytest

from sims.convergence_summary import (
    build_summary,
    kozyrev_summary,
    stargate_summary,
    tesla_summary,
    whittaker_summary,
)


def test_whittaker_is_a_two_mode_representation() -> None:
    summary = whittaker_summary()
    assert summary["reconstruction_error"] < 1e-10
    assert summary["transverse_modes"] == 2
    assert summary["longitudinal_modes"] == 0
    assert summary["proca_fraction_at_1e-18_ev"] > 0


def test_tesla_baseline_is_conventional() -> None:
    summary = tesla_summary()
    assert 2.8 < summary["near_abs_slope"] < 3.2
    assert 0.9 < summary["far_abs_slope"] < 1.1
    assert summary["cavity_ideal_hz"] > summary["cavity_observed_hz"]


def test_kozyrev_claim_is_above_the_null_limits() -> None:
    summary = kozyrev_summary()
    assert summary["null_upper_dm_over_m"] < summary["claimed_dm_over_m"]
    assert summary["gauss_radial_exponent"] > summary["claimed_radial_exponent"]
    assert summary["frame_dragging_ratio"] > 1e7
    assert summary["delay_1au_days"] == pytest.approx(2.4735, rel=1e-3)


def test_stargate_counts_match_the_concordance() -> None:
    summary = stargate_summary()
    assert summary["documents_with_text"] == 13
    assert summary["documents_with_scalar"] == 4
    assert summary["scalar_mentions"] == 111
    assert summary["documents_with_tesla_and_scalar"] == 2
    assert summary["scalar_plan_documents"] == 2
    assert summary["tesla_mentions_in_scalar_plans"] == 0
    assert summary["jprs_scalar_mentions"] == 0
    assert summary["bearden_tesla_mentions"] == 28
    assert summary["bearden_scalar_mentions"] == 90


def test_summary_is_deterministic_and_serializable() -> None:
    first = build_summary()
    second = build_summary()
    assert first == second
    assert "converge on a question" in first["interpretation"]
    json.dumps(first)
