import { circle, clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatFixed } from "../lib/math.mjs";
import { schumannFrequency } from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const EARTH_RADIUS_M = 6_371_000;
const OBSERVED_HZ = [0, 7.83, 14.3, 20.8, 27.3, 33.8];

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    mode: 1,
    showObserved: true,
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

  function drawCavity(ctx, rect, font) {
    const cx = rect.x + rect.width / 2;
    const cy = rect.y + rect.height / 2;
    const radius = Math.min(rect.width, rect.height) * 0.34;
    const n = state.mode;
    const t = state.time * 1.6;
    circle(ctx, cx, cy, radius, {
      fill: palette.panel,
      stroke: palette.muted,
      width: 1.5,
    });
    const points = [];
    for (let index = 0; index <= 240; index += 1) {
      const phi = (2 * Math.PI * index) / 240;
      const radial = radius * (1 + 0.12 * Math.cos(n * phi) * Math.cos(t));
      points.push([cx + radial * Math.cos(phi), cy + radial * Math.sin(phi)]);
    }
    line(ctx, points, { color: palette.accent, width: 2.4 });
    circle(ctx, cx, cy, radius * 0.18, { fill: palette.e, stroke: palette.bg, width: 1.5 });
    label(ctx, "Earth", cx, cy + radius + 18, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, `n = ${n} standing mode`, cx, rect.y + 8, {
      color: palette.fg,
      font,
      align: "center",
    });
  }

  function drawSpectrum(ctx, rect, font) {
    const fMin = 6;
    const fMax = 38;
    const x = (f) => rect.x + ((f - fMin) / (fMax - fMin)) * rect.width;
    line(ctx, [[rect.x, rect.y + rect.height], [rect.x + rect.width, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    line(ctx, [[rect.x, rect.y], [rect.x, rect.y + rect.height]], {
      color: palette.muted,
      width: 1,
    });
    for (let index = 1; index <= 5; index += 1) {
      const ideal = schumannFrequency({ n: index, radius: EARTH_RADIUS_M });
      const observed = OBSERVED_HZ[index];
      const px = x(ideal);
      const ox = x(observed);
      line(ctx, [[px, rect.y + rect.height], [px, rect.y + rect.height - 70]], {
        color: index === state.mode ? palette.e : palette.grid,
        width: index === state.mode ? 3 : 1.5,
      });
      if (state.showObserved) {
        circle(ctx, ox, rect.y + rect.height - 70, 4.5, {
          fill: palette.b,
          stroke: palette.bg,
          width: 1,
        });
      }
      label(ctx, `${index}`, px, rect.y + rect.height + 16, {
        color: palette.muted,
        font,
        align: "center",
      });
    }
    label(ctx, "ideal cavity (bars) vs observed (dots)", rect.x + rect.width / 2, rect.y - 10, {
      color: palette.fg,
      font,
      align: "center",
    });
    label(ctx, "frequency (Hz)", rect.x + rect.width / 2, rect.y + rect.height + 34, {
      color: palette.muted,
      font,
      align: "center",
    });
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const stacked = width < 700;
    const margin = Math.max(40, width * 0.06);
    const gap = stacked ? 58 : 36;
    const cavity = stacked
      ? { x: margin, y: 34, width: width - margin * 2, height: (height - 110 - gap) / 2 }
      : { x: margin, y: 34, width: (width - margin * 2 - gap) * 0.48, height: height - 92 };
    const spectrum = stacked
      ? { x: margin, y: cavity.y + cavity.height + gap, width: width - margin * 2, height: cavity.height }
      : {
          x: cavity.x + cavity.width + gap,
          y: cavity.y + 30,
          width: (width - margin * 2 - gap) * 0.52,
          height: height - 130,
        };
    drawCavity(ctx, cavity, font);
    drawSpectrum(ctx, spectrum, font);
  }

  function readoutValues() {
    const ideal = schumannFrequency({ n: state.mode, radius: EARTH_RADIUS_M });
    const observed = OBSERVED_HZ[state.mode];
    const relative = (observed - ideal) / observed;
    setText(root, "mode", String(state.mode));
    setText(root, "ideal", formatFixed(ideal, 2));
    setText(root, "observed", formatFixed(observed, 2));
    setText(root, "mismatch", formatFixed(100 * relative, 1));
    setReadout(
      root,
      `n = ${state.mode} · ideal ${formatFixed(ideal, 2)} Hz · observed ${formatFixed(
        observed,
        2,
      )} Hz · the perfect-conductor cavity is ${formatFixed(
        100 * relative,
        1,
      )}% off observation`,
    );
  }

  const modeInput = bindRange(
    root,
    "mode",
    (value) => {
      state.mode = Math.round(value);
      view.invalidate();
      readoutValues();
    },
    (value) => String(Math.round(value)),
  );
  const observedInput = bindCheckbox(root, "show-observed", (checked) => {
    state.showObserved = checked;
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
    state.mode = 1;
    state.showObserved = true;
    state.time = 0;
    modeInput.value = "1";
    observedInput.checked = true;
    const modeOutput = $('[data-output="mode"]');
    if (modeOutput) modeOutput.value = "1";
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
