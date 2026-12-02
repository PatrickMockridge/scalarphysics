# Tests: what would actually decide this

A claim becomes scientific when it names the observation that would count
against it. The protocols below are design sketches: apparatus, controls,
decision rules, and the sensitivity needed to be interesting. None is a
completed experiment.

| Protocol | Claim | Target signature | Decision rule |
|---|---|---|---|
| [Longitudinal-mode null test](longitudinal-mode-null-test.md) | `longitudinal-vacuum` | A cavity or beam response implying \(m_\gamma\) above the bound | Exclude or set a limit; a claimed detection needs an independent replication |
| [Two-coil efficiency](tesla-coil-efficiency.md) | `tesla-non-hertzian` | Efficiency or shielding dependence not fit by the coupled-resonator model | Conventional fit within uncertainty is a null |
| [Schumann observation](schumann-observation.md) | `tesla-non-hertzian` | ELF cavity peaks and their mode spacing | Compare with the ideal cavity; lightning and site noise are controls |
| [Blinded RV replication](blinded-rv-protocol.md) | `stargate-rv`, `stargate-scalar-thought` | Above-chance hit rate under blinding, with a field correlate | Pre-registered scoring; leakage and analysis flexibility are the null |
| [Kozyrev torsion-balance null](kozyrev-torsion-balance.md) | `kozyrev-causal-mechanics` | Rotation-dependent weight change near \(10^{-5}\) | Nulls at or below \(10^{-6}\) exclude the claimed strength |

## Why most of these are null tests

The interesting claims are not "does the apparatus work?" They are "is there a
channel that ordinary physics cannot fit?" That makes the experiments exclusion
measurements: a null result sets a limit, and a positive result is only the
beginning.

The longitudinal-mode and Kozyrev protocols are explicit null tests because the
existing bounds are already below the claimed effect. The Tesla and Schumann
protocols test whether a conventional model can account for the data before
invoking a new channel.

## What a detection would require

A single positive run is not enough. A detection needs a pre-registered
analysis, a calibration that rules out the obvious systematics, an effect that
survives a change of apparatus, and an independent replication. The claim
dossiers state the upgrade condition for each case; see
[How claims are judged](../claims/how-we-grade.md).

## What this unlocks

The protocols say what would move a claim. The next pages show what is already
machine-checked and what is only a model: [the formal layer](../formal/index.md)
and [the interactive lab](../lab/index.md). The conditions no protocol yet meets
are collected in [the open questions](../open-questions.md).

The protocols are linked from the relevant case pages:
[Tesla](../tesla/index.md), [Kozyrev](../kozyrev/index.md), and
[the claim dossiers](../claims/taxonomy.md).
