# Lab 02 — Gauge is not a mode: what changes when the dial moves?

**Claim:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition), [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum) ·
**Status:** established mathematics ·
**Type:** interactive model ·
**What this lab tests:** gauge redundancy.
{: .lab-meta }

## The question

If a gauge choice could create a physical mode, the scalar-potential argument
would work. It cannot. The potentials are a description; the fields are the
physics. This lab makes the distinction visible: the gauge dial moves the
potentials while the field panel stays invariant.

## Predict

Before moving the gauge amplitude: if you change the gauge, do the electric and
magnetic fields change? Do the potentials?

## The model

<div class="lab" data-lab="gauge-invariance">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="gauge-desc">
Two stacked plots. Potentials differ between gauges; the electric and magnetic
fields coincide.
</canvas>
<p class="lab-caption">Two gauge representatives of one field. The potentials separate; the fields coincide. Model output, not a measurement.</p>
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
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-e">A<sub>x</sub></span>
<span class="legend-b">A<sub>z</sub> (shifted)</span>
<span class="legend-accent">&phi;/c (shifted)</span>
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

### What the model computes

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

## What you are seeing

The upper panel shows the potentials: as the gauge amplitude grows, the two
representatives separate. The lower panel shows the fields: the curves stay on
top of each other. The readout makes the distinction numerical: the potential
differences grow, the field differences stay at machine zero.

## Check

!!! question "Check"
    Set the gauge amplitude to zero, then raise it. What happens to
    \(\lvert\Delta E\rvert\) and \(\lvert\Delta cB\rvert\)? What happens to
    \(\lvert\Delta A_z\rvert\) and \(\lvert\Delta(\phi/c)\rvert\)?

??? note "Answer"
    The field differences stay at machine zero; the potential differences grow
    with the gauge amplitude. A gauge transformation changes the potentials, not
    the fields. A gauge-dependent quantity cannot be a physical mode by itself.

## What this establishes

Gauge choices change the potentials, not the fields, and they add no mode. This
is C1 on [the scalar sector](../study/scalar-sector.md): the scalar potential
has no invariant content for a null wave.

## Static fallback

![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance.png#only-light)
![Gauge-dependent potentials with invariant fields](../figures/gauge_invariance-dark.png#only-dark)

*The PNG is the reproducible static version. Model output, not a measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. A gauge-dependent signal is not a physical mode.

The page shows a gauge redundancy in the potential description. It does not
show a new physical field, an instantaneous signal, or a detection. The
derivation is on
[the potentials and gauge page](../maxwell/03-potentials-and-gauge.md).

## References

- [Potentials, gauge freedom, and physical degrees of freedom](../maxwell/03-potentials-and-gauge.md)
- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/gauge_invariance.py)

**Previous:** [Lab 01 — Two polarizations](transverse-em-wave.md) · **Next:** [Lab 03 — Whittaker's two scalars](te-tm-decomposition.md)
{: .lab-next }
