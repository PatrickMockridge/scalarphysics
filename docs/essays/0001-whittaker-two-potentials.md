# Whittaker's two potentials: a representation, not a new radiation mode

**Claim ID:** `whittaker-decomposition`

**Status:** `established` as a representation theorem; `unsubstantiated` as evidence for observable scalar radiation.

This is the claim-focused assessment. The derivation runs from
[Maxwell's 1865 equations](../maxwell/01-maxwell-1865-to-treatise.md) through
[Heaviside and Hertz](../maxwell/02-heaviside-hertz-four-equations.md),
[gauge freedom](../maxwell/03-potentials-and-gauge.md),
[Whittaker's construction](../maxwell/04-whittaker-two-scalars.md), and
[the Proca bound](../maxwell/05-longitudinal-proca-bounds.md).

## The claim

Whittaker's 1903 and 1904 papers show that a source-free electromagnetic field
can be expressed using two scalar functions, each satisfying the wave equation.
The result is a rank-two representation theorem: the two scalars reconstruct
the same two transverse degrees of freedom exactly. The classification of the
four scalar objects is on [the scalar sector](../study/scalar-sector.md).

The distinction is simple:

- **Mathematically:** two scalars can encode the field.
- **Physically:** those scalars are potentials; they do not add a third,
  independently propagating mode in vacuum.

## What the derivation establishes

Choose a fixed axis \(\hat{\mathbf z}\) and two scalars \(F,G\) satisfying
\(\Box F=\Box G=0\). The Hertz vectors
\(\boldsymbol{\Pi}_e=\hat{\mathbf z}F\) and
\(\boldsymbol{\Pi}_m=\hat{\mathbf z}G\) generate the field by

\[
\mathbf E=\nabla\times\nabla\times\boldsymbol{\Pi}_e
-\partial_t\nabla\times\boldsymbol{\Pi}_m,
\]

\[
\mathbf B=\partial_t\nabla\times\boldsymbol{\Pi}_e
+\nabla\times\nabla\times\boldsymbol{\Pi}_m.
\]

The \(F\) sector is TM and the \(G\) sector is TE relative to \(\hat{\mathbf z}\).
Together they reconstruct any transverse field:

\[
\mathbf E=F\mathbf e_F+G\mathbf e_G,
\]

with both basis vectors orthogonal to \(\mathbf k\) and to each other. The
reconstruction is exact; the split depends on the chosen axis, not on a new
degree of freedom.

## Why this is not a third mode

It is tempting to call \(E_z\) in the Cartesian construction a longitudinal
component. It is not an independent propagating degree of freedom. Using
\(\nabla\times\nabla\times(\hat{\mathbf z}F)
=\nabla(\partial_z F)-\hat{\mathbf z}\nabla^2 F\), the field satisfies

\[
\nabla\cdot\mathbf E
=\nabla^2(\partial_z F)-\partial_z\nabla^2 F=0
\]

away from sources. The apparent longitudinal piece is fixed by the transverse
profile and Gauss's law. In a plane wave, \(\mathbf k\cdot\mathbf E=0\).

The \(F,G\) scalars are also gauge invariant: they are constructed from the
gauge-invariant field, and their non-uniqueness comes from the choice of axis
plus homogeneous solutions. They are Hertz scalars, not gauge potentials in the
\(A^\mu\) sense. The plane-wave theorem is precise: the Gram determinant is
\(k_T^4k^4\), so the map has rank two and the coefficients are unique for a
fixed axis when \(k_T\neq0\); at \(k_T=0\) the basis degenerates, which is a
coordinate choice (C2).

## The only route to a third mode

A Proca mass changes the counting. The field equation becomes

\[
\partial_\mu F^{\mu\nu}+\left(\frac{m_\gamma c}{\hbar}\right)^2 A^\nu=0,
\]

with dispersion

\[
\omega^2=c^2k^2+\left(\frac{m_\gamma c^2}{\hbar}\right)^2.
\]

A massive photon has three polarizations, including a longitudinal one. The
current bound is \(m_\gamma<10^{-18}\) eV/\(c^2\). The full calculation, and the
100 MHz exclusion, are on
[the Proca page](../maxwell/05-longitudinal-proca-bounds.md). A medium can
support longitudinal modes — Langmuir waves, acoustic modes — but that is not a
vacuum scalar radiation channel.

## Assessment

| Question | Assessment |
|---|---|
| Is the two-scalar representation exact? | Yes, for source-free fields, up to gauge and axis choices. |
| Does it add a third propagating mode? | No. The map is rank two (C2); two scalars encode two transverse polarizations. |
| Could a longitudinal vacuum mode exist? | Only with a mass or medium; the photon-mass bound is \(10^{-18}\) eV/\(c^2\). |
| Does this support "scalar wave" technology claims? | No. It supports a calculational decomposition, not a new channel. |

**Upgrade condition:** a reproducible cavity or beam experiment showing a
longitudinal vacuum mode at a frequency whose implied mass exceeds the current
bound, with an independent replication and a conventional-systematics analysis.

## What this unlocks

The Whittaker claim is settled: the representation is exact, and it is not a
third mode. Part II turns to the historical claims that treated it as one.
Read next: [the Tesla thread](../maxwell/06-the-tesla-thread.md).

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
