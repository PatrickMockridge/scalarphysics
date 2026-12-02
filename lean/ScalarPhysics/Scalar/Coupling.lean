import Mathlib

/-!
The derivative-coupling no-force lemma in momentum space.

A purely derivative coupling `tau (k · J)` vanishes for a conserved current
with `k · J = 0`. This is the algebraic core of the statement that a massless
scalar with only derivative coupling to a conserved current has no static
force.
-/

namespace ScalarPhysics.Scalar.Coupling

/-- Euclidean dot product on `Fin 3 → ℝ`. -/
def dot (a b : Fin 3 → ℝ) : ℝ :=
  a 0 * b 0 + a 1 * b 1 + a 2 * b 2

/-- Momentum-space interaction vertex for a derivative coupling. -/
def interaction (tau : ℝ) (k J : Fin 3 → ℝ) : ℝ :=
  tau * dot k J

/-- A conserved current (`k · J = 0`) gives a vanishing derivative coupling. -/
theorem derivative_coupling_no_force (tau : ℝ) (k J : Fin 3 → ℝ)
    (h : dot k J = 0) : interaction tau k J = 0 := by
  simp [interaction, h]

end ScalarPhysics.Scalar.Coupling
