import Mathlib

/-!
A finite two-sector quadratic form. At zero coupling the Maxwell-like and
extension sectors separate; the statement is an algebraic core, not a field
theory and not evidence for a scalar channel.
-/

namespace ScalarPhysics.Integration.Sectors

/-- Quadratic form for a Maxwell-like sector coupled to one extension sector. -/
noncomputable def sectorForm (ωm2 ωs2 κ : ℝ) (x : ℝ × ℝ) : ℝ :=
  (1 / 2) * (ωm2 * x.1 ^ 2 + ωs2 * x.2 ^ 2) + κ * x.1 * x.2

/-- At zero coupling the cross term vanishes and the form is the sum of the
two sector energies. -/
theorem sector_form_zero_coupling_additive
    (ωm2 ωs2 a b : ℝ) :
    sectorForm ωm2 ωs2 0 (a, b) =
      (1 / 2) * ωm2 * a ^ 2 + (1 / 2) * ωs2 * b ^ 2 := by
  unfold sectorForm
  change (1 / 2) * (ωm2 * a ^ 2 + ωs2 * b ^ 2) + 0 * a * b =
    (1 / 2) * ωm2 * a ^ 2 + (1 / 2) * ωs2 * b ^ 2
  ring

end ScalarPhysics.Integration.Sectors
