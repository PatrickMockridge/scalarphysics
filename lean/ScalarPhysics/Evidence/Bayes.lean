import Mathlib

/-!
Finite rational Bayes algebra for the evidential audit. These theorems are
about a stated finite probability model; they do not assert that any actual
likelihood is correct and they do not move an empirical status.
-/

namespace ScalarPhysics.Evidence.Bayes

open Finset

/-- Posterior weight of hypothesis `h` given evidence `e`. -/
noncomputable def posterior {H E : Type*} [Fintype H] [DecidableEq H]
    (prior : H → ℚ) (likelihood : H → E → ℚ) (e : E) (h : H) : ℚ :=
  prior h * likelihood h e / ∑ h', prior h' * likelihood h' e

/-- A constant likelihood leaves the posterior equal to the prior. -/
theorem posterior_eq_prior_of_constant_likelihood
    {H E : Type*} [Fintype H] [DecidableEq H]
    (prior : H → ℚ) (likelihood : H → E → ℚ) (e : E) (c : ℚ)
    (hprior : ∑ h, prior h = 1)
    (hlike : ∀ h, likelihood h e = c)
    (hc : c ≠ 0) :
    ∀ h, posterior prior likelihood e h = prior h := by
  intro h
  have hden : (∑ h', prior h' * likelihood h' e) = c := by
    simp_rw [hlike]
    rw [← sum_mul, hprior, one_mul]
  unfold posterior
  rw [hden, hlike h]
  exact mul_div_cancel_right₀ (prior h) hc

/-- Posterior odds equal prior odds times the Bayes factor. -/
theorem posterior_odds_eq_prior_odds_mul_bayes_factor
    {H E : Type*} [Fintype H] [DecidableEq H]
    (prior : H → ℚ) (likelihood : H → E → ℚ) (e : E) (h0 h1 : H)
    (hden : (∑ h, prior h * likelihood h e) ≠ 0)
    (hp1 : prior h1 ≠ 0)
    (hl1 : likelihood h1 e ≠ 0) :
    posterior prior likelihood e h0 / posterior prior likelihood e h1 =
      (prior h0 / prior h1) * (likelihood h0 e / likelihood h1 e) := by
  unfold posterior
  have hpl : prior h1 * likelihood h1 e ≠ 0 := mul_ne_zero hp1 hl1
  field_simp [hden, hp1, hl1, hpl]

end ScalarPhysics.Evidence.Bayes
