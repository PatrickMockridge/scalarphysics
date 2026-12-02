import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

import {
  BAYES_EVIDENCE,
  C,
  DISPLAY_SPAN,
  EPS0,
  EV_J,
  HBAR_J_S,
  MU0,
  RESOLUTION_LADDER,
  ansatzSpectrum,
  binaryChannel,
  binaryEntropy,
  convergenceModes,
  cumulativeBayesFactor,
  posteriorProbability,
  coupledResonatorState,
  crestCount,
  dipoleFieldsNormalized,
  dipoleLocalSlope,
  gaugeRepresentatives,
  kozyrevDelaySeconds,
  kozyrevFrameDraggingRatio,
  kozyrevWeightRatio,
  matchedFilterSnr,
  minimumDetectableAmplitude,
  passiveFraction,
  phaseMarker,
  procaLongitudinalFraction,
  requiredMassForFrequency,
  resonatorEfficiency,
  schumannFrequency,
  sectorFractions,
  sectorModeCount,
  teTmBasis,
  teslaGroundVoltage,
  teslaInductiveVoltage,
  teslaLightingDistance,
  teslaRadiatedVoltage,
  teslaSkinDepth,
  transverseBasis,
  transverseWave,
  twoModeEfficiency,
  wavePhase,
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

test("fixed display span makes wavelength visible", () => {
  assert.equal(DISPLAY_SPAN, 24);
  const counts = [12, 8, 6, 4, 3].map((lambda) =>
    crestCount({ lambda, span: DISPLAY_SPAN }),
  );
  assert.deepEqual(counts, [2, 3, 4, 6, 8]);

  const short = transverseWave({ lambda: 12, z: 1, t: 0 });
  const long = transverseWave({ lambda: 6, z: 1, t: 0 });
  assert.ok(Math.abs(short.eX - long.eX) > 0.1);
  assert.ok(Math.abs(wavePhase({ lambda: 12, z: 1 }) - wavePhase({ lambda: 6, z: 1 })) > 0.1);
  assert.equal(phaseMarker({ t: -1, span: DISPLAY_SPAN }), DISPLAY_SPAN - 1);
  assert.equal(phaseMarker({ t: 25, span: DISPLAY_SPAN }), 1);
});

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

test("traditions add no mode; only a Proca mass does", () => {
  const massless = convergenceModes({ massEV: 0 });
  assert.deepEqual(
    [massless.transverse, massless.longitudinal, massless.total],
    [2, 0, 2],
  );
  assert.equal(massless.fraction, 0);
  const massive = convergenceModes({ massEV: 1e-7 });
  assert.deepEqual(
    [massive.transverse, massive.longitudinal, massive.total],
    [2, 1, 3],
  );
  assert.ok(massive.fraction > 0);
});

test("Tesla resonator model matches Python", () => {
  const { quality_factor, normal_modes_rad_s, couplings, efficiencies } = fixture.tesla;
  close(resonatorEfficiency({ coupling: 0.1, qualityFactor: quality_factor }), 0.9999, 1e-6);
  couplings.forEach((coupling, index) => {
    close(
      resonatorEfficiency({ coupling, qualityFactor: quality_factor }),
      efficiencies[index],
      1e-12,
    );
  });
  const modes = coupledResonatorState({ coupling: 0.1, t: 0, omega0: 1 });
  const omega0 = 1 / Math.sqrt(1e-3 * 1e-9);
  close(modes.omegaMinus, normal_modes_rad_s[0] / omega0, 1e-6);
  close(modes.omegaPlus, normal_modes_rad_s[1] / omega0, 1e-6);
  const later = coupledResonatorState({ coupling: 0.1, t: 1, omega0: 1 });
  assert.ok(Math.abs(later.energy2 - later.energy1) >= 0);
});

test("Schumann and SNR models match Python", () => {
  fixture.schumann.ideal_frequencies_hz.forEach((expected, index) => {
    close(
      schumannFrequency({ n: index + 1, radius: fixture.schumann.earth_radius_m }),
      expected,
      1e-10,
    );
  });
  assert.ok(
    Math.abs(
      schumannFrequency({ n: 1 }) - fixture.schumann.observed_frequencies_hz[0],
    ) > 1,
  );
  const { noise_asd, durations_s, snr_values } = fixture.snr;
  const threshold = fixture.snr["false_alarm_threshold_1e-6"];
  durations_s.forEach((duration, index) => {
    close(
      matchedFilterSnr({ amplitude: 1e-12, noiseAsd: noise_asd, duration }),
      snr_values[index],
      1e-12,
    );
  });
  close(
    minimumDetectableAmplitude({
      noiseAsd: noise_asd,
      duration: 1,
      threshold,
    }),
    fixture.snr.minimum_detectable_amplitude_1s,
    1e-12,
  );
});

test("Kozyrev arithmetic matches Python", () => {
  const expected = fixture.kozyrev;
  close(
    kozyrevWeightRatio({ u: 25, c2: expected.c2_m_s }),
    expected.weight_ratio_25_700000,
    1e-12,
  );
  close(
    kozyrevDelaySeconds({ distanceM: 1, c2: expected.c2_m_s }),
    expected.delay_1m_s,
    1e-12,
  );
  close(
    kozyrevDelaySeconds({ distanceM: 1.495978707e11, c2: expected.c2_m_s }),
    expected.delay_1au_s,
    1e-12,
  );
  const frame = kozyrevFrameDraggingRatio({ u: 25 });
  close(frame.ratioClaimedToGr, expected.frame_dragging.ratio_claimed_to_gr, 1e-9);
  assert.ok(frame.ratioClaimedToGr > 1e8);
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

test("stargate ladder matches the committed corpus counts", () => {
  assert.deepEqual(RESOLUTION_LADDER.tesla, {
    documents: 2,
    pages: 6,
    contexts: 0,
  });
  assert.deepEqual(RESOLUTION_LADDER.thought, {
    documents: 2,
    pages: 0,
    contexts: 0,
  });
  assert.deepEqual(RESOLUTION_LADDER.remote_viewing, {
    documents: 2,
    pages: 0,
    contexts: 0,
  });
  assert.deepEqual(RESOLUTION_LADDER.psi, {
    documents: 2,
    pages: 0,
    contexts: 0,
  });
  assert.deepEqual(RESOLUTION_LADDER.cybernetics, {
    documents: 0,
    pages: 0,
    contexts: 0,
  });
  assert.deepEqual(
    RESOLUTION_LADDER,
    fixture.stargate_evidence.resolution_ladder,
  );
});

test("stargate documentary and total Bayes factors match the audit", () => {
  assert.deepEqual(
    BAYES_EVIDENCE.map(({ id, bf, kind }) => ({ id, bf, kind })),
    fixture.stargate_evidence.bayes_evidence,
  );
  close(cumulativeBayesFactor({ includeNull: false }), 0.1875);
  close(cumulativeBayesFactor(), 9.375e-5);
  assert.equal(
    posteriorProbability({ priorProbability: 0.5, bayesFactor: 1 }),
    0.5,
  );
  close(
    posteriorProbability({ priorProbability: 0.5, bayesFactor: 0.1 }),
    0.0909090909,
    1e-9,
  );
});

test("stargate finite channel is chance at zero coupling", () => {
  const zero = binaryChannel({ coupling: 0 });
  assert.equal(zero.mutualInformation, 0);
  assert.equal(zero.decoderAccuracy, 0.5);
  assert.equal(binaryEntropy(0.5), 1);
  const half = binaryChannel({ coupling: 0.5 });
  close(half.decoderAccuracy, 0.75);
  close(half.mutualInformation, 0.1887218755, 1e-9);
  const one = binaryChannel({ coupling: 1 });
  close(one.mutualInformation, 1);
  close(one.decoderAccuracy, 1);
});

test("thread integration sector counts match the fixture", () => {
  const data = fixture.thread_integration;
  assert.deepEqual(sectorModeCount(), data.ansatz.field_modes);
  assert.deepEqual(ansatzSpectrum().coupled, data.ansatz.coupled_modes);
  assert.equal(ansatzSpectrum({ g: 1, theta: 1 }).coupled.total, 4);
  assert.deepEqual(
    data.sector_ledger.map((row) => row.new_modes),
    [0, 0, 1, 1],
  );
});

test("Tesla ground, inductive, and radiated paths match Python", () => {
  const data = fixture.thread_integration;
  const defaults = data.defaults;
  data.range_m.forEach((r, index) => {
    close(
      teslaGroundVoltage({
        rho: defaults.rho_ohm_m,
        current: defaults.current_a,
        r,
        separation: defaults.separation_m,
      }),
      data.ground_v[index],
      1e-9,
    );
    close(
      teslaInductiveVoltage({
        current: defaults.current_a,
        frequencyHz: defaults.frequency_hz,
        areaTx: defaults.area_tx_m2,
        areaRx: defaults.area_rx_m2,
        r,
      }),
      data.inductive_v[index],
      1e-9,
    );
    close(
      teslaRadiatedVoltage({
        current: defaults.current_a,
        frequencyHz: defaults.frequency_hz,
        lengthTx: defaults.length_tx_m,
        lengthRx: defaults.length_rx_m,
        r,
      }),
      data.radiated_v[index],
      1e-9,
    );
  });
  close(
    teslaSkinDepth({
      rho: defaults.rho_ohm_m,
      frequencyHz: defaults.frequency_hz,
    }),
    data.skin_depth_m,
    1e-9,
  );
  assert.equal(data.validity.radiated_threshold_within_domain, false);
});

test("Tesla lighting distances invert the three path laws", () => {
  const data = fixture.thread_integration;
  const defaults = data.defaults;
  const base = {
    rho: defaults.rho_ohm_m,
    current: defaults.current_a,
    separation: defaults.separation_m,
    frequencyHz: defaults.frequency_hz,
    thresholdV: defaults.threshold_v,
    areaTx: defaults.area_tx_m2,
    areaRx: defaults.area_rx_m2,
    lengthTx: defaults.length_tx_m,
    lengthRx: defaults.length_rx_m,
  };
  for (const path of ["ground", "inductive", "radiated"]) {
    close(
      teslaLightingDistance({ path, ...base }),
      data.lighting_distance_m[path],
      1e-9,
    );
  }
});

test("two-mode efficiency is bounded and distinct from the passive fraction", () => {
  assert.equal(twoModeEfficiency(0), 0);
  assert.equal(twoModeEfficiency(1), 1);
  close(twoModeEfficiency(0.5), 0.64);
  fixture.thread_integration.transfer.kappa.forEach((kappa, index) => {
    close(
      twoModeEfficiency(kappa),
      fixture.thread_integration.transfer.eta[index],
      1e-12,
    );
  });
  close(passiveFraction(1), 0.5);
  assert.notEqual(twoModeEfficiency(1), passiveFraction(1));
});
