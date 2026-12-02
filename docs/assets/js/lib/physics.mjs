import { TAU } from "./math.mjs";
import { Z, cross, dot, normalize, norm, scale, sub } from "./vec3.mjs";

export const C = 299_792_458.0;
export const MU0 = 1.25663706212e-6;
export const EPS0 = 1 / (MU0 * C * C);
export const EV_J = 1.602176634e-19;
export const HBAR_J_S = 1.054571817e-34;

export function wavenumber(frequencyHz) {
  return (TAU * frequencyHz) / C;
}

/**
 * Fixed display width, in the same arbitrary units as the wavelength slider.
 * It must not depend on lambda: if the domain scales with the wave, k*z becomes
 * wavelength-independent and the animation always shows the same crest count.
 */
export const DISPLAY_SPAN = 24;

export function wavePhase({ lambda, z = 0, t = 0 }) {
  if (!(lambda > 0)) throw new Error("wavelength must be positive");
  const k = TAU / lambda;
  return k * z - k * t;
}

export function crestCount({ lambda, span = DISPLAY_SPAN }) {
  if (!(lambda > 0)) throw new Error("wavelength must be positive");
  if (!(span > 0)) throw new Error("span must be positive");
  return Math.max(1, Math.floor(span / lambda));
}

export function phaseMarker({ t, span = DISPLAY_SPAN }) {
  if (!(span > 0)) throw new Error("span must be positive");
  return ((t % span) + span) % span;
}

/**
 * Display form of a vacuum plane wave with c = 1 and z measured in display
 * units. The Python simulation remains the source of truth for SI units.
 */
export function transverseWave({ lambda, amplitude = 1, z = 0, t = 0 }) {
  const theta = wavePhase({ lambda, z, t });
  return {
    k: TAU / lambda,
    omega: TAU / lambda,
    theta,
    eX: amplitude * Math.cos(theta),
    cBy: amplitude * Math.cos(theta),
  };
}

/**
 * Two potential representatives of the same transverse plane wave.
 * `theta = k z - omega t`; phi is returned as phi/c so it shares units with A.
 */
export function gaugeRepresentatives(
  theta,
  { e0 = 1, omega = 1, lambdaAmplitude = 0.3 } = {},
) {
  if (omega === 0) throw new Error("omega must be nonzero");
  const aX = (e0 / omega) * Math.sin(theta);
  const shifted = lambdaAmplitude * Math.cos(theta);
  return {
    aX,
    aZTransverse: 0,
    phiCTransverse: 0,
    aZShifted: shifted,
    phiCShifted: shifted,
    eX: e0 * Math.cos(theta),
    eZ: 0,
    cBy: e0 * Math.cos(theta),
  };
}

/** Two unit vectors transverse to k, with e1 = normalize(z × k). */
export function transverseBasis(kVec, axis = Z) {
  const kNorm = norm(kVec);
  if (kNorm === 0) throw new Error("wavevector must be nonzero");
  const axisUnit = normalize(axis);
  const e1Raw = cross(axisUnit, kVec);
  if (norm(e1Raw) < 1e-12 * kNorm) {
    throw new Error("wavevector is parallel to the Hertz axis");
  }
  const e1 = normalize(e1Raw);
  const e2 = normalize(cross(kVec, e1));
  return [e1, e2];
}

/**
 * Hertz-sector basis vectors:
 *   e_F = k^2 z - k_z k,   e_G = -omega k × z.
 * They are transverse and orthogonal but not unit length.
 */
export function teTmBasis(kVec, omega, axis = Z) {
  const kNorm = norm(kVec);
  if (kNorm === 0) throw new Error("wavevector must be nonzero");
  if (omega === 0) throw new Error("omega must be nonzero");
  const axisUnit = normalize(axis);
  if (norm(cross(axisUnit, kVec)) < 1e-12 * kNorm) {
    throw new Error("wavevector is parallel to the Hertz axis");
  }
  const kSq = dot(kVec, kVec);
  const kz = dot(kVec, axisUnit);
  const eF = sub(scale(axisUnit, kSq), scale(kVec, kz));
  const eG = scale(cross(kVec, axisUnit), -omega);
  return [eF, eG];
}

export function decomposeTransverse(field, kVec, omega, axis = Z) {
  const [eF, eG] = teTmBasis(kVec, omega, axis);
  const fDenominator = dot(eF, eF);
  const gDenominator = dot(eG, eG);
  if (fDenominator === 0 || gDenominator === 0) {
    throw new Error("degenerate TE/TM basis");
  }
  return {
    fCoefficient: dot(field, eF) / fDenominator,
    gCoefficient: dot(field, eG) / gDenominator,
  };
}

export function reconstruct(fCoefficient, gCoefficient, kVec, omega, axis = Z) {
  const [eF, eG] = teTmBasis(kVec, omega, axis);
  return [
    fCoefficient * eF[0] + gCoefficient * eG[0],
    fCoefficient * eF[1] + gCoefficient * eG[1],
    fCoefficient * eF[2] + gCoefficient * eG[2],
  ];
}

export function sectorFractions(field, kVec, omega, axis = Z) {
  const [eF, eG] = teTmBasis(kVec, omega, axis);
  const { fCoefficient, gCoefficient } = decomposeTransverse(
    field,
    kVec,
    omega,
    axis,
  );
  const total = dot(field, field);
  if (total === 0) throw new Error("field must be nonzero");
  const reconstructed = reconstruct(fCoefficient, gCoefficient, kVec, omega, axis);
  const fieldNorm = norm(field);
  const tmField = scale(eF, fCoefficient);
  const teField = scale(eG, gCoefficient);
  const tmNorm = norm(tmField);
  const teNorm = norm(teField);
  return {
    fCoefficient,
    gCoefficient,
    fFraction: (fCoefficient ** 2 * dot(eF, eF)) / total,
    gFraction: (gCoefficient ** 2 * dot(eG, eG)) / total,
    reconstructionError: norm(sub(reconstructed, field)) / fieldNorm,
    transversality: Math.abs(dot(field, kVec)) / (fieldNorm * norm(kVec)),
    tmZ: tmNorm === 0 ? 0 : Math.abs(tmField[2]) / tmNorm,
    teZ: teNorm === 0 ? 0 : Math.abs(teField[2]) / teNorm,
  };
}

export function omega0(massEV) {
  return (massEV * EV_J) / HBAR_J_S;
}

export function procaOmega(k, massEV) {
  return Math.hypot(C * k, omega0(massEV));
}

export function procaLongitudinalFraction(k, massEV) {
  const cutoff = omega0(massEV);
  if (cutoff === 0) return 0;
  return (cutoff / procaOmega(k, massEV)) ** 2;
}

export function requiredMassForFrequency(frequencyHz) {
  return (TAU * frequencyHz * HBAR_J_S) / EV_J;
}

/**
 * Independent mode count for the convergence report. The two transverse modes are
 * Maxwell's; toggling a tradition adds none. A nonzero Proca mass adds one.
 */
export function convergenceModes({ massEV = 0, k = wavenumber(1e8) } = {}) {
  if (!(massEV >= 0)) throw new Error("mass must be nonnegative");
  const fraction = procaLongitudinalFraction(k, massEV);
  const longitudinal = massEV > 0 && fraction > 0 ? 1 : 0;
  return { transverse: 2, longitudinal, total: 2 + longitudinal, fraction };
}

/**
 * Normalized real dipole fields in the x-z plane. With u = k r, c = 1, and
 * unit source amplitude, this is the real part of the phasor fields in
 * sims/near_far_field.py.
 */
export function dipoleFieldsNormalized(u, theta, phase = 0) {
  if (!(u > 0)) throw new Error("u = k r must be positive");
  const cs = Math.cos(u - phase);
  const sn = Math.sin(u - phase);
  const er = 2 * Math.cos(theta) * (cs / u ** 3 + sn / u ** 2);
  const et = Math.sin(theta) * (cs / u ** 3 + sn / u ** 2 - cs / u);
  const bp = -Math.sin(theta) * (cs / u - sn / u ** 2);
  return {
    er,
    et,
    bp,
    ex: er * Math.sin(theta) + et * Math.cos(theta),
    ez: er * Math.cos(theta) - et * Math.sin(theta),
    cs,
    sn,
  };
}

export function dipoleMagnitudes(u, theta) {
  if (!(u > 0)) throw new Error("u = k r must be positive");
  return {
    er: 2 * Math.abs(Math.cos(theta)) * Math.hypot(1 / u ** 3, 1 / u ** 2),
    et:
      Math.abs(Math.sin(theta)) *
      Math.hypot(1 / u ** 3 - 1 / u, 1 / u ** 2),
    bp: Math.abs(Math.sin(theta)) * Math.hypot(1 / u, 1 / u ** 2),
  };
}

export function dipoleLocalSlope(component, u, theta, delta = 1.01) {
  if (!(u > 0)) throw new Error("u = k r must be positive");
  if (!["er", "et", "bp"].includes(component)) {
    throw new Error("component must be er, et, or bp");
  }
  const hi = dipoleMagnitudes(u * delta, theta)[component];
  const lo = dipoleMagnitudes(u / delta, theta)[component];
  if (hi <= 0 || lo <= 0) return Number.NEGATIVE_INFINITY;
  return Math.log(hi / lo) / Math.log(delta ** 2);
}

/** Normalized coupled-resonator response, identical lossless tanks. */
export function coupledResonatorState({ coupling, t, omega0 = 1 }) {
  if (!(coupling >= 0 && coupling < 1)) {
    throw new Error("coupling must satisfy 0 <= k < 1");
  }
  const omegaMinus = omega0 / Math.sqrt(1 + coupling);
  const omegaPlus = omega0 / Math.sqrt(1 - coupling);
  const beat = (omegaPlus - omegaMinus) / 2;
  const carrier = (omegaPlus + omegaMinus) / 2;
  const q1 = Math.cos(carrier * t) * Math.cos(beat * t);
  const q2 = Math.sin(carrier * t) * Math.sin(beat * t);
  return {
    q1,
    q2,
    energy1: q1 * q1,
    energy2: q2 * q2,
    omegaPlus,
    omegaMinus,
  };
}

/** Resonant load efficiency for identical tanks with quality factor Q. */
export function resonatorEfficiency({ coupling, qualityFactor }) {
  if (!(coupling >= 0)) throw new Error("coupling must be nonnegative");
  if (!(qualityFactor > 0)) throw new Error("quality factor must be positive");
  const k2 = coupling * coupling;
  return k2 / (k2 + 1 / (qualityFactor * qualityFactor));
}

/** Ideal perfect-conductor Earth-ionosphere cavity mode. */
export function schumannFrequency({ n, radius = 6_371_000 }) {
  if (!(Number.isInteger(n) && n >= 1)) throw new Error("mode n must be a positive integer");
  if (!(radius > 0)) throw new Error("radius must be positive");
  return (C / (2 * Math.PI * radius)) * Math.sqrt(n * (n + 1));
}

/** Matched-filter SNR for a known sinusoidal template in Gaussian noise. */
export function matchedFilterSnr({ amplitude, noiseAsd, duration }) {
  if (!(noiseAsd > 0)) throw new Error("noise ASD must be positive");
  if (!(duration > 0)) throw new Error("duration must be positive");
  return (amplitude * Math.sqrt(duration / 2)) / noiseAsd;
}

export function minimumDetectableAmplitude({ noiseAsd, duration, threshold }) {
  if (!(noiseAsd > 0)) throw new Error("noise ASD must be positive");
  if (!(duration > 0)) throw new Error("duration must be positive");
  if (!(threshold > 0)) throw new Error("threshold must be positive");
  return (threshold * noiseAsd) / Math.sqrt(duration / 2);
}

export function kozyrevWeightRatio({ u, c2 }) {
  if (!(c2 > 0)) throw new Error("c2 must be positive");
  return u / c2;
}

export function kozyrevDelaySeconds({ distanceM, c2 }) {
  if (!(c2 > 0)) throw new Error("c2 must be positive");
  return distanceM / c2;
}

/** Order-of-magnitude Lense-Thirring comparison at the Earth's surface. */
export function kozyrevFrameDraggingRatio({ u, claimedDmOverM = 1e-5 }) {
  const G = 6.6743e-11;
  const J = 5.86e33;
  const r = 6.371e6;
  const g = 9.80665;
  const omegaLt = (G * J) / (C * C * r ** 3);
  const acceleration = omegaLt * u;
  const equivalentDmOverM = acceleration / g;
  return {
    omegaLt,
    acceleration,
    equivalentDmOverM,
    claimedDmOverM,
    ratioClaimedToGr: claimedDmOverM / equivalentDmOverM,
  };
}

/** Committed Stargate resolution-ladder counts; parity-tested against Python. */
export const RESOLUTION_LADDER = Object.freeze({
  tesla: Object.freeze({ documents: 2, pages: 6, contexts: 0 }),
  thought: Object.freeze({ documents: 2, pages: 0, contexts: 0 }),
  remote_viewing: Object.freeze({ documents: 2, pages: 0, contexts: 0 }),
  psi: Object.freeze({ documents: 2, pages: 0, contexts: 0 }),
  cybernetics: Object.freeze({ documents: 0, pages: 0, contexts: 0 }),
});

/** Editorial Bayes factors from the Stargate evidence audit. */
export const BAYES_EVIDENCE = Object.freeze([
  Object.freeze({
    id: "scalar_vocabulary",
    label: "Scalar vocabulary",
    bf: 1.0,
    low: 0.5,
    high: 2.0,
    kind: "documentary",
  }),
  Object.freeze({
    id: "candidate_mechanism",
    label: "Candidate mechanism",
    bf: 1.5,
    low: 1.0,
    high: 3.0,
    kind: "documentary",
  }),
  Object.freeze({
    id: "no_thought_scalar_page",
    label: "No scalar+thought page",
    bf: 0.5,
    low: 0.25,
    high: 1.0,
    kind: "documentary",
  }),
  Object.freeze({
    id: "no_mechanism_statement",
    label: "No mechanism statement",
    bf: 0.25,
    low: 0.1,
    high: 0.5,
    kind: "documentary",
  }),
  Object.freeze({
    id: "rv_null",
    label: "RV null",
    bf: 0.01,
    low: 0.001,
    high: 0.1,
    kind: "physical",
  }),
  Object.freeze({
    id: "photon_mass_bound",
    label: "Photon-mass bound",
    bf: 0.05,
    low: 0.01,
    high: 0.2,
    kind: "physical",
  }),
]);

/** Binary entropy in bits, zero at p = 0 and p = 1. */
export function binaryEntropy(p) {
  if (!(p >= 0 && p <= 1)) throw new Error("p must be in [0, 1]");
  if (p === 0 || p === 1) return 0;
  return -p * Math.log2(p) - (1 - p) * Math.log2(1 - p);
}

/** Finite binary symmetric channel; coupling 0 is chance. */
export function binaryChannel({ coupling }) {
  if (!(coupling >= 0 && coupling <= 1)) {
    throw new Error("coupling must be in [0, 1]");
  }
  const error = (1 - coupling) / 2;
  return {
    error,
    decoderAccuracy: 1 - error,
    mutualInformation: 1 - binaryEntropy(error),
  };
}

/** Two-hypothesis posterior from a prior probability and a Bayes factor. */
export function posteriorProbability({ priorProbability, bayesFactor }) {
  if (!(priorProbability > 0 && priorProbability < 1)) {
    throw new Error("prior probability must be strictly between 0 and 1");
  }
  if (!(bayesFactor >= 0)) throw new Error("Bayes factor must be nonnegative");
  const odds = priorProbability / (1 - priorProbability);
  const updated = odds * bayesFactor;
  return updated / (1 + updated);
}

/** Product of the documentary Bayes factors, optionally including nulls. */
export function cumulativeBayesFactor({ includeNull = true } = {}) {
  return BAYES_EVIDENCE.filter(
    (item) => includeNull || item.kind !== "physical",
  ).reduce((product, item) => product * item.bf, 1);
}

/** Field-mode count for the integrated ansatz: Maxwell plus two scalars. */
export function sectorModeCount({ maxwell = 2, phi = 1, chi = 1 } = {}) {
  return { maxwell, phi, chi, total: maxwell + phi + chi };
}

/** Conditional mode count: a scalar counts only when its coupling is nonzero. */
export function ansatzSpectrum({
  mPhiEv = 0,
  mChiEv = 0,
  g = 0,
  theta = 0,
  lambda = 0,
} = {}) {
  const field = sectorModeCount();
  const coupled = {
    maxwell: 2,
    phi: g !== 0 ? 1 : 0,
    chi: theta !== 0 || lambda !== 0 ? 1 : 0,
  };
  coupled.total = coupled.maxwell + coupled.phi + coupled.chi;
  const cutoff = (massEv) => (massEv * EV_J) / HBAR_J_S / TAU;
  return {
    field,
    coupled,
    massesEv: { phi: mPhiEv, chi: mChiEv },
    cutoffsHz: { phi: cutoff(mPhiEv), chi: cutoff(mChiEv) },
  };
}

/** Quasi-static potential of a hemispherical electrode in a half-space. */
export function teslaGroundPotential({ rho, current, r }) {
  if (!(r > 0)) throw new Error("range must be positive");
  return (rho * current) / (TAU * r);
}

/** Radial gradient times electrode separation: the buried-bulb voltage. */
export function teslaGroundVoltage({ rho, current, r, separation, angle = 0 }) {
  if (!(r > 0)) throw new Error("range must be positive");
  return (teslaGroundPotential({ rho, current, r }) * separation * Math.cos(angle)) / r;
}

/** Near-field voltage of two small coaxial loops; valid for r much less than lambda. */
export function teslaInductiveVoltage({
  current,
  frequencyHz,
  areaTx,
  areaRx,
  r,
  mu0 = MU0,
}) {
  if (!(r > 0)) throw new Error("range must be positive");
  return (mu0 * frequencyHz * current * areaTx * areaRx) / r ** 3;
}

/** Far-field voltage of short dipoles; valid only for r much greater than lambda. */
export function teslaRadiatedVoltage({
  current,
  frequencyHz,
  lengthTx,
  lengthRx,
  r,
  c = C,
  mu0 = MU0,
  eps0 = EPS0,
}) {
  if (!(r > 0)) throw new Error("range must be positive");
  const wavelength = c / frequencyHz;
  return (
    (Math.sqrt(mu0 / eps0) * current * lengthTx * lengthRx) /
    (2 * wavelength * r)
  );
}

/** Electromagnetic skin depth in a conducting half-space. */
export function teslaSkinDepth({ rho, frequencyHz, mu0 = MU0 }) {
  if (!(rho > 0)) throw new Error("resistivity must be positive");
  if (!(frequencyHz > 0)) throw new Error("frequency must be positive");
  return Math.sqrt((2 * rho) / (TAU * frequencyHz * mu0));
}

/** Solve V(r) = threshold for one conventional path; null if unreachable. */
export function teslaLightingDistance({
  path,
  rho,
  current,
  separation,
  frequencyHz,
  thresholdV,
  areaTx,
  areaRx,
  lengthTx,
  lengthRx,
}) {
  if (!(thresholdV > 0)) throw new Error("threshold must be positive");
  if (path === "ground") {
    const coefficient = (rho * current * separation) / TAU;
    if (!(coefficient > 0)) return null;
    return Math.sqrt(coefficient / thresholdV);
  }
  if (path === "inductive") {
    const coefficient = MU0 * frequencyHz * current * areaTx * areaRx;
    if (!(coefficient > 0)) return null;
    return (coefficient / thresholdV) ** (1 / 3);
  }
  if (path === "radiated") {
    const wavelength = C / frequencyHz;
    const coefficient =
      (Math.sqrt(MU0 / EPS0) * current * lengthTx * lengthRx) /
      (2 * wavelength);
    if (!(coefficient > 0)) return null;
    return coefficient / thresholdV;
  }
  throw new Error(`unknown path: ${path}`);
}

/** Normalized two-mode transfer efficiency, 0 <= eta <= 1. */
export function twoModeEfficiency(kappa) {
  return (4 * kappa ** 2) / (1 + kappa ** 2) ** 2;
}

/** The existing passive-efficiency certificate formula, 1/(1+k). */
export function passiveFraction(k) {
  if (!(k >= 0)) throw new Error("coupling must be nonnegative");
  return 1 / (1 + k);
}
