# Interactive lab: near and far dipole fields

**Companion:** [Longitudinal modes: Proca mass, modern bounds, and the scalar claims](../maxwell/05-longitudinal-proca-bounds.md)

**Claims touched:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian)

!!! warning "Toy model, not a measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. The radial near field is reactive and is not a longitudinal
    vacuum mode.

<div class="lab" data-lab="near-far-dipole">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="dipole-desc">
A dipole cross-section with field arrows. The near field is strong and radial;
the far field is transverse and falls as 1/r.
</canvas>
<p id="dipole-desc" class="sr-only">
A two-dimensional slice through a z-directed electric dipole. Arrows show the
instantaneous electric field direction; a dashed circle marks the near/far
boundary. A probe can be moved to read the local field and slope.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Dipole near/far-field controls">
<label>Probe log<sub>10</sub>(kr)
<input type="range" data-control="probe" min="-2" max="2" step="0.05" value="0">
<output class="lab-output" data-output="probe"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-slopes" checked> Show dipole marker</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-plot" checked> Show log plot (wide screens)</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step phase</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-b">near field (kr &lt; 1)</span>
<span class="legend-e">far field (kr &gt; 1)</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Probe kr</th><td data-value="probe"></td></tr>
<tr><th>|E<sub>r</sub>|</th><td data-value="er"></td></tr>
<tr><th>|E<sub>&theta;</sub>|</th><td data-value="et"></td></tr>
<tr><th>|cB<sub>&phi;</sub>|</th><td data-value="bp"></td></tr>
<tr><th>Local slope E<sub>r</sub></th><td data-value="slope-er"></td></tr>
<tr><th>Local slope E<sub>&theta;</sub></th><td data-value="slope-et"></td></tr>
<tr><th>Local slope cB<sub>&phi;</sub></th><td data-value="slope-bp"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The static figure and equations below still apply.</p>
<noscript><p>JavaScript is disabled. See the static near/far-field figure and the derivation page below.</p></noscript>
</div>

## What the demo computes

The normalized real dipole fields use \(u=kr\) and \(c=1\):

\[
E_r=2\cos\theta\left(\frac{\cos(u-t)}{u^3}
+\frac{\sin(u-t)}{u^2}\right),
\]

\[
E_\theta=\sin\theta\left(\frac{\cos(u-t)}{u^3}
+\frac{\sin(u-t)}{u^2}-\frac{\cos(u-t)}{u}\right),
\]

\[
B_\phi=-\sin\theta\left(\frac{\cos(u-t)}{u}
-\frac{\sin(u-t)}{u^2}\right).
\]

The near terms fall as \(1/u^3\) and \(1/u^2\); only the \(1/u\) transverse
terms carry radiation. The probe reports the local logarithmic slope, which
approaches \(-3\), \(-2\), or \(-1\) in the appropriate regimes.

## What it does not show

- No longitudinal radiation: the radial near field is reactive and carries no
  net time-averaged power to infinity.
- No new scalar channel: the dipole is ordinary electrodynamics.
- No measurement and no claim about Tesla or Stargate hardware.

## Try this

1. Move the probe from left to right. Watch the local slopes approach the
   near-field and far-field values.
2. Pause the animation and step the phase. The field pattern changes, but the
   radial envelope does not become a propagating longitudinal mode.
3. Compare the arrow lengths. They are log-compressed; the near field is much
   larger than the drawing suggests.

## Static fallback

![Dipole near field and radiation](../figures/near_far_field.png#only-light)
![Dipole near field and radiation](../figures/near_far_field-dark.png#only-dark)

*The PNG is the reproducible static version; the canvas is an illustration, not
a measurement.*

## References

- [Longitudinal modes: Proca mass, modern bounds, and the scalar claims](../maxwell/05-longitudinal-proca-bounds.md)
- [Whittaker's two potentials: a representation, not a new radiation mode](../essays/0001-whittaker-two-potentials.md)
- [Near/far-field diagram](../figures/near_far_field.png)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/near_far_field.py)
- [Interactive lab overview](index.md)
