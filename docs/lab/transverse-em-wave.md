# Lab 01 — Two polarizations: how many modes does light carry?

**Claim:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition) ·
**Status:** established mathematics ·
**Type:** interactive model ·
**What this lab tests:** the two-mode baseline.
{: .lab-meta }

## The question

Every scalar claim is measured against a count: how many independent modes does
a massless field carry? This lab fixes the baseline. The wave is ordinary
transverse electromagnetism; the crest count is the visible witness of the mode
count.

## Predict

Before moving the wavelength slider: if you halve the wavelength, what happens
to the number of crests in the fixed window? Does the wave gain a component
along the propagation direction?

## The model

<div class="lab" data-lab="transverse-wave">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="tw-desc">
E oscillates vertically, cB oscillates into the page, and both are transverse
to the propagation direction.
</canvas>
<p class="lab-caption">A plane wave with E and cB transverse to the propagation direction. Model output, not a measurement.</p>
<p id="tw-desc" class="sr-only">
A three-dimensional schematic of a plane wave propagating to the right. The
electric field oscillates in one transverse direction; the magnetic field
oscillates in the other, with the two in phase.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Transverse wave controls">
<label>Wavelength &lambda;
<input type="range" data-control="lambda" min="3" max="12" step="0.1" value="8">
<output class="lab-output" data-output="lambda"></output>
</label>
<label>Field amplitude E<sub>0</sub>
<input type="range" data-control="amplitude" min="0.2" max="1.5" step="0.05" value="1">
<output class="lab-output" data-output="amplitude"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-b" checked> Show cB</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-e">E<sub>x</sub></span>
<span class="legend-b">cB<sub>y</sub></span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Wavelength &lambda;</th><td data-value="lambda"></td></tr>
<tr><th>Crests in window</th><td data-value="crests"></td></tr>
<tr><th>Wavenumber k</th><td data-value="k"></td></tr>
<tr><th>Angular frequency &omega;</th><td data-value="omega"></td></tr>
<tr><th>Period T</th><td data-value="period"></td></tr>
<tr><th>E<sub>x</sub> at probe</th><td data-value="probe-e"></td></tr>
<tr><th>cB<sub>y</sub> at probe</th><td data-value="probe-b"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figures below still apply.</p>
<noscript><p>JavaScript is disabled. Use the derivation page and its equations below; no dynamic value is required.</p></noscript>
</div>

### What the model computes

In display units with \(c=1\),

\[
E_x=E_0\cos(kz-\omega t),\qquad
cB_y=E_0\cos(kz-\omega t),\qquad
k=\frac{2\pi}{\lambda},\qquad \omega=ck.
\]

The phase marker moves with the wave; the animation is time-compressed so the
motion is visible. The two curves are in phase and both are perpendicular to
the propagation direction.

## What you are seeing

The fixed window shows the crest count; the phase marker shows the propagation.
At every setting, the electric and magnetic fields remain perpendicular to the
propagation direction. There is no component along that direction to find.

## Check

!!! question "Check"
    Set the wavelength to 12, then to 6. What happens to the crest count and to
    the wavenumber \(k\)? Then set the amplitude to zero: do the fields vanish
    while the phase marker remains?

??? note "Answer"
    Halving the wavelength doubles the crest count and doubles
    \(k=2\pi/\lambda\); the probe oscillates twice as fast. At zero amplitude
    the fields vanish, while the marker remains as a guide. Throughout,
    \(\mathbf k\cdot\mathbf E=0\): the wave is transverse.

## What this establishes

A massless plane wave has two transverse polarizations and no longitudinal
component. This is the count every scalar claim must match or beat. See
[the scalar sector](../study/scalar-sector.md) and
[Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md).

## What it does not show

!!! warning "Model, not measurement"
    This is a browser schematic of a plane wave. It is not a measurement, fit,
    or detection, and it does not show a scalar or longitudinal mode.

The animation is time-compressed; the displayed speed is not a measurement. The
derivation is on
[the Heaviside–Hertz page](../maxwell/02-heaviside-hertz-four-equations.md).

## References

- [Heaviside, Hertz, and the four equations](../maxwell/02-heaviside-hertz-four-equations.md)
- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)

**Previous:** [Course map](index.md) · **Next:** [Lab 02 — Gauge is not a mode](gauge-invariance.md)
{: .lab-next }
