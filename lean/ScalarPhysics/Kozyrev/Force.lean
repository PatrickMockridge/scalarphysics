import Mathlib

/-!
Kozyrev's force pair and its Newtonian limit.
-/

namespace ScalarPhysics.Kozyrev.Force

open Filter

/-- The additional force `(u/c2) F0`, written as a single quotient. -/
noncomputable def deltaPhi (u c2 F0 : ℝ) : ℝ := u * F0 / c2

/-- The reaction force, equal and opposite. -/
noncomputable def deltaR (u c2 F0 : ℝ) : ℝ := -(u * F0 / c2)

/-- The force pair cancels, so the model transfers no net momentum. -/
theorem force_pair_cancels (u c2 F0 : ℝ) :
    deltaPhi u c2 F0 + deltaR u c2 F0 = 0 := by
  simp [deltaPhi, deltaR]

/-- As `c2 -> infinity`, the additional force tends to zero. -/
theorem newtonian_limit (u F0 : ℝ) :
    Filter.Tendsto (fun c2 : ℝ => deltaPhi u c2 F0) Filter.atTop (nhds 0) := by
  simpa [deltaPhi] using
    (Filter.Tendsto.const_div_atTop (l := Filter.atTop) tendsto_id (u * F0))

end ScalarPhysics.Kozyrev.Force
