import { arrow, circle, clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { TAU, formatExp, formatFixed } from "../lib/math.mjs";
import {
  kozyrevDelaySeconds,
  kozyrevFrameDraggingRatio,
  kozyrevWeightRatio,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const AU_M = 1.495978707e11;
const LY_M = 9.4607304725808e15;
const SECONDS_PER_YEAR = 365.25 * 24 * 3600;

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    c2Log: Math.log10(700_000),
    u: 25,
    time: 0,
  };
  let palette = readPalette();
  const view = createCanvasView(canvas, draw);
  const animator = createAnimator({
    onTick(dt) {
      state.time += dt;
      view.invalidate();
    },
  });

  const c2 = () => 10 ** state.c2Log;

  function drawGyro(ctx, rect, font) {
    const cx = rect.x + rect.width / 2;
    const cy = rect.y + rect.height * 0.54;
    const radius = Math.min(rect.width, rect.height) * 0.28;
    const angle = state.time * 2.4;
    line(ctx, [[cx, cy - radius * 1.35], [cx, cy + radius * 1.35]], {
      color: palette.muted,
      width: 1.5,
      dash: [5, 5],
    });
    circle(ctx, cx, cy, radius, {
      fill: palette.panel,
      stroke: palette.muted,
      width: 1.5,
    });
    circle(ctx, cx + radius * Math.cos(angle), cy + radius * Math.sin(angle) * 0.35, 6, {
      fill: palette.e,
      stroke: palette.bg,
      width: 1,
    });
    const ratio = kozyrevWeightRatio({ u: state.u, c2: c2() });
    const lift = Math.min(90, ratio * 120000);
    arrow(ctx, cx, cy, cx, cy - radius - lift, {
      color: palette.b,
      width: 2,
      head: 7,
    });
    label(ctx, `u = ${formatFixed(state.u, 0)} m/s`, cx, cy + radius + 20, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, "rotating gyroscope", cx, rect.y + 8, {
      color: palette.fg,
      font,
      align: "center",
    });
  }

  function drawDelay(ctx, rect, font) {
    const delayAu = kozyrevDelaySeconds({ distanceM: AU_M, c2: c2() });
    const delaySirius = kozyrevDelaySeconds({ distanceM: 8.6 * LY_M, c2: c2() });
    label(ctx, "finite-c₂ delay", rect.x, rect.y - 8, { color: palette.fg, font });
    const rows = [
      { label: "1 AU", seconds: delayAu, text: `${formatFixed(delayAu / 86400, 2)} days` },
      {
        label: "Sirius",
        seconds: delaySirius,
        text: `${formatExp(delaySirius / SECONDS_PER_YEAR, 2)} years`,
      },
    ];
    const logMax = 1e14;
    rows.forEach((row, index) => {
      const y = rect.y + 22 + index * 52;
      const width = Math.max(2, (Math.log10(Math.max(row.seconds, 1)) / Math.log10(logMax)) * rect.width);
      label(ctx, row.label, rect.x, y - 10, { color: palette.muted, font });
      line(ctx, [[rect.x, y + 8], [rect.x + rect.width, y + 8]], {
        color: palette.grid,
        width: 10,
      });
      line(ctx, [[rect.x, y + 8], [rect.x + width, y + 8]], {
        color: index === 0 ? palette.e : palette.b,
        width: 10,
      });
      label(ctx, row.text, rect.x + 6, y + 26, { color: palette.fg, font });
    });
    label(ctx, "a finite c₂ is not instantaneous", rect.x, rect.y + rect.height - 2, {
      color: palette.muted,
      font,
    });
  }

  function drawContradictions(ctx, rect, font) {
    const ratio = kozyrevWeightRatio({ u: state.u, c2: c2() });
    const frame = kozyrevFrameDraggingRatio({ u: state.u });
    label(ctx, "what the model needs vs what 3D flux gives", rect.x, rect.y - 8, {
      color: palette.fg,
      font,
    });
    const items = [
      {
        label: "claimed radial influence",
        value: 1,
        text: "1/r",
        color: palette.b,
      },
      {
        label: "static 3D Gauss flux",
        value: 0.18,
        text: "1/r²",
        color: palette.e,
      },
      {
        label: "claimed Δm/m",
        value: 1,
        text: formatExp(ratio, 1),
        color: palette.b,
      },
      {
        label: "frame dragging",
        value: 0.1,
        text: formatExp(frame.equivalentDmOverM, 1),
        color: palette.accent,
      },
    ];
    items.forEach((item, index) => {
      const y = rect.y + 18 + index * 28;
      label(ctx, item.label, rect.x, y, { color: palette.muted, font });
      line(ctx, [[rect.x + rect.width * 0.46, y], [rect.x + rect.width * 0.46 + rect.width * 0.4 * item.value, y]], {
        color: item.color,
        width: 9,
      });
      label(ctx, item.text, rect.x + rect.width - 4, y, {
        color: palette.fg,
        font,
        align: "right",
      });
    });
    label(ctx, `frame dragging is ${formatExp(frame.ratioClaimedToGr, 1)} times too small`, rect.x, rect.y + rect.height - 4, {
      color: palette.muted,
      font,
    });
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const stacked = width < 700;
    const margin = Math.max(40, width * 0.06);
    const gap = stacked ? 54 : 32;
    const topHeight = stacked ? (height - 126 - gap) / 2 : height * 0.52;
    const left = {
      x: margin,
      y: 34,
      width: stacked ? width - margin * 2 : (width - margin * 2 - gap) / 2,
      height: topHeight,
    };
    const right = stacked
      ? { x: margin, y: left.y + left.height + gap, width: left.width, height: left.height }
      : { x: left.x + left.width + gap, y: left.y, width: left.width, height: left.height };
    const bottom = {
      x: margin,
      y: stacked ? right.y + right.height + gap : left.y + left.height + 44,
      width: width - margin * 2,
      height: stacked ? height - (right.y + right.height + gap) - 24 : height - left.height - 100,
    };
    drawGyro(ctx, left, font);
    drawDelay(ctx, right, font);
    if (bottom.height > 80) drawContradictions(ctx, bottom, font);
  }

  function readoutValues() {
    const ratio = kozyrevWeightRatio({ u: state.u, c2: c2() });
    const delayAu = kozyrevDelaySeconds({ distanceM: AU_M, c2: c2() });
    const delaySirius = kozyrevDelaySeconds({ distanceM: 8.6 * LY_M, c2: c2() });
    const frame = kozyrevFrameDraggingRatio({ u: state.u });
    setText(root, "c2", formatExp(c2(), 2));
    setText(root, "u", formatFixed(state.u, 0));
    setText(root, "ratio", formatExp(ratio, 2));
    setText(root, "delay-au", formatFixed(delayAu / 86400, 2));
    setText(root, "delay-sirius", formatExp(delaySirius / SECONDS_PER_YEAR, 2));
    setText(root, "frame-ratio", formatExp(frame.ratioClaimedToGr, 1));
    setReadout(
      root,
      `c₂ = ${formatExp(c2(), 1)} m/s · ΔF/F = ${formatExp(
        ratio,
        1,
      )} · 1 AU delay ${formatFixed(delayAu / 86400, 2)} d · Sirius ${formatExp(
        delaySirius / SECONDS_PER_YEAR,
        1,
      )} yr · frame dragging ${formatExp(frame.ratioClaimedToGr, 1)} times too small`,
    );
  }

  function setC2(value) {
    state.c2Log = Math.log10(value);
    const input = $(root, '[data-control="c2-log"]');
    const output = $(root, '[data-output="c2-log"]');
    if (input) input.value = String(state.c2Log);
    if (output) output.value = `${formatExp(value, 1)} m/s`;
    view.invalidate();
    readoutValues();
  }

  const c2Input = bindRange(
    root,
    "c2-log",
    (value) => {
      state.c2Log = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${formatExp(10 ** value, 1)} m/s`,
  );
  const uInput = bindRange(
    root,
    "u",
    (value) => {
      state.u = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${formatFixed(value, 0)} m/s`,
  );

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
  bindAction(root, "c2-700", () => setC2(700_000));
  bindAction(root, "c2-2200", () => setC2(2_200_000));
  bindAction(root, "c2-2-5", () => setC2(2_500));
  bindAction(root, "reset", () => {
    state.c2Log = Math.log10(700_000);
    state.u = 25;
    state.time = 0;
    c2Input.value = String(state.c2Log);
    uInput.value = "25";
    const c2Output = $('[data-output="c2-log"]');
    const uOutput = $('[data-output="u"]');
    if (c2Output) c2Output.value = "7.0e+5 m/s";
    if (uOutput) uOutput.value = "25 m/s";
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
