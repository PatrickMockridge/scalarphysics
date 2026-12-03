import {
  arrow,
  circle,
  clear,
  createCanvasView,
  label,
  line,
  richLabel,
} from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatExp, formatFixed, logspace, power10, TAU } from "../lib/math.mjs";
import {
  dipoleFieldsNormalized,
  dipoleLocalSlope,
  dipoleMagnitudes,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const U_MIN = 0.12;
const U_MAX = 8;
const PROBE_THETA = 0.9;

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    time: 0,
    probeLog: 0,
    showSlopes: true,
    showPlot: true,
  };
  let palette = readPalette();
  const view = createCanvasView(canvas, draw);

  const animator = createAnimator({
    onTick(dt) {
      state.time += dt;
      view.invalidate();
    },
  });

  function phase() {
    return state.time * 1.6;
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const smallFont =
      width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const wide = width > 760;
    const centerX = wide ? width * 0.38 : width * 0.5;
    const centerY = height * 0.54;
    const mapRadius = Math.min(
      wide ? width * 0.32 : width * 0.4,
      height * 0.4,
    );
    const logMin = Math.log10(U_MIN);
    const logSpan = Math.log10(U_MAX) - logMin;

    const radiusFor = (u) =>
      Math.max(4, (mapRadius * (Math.log10(u) - logMin)) / logSpan);
    const point = (u, theta) => [
      centerX + radiusFor(u) * Math.sin(theta),
      centerY - radiusFor(u) * Math.cos(theta),
    ];

    line(ctx, [[centerX, centerY - mapRadius], [centerX, centerY + mapRadius]], {
      color: palette.grid,
      width: 1,
      dash: [3, 5],
    });
    line(ctx, [[centerX - mapRadius, centerY], [centerX + mapRadius, centerY]], {
      color: palette.grid,
      width: 1,
      dash: [3, 5],
    });

    for (const u of [0.2, 0.5, 1, 2, 4, 8]) {
      const radius = radiusFor(u);
      circle(ctx, centerX, centerY, radius, {
        stroke: u === 1 ? palette.accent : palette.grid,
        width: u === 1 ? 1.6 : 1,
        dash: u === 1 ? [5, 4] : [],
      });
    }
    if (width >= 600) {
      label(ctx, "near/far boundary · kr = 1", centerX, centerY - radiusFor(1) - 8, {
        color: palette.accent,
        font: smallFont,
        align: "center",
      });
      label(ctx, "kr = 8", centerX, centerY - radiusFor(8) - 8, {
        color: palette.muted,
        font: smallFont,
        align: "center",
      });
    }

    if (state.showSlopes) {
      line(ctx, [[centerX, centerY - 7], [centerX, centerY + 7]], {
        color: palette.fg,
        width: 2,
      });
      label(ctx, "dipole", centerX + 10, centerY + 24, {
        color: palette.fg,
        font: smallFont,
      });
    }

    const us = logspace(logMin, Math.log10(U_MAX), 10);
    const thetas = Array.from({ length: 16 }, (_, index) => (TAU * index) / 16);
    for (const u of us) {
      for (const theta of thetas) {
        const field = dipoleFieldsNormalized(u, theta, phase());
        const magnitude = Math.hypot(field.ex, field.ez);
        if (magnitude === 0) continue;
        const [x, y] = point(u, theta);
        const length = 2.5 + 13 * Math.min(1, Math.log10(1 + 50 * magnitude) / 4);
        const ux = field.ex / magnitude;
        const uz = field.ez / magnitude;
        arrow(ctx, x, y, x + ux * length, y - uz * length, {
          color: u < 1 ? palette.b : palette.e,
          width: u < 1 ? 1.1 : 1.3,
          head: 2.5,
        });
      }
    }

    const shellU = U_MIN + ((state.time * 1.6) % (U_MAX - U_MIN));
    const shellRadius = radiusFor(shellU);
    circle(ctx, centerX, centerY, shellRadius, {
      stroke: palette.accent,
      width: 1.2,
      dash: [5, 5],
    });
    if (shellRadius > mapRadius * 0.3) {
      label(
        ctx,
        "phase shell",
        centerX + shellRadius * 0.72,
        centerY - shellRadius * 0.72,
        {
          color: palette.accent,
          font: smallFont,
        },
      );
    }

    const probeU = 10 ** state.probeLog;
    const displayProbeU = Math.min(U_MAX, Math.max(U_MIN, probeU));
    const [probeX, probeY] = point(displayProbeU, PROBE_THETA);
    circle(ctx, probeX, probeY, 4, {
      fill: palette.accent,
      stroke: palette.bg,
      width: 1.5,
    });
    label(ctx, "probe", probeX + 7, probeY - 8, {
      color: palette.accent,
      font: smallFont,
    });

    if (wide && state.showPlot) {
      drawInset(ctx, width, height, smallFont);
    }

    label(
      ctx,
      "Dipole cross-section · arrow length is log-scaled",
      18,
      20,
      { color: palette.muted, font: smallFont },
    );
  }

  function drawInset(ctx, width, height, font) {
    const rect = {
      x: width * 0.68,
      y: 58,
      width: width * 0.28,
      height: height * 0.4,
    };
    const xMin = 0.05;
    const xMax = 50;
    const yMin = 1e-5;
    const yMax = 1e5;
    line(ctx, [[rect.x, rect.y + rect.height], [rect.x + rect.width, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    line(ctx, [[rect.x, rect.y], [rect.x, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    const xOf = (u) =>
      rect.x +
      ((Math.log10(u) - Math.log10(xMin)) /
        (Math.log10(xMax) - Math.log10(xMin))) *
        rect.width;
    const yOf = (value) =>
      rect.y +
      rect.height -
      ((Math.log10(value) - Math.log10(yMin)) /
        (Math.log10(yMax) - Math.log10(yMin))) *
        rect.height;
    const us = logspace(Math.log10(xMin), Math.log10(xMax), 180);
    for (const component of ["er", "et", "bp"]) {
      const color =
        component === "er" ? palette.b : component === "et" ? palette.e : palette.g;
      const points = us.map((u) => {
        const value = Math.max(dipoleMagnitudes(u, PROBE_THETA)[component], yMin);
        return [xOf(u), yOf(value)];
      });
      line(ctx, points, { color, width: 1.5 });
    }
    richLabel(ctx, "|E_{r}|, |E_{θ}|, |cB_{φ}|", rect.x + 4, rect.y + 10, {
      color: palette.fg,
      font,
    });
    label(ctx, "kr", rect.x + rect.width / 2, rect.y + rect.height + 16, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, "slope −3 → −1", rect.x + 4, rect.y + rect.height - 8, {
      color: palette.muted,
      font,
    });
  }

  function readoutValues() {
    const probeU = 10 ** state.probeLog;
    const magnitudes = dipoleMagnitudes(probeU, PROBE_THETA);
    const slopes = {
      er: dipoleLocalSlope("er", probeU, PROBE_THETA),
      et: dipoleLocalSlope("et", probeU, PROBE_THETA),
      bp: dipoleLocalSlope("bp", probeU, PROBE_THETA),
    };
    setText(root, "probe", formatFixed(probeU, 2));
    setText(root, "er", formatExp(magnitudes.er, 2));
    setText(root, "et", formatExp(magnitudes.et, 2));
    setText(root, "bp", formatExp(magnitudes.bp, 2));
    setText(root, "slope-er", formatFixed(slopes.er, 2));
    setText(root, "slope-et", formatFixed(slopes.et, 2));
    setText(root, "slope-bp", formatFixed(slopes.bp, 2));
    setReadout(
      root,
      `probe kr = ${formatFixed(probeU, 2)} · |E_r| = ${formatExp(
        magnitudes.er,
        1,
      )} · |E_θ| = ${formatExp(magnitudes.et, 1)} · local slopes E_r ${formatFixed(
        slopes.er,
        2,
      )}, E_θ ${formatFixed(slopes.et, 2)}, B_φ ${formatFixed(slopes.bp, 2)}`,
    );
  }

  bindRange(
    root,
    "probe",
    (value) => {
      state.probeLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${power10(value.toFixed(2))}`,
  );
  bindCheckbox(root, "show-slopes", (checked) => {
    state.showSlopes = checked;
    view.invalidate();
  });
  bindCheckbox(root, "show-plot", (checked) => {
    state.showPlot = checked;
    view.invalidate();
  });

  const playButton = $('[data-action="play"]');
  playButton.textContent = animator.playing ? "Pause" : "Play";
  bindAction(root, "play", (button) => {
    const playing = animator.toggle();
    button.textContent = playing ? "Pause" : "Play";
    view.invalidate();
  });
  bindAction(root, "step", () => {
    animator.pause();
    playButton.textContent = "Play";
    animator.step(0.1);
    readoutValues();
  });
  bindAction(root, "reset", () => {
    state.time = 0;
    state.probeLog = 0;
    state.showSlopes = true;
    state.showPlot = true;
    const probeInput = $(root, '[data-control="probe"]');
    const probeOutput = $(root, '[data-output="probe"]');
    const slopesInput = $(root, '[data-control="show-slopes"]');
    const plotInput = $(root, '[data-control="show-plot"]');
    if (probeInput) probeInput.value = "0";
    if (probeOutput) probeOutput.value = power10("0.00");
    if (slopesInput) slopesInput.checked = true;
    if (plotInput) plotInput.checked = true;
    view.invalidate();
    readoutValues();
  });

  const stopTheme = watchTheme(() => {
    palette = readPalette();
    view.invalidate();
  });
  const stopVisibility = watchVisibility(canvas, (visible) => {
    if (!visible) {
      animator.pause();
      playButton.textContent = "Play";
    }
  });

  readoutValues();

  return {
    destroy() {
      stopTheme();
      stopVisibility();
      animator.dispose();
      view.dispose();
    },
  };
}
