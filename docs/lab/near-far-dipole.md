# Lab 05 — Near field: is it a longitudinal mode?

**Claim:** [`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian) · **Status:** engineering core supported; scalar interpretation unsupported · **Type:** interactive model · **What this lab tests:** reactive near field versus radiation.
{: .lab-meta }

## The question

A dipole has a radial electric field. The radial direction is sometimes called
“longitudinal,” and the loose name is the seed of the scalar-channel reading.
This lab shows what the radial terms actually do: they are reactive near-field
terms, and only the transverse \(1/r\) terms carry net power to infinity.

## Predict

Before moving the probe: what is the local logarithmic slope of \(E_r\) at
\(kr=0.1\) and at \(kr=10\)? Does the radial term carry net time-averaged power
to infinity?

## The model

<div class="lab" data-lab="near-far-dipole">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="dipole-desc">
A dipole cross-section with field arrows. The near field is strong and radial;
the far field is transverse and falls as 1/r.
</canvas>
<p class="lab-caption">A dipole slice. The radial near field is reactive; the transverse far field radiates. Model output, not a measurement.</p>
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
<label class="lab-control-row"><input type="checkbox" data-control="show-slopes" checked> Show local slopes</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-plot" checked> Show log plot (wide screens)</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-b">near field (kr &lt; 1)</span>
<span class="legend-e">far field (kr &gt; 1)</span>
<span class="legend-g">cB<sub>&phi;</sub></span>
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

### What the model computes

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

## What you are seeing

As the probe moves outward, the local slopes approach the near-field values and
then the far-field value. The arrow lengths are log-compressed: the near field
is much larger than the drawing suggests. The radial field does not become a
propagating longitudinal mode; its envelope falls too fast and it carries no net
time-averaged power to infinity.

## Check

!!! question "Check"
    \(E_r\) is nonzero and points along \(\hat{\mathbf r}\). Why is that not a
    longitudinal radiation mode?

??? note "Answer"
    The radial terms fall as \(1/r^3\) and \(1/r^2\) and are reactive; only the
    transverse \(1/r\) terms radiate. Radiation transversality applies to the
    propagating field, not to every nonzero component in the near zone. A scalar
    interpretation would have to explain the envelope and the zero net radial
    power.

## What this establishes

The radial near field is ordinary reactive electrodynamics, not a longitudinal
vacuum polarization. This is the near-field reading of Tesla's regime; it is
also why the near/far distinction matters for any scalar-channel claim. See
[the Proca page](../maxwell/05-longitudinal-proca-bounds.md) and
[the Tesla case](../tesla/index.md).

## Static fallback

![Dipole near field and radiation](../figures/near_far_field.png#only-light)
![Dipole near field and radiation (dark)](../figures/near_far_field-dark.png#only-dark)

*The PNG is the reproducible static version. Model output, not a measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. The radial near field is reactive and is not a longitudinal
    vacuum mode.

The page shows ordinary electrodynamics. It does not show a new scalar channel,
a measurement, or a claim about Tesla or Stargate hardware. The derivation is
on [the Proca page](../maxwell/05-longitudinal-proca-bounds.md).

## References

- [Longitudinal modes, Proca mass, and the bounds](../maxwell/05-longitudinal-proca-bounds.md)
- [Whittaker's two potentials: a representation, not a new mode](../essays/0001-whittaker-two-potentials.md)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/near_far_field.py)

**Previous:** [Lab 04 — The Proca cost](proca-longitudinal.md) · **Next:** [Lab 06 — The scalar map](scalar-sector.md)
{: .lab-next }
