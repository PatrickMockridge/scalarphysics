# Evidence tiers and status vocabulary

## Tiers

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
"ruled out"; record which one applies.

## How tiers and statuses combine

A claim can be:

- **T0 + `unsubstantiated`:** a document asserts it; no independent evidence.
- **T1 + `established`:** textbook physics.
- **T4 + `contested`:** a program document and a later evaluation disagree.
- **T6 + `unsubstantiated`:** an uploader description with no document support.

The tier describes the *source*; the status describes the *claim* after
assessment.

## Citing a claim

When citing a claim from this repository, include:

- the claim ID from [the taxonomy](../docs/claims/taxonomy.md),
- the evidence tier,
- the status,
- the source catalog ID and page (where available),
- whether the statement is a quotation, a paraphrase, or an editorial
  assessment.

Example:

> `stargate-scalar-thought` (T4/T1 constraints, `unsubstantiated` as physics):
> two Stargate program documents list vector/scalar potentials as candidate
> transmission mechanisms; no document in the item states that thoughts are
> scalar waves.
