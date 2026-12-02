import { clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatExp, formatFixed } from "../lib/math.mjs";
import {
  ansatzSpectrum,
  teslaGroundVoltage,
  teslaInductiveVoltage,
  teslaLightingDistance,
  teslaRadiatedVoltage,
  teslaSkinDepth,
  twoModeEfficiency,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const AREA = 10;
const LENGTH = 10;
const R_MIN = 0.1;
const R_MAX = 10_000;

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    rho: 100,
    current: 10,
    frequency: 1e5,
    separation: 1,
    threshold: 100,
    kappa: 1,
    scalar: false,
  };
  let palette = readPalette();

  const paths = (r) => ({
    ground: teslaGroundVoltage({
      rho: state.rho,
      current: state.current,
      r,
      separation: state.separation,
    }),
    inductive: teslaInductiveVoltage({
      current: state.current,
      frequencyHz: state.frequency,
      areaTx: AREA,
      areaRx: AREA,
      r,
    }),
    radiated: teslaRadiatedVoltage({
      current: state.current,
      frequencyHz: state.frequency,
      lengthTx: LENGTH,
      lengthRx: LENGTH,
      r,
    }),
  });

  const distances = () => {
    const values = [];
    const low = Math.log10(R_MIN);
    const high = Math.log10(R_MAX);
    for (let index = 0; index <= 72; index += 1) {
      values.push(10 ** (low + ((high - low) * index) / 72));
    }
    return values;
  };

  const lighting = (path) =>
    teslaLightingDistance({
      path,
      rho: state.rho,
      current: state.current,
      separation: state.separation,
      frequencyHz: state.frequency,
      thresholdV: state.threshold,
      areaTx: AREA,
      areaRx: AREA,
      lengthTx: LENGTH,
      lengthRx: LENGTH,
    });

  const view = createCanvasView(canvas, draw);

  function drawPaths(ctx, rect, font) {
    const grid = distances();
    const series = grid.map((r) => ({ r, ...paths(r) }));
    const delta = teslaSkinDepth({
      rho: state.rho,
      frequencyHz: state.frequency,
    });
    const wavelength = 299_792_458 / state.frequency;
    const allValues = series.flatMap((row) => [
      row.ground,
      row.inductive,
      row.radiated,
    ]);
    const yLow = Math.max(1e-18, Math.min(...allValues, state.threshold) / 30);
    const yHigh = Math.max(...allValues, state.threshold) * 30;
    const xLow = Math.log10(R_MIN);
    const xHigh = Math.log10(R_MAX);
    const yLowLog = Math.log10(yLow);
    const yHighLog = Math.log10(yHigh);
    const mapX = (r) =>
      rect.x + ((Math.log10(r) - xLow) / (xHigh - xLow)) * rect.width;
    const mapY = (value) =>
      rect.y +
      rect.height -
      ((Math.log10(value) - yLowLog) / (yHighLog - yLowLog)) * rect.height;

    label(ctx, "Voltage versus range: three conventional paths", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });

    // Decade grid.
    for (let exponent = Math.ceil(xLow); exponent <= Math.floor(xHigh); exponent += 1) {
      const x = mapX(10 ** exponent);
      line(ctx, [[x, rect.y], [x, rect.y + rect.height]], {
        color: palette.grid,
        width: 1,
        dash: [2, 5],
      });
    }
    for (let exponent = Math.ceil(yLowLog); exponent <= Math.floor(yHighLog); exponent += 1) {
      const y = mapY(10 ** exponent);
      line(ctx, [[rect.x, y], [rect.x + rect.width, y]], {
        color: palette.grid,
        width: 1,
        dash: [2, 5],
      });
    }
    line(ctx, [[rect.x, rect.y + rect.height], [rect.x + rect.width, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    line(ctx, [[rect.x, rect.y], [rect.x, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });

    const seriesStyle = [
      ["ground", palette.e],
      ["inductive", palette.b],
      ["radiated", palette.accent],
    ];
    seriesStyle.forEach(([key, color]) => {
      const points = series.map((row) => [mapX(row.r), mapY(row[key])]);
      line(ctx, points, { color, width: 2 });
    });

    const thresholdY = mapY(state.threshold);
    line(ctx, [[rect.x, thresholdY], [rect.x + rect.width, thresholdY]], {
      color: palette.danger,
      width: 1.5,
      dash: [5, 4],
    });
    label(ctx, "threshold", rect.x + 6, thresholdY - 6, {
      color: palette.danger,
      font: "9px system-ui, sans-serif",
    });

    if (delta >= R_MIN && delta <= R_MAX) {
      const x = mapX(delta);
      line(ctx, [[x, rect.y], [x, rect.y + rect.height]], {
        color: palette.e,
        width: 1,
        dash: [4, 4],
      });
      label(ctx, "skin depth", x + 3, rect.y + 12, {
        color: palette.e,
        font: "8px system-ui, sans-serif",
      });
    }
    if (wavelength >= R_MIN && wavelength <= R_MAX) {
      const x = mapX(wavelength);
      line(ctx, [[x, rect.y], [x, rect.y + rect.height]], {
        color: palette.accent,
        width: 1,
        dash: [4, 4],
      });
      label(ctx, "wavelength", x - 3, rect.y + 12, {
        color: palette.accent,
        font: "8px system-ui, sans-serif",
        align: "right",
      });
    }

    seriesStyle.forEach(([key, color], index) => {
      const x = rect.x + 8;
      const y = rect.y + 18 + index * 14;
      line(ctx, [[x, y - 4], [x + 16, y - 4]], { color, width: 2 });
      label(ctx, key, x + 22, y, {
        color: palette.fg,
        font: "9px system-ui, sans-serif",
      });
    });

    label(ctx, `${formatExp(R_MIN, 0)} m`, rect.x, rect.y + rect.height + 14, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
    });
    label(ctx, `${formatExp(R_MAX, 0)} m`, rect.x + rect.width, rect.y + rect.height + 14, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
      align: "right",
    });
    label(ctx, formatExp(yHigh, 0), rect.x - 6, rect.y + 8, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
      align: "right",
    });
    label(ctx, formatExp(yLow, 0), rect.x - 6, rect.y + rect.height, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
      align: "right",
    });
  }

  function drawEfficiency(ctx, rect, font) {
    label(ctx, "Matching efficiency", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    const samples = 120;
    const points = [];
    for (let index = 0; index <= samples; index += 1) {
      const kappa = (2 * index) / samples;
      const eta = twoModeEfficiency(kappa);
      const x = rect.x + (kappa / 2) * rect.width;
      const y = rect.y + rect.height - eta * rect.height;
      points.push([x, y]);
    }
    line(ctx, points, { color: palette.b, width: 2 });
    line(ctx, [[rect.x, rect.y], [rect.x, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    line(ctx, [[rect.x, rect.y + rect.height], [rect.x + rect.width, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    const markerX = rect.x + (state.kappa / 2) * rect.width;
    const markerY = rect.y + rect.height - twoModeEfficiency(state.kappa) * rect.height;
    line(ctx, [[markerX, rect.y + rect.height], [markerX, markerY]], {
      color: palette.accent,
      width: 1,
      dash: [3, 3],
    });
    label(ctx, `κ = ${formatFixed(state.kappa, 2)}`, markerX + 4, markerY - 4, {
      color: palette.accent,
      font: "9px system-ui, sans-serif",
    });
    label(ctx, "1", rect.x - 4, rect.y + 4, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
      align: "right",
    });
    label(ctx, "0", rect.x - 4, rect.y + rect.height, {
      color: palette.muted,
      font: "8px system-ui, sans-serif",
      align: "right",
    });
  }

  function drawSummary(ctx, rect, font) {
    const values = paths(1);
    const delta = teslaSkinDepth({
      rho: state.rho,
      frequencyHz: state.frequency,
    });
    const wavelength = 299_792_458 / state.frequency;
    const modes = ansatzSpectrum({ g: state.scalar ? 1 : 0 });
    const lines = [
      "At 1 m:",
      `ground ${formatExp(values.ground, 2)} V`,
      `inductive ${formatExp(values.inductive, 2)} V`,
      `radiated ${formatExp(values.radiated, 2)} V`,
      `Threshold: ground ${formatFixed(lighting("ground"), 2)} m,`,
      `inductive ${formatFixed(lighting("inductive"), 2)} m, ` +
        `radiated ${formatFixed(lighting("radiated"), 2)} m (invalid here)`,
      `Skin depth ${formatFixed(delta, 1)} m; wavelength ${formatExp(wavelength, 2)} m`,
      `Coupled modes: ${modes.coupled.total} ` +
        `(${modes.coupled.maxwell} Maxwell + ${modes.coupled.phi} phi + ${modes.coupled.chi} chi)`,
      state.scalar
        ? "Scalar sector on (illustrative); anchor unchanged."
        : "Scalar sector off; anchor needs no scalar coupling.",
    ];
    lines.forEach((text, index) => {
      label(ctx, text, rect.x, rect.y + index * 18, {
        color: index === lines.length - 1 ? palette.fg : palette.muted,
        font: index === lines.length - 1 ? "10px system-ui, sans-serif" : "9px system-ui, sans-serif",
      });
    });
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = "12px system-ui, sans-serif";
    const left = { x: 62, y: 56, width: width * 0.56, height: height - 118 };
    const rightX = left.x + left.width + 34;
    const rightWidth = width - rightX - 24;
    drawPaths(ctx, left, font);
    drawEfficiency(
      ctx,
      { x: rightX, y: 56, width: rightWidth, height: 170 },
      font,
    );
    drawSummary(
      ctx,
      { x: rightX, y: 278, width: rightWidth, height: height - 320 },
      font,
    );
  }

  function readoutValues() {
    const values = paths(1);
    const delta = teslaSkinDepth({
      rho: state.rho,
      frequencyHz: state.frequency,
    });
    const wavelength = 299_792_458 / state.frequency;
    const modes = ansatzSpectrum({ g: state.scalar ? 1 : 0 });
    const dominant = Object.entries(values).reduce(
      (best, entry) => (entry[1] > best[1] ? entry : best),
      ["ground", values.ground],
    )[0];
    setText(root, "ground-1m", formatExp(values.ground, 3));
    setText(root, "inductive-1m", formatExp(values.inductive, 3));
    setText(root, "radiated-1m", formatExp(values.radiated, 3));
    setText(root, "ground-distance", `${formatFixed(lighting("ground"), 2)} m`);
    setText(root, "inductive-distance", `${formatFixed(lighting("inductive"), 2)} m`);
    setText(
      root,
      "radiated-distance",
      `${formatFixed(lighting("radiated"), 2)} m (invalid here)`,
    );
    setText(root, "skin-depth", `${formatFixed(delta, 1)} m`);
    setText(root, "wavelength", `${formatExp(wavelength, 2)} m`);
    setText(root, "efficiency", formatFixed(twoModeEfficiency(state.kappa), 3));
    setText(root, "coupled-modes", String(modes.coupled.total));
    setText(
      root,
      "scalar-status",
      state.scalar ? "illustrative scalar sector on" : "off (Maxwell anchor)",
    );
    setText(root, "dominant-path", dominant);
    setReadout(
      root,
      `At 1 m: ground ${formatExp(values.ground, 2)} V, ` +
        `inductive ${formatExp(values.inductive, 2)} V, ` +
        `radiated ${formatExp(values.radiated, 2)} V. ` +
        `Scalar coupling ${state.scalar ? "on (illustrative)" : "off"}; ` +
        `the anchor is reproduced in the Maxwell sector.`,
    );
  }

  const controls = [
    ["rho", (value) => (state.rho = value), (value) => `${formatFixed(value, 0)} Ω·m`],
    ["current", (value) => (state.current = value), (value) => `${formatFixed(value, 0)} A`],
    [
      "frequency",
      (value) => (state.frequency = value),
      (value) => `${formatExp(value, 1)} Hz`,
    ],
    [
      "separation",
      (value) => (state.separation = value),
      (value) => `${formatFixed(value, 1)} m`,
    ],
    [
      "threshold",
      (value) => (state.threshold = value),
      (value) => `${formatFixed(value, 0)} V`,
    ],
    ["kappa", (value) => (state.kappa = value), (value) => formatFixed(value, 2)],
  ].map(([name, onChange, format]) =>
    bindRange(root, name, (value) => {
      onChange(value);
      view.invalidate();
      readoutValues();
    }, format),
  );
  const scalarInput = bindCheckbox(root, "scalar-coupling", (checked) => {
    state.scalar = checked;
    view.invalidate();
    readoutValues();
  });

  bindAction(root, "reset", () => {
    state.rho = 100;
    state.current = 10;
    state.frequency = 1e5;
    state.separation = 1;
    state.threshold = 100;
    state.kappa = 1;
    state.scalar = false;
    controls[0].value = "100";
    controls[1].value = "10";
    controls[2].value = "100000";
    controls[3].value = "1";
    controls[4].value = "100";
    controls[5].value = "1";
    scalarInput.checked = false;
    controls.forEach((input) => input.dispatchEvent(new Event("input")));
    view.invalidate();
    readoutValues();
  });

  const stopTheme = watchTheme(() => {
    palette = readPalette();
    view.invalidate();
  });

  readoutValues();

  return {
    destroy() {
      stopTheme();
      view.dispose();
    },
  };
}
