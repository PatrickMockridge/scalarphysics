import { clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatExp, logspace, power10 } from "../lib/math.mjs";
import {
  procaLongitudinalFraction,
  procaOmega,
  requiredMassForFrequency,
  wavenumber,
  omega0,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const PDG_BOUND_EV = 1e-18;
const REFERENCE_MASSES = [0, 1e-18, 1e-12, 1e-7];
const F_MIN = 1e6;
const F_MAX = 1e11;
const W_MIN = 1e-30;
const W_MAX = 1e5;
const M_MIN = 1e-24;
const M_MAX = 1e-3;

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    massLog: -12,
    frequencyLog: 8,
    massless: false,
  };
  let palette = readPalette();
  const view = createCanvasView(canvas, draw);

  const massEV = () => (state.massless ? 0 : 10 ** state.massLog);
  const frequencyHz = () => 10 ** state.frequencyLog;

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const smallFont =
      width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const stacked = width < 700;
    const margin = Math.max(46, width * 0.07);
    const gap = stacked ? 64 : 44;
    const panelWidth = stacked ? width - margin - 24 : (width - margin * 2 - gap) / 2;
    const panelHeight = stacked ? (height - 86 - gap) / 2 : height - 92;
    const left = { x: margin, y: 42, width: panelWidth, height: panelHeight };
    const right = stacked
      ? { x: margin, y: left.y + left.height + gap, width: panelWidth, height: panelHeight }
      : { x: margin + panelWidth + gap, y: 42, width: panelWidth, height: panelHeight };

    drawWeightPanel(ctx, left, smallFont);
    drawRequiredMassPanel(ctx, right, smallFont);
  }

  function logX(value, rect, min, max) {
    return rect.x + ((Math.log10(value) - Math.log10(min)) / (Math.log10(max) - Math.log10(min))) * rect.width;
  }

  function logY(value, rect, min, max) {
    return rect.y + rect.height - ((Math.log10(value) - Math.log10(min)) / (Math.log10(max) - Math.log10(min))) * rect.height;
  }

  function drawFrame(
    ctx,
    rect,
    xMin,
    xMax,
    yMin,
    yMax,
    xLabelText,
    yLabelText,
    font,
    { xTicks = [], yTicks = [] } = {},
  ) {
    for (let index = 0; index <= 4; index += 1) {
      const px = rect.x + (rect.width * index) / 4;
      line(ctx, [[px, rect.y], [px, rect.y + rect.height]], {
        color: palette.grid,
        width: 1,
        dash: [3, 5],
      });
    }
    for (let index = 0; index <= 4; index += 1) {
      const py = rect.y + (rect.height * index) / 4;
      line(ctx, [[rect.x, py], [rect.x + rect.width, py]], {
        color: palette.grid,
        width: 1,
        dash: [3, 5],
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
    for (const tick of xTicks) {
      const px = logX(tick, rect, xMin, xMax);
      line(ctx, [[px, rect.y + rect.height], [px, rect.y + rect.height + 4]], {
        color: palette.muted,
        width: 1,
      });
      label(ctx, `${power10(Math.round(Math.log10(tick)))}`, px, rect.y + rect.height + 14, {
        color: palette.muted,
        font,
        align: "center",
      });
    }
    for (const tick of yTicks) {
      const py = logY(tick, rect, yMin, yMax);
      line(ctx, [[rect.x - 4, py], [rect.x, py]], {
        color: palette.muted,
        width: 1,
      });
      label(ctx, `${power10(Math.round(Math.log10(tick)))}`, rect.x - 8, py, {
        color: palette.muted,
        font,
        align: "right",
      });
    }
    label(ctx, xLabelText, rect.x + rect.width / 2, rect.y + rect.height + 32, {
      color: palette.muted,
      font,
      align: "center",
    });
    if (yLabelText) {
      label(ctx, yLabelText, rect.x - 46, rect.y + rect.height / 2, {
        color: palette.muted,
        font,
        align: "right",
      });
    }
  }

  function drawWeightPanel(ctx, rect, font) {
    drawFrame(
      ctx,
      rect,
      F_MIN,
      F_MAX,
      W_MIN,
      W_MAX,
      "frequency (Hz)",
      "",
      font,
      {
        xTicks: [1e6, 1e8, 1e10],
        yTicks: [1e-30, 1e-20, 1e-10, 1, 1e5],
      },
    );
    label(ctx, "longitudinal weight w", rect.x, rect.y - 10, {
      color: palette.fg,
      font,
    });
    const frequencies = logspace(Math.log10(F_MIN), Math.log10(F_MAX), 120);
    const selected = massEV();
    for (const mass of REFERENCE_MASSES) {
      const values = frequencies.map((f) => {
        const k = wavenumber(f);
        return mass === 0 ? W_MIN : Math.max(procaLongitudinalFraction(k, mass), W_MIN);
      });
      const points = values.map((value, index) => [
        logX(frequencies[index], rect, F_MIN, F_MAX),
        logY(value, rect, W_MIN, W_MAX),
      ]);
      line(ctx, points, {
        color: mass === 0 ? palette.muted : palette.grid,
        width: mass === 0 ? 1.4 : 1.3,
        dash: mass === 0 ? [4, 4] : [],
      });
    }
    const selectedValues = frequencies.map((f) =>
      Math.max(procaLongitudinalFraction(wavenumber(f), selected), W_MIN),
    );
    line(
      ctx,
      selectedValues.map((value, index) => [
        logX(frequencies[index], rect, F_MIN, F_MAX),
        logY(value, rect, W_MIN, W_MAX),
      ]),
      { color: palette.accent, width: 2.6 },
    );
    const selectedFrequency = frequencyHz();
    const selectedX = logX(selectedFrequency, rect, F_MIN, F_MAX);
    line(ctx, [[selectedX, rect.y], [selectedX, rect.y + rect.height]], {
      color: palette.e,
      width: 1.2,
      dash: [4, 4],
    });
    label(ctx, "selected", selectedX + 5, rect.y + 12, {
      color: palette.e,
      font,
    });
    label(ctx, "massless → 0", rect.x + 6, rect.y + rect.height - 8, {
      color: palette.muted,
      font,
    });
    label(ctx, "100 MHz", rect.x + rect.width - 6, rect.y + 12, {
      color: palette.muted,
      font,
      align: "right",
    });
  }

  function drawRequiredMassPanel(ctx, rect, font) {
    drawFrame(
      ctx,
      rect,
      F_MIN,
      F_MAX,
      M_MIN,
      M_MAX,
      "frequency (Hz)",
      "",
      font,
      {
        xTicks: [1e6, 1e8, 1e10],
        yTicks: [1e-24, 1e-18, 1e-12, 1e-6, 1e-3],
      },
    );
    label(ctx, "required photon mass (eV/c²)", rect.x, rect.y - 10, {
      color: palette.fg,
      font,
    });
    const frequencies = logspace(Math.log10(F_MIN), Math.log10(F_MAX), 120);
    const points = frequencies.map((f) => [
      logX(f, rect, F_MIN, F_MAX),
      logY(requiredMassForFrequency(f), rect, M_MIN, M_MAX),
    ]);
    line(ctx, points, { color: palette.accent, width: 2.2 });
    const boundY = logY(PDG_BOUND_EV, rect, M_MIN, M_MAX);
    line(ctx, [[rect.x, boundY], [rect.x + rect.width, boundY]], {
      color: palette.b,
      width: 1.5,
      dash: [6, 4],
    });
    label(ctx, "PDG bound 1e-18 eV/c²", rect.x + 6, boundY - 8, {
      color: palette.b,
      font,
    });
    const f100 = logX(1e8, rect, F_MIN, F_MAX);
    line(ctx, [[f100, rect.y], [f100, rect.y + rect.height]], {
      color: palette.grid,
      width: 1,
      dash: [3, 4],
    });
    const f = frequencyHz();
    const required = requiredMassForFrequency(f);
    const px = logX(f, rect, F_MIN, F_MAX);
    const py = logY(required, rect, M_MIN, M_MAX);
    line(ctx, [[px - 5, py], [px + 5, py]], {
      color: palette.e,
      width: 2,
    });
    line(ctx, [[px, py - 5], [px, py + 5]], {
      color: palette.e,
      width: 2,
    });
    label(ctx, "selected", px + 8, py - 10, {
      color: palette.e,
      font,
    });
  }

  function readoutValues() {
    const mass = massEV();
    const f = frequencyHz();
    const k = wavenumber(f);
    const cutoff = omega0(mass);
    const omega = procaOmega(k, mass);
    const weight = procaLongitudinalFraction(k, mass);
    const required = requiredMassForFrequency(f);
    setText(root, "mass", state.massless ? "0 (massless)" : formatExp(mass, 2));
    setText(root, "frequency", formatExp(f, 2));
    setText(root, "omega0", formatExp(cutoff, 2));
    setText(root, "omega", formatExp(omega, 2));
    setText(root, "weight", formatExp(weight, 2));
    setText(root, "required", formatExp(required, 2));
    setText(root, "required-100", formatExp(requiredMassForFrequency(1e8), 2));
    setText(root, "ratio", formatExp(required / PDG_BOUND_EV, 2));
    setReadout(
      root,
      `m = ${state.massless ? "0" : formatExp(mass, 1)} eV/c² · w = ${formatExp(
        weight,
        1,
      )} · a 100 MHz mode needs ${formatExp(
        requiredMassForFrequency(1e8),
        1,
      )} eV/c², ${formatExp(requiredMassForFrequency(1e8) / PDG_BOUND_EV, 1)} times the PDG bound`,
    );
  }

  const massInput = bindRange(
    root,
    "mass-log",
    (value) => {
      state.massLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${power10(value.toFixed(1))} eV/c²`,
  );
  bindRange(
    root,
    "frequency-log",
    (value) => {
      state.frequencyLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${power10(value.toFixed(1))} Hz`,
  );
  bindCheckbox(root, "massless", (checked) => {
    state.massless = checked;
    massInput.disabled = checked;
    view.invalidate();
    readoutValues();
  });

  bindAction(root, "100-mhz", () => {
    state.frequencyLog = 8;
    const input = $(root, '[data-control="frequency-log"]');
    const output = $(root, '[data-output="frequency-log"]');
    if (input) input.value = "8";
    if (output) output.value = `${power10("8.0")} Hz`;
    view.invalidate();
    readoutValues();
  });
  bindAction(root, "pdg-bound", () => {
    state.massless = false;
    state.massLog = -18;
    massInput.disabled = false;
    massInput.value = "-18";
    const masslessInput = $(root, '[data-control="massless"]');
    const massOutput = $(root, '[data-output="mass-log"]');
    if (masslessInput) masslessInput.checked = false;
    if (massOutput) massOutput.value = `${power10("-18.0")} eV/c²`;
    view.invalidate();
    readoutValues();
  });
  bindAction(root, "reset", () => {
    state.massLog = -12;
    state.frequencyLog = 8;
    state.massless = false;
    massInput.disabled = false;
    massInput.value = "-12";
    const frequencyInput = $(root, '[data-control="frequency-log"]');
    const masslessInput = $(root, '[data-control="massless"]');
    const massOutput = $(root, '[data-output="mass-log"]');
    const frequencyOutput = $(root, '[data-output="frequency-log"]');
    if (frequencyInput) frequencyInput.value = "8";
    if (masslessInput) masslessInput.checked = false;
    if (massOutput) massOutput.value = `${power10("-12.0")} eV/c²`;
    if (frequencyOutput) frequencyOutput.value = `${power10("8.0")} Hz`;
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
