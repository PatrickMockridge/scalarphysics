import Mathlib

/-!
Source arithmetic for the Kozyrev C10 reconstruction.

These are exact rational identities. They check what the quoted numbers say;
they do not assert that the experiments are correct.
-/

namespace ScalarPhysics.Kozyrev.Arithmetic

/-- Kozyrev's additional-force ratio for rotor speed `u` and causal speed `c2`. -/
def weightRatio (u c2 : ℚ) : ℚ := u / c2

/-- The 25 m/s, 700 km/s example gives `1/28000`. -/
theorem weight_ratio_25_700000 : weightRatio 25 700000 = 1 / 28000 := by
  norm_num [weightRatio]

/-- Kozyrev's eq. (7) with the free factor `alpha = 2` and the 350 km/s unit. -/
theorem c2_alpha_two : (2 : ℚ) * 350 = 700 := by
  norm_num

end ScalarPhysics.Kozyrev.Arithmetic
