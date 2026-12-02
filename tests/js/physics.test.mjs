import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import {
  C,
  EPS0,
  EV_J,
  HBAR_J_S,
  MU0,
  dipoleFieldsNormalized,
  dipoleLocalSlope,
  gaugeRepresentatives,
  procaLongitudinalFraction,
  requiredMassForFrequency,
  sectorFractions,
  teTmBasis,
  transverseBasis,
  wavenumber,
} from "../../docs/assets/js/lib/physics.mjs";

const fixture = JSON.parse(
  readFileSync(
    new URL("../../docs/assets/js/lab-fixtures.json", import.meta.url),
    "utf8",
  ),
);

function close(actual, expected, tolerance = 1e-10) {
  assert.ok(
    Math.abs(actual - expected) <= tolerance * Math.max(1, Math.abs(expected)),
    `${actual} != ${expected}`,
  );
}

function closeVector(actual, expected, tolerance = 1e-10) {
  assert.equal(actual.length, expected.length);
  actual.forEach((value, index) => close(value, expected[index], tolerance));
}

test("browser constants match the Python fixture", () => {
  close(C, fixture.constants.C, 0);
  close(MU0, fixture.constants.MU0, 0);
  close(EPS0, fixture.constants.EPS0, 1e-12);
  close(EV_J, fixture.constants.EV_J, 0);
  close(HBAR_J_S, fixture.constants.HBAR_J_S, 0);
});

test("gauge representatives match Python and leave fields invariant", () => {
  const omega = 2 * Math.PI * fixture.gauge.frequency_hz;
  fixture.gauge.theta.forEach((theta, index) => {
    const transverse = gaugeRepresentatives(theta, {
      e0: fixture.gauge.e0,
      omega,
      lambdaAmplitude: fixture.gauge.lambda_amplitude,
    });
    const shifted = gaugeRepresentatives(theta, {
      e0: fixture.gauge.e0,
      omega,
      lambdaAmplitude: fixture.gauge.lambda_amplitude,
    });
    close(transverse.aX, fixture.gauge.a_x[index], 1e-10);
    close(shifted.aZShifted, fixture.gauge.a_z_shifted[index], 1e-10);
    close(shifted.phiCShifted, fixture.gauge.phi_over_c_shifted[index], 1e-10);
    close(transverse.eX, fixture.gauge.e_x_transverse[index], 1e-10);
    close(shifted.eX, fixture.gauge.e_x_shifted[index], 1e-10);
    close(transverse.cBy, fixture.gauge.c_b_y_transverse[index], 1e-10);
    close(shifted.cBy, fixture.gauge.c_b_y_shifted[index], 1e-10);
    assert.ok(Math.abs(transverse.eX - shifted.eX) < 1e-12);
    assert.ok(Math.abs(transverse.cBy - shifted.cBy) < 1e-12);
  });
});

test("TE/TM basis and fractions match Python", () => {
  const { k_vec: kVec, field, f_sector_fraction, g_sector_fraction } = fixture.te_tm;
  const omega = 2 * Math.PI * fixture.te_tm.frequency_hz;
  const [e1, e2] = transverseBasis(kVec);
  const [eF, eG] = teTmBasis(kVec, omega);
  closeVector(e1, fixture.te_tm.e1);
  closeVector(e2, fixture.te_tm.e2);
  closeVector(eF, fixture.te_tm.e_f);
  closeVector(eG, fixture.te_tm.e_g);
  const metrics = sectorFractions(field, kVec, omega);
  close(metrics.fCoefficient, fixture.te_tm.f_coefficient);
  close(metrics.gCoefficient, fixture.te_tm.g_coefficient);
  close(metrics.fFraction, f_sector_fraction);
  close(metrics.gFraction, g_sector_fraction);
  close(metrics.fFraction + metrics.gFraction, 1);
  close(metrics.reconstructionError, fixture.te_tm.reconstruction_error_relative);
  close(metrics.transversality, fixture.te_tm.maxwell_transversality_relative);
  close(metrics.tmZ, fixture.te_tm.tm_z_component_relative);
  close(metrics.teZ, fixture.te_tm.te_z_component_relative);
});

test("Proca weight and required mass match Python", () => {
  close(
    requiredMassForFrequency(1e8),
    fixture.proca.required_mass_100MHz_eV,
    1e-12,
  );
  assert.equal(procaLongitudinalFraction(wavenumber(1e8), 0), 0);
  for (const preset of fixture.proca.presets) {
    if (preset.mass_eV === 0) continue;
    close(
      procaLongitudinalFraction(wavenumber(1e8), preset.mass_eV),
      preset.weight_at_100MHz,
      1e-9,
    );
  }
});

test("normalized dipole fields and slopes match Python", () => {
  const { theta_rad: theta, u, e_r_over_A, e_theta_over_A, b_phi_normalized } =
    fixture.dipole;
  u.forEach((value, index) => {
    const fields = dipoleFieldsNormalized(value, theta, 0);
    close(Math.abs(fields.er), e_r_over_A[index], 1e-9);
    close(Math.abs(fields.et), e_theta_over_A[index], 1e-9);
    close(Math.abs(fields.bp), b_phi_normalized[index], 1e-9);
  });
  close(dipoleLocalSlope("er", 0.05, theta), fixture.dipole.slopes.near_E_r, 1e-9);
  close(
    dipoleLocalSlope("et", 0.05, theta),
    fixture.dipole.slopes.near_E_theta,
    1e-9,
  );
  close(
    dipoleLocalSlope("bp", 0.05, theta),
    fixture.dipole.slopes.near_B_phi,
    1e-9,
  );
  close(
    dipoleLocalSlope("et", 50, theta),
    fixture.dipole.slopes.far_E_theta,
    1e-9,
  );
  close(
    dipoleLocalSlope("bp", 50, theta),
    fixture.dipole.slopes.far_B_phi,
    1e-9,
  );
});
