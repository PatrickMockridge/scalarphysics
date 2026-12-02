# Formal proofs: what is machine-checked

The host Lean 4 package records what a stated model implies. It does not prove
that the model is nature, and no formal result changes a claim's empirical
status.

The useful distinction is between three kinds of statement:

- a **model theorem** says what a stated model implies;
- a **no-go theorem** says that a stated model cannot have a claimed property;
- an **empirical claim** is not proved by either.

Every entry is tagged with its model, assumptions, grade, and exact Lean axiom
footprint. The canonical registry is
[`claims/proof-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/proof-registry.yml);
the generated table and the audit rules stay in the repository but are not part
of the public reading path.

## What is proved

- **Electromagnetism:** gauge invariance at the mode level, removal of the
  longitudinal potential as pure gauge, Whittaker/TE-TM reconstruction, the
  two-polarization count, and the Proca mass/no-mass dichotomy. See
  [Electromagnetism](electromagnetism.md).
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
