# QLF physics crosswalk

This section asks a narrow question: **what does the pinned Quantum Logical
Framework (QLF) actually supply for each scalar-physics claim, and what does it
not?**

QLF is an unrefereed formal and numerical research repository. It is catalogued
here as a T3 source with `evidence_role: structural_elucidation_only`. It is
not empirical evidence, its physical bridges are `B-OPEN`, and no QLF result
changes a scalar claim's status or tier. The per-claim detail is on the
[crosswalk page](crosswalk.md).

## What QLF is good for

QLF is most useful for the Maxwell/gauge/transversality cluster:

- a discrete lattice \(U(1)\)/Maxwell formulation with an explicit open
  continuum bridge;
- an abelian/flat-holonomy picture of the massless EM sector;
- a formal transversality/null-split algebra for a massless closure;
- scoped energy/closed-cycle results that constrain some cyclic EM schemes;
- an audited thought-as-closure formalism for the consciousness claims.

It is silent on Tesla wireless power, electrogravitics, zero-point extraction,
remote viewing, and scalar-thought fields. Where it touches those claims, it is
usually a **tension**, not support: QLF has no observer potency
(`A06`), models thought as a closure rather than a scalar field (`C31`/`C32`),
and explicitly denies psychokinesis.

## Time, entropy, and the horizon

The QLF's most load-bearing contribution to the holofractographic chapter is
structural, not numerical. At the pinned commit
`69f6ae274b8ec8a26d46125e83c06e1de76756b1`:

| QLF theorem | Relation | What it supports | What it does not |
|---|---|---|---|
| `QLF.HorizonFirstLaw.bh_entropy_first_law` | support | \(S_{\rm BH}=A/4\) is the thermodynamic entropy; the first law fixes it | the PSU \(16/\pi\) or a microscopic vacuum |
| `QLF.HorizonFirstLaw.naive_count_breaks_first_law` | support | a naive one-bit count is not the thermodynamic entropy | the conversion to \(16/\pi\) |
| `QLF.HolographicDensity.holographic_bh_ratio` | structural analogy | the count-to-BH ratio is a fixed product \(4\log2\), not a free parameter | the numerical value \(16/\pi\) |
| `QLF.einstein_coupling_from_thermodynamics` | support | \(8\pi G=2\pi/\eta_{\rm ent}\); the entropic coefficient | the screen entropy or the Einstein equations |
| `QLF.CensusTemperature.inv_censusTemperature` | suggestive | \(\beta=dS/dE\) in the discrete census | a KMS theorem |
| `QLF.markov_blanket_local_clock` | suggestive | one \(\log2\) per closure tick; a state-dependent clock | modular flow |
| `QLF.ZFAFirstPassageClock.nested_vs_adjacent_ratio` | suggestive | a discrete dilation ratio equal to a depth ratio | a continuum lapse |
| `QLF.sub_planck_compton_gt_schwarzschild` | constraint | the proton is not a Schwarzschild hole at its charge radius | a literal horizon boost at \(r_p\); it does not refute the algebra |
| `QLF.mass_depth_product`, `QLF.lighter_is_deeper` | structural | mass-depth structure; lighter is deeper | a derivation of hadron masses |

The QLF has no Tomita-Takesaki, modular-flow, or KMS content. It cannot supply
Haramein's \(16/\pi\), the proton time \(t_p\), or the \(2\phi^4\) dilation. The
support and tension are set out in
[the holofractographic chapter](../../study/holofractographic-universe.md#what-the-qlf-establishes).

## What QLF does not supply

- No Whittaker two-scalar representation and no TE/TM decomposition.
- No Proca module, photon-mass parameter, or longitudinal vacuum mode.
- No derivation of the photon's two-polarization count; QLF imports it.
- No Tesla, electrogravitics, zero-point extraction, Stargate, RV, psi, or
  Kautz content.
- No empirical comparator that would upgrade a scalar claim.

A QLF theorem can clarify a formalization or add a scoped constraint. It cannot
move `evidence.status` or `evidence.tier`.

## Universal-closure gap map

The [universal-closure gap map](universal-gaps.md) asks what a universal theory
in this repository would need and what the pinned QLF supplies toward it. The
result is a ledger, not a theory: no gap is closed, one comes close, one is
shared, three are not closed, and five have no QLF content. No claim status,
tier, qualifier, or component moves.

## How to read the grades

Each crosswalk entry separates four things that are easy to conflate:

| Field | Question it answers |
|---|---|
| `theorem_grade` | Is the QLF result a kernel-checked theorem, a candidate, a numerical result, or absent? |
| `audit_status` | Is the anchor in QLF's reviewed axiom baseline? |
| `anchor_kind` | Is the result a theorem, or merely definitional (`:= rfl`) or a reading? |
| `physical_bridge` | Has QLF closed the bridge from its substrate to the physical claim? |

The headline `qlf_grade` is computed, not authored. `definitional_rfl` is
`READING`; an unaudited theorem is `F-CANDIDATE`; a `CLOSED` bridge requires a
QLF claim record with a `TESTED` strange loop. None of the cited results has a
closed physical bridge.

## Source hygiene

Use QLF's own status sources, not its headline prose:

- `claim_records/*.json` and `Claim_Status.md` are the status ledger.
- A module's "Honest scope" section is the next authority.
- Headline prose can lag a retraction. `VacuumEnergy.md` still advertises
  \(\Omega_\Lambda=\log 2\); `Cosmological_Constant.md` retracts it and says the data
  exclude it. Do not cite the log-2 value.
- `QLF_GravitationalWaves.massless_two_polarizations` and
  `QLF_HiggsMechanism.mass_is_gauge_fold_delay` are `:= rfl`. They are
  definitional, not derivations.
- Most cited physics modules are **not** in `QLF_AxiomAudit.lean` or
  `axiom_footprints.expected.json`. They are `F-CANDIDATE`, not `F`.

## Updating the crosswalk

The canonical data are `claims/ledger/*.yml` and `claims/qlf-crosswalk.yml`.
After an edit:

```bash
make claims          # validate the ledger and the crosswalk
make claims-render   # regenerate the matrices and this crosswalk page
make verify          # full gate
```

To move the QLF pin, change the submodule checkout, update
`claims/qlf-contract.yml` and the crosswalk's `qlf.commit`, re-check the shared
vocabulary fingerprints, and review every `F`/`F-CANDIDATE` grade. A pin bump
is a reviewed change, not a routine update.
