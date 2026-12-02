"""Symbolic certificate for the entropic derivation of Newtonian gravity.

The derivation uses Verlinde's inputs: a holographic screen, the Unruh
temperature, an entropy change proportional to the Compton wavelength, and
equipartition of the screen bits. The algebra is exact under those inputs; the
certificate does not derive general relativity and does not assert that the
screen is physical.

Screen entropy and temperature:

    S = 2 pi k_B m c x / hbar
    T = hbar a / (2 pi k_B c)

Entropic force:

    F = T dS/dx = m a

Holographic screen with N = A c^3/(G hbar) and equipartition
M c^2 = (1/2) N k_B T gives

    a = G M / r^2
"""

from __future__ import annotations

import sympy as sp


def entropic_force() -> sp.Expr:
    """Return F - m a for the screen entropy and Unruh temperature."""
    k_B, m, c, x, hbar, a = sp.symbols(
        "k_B m c x hbar a", positive=True
    )
    entropy = 2 * sp.pi * k_B * m * c * x / hbar
    temperature = hbar * a / (2 * sp.pi * k_B * c)
    force = sp.simplify(temperature * sp.diff(entropy, x))
    return sp.simplify(force - m * a)


def holographic_acceleration() -> sp.Expr:
    """Return a - G M/r^2 from N = A c^3/(G hbar) and equipartition."""
    A, G, hbar, c, M, r, k_B, temperature = sp.symbols(
        "A G hbar c M r k_B T", positive=True
    )
    bits = A * c**3 / (G * hbar)
    equipartition = sp.Eq(M * c**2, sp.Rational(1, 2) * bits * k_B * temperature)
    solved = sp.solve(equipartition, temperature)
    if len(solved) != 1:
        raise ValueError("equipartition is not linear in T")
    acceleration = 2 * sp.pi * k_B * c * solved[0] / hbar
    area = 4 * sp.pi * r**2
    return sp.simplify(acceleration.subs(A, area) - G * M / r**2)


def certificate() -> dict[str, object]:
    """Return the entropic-force and Newtonian-limit residuals."""
    force_residual = entropic_force()
    acceleration_residual = holographic_acceleration()
    return {
        "screen_entropy": "S = 2*pi*k_B*m*c*x/hbar",
        "unruh_temperature": "T = hbar*a/(2*pi*k_B*c)",
        "entropic_force": "F = T*dS/dx = m*a",
        "holographic_bits": "N = A*c^3/(G*hbar)",
        "equipartition": "M*c^2 = (1/2)*N*k_B*T",
        "acceleration": "a = G*M/r^2",
        "force_residual": sp.sstr(force_residual),
        "acceleration_residual": sp.sstr(acceleration_residual),
        "ok": force_residual == 0 and acceleration_residual == 0,
        "assumptions": [
            "A holographic screen with N = A c^3/(G hbar) bits.",
            "The Unruh temperature T = hbar a/(2 pi k_B c).",
            "The screen entropy change S = 2 pi k_B m c x/hbar.",
            "Equipartition M c^2 = (1/2) N k_B T.",
        ],
        "scope": (
            "Algebraic derivation under the stated holographic-screen and "
            "equipartition inputs. It is not a derivation of the Einstein "
            "equations and does not assert that the screen is physical."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
