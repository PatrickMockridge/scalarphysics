# The cavity response: one argument from Whittaker to the horizon

**Claims referenced:** [`helmholtz-scalar-cavity`](claims/taxonomy.md#helmholtz-scalar-cavity),
[`whittaker-decomposition`](claims/taxonomy.md#whittaker-decomposition),
[`tesla-non-hertzian`](claims/taxonomy.md#tesla-non-hertzian),
[`kautz-thoughts`](claims/taxonomy.md#kautz-thoughts),
[`kozyrev-causal-mechanics`](claims/taxonomy.md#kozyrev-causal-mechanics),
[`longitudinal-vacuum`](claims/taxonomy.md#longitudinal-vacuum),
[`stargate-rv`](claims/taxonomy.md#stargate-rv)

**Status of this page:** the argument for the new mathematical claim
`helmholtz-scalar-cavity`. It introduces that claim and moves no existing
empirical status, tier, qualifier, or component. The results are exact model
theorems, a standard passivity theorem, a Gibbs/KMS identity, and a model
identification, not measurements.

## The organizing theorem

Every scalar claim is, at its strongest, a claim about a linear response of a
cavity or medium. Where a record supplies a field equation and boundary
conditions, the response function \(Z(\omega)\) is the common object. Its poles
satisfy

\[
\kappa L\tan(\kappa L)=\alpha,
\qquad
\kappa^2=\frac{\omega^2}{c^2}-\mu^2,
\qquad
\alpha=\frac{SL}{V}.
\]

The lumped pole and the relative shift are

\[
\omega_0^2=c^2\mu^2+\frac{c^2S}{LV},
\qquad
\frac{\omega}{\omega_0}-1
=-\frac{\alpha}{6}\frac{\alpha}{\mu^2L^2+\alpha}+O(\alpha^2).
\]

The same response has a passive face (a positive-real response is contractive,
\(|\Gamma|\le1\); the two-mode efficiency is at most one) and a thermal face (a
linear Gaussian Gibbs bath gives \(S(\omega)=e^{\beta\omega}S(-\omega)\) and
\(\tau=\beta t\)). These are three properties of one response, not one theorem
implying the others.

**Assumptions.** One-dimensional neck; lumped cavity; no end correction,
radiation, or viscothermal loss; passive linear response and equilibrium for
the bound; linear Gaussian bath for the KMS ratio. The theorem is exact for the
model. It is not a three-dimensional continuum existence theorem, a loss model,
a general energy no-go, or a detection.

The full statement, the passive and thermal faces, and the pole table are on
[the cavity response](study/helmholtz-response.md). The numerical certificate is
in [the cavity-response lab](lab/helmholtz-response.md).

## The record-to-response map

The convergence is a map from records to response parameters and pole types,
not a shared measured field.

| Record | Response parameter | Pole type | What it supplies | What it does not |
|---|---|---|---|---|
| Whittaker | representation axis, \(k_T\) | rank-two auxiliary pole at \(k^2=0\) | exact TE/TM encoding of the two transverse modes | a third mode, a physical scalar, or a continuum existence theorem |
| Tesla | coupling \(\kappa\), cavity \(Q\) | passive two-port/cavity pole, \(\lvert S\rvert\le1\) | near-field, ground-return, and cavity engineering; efficiency bound | a non-Hertzian channel, gain, or over-unity |
| Kozyrev | conditional parity-odd mass/gap \(\mu_\chi\) | conditional spin-zero response; no field equation | a testable reconstruction and arithmetic/no-go constraints | a field equation, a coupling, or a measured effect |
| Stargate | channel coupling \(g=0\) in the corpus | no response specified | the documentary corpus and the channel formalism | a field, coupling, receiver, decoder, or noise model |
| Haramein / PSU | \(\beta_H\), area-law density of states | thermal KMS / area-law limit (model identification) | the exact horizon algebra and its thermodynamic face | a microscopic screen-entropy derivation or a horizon KMS theorem |

The electrogravitic question is the force counterpart, not another record: the
U-tube is a conventional electrostatic actuator plus a GR baseline and a
coupling target. It tests whether a new force survives the nulls; it does not
add a scalar mode. See
[the electrogravitic U-tube](study/electrogravitic-utube.md) and
[Lab 13](lab/electrogravitic-utube.md).

## What convergence means here

A convergence claim is a claim about a map, not a mood. The four records are
Whittaker, Tesla, Kozyrev, and Stargate. The target is not a shared measured
field; it is the response function and its pole structure. The conditional
ansatz with a Maxwell field \(A^\mu\), a parity-even scalar \(\phi\), and a
parity-odd scalar \(\chi\) is the model space in which the map is written.

An **embedding** from the records to the response is a mathematical assignment
with four properties:

1. a representation or boundary-value record preserves the mode count;
2. a conditional scalar record adds one mode only after its field equation and
   coupling are specified;
3. no record adds a massless longitudinal vector mode;
4. every empirical bridge is a parameter, not a theorem.

The four records satisfy properties 1 and 3. They satisfy property 2 only
conditionally, and property 4 is open. The rest of this page proves the
algebraic part and states the conditional part precisely.

## The clock field as a response

**GR** is general relativity: the metric theory of gravity with a Lorentzian
metric \(g_{\mu\nu}\) and Einstein's equations
\(G_{\mu\nu}=8\pi G\,T_{\mu\nu}\). The ADM form

\[
ds^2=-N^2\,dt^2+h_{ij}\left(dx^i+N^i\,dt\right)\left(dx^j+N^j\,dt\right)
\]

is not a replacement for GR. It is a re-foliation of any metric into a lapse
\(N\), a shift \(N^i\), and a spatial metric \(h_{ij}\). The lapse is the
proper-time rate of a normal observer:

\[
d\tau=N\,dt.
\]

A scalar \(\Phi\) with a timelike gradient defines a unit normal and therefore a
clock field:

\[
n_\mu=-\frac{\partial_\mu\Phi}
{\sqrt{-g^{\alpha\beta}\partial_\alpha\Phi\,\partial_\beta\Phi}},
\qquad
g^{\mu\nu}n_\mu n_\nu=-1.
\]

In unitary gauge \(\Phi=t\), the identity gives
\(N=1/\sqrt{-g^{\mu\nu}\partial_\mu\Phi\,\partial_\nu\Phi}\). The scalar is a
foliation choice until it is given its own kinetic term and coupling. Then it is
a scalar-tensor or multi-scalar extension of GR, not a consequence of GR. This
page treats GR as one case inside a wider model space; it does not use GR as a
dogma that closes the question.

The acoustic resonator is the second clock. Its resonance frequency is a time
standard; the exact-to-lumped limit says when a distributed cavity can be
treated as a lumped clock. That limit is Theorem 1. In the response language,
the ADM lapse is the geometric clock response and the resonator is its lumped
realization. The time sector is an instance of the same response, not a
separate premise.

## Four traditions, one response

The record-to-response map above replaces the older "four objects" table.
Only Whittaker's row is a theorem about standard electromagnetism. Tesla's row
is an application of the passive Maxwell sector. Kozyrev's row is a conditional
reconstruction with one extra scalar mode. The Stargate row is a case, not a
sector: it embeds in the \(\phi\) sector only when the channel tuple is
supplied. The Haramein/PSU row is the area-law limit, as a model
identification.

The scalar objects themselves are classified on
[the scalar sector](study/scalar-sector.md): the gauge potential, Whittaker's
\(F,G\), the Proca longitudinal mode, and the independent light scalar are four
different mathematical objects, not four names for one field. The classification
is Theorem 3a below.

## Instances of the response theorem

The theorems below are instances of the organizing theorem; the numbering is
retained for links. Each has a symbolic or numerical certificate under
`proofs/` or `sims/`; none moves an existing claim status.

### Theorem 1: Helmholtz exact-to-lumped convergence

Model a cavity of volume \(V\) and sound speed \(c\), connected to the exterior
by a one-dimensional neck of length \(L\) and area \(S\). The neck has an open
outer end; the cavity is a lumped compliance \(C=V/(\rho c^2)\). The neck input
impedance and the cavity impedance are

\[
Z_{\rm neck}=\frac{i\rho c}{S}\tan(kL),
\qquad
Z_{\rm cav}=\frac{1}{i\omega C}.
\]

At the first resonance \(Z_{\rm neck}+Z_{\rm cav}=0\). With
\(x=kL\) and \(\alpha=SL/V\), this is

\[
x\tan x=\alpha.
\]

The lumped Helmholtz condition is \(x^2=\alpha\), or
\(\omega_0=c\sqrt{S/(LV)}\). Expanding the exact condition gives

\[
x\tan x=x^2+\frac{x^4}{3}+\frac{2x^6}{15}+\frac{17x^8}{315}+O(x^{10}).
\]

Set \(y=x^2\). Order-by-order inversion of
\(y+y^2/3+2y^3/15+O(y^4)=\alpha\) gives

\[
y=\alpha-\frac{\alpha^2}{3}+\frac{4\alpha^3}{45}+O(\alpha^4),
\qquad
\frac{x}{\sqrt{\alpha}}=1-\frac{\alpha}{6}+O(\alpha^2).
\]

Therefore the relative frequency error of the lumped model is

\[
\frac{\omega_{\rm exact}}{\omega_{\rm lumped}}-1
=-\frac{\alpha}{6}+O(\alpha^2).
\]

**Proof.** The neck impedance follows from the one-dimensional wave equation
with an open outer end; the cavity impedance follows from
\(C=V/(\rho c^2)\). The resonance condition is the zero of the series
impedance. The series for \(x\tan x\) is the Taylor series of \(\tan x\)
multiplied by \(x\). The inversion is algebraic: substituting
\(y=a_1\alpha+a_2\alpha^2+a_3\alpha^3\) and matching powers of \(\alpha\) gives
\(a_1=1\), \(a_2=-1/3\), and \(a_3=4/45\). Taking the square root and expanding
gives the stated error coefficient. The symbolic certificate reports a residual
of zero through the retained order.

The numerical certificate solves the exact condition on \(0<x<\pi/2\) and
compares it with \(\sqrt{\alpha}\). The observed slopes are \(0.999177\) for
the error against \(\alpha\) and \(2.001341\) against \(x\); the leading ratio
is \(-0.166664\). For a 2 L cavity with a 5 cm neck of radius 1.5 cm and
\(c=343\) m/s, \(\alpha=0.017671\), the exact first mode is 144.712 Hz and the
lumped value is 145.138 Hz, a relative error of \(-0.2936\%\).

The certificate is in
[`proofs/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_limit.py);
the numerical table and figure are in
[the Helmholtz convergence lab](lab/helmholtz-limit.md).

### Theorem 1a: the scalar realization

The condition is field-agnostic. The derivation uses the one-dimensional wave
equation in the neck, a Neumann cavity, a Dirichlet aperture, the lumped
compliance \(C=V/(\rho c^2)\), and impedance matching. It does not use the
equation of state of a gas. For an independent scalar field \(\phi\) with the
same boundary conditions, the conjugate velocity and impedance are

\[
v_\phi=-\frac{\partial_x\phi}{i\omega\rho_\phi},
\qquad
Z_\phi=\frac{\rho_\phi c}{S}.
\]

The neck and cavity impedances are \(Z_{\rm neck}=Z_\phi\tan(kL)\) and
\(Z_{\rm cav}=1/(i\omega C_\phi)\). The resonance condition is the same,
\(x\tan x=\alpha\). The acoustic pressure is the case \(u=p\); the scalar
field is the case \(u=\phi\). The conducting-cavity electrostatic potential has
Dirichlet walls and is a different boundary-value problem; it is not claimed.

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
\(-\alpha/6\).

The mode count is the algebraic count \(N_{\rm modes}=2+I_\phi+I_\chi\). A
cavity realizes \(I_\phi=1\) when it is modelled as supporting an independent
scalar mode with the stated boundary conditions; the two transverse
electromagnetic modes are the Maxwell block. The count is \(3\) for
\(I_\phi=1\), \(I_\chi=0\), matching Theorem 3.

**Proof.** The acoustic and scalar problems have the same wave equation, the
same boundary conditions, the same lumped compliance, and the same impedance
ratio. The field's physical identity never enters the derivation, so the
resonance condition is the same. The massive case uses the same algebra with
\(k\) replaced by \(\kappa\). The certificate is in
[`proofs/scalar_helmholtz.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_helmholtz.py);
the numerical table and figure are in
[the Helmholtz convergence lab](lab/helmholtz-limit.md).

### Theorem 1b: the passive face

A one-port response is passive if it is positive-real:
\(\operatorname{Re}Z\ge0\). For a reference \(Z_0>0\), the reflection
coefficient \(\Gamma=(Z-Z_0)/(Z+Z_0)\) satisfies

\[
|\Gamma|^2-1
=-\frac{4Z_0\operatorname{Re}Z}{|Z+Z_0|^2}\le0.
\]

A passive cavity is contractive. For two passively coupled linear modes,
\(\eta(\kappa)=4\kappa^2/(1+\kappa^2)^2\le1\), with maximum one at
\(\kappa=1\). A passive state under unitary cyclic operations extracts no net
work (Pusz-Woronowicz). The scope is passive linear response and equilibrium;
dynamical Casimir, Unruh, and Hawking extraction use an external energy source
and are outside the theorem. This is not a general energy no-go. The
certificate is
[`proofs/helmholtz_response.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_response.py).

### Theorem 1c: the thermal face

For a linear Gaussian Gibbs bath at inverse temperature \(\beta\), the
two-sided spectral density satisfies

\[
S_{xx}(\omega)=e^{\beta\hbar\omega}S_{xx}(-\omega),
\]

and the modular flow is Hamiltonian evolution in \(\tau=\beta t\) (with
\(\hbar=1\); \(\tau=\beta\hbar t\) restored). The damped-oscillator
susceptibility has the same detailed-balance ratio; damping changes the
linewidth and the residue, not the ratio. The exact-to-lumped limit commutes
with the thermal limit in the linear Gaussian model. The horizon identification
is a model identification, not a theorem; QLF fixes \(S_{\rm BH}=A/4\) via the
first law but has no KMS content. The certificate is
[`proofs/helmholtz_response.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_response.py).

### Theorem 2: proper time and the clock field

For a normal observer in an ADM metric, \(d\tau=N\,dt\). For a scalar \(\Phi\)
with a timelike gradient, the unit normal

\[
n_\mu=-\frac{\partial_\mu\Phi}
{\sqrt{-g^{\alpha\beta}\partial_\alpha\Phi\,\partial_\beta\Phi}}
\]

satisfies \(g^{\mu\nu}n_\mu n_\nu=-1\). In unitary gauge \(\Phi=t\), with
\(g^{00}=-1/N^2\), the lapse is

\[
N=\frac{1}{\sqrt{-g^{\mu\nu}\partial_\mu\Phi\,\partial_\nu\Phi}}.
\]

**Proof.** Let
\(X=\sqrt{-g^{\alpha\beta}\partial_\alpha\Phi\,\partial_\beta\Phi}\). Then
\(n_\mu=-\partial_\mu\Phi/X\), so
\(g^{\mu\nu}n_\mu n_\nu=g^{\mu\nu}\partial_\mu\Phi\partial_\nu\Phi/X^2=-1\).
In unitary gauge \(\Phi=t\), \(\partial_\mu\Phi=(1,0,0,0)\), so
\(X=\sqrt{-g^{00}}=1/N\). The normal observer has
\(u^\mu=(1/N,-N^i/N)\) and \(n_\mu u^\mu=-1\), hence
\(d\tau=-n_\mu dx^\mu=N\,dt\).

The certificate checks three cases. For a general diagonal metric
\(\operatorname{diag}(-N^2,h_1,h_2,h_3)\), the normal is unit and the lapse is
\(N\). For Schwarzschild with \(f=1-2M/r>0\), the lapse is \(\sqrt{f}\). For
flat FLRW, the lapse is \(1\). All nine symbolic residuals are zero. The
certificate is in
[`proofs/clock_field.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/clock_field.py).

### Theorem 3: the four records and the mode count

Take four basis modes: two Maxwell transverse modes, one \(\phi\) mode, and one
\(\chi\) mode. At zero cross-coupling the quadratic form is block diagonal, so
its determinant is the product of the block determinants:

\[
\det M_{0}=q_m^2\,q_\phi\,q_\chi.
\]

The mode count is

\[
N_{\rm modes}=2+I_\phi+I_\chi,
\]

where \(I_\phi=1\) when the parity-even scalar is coupled and \(0\) otherwise,
and \(I_\chi\) is defined the same way for the parity-odd scalar.

The records map as follows:

| Record | Target | New independent modes |
|---|---|---|
| Whittaker | Maxwell representation | 0 |
| Tesla | Maxwell boundary-value application | 0 |
| Kozyrev | conditional \(\chi\) block | 1 |
| Stargate | channel case, not a block | 0 |

**Proof.** The block-diagonal determinant is immediate from the block form. The
counts are \(2\), \(3\), and \(4\) for Maxwell only, Maxwell plus Kozyrev, and
Maxwell plus both scalar blocks. Whittaker's two Hertz scalars generate the two
transverse modes and add none. Tesla's ground-return and cavity models are
solutions of the Maxwell sector. Kozyrev's \(c_2\) supplies a parity-odd scalar
with no field equation, so it is conditional. The Stargate record supplies a
candidate channel, not a field equation or coupling; it contributes no block
until \((g,h,D,N)\) and a field equation are specified.

The algebraic certificate is in
[`proofs/sector_map.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/sector_map.py).
The separate Maxwell no-go is the existing Lean result
`ScalarPhysics.Convergence.LongitudinalGauge.longitudinal_part_is_gauge`; the
massless vector has two modes, and a third requires a Proca mass or a new field.

### Theorem 3a: the scalar-sector classification

The four scalar objects are separated by invariant content and mode count:

- **C1, gauge potential.** For a null plane wave, \(F_{\mu\nu}F^{\mu\nu}=0\),
  \(F_{\mu\nu}\tilde F^{\mu\nu}=0\), and
  \(\mathbf E\cdot\mathbf B=0\); \(A^0\) and the longitudinal part of
  \(\mathbf A\) are pure gauge. The invariant ring is generated by \(F^2\) and
  \(F\tilde F\), a standard classification.
- **C2, Whittaker.** The basis
  \(\mathbf e_F=k^2\hat{\mathbf z}-k_z\mathbf k\) and
  \(\mathbf e_G=-\omega\,\mathbf k\times\hat{\mathbf z}\) has Gram determinant
  \(k_T^4k^4\). For \(k_T\neq0\) it has rank two, the coefficients are unique
  for a fixed axis, and the reconstruction is exact; at \(k_T=0\) the basis
  degenerates.
- **C3, Proca.** The divergence of the Proca equation forces
  \(m^2\partial_\mu A^\mu=0\), the dispersion is
  \(\omega^2=c^2k^2+\omega_0^2\), and the longitudinal weight is
  \(\omega_0^2/\omega^2\). The PDG bound gives
  \(f_0<2.417989\times10^{-4}\ \mathrm{Hz}=242\ \mu\mathrm{Hz}\).
- **C4, light scalar.** An independent field has
  \(\omega^2=c^2k^2+\mu^2c^2\); the operator
  \(\varphi F_{\mu\nu}F^{\mu\nu}\) has dimension five, and the suppressed term
  \((\varphi/\Lambda)F^2\) has dimension four.

**C5, two-mode bound.** For two passively coupled linear modes,

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad
1-\eta(\kappa)=\frac{(\kappa^2-1)^2}{(1+\kappa^2)^2},
\]

so \(0\le\eta\le1\), with maximum one at \(\kappa=1\). The Lean anchor is
`ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`.

**C6, Kozyrev conjunction.** A finite \(c_2\), an instantaneous \(1/r\)
influence, constant three-dimensional flux, a passive single-pole detector, and
a net internal force cannot all hold. The conjunction is overdetermined.

The full statements, the classification table, and the open conditions are on
[the scalar sector](study/scalar-sector.md). The certificates are in
[`proofs/scalar_sector.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_sector.py),
[`proofs/coupled_modes.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/coupled_modes.py),
and
[`proofs/kozyrev_conjunction.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_conjunction.py).

### Theorem 4: Kozyrev telescope no-gos

The linear Kozyrev model uses a causal speed \(c_2\). Three consequences are
arithmetic:

1. A finite \(c_2=700\) km/s gives a delay of 2.4735 days to 1 AU and
   \(3.68\times10^3\) years to Sirius. A real-time observation needs
   \(c_2=\infty\) or a different mode.
2. A static \(1/r\) influence has spherical flux \(4\pi r\), which grows with
   \(r\); a \(1/r^2\) field has constant flux \(4\pi\). The claimed \(1/r\) law
   needs a non-conserved model.
3. A single-pole passive resonator has response
   \(H(\omega)=[1-(\omega/\omega_0)^2+i\omega/(Q\omega_0)]^{-1}\) and group
   delay \(2Q/\omega_0>0\) at resonance. It cannot advance a signal. A 2.47-day
   delay at 1 kHz needs \(Q=\pi f\tau\approx6.70\times10^8\).

Two further rows complete the conjunction: an internal equal-and-opposite force
pair cancels net momentum, and a ratio-only observable is invariant under a
simultaneous sign flip, so the sign of \(c_2\) is not observable. The five rows
are the conditional no-go C6; the certificate is
[`proofs/kozyrev_conjunction.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_conjunction.py).

**Proof.** The delay is \(d/c_2\). The flux statements are the divergence
theorem in three dimensions. The group delay follows from differentiating the
phase of \(H\); at \(\omega=\omega_0\), \(H=-iQ\) and
\(d\arg H/d\omega=-2Q/\omega_0\). The required \(Q\) follows from
\(\tau=2Q/\omega_0=Q/(\pi f)\), hence \(Q=\pi f\tau\). The certificate is in
[`proofs/kozyrev_telescope.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_telescope.py).

### Theorem 5: the Stargate channel bound

A scalar channel is a tuple \((S,\phi,g,h,D,N)\). The observation is
\(Y=D(h(\phi))+N\). In the binary symmetric model with coupling
\(g\in[0,1]\),

\[
P(Y=T\mid S=T)=\frac{1+g}{2},
\qquad
P(Y=T\mid S=F)=\frac{1-g}{2}.
\]

The decoder accuracy and mutual information are

\[
A(g)=\frac{1+g}{2},
\qquad
I(S;Y)=1-H_b\!\left(\frac{1-g}{2}\right).
\]

At \(g=0\), \(A=1/2\) and \(I=0\): no decoder beats chance. At \(g=1\), the
channel is noiseless and carries one bit per use. The capacity is bounded by
one bit and is monotone in \(g\).

**Proof.** The error probability is \((1-g)/2\), so the accuracy is one minus
that. The mutual information of a binary symmetric channel with crossover
probability \(p\) is \(1-H_b(p)\). At \(p=1/2\), \(H_b=1\) and \(I=0\); at
\(p=0\), \(H_b=0\) and \(I=1\). The certificate is in
[`proofs/channel.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/channel.py).
The corpus does not specify \(g\), the field equation, the receiver, the
decoder, or the noise; the bounds are conditional on the model. The case is
developed in [the Stargate channel case](stargate/channel.md).

### The horizon as the area-law limit (model identification)

The horizon is the area-law limit of the same response, as a model
identification: the response's density of states is replaced by the area law,
and the thermal face is evaluated at the Hawking temperature. The PSU counting
of the holofractographic model supplies a candidate realization of the scalar
sector. Two identities matter here. For a sphere of radius \(r\), the
surface-to-volume count reproduces the Schwarzschild mass:

\[
\frac{R}{\eta}=\frac{r}{2l_P},
\qquad
m_h=\frac{r}{2l_P}m_l=\frac{c^2r}{2G}=m_s.
\]

For the Hubble horizon, the PSU density divided by the surface count is the
Friedmann critical density:

\[
\frac{\rho_l}{\eta_H}
=\frac{3H_0^2}{8\pi G}
=\rho_{\rm crit}.
\]

Both identities are exact algebra. They are evaluations of one horizon object:
the surface count \(\eta=4A/(\pi l_P^2)\), the volume count \(R\), and the
Bekenstein-Hawking entropy \(S_{\rm BH}=(\pi/16)k_B\eta\). The first says the
holographic mass is not a new mass; it is the Schwarzschild mass written in
surface and volume counts. The second relocates the vacuum-catastrophe ratio
into the surface count \(\eta_H\); the microscopic derivation of the dilution
is open.

The proton relations, the characteristic time, and the dilation are further
evaluations:
\(m_h'=m_h(r_p)=c^2r_p/(2G)\),
\(\gamma=1/(2\phi^2)=2/\alpha_G=r_p/r_{S,p}\), \(t_p=4t_C\), and
\(t_p\beta_H=64\pi^2t_P^2\). The PSU vacuum is a vacuum model for the
\(\phi\) sector, not a fifth record. The full treatment, including the entropy
normalization, the entropic-gravity derivation, the thermal-time identity, and
the QLF support/tension table, is in
[the holofractographic universe](study/holofractographic-universe.md),
[the horizon-lab report](lab/horizon-thermodynamics.md), and
[the holofractal identities lab](lab/holofractal-identities.md).

## Numerical convergence table

The table is produced by
[`sims/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_limit.py).
The first six rows are in the asymptotic fit range \(\alpha\le0.03\).

| \(\alpha\) | Exact \(x\) | Lumped \(x\) | Relative error | Error divided by \(\alpha\) |
|---|---|---|---|---|
| \(1.0\times10^{-4}\) | 0.00999983 | 0.01000000 | \(-1.6666\times10^{-5}\) | \(-0.166664\) |
| \(3.0\times10^{-4}\) | 0.01731964 | 0.01732051 | \(-4.9997\times10^{-5}\) | \(-0.166658\) |
| \(1.0\times10^{-3}\) | 0.03161751 | 0.03162278 | \(-1.6664\times10^{-4}\) | \(-0.166636\) |
| \(3.0\times10^{-3}\) | 0.05474488 | 0.05477226 | \(-4.9973\times10^{-4}\) | \(-0.166575\) |
| \(1.0\times10^{-2}\) | 0.09983364 | 0.10000000 | \(-1.6636\times10^{-3}\) | \(-0.166361\) |
| \(3.0\times10^{-2}\) | 0.17234380 | 0.17320508 | \(-4.9726\times10^{-3}\) | \(-0.165753\) |

The fitted slopes are \(0.999177\) against \(\alpha\) and \(2.001341\) against
\(x\). The predicted leading ratio is \(-1/6=-0.166667\); the table approaches
it from above as \(\alpha\to0\). The full range is shown in
[the Helmholtz convergence lab](lab/helmholtz-limit.md).

## The positive complement: one ansatz, three sectors

The integration is not "one equation explains all." It is one minimal ansatz
space plus the modelling choices (constitutive relations, gauge, source,
boundary, regime, and solution basis). The ansatz is

\[
\mathcal L=-\tfrac14 F_{\mu\nu}F^{\mu\nu}
+\tfrac12(\partial_\mu\phi)^2-\tfrac12 m_\phi^2\phi^2
+\tfrac12(\partial_\mu\chi)^2-\tfrac12 m_\chi^2\chi^2
+\tfrac{\theta}{4}\chi F_{\mu\nu}\tilde F^{\mu\nu}
+g\,\phi\,J_{\rm neural}
+\lambda\,\chi\,T .
\]

The three sectors are Maxwell \(A^\mu\), the parity-even scalar \(\phi\), and
the parity-odd scalar \(\chi\). The observable of the ansatz is the response
function \(Z(\omega)\); the map below assigns each record a response parameter
and a pole type. The map is:

| Record | Target | Relation | New degree of freedom |
|---|---|---|---|
| Whittaker | Maxwell | exact representation \(A^\mu\leftrightarrow(F,G)\) | no |
| Tesla | Maxwell | conducting-half-space boundary-value application | no |
| Kozyrev | \(\chi\) | conditional reconstruction of the \(c_2\) role | one, conditional |
| Stargate | \(\phi\) (conditional embedding) | channel case with \((g,h,D,N)\) | none until specified |

The determinant and mode count are Theorem 3. The Stargate record is not a
fourth sector; it is a channel that can be embedded in \(\phi\) only after its
field equation and coupling are supplied. Kozyrev's \(\chi\) is a new scalar,
not a third massless electromagnetic polarization. The massless-vector question
is settled separately by the gauge theorem: the longitudinal part of \(A^\mu\)
is pure gauge, and a third mode requires a Proca mass or a new field.

## What each tradition would have to add

This table states mathematical conditions, not claim-status preferences.

| Record | Response parameter | What is already specified | What would turn it into a channel or field |
|---|---|---|---|
| Whittaker | representation axis, \(k_T\) | exact two-scalar representation of the transverse field | a source coupling and a detector; representation alone is not a channel |
| Tesla | coupling \(\kappa\), cavity \(Q\) | Maxwell boundary-value model in the near-field and cavity regimes | a non-Maxwell field equation with a longitudinal vacuum mode and a measured coupling |
| Kozyrev | conditional \(\mu_\chi\) | a parity-odd pseudo-scalar \(c_2\) and a force pair | a field equation for the \(\chi\) sector, a coupling, and a replicated effect with a stated error model |
| Stargate | channel coupling \(g\) | scalar vocabulary in program documents | \((g,h,D,N)\), a field equation, and a pre-registered test |

None of these additions follows from the documents or from the representation
theorem. The conditional ansatz is a map of what would have to be true, not a
claim that it is true. [The generous case](study/generous-case.md) states the
strongest conditional form of the whole argument: what the records become if
these additions were verified. It moves no status.

## The Wardenclyffe premise and the scaled Tesla anchor

The Tesla record is a boundary-value application. The quasi-static ground path
for a hemispherical electrode in a uniform half-space is

\[
V_g(r)=\frac{\rho I d\cos\theta}{2\pi r^2},
\qquad
\delta=\sqrt{\frac{2\rho}{\omega\mu_0}},
\]

valid for \(a\ll r\ll\delta\). The inductive and far-field paths are

\[
V_i(r)=\frac{\mu_0\omega I A_tA_r}{2\pi r^3},
\qquad
V_{\rm rad}(r)=\frac{\eta_0 I L_tL_r}{2\lambda r}.
\]

The two-mode matching efficiency is

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad 0\le\eta\le1.
\]

The computational model in
[`sims/thread_integration.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/thread_integration.py)
evaluates these expressions at the stated premise. The result is a consistency
check, not a measurement: the conventional paths can cross a lighting threshold
with the scalar couplings at zero, and adding a scalar sector does not change
the conventional curves. The mathematical content is in
[the earth-return lab](lab/thread-integration.md).

## References

- [The cavity response](study/helmholtz-response.md)
- [The cavity-response lab](lab/helmholtz-response.md)
- [The Helmholtz convergence lab](lab/helmholtz-limit.md)
- [The convergence lab report](lab/convergence.md)
- [The horizon-lab report](lab/horizon-thermodynamics.md)
- [The earth-return lab](lab/thread-integration.md)
- [The Stargate channel case](stargate/channel.md)
- [The formal electromagnetism page](formal/electromagnetism.md)
- [The scalar hypotheses page](formal/scalar-hypotheses.md)
- [Open questions](open-questions.md)
- [Conclusions: what the argument establishes](conclusions.md)
