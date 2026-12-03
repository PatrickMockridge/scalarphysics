# Lab 15 — Horizon identities: what is exact, what is empirical?

**Record:** Haramein/PSU horizon identities ·
**Status:** exact algebra given the PSU definitions; one empirical near-hit ·
**Type:** computational report ·
**What this lab tests:** identity versus empirical regularity.
{: .lab-meta }

## The question

The holofractographic record is a chain of exact identities plus one numerical
near-hit. The scalar question is not whether the algebra closes; it is what the
algebra establishes. This lab separates the exact identities from the empirical
regularity and asks whether the dilution is derived or relocated.

## Predict

Before reading the density table: is \(\rho_l/\eta_H\) exactly the critical
density, approximately it, or not at all? Is the proton-radius relation
\(r_p=4\bar\lambda_p\) derived or evaluated?

## The model

### The model

A Planck spherical unit has radius \(l_r=l_P/2\), volume
\(V_{ls}=\frac{4}{3}\pi l_r^3\), and equatorial area
\(A_{lc}=\pi l_r^2\). For a sphere of radius \(r\),

\[
\eta=\frac{A}{A_{lc}}=\frac{16r^2}{l_P^2},
\qquad
R=\frac{V}{V_{ls}}=\frac{8r^3}{l_P^3},
\qquad
\frac{R}{\eta}=\frac{r}{2l_P}.
\]

The holographic mass is \(m_h=(R/\eta)m_l\). The proton branch is the
factor-2-corrected

\[
m_p=2\frac{\eta}{R}m_l=2\phi m_l,
\qquad
\phi=\frac{2l_P}{r_p}=\frac{m_p}{2m_l}.
\]

The 2013 paper prints \(m_p'=(\eta/R)m_l\); its own numerical proton mass
requires the factor two. The certificate uses the corrected branch.

### The proton table

The predicted radius is \(r_p'=4l_Pm_P/m_p=0.841236\) fm. The table evaluates
the relation at three measured radii.

| Radius | Value (fm) | \(r_p/\bar\lambda_p\) | Predicted mass residual | \(4\phi^2\) |
|---|---:|---:|---:|---:|
| Muonic, 2010 | 0.84184 | 4.0029 | \(-7.2\times10^{-4}\) | \(5.8977\times10^{-39}\) |
| CODATA 2018 | 0.8414 | 4.0008 | \(-2.0\times10^{-4}\) | \(5.9038\times10^{-39}\) |
| CODATA 2014 | 0.8751 | 4.1610 | \(-3.9\times10^{-2}\) | \(5.4579\times10^{-39}\) |

The gravitational coupling is
\(Gm_p^2/(\hbar c)=5.9061\times10^{-39}\) for every row. The identity
\(4\phi^2=(m_p/m_l)^2\) is exact; the table's variation is the radius relation,
not a variation of the coupling.

### The critical-density table

With \(r_H=c/H_0\), \(H_0=67.4\) km s\(^{-1}\) Mpc\(^{-1}\), and
\(\eta_H=16r_H^2/l_P^2\):

| Quantity | Value |
|---|---:|
| \(r_H\) | \(1.3725\times10^{26}\) m |
| \(\eta_H\) | \(1.1538\times10^{123}\) |
| \(\rho_l\) | \(9.8450\times10^{96}\) kg m\(^{-3}\) |
| \(\rho_{\rm vac,QFT}\) | \(5.1548\times10^{96}\) kg m\(^{-3}\) |
| \(\rho_l/\eta_H\) | \(8.532854\times10^{-27}\) kg m\(^{-3}\) |
| \(\rho_{\rm crit}\) | \(8.532855\times10^{-27}\) kg m\(^{-3}\) |
| \(M_{\rm crit}\) | \(9.240958\times10^{52}\) kg |
| \(M_s(r_H)\) | \(9.240959\times10^{52}\) kg |

The identity \(\rho_l/\eta_H=\rho_{\rm crit}\) is exact up to the constant
rounding. The standard vacuum-catastrophe ratio is
\(\rho_{\rm vac,QFT}/\rho_{\rm crit}=6.04\times10^{122}\). The PSU surface
count is \(1.1538\times10^{123}\). The identity relocates the ratio into the
surface count; it does not derive the dilution.

### Entropy and time

For the CODATA 2018 proton radius,

\[
\eta_p=4.3362\times10^{40},
\qquad
\frac{S_{\rm BH}}{k_B}=8.5140\times10^{39},
\qquad
\frac{\eta_p}{S_{\rm BH}/k_B}=5.092958=\frac{16}{\pi}.
\]

The characteristic proton time and the near-horizon quantities are

\[
t_p=\frac{8\pi\hbar}{m_pc^2}=1.7631\times10^{-23}\ {\rm s},
\]

\[
m_h'=\frac{m_p}{2\phi^2}=5.6662\times10^{11}\ {\rm kg},
\qquad
\gamma=\frac{m_h'}{m_p}=3.3876\times10^{38},
\qquad
1-\frac{v}{c}=2\phi^4=4.3569\times10^{-78}.
\]

The horizon chain makes the algebra explicit. The characteristic time is four
Compton periods, \(t_p=4t_C\), and the thermal-period identity is
\(t_p\beta_H=64\pi^2t_P^2\) with \(\beta_H=8\pi Gm_p/c^3\). The holographic
mass is the Schwarzschild mass at the proton charge radius,
\(m_h'=m_h(r_p)=c^2r_p/(2G)\); it is not the proton rest mass. The exact
dilation ratio is
\(\gamma=1/(2\phi^2)=2/\alpha_G=r_p/r_{S,p}\); the numerical spread in the
table is the proton-radius near-hit. The chain and the QLF comparison are in
[the horizon-lab report](horizon-thermodynamics.md).

![Proton radius relation and the holographic density identity](../figures/holofractal_identities.png#only-light)
![Proton radius relation and the holographic density identity (dark)](../figures/holofractal_identities-dark.png#only-dark)

*Left: the measured proton radius divided by the reduced Compton wavelength,
against the value four. Right: the PSU density, the QFT vacuum density, the
holographic density \(\rho_l/\eta_H\), and the Friedmann critical density on a
logarithmic scale. The identity is the match between the last two bars. Model
output, not a measurement.*

## What you are seeing

The proton ratio sits near four, with the 2014 radius the outlier; the coupling
column is constant, so the variation is the radius relation, not a varying
coupling. The density bars show the match between \(\rho_l/\eta_H\) and
\(\rho_{\rm crit}\). The match is exact given the definitions; the dilution
\(\eta_H\) is the input, not the output.

## Check

!!! question "Check"
    The identity \(\rho_l/\eta_H=\rho_{\rm crit}\) is exact. Why is that not a
    derivation of the vacuum energy?

??? note "Answer"
    It relocates the ratio into the surface count. The dilution \(\eta_H\) and
    the proton-radius relation remain empirical or open; the algebra does not
    supply a mechanism. An identity can be exact and still not derive the
    quantity it relates.

## What this establishes

The holofractal identities are exact algebra given the PSU definitions and one
empirical near-hit. They add no scalar mode and do not derive the dilution. This
is the identity-versus-empirical distinction the thermal face needs; the full
status table is on
[the holofractographic page](../study/holofractographic-universe.md).

## Reproduce

```bash
SCALAR_FIGURE_THEME=light uv run python -m sims.holofractal_identities --quick
uv run python -m proofs.holofractal_identities
uv run pytest -q tests/test_proofs_holofractal_identities.py \
  tests/test_sims_holofractal_identities.py
```

The source is
[`sims/holofractal_identities.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/holofractal_identities.py).
The symbolic certificate is
[`proofs/holofractal_identities.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/holofractal_identities.py).

## What it does not show

!!! warning "Model, not measurement"
    This page reports a symbolic certificate and a numerical table. It is not a
    measurement of a proton, a vacuum medium, or a gravitational screen.

The calculation assumes the PSU radius is half the Planck length; the surface
count uses the equatorial disk and the volume count the sphere; the proton
branch is the factor-2-corrected one; the cosmological radius is the Hubble
radius; and the proton-radius relation is evaluated at the measured radii, not
derived.

The open conditions are a microscopic derivation of the dilution \(\eta_H\), a
dynamical derivation of \(r_p=4\bar\lambda_p\), and a physical realization of
the PSU medium. This lab reports the algebra and the residuals; it does not
close them.

## References

- [The holofractographic universe](../study/holofractographic-universe.md)
- [The horizon-lab report](horizon-thermodynamics.md)
- [The convergence](../convergence.md)
- [The Helmholtz convergence lab](helmholtz-limit.md)
- [Simulation review](../figures/simulations.md)

**Previous:** [Lab 14 — Kozyrev's arithmetic](kozyrev-consistency.md) · **Next:** [Lab 16 — Horizon thermodynamics](horizon-thermodynamics.md)
{: .lab-next }
