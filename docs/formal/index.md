# Formal proofs: what is machine-checked

The host Lean 4 package records what a stated model implies. It does not prove
that the model is nature, and no formal result changes a claim's empirical
status.

The useful distinction is between three kinds of statement:

- a **model theorem** says what a stated model implies;
- a **no-go theorem** says that a stated model cannot have a claimed property;
- an **empirical claim** is not proved by either.

Every entry is tagged with its model, assumptions, grade, and exact Lean axiom
footprint. The grades are `F`, `F-CANDIDATE`, `READING`, `N`, and `NONE`; the
compact table is in [Start here](../start-here.md), and the audit rules are
repository-only:
[proof grading](https://github.com/PatrickMockridge/scalarphysics/blob/main/docs/formal/grading.md).
The canonical registry is
[`claims/proof-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/proof-registry.yml);
the generated table and audit rules stay in the repository and are not part of
the public reading path.

## What is proved

- **Electromagnetism:** gauge invariance at the mode level, removal of the
  longitudinal potential as pure gauge, Whittaker/TE-TM reconstruction, the
  two-polarization count, and the Proca mass/no-mass dichotomy. See
  [Electromagnetism](electromagnetism.md).
- **Cavity response:** the exact-to-lumped Helmholtz condition, the massive
  shift, the passive reflection bound, the KMS detailed-balance ratio, and the
  pole-type classification. These are the components of the
  `helmholtz-scalar-cavity` claim. See
  [the cavity-response study](../study/helmholtz-response.md).
- **Scalar hypotheses:** derivative-coupling no-force, the massless longitudinal
  no-go, the passive no-work lemma, and the link-budget bound. See
  [Scalar hypotheses](scalar-hypotheses.md).
- **Evidence algebra:** finite Bayes odds, the constant-likelihood corollary,
  and the zero-coupling channel. These are `F-CANDIDATE` audit-model results,
  not evidence for a scalar-thought channel. See
  [Scalar hypotheses](scalar-hypotheses.md).
- **Kozyrev reconstruction:** the force pair, the pseudo-scalar parity behaviour,
  the arithmetic ratios, the finite-speed delay, and the internal no-gos. See
  [Kozyrev reconstruction](kozyrev.md).

## Mathematical explorations outside the claim registry

The ADM clock-field identities, the four-record sector map, the Kozyrev
telescope no-gos, the Stargate channel bounds, and the Haramein/horizon chain
are mathematical results outside the claim registry. They are registered in
[`claims/exploration-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/exploration-registry.yml),
which has no claim IDs and no status effects. The Helmholtz exact-to-lumped
limit, the massive shift, the passive bound, the KMS ratio, and the pole
classification are no longer exploration entries: they are components of the
[`helmholtz-scalar-cavity`](../claims/taxonomy.md#helmholtz-scalar-cavity)
claim. The results are presented in
[the convergence](../convergence.md) and
[time, proper time, and the scalar sectors](../study/time-and-scalar-sectors.md).

## What is not

Kautz's literal "thoughts are scalar waves" has no field equation, coupling, or
encoding; it remains `NONE` / interpretive. The cleaned channel is a separate
reconstruction with four `F-CANDIDATE` audit theorems, not evidence that the
channel exists. The remote-viewing claims are statistical, not a physical
mechanism. The interpretive material is recorded as not formalizable rather
than dressed up as a theorem. [Limits](limits.md) lists the residue.

The Lean package is `lean/` with toolchain `leanprover/lean4:v4.34.0-rc1` and
the Mathlib revision pinned in `lean/lake-manifest.json`. QLF is not imported or
built. A host grade is not a QLF grade; the two are reported separately.

The pinned Quantum Logical Framework (QLF) is a separate Lean project used as a
T3 structural-elucidation source, not as empirical evidence. Its physical
bridges are open, and it has no Tesla, Kozyrev, or Stargate content. What it does
and does not supply is recorded in [the QLF gap map](https://github.com/PatrickMockridge/scalarphysics/blob/main/docs/analysis/qlf/universal-gaps.md)
and summarized in [the open questions](../open-questions.md).

## What this unlocks

The formal layer establishes what the stated models imply; the empirical
questions remain. The [interactive lab](../lab/index.md) makes the same models
manipulable, and [the open questions](../open-questions.md) list what no formal
result closes.
