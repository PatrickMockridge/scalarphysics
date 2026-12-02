# Computational lab: the horizon object and its thermodynamic chain

**Companion:** [the holofractographic universe](../study/holofractographic-universe.md),
[the holofractal identities lab](holofractal-identities.md), and
[the convergence](convergence.md)

!!! warning "Computational report, not a measurement"
    This page reports a symbolic certificate and a numerical table. The chain
    is exact algebra given the PSU definitions and the proton-radius relation;
    the proton-radius relation is an empirical near-hit. It is not a
    measurement of a proton, a vacuum medium, or a gravitational screen. The
    QLF comparison is a comparison of fixed normalizations, not empirical
    evidence.

## The horizon object

For a sphere of radius \(r\), with a Planck spherical unit of radius
\(l_r=l_P/2\),

\[
\eta=\frac{A}{A_{lc}}=\frac{4A}{\pi l_P^2}
=\frac{16r^2}{l_P^2},
\qquad
R=\frac{V}{V_{ls}}=\frac{8r^3}{l_P^3},
\]

\[
S_{\rm BH}=\frac{\pi}{16}k_B\eta
=\frac{k_BA}{4l_P^2}.
\]

The surface count \(\eta\) and the volume count \(R\) are one object. The mass,
the proton relation, the critical density, the entropy, and the characteristic
time are evaluations of it.

## The chain

All residuals are zero under the PSU definitions, the factor-2-corrected
proton branch \(r_p=4l_Pm_l/m_p\), and the Planck relations
\(m_l=l_Pc^2/G=\hbar/(cl_P)\).

| Identity | Residual | Kind |
|---|---|---:|---|
| \(\eta=16r^2/l_P^2\) | 0 | exact identity |
| \(R=8r^3/l_P^3\) | 0 | exact identity |
| \(m_h=(R/\eta)m_l=c^2r/(2G)\) | 0 | exact identity |
| \(\phi=\eta/R=2l_P/r\) | 0 | exact identity |
| \(\rho_l/\eta_H=\rho_{\rm crit}\) | 0 | exact identity |
| \(M_{\rm crit}=m_l/\phi_H=c^2r_H/(2G)\) | 0 | exact identity |
| \(m_h'=m_p/(2\phi_p^2)=m_l/\phi_p\) | 0 | exact under H2 |
| \(m_h'=c^2r_p/(2G)\) | 0 | exact under H2 |
| \(\gamma=1/(2\phi_p^2)=2/\alpha_G\) | 0 | exact under H2 |
| \(\gamma=r_p/r_{S,p}\) | 0 | exact under H2 |
| \(t_p=4t_C\) | 0 | exact identity |
| \(t_p\beta_H=64\pi^2t_P^2\) | 0 | exact identity |
| \(\eta_H=(16/\pi)S_{\rm BH,H}/k_B\) | 0 | exact identity |
| \(S_{\rm BH}=(\pi/16)k_B\eta\) | 0 | exact identity |

The characteristic time is

\[
t_p=\frac{8\pi\hbar}{m_pc^2}=1.763100\times10^{-23}\ {\rm s},
\qquad
t_C=\frac{2\pi\hbar}{m_pc^2}=4.407749\times10^{-24}\ {\rm s},
\]

so \(t_p=4t_C\). The Hawking period is
\(\beta_H=8\pi Gm_p/c^3=1.041313\times10^{-61}\ {\rm s}\), and
\(t_p\beta_H=64\pi^2t_P^2\).

## The proton chain

For the CODATA 2018 radius \(r_p=0.8414\) fm,

| Quantity | Value |
|---|---:|
| \(\eta_p\) | \(4.336159\times10^{40}\) |
| \(S_{\rm BH}/k_B\) | \(8.514029\times10^{39}\) |
| \(\eta_p/(S_{\rm BH}/k_B)\) | \(5.092958=16/\pi\) |
| \(m_h'\) | \(5.666215\times10^{11}\) kg |
| \(\gamma=1/(2\phi^2)\) | \(3.387625\times10^{38}\) |
| \(\gamma=2/\alpha_G\) | \(3.386301\times10^{38}\) |
| \(r_p/r_{S,p}\) | \(3.386963\times10^{38}\) |

The three \(\gamma\) values differ by the proton-radius near-hit: the exact
identity is \(\gamma=2/\alpha_G=r_p/r_{S,p}\), and the measured radius gives a
slightly different \(1/(2\phi^2)\). The spread is the empirical content, not a
failure of the algebra.

## The Hubble chain

With \(r_H=c/H_0\) and \(H_0=67.4\ {\rm km\,s^{-1}\,Mpc^{-1}}\),

| Quantity | Value |
|---|---:|
| \(r_H\) | \(1.372497\times10^{26}\) m |
| \(\eta_H\) | \(1.153780\times10^{123}\) |
| \(S_{\rm BH,H}/k_B\) | \(2.265441\times10^{122}\) |
| \(\eta_H/(S_{\rm BH,H}/k_B)\) | \(5.092958=16/\pi\) |
| \(\rho_l/\eta_H\) | \(8.532854\times10^{-27}\ {\rm kg\,m^{-3}}\) |
| \(\rho_{\rm crit}\) | \(8.532855\times10^{-27}\ {\rm kg\,m^{-3}}\) |
| \(M_{\rm crit}\) | \(9.240958\times10^{52}\) kg |
| \(M_s(r_H)\) | \(9.240959\times10^{52}\) kg |

The identity relocates the vacuum-catastrophe ratio into the surface count
\(\eta_H\). It is exact algebra; a microscopic derivation of the dilution is
open.

## The QLF comparison

The PSU count-to-entropy ratio is \(16/\pi\); the QLF one-bit count-to-BH ratio
is \(4\log2\); the Bekenstein normalization is one.

| Normalization | Value |
|---|---:|
| Bekenstein | 1.000000 |
| QLF \(4\log2\) | 2.772589 |
| PSU \(16/\pi\) | 5.092958 |
| PSU over QLF | 1.836896 |

The three are fixed normalizations, not the same constant. QLF's
`holographic_bh_ratio` proves that its ratio is a product of derived factors,
not a free parameter; the PSU ratio is the same kind of statement with a
different discretization. Do not conflate them.

### The sub-Planck theorem

QLF's `sub_planck_compton_gt_schwarzschild` proves that for a sub-Planck mass,
the Compton radius exceeds the Schwarzschild radius. With
\(\mu=m/m_P\), the ratio is

\[
\frac{r_S}{r_C}=2\mu^2,
\]

which crosses one at \(\mu^2=1/2\). The proton has
\(\mu=7.686\times10^{-20}\), so \(r_S/r_C=1.182\times10^{-38}\). The proton is
not a Schwarzschild hole at its charge radius. The exact ratio
\(\gamma=r_p/r_{S,p}\) survives as a dimensionless comparison of scales; a
literal horizon-boost reading at \(r_p\) is excluded. The theorem does not
refute the algebra; it fixes its domain.

![Fixed normalizations and the sub-Planck radius ratio](../figures/horizon_thermodynamics.png#only-light)
![Fixed normalizations and the sub-Planck radius ratio (dark)](../figures/horizon_thermodynamics-dark.png#only-dark)

*Left: the three fixed count-to-entropy normalizations on a logarithmic scale.
Right: the QLF sub-Planck ratio \(r_S/r_C=2\mu^2\) versus \(\mu\); the proton
lies far on the Compton side, below the crossing at \(\mu^2=1/2\).*

## Reproduce

```bash
uv run python -m proofs.horizon_thermodynamics
SCALAR_FIGURE_THEME=light uv run python -m sims.horizon_thermodynamics --quick
uv run pytest -q tests/test_proofs_horizon_thermodynamics.py \
  tests/test_sims_horizon_thermodynamics.py
```

The sources are
[`proofs/horizon_thermodynamics.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/horizon_thermodynamics.py)
and
[`sims/horizon_thermodynamics.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/horizon_thermodynamics.py).

## What the calculation assumes

- The PSU radius is half the Planck length, \(l_r=l_P/2\).
- The surface count uses the equatorial disk \(\pi l_r^2\); the volume count
  uses the sphere \(\frac{4}{3}\pi l_r^3\).
- The proton branch is the factor-2-corrected one, matching the paper's own
  numerical mass.
- The proton radius relation \(r_p=4\bar\lambda_p\) is evaluated at the
  measured radii, not derived.
- H5 and H6 are the thermodynamic face of the object; the bridge from the
  screen/Gibbs state to the horizon state is a model identification.

The open conditions are a microscopic derivation of the dilution \(\eta_H\), a
dynamical derivation of \(r_p=4\bar\lambda_p\), a derivation of the screen
entropy, and a KMS theorem for the horizon state. QLF has no modular-flow or
KMS content and is not cited for H6.

## References

- [The holofractographic universe](../study/holofractographic-universe.md)
- [The holofractal identities lab](holofractal-identities.md)
- [The convergence](convergence.md)
- [The QLF crosswalk](../analysis/qlf/index.md)
- N. Haramein, "Quantum Gravity and the Holographic Mass," *Physical Review &
  Research International* 3(4), 270-292 (2013).
- N. Haramein and A. Val Baker, "Resolving the Vacuum Catastrophe: A
  Generalized Holographic Approach," *Journal of High Energy Physics,
  Gravitation and Cosmology* 5(2), 412-424 (2019).
  [doi:10.4236/jhepgc.2019.52023](https://doi.org/10.4236/jhepgc.2019.52023).
