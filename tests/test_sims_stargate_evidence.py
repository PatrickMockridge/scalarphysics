from __future__ import annotations

import json
from fractions import Fraction

import pytest

from sims import stargate_evidence as se


def test_resolution_ladder_counts() -> None:
    ladder = se.resolution_ladder()
    assert ladder["documents_with_text"] == 13
    assert ladder["documents_with_scalar"] == 4
    assert ladder["scalar_mentions"] == 111
    assert ladder["kozyrev_mentions"] == 0

    tesla = ladder["rungs"]["tesla"]
    assert (tesla["documents"], tesla["pages"], tesla["contexts"]) == (2, 6, 0)

    for term in ("thought", "remote_viewing", "psi"):
        rung = ladder["rungs"][term]
        assert (rung["documents"], rung["pages"], rung["contexts"]) == (2, 0, 0)

    cybernetics = ladder["rungs"]["cybernetics"]
    assert (cybernetics["documents"], cybernetics["pages"], cybernetics["contexts"]) == (
        0,
        0,
        0,
    )


def test_bayes_audit_is_exact_and_bounded() -> None:
    audit = se.bayes_audit()
    assert audit["documentary_bf_base"] == pytest.approx(0.1875)
    assert audit["total_bf_base"] == pytest.approx(9.375e-5)
    assert audit["posterior_base_prior_0.5"] == pytest.approx(9.374e-5, rel=1e-3)
    assert audit["posterior_base_prior_0.1"] == pytest.approx(1.0417e-5, rel=1e-3)
    assert audit["posterior_high_prior_0.5"] == pytest.approx(3 / 53, rel=1e-3)
    assert audit["posterior_low_prior_0.5"] < audit["posterior_base_prior_0.5"]


def test_posterior_update_constant_likelihood() -> None:
    assert se.posterior_update(Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)) == Fraction(
        1, 2
    )
    assert se.posterior_update(Fraction(1, 2), Fraction(1), Fraction(1)) == Fraction(1, 2)
    assert se.posterior_odds(Fraction(1), Fraction(1)) == Fraction(1)


def test_channel_zero_and_unit_coupling() -> None:
    assert se.mutual_information(0.0) == 0.0
    assert se.decoder_accuracy(0.0) == 0.5
    assert se.mutual_information(1.0) == 1.0
    assert se.decoder_accuracy(1.0) == 1.0
    assert se.decoder_accuracy(0.5) == pytest.approx(0.75)
    assert se.mutual_information(0.5) == pytest.approx(0.1887, rel=1e-3)


def test_coordinate_coverage_only_stargate_is_complete() -> None:
    coverage = se.coordinate_coverage()
    assert coverage["complete"] == {
        "whittaker": False,
        "tesla": False,
        "kozyrev": False,
        "stargate": True,
    }
    for formulation in ("whittaker", "tesla", "kozyrev"):
        assert len(coverage["missing"][formulation]) >= 2


def test_organizing_scorecard_and_robustness() -> None:
    organizing = se.organizing_scores()
    assert organizing["totals"] == {
        "stargate": 8,
        "psi_only": 3,
        "kozyrev": 5,
        "tesla": 4,
    }
    assert organizing["winner"] == "stargate"
    assert organizing["robust"] is True
    assert organizing["leave_one_out"] == {
        criterion: "stargate" for criterion in se.CRITERIA
    }


def test_build_summary_is_deterministic() -> None:
    first = se.build_summary()
    second = se.build_summary()
    assert first == second
    assert json.dumps(first)
    assert first["interpretation"].startswith("Documentary co-occurrence")
