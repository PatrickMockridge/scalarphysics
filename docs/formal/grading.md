# Proof grading and audit rules

Every registry entry names a model and a proof grade. The grade describes the
proof and the model, not the truth of the physical hypothesis.

| Grade | Requirement |
|---|---|
| `F` | Lean-checked, no `sorry`, exact `#print axioms` footprint in `lean/axiom_footprints.expected.json`, all assumptions listed, and a `STANDARD` or `SOURCE_ARITHMETIC` model. |
| `F-CANDIDATE` | Lean-checked and sorry-free, but the model is an extension, reconstruction, toy, or interpretive model, or an anchor is not registered. |
| `READING` | Definitional identity or convention, not a derivation. |
| `N` | Reproducible Python certificate only; not a Lean proof. |
| `NONE` | No formal result. |

## Axis meaning

The claim ledger's `axes.formal` records the state of the claim's stated
formalization. It is a separate record from the proof grade.

| `axes.formal` | Meaning |
|---|---|
| `VERIFIED` | The claim's stated formalization is proved by Lean `F`/`F-CANDIDATE` anchors or an exact symbolic certificate, with the assumptions listed. Open extensions are recorded as defeaters or gaps. |
| `CANDIDATE` | A model theorem or toy is proved, but the claim's intended content is not fully formalized. |
| `NOT_ESTABLISHED` | No adequate formalization. |
| `NOT_APPLICABLE` | The claim has no formal content. |

## Models

| Tag | Meaning |
|---|---|
| `STANDARD` | Maxwell/Newton/special-relativity algebra; no new physics. |
| `SOURCE_ARITHMETIC` | Exact arithmetic on numbers quoted by a source. |
| `HYPOTHETICAL` | An explicitly parameterised extension, such as a Proca mass or a derivative coupling. |
| `RECONSTRUCTION` | A model supplied by this repository where the source supplied only prose. |
| `TOY` | A simplified mechanism test. |
| `INTERPRETIVE` | No established field equation; recorded to prevent overclaiming. |

## Audit

`lean/Audit.lean` is elaborated with `#print axioms`. The allowed kernel
axioms are exactly `propext`, `Classical.choice`, and `Quot.sound`; any
`sorryAx`, `sorry`, `admit`, `axiom` declaration, `native_decide`, `unsafe`,
`implemented_by`, or `extern` is rejected. The exact footprint must match the
baseline; a proof refactor that changes it requires a deliberate baseline
update with `scripts/lean_audit.py --record --i-reviewed`.

## Anti-inflation

- `empirical_status_effect` is always `none`.
- A host `F` does not upgrade a QLF grade, and a QLF `F` does not upgrade a
  host grade.
- A model theorem is reported with its assumptions next to the theorem, never
  as a proof of nature.
- A no-go theorem is reported with its scope: what class of models it excludes
  and what it does not exclude.
