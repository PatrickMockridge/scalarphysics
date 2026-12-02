# How claims are judged

The claim dossiers use two independent labels: a tier for the *source* and a
status for the *claim* after assessment. The labels are bookkeeping, not the
argument. The argument is in the dossier and in the test it implies.

The compact version is in [Start here](../start-here.md). This page is the
canonical rubric.

## Evidence tiers

| Tier | Meaning | Example |
|---|---|---|
| **T0** | Primary artifact. Establishes what the source says, not whether it is true. | A patent, a CIA record, a research plan. |
| **T1** | Established or replicated physics. | Maxwell's equations; the photon-mass bound. |
| **T2** | Peer-reviewed single result. | A specific experiment with a reported effect. |
| **T3** | Preprint or conference result. | An unreplicated analysis. |
| **T4** | Government or gray literature. | A program report or declassified memo. |
| **T5** | Secondary or advocacy source. | A book or article about the documents. |
| **T6** | Anecdote or unsourced claim. | A claim in an uploader description with no citation. |

A source can be T0 and still be wrong about physics. A T0 patent establishes
what Tesla claimed, not that every claim worked as described.

## Status vocabulary

| Status | Meaning |
|---|---|
| `established` | Replicated and accepted within the relevant field. |
| `supported` | Evidence favors it, with recognized caveats. |
| `contested` | Serious evidence on both sides; not settled. |
| `unsupported` | The available evidence does not support it, but it is not ruled out. |
| `unsubstantiated` | Asserted without adequate evidence; often no formalization. |
| `no reliable evidence` | The claim has been tested and the evidence is absent or failed. |

Use the weakest status that is honest. "Not yet observed" is not the same as
"ruled out"; the dossier records which one applies.

## Source versus assessment

The dossiers keep two columns separate: what a document says, and what the
editor assesses. A research plan that lists vector and scalar potentials as a
candidate mechanism is evidence that the idea was considered, not evidence that
the mechanism exists. An uploader description is not a document finding.

## Formal grades

Formal results carry a separate grade: `F`, `F-CANDIDATE`, `READING`, `N`, or
`NONE`. The grades describe the proof and the model, not the truth of the
physical hypothesis. The audit rules are repository-only:
[proof grading](https://github.com/PatrickMockridge/scalarphysics/blob/main/docs/formal/grading.md).
The compact table is in [Start here](../start-here.md).

A formal proof can establish what a stated model implies. It cannot establish
that the model is nature, and it never changes an empirical status. The host
Lean grades and their exact axiom footprints are recorded in
[`claims/proof-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/proof-registry.yml).

## What would change our mind

Every dossier ends with an upgrade condition: the observation that would move
the status. Examples are a replicated longitudinal vacuum mode above the
photon-mass bound, a primary Stargate document stating the thought-scalar
mechanism, a replicated Kozyrev gyroscope effect at the claimed strength, or a
calibrated Tesla transfer that no conventional near-field, ground-return, or
cavity model can fit.

Continue with [the nine claims](index.md), [the experiment protocols](../experiments/index.md),
or [the open questions](../open-questions.md).
