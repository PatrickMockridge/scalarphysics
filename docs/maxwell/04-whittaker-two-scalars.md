# Whittaker's two scalars: TE/TM without a third mode

**Claims covered:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum)

**Evidence tier:** T1.

**Status:** established representation theorem; no third propagating mode.

## 1. The representation problem

In a source-free region, \(\mathbf E\) and \(\mathbf B\) satisfy the wave
equation and the two divergence constraints. The question is how compactly the
field can be encoded.

Whittaker's 1903 and 1904 papers show that two scalar functions, each
satisfying the wave equation, are enough. The result is often cited in
scalar-wave literature as if it implied a new kind of radiation. It does not.
It is an exact representation of the same two transverse degrees of freedom
that Maxwell's equations already contain.

## 2. Hertz vectors and the F and G construction

Choose a fixed axis \(\hat{\mathbf z}\). Define two scalars \(F\) and \(G\),
each satisfying

\[
\Box F=0,\qquad \Box G=0.
\]

Construct the electric and magnetic Hertz vectors

\[
\boldsymbol{\Pi}_e=\hat{\mathbf z}F,\qquad
\boldsymbol{\Pi}_m=\hat{\mathbf z}G.
\]

Then, up to sign conventions,

\[
\mathbf E=\nabla\times\nabla\times\boldsymbol{\Pi}_e
-\partial_t\nabla\times\boldsymbol{\Pi}_m,
\]

\[
\mathbf B=\partial_t\nabla\times\boldsymbol{\Pi}_e
+\nabla\times\nabla\times\boldsymbol{\Pi}_m.
\]

The \(F\) sector is the electric (TM) sector; the \(G\) sector is the magnetic
(TE) sector. For a \(z\)-directed electric dipole, \(G=0\) and
\(F\propto e^{ikr}/r\), which reproduces the standard dipole field. The
near/far-field structure of that case is checked in the
[dipole diagram](../figures/whittaker_dipole.png) and discussed in
[Whittaker's two potentials](../essays/0001-whittaker-two-potentials.md). The
Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/whittaker_dipole.py)
is on GitHub.

## 3. TE/TM relative to the Hertz axis

For a plane wave with wavevector \(\mathbf k\) and \(k_T\) the component of
\(\mathbf k\) perpendicular to \(\hat{\mathbf z}\):

- \(F\) generates TM: \(E_z=k_T^2F\neq0\), \(B_z=0\).
- \(G\) generates TE: \(E_z=0\), \(B_z=k_T^2G\neq0\).

The labels are relative to the chosen axis. They are a decomposition of the
two transverse polarizations, not a claim that the field has a longitudinal
component in the direction of propagation.

## 4. Plane-wave basis

Write the time-harmonic field with the \(e^{-i\omega t}\) convention and
\(\omega=ck\). For a plane wave, the \(F\) and \(G\) contributions are

\[
\mathbf E_F=\mathbf e_F F,\qquad
\mathbf E_G=\mathbf e_G G,
\]

with

\[
\mathbf e_F=k^2\hat{\mathbf z}-k_z\mathbf k,\qquad
\mathbf e_G=-\omega\,\mathbf k\times\hat{\mathbf z}.
\]

Both basis vectors are transverse to \(\mathbf k\), and they are orthogonal:

\[
\mathbf e_F\cdot\mathbf k=0,\qquad
\mathbf e_G\cdot\mathbf k=0,\qquad
\mathbf e_F\cdot\mathbf e_G=0.
\]

Their norms are

\[
|\mathbf e_F|^2=k^2k_T^2,\qquad
|\mathbf e_G|^2=\omega^2k_T^2.
\]

In units with \(c=1\), \(\omega=k\) and the two norms are equal.

## 5. Reconstruction and power fractions

Given a transverse field \(\mathbf E\), the coefficients are projections:

\[
F=\frac{\mathbf E\cdot\mathbf e_F}{|\mathbf e_F|^2},\qquad
G=\frac{\mathbf E\cdot\mathbf e_G}{|\mathbf e_G|^2}.
\]

They reconstruct the field exactly:

\[
\mathbf E=F\mathbf e_F+G\mathbf e_G.
\]

The power fractions are

\[
\frac{P_F}{P}=\frac{|F|^2|\mathbf e_F|^2}{|\mathbf E|^2},\qquad
\frac{P_G}{P}=\frac{|G|^2|\mathbf e_G|^2}{|\mathbf E|^2},
\qquad
\frac{P_F}{P}+\frac{P_G}{P}=1.
\]

For a field written as
\(\mathbf E=\cos\psi\,\mathbf e_1+\sin\psi\,\mathbf e_2\), with
\(\mathbf e_1\) along the TE direction and \(\mathbf e_2\) along the TM
direction, the fractions are \(\cos^2\psi\) (TE) and \(\sin^2\psi\) (TM).
The split is a choice of polarization basis, not a new mode count.

## 6. Gauge invariance and non-uniqueness

For a fixed axis, \(F\) and \(G\) are constructed from the gauge-invariant
fields, so they are gauge invariant. Their non-uniqueness comes from the choice
of axis and from adding homogeneous solutions. Changing the axis mixes the two
sectors; it does not change the physical field.

The two scalars are not gauge potentials in the \(A^\mu\) sense. They are
Hertz scalars: auxiliary functions whose curls generate the field. They carry
the same two transverse polarizations, not a third one.

## 7. The degenerate case

If \(\mathbf k\parallel\hat{\mathbf z}\), then \(k_T=0\), both basis vectors
collapse, and the \(F,G\) construction needs a different axis or a
transverse-linear Hertz potential. The simulation defaults to
\(\theta=35^\circ\) to stay away from this degeneracy. A representation that
fails at one axis is not evidence for a new mode; it is a coordinate choice.

## 8. Numerical check

The [TE/TM animation](../lab/te-tm-decomposition.md) and
[diagram](../figures/te_tm_decomposition.png) show the plane-wave basis, the
decomposition of a general transverse field, and the TE/TM power fractions.
The Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/te_tm_decomposition.py)
also contrasts the massless longitudinal fraction (zero) with the Proca
weight.

```bash
uv run python -m sims.te_tm_decomposition --check --quick --no-plot
uv run python -m sims.whittaker_dipole --check --quick --no-plot
```

The tests assert that the basis is transverse and orthogonal, that the
reconstruction is exact, that the fractions follow the polarization angle, and
that a purely longitudinal field is not representable by the \(F,G\) basis.
See the tests
[`test_sims_te_tm.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_te_tm.py)
and
[`test_sims_whittaker.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_whittaker.py).

![TE/TM power fractions and Proca longitudinal weight](../figures/te_tm_decomposition.png#only-light)
![TE/TM power fractions and Proca longitudinal weight](../figures/te_tm_decomposition-dark.png#only-dark)

*Left: a transverse field splits into \(F\) (TM) and \(G\) (TE) power
fractions, and the fractions sum to one. Right: the Proca longitudinal weight
rises at low frequency and vanishes in the massless limit. The curve is a
model diagnostic, not a detection; no longitudinal vacuum mode is observed.*

**What this checks:** the representation algebra, transversality, and the
TE/TM split of a plane wave.

**What this does not check:** whether a new physical scalar or longitudinal
mode exists. The Proca curve is a model, not a measurement.

> **Interactive:** [Whittaker TE/TM lab](../lab/te-tm-decomposition.md) — rotate
> the wavevector and polarization and watch the F/G split.

## 9. Assessment

| Question | Assessment |
|---|---|
| Is the two-scalar representation exact? | Yes, for source-free fields, up to axis and homogeneous-solution choices. |
| Does it add a third propagating mode? | No. Two scalars encode two transverse polarizations. |
| Are \(F,G\) gauge potentials? | No; they are Hertz scalars constructed from the gauge-invariant field. |
| Does the TE/TM split depend on the axis? | Yes; the split is a decomposition, not a physical invariant. |

**Upgrade condition:** not applicable to the representation theorem. A detected
longitudinal vacuum mode would upgrade
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), not this
representation claim.

## References

- E. T. Whittaker, "On the Partial Differential Equations of Mathematical
  Physics," *Mathematische Annalen* 57 (1903), 333–355.
  [doi:10.1007/BF01444290](https://doi.org/10.1007/BF01444290)
- E. T. Whittaker, "On an Expression of the Electromagnetic Field Due to
  Electrons by Means of Two Scalar Potential Functions," *Proceedings of the
  London Mathematical Society* s2-1 (1904), 367–372.
  [doi:10.1112/plms/s2-1.1.367](https://doi.org/10.1112/plms/s2-1.1.367)
- [Potentials and gauge](03-potentials-and-gauge.md) ·
  [Longitudinal modes and Proca mass](05-longitudinal-proca-bounds.md)
