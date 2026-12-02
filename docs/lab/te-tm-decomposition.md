# Interactive lab: Whittaker TE/TM decomposition

**Companion:** [Whittaker's two scalars: TE/TM without a third mode](../maxwell/04-whittaker-two-scalars.md)

**Claims touched:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition)

!!! warning "Toy model, not a measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. The decomposition adds no longitudinal polarization.

<div class="lab" data-lab="te-tm-decomposition">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="te-desc">
A wavevector and a transverse electric-field vector, with projections onto the
TE and TM Hertz-sector directions.
</canvas>
<p id="te-desc" class="sr-only">
A three-dimensional vector diagram. The wavevector points obliquely; the
electric field lies in the plane perpendicular to it and is split into a TE
component and a TM component.
</p>
</div>
<div class="lab-controls" role="group" aria-label="TE/TM decomposition controls">
<label>Polarization angle &psi;
<input type="range" data-control="psi" min="0" max="90" step="1" value="37">
<output class="lab-output" data-output="psi"></output>
</label>
<label>Wavevector angle &theta;
<input type="range" data-control="theta" min="10" max="80" step="1" value="35">
<output class="lab-output" data-output="theta"></output>
</label>
<label>View yaw
<input type="range" data-control="yaw" min="0" max="360" step="1" value="35">
<output class="lab-output" data-output="yaw"></output>
</label>
<label>View pitch
<input type="range" data-control="pitch" min="5" max="60" step="1" value="20">
<output class="lab-output" data-output="pitch"></output>
</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-plane" checked> Show transverse plane</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-projections" checked> Show projections</label>
<label class="lab-control-row"><input type="checkbox" data-control="show-labels" checked> Show labels</label>
<div class="lab-buttons">
<button type="button" data-action="reset">Reset</button>
</div>
</div>
<div class="lab-legend">
<span class="legend-f">F (TM)</span>
<span class="legend-g">G (TE)</span>
</div>
<p class="lab-readout" data-readout aria-live="polite"></p>
<details class="lab-data">
<summary>Text summary and current values</summary>
<table>
<tr><th>Polarization &psi;</th><td data-value="psi"></td></tr>
<tr><th>Wavevector angle &theta;</th><td data-value="theta"></td></tr>
<tr><th>P<sub>TM</sub></th><td data-value="p-tm"></td></tr>
<tr><th>P<sub>TE</sub></th><td data-value="p-te"></td></tr>
<tr><th>P<sub>TM</sub> + P<sub>TE</sub></th><td data-value="sum"></td></tr>
<tr><th>|E<sub>z</sub>|/|E| in TM sector</th><td data-value="tm-z"></td></tr>
<tr><th>|E<sub>z</sub>|/|E| in TE sector</th><td data-value="te-z"></td></tr>
<tr><th>Relative reconstruction error</th><td data-value="recon"></td></tr>
</table>
</details>
<p class="lab-error" hidden>The interactive canvas could not load. The static figure and equations below still apply.</p>
<noscript><p>JavaScript is disabled. See the static TE/TM figure and the derivation page below.</p></noscript>
</div>

## What the demo computes

With \(\mathbf k=k(\sin\theta,0,\cos\theta)\), the Hertz-sector basis is

\[
\mathbf e_F=k^2\hat{\mathbf z}-k_z\mathbf k,\qquad
\mathbf e_G=-\omega\,\mathbf k\times\hat{\mathbf z}.
\]

A transverse field \(\mathbf E=\cos\psi\,\mathbf e_1+\sin\psi\,\mathbf e_2\)
decomposes as

\[
\mathbf E=F\mathbf e_F+G\mathbf e_G.
\]

For this geometry the power fractions are \(P_{\rm TM}=\sin^2\psi\) and
\(P_{\rm TE}=\cos^2\psi\). The reconstruction error is a numerical check, not a
physical signal.

## What it does not show

- No third mode: \(F\) and \(G\) are two scalars representing the same two
  transverse polarizations.
- No longitudinal polarization: \(\mathbf e_G\) has no \(z\) component, and the
  full field remains transverse.
- No measurement: the vector diagram is a schematic.

## Try this

1. Set \(\psi=0^\circ\): all power is in the TE/G sector.
2. Set \(\psi=90^\circ\): all power is in the TM/F sector.
3. Rotate the view. The split does not change; the decomposition is tied to the
   wavevector and the chosen Hertz axis, not to the camera.

## Static fallback

![TE/TM power fractions and Proca weight](../figures/te_tm_decomposition.png#only-light)
![TE/TM power fractions and Proca weight](../figures/te_tm_decomposition-dark.png#only-dark)

*The PNG is the reproducible static version; the canvas is an illustration, not
a measurement.*

## References

- [Whittaker's two scalars: TE/TM without a third mode](../maxwell/04-whittaker-two-scalars.md)
- [Whittaker's two potentials: a representation, not a new radiation mode](../essays/0001-whittaker-two-potentials.md)
- [TE/TM diagram](../figures/te_tm_decomposition.png)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/te_tm_decomposition.py)
- [Interactive lab overview](index.md)
