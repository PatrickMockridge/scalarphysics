import Mathlib

/-!
Momentum-space Proca algebra.

The massive-vector equation implies both the Lorenz condition and the mass
shell. The massless equation retains the gauge shift. This is the algebraic
core of the longitudinal-mode dichotomy.
-/

namespace ScalarPhysics.EM.Proca

/-- Minkowski dot product with signature `(+,-,-,-)`. -/
def mdot (u v : Fin 4 → ℝ) : ℝ :=
  u 0 * v 0 - u 1 * v 1 - u 2 * v 2 - u 3 * v 3

/-- Momentum-space Proca equation `(k² - m²) A^μ - k^μ (k·A) = 0`. -/
def proca (m2 : ℝ) (k A : Fin 4 → ℝ) : Fin 4 → ℝ :=
  fun μ => (mdot k k - m2) * A μ - k μ * mdot k A

/-- Contracting the Proca equation with `k` gives `-m² (k·A)`. -/
theorem contract_proca (m2 : ℝ) (k A : Fin 4 → ℝ) :
    mdot k (proca m2 k A) = -m2 * mdot k A := by
  simp [mdot, proca]
  ring

/-- A nonzero massive Proca mode satisfies the Lorenz condition and the mass shell. -/
theorem proca_mass_shell {m2 : ℝ} (hm : m2 ≠ 0) {k A : Fin 4 → ℝ}
    (h : proca m2 k A = 0) (hA : A ≠ 0) :
    mdot k A = 0 ∧ mdot k k = m2 := by
  have hc : mdot k (proca m2 k A) = 0 := by
    rw [h]
    simp [mdot]
  rw [contract_proca] at hc
  have hkA : mdot k A = 0 := by
    have : m2 * mdot k A = 0 := by linarith
    exact (mul_eq_zero.mp this).resolve_left hm
  constructor
  · exact hkA
  · obtain ⟨μ, hμ⟩ : ∃ μ, A μ ≠ 0 := by
      by_contra hzero
      apply hA
      funext μ
      by_contra hne
      exact hzero ⟨μ, hne⟩
    have hμeq := congrFun h μ
    simp [proca, hkA] at hμeq
    have : mdot k k - m2 = 0 := hμeq.resolve_right hμ
    linarith

/-- The massless Proca equation is gauge invariant under `A ↦ A + lam k`. -/
theorem proca_massless_gauge (k A : Fin 4 → ℝ) (lam : ℝ) :
    proca 0 k (fun μ => A μ + lam * k μ) = proca 0 k A := by
  funext μ
  simp [proca, mdot]
  ring

end ScalarPhysics.EM.Proca
