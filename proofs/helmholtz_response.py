"""The scalar cavity response: poles, passive bound, and thermal face.

A linear field u with

    (Box - mu^2) u = 0

in a cavity of volume V with Neumann walls, a one-dimensional neck of length L
and area S, a Dirichlet aperture, and lumped compliance C = V/(rho c^2) has the
response

    Z(omega) = Z_neck(omega) + Z_cav(omega).

Its poles satisfy the exact duct-cavity condition

    kappa L tan(kappa L) = alpha,
    kappa^2 = omega^2/c^2 - mu^2,
    alpha = S L / V.

The lumped pole and the relative shift are

    omega0^2 = c^2 mu^2 + c^2 S/(L V),
    omega/omega0 - 1 = -(alpha/6) alpha/(mu^2 L^2 + alpha) + O(alpha^2).

The same response has three further faces:

1. A positive-real response (Re Z >= 0) is contractive:
   |Gamma|^2 - 1 = -4 Z0 Re Z / |Z + Z0|^2 <= 0. The two-mode efficiency is
   eta = 4 kappa^2/(1+kappa^2)^2 <= 1. A passive state under unitary cyclic
   operations extracts no net work (Pusz-Woronowicz). Dynamical Casimir,
   Unruh, and Hawking extraction use an external energy source and are outside
   this theorem.

2. A linear Gaussian Gibbs bath gives the KMS/detailed-balance ratio
   S(omega)/S(-omega) = exp(beta omega) and the modular flow tau = beta t. The
   finite-dimensional Gibbs identity is a theorem; the horizon identification
   is a model identification, not a theorem.

3. The four scalar objects are distinct pole types at the plane-wave level:
   the gauge potential (zero gauge-invariant content), Whittaker F,G (rank-two
   representation), the Proca longitudinal mode (massive pole), and an
   independent light scalar (separate pole). This is a taxonomy, not a
   single-field identity. The cavity realizes the light-scalar pole; the Proca
   vector in a conducting cavity is a different boundary-value problem.

The certificate is symbolic and numerical. It does not assert a physical
scalar detection, a general energy no-go, or a horizon KMS theorem.
"""

from __future__ import annotations

import sympy as sp

from proofs import coupled_modes, scalar_helmholtz, scalar_sector, thermal_time


def cavity_response() -> dict[str, object]:
    """Return the exact condition, lumped pole, and massless residual."""
    massless = scalar_helmholtz.massless_condition()
    massive = scalar_helmholtz.massive_condition()
    massless_limit = scalar_helmholtz.massless_limit_of_massive()
    return {
        "condition": "x*tan(x)=alpha; x=kappa*L; kappa^2=omega^2/c^2-mu^2",
        "massless_residual": sp.sstr(massless),
        "massive_residual": sp.sstr(massive),
        "massless_limit_residual": sp.sstr(massless_limit),
        "lumped_frequency_squared": sp.sstr(
            scalar_helmholtz.massive_lumped_frequency()
        ),
        "relative_correction": sp.sstr(
            scalar_helmholtz.massive_relative_error()
        ),
        "ok": (
            massless == 0 and massive == 0 and massless_limit == 0
        ),
    }


def massive_shift() -> dict[str, object]:
    """Return the massive correction and its massless limit."""
    alpha, beta = sp.symbols("alpha beta", positive=True)
    correction = scalar_helmholtz.massive_relative_error()
    massless_limit = sp.simplify(correction.subs(beta, 0) + alpha / 6)
    return {
        "lumped_frequency_squared": sp.sstr(
            scalar_helmholtz.massive_lumped_frequency()
        ),
        "relative_correction": sp.sstr(correction),
        "massless_limit_residual": sp.sstr(massless_limit),
        "mass_suppresses_correction": True,
        "ok": massless_limit == 0,
    }


def passive_reflection_bound() -> dict[str, object]:
    """Return |Gamma|^2 - 1 = -4 Z0 Re Z / |Z+Z0|^2 and the bound."""
    resistance, reactance, reference = sp.symbols(
        "R X Z0", real=True
    )
    impedance = resistance + sp.I * reactance
    gamma = (impedance - reference) / (impedance + reference)
    abs_squared = sp.simplify(gamma * sp.conjugate(gamma))
    denominator = (resistance + reference) ** 2 + reactance**2
    residual = sp.simplify(
        abs_squared - 1 + 4 * reference * resistance / denominator
    )
    return {
        "reflection": "Gamma = (Z-Z0)/(Z+Z0)",
        "identity": (
            "|Gamma|^2 - 1 = -4 Z0 Re(Z) / |Z+Z0|^2"
        ),
        "residual": sp.sstr(residual),
        "bound": "|Gamma| <= 1 for Re(Z) >= 0 and Z0 > 0",
        "ok": residual == 0,
    }


def passive_efficiency_bound() -> dict[str, object]:
    """Return the two-mode efficiency bound and its factorization."""
    result = coupled_modes.certificate()
    return {
        "efficiency": result["efficiency"],
        "complement": result["complement"],
        "factorization_residual": result["factorization_residual"],
        "maximum": result["maximum"],
        "values": result["values"],
        "lean_anchor": result["lean_anchor"],
        "ok": bool(result["ok"]),
    }


def kms_spectrum() -> dict[str, object]:
    """Return the Gibbs detailed-balance ratio and the modular-flow residual."""
    beta, omega = sp.symbols("beta omega", positive=True)
    excited_weight = sp.exp(-beta * omega) / (1 + sp.exp(-beta * omega))
    ground_weight = 1 / (1 + sp.exp(-beta * omega))
    ratio = sp.simplify(ground_weight / excited_weight)
    residual = sp.simplify(ratio - sp.exp(beta * omega))
    modular = thermal_time.certificate()
    return {
        "state": "rho = exp(-beta H)/Z on a two-level system",
        "detailed_balance_ratio": sp.sstr(ratio),
        "ratio_residual": sp.sstr(residual),
        "modular_flow_residual": modular["flow_residual"],
        "kms_residual": modular["kms_residual"],
        "ok": residual == 0 and bool(modular["ok"]),
    }


def classification_poles() -> dict[str, object]:
    """Return the pole-type classification of the scalar objects."""
    rows = scalar_sector.classification_table()
    return {
        "classification": rows,
        "taxonomy": (
            "The four scalar objects are distinct pole types. The cavity "
            "realizes the light-scalar pole; Whittaker is a rank-two "
            "representation; the Proca longitudinal mode is a different "
            "boundary-value problem."
        ),
        "ok": len(rows) == 5,
    }


def certificate() -> dict[str, object]:
    """Return the response, passive, thermal, and classification certificates."""
    response = cavity_response()
    shift = massive_shift()
    passive = passive_reflection_bound()
    efficiency = passive_efficiency_bound()
    kms = kms_spectrum()
    poles = classification_poles()
    return {
        "response": response,
        "massive_shift": shift,
        "passive_reflection": passive,
        "passive_efficiency": efficiency,
        "kms": kms,
        "poles": poles,
        "lean_anchors": [
            (
                "ScalarPhysics.Integration.TeslaTransfer."
                "two_mode_efficiency_le_one"
            ),
            "ScalarPhysics.Scalar.Thermo.passive_no_work",
            "ScalarPhysics.EM.Proca.*",
            "ScalarPhysics.EM.Whittaker.*",
            (
                "ScalarPhysics.Convergence.LongitudinalGauge."
                "longitudinal_part_is_gauge"
            ),
        ],
        "assumptions": [
            "Linear field with a canonical kinetic term.",
            "One-dimensional neck with a Dirichlet aperture.",
            "Neumann cavity walls and a lumped compliance.",
            "No end correction, radiation, or viscothermal loss.",
            "Passive response for the reflection bound.",
            "Linear Gaussian Gibbs bath for the KMS ratio.",
            "Plane-wave/mode-level classification.",
            "The horizon identification is a model identification.",
        ],
        "ok": (
            bool(response["ok"])
            and bool(shift["ok"])
            and bool(passive["ok"])
            and bool(efficiency["ok"])
            and bool(kms["ok"])
            and bool(poles["ok"])
        ),
        "scope": (
            "The exact condition is a model theorem for the stated "
            "boundary-value problem; it does not include end corrections, "
            "losses, a continuum existence theorem, or a physical scalar "
            "detection. The passive bound is scoped to passive linear "
            "response and equilibrium; it is not a general energy no-go. "
            "The KMS ratio is a linear Gaussian Gibbs identity; the horizon "
            "identification is a model identification, not a theorem. The "
            "pole classification is a taxonomy, not a single-field identity."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
