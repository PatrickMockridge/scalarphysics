# Lab 10 — The Schumann cavity: a resonance or a power channel?

**Claim:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) · **Status:** engineering core supported; scalar interpretation unsupported · **Type:** interactive model · **What this lab tests:** a real cavity resonance versus a scalar power channel.
{: .lab-meta }

## The question

The Earth-ionosphere cavity supports real ELF resonances. Tesla's “earth
resonance” vocabulary and the later scalar readings both point at them. This lab
shows what the resonance is: an ordinary electromagnetic cavity mode. A real
resonance is not a scalar channel, and a model gap is not a detection.

## Predict

Before moving the mode number: is the ideal perfect-conductor frequency higher
or lower than the observed Schumann frequency? Does the mismatch disappear at
higher \(n\)?

## The model

<div class="lab" data-lab="schumann-cavity">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="sc-desc">
A standing wave on an Earth-ionosphere ring, with ideal and observed mode frequencies.
</canvas>
<p class="lab-caption">An Earth-ionosphere standing mode, with the ideal perfect-conductor frequencies and the observed Schumann series. Model output, not a measurement.</p>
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
<div class="lab-legend">
<span class="legend-accent">cavity ring</span>
<span class="legend-e">ideal mode</span>
<span class="legend-b">observed</span>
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

### What the model computes

The ideal perfect-conductor cavity has

\[
f_n=\frac{c}{2\pi R}\sqrt{n(n+1)},\qquad n=1,2,\dots
\]

With \(R=6.371\times10^6\) m, \(n=1\) gives 10.59 Hz. The observed fundamental
is near 7.83 Hz; the higher modes are offset too. The gap is the model's
limitation: a real ionosphere has finite height and conductivity, day/night
asymmetry, and losses.

## What you are seeing

At \(n=1\), the ideal bar is at 10.59 Hz and the observed marker is at 7.83 Hz.
The offset persists at higher \(n\): the ideal model gets the order and rough
spacing, not the exact values. The resonance is real; the perfect-conductor
idealization is not.

## Check

!!! question "Check"
    At \(n=1\), the ideal and observed frequencies differ by about 25%. Does
    that falsify the cavity model, or the scalar channel?

??? note "Answer"
    Neither directly. It falsifies the perfect-conductor idealization: a real
    ionosphere has finite height, conductivity, day/night asymmetry, and losses.
    The cavity model survives as an ordinary electromagnetic resonance; a
    resonance is not a power channel and does not imply a scalar mode.

## What this establishes

The Schumann resonances are ordinary cavity modes. A real resonance is a real
resonance, not evidence for a new scalar channel. This is the cavity steelman of
the Tesla record; the engineering core is supported, the scalar interpretation
is not. See [the Tesla essay](../essays/0002-tesla-wireless-power.md).

## Static fallback

![Earth-ionosphere cavity modes and the observed Schumann series](../figures/earth_ionosphere.png#only-light)
![Earth-ionosphere cavity modes and the observed Schumann series (dark)](../figures/earth_ionosphere-dark.png#only-dark)

*The ideal cavity series and the observed fundamental. Model output, not a
measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a perfect-conductor spherical-cavity schematic. It is not a
    measurement of the Earth-ionosphere system and does not detect a scalar
    channel.

The model has no finite ionosphere height, conductivity profile, day/night
asymmetry, lightning source spectrum, or propagation loss. It does not show a
scalar or longitudinal channel. The cavity is ordinary electromagnetism.

## References

- [Tesla wireless power](../essays/0002-tesla-wireless-power.md)
- [Schumann observation protocol](../experiments/schumann-observation.md)
- [Simulation source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/earth_ionosphere.py)

**Previous:** [Lab 09 — Two-mode transfer](tesla-resonator.md) · **Next:** [Lab 11 — The earth-return anchor](thread-integration.md)
{: .lab-next }
