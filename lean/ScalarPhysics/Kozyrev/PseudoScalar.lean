import Mathlib

/-!
Kozyrev's pseudo-scalar sign and the mirror-covariance observation.

Only the ratio `u/c2` appears in the additional force; a simultaneous sign
flip of `u`, `c2`, and the axis vector leaves it invariant. This is a
model-level observation, not an empirical result.
-/

namespace ScalarPhysics.Kozyrev.PseudoScalar

/-- Kozyrev's `c2 = dx/dt`. -/
noncomputable def c2 (dx dt : ℝ) : ℝ := dx / dt

/-- Reversing the spatial difference reverses the sign of `c2`. -/
theorem c2_parity (dx dt : ℝ) :
    c2 (-dx) dt = -c2 dx dt := by
  simp [c2, neg_div]

/-- The additional force along the axis `j`. -/
noncomputable def additionalForce (u c2 j F0 : ℝ) : ℝ := j * (u / c2) * F0

/-- Under a mirror, the ratio `u/c2` is invariant and the force flips with `j`. -/
theorem mirror_covariance (u c2 j F0 : ℝ) :
    additionalForce (-u) (-c2) (-j) F0 = -additionalForce u c2 j F0 := by
  simp [additionalForce, div_neg, neg_div]

/-- The scalar ratio is invariant under a simultaneous sign flip. -/
theorem ratio_invariant (u c2 : ℝ) : (-u) / (-c2) = u / c2 := by
  simp [div_neg, neg_div]

end ScalarPhysics.Kozyrev.PseudoScalar
