# Computational lab: the Helmholtz exact-to-lumped limit

**Companion:** [The convergence](../convergence.md) and
[time, proper time, and the scalar sectors](../study/time-and-scalar-sectors.md)

!!! warning "Computational report, not a measurement"
    This page reports a symbolic certificate and a numerical convergence study.
    It is not a measurement of a scalar field, a gravitational clock, or a
    physical Helmholtz resonator.

## The model

A cavity of volume \(V\) and sound speed \(c\) is connected to the exterior by a
one-dimensional neck of length \(L\), area \(S\), and density \(\rho\). The
cavity is a lumped compliance \(C=V/(\rho c^2)\), and the neck is a duct with an
open outer end. With \(x=kL\) and \(\alpha=SL/V\), the first resonance is

\[
x\tan x=\alpha.
\]

The lumped Helmholtz model replaces the neck by a mass and the cavity by a
spring:

\[
x^2=\alpha,
\qquad
\omega_0=c\sqrt{\frac{S}{LV}}.
\]

## The theorem

The exact condition has the expansion

\[
x\tan x=x^2+\frac{x^4}{3}+\frac{2x^6}{15}+\frac{17x^8}{315}+O(x^{10}).
\]

Inverting the series in \(y=x^2\) gives

\[
y=\alpha-\frac{\alpha^2}{3}+\frac{4\alpha^3}{45}+O(\alpha^4),
\]

and therefore

\[
\frac{x}{\sqrt{\alpha}}=1-\frac{\alpha}{6}+O(\alpha^2).
\]

The relative frequency error is

\[
\frac{\omega_{\rm exact}}{\omega_{\rm lumped}}-1
=-\frac{\alpha}{6}+O(\alpha^2).
\]

The symbolic certificate is
[`proofs/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/helmholtz_limit.py).
It reports a residual of zero through the retained order and a leading
coefficient of \(-1/6\).

## The numerical convergence

The script solves \(x\tan x=\alpha\) on the first branch and compares the exact
root with \(\sqrt{\alpha}\). The fitted slopes are \(0.999177\) against
\(\alpha\) and \(2.001341\) against \(x\), and the observed leading ratio is
\(-0.166664\).

| \(\alpha\) | Exact \(x\) | Lumped \(x\) | Relative error | Error divided by \(\alpha\) |
|---|---|---|---|---|
| \(1.0\times10^{-4}\) | 0.00999983 | 0.01000000 | \(-1.6666\times10^{-5}\) | \(-0.166664\) |
| \(3.0\times10^{-4}\) | 0.01731964 | 0.01732051 | \(-4.9997\times10^{-5}\) | \(-0.166658\) |
| \(1.0\times10^{-3}\) | 0.03161751 | 0.03162278 | \(-1.6664\times10^{-4}\) | \(-0.166636\) |
| \(3.0\times10^{-3}\) | 0.05474488 | 0.05477226 | \(-4.9973\times10^{-4}\) | \(-0.166575\) |
| \(1.0\times10^{-2}\) | 0.09983364 | 0.10000000 | \(-1.6636\times10^{-3}\) | \(-0.166361\) |
| \(3.0\times10^{-2}\) | 0.17234380 | 0.17320508 | \(-4.9726\times10^{-3}\) | \(-0.165753\) |

![Relative frequency error of the lumped Helmholtz model versus alpha](../figures/helmholtz_limit.png#only-light)
![Relative frequency error of the lumped Helmholtz model versus alpha (dark)](../figures/helmholtz_limit-dark.png#only-dark)

*The points are the exact numerical error; the dashed line is \(\alpha/6\). The
error is first order in \(\alpha\), so the convergence is linear, not quadratic.*

## A geometry check

For \(V=2\) L, \(L=5\) cm, neck radius \(a=1.5\) cm, and \(c=343\) m/s:

\[
\alpha=\frac{\pi a^2L}{V}=0.017671.
\]

The exact first-mode frequency is 144.712 Hz and the lumped value is 145.138 Hz.
The relative error is \(-0.2936\%\), consistent with \(-\alpha/6=-0.2945\%\).
There is no end correction, radiation, or viscothermal loss in the model.

## Reproduce

```bash
SCALAR_FIGURE_THEME=light uv run python -m sims.helmholtz_limit --quick
uv run pytest -q tests/test_proofs_helmholtz.py tests/test_sims_helmholtz_limit.py
```

The numerical table and the figure are deterministic. The source is
[`sims/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_limit.py).

## What this does not show

- No scalar-vacuum mode.
- No physical clock field.
- No end correction, radiation, or loss model.
- No measurement of a resonator.

The result is a mathematical statement about the one-dimensional duct-cavity
model. It is the acoustic clock analogue used in
[the convergence](../convergence.md), not an identification of acoustic and
gravitational proper time.

## References

- [The convergence](../convergence.md)
- [Time, proper time, and the scalar sectors](../study/time-and-scalar-sectors.md)
- [The convergence lab report](convergence.md)
- [Simulation review](../figures/simulations.md)
