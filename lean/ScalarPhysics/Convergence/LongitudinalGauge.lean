import Mathlib
import ScalarPhysics.EM.Gauge
import ScalarPhysics.EM.Whittaker

/-!
The longitudinal part of a plane-wave vector potential is pure gauge.

For a nonzero wavevector `k`, split `A` into a transverse part and a piece
along `k`. The removed piece is a gauge shift; `E` and `B` are unchanged.
This is the machine-checked finite-dimensional form of "a representation is
not a mode": the standard potential cannot supply a third physical
polarization.
-/

namespace ScalarPhysics.Convergence.LongitudinalGauge

open ScalarPhysics.EM.Gauge (electric magnetic gauge_invariance)
open ScalarPhysics.EM.Whittaker (dot)

/-- The coefficient of `A` along `k`. -/
noncomputable def longitudinalCoefficient (k A : Fin 3 → ℝ) : ℝ :=
  dot k A / dot k k

/-- Remove the longitudinal part of `A` along `k`.

The `+ -(c * k)` form is definitionally the gauge shift used below. -/
noncomputable def transversePart (k A : Fin 3 → ℝ) : Fin 3 → ℝ :=
  fun i => A i + -(longitudinalCoefficient k A * k i)

/-- For nonzero `k`, the transverse part satisfies `k · A_perp = 0`. -/
theorem dot_transversePart (k A : Fin 3 → ℝ) (hkk : dot k k ≠ 0) :
    dot k (transversePart k A) = 0 := by
  calc
    dot k (transversePart k A)
        = dot k A - longitudinalCoefficient k A * dot k k := by
          simp [transversePart, longitudinalCoefficient, dot]
          ring
    _ = dot k A - dot k A := by
          rw [longitudinalCoefficient, div_mul_cancel₀ _ hkk]
    _ = 0 := sub_self _

/-- Replacing `A` by its transverse part and shifting `φ` by `-c ω`
is a gauge transformation: `E` and `B` are unchanged. -/
theorem longitudinal_part_is_gauge
    (ω : ℝ) (A : Fin 3 → ℝ) (φ : ℝ) (k : Fin 3 → ℝ) :
    electric ω (transversePart k A)
        (φ - longitudinalCoefficient k A * ω) k = electric ω A φ k ∧
      magnetic (transversePart k A) k = magnetic A k := by
  have h := gauge_invariance ω A φ k (-(longitudinalCoefficient k A))
  change electric ω (fun i => A i + -(longitudinalCoefficient k A * k i))
      (φ - longitudinalCoefficient k A * ω) k = electric ω A φ k ∧
    magnetic (fun i => A i + -(longitudinalCoefficient k A * k i)) k =
      magnetic A k
  simpa [sub_eq_add_neg] using h

end ScalarPhysics.Convergence.LongitudinalGauge
