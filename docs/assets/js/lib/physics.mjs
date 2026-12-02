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
 * Display form of a vacuum plane wave with c = 1 and z measured in display
 * wavelengths. The Python simulation remains the source of truth for SI units.
 */
export function transverseWave({ lambda, amplitude = 1, z = 0, t = 0 }) {
  if (!(lambda > 0)) throw new Error("wavelength must be positive");
  const k = TAU / lambda;
  const omega = k;
  const theta = k * z - omega * t;
  return {
    k,
    omega,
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
