# Foundations: Maxwell's equations and the applications we chose

**Claims covered:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum),
[`light-scalar-field`](../claims/taxonomy.md#light-scalar-field),
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian),
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought)

**Evidence tier:** T0 for the historical sources; T1 for the derivations and
constraints.

**Status:** established mathematics and constraints. No new physical scalar or
longitudinal mode is claimed. The historical thread adds no claim.

## Two questions, often confused

The scalar-wave argument runs together two different questions.

The first is physical: do Maxwell's equations permit a third, propagating,
longitudinal mode in vacuum? The answer is no for a massless field, and the
Proca route that would add one is excluded by the photon-mass bound. Pages 1–5
establish that result.

The second is interpretive and historical: are the equations applied today in a
narrower way than they could be? The answer is yes. The vacuum plane-wave
problem is one application among several. Quasi-static circuits, near-field
coupling, cavity modes, and medium modes are the same equations under different
choices. [Page 0](00-maxwell-as-a-framework.md) separates those choices,
[page 6](06-the-tesla-thread.md) follows the one Tesla pursued and the two
interruptions that stopped it, and
[page 7](07-tesla-stargate-scalar-lineage.md) traces how later scalar-wave and
Stargate literature took up Tesla's vocabulary.

Keeping the questions apart is the point of this section. The first has a sharp
mathematical answer. The second is a question about engineering and history, and
it does not reopen the first.

## How to read this section

This is the mathematical and historical foundation behind the case studies. It
starts with what Maxwell actually published, moves through the Heaviside–Hertz
formulation, the potentials and gauge freedom, Whittaker's two scalars, and the
Proca mass, then widens to the application choices, the Tesla thread, and the
scalar-potential lineage.

| Page | What it establishes |
|---|---|
| [The equations are a framework](00-maxwell-as-a-framework.md) | The equations constrain; the application chooses; the freedom is real but does not add a vacuum mode |
| [1. Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md) | What Maxwell wrote; the mechanical model was disposable; why the four-equation form is later |
| [2. Heaviside, Hertz, and the four equations](02-heaviside-hertz-four-equations.md) | The modern equations; what Heaviside compressed; wave equation; transversality; the fork into other applications |
| [3. Potentials and gauge](03-potentials-and-gauge.md) | Gauge freedom; scalar potential is not a scalar wave; two modes |
| [4. Whittaker's two scalars](04-whittaker-two-scalars.md) | Exact \(F,G\) TE/TM representation; no third mode |
| [5. Longitudinal modes and Proca mass](05-longitudinal-proca-bounds.md) | The only vacuum route to a longitudinal mode; bounds; claims |
| [6. The Tesla thread](06-the-tesla-thread.md) | The alternative application, the 1895 fire, the 1904 funding collapse, and what was actually lost |
| [7. Tesla, Stargate, and the scalar-potential lineage](07-tesla-stargate-scalar-lineage.md) | The attribution chain, the measured Stargate counts, and the Heaviside gap |

Each derivation also has a browser toy model in the [interactive lab](../lab/index.md);
the lab introduces no new claims and is not a measurement.

The QLF crosswalk is machine-readable in
[`claims/qlf-crosswalk.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/qlf-crosswalk.yml).
It records what the pinned Quantum Logical Framework's formal results do and do
not supply for these claims. It is structural context only; it does not change
any status or tier.

## Notation and conventions

- SI units throughout; page 4 notes the \(c=1\) simplification where
  \(\omega=k\) makes the two Hertz-sector norms equal.
- Time-harmonic fields use \(e^{-i\omega t}\), so
  \(\partial_t\to-i\omega\) and \(\partial_t^2\to-\omega^2\).
- \(\Box=\nabla^2-\frac{1}{c^2}\partial_t^2\); in \(c=1\),
  \(\Box=\nabla^2-\partial_t^2\).
- \(k=\lvert\mathbf k\rvert=\omega/c\); \(k_T\) is the component perpendicular
  to the chosen Hertz axis; \(k_z=\mathbf k\cdot\hat{\mathbf z}\).

## The arc in one page

1. **Maxwell 1865.** Twenty equations in twenty variables, the displacement
   current, and the electromagnetic theory of light. The presentation is
   component-based and aether-based; the quaternion formulation is the 1873
   *Treatise*. The mechanical medium was a model; the equations survived it.
2. **Heaviside and Hertz.** The four vector equations now called "Maxwell's
   equations," the wave equation, and the transverse character of vacuum
   radiation.
3. **Potentials and gauge.** \(\mathbf B=\nabla\times\mathbf A\) and
   \(\mathbf E=-\nabla\phi-\partial_t\mathbf A\). Gauge transformations change
   the potentials, not the fields; the scalar potential is not an independent
   wave.
4. **Whittaker's scalars.** Two Hertz scalars \(F,G\) encode the two transverse
   polarizations exactly. The representation is a decomposition, not a third
   mode.
5. **Proca and the claims.** A mass term adds a longitudinal polarization, but
   the photon-mass bound excludes a 100 MHz vacuum mode by about eleven orders
   of magnitude. Tesla's near-field engineering and the Stargate documents are
   separate claims that need their own evidence.
6. **The framework and the application.** The equations do not choose the
   problem. Vacuum radiation is one regime; quasi-static circuits, near fields,
   and cavity modes are others. The freedom is in the application, not in the
   particle content.
7. **The Tesla thread.** Tesla worked in the quasi-static and near-field
   regimes. The 1895 fire destroyed the records of the early work; the 1904
   funding collapse stopped Wardenclyffe. The programme was interrupted, but the
   strong non-Hertzian reading is still excluded.
8. **The lineage.** Heaviside made the potentials auxiliary; later authors read
   that as suppression and turned Tesla's earth-current vocabulary into a
   scalar-wave ancestry. The Stargate plans list vector/scalar potentials as a
   candidate mechanism but do not cite Tesla; Bearden and a summary memo supply
   the bridge. The attribution is real; the mechanism is not.

## Four meanings of "scalar"

Popular "scalar wave" claims often slide between four different objects: a
gauge-dependent scalar potential, Whittaker's two Hertz scalars, the
longitudinal polarization of a massive vector, and a separate light scalar
field. Only the last two are additional degrees of freedom. The canonical table
is in [the glossary](../study/glossary.md#four-meanings-of-scalar); the
[claim taxonomy](../claims/taxonomy.md) records the status of each claim.

## Source versus assessment

| The source says | The editor assesses |
|---|---|
| Maxwell's 1865 paper has twenty equations in twenty variables. | T0; the four-equation form is a later Heaviside–Hertz reformulation. |
| The 1873 Treatise uses quaternions and an aether. | T0; the modern field theory keeps the field content, not the aether ontology. |
| Whittaker represents the field with two scalar potentials. | T1; an exact representation of two transverse polarizations. |
| A Proca mass gives a longitudinal mode. | T1; constrained by \(m_\gamma<10^{-18}\) eV/\(c^2\). |
| Tesla's 1893 lecture proposes an Earth-resonance experiment. | T0; a proposal, not a measurement. |
| Tesla or Stargate documents describe scalar transmission. | T4/T6 documentary claims; the physics is not demonstrated. |
| Later scalar-wave literature treats the auxiliary potential as a suppressed field. | A misreading of the Heaviside–Hertz representation; page 7 measures the attribution. |

## What this section does not claim

- No scalar-wave detection.
- No claim that Maxwell wrote the modern four equations.
- No claim that Whittaker's scalars are a new radiation mode.
- No claim that Tesla's or Stargate's hardware worked as claimed.
- No claim that Tesla wrote a scalar field theory or that Stargate validated
  one.
- No claim that the 1895 fire or the 1904 funding collapse suppressed a working
  technology.
- No new claim ID; the section maps existing claims to the derivation and adds
  historical context.

## Claims covered

<!-- BEGIN GENERATED: maxwell.index.table -->
| Claim | Status | Where |
|---|---|---|
| [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition) | `established` mathematics | Pages 1–4, 7 |
| [`light-scalar-field`](../claims/taxonomy.md#light-scalar-field) | No detection; tightly constrained | Page 5 |
| [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum) | No evidence; \(m_\gamma<10^{-18}\) eV/\(c^2\) | Pages 2–5, 7 |
| [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) | Engineering core `supported`; scalar interpretation `unsupported` | Pages 5–7 |
| [`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought) | `unsubstantiated` as physics; partially documented as a candidate mechanism | Pages 5, 7 |
<!-- END GENERATED: maxwell.index.table -->

## References

- [Annotated bibliography](../bibliography/bibliography.md)
- [The convergence: four traditions, one claimed field](../convergence.md)
- [The scalar-potential lineage](07-tesla-stargate-scalar-lineage.md)
- [How claims are judged](../claims/how-we-grade.md) ·
  [Ten claims](../claims/index.md)
- [Whittaker's two potentials](../essays/0001-whittaker-two-potentials.md) ·
  [Tesla wireless power](../essays/0002-tesla-wireless-power.md) ·
  [Stargate scalar thought](../essays/0003-stargate-scalar-thought.md) ·
  [Evidence map](../essays/0004-evidence-map.md)
