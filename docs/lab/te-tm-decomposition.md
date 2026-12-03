# Lab 03 — Whittaker's two scalars: representation or third mode?

**Claim:** [`whittaker-decomposition`](../claims/taxonomy.md#whittaker-decomposition) · **Status:** established mathematics · **Type:** interactive model · **What this lab tests:** the rank-two representation.
{: .lab-meta }

## The question

Whittaker's theorem says that two scalar potentials reproduce any source-free
electromagnetic field. The scalar question is whether they add a third mode. This
lab shows the decomposition: two Hertz sectors, two power fractions, and a
reconstruction that closes. The two scalars are a representation of the two
transverse modes, not a new polarization.

## Predict

Before moving the polarization angle: at \(\psi=0^\circ\), which sector carries
all the power? At \(\psi=90^\circ\)? Do the two power fractions ever sum to
more than one?

## The model

<div class="lab" data-lab="te-tm-decomposition">
<div class="lab-stage">
<canvas class="lab-canvas" width="960" height="540" role="img" aria-labelledby="te-desc">
A wavevector and a transverse electric-field vector, with projections onto the
TE and TM Hertz-sector directions.
</canvas>
<p class="lab-caption">A transverse field split into the F (TM) and G (TE) Hertz sectors. The split is a representation, not a third mode. Model output, not a measurement.</p>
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

### What the model computes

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

## What you are seeing

The vector diagram splits the transverse field into the F and G sectors. The
readout shows the two power fractions, their sum, and the reconstruction error.
At every angle the sum is one and the reconstruction closes; the split is a
change of basis, not a new mode.

## Check

!!! question "Check"
    Set \(\psi=0^\circ\), then \(\psi=90^\circ\). Which sector carries all the
    power in each case? What do the power fractions sum to, and what happens to
    the reconstruction error?

??? note "Answer"
    At \(\psi=0^\circ\), all power is in the TE/G sector; at
    \(\psi=90^\circ\), all power is in the TM/F sector. The fractions sum to one
    at every angle, and the reconstruction error stays at machine zero. Two
    scalars reproduce the same transverse field; they add no third mode.

## What this establishes

Two scalars are a rank-two representation of the two transverse modes. They do
not add a third mode. This is C2 on
[the scalar sector](../study/scalar-sector.md); the derivation is on
[Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md).

## Static fallback

![TE/TM power fractions and Proca weight](../figures/te_tm_decomposition.png#only-light)
![TE/TM power fractions and Proca weight](../figures/te_tm_decomposition-dark.png#only-dark)

*The PNG is the reproducible static version. Model output, not a measurement.*

## What it does not show

!!! warning "Model, not measurement"
    This canvas is a browser schematic. It is not a measurement, fit, or
    detection. The decomposition adds no longitudinal polarization.

The vector diagram is a schematic; the reconstruction error is a numerical
check, not a physical signal. The representation is exact for nonzero transverse
wavevector; the degenerate axis is a coordinate artifact, not a new mode.

## References

- [Whittaker's two scalars](../maxwell/04-whittaker-two-scalars.md)
- [Whittaker's two potentials: a representation, not a new mode](../essays/0001-whittaker-two-potentials.md)
- [Python source](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/te_tm_decomposition.py)

**Previous:** [Lab 02 — Gauge is not a mode](gauge-invariance.md) · **Next:** [Lab 04 — The Proca cost](proca-longitudinal.md)
{: .lab-next }
