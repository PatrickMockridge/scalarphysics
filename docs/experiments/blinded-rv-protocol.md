# Protocol: blinded remote-viewing replication

**Claim IDs:** `stargate-rv`

**Status of claims:** `stargate-rv` contested

**Protocol status:** design sketch, not a completed experiment

## Hypothesis

- **Steelman:** a receiver can obtain information about a distant target under
  blinded conditions at a rate above chance, and the performance correlates with
  a measured field quantity at the receiver.
- **Formalization:** let \(p\) be the hit rate under a pre-registered scoring
  rule. The null is \(p=p_0\) (chance). A field-correlate variant adds a field
  correlate \(C\) and predicts \(\mathrm{corr}(p,C)>0\).
- **Predicted signature:** above-chance hit rate with no sensory leakage,
  replicated across laboratories, and a field correlate that survives blinding.
- **Null:** chance performance; any apparent effect is explained by leakage,
  selection, or analysis flexibility.

## Design

- **Targets:** a randomized pool of targets, each with a pre-registered set of
  descriptors and a scoring rubric.
- **Sender / receiver:** separate rooms; no real-time communication except a
  pre-registered timing signal.
- **Blinding:** the receiver and the judge do not know the target assignment.
  The analyst does not see the target identity until the primary endpoint is
  locked.
- **Field monitoring:** continuous EEG/EMG and environmental EM measurements at
  the receiver; a scalar/longitudinal detector channel if available. The field
  data are analysed only after the behavioural endpoint is locked.
- **Sample size:** pre-register the effect size of interest and compute power.
  A small effect needs a large N; do not run a underpowered "pilot" and call it a
  test.
- **Stopping rule:** fixed N or a pre-registered sequential boundary. No
  optional stopping after inspecting hits.

## Controls

- Sensory-leakage audit: target handling, room acoustics, network traffic, and
  staff communication.
- Sham trials with no target.
- Randomization audit and seed handling.
- Judge calibration with known targets.
- Preregistration of the scoring rule and the primary endpoint.

## Analysis

- Primary: hit rate vs chance, with a confidence interval.
- Secondary: effect size, field correlation, and subgroup analyses (labelled
  exploratory).
- Multiple comparisons: correct or pre-register the family.
- Publish the null result as readily as a positive one.

## Decision

- **Support:** a pre-registered, blinded, adequately powered above-chance effect
  replicated across laboratories, with no evidence of leakage, and (for the
  scalar-thought variant) a field correlate that survives blinding.
- **Null:** chance performance or an effect explained by leakage/analysis
  flexibility.
- **Inconclusive:** underpowered or compromised blinding; do not upgrade the
  claim.

## Upgrade condition

A replicated effect would upgrade `stargate-rv` from `contested` to `supported`.
A field correlate would make [the channel case](../stargate/channel.md) well
posed; the channel case is not a claim. A null result leaves `stargate-rv` where
it is; it does not prove that no such effect exists, only that this protocol did
not detect it.

## Ethics

Obtain IRB/ethics approval, informed consent, and a data-management plan before
recruitment. Do not publish identifying information about participants.
