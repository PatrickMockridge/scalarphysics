import Mathlib

/-!
Plane-wave gauge invariance.

The physical content is the mode algebra: a gauge shift along the wavevector
changes the scalar potential and leaves the electric and magnetic mode
vectors unchanged. This is the finite-dimensional core of the continuum
statement.
-/

namespace ScalarPhysics.EM.Gauge

/-- The cross product on `Fin 3 → ℝ`. -/
def cross (a b : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![a 1 * b 2 - a 2 * b 1,
    a 2 * b 0 - a 0 * b 2,
    a 0 * b 1 - a 1 * b 0]

@[simp]
theorem cross_self (a : Fin 3 → ℝ) : cross a a = 0 := by
  funext i
  fin_cases i <;> simp [cross] <;> ring

/-- Electric mode vector for a plane wave. -/
def electric (ω : ℝ) (A : Fin 3 → ℝ) (φ : ℝ) (k : Fin 3 → ℝ) : Fin 3 → ℝ :=
  fun i => ω * A i - k i * φ

/-- Magnetic mode vector for a plane wave. -/
def magnetic (A : Fin 3 → ℝ) (k : Fin 3 → ℝ) : Fin 3 → ℝ :=
  cross k A

/-- A gauge shift `A ↦ A + λ k`, `φ ↦ φ + λ ω` leaves the mode fields fixed. -/
theorem gauge_invariance (ω : ℝ) (A : Fin 3 → ℝ) (φ : ℝ) (k : Fin 3 → ℝ)
    (lam : ℝ) :
    electric ω (fun i => A i + lam * k i) (φ + lam * ω) k = electric ω A φ k ∧
      magnetic (fun i => A i + lam * k i) k = magnetic A k := by
  constructor
  · funext i
    simp [electric]
    ring
  · funext i
    fin_cases i <;> simp [magnetic, cross] <;> ring

end ScalarPhysics.EM.Gauge
