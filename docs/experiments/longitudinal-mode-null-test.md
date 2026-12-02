# Protocol: longitudinal-mode null test

**Claim ID:** `longitudinal-vacuum`

**Status of claim:** no evidence; strongly constrained

**Protocol status:** design sketch, not a completed experiment

## Hypothesis

- **Steelman:** a longitudinal electromagnetic mode exists in vacuum, either
  because the photon has a small mass (Proca) or because the theory has an
  additional scalar/longitudinal sector.
- **Formalization:** for a Proca mass,

    \[
    \omega^2=c^2k^2+\left(\frac{m_\gamma c^2}{\hbar}\right)^2.
    \]

    A longitudinal mode has \(\mathbf E\parallel\mathbf k\) and a cutoff
    \(\omega_0=m_\gamma c^2/\hbar\).
- **Predicted signature:** a resonant response at a frequency that implies a
  mass above the current bound, or a coupling that cannot be explained by
  ordinary cavity/antenna modes.
- **Null:** the response is explained by ordinary transverse modes, thermal
  noise, RF leakage, or mechanical vibration.

## Why this is a null test

The current PDG benchmark is \(m_\gamma<10^{-18}\) eV/\(c^2\). A 100 MHz
longitudinal vacuum mode would require \(m_\gamma\approx4.1\times10^{-7}\)
eV/\(c^2\), many orders of magnitude above the bound. The experiment is
therefore primarily an exclusion/limit measurement, not a discovery search.

## Apparatus

- A tunable high-\(Q\) cavity or a resonant antenna with a known mode map.
- A low-noise receiver calibrated against a reference source.
- A frequency reference and a thermal sensor on the cavity.
- A mechanical isolation stack and an RF-shielded enclosure.
- A blind-injection path for a known transverse signal, used to validate the
  analysis chain.

## Measurement

1. Map the cavity/antenna modes over the target band with a network analyzer.
2. Measure the noise power spectral density \(S_n(f)\) with the drive off.
3. Scan the target band in fixed steps; record frequency, \(Q\), temperature,
   and received power.
4. Inject a known transverse calibration signal at random times, blinded to the
   analyst, and verify recovery.
5. Repeat the scan with the cavity rotated/shielded to test systematics.

## Sensitivity

Use the matched-filter scaling shown in the
[diagram](../figures/detection_snr.png); the Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/detection_snr.py)
is on GitHub:

\[
\rho = A\sqrt{\frac{T}{2}}\frac{1}{S_n},
\]

so the minimum detectable amplitude improves as \(1/\sqrt{T}\). The protocol
must state the target coupling, integration time, and the resulting limit before
the scan.

## Systematics

- Thermal expansion and frequency drift.
- RF leakage from the drive chain.
- Mechanical vibration and acoustic coupling.
- Cosmic-ray and environmental backgrounds.
- Analysis bias from scanning and selecting peaks.

## Decision

- **Support:** a reproducible resonance whose frequency/coupling implies a
  longitudinal vacuum mode above the current mass bound, with blind injection
  recovered and systematics excluded.
- **Null:** no resonance above the pre-registered threshold; report an exclusion
  curve.
- **Inconclusive:** a resonance consistent with an ordinary mode or an
  uncalibrated artifact; report it as such.

## Upgrade condition

A detection would upgrade `longitudinal-vacuum` from "no evidence" to a
candidate anomaly requiring independent replication. A null result tightens the
coupling/mass exclusion; it does not by itself rule out every scalar-sector
model.
