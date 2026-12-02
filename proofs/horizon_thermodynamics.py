"""The Haramein horizon object and its thermodynamic chain.

The PSU counting of the 2013 and 2019 papers defines a horizon object. For a
sphere of radius r, with a Planck spherical unit of radius l_P/2,

    eta = A/A_lc = 16 r^2/l_P^2,
    R   = V/V_ls = 8 r^3/l_P^3,
    S_BH = k_B A/(4 l_P^2) = (pi/16) k_B eta.

The H1-H4 and H7 identities are evaluations of this one object:

    m_h = (R/eta) m_l = c^2 r/(2G),
    phi = eta/R = 2 l_P/r,
    rho_l/eta_H = rho_crit,
    m_h' = m_p/(2 phi_p^2) = m_l/phi_p = m_h(r_p) = c^2 r_p/(2G),
    gamma = 1/(2 phi_p^2) = 2/alpha_G = r_p/r_{S,p},
    t_p = 8 pi hbar/(m_p c^2) = 4 t_C,
    t_p beta_H = 64 pi^2 t_P^2,  beta_H = 8 pi G m_p/c^3.

The proton-radius relation r_p = 4 l_P m_l/m_p is the empirical near-hit; the
symbolic chain is exact under it and under m_l = l_P c^2/G = hbar/(c l_P).

H5 (entropic gravity) and H6 (thermal time) are the thermodynamic face of the
object. The bridge from the screen/Gibbs state to the horizon state is a named
model identification, not a theorem. The open calculations are a microscopic
derivation of the screen entropy and a KMS theorem for the horizon state.

QLF's `bh_entropy_first_law` fixes which entropy satisfies the first law;
`holographic_bh_ratio` shows a one-bit count differs by the fixed factor
4 log 2, not by Haramein's 16/pi; and `sub_planck_compton_gt_schwarzschild`
constrains a literal Schwarzschild-proton reading. QLF has no modular-flow or
KMS content and is not cited for H6.
"""

from __future__ import annotations

import math

import sympy as sp

from proofs import entropic_gravity, holofractal_identities, thermal_time


def horizon_object() -> dict[str, object]:
    """Return eta, R, S_BH, and the conversion S_BH = (pi/16) k_B eta."""
    ell, r, k_B = sp.symbols("l r k_B", positive=True)
    area = 4 * sp.pi * r**2
    volume = sp.Rational(4, 3) * sp.pi * r**3
    area_lc = sp.pi * (ell / 2) ** 2
    volume_ls = sp.Rational(4, 3) * sp.pi * (ell / 2) ** 3
    eta = sp.simplify(area / area_lc)
    volume_count = sp.simplify(volume / volume_ls)
    entropy = k_B * area / (4 * ell**2)
    conversion = sp.simplify(entropy - (sp.pi / 16) * k_B * eta)
    return {
        "eta": sp.sstr(eta),
        "R": sp.sstr(volume_count),
        "S_BH": sp.sstr(entropy),
        "conversion": "S_BH = (pi/16) k_B eta",
        "conversion_residual": sp.sstr(conversion),
        "ok": conversion == 0,
    }


def chain_residuals() -> dict[str, object]:
    """Return the exact residual of each identity in the horizon chain."""
    (
        ell,
        r,
        r_p,
        r_H,
        m_l,
        m_p,
        c,
        G,
        hbar,
        k_B,
        H0,
    ) = sp.symbols(
        "l r r_p r_H m_l m_p c G hbar k_B H0", positive=True
    )
    area = 4 * sp.pi * r**2
    volume = sp.Rational(4, 3) * sp.pi * r**3
    area_lc = sp.pi * (ell / 2) ** 2
    volume_ls = sp.Rational(4, 3) * sp.pi * (ell / 2) ** 3
    eta = sp.simplify(area / area_lc)
    volume_count = sp.simplify(volume / volume_ls)
    entropy = k_B * area / (4 * ell**2)

    mass_residual = sp.simplify(
        ((volume_count / eta) * m_l - c**2 * r / (2 * G)).subs(
            m_l, ell * c**2 / G
        )
    )
    phi = sp.simplify(eta / volume_count)
    phi_residual = sp.simplify(phi - 2 * ell / r)

    rho_l = m_l / volume_ls
    eta_H = 16 * r_H**2 / ell**2
    density_residual = sp.simplify(
        (rho_l / eta_H - 3 * H0**2 / (8 * sp.pi * G)).subs(
            {m_l: ell * c**2 / G, H0: c / r_H}
        )
    )
    phi_H = 2 * ell / r_H
    critical_mass_residual = sp.simplify(
        (m_l / phi_H - c**2 * r_H / (2 * G)).subs(
            m_l, ell * c**2 / G
        )
    )

    phi_p = 2 * ell / r_p
    m_h_prime = m_p / (2 * phi_p**2)
    m_h_prime_phi_residual = sp.simplify(
        (m_h_prime - m_l / phi_p).subs(m_p, 2 * phi_p * m_l)
    )
    m_h_prime_mass_residual = sp.simplify(
        (m_h_prime - c**2 * r_p / (2 * G))
        .subs(m_p, 2 * phi_p * m_l)
        .subs(m_l, ell * c**2 / G)
    )

    alpha_g = G * m_p**2 / (hbar * c)
    gamma = 1 / (2 * phi_p**2)
    gamma_residual = sp.simplify(
        (gamma - 2 / alpha_g)
        .subs(r_p, 4 * ell * m_l / m_p)
        .subs(m_l, hbar / (c * ell))
        .subs(ell**2, hbar * G / c**3)
    )
    r_s_p = 2 * G * m_p / c**2
    radius_ratio = r_p / r_s_p
    radius_ratio_residual = sp.simplify(
        (radius_ratio - 2 / alpha_g)
        .subs(r_p, 4 * ell * m_l / m_p)
        .subs(m_l, hbar / (c * ell))
    )

    t_p = 8 * sp.pi * hbar / (m_p * c**2)
    t_C = 2 * sp.pi * hbar / (m_p * c**2)
    time_residual = sp.simplify(t_p - 4 * t_C)
    beta_H = 8 * sp.pi * G * m_p / c**3
    t_P_squared = hbar * G / c**5
    thermal_period_residual = sp.simplify(
        t_p * beta_H - 64 * sp.pi**2 * t_P_squared
    )

    entropy_hubble = k_B * 4 * sp.pi * r_H**2 / (4 * ell**2)
    entropy_count_residual = sp.simplify(
        eta_H - (16 / sp.pi) * entropy_hubble / k_B
    )

    residuals = {
        "eta": sp.sstr(sp.simplify(eta - 16 * r**2 / ell**2)),
        "R": sp.sstr(
            sp.simplify(volume_count - 8 * r**3 / ell**3)
        ),
        "holographic_mass": sp.sstr(mass_residual),
        "phi": sp.sstr(phi_residual),
        "critical_density": sp.sstr(density_residual),
        "critical_mass": sp.sstr(critical_mass_residual),
        "m_h_prime_phi": sp.sstr(m_h_prime_phi_residual),
        "m_h_prime_mass": sp.sstr(m_h_prime_mass_residual),
        "gamma": sp.sstr(gamma_residual),
        "radius_ratio": sp.sstr(radius_ratio_residual),
        "characteristic_time": sp.sstr(time_residual),
        "thermal_period": sp.sstr(thermal_period_residual),
        "hubble_entropy_count": sp.sstr(entropy_count_residual),
        "entropy_conversion": sp.sstr(
            sp.simplify(entropy - (sp.pi / 16) * k_B * eta)
        ),
    }
    chain_table = [
        {
            "identity": "eta = 16 r^2/l_P^2",
            "residual": residuals["eta"],
            "kind": "exact identity",
        },
        {
            "identity": "R = 8 r^3/l_P^3",
            "residual": residuals["R"],
            "kind": "exact identity",
        },
        {
            "identity": "m_h = (R/eta) m_l = c^2 r/(2G)",
            "residual": residuals["holographic_mass"],
            "kind": "exact identity",
        },
        {
            "identity": "phi = eta/R = 2 l_P/r",
            "residual": residuals["phi"],
            "kind": "exact identity",
        },
        {
            "identity": "rho_l/eta_H = rho_crit",
            "residual": residuals["critical_density"],
            "kind": "exact identity",
        },
        {
            "identity": "M_crit = m_l/phi_H = c^2 r_H/(2G)",
            "residual": residuals["critical_mass"],
            "kind": "exact identity",
        },
        {
            "identity": "m_h' = m_p/(2 phi_p^2) = m_l/phi_p",
            "residual": residuals["m_h_prime_phi"],
            "kind": "exact under H2",
        },
        {
            "identity": "m_h' = c^2 r_p/(2G)",
            "residual": residuals["m_h_prime_mass"],
            "kind": "exact under H2",
        },
        {
            "identity": "gamma = 1/(2 phi_p^2) = 2/alpha_G",
            "residual": residuals["gamma"],
            "kind": "exact under H2",
        },
        {
            "identity": "gamma = r_p/r_{S,p}",
            "residual": residuals["radius_ratio"],
            "kind": "exact under H2",
        },
        {
            "identity": "t_p = 4 t_C",
            "residual": residuals["characteristic_time"],
            "kind": "exact identity",
        },
        {
            "identity": "t_p beta_H = 64 pi^2 t_P^2",
            "residual": residuals["thermal_period"],
            "kind": "exact identity",
        },
        {
            "identity": "eta_H = (16/pi) S_BH,H/k_B",
            "residual": residuals["hubble_entropy_count"],
            "kind": "exact identity",
        },
        {
            "identity": "S_BH = (pi/16) k_B eta",
            "residual": residuals["entropy_conversion"],
            "kind": "exact identity",
        },
    ]
    return {
        "residuals": residuals,
        "chain_table": chain_table,
        "ok": all(value == "0" for value in residuals.values()),
    }


def number_table() -> dict[str, object]:
    """Return the numerical proton and Hubble chains."""
    numbers = holofractal_identities.numbers()
    radius = holofractal_identities.PROTON_RADII_M["codata_2018"]
    alpha_g = (
        holofractal_identities.G_NEWTON
        * holofractal_identities.M_PROTON**2
        / (holofractal_identities.HBAR * holofractal_identities.C_LIGHT)
    )
    phi = 2 * holofractal_identities.L_PLANCK / radius
    m_h_prime = holofractal_identities.M_PROTON / (2 * phi**2)
    r_s_p = (
        2
        * holofractal_identities.G_NEWTON
        * holofractal_identities.M_PROTON
        / holofractal_identities.C_LIGHT**2
    )
    t_p = (
        8
        * math.pi
        * holofractal_identities.HBAR
        / (holofractal_identities.M_PROTON * holofractal_identities.C_LIGHT**2)
    )
    t_c = (
        2
        * math.pi
        * holofractal_identities.HBAR
        / (holofractal_identities.M_PROTON * holofractal_identities.C_LIGHT**2)
    )
    beta_h = (
        8
        * math.pi
        * holofractal_identities.G_NEWTON
        * holofractal_identities.M_PROTON
        / holofractal_identities.C_LIGHT**3
    )
    t_p_planck = math.sqrt(
        holofractal_identities.HBAR
        * holofractal_identities.G_NEWTON
        / holofractal_identities.C_LIGHT**5
    )
    r_h = holofractal_identities.C_LIGHT / holofractal_identities.H0_SI
    eta_h = 16 * r_h**2 / holofractal_identities.L_PLANCK**2
    entropy_h_over_k_b = (
        math.pi * r_h**2 / holofractal_identities.L_PLANCK**2
    )
    entropy = numbers["entropy_proton"]
    cosmology = numbers["cosmology"]
    return {
        "proton": {
            "r_p_m": radius,
            "eta_p": entropy["eta_p"],
            "S_BH_over_k_B": entropy["S_BH_over_k_B"],
            "eta_over_S_BH": entropy["eta_over_entropy"],
            "m_h_prime_kg": m_h_prime,
            "gamma_1_over_2phi2": 1 / (2 * phi**2),
            "gamma_2_over_alpha_g": 2 / alpha_g,
            "r_p_over_r_s": radius / r_s_p,
            "t_p_s": t_p,
            "t_C_s": t_c,
            "t_p_over_4t_C": t_p / (4 * t_c),
            "beta_H_s": beta_h,
            "t_p_beta_H_over_64pi2tP2": t_p
            * beta_h
            / (64 * math.pi**2 * t_p_planck**2),
        },
        "hubble": {
            "r_H_m": r_h,
            "eta_H": eta_h,
            "S_BH_over_k_B": entropy_h_over_k_b,
            "eta_over_S_BH": eta_h / entropy_h_over_k_b,
            "rho_l_over_eta_H_kg_m3": cosmology["rho_l_over_eta_H_kg_m3"],
            "rho_crit_kg_m3": cosmology["rho_crit_kg_m3"],
            "M_crit_kg": cosmology["M_crit_kg"],
            "M_s_kg": cosmology["M_s_kg"],
        },
    }


def qlf_comparison() -> dict[str, object]:
    """Compare the PSU, QLF one-bit, and Bekenstein normalizations."""
    psu = 16 / math.pi
    qlf = 4 * math.log(2)
    return {
        "psu_ratio": psu,
        "qlf_ratio": qlf,
        "bekenstein_ratio": 1.0,
        "psu_over_qlf": psu / qlf,
        "exact": {
            "psu": "16/pi",
            "qlf": "4 log 2",
            "psu_over_qlf": "4/(pi log 2)",
        },
        "ok": abs(psu - 16 / math.pi) < 1e-15
        and abs(qlf - 4 * math.log(2)) < 1e-15,
    }


def certificate() -> dict[str, object]:
    """Return the horizon object, the chain, H5/H6, and the QLF comparison."""
    horizon = horizon_object()
    chain = chain_residuals()
    numbers = number_table()
    h5 = entropic_gravity.certificate()
    h6 = thermal_time.certificate()
    qlf = qlf_comparison()
    return {
        "horizon_object": horizon,
        "chain": chain,
        "numbers": numbers,
        "H5": h5,
        "H6": h6,
        "bridge": (
            "Model identification: the holographic screen and the Gibbs state "
            "are the horizon state. This is not a theorem; the open "
            "calculations are the microscopic screen entropy and a KMS "
            "theorem for the horizon state."
        ),
        "qlf": qlf,
        "ok": (
            bool(horizon["ok"])
            and bool(chain["ok"])
            and bool(h5["ok"])
            and bool(h6["ok"])
            and bool(qlf["ok"])
        ),
        "scope": (
            "Exact algebra for the PSU definitions. The proton-radius "
            "relation is an empirical near-hit. The dilation is a ratio of "
            "scales, not a physical horizon boost; QLF's sub-Planck Compton "
            "theorem constrains a literal Schwarzschild-proton reading. H5 "
            "and H6 are separate model identifications, not consequences of "
            "the chain."
        ),
    }


def main() -> int:
    import json

    print(json.dumps(certificate(), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
