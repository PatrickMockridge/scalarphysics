import Mathlib

/-!
1+1D Lorentz no-gos: a spacelike signal admits a frame with reversed time
order, and an energy-only transfer is not momentum-free after a boost.
-/

namespace ScalarPhysics.Kozyrev.Relativity

/-- Lorentz factor in units `c = 1`. -/
noncomputable def gamma (v : ℝ) : ℝ :=
  1 / Real.sqrt (1 - v ^ 2)

theorem gamma_pos {v : ℝ} (hv : |v| < 1) : 0 < gamma v := by
  unfold gamma
  apply div_pos zero_lt_one
  apply Real.sqrt_pos.mpr
  nlinarith [abs_lt.mp hv]

/-- Lorentz time in units `c = 1`. -/
noncomputable def boostTime (t x v : ℝ) : ℝ :=
  gamma v * (t - v * x)

/-- For `0 < t < x`, some boost reverses the time order. -/
theorem exists_boost_reverses_spacelike (t x : ℝ) (ht : 0 < t) (hx : t < x) :
    ∃ v, |v| < 1 ∧ boostTime t x v < 0 := by
  have hxpos : 0 < x := lt_trans ht hx
  let v := (t / x + 1) / 2
  have hratio : 0 < t / x := div_pos ht hxpos
  have hratio_lt : t / x < 1 := (div_lt_one hxpos).mpr hx
  have hv : |v| < 1 := by
    rw [abs_lt]
    constructor <;> dsimp [v] <;> linarith
  refine ⟨v, hv, ?_⟩
  have hdiff : t - v * x < 0 := by
    dsimp [v]
    field_simp [hxpos.ne']
    nlinarith
  exact mul_neg_of_pos_of_neg (gamma_pos hv) hdiff

/-- Momentum after a boost, for a state with zero momentum in the original frame. -/
noncomputable def boostMomentum (E v : ℝ) : ℝ :=
  -gamma v * v * E

theorem energy_only_has_momentum_after_boost (E v : ℝ) (hE : E ≠ 0)
    (hv : v ≠ 0) (h : |v| < 1) :
    boostMomentum E v ≠ 0 := by
  unfold boostMomentum
  have hg : gamma v ≠ 0 := ne_of_gt (gamma_pos h)
  exact mul_ne_zero (mul_ne_zero (neg_ne_zero.mpr hg) hv) hE

end ScalarPhysics.Kozyrev.Relativity
