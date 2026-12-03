# Heaviside, Hertz, and the four equations we call Maxwell's

The compact four-equation form comes from the 1880s work of Oliver Heaviside and
Heinrich Hertz, in the vector notation developed by Gibbs and Wilson. The
previous page established that Maxwell's 1865 paper is a twenty-equation
system. This page follows the compression.

## The reformulation

Heaviside's "Electromagnetic Induction and Its Propagation" (1885), reprinted
in *Electrical Papers* (1892), develops a "duplex" method that keeps the
electric and magnetic sides symmetric and treats potentials as auxiliary
quantities. Hertz's 1884 memoir, translated in *Electric Waves* (1893) as
Chapter XIII, "On the Fundamental Equations of Electromagnetics for Bodies at
Rest," presents the field equations in vector form. Heaviside's *Electromagnetic
Theory*, vol. 1 (1893), then systematizes the programme: forces and fluxes as the
working objects, the circuital laws, energy flux and Poynting's theorem, vector
analysis with the potentials kept subordinate, and guided waves along wires.

Neither author introduced a new force. They recast the same physics in a form
that makes the field content, and the absence of a longitudinal vacuum mode,
much easier to see. The reformulation was a compression of notation and working
method, not a change in field content.

| Maxwell 1865/1873 | Heaviside–Hertz, 1884–1893 | What happened |
|---|---|---|
| Twenty equations in twenty variables, largely in components | Four vector equations | Compressed; equivalent content in the modern limit |
| Quaternions in the *Treatise* | Gibbs–Wilson vector notation | Notation replaced; content survives |
| Aether as a material medium | Field quantities as the working objects | Field-first operationally; the aether is not eliminated by the reformulation itself |
| Potentials as central variables | Potentials auxiliary; fields primary | Demoted, not deleted; \(A^\mu\) is recoverable and gauge redundancy is explicit |
| Charges, currents, and medium response | Sources plus constitutive relations still needed | The four equations are not a complete problem |

Heaviside stated the intention directly. In the 1893 preface (OCR; page-image
check pending) he describes the duplex form:

> It is also done in the duplex form I introduced in 1885, whereby the electric
> and magnetic sides of electromagnetism are symmetrically exhibited and
> collected, whilst the 'forces' and 'fluxes' are the objects of immediate
> attention, instead of the potentials which are such powerful aids to obscuring
> and complicating the subject, and hiding from view useful and sometimes
> important relations.

He then characterizes the relation to Maxwell:

> It is essentially Maxwell's theory, but there are some differences. Some are
> changes of form only; for instance, the rationalisation effected by changing
> the units, and the substitution of circuital law for Maxwell's equation of
> electromotive force involving the potentials, etc.

That is the whole point in Heaviside's own words. The short excerpt is in
[`sources/excerpts/heaviside/`](https://github.com/PatrickMockridge/scalarphysics/tree/main/sources/excerpts/heaviside/);
the OCR remains uncertain until the page image is checked.

Heaviside compressed the presentation, not the physics.

## The four equations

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

The potentials do not appear in this list because they are not independent
variables. They are auxiliary functions whose derivatives give the fields:
\(\mathbf B=\nabla\times\mathbf A\) and
\(\mathbf E=-\nabla\phi-\partial_t\mathbf A\). The next page makes the gauge
structure explicit.

## The wave equation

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

## Plane waves and transversality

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

## Degrees of freedom

The counting can be done in two equivalent ways:

- **Fields:** six components \((\mathbf E,\mathbf B)\), subject to two
  constraints \(\nabla\cdot\mathbf E=\nabla\cdot\mathbf B=0\), leaving four
  first-order degrees of freedom, which pair into two propagating
  polarizations per wavevector.
- **Potentials:** four components \(A^\mu=(\phi,\mathbf A)\), minus one gauge
  redundancy and one constraint, leaving two physical polarizations.

Either way, the answer is two, not three. The potential count is the same four
components Heaviside kept in the theory; gauge and constraint remove two, not
the scalar potential's existence. Heaviside demoted \(\phi\) and \(\mathbf A\);
he did not delete them.

## What the equations do not say

- They do not imply a scalar radiation channel.
- They do not remove the need for constitutive relations in a medium.
- They do not make the potentials observable; \(\phi\) and \(\mathbf A\) are
  gauge-dependent.
- They do not say the potentials are unreal; they say the potentials are not
  unique.
- They do not settle whether a new spin-0 field exists. That would be an
  additional field with its own coupling, not a relabeling of \(\mathbf E\) and
  \(\mathbf B\).

They also leave open the application. The four equations do not say whether the
problem is a vacuum plane wave, a quasi-static circuit, a near-field coil pair,
or a cavity mode. Those are different choices of constitutive relations,
sources, boundaries, and scale. All of them are applications of the same
equations, and none of them adds a third vacuum polarization.
[The framework page](00-maxwell-as-a-framework.md) lays out the choices.

## What was not lost

The reformulation changed the working variables. It did not remove physical
content.

| Object | Status after the reformulation |
|---|---|
| Scalar potential \(\phi\) | Time component of \(A^\mu\); gauge-dependent; recoverable |
| Vector potential \(\mathbf A\) | Auxiliary; its curl gives \(\mathbf B\) |
| Gauge redundancy | Explicit; not a physical mode |
| Whittaker's two scalars | Later exact representation of the two transverse polarizations |
| Constitutive relations | Still needed for any medium |
| Quasi-static, near-field, cavity regimes | Still exact applications |

The reformulation did not delete the scalar potential. It made it optional.
That distinction is the whole later story. The four equations are silent on
which application you are solving, and they are silent on whether a new scalar
field exists. Silence is not suppression.

## The fork

The reformulation plus Hertz's experiments made radiation the canonical
application: transverse waves, free space, far field. It did not make radiation
the compulsory application. The same four equations still describe the
quasi-static circuit, the reactive near field, the cavity mode, and the medium
mode; those are choices of constitutive relations, sources, boundaries, and
scale, not rival theories.

Tesla inherited the field-first framework but worked the peripheral
applications: high-frequency quasi-static drive, resonant near-field coupling,
ground return, and the Earth–ionosphere cavity. [The framework page](00-maxwell-as-a-framework.md)
lays out the regime choices; [the Tesla thread](06-the-tesla-thread.md) follows
the application and its two interruptions; [the lineage page](07-tesla-stargate-scalar-lineage.md)
traces how later authors turned the auxiliary potential into a suppressed
scalar field. The fork is in the application, not in the equations.

> **Interactive:** [Transverse EM wave lab](../lab/transverse-em-wave.md) — a
> time-compressed browser schematic of the same transverse field.

## What this unlocks

Once the fields are primary, the potentials become a bookkeeping choice. The
next page makes that choice explicit: gauge freedom is a redundancy in the
description, not a new mode.

## References

- O. Heaviside, *Electrical Papers*, vol. 1 (Macmillan, London, 1892).
  [Internet Archive](https://archive.org/details/electricalpapers01heavuoft).
  Link-only; US public domain.
- O. Heaviside, *Electromagnetic Theory*, vol. 1 (The Electrician Publishing
  Co., London, 1893).
  [Internet Archive](https://archive.org/details/electromagnetict01heavuoft).
  Link-only; US public domain.
- H. Hertz, *Electric Waves*, trans. D. E. Jones (Macmillan, London, 1893).
  [Internet Archive](https://archive.org/details/electricwavesbe00hertgoog).
  Link-only; US public domain.
- J. C. Maxwell, "A Dynamical Theory of the Electromagnetic Field,"
  *Philosophical Transactions of the Royal Society of London* 155 (1865),
  459–512. [doi:10.1098/rstl.1865.0008](https://doi.org/10.1098/rstl.1865.0008).
- [Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md)
  · [Potentials and gauge](03-potentials-and-gauge.md)
  · [The Tesla thread](06-the-tesla-thread.md)
  · [The scalar-potential lineage](07-tesla-stargate-scalar-lineage.md)
