# Interactive lab: the convergence

**Companion:** [The convergence: four traditions, one claimed field](../convergence.md)

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian),
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought),
[`kozyrev-causal-mechanics`](../claims/taxonomy.md#kozyrev-causal-mechanics),
[`longitudinal-vacuum`](../claims/taxonomy.md#longitudinal-vacuum)

!!! warning "Toy model, not a measurement"
    This canvas is a schematic of how four traditions are assembled. It is not
    a measurement, fit, or detection, and it does not create a scalar channel.

<div class="lab" data-lab="convergence">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="conv-desc">
Four warrant cards feeding a claimed scalar channel, beside a mode-space panel
with two transverse vectors and an optional longitudinal vector.
</canvas>
<p id="conv-desc" class="sr-only">
On the left, four cards label Whittaker as a representation, Tesla as an
engineering regime, Stargate as a document set, and Kozyrev as a model with no
field equation. Arrows run to a central box labelled "claimed scalar channel;
one object, zero measurements." On the right, two transverse mode vectors F and
G are always present; a third longitudinal vector appears only when a nonzero
Proca mass is selected. A dashed node outside the mode space marks the Kozyrev
time density, which has no field equation.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Convergence ledger controls">
<label class="lab-control-row"><input type="checkbox" data-control="whittaker" checked> Whittaker: representation</label>
<label class="lab-control-row"><input type="checkbox" data-control="tesla" checked> Tesla: engineering</label>
<label class="lab-control-row"><input type="checkbox" data-control="stargate" checked> Stargate: documents</label>
<label class="lab-control-row"><input type="checkbox" data-control="kozyrev" checked> Kozyrev: model</label>
<label class="lab-control-row"><input type="checkbox" data-control="massless" checked> Massless photon (m = 0)</label>
<label><span>Mass (eV/c<sup>2</sup>)</span>
<input type="range" data-control="mass-log" min="-18" max="-6" step="0.25" value="-18">
<output class="lab-output" data-output="mass-log"></output>
</label>
<div class="lab-buttons">
<button type="button" data-action="play">Play</button>
<button type="button" data-action="step">Step</button>
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-f">F (TM)</span>
<span class="legend-g">G (TE)</span>
<span class="legend-b">longitudinal (mass only)</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Traditions selected</th><td data-value="selected"></td></tr>
<tr><th>Transverse modes</th><td data-value="modes-transverse"></td></tr>
<tr><th>Longitudinal modes</th><td data-value="modes-longitudinal"></td></tr>
<tr><th>Independent modes</th><td data-value="modes-total"></td></tr>
<tr><th>Proca longitudinal weight</th><td data-value="proca-fraction"></td></tr>
<tr><th>Kozyrev status</th><td data-value="kozyrev-status"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figure below still apply.</p>
<noscript><p>JavaScript is disabled. The static convergence figure and the equations below still apply.</p></noscript>
</div>

## What the demo computes

The two transverse modes are Maxwell's. Whittaker's \(F,G\), Tesla's
near-field regime, the Stargate documents, and Kozyrev's model do not add a
mode; they are a representation, an engineering application, a document set, and
a model without a field equation.

A nonzero Proca mass would add one longitudinal polarization, with weight

\[
w=\left(\frac{\omega_0}{\omega}\right)^2,\qquad
\omega_0=\frac{m_\gamma c^2}{\hbar}.
\]

The mass slider is the only control that changes the independent-mode count. At
or below the bound \(m_\gamma<10^{-18}\ \mathrm{eV}/c^2\), the weight is
negligible; above it, the model mode exists but is excluded by the bound.

Toggling a tradition changes the warrant count, never the mode count:

\[
N_{\text{modes}}=2+\begin{cases}1,&m_\gamma>0,\\0,&m_\gamma=0.\end{cases}
\]

## What it does not show

- No measurement of a scalar or longitudinal channel.
- No claim that the four traditions share a field equation.
- No reconstruction of Kozyrev's apparatus or the Stargate sessions.
- No claim that a mass term makes the photon massive; the bound is empirical.

## Try this

1. Leave “Massless photon” checked. All four traditions can be selected, and the
   independent-mode count stays at two.
2. Uncheck “Massless photon” and move the mass slider to the right. A third
   longitudinal vector appears; the readout says it is above the bound.
3. Press “Reset.” The four warrants return, the mass returns to the bound, and
   the mode count returns to two.
4. Uncheck each tradition in turn. The warrant count falls; the mode count does
   not move.

## Static fallback

![Four decisive results from the convergence record](../figures/convergence_summary.png#only-light)
![Four decisive results from the convergence record (dark)](../figures/convergence_summary-dark.png#only-dark)

*The PNG is the reproducible static record; the canvas is an illustration, not a
measurement.*

## References

- [The convergence](../convergence.md)
- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)
- [Longitudinal modes and Proca mass](../maxwell/05-longitudinal-proca-bounds.md)
- [The Tesla thread](../maxwell/06-the-tesla-thread.md)
- [The scalar-potential lineage](../maxwell/07-tesla-stargate-scalar-lineage.md)
- [Kozyrev overview](../kozyrev/index.md)
- [Convergence summary source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/convergence_summary.py)
- [Interactive lab overview](index.md)
