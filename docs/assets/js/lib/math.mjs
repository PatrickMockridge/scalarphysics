export const TAU = Math.PI * 2;

export const clamp = (x, lo, hi) => Math.min(hi, Math.max(lo, x));

export const lerp = (a, b, t) => a + (b - a) * t;

export const degToRad = (degrees) => (degrees * Math.PI) / 180;

export const radToDeg = (radians) => (radians * 180) / Math.PI;

export function linspace(start, stop, count) {
  if (count < 2) throw new Error("linspace needs at least two samples");
  return Array.from(
    { length: count },
    (_, index) => start + ((stop - start) * index) / (count - 1),
  );
}

export function logspace(logStart, logStop, count) {
  return linspace(logStart, logStop, count).map((value) => 10 ** value);
}

export function formatExp(value, digits = 2) {
  if (value === 0) return "0";
  return Number(value).toExponential(digits);
}

export function formatFixed(value, digits = 3) {
  return Number(value).toFixed(digits);
}

export function formatPercent(value, digits = 1) {
  return `${(100 * value).toFixed(digits)}%`;
}

export function formatRatio(value, digits = 2) {
  if (!Number.isFinite(value)) return "n/a";
  return `${Number(value).toExponential(digits)}×`;
}
