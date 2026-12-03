# Lab 12 — A null test: what can sensitivity exclude?

**Claim:** [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), [`light-scalar-field`](../claims/taxonomy.md#light-scalar-field) ·
**Status:** no evidence; strongly constrained ·
**Type:** interactive model ·
**What this lab tests:** what a null test excludes.
{: .lab-meta }

## The question

A null test does not prove that a signal is absent. It bounds the signal
strength in a band, for a template and an integration time. The scalar question
is decided by these bounds, not by assertion. This lab shows the scaling: the
matched-filter SNR improves as \(1/\sqrt{T}\), and the minimum detectable
amplitude falls the same way.

## Predict

Before moving the integration-time slider: if \(T\) increases by a factor of
1000, how much does the SNR improve? How much does the minimum detectable
amplitude fall?

## The model

<div class="lab" data-lab="detection-snr">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="ds-desc">
A noisy time trace and a matched-filter SNR curve with a false-alarm threshold.
</canvas>
<p class="lab-caption">A synthetic trace and the matched-filter SNR versus integration time, with a false-alarm threshold. Model output, not a measurement.</p>
<p id="ds-desc" class="sr-only">
A synthetic noisy trace with an injected sinusoidal signal, beside a log-log
curve showing matched-filter SNR versus integration time. The selected
integration time is marked against a one-in-a-million false-alarm threshold.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Detection sensitivity controls">
<label>Signal amplitude A
<input type="range" data-control="amplitude-log" min="-13" max="-10" step="0.1" value="-12">
<output class="lab-output" data-output="amplitude-log"></output>
</label>
<label>Integration time T
<input type="range" data-control="duration-log" min="0" max="6" step="0.1" value="3">
<output class="lab-output" data-output="duration-log"></output>
</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-accent">matched-filter SNR</span>
<span class="legend-b">false-alarm threshold</span>
<span class="legend-e">selected operating point</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Signal amplitude A</th><td data-value="amplitude"></td></tr>
<tr><th>Integration time T</th><td data-value="duration"></td></tr>
<tr><th>Matched-filter SNR</th><td data-value="snr"></td></tr>
<tr><th>False-alarm threshold</th><td data-value="threshold"></td></tr>
<tr><th>Minimum detectable A</th><td data-value="min-amplitude"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figures below still apply.</p>
<noscript><p>JavaScript is disabled. The static SNR figure and the equations below still apply.</p></noscript>
</div>

### What the model computes

For a known sinusoidal template of amplitude \(A\) in Gaussian noise with
one-sided amplitude spectral density \(S_n\), coherent integration for time
\(T\) gives

\[
\rho=\frac{A\sqrt{T/2}}{S_n}.
\]

The null therefore improves as \(1/\sqrt{T}\). The threshold shown is the
one-sided Gaussian value for a \(10^{-6}\) per-trial false-alarm rate,
\(\rho\approx4.75\). The minimum detectable amplitude is

\[
A_{\min}=\frac{\rho_{\rm th}S_n}{\sqrt{T/2}}.
\]

## What you are seeing

The SNR curve is a straight line on log-log axes with slope \(1/2\). The
selected point sits against the threshold. Doubling the integration time lowers
the minimum detectable amplitude by only \(\sqrt{2}\); the improvement is real
but slow. The trace is synthetic, so the curve is a sensitivity model, not a
detection.

## Check

!!! question "Check"
    Double the integration time. How much does the minimum detectable amplitude
    fall? Does a null at threshold exclude a scalar field of any strength?

??? note "Answer"
    Doubling \(T\) lowers \(A_{\min}\) by \(\sqrt{2}\). A null at threshold
    excludes a signal above \(A_{\min}\) in that band, for that template and
    integration time, under the Gaussian-noise model. It does not exclude a
    scalar field of any strength; systematics and unknown waveforms weaken the
    bound.

## What this establishes

A null test excludes a region of signal strength, not the existence of a
scalar. This is how the scalar question is tested rather than argued. The
protocol is [the longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md).

## Static fallback

![Matched-filter SNR versus integration time with a false-alarm threshold](../figures/detection_snr.png#only-light)
![Matched-filter SNR versus integration time with a false-alarm threshold (dark)](../figures/detection_snr-dark.png#only-dark)

*The sensitivity curve and the threshold. Model output, not a measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a sensitivity calculator with a synthetic trace. It is not a
    measurement and does not detect a signal.

The model has no detector hardware, calibration, or background model. It does
not claim that a scalar signal exists, and the trace is synthetic. The useful
content is the scaling: a null test buys sensitivity with time, slowly.

## References

- [Longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md)
- [Blinded RV replication](../experiments/blinded-rv-protocol.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/detection_snr.py)

**Previous:** [Lab 11 — The earth-return anchor](thread-integration.md) · **Next:** [Lab 13 — The electrogravitic question](electrogravitic-utube.md)
{: .lab-next }
