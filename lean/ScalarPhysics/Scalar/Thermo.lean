import Mathlib

/-!
A two-level passive-state no-work lemma.

For a two-level system with energies `E0 ≤ E1` and a passive population
`p0 ≥ p1`, swapping the populations does not lower the expected energy. This is
the finite-dimensional core of the statement that a passive state cannot yield
cyclic work by a population swap; it is a toy model, not a general
thermodynamic theorem.
-/

namespace ScalarPhysics.Scalar.Thermo

/-- Expected energy of a two-level population. -/
def energy (p0 p1 E0 E1 : ℝ) : ℝ :=
  p0 * E0 + p1 * E1

/-- A passive two-level state cannot gain energy by swapping its populations. -/
theorem passive_no_work (p0 p1 E0 E1 : ℝ) (hp : p1 ≤ p0) (hE : E0 ≤ E1) :
    energy p0 p1 E0 E1 ≤ energy p1 p0 E0 E1 := by
  unfold energy
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) (sub_nonneg.mpr hE)]

/-- The ground-state special case: the swap costs energy. -/
theorem ground_state_no_work (E0 E1 : ℝ) (hE : E0 ≤ E1) :
    energy 1 0 E0 E1 ≤ energy 0 1 E0 E1 := by
  simpa [energy] using hE

end ScalarPhysics.Scalar.Thermo
