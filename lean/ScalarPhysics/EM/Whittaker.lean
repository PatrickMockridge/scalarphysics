import Mathlib
import ScalarPhysics.EM.Gauge

/-!
The TE/TM mode basis behind Whittaker's two-scalar representation.

For a plane wave with wavevector `k` and frequency `omega`, the two Hertz
vectors give the transverse basis

  e_F = k^2 zhat - k_z k,   e_G = -omega (k x zhat).

Both are transverse to `k` and orthogonal to each other. This is the
finite-dimensional content of the two-scalar representation; it does not add a
third propagating mode.
-/

namespace ScalarPhysics.EM.Whittaker

open ScalarPhysics.EM.Gauge (cross)

/-- Euclidean dot product on `Fin 3 → ℝ`. -/
def dot (a b : Fin 3 → ℝ) : ℝ :=
  a 0 * b 0 + a 1 * b 1 + a 2 * b 2

/-- The `z` unit vector. -/
def zhat : Fin 3 → ℝ := ![0, 0, 1]

/-- The TM/TE basis vector `e_F = k^2 zhat - k_z k`. -/
def eF (k : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![-(k 2 * k 0), -(k 2 * k 1), dot k k - k 2 * k 2]

/-- The TE basis vector `e_G = -omega (k x zhat)`. -/
def eG (k : Fin 3 → ℝ) (omega : ℝ) : Fin 3 → ℝ :=
  fun i => -omega * cross k zhat i

theorem eF_transverse (k : Fin 3 → ℝ) : dot k (eF k) = 0 := by
  simp [dot, eF]
  ring

theorem eG_transverse (k : Fin 3 → ℝ) (omega : ℝ) :
    dot k (eG k omega) = 0 := by
  simp [dot, eG, zhat, cross]
  ring

theorem eF_eG_orthogonal (k : Fin 3 → ℝ) (omega : ℝ) :
    dot (eF k) (eG k omega) = 0 := by
  simp [dot, eF, eG, zhat, cross]
  ring

/-- The two basis vectors are transverse and orthogonal, the mode-level TE/TM statement. -/
theorem whittaker_basis_transverse (k : Fin 3 → ℝ) (omega : ℝ) :
    dot k (eF k) = 0 ∧ dot k (eG k omega) = 0 ∧
      dot (eF k) (eG k omega) = 0 :=
  ⟨eF_transverse k, eG_transverse k omega, eF_eG_orthogonal k omega⟩

end ScalarPhysics.EM.Whittaker
