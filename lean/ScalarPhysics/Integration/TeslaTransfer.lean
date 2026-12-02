import Mathlib

/-!
Finite checks for the near-tower earth-return anchor. The quasi-static
ground-return voltage falls as one over range squared, and the normalized
two-mode transfer is bounded by one. These are algebraic statements about a toy
model, not measurements and not a demonstration that Wardenclyffe worked.
-/

namespace ScalarPhysics.Integration.TeslaTransfer

/-- Quasi-static ground-return voltage across a radial separation `d` at range
`r` for a hemispherical electrode in a uniform half-space. -/
noncomputable def groundVoltage (ρ I d r : ℝ) : ℝ :=
  ρ * I * d / (2 * Real.pi * r ^ 2)

/-- Doubling the range quarters the ground-return voltage. -/
theorem ground_voltage_double_distance (ρ I d r : ℝ) (hr : r ≠ 0) :
    groundVoltage ρ I d (2 * r) = groundVoltage ρ I d r / 4 := by
  unfold groundVoltage
  have h2 : (2 * r) ≠ 0 := mul_ne_zero (by norm_num) hr
  have hr2 : r ^ 2 ≠ 0 := pow_ne_zero 2 hr
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [h2, hr2, hpi]
  ring

/-- Positive inputs give a positive ground-return voltage. -/
theorem ground_voltage_pos (ρ I d r : ℝ)
    (hρ : 0 < ρ) (hI : 0 < I) (hd : 0 < d) (hr : 0 < r) :
    0 < groundVoltage ρ I d r := by
  unfold groundVoltage
  have hpi : 0 < Real.pi := Real.pi_pos
  positivity

/-- Normalized two-mode power transfer for coupling `κ`. -/
noncomputable def twoModeEfficiency (κ : ℝ) : ℝ :=
  4 * κ ^ 2 / (1 + κ ^ 2) ^ 2

/-- The normalized two-mode transfer is nonnegative. -/
theorem two_mode_efficiency_nonneg (κ : ℝ) :
    0 ≤ twoModeEfficiency κ := by
  unfold twoModeEfficiency
  positivity

/-- The normalized two-mode transfer is bounded by one. -/
theorem two_mode_efficiency_le_one (κ : ℝ) :
    twoModeEfficiency κ ≤ 1 := by
  unfold twoModeEfficiency
  have hden : 0 < (1 + κ ^ 2) ^ 2 := by positivity
  rw [div_le_one hden]
  nlinarith [sq_nonneg (κ ^ 2 - 1)]

/-- At zero coupling the normalized transfer vanishes. -/
theorem two_mode_efficiency_zero :
    twoModeEfficiency 0 = 0 := by
  norm_num [twoModeEfficiency]

/-- At unit coupling the normalized transfer reaches one. -/
theorem two_mode_efficiency_one :
    twoModeEfficiency 1 = 1 := by
  norm_num [twoModeEfficiency]

/-- The passive fraction used by `proofs/tesla.py::passive_efficiency`. -/
noncomputable def passiveFraction (k : ℝ) : ℝ := 1 / (1 + k)

/-- The passive certificate fraction lies in the unit interval for nonnegative
coupling. -/
theorem passive_fraction_bounds (k : ℝ) (hk : 0 ≤ k) :
    0 < passiveFraction k ∧ passiveFraction k ≤ 1 := by
  constructor
  · unfold passiveFraction
    have hden : 0 < 1 + k := by linarith
    exact div_pos (by norm_num) hden
  · unfold passiveFraction
    rw [div_le_one (by linarith)]
    linarith

end ScalarPhysics.Integration.TeslaTransfer
