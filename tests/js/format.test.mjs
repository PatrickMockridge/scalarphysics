import test from "node:test";
import assert from "node:assert/strict";

import { formatExp, power10, superscript } from "../../docs/assets/js/lib/math.mjs";

test("superscript maps signs and the decimal point", () => {
  assert.equal(superscript("-12.0"), "⁻¹²·⁰");
  assert.equal(power10("-3"), "10⁻³");
});

test("formatExp renders scientific notation with unicode powers", () => {
  assert.equal(formatExp(1e-12, 1), "1.0×10⁻¹²");
  assert.equal(formatExp(4.1e11, 1), "4.1×10¹¹");
  assert.equal(formatExp(0), "0");
});
