# Interactive lab: matched-filter sensitivity

**Companion:** [Longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md)

**Claims touched:** [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum), [`light-scalar-field`](../claims/taxonomy.md#light-scalar-field)

!!! warning "Toy model, not a measurement"
    This canvas is a sensitivity calculator with a synthetic trace. It is not a
    measurement and does not detect a signal.

<div class="lab" data-lab="detection-snr">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="ds-desc">
A noisy time trace and a matched-filter SNR curve with a false-alarm threshold.
</canvas>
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

## What the demo computes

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

## What it does not show

- No detector hardware, calibration, or background model.
- No claim that a scalar signal exists.
- No confirmation of a detection: the trace is synthetic.

The useful content is the scaling. A null test buys sensitivity with time, and
the improvement is slow.

## Try this

1. Start at \(A=10^{-12}\), \(T=10^3\) s. The SNR is about 22 and the threshold
   is far below.
2. Drop the amplitude to \(10^{-13}\). The SNR falls by a factor of ten, below
   the threshold at the same integration time.
3. Increase \(T\) from \(10^3\) to \(10^6\) s. The SNR rises by
   \(\sqrt{1000}\approx31.6\), so the smaller signal becomes detectable.
4. Read the minimum detectable amplitude. Doubling the integration time lowers
   it by only \(\sqrt{2}\).

## References

- [Longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md)
- [Blinded RV replication](../experiments/blinded-rv-protocol.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/detection_snr.py)
