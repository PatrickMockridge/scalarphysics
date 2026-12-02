# Maxwell to scalar physics: a derivation-first route

**Claims covered:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum),
[`light-scalar-field`](../claims/taxonomy.md#light-scalar-field),
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian),
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought)

**Evidence tier:** T0 for the historical sources; T1 for the derivations and
constraints.

**Status:** established mathematics and constraints; no new physical scalar or
longitudinal mode is claimed.

## How to read this section

This is the mathematical spine behind the case studies. It starts with what
Maxwell actually published, moves through the Heaviside–Hertz formulation, the
potentials and gauge freedom, Whittaker's two scalars, and the Proca mass, and
ends at the Tesla and Stargate claims.

| Page | What it establishes |
|---|---|
| [1. Maxwell's 1865 equations and the 1873 Treatise](01-maxwell-1865-to-treatise.md) | What Maxwell wrote; why the four-equation form is later |
| [2. Heaviside, Hertz, and the four equations](02-heaviside-hertz-four-equations.md) | The modern equations; wave equation; transversality |
| [3. Potentials and gauge](03-potentials-and-gauge.md) | Gauge freedom; scalar potential is not a scalar wave; two modes |
| [4. Whittaker's two scalars](04-whittaker-two-scalars.md) | Exact \(F,G\) TE/TM representation; no third mode |
| [5. Longitudinal modes and Proca mass](05-longitudinal-proca-bounds.md) | The only vacuum route to a longitudinal mode; bounds; claims |

Each derivation also has a browser toy model in the [interactive lab](../lab/index.md);
the lab introduces no new claims and is not a measurement.

The [QLF physics crosswalk](../analysis/qlf/index.md) records what the pinned
Quantum Logical Framework's formal results do and do not supply for these
claims. It is structural context only; it does not change any status or tier.

## Notation and conventions

- SI units throughout; page 4 notes the \(c=1\) simplification where
  \(\omega=k\) makes the two Hertz-sector norms equal.
- Time-harmonic fields use \(e^{-i\omega t}\), so
  \(\partial_t\to-i\omega\) and \(\partial_t^2\to-\omega^2\).
- \(\Box=\nabla^2-\frac{1}{c^2}\partial_t^2\); in \(c=1\),
  \(\Box=\nabla^2-\partial_t^2\).
- \(k=|\mathbf k|=\omega/c\); \(k_T\) is the component perpendicular to the
  chosen Hertz axis; \(k_z=\mathbf k\cdot\hat{\mathbf z}\).

## The arc in one page

1. **Maxwell 1865.** Twenty equations in twenty variables, the displacement
   current, and the electromagnetic theory of light. The presentation is
   component-based and aether-based; the quaternion formulation is the 1873
   *Treatise*.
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

## Four meanings of "scalar"

| Usage | What it is | Independent mode? |
|---|---|---|
| Scalar potential \(\phi\) | Time component of \(A^\mu\); gauge dependent | No |
| Whittaker's \(F,G\) | Hertz scalars generating the transverse field | No; a representation |
| Proca longitudinal mode | Third polarization of a massive vector | Yes, if \(m_\gamma\neq0\) |
| Light scalar field | Separate spin-0 field with its own coupling | Yes, as a different field |

Popular "scalar wave" claims often slide between these four. The repository
keeps them separate. See the
[claim taxonomy](../claims/taxonomy.md) for the status of each claim.

## Source versus assessment

| The source says | The editor assesses |
|---|---|
| Maxwell's 1865 paper has twenty equations in twenty variables. | T0; the four-equation form is a later Heaviside–Hertz reformulation. |
| The 1873 Treatise uses quaternions and an aether. | T0; the modern field theory keeps the field content, not the aether ontology. |
| Whittaker represents the field with two scalar potentials. | T1; an exact representation of two transverse polarizations. |
| A Proca mass gives a longitudinal mode. | T1; constrained by \(m_\gamma<10^{-18}\) eV/\(c^2\). |
| Tesla or Stargate documents describe scalar transmission. | T4/T6 documentary claims; the physics is not demonstrated. |

## What this section does not claim

- No scalar-wave detection.
- No claim that Maxwell wrote the modern four equations.
- No claim that Whittaker's scalars are a new radiation mode.
- No claim that Tesla's or Stargate's hardware worked as claimed.
- No new claim ID; the section maps existing claims to the derivation.

## Claims covered

<!-- BEGIN GENERATED: maxwell.index.table -->
| Claim | Status | Where |
|---|---|---|
| [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition) | `established` mathematics | Pages 1–4 |
| [`light-scalar-field`](../claims/taxonomy.md#light-scalar-field) | No detection; tightly constrained | Page 5 |
| [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum) | No evidence; \(m_\gamma<10^{-18}\) eV/\(c^2\) | Pages 2–5 |
| [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) | Engineering core `supported`; scalar interpretation `unsupported` | Page 5 |
| [`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought) | `unsubstantiated` as physics; partially documented as a candidate mechanism | Page 5 |
<!-- END GENERATED: maxwell.index.table -->

## References

- [Annotated bibliography](../bibliography/bibliography.md)
- [Evidence tiers](../methodology/evidence-tiers.md) ·
  [Editorial stance](../methodology/editorial-stance.md)
- [Whittaker's two potentials](../essays/0001-whittaker-two-potentials.md) ·
  [Tesla wireless power](../essays/0002-tesla-wireless-power.md) ·
  [Stargate scalar thought](../essays/0003-stargate-scalar-thought.md) ·
  [Evidence map](../essays/0004-evidence-map.md)
