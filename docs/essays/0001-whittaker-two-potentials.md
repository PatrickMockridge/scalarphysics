# Whittaker's two potentials: a representation, not a new radiation mode

**Claim ID:** `whittaker-decomposition`

**Evidence tier:** T1 (established mathematics)

**Status:** `established` as a representation theorem; `unsubstantiated` as evidence for observable scalar radiation.

> This essay is the claim-focused argument. For the full derivation from
> Maxwell's 1865 equations through Heaviside/Hertz, gauge freedom, and the
> Proca limit, see [Maxwell to scalar physics](../maxwell/index.md).

## The claim

Whittaker's 1903 and 1904 papers show that a source-free electromagnetic field
can be expressed using two scalar functions, each satisfying the wave equation.
This result is often cited in scalar-wave literature as if it implied a new kind
of radiation. It does not. It is an exact representation of the same two
transverse degrees of freedom that Maxwell's equations already contain.

The distinction matters:

- **Mathematically:** two scalars can encode the field.
- **Physically:** those scalars are potentials; they do not add a third,
  independently propagating mode in vacuum.

## 1. Maxwell in vacuum

Work in units with \(c=1\) and \(\varepsilon_0=\mu_0=1\). In a source-free
region,

\[
\nabla\cdot\mathbf E = 0,\qquad
\nabla\cdot\mathbf B = 0,\qquad
\nabla\times\mathbf E = -\partial_t\mathbf B,\qquad
\nabla\times\mathbf B = \partial_t\mathbf E.
\]

The potentials \(A_\mu=(\phi,\mathbf A)\) satisfy

\[
\mathbf E = -\nabla\phi - \partial_t\mathbf A,\qquad
\mathbf B = \nabla\times\mathbf A,
\]

with the gauge freedom

\[
A_\mu \to A_\mu + \partial_\mu\Lambda.
\]

In Lorenz gauge, \(\partial_\mu A^\mu=0\), each component satisfies
\(\Box A_\mu=0\), where \(\Box=\partial_t^2-\nabla^2\).

## 2. The two-scalar (Hertz) construction

Choose a fixed axis \(\hat{\mathbf z}\). Define two scalar functions
\(F(\mathbf r,t)\) and \(G(\mathbf r,t)\), each satisfying

\[
\Box F = 0,\qquad \Box G = 0.
\]

Construct the electric and magnetic Hertz vectors

\[
\boldsymbol{\Pi}_e = \hat{\mathbf z}F,\qquad
\boldsymbol{\Pi}_m = \hat{\mathbf z}G.
\]

Then, up to sign conventions,

\[
\mathbf E = \nabla\times\nabla\times\boldsymbol{\Pi}_e
          - \partial_t\nabla\times\boldsymbol{\Pi}_m,
\]

\[
\mathbf B = \partial_t\nabla\times\boldsymbol{\Pi}_e
          + \nabla\times\nabla\times\boldsymbol{\Pi}_m.
\]

Because \(\nabla\times\nabla\times\mathbf V
= \nabla(\nabla\cdot\mathbf V)-\nabla^2\mathbf V\) and
\(\nabla^2 F = \partial_t^2 F\) in the source-free region,

\[
\mathbf E = \nabla(\partial_z F) - \hat{\mathbf z}\,\partial_t^2 F
          - \partial_t\nabla\times(\hat{\mathbf z}G).
\]

For a time-harmonic field with \(e^{-i\omega t}\), \(\partial_t^2\to-\omega^2\)
and \(\partial_t\to-i\omega\), so

\[
\mathbf E = \nabla(\partial_z F) + k^2\hat{\mathbf z}F
          + i\omega\nabla\times(\hat{\mathbf z}G),
\qquad k=\omega/c.
\]

The corresponding magnetic field, in units \(c=1\), is

\[
\mathbf B = -i\omega\nabla\times(\hat{\mathbf z}F)
          + \nabla(\partial_z G) + k^2\hat{\mathbf z}G.
\]

The \(F\) term is the electric (TM) sector; the \(G\) term is the magnetic (TE)
sector. Together they encode the two transverse polarizations.

For a \(z\)-directed electric dipole, \(G=0\) and

\[
F = \frac{p_0}{4\pi\varepsilon_0}\frac{e^{i(kr-\omega t)}}{r},
\]

which gives the standard dipole fields. The radial and angular components are

\[
E_r = \frac{2p_0\cos\theta}{4\pi\varepsilon_0}
      \left(\frac{1}{r^3}-\frac{ik}{r^2}\right)e^{ikr},
\]

\[
E_\theta = \frac{p_0\sin\theta}{4\pi\varepsilon_0}
      \left(\frac{1}{r^3}-\frac{ik}{r^2}-\frac{k^2}{r}\right)e^{ikr}.
\]

Only the \(1/r\) term in \(E_\theta\) radiates. The \(1/r^3\) and \(1/r^2\) terms
are the reactive near field. This is the same physics as a Hertzian dipole, not
a new scalar channel.

## 3. Where the "longitudinal" component goes

It is tempting to call \(E_z\) in the Cartesian construction a longitudinal
component. It is not an independent propagating degree of freedom. Using
\(\nabla\times\nabla\times(\hat{\mathbf z}F)
= \nabla(\partial_z F)-\hat{\mathbf z}\nabla^2 F\), the field satisfies

\[
\nabla\cdot\mathbf E
= \nabla^2(\partial_z F) - \partial_z\nabla^2 F = 0
\]

away from sources. The apparent longitudinal piece is fixed by the transverse
profile and Gauss's law. In a plane wave,
\(\mathbf k\cdot\mathbf E=0\): the physical field is transverse.

Two scalar potentials encode two transverse polarizations. A third scalar would
be either pure gauge or a genuine longitudinal mode, and the latter requires a
mass or a medium.

## 4. Gauge invariance and degrees of freedom

The gauge transformation

\[
A_\mu \to A_\mu+\partial_\mu\Lambda
\]

leaves \(F_{\mu\nu}\) and therefore \(\mathbf E,\mathbf B\) unchanged.
Whittaker's \(F,G\) are constructed from the field, so they are gauge invariant
by construction. Their non-uniqueness is a choice of axis plus the addition of
homogeneous solutions, not a new physical field.

A massless spin-1 field has two helicity states. The little group forbids a
propagating longitudinal mode in vacuum. This is why the two-scalar
representation is not evidence for a third mode.

## 5. What would a scalar/longitudinal mode require?

A Proca mass term changes the counting. The field equation becomes

\[
\partial_\mu F^{\mu\nu}+\left(\frac{m_\gamma c}{\hbar}\right)^2 A^\nu=0,
\]

with dispersion

\[
\omega^2 = c^2k^2+\left(\frac{m_\gamma c^2}{\hbar}\right)^2.
\]

A massive photon has three polarizations, including a longitudinal one. The
current PDG benchmark is

\[
m_\gamma < 1\times 10^{-18}\ \mathrm{eV}/c^2
\]

from Ryutov's 2007 solar-wind MHD analysis (PDG 2025). A 100 MHz longitudinal
vacuum mode would require

\[
m_\gamma \approx \frac{\hbar\omega}{c^2}
\approx 4.1\times 10^{-7}\ \mathrm{eV}/c^2,
\]

many orders of magnitude above the bound. A medium can support longitudinal
modes — Langmuir/plasma waves, acoustic modes — but that is not a vacuum scalar
radiation channel.

## 6. Numerical verification

The [TE/TM animation](../lab/te-tm-decomposition.md) and
[dipole diagram](../figures/whittaker_dipole.png) reconstruct the field from
the Hertz construction; the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/whittaker_dipole.py)
does so in two independent ways:

- Cartesian derivatives of the full \(F,G\) construction;
- spherical \(E_r,E_\theta,E_\phi,B_r,B_\theta,B_\phi\) formulas converted to
  Cartesian components.

It checks F-only, G-only, and the F+G superposition. The reconstruction error is
at machine precision, \(\nabla\cdot\mathbf E\) vanishes away from the source,
and both \(F\) and \(G\) satisfy \(\Box F=\Box G=0\). Run:

```bash
uv run python -m sims.whittaker_dipole --check --quick --no-plot
```

The test suite asserts the same properties, plus cross-polarization structure and
linearity, in [`tests/test_sims_whittaker.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_whittaker.py).

**What this checks:** the representation algebra and the source-free field
identities.

**What this does not check:** whether a new physical scalar/longitudinal channel
exists. That requires an experiment; the simulation cannot detect one.

![Whittaker/Hertz dipole near and far field](../figures/whittaker_dipole.png#only-light)
![Whittaker/Hertz dipole near and far field](../figures/whittaker_dipole-dark.png#only-dark)

*The radial component falls as \(1/r^3\) in the near field; the transverse
component develops the \(1/r\) radiation term. The plot is a toy calculation,
not a measurement.*

## 7. Assessment

| Question | Assessment |
|---|---|
| Is the two-scalar representation exact? | Yes, for source-free fields, up to gauge and axis choices. |
| Does it add a third propagating mode? | No. Two scalars encode two transverse polarizations. |
| Could a longitudinal vacuum mode exist? | Only with a mass or medium; the photon-mass bound is \(10^{-18}\) eV/\(c^2\). |
| Does this support "scalar wave" technology claims? | No. It supports a calculational decomposition, not a new channel. |

**Upgrade condition:** a reproducible cavity or beam experiment showing a
longitudinal vacuum mode at a frequency whose implied mass exceeds the current
bound, with an independent replication and a conventional-systematics analysis.

## References

- E. T. Whittaker, "On the Partial Differential Equations of Mathematical
  Physics," *Mathematische Annalen* 57 (1903), 333–355.
  [doi:10.1007/BF01444290](https://doi.org/10.1007/BF01444290)
- E. T. Whittaker, "On an Expression of the Electromagnetic Field Due to
  Electrons by Means of Two Scalar Potential Functions," *Proceedings of the
  London Mathematical Society* s2-1 (1904), 367–372.
  [doi:10.1112/plms/s2-1.1.367](https://doi.org/10.1112/plms/s2-1.1.367)
- Particle Data Group, *Review of Particle Physics 2025: Photon*.
  [pdg.lbl.gov](https://pdg.lbl.gov/2025/listings/rpp2025-list-photon.pdf)
- A. Proca, "Sur la théorie ondulatoire des électrons positifs et négatifs,"
  *Journal de Physique et le Radium* 7 (1936), 347.
- A. S. Goldhaber and M. M. Nieto, "Photon and Graviton Mass Limits,"
  *Reviews of Modern Physics* 82 (2010), 939.
