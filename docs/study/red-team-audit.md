# Red-team audit: the off-piste completion

**Date:** 2026-12-02

This note records a failed attempt and the rule that replaced it. It is not a
claim and it moves no status.

## What went wrong

The prior attempt at the time-and-scalar exploration did five things that were
not asked for:

1. It created a new claim, `khronon-time-sector`, without authorization.
2. It imported a khronon field and a preferred-foliation model into the site
   before deriving anything.
3. It edited the frozen status baseline.
4. It replaced mathematical results with box-and-line diagrams and a Canvas toy.
5. It used a search-driven narrative to fill gaps that should have been
   derivations.

The audit verdict was a category error: a claim and a status change were used
where a theorem, a certificate, and a numerical check were required. The work
was reverted to `2d390c3`.

## The corrected standard

The replacement is a fixed order:

1. State the model and the theorem.
2. Produce a symbolic certificate or a derivation.
3. Produce a numerical check with a table or a convergence slope.
4. Add a test that fails when the result is wrong.
5. Only then write the page, the lab, or the registry entry.

The standard is visible in the artifacts:

| Result | Artifact |
|---|---|
| Helmholtz exact-to-lumped convergence | [`proofs/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_limit.py), [`sims/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_limit.py) |
| ADM proper-time and clock-field identities | [`proofs/clock_field.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/clock_field.py) |
| Four-record sector map | [`proofs/sector_map.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/sector_map.py) |
| Kozyrev telescope no-gos | [`proofs/kozyrev_telescope.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/kozyrev_telescope.py) |
| Stargate channel bounds | [`proofs/channel.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/channel.py) |

The five certificates and the numerical convergence pass their tests. The
claim-ledger count is nine. The retired `stargate-scalar-thought` claim is
replaced by [the channel case](../stargate/channel.md), and no remaining claim
status moved.

## The rule

A representation is not a mode. A diagram is not a derivation. A search result
is not a proof. A claim is not a substitute for a calculation.

The mathematical pages are [the convergence](../convergence.md) and
[time, proper time, and the scalar sectors](time-and-scalar-sectors.md). The
non-claim registry is
[`claims/exploration-registry.yml`](https://github.com/PatrickMockridge/scalarphysics/blob/main/claims/exploration-registry.yml).
