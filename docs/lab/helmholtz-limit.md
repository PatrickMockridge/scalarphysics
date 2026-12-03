# Lab 08 — Exact to lumped: how good is the approximation?

**Claim:** [`helmholtz-scalar-cavity`](../claims/taxonomy.md#helmholtz-scalar-cavity) · **Status:** established mathematics · **Type:** computational report · **What this lab tests:** the exact-to-lumped condition and the scalar realization.
{: .lab-meta }

## The question

The cavity response is only useful if its lumped approximation is controlled.
The exact condition is \(x\tan x=\alpha\); the lumped model is \(x^2=\alpha\).
How good is the approximation, and what does the scalar realization add? This
lab shows the first-order error and the mass shift that would make the scalar
case falsifiable.

## Predict

Before reading the convergence table: is the relative error first order or
second order in \(\alpha\)? Does a massive scalar increase or decrease the
finite-length correction?

## The model

### The cavity model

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

### The theorem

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

### The scalar realization

The condition is field-agnostic. The derivation uses the one-dimensional wave
equation in the neck, a Neumann cavity, a Dirichlet aperture, the lumped
compliance \(C=V/(\rho c^2)\), and impedance matching. It does not use the
equation of state of a gas.

For an independent scalar field \(u=\phi\) with the same boundary conditions,
define the conjugate velocity and the characteristic impedance

\[
v_u=-\frac{\partial_xu}{i\omega\rho_u},
\qquad
Z_u=\frac{\rho_uc}{S}.
\]

The neck and cavity impedances are

\[
Z_{\rm neck}=Z_u\tan(kL),
\qquad
Z_{\rm cav}=\frac{1}{i\omega C_u}.
\]

The resonance condition \(Z_{\rm neck}+Z_{\rm cav}=0\) gives
\(\tan(kL)=S/(kV)\), hence \(x\tan x=\alpha\). The acoustic pressure is the
case \(u=p\); the scalar field is the case \(u=\phi\). The condition is the
same because the wave equation, the boundary conditions, the lumped
compliance, and the impedance ratio are the same.

A conducting cavity with Dirichlet walls is a different boundary-value problem:
it has no uniform interior mode and does not supply the lumped compliance. It
is not claimed here. The scalar realization is an independent scalar field with
Neumann cavity walls and a Dirichlet aperture.

The symbolic certificate is
[`proofs/scalar_helmholtz.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/proofs/scalar_helmholtz.py).

### The massive scalar

For a massive scalar, \(\partial_\mu\partial^\mu\phi-\mu^2\phi=0\), the neck
wavenumber is

\[
\kappa^2=\frac{\omega^2}{c^2}-\mu^2,
\qquad
x=\kappa L.
\]

The same impedance matching gives \(x\tan x=\alpha\). The lumped frequency is

\[
\omega_0^2=c^2\mu^2+\frac{c^2S}{LV},
\]

and the relative frequency correction is

\[
\frac{\omega}{\omega_0}-1
=-\frac{\alpha}{6}\frac{\alpha}{\mu^2L^2+\alpha}
+O(\alpha^2).
\]

The mass shifts the leading frequency, imposes the cutoff \(\omega>c\mu\), and
suppresses the finite-length correction. For \(\mu=0\), the correction is
\(-\alpha/6\).

The numerical certificate uses the geometry \(V=2\) L, \(L=5\) cm, neck radius
\(1.5\) cm, and \(c=343\) m s\(^{-1}\), with \(\alpha=0.01\):

| \(\beta=\mu L\) | Exact \(\omega\) (rad s\(^{-1}\)) | Lumped \(\omega\) (rad s\(^{-1}\)) | Relative error | Predicted |
|---:|---:|---:|---:|---:|
| 0 | 684.859 | 686.000 | \(-1.664\times10^{-3}\) | \(-1.667\times10^{-3}\) |
| 1 | 6894.101 | 6894.215 | \(-1.646\times10^{-5}\) | \(-1.650\times10^{-5}\) |
| 5 | 34306.837 | 34306.859 | \(-6.646\times10^{-7}\) | \(-6.664\times10^{-7}\) |
| 10 | 68603.419 | 68603.430 | \(-1.662\times10^{-7}\) | \(-1.667\times10^{-7}\) |

![Scalar and massive-scalar Helmholtz convergence](../figures/helmholtz_scalar.png#only-light)
![Scalar and massive-scalar Helmholtz convergence (dark)](../figures/helmholtz_scalar-dark.png#only-dark)

*Left: the massless exact-to-lumped error against \(\alpha\), with the
\(\alpha/6\) line. Right: the massive correction against \(\beta=\mu L\), with
the predicted suppression. The mass leaves the leading frequency and suppresses
the finite-length correction. Model output, not a measurement.*

### The numerical convergence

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
error is first order in \(\alpha\), so the convergence is linear, not quadratic.
Model output, not a measurement.*

### A geometry check

For \(V=2\) L, \(L=5\) cm, neck radius \(a=1.5\) cm, and \(c=343\) m/s:

\[
\alpha=\frac{\pi a^2L}{V}=0.017671.
\]

The exact first-mode frequency is 144.712 Hz and the lumped value is 145.138 Hz.
The relative error is \(-0.2936\%\), consistent with \(-\alpha/6=-0.2945\%\).
There is no end correction, radiation, or viscothermal loss in the model.

## What you are seeing

The error is first order in \(\alpha\), not second: the lumped model is a
controlled approximation with a known leading coefficient, not an uncontrolled
fit. The mass suppresses the correction and adds a cutoff; the suppression is
the scalar signature. The geometry check shows the coefficient at a concrete
size.

## Check

!!! question "Check"
    The same condition holds for acoustic pressure and for an independent scalar
    field. What does that prove, and what does it not prove?

??? note "Answer"
    It proves that the condition depends on the wave equation, the boundary
    conditions, the lumped compliance, and the impedance ratio, not on the gas
    equation of state. It does not prove that a physical scalar sector exists,
    that it couples, or that a conducting cavity realizes it. The scalar
    realization is conditional on the stated boundary conditions and a coupling.

## What this establishes

The strongest mathematical room the scalar claim gets in Act II is a conditional
theorem plus a falsifiable mass shift: a massive scalar cavity has a cutoff and a
suppressed correction; a massless scalar does not. The theorem is on
[the cavity-response page](../study/helmholtz-response.md).

## Reproduce

```bash
SCALAR_FIGURE_THEME=light uv run python -m sims.helmholtz_limit --quick
uv run pytest -q tests/test_proofs_helmholtz.py tests/test_sims_helmholtz_limit.py
```

The numerical table and the figure are deterministic. The source is
[`sims/helmholtz_limit.py`](https://github.com/PatrickMockridge/scalarphysics/blob/main/sims/helmholtz_limit.py).

## What it does not show

!!! warning "Model, not measurement"
    This page reports a theorem and its numerical certificate. It is not a
    measurement of a scalar field or a resonator.

The theorem covers acoustic pressure with Neumann walls and a Dirichlet
aperture; an independent scalar field with the same boundary conditions; a
massive scalar with the shift, cutoff, and suppressed correction; and the
exact-to-lumped limit. It does not model end corrections, radiation, or
viscothermal losses. The existence of a physical scalar sector with the stated
boundary conditions and a coupling is the empirical question. The
conducting-cavity electrostatic potential is a different boundary-value problem
and is not claimed.

The resonator is a scalar clock in the precise sense that its frequency is a
scalar rate of the cavity mode. The ADM lapse is a separate geometric rate; the
thermal time of the state is a third. The three are linked by the mathematics of
a scalar rate, not by an identity of the fields.

## References

- [The convergence](../convergence.md)
- [Time, proper time, and the scalar sectors](../study/time-and-scalar-sectors.md)
- [The convergence lab report](convergence.md)
- [Simulation review](../figures/simulations.md)

**Previous:** [Lab 07 — The cavity response](helmholtz-response.md) · **Next:** [Lab 09 — Two-mode transfer](tesla-resonator.md)
{: .lab-next }
