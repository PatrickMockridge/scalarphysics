import Mathlib

/-!
A finite binary toy channel. At zero coupling the received bit is independent of
the sent bit, so every deterministic decoder is at chance. This is not a model
of a physical scalar field.
-/

namespace ScalarPhysics.Evidence.Channel

/-- Binary symmetric channel: `P(y = t) = (1 + g) / 2`. -/
def channel (g : ℚ) (t y : Bool) : ℚ :=
  if t = y then (1 + g) / 2 else (1 - g) / 2

/-- Zero coupling gives the uniform coin, independent of the input. -/
theorem zero_coupling_likelihood_constant (t y : Bool) :
    channel 0 t y = 1 / 2 := by
  cases t <;> cases y <;> norm_num [channel]

/-- With a uniform prior, the posterior over thoughts equals the prior at zero
coupling. -/
theorem zero_coupling_posterior_eq_prior (t y : Bool) :
    ((1 / 2 : ℚ) * channel 0 t y) /
        ((1 / 2 : ℚ) * channel 0 false y +
          (1 / 2 : ℚ) * channel 0 true y) = 1 / 2 := by
  rw [zero_coupling_likelihood_constant t y,
    zero_coupling_likelihood_constant false y,
    zero_coupling_likelihood_constant true y]
  norm_num

/-- Expected accuracy of a deterministic decoder under a uniform input prior. -/
def decoderAccuracy (g : ℚ) (d : Bool → Bool) : ℚ :=
  (1 / 2 : ℚ) * (channel g false (d false) + channel g true (d true))

/-- At zero coupling every deterministic decoder is at chance. -/
theorem zero_coupling_no_decoder_beats_chance (d : Bool → Bool) :
    decoderAccuracy 0 d ≤ 1 / 2 := by
  unfold decoderAccuracy
  rw [zero_coupling_likelihood_constant false (d false),
    zero_coupling_likelihood_constant true (d true)]
  norm_num

end ScalarPhysics.Evidence.Channel
