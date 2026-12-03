# Time, proper time, and the scalar sectors

This page is the mathematical exploration behind
[the convergence](../convergence.md). It asks a narrow question: if a scalar
sector exists, where can it enter a relativistic clock and an acoustic
resonator, and what follows before any measurement is claimed? The answer is a
set of local identities, an exact acoustic limit, a mode-count map, and three
no-go statements. None of them is a detection.

## What GR means and what is assumed

**GR** means general relativity: a four-dimensional Lorentzian metric
\(g_{\mu\nu}\) and Einstein's equations \(G_{\mu\nu}=8\pi G\,T_{\mu\nu}\). The
theory is not assumed to be false, and it is not assumed to be the final word.
The exploration treats it as one case in a larger model space.

The ADM decomposition rewrites a metric as

\[
ds^2=-N^2\,dt^2+h_{ij}\left(dx^i+N^i\,dt\right)\left(dx^j+N^j\,dt\right),
\]

where \(N\) is the lapse, \(N^i\) the shift, and \(h_{ij}\) the spatial metric.
This is an identity for any metric, not a new theory. The lapse measures proper
time per coordinate time for a normal observer:

\[
d\tau=N\,dt.
\]

A scalar field \(\Phi\) can define the foliation. If its gradient is timelike,
the unit normal is

\[
n_\mu=-\frac{\partial_\mu\Phi}
{\sqrt{-g^{\alpha\beta}\partial_\alpha\Phi\,\partial_\beta\Phi}}.
\]

The sign convention is \((-,+,+,+)\). The scalar is a clock field: its level
sets are the surfaces of simultaneity and \(n_\mu\) is the normal. It becomes a
new physical field only when it has a kinetic term and a coupling. Until then it
is a choice of coordinates.

## Proper time as a scalar identity

For a normal observer,

\[
u^\mu=\left(\frac{1}{N},-\frac{N^i}{N}\right),
\qquad
n_\mu u^\mu=-1.
\]

The proper-time element is therefore

\[
d\tau=-n_\mu dx^\mu=N\,dt.
\]

The unit-normal identity is immediate:

\[
g^{\mu\nu}n_\mu n_\nu
=\frac{g^{\mu\nu}\partial_\mu\Phi\,\partial_\nu\Phi}
{-g^{\alpha\beta}\partial_\alpha\Phi\,\partial_\beta\Phi}
=-1.
\]

In unitary gauge \(\Phi=t\), the four-gradient is \((1,0,0,0)\). With
\(g^{00}=-1/N^2\),

\[
N=\frac{1}{\sqrt{-g^{\mu\nu}\partial_\mu\Phi\,\partial_\nu\Phi}}.
\]

The expression is the norm of the four-gradient. The spatial gradient of
\(\Phi\) vanishes in this gauge, so it is not a spatial-gradient formula.

Three cases check the identity:

| Metric | Lapse | Residuals |
|---|---|---|
| \(\operatorname{diag}(-N^2,h_1,h_2,h_3)\), \(\Phi=t\) | \(N\) | all zero |
| Schwarzschild exterior, \(f=1-2M/r>0\), \(\Phi=t\) | \(\sqrt{f}\) | all zero |
| flat FLRW, \(\Phi=t\) | \(1\) | all zero |

The symbolic certificate is
[`proofs/clock_field.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/clock_field.py).
It proves the local algebra, not the Einstein equations and not the existence of
a physical scalar clock.

## The Helmholtz resonator as an acoustic clock

A cavity of volume \(V\) and sound speed \(c\) is connected to the exterior by a
one-dimensional neck of length \(L\), area \(S\), and density \(\rho\). The neck
has an open outer end. The cavity is a lumped compliance

\[
C=\frac{V}{\rho c^2}.
\]

The neck input impedance is

\[
Z_{\rm neck}=\frac{i\rho c}{S}\tan(kL),
\qquad k=\frac{\omega}{c},
\]

and the cavity impedance is

\[
Z_{\rm cav}=\frac{1}{i\omega C}.
\]

The first resonance is the zero of the series impedance:

\[
Z_{\rm neck}+Z_{\rm cav}=0.
\]

Substituting \(C\) gives

\[
\frac{i\rho c}{S}\tan(kL)+\frac{1}{i\omega C}=0
\quad\Longrightarrow\quad
\tan(kL)=\frac{S}{kV}.
\]

With \(x=kL\) and \(\alpha=SL/V\), the exact condition is

\[
x\tan x=\alpha.
\]

The lumped Helmholtz condition is \(x^2=\alpha\), so

\[
\omega_0=c\sqrt{\frac{S}{LV}}.
\]

### The convergence theorem

The exact condition has the expansion

\[
x\tan x=x^2+\frac{x^4}{3}+\frac{2x^6}{15}+\frac{17x^8}{315}+O(x^{10}).
\]

Writing \(y=x^2\), the condition is

\[
y+\frac{y^2}{3}+\frac{2y^3}{15}+O(y^4)=\alpha.
\]

Order-by-order inversion gives

\[
y=\alpha-\frac{\alpha^2}{3}+\frac{4\alpha^3}{45}+O(\alpha^4).
\]

Taking the square root,

\[
\frac{x}{\sqrt{\alpha}}
=1-\frac{\alpha}{6}+O(\alpha^2).
\]

The relative frequency error is therefore

\[
\frac{\omega_{\rm exact}}{\omega_{\rm lumped}}-1
=-\frac{\alpha}{6}+O(\alpha^2).
\]

The matching is algebraic, not a fit. The symbolic certificate reports zero
residual through the retained order:
[`proofs/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_limit.py).

The numerical certificate solves \(x\tan x=\alpha\) on the first branch and
compares with \(\sqrt{\alpha}\). The slope of the relative error against
\(\alpha\) is \(0.999177\); against \(x\) it is \(2.001341\). The leading ratio
is \(-0.166664\), against the predicted \(-1/6=-0.166667\). For a 2 L cavity
with a 5 cm neck of radius 1.5 cm and \(c=343\) m/s, the exact first mode is
144.712 Hz and the lumped value is 145.138 Hz.

The full table is in [the Helmholtz convergence lab](../lab/helmholtz-limit.md).

### The scalar realization

The condition is field-agnostic. The derivation uses only the one-dimensional
wave equation, a Neumann cavity, a Dirichlet aperture, the lumped compliance
\(C=V/(\rho c^2)\), and impedance matching. It does not use the equation of
state of a gas. For an independent scalar field \(\phi\) with the same boundary
conditions, the condition is the same \(x\tan x=\alpha\). The acoustic pressure
is the case \(u=p\); the scalar field is the case \(u=\phi\). The
conducting-cavity electrostatic potential has Dirichlet walls and is a
different boundary-value problem; it is not claimed.

For a massive scalar, \(\partial_\mu\partial^\mu\phi-\mu^2\phi=0\), the neck
wavenumber is \(\kappa^2=\omega^2/c^2-\mu^2\), and the condition is
\(x\tan x=\alpha\) with \(x=\kappa L\). The lumped frequency is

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
\(-\alpha/6\). The certificate is
[`proofs/scalar_helmholtz.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_helmholtz.py).

### What the resonator says about time

A resonator is a clock because its frequency is a stable time standard. The
Helmholtz limit is the statement that a distributed cavity becomes a lumped
oscillator when \(\alpha\) is small. The exact-to-lumped error is first order in
\(\alpha\), not second order: the naive expectation that a lumped model is
quadratically accurate is wrong. That is the useful mathematical result.

The resonator and the ADM clock share a mathematical structure: both have a
local rate and a lumped limit. The Helmholtz theorem is field-agnostic. The same
condition \(x\tan x=\alpha\) holds for any field with a Neumann cavity and a
Dirichlet aperture; the acoustic pressure is one realization, and an independent
scalar field with the same boundary conditions is another. The open condition is
whether a physical scalar sector supplies those boundary conditions and a
coupling. The theorem does not identify the acoustic mode with a gravitational
mode, and it does not need to: it is a boundary-value result about the scalar
sector when that sector is given.

### Thermal time and the horizon

The response function is the organizing object. The cavity-response theorem on
[the cavity response](helmholtz-response.md) gives the exact-to-lumped pole,
the passive bound, and the KMS face as properties of one response. The passive
bound is a theorem for positive-real response; the KMS identity is a Gibbs
identity; the horizon KMS is a model identification, not a theorem.

The geometric clock and the resonator are two time concepts. A third is the
modular flow of a thermal state. For a finite-dimensional Gibbs state
\(\rho=e^{-\beta H}/Z\), the modular flow is

\[
\sigma_t(A)=\rho^{it}A\rho^{-it}
=e^{-i\beta tH}Ae^{i\beta tH}.
\]

This is Hamiltonian evolution in the rescaled parameter \(\tau=\beta t\) (with
\(\hbar=1\)). It satisfies the KMS condition
\(\omega(A\sigma_{i\beta}(B))=\omega(BA)\). The finite-dimensional certificate
is
[`proofs/thermal_time.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/thermal_time.py).

The horizon object supplies the inverse temperature. For a mass \(m\), the
Hawking period is

\[
\beta_H=\frac{8\pi Gm}{c^3},
\]

and the proton time is four Compton periods,
\(t_p=8\pi\hbar/(m_pc^2)=4t_C\). The exact thermal-period identity is

\[
t_p\beta_H=64\pi^2t_P^2.
\]

The bridge from the Gibbs state to the horizon state is a model identification,
not a theorem. The open calculation is a KMS theorem for the horizon state; the
finite-dimensional Gibbs identity is the model. The horizon chain, the proton
clock, and the QLF comparison are in
[the holofractographic universe](holofractographic-universe.md) and
[the horizon-lab report](../lab/horizon-thermodynamics.md).

The QLF findings sharpen the domain. Its
`QLF.HorizonFirstLaw.bh_entropy_first_law` fixes the thermodynamic entropy
\(S_{\rm BH}=A/4\) by the first law, and
`QLF.sub_planck_compton_gt_schwarzschild` proves that a sub-Planck mass has a
Compton radius larger than its Schwarzschild radius. The proton is therefore
not a Schwarzschild hole at its charge radius; the proton clock is a
Compton-scale period, not a horizon boost. The QLF has no modular-flow or KMS
content, so it is not cited for the thermal-time identity. The support and
tension table is on [the holofractographic page](holofractographic-universe.md#what-the-qlf-establishes).

## Four records and three sectors

The target ansatz is

\[
\mathcal L=-\tfrac14F_{\mu\nu}F^{\mu\nu}
+\tfrac12(\partial_\mu\phi)^2-\tfrac12m_\phi^2\phi^2
+\tfrac12(\partial_\mu\chi)^2-\tfrac12m_\chi^2\chi^2
+\tfrac{\theta}{4}\chi F_{\mu\nu}\tilde F^{\mu\nu}
+g\phi J_{\rm neural}+\lambda\chi T.
\]

It has a Maxwell block with two transverse modes and two conditional scalar
blocks, each with one mode. At zero cross-coupling the quadratic form is block
diagonal, so

\[
\det M_0=q_m^2q_\phi q_\chi,
\qquad
N_{\rm modes}=2+I_\phi+I_\chi,
\]

where \(I_\phi\) and \(I_\chi\) are the coupling indicators for the two scalar
blocks.

The record map is:

| Record | Assignment | New modes |
|---|---|---|
| Whittaker | exact representation of the two transverse modes | 0 |
| Tesla | Maxwell boundary-value application | 0 |
| Kozyrev | conditional \(\chi\) reconstruction | 1 |
| Stargate | channel case, not a block | 0 |

The counts are \(2\), \(3\), and \(4\) for Maxwell only, Maxwell plus Kozyrev,
and Maxwell plus both scalars. The Stargate channel is not a fourth sector; it
embeds in \(\phi\) only when the field equation, coupling, receiver, decoder,
and noise are supplied. The algebraic certificate is
[`proofs/sector_map.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/sector_map.py).
The classification of the scalar objects themselves — gauge potential,
Whittaker \(F,G\), Proca longitudinal, and the independent light scalar — is
[the scalar sector](scalar-sector.md).

The Maxwell count itself is not assumed without proof. The Lean result
`ScalarPhysics.Convergence.LongitudinalGauge.longitudinal_part_is_gauge` shows
that the longitudinal part of the standard potential is pure gauge, and
`ScalarPhysics.EM.Proca.proca_massless_gauge` shows that a third massless mode
requires a Proca mass or a new field.

## Kozyrev's telescope: three no-gos

Kozyrev's linear model introduces a causal speed \(c_2\). The arithmetic is
independent of whether the effect is real:

- A finite \(c_2=700\) km/s gives 2.4735 days to 1 AU and
  \(3.68\times10^3\) years to Sirius. A real-time observation needs
  \(c_2=\infty\) or another mode.
- A static \(1/r\) influence has spherical flux \(4\pi r\), which grows with
  \(r\). A \(1/r^2\) field has constant flux \(4\pi\). The claimed \(1/r\) law
  conflicts with the divergence theorem in three dimensions.
- A passive single-pole resonator has positive group delay \(2Q/\omega_0\) at
  resonance and cannot advance a signal. A 2.47-day delay at 1 kHz needs
  \(Q\approx6.70\times10^8\).

The certificate is
[`proofs/kozyrev_telescope.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_telescope.py).
These are no-gos for the stated model, not a proof that no scalar field can
exist.

## Stargate as a channel, not a sector

A channel is a tuple \((S,\phi,g,h,D,N)\) with observation
\(Y=D(h(\phi))+N\). For a binary symmetric model with coupling \(g\),

\[
A(g)=\frac{1+g}{2},
\qquad
I(S;Y)=1-H_b\!\left(\frac{1-g}{2}\right).
\]

At \(g=0\), the decoder is at chance and the mutual information is zero. At
\(g=1\), the channel carries one bit per use. The capacity is bounded by one
bit. The corpus does not specify \(g\), \(h\), \(D\), \(N\), or a field equation,
so the case has no predicted capacity. The certificate is
[`proofs/channel.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/channel.py).

This is the replacement for the retired scalar-thought hypothesis. The
hypothesis is not needed: the channel formalism says precisely what the
documents would have to supply.

## What is proved and what is conditional

| Result | Status | What it does not establish |
|---|---|---|
| ADM proper-time and unit-normal identities | symbolic certificate, zero residual | Einstein equations or a physical clock field |
| Helmholtz exact-to-lumped convergence | symbolic and numerical certificate | end corrections, losses, or a physical scalar sector |
| Scalar realization of the Helmholtz condition | symbolic certificate, zero residual | a physical scalar with Neumann walls and a Dirichlet aperture |
| Massive-scalar Helmholtz shift | symbolic and numerical certificate | a measurement of a massive scalar |
| Holographic mass and critical-density identities | symbolic certificate, exact identities | a microscopic derivation of the PSU dilution |
| Horizon chain | symbolic certificate, exact algebra | a microscopic derivation of the screen entropy and a horizon KMS theorem |
| Cavity response (poles, passive bound, KMS) | exact model theorem plus Gibbs identity | a physical scalar sector, a continuum existence theorem, and a horizon KMS theorem |
| QLF sub-Planck theorem | exact theorem with a domain | a literal Schwarzschild-proton reading at \(r_p\) |
| Scalar-sector classification C1-C6 | plane-wave and model theorems | continuum Whittaker existence (gap G6) and a physical scalar sector |
| Entropic gravity | symbolic certificate under four inputs | a derivation of the Einstein equations |
| Thermal time | finite-dimensional certificate | the thermal-time hypothesis for an arbitrary state |
| Block determinant and mode count | symbolic certificate | existence of the scalar blocks |
| Kozyrev delay, flux, and passive no-gos | arithmetic certificate | exclusion of every possible parity-odd model |
| Stargate channel bounds | finite-channel certificate | a measured coupling or a field equation |

The mathematical work is the substance of this page. The claims and their
statuses are separate; nothing here moves them.

## References

- [The generous case: the strongest conditional proof](generous-case.md)
- [The convergence](../convergence.md)
- [The Helmholtz convergence lab](../lab/helmholtz-limit.md)
- [The convergence lab report](../lab/convergence.md)
- [The earth-return lab](../lab/thread-integration.md)
- [The Stargate channel case](../stargate/channel.md)
- [Formal electromagnetism](../formal/electromagnetism.md)
