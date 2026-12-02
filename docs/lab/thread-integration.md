# Interactive lab: the Wardenclyffe earth-return anchor

**Companion:** [the integration section](../convergence.md#the-wardenclyffe-premise-and-the-scaled-tesla-anchor)

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition),
[`tesla-non-hertzian`](../claims/taxonomy.md#tesla-non-hertzian),
[`stargate-scalar-thought`](../claims/taxonomy.md#stargate-scalar-thought),
[`kozyrev-causal-mechanics`](../claims/taxonomy.md#kozyrev-causal-mechanics)

!!! warning "Toy model, not a measurement"
    This canvas compares three conventional near-tower paths: ground return,
    inductive near field, and far-field radiation. It is not a measurement of a
    scalar channel, and it does not establish Tesla's long-distance power claim.
    The working premise about the ground-coupled lamps is an assumption, not a
    source finding.

<div class="lab" data-lab="thread-integration">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="thread-integration-desc">
A log-log plot of ground-return, inductive near-field, and far-field voltage
versus range, a threshold line, skin-depth and wavelength markers, and a
matching-efficiency curve.
</canvas>
<p id="thread-integration-desc" class="sr-only">
The left panel plots three conventional voltages against range: ground return
falls as one over range squared, inductive coupling as one over range cubed, and
far-field radiation as one over range. The ground path is valid below the skin
depth; the far-field formula is valid only beyond the wavelength. The right panel
shows the two-mode matching efficiency, which peaks at one at matched coupling.
The readout reports the voltages at one metre, the threshold distances, the
validity edges, and that the anchor is reproduced with all scalar couplings at
zero.
</p>
</div>
<div class="lab-controls" role="group" aria-label="Earth-return anchor controls">
<label><span>Earth resistivity rho</span>
<input type="range" data-control="rho" min="10" max="1000" step="10" value="100">
<output class="lab-output" data-output="rho"></output>
</label>
<label><span>Drive current I</span>
<input type="range" data-control="current" min="1" max="100" step="1" value="10">
<output class="lab-output" data-output="current"></output>
</label>
<label><span>Frequency f</span>
<input type="range" data-control="frequency" min="10000" max="1000000" step="10000" value="100000">
<output class="lab-output" data-output="frequency"></output>
</label>
<label><span>Electrode separation d</span>
<input type="range" data-control="separation" min="0.1" max="5" step="0.1" value="1">
<output class="lab-output" data-output="separation"></output>
</label>
<label><span>Lighting threshold</span>
<input type="range" data-control="threshold" min="10" max="500" step="10" value="100">
<output class="lab-output" data-output="threshold"></output>
</label>
<label><span>Matching kappa</span>
<input type="range" data-control="kappa" min="0" max="2" step="0.01" value="1">
<output class="lab-output" data-output="kappa"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="scalar-coupling"> Add an illustrative scalar sector</label>
<div class="lab-buttons">
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Ground voltage at 1 m</th><td data-value="ground-1m"></td></tr>
<tr><th>Inductive voltage at 1 m</th><td data-value="inductive-1m"></td></tr>
<tr><th>Radiated voltage at 1 m</th><td data-value="radiated-1m"></td></tr>
<tr><th>Ground threshold distance</th><td data-value="ground-distance"></td></tr>
<tr><th>Inductive threshold distance</th><td data-value="inductive-distance"></td></tr>
<tr><th>Radiated threshold distance</th><td data-value="radiated-distance"></td></tr>
<tr><th>Skin depth</th><td data-value="skin-depth"></td></tr>
<tr><th>Wavelength</th><td data-value="wavelength"></td></tr>
<tr><th>Matching efficiency</th><td data-value="efficiency"></td></tr>
<tr><th>Coupled modes</th><td data-value="coupled-modes"></td></tr>
<tr><th>Scalar sector</th><td data-value="scalar-status"></td></tr>
<tr><th>Dominant path at 1 m</th><td data-value="dominant-path"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The equations and static figure below still apply.</p>
<noscript><p>JavaScript is disabled. The static integration figure and the equations below still apply.</p></noscript>
</div>

## What the demo computes

The ground path is the quasi-static potential of a hemispherical electrode in a
uniform half-space. A bulb inserted with electrode separation \(d\) at range
\(r\) sees the radial gradient:

\[
V_g(r)=\frac{\rho I d\cos\theta}{2\pi r^2}.
\]

It is valid for \(a\ll r\ll\delta\), where the skin depth is

\[
\delta=\sqrt{\frac{2\rho}{\omega\mu_0}}.
\]

The inductive and far-field paths are

\[
V_i(r)=\frac{\mu_0\omega I A_tA_r}{2\pi r^3},
\qquad
V_{\rm rad}(r)=\frac{\eta_0 I L_tL_r}{2\lambda r}.
\]

The inductive formula applies to electrically small coils with \(r\ll\lambda\).
The radiated formula applies only in the far field, \(r\gg\lambda\); at
\(100\) kHz, \(\lambda\approx3\) km, so its threshold crossing at metre scale is
outside its own domain. The canvas marks both validity edges.

The matching efficiency is the separate two-mode toy:

\[
\eta(\kappa)=\frac{4\kappa^2}{(1+\kappa^2)^2},
\qquad 0\le\eta\le1.
\]

It peaks at one when the load is matched to the source-plus-earth resistance.
It is not the same quantity as the \(1/(1+k)\) passive-efficiency certificate.

## What it does not show

- No measurement of a scalar field or channel.
- No demonstration of Tesla's long-distance power claim. The working premise is
  the near-tower lamp demonstration, labeled T6, not a source finding.
- No claim that Wikipedia or US787412 documents bulbs placed in the ground,
  a distance, or named witnesses.
- No status change: `tesla-non-hertzian` remains `supported` for the engineering
  core, with `scalar_interpretation` still `unsupported`.
- No claim that adding a scalar sector improves the conventional fit.

## Try this

1. Leave the scalar sector off. The ground and inductive paths can reach the
   lighting threshold at metre scale; the radiated crossing is outside its
   far-field domain. The anchor is reproduced with only the Maxwell sector.
2. Check "Add an illustrative scalar sector." The coupled-mode count rises, but
   the ground, inductive, and radiated curves do not move. The scalar sector is
   an addition, not a substitute for the conventional path.
3. Raise the earth resistivity. The ground threshold distance grows as
   \(\sqrt{\rho}\); the skin depth grows as \(\sqrt{\rho}\).
4. Raise the frequency. The inductive path strengthens at fixed current, the
   skin depth shrinks, and the wavelength shortens. The far-field formula becomes
   evaluable only at a longer range.
5. Drop the threshold. All three threshold distances grow; the validity flags
   do not change, because they depend on the medium and the frequency.

## Static fallback

![Sector counts, three conventional paths, matching efficiency, and modes added](../figures/thread_integration.png#only-light)
![Sector counts, three conventional paths, matching efficiency, and modes added (dark)](../figures/thread_integration-dark.png#only-dark)

*The PNG is the reproducible static record; the canvas is an illustration, not a
measurement.*

## References

- [The convergence: the integration section](../convergence.md#the-positive-complement-one-ansatz-three-sectors)
- [The Wardenclyffe premise](../convergence.md#the-wardenclyffe-premise-and-the-scaled-tesla-anchor)
- [The Tesla case](../tesla/index.md)
- [Scalar hypotheses: what the formal layer can say](../formal/scalar-hypotheses.md)
- [Thread integration source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/thread_integration.py)
- [Interactive lab overview](index.md)
