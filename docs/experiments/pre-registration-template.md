# Pre-registration template

Copy this file for a new protocol. Fill every field before collecting data.
If a field cannot be filled, write why.

## Identity

- **Claim ID:**
- **Protocol title:**
- **Author / date:**
- **Version / hash:**

## Hypothesis

- **Strongest steelman:** state the claim in its strongest form.
- **Formalization:** equations, operational definitions, or an information
  channel. Include units.
- **Predicted signature:** what observation is more likely under the claim than
  under the conventional account?
- **Null hypothesis:** the conventional account and its predicted distribution.
- **Alternative explanations:** list at least three, including instrument
  artifacts and analysis bias.

## Design

- **Apparatus / setup:**
- **Calibration:** reference signals, known sources, blind injections.
- **Blinding:** who is blinded to what, and when the blind is broken.
- **Randomization:** target order, assignment, and seed handling.
- **Sample size / power:** effect size, alpha, power, and the calculation.
- **Stopping rule:** fixed N, sequential threshold, or time limit. No optional
  stopping after looking at the result.
- **Exclusion criteria:** pre-specified; record every excluded run and why.

## Data and analysis

- **Primary endpoint:** one number or decision.
- **Secondary endpoints:** pre-specified; label exploratory analyses.
- **Noise model:** measured, not assumed, where possible.
- **Systematics:** list each, its estimate, and its mitigation.
- **Analysis code:** path/commit; analysis must run on raw data.
- **Multiple comparisons:** correction or pre-registration of the family.
- **Data availability:** raw data, metadata, and code location.

## Decision

- **Support criterion:** the result that would count as support.
- **Null criterion:** the result that would count as a null.
- **Inconclusive criterion:** the result that would not decide.
- **Upgrade condition:** what would change the claim's status in
  [`docs/claims/taxonomy.md`](../claims/taxonomy.md).

## Deviations

Record every deviation from this protocol, with date and reason. Do not silently
edit the protocol after data collection.
