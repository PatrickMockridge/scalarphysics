# The holofractographic universe: the horizon object, entropy, and time

**Status of this page:** a mathematical exploration. It adds no claim ID,
moves no status, tier, qualifier, or component, and reports no measurement. The
Haramein identities are algebraic; the proton-radius relation is a numerical
near-hit; the critical-density identity is algebra. The open conditions are
stated as conditions.

This page takes the holofractographic model on its own terms: it states the
model's equations, proves which of them are identities, tests the one empirical
relation, and gives the entropy, gravity, and time results their precise form.
The results are evaluations of one horizon object, not a list of separate
factoids. The QLF findings are used as T3 structural elucidation, never as
empirical evidence.

## What the model asserts

Nassim Haramein's holofractographic programme treats the vacuum as a medium of
Planck spherical units (PSUs). A PSU is a Planck-mass oscillator with radius
half the Planck length:

\[
l_r=\frac{l_P}{2},
\qquad
V_{ls}=\frac{4}{3}\pi l_r^3,
\qquad
A_{lc}=\pi l_r^2 .
\]

The surface count \(\eta\) and the volume count \(R\) of a region are

\[
\eta=\frac{A}{A_{lc}},
\qquad
R=\frac{V}{V_{ls}},
\]

and the holographic gravitational mass is

\[
m_h=\frac{R}{\eta}m_l .
\]

For a sphere, \(R/\eta=r/(2l_P)\), so the holographic mass is the Schwarzschild
mass. The proton is treated as a holographic entity: the inverse ratio with a
factor two gives its mass, and the charge radius is four reduced Compton
wavelengths. The same counting, applied to the Hubble horizon, gives the
critical density. The model also defines a characteristic proton frequency and
a near-horizon mass dilation.

The sources are Haramein's 2013 paper on the holographic mass, the 2019 paper
on the vacuum catastrophe, the 2010 Schwarzschild-proton paper, and the 2023
screening paper. The 2013 paper prints the proton relation as
\(m_p'=(\eta/R)m_l\), but its own numerical proton mass requires the
factor-2-corrected branch

\[
m_p=2\frac{\eta}{R}m_l=2\phi m_l .
\]

This page uses the corrected branch and records the inconsistency. The
correction is not a reinterpretation: it is the branch that reproduces the
paper's own \(1.6714213\times10^{-24}\) g.

## The horizon object

The surface count, the volume count, and the Bekenstein-Hawking entropy are one
object. For a sphere of radius \(r\),

\[
\eta=\frac{4A}{\pi l_P^2}=\frac{16r^2}{l_P^2},
\qquad
R=\frac{8r^3}{l_P^3},
\]

\[
S_{\rm BH}=\frac{\pi}{16}k_B\eta
=\frac{k_BA}{4l_P^2}.
\]

In the response language, this is the area-law limit of the cavity response:
the response's density of states is replaced by the area law, and the thermal
face is evaluated at the Hawking temperature. The exact-to-lumped pole, the
passive bound, and the KMS face are on
[the cavity response](helmholtz-response.md). The horizon identification remains
a model identification, not a theorem.

The mass, the proton relation, the critical density, the entropy, and the
characteristic time are evaluations of this object. The chain is exact under
the PSU definitions, the factor-2-corrected proton branch
\(r_p=4l_Pm_l/m_p\), and the Planck relations
\(m_l=l_Pc^2/G=\hbar/(cl_P)\):

\[
m_h=\frac{R}{\eta}m_l=\frac{c^2r}{2G},
\qquad
\phi=\frac{\eta}{R}=\frac{2l_P}{r},
\qquad
\frac{\rho_l}{\eta_H}=\rho_{\rm crit},
\]

\[
m_h'=\frac{m_p}{2\phi^2}=\frac{m_l}{\phi}
=m_h(r_p)=\frac{c^2r_p}{2G},
\]

\[
\gamma=\frac{1}{2\phi^2}=\frac{2}{\alpha_G}
=\frac{r_p}{r_{S,p}},
\qquad
t_p=4t_C,
\qquad
t_p\beta_H=64\pi^2t_P^2,
\]

with \(\beta_H=8\pi Gm_p/c^3\) the Hawking period. The symbolic certificate
is
[`proofs/horizon_thermodynamics.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/horizon_thermodynamics.py);
the numerical chain is in
[the horizon-lab report](../lab/horizon-thermodynamics.md).

The empirical inputs are the proton-radius relation
\(r_p=4\bar\lambda_p\) and the Hubble constant \(H_0\). The numerical spread
in \(\gamma\) is the proton-radius near-hit, not a variation of the algebra.

## The holographic mass is the Schwarzschild mass

**Theorem H1.** For a sphere of radius \(r\),

\[
\frac{R}{\eta}=\frac{r}{2l_P},
\qquad
m_h=\frac{r}{2l_P}m_l=\frac{c^2r}{2G}=m_s .
\]

**Proof.** The surface area is \(4\pi r^2\) and the PSU equatorial disk is
\(\pi l_r^2=\pi l_P^2/4\), so \(\eta=16r^2/l_P^2\). The volume is
\(\frac{4}{3}\pi r^3\) and the PSU volume is \(\frac{\pi}{6}l_P^3\), so
\(R=8r^3/l_P^3\). The ratio is \(R/\eta=r/(2l_P)\). The Planck mass and length
satisfy \(m_P/l_P=c^2/G\), so \(m_h=(r/(2l_P))m_P=c^2r/(2G)\). The right-hand
side is the Schwarzschild mass at radius \(r\).

The identity is exact for every radius. It is not a prediction: it says the
surface-to-volume PSU ratio reproduces the Schwarzschild mass by construction.
The certificate is in
[`proofs/holofractal_identities.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/holofractal_identities.py).

## The proton relations

**Theorem H2.** With \(\phi=\eta/R=2l_P/r_p\),

\[
m_p=2\phi m_l,
\qquad
r_p=\frac{4l_Pm_l}{m_p}=4\bar\lambda_p,
\qquad
4\phi^2=\left(\frac{m_p}{m_l}\right)^2=\frac{Gm_p^2}{\hbar c}.
\]

**Proof.** The first relation is the factor-2-corrected branch. The second is
the same relation solved for \(r_p\), using \(l_Pm_P=\hbar/c\). The third
follows by squaring \(m_p=2\phi m_l\) and using \(m_l^2=\hbar c/G\). The
gravitational constant cancels, so the relation is not a derivation of the
proton mass from Planck-scale gravity; it is an algebraic restatement of the
radius relation.

The empirical content is the radius relation. The certificate evaluates it at
three measured radii:

| Radius | Value (fm) | \(r_p/\bar\lambda_p\) | Predicted mass residual |
|---|---:|---:|---:|
| Muonic, 2010 | 0.84184 | 4.0029 | \(-7.2\times10^{-4}\) |
| CODATA 2018 | 0.8414 | 4.0008 | \(-2.0\times10^{-4}\) |
| CODATA 2014 | 0.8751 | 4.1610 | \(-3.9\times10^{-2}\) |

The predicted radius is \(r_p'=4l_Pm_p^{-1}m_P=0.841236\) fm, the value the
2013 paper reports. The relation is a numerical near-hit at the muonic and
2018 radii and a four-percent miss at the older CODATA radius. That spread is
the empirical content: the relation is a regularity of the measured radius, not
a parameter-free derivation.

The coupling identity is also exact given the radius relation. At the muonic
radius, \(4\phi^2=5.89767\times10^{-39}\) and
\(Gm_p^2/(\hbar c)=5.90615\times10^{-39}\), a relative difference of
\(1.4\times10^{-3}\). The difference measures the same radius relation, not a
new coupling.

## The critical-density identity

**Theorem H3.** With \(\rho_l=m_l/V_{ls}\), \(\eta_H=16r_H^2/l_P^2\), and
\(r_H=c/H_0\),

\[
\frac{\rho_l}{\eta_H}
=\frac{3H_0^2}{8\pi G}
=\rho_{\rm crit},
\qquad
M_{\rm crit}=\frac{m_l}{\phi_H}
=\frac{c^2r_H}{2G}=M_s(r_H).
\]

**Proof.** The PSU density is
\(\rho_l=6m_l/(\pi l_P^3)\). Dividing by
\(\eta_H=16r_H^2/l_P^2\) gives
\(3m_l/(8\pi l_Pr_H^2)\). With \(m_l/l_P=c^2/G\) and \(H_0=c/r_H\), this is
\(3H_0^2/(8\pi G)\), the flat Friedmann critical density. The critical mass is
\(m_l/\phi_H=m_lr_H/(2l_P)=c^2r_H/(2G)\), the Schwarzschild mass at the Hubble
radius.

The certificate reports

\[
\rho_l=9.845\times10^{96}\ {\rm kg\,m^{-3}},
\qquad
\eta_H=1.154\times10^{123},
\]

\[
\frac{\rho_l}{\eta_H}=8.532854\times10^{-27}\ {\rm kg\,m^{-3}},
\qquad
\rho_{\rm crit}=8.532855\times10^{-27}\ {\rm kg\,m^{-3}}.
\]

The standard vacuum-catastrophe ratio is
\(\rho_{\rm vac,QFT}/\rho_{\rm crit}=6.04\times10^{122}\); the PSU surface
count is \(1.15\times10^{123}\). The identity relocates the ratio into
\(\eta_H\). It is exact algebra. The open question is a microscopic derivation
of why the vacuum energy is diluted by the surface count; the identity alone
does not supply that derivation, and this page does not claim that it resolves
the vacuum catastrophe.

## Entropy and the QLF normalization

The Bekenstein-Hawking entropy of a horizon of area \(A\) is

\[
S_{\rm BH}=k_B\frac{A}{4l_P^2}.
\]

The PSU surface count is \(\eta=4A/(\pi l_P^2)\), so

\[
S_{\rm BH}=\frac{\pi}{16}k_B\eta,
\qquad
\eta=\frac{16}{\pi}\frac{S_{\rm BH}}{k_B}.
\]

The PSU count is the Bekenstein-Hawking entropy up to \(16/\pi\approx5.09\).
For the proton radius, the certificate gives \(\eta_p=4.336\times10^{40}\) and
\(S_{\rm BH}/k_B=8.514\times10^{39}\). The factor \(16/\pi\) is the PSU
discretization, not the Bekenstein \(1/4\).

The pinned QLF supplies the structural comparison. Its
`QLF.HorizonFirstLaw.bh_entropy_first_law` proves that \(S_{\rm BH}=A/4\)
satisfies \(dS/dM=c^2/T_H\), and
`QLF.HorizonFirstLaw.naive_count_breaks_first_law` proves that a naive
one-bit-per-patch count breaks the first law by exactly its residual. That
supports the statement that \(S_{\rm BH}\) is the thermodynamic entropy and the
PSU count is a geometric count that must be converted. It does not supply the
conversion \(16/\pi\).

The QLF one-bit count has its own fixed ratio,
`QLF.HolographicDensity.holographic_bh_ratio`:
\(4\log2\approx2.772589\). The three normalizations are

| Normalization | Value |
|---|---:|
| Bekenstein | 1.000000 |
| QLF \(4\log2\) | 2.772589 |
| PSU \(16/\pi\) | 5.092958 |
| PSU over QLF | 1.836896 |

They are the same kind of statement — a fixed count-to-entropy constant — with
different discretizations. They are not the same constant, and this page does
not conflate them.

## Gravity as an entropy gradient

The entropic derivation uses four inputs: a holographic screen with
\(N=Ac^3/(G\hbar)\) bits, the Unruh temperature
\(T=\hbar a/(2\pi k_Bc)\), a screen entropy change
\(S=2\pi k_Bmcx/\hbar\), and equipartition \(Mc^2=\frac12Nk_BT\). Then

\[
F=T\frac{\Delta S}{\Delta x}
=\frac{\hbar a}{2\pi k_Bc}\frac{2\pi k_Bmc}{\hbar}
=ma,
\]

and with \(A=4\pi r^2\),

\[
a=\frac{GM}{r^2}.
\]

The algebra is exact under the four inputs. The derivation recovers Newton's
law from an entropy gradient; it is not a derivation of the Einstein equations,
and it does not assert that the screen is a physical object. The horizon object
supplies the area normalization and \(S_{\rm BH}\); the screen is a model
identification of that object. QLF's
`QLF.einstein_coupling_from_thermodynamics` proves
\(8\pi G=2\pi/\eta_{\rm ent}\) with \(\eta_{\rm ent}=1/(4G)\): the entropy
density is the Einstein coupling. That is the same thermodynamic face, not a
derivation of the full tensor equations. The certificate is in
[`proofs/entropic_gravity.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/entropic_gravity.py).

## Time: the proton clock, the horizon, and thermal time

The 2013 paper defines a proton characteristic frequency and period:

\[
f_p=\frac{E_p}{4h},
\qquad
t_p=\frac{1}{f_p}=\frac{8\pi\hbar}{m_pc^2}
=1.763\times10^{-23}\ {\rm s}.
\]

With \(m_h'=m_p/(2\phi^2)\), the near-horizon dilation is

\[
\frac{v}{c}=\sqrt{1-4\phi^4},
\qquad
1-\frac{v}{c}\approx2\phi^4=4.357\times10^{-78},
\qquad
\gamma=\frac{m_h'}{m_p}=\frac{1}{2\phi^2}=3.388\times10^{38}.
\]

The horizon chain makes the algebra explicit:
\(m_h'=m_h(r_p)=c^2r_p/(2G)\),
\(\gamma=2/\alpha_G=r_p/r_{S,p}\), \(t_p=4t_C\), and
\(t_p\beta_H=64\pi^2t_P^2\). The holographic mass \(m_h'=5.666\times10^{11}\)
kg is the Schwarzschild mass at the proton charge radius; it is not the proton
rest mass. The dilation is a ratio of scales, not a physical horizon boost.

QLF's `QLF.sub_planck_compton_gt_schwarzschild` fixes the domain. For a
sub-Planck mass \(\mu=m/m_P\),

\[
\frac{r_S}{r_C}=2\mu^2,
\]

which crosses one at \(\mu^2=1/2\). The proton has
\(\mu=7.686\times10^{-20}\), so \(r_S/r_C=1.182\times10^{-38}\): the proton is
not a Schwarzschild hole at its charge radius. A literal identification of the
charge radius with a horizon is excluded. The exact ratio
\(\gamma=r_p/r_{S,p}\) survives as a dimensionless comparison of scales. The
theorem does not refute the algebra; it fixes its domain.

The precise form of the time recontextualization is the thermal-time identity.
For a finite-dimensional Gibbs state \(\rho=e^{-\beta H}/Z\), the modular flow

\[
\sigma_t(A)=\rho^{it}A\rho^{-it}
=e^{-i\beta tH}Ae^{i\beta tH}
\]

equals Hamiltonian evolution in the rescaled parameter \(\tau=\beta t\) (with
\(\hbar=1\); \(\tau=\beta\hbar t\) restored). It satisfies the KMS condition

\[
\omega\bigl(A\sigma_{i\beta}(B)\bigr)=\omega(BA),
\qquad
\omega(X)=\operatorname{Tr}(\rho X).
\]

The certificate checks the matrix identity and the KMS condition for a generic
two-level system. This is the finite-dimensional form of the thermal-time
hypothesis: time is the modular flow of the state, and in equilibrium it
coincides with Hamiltonian time. The theorem is an identity for Gibbs states;
the hypothesis for an arbitrary state is a separate claim. The horizon object
supplies the inverse temperature \(\beta_H=8\pi Gm_p/c^3\); the bridge from the
Gibbs state to the horizon state is a model identification, not a theorem. QLF
has no modular-flow or KMS content, so it is not cited for H6. The certificate
is in
[`proofs/thermal_time.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/thermal_time.py).

There are now four time concepts on the site, and they are distinct:

| Time concept | What it is | Where it is proved |
|---|---|---|
| ADM lapse | proper-time rate along a foliation, \(d\tau=N\,dt\) | [the clock-field certificate](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/clock_field.py) |
| Thermal time | modular flow of the state, \(\tau=\beta t\) for a Gibbs state | [the thermal-time certificate](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/thermal_time.py) |
| Proton clock | the characteristic period \(t_p=4t_C\) | [the horizon chain](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/horizon_thermodynamics.py) |
| Resonator frequency | a scalar rate of a cavity mode | [the Helmholtz lab](../lab/helmholtz-limit.md) |

The four are linked by the mathematics of a scalar rate, not by an identity of
the fields. The ADM lapse is geometric; the modular flow is state-dependent;
the proton clock is a Compton-scale period; the resonator frequency is a cavity
eigenvalue. The convergence is that all four are scalar rates with a lumped or
equilibrium limit.

## What the QLF establishes

The QLF is pinned at commit
`69f6ae274b8ec8a26d46125e83c06e1de76756b1` and is catalogued as a T3
structural-elucidation source. It is not empirical evidence, its physical
bridges are open, and no QLF result moves a claim status or tier. The detailed
crosswalk is on [the QLF page](../analysis/qlf/index.md).

| QLF theorem | Relation | What it supports | What it does not |
|---|---|---|---|
| `QLF.HorizonFirstLaw.bh_entropy_first_law` | support | \(S_{\rm BH}=A/4\) is the thermodynamic entropy; the first law fixes it | the PSU \(16/\pi\) or a microscopic vacuum |
| `QLF.HorizonFirstLaw.naive_count_breaks_first_law` | support | a naive one-bit count is not the thermodynamic entropy | the conversion to \(16/\pi\) |
| `QLF.HolographicDensity.holographic_bh_ratio` | structural analogy | the count-to-BH ratio is a fixed product, not a free parameter | the numerical value \(16/\pi\) |
| `QLF.einstein_coupling_from_thermodynamics` | support | \(8\pi G=2\pi/\eta_{\rm ent}\); the entropic coefficient | the screen entropy or the Einstein equations |
| `QLF.CensusTemperature.inv_censusTemperature` | suggestive | \(\beta=dS/dE\) in the discrete census | a KMS theorem or H6 |
| `QLF.markov_blanket_local_clock` | suggestive | one \(\log2\) per closure tick; a state-dependent clock | modular flow or H6 |
| `QLF.ZFAFirstPassageClock.nested_vs_adjacent_ratio` | suggestive | a discrete dilation ratio equal to a depth ratio | a continuum lapse or H6 |
| `QLF.sub_planck_compton_gt_schwarzschild` | constraint | the proton is not a Schwarzschild hole at its charge radius | a literal horizon boost at \(r_p\); it does not refute the algebra |
| `QLF.mass_depth_product`, `QLF.lighter_is_deeper` | structural | mass-depth structure; lighter is deeper | a derivation of hadron masses |

The QLF is silent on the PSU \(16/\pi\), the proton time \(t_p\), and the
\(2\phi^4\) dilation. It has no Tomita-Takesaki, modular-flow, or KMS content.
Citing it as empirical support for Haramein would be an overreach; citing it
for the structural form of the entropy normalization, the fixed count ratio,
and the discrete clock/dilation results is accurate.

## The scalar convergence: the Helmholtz resonator and the scalar sector

The Helmholtz resonator is the lumped limit of a field in a cavity. Its exact
first-mode condition is

\[
x\tan x=\alpha,
\qquad
x=kL,
\qquad
\alpha=\frac{SL}{V}.
\]

The derivation uses the one-dimensional wave equation in the neck, a Neumann
cavity, a Dirichlet aperture, the lumped compliance
\(C=V/(\rho c^2)\), and impedance matching. It does not use the equation of
state of a gas. The acoustic pressure is one realization; an independent scalar
field \(\phi\) with the same boundary conditions is another. The field \(\phi\)
is the scalar potential of the convergence ansatz; the resonator is its lumped
cavity model. This is the scalar realization theorem, and it is the convergence
example the site needed: the Helmholtz resonator is a theorem about the scalar
sector, not an acoustic analogy.

The classification theorem on [the scalar sector](scalar-sector.md) places the
resonator in the independent-light-scalar row, not the gauge row. The
conducting-cavity electrostatic potential has Dirichlet walls and is a
different boundary-value problem; it is not claimed.

The massive scalar sharpens the result. For
\(\partial_\mu\partial^\mu\phi-\mu^2\phi=0\), the condition is the same
\(x\tan x=\alpha\) with \(x=\kappa L\) and
\(\kappa^2=\omega^2/c^2-\mu^2\). The lumped frequency is

\[
\omega_0^2=c^2\mu^2+\frac{c^2S}{LV},
\]

and the relative correction is

\[
\frac{\omega}{\omega_0}-1
=-\frac{\alpha}{6}\frac{\alpha}{\mu^2L^2+\alpha}
+O(\alpha^2).
\]

The mass shifts the leading frequency, imposes the cutoff \(\omega>c\mu\), and
suppresses the finite-length correction. The massless case recovers
\(-\alpha/6\). The acoustic resonator is the massless realization; the massive
scalar is the shifted case.

The mode count is a model identification, not a derivation from a conducting
cavity. The algebraic count is \(N_{\rm modes}=2+I_\phi+I_\chi\). A cavity
realizes \(I_\phi=1\) when it is modelled as supporting an independent scalar
mode with the stated boundary conditions; the two transverse electromagnetic
modes are the Maxwell block. The count is \(3\) for \(I_\phi=1\),
\(I_\chi=0\), matching the conditional sector map.

The PSU vacuum is a candidate realization of the \(\phi\) sector: a scalar
medium with a Planck cutoff; a cavity in that medium would obey the same
Helmholtz condition. The identification is a model choice, not a derivation of
the PSU vacuum from the resonator. What the resonator supplies is the
exact-to-lumped limit and the massive-scalar signature; what the PSU model
supplies is the surface/volume counting and the holographic mass. The shared
wave equation is the convergence.

## What is identity, what is empirical, what is open

| Result | Kind | What it establishes |
|---|---|---|
| H1, holographic mass equals Schwarzschild mass | exact identity | the PSU counting reproduces \(c^2r/(2G)\) |
| H2, proton relations and coupling | exact given the radius relation | the algebra of \(m_p=2\phi m_l\) and \(4\phi^2\) |
| H2, radius relation \(r_p=4\bar\lambda_p\) | empirical near-hit | agreement at the muonic and 2018 radii; a four-percent miss at 2014 |
| H3, critical-density identity | exact identity | \(\rho_l/\eta_H\) equals the Friedmann critical density |
| H4, PSU entropy count | exact ratio | \(\eta=(16/\pi)S_{\rm BH}/k_B\) |
| H5, entropic gravity | derivation under four inputs | \(F=ma\) and \(a=GM/r^2\) |
| H6, thermal time | identity for Gibbs states | modular flow equals Hamiltonian flow; KMS condition |
| H7, proton time and dilation | exact arithmetic plus a model identification | \(t_p=4t_C\), \(\gamma=2/\alpha_G=r_p/r_{S,p}\) |
| H-chain, horizon object | exact algebra | H1-H4 and H7 are evaluations of one \(\eta\) |
| QLF sub-Planck theorem | exact theorem with a domain | the proton is not a Schwarzschild hole at \(r_p\) |
| S1, scalar Helmholtz realization | exact boundary-value theorem | the condition is field-agnostic |
| S2, massive scalar | exact boundary-value theorem | mass shift, cutoff, suppressed correction |
| S3, mode count | algebraic count plus a model identification | \(N_{\rm modes}=2+I_\phi+I_\chi\) |
| C1-C6, scalar-sector classification | exact plane-wave and model theorems | four scalar objects, separated by invariant content and mode count |

The open conditions are precise:

1. Derive the dilution \(\eta_H\) from a microscopic model of the vacuum. The
   identity \(\rho_l/\eta_H=\rho_{\rm crit}\) is algebra; the derivation of
   the dilution is not.
2. Supply a physical scalar sector with Neumann cavity walls, a Dirichlet
   aperture, and a coupling. The Helmholtz theorem is conditional on those
   boundary conditions.
3. Derive the proton radius relation \(r_p=4\bar\lambda_p\) from a dynamical
   model. The relation is a measured regularity, not a derivation.
4. Derive the screen entropy and equipartition from a microscopic theory. The
   entropic-gravity derivation is conditional on them.
5. Extend the thermal-time identity from Gibbs states to the states of a
   generally covariant theory. The finite-dimensional theorem is the first
   step.
6. Derive the horizon state's KMS property, or replace the model identification
   with a theorem. The QLF has no KMS content; this is a host-side open
   calculation.

None of these conditions is a disclaimer. Each names the calculation that
would close it.

## References

- N. Haramein, "The Schwarzschild Proton," *AIP Conference Proceedings* 1303,
  95-100 (2010). [doi:10.1063/1.3527190](https://doi.org/10.1063/1.3527190).
- N. Haramein, "Quantum Gravity and the Holographic Mass," *Physical Review &
  Research International* 3(4), 270-292 (2013).
- N. Haramein and A. Val Baker, "Resolving the Vacuum Catastrophe: A
  Generalized Holographic Approach," *Journal of High Energy Physics,
  Gravitation and Cosmology* 5(2), 412-424 (2019).
  [doi:10.4236/jhepgc.2019.52023](https://doi.org/10.4236/jhepgc.2019.52023).
- N. Haramein, C. Guermonprez, and O. Alirol, "The Origin of Mass and the
  Nature of Gravity," Zenodo (2023).
  [doi:10.5281/zenodo.10125315](https://doi.org/10.5281/zenodo.10125315).
- J. D. Bekenstein, "Black Holes and Entropy," *Physical Review D* 7, 2333
  (1973). [doi:10.1103/PhysRevD.7.2333](https://doi.org/10.1103/PhysRevD.7.2333).
- S. W. Hawking, "Particle Creation by Black Holes," *Communications in
  Mathematical Physics* 43, 199-220 (1975).
  [doi:10.1007/BF02345020](https://doi.org/10.1007/BF02345020).
- E. Verlinde, "On the Origin of Gravity and the Laws of Newton," *Journal of
  High Energy Physics* 2011(4), 029.
  [doi:10.1007/JHEP04(2011)029](https://doi.org/10.1007/JHEP04(2011)029).
- A. Connes and C. Rovelli, "Von Neumann Algebra Automorphisms and
  Time-Thermodynamics Relation in Generally Covariant Quantum Theories,"
  *Classical and Quantum Gravity* 11, 2899 (1994).
  [doi:10.1088/0264-9381/11/12/007](https://doi.org/10.1088/0264-9381/11/12/007).
- [The convergence](../convergence.md)
- [The Helmholtz convergence lab](../lab/helmholtz-limit.md)
- [The holofractal identities lab](../lab/holofractal-identities.md)
- [The horizon-lab report](../lab/horizon-thermodynamics.md)
- [The scalar sector](scalar-sector.md)
- [The QLF crosswalk](../analysis/qlf/index.md)
