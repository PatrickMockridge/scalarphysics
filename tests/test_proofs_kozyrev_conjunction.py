from __future__ import annotations

from proofs import kozyrev_conjunction


def test_certificate_is_clean() -> None:
    certificate = kozyrev_conjunction.certificate()
    assert certificate["ok"] is True
    assert certificate["overdetermined"] is True


def test_all_statements_hold() -> None:
    results = kozyrev_conjunction.certificate()["results"]
    assert results == {
        "finite_c2_delay": True,
        "constant_flux_1_over_r2": True,
        "inverse_r_flux_grows": True,
        "passive_group_delay_positive": True,
        "force_pair_cancels": True,
        "mirror_covariance": True,
    }


def test_force_pair_residual() -> None:
    assert kozyrev_conjunction.force_pair_residual() == 0


def test_scope_is_conditional() -> None:
    scope = kozyrev_conjunction.certificate()["scope"]
    assert "Conditional no-go" in scope
    assert "does not exclude every parity-odd" in scope
