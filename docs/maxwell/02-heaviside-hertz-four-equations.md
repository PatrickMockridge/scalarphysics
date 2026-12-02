# Heaviside, Hertz, and the four equations we call Maxwell's

**Claims covered:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum)

**Evidence tier:** T0 for the historical reformulation; T1 for the wave
equation and transversality.

**Status:** established reformulation; the four-equation form is not Maxwell's
original presentation.

## The reformulation

The previous page established that Maxwell's 1865 paper is a twenty-equation
system. The compact four-equation form comes from the 1880s work of Oliver
Heaviside and Heinrich Hertz, in the vector notation developed by Gibbs and
Wilson.

Heaviside's "Electromagnetic Induction and Its Propagation" (1885), reprinted
in *Electrical Papers* (1892), develops a "duplex" method that keeps the
electric and magnetic sides symmetric and treats potentials as auxiliary
quantities. Hertz's 1884 memoir, translated in *Electric Waves* (1893) as
Chapter XIII, "On the Fundamental Equations of Electromagnetics for Bodies at
Rest," presents the field equations in vector form.

Neither author introduced a new force. They recast the same physics in a form
that makes the field content, and the absence of a longitudinal vacuum mode,
much easier to see.

## 1. The four equations

In SI units, with \(\mathbf E\) and \(\mathbf B\) the electric and magnetic
fields, \(\rho\) the charge density, and \(\mathbf J\) the current density:

\[
\nabla\cdot\mathbf E=\frac{\rho}{\epsilon_0},\qquad
\nabla\cdot\mathbf B=0,
\]

\[
\nabla\times\mathbf E=-\partial_t\mathbf B,\qquad
\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\epsilon_0\partial_t\mathbf E.
\]

In vacuum, \(\rho=0\), \(\mathbf J=0\), and
\(\mu_0\epsilon_0=1/c^2\):

\[
\nabla\cdot\mathbf E=0,\qquad
\nabla\cdot\mathbf B=0,
\]

\[
\nabla\times\mathbf E=-\partial_t\mathbf B,\qquad
\nabla\times\mathbf B=\frac{1}{c^2}\partial_t\mathbf E.
\]

The constitutive relations \(\mathbf D=\epsilon\mathbf E\) and
\(\mathbf B=\mu\mathbf H\) are not optional decoration; they are what connect
the fields to a medium. The vacuum equations are the special case
\(\epsilon=\epsilon_0\), \(\mu=\mu_0\).

## 2. The wave equation

Take the curl of Faraday's law and use Ampère–Maxwell in vacuum:

\[
\nabla\times(\nabla\times\mathbf E)
=-\partial_t(\nabla\times\mathbf B)
=-\frac{1}{c^2}\partial_t^2\mathbf E.
\]

Using \(\nabla\times(\nabla\times\mathbf E)
=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E=-\nabla^2\mathbf E\) in
vacuum:

\[
\left(\nabla^2-\frac{1}{c^2}\partial_t^2\right)\mathbf E=0,
\qquad
\left(\nabla^2-\frac{1}{c^2}\partial_t^2\right)\mathbf B=0.
\]

This is the content that survives from Maxwell: the vacuum supports transverse
electromagnetic waves traveling at \(c\). The wave equation does not, by
itself, add a scalar or longitudinal branch.

## 3. Plane waves and transversality

For a plane wave with wavevector \(\mathbf k\) and angular frequency
\(\omega=ck\),

\[
\mathbf E=\mathbf E_0 e^{i(\mathbf k\cdot\mathbf r-\omega t)}.
\]

Gauss's law in vacuum gives

\[
\mathbf k\cdot\mathbf E_0=0,
\]

so the electric field is transverse. Faraday's law and the plane-wave ansatz
give

\[
\mathbf B=\frac{1}{\omega}\mathbf k\times\mathbf E
=\frac{1}{c}\hat{\mathbf k}\times\mathbf E.
\]

The two independent directions perpendicular to \(\mathbf k\) are the two
physical polarizations, with helicity \(\pm1\). There is no third,
longitudinal polarization in the massless vacuum theory.

## 4. Degrees of freedom

The counting can be done in two equivalent ways:

- **Fields:** six components \((\mathbf E,\mathbf B)\), subject to two
  constraints \(\nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0\), leaving four
  first-order degrees of freedom, which pair into two propagating
  polarizations per wavevector.
- **Potentials:** four components \(A^\mu=(\phi,\mathbf A)\), minus one gauge
  redundancy and one constraint, leaving two physical polarizations. The next
  page makes the gauge count explicit.

Either way, the answer is two, not three.

## 5. What the four equations do not say

- They do not imply a scalar radiation channel.
- They do not remove the need for constitutive relations in a medium.
- They do not make the potentials observable; \(\phi\) and \(\mathbf A\) are
  gauge-dependent, as the next page shows.
- They do not settle whether a new spin-0 field exists. That would be an
  additional field with its own coupling, not a relabeling of \(\mathbf E\) and
  \(\mathbf B\).

They also leave open the application. The four equations do not say whether the
problem is a vacuum plane wave, a quasi-static circuit, a near-field coil pair,
or a cavity mode. Those are different choices of constitutive relations,
sources, boundaries, and scale. All of them are applications of the same
equations, and none of them adds a third vacuum polarization.
[The framework page](00-maxwell-as-a-framework.md) lays out the choices.

> **Interactive:** [Transverse EM wave lab](../lab/transverse-em-wave.md) — a
> time-compressed browser schematic of the same transverse field.

## 6. Source versus assessment

| The source says | The editor assesses |
|---|---|
| Heaviside and Hertz present the field equations in vector form. | T0: a reformulation of Maxwell's content. |
| Hertz generates and detects electromagnetic waves. | T1: experimental confirmation of transverse radiation. |
| The four equations are "Maxwell's equations." | A later name for a later presentation; historically inaccurate if taken literally. |
| Potentials are auxiliary in the duplex method. | Historically important; modern gauge theory still treats the classical potentials as non-unique, though quantum phases can be physical. |

## 7. Assessment

| Question | Assessment |
|---|---|
| Are the four equations a new theory? | No; they are a reformulation. |
| Do they admit a longitudinal vacuum mode? | No; the massless theory has two transverse polarizations. |
| Do they replace Maxwell's 1865 paper? | They replace its notation and ontology, not its field content. |
| Do they rule out every scalar-sector model? | No; a new spin-0 field or a Proca mass is a different model, constrained separately. |

**Upgrade condition:** this page makes no new claim. A detected longitudinal
vacuum mode would upgrade
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum).

## References

- O. Heaviside, *Electrical Papers*, vol. 1 (Macmillan, London, 1892).
  [Internet Archive](https://archive.org/details/electricalpapers01heavuoft).
  Link-only; US public domain.
- H. Hertz, *Electric Waves*, trans. D. E. Jones (Macmillan, London, 1893).
  [Internet Archive](https://archive.org/details/electricwavesbe00hertgoog).
  Link-only; US public domain.
- J. C. Maxwell, "A Dynamical Theory of the Electromagnetic Field,"
  *Philosophical Transactions of the Royal Society of London* 155 (1865),
  459–512. [doi:10.1098/rstl.1865.0008](https://doi.org/10.1098/rstl.1865.0008).
- [Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md)
  · [Potentials and gauge](03-potentials-and-gauge.md)
