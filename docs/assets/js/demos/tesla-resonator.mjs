import { circle, clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatFixed } from "../lib/math.mjs";
import {
  coupledResonatorState,
  resonatorEfficiency,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    coupling: 0.1,
    quality: 1000,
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

  function drawTank(ctx, cx, cy, radius, charge, color, font) {
    circle(ctx, cx, cy, radius, {
      fill: palette.panel,
      stroke: color,
      width: 2,
    });
    const phase = charge * Math.PI * 1.7;
    circle(ctx, cx + Math.cos(phase) * radius * 0.72, cy + Math.sin(phase) * radius * 0.72, 5, {
      fill: color,
      stroke: palette.bg,
      width: 1,
    });
    label(ctx, `q = ${formatFixed(charge, 2)}`, cx, cy + radius + 18, {
      color: palette.muted,
      font,
      align: "center",
    });
  }

  function drawEfficiency(ctx, rect, font) {
    const kMin = 0.01;
    const kMax = 0.5;
    const x = (k) => rect.x + ((k - kMin) / (kMax - kMin)) * rect.width;
    const y = (eta) => rect.y + rect.height - eta * rect.height;
    line(ctx, [[rect.x, rect.y + rect.height], [rect.x + rect.width, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    line(ctx, [[rect.x, rect.y], [rect.x, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    const points = [];
    for (let index = 0; index <= 80; index += 1) {
      const k = kMin + ((kMax - kMin) * index) / 80;
      points.push([x(k), y(resonatorEfficiency({ coupling: k, qualityFactor: state.quality }))]);
    }
    line(ctx, points, { color: palette.accent, width: 2.4 });
    const selected = resonatorEfficiency({
      coupling: state.coupling,
      qualityFactor: state.quality,
    });
    const px = x(state.coupling);
    const py = y(selected);
    circle(ctx, px, py, 5, { fill: palette.e, stroke: palette.bg, width: 1.5 });
    label(ctx, `η = ${formatFixed(selected, 4)}`, px + 9, py - 10, {
      color: palette.e,
      font,
    });
    label(ctx, "coupling k", rect.x + rect.width / 2, rect.y + rect.height + 20, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, "load efficiency", rect.x - 8, rect.y + 10, {
      color: palette.muted,
      font,
      align: "right",
    });
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const margin = Math.max(42, width * 0.08);
    const topHeight = height * 0.5;
    const coilRadius = Math.min(46, width * 0.1);
    const leftX = margin + coilRadius;
    const rightX = width * 0.42;
    const centerY = topHeight * 0.55;
    const t = state.time * 2.2;
    const coupled = coupledResonatorState({
      coupling: state.coupling,
      t,
      omega0: 1,
    });

    drawTank(ctx, leftX, centerY, coilRadius, coupled.q1, palette.e, font);
    drawTank(ctx, rightX, centerY, coilRadius, coupled.q2, palette.b, font);
    line(
      ctx,
      [
        [leftX + coilRadius, centerY],
        [rightX - coilRadius, centerY],
      ],
      { color: palette.grid, width: 2, dash: [5, 5] },
    );
    label(ctx, "k", (leftX + rightX) / 2, centerY - 12, {
      color: palette.muted,
      font,
      align: "center",
    });

    const barX = width * 0.64;
    const barWidth = Math.max(90, width * 0.22);
    const barHeight = 16;
    const barTop = centerY - 42;
    label(ctx, "energy", barX, barTop - 12, { color: palette.fg, font });
    for (let index = 0; index < 2; index += 1) {
      const value = index === 0 ? coupled.energy1 : coupled.energy2;
      const y = barTop + index * 34;
      line(ctx, [[barX, y], [barX + barWidth, y]], { color: palette.grid, width: barHeight });
      line(ctx, [[barX, y], [barX + barWidth * Math.min(1, value), y]], {
        color: index === 0 ? palette.e : palette.b,
        width: barHeight,
      });
      label(ctx, index === 0 ? "tank 1" : "tank 2", barX, y + 22, {
        color: palette.muted,
        font,
      });
    }

    const plot = {
      x: margin + 34,
      y: topHeight + 34,
      width: width - margin - 70,
      height: height - topHeight - 88,
    };
    drawEfficiency(ctx, plot, font);
  }

  function readoutValues() {
    const efficiency = resonatorEfficiency({
      coupling: state.coupling,
      qualityFactor: state.quality,
    });
    const modes = coupledResonatorState({
      coupling: state.coupling,
      t: state.time * 2.2,
      omega0: 1,
    });
    setText(root, "coupling", formatFixed(state.coupling, 2));
    setText(root, "quality", formatFixed(state.quality, 0));
    setText(root, "omega-minus", formatFixed(modes.omegaMinus, 4));
    setText(root, "omega-plus", formatFixed(modes.omegaPlus, 4));
    setText(root, "efficiency", formatFixed(efficiency, 4));
    setReadout(
      root,
      `k = ${formatFixed(state.coupling, 2)} · Q = ${formatFixed(
        state.quality,
        0,
      )} · η = ${formatFixed(efficiency, 4)} · exchange is lossless in the toy model`,
    );
  }

  const couplingInput = bindRange(
    root,
    "coupling",
    (value) => {
      state.coupling = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 2),
  );
  const qualityInput = bindRange(
    root,
    "quality",
    (value) => {
      state.quality = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 0),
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
  bindAction(root, "reset", () => {
    state.coupling = 0.1;
    state.quality = 1000;
    state.time = 0;
    couplingInput.value = "0.1";
    qualityInput.value = "1000";
    const couplingOutput = $('[data-output="coupling"]');
    const qualityOutput = $('[data-output="quality"]');
    if (couplingOutput) couplingOutput.value = "0.10";
    if (qualityOutput) qualityOutput.value = "1000";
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
