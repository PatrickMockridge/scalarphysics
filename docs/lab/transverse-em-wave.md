# Interactive lab: transverse electromagnetic wave

**Companion:** [Heaviside, Hertz, and the four equations](../maxwell/02-heaviside-hertz-four-equations.md)

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition)

!!! warning "Toy model, not a measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection, and it does not show a scalar or longitudinal mode.

<div class="lab" data-lab="transverse-wave">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="tw-desc">
E oscillates vertically, cB oscillates into the page, and both are transverse
to the propagation direction.
</canvas>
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
<button type="button" data-action="step">Step phase</button>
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

## What the demo computes

In display units with \(c=1\),

\[
E_x=E_0\cos(kz-\omega t),\qquad
cB_y=E_0\cos(kz-\omega t),\qquad
k=\frac{2\pi}{\lambda},\qquad \omega=ck.
\]

The phase marker moves with the wave; the animation is time-compressed so the
motion is visible. The two curves are in phase and both are perpendicular to
the propagation direction.

## What it does not show

- No longitudinal component: \(\mathbf k\cdot\mathbf E=0\).
- No scalar potential, gauge choice, or medium effect.
- No measurement of an amplitude or a speed.

The time-compressed animation is a visual aid, not a claim about the displayed
speed.

## Try this

1. Drag the wavelength from 12 to 6. The crest count in the fixed window goes
   from 2 to 4, and the spacing between the moving phase fronts halves.
2. Drag it to 3. Eight crests fit, \(k\) rises, and the probe at the fixed
   position oscillates faster.
3. Reduce the amplitude to zero. The fields vanish; the phase marker remains.
4. Uncheck “Show cB” and confirm that \(E_x\) still oscillates alone. The
   magnetic field is not an optional extra in the equations; the checkbox only
   hides it.

The static companion is the
[Heaviside–Hertz derivation](../maxwell/02-heaviside-hertz-four-equations.md),
which carries the wave equation and the transversality argument.

## References

- [Heaviside, Hertz, and the four equations](../maxwell/02-heaviside-hertz-four-equations.md)
- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)
- [Interactive lab overview](index.md)
