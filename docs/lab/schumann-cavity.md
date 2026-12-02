# Interactive lab: the Schumann cavity

**Companion:** [Tesla, wireless power, and the "non-Hertzian" question](../essays/0002-tesla-wireless-power.md)

**Claims touched:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian)

!!! warning "Toy model, not a measurement"
    This canvas is a perfect-conductor spherical-cavity schematic. It is not a
    measurement of the Earth-ionosphere system and does not detect a scalar
    channel.

<div class="lab" data-lab="schumann-cavity">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="sc-desc">
A standing wave on an Earth-ionosphere ring, with ideal and observed mode frequencies.
</canvas>
<p id="sc-desc" class="sr-only">
A circular cross-section of the Earth-ionosphere cavity with a standing-wave
mode, plus a spectrum comparing the ideal perfect-conductor frequencies with the
observed Schumann resonances.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Schumann cavity controls">
<label>Mode number n
<input type="range" data-control="mode" min="1" max="5" step="1" value="1">
<output class="lab-output" data-output="mode"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-observed" checked> Show observed markers</label>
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
<tr><th>Mode n</th><td data-value="mode"></td></tr>
<tr><th>Ideal frequency</th><td data-value="ideal"></td></tr>
<tr><th>Observed frequency</th><td data-value="observed"></td></tr>
<tr><th>Relative mismatch</th><td data-value="mismatch"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figures below still apply.</p>
<noscript><p>JavaScript is disabled. The static Schumann figure and the equations below still apply.</p></noscript>
</div>

## What the demo computes

The ideal perfect-conductor cavity has

\[
f_n=\frac{c}{2\pi R}\sqrt{n(n+1)},\qquad n=1,2,\dots
\]

With \(R=6.371\times10^6\) m, \(n=1\) gives 10.59 Hz. The observed fundamental
is near 7.83 Hz; the higher modes are offset too. The gap is the model's
limitation: a real ionosphere has finite height and conductivity, day/night
asymmetry, and losses.

## What it does not show

- No finite ionosphere height, conductivity profile, or day/night asymmetry.
- No lightning source spectrum or propagation losses.
- No scalar or longitudinal channel. The cavity is ordinary electromagnetism.

## Try this

1. Start at \(n=1\). The ideal bar is at 10.59 Hz; the observed dot is at
   7.83 Hz.
2. Move to \(n=3\). The ideal frequency rises to 25.95 Hz; the observed marker
   is at 20.8 Hz, and the offset remains.
3. Turn off the observed markers and compare the ideal spacing with the real
   Schumann series. The model gets the order and rough spacing, not the exact
   values.

## References

- [Tesla wireless power](../essays/0002-tesla-wireless-power.md)
- [Schumann observation protocol](../experiments/schumann-observation.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py)
