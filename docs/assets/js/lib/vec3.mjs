export const Z = Object.freeze([0, 0, 1]);

export const add = (a, b) => [
  a[0] + b[0],
  a[1] + b[1],
  a[2] + b[2],
];

export const sub = (a, b) => [
  a[0] - b[0],
  a[1] - b[1],
  a[2] - b[2],
];

export const scale = (a, factor) => [
  a[0] * factor,
  a[1] * factor,
  a[2] * factor,
];

export const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];

export const cross = (a, b) => [
  a[1] * b[2] - a[2] * b[1],
  a[2] * b[0] - a[0] * b[2],
  a[0] * b[1] - a[1] * b[0],
];

export const norm = (a) => Math.hypot(a[0], a[1], a[2]);

export function normalize(a) {
  const length = norm(a);
  if (length === 0) throw new Error("cannot normalize a zero vector");
  return scale(a, 1 / length);
}

/**
 * Orthographic camera. World: x right, y depth, z up.
 * Returns screen x/y and a depth value for painter ordering.
 */
export function project(vector, yaw = 0.6, pitch = 0.35) {
  const cy = Math.cos(yaw);
  const sy = Math.sin(yaw);
  const cp = Math.cos(pitch);
  const sp = Math.sin(pitch);
  const x1 = vector[0] * cy - vector[1] * sy;
  const y1 = vector[0] * sy + vector[1] * cy;
  const z1 = vector[2];
  return {
    x: x1,
    y: -(z1 * cp - y1 * sp),
    depth: y1 * cp + z1 * sp,
  };
}
