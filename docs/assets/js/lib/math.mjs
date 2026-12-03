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

const SUPERSCRIPTS = {
  "0": "⁰",
  "1": "¹",
  "2": "²",
  "3": "³",
  "4": "⁴",
  "5": "⁵",
  "6": "⁶",
  "7": "⁷",
  "8": "⁸",
  "9": "⁹",
  "-": "⁻",
  ".": "·",
};

export function superscript(text) {
  return [...String(text)]
    .map((character) => SUPERSCRIPTS[character] ?? character)
    .join("");
}

export function power10(exponent) {
  return `10${superscript(exponent)}`;
}

export function formatExp(value, digits = 2) {
  if (value === 0) return "0";
  const [mantissa, exponent] = Number(value).toExponential(digits).split("e");
  return `${mantissa}×${power10(Number(exponent))}`;
}

export function formatFixed(value, digits = 3) {
  return Number(value).toFixed(digits);
}

export function formatPercent(value, digits = 1) {
  return `${(100 * value).toFixed(digits)}%`;
}

export function formatRatio(value, digits = 2) {
  if (!Number.isFinite(value)) return "n/a";
  return `${formatExp(value, digits)}×`;
}
