# Interactive lab: Proca longitudinal mode

**Companion:** [Longitudinal modes: Proca mass, modern bounds, and the scalar claims](../maxwell/05-longitudinal-proca-bounds.md)

**Claims touched:** [`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum),
[`light-scalar-field`](../claims/taxonomy.md#light-scalar-field)

!!! warning "Toy model, not a measurement"
    This canvas is a model diagnostic. It is not a measurement, fit, or
    detection. The longitudinal weight is not a measured field amplitude.

<div class="lab" data-lab="proca-longitudinal">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="proca-desc">
Two log-log plots: longitudinal weight versus frequency, and required photon
mass versus frequency, with the PDG bound.
</canvas>
<p id="proca-desc" class="sr-only">
The left plot shows how the model longitudinal weight grows at low frequency
for a massive vector. The right plot shows the mass a longitudinal mode at a
given frequency would require, compared with the PDG bound.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Proca longitudinal-mode controls">
<label>log<sub>10</sub>(mass / eV c<sup>−2</sup>)
<input type="range" data-control="mass-log" min="-24" max="-6" step="0.1" value="-12">
<output class="lab-output" data-output="mass-log"></output>
</label>
<label>log<sub>10</sub>(frequency / Hz)
<input type="range" data-control="frequency-log" min="6" max="11" step="0.05" value="8">
<output class="lab-output" data-output="frequency-log"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="massless"> Massless photon (m = 0)</label>
<div class="lab-buttons">
<button type="button" data-action="100-mhz">100 MHz</button>
<button type="button" data-action="pdg-bound">PDG bound</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-f">selected mass</span>
<span class="legend-b">PDG bound</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Mass m<sub>&gamma;</sub></th><td data-value="mass"></td></tr>
<tr><th>Frequency f</th><td data-value="frequency"></td></tr>
<tr><th>Cutoff &omega;<sub>0</sub></th><td data-value="omega0"></td></tr>
<tr><th>&omega;(k)</th><td data-value="omega"></td></tr>
<tr><th>Longitudinal weight (&omega;<sub>0</sub>/&omega;)<sup>2</sup></th><td data-value="weight"></td></tr>
<tr><th>Required mass at selected f</th><td data-value="required"></td></tr>
<tr><th>Required mass at 100 MHz</th><td data-value="required-100"></td></tr>
<tr><th>100 MHz requirement / PDG bound</th><td data-value="ratio"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The static figure and equations below still apply.</p>
<noscript><p>JavaScript is disabled. See the static Proca figure and the derivation page below.</p></noscript>
</div>

## What the demo computes

A Proca mass adds a cutoff to the dispersion,

\[
\omega^2=c^2k^2+\omega_0^2,\qquad
\omega_0=\frac{m_\gamma c^2}{\hbar},
\]

and the model longitudinal weight

\[
w=\left(\frac{\omega_0}{\omega}\right)^2.
\]

A massless photon has \(w=0\): there is no longitudinal vacuum mode. A
longitudinal mode at frequency \(f\) would require

\[
m_\gamma=\frac{2\pi f\hbar}{c^2}.
\]

At 100 MHz that is about \(4.1\times10^{-7}\ \mathrm{eV}/c^2\), roughly
\(4.1\times10^{11}\) times the PDG bound of \(10^{-18}\ \mathrm{eV}/c^2\).

## What it does not show

- No detection: the curves are model constraints.
- No universal field-amplitude ratio: \(w\) is a longitudinal projector weight,
  not a measured longitudinal/transverse mix.
- No claim that a medium effect is a new vacuum channel.

## Try this

1. Check “Massless photon.” The selected-weight curve sits at the bottom; the
   longitudinal mode is absent.
2. Press “100 MHz.” The right-hand marker moves to a required mass far above
   the PDG line.
3. Press “PDG bound.” The selected mass sits on the bound; the longitudinal
   weight at 100 MHz is still negligible because the mass is so small.

## Static fallback

![Proca dispersion and the mass required for a 100 MHz longitudinal mode](../figures/proca_dispersion.png#only-light)
![Proca dispersion and the mass required for a 100 MHz longitudinal mode](../figures/proca_dispersion-dark.png#only-dark)

*The PNG is the reproducible static version; the canvas is an illustration, not
a measurement.*

## References

- [Longitudinal modes: Proca mass, modern bounds, and the scalar claims](../maxwell/05-longitudinal-proca-bounds.md)
- [The longitudinal-mode null test](../experiments/longitudinal-mode-null-test.md)
- [Proca dispersion diagram](../figures/proca_dispersion.png)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/proca_dispersion.py)
- [Interactive lab overview](index.md)
