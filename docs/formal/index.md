# Formal proofs: what is machine-checked

This section records the host Lean 4 proof layer. It is deliberately separate
from the QLF crosswalk: QLF is a pinned donor with its own audit, while these
theorems are proved in this repository against the same Lean/Mathlib pin.

The central distinction is:

- a **model theorem** says what a stated model implies;
- a **no-go theorem** says that a stated model cannot have a claimed property;
- an **empirical claim** is not proved by either.

No formal result changes a claim's status or tier. The proof registry records
the model, assumptions, grade, and exact Lean axiom footprint for every entry.

## Pages

- [Grading](grading.md): what `F`, `F-CANDIDATE`, `READING`, `N`, and `NONE`
  mean, and how the audit works.
- [Proof registry](proof-registry.md): the generated entry table.
- [Electromagnetism](electromagnetism.md): gauge, Whittaker/TE-TM, Proca, and
  the two-mode count.
- [Scalar hypotheses](scalar-hypotheses.md): derivative coupling, longitudinal
  no-go, and the remaining scalar claims.
- [Kozyrev reconstruction](kozyrev.md): the C10 model, force law, and no-gos.
- [Limits](limits.md): what is not formalizable and why.

## Scope

The Lean package is `lean/` with toolchain `leanprover/lean4:v4.34.0-rc1` and
the Mathlib revision pinned in `lean/lake-manifest.json`. QLF is not imported
or built. The package's root module is `ScalarPhysics`; `lean/Audit.lean`
contains one `#print axioms` line per registry theorem.

The host proof grade is not a QLF grade. A QLF `F` requires QLF's own audit;
a host `F` requires the host audit. The two are reported in separate columns.
