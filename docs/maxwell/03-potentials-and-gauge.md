# Potentials, gauge freedom, and physical degrees of freedom

The fields are primary after Heaviside. The potentials remain a convenient way
to solve the equations, but they are not unique. This page makes that
bookkeeping explicit.

## Potentials from fields

Because \(\nabla\cdot\mathbf B=0\), the magnetic field can be written as the
curl of a vector potential:

\[
\mathbf B=\nabla\times\mathbf A.
\]

Faraday's law then implies that \(\mathbf E+\partial_t\mathbf A\) is
curl-free, so it can be written as the gradient of a scalar potential:

\[
\mathbf E=-\nabla\phi-\partial_t\mathbf A.
\]

The pair \(A^\mu=(\phi,\mathbf A)\) is a convenient way to solve the field
equations. It is not a unique description of the field.

## Gauge transformations

For any sufficiently smooth function \(\Lambda(\mathbf r,t)\), the
transformation

\[
\mathbf A\to\mathbf A+\nabla\Lambda,\qquad
\phi\to\phi-\partial_t\Lambda
\]

leaves the fields unchanged:

\[
\mathbf B'=\nabla\times(\mathbf A+\nabla\Lambda)=\mathbf B,
\]

\[
\mathbf E'=-\nabla(\phi-\partial_t\Lambda)
-\partial_t(\mathbf A+\nabla\Lambda)=\mathbf E.
\]

This is gauge freedom: a redundancy in the potential description, not a new
physical field. The gauge-invariant content is in \(F_{\mu\nu}\). For a null
wave both independent invariants vanish, so a "scalar potential wave" is a
gauge choice unless a mass term or a separate field supplies new content (C1
on [the scalar sector](../study/scalar-sector.md)).

## Coulomb gauge

The Coulomb gauge sets

\[
\nabla\cdot\mathbf A=0.
\]

Then

\[
\nabla^2\phi=-\frac{\rho}{\epsilon_0},
\]

and the transverse part of \(\mathbf A\) satisfies

\[
\Box\mathbf A=-\mu_0\mathbf J_T,
\]

sourced by the transverse current. The scalar potential responds
instantaneously to a charge rearrangement, but this is a gauge artifact: the
physical fields \(\mathbf E,\mathbf B\) still propagate causally. No signal
travels instantaneously.

## Lorenz gauge

The Lorenz gauge sets

\[
\nabla\cdot\mathbf A+\frac{1}{c^2}\partial_t\phi=0.
\]

Then

\[
\Box\phi=-\frac{\rho}{\epsilon_0},\qquad
\Box\mathbf A=-\mu_0\mathbf J,
\qquad
\Box=\nabla^2-\frac{1}{c^2}\partial_t^2.
\]

In vacuum, \(\Box\phi=\Box\mathbf A=0\). The gauge is named for Ludvig Lorenz
(1867), not for H. A. Lorentz.

Even after imposing the Lorenz condition, a residual gauge freedom remains:
any \(\Lambda\) with \(\Box\Lambda=0\) preserves the condition. Gauge fixing
reduces the redundancy; it does not eliminate every representative.

## What is gauge invariant

The field strength tensor

\[
F_{\mu\nu}=\partial_\mu A_\nu-\partial_\nu A_\mu
\]

is gauge invariant, as are \(\mathbf E\), \(\mathbf B\), Wilson loops, and the
Aharonov–Bohm phase in quantum mechanics. The classical potentials
\(\phi,\mathbf A\) are not unique. In quantum mechanics the phase around a
closed loop can be physical even when the local potentials are gauge
dependent; that is a statement about holonomy, not about a new classical
radiation mode.

## Counting degrees of freedom

For a massless vector field:

\[
4\ \text{potential components}
-1\ \text{gauge redundancy}
-1\ \text{constraint}
=2\ \text{physical polarizations}.
\]

For a massive Proca field, gauge freedom is broken, the constraint is
different, and there are three physical polarizations. The third is the
longitudinal mode discussed on the next page.

## The scalar potential is not a scalar field

The word "scalar" hides four objects. A scalar potential is the time component
of \(A^\mu\), gauge dependent, with zero gauge-invariant content for a null
wave (C1). Whittaker's \(F,G\) are Hertz scalars that generate the transverse
field; they are an exact rank-two representation (C2). A Proca longitudinal
mode is the third polarization of a massive vector, allowed only if
\(m_\gamma\neq0\) (C3). A light scalar field is a separate spin-zero field with
its own coupling (C4). The first two describe the same two transverse
polarizations; the last two are genuine additional degrees of freedom that
require a mass term or a new field.

The classification theorem is
[the scalar sector](../study/scalar-sector.md); the glossary table is in
[the glossary](../study/glossary.md#four-meanings-of-scalar).

## Numerical check

The [gauge animation](../lab/gauge-invariance.md) and
[diagram](../figures/gauge_invariance.png) show one transverse plane wave in
two potential representations; the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/gauge_invariance.py)
constructs:

- a transverse/Coulomb representative with \(\phi=0\) and
  \(\nabla\cdot\mathbf A=0\);
- a shifted/Lorenz representative obtained by adding a pure-gauge mode with
  nonzero \(\phi\) and \(A_z\).

For a single transverse plane wave the Coulomb representative is also a Lorenz
gauge; the second representative differs by a residual gauge mode with
\(\Box\Lambda=0\). The simulation checks that the fields are identical while
the potentials are not.

```bash
uv run python -m sims.gauge_invariance --check --quick --no-plot
```

The test suite asserts field invariance, the Coulomb divergence condition, the
Lorenz residual, the vanishing of the shifted \(E_z\), and that a pure-gauge
configuration with no physical field produces zero \(\mathbf E\) and
\(\mathbf B\). See
[`tests/test_sims_gauge.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/tests/test_sims_gauge.py).

![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance.png#only-light)
![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance-dark.png#only-dark)

*Left: the Coulomb and Lorenz representatives have different \(\phi\) and
\(A_z\). Right: their \(E_x\) and \(cB_y\) curves coincide. The plot is a toy
plane-wave calculation, not a measurement.*

**What this checks:** the exact invariance of \(\mathbf E,\mathbf B\) under a
gauge transformation, and the gauge dependence of the potentials.

**What this does not check:** whether a new physical scalar or longitudinal
mode exists. A gauge-dependent signal is not a detection.

> **Interactive:** [Gauge invariance lab](../lab/gauge-invariance.md) — change
> the pure-gauge amplitude and watch the fields stay fixed.

## Assessment

| Question | Assessment |
|---|---|
| Are the potentials uniquely determined by the fields? | No; gauge freedom is exact. |
| Is the scalar potential a physical scalar wave? | No; it is the time component of \(A^\mu\), and it is gauge dependent. |
| Does gauge fixing add a physical mode? | No; it removes redundancy. |
| Can a gauge-dependent quantity be a detection? | No; a physical detection must be gauge invariant. |

A gauge-dependent "signal" would not upgrade any claim; a gauge-invariant
longitudinal vacuum mode would upgrade
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum).

## What this unlocks

The potentials are one representation of the field. Whittaker's two scalars are
another. The next page shows that the second representation is exact, and that
it still encodes only the two transverse polarizations.

## References

- J. C. Maxwell, *A Treatise on Electricity and Magnetism* (Clarendon Press,
  Oxford, 1873).
  [Internet Archive scan of the 1881 third edition, vol. 1](https://archive.org/details/electricityndmag01maxwrich).
- O. Heaviside, *Electrical Papers*, vol. 1 (Macmillan, London, 1892).
  [Internet Archive](https://archive.org/details/electricalpapers01heavuoft).
- [Whittaker's two scalars](04-whittaker-two-scalars.md) ·
  [Longitudinal modes and Proca mass](05-longitudinal-proca-bounds.md)
- [Whittaker's two potentials: a representation, not a new radiation mode](../essays/0001-whittaker-two-potentials.md)
