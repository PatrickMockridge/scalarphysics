# Maxwell's 1865 equations and the 1873 Treatise

**Claims covered:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition)

**Evidence tier:** T0 for the 1865 and 1873 sources; T1 for the mathematical
equivalence of the modern limit.

**Status:** historical source analysis; no new physical mode is claimed.

## What this page establishes

The phrase "Maxwell's equations" usually means the four vector equations
taught today. Maxwell did not write them in that form. The 1865 paper presents
twenty equations in twenty variable quantities, largely in components; the
quaternion presentation belongs to the 1873 *Treatise*; the four-equation form
is a later reformulation by Heaviside and Hertz.

This is not a pedantic correction. Claims about "Maxwell's scalar waves" often
trade on the authority of the historical Maxwell while assuming the modern
four-equation theory. The two are related, but they are not the same statement,
and the historical aether is not a scalar field.

## 1. What Maxwell published in 1865

Maxwell's "A Dynamical Theory of the Electromagnetic Field" was read to the
Royal Society on 8 December 1864 and published in the *Philosophical
Transactions* in 1865 (volume 155, pages 459–512). The paper's own tally is
twenty equations in twenty variable quantities.

Its content includes the pieces now associated with the modern theory:

- the electric displacement and the displacement current;
- the electromagnetic momentum (a vector potential in later language);
- the electromotive force, including the motional term;
- the constitutive relations for dielectric and conducting media;
- the prediction that disturbances propagate with speed

    \[
    v=\frac{1}{\sqrt{\epsilon\mu}},
    \]

    whose vacuum value matches the measured speed of light.

The modern translation of the content is familiar:

\[
\nabla\cdot\mathbf D=\rho,\qquad
\nabla\cdot\mathbf B=0,
\]

\[
\nabla\times\mathbf E=-\partial_t\mathbf B,\qquad
\nabla\times\mathbf H=\mathbf J+\partial_t\mathbf D,
\]

with \(\mathbf D=\epsilon\mathbf E\), \(\mathbf B=\mu\mathbf H\), and
\(\mathbf J=\sigma\mathbf E\) in a simple medium. This is a translation of the
physics into modern notation, not a claim that Maxwell wrote these four lines.

The 1865 paper is still aether-based. The field is a state of a material
medium, not a fundamental object in the modern sense. The equations survive;
the ontology does not.

### The model is disposable

Maxwell did not begin with the four equations. In the early 1860s he built a
mechanical picture of a medium, complete with vortices and idle wheels, and used
it to organize the mathematics; the 1865 paper retains the medium. The paper is
explicit about the interpretation:

> The theory I propose may therefore be called a theory of the Electromagnetic
> Field, because it has to do with the space in the neighbourhood of the
> electric or magnetic bodies, and it may be called a Dynamical Theory, because
> it assumes that in that space there is matter in motion, by which the observed
> electromagnetic phenomena are produced.

The vortices are gone from modern electrodynamics. The equations are not. That
is the framework/application distinction in historical form: a model can be
wrong, or merely provisional, while the constraints it helped to write down
remain correct. The same is true of an application. A plane-wave problem, a
circuit problem, and a cavity problem can all be exact applications of the same
equations without any of them being the whole theory.

## 2. The 1873 Treatise

The *Treatise on Electricity and Magnetism* (Clarendon Press, Oxford, 1873)
consolidates the theory in two volumes. It uses quaternion calculus and retains
the aether-era picture. Maxwell died in 1879; W. D. Niven edited the second and
third editions, and the 1881 third edition is the public-domain scan linked in
the catalog.

The edition matters for citations: the linked scan is the 1881 third edition,
volume 1, not the 1873 first edition. Page numbers differ. The catalog records
the edition explicitly so a quotation can be checked against the right page
image.

The Treatise is the right source for the quaternion formulation and for
Maxwell's own presentation of the theory. It is not the right source for the
claim that Maxwell wrote the four vector equations in their modern form.

## 3. What "Maxwell's equations" means

The four-equation form is the work of Oliver Heaviside and Heinrich Hertz in
the 1880s, building on the vector notation of Gibbs and Wilson. Heaviside's
"Electromagnetic Induction and Its Propagation" (1885), reprinted in
*Electrical Papers* (1892), develops the duplex method and treats potentials as
auxiliary quantities. Hertz's 1884 memoir, translated in *Electric Waves*
(1893) as Chapter XIII, "On the Fundamental Equations of Electromagnetics for
Bodies at Rest," presents the field equations in vector form.

This was a reformulation, not a new force. The physical content is equivalent
in the appropriate limit; the notation and the ontology are different.

## What the equations still need

The four equations are not a complete physical problem. They become one only
after the constitutive relations are supplied, the sources are specified, the
boundaries are set, and a gauge is chosen. Maxwell's medium supplied the
constitutive relations in 1865; a modern calculation supplies them explicitly.
The equations do not tell you whether you are describing a vacuum, a conductor,
a plasma, or the Earth-ionosphere cavity. That is the point developed on
[the application-choices page](00-maxwell-as-a-framework.md).

This is also why the historical slogan "Maxwell's equations allow scalar waves"
and the modern slogan "Maxwell's equations forbid scalar waves" can both sound
true. They are answers to different questions. The first is about the space of
applications; the second is about the vacuum degrees of freedom of a massless
field. Neither slogan is a substitute for saying which problem is being solved.

## 4. Source versus assessment

| The source says | The editor assesses |
|---|---|
| The 1865 paper has twenty equations in twenty variable quantities. | T0: this is what Maxwell published. |
| The Treatise presents the theory with quaternions and an aether. | T0: the historical presentation is aether-based. |
| The modern four equations are "Maxwell's equations." | A later Heaviside–Hertz reformulation; equivalent in the modern limit. |
| The vacuum wave speed is \(1/\sqrt{\epsilon\mu}\), close to the speed of light. | T1: a central result, later confirmed by Hertz's experiments. |
| The aether is a medium that supports the field. | Not retained in modern vacuum electrodynamics; the field is fundamental. |

## 5. Why this matters for scalar claims

The 1865 system contains potentials and a medium. It does not contain an
independent scalar radiation mode. A scalar potential is a mathematical
function whose derivatives give the field; it is not a separate propagating
degree of freedom. An aether is a medium, not a scalar field. The modern
four-equation theory makes the transverse character of vacuum radiation
explicit: a massless spin-1 field has two helicity states, not three.

A claim that "Maxwell's aether supports scalar waves" therefore has to do two
things at once: specify a medium or a mass term that supplies a longitudinal
mode, and show that the mode survives the transition to modern field theory.
The historical authority of the 1865 paper does not do that work.

## 6. Assessment

| Question | Assessment |
|---|---|
| Did Maxwell write the four vector equations taught today? | No; the four-equation form is Heaviside–Hertz. |
| Is the modern theory equivalent to Maxwell's in a limit? | Yes, for the field content; the aether ontology is not retained. |
| Does the 1865 system contain a scalar radiation mode? | No; it contains potentials and a medium, not an independent scalar mode. |
| Did Maxwell identify light with electromagnetic waves? | Yes; the prediction was confirmed by Hertz. |

**Upgrade condition:** this page makes no new claim. A detected longitudinal
vacuum mode would upgrade
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), not the
historical record.

## References

- J. C. Maxwell, "A Dynamical Theory of the Electromagnetic Field,"
  *Philosophical Transactions of the Royal Society of London* 155 (1865),
  459–512. [doi:10.1098/rstl.1865.0008](https://doi.org/10.1098/rstl.1865.0008).
  Link-only; US public domain.
- J. C. Maxwell, *A Treatise on Electricity and Magnetism* (Clarendon Press,
  Oxford, 1873).
  [Internet Archive scan of the 1881 third edition, vol. 1](https://archive.org/details/electricityndmag01maxwrich).
  Link-only; US public domain. The scan is not the 1873 first edition.
- O. Heaviside, *Electrical Papers*, vol. 1 (Macmillan, London, 1892).
  [Internet Archive](https://archive.org/details/electricalpapers01heavuoft).
  Link-only; US public domain.
- H. Hertz, *Electric Waves*, trans. D. E. Jones (Macmillan, London, 1893).
  [Internet Archive](https://archive.org/details/electricwavesbe00hertgoog).
  Link-only; US public domain.
- [Maxwell to scalar physics: overview](index.md) ·
  [Heaviside, Hertz, and the four equations](02-heaviside-hertz-four-equations.md)
