# Part I: the premise — what the equations permit

The scalar-wave argument runs together two different questions. This part
separates them and settles the mathematical one. It starts with what Maxwell
actually published, moves through the Heaviside–Hertz formulation, the
potentials and gauge freedom, Whittaker's two scalars, and the Proca mass.

## Two questions, often confused

The first question is physical: do Maxwell's equations permit a third,
propagating, longitudinal mode in vacuum? The answer is no for a massless
field, and the Proca route that would add one is excluded by the photon-mass
bound.

The second question is interpretive and historical: are the equations applied
today in a narrower way than they could be? The answer is yes. The vacuum
plane-wave problem is one application among several. Quasi-static circuits,
near-field coupling, cavity modes, and medium modes are the same equations under
different choices.

Keeping the questions apart is the point of this part. The first has a sharp
mathematical answer. The second is a question about engineering and history, and
it does not reopen the first.

## The five pages

| Page | What it establishes |
|---|---|
| [The equations are a framework](00-maxwell-as-a-framework.md) | The equations constrain; the application chooses; the freedom does not add a vacuum mode |
| [1. Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md) | What Maxwell wrote; the mechanical model was disposable; the four-equation form is later |
| [2. Heaviside, Hertz, and the four equations](02-heaviside-hertz-four-equations.md) | The modern equations; wave equation; transversality; the fork into other applications |
| [3. Potentials and gauge](03-potentials-and-gauge.md) | Gauge freedom; the scalar potential is not a scalar wave; two modes |
| [4. Whittaker's two scalars](04-whittaker-two-scalars.md) | Exact \(F,G\) TE/TM representation; no third mode |
| [5. Longitudinal modes and the Proca bound](05-longitudinal-proca-bounds.md) | The only vacuum route to a longitudinal mode; bounds; claims |

The claim assessment for this part is
[the Whittaker essay](../essays/0001-whittaker-two-potentials.md). The Tesla
thread and the scalar-potential lineage have moved to
[Part II](../maxwell/06-the-tesla-thread.md), where the historical claims
belong.

Each derivation also has a browser toy model in the
[interactive lab](../lab/index.md); the lab introduces no new claims and is not
a measurement.

## Notation and conventions

- SI units throughout; page 4 notes the \(c=1\) simplification where
  \(\omega=k\) makes the two Hertz-sector norms equal.
- Time-harmonic fields use \(e^{-i\omega t}\), so
  \(\partial_t\to-i\omega\) and \(\partial_t^2\to-\omega^2\).
- \(\Box=\nabla^2-\frac{1}{c^2}\partial_t^2\); in \(c=1\),
  \(\Box=\nabla^2-\partial_t^2\).
- \(k=\lvert\mathbf k\rvert=\omega/c\); \(k_T\) is the component perpendicular
  to the chosen Hertz axis; \(k_z=\mathbf k\cdot\hat{\mathbf z}\).

## The arc in one paragraph

Maxwell's 1865 theory is a twenty-equation system inside a mechanical model.
Heaviside and Hertz compress it into the four vector equations and make the
field primary; the potentials become auxiliary. Gauge freedom shows that the
potentials are a non-unique representation, and Whittaker's two scalars are a
second exact representation of the same two transverse polarizations. A Proca
mass is the only clean route to a third vacuum polarization, and the
photon-mass bound excludes the frequency range the scalar claims need.

## Four meanings of "scalar"

Popular "scalar wave" claims slide between a gauge-dependent scalar potential,
Whittaker's two Hertz scalars, the longitudinal polarization of a massive
vector, and a separate light scalar field. Only the last two are additional
degrees of freedom. The canonical table is in
[the glossary](../study/glossary.md#four-meanings-of-scalar); the
[claim taxonomy](../claims/taxonomy.md) records the status of each claim.

The QLF crosswalk is machine-readable in
[`claims/qlf-crosswalk.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/qlf-crosswalk.yml).
It records what the pinned Quantum Logical Framework's formal results do and do
not supply for these claims. It is structural context only; it does not change
any status or tier.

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

The "Where" column keeps the original Foundations numbering; pages 6–7 now
appear in [Part II](06-the-tesla-thread.md).

## What this part does not establish

It does not detect a scalar wave, and it does not show that a new spin-0 field is
absent. It establishes what a massless vacuum theory permits, and what the
photon-mass bound excludes. A new scalar field with its own coupling is a
different model, constrained separately.

## What this unlocks

The premise is now fixed: the equations are a framework, the transverse vacuum
modes are two, and a third vacuum polarization needs a mass the bound excludes.
Part II turns to the historical claims that crossed that boundary, beginning
with [the Tesla thread](06-the-tesla-thread.md).

## References

- [Annotated bibliography](../bibliography/bibliography.md)
- [The Whittaker claim, assessed](../essays/0001-whittaker-two-potentials.md)
- [How claims are judged](../claims/how-we-grade.md) ·
  [Ten claims](../claims/index.md)
