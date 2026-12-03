# The cavity response: one theorem from Whittaker to the horizon

**Status of this page:** the mathematical argument for the claim
`helmholtz-scalar-cavity`. It states the theorem and its assumptions, labels
each result as an exact theorem, a model identification, or an empirical
bridge, and moves no existing empirical status, tier, qualifier, or component.
The new claim is `established` mathematics; the physical bridge is open.

The organizing object is the response function of a linear cavity. The
Helmholtz resonator is its canonical lumped realization. The exact-to-lumped
limit, the passive bound, and the KMS thermal face are three properties of one
response, not three separate facts. The four traditions are parameter regimes
or pole types of the same response. The horizon is its area-law limit, as a
model identification.

The certificate is in
[`proofs/helmholtz_response.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_response.py);
the numerical tables and figure are in
[the cavity-response lab](../lab/helmholtz-response.md).

## The response function

Let \(u\) be a linear field with a canonical kinetic term,

\[
(\Box-\mu^2)u=0,
\qquad
\Box=\frac{1}{c^2}\partial_t^2-\nabla^2 .
\]

The cavity has volume \(V\), Neumann walls, a one-dimensional neck of length
\(L\) and area \(S\), a Dirichlet aperture, and a lumped compliance
\(C=V/(\rho c^2)\). The neck and cavity impedances are

\[
Z_{\rm neck}(\omega)=\frac{i\rho\omega}{S\kappa}\tan(\kappa L),
\qquad
Z_{\rm cav}(\omega)=-\frac{i\rho\omega c^2}{V(\omega^2-\mu^2c^2)},
\qquad
\kappa^2=\frac{\omega^2}{c^2}-\mu^2 .
\]

The response is \(Z=Z_{\rm neck}+Z_{\rm cav}\). Its poles are the modes.

## The organizing theorem

**Theorem 0 (cavity response).** Under the stated assumptions, the poles of
\(Z\) satisfy

\[
\kappa L\tan(\kappa L)=\alpha,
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

For \(\mu=0\) the condition is \(kL\tan(kL)=\alpha\) and the correction is
\(-\alpha/6+O(\alpha^2)\).

**Proof.** Impedance matching gives
\(\tan(\kappa L)=S\kappa/(V(\omega^2/c^2-\mu^2))=S/(V\kappa)\), hence
\(\kappa L\tan(\kappa L)=\alpha\). The series
\(x\tan x=x^2+x^4/3+2x^6/15+\cdots\), inverted order by order, gives
\(x^2=\alpha-\alpha^2/3+4\alpha^3/45+\cdots\) and
\(x/\sqrt\alpha=1-\alpha/6+O(\alpha^2)\). The massive case uses
\(\omega^2-\omega_0^2=(c^2/L^2)(x^2-\alpha)\), which produces the suppression
factor \(\alpha/(\mu^2L^2+\alpha)\).

**Assumptions.** One-dimensional neck; lumped cavity; no end correction,
radiation, or viscothermal loss; canonical kinetic term; the stated boundary
conditions. The theorem is exact for the model. It is not a three-dimensional
continuum existence theorem, a loss model, or a detection. A conducting cavity
with Dirichlet walls and a Proca vector is a different boundary-value problem.

**What it establishes.** The pole condition is the same for any linear field
with the stated boundary conditions. The acoustic pressure is the \(u=p\)
realization; an independent scalar field is the \(u=\phi\) realization. The
field's physical identity does not enter the derivation.

## The passive face

A one-port linear response is passive if it is positive-real:

\[
Z \text{ analytic in } \operatorname{Im}\omega>0,
\qquad
Z(-\omega^*)=Z(\omega)^*,
\qquad
\operatorname{Re}Z(\omega)\ge0 .
\]

For a reference \(Z_0>0\), the reflection coefficient is
\(\Gamma=(Z-Z_0)/(Z+Z_0)\). Then

\[
|\Gamma|^2-1
=-\frac{4Z_0\operatorname{Re}Z}{|Z+Z_0|^2}\le0 .
\]

A passive cavity is therefore contractive: \(\lvert\Gamma\rvert\le1\). A damped cavity
has \(\operatorname{Re}Z>0\), so \(|\Gamma|<1\). Damping is lossy and cannot
create gain.

For two passively coupled linear modes with normalized coupling
\(\kappa\ge0\),

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad
1-\eta(\kappa)=\frac{(\kappa^2-1)^2}{(1+\kappa^2)^2}.
\]

So \(0\le\eta\le1\), with maximum one at \(\kappa=1\). The Lean anchor is
`ScalarPhysics.Integration.TeslaTransfer.two_mode_efficiency_le_one`.

For a passive state under unitary cyclic operations, no net work is
extracted (Pusz-Woronowicz). Gibbs states and the ground state of a bounded
Hamiltonian are passive. The scope is passive linear response and
equilibrium. Dynamical Casimir, Unruh, and Hawking extraction use a moving
boundary or a non-inertial detector with an external energy source; they are
outside this theorem. This is not a general energy no-go, and it does not
close gap G10.

## The thermal face

A linear Gaussian oscillator in a Gibbs state
\(\rho=e^{-\beta H}/Z\) has the modular flow

\[
\sigma_t(A)=\rho^{it}A\rho^{-it}
=e^{-i\beta tH}Ae^{i\beta tH},
\]

which is Hamiltonian evolution in the rescaled parameter \(\tau=\beta t\)
(with \(\hbar=1\); \(\tau=\beta\hbar t\) restored). It satisfies the KMS
condition

\[
\omega\bigl(A\sigma_{i\beta}(B)\bigr)=\omega(BA).
\]

For the two-sided spectral density
\(S_{xx}(\omega)=\int dt\,e^{i\omega t}\langle x(t)x(0)\rangle_\beta\), the
Gibbs state gives

\[
S_{xx}(\omega)=e^{\beta\hbar\omega}S_{xx}(-\omega).
\]

The damped oscillator susceptibility
\(\chi(\omega)=[m(\omega_0^2-\omega^2-i\gamma\omega)]^{-1}\) satisfies the same
detailed-balance ratio; damping changes the linewidth and the residue, not the
ratio. In the linear Gaussian model the exact-to-lumped limit is a continuous
shift of \(\omega_0\), so it commutes with the thermal limit. For nonlinear
bath coupling, non-equilibrium states, or a bath spectral density with a
threshold, the commutation is a separate assumption.

The horizon identification is a model identification, not a theorem. For a
black hole of mass \(M\),

\[
\beta_H=\frac{8\pi GM}{c^3},
\qquad
S_{\rm BH}=k_B\frac{A}{4l_P^2}.
\]

The near-horizon free field is KMS at \(\beta_H\) (standard Hawking/Unruh).
QLF's `QLF.HorizonFirstLaw.bh_entropy_first_law` fixes
\(S_{\rm BH}=A/4\) via the first law; QLF has no modular-flow or KMS content
and is not cited for the KMS identity. The statement that the horizon is the
same response function with an area-law density of states is a model
identification.

## The pole classification

The four scalar objects are distinct pole types at the plane-wave level:

| Object | Pole / representation | Independent modes | What is proved |
|---|---|---:|---|
| Gauge potential \(A^\mu\) | \(k^2=0\); for a null wave \(F^2=F\tilde F=0\), \(\mathbf E\cdot\mathbf B=0\); longitudinal part pure gauge | 0 | Lean gauge and transversality theorems |
| Whittaker \(F,G\) | \(e_F,e_G\) span the transverse plane for \(k_T\ne0\); rank two | 0 | Lean basis theorems plus symbolic reconstruction |
| Proca longitudinal | \(k^2=m^2\), \(k\cdot A=0\), weight \(\omega_0^2/\omega^2\) | 1 for \(m>0\) | Proca algebra plus symbolic dispersion |
| Independent light scalar | \(k^2=\mu^2\); one mode; block diagonal at zero coupling | 1 | symbolic dispersion and determinant |
| Medium longitudinal | medium-dependent | 1 | contrast row; not a vacuum pole |

This is a taxonomy of distinct objects, not a single-field identity. The
cavity realizes the light-scalar pole. Whittaker's \(F,G\) are auxiliary
scalars, not a cavity mode. The Proca vector in a conducting cavity has
Dirichlet walls and is a different boundary-value problem.

## The record-to-response map

The traditions converge on the response problem, not on a shared measured
field. Where a record supplies a field equation and boundary conditions, it
maps to a response parameter and a pole type.

| Record | Response parameter | Pole type | What it supplies | What it does not |
|---|---|---|---|---|
| Whittaker | representation axis, \(k_T\) | rank-two auxiliary pole at \(k^2=0\) | exact TE/TM encoding of the two transverse modes | a third mode, a physical scalar, or a continuum existence theorem |
| Tesla | coupling \(\kappa\), cavity \(Q\) | passive two-port/cavity pole, \(\lvert S\rvert\le1\) | near-field, ground-return, and cavity engineering; efficiency bound | a non-Hertzian channel, gain, or over-unity |
| Kozyrev | conditional parity-odd mass/gap \(\mu_\chi\) | conditional spin-zero response; no field equation | a testable reconstruction and arithmetic/no-go constraints | a field equation, a coupling, or a measured effect |
| Stargate | channel coupling \(g=0\) in the corpus | no response specified | the documentary corpus and the channel formalism | a field, coupling, receiver, decoder, or noise model |
| Haramein / PSU | \(\beta_H\), area-law density of states | thermal KMS / area-law limit (model identification) | the exact horizon algebra and its thermodynamic face | a microscopic screen-entropy derivation or a horizon KMS theorem |

## What is exact, what is a model, what is empirical

| Result | Kind | What it establishes |
|---|---|---|
| Theorem 0, exact condition and lumped pole | exact model theorem | the pole condition for the stated duct-cavity model |
| Massive shift | exact model theorem | the lumped frequency and the suppression factor |
| Passive reflection bound | exact theorem for positive-real response | \(\lvert\Gamma\rvert\le1\); no gain from damping |
| Two-mode efficiency | exact model theorem | \(\eta\le1\), maximum one at critical coupling |
| Pusz-Woronowicz passivity | standard theorem, cited | no net cyclic work from a passive state |
| KMS ratio | exact Gibbs identity | \(S(\omega)=e^{\beta\omega}S(-\omega)\); \(\tau=\beta t\) |
| Pole classification | taxonomy | four distinct scalar objects |
| Horizon area-law/KMS | model identification | connects the response to \(\beta_H\) and \(S_{\rm BH}=A/4\) |
| A physical scalar sector | empirical bridge, open | would require a detection or a continuum existence theorem |

The empirical bridge is the only open row. The theorem does not assert a
physical scalar detection, a general energy no-go, or a horizon KMS theorem.

## References

- [The generous case: the strongest conditional proof](generous-case.md)
- E. T. Whittaker, "On an Expression of the Electromagnetic Field Due to
  Electrons by Means of Two Scalar Potential Functions," *Proceedings of the
  London Mathematical Society* s2-1 (1904), 367–372.
  [doi:10.1112/plms/s2-1.1.367](https://doi.org/10.1112/plms/s2-1.1.367).
- J. C. Maxwell, *A Treatise on Electricity and Magnetism* (1873).
- L. H. Ford and T. A. Roman, "Averaged Energy Conditions and Quantum
  Inequalities," *Physical Review D* 51, 4277 (1995).
  [doi:10.1103/PhysRevD.51.4277](https://doi.org/10.1103/PhysRevD.51.4277).
- R. Kubo, "Statistical-Mechanical Theory of Irreversible Processes. I,"
  *Journal of the Physical Society of Japan* 12, 570 (1957).
  [doi:10.1143/JPSJ.12.570](https://doi.org/10.1143/JPSJ.12.570).
- [The cavity-response lab](../lab/helmholtz-response.md)
- [The Helmholtz convergence lab](../lab/helmholtz-limit.md)
- [The scalar sector](scalar-sector.md)
- [The convergence](../convergence.md)
- [The claim dossier](../claims/taxonomy.md#helmholtz-scalar-cavity)
