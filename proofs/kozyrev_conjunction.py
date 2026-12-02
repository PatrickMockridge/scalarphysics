"""Conjunction certificate for the 1958 Kozyrev axiomatization.

The existing Kozyrev certificates check separate arithmetic facts. This module
composes them into one conditional no-go. The stated model cannot simultaneously
have all of the following:

1. a finite causal speed c2 > 0 and an instantaneous 1/r influence;
2. a static 1/r influence and constant three-dimensional flux;
3. a passive single-pole detector and a signal advance;
4. an internal equal-and-opposite force pair and a net force;
5. a physically observable sign of c2 and mirror covariance.

Each row is a mathematical consequence, not a measurement. The conjunction is
overdetermined for the stated axiomatization. It is not an exclusion of every
parity-odd scalar model; the steelman is a different model.
"""

from __future__ import annotations

import math

import sympy as sp

from proofs import kozyrev, kozyrev_telescope


def force_pair_residual() -> sp.Expr:
    """Return F + (-F) for an internal force pair."""
    force = sp.symbols("F", real=True)
    return sp.simplify(force + (-force))


def conjunction_certificate() -> dict[str, object]:
    """Return the five statements and the overdetermined flag."""
    delays = kozyrev_telescope.delay_table()
    flux = kozyrev_telescope.flux_table()
    group_delay = kozyrev_telescope.group_delay_at_resonance(
        resonance_hz=118.0,
        quality_factor=20.0,
    )
    pseudoscalar = kozyrev.pseudoscalar_sign_example()
    force_residual = force_pair_residual()
    statements = [
        {
            "id": "finite_c2_delay",
            "result": delays[2]["seconds"] > 0,
            "statement": (
                "A finite c2 gives a positive propagation delay; a real-time "
                "1/r influence needs c2 = infinity or another mode."
            ),
            "source": "proofs/kozyrev_telescope.py::delay_table",
        },
        {
            "id": "constant_flux_1_over_r2",
            "result": all(
                abs(row["flux_1_over_r2"] - 4 * math.pi) < 1e-12
                for row in flux
            ),
            "statement": (
                "A 1/r^2 field has constant spherical flux 4 pi; a 1/r field "
                "has flux growing with r."
            ),
            "source": "proofs/kozyrev_telescope.py::flux_table",
        },
        {
            "id": "inverse_r_flux_grows",
            "result": (
                flux[-1]["flux_1_over_r"] > flux[0]["flux_1_over_r"]
            ),
            "statement": (
                "The 1/r profile is incompatible with constant flux in three "
                "dimensions."
            ),
            "source": (
                "ScalarPhysics.Kozyrev.TimeDensity."
                "no_inverse_r_with_constant_flux"
            ),
        },
        {
            "id": "passive_group_delay_positive",
            "result": group_delay > 0,
            "statement": (
                "A passive single-pole resonator has positive group delay "
                "2Q/omega0 and cannot advance a signal."
            ),
            "source": "proofs/kozyrev_telescope.py::group_delay_at_resonance",
        },
        {
            "id": "force_pair_cancels",
            "result": force_residual == 0,
            "statement": (
                "An internal equal-and-opposite force pair has zero net force."
            ),
            "source": "ScalarPhysics.Kozyrev.Force.force_pair_cancels",
        },
        {
            "id": "mirror_covariance",
            "result": pseudoscalar["ratio"] == pseudoscalar["flipped_ratio"],
            "statement": (
                "A ratio-only observable is invariant under a simultaneous "
                "sign flip, so the sign of c2 is not an observable."
            ),
            "source": "ScalarPhysics.Kozyrev.PseudoScalar.mirror_covariance",
        },
    ]
    results = {item["id"]: bool(item["result"]) for item in statements}
    overdetermined = all(results.values())
    return {
        "statements": statements,
        "results": results,
        "force_pair_residual": sp.sstr(force_residual),
        "lean_citations": [
            "ScalarPhysics.Kozyrev.Force.force_pair_cancels",
            "ScalarPhysics.Kozyrev.PseudoScalar.mirror_covariance",
            (
                "ScalarPhysics.Kozyrev.TimeDensity."
                "no_inverse_r_with_constant_flux"
            ),
        ],
        "overdetermined": overdetermined,
        "ok": overdetermined,
        "scope": (
            "Conditional no-go for the stated 1958 axiomatization: a finite "
            "c2, an instantaneous 1/r influence, constant three-dimensional "
            "flux, a passive single-pole detector, and a net internal force "
            "cannot all hold. It does not exclude every parity-odd scalar "
            "model; the steelman is a different model."
        ),
    }


def certificate() -> dict[str, object]:
    """Alias for the conjunction certificate."""
    return conjunction_certificate()


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
