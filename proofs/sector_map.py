"""Symbolic certificate for the four-record to three-sector map.

The ansatz has a Maxwell block (two transverse modes) and two conditional
scalar blocks, phi and chi. The four records map as follows:

    Whittaker -> Maxwell representation, no new mode
    Tesla     -> Maxwell boundary-value application, no new mode
    Kozyrev   -> chi block, conditional, no field equation
    Stargate  -> channel case, not a block; no new field unless (g,h,D,N)
                 and a field equation are specified

This module proves the algebraic part: at zero cross-coupling the quadratic
form is block diagonal, its determinant is the product of the block
determinants, and the mode count is 2 + [phi coupled] + [chi coupled]. The
Stargate channel contributes no block. It does not assert that the scalar
sectors are physically realized.
"""

from __future__ import annotations

import sympy as sp


def block_form() -> sp.Matrix:
    """Symmetric four-mode form: two Maxwell modes, phi, chi, with cross terms."""
    qm, qphi, qchi = sp.symbols("qm qphi qchi", positive=True)
    cphi, cchi, cphichi = sp.symbols("cphi cchi cphichi", real=True)
    return sp.Matrix(
        [
            [qm, 0, cphi, cchi],
            [0, qm, 0, 0],
            [cphi, 0, qphi, cphichi],
            [cchi, 0, cphichi, qchi],
        ]
    )


def zero_coupling_determinant() -> sp.Expr:
    qm, qphi, qchi = sp.symbols("qm qphi qchi", positive=True)
    cphi, cchi, cphichi = sp.symbols("cphi cchi cphichi", real=True)
    form = block_form()
    return sp.factor(form.det().subs({cphi: 0, cchi: 0, cphichi: 0}))


def record_map() -> list[dict[str, object]]:
    return [
        {
            "record": "Whittaker",
            "target": "Maxwell representation",
            "new_modes": 0,
            "note": "two Hertz scalars generate the two transverse modes",
        },
        {
            "record": "Tesla",
            "target": "Maxwell boundary-value application",
            "new_modes": 0,
            "note": "near-field, ground-return, and cavity regimes",
        },
        {
            "record": "Kozyrev",
            "target": "chi block, conditional",
            "new_modes": 1,
            "note": "pseudo-scalar c2; no field equation",
        },
        {
            "record": "Stargate",
            "target": "channel case, not a block",
            "new_modes": 0,
            "note": "needs (g,h,D,N) and a field equation to embed",
        },
    ]


def mode_count(*, phi_coupled: bool, chi_coupled: bool) -> dict[str, int]:
    return {
        "maxwell": 2,
        "phi": 1 if phi_coupled else 0,
        "chi": 1 if chi_coupled else 0,
        "total": 2 + int(phi_coupled) + int(chi_coupled),
    }


def certificate() -> dict[str, object]:
    qm, qphi, qchi = sp.symbols("qm qphi qchi", positive=True)
    det_zero = zero_coupling_determinant()
    expected = qm**2 * qphi * qchi
    residuals = [
        sp.sstr(sp.simplify(det_zero - expected)),
    ]
    records = record_map()
    return {
        "ansatz": "Maxwell A^mu, parity-even phi, parity-odd chi",
        "blocks": {
            "maxwell": 2,
            "phi": 1,
            "chi": 1,
        },
        "record_map": records,
        "new_modes_total": sum(int(row["new_modes"]) for row in records),
        "zero_coupling_determinant": sp.sstr(det_zero),
        "expected_determinant": sp.sstr(expected),
        "residuals": residuals,
        "ok": residuals == ["0"],
        "mode_counts": {
            "maxwell_only": mode_count(phi_coupled=False, chi_coupled=False),
            "kozyrev_only": mode_count(phi_coupled=False, chi_coupled=True),
            "both_scalars": mode_count(phi_coupled=True, chi_coupled=True),
        },
        "scope": (
            "Finite algebraic block count; the map is not a shared field "
            "equation. The Stargate channel is a case, not a sector. The "
            "scalar blocks are conditional."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
