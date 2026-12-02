# Interactive lab: gauge invariance

**Companion:** [Potentials, gauge freedom, and physical degrees of freedom](../maxwell/03-potentials-and-gauge.md)

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum)

!!! warning "Toy model, not a measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. A gauge-dependent signal is not a physical mode.

<div class="lab" data-lab="gauge-invariance">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="gauge-desc">
Two stacked plots. Potentials differ between gauges; the electric and magnetic
fields coincide.
</canvas>
<p id="gauge-desc" class="sr-only">
The upper plot shows two gauge choices for the scalar and vector potentials.
The lower plot shows the same electric and magnetic fields for both choices.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Gauge invariance controls">
<label>Gauge amplitude &lambda;<sub>A</sub>
<input type="range" data-control="gauge-amplitude" min="0" max="0.9" step="0.01" value="0.3">
<output class="lab-output" data-output="gauge-amplitude"></output>
</label>
<label>Field amplitude e<sub>0</sub>
<input type="range" data-control="e0" min="0.5" max="1.5" step="0.05" value="1">
<output class="lab-output" data-output="e0"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-potentials" checked> Show potentials</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-fields" checked> Show fields</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step phase</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-e">A<sub>x</sub></span>
<span class="legend-b">A<sub>z</sub> and &phi;/c (shifted)</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Gauge amplitude &lambda;<sub>A</sub></th><td data-value="gauge-amplitude"></td></tr>
<tr><th>Field amplitude e<sub>0</sub></th><td data-value="e0"></td></tr>
<tr><th>max |&Delta;E|</th><td data-value="d-e"></td></tr>
<tr><th>max |&Delta;cB|</th><td data-value="d-cb"></td></tr>
<tr><th>max |&Delta;(&phi;/c)|</th><td data-value="d-phi"></td></tr>
<tr><th>max |&Delta;A<sub>z</sub>|</th><td data-value="d-az"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The static figure and equations below still apply.</p>
<noscript><p>JavaScript is disabled. See the static gauge figure and the derivation page below.</p></noscript>
</div>

## What the demo computes

The wave is \(E_x=e_0\cos\theta\), with \(\theta=kz-\omega t\). The transverse
representative has \(\phi=0\) and \(A_z=0\). Adding a pure-gauge mode
\(\Lambda=(\lambda_A/k)\sin\theta\) gives

\[
A_z=\lambda_A\cos\theta,\qquad
\frac{\phi}{c}=\lambda_A\cos\theta.
\]

Both representatives produce the same \(E_x\) and \(cB_y\); only the potentials
change. The lower panel draws the two sets of field curves on top of each
other.

## What it does not show

- No new physical field: the gauge shift is a redundancy in the potential
  description.
- No instantaneous signal: the scalar potential can change with a gauge choice,
  but \(\mathbf E\) and \(\mathbf B\) remain the physical fields.
- No detection. A gauge-dependent quantity cannot be a detection by itself.

## Try this

1. Set \(\lambda_A=0\). The representatives coincide and the potential
   differences vanish.
2. Increase \(\lambda_A\) while watching the lower panel. The field curves do
   not move; the potential curves separate.
3. Open the text summary. The field differences stay at machine zero while the
   potential differences grow.

## Static fallback

![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance.png#only-light)
![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance-dark.png#only-dark)

*The PNG is the reproducible static version; the canvas is an illustration, not
a measurement.*

## References

- [Potentials, gauge freedom, and physical degrees of freedom](../maxwell/03-potentials-and-gauge.md)
- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)
- [Gauge-invariance diagram](../figures/gauge_invariance.png)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/gauge_invariance.py)
- [Interactive lab overview](index.md)
