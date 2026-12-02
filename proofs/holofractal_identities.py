"""Symbolic and numerical certificates for the holofractal identities.

Source equations are Haramein's Planck-spherical-unit (PSU) counting and the
2019 critical-density relation. The module proves the algebraic identities
exactly and reports the numerical residuals against CODATA constants.

Definitions, following the 2013 paper:

    l_r = l/2
    V_ls = (4/3) pi l_r^3
    A_lc = pi l_r^2
    eta = A/A_lc
    R = V/V_ls
    m_h = (R/eta) m_l

For a sphere, R/eta = r/(2l), so m_h = c^2 r/(2G) = m_s.

The proton branch uses the factor-2-corrected relation

    m_p = 2 (eta/R) m_l = 2 phi m_l,
    phi = eta/R = 2l/r_p = m_p/(2m_l),
    r_p = 4 l m_l/m_p = 4 lambda_bar_p,
    4 phi^2 = (m_p/m_l)^2 = G m_p^2/(hbar c).

The 2013 paper prints m_p' = (eta/R) m_l but its own numerical proton mass
requires the factor 2; the certificate uses the corrected branch and records
the inconsistency.

The 2019 critical-density identity is

    rho_l/eta_H = 3 H_0^2/(8 pi G) = rho_crit,
    M_crit = m_l/phi_H = c^2 r_H/(2G) = M_s(r_H).

The identities are exact given the PSU definitions. The only empirical input
is r_p = 4 lambda_bar_p; the certificate reports its numerical residual. It
does not assert that the PSU vacuum is physical.
"""

from __future__ import annotations

import math

import sympy as sp

# CODATA 2018 / IAU values in SI.
L_PLANCK = 1.616255e-35
M_PLANCK = 2.176434e-8
C_LIGHT = 2.99792458e8
G_NEWTON = 6.67430e-11
HBAR = 1.054571817e-34
K_B = 1.380649e-23
M_PROTON = 1.67262192369e-27
H0_SI = 67.4 * 1000.0 / 3.0856775814913673e22

PROTON_RADII_M = {
    "muonic_2010": 0.84184e-15,
    "codata_2018": 0.8414e-15,
    "codata_2014": 0.8751e-15,
}


def psu_counts() -> dict[str, sp.Expr]:
    """Surface count, volume count, and their ratio for a sphere."""
    ell, r = sp.symbols("l r", positive=True)
    area = 4 * sp.pi * r**2
    volume = sp.Rational(4, 3) * sp.pi * r**3
    eta = sp.simplify(area / (sp.pi * (ell / 2) ** 2))
    count = sp.simplify(volume / (sp.Rational(4, 3) * sp.pi * (ell / 2) ** 3))
    ratio = sp.simplify(count / eta)
    return {
        "eta": eta,
        "R": count,
        "R_over_eta": ratio,
        "residual": sp.simplify(ratio - r / (2 * ell)),
    }


def holographic_mass_identity() -> sp.Expr:
    """m_h = (R/eta) m_l equals c^2 r/(2G) when m_l = l c^2/G."""
    ell, r, m_l, c, G = sp.symbols("l r m_l c G", positive=True)
    ratio = r / (2 * ell)
    m_h = ratio * m_l
    residual = sp.simplify(m_h - c**2 * r / (2 * G))
    return sp.simplify(residual.subs(m_l, ell * c**2 / G))


def proton_relation_residuals() -> dict[str, sp.Expr]:
    """Exact residuals for m_p = 2 phi m_l and the coupling identity."""
    ell, r_p, m_l, hbar, c, G = sp.symbols(
        "l r_p m_l hbar c G", positive=True
    )
    phi = 2 * ell / r_p
    m_p = 2 * phi * m_l
    residual_mass = sp.simplify(m_p - 4 * ell * m_l / r_p)
    residual_phi = sp.simplify(4 * phi**2 - (m_p / m_l) ** 2)
    coupling = G * m_p**2 / (hbar * c) - (m_p / m_l) ** 2
    residual_coupling = sp.simplify(
        coupling.subs(G, hbar * c / m_l**2)
    )
    return {
        "mass": residual_mass,
        "phi": residual_phi,
        "coupling": residual_coupling,
    }


def critical_density_residuals() -> dict[str, sp.Expr]:
    """Exact residuals for rho_l/eta_H = rho_crit and M_crit = M_s."""
    m_l, ell, r_H, H_0, c, G = sp.symbols(
        "m_l l r_H H_0 c G", positive=True
    )
    rho_l = m_l / (sp.Rational(4, 3) * sp.pi * (ell / 2) ** 3)
    eta_H = 16 * r_H**2 / ell**2
    density_residual = sp.simplify(
        (rho_l / eta_H - 3 * H_0**2 / (8 * sp.pi * G)).subs(
            {m_l: ell * c**2 / G, H_0: c / r_H}
        )
    )
    phi_H = 2 * ell / r_H
    mass_residual = sp.simplify(
        (m_l / phi_H - c**2 * r_H / (2 * G)).subs(m_l, ell * c**2 / G)
    )
    return {
        "density": density_residual,
        "mass": mass_residual,
    }


def entropy_ratio_residual() -> sp.Expr:
    """eta = (16/pi) S_BH/k_B for a sphere."""
    A, ell, k_B = sp.symbols("A l k_B", positive=True)
    eta = 4 * A / (sp.pi * ell**2)
    s_bh = k_B * A / (4 * ell**2)
    return sp.simplify(eta - (16 / sp.pi) * s_bh / k_B)


def characteristic_time_residual() -> sp.Expr:
    """t_p = 4 h/E_p = 8 pi hbar/(m_p c^2)."""
    h, hbar, m_p, c, e_p = sp.symbols("h hbar m_p c E_p", positive=True)
    t_p = 4 * h / e_p
    return sp.simplify(
        t_p.subs({h: 2 * sp.pi * hbar, e_p: m_p * c**2})
        - 8 * sp.pi * hbar / (m_p * c**2)
    )


def dilation_series() -> sp.Expr:
    """Residual of 1 - v/c = 2 phi^4 to leading order."""
    phi = sp.symbols("phi", positive=True)
    series = sp.series(sp.sqrt(1 - 4 * phi**4), phi, 0, 5).removeO()
    return sp.simplify((1 - series) - 2 * phi**4)


def numbers() -> dict[str, object]:
    """Numerical residuals and the paper's key values in SI units."""
    lambda_bar = HBAR / (M_PROTON * C_LIGHT)
    proton_rows = []
    for name, radius in PROTON_RADII_M.items():
        phi = 2 * L_PLANCK / radius
        m_pred = 2 * phi * M_PLANCK
        r_pred = 4 * L_PLANCK * M_PLANCK / M_PROTON
        alpha_g = G_NEWTON * M_PROTON**2 / (HBAR * C_LIGHT)
        proton_rows.append(
            {
                "radius_name": name,
                "radius_m": radius,
                "phi": phi,
                "mass_predicted_kg": m_pred,
                "mass_rel_residual": m_pred / M_PROTON - 1.0,
                "radius_predicted_m": r_pred,
                "radius_over_lambdabar": radius / lambda_bar,
                "four_phi_squared": 4 * phi**2,
                "alpha_g": alpha_g,
                "coupling_rel_residual": 4 * phi**2 / alpha_g - 1.0,
            }
        )

    r_h = C_LIGHT / H0_SI
    eta_h = 16 * r_h**2 / L_PLANCK**2
    rho_l = M_PLANCK / ((4 / 3) * math.pi * (L_PLANCK / 2) ** 3)
    rho_vac = M_PLANCK / L_PLANCK**3
    rho_crit = 3 * H0_SI**2 / (8 * math.pi * G_NEWTON)
    m_crit = M_PLANCK / (2 * L_PLANCK / r_h)
    m_s = C_LIGHT**2 * r_h / (2 * G_NEWTON)

    radius = PROTON_RADII_M["codata_2018"]
    area = 4 * math.pi * radius**2
    eta_p = 4 * area / (math.pi * L_PLANCK**2)
    s_bh = K_B * area / (4 * L_PLANCK**2)
    phi = 2 * L_PLANCK / radius
    m_h_prime = M_PROTON / (2 * phi**2)

    return {
        "lambda_bar_p_m": lambda_bar,
        "proton_rows": proton_rows,
        "cosmology": {
            "r_H_m": r_h,
            "eta_H": eta_h,
            "rho_l_kg_m3": rho_l,
            "rho_vac_qft_kg_m3": rho_vac,
            "rho_l_over_eta_H_kg_m3": rho_l / eta_h,
            "rho_crit_kg_m3": rho_crit,
            "rho_l_over_rho_crit": rho_l / rho_crit,
            "M_crit_kg": m_crit,
            "M_s_kg": m_s,
            "mass_rel_residual": m_crit / m_s - 1.0,
        },
        "entropy_proton": {
            "eta_p": eta_p,
            "S_BH_over_k_B": s_bh / K_B,
            "eta_over_entropy": eta_p / (s_bh / K_B),
            "expected_ratio": 16 / math.pi,
        },
        "time": {
            "phi": phi,
            "t_p_s": 8 * math.pi * HBAR / (M_PROTON * C_LIGHT**2),
            "m_h_prime_kg": m_h_prime,
            "gamma": m_h_prime / M_PROTON,
            "one_minus_v_over_c": 2 * phi**4,
        },
    }


def certificate() -> dict[str, object]:
    """Return the symbolic residuals and the numerical table."""
    counts = psu_counts()
    mass = holographic_mass_identity()
    proton = proton_relation_residuals()
    critical = critical_density_residuals()
    entropy = entropy_ratio_residual()
    time_residual = characteristic_time_residual()
    dilation = dilation_series()
    residuals = {
        "psu_ratio": sp.sstr(counts["residual"]),
        "holographic_mass": sp.sstr(mass),
        "proton_mass": sp.sstr(proton["mass"]),
        "proton_phi": sp.sstr(proton["phi"]),
        "proton_coupling": sp.sstr(proton["coupling"]),
        "critical_density": sp.sstr(critical["density"]),
        "critical_mass": sp.sstr(critical["mass"]),
        "entropy_ratio": sp.sstr(entropy),
        "characteristic_time": sp.sstr(time_residual),
        "dilation_series": sp.sstr(dilation),
    }
    numeric = numbers()
    ok = all(value == "0" for value in residuals.values())
    return {
        "definitions": {
            "l_r": "l/2",
            "V_ls": "(4/3) pi (l/2)^3",
            "A_lc": "pi (l/2)^2",
            "eta": "A/A_lc",
            "R": "V/V_ls",
            "m_h": "(R/eta) m_l",
        },
        "residuals": residuals,
        "numbers": numeric,
        "ok": ok,
        "scope": (
            "Algebraic identities from the 2013 PSU counting and the 2019 "
            "critical-density relation. The proton-radius relation is a "
            "numerical near-hit; the factor-2-corrected proton branch is used "
            "and the paper's printed factor is recorded. No measurement and "
            "no assertion that the PSU vacuum is physical."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
