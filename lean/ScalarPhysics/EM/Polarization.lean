import Mathlib
import ScalarPhysics.EM.Whittaker

/-!
The transverse-plane dimension count.

For a nonzero wavevector `k`, the solutions of `k · E = 0` form a 2-dimensional
subspace of `Fin 3 → ℝ`: the two physical transverse polarizations. The gauge
quotient removes the longitudinal direction; the mode count is the transverse
dimension.
-/

namespace ScalarPhysics.EM.Polarization

open ScalarPhysics.EM.Whittaker (dot)

/-- The linear functional `E ↦ k · E`. -/
noncomputable def dotK (k : Fin 3 → ℝ) : (Fin 3 → ℝ) →ₗ[ℝ] ℝ where
  toFun E := dot k E
  map_add' x y := by
    simp [dot]
    ring
  map_smul' c x := by
    simp [dot]
    ring

/-- The transverse plane `{E | k · E = 0}`. -/
noncomputable def transverse (k : Fin 3 → ℝ) : Submodule ℝ (Fin 3 → ℝ) :=
  LinearMap.ker (dotK k)

/-- A nonzero `k` leaves a 2-dimensional transverse plane. -/
theorem finrank_transverse (k : Fin 3 → ℝ) (hk : k ≠ 0) :
    Module.finrank ℝ (transverse k) = 2 := by
  obtain ⟨i, hi⟩ : ∃ i, k i ≠ 0 := by
    by_contra hzero
    apply hk
    funext i
    by_contra hne
    exact hzero ⟨i, hne⟩
  have hsurj : Function.Surjective (dotK k) := by
    intro y
    fin_cases i
    · refine ⟨![y / k 0, 0, 0], ?_⟩
      simp [dotK, dot]
      field_simp [show k 0 ≠ 0 by simpa using hi]
    · refine ⟨![0, y / k 1, 0], ?_⟩
      simp [dotK, dot]
      field_simp [show k 1 ≠ 0 by simpa using hi]
    · refine ⟨![0, 0, y / k 2], ?_⟩
      simp [dotK, dot]
      field_simp [show k 2 ≠ 0 by simpa using hi]
  have hrange : Module.finrank ℝ (LinearMap.range (dotK k)) = 1 := by
    rw [LinearMap.range_eq_top.mpr hsurj]
    simp
  have hV : Module.finrank ℝ (Fin 3 → ℝ) = 3 := by
    simp
  have h := LinearMap.finrank_range_add_finrank_ker (dotK k)
  rw [hV, hrange] at h
  have : Module.finrank ℝ (transverse k) = 2 := by
    change Module.finrank ℝ (LinearMap.ker (dotK k)) = 2
    omega
  exact this

end ScalarPhysics.EM.Polarization
