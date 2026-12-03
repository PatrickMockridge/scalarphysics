# Protocol: Kozyrev torsion-balance / gyroscope null test

**Claim ID:** `kozyrev-causal-mechanics`

**Status of claim:** no reliable evidence; primary effect falsified; design sketch only

**Protocol status:** design sketch, not a completed experiment

## Hypothesis

- **Steelman:** a parity-odd scalar coupling to rotation or entropy produces a
  weight change of order \((u/c_2)Q\) along the spin axis, where \(u\) is the
  rotor speed and \(c_2\) is the claimed causal velocity.
- **Formalization:** Kozyrev's linear force pair and additional axial force.
  The model is reconstructed in the ledger; Kozyrev did not supply a field
  equation for time density.
- **Predicted signature:** a rotation-dependent weight or pendulum deflection,
  proportional to weight and rotation speed, with the sign set by the location
  of the cause.
- **Null:** no rotation-dependent weight change above the \(10^{-6}\) level
  after thermal, vibration, electrostatic, and bearing effects are controlled.

## Why this is a null test

The claimed effect is \(\Delta m/m\sim10^{-5}\). Existing precision
gyroscope-weighing experiments report nulls at or below the \(10^{-6}\) level.
The experiment is therefore an exclusion/limit measurement, not a discovery
search.

## Apparatus

- A torsion balance or vibrating gyroscope with a calibrated vertical and
  horizontal readout.
- A vacuum enclosure or a well-characterized air path; temperature sensors on
  the rotor, support, and enclosure.
- A vibration-isolated support with accelerometers on the frame.
- An electrostatic shield and a grounded, guarded measurement chain.
- A blind rotor-direction and rotation-speed schedule.

## Measurement

1. Record the zero-point drift with the rotor stopped for the full run length.
2. Run clockwise and counterclockwise at several speeds, in randomized order.
3. Repeat with the vibration source at the rotor and at the support, to test
   the claimed cause/effect sign reversal.
4. Record temperature, pressure, vibration, and electrostatic environment for
   every trial.
5. Fit the weight/deflection against speed and direction; report the limit on
   \(\Delta m/m\).

## Systematics

- Bearing friction and precession.
- Vibration transmitted through the support.
- Thermal expansion and air convection.
- Electrostatic pickup and grounding loops.
- Analysis bias from unblinded direction/speed selection.

## Decision

- **Support:** a reproducible rotation-dependent weight change at the claimed
  \(10^{-5}\) level with the cause/effect sign reversal and systematics
  excluded.
- **Null:** no effect above the pre-registered \(10^{-6}\) threshold; report an
  exclusion and keep C10 at `no reliable evidence`.
- **Inconclusive:** a residual above the threshold that cannot be separated
  from a listed systematic.

## Status

No new measurement is claimed here. The existing null results and the 1960
Academy commission findings are recorded in the C10 ledger; this protocol is a
template for a future blinded test.
