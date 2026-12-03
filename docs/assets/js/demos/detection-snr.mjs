import { clear, createCanvasView, label, line, circle } from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { TAU, formatExp, formatFixed, power10 } from "../lib/math.mjs";
import {
  matchedFilterSnr,
  minimumDetectableAmplitude,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const NOISE_ASD = 1e-12;
const THRESHOLD = 4.753424308822899;

function pseudoNoise(index) {
  const value = Math.sin(index * 12.9898 + 78.233) * 43758.5453;
  return (value - Math.floor(value)) * 2 - 1;
}

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    amplitudeLog: -12,
    durationLog: 3,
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

  const amplitude = () => 10 ** state.amplitudeLog;
  const duration = () => 10 ** state.durationLog;

  function drawTrace(ctx, rect, font) {
    line(ctx, [[rect.x, rect.y + rect.height / 2], [rect.x + rect.width, rect.y + rect.height / 2]], {
      color: palette.grid,
      width: 1,
    });
    const samples = 260;
    const signalAmp = Math.min(1.4, amplitude() / NOISE_ASD);
    const phase = state.time * 2.4;
    const points = [];
    for (let index = 0; index <= samples; index += 1) {
      const u = index / samples;
      const signal = signalAmp * Math.sin(TAU * 6 * u - phase);
      const noise = 0.8 * pseudoNoise(index + Math.floor(state.time * 20));
      const value = Math.max(-1.8, Math.min(1.8, signal + noise));
      points.push([
        rect.x + u * rect.width,
        rect.y + rect.height / 2 - value * (rect.height / 4),
      ]);
    }
    line(ctx, points, { color: palette.muted, width: 1.1 });
    label(ctx, "noisy trace · signal + background", rect.x, rect.y - 8, {
      color: palette.fg,
      font,
    });
  }

  function drawSnr(ctx, rect, font) {
    const xMin = 0;
    const xMax = 6;
    const yMin = -2;
    const yMax = 4;
    const x = (logT) => rect.x + ((logT - xMin) / (xMax - xMin)) * rect.width;
    const y = (logSnr) =>
      rect.y + rect.height - ((logSnr - yMin) / (yMax - yMin)) * rect.height;
    for (let index = 0; index <= 4; index += 1) {
      const px = rect.x + (rect.width * index) / 4;
      line(ctx, [[px, rect.y], [px, rect.y + rect.height]], {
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
    const points = [];
    for (let index = 0; index <= 120; index += 1) {
      const logT = xMin + ((xMax - xMin) * index) / 120;
      const snr = matchedFilterSnr({
        amplitude: amplitude(),
        noiseAsd: NOISE_ASD,
        duration: 10 ** logT,
      });
      points.push([x(logT), y(Math.log10(Math.max(snr, 1e-3)))]);
    }
    line(ctx, points, { color: palette.accent, width: 2.2 });
    const thresholdY = y(Math.log10(THRESHOLD));
    line(ctx, [[rect.x, thresholdY], [rect.x + rect.width, thresholdY]], {
      color: palette.b,
      width: 1.5,
      dash: [6, 4],
    });
    label(ctx, "1e-6 false alarm", rect.x + 6, thresholdY - 8, {
      color: palette.b,
      font,
    });
    const current = matchedFilterSnr({
      amplitude: amplitude(),
      noiseAsd: NOISE_ASD,
      duration: duration(),
    });
    const px = x(state.durationLog);
    const py = y(Math.log10(Math.max(current, 1e-3)));
    line(ctx, [[px, rect.y], [px, rect.y + rect.height]], {
      color: palette.e,
      width: 1.4,
      dash: [4, 4],
    });
    circle(ctx, px, py, 5.5, { fill: palette.e, stroke: palette.bg, width: 1.5 });
    label(ctx, `ρ = ${formatFixed(current, 2)}`, px + 8, py - 10, {
      color: palette.e,
      font,
    });
    label(ctx, "integration time (s)", rect.x + rect.width / 2, rect.y + rect.height + 26, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, "matched-filter SNR", rect.x, rect.y - 8, {
      color: palette.fg,
      font,
    });
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const stacked = width < 700;
    const margin = Math.max(44, width * 0.07);
    const gap = stacked ? 58 : 44;
    const top = stacked
      ? { x: margin, y: 42, width: width - margin * 2, height: (height - 100 - gap) / 2 }
      : { x: margin, y: 42, width: (width - margin * 2 - gap) * 0.5, height: height - 110 };
    const bottom = stacked
      ? { x: margin, y: top.y + top.height + gap, width: width - margin * 2, height: top.height }
      : {
          x: top.x + top.width + gap,
          y: 42,
          width: (width - margin * 2 - gap) * 0.5,
          height: height - 110,
        };
    drawTrace(ctx, top, font);
    drawSnr(ctx, bottom, font);
  }

  function readoutValues() {
    const snr = matchedFilterSnr({
      amplitude: amplitude(),
      noiseAsd: NOISE_ASD,
      duration: duration(),
    });
    const minAmplitude = minimumDetectableAmplitude({
      noiseAsd: NOISE_ASD,
      duration: duration(),
      threshold: THRESHOLD,
    });
    setText(root, "amplitude", formatExp(amplitude(), 2));
    setText(root, "duration", formatExp(duration(), 2));
    setText(root, "snr", formatFixed(snr, 2));
    setText(root, "threshold", formatFixed(THRESHOLD, 2));
    setText(root, "min-amplitude", formatExp(minAmplitude, 2));
    setReadout(
      root,
      `A = ${formatExp(amplitude(), 1)} · T = ${formatExp(
        duration(),
        1,
      )} s · ρ = ${formatFixed(snr, 2)} · threshold ${formatFixed(
        THRESHOLD,
        2,
      )} · minimum detectable A = ${formatExp(minAmplitude, 1)}`,
    );
  }

  const amplitudeInput = bindRange(
    root,
    "amplitude-log",
    (value) => {
      state.amplitudeLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${power10(value.toFixed(1))}`,
  );
  const durationInput = bindRange(
    root,
    "duration-log",
    (value) => {
      state.durationLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${power10(value.toFixed(1))} s`,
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
    state.amplitudeLog = -12;
    state.durationLog = 3;
    state.time = 0;
    amplitudeInput.value = "-12";
    durationInput.value = "3";
    const amplitudeOutput = $('[data-output="amplitude-log"]');
    const durationOutput = $('[data-output="duration-log"]');
    if (amplitudeOutput) amplitudeOutput.value = power10("-12.0");
    if (durationOutput) durationOutput.value = `${power10("3.0")} s`;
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
