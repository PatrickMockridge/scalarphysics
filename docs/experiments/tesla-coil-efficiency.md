# Protocol: two-coil efficiency vs distance

**Claim ID:** `tesla-non-hertzian`

**Status of claim:** engineering core supported; scalar interpretation unsupported

**Protocol status:** design sketch, not a completed experiment

## Hypothesis

- **Steelman:** a high-\(Q\) resonant transmitter can transfer useful power to a
  matched receiver at a distance, and the efficiency may show a distance or
  shielding dependence not captured by conventional near-field/ground-return
  models.
- **Formalization:** measure

    \[
    \eta(d,\omega)=\frac{P_{\rm load}(d,\omega)}{P_{\rm in}(d,\omega)}.
    \]

    The conventional model predicts a smooth decrease with distance and a
    resonance curve set by the coil \(Q\) and coupling \(k(d)\).
- **Predicted signature:** a reproducible efficiency that exceeds the
  conventional model at the same distance, or a shielding dependence that the
  model cannot fit.
- **Null:** the measured efficiency is fit by the conventional coupled-resonator
  model within the stated uncertainty.

## Apparatus

- Two resonant coils with measured \(L,C,Q\), and a known mutual inductance
  model.
- A calibrated RF source, directional coupler, and power meter.
- A calibrated load and a temperature sensor.
- A ground plane / shielding option to test ground-return and radiated paths.
- A distance stage with repeatable positioning.

## Measurement

1. Measure \(L,C,Q\) and the self-resonance of each coil.
2. Calibrate input power, reflected power, and load power.
3. Sweep frequency at fixed distance; find the resonance.
4. Sweep distance at fixed resonance; record \(\eta(d)\).
5. Repeat with the receiver shielded, rotated, and detuned.
6. Measure all losses: coil resistance, ground return, radiated power, and
   receiver electronics.

## Prediction

The toy model in the [coupled-resonator diagram](../figures/tesla_resonator.png)
predicts a resonance curve and an efficiency that falls with coupling; the
Python
[source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/tesla_resonator.py)
is on GitHub. It has no gain channel. The protocol should compare the measured \(\eta(d)\) to that model
and to a near-field/ground-return model, not just to a straight line.

## Decision

- **Support (anomaly):** a reproducible efficiency or shielding dependence that
  cannot be fit by the conventional model within uncertainty, with all losses
  measured.
- **Null:** the conventional model fits; report the efficiency curve and the
  upper limit on any anomalous channel.
- **Inconclusive:** unmeasured losses or calibration drift; do not claim gain.

## Upgrade condition

A confirmed anomaly would upgrade `tesla-non-hertzian` from an engineering
claim with an unsupported scalar interpretation to a candidate new channel. A
null result supports the conventional near-field/ground-return account.
