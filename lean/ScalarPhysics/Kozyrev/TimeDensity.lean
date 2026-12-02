import Mathlib

/-!
The Gauss-flux no-go for a static radial `1/r` influence, and the finite-speed
delay dichotomy. The no-go is conditional on a conservative radial field with
constant flux.
-/

namespace ScalarPhysics.Kozyrev.TimeDensity

open Filter

/-- Flux through a sphere of radius `r` for a radial field `E`. -/
noncomputable def flux (E : ℝ → ℝ) (r : ℝ) : ℝ :=
  4 * Real.pi * r ^ 2 * E r

/-- Constant flux forces a `1/r^2` radial field. -/
theorem inverse_square_of_constant_flux (E : ℝ → ℝ) (Q : ℝ)
    (h : ∀ r > 0, flux E r = Q) :
    ∀ r > 0, E r = Q / (4 * Real.pi * r ^ 2) := by
  intro r hr
  have hf := h r hr
  rw [flux] at hf
  have hden : (4 * Real.pi * r ^ 2) ≠ 0 := by positivity
  field_simp [hden]
  linarith

/-- A literal `1/r` radial field cannot have constant flux unless the flux is zero. -/
theorem no_inverse_r_with_constant_flux (A Q : ℝ) (hQ : Q ≠ 0)
    (h : ∀ r > 0, flux (fun r => A / r) r = Q) : False := by
  have h1 := h 1 (by norm_num)
  have h2 := h 2 (by norm_num)
  simp [flux] at h1 h2
  have hq0 : Q = 0 := by
    nlinarith [Real.pi_pos]
  exact hQ hq0

/-- A finite causal speed gives a positive delay. -/
noncomputable def delay (d c2 : ℝ) : ℝ := d / c2

theorem finite_speed_delay_pos (d c2 : ℝ) (hd : 0 < d) (hc : 0 < c2) :
    0 < delay d c2 := by
  exact div_pos hd hc

theorem delay_zero_iff (d c2 : ℝ) (hc : c2 ≠ 0) :
    delay d c2 = 0 ↔ d = 0 := by
  simp [delay, hc]

theorem delay_tendsto_zero_atTop (d : ℝ) :
    Filter.Tendsto (fun c2 : ℝ => delay d c2) Filter.atTop (nhds 0) := by
  simpa [delay] using
    (Filter.Tendsto.const_div_atTop (l := Filter.atTop) tendsto_id d)

end ScalarPhysics.Kozyrev.TimeDensity
