import Mathlib

/-!
Link-budget scaling for a fixed-aperture channel.

The received power falls as `1/d^2`. This is the standard Friis scaling; it is
not a model of a hypothetical scalar channel.
-/

namespace ScalarPhysics.Scalar.Signal

/-- Friis received power. -/
noncomputable def linkPower (P Gt Gr d lambda : ℝ) : ℝ :=
  P * Gt * Gr * (lambda / (4 * Real.pi * d)) ^ 2

/-- Doubling the distance quarters the received power. -/
theorem link_power_double_distance (P Gt Gr d lambda : ℝ) (hd : d ≠ 0) :
    linkPower P Gt Gr (2 * d) lambda = linkPower P Gt Gr d lambda / 4 := by
  unfold linkPower
  field_simp [hd]
  ring

end ScalarPhysics.Scalar.Signal
